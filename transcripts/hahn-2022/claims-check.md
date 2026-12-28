# hahn-2022 · claims-check · run 50858705974

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper/; cat claims/hahn-2022.yaml; sed -n '/Reader/,/^## /p' docs/protocol.md | head -80
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python tools/claims_check.py claims/hahn-2022.yaml paper/10.7554-elife.66761.txt; wc -l claims/hahn-2022.yaml paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '/Reader/,$p' docs/protocol.md | head -150
```

```
it against the paper. Readers never see the dataset's data.
- The **author** tests the claims on the dataset. It reads the paper to
  understand the claims, but the claims file binds it: it cannot change a
  claim's statement, expected values or criterion. A method detail the file
  lacks it takes from the paper, citing the passage, and it asks a reader
  only when it believes the file misreads the paper.
- The **verifier** checks the author's work and must not be the author.

So every claim, the values it must match and how it is judged are fixed from
the paper before anyone analyses the data, and every method the analysis uses
comes from the paper. Where the paper leaves a method open, the choice made is
stated as an assumption, and the outcome is marked as resting on it.

Reader runs are made with the [Paper run](../.github/workflows/papers.yml)
workflow (roles `claims`, `claims-check` and `answer`), the only runs that
write the claims file. The other runs are made with the
[Agent run](../.github/workflows/attempt.yml) workflow, one role at a time:
`author`, `author-answers` when a reader answered a question on the claims
file, `verifier-1`, `author-revise-1`, `verifier-2`, `author-revise-2`, and,
when the last of these proposes changes of outcome, `verifier-3` and `author-revise-3`. Each run's
[... 129 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/^### 4/,/^## Author/p' docs/protocol.md | head -120
```

```
### 4. Data from outside the paper's own recordings

Say, for each claim, what data the paper's test uses (`data`, above). When the
paper relies on outside data (a model, a reference dataset, measurements of
the same cells made by another method), or deposited part of its data in
another archive, name it and where it is, as the paper gives it. The author
pins it and decides whether it can be used (author, step 4).

### 5. Check

A second reader, in a separate run, checks the claims file against the paper:
that each statement says what the paper says, no more and no less; that each
quote is word for word (the quote checker, `tools/claims_check.py`, does this
mechanically); that each source points at the place; that the statistics are
the paper's and are results, not thresholds; that every part of every
criterion's method is taken from the paper or its code, as cited; and that the
paper's main findings each have a claim. The checker corrects what it can
show is wrong, and records each change, with its reason, under `checks` at
the end of the file. A claims file is ready for an attempt when its last check
says so.
[... 100 more lines not kept]
```

**Agent**

Now read the claims file and the paper.

**Agent calls Read**

```json
{
 "file_path": "claims/hahn-2022.yaml"
}
```

```
1	# Claims for Hahn, Bothe, Heib, Schabus, Helfrich & Hoedlmoser (2022), eLife 11:e66761,
2	# "Slow oscillation-spindle coupling strength predicts real-life gross-motor learning in
3	# adolescents and adults", doi:10.7554/elife.66761, on Dryad doi:10.5061/dryad.qfttdz0gh.
4	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-21,
5	# protocol as stated in docs/protocol.md (Reader), version pilot-20.
6	#
7	# Text read: the version of record as served by Europe PMC (PMC8860438, open access JATS,
8	# flattened to paper/10.7554-elife.66761.txt): main text, Materials and methods, the legends of
9	# Figures 1 to 3 and of Figure 2-figure supplement 1 and Figure 3-figure supplements 1 to 4, and
10	# Supplementary file 1 (elife-66761-supp1.docx, Tables 1 to 8, flattened into the same text). No
11	# PDF was supplied, so the figures were not seen. The three display equations of "Parameterizing
12	# juggling performance" (slope, intercept, task proficiency) were lost in extraction; the
13	# sentences around them and the Figure 2C legend fix them as an ordinary least-squares line over
14	# the blocks of a test, with task proficiency its value at x = 1.
15	#
16	# Code: the paper links no repository. Its Data availability says the "preprocessed data and
17	# scripts to replicate the main conclusions and figures" are in the Dryad dataset itself. Readers
18	# do not open the dataset's files, so these scripts were not read; no criterion below rests on
19	# them. The author may read them and, where they settle a detail named open here, say so.
20	# Software named (Key resources table, Data analyses): FieldTrip 20161016, EEGLAB 13_4_4b,
[... 876 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.66761.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.66761.txt",
 "offset": 116,
 "limit": 110
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.66761.txt",
 "offset": 226,
 "limit": 120
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Grep**

```json
{
 "pattern": "^(## |Table|Supplementary)",
 "path": "paper/10.7554-elife.66761.txt",
 "output_mode": "content",
 "offset": 20
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd paper; sed -n '349,366p;372,1306p' 10.7554-elife.66761.txt | paste -sd'|' | sed 's/||/\n/g' | head -400
```

```
## Ethics
The study protocol was conducted in accordance with the Declaration of Helsinki and approved by the ethics committee of the University of Salzburg (EK-435 GZ:16/2014). Participants and their legal custodian provided written informed consent before entering the study.
## Additional files
Supplemental statistical data, analyses and sleep architecture.
## Supplemental statistical data, analyses and sleep architecture.
## Data availability
The behavioral and electrophysiological preprocessed data and scripts to replicate the main conclusions and figures of the paper are available at https://doi.org/10.5061/dryad.qfttdz0gh .
The following dataset was generated:
Hahn MA, Bothe K, Heib DPJ, Schabus M, Helfrich RF, Hoedlmoser K. 2021. Slow oscillation-spindle coupling strength predicts real-life gross-motor learning in adolescents and adults. Dryad Digital Repository.
Table 1 related to Figure 1. Sleep architecture (mean ± standard deviation) for the adaptation and learning night collapsed across both age groups. Nights were compared using paired t-tests|All|Adaptation night|Learning night|p-value|Time in bed (min)|507.292|±|29.981|507.453|±|29.280|0.929|Total sleep time (min)|471.283|±|40.029|483.915|±|29.737|0.001|Sleep onset latency to NREM2 (min)|23.387|±|19.042|19.585|±|14.034|0.089|Sleep efficiency (%)|92.935|±|5.095|95.524|±|2.802|<0.001|NREM1 (min)|41.849|±|30.899|34.877|±|24.615|0.004|NREM1 (%)|9.240|±|7.279|7.442|±|5.564|0.001|NREM2 (min)|153.698|±|49.949|156.972|±|54.46|0.386|NREM2 (%)|33.100|±|11.622|32.936|±|12.429|0.826|NREM3 (min)|212.717|±|98.675|220.802|±|99.815|0.086|NREM3 (%)|44.163|±|18.537|44.829|±|18.604|0.452|REM (min)|63.019|±|21.108|71.264|±|24.536|0.007|REM (%)|13.498|±|4.587|14.793|±|5.168|0.033|Wake after sleep onset (min)|17.377|±|16.294|8.689|±|6.708|<0.001
Table 2 related to Figure 1. Summary of sleep architecture and SO/spindle event descriptive measures (at electrode C4) of adolescents and adults across the whole sample (mean ± sta
[... 31 more lines not kept]
```

**Agent**

Checker passes. Now my review findings; I'll make the edits.

**Agent calls Bash**

```bash
cd .. && python - <<'EOF'
import re
p='claims/hahn-2022.yaml'
s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a)
    s=s.replace(a,b)

# opening comment: sums of squares
rep("""#   is not stated.
# - The sleep architecture""","""#   is not stated.
# - The type of sums of squares of the learning-curve and task-proficiency ANOVAs (Figure 2D, E;
#   Supplementary file 1, Tables 3 and 4) is not named. The four between groups are unbalanced
#   (17, 11, 25, 16), so the between-group terms, and the performance test by group terms, can
#   differ; readings type III (SPSS default) or type II.
# - The sleep architecture""")

# proficiency-matches-first-block
rep("""  - quantity: Spearman rho, test 1
    value: 0.98
    tolerance: 0.02
  - quantity: Spearman rho, test 2
    value: 0.97
    tolerance: 0.03
  criterion: Task proficiency as fixed in the opening comment, against the cascades of block 1 of
    the same test, Spearman correlation. The tolerance is capped at the distance to 1, as rho
    cannot exceed 1. The sample is not stated; readings (a) all 69 participants, (b) the 67 with
    an ANOVA entry in Figure 2D and E. Reproduced when under one reading both rho are within
    tolerance with p < 0.001.""","""  - quantity: Spearman rho, test 1
    value: 0.98
    tolerance: 0.098
  - quantity: Spearman rho, test 2
    value: 0.97
    tolerance: 0.097
  criterion: Task proficiency as fixed in the opening comment, against the cascades of block 1 of
    the same test, Spearman correlation. Tolerances are 10% of the reported values; rho cannot
    exceed 1, so only the lower side binds. The sample is not stated; all 69 participants did
    tests 1 and 2 (the error df of 65 of Supplementary file 1, Tables 3 and 4, with four groups,
    gives 69), and that is the reading used. Reproduced when both rho are within tolerance with
    p < 0.001.""")

# fig2d criterion
rep("""    retention interval). Reproduced when the interaction has p < 0.05 and the sleep-first group's
    post minus pre change in slope is larger than the wake-first group's.""","""    retention interval), 69 participants (error df 65). The type of sums of squares is open
    (opening comment); both readings are run. The direction can be read as (a) the sleep-first
    group's post minus pre change in slope larger than the wake-first group's (the Results), or
    (b) the sleep-first group's slope after the first retention interval above the wake-first
    group's (Figure 2D legend). Reproduced when the interaction has p < 0.05 and the direction
    holds under (a) or (b).""")

# table5
rep("""  source: Results, Behavioral results, paragraph 3; Supplementary file 1, Table 5A
""","""  source: Results, Behavioral results, paragraph 3; Supplementary file 1, Table 5A and B
""")
rep("""    n: 69 subjects, all performance tests
  - about: age group (adult), learning curve, all performance tests
    test: linear mixed model
    statistic: Beta = -0.991, t(202) = -2.043
    p: 0.042
    ci:
      level: 0.95
      low: -1.948
      high: -0.035
  expected:""","""    n: 69 subjects, all performance tests
  - about: time of day (evening), learning curve, first performance test only
    test: linear mixed model
    statistic: Beta = -1.294, t(66) = -2.251
    p: 0.028
    ci:
      level: 0.95
      low: -2.442
      high: -0.146
    n: 69 subjects, first performance test
  expected:""")
rep("""    value: -1.129
    tolerance: 0.772
  criterion: Model learning curve ~ age group + time of day + (1|subject) over all performance
    tests, maximum likelihood, reference coding with adolescents and morning as reference
    (Supplementary file 1, Table 5 note). The tolerance is half the width of the reported 95%
    interval. Reproduced when the evening coefficient is negative with p < 0.05 and within
    tolerance.""","""    value: -1.129
    tolerance: 0.772
  - quantity: time of day (evening) coefficient on learning curve, first performance test
    value: -1.294
    tolerance: 1.148
  criterion: Model learning curve ~ age group + time of day + (1|subject), maximum likelihood,
    reference coding with adolescents and morning as reference (Supplementary file 1, Table 5
    note), (A) over all performance tests and (B) on the first performance test only, the two
    models the Results cite. Tolerances are half the widths of the reported 95% intervals.
    Reproduced when in both models the evening coefficient is negative with p < 0.05 and within
    tolerance.""")

# pvt
rep("""    statistic: Beta = -1.107, t(202) = -0.238
    p: 0.812
  criterion:""","""    statistic: Beta = -1.107, t(202) = -0.238
    p: 0.812
  - about: time of day (evening), PVT mean reaction time, first test only
    test: linear mixed model
    statistic: Beta = 9.622, t(66) = 0.951
    p: 0.345
  criterion:""")
rep("""    69 participants. (2) Linear mixed model PVT ~ age group + time of day + (1|subject) over all
    tests. Reproduced when the group, test and interaction effects of (1) and the time-of-day
    effect of (2) all have p >= 0.05; not reproduced when any is below.""","""    69 participants. (2) Linear mixed model PVT ~ age group + time of day + (1|subject) over all
    tests and on the first test only (Supplementary file 1, Table 5E and F). Reproduced when the
    group, test and interaction effects of (1) and the time-of-day effects of (2) all have p >=
    0.05; not reproduced when any is below.""")
rep("""  source: Results, Behavioral results, paragraph 3; Figure 2-figure supplement 1C; Supplementary
    file 1, Table 5E
""","""  source: Results, Behavioral results, paragraph 3; Figure 2-figure supplement 1C; Supplementary
    file 1, Table 5E and F
""")

# table6 p
rep("""    statistic: Beta = 0.172, t(202) = 0.268
    ci:""","""    statistic: Beta = 0.172, t(202) = 0.268
    p: 0.789
    ci:""")

# fig2f outlier readings
rep("""    within tolerance with p < 0.001. The outlier rule of Figure 2-figure supplement 1D is not
    stated; that panel is not tested beyond reporting rho after removing points beyond 3 scaled
    median absolute deviations from the median, a standard choice named as an assumption.""","""    within tolerance with p < 0.001. The outlier rule of Figure 2-figure supplement 1D is not
    stated and that panel prints no value; rho after outlier removal is reported under the three
    readings of fig3s2fg-outlier-removal, and the notes say whether it stays negative with p <
    0.05.""")

# fig3s1a
rep("""    0.1 to 20 Hz with the settings of Statistical analyses. Reproduced when a cluster with
    adolescents higher has p < 0.001 for each of power and fractal component; the d values are
    compared with tolerance as secondary.""","""    0.1 to 20 Hz with the settings of Statistical analyses. Reproduced when a cluster with
    adolescents higher has p < 0.001 for each of power and fractal component, and the power
    cluster spans the tested range ("across the whole tested frequency range"); the d values are
    compared with tolerance as secondary.""")

# fig3a
rep("""    C3, Cz, C4, P3, Pz, P4 exceeds that over F3, Fz, F4 and O1, O2. The grouping of electrodes is
    a reading of "frontal" and "centroparietal", the only one the 10-20 montage allows.""","""    C3, Cz, C4, P3, Pz, P4 exceeds that over F3, Fz, F4 and O1, O2. The paper gives no grouping
    and no comparison; this grouping is a reading of "frontal" and "centroparietal", an
    assumption, and the electrode means are reported so that other groupings can be read off.""")

# fig3s1c
rep("""    value: 0.96
    tolerance: 0.04
  - quantity: partial eta squared, age group""","""    value: 0.96
    tolerance: 0.096
  - quantity: partial eta squared, age group""")
rep("""  criterion: Co-occurrence rate per subject and stage as the share of spindles with an SO in the
    2.5-s window (readings +-2.5 s or +-1.25 s, opening comment). ANOVA with between factor age
    group and repeated factor stage. The electrode is not stated for the ANOVA; Table 2 gives C4.
    Readings (a) C4, (b) the mean over electrodes. Tolerances on the percentages are the SDs of
    Table 2; the eta squared for stage is capped at 1. Reproduced when under one reading both
    effects have p <= 0.001 in the stated direction.""","""  criterion: Co-occurrence rate per subject and stage as the share of spindles with an SO in the
    2.5-s window (readings +-2.5 s or +-1.25 s, opening comment). The paper does not define the
    denominator; spindles is the reading Table 2 supports (its co-occurrence counts over spindle
    counts give about 46% and 52%, over SO counts about 46% and 41%, against 47.4% and 53.7%).
    The stage of Table 2's percentages is not stated; NREM3 is read from its NREM3-epoch
    densities. ANOVA with between factor age group and repeated factor stage. The electrode is
    not stated for the ANOVA; Table 2 gives C4. Readings (a) C4, (b) the mean over electrodes.
    Tolerances on the percentages are the SDs of Table 2 and on eta squared 10%; eta squared
    cannot exceed 1. Reproduced when under one reading the stage effect has p < 0.001 (the
    reported bound) and the age effect p < 0.05 (the paper reports p = 0.001 as a value, not a
    bound), both in the stated direction.""")

# fig3b
rep("""    3-figure supplement 1 uses Cz as representative and Figure 3C shows C4; readings Cz or C4.
    Reproduced when under one reading no cluster covers the spindle peak (0 s) and clusters with
    p < 0.05 fall within 0.2 s of the two reported windows with the reported signs of d.""","""    3-figure supplement 1 uses Cz as representative and Figure 3C shows C4; readings Cz or C4.
    Adolescents (both groups) against adult sleep-first (Methods, Participants). Reproduced when
    under one reading no cluster covers the spindle peak (0 s) and a cluster with p < 0.05
    overlaps each reported window with the reported sign of d; the cluster edges and d values are
    reported against the paper's.""")

# partial age
rep("""    Age in years as the covariate; PVT as the mean reaction time""","""    The age covariate is not defined ("independence of age differences"); readings age in years
    or age group. PVT as the mean reaction time""")

# fig3s4b electrode
rep("""  criterion: No value is printed. Per subject at C4, coupling strength""","""  criterion: No value is printed. The electrode of panel B is not stated; readings C4 (the
    electrode of panel A) or each electrode. Per subject, coupling strength""")

# table1 thresholds
rep("""    table gives. Reproduced when the learning night is higher in total sleep time (p <= 0.001),
    sleep efficiency (p < 0.001) and REM minutes (p < 0.01), and lower in NREM1 minutes (p <
    0.01) and wake after sleep onset (p < 0.001).""","""    table gives. Reproduced when the learning night is higher in total sleep time, sleep
    efficiency and REM minutes, and lower in NREM1 minutes and wake after sleep onset, each with
    p < 0.05 (the table reports 0.001, < 0.001, 0.007, 0.004 and < 0.001; exact values are
    not bounds), and the means are within tolerance.""")
open(p,'w').write(s)
EOF
```

```
(Bash completed with no output)
```

**Agent**

Now the checks entry.

**Agent calls Bash**

```bash
cat >> claims/hahn-2022.yaml <<'EOF'
checks:
- date: 2026-12-21
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - Opening comment, named as open the type of sums of squares of the ANOVAs of Figure 2D and E, which can change the between-group terms with four unbalanced groups; readings type III or type II.
  - proficiency-matches-first-block, tolerances 0.02 and 0.03 raised to 10% (0.098, 0.097); capping a symmetric tolerance at the distance to 1 also narrowed the lower side, which nothing in the paper supports.
  - proficiency-matches-first-block, dropped the reading of 67 participants; the error df of 65 in Supplementary file 1, Tables 3 and 4, with four groups gives 69, all of whom did tests 1 and 2.
  - fig2d-learning-curve-steeper-after-sleep, added the Figure 2D legend's reading of the direction (post-interval slope higher in the sleep-first group) beside the change reading, and pointed to the open sums of squares type.
  - table5-morning-steeper-learning-curve, removed the age group statistic (not the finding) and added Table 5B (first test only, Beta -1.294, CI -2.442 to -0.146, p 0.028), which the Results cite with 5A; criterion and expected values extended to it.
  - pvt-no-circadian-effect, added Table 5F (first test only, p 0.345), which the Results cite with 5E, to the statistics and the absence criterion.
  - table6-time-of-day-and-sleep, added the reported p = 0.789 for sleep after learning on the learning curve (Results, paragraph 3).
  - fig2f-proficiency-vs-learning-curve, the outlier part now uses the three readings of fig3s2fg-outlier-removal in place of a single rule of its own.
  - fig3s1a-power-higher-adolescents, criterion now also requires the power cluster to span the tested range, as the statement and the Results ("across the whole tested frequency range") say.
  - fig3a-topography, removed the claim that the electrode grouping is the only one the montage allows; it is a reading, named as an assumption.
  - fig3s1c-cooccurrence, eta squared tolerance 0.04 raised to 10% (0.096) for the same reason as above; age effect judged at p < 0.05 since p = 0.001 is a reported value, not a bound; named the co-occurrence denominator and the stage of Table 2 as open, with the reading Table 2's counts support.
  - fig3b-spindle-locked-amplitude, replaced the 0.2-s window tolerance, which the paper does not give, by overlap of a significant cluster with each reported window; named the group comparison (adolescents against adult sleep-first).
  - partial-age-and-pvt, named the age covariate as open (age in years or age group); the paper says only "age differences".
  - fig3s4b-coupling-not-event-number, named the electrode of panel B as open (C4 or each electrode); the legend does not give it.
  - table1-learning-night-architecture, replaced per-measure p thresholds copied from exact table values (p <= 0.001, p < 0.01) by p < 0.05, and added the check of means within tolerance that the expected values imply.
  - Open, the paper's code is said to be in the Dryad dataset, which readers do not open; it may settle the sphericity correction, the sums of squares type, the neighbourhood, filters, the co-occurrence window, outlier rules and covariates named open here.
  - Open, Table 6B prints p = 0.011 for t(202) = 2.252, which gives about 0.025; the claim reports the computed p against both.
  - Open, the figures were not seen (no PDF), so the cluster extents of Figure 3D and the covariate lists of Figure 3-figure supplements 3 and 4A rest on the text and Table 7.
EOF
python tools/claims_check.py claims/hahn-2022.yaml paper/10.7554-elife.66761.txt; grep -n '—\|rather' claims/hahn-2022.yaml | grep -v quote | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '/^checks:/,$p' claims/hahn-2022.yaml | grep -n '^  - .*: ' ; git diff --stat
```

```
claims/hahn-2022.yaml | 135 +++++++++++++++++++++++++++++++++++---------------
 1 file changed, 96 insertions(+), 39 deletions(-)
```

**Agent**

I checked `claims/hahn-2022.yaml` against the paper and corrected it, and the file is ready for an attempt.

**Checker result** (after my edits): `claims/hahn-2022.yaml: 32 claims, 30 quotes, 60 statistical values, 0 problems`. Before the edits it was the same with 58 statistical values.

**Changes, by claim** (each is also listed under `checks`):
- **Opening comment**: the paper doesn't say which type of sums of squares its Figure 2D and 2E ANOVAs used. The four groups are unequal in size, so the type can change the results. I added this as an open detail, with type III and type II as the readings.
- **proficiency-matches-first-block**: the tolerances had been capped at the distance to 1, which also narrowed the lower side. They are now 10% (0.098 and 0.097). I removed the reading of a 67-person sample: the error df of 65 with four groups gives 69 participants.
- **fig2d-learning-curve-steeper-after-sleep**: added the direction as the Figure 2D legend states it, next to the change-score reading. It now points to the open sums-of-squares type.
- **table5-morning-steeper-learning-curve**: removed the age-group statistic, since it is not the finding. Added Table 5B (first test only), which the Results cite alongside 5A, to the statistics, expected values and criterion.
- **pvt-no-circadian-effect**: added Table 5F, which the Results also cite.
- **table6-time-of-day-and-sleep**: added the missing reported p = 0.789.
- **fig2f-proficiency-vs-learning-curve**: the outlier part now uses the same three readings as fig3s2fg instead of a single rule of its own.
- **fig3s1a-power-higher-adolescents**: the criterion now requires the power cluster to cover the whole tested range, as the paper says it does.
- **fig3a-topography**: the electrode grouping is now presented as an assumption, not as the only grouping possible.
- **fig3s1c-cooccurrence**:
  - The eta squared tolerance is now 10% (0.096).
  - The age effect is judged at p < 0.05, because the paper's p = 0.001 is a reported value, not a cutoff.
  - The co-occurrence denominator and the sleep stage of Table 2 are named as open. Table 2's counts support spindles as the denominator.
- **fig3b-spindle-locked-amplitude**: dropped the 0.2-s window tolerance, which the paper doesn't give. The test is now that a significant cluster overlaps each reported window. Added which groups are compared.
- **partial-age-and-pvt**: the age covariate is open (age in years or age group).
- **fig3s4b-coupling-not-event-number**: the electrode is open (C4 or each electrode).
- **table1-learning-night-architecture**: the p thresholds had been copied from the table's exact values; they are now p < 0.05. Added the check that means fall within tolerance.

**Still open:**
- The authors' scripts are in the Dryad dataset, which readers don't open. They may settle the details named open: the sphericity correction, sums-of-squares type, electrode neighbourhood, filters, co-occurrence window, outlier rule and covariates.
- Table 6B prints p = 0.011 for t(202) = 2.252, which gives about 0.025. The attempt reports its computed p against both.
- No PDF was supplied, so the figures were not seen. Figure 3D's cluster extent and the covariate lists of Figure 3, supplements 3 and 4A rest on the text and Table 7.

Every main finding has a claim, and all claims come from this paper. Nothing is committed.

## End of run

14 turns, 2 minutes, $1.18 at API prices, result: success.
