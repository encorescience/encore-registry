# stevenson-2020 · claims · run 51894375073

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper claims tools docs; wc paper/*.txt; cat docs/protocol.md
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

```
# Claims for Fouke, He, Loring & Naumann (2025) on dandiset 001453.
# Source: the accepted author manuscript in PubMed Central (PMC12218792), full text, read
# from its Results, figure legends and STAR Methods. The version of record is not open access.
#
# When these criteria were written, the author had seen the data check only: the file list,
# subject metadata, frame rates, units, trial structure and stimulus codes of every file, and
# the extent of positions. No claim's analysis had been run. The author had also read the
# outputs printed in the paper's own analysis notebook (Fig1-S1.ipynb, GitLab commit 33a5c29),
# which include per-stimulus median speeds and angular velocities and its statistics.
#
# The dandiset holds only the freely swimming tracking data of Figure 1 and Figure S1. Its
# stimulus codes 0 to 20 carry no names. The names come from the paper's code and from the
# stimulus software's protocol file (see stimulus-code-link), so the claims that need them
# use outside data and depend on that claim.
#
# Method choices fixed here, from the paper's Fig1-S1.ipynb where the Methods are silent: a
# trial is one stim_index; tracked frames only; positions smoothed with a Savitzky-Golay filter
# (21 frames, order 2); trials rejected when the absolute cumulative heading change exceeds
# 1000 degrees in the first 10 s or 2000 degrees in the first 35 s, or the mean speed exceeds
# 100 mm/s; measures taken from 3 s to 35 s after the first frame (the 3 s stationary phase is
[... 413 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; grep -n '^#' docs/protocol.md; cat schemas/claims.schema.json; grep -rl 11841708 --include=* . --exclude-dir=.git | head
```

**Agent calls Bash**

```bash
awk '/^#+ .*Reader/{f=1;print;next} /^## /{f=0} f' docs/protocol.md
```

Result: not kept, because it reads the paper's text.

```
## Reader

### 1. Get the paper

The workflow puts the paper's full text, and its PDF where there is one, under
`paper/`: the main text, the Methods, and the supplement. Read the text; open
the PDF only to read a figure or a table the text garbles. If the full text is
not there, or lacks the Methods or a supplement the results rest on, stop:
write no claims, and end with a report that names what is missing, so that it
can be supplied. Never write claims from the abstract. Do not copy figures.
Do not look at the dataset's data: its title and description on the archive
are enough to know which paper and which experiments it is meant to hold. A
data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
documentation) is a longer description, to be read for that alone; it is not
the paper, and no claim comes from it.

### 2. Read the paper's code

Read the code the paper links to before writing criteria. Say what it holds,
and record the repository and commit read. Where the Methods leave a choice
[... 135 more lines not kept]
```

**Agent calls Bash**

```bash
cat paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/match/figshare-11841708.yaml papers/datasets/stevenson-2020.yaml; grep -n -A12 stevenson-2020 papers/manifest.yaml; grep -l '^paper' claims/*.yaml | head -0; ls -t claims | head -3
```

```
# Whether each paper Figshare:11841708 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: figshare
  id: '11841708'
date: '2026-12-26'
papers:
- doi: 10.1098/rsos.191338
  relation: IsSupplementTo
  checks:
    text: true
    title_in_text: true
    names_this: false
    names_others: []
  verdict: primary
  by: agent
  reason: The paper says its data are its supplementary Excel file, and the dataset is that supplement, a single Excel file named after the article. The titles, authors and study of 110 adults are the same.
  evidence:
  - source: Data accessibility
    quote: Data have been uploaded as electronic supplementary material, Excel file.
[... 20 more lines not kept]
```

**Agent**

The only supplement file, the `.xlsx` in `paper/`, is the dataset itself, so I won't open it. I'll read the text in full.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1098-rsos.191338.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > claims/stevenson-2020.yaml <<'EOF'
# Claims for Stevenson et al. (2020), Royal Society Open Science, doi:10.1098/rsos.191338.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md.
#
# Text read: the open-access full text in PubMed Central (PMC7062097, JATS flattened, as served by
# Europe PMC), with the Method, Results, Tables 1 to 3 and figure legends. No PDF was supplied, so
# the figures were not seen; no claim rests on a value read from a figure. The paper has two
# supplements. "Experimental data" (an Excel file) is the deposited dataset itself, and was not
# opened. "Reviewer comments" was not supplied; the paper rests no result on it. The paper links no
# analysis code and names no statistics software (FoodWorks 8 is named for the diaries).
#
# What the reader knew of the data: the text file ends with a note on the Excel file giving its
# size (one sheet, 106 rows, 90 columns) and its first 24 or so column names. These were seen while
# reading. No values were seen, and no criterion below is drawn from that note.
#
# Data the paper used: healthy lean adults aged 17 to 35, randomised (stratified by gender) to a
# one-week Western-style (WS) diet or to their habitual diet (control). 110 completed Day 1, 105
# Day 8 and 102 Day 29. Table 1 and the degrees of freedom give 105 analysed, 54 WS-diet (33 female,
# 21 male) and 51 control (30 female, 21 male). Measured: age, body mass index, waist, DASS total,
# WS-diet score, IPAQ activity, TFEQ restraint, disinhibition and hunger, sleep quality, matrix
# reasoning (Day 1); blood glucose, seven general line-scale ratings (hunger, thirst, fullness,
# happiness, sadness, relaxedness, alertness), breakfast intake and breakfast evaluations, and the
# wanting and liking test (wanting, liking, want more, for six foods), before and after breakfast on
# Days 1 and 8; Hopkins verbal learning test (HVLT, three learning trials, delayed trial, per cent
# retention) and digit span on Days 1, 8 and 29; diet diaries on two days within Days 2 to 7
# (one diary not returned); everyday memory and food craving questionnaires on Days 8 and 29.
#
# Methods shared by the criteria, all from the Method, Analysis, unless said otherwise. Ratings are
# averaged over the six foods, separately for each scale, for pre- and post-breakfast tests and for
# each day. The ANOVAs use the difference scores (pre minus post breakfast) of each scale and day.
# The tests are independent t-tests, univariate ANCOVAs and mixed-design ANOVAs. Alpha is 0.05
# (Method, Participants; Table 2, note b). The printed degrees of freedom (2,206) are those of an
# ANOVA with no sphericity correction, so none is applied.
#
# Details the paper leaves open that recur below:
# - The type of sums of squares. The groups are unequal (54 and 51), so main effects and
#   interactions without Group can differ slightly between types. Readings are type III and type II.
#   Effects that involve Group do not depend on it in these designs with one between factor.
# - The formula of Cohen's d. It is not used in any verdict unless a criterion says so. The printed
#   values agree with d = 2 * sqrt(df1 * F / df2), which is the reader's arithmetic, not the paper's.
# - The formula of HVLT per cent retention. The Method gives only "as for Attuquayefio et al. [7]".
# - The sign of the appetitive control score (see appetitive-control-score).
#
# Tolerances: the larger half of the printed 95% CI for means that have one, otherwise 10% of the
# reported value.
schema_version: 2
paper: doi:10.1098/rsos.191338
claims:
- id: table1-groups-matched-at-baseline
  statement: The WS-diet and control groups did not differ significantly on any baseline measure
    taken on Day 1 (gender, age, body mass index, waist, mood, WS-diet score, activity, eating
    attitudes, sleep quality and matrix reasoning).
  source: Results, Group and manipulation check data; Table 1
  quote: The groups did not significantly differ on any baseline measure ( table 1 )
  statistics:
  - about: WS-diet against control, every measure of Table 1
    p: 0.23
    p_relation: ">"
    n: 54 WS-diet and 51 control participants (Table 1, gender row)
  expected:
  - {quantity: "age, WS-diet group", value: 22.0, tolerance: 1.2, unit: years}
  - {quantity: "age, control group", value: 22.6, tolerance: 1.2, unit: years}
  - {quantity: "body mass index, WS-diet group", value: 22.0, tolerance: 0.7}
  - {quantity: "body mass index, control group", value: 21.7, tolerance: 0.6}
  - {quantity: "waist circumference, WS-diet group", value: 77.8, tolerance: 2.9, unit: cm}
  - {quantity: "waist circumference, control group", value: 77.4, tolerance: 2.0, unit: cm}
  - {quantity: "DASS total, WS-diet group", value: 10.4, tolerance: 2.2}
  - {quantity: "DASS total, control group", value: 10.5, tolerance: 2.1}
  - {quantity: "WS-diet score, WS-diet group", value: 50.7, tolerance: 2.6}
  - {quantity: "WS-diet score, control group", value: 52.9, tolerance: 2.8}
  - {quantity: "IPAQ activity, WS-diet group", value: 9121.5, tolerance: 3191.3, unit: Met min}
  - {quantity: "IPAQ activity, control group", value: 8166.2, tolerance: 4472.7, unit: Met min}
  - {quantity: "TFEQ restraint, WS-diet group", value: 8.3, tolerance: 1.2}
  - {quantity: "TFEQ restraint, control group", value: 8.0, tolerance: 1.3}
  - {quantity: "TFEQ disinhibition, WS-diet group", value: 5.7, tolerance: 0.8}
  - {quantity: "TFEQ disinhibition, control group", value: 5.9, tolerance: 0.9}
  - {quantity: "TFEQ hunger, WS-diet group", value: 5.5, tolerance: 1.1}
  - {quantity: "TFEQ hunger, control group", value: 5.8, tolerance: 1.0}
  - {quantity: "sleep quality score, WS-diet group", value: 4.3, tolerance: 0.4}
  - {quantity: "sleep quality score, control group", value: 4.4, tolerance: 0.4}
  - {quantity: "modified matrix reasoning, WS-diet group", value: 6.3, tolerance: 0.5}
  - {quantity: "modified matrix reasoning, control group", value: 6.7, tolerance: 0.6}
  criterion: A claim of absence. Each numeric measure of Table 1 is compared between groups with an
    independent t-test, the only two-group test the Method, Analysis lists, at alpha 0.05. The
    paper does not name a test for the gender counts (33 female and 21 male against 30 and 21); a
    chi-squared test is a standard choice, used here with and without continuity correction.
    Reproduced when no measure differs at p < 0.05 and the means are within tolerance; not
    reproduced when any measure differs at p < 0.05; partially reproduced when none differs but a
    mean is out of tolerance. Whether every p exceeds the printed 0.23 is reported. The printed CI
    for control activity (3963.4 to 12638.9) is not symmetric about its mean and may hold a
    misprint.
- id: ws-diet-score-below-norm
  statement: Both groups' Western-style dietary intake scores fell around 0.7 s.d. below the
    normative mean for students, indicating a generally healthier diet than average.
  source: Results, Group and manipulation check data
  quote: On their Western-style dietary intake score, both groups fell around 0.7 s.d. below the
    normative mean for students
  expected:
    quantity: distance of the mean WS-diet score below the normative mean
    value: 0.7
    tolerance: 0.07
    unit: normative s.d.
  criterion: The distance is (61.5 minus the mean score) / 13.5, with the normative mean and s.d.
    the paper prints in the same sentence (n = 2977). The paper does not say how one figure stands
    for two groups. The readings are (a) the mean over all participants of both groups, within the
    tolerance above, and (b) each group separately, for which the tolerance is 0.11, because the
    group means of the paper's own Table 1 (50.7 and 52.9) give 0.80 and 0.64 and are what it calls
    around 0.7. Reproduced when either reading holds.
- id: table2-breakfast-energy-higher
  statement: Energy intake at the laboratory breakfast was higher in the WS-diet group than in
    controls on Days 1 and 8, and did not change between days or differently by group.
  source: Results, Group and manipulation check data; Table 2
  quote: On Days 1 and 8, breakfast energy intake was higher for the WS-diet group ( p < 0.001), but
    did not differ by days, group or group by days
  statistics:
  - about: main effect of group on breakfast energy intake
    p: 0.001
    p_relation: "<"
  expected:
  - {quantity: "Day 1 energy intake, WS-diet group", value: 3495.5, tolerance: 114.3, unit: KJ}
  - {quantity: "Day 1 energy intake, control group", value: 2485.6, tolerance: 77.8, unit: KJ}
  - {quantity: "Day 8 energy intake, WS-diet group", value: 3437.6, tolerance: 116.6, unit: KJ}
  - {quantity: "Day 8 energy intake, control group", value: 2507.4, tolerance: 79.7, unit: KJ}
  criterion: A mixed-design ANOVA (Method, Analysis) of breakfast energy intake with Day (1, 8)
    within and Group between. The quoted sentence both states a group difference and lists group
    among the effects not found; Table 2 marks the group difference on both days, so the absent
    effects are read as Day and Group by Day. Reproduced when the Group effect has p < 0.001 with
    the WS-diet group higher, Day and Group by Day have p > 0.05, and the means are within
    tolerance. Partially reproduced when the Group effect holds and any other part fails.
- id: table2-breakfast-volume-same
  statement: The volume eaten at breakfast did not differ by day, by group or by their interaction.
  source: Results, Group and manipulation check data; Table 2
  quote: Breakfast intake volume did not differ by days, group or group by days
  expected:
  - {quantity: "Day 1 volume intake, WS-diet group", value: 557.7, tolerance: 18.0, unit: cm3}
  - {quantity: "Day 1 volume intake, control group", value: 549.9, tolerance: 15.9, unit: cm3}
  - {quantity: "Day 8 volume intake, WS-diet group", value: 548.5, tolerance: 18.2, unit: cm3}
  - {quantity: "Day 8 volume intake, control group", value: 553.5, tolerance: 16.0, unit: cm3}
  criterion: A claim of absence, judged on a mixed-design ANOVA (Method, Analysis) with Day (1, 8)
    within and Group between, at alpha 0.05. Reproduced when Day, Group and Group by Day all have
    p > 0.05 and the means are within tolerance; not reproduced when any effect has p < 0.05;
    partially reproduced when only a mean is out of tolerance.
- id: glucose-rises-across-breakfast
  statement: Blood glucose rose significantly across breakfast.
  source: Results, Group and manipulation check data; Table 2
  quote: Blood glucose significantly increased across breakfast ( p < 0.001)
  statistics:
  - about: blood glucose before against after breakfast
    p: 0.001
    p_relation: "<"
  criterion: Blood glucose 20 min before and 10 min after breakfast (Method, Day 1). The paper does
    not name the test beyond the list in the Method, Analysis. It is read as the main effect of
    state (before, after) in a mixed-design ANOVA with State and Day (1, 8) within and Group
    between; the test that the grand mean of the change scores is zero, in an ANOVA of the change
    scores by Day and Group, is the same test. Reproduced when the effect has p < 0.001 and the
    change is a rise.
- id: table2-glucose-change-same
  statement: The change in blood glucose across breakfast did not differ by day, by group or by
    their interaction.
  source: Results, Group and manipulation check data; Table 2
  quote: Blood glucose change scores did not differ by days, group or group by days
  expected:
  - {quantity: "Day 1 glucose change, WS-diet group", value: 1.9, tolerance: 0.3, unit: mmol/l}
  - {quantity: "Day 1 glucose change, control group", value: 1.7, tolerance: 0.3, unit: mmol/l}
  - {quantity: "Day 8 glucose change, WS-diet group", value: 1.9, tolerance: 0.2, unit: mmol/l}
  - {quantity: "Day 8 glucose change, control group", value: 1.9, tolerance: 0.3, unit: mmol/l}
  criterion: A claim of absence. Change is post minus pre (Table 2, note a). Judged on a
    mixed-design ANOVA (Method, Analysis) of the change scores with Day (1, 8) within and Group
    between, at alpha 0.05. Reproduced when Day, Group and Group by Day all have p > 0.05 and the
    means are within tolerance; not reproduced when any effect has p < 0.05; partially reproduced
    when only a mean is out of tolerance.
- id: hunger-fullness-thirst-change-across-breakfast
  statement: Hunger, fullness and thirst ratings changed across breakfast, hunger and thirst falling
    and fullness rising.
  source: Results, Group and manipulation check data; Table 2 (for the directions)
  quote: Hunger, fullness and thirst ratings altered across breakfast (all p 's < 0.001)
  statistics:
  - about: before against after breakfast, for each of hunger, fullness and thirst
    p: 0.001
    p_relation: "<"
  criterion: The same reading of the test as for glucose-rises-across-breakfast, as the paper names
    none here either, applied to each rating (main effect of state in a mixed-design ANOVA with
    State and Day within and Group between). Reproduced when all three ratings have p < 0.001, with
    hunger and thirst lower and fullness higher after breakfast; partially reproduced when one or
    two do.
- id: table2-hunger-fullness-thirst-change-same
  statement: The changes in hunger, fullness and thirst across breakfast did not differ by day, by
    group or by their interaction.
  source: Results, Group and manipulation check data; Table 2
  quote: but change across breakfast scores did not differ by days, group or group by days
  expected:
  - {quantity: "Day 1 hunger change, WS-diet group", value: -52.5, tolerance: 7.8}
  - {quantity: "Day 1 hunger change, control group", value: -55.6, tolerance: 7.9}
  - {quantity: "Day 1 fullness change, WS-diet group", value: 56.7, tolerance: 10.3}
  - {quantity: "Day 1 fullness change, control group", value: 60.4, tolerance: 7.9}
  - {quantity: "Day 1 thirst change, WS-diet group", value: -6.5, tolerance: 9.6}
  - {quantity: "Day 1 thirst change, control group", value: -16.3, tolerance: 8.9}
  - {quantity: "Day 8 hunger change, WS-diet group", value: -47.2, tolerance: 10.7}
  - {quantity: "Day 8 hunger change, control group", value: -58.8, tolerance: 7.4}
  - {quantity: "Day 8 fullness change, WS-diet group", value: 62.5, tolerance: 10.1}
  - {quantity: "Day 8 fullness change, control group", value: 70.2, tolerance: 6.6}
  - {quantity: "Day 8 thirst change, WS-diet group", value: -13.2, tolerance: 8.7}
  - {quantity: "Day 8 thirst change, control group", value: -13.9, tolerance: 7.0}
  criterion: A claim of absence. Change is post minus pre (Table 2, note a). Judged, for each
    rating, on a mixed-design ANOVA (Method, Analysis) of the change scores with Day (1, 8) within
    and Group between, at alpha 0.05. Reproduced when no effect of any of the three ANOVAs has
    p < 0.05 and the means are within tolerance; not reproduced when any effect has p < 0.05;
    partially reproduced when only a mean is out of tolerance. Table 2 prints the CI bounds of the
    negative changes with mixed signs; the tolerances read them as bounds around the printed mean.
- id: table2-breakfast-evaluations-same
  statement: Ratings of how much breakfast was liked and how filling it was did not differ by group,
    by day or by their interaction, and were generally high.
  source: Results, Group and manipulation check data; Table 2
  quote: There was no effect of group, days or group by days, on the breakfast evaluations,
    indicating that all participants found it generally pleasant and filling
  expected:
  - {quantity: "Day 1 like breakfast, WS-diet group", value: 64.9, tolerance: 8.5}
  - {quantity: "Day 1 like breakfast, control group", value: 65.6, tolerance: 8.0}
  - {quantity: "Day 1 how filling, WS-diet group", value: 95.9, tolerance: 6.9}
  - {quantity: "Day 1 how filling, control group", value: 100.0, tolerance: 4.4}
  - {quantity: "Day 8 like breakfast, WS-diet group", value: 67.1, tolerance: 8.3}
  - {quantity: "Day 8 like breakfast, control group", value: 66.3, tolerance: 7.2}
  - {quantity: "Day 8 how filling, WS-diet group", value: 101.1, tolerance: 5.8}
  - {quantity: "Day 8 how filling, control group", value: 100.1, tolerance: 4.1}
  criterion: A claim of absence, judged for each of the two ratings on a mixed-design ANOVA (Method,
    Analysis) with Day (1, 8) within and Group between, at alpha 0.05. Reproduced when no effect has
    p < 0.05 and the means are within tolerance; not reproduced when any effect has p < 0.05;
    partially reproduced when only a mean is out of tolerance.
- id: mood-arousal-no-group-differences
  statement: Ratings of happiness, sadness, relaxedness and alertness showed no group-related
    differences.
  source: Method, General ratings
  quote: Mood/arousal ratings did not reveal any group-related differences and so are not further
    reported
  criterion: A claim of absence for which the paper names no test, effect or p-value. The readings,
    each at alpha 0.05 and for each of the four ratings, are (a) the design used for the other
    general ratings (Results, Group and manipulation check data), a mixed-design ANOVA of the
    change across breakfast with Day (1, 8) within and Group between, taking the Group and Group by
    Day effects; and (b) a mixed-design ANOVA of the ratings themselves with State (before, after
    breakfast) and Day within and Group between, taking every effect that involves Group. General
    ratings were also taken once on Day 29 (Method, Day 29); an independent t-test on them is shown
    as a variant. Reproduced when no such effect has p < 0.05; not reproduced when any does.
- id: anthropometrics-stable-across-days
  statement: Weight, height and waist circumference did not differ across test days.
  source: Method, Day 1
  quote: Height, weight and waist circumference were collected on each test day, but as these did not
    differ across days, only Day 1 data for these anthropometric variables are presented
  criterion: A claim of absence for which the paper names no test and prints no numbers. It is read,
    from the tests listed in the Method, Analysis, as the Day effect of a mixed-design ANOVA with Day
    within and Group between, for each measure, at alpha 0.05. The readings of the days are (a)
    Days 1, 8 and 29 and (b) Days 1 and 8. Reproduced when no measure has a Day effect at p < 0.05.
- id: compliance-with-intervention
  statement: The WS-diet group reported eating most of the target food (92.5% of the fast food,
    88.0% of the waffles); 60% returned both fast-food receipts, 75% at least one, and 89% returned
    photographs of all waffle occasions.
  source: Results, Group and manipulation check data, last paragraph
  quote: the WS-diet group reported eating most of the target food (fast-food M = 92.5% [95% CI,
    88.3–96.7]; waffles M = 88.0% [95% CI, 83.9–92.0]), the majority returned fast-food receipts
    (60.0% (both receipts); 75% (at least one receipt)) and photographs of themselves eating the
    waffles (89.0% (all occasions))
  statistics:
  - about: fast food eaten
    ci: {level: 0.95, low: 88.3, high: 96.7, unit: "%"}
  - about: waffles eaten
    ci: {level: 0.95, low: 83.9, high: 92.0, unit: "%"}
  expected:
  - {quantity: "fast food eaten, mean", value: 92.5, tolerance: 4.2, unit: "%"}
  - {quantity: "waffles eaten, mean", value: 88.0, tolerance: 4.1, unit: "%"}
  - {quantity: "participants returning both fast-food receipts", value: 60.0, tolerance: 6.0, unit: "%"}
  - {quantity: "participants returning at least one fast-food receipt", value: 75, tolerance: 7.5, unit: "%"}
  - {quantity: "participants returning photographs for all waffle occasions", value: 89.0, tolerance: 8.9, unit: "%"}
- id: table2-diary-intake
  statement: During the intervention the WS-diet group's diaries showed higher saturated fat and
    sugar intake and greater overall energy intake than controls'.
  source: Results, Group and manipulation check data, last paragraph; Table 2, Day 2 to 7
  quote: the WS-diet group's food diaries revealed intake differences when compared to controls,
    notably with higher saturated fat ( p < 0.001) and sugar intake ( p = 0.003), and greater overall
    energy intake ( p = 0.003)
  statistics:
  - about: "% saturated fat, WS-diet against control"
    p: 0.001
    p_relation: "<"
  - about: "% sugar, WS-diet against control"
    p: 0.003
  - about: energy intake, WS-diet against control
    p: 0.003
  expected:
  - {quantity: "daily energy intake, WS-diet group", value: 10127.4, tolerance: 788.9, unit: KJ}
  - {quantity: "daily energy intake, control group", value: 8548.8, tolerance: 803.7, unit: KJ}
  - {quantity: "saturated fat, WS-diet group", value: 9.6, tolerance: 0.5, unit: "%"}
  - {quantity: "saturated fat, control group", value: 6.8, tolerance: 0.8, unit: "%"}
  - {quantity: "sugar, WS-diet group", value: 25.0, tolerance: 1.7, unit: "%"}
  - {quantity: "sugar, control group", value: 20.4, tolerance: 2.5, unit: "%"}
  criterion: Intakes are averaged over each participant's two diary days (Method, Analysis), and one
    participant returned no diary. The groups are compared with independent t-tests, the two-group
    test the Method, Analysis lists. The paper does not say whether variances are pooled; the
    readings are (a) pooled and (b) Welch. Reproduced when all three measures are higher in the
    WS-diet group at p < 0.05 and the means are within tolerance; partially reproduced when one or
    two are, or when only a mean is out of tolerance.
- id: table2-diary-macronutrients
  statement: The WS-diet group's diaries also showed a lower share of protein and a higher share of
    total fat than controls', with no significant difference in total carbohydrate.
  source: Table 2, Day 2 to 7 (note b marks the significant differences)
  inferred: Read from the rows and the significance marks of Table 2; no sentence of the text states
    it.
  statistics:
  - about: "% protein, WS-diet against control"
    p: 0.05
    p_relation: "<"
  - about: "% total fat, WS-diet against control"
    p: 0.05
    p_relation: "<"
  expected:
  - {quantity: "protein, WS-diet group", value: 23.3, tolerance: 1.3, unit: "%"}
  - {quantity: "protein, control group", value: 26.5, tolerance: 1.9, unit: "%"}
  - {quantity: "total fat, WS-diet group", value: 23.3, tolerance: 1.1, unit: "%"}
  - {quantity: "total fat, control group", value: 19.5, tolerance: 1.6, unit: "%"}
  - {quantity: "total carbohydrate, WS-diet group", value: 53.4, tolerance: 1.7, unit: "%"}
  - {quantity: "total carbohydrate, control group", value: 54.1, tolerance: 2.4, unit: "%"}
  criterion: The same averaging, tests and readings as table2-diary-intake, at alpha 0.05 (Table 2,
    note b). Reproduced when protein is lower and total fat higher in the WS-diet group at p < 0.05,
    carbohydrate has p > 0.05, and the means are within tolerance; partially reproduced when some of
    these hold.
- id: wl-rating-type-main-effect
  statement: Liking ratings fell significantly less across breakfast than wanting and want more
    ratings did, in each group and on each day.
  source: Results, Appetitive control, paragraph 1; Figure 1a to 1d
  quote: The ANOVA revealed a main effect of Rating type, F 2,206 = 78.01, MSE = 259.95, p < 0.001, d
    = 1.74, with liking ratings changing significantly less across state than wanting and want more
    ratings, with this clearly evident for each group on each day
  statistics:
  - about: main effect of Rating type
    test: three-way mixed-design ANOVA
    statistic: F(2, 206) = 78.01, MSE = 259.95, d = 1.74
    p: 0.001
    p_relation: "<"
    n: 105 participants (from the degrees of freedom)
  expected:
    quantity: F of the Rating type main effect
    value: 78.01
    tolerance: 7.8
  criterion: Difference scores (pre minus post breakfast) of the ratings averaged over foods, for each
    scale and day (Method, Analysis), in a three-way mixed-design ANOVA with Rating type (wanting,
    liking, want more) and Day (1, 8) within and Group between (Results, Appetitive control,
    paragraph 1). The paper does not state the type of sums of squares; the readings are type III
    and type II. Reproduced when the main effect has p < 0.001, F is within tolerance, and the mean
    change in liking is smaller than those in wanting and in want more in all four cells of group
    and day (read from cell means, as the paper refers to the figure and gives no test per cell).
    Partially reproduced when the main effect holds in this direction but F or a cell does not.
- id: wl-three-way-interaction
  statement: How the three ratings changed across breakfast depended jointly on rating type, day and
    diet group.
  source: Results, Appetitive control, paragraph 1
  quote: Crucially, we observed just one further effect, the predicted interaction of Rating type, Day
    and Group, F 2,206 = 3.56, MSE = 154.97, p = 0.03, d = 0.37
  statistics:
  - about: Rating type by Day by Group interaction
    test: three-way mixed-design ANOVA
    statistic: F(2, 206) = 3.56, MSE = 154.97, d = 0.37
    p: 0.03
    n: 105 participants (from the degrees of freedom)
  expected:
    quantity: F of the Rating type by Day by Group interaction
    value: 3.56
    tolerance: 0.356
  criterion: The ANOVA of wl-rating-type-main-effect. Reproduced when the three-way interaction has
    p < 0.05 and F is within tolerance; partially reproduced when p < 0.05 but F is not.
- id: wl-no-other-effects
  statement: No effect other than Rating type and the three-way interaction was found in the ANOVA of
    the changes in the three ratings.
  source: Results, Appetitive control, paragraph 1
  quote: Crucially, we observed just one further effect, the predicted interaction of Rating type, Day
    and Group
  criterion: A claim of absence, judged on the ANOVA of wl-rating-type-main-effect at alpha 0.05, with
    the same two readings of the sums of squares. Reproduced when Day, Group, Day by Group, Rating
    type by Group and Rating type by Day all have p > 0.05; not reproduced when any has p < 0.05.
- id: fig1ef-wanting-liking-interaction
  statement: The interaction of rating type, day and group was significant when only wanting and liking
    were contrasted, the difference between them shrinking after the WS diet.
  source: Results, Appetitive control, paragraph 2; Figure 1e and 1f
  quote: the only occasion where the Rating type by Day by Group interaction was now significant (all
    other p 's > 0.13), was when wanting and liking ratings were contrasted, F 1,103 = 5.81, MSE =
    189.38, p = 0.018, d = 0.47
  statistics:
  - about: Rating type (wanting, liking) by Day by Group interaction
    test: three-way mixed-design ANOVA
    statistic: F(1, 103) = 5.81, MSE = 189.38, d = 0.47
    p: 0.018
    n: 105 participants (from the degrees of freedom)
  expected:
    quantity: F of the interaction, wanting against liking
    value: 5.81
    tolerance: 0.581
  criterion: The ANOVA of wl-rating-type-main-effect with Rating type limited to wanting and liking.
    Reproduced when the three-way interaction has p < 0.05, F is within tolerance, and the wanting
    minus liking difference in change falls from Day 1 to Day 8 more in the WS-diet group than in
    controls (Figure 1 legend). Partially reproduced when the interaction holds in this direction
    but F is out of tolerance.
- id: wl-other-pairs-no-interaction
  statement: The interaction of rating type, day and group was not significant when want more was
    contrasted with liking, or wanting with want more.
  source: Results, Appetitive control, paragraph 2
  quote: the only occasion where the Rating type by Day by Group interaction was now significant (all
    other p 's > 0.13), was when wanting and liking ratings were contrasted
  statistics:
  - about: Rating type by Day by Group interaction, want more against liking and wanting against want
      more
    test: three-way mixed-design ANOVA
    p: 0.13
    p_relation: ">"
  criterion: A claim of absence, judged on the ANOVA of wl-rating-type-main-effect with Rating type
    limited to each of the two pairs, at alpha 0.05. Reproduced when both interactions have
    p > 0.05; not reproduced when either has p < 0.05. Whether both exceed 0.13 is reported.
- id: fig1f-ws-group-day1-vs-day8
  statement: Within the WS-diet group, the difference between the changes in wanting and liking across
    breakfast was significantly smaller on Day 8 than on Day 1.
  source: Results, Appetitive control, paragraph 2; Figure 1f
  quote: This effect was significant, F 1,53 = 6.59, MSE = 183.18, p = 0.013, d = 0.71, indicating that
    the difference between wanting and liking ratings were significantly reduced across breakfast on
    Day 8 relative to Day 1, in the WS-diet group
  statistics:
  - about: wanting and liking change, Day 1 against Day 8, WS-diet group
    statistic: F(1, 53) = 6.59, MSE = 183.18, d = 0.71
    p: 0.013
    n: 54 WS-diet participants (from the degrees of freedom)
  expected:
    quantity: F of the Rating type by Day effect in the WS-diet group
    value: 6.59
    tolerance: 0.659
  criterion: In the WS-diet group alone, the Rating type (wanting, liking) by Day (1, 8) interaction of
    the difference scores in a repeated-measures ANOVA, which the text describes as whether the
    pre- to post-breakfast change in wanting and liking differed between days, and whose degrees of
    freedom are 1 and 53. Reproduced when p < 0.05 with a smaller wanting minus liking difference in
    change on Day 8, and F is within tolerance; partially reproduced when only F is out of
    tolerance.
- id: fig1e-controls-unchanged
  statement: In controls, the difference between the changes in wanting and liking across breakfast did
    not change between Day 1 and Day 8.
  source: Figure 1 legend, panel e; Results, Relationship between HDLM and appetitive control measure,
    paragraph 1 (confidence interval)
  quote: the difference between changes in wanting and liking across breakfast are significantly smaller
    in the WS-diet group following the intervention (Day 8), while remaining unchanged in controls
  statistics:
  - about: control group, Day 8 minus Day 1 appetitive control score
    ci: {level: 0.95, low: -11.4, high: 4.4}
  criterion: A claim of absence. The paper prints no test for controls alone, so the test it used within
    the WS-diet group (fig1f-ws-group-day1-vs-day8) is applied to the control group at alpha 0.05;
    this is equivalent to asking whether the 95% t interval of the control group's score, which the
    paper prints as -11.4 to 4.4, includes zero. Reproduced when p > 0.05; not reproduced when
    p < 0.05.
- id: fig1ef-day8-group-difference
  statement: On Day 8, after the intervention, the difference between the changes in wanting and liking
    across breakfast was smaller in the WS-diet group than in controls.
  source: Results, Appetitive control, paragraph 2; Figure 1e and 1f, right-hand parts
  quote: This too was significant, F 1,103 = 8.11, MSE = 216.11, p = 0.005, d = 0.56, indicating that
    performance on Day 8, following the diet intervention, impacted the WS-diet group by reducing the
    difference between wanting and liking ratings across breakfast
  statistics:
  - about: wanting against liking change on Day 8, WS-diet against control
    statistic: F(1, 103) = 8.11, MSE = 216.11, d = 0.56
    p: 0.005
    n: 105 participants (from the degrees of freedom)
  expected:
    quantity: F of the Rating type by Group effect on Day 8
    value: 8.11
    tolerance: 0.811
  criterion: On the Day 8 difference scores alone, the Rating type (wanting, liking) by Group
    interaction of a mixed-design ANOVA, as the text describes (Day 8 data between groups, for the
    difference between wanting and liking across breakfast). Reproduced when p < 0.05 with the
    smaller difference in the WS-diet group, and F is within tolerance; partially reproduced when
    only F is out of tolerance.
- id: day1-no-group-difference
  statement: The group difference on the wanting and liking test was not present on Day 1, before the
    intervention.
  source: Discussion, paragraph 3
  quote: the group difference was only evident on Day 8, yet breakfast remained unaltered for both
    groups
  criterion: A claim of absence for which the paper prints no test. The paper's Day 8 test
    (fig1ef-day8-group-difference) is applied to the Day 1 difference scores at alpha 0.05.
    Reproduced when the Rating type by Group interaction has p > 0.05; not reproduced when
    p < 0.05.
- id: ws-group-day8-equivalent-decline
  statement: After the intervention, wanting and liking declined to an equivalent degree across
    breakfast in the WS-diet group.
  source: Discussion, paragraph 1
  quote: When sated, the WS-diet group reported an equivalent decline in wanting and taste liking
  criterion: The paper prints no test of this, and its Results say that liking changed less than wanting
    in each group on each day. The readings are (a) no significant difference between the changes in
    wanting and in liking within the WS-diet group on Day 8, tested as the Rating type effect of a
    repeated-measures ANOVA at alpha 0.05, the form of the paper's other within-group test; and (b)
    a loose restatement of the smaller difference relative to controls, which
    fig1ef-day8-group-difference judges. This claim is judged on (a), the literal sense. Reproduced
    when p > 0.05; not reproduced when p < 0.05. Both mean changes are reported.
- id: prebreakfast-lower-ratings-ws
  statement: Before breakfast, the WS-diet group gave lower wanting, liking and want more ratings than
    controls on both days.
  source: Results, Appetitive control, paragraph 2
  quote: only a main effect of this variable-group, F 1,103 = 5.43, MSE = 2489.02, p = 0.022, d =
    0.46-indicating a general propensity for lower wanting, liking and want more ratings in the
    WS-diet group on both days before breakfast
  statistics:
  - about: main effect of Group on pre-breakfast ratings
    statistic: F(1, 103) = 5.43, MSE = 2489.02, d = 0.46
    p: 0.022
    n: 105 participants (from the degrees of freedom)
  expected:
    quantity: F of the Group main effect on pre-breakfast ratings
    value: 5.43
    tolerance: 0.543
  criterion: The pre-breakfast ratings averaged over foods, in a mixed-design ANOVA with Rating type
    (all three scales) and Day (1, 8) within and Group between. The text says that the pre-breakfast
    data were compared between groups using all three scales and speaks of interactions and of both
    days, which gives this design. Reproduced when the Group effect has p < 0.05 with the WS-diet
    group lower, and F is within tolerance; partially reproduced when only F is out of tolerance.
- id: prebreakfast-no-group-interactions
  statement: The group difference in pre-breakfast ratings did not depend on rating type or day.
  source: Results, Appetitive control, paragraph 2
  quote: This analysis found no interaction effects involving group (all p 's > 0.13)
  statistics:
  - about: every interaction with Group on pre-breakfast ratings
    p: 0.13
    p_relation: ">"
  criterion: A claim of absence, judged on the ANOVA of prebreakfast-lower-ratings-ws at alpha 0.05.
    Reproduced when Rating type by Group, Day by Group and Rating type by Day by Group all have
    p > 0.05; not reproduced when any has p < 0.05. Whether all exceed 0.13 is reported.
- id: energy-covariate-enlarges-effects
  statement: Controlling for energy intake at breakfast increased the size of the key effects on the
    wanting and liking test.
  source: Results, Appetitive control, paragraph 2, last sentence; Discussion, paragraph 3
  quote: as energy intake differed across breakfast, we repeated the main analyses using it as a
    covariate, finding that it enlarged key effect sizes
  criterion: The paper prints no numbers and leaves three details open. Which energy intake is the
    covariate; the readings are (a) Day 1, (b) Day 8, (c) the mean of the two days, and (d) both
    days entered together, with that day's own intake used in every case for the Day 8 test. Which
    analyses are the main ones; the readings are (i) the three-way interactions of
    wl-three-way-interaction and fig1ef-wanting-liking-interaction, and (ii) those and the Day 8
    group difference of fig1ef-day8-group-difference. Which effect size; the paper uses Cohen's d
    without its formula, and d is computed here as 2 * sqrt(df1 * F / df2), which agrees with the
    printed values and orders effects as partial eta squared does. Each analysis is repeated with
    the covariate added as a between-participants covariate. Reproduced when, under one combination
    of readings, every effect named is larger with the covariate than without; not reproduced when
    none is larger under any; partially reproduced otherwise.
  depends_on:
  - wl-three-way-interaction
  - fig1ef-wanting-liking-interaction
  - fig1ef-day8-group-difference
- id: table3-hvlt-day8-retention
  statement: On Day 8, adjusting for Day 1, HVLT delayed retention was lower in the WS-diet group
    (92.0%) than in controls (97.0%).
  source: Results, Neuropsychological testing, paragraph 1; Table 3
  quote: revealed a significant main effect of group, F 1,102 = 4.72, MSE = 138.30, p = 0.032, d = 0.43.
    The WS-diet group had a significantly lower retention score on Day 8 ( M = 92.0% [95%CI,
    88.5–95.4]) than controls ( M = 97.0% [95% CI, 94.2–99.9])
  statistics:
  - about: Day 8 retention, WS-diet against control
    test: bootstrapped univariate ANCOVA, Day 1 score as covariate
    statistic: F(1, 102) = 4.72, MSE = 138.30, d = 0.43
    p: 0.032
    n: 105 participants (from the degrees of freedom)
  - about: Day 8 retention, WS-diet group mean
    ci: {level: 0.95, low: 88.5, high: 95.4, unit: "%"}
  - about: Day 8 retention, control group mean
    ci: {level: 0.95, low: 94.2, high: 99.9, unit: "%"}
  expected:
  - {quantity: "F of the group effect", value: 4.72, tolerance: 0.472}
  - {quantity: "Day 8 retention, WS-diet group", value: 92.0, tolerance: 3.5, unit: "%"}
  - {quantity: "Day 8 retention, control group", value: 97.0, tolerance: 2.9, unit: "%"}
  criterion: ANCOVA of Day 8 per cent retention on Group with Day 1 retention as covariate (Results,
    Neuropsychological testing, paragraph 1), at alpha 0.05. Three details are open. (1) What was
    bootstrapped, and how (the Method, Analysis says only that bootstrapping was used). The readings
    are (a) the F test printed, whose p-value is the one of the F distribution, and (b) a 95%
    bootstrap interval of the group coefficient, resampling participants, by the percentile or the
    bias-corrected and accelerated method; the number of resamples and the seed are a standard
    choice. (2) Whether the means are raw or adjusted for Day 1. Table 3 prints the same values as
    descriptive scores, which supports raw means; adjusted means are the other reading. (3) The
    retention formula, if it has to be computed; the paper cites Attuquayefio et al. [7] for it, and
    the readings are the delayed score over the better of trials 2 and 3, or over trial 3, times
    100. Reproduced when the group effect is significant with the WS-diet group lower, and F and both
    means are within tolerance; partially reproduced when the effect holds but a value does not.
- id: digit-span-day8-same
  statement: Digit span on Day 8, a control test, did not differ between groups.
  source: Results, Neuropsychological testing, paragraph 1
  quote: The same ANCOVA design revealed no difference in digit span score by group on Day 8 (WS-diet M
    = 14.3 [95% CI, 13.4–15.3]; controls M = 14.7 [95% CI, 13.4–16.1])
  statistics:
  - about: Day 8 digit span, WS-diet group mean
    ci: {level: 0.95, low: 13.4, high: 15.3}
  - about: Day 8 digit span, control group mean
    ci: {level: 0.95, low: 13.4, high: 16.1}
  expected:
  - {quantity: "Day 8 digit span score, WS-diet group", value: 14.3, tolerance: 1.0}
  - {quantity: "Day 8 digit span score, control group", value: 14.7, tolerance: 1.4}
  criterion: A claim of absence, judged on the ANCOVA design of table3-hvlt-day8-retention, with Day 8
    digit span as the dependent variable and Day 1 digit span as covariate, at alpha 0.05. The means
    are read as raw or as adjusted for Day 1, as the paper does not say. Reproduced when the group
    effect has p > 0.05 and the means are within tolerance; not reproduced when p < 0.05; partially
    reproduced when only a mean is out of tolerance.
- id: table3-hvlt-day29-retention-same
  statement: At the three-week follow-up (Day 29), HVLT retention no longer differed between groups.
  source: Results, Neuropsychological testing, paragraph 2; Table 3
  quote: We then tested whether Day 29 HVLT retention score differed by group, using the same ANCOVA
    design, but there was now no group effect (WS-diet M = 92.4% [95% CI, 89.4–95.1]; control M =
    94.2% [95% CI, 91.4–96.5])
  statistics:
  - about: Day 29 retention, WS-diet group mean
    ci: {level: 0.95, low: 89.4, high: 95.1, unit: "%"}
  - about: Day 29 retention, control group mean
    ci: {level: 0.95, low: 91.4, high: 96.5, unit: "%"}
  expected:
  - {quantity: "Day 29 retention, WS-diet group", value: 92.4, tolerance: 3.0, unit: "%"}
  - {quantity: "Day 29 retention, control group", value: 94.2, tolerance: 2.8, unit: "%"}
  criterion: A claim of absence, judged on the ANCOVA design of table3-hvlt-day8-retention with Day 29
    retention as the dependent variable and Day 1 retention as covariate, at alpha 0.05, in the
    participants who completed Day 29 (102, Method, Participants). The open details and readings are
    those of that claim. Reproduced when the group effect has p > 0.05 and the means are within
    tolerance; not reproduced when p < 0.05; partially reproduced when only a mean is out of
    tolerance.
- id: digit-span-day29-same
  statement: Digit span on Day 29 did not differ between groups.
  source: Results, Neuropsychological testing, paragraph 2
  quote: The same analysis approach revealed no difference by group in digit span score on Day 29
    (WS-diet M = 14.5 [95% CI, 13.5–15.6]; control M = 14.9 [95% CI, 13.6–16.2])
  statistics:
  - about: Day 29 digit span, WS-diet group mean
    ci: {level: 0.95, low: 13.5, high: 15.6}
  - about: Day 29 digit span, control group mean
    ci: {level: 0.95, low: 13.6, high: 16.2}
  expected:
  - {quantity: "Day 29 digit span score, WS-diet group", value: 14.5, tolerance: 1.1}
  - {quantity: "Day 29 digit span score, control group", value: 14.9, tolerance: 1.3}
  criterion: A claim of absence, judged as digit-span-day8-same is, with Day 29 digit span as the
    dependent variable and Day 1 digit span as covariate, in the participants who completed Day 29.
- id: table3-hvlt-scores
  statement: Both groups learned the HVLT word list over three trials and kept most of it at the delayed
    trial on every test day, with the mean scores of Table 3.
  source: Table 3
  inferred: Read from the rows of Table 3; the text only says that the scores are presented there.
  expected:
  - {quantity: "Day 1 trial 1, WS-diet group", value: 6.4, tolerance: 0.6, unit: words}
  - {quantity: "Day 1 trial 1, control group", value: 6.8, tolerance: 0.5, unit: words}
  - {quantity: "Day 1 trial 2, WS-diet group", value: 9.2, tolerance: 0.5, unit: words}
  - {quantity: "Day 1 trial 2, control group", value: 9.2, tolerance: 0.5, unit: words}
  - {quantity: "Day 1 trial 3, WS-diet group", value: 10.2, tolerance: 0.6, unit: words}
  - {quantity: "Day 1 trial 3, control group", value: 10.2, tolerance: 0.5, unit: words}
  - {quantity: "Day 1 delayed trial, WS-diet group", value: 9.6, tolerance: 0.6, unit: words}
  - {quantity: "Day 1 delayed trial, control group", value: 9.6, tolerance: 0.5, unit: words}
  - {quantity: "Day 1 delayed retention, WS-diet group", value: 93.1, tolerance: 2.6, unit: "%"}
  - {quantity: "Day 1 delayed retention, control group", value: 93.8, tolerance: 2.7, unit: "%"}
  - {quantity: "Day 8 trial 1, WS-diet group", value: 6.3, tolerance: 0.5, unit: words}
  - {quantity: "Day 8 trial 1, control group", value: 6.5, tolerance: 0.4, unit: words}
  - {quantity: "Day 8 trial 2, WS-diet group", value: 8.9, tolerance: 0.5, unit: words}
  - {quantity: "Day 8 trial 2, control group", value: 9.5, tolerance: 0.5, unit: words}
  - {quantity: "Day 8 trial 3, WS-diet group", value: 9.9, tolerance: 0.6, unit: words}
  - {quantity: "Day 8 trial 3, control group", value: 10.3, tolerance: 0.5, unit: words}
  - {quantity: "Day 8 delayed trial, WS-diet group", value: 9.3, tolerance: 0.6, unit: words}
  - {quantity: "Day 8 delayed trial, control group", value: 10.0, tolerance: 0.5, unit: words}
  - {quantity: "Day 29 trial 1, WS-diet group", value: 6.7, tolerance: 0.6, unit: words}
  - {quantity: "Day 29 trial 1, control group", value: 6.7, tolerance: 0.5, unit: words}
  - {quantity: "Day 29 trial 2, WS-diet group", value: 9.4, tolerance: 0.6, unit: words}
  - {quantity: "Day 29 trial 2, control group", value: 9.2, tolerance: 0.5, unit: words}
  - {quantity: "Day 29 trial 3, WS-diet group", value: 10.5, tolerance: 0.5, unit: words}
  - {quantity: "Day 29 trial 3, control group", value: 10.1, tolerance: 0.6, unit: words}
  - {quantity: "Day 29 delayed trial, WS-diet group", value: 9.8, tolerance: 0.6, unit: words}
  - {quantity: "Day 29 delayed trial, control group", value: 9.7, tolerance: 0.6, unit: words}
- id: memory-and-craving-questionnaires-same
  statement: The everyday memory scale and the food craving measure showed no group effects on Day 8 or
    Day 29.
  source: Method, Day 8 and Day 29
  quote: an adapted form of the everyday memory scale ([ 47 ]; referring to just the last week) and a
    food craving measure (as there were no group effects for either of these measures they are not
    further reported) ... again as there were no group effects for either variable these measures are
    not further reported
  criterion: A claim of absence for which the paper names no test and prints no numbers. The
    questionnaires were not given on Day 1, so there is no baseline covariate, and each score is
    compared between groups on each day with an independent t-test, the two-group test the Method,
    Analysis lists, at alpha 0.05. The paper does not say which scores of each measure were tested;
    the total of each is the reading used, and any subscales are shown as a variant. Reproduced when
    no comparison has p < 0.05; not reproduced when any does.
- id: appetitive-control-score
  statement: The appetitive control score changed from Day 1 to Day 8 by 9.5 in the WS-diet group, a
    loss of control, and by -3.5 in controls.
  source: Results, Relationship between HDLM and appetitive control measure, paragraph 1
  quote: The Day 1 score was then subtracted from the Day 8 score, yielding a mean value of 9.5 [95%CI,
    2.1–16.8] in the WS-diet group and −3.5 [95% CI, −11.4–4.4] in controls
  statistics:
  - about: WS-diet group mean
    ci: {level: 0.95, low: 2.1, high: 16.8}
  - about: control group mean
    ci: {level: 0.95, low: -11.4, high: 4.4}
  expected:
  - {quantity: "appetitive control score, WS-diet group", value: 9.5, tolerance: 7.4}
  - {quantity: "appetitive control score, control group", value: -3.5, tolerance: 7.9}
  criterion: For each day, the difference between liking and wanting ratings after breakfast minus that
    before breakfast; then Day 8 minus Day 1 (same paragraph). The direction of the first difference
    is open. The readings are (a) liking minus wanting, the order of the words, and (b) wanting minus
    liking. Wanting falls more than liking across breakfast, and less so after the WS diet (Figure 1
    legend), so by the paper's own account (a) gives a negative WS-diet value and only (b) gives the
    printed positive one. Reproduced when, under one reading, both group means are within tolerance
    and the WS-diet mean is positive and the control mean negative. The 95% intervals are reported
    beside the printed ones.
- id: hvlt-appetitive-correlation-all
  statement: Over all participants, a larger fall in HVLT retention from Day 1 to Day 8 went with a
    larger loss of appetitive control (Spearman's rho 0.25).
  source: Results, Relationship between HDLM and appetitive control measure, paragraph 2
  quote: A larger reduction in HVLT score across the study was associated with a reduced effect of state
    on wanting and liking ratings, ρ [105] = 0.25, p = 0.01, d = 0.52
  statistics:
  - test: Spearman's rho
    statistic: rho [105] = 0.25, d = 0.52
    p: 0.01
    n: 105 participants
  expected:
    quantity: Spearman's rho, all participants, signed so that positive is the stated direction
    value: 0.25
    tolerance: 0.025
  criterion: Spearman's rho between the score of appetitive-control-score and the change in HVLT delayed
    retention between Day 1 and Day 8 (Figure 2 legend fixes the days). The paper does not state the
    direction of either difference, so only the sign of rho is open. The coefficient is given the
    sign that makes it positive when a larger fall in retention goes with a smaller wanting against
    liking effect of state, which is the finding in words. Reproduced when it is within tolerance and
    has p < 0.05; partially reproduced when p < 0.05 in this direction but the value is out of
    tolerance.
  depends_on:
  - appetitive-control-score
- id: fig2b-correlation-ws-group
  statement: In the WS-diet group, the fall in HVLT retention was strongly correlated with the loss of
    appetitive control (Spearman's rho 0.46).
  source: Results, Relationship between HDLM and appetitive control measure, paragraph 2; Figure 2b
  quote: As this relationship should only be evident in the WS-diet group, we tested for it there (
    figure 2 ), where it was significant, ρ [54] = 0.46, p < 0.001, d = 1.01
  statistics:
  - test: Spearman's rho
    statistic: rho [54] = 0.46, d = 1.01
    p: 0.001
    p_relation: "<"
    n: 54 WS-diet participants
  expected:
    quantity: Spearman's rho, WS-diet group, signed so that positive is the stated direction
    value: 0.46
    tolerance: 0.046
  criterion: As hvlt-appetitive-correlation-all, in the WS-diet group alone. Reproduced when rho is
    within tolerance and has p < 0.05; partially reproduced when p < 0.05 in the stated direction but
    the value is out of tolerance. Whether p < 0.001 is reported.
  depends_on:
  - appetitive-control-score
- id: fig2a-no-correlation-controls
  statement: In controls, the change in HVLT retention was not related to the change in appetitive
    control (Spearman's rho 0.01).
  source: Results, Relationship between HDLM and appetitive control measure, paragraph 2; Figure 2a
  quote: There was no relationship in controls ( ρ = 0.01; figure 2 )
  criterion: A claim of absence, judged on the paper's test, Spearman's rho as in
    hvlt-appetitive-correlation-all, in the control group alone at alpha 0.05. Reproduced when
    p > 0.05; not reproduced when p < 0.05. The coefficient is reported against the printed 0.01,
    for which a tolerance of 10% would have no meaning.
  depends_on:
  - appetitive-control-score
- id: correlations-differ-between-groups
  statement: The correlation between HVLT change and appetitive control change was reliably stronger in
    the WS-diet group than in controls.
  source: Results, Relationship between HDLM and appetitive control measure, paragraph 2
  quote: The difference in correlations between groups was reliable, Z = 2.35, p < 0.02, d = 0.47
  statistics:
  - about: rho in the WS-diet group against rho in controls
    statistic: Z = 2.35, d = 0.47
    p: 0.02
    p_relation: "<"
    n: 54 WS-diet and 51 control participants
  expected:
    quantity: Z of the difference between the two correlations
    value: 2.35
    tolerance: 0.235
  criterion: The coefficients of fig2b-correlation-ws-group and fig2a-no-correlation-controls, compared
    with a Z test for two independent correlations. The paper does not name its form. The readings
    both use Fisher's transformation, with the variance of each coefficient as (a) 1/(n - 3), or (b)
    1.06/(n - 3), the usual form for Spearman coefficients; p is two-sided, which is what the printed
    Z and p imply. Reproduced when, under one reading, Z is within tolerance and p < 0.05 with the
    WS-diet correlation higher; partially reproduced when p < 0.05 in this direction but Z is out of
    tolerance.
  depends_on:
  - fig2b-correlation-ws-group
  - fig2a-no-correlation-controls
EOF
python tools/claims_check.py claims/stevenson-2020.yaml paper/10.1098-rsos.191338.txt
python - <<'EOF'
import yaml,re
d=yaml.safe_load(open('claims/stevenson-2020.yaml'));c=d['claims']
print(len(c),{k:sum(k in x for x in c) for k in('quote','inferred','statistics','expected','criterion')})
print(sum(len(x.get('statistics',[])) for x in c), len({x['id'] for x in c}))
ids={x['id'] for x in c};print([e for x in c for e in x.get('depends_on',[]) if e not in ids])
t=open('claims/stevenson-2020.yaml').read();print('—' in t, re.findall(r'\brather\b',t,re.I))
EOF
git status --short | head
```

Result: not kept, because it reads the paper's text.

**Agent**

I've written `claims/stevenson-2020.yaml`. The checker reports 0 problems, covering the schema, all quotes and all p and CI values.

**Text read**
- I read the open-access full text (PMC7062097, JATS flattened, served by Europe PMC), including the Method, Results, Tables 1 to 3 and figure legends.
- No PDF was supplied, so I did not see the figures. No claim rests on a value read from one.
- The "Experimental data" supplement (an Excel file) is the deposited dataset itself, so I did not open it. The text file ends with a note giving its size and about its first 24 column names, which I did see. No criterion uses that note, and the file's opening comment says so.
- The paper links no analysis code and names no statistics software.

**Counts**

There are 38 claims, all findings.

| Field | Claims |
|---|---|
| Quote | 36 |
| Inferred (Tables 2 and 3 only) | 2 |
| Statistics (34 entries) | 24 |
| Expected values | 25 |
| Criterion | 36 |

The two claims without a criterion, compliance and the Table 3 scores, are settled by their expected values.

**Details left open, with the readings named**
- **Sums of squares:** type III or type II. This matters only for effects that do not involve Group.
- **HVLT bootstrap:** the printed F test, or a bootstrap interval of the group coefficient (percentile or bias-corrected and accelerated).
- **HVLT and digit span means:** raw or adjusted for Day 1.
- **HVLT per cent retention:** the paper only cites an earlier study for the formula. The readings are delayed score over the better of trials 2 and 3, or over trial 3.
- **Appetitive control score:** liking minus wanting, or wanting minus liking. The wording suggests the first, but only the second gives the printed signs. The sign of rho is open for the same reason.
- **Energy covariate:** Day 1, Day 8, their mean, or both, and which analyses count as the "main" ones. The formula for d is also unstated. I used one that matches the printed values.
- **Z test between correlations:** variance 1/(n-3) or 1.06/(n-3).
- **Diary t-tests:** pooled or Welch.
- **"Around 0.7 s.d." below the norm:** whole sample or each group.
- **Mood ratings:** ANOVA on change scores or on the ratings themselves.
- **Weight, height and waist across days:** Days 1, 8 and 29, or Days 1 and 8.
- **"Equivalent decline" in the WS-diet group (Discussion):** no test is given, and the Results appear to say the opposite. It is judged on the literal sense.
- **Tests not named:** several other findings have no named test. For these I used one from the paper's Analysis list or its closest printed test, except the Table 1 gender counts, which use a chi-squared test as a standard choice.

**Missing or inconsistent in the paper**
- The "Reviewer comments" supplement was not supplied. No result rests on it.
- There are no numbers for the energy covariate, mood, questionnaire or across-day body measure findings.
- The breakfast energy sentence reports a group difference and also lists group among the absent effects. I followed the p-value and Table 2.
- The CI for control-group activity in Table 1 looks like a misprint.

## End of run

9 turns, 4 minutes, $1.26 at API prices, result: success.
