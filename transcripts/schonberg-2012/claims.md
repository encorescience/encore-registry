# schonberg-2012 · claims · run 52789952844

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims tools | head -80; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
```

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
grep -n '^#' docs/protocol.md; awk '/^#+ .*[Rr]eader/{p=1} p' docs/protocol.md | head -c 28000
```

```
1:# Protocol for an attempt
43:## Reader
45:### 1. Get the paper
59:### 2. Read the paper's code
69:### 3. Write the claims file
165:### 4. Data from outside the paper's own recordings
173:### 5. Check
186:### 6. Answer questions
199:## Author
215:### 1. Establish what can be tested
374:### 2. Check the data against its description
398:### 3. Write the entry
483:### 4. Lock, check and run
503:### 5. Record the attempt
639:### 6. Hand over for verification
677:## Repeat attempts
743:## Local and remote datasets
766:## Verifier
770:### Round 1: without the author's conclusions
795:### Round 2: with the author's conclusions
[... 451 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper claims tools; wc paper/*; cat schemas/claims.schema.json
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; ls claims/schonberg* papers/*/schonberg* papers/schonberg*; cat papers/*/schonberg*; cat schemas/claims.schema.json; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 30000 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +30001 paper/*.txt | head -c 30000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -il "supplement" paper/*.txt; grep -n -i "supplement\|github\|code " paper/*.txt | head; grep -lE "MNI" claims/*.yaml | xargs grep -lE "FEAT|FSL|Z > 2.3|cluster" | head -20; grep -n "openneuro" -r papers/datasets | head -20; grep -n -iE "tolerance.*(peak|coordinate|mm)|within [0-9]+ mm" claims/*.yaml | head -30
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -110 claims/bierlich-2024.yaml; sed -n '/^claims:/,$p' claims/bierlich-2024.yaml | head -150; grep -n -A60 "^checks:" claims/bierlich-2024.yaml; sed -n '/^claims:/,$p' claims/gregory-2021.yaml | head -60
```

```
# Claims for Bierlich, Scheel, Traiger, Keeser, Tepest, Georgescu, Koehler, Plank & Falter-Wagner
# (2024), Human Brain Mapping, "Neural Mechanisms of Social Interaction Perception: Observing
# Interpersonal Synchrony Modulates Action Observation Network Activation and Is Spared in Autism",
# doi:10.1002/hbm.70052, on OSF project cw7n4.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-21,
# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The version of record: the open access JATS text from Europe PMC (PMC11502411; main
# text, Methods, Table 1 and Table 2, figure legends) and the Supporting Information (Data S1,
# HBM-45-e70052-s001.docx, sections S1 to S8, including Tables S4.1, S7.1 and S8.1). No PDF page
# or figure was opened; no number below is read from a figure.
#
# Code read. The paper's scripts in the same OSF project (cw7n4), folder "Interpersonal synchrony
# modulates neuronal processing in the Action Observation Network and is spared in autism/Scripts",
# read on 2026-12-21 (OSF keeps no commit; files dated 2024-02-09 unless noted). Read: the
# fMRIanalysis and behav README files; subj-level/subj-settings_sync.fsf and
# subj-settings_dyad-type.fsf with 1a/1b_subj-level scripts; group-level/hyp (3b, 3c_ostt, 3c_uptt,
# 3d_uptt, sync.mat, sync.con, sync_pooled.mat, sync_pooled.con); group-level/exp/sync (4b, 4c_ostt,
# 4c_uptt); group-level/exp/dyad-type (5c_ostt, 5c_uptt); group-level/ctrl (6a, 6b, 6c);
# behav/3_obs_csv_preproc_PART-2.R (centering only) and behav/4_brms_analysis.R. No data file of
[... 318 more lines not kept]
```

**Agent**

The text has everything the claims need, so I'm writing the file now.

**Agent calls Bash**

```bash
cat > claims/schonberg-2012.yaml <<'EOF'
# Claims for Schonberg, Fox, Mumford, Congdon, Trepel & Poldrack (2012), Frontiers in Neuroscience,
# "Decreasing Ventromedial Prefrontal Cortex Activity During Sequential Risk-Taking: An fMRI
# Investigation of the Balloon Analog Risk Task", doi:10.3389/fnins.2012.00080, on OpenNeuro ds000001.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The version of record as served by PubMed Central (PMC3366349, JATS flattened to text),
# in full, with Tables 1 and 2 and the figure legends. The text cites no supplement. No PDF was
# supplied and no figure was seen, so no value or location below is read from a figure.
#
# Code read. None. The paper links no analysis code; its footnotes link Psychtoolbox, the OpenfMRI
# dataset page, FSL and NeuroSynth. The dataset, its page and its files were not opened.
#
# Data the paper used, as it reports them. 16 healthy right-handed volunteers (6 male, mean age 23.6,
# SD 2.9 years), all in every group analysis. Three functional runs each, of 10 min or until the
# balloons ran out (up to 300 EPI volumes per run, TR 2 s, TE 30 ms, 34 slices of 4 mm, 64 x 64, 3T
# Siemens Allegra), a T2-weighted matched-bandwidth structural scan and an MPRAGE. In each run,
# self-paced trials with red, green and blue reward balloons (maximum pumps drawn uniformly up to 8,
# 12 and 16) and a gray control balloon (up to 12 pumps, mean 6.4, no money, no explosion). Reward
# trials end in a cash-out or an explosion; the balloon starts at $0.25 and gains $0.25 per pump.
# Pumps are 1 to 3 s apart, trials 1 to 12 s apart (mean 4 s). Variables: event type and time,
# balloon colour, pump number, RT of each pump and cash-out, BOLD series. The Methods say each
# participant had at most 12 balloons of each colour; Table 1 has about 24 trials per colour, so the
# limit is read as one per run.
#
# METHOD B, behaviour (Behavioral Analysis; Results, Behavioral results; Table 1 and its note). Reward
# balloons only. For each participant, run and colour, the cell value is the average of the variable
# over the trials (or pumps) of the cell, or the count of trials for the two "number of" variables.
# "Adjusted" variables use cash-out trials only. Test: repeated measures ANOVA with factors RUN (3)
# and BALLOON (3) and their interaction. The printed degrees of freedom are whole (2,30 and 2,26), so
# no sphericity correction is applied. The paper states no alpha; p < 0.05 is the weakest level it
# calls significant. The starred variables of Table 1 (adjusted pumps, RT of adjusted pumps, cash-out
# RT) leave out the two participants with no cash-out trial in some cell. The table's means are
# collapsed across runs, then averaged over participants.
# Tolerances on the means are the standard error from the printed SD (SD over the square root of 16,
# or of 14 for the starred variables). The SD is the spread the paper gives.
# Open in Method B, with the readings the paper allows. These define what a printed number counts, so
# a match under any one combination is enough, and every reading is shown:
#   B1. Whether the press that explodes the balloon counts as a pump. (a) it does; (b) only the pumps
#       that expanded the balloon count. It bears on the variables over all pumps.
#   B2. How runs are collapsed. (a) a participant's trials (or pumps) of all runs are pooled; (b) the
#       three run averages are averaged. Counts are summed over runs.
#   B3. The participants behind the starred means. (a) the 14 of the ANOVA; (b) all 16, as the note
#       speaks of exclusion from the analysis only.
#   B4. A trial cut off by the end of a run, with neither cash-out nor explosion. (a) left out, as the
#       Methods say a trial ends in one of those two ways; (b) counted.
#
# METHOD F, imaging (Image preprocessing and registration; fMRI Analysis; fMRI Model). FSL 4.1.6. The
# first two volumes are discarded; MCFLIRT; BET; 5 mm FWHM smoothing; highpass, sigma 50 s; three-step
# FLIRT registration (EPI to matched-bandwidth structural, to MPRAGE, to MNI). Each run is modelled in
# native space with FEAT and a double-gamma HRF. The three reward colours are collapsed into one set
# of regressors (Results, Pumps, paragraph 1). Regressors:
#   Pumps Average: every pump, fixed duration equal to the average RT of all pumps of all participants.
#   Pumps Parametric: the same events and duration, weighted by pump number demeaned within the trial.
#   Pumps RT: every pump, duration equal to its own RT, orthogonalized to Pumps Average.
#   Control Average, Control Parametric, Control RT: the same for the control balloon.
#   Cash Average, Cash Parametric, Cash RT: the same for cash-outs, with the pump number of the
#     cash-out demeaned across trials.
#   Explode Average, Explode Parametric: explosions, with the pump number demeaned across trials.
#   Temporal derivatives as covariates of no interest. Inter-trial intervals are the baseline.
# The three runs are combined per participant with fixed effects. The group test (16 participants) is
# FLAME 1 with automatic outlier de-weighting. Clusters are formed at Z > 2.3 and kept at p < 0.05,
# corrected by Gaussian random field theory. "Significant" below means in that thresholded map.
# Open in Method F. The first reading of each is the MAIN MODEL. For a finding of activation, each
# other reading is run by changing that one detail of the main model; the outcome is the one all give,
# and where they differ the main model decides and the outcome is marked as resting on an assumption.
# For a finding of absence the main model alone decides and the others are shown.
#   F1. The press that explodes the balloon. (a) it is a pump event, and the explosion is a separate
#       event after it (Pumps Average is "across all pumps", and explosions had "no measured RT", so
#       they are not the press itself); (b) it is modelled as an explosion only. If the dataset records
#       one event for both, only (b) can be run.
#   F2. Head-motion regressors. (a) none, as the fMRI Model section lists the regressors and names
#       none; (b) the six MCFLIRT parameters, as the preprocessing says "FLIRT and motion correction".
#   F3. Fixed duration of cash-outs, and of explosions. The average pump RT is stated for the pump
#       regressors only. (a) the average cash-out RT for cash-outs ("three similar regressors") and the
#       average pump RT for explosions; (b) the average pump RT for both.
#   F4. The trials over which the cash-out and explosion pump numbers are demeaned. (a) those of the
#       run, as each run is modelled separately; (b) all of the participant's. With the average
#       regressor in the model this changes only the Average estimates, not the Parametric ones.
#   F5. Event onsets. The paper does not say whether they are timed from the first acquired volume or
#       the first one kept. The author settles this from the data (whether the two volumes are still in
#       the series) and shows it; onsets must line up with the volumes analysed.
#   F6. Event start. (a) the display of the balloon the participant responds to, as a duration equal to
#       the RT implies; no other reading is supported for pumps and cash-outs.
#   Standard choices, not stated in the paper: FEAT defaults for prewhitening, for filtering the model
#   and for derivatives, and the MNI152 2 mm template. All printed coordinates are even, as they are on
#   that grid. A later FSL version is a deviation, not a different method.
# Matching to Table 2. The paper gives no rule for matching clusters, so these are this file's
# operational choices:
#   C. A Table 2 peak is found when (a) its coordinate lies in a significant cluster of the same
#      contrast, or (b) a local maximum of such a cluster lies within 10 mm of it (twice the smoothing
#      kernel). Either is enough; both are shown.
#   R. A region named without a coordinate is found when a significant cluster of the contrast has
#      voxels in it, by the Harvard-Oxford cortical and subcortical atlases of FSL (maximum probability,
#      25% threshold). The labels used are given in each criterion. "Bilateral" needs both sides.
#   Cluster sizes (unit not printed, read as 2 mm voxels) are given in the criteria for comparison and
#   are not judged, as no finding rests on them. Peak Z values are judged in table2-peak-z only.
schema_version: 2
paper: doi:10.3389/fnins.2012.00080
claims:
- id: table1-pumps-by-balloon
  statement: The average number of pumps differs between the balloon colours, rising from red
    (3.13) to green (3.64) to blue (4.37).
  source: Results, Behavioral results, paragraph 1; Table 1 (Average number of all pumps); Figure 2
  quote: The average number of pumps differed significantly between the different colored balloons
  statistics:
  - test: repeated measures ANOVA, main effect of BALLOON
    statistic: F(2,30) = 12.855
    p: 0.001
    p_relation: "<"
    n: 16 participants
  expected:
  - {quantity: mean pumps per trial for red, value: 3.13, tolerance: 0.18, unit: pumps}
  - {quantity: mean pumps per trial for green, value: 3.64, tolerance: 0.30, unit: pumps}
  - {quantity: mean pumps per trial for blue, value: 4.37, tolerance: 0.35, unit: pumps}
  criterion: Method B, all reward trials, readings B1, B2 and B4. Reproduced when, under one reading,
    the BALLOON effect has p < 0.05, the means rise from red to green to blue and all three are within
    tolerance. Partially reproduced when the effect and the order hold but a mean is outside
    tolerance under every reading.
- id: table1-adjusted-pumps-by-balloon
  statement: The average number of adjusted pumps (cash-out trials only) differs between the balloon
    colours, rising from red (3.53) to green (3.99) to blue (4.82).
  source: Table 1 (Average number of adjusted pumps); Results, Behavioral results, paragraph 1
  quote: For almost all of the behavioral variables there was a significant main effect of BALLOON, but
    no effect of RUN
  statistics:
  - test: repeated measures ANOVA, main effect of BALLOON
    statistic: F(2,26) = 15.574
    p: 0.001
    p_relation: "<"
    n: 14 participants
  expected:
  - {quantity: mean adjusted pumps for red, value: 3.53, tolerance: 0.35, unit: pumps}
  - {quantity: mean adjusted pumps for green, value: 3.99, tolerance: 0.41, unit: pumps}
  - {quantity: mean adjusted pumps for blue, value: 4.82, tolerance: 0.44, unit: pumps}
  criterion: Method B, cash-out trials, readings B2 and B3; the ANOVA leaves out participants with an
    empty cell, as the Table 1 note says. Reproduced when, under one reading, the BALLOON effect has
    p < 0.05, the means rise from red to green to blue and all three are within tolerance. Partially
    reproduced when the effect and the order hold but a mean is outside tolerance under every reading.
- id: adjusted-pumps-below-tolerance
  statement: On cash-out trials participants pump fewer times on average than the balloons' average
    tolerance (3.53, 3.99 and 4.82 pumps against 4, 6 and 8), which the authors read as risk aversion.
  source: Results, Behavioral results, paragraph 1
  quote: The average number of pumps on cash-out trials was lower than the average tolerance of the
    balloons
  criterion: The paper compares the three means with 4, 6 and 8 and reports no test. Method B, adjusted
    pumps, readings B2 and B3. Reproduced when the mean is below the average tolerance for all three
    colours; partially reproduced when it is for two. The values themselves are judged in
    table1-adjusted-pumps-by-balloon.
- id: table1-number-of-trials
  statement: The number of trials differs between the balloon colours (24.44 red, 23.06 green, 24.88
    blue).
  source: Table 1 (Number of trials); Results, Behavioral results, paragraph 1
  quote: For almost all of the behavioral variables there was a significant main effect of BALLOON, but
    no effect of RUN
  statistics:
  - test: repeated measures ANOVA, main effect of BALLOON
    statistic: F(2,30) = 4.18
    p: 0.05
    p_relation: "<"
    n: 16 participants
  expected:
  - {quantity: mean number of red trials per participant, value: 24.44, tolerance: 0.89, unit: trials}
  - {quantity: mean number of green trials per participant, value: 23.06, tolerance: 0.95, unit: trials}
  - {quantity: mean number of blue trials per participant, value: 24.88, tolerance: 0.93, unit: trials}
  criterion: Method B, trial counts per run in the ANOVA and summed over runs for the means (Table 1
    note), reading B4. Reproduced when, under one reading, the BALLOON effect has p < 0.05 and the
    three means are within tolerance. Partially reproduced when only one of the two holds.
- id: table1-cashout-trials
  statement: The number of cash-out trials differs between the balloon colours, rising from red (10.88)
    to green (14.31) to blue (16.69).
  source: Table 1 (Number of cash-out trials); Results, Behavioral results, paragraph 1
  quote: For almost all of the behavioral variables there was a significant main effect of BALLOON, but
    no effect of RUN
  statistics:
  - test: repeated measures ANOVA, main effect of BALLOON
    statistic: F(2,30) = 21.57
    p: 0.001
    p_relation: "<"
    n: 16 participants
  expected:
  - {quantity: mean number of red cash-out trials, value: 10.88, tolerance: 1.18, unit: trials}
  - {quantity: mean number of green cash-out trials, value: 14.31, tolerance: 1.13, unit: trials}
  - {quantity: mean number of blue cash-out trials, value: 16.69, tolerance: 1.29, unit: trials}
  criterion: Method B, counts of cash-out trials per run in the ANOVA and summed over runs for the
    means. Reproduced when the BALLOON effect has p < 0.05, the means rise from red to green to blue
    and all three are within tolerance. Partially reproduced when the effect and the order hold but a
    mean is outside tolerance.
- id: table1-trial-win
  statement: The average sum won on a trial differs between the balloon colours, rising from red (1.13)
    to green (1.25) to blue (1.45 dollars).
  source: Table 1 (Average trial total win); Results, Behavioral results, paragraph 1
  quote: For almost all of the behavioral variables there was a significant main effect of BALLOON, but
    no effect of RUN
  statistics:
  - test: repeated measures ANOVA, main effect of BALLOON
    statistic: F(2,30) = 12.87
    p: 0.001
    p_relation: "<"
    n: 16 participants
  expected:
  - {quantity: mean win for red, value: 1.13, tolerance: 0.083, unit: US dollars}
  - {quantity: mean win for green, value: 1.25, tolerance: 0.098, unit: US dollars}
  - {quantity: mean win for blue, value: 1.45, tolerance: 0.105, unit: US dollars}
  criterion: Method B. The paper does not define the win or say which trials it averages. The balloon
    starts at $0.25 and gains $0.25 per pump (Methods, Task), and the printed means equal 0.25 times
    the adjusted pumps plus one (3.53, 3.99 and 4.82 give 1.13, 1.25 and 1.46), so the win of a
    cash-out trial is 0.25 x (pumps + 1). Readings for the means are (a) cash-out trials only, (b) all
    trials with explosions as zero; and for the win, (i) 0.25 x (pumps + 1), (ii) 0.25 x pumps, as
    the introduction says each successful pump adds $0.25. The ANOVA has 16 participants although two
    have a cell without cash-outs, so under (a) such a cell is either set to zero (the one that gives
    the printed degrees of freedom) or its participant is left out. Reproduced when, under one
    combination, the BALLOON effect has p < 0.05, the means rise from red to green to blue and all
    three are within tolerance. Partially reproduced when the effect and the order hold but a mean is
    outside tolerance under every combination.
- id: rt-no-balloon-effect
  statement: Reaction times do not differ between the balloon colours, for all pumps (0.76, 0.81 and
    0.74 s), pumps on cash-out trials (0.78, 0.81 and 0.78 s) or cash-outs (0.95, 0.88 and 0.90 s).
  source: Results, Behavioral results, paragraph 1; Table 1 (the three RT rows)
  quote: No effect of BALLOON was noted for any of the RT variables.
  statistics:
  - about: average pump RT
    test: repeated measures ANOVA, main effect of BALLOON
    statistic: F(2,30) = 2.485
    p: 0.1
    n: 16 participants
  - about: average RT of adjusted pumps
    test: repeated measures ANOVA, main effect of BALLOON
    statistic: F(2,26) = 0.388
    p: 0.68
    n: 14 participants
  - about: cash-out RT
    test: repeated measures ANOVA, main effect of BALLOON
    statistic: F(2,26) = 0.369
    p: 0.69
    n: 14 participants
  expected:
  - {quantity: pump RT for red, value: 0.76, tolerance: 0.105, unit: s}
  - {quantity: pump RT for green, value: 0.81, tolerance: 0.105, unit: s}
  - {quantity: pump RT for blue, value: 0.74, tolerance: 0.073, unit: s}
  - {quantity: adjusted pump RT for red, value: 0.78, tolerance: 0.126, unit: s}
  - {quantity: adjusted pump RT for green, value: 0.81, tolerance: 0.099, unit: s}
  - {quantity: adjusted pump RT for blue, value: 0.78, tolerance: 0.094, unit: s}
  - {quantity: cash-out RT for red, value: 0.95, tolerance: 0.216, unit: s}
  - {quantity: cash-out RT for green, value: 0.88, tolerance: 0.094, unit: s}
  - {quantity: cash-out RT for blue, value: 0.90, tolerance: 0.107, unit: s}
  criterion: A claim of absence, judged on the paper's test. Method B, BALLOON main effect for each of
    the three variables. The test uses readings B1(a) and the participants printed in Table 1 (16 for
    all pumps, 14 for the other two). Reproduced when none of the three has p < 0.05 and the nine
    means are within tolerance under one combination of B1, B2 and B3. Partially reproduced when no
    effect is found but a mean is outside tolerance under every combination. Not reproduced when any
    of the three has p < 0.05.
- id: rt-run-effect
  statement: Reaction times change over the three runs, for cash-outs (RT decreases across runs) and,
    with a smaller effect, for pumps on cash-out trials.
  source: Results, Behavioral results, paragraph 1; Table 1 (Average RT of adjusted pumps, Cash-out RT)
  quote: as seen in the significant RUN effect for the average cash-out RT (i.e., the RT decreased across
    runs) and a smaller but significant effect of the RT of pumps, but only on cash-out trials
  statistics:
  - about: cash-out RT
    test: repeated measures ANOVA, main effect of RUN
    statistic: F(2,26) = 13.468
    p: 0.001
    p_relation: "<"
    n: 14 participants
  - about: average RT of adjusted pumps
    test: repeated measures ANOVA, main effect of RUN
    statistic: F(2,26) = 3.947
    p: 0.05
    p_relation: "<"
    n: 14 participants
  criterion: Method B, RUN main effect for the two variables in the 14 participants with cash-outs in
    every cell. Reproduced when both have p < 0.05 and the mean cash-out RT of run 3 is below that of
    run 1. Partially reproduced when that holds for cash-out RT only. The direction for the pumps is
    reported, as the paper does not state it.
- id: no-run-effect
  statement: The choice variables (pumps, adjusted pumps, trials, cash-out trials and win per trial) and
    the average RT of all pumps do not change over the three runs.
  source: Results, Behavioral results, paragraph 1; Table 1 (Runs column); Figure 2 legend
  quote: There was no significant effect of RUN but there was a significant effect of BALLOON, indicating
    participants differentiated between the three types
  statistics:
  - about: average number of all pumps
    test: repeated measures ANOVA, main effect of RUN
    statistic: F(2,30) = 2.336
    p: 0.11
    n: 16 participants
  - about: average number of adjusted pumps
    test: repeated measures ANOVA, main effect of RUN
    statistic: F(2,26) = 0.986
    p: 0.38
    n: 14 participants
  - about: number of trials
    test: repeated measures ANOVA, main effect of RUN
    statistic: F(2,30) = 1.386
    p: 0.25
    n: 16 participants
  - about: number of cash-out trials
    test: repeated measures ANOVA, main effect of RUN
    statistic: F(2,30) = 2.272
    p: 0.12
    n: 16 participants
  - about: average trial total win
    test: repeated measures ANOVA, main effect of RUN
    statistic: F(2,30) = 0.717
    p: 0.49
    n: 16 participants
  - about: average pump RT
    test: repeated measures ANOVA, main effect of RUN
    statistic: F(2,30) = 1.925
    p: 0.16
    n: 16 participants
  criterion: A claim of absence, judged on the paper's test. Method B, RUN main effect for each of the
    six variables, with readings B1(a) and B4(a), and for the win reading (a)(i) of table1-trial-win
    with an empty cell set to zero. Reproduced when none has p < 0.05. Partially reproduced when the
    average number of pumps (the variable of Figure 2) shows no effect but one of the other five
    does. Not reproduced otherwise. The other readings are shown.
- id: no-balloon-run-interaction
  statement: Balloon colour and run do not interact for any of the behavioural variables.
  source: Results, Behavioral results, paragraph 1
  quote: We ran a repeated measures ANOVA with factors BALLOON and RUN to test the interaction between
    these factors but the interaction was never significant.
  criterion: A claim of absence, judged on the paper's test. Method B, RUN by BALLOON interaction for the
    eight variables of Table 1, with the readings fixed as in no-run-effect. The paper prints no
    statistics for it. Reproduced when none has p < 0.05, not reproduced when any has.
- id: fig3a-parametric-risk-regions
  statement: Activity rises with successive pumps of the reward balloons, more than for the control
    balloon, in bilateral anterior insula, dorsal anterior cingulate cortex and right dorsolateral
    prefrontal cortex.
  source: Results, Pumps, Parametric effects; Figure 3A (red); Table 2 (Pumps Parametric > Control
    Parametric)
  quote: we found significant activations in the bilateral anterior insula, dorsal anterior cingulate
    cortex (ACC), and right dorsolateral prefrontal cortex
  statistics:
  - test: FLAME 1 mixed effects, clusters at Z > 2.3
    statistic: peak Z = 4.06 (R insula), 3.9 (L insula), 3.55 (ACC), 3.31 (R frontal pole/MFG)
    p: 0.05
    p_relation: "<"
    corrected: Gaussian random field cluster extent
    n: 16 participants
  criterion: Method F, contrast Pumps Parametric minus Control Parametric. The regions are the Table 2
    peaks R anterior insula (32 20 2, 1531 voxels), L anterior insula (-30 14 -8, 635), dorsal
    anterior cingulate (6 8 46, 991) and R frontal pole/MFG (36 44 26, 439), the only right lateral
    prefrontal peak and so the text's DLPFC. Matched under C. Reproduced when all four are found;
    partially reproduced when two or three are. The RT regressors are in the model, so the result also
    bears on the Discussion's remark that the ACC and insula effects persist when controlling for RT.
- id: fig3a-vmpfc-decrease
  statement: Activity in ventromedial prefrontal cortex falls with successive pumps of the reward
    balloons, relative to the control balloon.
  source: Results, Pumps, Parametric effects; Figure 3A (blue); Table 2 (Control Parametric > Pumps
    Parametric)
  quote: when we tested the negative of this contrast (i.e., Control Parametric > Pumps Parametric ) we
    found highly focused vmPFC activation
  statistics:
  - test: FLAME 1 mixed effects, clusters at Z > 2.3
    statistic: peak Z = 4.25
    p: 0.05
    p_relation: "<"
    corrected: Gaussian random field cluster extent
    n: 16 participants
  criterion: Method F, contrast Control Parametric minus Pumps Parametric. Reproduced when the Table 2
    vmPFC peak (4 20 -16, 1867 voxels) is found under C; not reproduced otherwise. The mean Pumps
    Parametric and Control Parametric estimates in the cluster are reported, to show which of the two
    drives the difference.
- id: fig3a-temporal-decrease
  statement: The same negative contrast (Control Parametric > Pumps Parametric) also shows bilateral
    medial temporal lobe activation.
  source: Results, Pumps, Parametric effects; Figure 3A (blue); Table 2 (Control Parametric > Pumps
    Parametric)
  quote: we found highly focused vmPFC activation (Figure 3 A, Blue) as well as bilateral medial temporal
    lobe (MTL) activation
  statistics:
  - test: FLAME 1 mixed effects, clusters at Z > 2.3
    statistic: peak Z = 3.66 (L lateral OFC/temporal pole), 3.33 (R temporal pole)
    p: 0.05
    p_relation: "<"
    corrected: Gaussian random field cluster extent
    n: 16 participants
  criterion: Method F, contrast Control Parametric minus Pumps Parametric. The text says medial temporal
    lobe, while Table 2 lists L lateral OFC/temporal pole (-36 18 -34, 633 voxels) and R temporal pole
    (34 14 -36, 358). Readings are (a) both Table 2 peaks are found under C; (b) significant voxels in
    the hippocampus, amygdala or parahippocampal gyrus on both sides under R. Reproduced when either
    holds; partially reproduced when either holds on one side only.
- id: vmpfc-decrease-vs-baseline
  statement: The decrease with successive pumps in vmPFC, and in posterior cingulate, is also present
    against baseline, without the control balloons.
  source: Results, Pumps, Parametric effects
  quote: The same effect was observed in vmPFC (as well as posterior cingulate) in the Baseline > Pumps
    Parametric contrast, suggesting that this effect is not driven by the response to the control
    balloons.
  criterion: Method F, contrast minus Pumps Parametric. The paper prints no coordinates for it. The vmPFC
    is found when the Table 2 vmPFC peak of fig3a-vmpfc-decrease (4 20 -16) is found under C in this
    contrast, or under R in the Frontal Medial or Subcallosal Cortex. The posterior cingulate is found
    under R (Cingulate Gyrus, posterior division). Reproduced when both are; partially reproduced
    when only the vmPFC is.
- id: no-difference-between-balloons
  statement: Activity during pumping does not differ between the three reward balloon colours, which the
    authors say may reflect limited power.
  source: Results, Pumps, paragraph 1
  quote: we found no significant differences between the activity elicited during pumping of the different
    balloons, possibly due to power limitations arising from the limited number of trials for each
    balloon type
  criterion: A claim of absence, judged on the paper's test. Method F, main model, with the pump
    regressors separate for red, green and blue ("We separately modeled participants' pump responses
    across the three rewarded balloons"). The contrasts are not given. The test is every pairwise
    difference between colours, in both directions, of Pumps Average and of Pumps Parametric, the two
    pump effects the paper interprets. Reproduced when no contrast has a significant cluster; not
    reproduced when any has. Each contrast's largest Z is reported, and an F-test over colours is
    shown as a variant.
- id: fig3b-average-pumps
  statement: Average activity during reward pumps exceeds that during control pumps in a wide set of
    regions, including bilateral insula, dorsal ACC, caudate, lateral orbitofrontal cortex, frontal
    poles, and visual and parietal cortices.
  source: Results, Pumps, Average activity; Figure 3B (red); Table 2 (Pumps Average > Control Average)
  quote: We observed widespread and significant positive effects for average activity during pumps ... in
    bilateral insula, dorsal ACC, caudate, lateral orbito-frontal cortex (OFC), frontal poles, and the
    visual and parietal cortices
  statistics:
  - test: FLAME 1 mixed effects, clusters at Z > 2.3
    statistic: peak Z = 5.23 (R frontal cortex), 3.97 (L MFG)
    p: 0.05
    p_relation: "<"
    corrected: Gaussian random field cluster extent
    n: 16 participants
  criterion: Method F, contrast Pumps Average minus Control Average. The Table 2 peaks are R frontal
    cortex (42 52 8, 33072 voxels, a cluster that also covers the ACC, insula, caudate, frontal poles,
    supramarginal gyrus and occipital cortex) and L MFG (-52 22 38, 477), matched under C. The seven
    regions of the sentence are matched under R (Insular Cortex, bilateral; Cingulate Gyrus anterior
    division or Paracingulate Gyrus; Caudate, bilateral; Frontal Orbital Cortex; Frontal Pole,
    bilateral; an occipital label; a parietal label or Supramarginal Gyrus). Reproduced when the R
    frontal peak and all seven regions are found; partially reproduced when at least four of the seven
    regions are found.
- id: fig3b-average-control-dmn
  statement: Average activity during control pumps exceeds that during reward pumps in a wide set of
    default mode network regions in frontal, parietal and temporal cortex.
  source: Results, Pumps, Average activity; Figure 3B (blue); Table 2 (Control Average > Pumps Average)
  quote: there was widespread activation with the negative of this contrast (i.e., Control Average > Pumps
    Average ) in the default mode network ... which includes frontal, parietal, and temporal cortices
  statistics:
  - test: FLAME 1 mixed effects, clusters at Z > 2.3
    statistic: peak Z = 5.47 (L fusiform), 4.71 (L SFG)
    p: 0.05
    p_relation: "<"
    corrected: Gaussian random field cluster extent
    n: 16 participants
  criterion: Method F, contrast Control Average minus Pumps Average. The Table 2 peaks are L fusiform
    (-20 -72 -8, 44807 voxels, a cluster that also covers the posterior cingulate, postcentral gyri and
    hippocampi) and L SFG (-24 20 44, 943), matched under C. The network is not defined further, so
    its posterior midline part is matched under R as Table 2 names it (Cingulate Gyrus, posterior
    division), and frontal, parietal and temporal cortex as any label of each lobe. Reproduced when
    both peaks, the posterior cingulate and all three lobes are found; partially reproduced when the
    posterior cingulate and at least one peak are.
- id: pumps-rt-occipital
  statement: Activity related to pump RT is greater for reward than for control pumps at the occipital
    poles on both sides.
  source: Results, Pumps, Reaction time; Table 2 (Pumps RT > Control RT)
  quote: Pumps RT > Control RT revealed bilateral occipital pole activations.
  statistics:
  - test: FLAME 1 mixed effects, clusters at Z > 2.3
    statistic: peak Z = 5.05 (R occipital pole), 4.91 (L occipital pole)
    p: 0.05
    p_relation: "<"
    corrected: Gaussian random field cluster extent
    n: 16 participants
  criterion: Method F, contrast Pumps RT minus Control RT. The Table 2 peaks are R occipital pole (28 -94
    2, 2401 voxels) and L occipital pole (-26 -94 -2, 1577), matched under C. Reproduced when both are
    found; partially reproduced when one is.
- id: pumps-rt-no-negative
  statement: No region has greater RT-related activity for control than for reward pumps.
  source: Results, Pumps, Reaction time
  quote: There were no activations for the negative of this contrast (i.e., Control RT > Pumps RT ).
  criterion: A claim of absence, judged on the paper's test. Method F, main model, contrast Control RT
    minus Pumps RT. Reproduced when it has no significant cluster, not reproduced when it has. The
    largest Z and the smallest corrected cluster p are reported.
- id: cash-parametric
  statement: Activity at cash-out rises with the number of pumps at which the participant cashed out, in
    ACC and in areas including the planum temporale, precuneus and visual cortex.
  source: Results, Cash-outs, Parametric effects; Table 2 (Cash Parametric, positive)
  quote: For the parametrically modulated cash-out regressor there were clusters of activation in ACC as
    well as in areas that have not been emphasized in the reward/risk related literature (including
    planum temporale, precuneus, and visual areas).
  statistics:
  - test: FLAME 1 mixed effects, clusters at Z > 2.3
    statistic: peak Z = 3.65 (ACC), 4.02 (lingual gyrus), 3.64 (postcentral gyrus)
    p: 0.05
    p_relation: "<"
    corrected: Gaussian random field cluster extent
    n: 16 participants
  criterion: Method F, contrast Cash Parametric. The Table 2 peaks are ACC (6 28 28, 349 voxels), lingual
    gyrus (2 -86 -2, 17636, a cluster that also covers the precuneus) and postcentral gyrus (-54 -14
    22, 317), matched under C. The planum temporale is not in the table and is matched under R, as is
    the precuneus (Precuneous Cortex). Reproduced when the three peaks and both regions are found;
    partially reproduced when the ACC peak or the lingual peak is found.
- id: cash-parametric-no-negative
  statement: No region's activity at cash-out falls with the number of pumps.
  source: Results, Cash-outs, Parametric effects
  quote: No regions showed a negative correlation with the parametrically modulated cash-out regressor.
  criterion: A claim of absence, judged on the paper's test. Method F, main model, contrast minus Cash
    Parametric. Reproduced when it has no significant cluster, not reproduced when it has. The largest
    Z and the smallest corrected cluster p are reported.
- id: fig4a-cash-average
  statement: Cash-outs activate cingulate cortex, bilateral insula and the striatum, among other regions.
  source: Results, Cash-outs, Average activity; Figure 4A; Table 2 (Cash Average, positive)
  quote: Cash-out events led to significant activations across many dopamine-innervated regions including
    cingulate cortex, bilateral insula, and striatal regions
  statistics:
  - test: FLAME 1 mixed effects, clusters at Z > 2.3
    statistic: peak Z = 6.73
    p: 0.05
    p_relation: "<"
    corrected: Gaussian random field cluster extent
    n: 16 participants
  criterion: Method F, contrast Cash Average. Table 2 has one cluster (107468 voxels, peak -38 -62 -20,
    labelled R occipital fusiform gyrus although x is negative, which is left in the table's other
    rows), listed as covering the cingulate, insula, caudate and putamen. The regions of the sentence
    are matched under R (a Cingulate Gyrus label; Insular Cortex, bilateral; Caudate or Putamen).
    Reproduced when all three are found; partially reproduced when two are. Whether the printed
    fusiform peak is found, at x of -38 and of 38, is reported.
- id: cash-average-no-negative
  statement: No region is less active than baseline during cash-outs.
  source: Results, Cash-outs, Average activity
  quote: No regions showed a negative correlation with average activity during cash-outs.
  criterion: A claim of absence, judged on the paper's test. Method F, main model, contrast minus Cash
    Average. Reproduced when it has no significant cluster, not reproduced when it has. The largest Z
    and the smallest corrected cluster p are reported.
- id: fig4b-cash-rt
  statement: Cash-out activity related to cash-out RT is seen in visual and parahippocampal areas and in
    bilateral anterior insula, middle frontal gyrus and dorsal ACC.
  source: Results, Cash-outs, Reaction time; Figure 4B; Table 2 (Cash RT, positive)
  quote: was seen in visual areas, parahippocampal areas and also in regions previously related to risk
    including bilateral anterior insula, middle frontal gyrus (MFG), and dorsal ACC
  statistics:
  - test: FLAME 1 mixed effects, clusters at Z > 2.3
    statistic: peak Z = 5.43 (L occipital), 5.2 (R occipital), 3.61 (L hippocampus), 3.5 (L precentral
      gyrus)
    p: 0.05
    p_relation: "<"
    corrected: Gaussian random field cluster extent
    n: 16 participants
  criterion: Method F, contrast Cash RT. The Table 2 peaks are L occipital cortex (-30 -88 -2, 16504
    voxels), R occipital cortex (38 -84 -8, 5230), L hippocampus (-22 -28 -6, 1357) and L precentral
    gyrus (-46 -2 34, 543), matched under C. The risk regions have no coordinates and are matched
    under R (Insular Cortex, bilateral; Middle Frontal Gyrus; Cingulate Gyrus anterior division or
    Paracingulate Gyrus). Reproduced when the two occipital peaks, the hippocampal peak and the three
    risk regions are found; partially reproduced when an occipital peak and at least one risk region
    are.
- id: cash-rt-no-negative
  statement: No region's cash-out activity is negatively related to cash-out RT.
  source: Results, Cash-outs, Reaction time
  quote: No regions showed a negative correlation with average activity modulated by actual cash-out RT.
  criterion: A claim of absence, judged on the paper's test. Method F, main model, contrast minus Cash RT.
    Reproduced when it has no significant cluster, not reproduced when it has. The largest Z and the
    smallest corrected cluster p are reported.
- id: fig5a-explosion-parametric
  statement: Activity at explosions rises with the number of pumps made, in anterior and posterior
    cingulate cortex and right inferior frontal gyrus.
  source: Results, Explosions, Parametric effects; Figure 5A; Table 2 (Explosions Parametric, positive)
  quote: For parametrically modulated activity during explosions, we observed activations in the anterior
    and posterior cingulate cortex, and right inferior frontal gyrus
  statistics:
  - test: FLAME 1 mixed effects, clusters at Z > 2.3
    statistic: peak Z = 4.01 (anterior cingulate), 3.74 (cingulate), 3.28 (R insula)
    p: 0.05
    p_relation: "<"
    corrected: Gaussian random field cluster extent
    n: 16 participants
  criterion: Method F, contrast Explode Parametric. The anterior cingulate is the Table 2 peak 0 24 28
    (1993 voxels) and the posterior cingulate the peak 0 -14 34 (1266), matched under C. Table 2 has
    no right inferior frontal peak; its nearest is R insula (36 10 0, 799). The right inferior frontal
    gyrus is read as (a) that peak, under C, or (b) the right Inferior Frontal Gyrus labels, under R.
    Reproduced when both cingulate peaks and the inferior frontal region under either reading are
    found; partially reproduced when two of the three are. The table's other clusters, lingual gyrus
    (4 -80 -12, 17434), L cerebellum (-12 -64 -42, 540) and R superior parietal lobule (24 -56 50,
    285), are reported.
- id: explosion-parametric-no-negative
  statement: No region's activity at explosions falls with the number of pumps.
  source: Results, Explosions, Parametric effects
  quote: No regions showed a negative correlation with parametrically modulated explosion activity.
  criterion: A claim of absence, judged on the paper's test. Method F, main model, contrast minus Explode
    Parametric. Reproduced when it has no significant cluster, not reproduced when it has. The largest
    Z and the smallest corrected cluster p are reported.
- id: fig5b-explosion-average
  statement: Explosions activate bilateral insula, ACC, parietal cortex and superior frontal gyrus.
  source: Results, Explosions, Average activity; Figure 5B (red); Table 2 (Explosions Average, positive)
  quote: During explosions, activity was seen in bilateral insula, ACC, parietal, and superior frontal
    gyrus
  statistics:
  - test: FLAME 1 mixed effects, clusters at Z > 2.3
    statistic: peak Z = 6.61 (L occipital fusiform), 4.77 (R precentral), 4.41 (L precentral), 4.48 (L
      insula)
    p: 0.05
    p_relation: "<"
    corrected: Gaussian random field cluster extent
    n: 16 participants
  criterion: Method F, contrast Explode Average. Table 2 lists L occipital fusiform gyrus (-26 -86 -12,
    32785 voxels), R precentral gyrus (48 6 24, 8465), L precentral gyrus (-48 0 38, 1721) and L
    insula (-30 16 -8, 1642); it gives no coordinate for the right insula, ACC, parietal cortex or
    superior frontal gyrus. The four regions of the sentence are matched under R (Insular Cortex,
    bilateral; Cingulate Gyrus anterior division or Paracingulate Gyrus; a parietal label or
    Supramarginal Gyrus; Superior Frontal Gyrus). Reproduced when all four are found; partially
    reproduced when two or three are. Which Table 2 peaks are found under C is reported.
- id: fig5b-explosion-vmpfc-negative
  statement: Activity in vmPFC is below baseline during explosions.
  source: Results, Explosions, Average activity; Figure 5B (blue); Table 2 (Explosions Average, negative)
  quote: The activation for the negative of this contrast was focused within vmPFC.
  statistics:
  - test: FLAME 1 mixed effects, clusters at Z > 2.3
    statistic: peak Z = 3.61
    p: 0.05
    p_relation: "<"
    corrected: Gaussian random field cluster extent
    n: 16 participants
  criterion: Method F, contrast minus Explode Average. Reproduced when the Table 2 vmPFC peak (-6 38 -12,
    504 voxels, the only negative cluster listed) is found under C and no other significant cluster is
    larger; partially reproduced when it is found but a larger one lies elsewhere.
- id: explosion-no-ventral-striatum
  statement: Explosions produce neither an increase nor a decrease of activity in the ventral striatum,
    so there is no sign of a negative prediction error signal.
  source: Results, Explosions, Average activity
  quote: we observed no positive or negative activity in the ventral striatum (i.e., no indication of a
    negative prediction error signal)
  criterion: A claim of absence, judged on the paper's test, the whole-brain corrected maps of Explode
    Average and its negative (Method F, main model). The paper does not define the ventral striatum;
    the nucleus accumbens of the Harvard-Oxford subcortical atlas (detail R, both sides) is used.
    Reproduced when neither map has a significant voxel in it, not reproduced when either has. The
    mean estimate and largest and smallest Z in the region are reported, and a wider region that adds
    the caudate and putamen below z = 0 is shown as a variant.
- id: table2-peak-z
  statement: The significant clusters of the eleven contrasts of Table 2 have peak Z values between 3.04
    and 6.73 at the listed coordinates.
  source: Table 2
  inferred: The numbers are in Table 2 only; no sentence states them.
  expected:
  - {quantity: Pumps Parametric > Control Parametric; R anterior insula (32 20 2), value: 4.06, tolerance: 0.406, unit: Z}
  - {quantity: Pumps Parametric > Control Parametric; L anterior insula (-30 14 -8), value: 3.9, tolerance: 0.39, unit: Z}
  - {quantity: Pumps Parametric > Control Parametric; dorsal anterior cingulate (6 8 46), value: 3.55, tolerance: 0.355, unit: Z}
  - {quantity: Pumps Parametric > Control Parametric; intracalcarine/lingual (2 -78 0), value: 4.11, tolerance: 0.411, unit: Z}
  - {quantity: Pumps Parametric > Control Parametric; R frontal pole/MFG (36 44 26), value: 3.31, tolerance: 0.331, unit: Z}
  - {quantity: Control Parametric > Pumps Parametric; vmPFC (4 20 -16), value: 4.25, tolerance: 0.425, unit: Z}
  - {quantity: Control Parametric > Pumps Parametric; L lateral OFC/temporal pole (-36 18 -34), value: 3.66, tolerance: 0.366, unit: Z}
  - {quantity: Control Parametric > Pumps Parametric; R temporal pole (34 14 -36), value: 3.33, tolerance: 0.333, unit: Z}
  - {quantity: Pumps Average > Control Average; R frontal cortex (42 52 8), value: 5.23, tolerance: 0.523, unit: Z}
  - {quantity: Pumps Average > Control Average; L MFG (-52 22 38), value: 3.97, tolerance: 0.397, unit: Z}
  - {quantity: Control Average > Pumps Average; L fusiform (-20 -72 -8), value: 5.47, tolerance: 0.547, unit: Z}
  - {quantity: Control Average > Pumps Average; L SFG (-24 20 44), value: 4.71, tolerance: 0.471, unit: Z}
  - {quantity: Pumps RT > Control RT; R occipital pole (28 -94 2), value: 5.05, tolerance: 0.505, unit: Z}
  - {quantity: Pumps RT > Control RT; L occipital pole (-26 -94 -2), value: 4.91, tolerance: 0.491, unit: Z}
  - {quantity: Cash Parametric; ACC (6 28 28), value: 3.65, tolerance: 0.365, unit: Z}
  - {quantity: Cash Parametric; lingual gyrus (2 -86 -2), value: 4.02, tolerance: 0.402, unit: Z}
  - {quantity: Cash Parametric; postcentral gyrus (-54 -14 22), value: 3.64, tolerance: 0.364, unit: Z}
  - {quantity: Cash Average; occipital fusiform gyrus (-38 -62 -20), value: 6.73, tolerance: 0.673, unit: Z}
  - {quantity: Cash RT; L occipital cortex (-30 -88 -2), value: 5.43, tolerance: 0.543, unit: Z}
  - {quantity: Cash RT; R occipital cortex (38 -84 -8), value: 5.2, tolerance: 0.52, unit: Z}
  - {quantity: Cash RT; L hippocampus (-22 -28 -6), value: 3.61, tolerance: 0.361, unit: Z}
  - {quantity: Cash RT; L precentral gyrus (-46 -2 34), value: 3.5, tolerance: 0.35, unit: Z}
  - {quantity: Explode Parametric; anterior cingulate (0 24 28), value: 4.01, tolerance: 0.401, unit: Z}
  - {quantity: Explode Parametric; lingual gyrus (4 -80 -12), value: 5.12, tolerance: 0.512, unit: Z}
  - {quantity: Explode Parametric; cingulate gyrus (0 -14 34), value: 3.74, tolerance: 0.374, unit: Z}
  - {quantity: Explode Parametric; R insula (36 10 0), value: 3.28, tolerance: 0.328, unit: Z}
  - {quantity: Explode Parametric; L cerebellum (-12 -64 -42), value: 3.92, tolerance: 0.392, unit: Z}
  - {quantity: Explode Parametric; R superior parietal lobule (24 -56 50), value: 3.04, tolerance: 0.304, unit: Z}
  - {quantity: Explode Average; L occipital fusiform gyrus (-26 -86 -12), value: 6.61, tolerance: 0.661, unit: Z}
  - {quantity: Explode Average; R precentral gyrus (48 6 24), value: 4.77, tolerance: 0.477, unit: Z}
  - {quantity: Explode Average; L precentral gyrus (-48 0 38), value: 4.41, tolerance: 0.441, unit: Z}
  - {quantity: Explode Average; L insula (-30 16 -8), value: 4.48, tolerance: 0.448, unit: Z}
  - {quantity: Explode Average negative; vmPFC (-6 38 -12), value: 3.61, tolerance: 0.361, unit: Z}
  criterion: Method F. For each of the 33 rows of Table 2 with a coordinate, the value compared is the
    largest Z of the contrast's significant voxels within 10 mm of the coordinate (detail C). A row
    with no such voxel does not match. Reproduced when all 33 are within 10%; partially reproduced
    when at least 17, more than half, are. The cluster sizes are shown beside those of the table. The
    readings of Method F are run as for the other activation claims.
- id: neurosynth-vmpfc-terms
  statement: In the NeuroSynth database, activation at the coordinate nearest the vmPFC peak (4 24 -16)
    has a higher posterior probability for the terms "choice" (0.88) and "losses" (0.84) than for
    "resting state" (0.76).
  source: Discussion, paragraph 7 (the two caveats)
  quote: has a very high posterior probability of terms associated with choice [P("choice" present in paper
    | activation) = 0.88] and losses (posterior probability of "losses" = 0.84) ... the association of
    the same voxel with the term "resting state" is weaker (posterior probability = 0.76)
  data: elsewhere
  where: NeuroSynth database, www.neurosynth.org (footnote 4); the paper gives no version or access date
  expected:
  - {quantity: posterior probability of choice, value: 0.88, tolerance: 0.088}
  - {quantity: posterior probability of losses, value: 0.84, tolerance: 0.084}
  - {quantity: posterior probability of resting state, value: 0.76, tolerance: 0.076}
  criterion: The posterior probability of each term given activation, from the NeuroSynth term maps at MNI
    4 24 -16. The database version is not stated, so the earliest public release is used, the one
    nearest the paper's date, and later ones are shown. The prior is not stated either; NeuroSynth's
    default uniform prior of 0.5 is a standard choice. Reproduced when all three values are within
    tolerance and "resting state" is the lowest; partially reproduced when only the order holds.
EOF
python tools/claims_check.py claims/schonberg-2012.yaml paper/10.3389-fnins.2012.00080.txt
grep -niE "—|\brather\b" claims/schonberg-2012.yaml
python - <<'E'
import yaml
d=yaml.safe_load(open('claims/schonberg-2012.yaml'))['claims']
print(len(d),{k:sum(k in c for c in d) for k in('quote','inferred','statistics','expected','criterion')},len(d[-2]['expected']))
E
git status --short; sed -n 730,775p paper/*.txt | cut -c1-90
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -i 's/^# Claims for Schonberg, Fox, Mumford, Congdon, Trepel & Poldrack (2012), Frontiers in Neuroscience,/# Claims for Schonberg et al. (2012), Frontiers in Neuroscience,/; s/^    the introduction says each successful pump adds \$0.25\. The ANOVA/    the Figure 1 legend says each successful pump adds $0.25. The ANOVA/' claims/schonberg-2012.yaml
sed -n 1,4p claims/schonberg-2012.yaml; grep -n "Figure 1 legend" claims/schonberg-2012.yaml
python tools/claims_check.py claims/schonberg-2012.yaml paper/10.3389-fnins.2012.00080.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/schonberg-2012.yaml`. The checker reports 0 problems on schema, quotes and p-values.

**Text read.** I read the version of record from PubMed Central (PMC3366349) in full, with Methods, Tables 1 and 2 and the legends. The paper cites no supplement and links no analysis code. No PDF was supplied, so I saw no figure and took no value from one. I did not open the dataset or its page.

**Counts.** There are 32 claims: 10 behavioural, 21 imaging and 1 on NeuroSynth.
- 31 have quotes. The other (`table2-peak-z`) is marked `inferred`, because its numbers appear only in a table.
- 20 have statistics, 8 have expected values, and all 32 have criteria.
- 10 are claims of absence, judged on the paper's own test.

**Details the paper leaves open, with the readings named**

Behaviour:
- **Exploding press:** counted as a pump, or not.
- **Collapsing over runs:** trials pooled, or run averages averaged.
- **Starred means in Table 1:** 14 participants, or all 16.
- **Trials cut off by the end of a run:** left out, or counted.
- **Win per trial:** never defined. The printed means fit 0.25 x (pumps + 1) on cash-out trials. The other readings are 0.25 x pumps, and all trials with explosions as zero. Cells with no cash-outs are set to zero, or their participant is dropped.

Imaging:
- **Exploding press:** a pump event followed by an explosion, or an explosion only.
- **Motion regressors:** none, or the six MCFLIRT parameters.
- **Fixed duration of cash-outs and explosions:** average cash-out RT for cash-outs and average pump RT for explosions, or average pump RT for both.
- **Demeaning of cash-out and explosion pump numbers:** within the run, or across all of a participant's trials.
- **Onset timing:** from the first acquired volume, or the first one kept. The author settles this from the data.
- **Balloon colour comparison:** the contrasts are not given, so all pairwise differences are tested.
- **Ventral striatum:** not defined, so the nucleus accumbens is used, with a wider region as a variant.

**My own choices, for the second reader to check.** The paper gives no rule for these:
- A Table 2 peak counts as found if it lies in a significant cluster, or within 10 mm of a local maximum of one.
- Regions named without coordinates use the Harvard-Oxford atlas.
- Partial-reproduction thresholds are mine.
- Tolerances on the Table 1 means are standard errors derived from the printed SDs.
- Cluster sizes are reported but not judged.

**Missing or inconsistent in the paper**
- No coordinates are given for Baseline > Pumps Parametric, and no statistics for the balloon by run interaction.
- No NeuroSynth version is given.
- The text and Table 2 disagree on two regions. The text says medial temporal lobe where the table has temporal pole, and right inferior frontal gyrus where the table has right insula. Both readings are allowed.
- One "R" fusiform peak in Table 2 has a negative (left) x coordinate.
- The Methods allow at most 12 balloons per colour, but Table 1 shows about 24. I read the limit as per run.

## End of run

12 turns, 4 minutes, $1.45 at API prices, result: success.
