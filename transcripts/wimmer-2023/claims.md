# wimmer-2023 · claims · run 50763646540

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls paper/ claims/ tools/
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md; ls paper/ claims/ tools/
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 1,
 "limit": 200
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
[... 180 more lines not kept]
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
wc -l paper/*.txt; head -30 paper/*.txt; cat papers/datasets/wimmer-2023.yaml 2>/dev/null; ls claims/ | grep -i wimmer; python tools/claims_check.py --help 2>&1 | head -20
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1073-pnas.2205211120.txt",
 "offset": 30,
 "limit": 250
}
```

Result: not kept, because it reads the paper's text.

**Agent**

The main text and Methods are in the text file, and the SI Appendix is extracted below them. Next I'll read the supplement.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1073-pnas.2205211120.txt",
 "offset": 280,
 "limit": 700
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1073-pnas.2205211120.txt",
 "offset": 980,
 "limit": 900
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1073-pnas.2205211120.txt",
 "offset": 1880,
 "limit": 1520
}
```

Result: not kept, because it reads the paper's text.

**Agent**

I've read the whole text and supplement. Next I'll look at the linked code repository.

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://github.com/gewimmer-neuro/multistep_replay 2>&1 | tail -3; cd multistep_replay && git log -1 --format='%H %cd' && find . -type f -not -path './.git/*' | head -50
```

```
1a46ec13fa969c865204a5cebebb4d2e65d1b9b1 Fri Nov 5 17:47:02 2021 +0000
./TrySeqCue_currother_example.m
./specifysubjects_example.m
./README.md
./procstartup_example.m
./preprocessing_example_OPT.m
./LICENSE
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/multistep_replay && cat README.md && wc -l *.m && cat TrySeqCue_currother_example.m
```

```
# multistep_replay
Example scripts for analysis of the MEG 'multistep' data from Wimmer, Liu, McNamee, and Dolan
  259 TrySeqCue_currother_example.m
  259 preprocessing_example_OPT.m
   27 procstartup_example.m
   22 specifysubjects_example.m
  567 total
% TrySeq_currother_example.m
% 
% TDLM sequenceness calculation
% 
% input MEG:  nstates x ntimes 'state evidence' matrix
% 
% script by Yunzhe Liu 2018
% adapted by Elliott Wimmer 2019-2021


%% initial set up
clear

[... 247 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/multistep_replay && cat preprocessing_example_OPT.m procstartup_example.m specifysubjects_example.m
```

```
% preprocessing_example_OPT.m
%
% by Yunzhe Liu 2018
% adapted by Elliott Wimmer 2019-2021
% 
% provide input "is" struct with base paths, subjects, run labels per subject, and other variables


procstartup_example


%% get reward onset events
codeset = 1; % cue = 1; reward onset = 3;

epochtimerange = [-0.5 2.5]; % pre-choice period and 500 ms baseline

%% loop through subjects
for subj = 1:nSubj
    
    tic
[... 286 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "import json;d=json.load(open('schemas/claims.schema.json'));print(json.dumps(d,indent=1))" | head -300; sed -n 1,80p docs/archives.md | grep -n -i openneuro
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
[... 280 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "import json;d=json.load(open('schemas/claims.schema.json'));print(json.dumps(d['\$defs']['statistic'],indent=1))" | sed -n 20,80p; grep -l "openneuro" claims/*.yaml | head -3
```

```
},
  "test": {
   "description": "The test as the paper names it, e.g. 'Wilcoxon rank-sum', 'two-tailed t-test'.",
   "type": "string"
  },
  "statistic": {
   "description": "The test statistic as reported, e.g. 't(14) = 3.2', 'F(2, 40) = 5.1', 'r = 0.38'.",
   "type": "string"
  },
  "p": {
   "description": "The reported p-value as printed, or its bound when the paper gives one ('p < 0.05' is p 0.05 with p_relation '<'). A paper that prints 'P = 0' (below the precision it reports) is recorded as 0.",
   "type": "number",
   "minimum": 0,
   "maximum": 1
  },
  "p_relation": {
   "description": "How p was reported: exactly (the default) or as a bound.",
   "enum": [
    "=",
    "<",
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
head -60 claims/jackson-2019.yaml; grep -n "where:" claims/*.yaml | head -5
```

```
# Claims for Jackson, Cole, Voytek & Swann (2019), eNeuro 6(3) ENEURO.0151-19.2019, on OpenNeuro ds002778.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-10-27,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record, full text from Europe PMC PMC6553574 (main text, Methods, figure
# legends, Tables 1 to 3). The only supplement is Extended Data 1, the analysis code, which is the
# GitHub repository read below. Figures were not opened; no claim needs a value read off a figure.
#
# Code read: https://github.com/SwannLab/Jackson_2019 at commit a7c89f50106aa4ccec76ace18bbfa45a5440545e
# (2020-05-19). It holds utils.py (loading the preprocessed traces, shape and PAC per recording),
# shape.py (zero crossings, peaks and troughs, sharpness, steepness), pac.py (normalized modulation
# index, Ozkurt and Schnitzler 2011) and notebooks Figure_1, Figures_2,3 and Figure_4. The notebooks
# print the Wilcoxon, rank sum, Spearman and Cohen's d values of Tables 1 and 2 (beta) and Figure 3.
# The code starts from preprocessed MATLAB files (AVG_motor.mat, rejectscombined.mat) that are not in
# the repository: the MATLAB preprocessing, the manual artifact marks, the mu/alpha analysis, the
# bipolar and CSD analyses, the F7/F8 and T7/T8 tests, the power spectra, the topographies and the Q4
# effect sizes (Table 3) are not in the code.
#
# Data the paper used (Methods, Participants and Data collection): resting scalp EEG from a dataset
# first published by George et al. (2013) and reanalysed by Swann et al. (2015). 15 PD patients (8
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "^dataset:" claims/jackson-2019.yaml claims/richardson-2018.yaml claims/dimakopoulos-2022.yaml; grep -c "^- id" claims/jackson-2019.yaml
```

```
claims/jackson-2019.yaml:90:dataset:
claims/richardson-2018.yaml:118:dataset:
claims/dimakopoulos-2022.yaml:80:dataset:
24
```

**Agent calls Write**

```json
{
 "file_path": "claims/wimmer-2023.yaml",
 "content": "# Claims for Wimmer, Liu, McNamee & Dolan (2023), PNAS 120(9) e2205211120, \"Distinct replay signatures\n# for prospective decision-making and memory preservation\", on OpenNeuro ds004398.\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"), 2026-12-21,\n# protocol as stated in docs/protocol.md.\n#\n# Text read: the version of record, full text from Europe PMC (PMC9963918, open access JATS): main\n# text, Methods and figure legends; and the SI Appendix (pnas.2205211120.sapp.pdf, Supporting Methods,\n# Supporting Results, Tables S1 to S4, Figures S1 to S9), as text extracted from the PDF. Figures were\n# not opened; no claim needs a value read off a figure.\n#\n# Code read: https://github.com/gewimmer-neuro/multistep_replay at commit\n# 1a46ec13fa969c865204a5cebebb4d2e65d1b9b1 (2021-11-05). It holds example scripts only:\n# preprocessing_example_OPT.m (OSL import of the CTF data, 0.5 Hz high-pass, mains filter, downsampling\n# to 100 Hz, bad-segment marking, ICA artifact removal using the three eye-tracking channels with\n# kurtosis and cardiac identification, epoching -0.5 to 2.5 s around trigger code 1, the choice cue,\n# with outlier detection), TrySeqCue_currother_example.m (TDLM sequenceness for the planning period,\n# current and other world transition matrices), procstartup_example.m and specifysubjects_example.m\n# (paths, lags 1 to 60 samples, lasso grid 0.001 to 0.01). There is no code for the classifiers, the\n# feedback period sequenceness, the lag permutation, the multilevel regressions (R), the reinforcement\n# learning models, the beamforming, the time-frequency analyses or the RSA.\n# What the code settles where the Methods are silent, followed here: in the first TDLM stage a separate\n# regression is fit at each lag, with the 12 states' reactivations at that lag and a constant as\n# predictors (pinv); the second stage regresses the 144 lagged coefficients of each lag on the current\n# world forward and backward, other world forward and backward, self-transition (identity) and constant\n# matrices together; each trial's coefficients are z-scored across the 60 lags (10 to 600 ms); the\n# first 4 trials are excluded; the planning window is samples 17 to 251 at 100 Hz of the 2.5 s pre-choice\n# period (160 ms to 2.5 s after cue onset); the lasso parameter is 0.002. The code also applies a mains\n# filter, which the Methods do not mention; it is kept as in the code.\n#\n# Data the paper used (Methods; SI Appendix, Supporting Methods). 27 volunteers took part; 24 had the\n# MEG session and are analysed (14 female, mean age 23.8 y, 18 to 34). Session 1 (behaviour only, other\n# stimuli) was on a preceding day for 22 of them. Session 2 (MEG, CTF 275-channel axial gradiometer\n# system with 272 channels, 1200 Hz, Eyelink eye tracking in three extra channels and a photodiode\n# channel) had: a localizer of 12 path stimuli, each shown 50 times (600 trials in 4 blocks, 0.85 s\n# picture then a two-word naming question); a structure learning phase of 2 blocks of 20 trials without\n# reward, each followed by 8 memory probe trials; the reward learning phase of 6 blocks of 24 trials (144\n# trials; 100, 88 and 120 trials in the first three participants), each block followed by memory probes;\n# and, for 21 participants, a post-task localizer that is not analysed. Task: two worlds, each with two\n# start states (pairs of shapes) whose shapes lead deterministically to the same two paths of 3 stimuli\n# and to drifting reward points (0 to 9); a reward trial has a 2.5 s planning period, a choice of up to\n# 1.5 s, the three path stimuli (each answered by a left or right button press), a 0.5 or 7.0 s delay\n# (fixed per world), and 5 to 6 s of feedback fading into the inter-trial interval. Measured variables:\n# MEG, choices, reaction times, start state, world, reward points, stakes (1x or 5x, not analysed),\n# memory probe answers and confidence. The paper deposited complete behavioural data on the Open\n# Science Framework (https://osf.io/szjxp/) and the raw MEG on OpenNeuro ds004398; claims are marked\n# `dataset`, and where the OpenNeuro files lack the trial-level behaviour the author takes it from the\n# OSF deposit as the paper's own data (step 4).\n#\n# Shared method, cited, used by the criteria below.\n# M1 Preprocessing (SI Appendix, MEG Pre-processing; code preprocessing_example_OPT.m): per block,\n# 0.5 Hz first-order IIR high-pass, downsampling to 100 Hz (400 Hz for time-frequency), OSL bad channel\n# detection, FastICA with 150 components and automated artifact classification, epoching. Planning\n# epochs 2.5 s from trial onset; feedback epochs 3.5 s starting 1.5 s after reward onset; in each epoch,\n# values of a channel above 7 times the mean absolute deviation are set to zero. First 4 reward trials\n# and trials with missed responses are excluded.\n# M2 Classifiers (Methods, MEG Data Decoding; SI Appendix, MEG data decoding and cross-validation): one\n# lasso logistic regression per path stimulus (12), on the good sensors, trained on localizer data 200 ms\n# after stimulus onset; negatives are the other stimuli's trials and pre-stimulus fixation data; lasso\n# parameter 0.002 (SI and code). Applied to each time point of each period, giving a time by 12 matrix of\n# reactivation probabilities.\n# M3 Sequenceness (Methods, Sequenceness Measure; SI Appendix, Sequenceness measure; code): TDLM as in\n# the code (above), lags 10 to 600 ms, per trial, z-scored across lags. For lag localization one model\n# with all 4 paths (forward TF, backward TB = TF transposed); for trial analyses separate current world\n# and other world forward and backward matrices, each holding both paths of a world.\n# M4 Lag localization (SI Appendix, Sequenceness measure, paragraphs 5 and 6): sequenceness averaged\n# over trials within participant, then over participants; 100 shuffled transition matrices of only\n# invalid transitions, each with four independent paths of three states (eight entries); per\n# permutation the maximum over lags; threshold the 95th percentile of the 100 maxima, separately for\n# forward and backward and for each period.\n# M5 Multilevel models (SI Appendix, Behavioral analysis, Regression, and Multilevel regression models):\n# R, nlme lme for linear and glmmTMB for logistic models; all predictors and interactions as random\n# effects by participant (maximal), with correlations between random effects when the model\n# converges; all relevant sequenceness measures in the same model; variables z-scored across trials\n# where coefficients are compared; contrasts with multcomp glht. Two-tailed unless stated.\n# M6 Rarity (Methods, Rarity of Experience): per world, frequency f updated each trial by\n# f <- f + 0.10 (x - f), with x 1 when the world appears and 0 when it does not; rarity is the inverse.\n# M7 Reinforcement learning (SI Appendix, Reinforcement learning): model-based Q-learning with learning\n# rate, softmax inverse temperature, decay of non-chosen values and decay of non-presented world values\n# toward 0.5; rewards rescaled to [0 1]; values start at 0.5; fit per participant by maximum likelihood\n# with fmincon; trial variables from the model simulated on each participant's experience with its\n# best-fit parameters. Model-free and hybrid models as in the SI equations 1 to 9.\n# M8 TOST (SI Appendix, Statistical correction and null effects): TOSTER, bounds of Cohen's d = 0.60.\n#\n# Details the paper and the code leave open, with the readings each criterion names.\n# O1 Direction of the trial-wise sequenceness models. (a) The task variable (start state change, value,\n# rarity) is the outcome and the current and other world sequenceness values are the predictors, as\n# the SI section Multilevel regression models says (logistic for the binary start state change, which\n# fits the z statistics reported for it, linear for value and rarity, which fit the t statistics); (b)\n# sequenceness is the outcome and the task variable the predictor, as the Results wording (\"sequenceness\n# ... was significantly stronger when the start state changed\") and the Fig. 3B and 4B axes read.\n# O2 Rarity timing and form. The frequency of the other world on trial t is taken (a) after the update\n# with trial t's appearances or (b) before it; the starting frequency is not given (0.5, by analogy with\n# the Q-values' start, or 0); rarity as 1 - f or -f gives the same test.\n# O3 The fixation (null) data used as classifier negatives: the window and the number of samples per\n# trial are not given. Readings (a) one sample per trial at the end of the pre-stimulus fixation,\n# (b) all samples of the 0.5 s pre-stimulus epoch.\n# O4 The maximum over lags in the permutation threshold: (a) lags 10 to 600 ms, (b) 10 to 350 ms.\n# O5 Per-participant effect sizes for across-participant correlations: (a) per-participant regression\n# coefficients, (b) participant-level (random effect plus fixed) coefficients of the multilevel model.\n# Pearson correlation in both.\n# O6 Optimizer start points and the upper bound of the inverse temperature in the RL fits.\n# O7 The memory measure of the structure learning phase: (a) the first transition (Methods, Structure\n# Learning Session 2) or (b) all three stages correct (Methods, Structure Learning Session 1).\n# O8 How a multilevel coefficient is converted to Cohen's d for TOST.\nschema_version: 2\npaper: doi:10.1073/pnas.2205211120\nclaims:\n- id: beh-reward-stay\n  statement: Previous reward in a world strongly increases the probability of repeating the previous\n    path choice in that world.\n  source: Results, Behavior, paragraph 5\n  quote: we quantified the effect of reward and start state on choice ( 51 ), finding a robust overall\n    effect of previous reward on stay choices (β (regression coefficient) = 0.536 [0.424 0.647]; z = 9.434,\n    P < 0.0001)\n  statistics:\n  - test: multilevel logistic regression\n    statistic: z = 9.434\n    p: 0.0001\n    p_relation: \"<\"\n    ci:\n      low: 0.424\n      high: 0.647\n    n: 24 participants\n  expected:\n  - quantity: coefficient of previous reward on stay choice\n    value: 0.536\n    tolerance: 0.112\n  criterion: As the SI Appendix (Behavioral analysis, Regression) describes, a glmmTMB logistic model of\n    stay (the same path chosen as on the previous non-missed trial of the same world) on the previous\n    same-world reward (unmodulated points), same versus different start state and their interaction, all\n    as random effects (M5); missed trials excluded. Whether reward is scaled or z-scored is not given\n    (O-reading here; raw points and z-scored points are both run). Reproduced when the reward coefficient\n    is positive with p < 0.05 and, under one scaling, within the tolerance (the paper's interval).\n- id: beh-no-model-free-interaction\n  statement: The effect of previous reward on staying is the same whether the start state is the same as\n    or different from the previous trial in that world (no reward by start state interaction), so\n    behaviour is model-based; TOST rejects a medium or larger interaction.\n  source: Results, Behavior, paragraph 5; Figure 1D\n  quote: there was an equivalent influence of previous reward on stay choices in the same versus a\n    different start state, consistent with the absence of a significant model-free contribution\n    (interaction between reward and same start state, β = 0.0313 [−0.0365 0.0991]; z = 0.905, P = 0.365)\n  statistics:\n  - about: reward by same start state interaction\n    test: multilevel logistic regression\n    statistic: z = 0.905\n    p: 0.365\n    ci:\n      low: -0.0365\n      high: 0.0991\n    n: 24 participants\n  - about: equivalence of the interaction\n    test: TOST equivalence test\n    p: 0.027\n  criterion: A claim of absence, on the model of beh-reward-stay. Reproduced when the interaction has\n    p >= 0.05; not reproduced when p < 0.05. The coefficient and the TOST (M8, O8) are reported either way.\n  depends_on:\n  - beh-reward-stay\n- id: beh-rt-slower-different-start\n  statement: Reaction times are slower on trials whose start state differs from the previous trial in\n    that world.\n  source: Results, Behavior, paragraph 5\n  quote: we found that reaction times were overall slower for choices on start state change trials\n    (different versus same start state trials β = 0.009 [0.0017 0.0163]; z = 2.423, P = 0.0155)\n  statistics:\n  - test: multilevel regression\n    statistic: z = 2.423\n    p: 0.0155\n    ci:\n      low: 0.0017\n      high: 0.0163\n    n: 24 participants\n  expected:\n  - quantity: coefficient of different start state on reaction time\n    value: 0.009\n    tolerance: 0.0073\n    unit: s\n  criterion: A linear multilevel model (lme, M5) of choice reaction time on different versus same start\n    state, random slope by participant. The unit of reaction time (s, as the coefficient's size suggests)\n    and whether it is log transformed are not given; s is the main reading, log s a variant. Reproduced\n    when the coefficient is positive with p < 0.05.\n- id: beh-option-regression\n  statement: In a regression of option identity on the previous choice and reward, previous reward\n    strongly affects choice and does not interact with start state; the per-participant interaction\n    correlates with the hybrid model's model-based weight w.\n  source: SI Appendix, Supporting Results, Choice regression analysis\n  quote: we found a strong overall effect of previous reward receipt on choice (reward effect on choice,\n    multilevel logistic regression coefficient β = 0.529 [0.420 0.637]; z = 9.582, P < 0.001)\n  statistics:\n  - about: reward effect on choice\n    test: multilevel logistic regression\n    statistic: z = 9.582\n    p: 0.001\n    p_relation: \"<\"\n    ci:\n      low: 0.42\n      high: 0.637\n  - about: reward by same start state interaction\n    test: multilevel logistic regression\n    statistic: z = 1.156\n    p: 0.248\n    ci:\n      low: -0.0248\n      high: 0.0961\n  - about: per-participant interaction against hybrid w\n    test: correlation\n    statistic: r = 0.663\n    p: 0.0004\n  expected:\n  - quantity: reward effect on option choice\n    value: 0.529\n    tolerance: 0.109\n  - quantity: correlation of interaction index with w\n    value: 0.663\n    tolerance: 0.066\n  criterion: Option identity (coded 0 and 1) on previous same-world choice, reward, same start state and\n    their interactions (SI Methods, second model); glmmTMB, maximal random effects (M5). The SI gives\n    no history length beyond the previous trial, which is used. Per-participant interaction\n    coefficients from bayesglm (arm) fits (SI Methods) correlated (Pearson) with the hybrid model's w\n    (M7). Reproduced when the reward effect is positive with p < 0.05 and in tolerance, the interaction\n    has p >= 0.05, and the correlation is positive with p < 0.05.\n  depends_on:\n  - beh-rl-model-comparison\n- id: beh-rl-model-comparison\n  statement: A pure model-based RL model fits choices as well as or better than the hybrid model once\n    complexity is penalized, the model-free model fits poorly, and the model-based model fits best for\n    more than 83% of participants.\n  source: Results, Behavior, paragraph 6; SI Appendix, Tables S1 and S2\n  quote: Overall, behavior was best explained by a model-based controller, which outperformed the hybrid\n    model, while the fit of the model-free controller was poor ... At the individual participant level,\n    the model-based controller provided a better fit for more than 83% of participants.\n  expected:\n  - quantity: summed negative log likelihood, model-free\n    value: 1948.43\n    tolerance: 194.8\n  - quantity: summed negative log likelihood, model-based\n    value: 1624.75\n    tolerance: 162.5\n  - quantity: summed negative log likelihood, hybrid\n    value: 1576.43\n    tolerance: 157.6\n  - quantity: AIC, model-based\n    value: 3441.51\n    tolerance: 344.2\n  - quantity: BIC, model-based\n    value: 3726.61\n    tolerance: 372.7\n  - quantity: fraction of participants better fit by the model-based model\n    value: 0.83\n    tolerance: 0.083\n  criterion: Models of M7, fit per participant, values summed over the 24 participants. Table S2's numbers\n    fit AIC = 2 NLL + 2k per participant (k = 5, 4, 6 for model-free, model-based, hybrid) and BIC with\n    the log of about 144 trials, which is used. Reproduced when the model-based BIC is the lowest of the\n    three, its AIC is within 1% of the hybrid's or lower, the model-free fit is the worst, and the\n    fraction of participants better fit by the model-based model is above 0.75. Which comparison the 83%\n    is is open; readings (a) model-based against hybrid by BIC, (b) by AIC, (c) model-based against\n    model-free by likelihood. Hybrid w is reported; the SI text gives its median as 0.802 and Table S1 as\n    0.87, and both are shown.\n- id: beh-memory-high\n  statement: Path memory is high at the end of structure learning and stays high through reward learning,\n    with no effect of block.\n  source: Results, Behavior, paragraph 7\n  quote: Memory performance, already at a high level at the end of the incentivized structure learning\n    phase (second half, 87.5% [78.2 96.8]), was maintained at this level across the reward learning\n    phase (mean 95.0% [91.3 98.7], with all blocks above 92%; effect of block, P > 0.64)\n  statistics:\n  - about: effect of block on memory\n    p: 0.64\n    p_relation: \">\"\n  expected:\n  - quantity: structure learning memory, second test\n    value: 87.5\n    tolerance: 9.3\n    unit: \"%\"\n  - quantity: reward learning memory, mean\n    value: 95.0\n    tolerance: 3.7\n    unit: \"%\"\n  criterion: Memory probe accuracy per participant, mean over participants. Accuracy is (a) all three\n    stages correct or (b) the first transition only (O7). The test of block is not named; a linear\n    multilevel model of accuracy on block (M5) is the reading, a repeated-measures ANOVA a variant.\n    Reproduced when both means are in tolerance under one reading, every block mean is above 92% less\n    10%, and block has p >= 0.05. Needs the memory probe answers, which may only be in the OSF deposit.\n- id: beh-world-change-cost\n  statement: Switching worlds from one trial to the next reduces the influence of previous reward on\n    choice.\n  source: SI Appendix, Supporting Results, Behavioral effect of trial-to-trial world change\n  quote: Indeed, alternating from one world to another had a negative effect on performance, decreasing\n    the influence of previous reward on choice (β = –0.0482 [–0.0883 –0.0081]; z = –2.355, P = 0.019).\n  statistics:\n  - test: multilevel logistic regression\n    statistic: z = -2.355\n    p: 0.019\n    ci:\n      low: -0.0883\n      high: -0.0081\n  expected:\n  - quantity: reward by world change interaction\n    value: -0.0482\n    tolerance: 0.0401\n  criterion: The stay model of beh-reward-stay with a world change regressor (current world differs from\n    the previous trial's) and its interaction with previous reward. Reproduced when the interaction is\n    negative with p < 0.05.\n  depends_on:\n  - beh-reward-stay\n- id: beh-model-based-stable\n  statement: The model-based (different start state) reward effect does not change between the halves\n    of the task, while the same start state reward effect increases.\n  source: SI Appendix, Supporting Results, No change in model-based behavior across time\n  quote: We found a consistent model-based effect across time (first half β = 0.467 [0.320 0.613]; z =\n    6.255, P < 0.0001; second half β = 0.515 [0.376 0.654]; z = 7.238, P < 0.0001; trial interaction β\n    = 0.059 [–0.089 0.207]; z = 0.783, P = 0.434; TOST P = 0.021).\n  statistics:\n  - about: model-based reward effect by trial interaction\n    test: multilevel logistic regression\n    statistic: z = 0.783\n    p: 0.434\n  - about: model-free (same start) reward effect by trial interaction\n    test: multilevel logistic regression\n    statistic: z = 2.160\n    p: 0.031\n  criterion: The stay model fit separately on different start state and same start state trials, with\n    the reward by trial interaction (trial number z-scored). A claim of absence for the different start\n    state trials (reproduced when p >= 0.05) and a positive effect for same start state trials (p < 0.05).\n    Both are needed for reproduced; one alone is partial.\n  depends_on:\n  - beh-reward-stay\n- id: dec-localizer-peak\n  statement: Classifiers trained on the localizer discriminate the 12 path stimuli, with peak decoding\n    140 to 210 ms after stimulus onset.\n  source: Results, Sequenceness Identification, paragraph 1; Figure 2A and 2B\n  quote: A classifier trained during a pre-task localizer showed successful discrimination of all path\n    stimuli, with peak decoding evident from 140 to 210 ms after stimulus onset.\n  criterion: Classifiers of M2 trained at each 10 ms from 0 to 800 ms, accuracy as the share of left-out\n    trials whose highest-probability classifier is the shown stimulus. The folds are not given; leave\n    one trial out per stimulus and 10-fold are both run, and O3 applies. Reproduced when every\n    participant's peak and the group peak lie between 120 and 230 ms (the range widened by about 10% of\n    its bounds) and group accuracy there exceeds chance (1/12) by a one-sample t-test, p < 0.05.\n- id: dec-cross-task\n  statement: Classifiers trained on the localizer generalize to the path stimuli shown during reward\n    learning.\n  source: Results, Sequenceness Identification, paragraph 1; SI Appendix, Figure S4B\n  quote: The trained classifier generalized from the localizer to the actual presentation of path objects\n    during reward learning, showing significant across-task classification (t (23 ) = 7.361, P < 10 −7\n  statistics:\n  - test: t-test, true state against non-presented state\n    statistic: t(23) = 7.361\n    p: 1.0e-7\n    p_relation: \"<\"\n    n: 24 participants\n  expected:\n  - quantity: t statistic\n    value: 7.361\n    tolerance: 0.736\n  criterion: Classifiers trained at 200 ms (M2) applied to reward learning path stimulus presentations;\n    per participant the mean predicted probability of the shown state and of the other world states over\n    190 to 210 ms after onset (Fig. S4B legend); paired t-test over participants. The comparison set is\n    (a) the other world states (Fig. S4B) or (b) all non-presented states. Reproduced when the shown\n    state is higher with p < 1e-7 under one reading; partially reproduced when p < 0.05 only.\n  depends_on:\n  - dec-localizer-peak\n- id: dec-reactivation-vs-permuted\n  statement: During planning and after feedback, classifier time series have higher means and skewness\n    than those of permuted classifiers, evidence of stimulus reactivation.\n  source: Results, Sequenceness Identification, paragraph 1; SI Appendix, MEG data decoding and\n    cross-validation, paragraph 3\n  quote: We also found evidence for significant reactivation of stimuli both during planning and after\n    feedback (as compared to reactivation derived from permuted classifiers; P -values < 0.01; see Methods ).\n  statistics:\n  - test: comparison with permuted classifiers\n    p: 0.01\n    p_relation: \"<\"\n  criterion: Permuted classifiers shuffle each trained weight vector across its non-zero sensors (SI).\n    Per participant, the mean and skewness of the 12 reactivation time series averaged over stimuli, real\n    against permuted; the number of permutations and the test are not given (100 permutations; a paired\n    t-test over participants of real against the mean permuted value). Reproduced when both measures are\n    higher in both periods at p < 0.01.\n  depends_on:\n  - dec-cross-task\n- id: seq-planning-lags\n  statement: During planning there is significant forward sequenceness at state-to-state lags of 70 and\n    80 ms and 190 to 200 ms, and no significant backward sequenceness.\n  source: Results, Sequenceness Identification, paragraph 3; Figure 2C and 2D; SI Appendix, Figure S5A\n  quote: These analyses revealed that during planning, there was significant forward sequenceness, with a\n    state-to-state time lag of 70 and 80 ms and also of 190 to 200 ms. ... We found no significant\n    evidence for backward sequenceness during planning.\n  criterion: Lag localization of M3 and M4 in the planning window, all four paths. Reproduced when the\n    forward curve exceeds the threshold at 70 ms and at 190 or 200 ms and the backward curve exceeds it\n    nowhere; partially reproduced when only the 70 ms forward effect holds. Both readings of O4 and O3.\n  depends_on:\n  - dec-cross-task\n- id: seq-feedback-lags\n  statement: After feedback (latter 3.5 s) there is significant backward sequenceness at lags of 10 to\n    50 ms peaking at 40 ms, and forward sequenceness at 60 to 70 ms.\n  source: Results, Sequenceness Identification, paragraph 4; Figure 2C and 2D\n  quote: Here, we identified significant sequenceness with a peak state-to-state time lag at 40 ms in a\n    backward direction and 60 to 70 ms in the forward direction\n  criterion: As seq-planning-lags, on the feedback window of M1. Reproduced when backward sequenceness\n    exceeds the threshold with its peak at 40 ms (30 to 50 ms allowed) and forward sequenceness exceeds it\n    at 70 ms; partially reproduced when only one holds.\n  depends_on:\n  - dec-cross-task\n- id: plan-generalization\n  statement: Planning period forward sequenceness (70 ms) for current world paths is stronger when the\n    start state differs from the previous trial in that world, when model-based generalization is more\n    beneficial.\n  source: Results, Replay during Planning and Model-Based Generalization, paragraph 2; Figure 3A\n  quote: In line with predictions, sequenceness for current world paths was significantly stronger when\n    the start state changed versus remained the same (i.e., when generalization was likely to be more\n    beneficial; multilevel regression β (regression coefficient) = 0.1411 [0.0625 0.2197]; z = 3.519, P =\n    0.0004; Fig. 3 A ).\n  statistics:\n  - test: multilevel regression\n    statistic: z = 3.519\n    p: 0.0004\n    ci:\n      low: 0.0625\n      high: 0.2197\n    n: 24 participants\n  expected:\n  - quantity: generalization coefficient, current world forward 70 ms\n    value: 0.1411\n    tolerance: 0.0786\n  criterion: Per trial, planning period current world and other world forward sequenceness at 70 ms (M3).\n    Different start state is relative to the previous trial in the same world (Fig. 1C legend). Model per\n    O1 (a) glmmTMB logistic of different start on both sequenceness values, z-scored, or (b) linear model\n    of current world sequenceness on different start; random effects as M5. Reproduced when the current\n    world coefficient is positive with p < 0.05 and, under one reading, in tolerance.\n  depends_on:\n  - seq-planning-lags\n- id: plan-generalization-other-world-null\n  statement: Other world planning sequenceness is unrelated to generalization, and the current world\n    effect is larger than the other world effect.\n  source: Results, Replay during Planning and Model-Based Generalization, paragraph 2\n  quote: There was no relationship between sequenceness for other world paths and generalization (β =\n    −0.0201 [−0.0979 0.0577]; z = −0.506, P = 0.613; other world TOST equivalence test P = 0.012; current\n    versus other difference z = 2.829, P = 0.0023, one-tailed).\n  statistics:\n  - about: other world coefficient\n    test: multilevel regression\n    statistic: z = -0.506\n    p: 0.613\n    ci:\n      low: -0.0979\n      high: 0.0577\n  - about: other world equivalence\n    test: TOST equivalence test\n    p: 0.012\n  - about: current against other world coefficient\n    test: contrast of coefficients, one-tailed\n    statistic: z = 2.829\n    p: 0.0023\n  criterion: From the model of plan-generalization (O1 (a) and (b); for (b) other world sequenceness as a\n    second outcome). Absence judged on the paper's test, the other world coefficient at p >= 0.05; the\n    difference by a glht contrast (M5), one-tailed. Reproduced when the absence holds and the contrast\n    has p < 0.05; partially reproduced when only one holds.\n  depends_on:\n  - plan-generalization\n- id: plan-generalization-controls\n  statement: The generalization effect is stable across trials, is present for both the to-be chosen and\n    the to-be nonchosen current world paths, and peaks at the 70 ms lag.\n  source: Results, Replay during Planning and Model-Based Generalization, paragraph 2; Figure 3B\n  quote: Further, the effect of generalization was stable across trials (positive interaction with trial,\n    t = 1.055, P = 0.292 ... This relationship was also qualitatively similar for both the to-be chosen\n    and the to-be nonchosen paths ( P -values < 0.033).\n  statistics:\n  - about: interaction with trial\n    statistic: t = 1.055\n    p: 0.292\n  - about: chosen and nonchosen paths separately\n    p: 0.033\n    p_relation: \"<\"\n  criterion: The model of plan-generalization with a trial by generalization interaction (p >= 0.05 for\n    stability), then with the current world matrix split into chosen and nonchosen paths (each positive,\n    p < 0.05), then refit at each lag 10 to 130 ms (the 70 ms coefficient the largest or within 10% of\n    it). Reproduced when all three hold; partially reproduced when two do.\n  depends_on:\n  - plan-generalization\n- id: plan-specific-to-forward\n  statement: The generalization effect is specific to planning period forward replay; current world\n    backward replay at 40 and 70 ms, non-sequential reactivation and paired reactivation are unrelated to\n    generalization.\n  source: SI Appendix, Supporting Results, Control analyses demonstrating specificity of replay effects,\n    paragraphs 2 and 4; Table S3\n  quote: First, during planning, current world backward replay at a 40 ms lag showed no relationship to\n    model-based generalization benefit (P = 0.729; TOST P = 0.008), and the forward effect was\n    significantly stronger (z = 2.267, P = 0.012, one-tailed).\n  statistics:\n  - about: backward 40 ms\n    p: 0.729\n  - about: forward against backward 40 ms\n    statistic: z = 2.267\n    p: 0.012\n  - about: backward 70 ms\n    p: 0.406\n  - about: mean reactivation of current world states\n    p: 0.24\n  - about: paired reactivation\n    p: 0.547\n  criterion: As plan-generalization with each control measure in place of forward 70 ms sequenceness:\n    backward 40 and 70 ms (M3), mean classifier probability of current world path states, and paired\n    reactivation (mean Fisher z of zero-lag correlations between states of a path; SI, Non-sequential\n    reactivation analyses). Absence on the paper's test (p >= 0.05 each). Reproduced when all four are\n    absent; the contrasts with forward replay are reported.\n  depends_on:\n  - plan-generalization\n- id: plan-value\n  statement: Planning period current world forward replay correlates with mean state value, but only on\n    same start state trials.\n  source: Results, Replay during Planning and Model-Based Generalization, paragraph 5\n  quote: we found that current world replay strength significantly correlated with mean state value (β\n    (regression coefficient) = 0.0479 [0.0130 0.0829]; t = 2.688, P = 0.0072). However, this relationship\n    was found only on trials where there were no generalization demands\n  statistics:\n  - about: overall\n    test: multilevel regression\n    statistic: t = 2.688\n    p: 0.0072\n    ci:\n      low: 0.013\n      high: 0.0829\n  - about: same start state trials\n    test: multilevel regression\n    statistic: t = 3.440\n    p: 0.006\n    ci:\n      low: 0.0484\n      high: 0.1771\n  - about: different start state trials\n    test: multilevel regression\n    statistic: t = 0.513\n    p: 0.608\n  - about: interaction with start state\n    test: multilevel regression\n    statistic: t = 2.702\n    p: 0.0069\n  expected:\n  - quantity: value coefficient, all trials\n    value: 0.0479\n    tolerance: 0.035\n  - quantity: value coefficient, same start trials\n    value: 0.1128\n    tolerance: 0.0644\n  criterion: Mean state value is the mean of the two options' model-based values from the simulated best\n    fit model (M7). Linear multilevel model per O1 (a) value on current and other world forward 70 ms\n    sequenceness or (b) the reverse; then by start state and with the start state interaction. Reproduced\n    when the overall and same start coefficients are positive with p < 0.05, the different start\n    coefficient has p >= 0.05 and the interaction has p < 0.05; partially reproduced when the overall\n    effect alone holds. The paper prints P = 0.006 with t = 3.440 for same start trials, which does not\n    match a large-sample t; the sign and p < 0.05 are judged.\n  depends_on:\n  - plan-generalization\n  - beh-rl-model-comparison\n- id: struct-backward-memory\n  statement: In the structure learning phase, the increase in inter-trial backward replay (40 ms) from\n    the first to the second half does not reach significance but correlates with memory across\n    participants.\n  source: Results, Backward Replay Prioritization at Feedback and Memory Preservation, paragraph 1; SI\n    Appendix, Figure S6C\n  quote: Backward replay exhibited a numerical, but nonsignificant, increase across time (40-ms lag,\n    second half–first half trials; 0.101 [−0.034 0.237]; P = 0.136). Notably, increased backward replay\n    from early to late trials in this initial phase correlated significantly with individual differences\n    in memory performance during this phase (r = 0.409, P = 0.0470\n  statistics:\n  - about: second minus first half backward sequenceness\n    p: 0.136\n    ci:\n      low: -0.034\n      high: 0.237\n  - about: correlation with memory\n    statistic: r = 0.409\n    p: 0.047\n    n: 24 participants\n  expected:\n  - quantity: second minus first half backward sequenceness at 40 ms\n    value: 0.101\n    tolerance: 0.136\n  - quantity: mean structure learning memory\n    value: 78.6\n    tolerance: 10.7\n    unit: \"%\"\n  - quantity: correlation of replay increase with memory\n    value: 0.409\n    tolerance: 0.041\n  criterion: Sequenceness (M3) with all paths in the 4 s inter-trial interval from the offset of the third\n    path stimulus (SI, MEG Pre-processing), mean of trials 21 to 40 minus mean of trials 1 to 20, 40 ms\n    backward; one-sample t-test. Memory is the mean of the two structure learning probe tests (O7 (a) or\n    (b)). Pearson correlation. Reproduced when the half difference has p >= 0.05 and the correlation is\n    positive with p < 0.05 under one reading.\n  depends_on:\n  - seq-feedback-lags\n- id: fb-rarity-other-world\n  statement: Feedback period backward replay (40 ms) of other world paths is stronger the more rarely\n    the other world has been experienced in recent trials.\n  source: Results, Backward Replay Prioritization at Feedback and Memory Preservation, paragraph 2;\n    Figure 4A\n  quote: We found that backward replay of other world paths was greater when they had been experienced\n    less frequently over recent trials (rarity effect for other world paths, all trials β = 0.0513\n    [−0.0921 −0.0104]; t = 2.463, P = 0.0139; Fig. 4 A ).\n  statistics:\n  - test: multilevel regression\n    statistic: t = 2.463\n    p: 0.0139\n    ci:\n      low: -0.0921\n      high: -0.0104\n    n: 24 participants\n  expected:\n  - quantity: rarity coefficient, other world backward 40 ms\n    value: 0.0513\n    tolerance: 0.0409\n  criterion: Rarity of the other world per M6 and O2 (a and b). Linear multilevel model (M5) per O1 (a)\n    rarity on current and other world backward 40 ms feedback sequenceness or (b) the reverse. The\n    printed interval is that of the frequency coefficient (negative); the size of the coefficient is\n    judged against 0.0513. Reproduced when greater rarity goes with greater other world backward\n    sequenceness with p < 0.05 and, under one reading, the size is in tolerance.\n  depends_on:\n  - seq-feedback-lags\n- id: fb-rarity-current-world-null\n  statement: Current world backward replay at feedback is unrelated to rarity, the other world effect is\n    stronger, and the other world effect is stable across trials.\n  source: Results, Backward Replay Prioritization at Feedback and Memory Preservation, paragraph 2\n  quote: We found no relationship between current world replay and rarity (current β = −0.0101 [−0.0307\n    0.0509]; t = 0.486, P = 0.627; TOST P = 0.011; other versus current difference z = −2.076, P =\n    0.0190, one-tailed; Fig. 4 A ).\n  statistics:\n  - about: current world coefficient\n    test: multilevel regression\n    statistic: t = 0.486\n    p: 0.627\n  - about: equivalence\n    test: TOST equivalence test\n    p: 0.011\n  - about: other against current world\n    test: contrast of coefficients, one-tailed\n    statistic: z = -2.076\n    p: 0.019\n  - about: interaction of the other world effect with trial\n    statistic: t = 0.487\n    p: 0.627\n  criterion: From the model of fb-rarity-other-world. Absence on the paper's test (current world\n    coefficient p >= 0.05; trial interaction p >= 0.05); the glht contrast one-tailed at p < 0.05.\n    Reproduced when all hold; partially reproduced when the absence holds without the contrast.\n  depends_on:\n  - fb-rarity-other-world\n- id: fb-last-trial-control\n  statement: Without assumptions about learning rate, other world backward replay is stronger when the\n    other world was last experienced more than one trial ago than when it was experienced on the\n    previous trial.\n  source: Results, Backward Replay Prioritization at Feedback and Memory Preservation, paragraph 2\n  quote: other world replay was stronger when the other world had been experienced more than one trial\n    ago versus when experienced on the previous trial ( P = 0.0469).\n  statistics:\n  - p: 0.0469\n  criterion: As fb-rarity-other-world with a binary predictor (other world on the previous trial or\n    not) in place of rarity (Methods, Rarity of Experience, last sentence). Reproduced when the effect has\n    that direction with p < 0.05.\n  depends_on:\n  - fb-rarity-other-world\n- id: fb-rarity-specificity\n  statement: The rarity effect is specific to feedback period backward replay; other world forward\n    replay at planning or feedback, planning backward replay, 160 ms backward replay and non-sequential\n    reactivation are unrelated to rarity, and the rarity effect does not interact with other world value.\n  source: SI Appendix, Supporting Results, Control analyses, Recent experience (memory preservation)\n    and replay; Table S3\n  quote: First, during the planning period, we found no modulation of other world forward replay at a\n    70 ms state-to-state lag and recent experience (P = 0.988; TOST P = 0.004)\n  statistics:\n  - about: planning other world forward 70 ms\n    p: 0.988\n  - about: planning other world backward 40 ms\n    p: 0.606\n  - about: feedback other world forward 70 ms\n    p: 0.69\n  - about: interaction of rarity with other world value\n    p: 0.778\n  - about: feedback backward 160 ms\n    p: 0.438\n  criterion: As fb-rarity-other-world with each control measure. Absence on the paper's test, p >= 0.05\n    for each. Reproduced when all five are absent; partially reproduced when four are.\n  depends_on:\n  - fb-rarity-other-world\n- id: fb-rarity-vs-planning-replay\n  statement: Across participants, a stronger modulation of feedback backward replay by rarity goes with\n    weaker planning period forward replay on world change trials.\n  source: Results, Backward Replay Prioritization at Feedback and Memory Preservation, paragraph 3;\n    Figure 4C\n  quote: we found an inverse relationship between the strength of the modulation of backward replay by\n    rarity and planning replay across participants (current world forward replay, world change trials r\n    = −0.521, P = 0.009; Fig. 4 ).\n  statistics:\n  - statistic: r = -0.521\n    p: 0.009\n    n: 24 participants\n  expected:\n  - quantity: correlation\n    value: -0.521\n    tolerance: 0.052\n  criterion: Per participant, the rarity effect of fb-rarity-other-world (O5 (a) or (b)) and the mean\n    planning period current world forward 70 ms sequenceness over world change trials; Pearson\n    correlation. Reproduced when it is negative with p < 0.05 and, under one reading, in tolerance.\n  depends_on:\n  - fb-rarity-other-world\n- id: rl-replay-inverse-temperature\n  statement: On world change trials, choices preceded by high other world backward replay at feedback\n    have a higher softmax inverse temperature than choices preceded by low replay.\n  source: Results, Backward Replay Prioritization at Feedback and Memory Preservation, paragraph 4\n  quote: We found a significantly higher inverse temperature when choices were preceded by high replay\n    versus low feedback replay (world change trials; high replay median = 19.40; low replay = 14.27; z =\n    2.171, P = 0.015, one-tailed, Wilcoxon signed-rank test).\n  statistics:\n  - test: Wilcoxon signed-rank test, one-tailed\n    statistic: z = 2.171\n    p: 0.015\n    n: 24 participants\n  expected:\n  - quantity: median inverse temperature, high replay\n    value: 19.4\n    tolerance: 1.94\n  - quantity: median inverse temperature, low replay\n    value: 14.27\n    tolerance: 1.43\n  criterion: The model-based model of M7 with three inverse temperatures (world same; world change with\n    low and with high preceding replay; SI equations 10 and 11). Replay is the previous trial's feedback\n    other world backward 40 ms sequenceness; high is at or above the participant's 60th percentile,\n    stepped down until at least 10 high trials (SI). The percentile is over (a) all trials' values or (b)\n    the values preceding world change trials. O6 applies. Reproduced when the high replay parameter is\n    larger by a one-tailed Wilcoxon signed-rank test at p < 0.05; the medians are judged against the\n    tolerances, and a reproduction with medians out of tolerance is partial.\n  depends_on:\n  - fb-rarity-other-world\n  - beh-rl-model-comparison\n- id: rl-replay-controls\n  statement: The inverse temperature effect is specific to backward feedback replay of the relevant\n    world on world change trials; it is absent on world same trials, for current world replay, forward\n    replay, planning period replay and for rarity itself.\n  source: SI Appendix, Supporting Results, Reinforcement learning effects of memory preservation signal;\n    Results, Backward Replay Prioritization at Feedback and Memory Preservation, paragraph 4\n  quote: Control analyses demonstrated that the replay effect on choice was selective to backward replay\n    of the relevant world ( SI Appendix , Results ).\n  statistics:\n  - about: world same trials\n    test: Wilcoxon signed-rank test, one-tailed\n    p: 0.753\n  - about: previous trial current world replay\n    test: Wilcoxon signed-rank test, one-tailed\n    p: 0.173\n  - about: forward replay of the other world\n    test: Wilcoxon signed-rank test, one-tailed\n    p: 0.41\n  - about: planning period backward replay\n    test: Wilcoxon signed-rank test, one-tailed\n    p: 0.274\n  - about: rarity at the 60th percentile\n    test: Wilcoxon signed-rank test, one-tailed\n    p: 0.246\n  criterion: As rl-replay-inverse-temperature with each substitution named in the SI. Absence on the\n    paper's test, p >= 0.05 for each. Reproduced when all five are absent; partially reproduced when four\n    are.\n  depends_on:\n  - rl-replay-inverse-temperature\n- id: double-dissociation\n  statement: Planning forward replay is unrelated to rarity and feedback backward replay is unrelated to\n    generalization benefit, with each period's own effect significantly stronger, a double dissociation.\n  source: Results, Backward Replay Prioritization at Feedback and Memory Preservation, paragraph 5\n  quote: We found no correlation between planning period forward replay and rarity of recent experience\n    effect (current world 70-ms lag, P = 0.815), with the feedback period significantly stronger than the\n    planning period effect (difference, z = 1.778, P = 0.0378, one-tailed). Conversely, we found no\n    significant correlation between feedback period backward replay and the benefit of generalization\n    (other world 40-ms lag, P = 0.119), while the planning period effect was significantly stronger than\n    the feedback period (difference, z = 2.891, P = 0.002, one-tailed).\n  statistics:\n  - about: planning forward replay and rarity\n    p: 0.815\n  - about: feedback against planning rarity effect\n    test: contrast, one-tailed\n    statistic: z = 1.778\n    p: 0.0378\n  - about: feedback backward replay and generalization\n    p: 0.119\n  - about: planning against feedback generalization effect\n    test: contrast, one-tailed\n    statistic: z = 2.891\n    p: 0.002\n  criterion: Rarity and generalization models as above, each with the planning and the feedback measure.\n    The contrast is (a) a glht contrast within one model holding both measures (M5) or (b) a z of the\n    difference of the coefficients from separate models. Absences on the paper's test (p >= 0.05) and\n    contrasts one-tailed at p < 0.05. Reproduced when all four hold under one reading.\n  depends_on:\n  - plan-generalization\n  - fb-rarity-other-world\n- id: fb-no-reward-rpe\n  statement: Feedback period backward replay (40 ms) is unrelated to reward or reward prediction error,\n    and current world forward replay at feedback is unrelated to reward.\n  source: Results, Backward Replay Prioritization at Feedback and Memory Preservation, paragraph 6; SI\n    Appendix, Feedback period reward response and forward replay; Table S3\n  quote: In additional control analyses, we found no relationship between backward replay and reward\n    feedback or reward prediction error ( SI Appendix , Results and Table S3 ).\n  statistics:\n  - about: backward 40 ms and reward prediction error\n    p: 0.611\n    p_relation: \">\"\n  - about: current world forward 70 ms and reward\n    statistic: t = -1.467\n    p: 0.143\n  criterion: Linear multilevel models (M5, O1) of feedback sequenceness against reward points and against\n    the model-based reward prediction error (M7). Absence on the paper's test, p >= 0.05 for each.\n  depends_on:\n  - seq-feedback-lags\n  - beh-rl-model-comparison\n- id: plan-chosen-vs-nonchosen\n  statement: Planning period sequenceness is similar for to-be chosen and nonchosen paths and does not\n    predict choice.\n  source: SI Appendix, Supporting Results, No relationship between planning period replay and choice\n    identity\n  quote: Thus, overall sequenceness strength was similar for chosen and non-chosen paths (comparison\n    –0.0084 [–0.0612 0.0445]; t(23) = –0.327, P = 0.746; TOST P = 0.0078).\n  statistics:\n  - test: t-test\n    statistic: t(23) = -0.327\n    p: 0.746\n    ci:\n      low: -0.0612\n      high: 0.0445\n  criterion: Per participant, mean planning forward 70 ms sequenceness for the chosen and the nonchosen\n    current world path; paired t-test. Absence on the paper's test (p >= 0.05).\n  depends_on:\n  - seq-planning-lags\n- id: seq-across-period-correlation\n  statement: Across participants, mean forward replay at 70 ms during planning correlates with the same\n    measure at feedback, while mean backward replay at 40 ms does not.\n  source: SI Appendix, Supporting Results, Across-sequenceness correlations, paragraph 4\n  quote: Across periods, we found that mean forward replay during planning was correlated with the same\n    measure at feedback (70 ms lag; r = 0.694, P = 0.00017, uncorrected for multiple comparisons)\n  statistics:\n  - about: forward 70 ms\n    statistic: r = 0.694\n    p: 0.00017\n  - about: backward 40 ms\n    statistic: r = 0.0169\n    p: 0.938\n  expected:\n  - quantity: correlation of mean forward 70 ms sequenceness, planning against feedback\n    value: 0.694\n    tolerance: 0.069\n  criterion: Per participant, mean over trials of all-path sequenceness (M3); Pearson correlation.\n    Reproduced when the forward correlation is in tolerance with p < 0.05 and the backward one has p >=\n    0.05.\n  depends_on:\n  - seq-planning-lags\n  - seq-feedback-lags\n- id: beamforming-hippocampus\n  statement: Replay onsets during planning and after feedback are associated with power increases in\n    clusters from visual cortex into the hippocampus; in a hippocampal ROI, right hippocampus during\n    planning and bilateral hippocampus after feedback.\n  source: Results, Replay Onset Beamforming and Time-Frequency Analyses, paragraph 2; Figure 5; SI\n    Appendix, Table S4\n  quote: At both planning and feedback periods, we identified power increases associated with replay\n    onset in clusters extending from peaks in the visual cortex into the hippocampus\n  statistics:\n  - about: whole-brain clusters\n    test: permutation-based cluster correction\n    p: 0.05\n    p_relation: \"<\"\n    corrected: whole-brain FWE\n  - about: hippocampal ROI clusters\n    test: permutation-based cluster correction\n    p: 0.05\n    p_relation: \"<\"\n    corrected: ROI FWE\n  criterion: Replay onsets per SI (Identifying replay onsets; R thresholded at its 95th percentile within\n    participant, with a 200 ms pre-onset baseline below the 90th percentile), planning forward 70 ms and\n    feedback backward 40 ms, both worlds. LCMV beamforming on a 5 mm MNI grid, single-shell forward\n    model, covariance from 1.5 to 47.3 Hz, baseline -100 to -50 ms; OSL permutation, cluster-forming\n    P < 0.01, 5000 permutations. The structural images and coregistration are not described; the\n    template head model is the reading when no structurals are given. The post-onset window of power is\n    not given. Reproduced when each period has a significant whole-brain cluster reaching the\n    hippocampus and the ROI analysis finds right hippocampus (planning) and both hippocampi (feedback);\n    partially reproduced when one period holds.\n  depends_on:\n  - seq-planning-lags\n  - seq-feedback-lags\n- id: tf-replay-onset\n  statement: Replay onset in both periods is associated with increased 5 to 40 Hz power, with no main\n    effect in the ripple band; at feedback, other world onset ripple power correlates with the rarity\n    replay effect across participants.\n  source: Results, Replay Onset Beamforming and Time-Frequency Analyses, paragraph 3; SI Appendix,\n    Figure S8\n  quote: we found that replay onset for both the planning and feedback periods related to increased power\n    centered at 5 to 40 Hz ( P < 0.05, permutation-based cluster correction; SI Appendix , Fig. S8 ).\n  statistics:\n  - about: 5 to 40 Hz power at onset\n    test: permutation-based cluster correction\n    p: 0.05\n    p_relation: \"<\"\n  - about: ripple power against rarity effect\n    statistic: r = 0.527\n    p: 0.016\n    corrected: two comparisons\n  - about: theta power against rarity effect\n    statistic: r = 0.449\n    p: 0.0572\n    corrected: two comparisons\n  expected:\n  - quantity: correlation of other minus current world onset ripple power with rarity effect\n    value: 0.527\n    tolerance: 0.053\n  criterion: Wavelet power at 400 Hz sampling around onsets (+-200 ms) against a -200 to -150 ms baseline,\n    2D cluster permutation in OSL (threshold P < 0.01, alpha 0.05). Ripple 120 to 150 Hz, theta 5 to 8 Hz\n    at onset (+-2.5 ms) correlated with the rarity effect (O5), Bonferroni over two. Wavelet parameters\n    are not given; a 7-cycle Morlet wavelet is a standard choice and is a deviation. Reproduced when the\n    5 to 40 Hz increase is significant in both periods and the ripple correlation is positive with\n    corrected p < 0.05.\n  depends_on:\n  - beamforming-hippocampus\n  - fb-rarity-other-world\n- id: rsa-position\n  statement: After learning, stimuli at the same path position become more similar across worlds (180 to\n    250 ms), and stimuli on the same path become less similar at 800 to 910 ms.\n  source: Results, Generalized Position Representations across Worlds, paragraphs 2 and 3; SI Appendix,\n    Figure S9\n  quote: The effect was evident in an initial peak from 180 to 250 ms ( P < 0.0001 uncorrected), where\n    across-world position information was present for all three individual positions when examined\n    separately ( P -values < 0.0012).\n  statistics:\n  - about: across-world position\n    test: cluster permutation\n    p: 0.05\n    p_relation: \"<\"\n    corrected: FWE\n  - about: path identity decrease, peak 820 ms\n    p: 0.00038\n  - about: path identity decrease 800 to 910 ms\n    test: cluster permutation, two-tailed\n    p: 0.05\n    p_relation: \"<\"\n    corrected: FWE\n  criterion: RSA as the SI (Representational similarity analyses) describes, localizer against reward\n    learning path presentations, -100 to 1500 ms, Pearson distance RDMs, 50 ms Gaussian smoothing,\n    regression on across-world position, same-world position and path identity, 1000 label permutations\n    of max sum of t. Whether 50 ms is the kernel width or its standard deviation is open; both are run.\n    Reproduced when a positive across-world position cluster significant at FWE 0.05 overlaps 180 to 250\n    ms and a negative path identity cluster overlaps 800 to 910 ms; partially reproduced when one holds.\n  depends_on:\n  - dec-localizer-peak\n"
}
```

```
File created successfully at: claims/wimmer-2023.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
python - <<'EOF'
import re
p='claims/wimmer-2023.yaml'
s=open(p).read()
s=s.replace("Whether reward is scaled or z-scored is not given\n    (O-reading here; raw points and z-scored points are both run).","Whether reward is scaled or z-scored is not given;\n    raw points and z-scored points are both run.")
s=s.replace("each control measure in place of forward 70 ms sequenceness:\n    backward","each control measure in place of forward 70 ms sequenceness,\n    namely backward")
open(p,'w').write(s)
EOF
grep -nE ': *$' claims/wimmer-2023.yaml | grep -vE '^\S*[0-9]+:\s*(- )?[a-z_]+:\s*$' | head; python tools/claims_check.py claims/wimmer-2023.yaml paper/10.1073-pnas.2205211120.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n -- "—" claims/wimmer-2023.yaml; grep -ni "rather" claims/wimmer-2023.yaml; python - <<'EOF'
import yaml
d=yaml.safe_load(open('claims/wimmer-2023.yaml'))
def walk(x,path=''):
    if isinstance(x,dict):
        for k,v in x.items(): walk(v,path+'.'+k)
    elif isinstance(x,list):
        for i,v in enumerate(x): walk(v,path+f'[{i}]')
    elif isinstance(x,str) and ': ' in x: print(path, x[:80])
walk(d)
print(len(d['claims']), sum('criterion' in c for c in d['claims']), sum('statistics' in c for c in d['claims']), sum('expected' in c for c in d['claims']))
EOF
```

```
33 33 29 15
```

**Agent**

I wrote `claims/wimmer-2023.yaml` with 33 claims, and the quote checker passes: 33 quotes, 91 statistical values, 0 problems. Nothing is committed.

**Text read:** the version of record from Europe PMC (PMC9963918, JATS): main text, Methods and figure legends. I also read the full SI Appendix (Supporting Methods and Results, Tables S1–S4, Figures S1–S9) as text extracted from its PDF. I opened no figures.

**Code read:** `gewimmer-neuro/multistep_replay` at commit 1a46ec1 (2021-11-05). It holds example scripts only: preprocessing and the planning-period sequenceness analysis. Where the Methods are silent, it settles these details, which I followed:
- **First stage:** each lag gets its own regression, with all 12 states at that lag plus a constant.
- **Second stage:** one regression with forward and backward matrices for both worlds, plus self-transition and constant terms.
- **Scaling:** each trial's values are z-scored across the 60 lags.
- **Exclusions:** the first 4 trials are dropped.
- **Planning window:** 160 ms to 2.5 s.
- **Lasso parameter:** 0.002.

**Claims:**
- All 33 have quotes.
- 29 record statistics.
- 15 have expected values.
- All 33 have criteria.

They cover behaviour, decoding, lag localization, the planning/generalization and value effects, the feedback rarity effect and its controls, the RL inverse-temperature result, the double dissociation, beamforming, time-frequency and RSA.

**Details left open, with the readings named:**
- **Model direction:** (a) the task variable is the outcome and sequenceness the predictor, as the SI says; this matches z for the binary start-state outcome and t for the others. (b) Sequenceness is the outcome, as the Results wording and the figure axes read.
- **Rarity timing:** the other world's frequency is taken before or after updating with the current trial. The starting frequency is 0.5 or 0.
- **Classifier null data:** one sample at the end of fixation, or the whole 0.5 s pre-stimulus window.
- **Lag range for the permutation maximum:** 10–600 ms or 10–350 ms.
- **Per-participant effects for correlations:** separate per-participant fits, or participant-level coefficients from the multilevel model.
- **Inverse-temperature split:** the 60th percentile is taken over all trials, or over trials before a world change.
- **Structure-learning memory:** the first transition only, or all three stages correct.
- **83% better fit:** model-based against hybrid by BIC or by AIC, or against model-free.
- **Other open points:**
  - The RL fits' optimizer start points and the upper bound of the inverse temperature.
  - How coefficients become Cohen's d for the TOST tests.
  - The test for the block effect on memory.
  - Reaction-time units or transform.
  - Classifier cross-validation folds.
  - Wavelet parameters.
  - Whether the 50 ms RSA kernel is a width or a standard deviation.
  - The beamforming head model and power window.

**Inconsistencies in the paper, recorded in the claims:**
- The rarity confidence intervals have the opposite sign to the printed β (they look like the frequency coefficients).
- The hybrid model's median w is 0.802 in the SI text but 0.87 in Table S1.
- The same-start value effect prints P = 0.006 with t = 3.440, which do not match.

**Missing:**
- The paper's code has nothing for the multilevel regressions, RL models, classifiers, lag permutation, feedback-period sequenceness, beamforming, time-frequency or RSA. Those criteria rest on the Methods and SI alone.
- The paper deposited the complete behavioural data on OSF (osf.io/szjxp), not OpenNeuro. If the OpenNeuro files lack trial-level behaviour or memory probe answers, the author will need the OSF deposit.

## End of run

20 turns, 5 minutes, $2.28 at API prices, result: success.
