# mcguire-2014 · claims · run 53054076247

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -60; wc paper/*.txt
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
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
grep -n '^#' docs/protocol.md; awk '/^#+ .*[Rr]eader/{p=1;print;next} /^## /{p=0} p' docs/protocol.md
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
[... 156 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper claims; wc paper/*.txt; cat schemas/claims.schema.json; ls claims | grep -i mcg; head -c 1500 paper/*.txt; grep -rl ds003772 --include=* . 2>/dev/null | grep -v '^./.git/' | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; cat schemas/claims.schema.json; ls claims papers papers/datasets| grep -i mcg; head -c 1500 paper/*.txt; grep -rl ds003772 docs papers claims targets* *.yaml 2>/dev/null | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 29500 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +29400 paper/*.txt | head -c 29500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +58800 paper/*.txt | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +87700 paper/*.txt; cat papers/match/openneuro-ds003772.yaml papers/datasets/mcguire-2014.yaml; grep -n -A12 'mcguire-2014\|2014.10.013' papers/manifest.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -90 claims/mcguire-2016.yaml; head -70 claims/aminoff-2015.yaml; grep -lE "Table S[0-9]+ .*(not|missing)" claims/*.yaml | head -5; grep -hE -A2 "supplement.*(not (held|stored|under|in)|missing|absent)" claims/*.yaml | head -40
```

```
# Claims for McGuire, Telian, Laboy-Juarez, Miyashita, Lee, Smith & Feldman (2016), PLoS Biology
# 14(8) e1002549, on CRCNS ssc-4.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-11-10,
# protocol pilot-14 as stated in docs/protocol.md. The writer did not look at the dataset's data or
# files; only its title and the summary of its data descriptor were read, to know which experiments
# it holds.
#
# Text read: the version of record (open access), full text as served by Europe PMC (PMC5004814,
# JATS XML flattened), with the Methods and the legends of the supporting information (S1 to S7
# Figs, S1 Table, S1 and S2 Data). The contents of S1 Table (baseline firing rates by layer and unit
# type, DOCX) and of S1 and S2 Data (XLSX) are not in the text; no claim rests on numbers found only
# there. No PDF was supplied, so no figure could be read. Table 1 is garbled in the text: its
# sequence rows read "FFF 34 120 65.7 Right", "FMS 34 132 54.4 Right", "SMF 34 132 54.7 Left", "SSS
# 34 148 44.6 Left" under headers that do not fit. They are read here as interpulse interval (ms),
# duration (ms, matching the 120 to 148 ms of the Results), mean speed (mm/s, ordered as the
# Results say) and rewarded port.
#
# Code read: none. The paper links no code. The Methods say the regression was run in Matlab and
# the decoders in Python with scikit-learn; neither script is published.
#
[... 185 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 215,374p docs/protocol.md; git log --oneline | head -3; grep -n -i 'inset\|edge\|quadratic\|http' paper/*.txt | cut -c1-300 | head -30
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > claims/mcguire-2014.yaml <<'EOF'
# Claims for McGuire, Nassar, Gold & Kable (2014), "Functionally Dissociable Influences on Learning
# Rate in a Dynamic Environment", Neuron, doi:10.1016/j.neuron.2014.10.013, on OpenNeuro ds003772.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md.
#
# Text read: the accepted author manuscript as served by PubMed Central (PMC4437663, JATS XML
# flattened), with the main text, the Experimental procedures, Tables 1 and 2, and the legends of
# Figures S1 to S5, Table S1 and Movie S1. It is not the copyedited version of record. Not supplied:
# the contents of Table S1 (clusters of each single GLM term) and every figure image, including the
# regression equation printed inside Figure 2C. No PDF was supplied. The Results name in words the
# regions Table S1 lists, and the claims rest on those words; no claim gives a number from Table S1.
# Code: the paper links no analysis code. It links two display toolboxes (MGL, SnowDots) and names
# FSL, AFNI, Matlab, Freesurfer and Paraview, which are general tools. No open detail is settled by
# code.
# Seen of the dataset: no data and no file listing. The registry's record of the match between paper
# and dataset (papers/match/openneuro-ds003772.yaml) was read. It says the dataset holds the scans
# and task events of the 32 participants, four 120-trial runs each, and has no files of the
# follow-up eye-tracking session. No criterion was changed for that.
#
# Data the paper used (Experimental procedures).
# - 32 participants analysed (17 female, mean age 22.4, SD 3.0, range 18 to 30). Two more were
#   excluded, one for head movement and one for learning rates consistently above 1.
# - Four runs of 120 trials in the scanner. Runs alternate low noise (SD 10) and high noise (SD 25),
#   order counterbalanced. Positions run from 0 to 300 screen units. Bag positions are Gaussian
#   around the helicopter position; that mean is redrawn from a uniform distribution at change
#   points (probability 0 for three trials after a change point, then 0.125 per trial).
# - Each trial: 3 s to place the bucket, then the bag drops; trial onset asynchrony 4.6 s. Reward
#   (positive or neutral coins) is random per trial and shown only after the prediction.
# - Variables needed per trial: bucket position (prediction B), bag position (outcome X), helicopter
#   position (generative mean), noise SD, reward value, time of the bag drop, and whether the bucket
#   was collected from the home position.
# - Images: 3T, T1-weighted MPRAGE; EPI with 3 mm isotropic voxels, 42 slices, TR 2.5 s, 226 images
#   per run; fieldmaps (TE 2.69 and 5.27 ms).
# - Follow-up session outside the scanner: 13 of the participants, same task, four 120-trial runs,
#   eye tracking at 60 Hz (10 usable for eye tracking).
#
# Shared methods, cited in the criteria by letter.
# M1 Normative model (Normative model, Equations 2 to 6). delta = X - B. CPP = U*H / (U*H +
#    N(X | B, sigma_t^2)*(1 - H)), with U = 1/300. Learning rate = CPP + RU*(1 - CPP). B moves by
#    learning rate times delta. RU on the next trial = V / (V + sigma_N^2), with V = CPP*sigma_N^2 +
#    (1 - CPP)*RU*sigma_N^2 + CPP*(1 - CPP)*(delta*(1 - RU))^2. H = 0.1; sigma_N = 10 or 25 by run.
#    The model's own belief B and delta are used, not the participant's: the paper "simulated
#    behavior from this normative model over each sequence of stimuli". The variance of the
#    predictive distribution follows from RU being the fraction of predictive variance due to
#    uncertainty about the mean, so sigma_t^2 = sigma_N^2 / (1 - RU).
# M2 Behavioural regression (Regression model; Figure 2C legend), ordinary linear regression per
#    participant over the four runs. Update (B[t+1] - B[t]) on an intercept, delta (fixed learning
#    rate, beta1), CPP*delta (beta2), RU*(1 - CPP)*delta (beta3), reward*delta (beta4), and the edge
#    term. Here delta and update are the participant's; CPP and RU come from M1. The last trial of a
#    run has no update.
# M3 Group tests of coefficients: signed-rank test against zero over participants. The paper does not
#    say one or two sided; two-sided is the standard choice taken. Nested models: the F statistic of
#    the model comparison per participant, z-transformed, then the signed-rank test. The transform is
#    taken as the standard one, F to p to standard normal deviate.
# M4 Invalid trials (fMRI analysis, paragraph 3): the bucket was not collected from the home position,
#    or was placed more than 30 units outside the range between the last prediction and the outcome;
#    also the trial after either.
# M5 Preprocessing (MRI data acquisition and preprocessing, paragraph 2): slice timing to the midpoint
#    of the acquisition, MCFLIRT, boundary-based registration with fieldmap undistortion, FNIRT to
#    MNI, 3dDespike, 6 mm FWHM smoothing, scaling by one grand mean per run.
# M6 First-level GLM (fMRI analysis, paragraphs 1 to 3): ordinary least squares on the four runs
#    concatenated; per run a constant, Legendre polynomials of order 1 to 4 and 6 motion parameters.
#    Each bag drop is a 1 s event convolved with an HRF, with five modulators z-scored over the
#    participant's trials before convolution: outcome position, CPP, RU, reward value (binary), and
#    residual update. Single-trial regressors for the first and last trial of each run and for
#    invalid trials. All pairwise contrasts of CPP, RU and reward.
# M7 Group maps (fMRI analysis, paragraph 4): one-sample t map, cluster-defining threshold p < 0.001,
#    cluster mass, sign-flipping permutation (randomise, 5000 iterations), corrected p < 0.05
#    two-tailed. Conjunctions keep voxels that pass in every constituent map with the same sign, in
#    clusters of at least 10 contiguous voxels.
# M8 Common ROIs: the seven positive clusters of the three-way conjunction (Table 2).
# M9 Single-trial amplitudes (fMRI analysis, last paragraph): the ROI's time course, with effects of
#    baseline, CPP, RU and reward regressed out, then one amplitude per trial (Mumford et al., 2012).
#
# Matching of regions. The paper prints peaks for Tables 1 and 2 only. A printed cluster counts as
# found when the map computed here has a surviving voxel of the right sign within 15 mm of the printed
# peak. 15 mm is the radius the paper itself uses for a region around a peak (fMRI analysis, last
# paragraph); that it is used for matching is a choice of this file, as the paper has no replication
# rule. Regions named only in words are located with the Harvard-Oxford atlas (and the FSL MNI
# cerebellar atlas), a standard choice, and count as found when a surviving voxel lies inside.
# Cluster sizes and peak t values are shown beside the printed ones and are not judged.
#
# Details the paper leaves open, with the readings its text allows. The notebook runs each reading that
# can change an outcome.
# O1 Start of each run in M1. (a) The first outcome is taken as a change point (CPP = 1, so the next
#    belief is that outcome and the next RU is 0.5); (b) the belief starts at the centre, 150, with RU
#    0.5 and is updated by the equations.
# O2 Edge term in M2, "quadratic-weighted". Its equation is in the Figure 2C image, not supplied.
#    Taken as signed squared distance from the centre, positive towards the centre, of (a) the
#    current outcome X or (b) the current prediction B. Its scale is not given.
# O3 Reward coding in M2. (a) 1 and 0; (b) +1 and -1. The first gives twice the beta4 of the second,
#    and beta1 shifts with it.
# O4 Trials in M2. The invalid-trial rule is given for the fMRI analysis only. (a) Invalid trials left
#    out; (b) all trials with an update kept.
# O5 HRF in M6, "an HRF" (a "canonical HRF" in the Figure S2 legend). (a) AFNI's BLOCK or GAM shape,
#    as 3dDeconvolve was used; (b) the double-gamma canonical HRF.
# O6 Residual update in M6. The residual of M2 is in signed screen units, while the Results say the term
#    encodes whether the learning rate was higher or lower than predicted. (a) Residual times the
#    sign of delta; (b) residual divided by delta.
# O7 Single-trial estimates in M9. The cited paper compares estimators. (a) One GLM per trial (LSS);
#    (b) one GLM with a regressor per trial (LSA).
# O8 ROI value. The paper does not say how voxels are combined. The mean over the ROI's voxels is the
#    standard choice taken.
# O9 z-scoring in M6. (a) Over all the participant's trials, as worded; (b) over the valid trials that
#    the modulated regressor holds.
# Standard choices, not expected to matter: 26-neighbour clusters, a group mask of voxels with data in
# every participant, and the random seed.
#
# Tolerances. Where the paper gives a median with an IQR, the tolerance is half the IQR's width, the
# spread the paper states. Otherwise it is 10% unless a reason is given. "Under one reading" means one
# combination of the readings listed, the same for every part of the claim.
#
# Oddities in the text. The Results call one common region right lateral PFC; Table 2 calls it the R
# inferior frontal junction. The Results cite a Figure 5C, but the legend has the reward values at the
# right of 5B.
schema_version: 2
paper: doi:10.1016/j.neuron.2014.10.013
claims:
- id: fig2c-cpp-learning
  statement: Participants learned more from surprising outcomes; the behavioural coefficient for
    change-point probability is positive (median 0.53).
  source: Results, Behavioral results, paragraph 3; Figure 2C
  quote: participants learned more when outcomes were surprising as indexed by CPP (median
    coefficient=0.53, IQR 0.40 to 0.76, signed-rank p <0.001)
  statistics:
  - test: signed-rank
    p: 0.001
    p_relation: "<"
    n: 32 participants
  expected:
  - quantity: median CPP coefficient (beta2) over participants
    value: 0.53
    tolerance: 0.18
  criterion: M1 and M2, tested as M3, under the readings of O1, O2, O3 and O4. Reproduced when, under
    one reading, the median is within tolerance and the signed-rank test has p < 0.001 with a
    positive median. Partially reproduced when the coefficient is positive at p < 0.05 but one of
    these two fails.
- id: fig2c-ru-learning
  statement: Participants learned more when their beliefs were more uncertain; the behavioural
    coefficient for relative uncertainty is positive (median 0.32).
  source: Results, Behavioral results, paragraph 3; Figure 2C
  quote: when beliefs were more uncertain as indexed by RU (median=0.32, IQR 0.11 to 0.44,
    signed-rank p <0.001
  statistics:
  - test: signed-rank
    p: 0.001
    p_relation: "<"
    n: 32 participants
  expected:
  - quantity: median RU coefficient (beta3) over participants
    value: 0.32
    tolerance: 0.165
  criterion: As fig2c-cpp-learning, for the RU*(1 - CPP)*delta term of M2.
- id: fig2c-fixed-learning-rate
  statement: Participants deviated from the normative model with a tendency to use less flexible
    learning rates; the fixed learning-rate coefficient is positive (median 0.39).
  source: Results, Behavioral results, paragraph 3; Figure 2C
  quote: participants also deviated from the model with a tendency to use less-flexible learning
    rates (median fixed learning-rate coefficient=0.39, IQR 0.22 to 0.48, signed-rank p <0.001)
  statistics:
  - test: signed-rank
    p: 0.001
    p_relation: "<"
    n: 32 participants
  expected:
  - quantity: median fixed learning-rate coefficient (beta1) over participants
    value: 0.39
    tolerance: 0.13
  criterion: As fig2c-cpp-learning, for the delta term of M2.
- id: fig2c-reward-learning
  statement: Participants modulated their learning by reward value, which was irrelevant to the task;
    the reward coefficient is positive (median 0.03).
  source: Results, Behavioral results, paragraph 3; Figure 2C
  quote: to modulate learning based on the irrelevant factor of reward value (median reward
    coefficient=0.03, IQR 0 to 0.05, signed-rank p <0.001
  statistics:
  - test: signed-rank
    p: 0.001
    p_relation: "<"
    n: 32 participants
  expected:
  - quantity: median reward coefficient (beta4) over participants
    value: 0.03
    tolerance: 0.025
  criterion: As fig2c-cpp-learning, for the reward*delta term of M2. The value is not multiplied by the
    factor of 5 used in Figure 2C for display.
- id: behavior-regression-fit
  statement: The behavioural regression fits trial-by-trial updates very well (median r2 0.967).
  source: Results, Behavioral results, paragraph 3
  quote: The overall regression fit behavior very well (median r 2 =0.967, inter-quartile range [IQR]
    0.949 to 0.979)
  expected:
  - quantity: median over participants of the r2 of the full regression
    value: 0.967
    tolerance: 0.015
  criterion: The r2 of M2 per participant, under the readings of O1 to O4. Reproduced when the median
    is within tolerance under one reading.
- id: behavior-bias-and-edge
  statement: Updates carry a rightward bias, towards the joystick's home position (positive intercept,
    median 0.32), and a tendency to avoid the edges of the display (positive edge term).
  source: Experimental procedures, Behavioral analysis, Regression model
  quote: Results showed a positive effect for the intercept term (median=0.32, IQR −0.04 to 0.73,
    signed-rank p =0.004), indicating a rightward bias (toward the joystick’s home position). The
    edge-effect term also received positive coefficients (median=1.37, IQR 0.42 to 3.22, signed-rank p
    <0.001)
  statistics:
  - about: intercept against zero
    test: signed-rank
    p: 0.004
    n: 32 participants
  - about: edge-effect coefficient against zero
    test: signed-rank
    p: 0.001
    p_relation: "<"
    n: 32 participants
  expected:
  - quantity: median intercept over participants
    value: 0.32
    tolerance: 0.385
    unit: screen units
  criterion: Intercept and edge term of M2, tested as M3, under the readings of O1 to O4. Reproduced
    when, under one reading, the median intercept is within tolerance, and both terms are positive
    with p < 0.05. Partially reproduced when only one term is positive with p < 0.05. The printed
    edge coefficient (1.37) is not judged, as the paper's text does not give the term's scale; the
    value with distance divided by the half-width of 150 is shown beside it.
- id: behavior-variants-equivalent
  statement: The behavioural results are equivalent when main effects of each term are added, when
    predictors are mean-centred before the interactions are formed, or when high-noise and low-noise
    runs are analysed separately.
  source: Experimental procedures, Behavioral analysis, Regression model
  quote: >-
    We obtained results equivalent to those reported in the Behavioral Results section using variants
    of the model that: (1) included a main effect for each term in addition to its interaction with δ
    , (2) mean-centered the predictors before constructing the interactions, or (3) analyzed
    high-noise and low-noise runs separately
  depends_on:
  - fig2c-cpp-learning
  - fig2c-ru-learning
  - fig2c-fixed-learning-rate
  - fig2c-reward-learning
  criterion: M2 is refitted in each of the three variants, with (3) giving two sets of coefficients. The
    paper does not define equivalent. It is read as the same conclusions, that the coefficients
    beta1 to beta4 are each positive by the signed-rank test at p < 0.05. Reproduced when that holds
    in all four fits (two variants and two noise levels) under one reading of O1 to O4. Partially
    reproduced when CPP and RU hold in all four and another coefficient does not.
- id: figs1a-trialwise-learning-rate
  statement: Estimated directly on single trials, the overall learning rate is 0.55, and it is greater
    after change points (0.94) than otherwise (0.51).
  source: Figure S1A legend, paragraph 2
  quote: The overall trial-wise learning rate (median of medians from individual participants) was 0.55
    (IQR 0.43 to 0.76). Learning rate was greater after change points (median=0.94, IQR 0.88 to 0.95)
    than otherwise (median=0.51, IQR 0.40 to 0.73; median difference=0.34, IQR 0.15 to 0.46,
    signed-rank p <0.001)
  statistics:
  - about: learning rate after change points against otherwise
    test: signed-rank
    p: 0.001
    p_relation: "<"
    n: 32 participants
  expected:
  - quantity: median of participants' median trial-wise learning rates, all trials
    value: 0.55
    tolerance: 0.165
  - quantity: median learning rate after change points
    value: 0.94
    tolerance: 0.035
  - quantity: median learning rate on other trials
    value: 0.51
    tolerance: 0.165
  - quantity: median within-participant difference
    value: 0.34
    tolerance: 0.155
  criterion: Learning rate is update divided by delta, both the participant's, leaving out trials with
    an absolute delta below 5 units (Figure S1A legend); medians within participant, then over
    participants. Change-point trials are those whose outcome is the first drawn from a new
    generative mean. The paper leaves open whether invalid trials (O4) are left out. Reproduced
    when, under one reading, all four values are within tolerance and the difference is positive with
    p < 0.001. Partially reproduced when the difference is positive with p < 0.05 but a value is out
    of tolerance.
- id: figs1a-learning-rate-decays
  statement: Learning rates tend to decrease over successive trials without a change point (median
    within-participant Spearman correlation of lag and learning rate -0.11).
  source: Figure S1A legend, paragraph 2
  quote: the median within-participant Spearman correlation between lag and learning rate across
    non-change-point trials ρ =−0.11, IQR −0.19 to 0.00, signed-rank p <0.001
  statistics:
  - test: signed-rank on within-participant Spearman correlations
    statistic: median rho = -0.11
    p: 0.001
    p_relation: "<"
    n: 32 participants
  expected:
  - quantity: median Spearman correlation of lag since change point and learning rate
    value: -0.11
    tolerance: 0.095
  criterion: Learning rates as in figs1a-trialwise-learning-rate, on trials that are not change points.
    Lag is the number of trials since the last change point. How trials before the first change
    point of a run are treated is open; the readings are (a) lag counted from the start of the run
    and (b) these trials left out. Invalid trials as O4. Reproduced when, under one reading, the
    median is within tolerance and negative with p < 0.001. Partially reproduced when it is negative
    with p < 0.05 only.
- id: figs1b-noise-sensitivity
  statement: The effect of surprise on learning adapts to the noise level; intermediate prediction
    errors raise learning in low-noise runs and lower it in high-noise runs relative to an average
    surprise function.
  source: Figure S1B legend, paragraph 2; Results, Behavioral results, paragraph 3
  quote: coefficients were significantly positive for the second term (median=0.11, IQR 0.05 to 0.20,
    signed-rank p <0.001) and significantly negative for the third term (median=−0.20, IQR −0.32 to
    −0.14, signed-rank p <0.001)
  statistics:
  - about: average CPP function term
    test: signed-rank
    p: 0.001
    p_relation: "<"
    n: 32 participants
  - about: difference term, low-noise runs
    test: signed-rank
    p: 0.001
    p_relation: "<"
    n: 32 participants
  - about: difference term, high-noise runs
    test: signed-rank
    p: 0.001
    p_relation: "<"
    n: 32 participants
  expected:
  - quantity: median coefficient, average term
    value: 0.48
    tolerance: 0.195
  - quantity: median coefficient, difference term in low-noise runs
    value: 0.11
    tolerance: 0.075
  - quantity: median coefficient, difference term in high-noise runs
    value: -0.2
    tolerance: 0.09
  criterion: Figure S1B legend. CPP as a function of delta for sigma 10 and for sigma 25, from M1 with
    RU at its median. Three regressors are formed, delta times the mean of the two functions, and
    delta times their difference (sigma 10 minus sigma 25) for low-noise runs only and for high-noise
    runs only. The legend does not list the model's other terms. The readings are (a) the three terms
    replace CPP*delta in M2 and the other terms stay; (b) only the intercept and edge term are kept
    beside them. O1 to O4 also apply. Reproduced when, under one reading, the three medians are within
    tolerance and have signs +, + and - with p < 0.001 each. Partially reproduced when the three signs
    hold with p < 0.05.
- id: behavior-cpp-ru-correlated
  statement: Behavioural coefficients for CPP and RU are highly correlated across participants (r2
    0.64).
  source: Results, Individual differences
  quote: behavioral regression coefficients for CPP and RU were highly correlated across participants ( r
    2 =0.64; p <0.001)
  statistics:
  - test: correlation across participants
    statistic: r2 = 0.64
    p: 0.001
    p_relation: "<"
    n: 32 participants
  expected:
  - quantity: r2 between CPP and RU coefficients
    value: 0.64
    tolerance: 0.064
  depends_on:
  - fig2c-cpp-learning
  - fig2c-ru-learning
  criterion: Pearson correlation (the type named in the Figure 5B legend) of beta2 and beta3 of M2.
    The correlation is read as positive, since the paper sums the two coefficients as one measure.
    Reproduced when, under one reading of O1 to O4, r2 is within tolerance with p < 0.001 and r is
    positive. Partially reproduced when r is positive with p < 0.001 and r2 is out of tolerance.
- id: motor-amplitude-decoupled
  statement: The home-position procedure decouples updating from motor amplitude; the selected bucket
    position has no correlation with update magnitude (median r 0.00).
  source: Experimental procedures, Task, paragraph 4
  quote: Motor amplitude depended on the selected left/right position, which had no correlation with
    update magnitude (median r =0.00, IQR −0.02 to 0.04)
  expected:
  - quantity: median over participants of the correlation of bucket position and update magnitude
    value: 0.0
    tolerance: 0.03
  criterion: Per participant, the Pearson correlation of the newly selected bucket position and the
    absolute update that led to it. Trials as O4. The paper reports no test. Reproduced when the
    median is within tolerance (half the IQR's width) under one reading.
- id: invalid-trial-rates
  statement: Few trials are invalid; none in 18 participants, 0.2 to 2.8% in 13, and 10.2% in one.
  source: Experimental procedures, fMRI analysis, paragraph 3
  quote: The percentage of invalid trials was zero for 18 participants, 0.2–2.8% for 13 participants, and
    10.2% for one participant
  expected:
  - quantity: participants with no invalid trial
    value: 18
    tolerance: 1.8
  - quantity: highest percentage of invalid trials in a participant
    value: 10.2
    tolerance: 1.02
    unit: "%"
  criterion: Trials flagged by M4 per participant, out of 480. The rule can count (a) the flagged trial
    and the one after it, as defined, or (b) the flagged trial only. Reproduced when, under one
    reading, both values are within tolerance and every other participant lies between 0.2% and 2.8%,
    widened by 10% of each bound.
- id: hazard-rate-robust
  statement: The model's CPP and RU time courses are robust to halving or doubling the assumed hazard
    rate (median correlations of at least 0.98).
  source: Experimental procedures, Normative model, Computation of model variables, last paragraph
  quote: our estimated CPP and RU time courses were robust to either halving or doubling the assumed
    hazard rate (median r s≥0.98 for true versus alternative hazard rates)
  criterion: M1 run with H = 0.1, 0.05 and 0.2 on each participant's outcomes. Per participant, the
    Pearson correlation over trials of CPP, and of RU, between H = 0.1 and each alternative.
    Reproduced when all four medians are at least 0.98 (0.975 before rounding) under one reading of
    O1. Partially reproduced when two or three are.
- id: cpp-ru-bold-predictors-uncorrelated
  statement: The predicted BOLD time courses for CPP and RU are largely uncorrelated (median r 0.10).
  source: Results, Selective effects of learning-rate variables, paragraph 3
  quote: theoretical BOLD time courses for CPP and RU were largely uncorrelated (computing these terms
    from the normative model and then convolving with the HRF, median r =0.10, IQR 0.08 to 0.13)
  expected:
  - quantity: median over participants of the correlation of the convolved CPP and RU
    value: 0.1
    tolerance: 0.025
  criterion: CPP and RU of M1 as modulators of the bag drop, z-scored and convolved as in M6, sampled at
    the TR over the four runs, and correlated per participant. Readings of O1, O5 and O9. Reproduced
    when the median is within tolerance under one reading. Partially reproduced when it is out of
    tolerance and below 0.2 in absolute value, which is this file's reading of largely uncorrelated.
- id: fig3-cpp-bold
  statement: CPP has positive BOLD effects in a large posterior cluster of visual regions, DMFC,
    posterior cingulate, superior frontal sulci and bilateral anterior insula, and negative effects
    in ventral striatum, medial temporal lobes, superior temporal gyri and left lateral PFC.
  source: Results, Individual learning-rate variables; Figure 3
  quote: CPP was associated with positive effects in a large posterior cluster including both primary and
    higher-level visual regions in occipital, inferior temporal, and posterior parietal cortex. Positive
    effects also appeared in DMFC, posterior cingulate cortex (PCC), superior frontal sulci, and
    bilateral anterior insula. Negative effects of CPP were observed in ventral striatum, medial
    temporal lobes (MTL), superior temporal gyri, and left lateral PFC
  criterion: CPP coefficient of M6 after M5, group map as M7, under the readings of O1, O5, O6 and O9.
    Regions are matched as the header says; DMFC, PCC and the two insulae by the Table 2 peaks and the
    rest by atlas, as Table S1 is not in the text. Reproduced when, under one reading, all five
    positive and all four negative regions named are found with the right sign. Partially reproduced
    when the posterior visual cluster and more than half of the nine are found.
- id: fig3-ru-bold
  statement: RU has positive BOLD effects in intraparietal and posterior parietal cortex, cerebellum,
    DMFC, anterior and lateral PFC, superior frontal sulci and bilateral anterior insula, and negative
    effects in ventromedial PFC and medial temporal lobes.
  source: Results, Individual learning-rate variables; Figure 3
  quote: RU was associated with positive BOLD effects in intraparietal sulci and posterior parietal
    cortex, cerebellum, DMFC, anterior and lateral PFC, superior frontal sulci, and bilateral anterior
    insula. RU had negative effects in ventromedial PFC (vmPFC) and MTL
  criterion: As fig3-cpp-bold, for RU. The regions are parietal cortex, cerebellum, DMFC, anterior and
    lateral PFC, superior frontal sulci and bilateral anterior insula (positive), vmPFC and MTL
    (negative). Peaks of Tables 1 and 2 are used where they exist and the atlas elsewhere. Reproduced
    when all eight are found under one reading. Partially reproduced when parietal cortex and more
    than half of the eight are found.
- id: fig3-reward-bold
  statement: Reward value has positive BOLD effects in ventral striatum, DMFC, bilateral anterior insula
    and parietal cortex.
  source: Results, Individual learning-rate variables; Figure 3
  quote: Reward value had positive effects in ventral striatum, DMFC, bilateral anterior insula, and
    parietal cortex
  criterion: As fig3-cpp-bold, for reward value, with the peaks of Tables 1 and 2. Reproduced when all
    four regions are found with a positive effect under one reading. Partially reproduced when ventral
    striatum and at least one other are found.
- id: fig4a-cpp-selective-positive
  statement: Visual cortex and posterior cingulate cortex respond selectively and positively to CPP.
  source: Results, Selective effects of learning-rate variables, paragraph 2; Figure 4A; Table 1
  quote: CPP-selective positive effects were identified in visual cortex and PCC
  criterion: Conjunction (M7) of the corrected maps of CPP > 0, CPP > RU and CPP > reward from M6, under
    the readings of O1, O5, O6 and O9. The Table 1 peaks (MNI, mm) are L calcarine (-12, -81, 6), R
    calcarine (21, -60, 6), PCC (-6, -42, 48) and L occipital (-12, -96, 24). Matched as the header
    says. Reproduced when the calcarine cluster and the PCC are found under one reading. Partially
    reproduced when only the calcarine cluster is found.
- id: fig4a-cpp-selective-negative
  statement: Bilateral lateral occipital cortex shows selective negative effects of CPP.
  source: Results, Selective effects of learning-rate variables, paragraph 2; Figure 4A; Table 1
  quote: negative effects were seen in bilateral areas of lateral occipital cortex
  criterion: As fig4a-cpp-selective-positive with the opposite sign (CPP < 0, CPP < RU, CPP < reward).
    Table 1 peaks L (-27, -96, -6) and R (33, -93, -3). Reproduced when both are found under one
    reading. Partially reproduced when one is.
- id: fig4b-ru-selective-positive
  statement: Posterior parietal cortex extending to the intraparietal sulci, bilateral cerebellum, lateral
    occipital cortex and anterior PFC respond selectively and positively to RU.
  source: Results, Selective effects of learning-rate variables, paragraph 2; Figure 4B; Table 1
  quote: RU-selective positive effects were found in posterior parietal cortex extending to intraparietal
    sulcus bilaterally, as well as bilateral cerebellum, lateral occipital cortex, and anterior PFC (aPFC)
  criterion: Conjunction (M7) of the corrected maps of RU > 0, RU > CPP and RU > reward from M6, under the
    readings of O1, O5, O6 and O9. Table 1 peaks are posterior parietal (6, -60, 66), L cerebellum (-27,
    -42, -42), R cerebellum (30, -45, -48), R anterior PFC (33, 60, 18), R lateral occipital (33, -90,
    6), L lateral occipital (-30, -93, 12) and L anterior PFC (-36, 57, 18). Reproduced when the
    parietal cluster, both cerebellar clusters, and at least one side each of lateral occipital cortex
    and anterior PFC are found under one reading. Partially reproduced when the parietal cluster and at
    least one of the other three regions are found. The four other Table 1 clusters are reported.
- id: fig4b-ru-selective-negative
  statement: Ventromedial PFC, medial parietal cortex and bilateral medial temporal lobes show selective
    negative effects of RU.
  source: Results, Selective effects of learning-rate variables, paragraph 2; Figure 4B; Table 1
  quote: RU-selective negative effects were found in regions including vmPFC, medial parietal, and bilateral
    MTL
  criterion: As fig4b-ru-selective-positive with the opposite sign. Table 1 peaks are vmPFC (0, 60, 0), L
    MTL (-21, -24, -12), R MTL (24, -21, -15) and, for medial parietal, posterior cingulate (-3, -48,
    36). Reproduced when all four are found under one reading. Partially reproduced when vmPFC or both
    MTL clusters are found.
- id: fig4e-reward-selective
  statement: Bilateral ventral striatum responds selectively and positively to reward value, and no region
    shows a selective negative effect of reward.
  source: Results, Selective effects of learning-rate variables, paragraph 2; Figure 4E; Table 1
  quote: Reward-selective positive effects were observed in bilateral ventral striatum ( Fig. 4E and Table 1
    ). There were no reward-selective negative effects
  criterion: Conjunction (M7) of the corrected maps of reward > 0, reward > CPP and reward > RU from M6, and
    the same with the opposite sign, under the readings of O1, O5, O6 and O9. Table 1 peaks R (6, 9, 0)
    and L (-6, 12, -3), 12 mm apart in x, so each must be matched by a voxel of its own hemisphere.
    Reproduced when, under one reading, both sides are found and the negative conjunction has no
    cluster of 10 voxels. Partially reproduced when one side is found, or both are and a negative
    cluster also appears.
- id: fig4cd-timecourses
  statement: After large change points, CPP-selective regions show a rapid BOLD response peaking around 5 s,
    and RU-selective regions a slower one peaking around 10 s.
  source: Results, Selective effects of learning-rate variables, paragraph 3; Figure 4C and 4D
  quote: An area will appear CPP selective if the BOLD change has a rapid onset, peaks around 5s after the
    change point, and decays quickly ( Fig. 4C ). Conversely, an area will appear RU selective if the
    BOLD signal rises and then falls more gradually, peaking ~10s after the change point
  expected:
  - quantity: time of peak after a large change point, CPP-selective regions
    value: 5
    tolerance: 2.5
    unit: s
  - quantity: time of peak after a large change point, RU-selective regions
    value: 10
    tolerance: 2.5
    unit: s
  criterion: Finite impulse response model of the Movie S1 legend, with the baseline and single-trial
    regressors of M6 and 13 tent functions every 2.5 s from 0 to 30 s for change points and 13 for other
    trials; the time course is the difference of the two sets. Large change points are trials with CPP >
    0.5, in 33-voxel spheres at the peaks of Figure 4A and 4B (Figure 4 legend). The text does not
    list which peaks are plotted. The readings are (a) the positive peaks printed in Table 1 and (b)
    the positive peaks of the maps computed here. The tolerance is one tent step, the resolution of
    the time course. Reproduced when, under one reading, the across-participant mean, averaged over
    the regions of each kind, peaks within tolerance for both kinds and later for RU than for CPP.
    Partially reproduced when only the order holds. Each region is also shown alone.
- id: fig5a-three-way-conjunction
  statement: Positive effects of CPP, RU and reward value converge in bilateral occipitoparietal cortex,
    bilateral anterior insula, DMFC, posterior cingulate cortex and right lateral PFC.
  source: Results, Conjunction of learning-rate effects; Figure 5A; Table 2
  quote: A conjunction analysis showed three-way overlap in bilateral occipitoparietal regions, bilateral
    anterior insula, DMFC, PCC, and right lateral PFC
  criterion: Conjunction (M7) of the corrected maps of CPP > 0, RU > 0 and reward > 0 from M6, under the
    readings of O1, O5, O6 and O9. Table 2 peaks are R occipitoparietal (33, -69, 30), L occipitoparietal
    (-30, -93, 15), R anterior insula (33, 21, 6), DMFC (3, 18, 51), L anterior insula (-30, 18, 6), R
    inferior frontal junction (48, 12, 33) and PCC (3, -27, 27). Reproduced when all seven are found
    under one reading. Partially reproduced when at least four are, DMFC among them.
- id: fig5a-negative-conjunction
  statement: Small areas in right posterior insula show overlapping negative effects of CPP, RU and reward.
  source: Results, Conjunction of learning-rate effects; Table 2
  quote: There were also small areas of overlapping negative effects in right posterior insula
  criterion: As fig5a-three-way-conjunction with negative effects. Table 2 peaks (48, -6, -6), 14 voxels, and
    (63, 0, 6), 13 voxels. Reproduced when at least one cluster of 10 voxels or more is found within the
    matching distance of either peak under one reading.
- id: figs5-ppi-matched
  statement: Connectivity of the common regions depends on the task; interaction terms that match a factor to
    its own region (CPP with occipital, RU with right anterior PFC) exceed mismatched terms.
  source: Results, Functional connectivity between factor-specific regions and common adaptive learning-rate
    regions; Figure S5A
  quote: coefficients for the matched PPI terms (CPP×Occipital, RU×aPFC) significantly exceeded coefficients
    for the mismatched PPI terms (CPP×aPFC, RU×Occipital; median contrast coefficient=0.031; signed-rank p
    =0.002
  statistics:
  - about: matched against mismatched terms
    test: signed-rank
    p: 0.002
    n: 32 participants
  - about: RU x aPFC against zero
    test: signed-rank
    p: 0.043
    n: 32 participants
  - about: CPP x aPFC against zero (negative)
    test: signed-rank
    p: 0.002
    n: 32 participants
  expected:
  - quantity: median contrast coefficient, matched minus mismatched
    value: 0.031
    tolerance: 0.0335
  depends_on:
  - fig4a-cpp-selective-positive
  - fig4b-ru-selective-positive
  - fig5a-three-way-conjunction
  criterion: Figure S5 legend. Trial-wise amplitudes (M9) of the occipital CPP-selective cluster, the right
    aPFC RU-selective cluster and the seven common ROIs. Per participant and common ROI, its amplitudes
    are regressed on CPP, RU, the two physiological variables, the four products of z-scored
    psychological and physiological terms, an intercept, outcome value, outcome location, outcome
    distance from the centre of the screen and signed prediction error. Coefficients are averaged over the
    seven ROIs. The contrast is written as a comparison of matched and mismatched terms; its scale
    can be (a) the sum of the matched minus the sum of the mismatched or (b) the difference of their
    means. M9 regresses out CPP, RU and reward; the PPI legend does not repeat this, so amplitudes (i)
    with and (ii) without that step are readings, with those of O7. The tolerance, half the IQR's
    width, reaches zero, so the sign and test decide. Reproduced when, under one reading, the
    contrast is positive with p < 0.05 and its median is within tolerance. Partially reproduced when it
    is positive with p < 0.05 and out of tolerance. The two aPFC terms are reported.
- id: figs5-ppi-other-ru-regions
  statement: The PPI contrast is not significant when RU-selective parietal cortex or cerebellum takes the
    place of right anterior PFC.
  source: Figure S5A legend, paragraph 2
  quote: Results were non-significant for the RU-selective regions in parietal cortex (median=0.018, IQR −0.030
    to 0.042; signed-rank p =0.184) and cerebellum (median=0.033, IQR −0.042 to 0.094; signed-rank p =0.067)
  statistics:
  - about: contrast with the parietal region
    test: signed-rank
    p: 0.184
    n: 32 participants
  - about: contrast with the cerebellar region
    test: signed-rank
    p: 0.067
    n: 32 participants
  - about: aPFC contrast against parietal contrast
    test: signed-rank
    p: 0.047
    n: 32 participants
  depends_on:
  - fig4a-cpp-selective-positive
  - fig4b-ru-selective-positive
  - fig5a-three-way-conjunction
  criterion: As figs5-ppi-matched with the other RU-selective region. A claim of absence, judged on the paper's
    test, the signed-rank test at 0.05. Reproduced when neither contrast is significant; not reproduced
    when either is. Table 1 has a left and a right cerebellar cluster and the legend says cerebellum;
    the two together are the main reading and each alone is a variant. Medians are given either way.
- id: figs5b-ppi-by-region
  statement: The PPI contrast is above zero (uncorrected) in each common region except DMFC and PCC, and only
    the right parietal region survives Bonferroni correction.
  source: Figure S5B legend
  quote: The contrast was significantly greater than zero in the majority of individual regions (signed-rank p
    <0.05, uncorrected, for all LR regions except DMFC [ p =0.197] and PCC [ p =0.304]). Only the right
    parietal region was significant after Bonferroni correction for 7 comparisons (corrected p =0.009)
  statistics:
  - about: DMFC
    test: signed-rank
    p: 0.197
    n: 32 participants
  - about: PCC
    test: signed-rank
    p: 0.304
    n: 32 participants
  - about: right parietal region
    test: signed-rank
    p: 0.009
    corrected: Bonferroni
    n: 32 participants
  depends_on:
  - figs5-ppi-matched
  criterion: The contrast of figs5-ppi-matched in each of the seven ROIs, signed-rank test, under the same
    readings. Reproduced when, under one reading, at least four of the seven (the majority the
    legend claims) are positive with uncorrected p < 0.05, the right parietal region among them and
    significant at 0.05/7. Partially reproduced when a majority is significant and the right parietal
    region does not survive correction.
- id: fig5b-individual-differences-normative
  statement: Across participants, BOLD responses of the common regions to CPP and RU predict behavioural
    sensitivity to the same factors (r2 0.44 with seven regions as predictors).
  source: Results, Individual differences; Figure 5B
  quote: BOLD coefficients from the seven common adaptive learning-rate ROIs, when included as predictors in a
    multiple regression analysis, collectively explained a significant fraction of the between-participant
    behavioral variance ( r 2 =0.44, F =2.74, p <0.030)
  statistics:
  - test: multiple regression, F test
    statistic: F = 2.74, r2 = 0.44
    p: 0.03
    p_relation: "<"
    n: 32 participants, seven ROI predictors
  expected:
  - quantity: r2 of the multiple regression
    value: 0.44
    tolerance: 0.044
  depends_on:
  - behavior-cpp-ru-correlated
  - fig5a-three-way-conjunction
  criterion: The sum of the CPP and RU coefficients of M2 regressed over participants on the sum of the CPP and
    RU coefficients of M6 in each of the seven ROIs (Results, Individual differences), with ROI values
    as O8 and the readings of O1 to O6 and O9. Reproduced when, under one reading, the F test has p < 0.05
    and r2 is within tolerance. Partially reproduced when the F test has p < 0.05 and r2 is out of
    tolerance.
- id: fig5b-dmfc-correlation
  statement: Correlations between individual regions and behaviour for the normative factors are generally
    positive, and only that of DMFC survives correction for seven tests (r 0.47).
  source: Results, Individual differences; Figure 5B
  quote: Bivariate correlations between individual ROIs and behavior were generally positive ( Fig. 5B ),
    although this positive relationship survived Bonferroni correction for 7 tests only in DMFC ( r =0.47)
  expected:
  - quantity: Pearson correlation of DMFC and behavioural normative effects
    value: 0.47
    tolerance: 0.047
  depends_on:
  - fig5b-individual-differences-normative
  criterion: Pearson correlation over participants (Figure 5B legend) of the two sums of
    fig5b-individual-differences-normative, per ROI, at 0.05/7. Generally positive is read as at least
    five of the seven above zero. Reproduced when, under one reading, that holds, DMFC is within
    tolerance and significant at 0.05/7, and no other ROI is. Partially reproduced when that
    holds and DMFC is significant, but its value is out of tolerance or another ROI also survives.
- id: fig5c-individual-differences-reward
  statement: Individual differences in the BOLD response to reward relate only marginally to reward effects in
    behaviour (r2 0.40, p 0.060), and no single region survives correction.
  source: Results, Individual differences; Figure 5B, right (cited as Fig. 5C in the Results)
  quote: We found only a marginal relationship between individual differences in the BOLD response to reward
    value and reward-related behavioral effects ( r 2 =0.40, F =2.31, p =0.060). None of the bivariate
    correlations for reward value were significant after Bonferroni correction
  statistics:
  - test: multiple regression, F test
    statistic: F = 2.31, r2 = 0.40
    p: 0.06
    n: 32 participants, seven ROI predictors
  depends_on:
  - fig2c-reward-learning
  - fig5a-three-way-conjunction
  criterion: The reward coefficient of M2 regressed over participants on the reward coefficient of M6 in the seven
    ROIs, and the seven Pearson correlations at 0.05/7. A claim of absence, judged on the paper's tests.
    Reproduced when the F test has p > 0.05 and no correlation is significant at 0.05/7; not reproduced
    when either is significant. The r2 is given beside the printed 0.40 either way.
- id: fig6a-residual-update-dmfc
  statement: Residual fluctuations in learning rate, not captured by the behavioural model, correlate with BOLD in
    two DMFC clusters, one superior and one rostral and inferior in the cingulate sulcus.
  source: Results, Residual learning-rate modulation, paragraph 1; Figure 6A
  quote: A whole-brain analysis showed that residual learning rate was associated with BOLD fluctuations in two
    clusters in DMFC ( Fig. 6A ). The more superior cluster was close to, but not overlapping, the DMFC
    cluster identified above as a common adaptive learning-rate region. The second cluster was
    rostral/inferior and centered in the cingulate sulcus
  criterion: Residual-update coefficient of M6, group map as M7, under the readings of O1 to O6 and O9. The text
    prints no coordinates for the clusters. DMFC is taken as the medial frontal labels of the
    Harvard-Oxford atlas (juxtapositional lobule, paracingulate gyrus, anterior cingulate, medial part of the
    superior frontal gyrus). Reproduced when, under one reading, there are two separate positive clusters in
    DMFC, one superior and one rostral and inferior to it that includes paracingulate or anterior
    cingulate voxels. Partially reproduced when there is one positive cluster there, or the two are
    joined. The overlap with the DMFC cluster of fig5a-three-way-conjunction and any clusters elsewhere are
    reported.
- id: fig6a-residual-clusters-not-model-factors
  statement: The two residual-related DMFC clusters show no significant effects of CPP, RU or reward, even when tested
    as regions of interest.
  source: Results, Residual learning-rate modulation, paragraph 1
  quote: These two residual-related clusters did not show significant effects of CPP, RU, or reward, even when tested
    as ROIs
  depends_on:
  - fig6a-residual-update-dmfc
  criterion: Mean CPP, RU and reward coefficients of M6 in the two clusters, tested against zero over participants at
    0.05. A claim of absence. The paper does not name the ROI test or a correction. The signed-rank test
    without correction is taken as its test, because it is the one the paper uses for its other
    coefficients, and this is an assumption; a t-test, and Bonferroni correction for six tests, are
    variants. Reproduced when none of the six is significant; not reproduced when any is.
- id: fig6b-residual-in-common-rois
  statement: Residual learning-rate effects are weakly present in the common regions; coefficients tend to be
    positive, and only the left parietal cluster is significant after correction.
  source: Results, Residual learning-rate modulation, paragraph 2; Figure 6B
  quote: Although coefficients tended to be positive, a test against zero was significant only in the left parietal
    cluster after Bonferroni correction for 7 tests (corrected p =0.030; Fig. 6B )
  statistics:
  - about: left parietal cluster against zero
    test: test against zero
    p: 0.03
    corrected: Bonferroni
    n: 32 participants
  depends_on:
  - fig5a-three-way-conjunction
  criterion: Mean residual-update coefficient of M6 in each of the seven ROIs, under the readings of O6. The test is not
    named; the readings are (a) the signed-rank test, as the figure plots medians, and (b) the
    one-sample t-test. Tended to be positive is read as at least five of the seven medians above zero.
    Reproduced when, under one reading, that holds and only the left parietal cluster has p < 0.05/7.
    Partially reproduced when that holds and the left parietal cluster is significant together with
    another, or no cluster is.
- id: fig6c-dmfc-bold-model-fit
  statement: Trial-wise BOLD of the inferior DMFC region, but not of the superior one, explains significant variance in
    updating beyond the behavioural model.
  source: Results, Residual learning-rate modulation, paragraph 3
  quote: >-
    A model containing the inferior DMFC ROI, but not one containing the superior DMFC ROI, explained a significant
    amount of variance beyond the original behavioral model (inferior ROI: median z -transformed F -statistic=0.68,
    signed-rank p =0.002; superior ROI: 0.34, p =0.096)
  statistics:
  - about: inferior DMFC, nested model comparison
    test: signed-rank on z-transformed F statistics
    statistic: median z = 0.68
    p: 0.002
    n: 32 participants
  - about: superior DMFC, nested model comparison
    test: signed-rank on z-transformed F statistics
    statistic: median z = 0.34
    p: 0.096
    n: 32 participants
  expected:
  - quantity: median z-transformed F, inferior DMFC
    value: 0.68
    tolerance: 0.068
  - quantity: median z-transformed F, superior DMFC
    value: 0.34
    tolerance: 0.034
  depends_on:
  - fig6a-residual-update-dmfc
  criterion: fMRI analysis, last paragraph. For each participant, two spheres of 15 mm radius at the local peaks of the
    residual effect in inferior and superior DMFC, found in the other 31 participants; amplitudes as M9; M2
    refitted with one added term, amplitude times delta; compared with M2 as M3. Readings of O6 and O7, with
    those of O1 to O5 fixed as in the reading adopted for fig6a-residual-update-dmfc. Reproduced when, under one
    reading, the inferior region has p < 0.05 with a positive median, the superior does not, and both medians are
    within tolerance. Partially reproduced when this pattern of significance holds and a median is out of
    tolerance.
- id: fig6c-dmfc-bold-coefficients
  statement: The coefficient of trial-wise BOLD is greater than zero for both DMFC regions, so that higher activity goes
    with greater learning.
  source: Results, Residual learning-rate modulation, paragraph 3; Figure 6C
  quote: >-
    The regression coefficient for the BOLD term was significantly greater than zero in each model, suggesting that
    either ROI could account for variability in behavior (inferior: median β =0.01, IQR 0.00 to 0.02, signed-rank p
    =0.014; superior: 0.00, 0.00 to 0.01, p =0.010; Fig. 6C )
  statistics:
  - about: inferior DMFC coefficient against zero
    test: signed-rank
    p: 0.014
    n: 32 participants
  - about: superior DMFC coefficient against zero
    test: signed-rank
    p: 0.01
    n: 32 participants
  depends_on:
  - fig6c-dmfc-bold-model-fit
  criterion: The coefficient of amplitude times delta in the models of fig6c-dmfc-bold-model-fit, signed-rank test, same
    readings. The printed medians (0.01 and 0.00) are rounded too coarsely, and depend on the scale of the amplitudes,
    which the paper does not give, so they are reported and not judged. Reproduced when both are positive with p <
    0.05 under one reading. Partially reproduced when one is.
- id: common-rois-bold-model-fit
  statement: Trial-wise BOLD of the common regions also improves the behavioural model, in six of the seven regions.
  source: Results, Residual learning-rate modulation, paragraph 4
  quote: We added each of the seven ROIs individually to the behavioral model (all median z -transformed F s>0.33;
    signed-rank p s<0.05 for six ROIs and p =0.08 for the right lateral PFC ROI)
  statistics:
  - about: nested model comparison, each of six ROIs
    test: signed-rank on z-transformed F statistics
    p: 0.05
    p_relation: "<"
    n: 32 participants
  - about: nested model comparison, right lateral PFC
    test: signed-rank on z-transformed F statistics
    p: 0.08
    n: 32 participants
  depends_on:
  - fig5a-three-way-conjunction
  criterion: As fig6c-dmfc-bold-model-fit, with amplitudes (M9) of the seven clusters and no leave-one-out step.
    Readings of O7. Reproduced when, under one reading, all seven medians are above 0.33 less 10%, and at
    least six ROIs, all but right lateral PFC, have p < 0.05. Partially reproduced when all medians are
    positive and at least four ROIs have p < 0.05.
- id: common-rois-bold-coefficients
  statement: Learning is greater on trials with higher BOLD in the common regions; median coefficients are positive in all
    seven and significant in right and left parietal cortex and PCC only.
  source: Results, Residual learning-rate modulation, paragraph 4
  quote: Coefficients indicated greater learning on trials with higher BOLD activity (all median coefficients >0) but this
    trend only reached statistical significance in three ROIs (signed-rank p <0.05 in right and left parietal and PCC;
    0.06< p <0.2 for all other ROIs)
  statistics:
  - about: right parietal, left parietal and PCC coefficients against zero
    test: signed-rank
    p: 0.05
    p_relation: "<"
    n: 32 participants
  - about: each of the other four ROIs, lower bound of the printed range (0.06 < p < 0.2)
    test: signed-rank
    p: 0.06
    p_relation: ">"
    n: 32 participants
  depends_on:
  - common-rois-bold-model-fit
  criterion: The coefficient of amplitude times delta in the models of common-rois-bold-model-fit, signed-rank test, same
    readings. Reproduced when, under one reading, all seven medians are positive and exactly right parietal, left
    parietal and PCC have p < 0.05. Partially reproduced when all medians are positive and at least one of
    those three has p < 0.05.
- id: figs4-common-rois-beyond-error-size
  statement: In the common regions BOLD follows both absolute prediction error and normative learning rate orthogonalized
    on it, so the effects are not due only to larger errors or eye movements.
  source: Figure S4 legend, paragraph 3; Results, Conjunction of learning-rate effects
  quote: Treating the seven common adaptive learning-rate regions as regions of interest (ROIs), each showed significant
    effects for both terms (all p s<0.01 after Bonferroni correction for 7 comparisons)
  statistics:
  - test: test of each term in each of seven ROIs
    p: 0.01
    p_relation: "<"
    corrected: Bonferroni
    n: 32 participants
  depends_on:
  - fig5a-three-way-conjunction
  criterion: M6 with the trial response modulated by the absolute prediction error and by the learning rate of M1 (Equation
    4) orthogonalized on it (Figure S4 legend). Three details are open. The prediction error is (a) the
    participant's, as the Task section defines delta, or (b) the model's. The outcome position and residual update
    modulators of M6 are (i) dropped, as the legend lists two terms only, or (ii) kept. The ROI test is the
    signed-rank test or the one-sample t-test. Reproduced when, under one reading, both terms are positive in all
    seven ROIs with Bonferroni-corrected p < 0.01. Partially reproduced when both are positive with corrected p <
    0.05 in at least four. The legend gives no sign; positive is read from the regions' positive effects of CPP and RU.
- id: figs3-followup-behavior
  statement: In a follow-up session of 13 of the participants, the behavioural effects of a fixed learning rate, CPP, RU
    and reward are again all positive.
  source: Figure S3 legend
  quote: Participant-wise coefficients significantly exceeded zero for the fixed-learning-rate term ( β 1 ; median=0.50, IQR
    0.35 to 0.66, signed-rank p =0.001), and for modulation of learning rate by CPP ( β 2 ; median=0.38, IQR 0.25 to 0.58,
    signed-rank p <0.001), RU ( β 3 ; median=0.29, IQR 0.15 to 0.59, signed-rank p =0.001), and reward value ( β 4 ;
    median=0.01, IQR 0 to 0.03, signed-rank p =0.033)
  statistics:
  - about: fixed learning rate
    test: signed-rank
    p: 0.001
    n: 13 participants
  - about: CPP
    test: signed-rank
    p: 0.001
    p_relation: "<"
    n: 13 participants
  - about: RU
    test: signed-rank
    p: 0.001
    n: 13 participants
  - about: reward value
    test: signed-rank
    p: 0.033
    n: 13 participants
  expected:
  - quantity: median fixed learning-rate coefficient, follow-up
    value: 0.5
    tolerance: 0.155
  - quantity: median CPP coefficient, follow-up
    value: 0.38
    tolerance: 0.165
  - quantity: median RU coefficient, follow-up
    value: 0.29
    tolerance: 0.22
  - quantity: median reward coefficient, follow-up
    value: 0.01
    tolerance: 0.015
  criterion: M1 to M3 on the follow-up session's four 120-trial runs, under the readings of O1 to O4. Reproduced when,
    under one reading, the four medians are within tolerance and each coefficient is positive with p < 0.05.
    Partially reproduced when CPP and RU are positive with p < 0.05 and another part fails.
- id: figs4-saccades-track-error-size
  statement: In the follow-up session saccade counts rise with CPP and RU and not with reward, and this is carried by
    absolute prediction error; normative learning rate orthogonalized on it has no effect.
  source: Figure S4 legend, paragraphs 2 and 3
  quote: Across participants, the first term tended to be greater than zero (left-hand set of points; signed-rank p =0.002),
    but the second term, reflecting normative learning, did not differ from zero (right-hand set of points; p =0.492)
  statistics:
  - about: first model, reward value
    test: signed-rank
    p: 0.105
    n: 10 participants
  - about: first model, CPP
    test: signed-rank
    p: 0.002
    n: 10 participants
  - about: first model, RU
    test: signed-rank
    p: 0.037
    n: 10 participants
  - about: second model, absolute prediction error
    test: signed-rank
    p: 0.002
    n: 10 participants
  - about: second model, orthogonalized normative learning rate
    test: signed-rank
    p: 0.492
    n: 10 participants
  criterion: Two Poisson regressions of saccades per trial per participant, with the terms listed in the Figure S4 legend,
    leaving out trials with less than 50% reliable data and participants with fewer than 120 usable trials;
    coefficients by the signed-rank test at 0.05. Blinks and saccades were found with custom algorithms
    the paper does not describe. If the data hold saccade counts those are used; if they hold only raw eye
    position, the detection rule is open and the paper's text supports no reading of it. Reproduced when CPP
    and RU are positive and significant and reward is not in the first model, and absolute error is positive and
    significant and the orthogonalized learning rate is not in the second. Partially reproduced when only the
    second model's pattern holds.
EOF
python tools/claims_check.py claims/mcguire-2014.yaml paper/*.txt
grep -niw 'rather' claims/mcguire-2014.yaml; grep -n '—' claims/mcguire-2014.yaml
python - <<'E'
import yaml
c=yaml.safe_load(open('claims/mcguire-2014.yaml'))['claims']
print(len(c),*[sum(k in x for x in c) for k in('quote','statistics','expected','criterion')])
ids={x['id'] for x in c};print(len(ids),[d for x in c for d in x.get('depends_on',[]) if d not in ids])
E
git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/mcguire-2014.yaml`, with 42 claims. The checker passes with 0 problems: every quote was found word for word, and so was every recorded p-value.

**Text read**
- I read the accepted author manuscript from PubMed Central (PMC4437663), not the copyedited version of record. It includes the full Methods, Tables 1 and 2, and the legends of Figures S1 to S5, Table S1 and Movie S1.
- The paper links no analysis code, so no open detail is settled by code.
- I did not look at the dataset's data or files. I did read the registry's match record, which says the dataset has no files from the follow-up eye-tracking session.

**Counts**

| Claims | With quote | With statistics | With expected values | With criterion |
|---|---|---|---|---|
| 42 | 42 | 22 | 19 | 42 |

**Details the paper leaves open, with the readings named**
- **Model start in each run:** the first outcome is a change point, or the belief starts at 150 with relative uncertainty 0.5.
- **Edge term:** quadratic distance from the centre of the current outcome, or of the current prediction. Its scale is not given, so the printed 1.37 is not judged.
- **Reward coding:** 1/0, or +1/-1.
- **Invalid trials in the behavioural fits:** left out, or kept.
- **HRF:** an AFNI shape, or the double-gamma canonical.
- **Residual-update modulator:** the residual times the sign of the prediction error, or divided by the prediction error.
- **Single-trial BOLD amplitudes:** one GLM per trial, or one GLM with a regressor per trial.
- **Z-scoring of modulators:** over all trials, or valid trials only.
- **Single claims:** further readings are in the criteria. They cover the noise-sensitivity model's other terms, the PPI contrast scale and amplitudes, the ROI tests, the prediction error used in the Figure S4 fMRI control, trials before a run's first change point, and which Figure 4 peaks are plotted.

**Choices of mine for the second reader to check**
- A printed cluster counts as found if a surviving voxel lies within 15 mm of its peak. That is the paper's own sphere radius, but the paper does not use it for matching.
- Regions named only in words are located with the Harvard-Oxford atlas.
- Where the paper gives an IQR, the tolerance is half its width.
- The cut-offs for "partially reproduced", and for wording such as "tended to be positive", are mine.
- The two DMFC residual clusters are tested for other effects with an uncorrected signed-rank test, recorded as an assumption.

**Missing from the paper as supplied**
- **Table S1 contents:** its regions are named in the Results, so I continued. Its peaks would sharpen the three Figure 3 claims and might locate the Figure 6A clusters, which have no printed coordinates.
- **All figure images, and no PDF:** the regression equation printed inside Figure 2C may settle the edge term and reward coding.
- **Saccade and blink detection:** the paper calls these custom algorithms and does not describe them, which affects `figs4-saccades-track-error-size`.

## End of run

13 turns, 4 minutes, $1.48 at API prices, result: success.
