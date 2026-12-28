# patoz-2023 · claims · run 52148277937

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
ls -la paper claims tools; wc paper/*.txt; cat tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; ls papers/datasets/patoz-2023.yaml && cat papers/datasets/patoz-2023.yaml; grep -l "gaitpdb" -r claims papers/datasets | head; wc -l tools/claims_check.py; ls tools | head -80
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -60 tools/claims_check.py; f=$(ls paper/*.txt | head -1); wc -L "$f"
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.3389-fnins.2023.1119390.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; cat papers/keys.yaml | grep -n -A6 patoz
```

```
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "Claims proposed for one target (a dataset and one of its papers)",
  "description": "Draft. To be revised after the pilot.",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "paper",
    "claims"
  ],
  "properties": {
    "schema_version": {
      "const": 2
    },
    "dataset": {
      "description": "Before the cutover to paper-first records, the dataset a per-dataset claims file was read for. A paper's own claims file (claims/<paper>.yaml) leaves it out.",
      "type": "object",
      "additionalProperties": false,
      "required": [
[... 340 more lines not kept]
```

**Agent**

The text dropped Equation 1, the symmetry index, which several claims rest on. I'll look for it in the paper's own open access version, and check whether that version lists a supplement or code.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/p && cd $TMPDIR/p && curl -sS -m 60 -o a.xml -w "%{http_code}\n" https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10160620/fullTextXML; ls -l; grep -o '<disp-formula.*</disp-formula>' a.xml | head -c 4000; echo; grep -oiE '<supplementary-material.{0,300}|github.{0,80}' a.xml | head
```

**Agent calls ToolSearch**

```json
{
 "query": "select:WebFetch"
}
```

Result: the fetched text is not kept.

Result: no output.

**Agent**

Equation 1 is recovered from the paper's own XML, which lists no supplement or analysis code. I'm writing the claims file now.

**Agent calls Bash**

```bash
cat > claims/patoz-2023.yaml <<'EOF'
# Claims for Patoz et al. (2023), "Isolating the speed factor is crucial in gait analysis for
# Parkinson's disease", Frontiers in Neuroscience, doi:10.3389/fnins.2023.1119390.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read: the full text as served by PubMed Central (PMC10160620, open access JATS, flattened),
# with main text, Methods, Tables 1 to 5 and figure legends. The flattened text lost Equation 1
# (the symmetry index); it was read from the JATS of the same article at Europe PMC. That JATS lists
# no supplementary material. The figures' images were not read. The paper links to no analysis
# code; it names only general software (spm1D v0.4.6, Python v3.7.4, Jamovi v1.6.23).
# The reader has not seen the dataset's data or files.
#
# Data the paper used: PhysioNet gaitpdb 1.0.0 (the version it cites), 93 people with Parkinson's
# disease (PD) and 73 controls, from three earlier studies (Yogev 2005, Hausdorff 2007,
# Frenkel-Toledo 2005b). Free walking for 2 min or 100 m along a 25 m level corridor, eight pressure
# sensors under each shoe, vertical ground reaction force at 100 Hz. Participant variables used are
# sex, age, height, body mass, walking speed, Hoehn-Yahr scale, unified PD rating scale (UPDRS) and
# timed up and go test. The analysis is of 54 PD and 39 controls who walked at 1.0 to 1.3 m/s.
#
# PROCESSING shared by the claims on gait variables (Materials and methods, sections named):
#  P1 Data processing. Fz of a foot is the sum of its eight sensors; values below 20 N are set to
#     zero; then a fourth-order Butterworth low-pass at 15 Hz. Fz,tot is the sum of the two feet.
#  P2 Data processing. The first 5 s are discarded and the turns at both ends of the corridor,
#     identified by hand, are removed, leaving 73 +/- 14 strides per subject.
#  P3 Temporal variables. Foot-strike and toe-off are crossings of 20 N by Fz, per foot. Stride is
#     foot-strike to next foot-strike of the same foot; stance is foot-strike to toe-off of the
#     same foot; single support is toe-off to foot-strike of the contralateral foot; double support
#     is foot-strike of one foot to toe-off of the contralateral foot. Each but stride time is also
#     given as a percentage of stride time.
#  P4 Force related variables. First and second peak of Fz (Fz,peak1, Fz,peak2), the peak of Fz,tot
#     (Fz,tot,peak), their times after the previous foot-strike; the first local maximum of Fz after
#     foot-strike of the front foot (Fz,peak front), the last local maximum of Fz before toe-off of
#     the back foot (Fz,peak back), their difference (delta Fz) and the time between them (gait
#     weight transfer). Forces are divided by body weight.
#  P5 Symmetry index, Eq. 1. SI = |XR - XL| / (0.5 (|XR| + |XL|)), given in percent (Tables 3, 5).
#  P6 Symmetry index, last paragraph. Values are averaged per participant, and left and right are
#     averaged except in the SI. The coefficient of variation (CV) is standard deviation over mean.
#  P7 Statistical analysis. Unpaired two-sided Student's t-tests, PD against control, one value per
#     participant, significance at p <= 0.05, no correction for multiple comparisons mentioned.
#
# OPEN DETAILS, fixed by neither the paper nor any code, with the readings its text allows. The
# criteria cite them by letter. Every reading is run, one change at a time from the first reading of
# each; the outcome follows docs/protocol.md, Reader, step 3. For a claim of absence the first
# readings give the test that decides, and the others are shown.
#  O1 Turns (P2). No rule or list of segments is given. The text allows any identification of the
#     turns at the corridor's ends, which recur about every 25 m of walking. Readings are (a) remove
#     only the strides in which the turn shows as a disturbance of the stride pattern; (b) remove
#     also the stride before and the stride after each turn. The strides left per subject are
#     compared with 73 +/- 14 under each. Keeping the turns contradicts the paper and is only a
#     variant. An outcome that differs between these rests on an assumption.
#  O2 Filter (P1). Readings are (a) zero-lag, forward and backward; (b) a single forward pass.
#  O3 CV (P6). Readings are (a) CV over strides for each foot, then the mean of the two feet; (b) CV
#     over the strides of both feet pooled.
#  O4 SI (P5, P6). Readings are (a) SI for each pair of consecutive right and left values, then the
#     mean over the walk; (b) SI of the right and left means of the walk. Reading (a) comes first
#     because the mean stride times of the two feet over one walk are nearly equal by construction,
#     so that (b) would hardly give the 1.2 to 1.3% of Table 3.
#  O5 Peaks (P4). How the first and second peaks are told apart, and steps with a single maximum,
#     are not described. Readings are (a) the first and the last local maximum of Fz in stance; (b)
#     the largest value in the first and in the second half of stance. Steps with no such peak are
#     dropped and counted.
#  O6 Fz,tot,peak window (P4). The Methods say "during stance", the legend of Table 4 "during double
#     support". Readings are (a) the maximum of Fz,tot over the stance phase; (b) the maximum over
#     the double support that begins at the foot-strike.
#  O7 Speed and recording. The source of each participant's walking speed is not said, nor which
#     recording is used if a participant has several. Readings are the walking speed (a) supplied
#     with the dataset for the free walk; (b) averaged over a participant's walks where several are
#     supplied ("walking on average at speeds"). The gait data are from the free walking task.
#  O8 The bounds of 1.0 and 1.3 m/s. Readings are (a) both included; (b) both excluded.
# Standard choices that cannot change an outcome are g = 9.81 m/s2 for body weight and the sample
# standard deviation (n - 1).
#
# Tolerances: for a mean printed with a standard deviation, that standard deviation, the paper's
# stated spread; otherwise 10% of the value. The group difference is judged by the criterion.
#
# Inconsistencies in the paper: the Discussion cites Table 2 for Fz,tot,peak, which is in Table 4;
# the cadence difference of 1.82 "step/min" is what stride times give in strides per minute (see
# higher-cadence).
schema_version: 2
paper: doi:10.3389/fnins.2023.1119390
claims:
- id: speed-matched-selection
  statement: Keeping only participants who walked at 1.0 to 1.3 m/s, from a dataset with a mean
    self-selected speed of 1.13 m/s, leaves 54 people with PD and 39 controls.
  source: Materials and methods, Experimental procedure
  quote: "(average SSWS of the entire dataset: 1.13 ± 0.22 m/s) and with the intent to obtain a
    sufficiently high number of participant data, participants walking on average at speeds between
    1.0 and 1.3 m/s were included. This led to inclusion of 54 and 39 subjects in PD and control
    groups, respectively"
  expected:
  - quantity: mean self-selected walking speed, entire dataset
    value: 1.13
    tolerance: 0.113
    unit: m/s
  - quantity: PD participants included
    value: 54
    tolerance: 5.4
  - quantity: control participants included
    value: 39
    tolerance: 3.9
  criterion: Select participants whose walking speed lies between 1.0 and 1.3 m/s (Experimental
    procedure). Open are the source of the speed (O7) and whether the bounds are included (O8), with
    the readings in the opening comment. Reproduced when all three values are within tolerance under
    one combination of readings. The combination closest to 54 and 39 is used for the other claims,
    and the excess or shortfall is reported.
- id: table1-groups-matched
  statement: The selected PD and control groups do not differ in walking speed, age, height or body
    mass.
  source: Results, paragraph 1; Table 1
  quote: Otherwise, PD and control groups were similar in terms of walking speed (selection
    criterium), age, height, and body mass ( p ≥ 0.18
  statistics:
  - about: age
    test: unpaired two-sided Student's t-test
    p: 0.31
    n: 54 PD and 39 controls
  - about: height
    test: unpaired two-sided Student's t-test
    p: 0.38
    n: 54 PD and 39 controls
  - about: body mass
    test: unpaired two-sided Student's t-test
    p: 0.66
    n: 54 PD and 39 controls
  - about: walking speed
    test: unpaired two-sided Student's t-test
    p: 0.18
    n: 54 PD and 39 controls
  depends_on:
  - speed-matched-selection
  expected:
  - quantity: PD walking speed
    value: 1.15
    tolerance: 0.08
    unit: m/s
  - quantity: control walking speed
    value: 1.17
    tolerance: 0.09
    unit: m/s
  - quantity: PD age
    value: 63
    tolerance: 9
    unit: years
  - quantity: control age
    value: 65
    tolerance: 9
    unit: years
  - quantity: PD height
    value: 167
    tolerance: 7
    unit: cm
  - quantity: control height
    value: 169
    tolerance: 9
    unit: cm
  - quantity: PD body mass
    value: 73
    tolerance: 11
    unit: kg
  - quantity: control body mass
    value: 74
    tolerance: 13
    unit: kg
  criterion: A claim of absence. Unpaired two-sided Student's t-test for each variable at p <= 0.05
    (Statistical analysis). Reproduced when none of the four is significant and the means are within
    tolerance; not reproduced when any is significant. The differences are reported.
- id: table1-timed-up-and-go
  statement: The PD group needs more time in the timed up and go test than the control group (10.8
    against 10.0).
  source: Results, paragraph 1; Table 1
  quote: The PD group required significantly more time in the timed up and go test than the control
    group ( p ≤ 0.03
  statistics:
  - test: unpaired two-sided Student's t-test
    p: 0.03
    n: 54 PD and 39 controls
  depends_on:
  - speed-matched-selection
  expected:
  - quantity: PD timed up and go
    value: 10.8
    tolerance: 1.8
  - quantity: control timed up and go
    value: 10.0
    tolerance: 1.4
  criterion: Unpaired two-sided Student's t-test at p <= 0.05 (Statistical analysis). Reproduced when
    PD is significantly longer and both means are within tolerance; partially reproduced when PD is
    longer without significance. Table 1 prints no unit. Participants without a value are left out
    and counted.
- id: table1-pd-severity
  statement: The included PD patients have a mean Hoehn-Yahr score of 2.2 and a mean UPDRS score of
    30.
  source: Results, paragraph 1; Table 1
  quote: Included PD patients had scores of 2.2 ± 0.3 according to the Hoehn-Yahr and 30 ± 10
    according to the unified PD rating scale
  depends_on:
  - speed-matched-selection
  expected:
  - quantity: PD Hoehn-Yahr score
    value: 2.2
    tolerance: 0.3
  - quantity: PD UPDRS score
    value: 30
    tolerance: 10
- id: updrs-speed-correlation
  statement: Among the 54 PD patients the UPDRS score correlates positively with walking speed (r =
    0.36).
  source: Results, paragraph 2 (below Table 1); Discussion, paragraph 4
  quote: Pearson’s correlation coefficient between the unified PD rating scale and walking speed for
    the 54 PD subjects was 0.36 and significant ( p = 0.009)
  statistics:
  - test: Pearson's correlation
    statistic: r = 0.36
    p: 0.009
    n: 54 PD participants
  depends_on:
  - speed-matched-selection
  expected:
    quantity: Pearson's r, UPDRS score against walking speed
    value: 0.36
    tolerance: 0.036
  criterion: Pearson's correlation over the selected PD participants (Results), significance at p <=
    0.05 (Statistical analysis). Reproduced when r is within tolerance and significant; partially
    reproduced when r is positive and significant but outside tolerance. Which part of the scale is
    meant is not said; readings are (a) the total score and (b) the motor score, where the dataset
    gives both.
- id: strides-per-subject
  statement: Without the first 5 s and the turns, 73 strides per subject on average are analysed.
  source: Materials and methods, Data processing, paragraph 2
  quote: the turns made at both ends of the corridor during the free walking task were manually
    identified and removed for each participant ... leading to the analysis of 73 ± 14 strides per
    subject
  depends_on:
  - speed-matched-selection
  expected:
    quantity: strides analysed per subject
    value: 73
    tolerance: 14
    unit: strides
  criterion: Processing P1 to P3 of the opening comment. The paper removes turns by hand and gives no
    rule; the readings are O1. A subject's strides can be counted as (a) the strides of one foot, or
    (b) those of both feet together. Reproduced when the mean over the selected subjects is within
    tolerance under one reading. The outcome rests on an assumption about the turns.
- id: table2-shorter-stride-time
  statement: PD patients have a shorter stride time than speed-matched controls (1,071 against 1,107
    ms, a difference of 36 ms).
  source: Results, paragraph 3; Table 2; Discussion, paragraph 5
  quote: In the present study we report a 36 ms (3.4%) significant shorter stride time for people
    with PD compared to healthy individuals
  statistics:
  - test: unpaired two-sided Student's t-test
    p: 0.04
    n: 54 PD and 39 controls
  depends_on:
  - speed-matched-selection
  expected:
  - quantity: PD stride time
    value: 1071
    tolerance: 81
    unit: ms
  - quantity: control stride time
    value: 1107
    tolerance: 80
    unit: ms
  criterion: Stride time per participant by P1 to P3 and P6, tested as P7 (Materials and methods,
    cited in the opening comment). Open are O1 and O2. Reproduced when PD is significantly shorter
    (p <= 0.05) and both means are within tolerance; partially reproduced when PD is shorter without
    significance.
- id: higher-cadence
  statement: At matched speed PD patients walk at a higher cadence than controls, by a reported 1.82
    step/min derived from the stride times.
  source: Discussion, paragraph 5
  quote: corresponding to a 1.82 step/min higher cadence
  depends_on:
  - table2-shorter-stride-time
  expected:
    quantity: cadence difference, PD minus control
    value: 1.82
    tolerance: 0.182
    unit: step/min
  criterion: The paper gives no formula or separate test for cadence and derives it from stride time.
    Readings are (a) 60 divided by the group's mean stride time in s, which gives the printed 1.82
    from Table 2 and is in strides per minute; (b) 120 divided by it, in steps per minute as the
    unit is printed; (c) and (d) the same computed per participant and then averaged. Reproduced
    when one reading is within tolerance; partially reproduced when PD cadence is higher under all
    but none is within tolerance. A match under (a) or (c) only means that the printed unit is
    strides, to be recorded.
- id: table2-shorter-single-support
  statement: Single support time in ms is shorter in PD than in controls (389 against 409 ms).
  source: Results, paragraph 3; Table 2; Discussion, paragraph 6
  quote: Patients with PD had a 20 ms (5.1%) significant shorter single support time than healthy
    individuals
  statistics:
  - test: unpaired two-sided Student's t-test
    p: 0.007
    n: 54 PD and 39 controls
  depends_on:
  - speed-matched-selection
  expected:
  - quantity: PD single support time
    value: 389
    tolerance: 35
    unit: ms
  - quantity: control single support time
    value: 409
    tolerance: 31
    unit: ms
  criterion: Single support time per participant by P1 to P3 and P6, tested as P7. Open are O1 and O2.
    Reproduced when PD is significantly shorter (p <= 0.05) and both means are within tolerance;
    partially reproduced when PD is shorter without significance.
- id: table2-relative-times-similar
  statement: Expressed as a percentage of stride time, single support, double support and stance times
    do not differ between PD and controls.
  source: Discussion, paragraph 6; Results, paragraph 3; Table 2
  quote: PD and healthy individuals appear to have similar temporal subdivisions of their walking gait
    (double support time, single support time, and stance time) when expressed relatively to their
    stride duration
  statistics:
  - about: single support time (%)
    test: unpaired two-sided Student's t-test
    p: 0.07
    n: 54 PD and 39 controls
  - about: double support time (%)
    test: unpaired two-sided Student's t-test
    p: 0.07
    n: 54 PD and 39 controls
  - about: stance time (%)
    test: unpaired two-sided Student's t-test
    p: 0.07
    n: 54 PD and 39 controls
  depends_on:
  - speed-matched-selection
  expected:
  - quantity: PD single support time
    value: 36.3
    tolerance: 1.7
    unit: "% of stride time"
  - quantity: control single support time
    value: 36.9
    tolerance: 1.3
    unit: "% of stride time"
  - quantity: PD double support time
    value: 13.7
    tolerance: 1.7
    unit: "% of stride time"
  - quantity: control double support time
    value: 13.1
    tolerance: 1.3
    unit: "% of stride time"
  - quantity: PD stance time
    value: 63.7
    tolerance: 1.7
    unit: "% of stride time"
  - quantity: control stance time
    value: 63.1
    tolerance: 1.3
    unit: "% of stride time"
  criterion: A claim of absence. Each percentage per participant by P1 to P3 and P6, tested as P7 at p
    <= 0.05. Open are O1 and O2; their first readings decide. Reproduced when none of the three tests
    is significant and the means are within tolerance; not reproduced when any is significant. The
    differences are reported, as the paper's p-values are close to the threshold.
- id: table2-double-support-stance-ms-similar
  statement: Double support time and stance time in ms do not differ between PD and controls.
  source: Table 2; Discussion, paragraph 3
  inferred: The Discussion says "double support time was not different in people with PD"; no sentence
    states the result for stance time in ms, which is read from Table 2.
  statistics:
  - about: double support time (ms)
    test: unpaired two-sided Student's t-test
    p: 0.72
    n: 54 PD and 39 controls
  - about: stance time (ms)
    test: unpaired two-sided Student's t-test
    p: 0.16
    n: 54 PD and 39 controls
  depends_on:
  - speed-matched-selection
  expected:
  - quantity: PD double support time
    value: 146
    tolerance: 21
    unit: ms
  - quantity: control double support time
    value: 145
    tolerance: 19
    unit: ms
  - quantity: PD stance time
    value: 682
    tolerance: 54
    unit: ms
  - quantity: control stance time
    value: 698
    tolerance: 54
    unit: ms
  criterion: A claim of absence. Both times per participant by P1 to P3 and P6, tested as P7 at p <=
    0.05. Open are O1 and O2; their first readings decide. Reproduced when neither test is
    significant and the means are within tolerance; not reproduced when either is significant.
- id: table2-temporal-variability
  statement: Single support, double support and stance times, in ms and as a percentage of stride time,
    are more variable from stride to stride in PD than in controls.
  source: Results, paragraph 3; Table 2 (coefficient of variation)
  quote: all temporal variables except stride time were significantly more variable for the PD than the
    control group, as shown by their larger coefficient of variation ( p ≤ 0.05
  statistics:
  - about: CV of single support time (ms)
    test: unpaired two-sided Student's t-test
    p: 0.001
    p_relation: "<"
    n: 54 PD and 39 controls
  - about: CV of single support time (%)
    test: unpaired two-sided Student's t-test
    p: 0.001
    p_relation: "<"
    n: 54 PD and 39 controls
  - about: CV of double support time (ms)
    test: unpaired two-sided Student's t-test
    p: 0.006
    n: 54 PD and 39 controls
  - about: CV of double support time (%)
    test: unpaired two-sided Student's t-test
    p: 0.002
    n: 54 PD and 39 controls
  - about: CV of stance time (ms)
    test: unpaired two-sided Student's t-test
    p: 0.05
    n: 54 PD and 39 controls
  - about: CV of stance time (%)
    test: unpaired two-sided Student's t-test
    p: 0.001
    p_relation: "<"
    n: 54 PD and 39 controls
  depends_on:
  - speed-matched-selection
  expected:
  - quantity: PD CV of single support time (ms)
    value: 5.0
    tolerance: 2.1
    unit: "%"
  - quantity: control CV of single support time (ms)
    value: 3.6
    tolerance: 1.1
    unit: "%"
  - quantity: PD CV of single support time (%)
    value: 4.7
    tolerance: 2.2
    unit: "%"
  - quantity: control CV of single support time (%)
    value: 3.2
    tolerance: 1.2
    unit: "%"
  - quantity: PD CV of double support time (ms)
    value: 10.3
    tolerance: 3.9
    unit: "%"
  - quantity: control CV of double support time (ms)
    value: 8.2
    tolerance: 2.7
    unit: "%"
  - quantity: PD CV of double support time (%)
    value: 9.6
    tolerance: 3.8
    unit: "%"
  - quantity: control CV of double support time (%)
    value: 7.4
    tolerance: 2.5
    unit: "%"
  - quantity: PD CV of stance time (ms)
    value: 3.4
    tolerance: 1.3
    unit: "%"
  - quantity: control CV of stance time (ms)
    value: 2.9
    tolerance: 0.9
    unit: "%"
  - quantity: PD CV of stance time (%)
    value: 2.5
    tolerance: 1.2
    unit: "%"
  - quantity: control CV of stance time (%)
    value: 1.8
    tolerance: 0.6
    unit: "%"
  criterion: CV per participant by P1 to P3 and P6, tested as P7. Open are O1, O2 and O3. Reproduced
    when all six CVs are significantly larger in PD (p <= 0.05) and the means are within tolerance;
    partially reproduced when one to five are. The paper prints p = 0.05 for stance time in ms and
    counts it as significant; whether the threshold was applied before or after rounding is not
    said, so readings are (a) p unrounded and (b) p rounded to two decimals.
- id: table2-stride-variability-similar
  statement: The variability of stride time does not differ between PD and controls (CV 2.2 against
    2.1%).
  source: Discussion, paragraph 8; Table 2 (coefficient of variation)
  quote: Previously reported differences in stride time variability ( Alam et al., 2017 ) were not
    observed in the present study
  statistics:
  - test: unpaired two-sided Student's t-test
    p: 0.37
    n: 54 PD and 39 controls
  depends_on:
  - speed-matched-selection
  expected:
  - quantity: PD CV of stride time
    value: 2.2
    tolerance: 0.8
    unit: "%"
  - quantity: control CV of stride time
    value: 2.1
    tolerance: 0.6
    unit: "%"
  criterion: A claim of absence. CV of stride time per participant by P1 to P3 and P6, tested as P7 at
    p <= 0.05. Open are O1, O2 and O3; their first readings decide. Reproduced when the test is not
    significant and the means are within tolerance; not reproduced when it is significant.
- id: table3-temporal-asymmetry
  statement: Single support, double support and stance times are less symmetric between the feet in PD
    than in controls.
  source: Results, paragraph 3; Table 3
  quote: The same variables also indicate significantly less symmetry of the gait of PD patients as
    compared to control ( p ≤ 0.005
  statistics:
  - about: SI of single support time
    test: unpaired two-sided Student's t-test
    p: 0.001
    n: 54 PD and 39 controls
  - about: SI of double support time
    test: unpaired two-sided Student's t-test
    p: 0.002
    n: 54 PD and 39 controls
  - about: SI of stance time
    test: unpaired two-sided Student's t-test
    p: 0.005
    n: 54 PD and 39 controls
  depends_on:
  - speed-matched-selection
  expected:
  - quantity: PD SI of single support time
    value: 6.5
    tolerance: 4.2
    unit: "%"
  - quantity: control SI of single support time
    value: 4.1
    tolerance: 1.9
    unit: "%"
  - quantity: PD SI of double support time
    value: 12.6
    tolerance: 6.9
    unit: "%"
  - quantity: control SI of double support time
    value: 8.6
    tolerance: 4.0
    unit: "%"
  - quantity: PD SI of stance time
    value: 3.7
    tolerance: 2.4
    unit: "%"
  - quantity: control SI of stance time
    value: 2.5
    tolerance: 1.1
    unit: "%"
  criterion: SI per participant by P1 to P3, P5 (Eq. 1) and P6, tested as P7. Open are O1, O2 and O4.
    Reproduced when all three SIs are significantly larger in PD (p <= 0.05) and the means are within
    tolerance; partially reproduced when one or two are.
- id: table3-stride-symmetry-similar
  statement: The symmetry index of stride time does not differ between PD and controls (1.3 against
    1.2%).
  source: Discussion, paragraph 8; Table 3
  quote: patients with PD and walking-speed-matched healthy individuals do not vary in terms of
    variability and asymmetry of their stride
  statistics:
  - test: unpaired two-sided Student's t-test
    p: 0.07
    n: 54 PD and 39 controls
  depends_on:
  - speed-matched-selection
  expected:
  - quantity: PD SI of stride time
    value: 1.3
    tolerance: 0.4
    unit: "%"
  - quantity: control SI of stride time
    value: 1.2
    tolerance: 0.3
    unit: "%"
  criterion: A claim of absence. SI of stride time per participant by P1 to P3, P5 (Eq. 1) and P6,
    tested as P7 at p <= 0.05. Open are O1, O2 and O4; their first readings decide. Reproduced when
    the test is not significant and the means are within tolerance; not reproduced when it is
    significant.
- id: table4-larger-total-peak
  statement: The peak of the total vertical force (Fz,tot,peak) is larger in PD than in controls (1.78
    against 1.69 body weights).
  source: Results, paragraph 4; Table 4
  quote: F z , tot , peak was significantly higher for the PD group than for the control group ( p =
    0.05
  statistics:
  - test: unpaired two-sided Student's t-test
    p: 0.05
    n: 54 PD and 39 controls
  depends_on:
  - speed-matched-selection
  expected:
  - quantity: PD Fz,tot,peak
    value: 1.78
    tolerance: 0.23
    unit: BW
  - quantity: control Fz,tot,peak
    value: 1.69
    tolerance: 0.18
    unit: BW
  criterion: Fz,tot,peak per participant by P1 to P4 and P6, tested as P7. Open are O1, O2 and O6. The
    printed p is 0.05 and counted as significant; readings are (a) p unrounded and (b) p rounded to
    two decimals. Reproduced when PD is significantly larger (p <= 0.05) and both means are within
    tolerance; partially reproduced when PD is larger without significance.
- id: table4-single-foot-peaks-similar
  statement: The first and second peaks of the single-foot force, and the times at which they occur, do
    not differ between PD and controls.
  source: Discussion, paragraph 7; Table 4
  quote: There was no difference for F z , peak 1 and F z , peak 2 , and for the time at which these
    peaks occurred between PD patients and controls
  statistics:
  - about: Fz,peak1
    test: unpaired two-sided Student's t-test
    p: 0.31
    n: 54 PD and 39 controls
  - about: time to Fz,peak1 (ms)
    test: unpaired two-sided Student's t-test
    p: 0.62
    n: 54 PD and 39 controls
  - about: time to Fz,peak1 (%)
    test: unpaired two-sided Student's t-test
    p: 0.54
    n: 54 PD and 39 controls
  - about: Fz,peak2
    test: unpaired two-sided Student's t-test
    p: 0.93
    n: 54 PD and 39 controls
  - about: time to Fz,peak2 (ms)
    test: unpaired two-sided Student's t-test
    p: 0.70
    n: 54 PD and 39 controls
  - about: time to Fz,peak2 (%)
    test: unpaired two-sided Student's t-test
    p: 0.23
    n: 54 PD and 39 controls
  depends_on:
  - speed-matched-selection
  expected:
  - quantity: PD Fz,peak1
    value: 1.38
    tolerance: 0.21
    unit: BW
  - quantity: control Fz,peak1
    value: 1.34
    tolerance: 0.17
    unit: BW
  - quantity: PD time to Fz,peak1
    value: 163
    tolerance: 25
    unit: ms
  - quantity: control time to Fz,peak1
    value: 161
    tolerance: 23
    unit: ms
  - quantity: PD Fz,peak2
    value: 1.24
    tolerance: 0.18
    unit: BW
  - quantity: control Fz,peak2
    value: 1.24
    tolerance: 0.16
    unit: BW
  - quantity: PD time to Fz,peak2
    value: 460
    tolerance: 57
    unit: ms
  - quantity: control time to Fz,peak2
    value: 464
    tolerance: 50
    unit: ms
  criterion: A claim of absence. The two peaks and their times, in ms and as a percentage of stride
    time, per participant by P1 to P4 and P6, tested as P7 at p <= 0.05. Open are O1, O2 and O5; their
    first readings decide. Reproduced when none of the six tests is significant and the means are
    within tolerance; not reproduced when any is significant.
- id: table4-time-to-total-peak-similar
  statement: The time to Fz,tot,peak does not differ between PD and controls, in ms or as a percentage
    of stride time.
  source: Discussion, paragraph 7; Table 4
  quote: no difference in time to F z , tot , peak (ms and %) was observed between PD and control
    groups
  statistics:
  - about: time to Fz,tot,peak (ms)
    test: unpaired two-sided Student's t-test
    p: 0.70
    n: 54 PD and 39 controls
  - about: time to Fz,tot,peak (%)
    test: unpaired two-sided Student's t-test
    p: 0.47
    n: 54 PD and 39 controls
  depends_on:
  - speed-matched-selection
  expected:
  - quantity: PD time to Fz,tot,peak
    value: 63
    tolerance: 31
    unit: ms
  - quantity: control time to Fz,tot,peak
    value: 61
    tolerance: 16
    unit: ms
  - quantity: PD time to Fz,tot,peak
    value: 5.9
    tolerance: 2.7
    unit: "% of stride time"
  - quantity: control time to Fz,tot,peak
    value: 5.6
    tolerance: 1.6
    unit: "% of stride time"
  criterion: A claim of absence. Time from the previous foot-strike to Fz,tot,peak per participant by P1
    to P4 and P6, tested as P7 at p <= 0.05. Open are O1, O2 and O6; their first readings decide.
    Reproduced when neither test is significant and the means are within tolerance; not reproduced
    when either is significant.
- id: table4-weight-transfer-similar
  statement: The dynamics around the gait weight transfer (Fz,peak front, Fz,peak back, their
    difference and the time between them) do not differ between PD and controls.
  source: Discussion, paragraph 7; Table 4
  quote: the dynamics around the gait weight transfer ( Meurisse et al., 2016 ) was similar between
    people with PD and healthy subjects
  statistics:
  - about: Fz,peak front
    test: unpaired two-sided Student's t-test
    p: 0.59
    n: 54 PD and 39 controls
  - about: Fz,peak back
    test: unpaired two-sided Student's t-test
    p: 0.89
    n: 54 PD and 39 controls
  - about: delta Fz
    test: unpaired two-sided Student's t-test
    p: 0.70
    n: 54 PD and 39 controls
  - about: gait weight transfer duration
    test: unpaired two-sided Student's t-test
    p: 0.13
    n: 54 PD and 39 controls
  depends_on:
  - speed-matched-selection
  expected:
  - quantity: PD Fz,peak front
    value: 1.35
    tolerance: 0.21
    unit: BW
  - quantity: control Fz,peak front
    value: 1.33
    tolerance: 0.17
    unit: BW
  - quantity: PD Fz,peak back
    value: 1.25
    tolerance: 0.17
    unit: BW
  - quantity: control Fz,peak back
    value: 1.24
    tolerance: 0.16
    unit: BW
  - quantity: PD delta Fz
    value: 0.11
    tolerance: 0.23
    unit: BW
  - quantity: control delta Fz
    value: 0.09
    tolerance: 0.21
    unit: BW
  - quantity: PD gait weight transfer duration
    value: 221
    tolerance: 67
    unit: ms
  - quantity: control gait weight transfer duration
    value: 242
    tolerance: 69
    unit: ms
  criterion: A claim of absence. The four measures per participant by P1 to P4 and P6, with delta Fz as
    front minus back (Table 4 legend and values), tested as P7 at p <= 0.05. Open are O1 and O2;
    their first readings decide. Reproduced when none of the four tests is significant and the means
    are within tolerance; not reproduced when any is significant.
- id: table4-force-variability
  statement: Fz,peak1 and Fz,peak front are more variable from step to step in PD than in controls.
  source: Results, paragraph 4; Table 4 (coefficient of variation)
  quote: F z , peak 1 and F z , peak front were significantly more variable ( p ≤ 0.009
  statistics:
  - about: CV of Fz,peak1
    test: unpaired two-sided Student's t-test
    p: 0.009
    n: 54 PD and 39 controls
  - about: CV of Fz,peak front
    test: unpaired two-sided Student's t-test
    p: 0.001
    p_relation: "<"
    n: 54 PD and 39 controls
  depends_on:
  - speed-matched-selection
  expected:
  - quantity: PD CV of Fz,peak1
    value: 5.0
    tolerance: 2.9
    unit: "%"
  - quantity: control CV of Fz,peak1
    value: 3.6
    tolerance: 1.5
    unit: "%"
  - quantity: PD CV of Fz,peak front
    value: 7.0
    tolerance: 4.6
    unit: "%"
  - quantity: control CV of Fz,peak front
    value: 4.1
    tolerance: 2.2
    unit: "%"
  criterion: CV per participant by P1 to P4 and P6, tested as P7. Open are O1, O2, O3 and O5.
    Reproduced when both CVs are significantly larger in PD (p <= 0.05) and the means are within
    tolerance; partially reproduced when one is. The CVs of the other force variables, none
    significant in Table 4, are reported beside them.
- id: table5-force-asymmetry
  statement: Fz,peak1 and Fz,peak front are less symmetric between the feet in PD than in controls.
  source: Results, paragraph 4; Table 5
  quote: F z , peak 1 and F z , peak front were significantly more variable ... and significantly less
    symmetric ( p < 0.001; Table 5 ) for the PD than the control group
  statistics:
  - about: SI of Fz,peak1
    test: unpaired two-sided Student's t-test
    p: 0.001
    p_relation: "<"
    n: 54 PD and 39 controls
  - about: SI of Fz,peak front
    test: unpaired two-sided Student's t-test
    p: 0.001
    p_relation: "<"
    n: 54 PD and 39 controls
  depends_on:
  - speed-matched-selection
  expected:
  - quantity: PD SI of Fz,peak1
    value: 6.8
    tolerance: 3.8
    unit: "%"
  - quantity: control SI of Fz,peak1
    value: 4.3
    tolerance: 2.0
    unit: "%"
  - quantity: PD SI of Fz,peak front
    value: 9.7
    tolerance: 6.9
    unit: "%"
  - quantity: control SI of Fz,peak front
    value: 4.7
    tolerance: 2.5
    unit: "%"
  criterion: SI per participant by P1 to P6 (Eq. 1), tested as P7. Open are O1, O2, O4 and O5.
    Reproduced when both SIs are significantly larger in PD (p <= 0.05) and the means are within
    tolerance; partially reproduced when one is. The SIs of the other force variables, none
    significant in Table 5, are reported beside them.
- id: fig1-fz-spm-no-difference
  statement: The single-foot vertical force along the stance phase does not differ between PD and
    controls at any point, by statistical parametric mapping.
  source: Results, last paragraph; Figure 1
  quote: Statistical parametric mapping did not reveal significant differences between PD and control
    groups for both F z and F z , tot along the walking stance phase
  depends_on:
  - speed-matched-selection
  criterion: A claim of absence. Fz in body weights by P1 to P3, each stance normalised to 0 to 100% of
    stance, averaged per participant over strides and both feet (P6), and an SPM two-sample Student's
    t-test between groups at p <= 0.05 with spm1D (Statistical analysis). Taken as two-sided with
    equal variances, as the paper's other Student's t-tests are. The number of points per curve is
    not given; 101 is the standard choice. Open are O1 and O2; their first readings decide.
    Reproduced when no part of the curve exceeds the critical threshold; not reproduced when any
    does. The largest t, the threshold and the largest difference are reported.
- id: fig2-fztot-spm-no-difference
  statement: The total vertical force of both feet along the stance phase does not differ between PD and
    controls at any point, by statistical parametric mapping.
  source: Results, last paragraph; Figure 2; Discussion, paragraph 7
  quote: SPM did not reveal differences in F z , tot during stance between PD and control groups
  depends_on:
  - speed-matched-selection
  criterion: A claim of absence. Fz,tot in body weights by P1 to P3, over the stance of one foot, from
    its foot-strike to its toe-off (Figure 2 legend), normalised to 0 to 100% of stance and averaged
    per participant over the stances of both feet (P6), and an SPM two-sample Student's t-test
    between groups at p <= 0.05 with spm1D (Statistical analysis), two-sided with equal variances as
    the paper's other Student's t-tests are. The number of points per curve is not given; 101 is the
    standard choice. Open are O1 and O2; their first readings decide. Reproduced when no part of the
    curve exceeds the critical threshold; not reproduced when any does. The largest t, the threshold
    and the largest difference are reported.
EOF
python tools/claims_check.py claims/patoz-2023.yaml paper/10.3389-fnins.2023.1119390.txt; echo "exit $?"
python - <<'EOF'
import yaml
s=open('claims/patoz-2023.yaml').read();c=yaml.safe_load(s)['claims']
print(len(c),*[(k,sum(k in x for x in c)) for k in('quote','inferred','statistics','expected','criterion')])
print('—' in s,'rather' in s)
EOF
git status --short | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -i 's/Discussion, paragraph 8;/Discussion, paragraph 9;/' claims/patoz-2023.yaml && grep -n "paragraph 9" claims/patoz-2023.yaml; python tools/claims_check.py claims/patoz-2023.yaml paper/10.3389-fnins.2023.1119390.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/patoz-2023.yaml` with 23 claims. The quote checker passes with 0 problems.

**Text read**
- I read the full text as served by PubMed Central (PMC10160620): main text, Methods, Tables 1 to 5 and the figure legends.
- The stored text had lost Equation 1, the symmetry index. I took it from the same article's XML at Europe PMC, and the file's opening comment says so.
- That XML lists no supplement, and the paper links to no analysis code. I did not see the figure images or look at the dataset.

**Counts**

| Field | Claims |
|---|---|
| Quote | 22 |
| `inferred` note instead of a quote | 1 (double support and stance time in ms) |
| Statistics | 17 |
| Expected values | 21 |
| Criterion | 22 |

The one claim without a criterion, `table1-pd-severity`, is settled by its expected values.

**Details the paper leaves open, with the readings named**
- **Turn removal:** done by hand with no rule given. The readings remove only the disturbed strides, or also the stride on each side. This affects every gait claim, and the results are compared with the reported 73 ± 14 strides.
- **Filter:** zero-lag or a single pass.
- **Coefficient of variation:** per foot then averaged, or both feet pooled.
- **Symmetry index:** per pair of steps then averaged, or from each walk's means.
- **First and second force peaks:** first and last local maximum, or the largest value in each half of stance.
- **Total force peak:** over stance (Methods) or over double support (table legend).
- **Walking speed:** the supplied free-walk speed, or the mean over a participant's walks. The 1.0 and 1.3 m/s bounds are either both included or both excluded.
- **Claim-specific readings:**
  - printed p = 0.05, rounded or unrounded
  - Parkinson's rating scale, total or motor score
  - strides counted for one foot or both
  - cadence formula

**Missing from the paper**
- It gives no turn segments, peak-detection rule, source for walking speed or cadence formula.
- It does not give the number of points per curve for the statistical parametric mapping, so 101 is named as the standard choice.

**Points for the second reader**
- The reported cadence difference of 1.82 "step/min" matches strides per minute when computed from Table 2.
- The Discussion cites Table 2 for the total force peak, which is in Table 4.
- Tolerances for group means are the paper's printed standard deviations. These are wide, so the group tests in the criteria carry the comparisons.

## End of run

12 turns, 3 minutes, $1.10 at API prices, result: success.
