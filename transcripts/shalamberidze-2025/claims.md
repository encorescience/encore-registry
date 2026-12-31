# shalamberidze-2025 · claims · run 52666509633

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims tools; wc paper/*.txt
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
ls -la paper; wc paper/*.txt; grep -n '^#' docs/protocol.md | head -80; cat schemas/claims.schema.json; ls claims | head -30
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
awk '/^#+ .*Reader/{f=1;print;next} /^#+ .*(Author|Verifier)/{f=0} f' docs/protocol.md | head -c 45000
```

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

**Agent calls Read**

```json
{
 "file_path": "paper/10.1162-imag.a.44.txt",
 "limit": 330
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1162-imag.a.44.txt",
 "offset": 331
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls papers/datasets/ | grep -i shalam && cat papers/datasets/shalamberidze-2025.yaml; grep -rl "ds007609" --include=* . 2>/dev/null | grep -v '^./.git/' | head; grep -l '^dataset:' claims/*.yaml | wc -l; ls claims | wc -l
```

```
shalamberidze-2025.yaml
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1162/imag.a.44
title: Rhythmic activity in resting-state EEG predicts trait anxiety
datasets:
- archive: openneuro
  id: ds007609
  relation: primary
./targets/openneuro.json
./papers/manifest.yaml
./papers/match/openneuro-ds007609.yaml
./papers/datasets/shalamberidze-2025.yaml
./transcripts/match/openneuro-ds007609/paper-match-report.md
./transcripts/match/openneuro-ds007609/paper-match.md
231
716
```

**Agent calls Bash**

```bash
cat papers/match/openneuro-ds007609.yaml | head -60; grep -il "supplement" paper/*.txt; grep -n "osf\|github\|http" paper/*.txt; f=$(grep -L '^dataset:' claims/*.yaml | xargs grep -l -i "eeg" | head -3); echo $f; head -90 $(echo $f | cut -d' ' -f1)
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import math
try:
    from scipy import stats as s
except ImportError:
    s=None; print("no scipy")
for n,F,d1,d2,R in [("fzo",4.88,4,41,.32),("fzp",3.96,4,41,.28),("pzo",2.53,4,41,.198),("pzp",2.82,4,41,.22),("co",2.698,8,37,.37),("cp",2.86,8,37,.38)]:
    print(n,"R2 from F",round(F*d1/(F*d1+d2),3),"adj",round(1-(1-F*d1/(F*d1+d2))*45/d2,3), s and s.f.sf(F,d1,d2))
if s:
    for t,d in [(2.51,41),(3.47,41),(1.82,41),(1.97,41),(2.45,41),(3.25,41),(.66,41),(2.23,41),(2.59,41),(2.53,37),(2.27,37),(2.36,37),(2.08,37),(1.77,41)]:
        print(t,d,round(2*s.t.sf(t,d),4))
    for r,n in [(.37,46),(.25,46),(.34,46),(.22,46),(.31,51),(.28,51),(.36,51),(.25,51),(.352,46),(.396,46),(.258,46),(.238,46)]:
        t=r*math.sqrt((n-2)/(1-r*r)); print("r",r,n,round(2*s.t.sf(t,n-2),4))
print([round(32**(k/19),2) for k in range(20)]); print([round(2**(k/4),2) for k in range(21)])
print(.33/56.73,.46/27.73,.93/17.26,.94/15.26)
E
```

```
no scipy
fzo R2 from F 0.323 adj 0.256 None
fzp R2 from F 0.279 adj 0.208 None
pzo R2 from F 0.198 adj 0.12 None
pzp R2 from F 0.216 adj 0.139 None
co R2 from F 0.368 adj 0.232 None
cp R2 from F 0.382 adj 0.248 None
[1.0, 1.2, 1.44, 1.73, 2.07, 2.49, 2.99, 3.59, 4.3, 5.16, 6.2, 7.44, 8.93, 10.71, 12.85, 15.43, 18.51, 22.22, 26.66, 32.0]
[1.0, 1.19, 1.41, 1.68, 2.0, 2.38, 2.83, 3.36, 4.0, 4.76, 5.66, 6.73, 8.0, 9.51, 11.31, 13.45, 16.0, 19.03, 22.63, 26.91, 32.0]
0.005817028027498679 0.016588532275513886 0.05388180764774044 0.061598951507208385
```

**Agent calls Bash**

```bash
cat > claims/shalamberidze-2025.yaml <<'E'
# Claims for Shalamberidze, Nash & Caplan (2025), "Rhythmic activity in resting-state EEG predicts
# trait anxiety", Imaging Neuroscience, doi:10.1162/imag.a.44, on OPENNEURO:ds007609.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
# protocol as stated in docs/protocol.md (version pilot-20).
#
# Text read: the full text as served by PubMed Central (PMC12319729, open access JATS), in
# paper/10.1162-imag.a.44.txt: abstract, introduction, Methods, Results, legends, Tables 1 to 5,
# Discussion and the two footnotes. No PDF was supplied, so the figures were not seen. The text
# cites no supplement.
# Code read: none. The paper links no code ("available from the authors upon reasonable request").
# The dataset's files were not looked at, only its archive description.
#
# DATA THE PAPER USED. 69 undergraduates (36 female, 17 to 51 years, all right-handed); 17 are said
# to be excluded for EEG artifacts (more than 20% bad electrodes or bad ICA components). 51 remain
# for STAI and TIPI, and 46 for BIS (five with incomplete BIS). 256-channel EGI Geodesic Sensor
# Net, 500 Hz, recorded against Cz. Four 1-minute phases in one order, eyes open (EO), eyes closed
# (EC), EO, EC, each started by a beep. Scores: BIS, seven items (2, 3, 6, 9, 12, 15, 18) on a
# 7-point scale, 12 and 18 reverse scored, range 7 to 49, mean 37.5; J-BIS, items 2, 3, 6, 9, 15;
# J-FFFS, items 12 and 18; STAI trait, 20 items, range 20 to 80, mean 51.7; TIPI neuroticism,
# items 4 and 9 with 9 reverse scored, range 2 to 14, mean 8. The archive description names another
# questionnaire (RST-PQ) for BIS; the paper's scale and item numbers are those given here.
#
# SHARED MEASURES, cited by the criteria as "the shared measures" (Methods, EEG recording and
# analyses; Oscillation analysis). Artifacts corrected by ICA with ICLabel (EEGLAB), 60 Hz line
# noise removed, event latencies corrected by 18 ms. Single electrodes Fz, Pz, F3, F4, F7, F8.
# Morlet wavelet transform, 6 cycles, 20 logarithmic steps over 1 to 32 Hz. Power is the wavelet
# power before thresholds. Oscillations are Pepisode from BOSC: background spectrum fitted by linear
# regression in log-log space; power threshold at the 95th percentile of the theoretical
# distribution of power at each frequency; duration threshold of three cycles; Pepisode is the
# proportion of time in detected episodes. Theta is 4 to 8 Hz and alpha 9 to 14 Hz, bounds
# included; a band's value is the average over the sampled frequencies in it. Phases are locked to
# the beep, 1 to 60,000 ms, minus 12,000 ms of shoulders, leaving 48,000 ms. Each participant has
# one value per band, electrode and condition, over the condition's two phases.
#
# SHARED REGRESSION, cited as "the shared regression" (Methods, Statistical analysis; Tables 1, 2
# and 4). Ordinary multiple linear regression of BIS score on all named predictors entered together,
# 46 participants, two-sided tests at alpha 0.05, no correction for multiple comparisons. "Beta" is
# the standardised coefficient, as in the tables and Figure 3's legend.
#
# DETAILS THE PAPER LEAVES OPEN, with the readings its text allows. Each is varied in turn from the
# reading listed first, which is the one the text best supports. Claims cite them by letter.
# A. Frequencies. "20 logarithmic steps covering the bandwidth from 1 to 32 Hz" is (A1) 20 steps,
#    so 21 frequencies a quarter octave apart, which include 4 and 8 Hz; or (A2) 20 frequencies,
#    which do not include 8 Hz. The Results speak of 8 Hz as a sampled frequency inside theta, which
#    supports A1.
# B. Shoulders. The 12,000 ms are (B1) 6,000 ms at each end, as "shoulders" and "edge artifacts"
#    suggest; or (B2) all at the start, as the wish to avoid the time after the beep could suggest.
# C. Power window. (C1) the same 48 s as Pepisode ("corresponding ... time windows"); or (C2) the
#    whole 60 s, as Figure 3's legend says for power.
# D. Power scale. The Methods say power was averaged in a band and name no transform. Readings are
#    (D1) log power, and (D2) power as it is. D1 is listed first only because of the printed
#    coefficients at Fz: standardised over unstandardised gives a predictor SD of 0.054 (theta) and
#    0.062 (alpha) times the SD of BIS, thus below about 1.3 for any BIS scores in the 7 to 49
#    range, and nearly equal in the two bands, which suits log power. The base of the logarithm
#    does not change a standardised beta. This is an inference, not a statement of the paper.
# E. Background fit. (E1) one fit per participant and electrode over the continuous recording, as
#    "run on the continuous resting-state EEG recording" suggests; or (E2) one per condition or
#    phase. The text does not say.
# F. Reference. EEG was "initially referenced" to Cz and no later reference is named. Readings are
#    (F1) a common average reference, since "initially" implies a change; or (F2) Cz.
# G. ICA components were chosen by eye with ICLabel as an aid. No rule replaces that. Readings are
#    (G1) the authors' own cleaned data, if deposited; or (G2) removal of the components ICLabel
#    calls eye, muscle or heart with probability above 80%, the one rule the text prints.
# H. Not given at all: filters, treatment of bad electrodes, and which net sensors stand for Fz, Pz,
#    F3, F4, F7 and F8. The net maker's published 10-20 equivalents are the standard choice for the
#    last; what is done for the first two is to be recorded as an assumption.
#
# INCONSISTENCIES IN THE TEXT, noted for the author.
# - 69 less 17 is 52, not the 51 the paper goes on to use.
# - The t statistics are printed with 45 degrees of freedom; the F tests give the residual 41 (four
#   predictors) and 37 (eight). The correlations' df of 45 and 50 are n - 1, not n - 2.
# - Coefficients for the Fz models are unstandardised in the text (56.73, -27.73, 17.26, -15.26) and
#   standardised in Table 1. Those for Pz and the combined models are standardised in both.
# - The Pz power model has p = 0.037 in the text and 0.013 in the notes of Tables 1 and 2. The value
#   0.013 is that of its alpha EO predictor, and F(4,41) = 2.82 suits 0.037.
# - Table 1 marks Pz theta EO power (t = 0.66) as p < 0.1, which t = 0.66 cannot give. Table 2 marks
#   Pz theta EC power (t = 2.08) as p < 0.1 only, though with 37 df it is just below 0.05.
# - The abstract and Discussion say parietal alpha power but not oscillations predicted BIS. In the
#   Results alpha EO is a significant predictor in both Pz models; only the oscillation model as a
#   whole misses significance.
# - The Results say all questionnaires correlate with alpha EO at Fz and Pz; Table 3 has TIPI at Pz
#   as p < 0.1 only.
# - J-FFFS against F8-F7 asymmetry is p = 0.01 in the text and 0.006 in Table 5. Table 5 writes the
#   pair as F7-F8; the text and Methods define it as F8 less F7.
# - The Discussion calls the asymmetry linked to J-FFFS "frontal midline"; the Results have it at the
#   lateral pair.
# - The Discussion states "significant differences" in power and oscillations between EO and EC, but
#   no such test or value is in the Results, so no claim is made of it.
schema_version: 2
paper: doi:10.1162/imag.a.44
claims:
- id: fz-osc-model
  statement: Theta and alpha oscillations (Pepisode) at Fz during eyes-open and eyes-closed rest
    together significantly predict BIS scores.
  source: Results, BIS and resting-state neural oscillation and power model at Fz, paragraph 1;
    Table 1; Figure 2B
  quote: The model with four predictors (Fz θ Eyes Open, θ Eyes Closed, α Eyes Open, α Eyes Closed)
    was significant
  statistics:
  - test: multiple regression, overall F test
    statistic: F(4,41) = 4.88, R2 = 0.32, adjusted R2 = 0.26
    p: 0.003
    n: 46 participants
  expected:
  - quantity: R2 of the Fz oscillation model
    value: 0.32
    tolerance: 0.032
  - quantity: adjusted R2 of the Fz oscillation model
    value: 0.26
    tolerance: 0.026
  criterion: >-
    The shared measures (Pepisode at Fz) and the shared regression with four predictors, theta EO,
    theta EC, alpha EO and alpha EC. Reproduced when the F test has p < 0.05 and R2 and adjusted R2
    are within tolerance; partially reproduced when p < 0.05 and either is outside. Open details
    A, B, E, F, G and H apply.
- id: fz-osc-theta-eo
  statement: Higher theta oscillations at Fz during eyes-open rest predict higher BIS scores.
  source: Results, BIS and resting-state neural oscillation and power model at Fz, paragraph 1;
    Table 1; Figure 2B
  quote: These findings suggest that higher mid-frontal theta oscillations and lower mid-frontal
    alpha oscillations recorded during eyes-open rest predict trait anxiety
  statistics:
  - test: multiple regression, coefficient t test
    statistic: unstandardised beta = 56.73, t(45) = 2.51, BF inclusion = 6.14
    p: 0.016
    n: 46 participants
  expected:
    quantity: standardised beta of theta EO in the Fz oscillation model
    value: 0.33
    tolerance: 0.033
  criterion: >-
    From the regression of fz-osc-model. Reproduced when the coefficient of theta EO is positive with
    p < 0.05 and its standardised beta is within tolerance; partially reproduced when it is positive
    with p < 0.05 and the beta is outside. The unstandardised coefficient is reported beside 56.73.
    Open details as for fz-osc-model.
  depends_on:
  - fz-osc-model
- id: fz-osc-alpha-eo
  statement: Lower alpha oscillations at Fz during eyes-open rest predict higher BIS scores.
  source: Results, BIS and resting-state neural oscillation and power model at Fz, paragraph 1;
    Table 1; Figure 2B
  quote: These findings suggest that higher mid-frontal theta oscillations and lower mid-frontal
    alpha oscillations recorded during eyes-open rest predict trait anxiety
  statistics:
  - test: multiple regression, coefficient t test
    statistic: unstandardised beta = -27.73, t(45) = -3.47, BF inclusion = 16.65
    p: 0.001
    n: 46 participants
  expected:
    quantity: standardised beta of alpha EO in the Fz oscillation model
    value: -0.46
    tolerance: 0.046
  criterion: >-
    From the regression of fz-osc-model. Reproduced when the coefficient of alpha EO is negative with
    p < 0.05 and its standardised beta is within tolerance; partially reproduced when it is negative
    with p < 0.05 and the beta is outside. The unstandardised coefficient is reported beside -27.73.
    Open details as for fz-osc-model.
  depends_on:
  - fz-osc-model
- id: fz-osc-eyes-open-not-closed
  statement: Oscillations at Fz during eyes-open rest predict BIS better than those during
    eyes-closed rest, which are not significant predictors.
  source: Discussion, Resting state eyes-open versus eyes-closed rest, paragraph 2; Table 1
  quote: The greater predictive power of eyes-open resting-state oscillations for anxiety is
    consistent with the idea that eyes-open rest may be a more arousing state for individuals with
    high trait anxiety
  criterion: >-
    The paper reports no direct test of EO against EC; the finding rests on which predictors of the
    Fz oscillation model are significant (Table 1, alpha 0.05; theta EC beta -0.05, t = -0.32; alpha
    EC beta 0.3, t = 1.82, marked p < 0.1). From the regression of fz-osc-model, reproduced when
    theta EO and alpha EO both have p < 0.05 and theta EC and alpha EC both have p of 0.05 or more;
    not reproduced otherwise. All four betas are reported. Open details as for fz-osc-model.
  depends_on:
  - fz-osc-model
- id: fz-power-model
  statement: Theta and alpha power at Fz during eyes-open and eyes-closed rest together significantly
    predict BIS scores.
  source: Results, BIS and resting-state neural oscillation and power model at Fz, paragraph 2;
    Table 1
  quote: Similar to the multiple regression with oscillation measures, the model with all four power
    predictors was also significant
  statistics:
  - test: multiple regression, overall F test
    statistic: F(4,41) = 3.96, R2 = 0.28, adjusted R2 = 0.21
    p: 0.008
    n: 46 participants
  expected:
  - quantity: R2 of the Fz power model
    value: 0.28
    tolerance: 0.028
  - quantity: adjusted R2 of the Fz power model
    value: 0.21
    tolerance: 0.021
  criterion: >-
    As fz-osc-model, with wavelet power at Fz in place of Pepisode. Reproduced when the F test has
    p < 0.05 and R2 and adjusted R2 are within tolerance; partially reproduced when p < 0.05 and
    either is outside. Open details A, B, C, D, F, G and H apply.
- id: fz-power-theta-eo
  statement: Higher theta power at Fz during eyes-open rest predicts higher BIS scores, as theta
    oscillations do.
  source: Results, BIS and resting-state neural oscillation and power model at Fz, paragraph 2;
    Table 1
  quote: The main predictors are the same in the power model as we found in the oscillation model
    ... recorded during eyes-open rest are reliably different from zero, also supported by Bayesian
    statistics
  statistics:
  - test: multiple regression, coefficient t test
    statistic: unstandardised beta = 17.26, t(45) = 2.45, BF inclusion = 3.6
    p: 0.02
    n: 46 participants
  expected:
    quantity: standardised beta of theta EO in the Fz power model
    value: 0.93
    tolerance: 0.093
  criterion: >-
    From the regression of fz-power-model. Reproduced when the coefficient of theta EO is positive
    with p < 0.05 and its standardised beta is within tolerance; partially reproduced when it is
    positive with p < 0.05 and the beta is outside. The unstandardised coefficient is reported beside
    17.26. Open details as for fz-power-model.
  depends_on:
  - fz-power-model
- id: fz-power-alpha-eo
  statement: Lower alpha power at Fz during eyes-open rest predicts higher BIS scores, as alpha
    oscillations do.
  source: Results, BIS and resting-state neural oscillation and power model at Fz, paragraph 2;
    Table 1
  quote: The main predictors are the same in the power model as we found in the oscillation model
    ... recorded during eyes-open rest are reliably different from zero, also supported by Bayesian
    statistics
  statistics:
  - test: multiple regression, coefficient t test
    statistic: unstandardised beta = -15.26, t(45) = -3.25, BF inclusion = 7.07
    p: 0.002
    n: 46 participants
  expected:
    quantity: standardised beta of alpha EO in the Fz power model
    value: -0.94
    tolerance: 0.094
  criterion: >-
    From the regression of fz-power-model. Reproduced when the coefficient of alpha EO is negative
    with p < 0.05 and its standardised beta is within tolerance; partially reproduced when it is
    negative with p < 0.05 and the beta is outside. The unstandardised coefficient is reported beside
    -15.26. Open details as for fz-power-model.
  depends_on:
  - fz-power-model
- id: pz-osc-model-not-significant
  statement: Theta and alpha oscillations at Pz during eyes-open and eyes-closed rest together fall
    just short of significantly predicting BIS scores.
  source: Results, BIS and resting-state neural oscillation and power models at Pz, paragraph 1;
    Table 1
  quote: The model with four oscillatory predictors (Pz θ Eyes Open, θ Eyes Closed, α Eyes Open, α
    Eyes Closed) fell just short of significance
  statistics:
  - test: multiple regression, overall F test
    statistic: F(4,41) = 2.53, R2 = 0.198, adjusted R2 = 0.12
    p: 0.055
    n: 46 participants
  criterion: >-
    A claim of absence, judged on the paper's test and threshold. As fz-osc-model, with Pepisode at
    Pz. Reproduced when the F test has p of 0.05 or more; not reproduced when p < 0.05. R2 and
    adjusted R2 are reported either way beside 0.198 and 0.12. Open details A, B, E, F, G and H
    apply.
- id: pz-osc-alpha-eo
  statement: In the Pz oscillation model, eyes-open alpha is the only significant predictor of BIS,
    with lower alpha going with higher scores.
  source: Results, BIS and resting-state neural oscillation and power models at Pz, paragraph 1;
    Table 1
  quote: The only significant predictor from the Pz oscillation model was alpha recorded during
    eyes-open rest
  statistics:
  - test: multiple regression, coefficient t test
    statistic: standardised beta = -0.4, t(45) = -2.23, BF inclusion = 2.44
    p: 0.032
    n: 46 participants
  expected:
    quantity: standardised beta of alpha EO in the Pz oscillation model
    value: -0.4
    tolerance: 0.04
  criterion: >-
    From the regression of pz-osc-model-not-significant. Reproduced when alpha EO is negative with
    p < 0.05, the other three predictors have p of 0.05 or more, and the beta of alpha EO is within
    tolerance; partially reproduced when the first condition holds and either of the others fails.
    Open details as for that model.
  depends_on:
  - pz-osc-model-not-significant
- id: pz-power-model
  statement: Theta and alpha power at Pz during eyes-open and eyes-closed rest together significantly
    predict BIS scores, unlike the oscillations there.
  source: Results, BIS and resting-state neural oscillation and power models at Pz, paragraph 1;
    Table 1
  quote: Contrary to the Pz oscillation model, the similar model with all four power predictors was
    significant
  statistics:
  - test: multiple regression, overall F test
    statistic: F(4,41) = 2.82, R2 = 0.22, adjusted R2 = 0.14
    p: 0.037
    n: 46 participants
  expected:
  - quantity: R2 of the Pz power model
    value: 0.22
    tolerance: 0.022
  - quantity: adjusted R2 of the Pz power model
    value: 0.14
    tolerance: 0.014
  criterion: >-
    As fz-power-model, with power at Pz. Reproduced when the F test has p < 0.05 and R2 and adjusted
    R2 are within tolerance; partially reproduced when p < 0.05 and either is outside. The contrast
    with the oscillation model is judged in pz-osc-model-not-significant. The notes of Tables 1 and 2
    print p = 0.013 for this model; the text's 0.037 is the value that suits its F. Open details
    A, B, C, D, F, G and H apply.
- id: pz-power-alpha-eo
  statement: In the Pz power model, eyes-open alpha is the only significant predictor of BIS, with
    lower alpha going with higher scores.
  source: Results, BIS and resting-state neural oscillation and power models at Pz, paragraph 1;
    Table 1
  quote: As in the oscillation model, the only significant predictor in the power model was alpha
    recorded during eyes-open rest
  statistics:
  - test: multiple regression, coefficient t test
    statistic: standardised beta = -1.04, t(45) = -2.59, BF inclusion = 2.75
    p: 0.013
    n: 46 participants
  expected:
    quantity: standardised beta of alpha EO in the Pz power model
    value: -1.04
    tolerance: 0.104
  criterion: >-
    From the regression of pz-power-model. Reproduced when alpha EO is negative with p < 0.05, the
    other three predictors have p of 0.05 or more, and the beta of alpha EO is within tolerance;
    partially reproduced when the first condition holds and either of the others fails. Open details
    as for that model.
  depends_on:
  - pz-power-model
- id: pz-alpha-eo-bayes-inconclusive
  statement: Bayes factors do not give enough evidence to include eyes-open alpha at Pz, as
    oscillations or as power, in the models of BIS.
  source: Results, BIS and resting-state neural oscillation and power models at Pz, paragraph 1;
    Table 1
  quote: the Bayes Factors suggest there is not quite enough evidence for eyes-open alpha oscillation
    ... or power ... recorded at the Pz electrode to be included in the model
  expected:
  - quantity: inclusion Bayes factor of alpha EO, Pz oscillation model
    value: 2.44
    tolerance: 0.244
  - quantity: inclusion Bayes factor of alpha EO, Pz power model
    value: 2.75
    tolerance: 0.275
  criterion: >-
    Bayesian linear regression of BIS on the four predictors of each Pz model, with the inclusion
    Bayes factor of alpha EO (Methods, Statistical analysis, which name JASP and take a factor above
    3 as support and below 1/3 as support for the null). Reproduced when both factors lie between 1/3
    and 3 and within tolerance; partially reproduced when both lie between 1/3 and 3 and either is
    outside tolerance. Open, as the paper names no prior, model prior or JASP version. The readings
    are JASP's default coefficient prior (JZS, r scale 0.354), with inclusion over all models, and
    (a) a beta binomial (1,1) model prior or (b) a uniform one, both offered by JASP. Open details
    A to H also apply.
- id: pz-less-variance-than-fz
  statement: Models with activity at Pz explain less of the variance in BIS than models with activity
    at Fz.
  source: Discussion, paragraph 1; note of Table 1
  quote: resting-state parietal midline alpha power, but not oscillations, explained less variance in
    BIS scores (with inconclusive Bayes factors) than the frontal midline theta and alpha power and
    oscillations
  criterion: >-
    The variance explained is the adjusted R2 of the four-predictor models, as in the note of Table 1
    (Fz oscillations 26%, Fz power 21%, Pz oscillations 12%, Pz power 14%). The paper reports no test
    of the difference. Reproduced when both Pz models have a lower adjusted R2 than both Fz models;
    partially reproduced when Pz is lower than Fz within one measure (oscillations or power) but not
    in every pair. Values come from the four models named in depends_on, with their open details.
  depends_on:
  - fz-osc-model
  - fz-power-model
  - pz-osc-model-not-significant
  - pz-power-model
- id: combined-osc-model
  statement: Theta and alpha oscillations at Fz and Pz entered together, eight predictors,
    significantly predict BIS scores.
  source: Results, BIS and resting-state neural oscillation and power models at Fz and Pz combined,
    paragraph 1; Table 2
  quote: we ran a post hoc, combined regression with all eight predictors ... The model was
    significant
  statistics:
  - test: multiple regression, overall F test
    statistic: F(8,37) = 2.698, R2 = 0.37, adjusted R2 = 0.23
    p: 0.019
    n: 46 participants
  expected:
  - quantity: R2 of the combined oscillation model
    value: 0.37
    tolerance: 0.037
  - quantity: adjusted R2 of the combined oscillation model
    value: 0.23
    tolerance: 0.023
  criterion: >-
    The shared measures (Pepisode) and the shared regression with eight predictors, theta EO, theta
    EC, alpha EO and alpha EC at Fz and at Pz. Reproduced when the F test has p < 0.05 and R2 and
    adjusted R2 are within tolerance; partially reproduced when p < 0.05 and either is outside. Open
    details A, B, E, F, G and H apply.
- id: combined-osc-theta-fz-only
  statement: In the combined oscillation model, eyes-open theta at Fz is the only significant
    predictor of BIS, with a positive coefficient.
  source: Results, BIS and resting-state neural oscillation and power models at Fz and Pz combined,
    paragraph 1; Table 2
  quote: Interestingly, the only significant predictor in this combined analysis proved to be theta
    oscillations recorded at Fz electrode during eyes-open rest
  statistics:
  - test: multiple regression, coefficient t test
    statistic: standardised beta = 0.39, t(45) = 2.53, BF inclusion = 3.26
    p: 0.016
    n: 46 participants
  expected:
    quantity: standardised beta of Fz theta EO in the combined oscillation model
    value: 0.39
    tolerance: 0.039
  criterion: >-
    From the regression of combined-osc-model. Reproduced when Fz theta EO is positive with p < 0.05,
    the other seven predictors have p of 0.05 or more, and its beta is within tolerance; partially
    reproduced when the first condition holds and either of the others fails. Open details as for that
    model.
  depends_on:
  - combined-osc-model
- id: combined-theta-fz-bayes
  statement: Of the eight predictors in the combined models, frontal midline theta oscillations during
    eyes-open rest are the only one well supported by Bayes factors.
  source: Discussion, Frontal midline alpha and anxiety, paragraph 3; Table 2
  quote: Bayesian analysis further confirmed that frontal midline theta oscillations were the only
    well-supported predictor
  expected:
    quantity: inclusion Bayes factor of Fz theta EO, combined oscillation model
    value: 3.26
    tolerance: 0.326
  criterion: >-
    Inclusion Bayes factors of a Bayesian linear regression with the eight predictors, for
    oscillations and for power, with 3 as the paper's threshold for support (Methods, Statistical
    analysis). Reproduced when Fz theta EO oscillations have a factor above 3 and within tolerance
    and no other predictor in either combined model exceeds 3; partially reproduced when it is the
    only one above 3 but outside tolerance. The priors are open, with the readings given in
    pz-alpha-eo-bayes-inconclusive. Open details A to H also apply.
- id: combined-power-model
  statement: Theta and alpha power at Fz and Pz entered together, eight predictors, significantly
    predict BIS scores.
  source: Results, BIS and resting-state neural oscillation and power models at Fz and Pz combined,
    paragraph 2; Table 2
  quote: For power, similarly, the combined Fz and Pz regression model with eight predictors was
    significant
  statistics:
  - test: multiple regression, overall F test
    statistic: F(8,37) = 2.86, R2 = 0.38, adjusted R2 = 0.248
    p: 0.014
    n: 46 participants
  expected:
  - quantity: R2 of the combined power model
    value: 0.38
    tolerance: 0.038
  - quantity: adjusted R2 of the combined power model
    value: 0.248
    tolerance: 0.0248
  criterion: >-
    As combined-osc-model, with wavelet power. Reproduced when the F test has p < 0.05 and R2 and
    adjusted R2 are within tolerance; partially reproduced when p < 0.05 and either is outside. Open
    details A, B, C, D, F, G and H apply.
- id: combined-power-theta-fz
  statement: In the combined power model the significant predictors of BIS are theta power at Fz
    during eyes-open rest (positive) and during eyes-closed rest (negative).
  source: Results, BIS and resting-state neural oscillation and power models at Fz and Pz combined,
    paragraph 2; Table 2
  quote: in the combined power model, the prediction was driven by two significant predictors ...
    which are theta oscillations recorded at Fz during eyes-open rest ... and during eyes-closed rest
  statistics:
  - about: Fz theta EO power
    test: multiple regression, coefficient t test
    statistic: standardised beta = 1.07, t(45) = 2.27, BF inclusion = 2.43
    p: 0.03
    n: 46 participants
  - about: Fz theta EC power
    test: multiple regression, coefficient t test
    statistic: standardised beta = -1.41, t(45) = -2.36, BF inclusion = 1.86
    p: 0.02
    n: 46 participants
  expected:
  - quantity: standardised beta of Fz theta EO in the combined power model
    value: 1.07
    tolerance: 0.107
  - quantity: standardised beta of Fz theta EC in the combined power model
    value: -1.41
    tolerance: 0.141
  criterion: >-
    From the regression of combined-power-model; the sentence says "theta oscillations" but describes
    the power model. Reproduced when Fz theta EO is positive and Fz theta EC negative, both with
    p < 0.05 and both betas within tolerance; partially reproduced when both signs and p-values hold
    and a beta is outside, or when only one of the two predictors has its sign with p < 0.05. Whether
    any other predictor is significant is reported but does not decide, because the paper's own Pz
    theta EC (t = 2.08, 37 residual df) is just below 0.05 while Table 2 marks it as p < 0.1. Open
    details as for combined-power-model.
  depends_on:
  - combined-power-model
- id: combined-pz-alpha-drops-out
  statement: Parietal alpha power, which predicts BIS on its own, is no longer a significant predictor
    when the frontal measures are in the model.
  source: Results, BIS and resting-state neural oscillation and power models at Fz and Pz combined,
    paragraph 3; Table 2
  quote: although parietal alpha power predicted BIS scores in isolation, it did not remain
    significant when frontal measures were included
  criterion: >-
    A claim of absence, judged on the coefficient t test of Pz alpha EO at alpha 0.05 in the
    regression of combined-power-model (Table 2, beta -0.57, t = -0.8). Reproduced when its p is 0.05
    or more; not reproduced when p < 0.05. The beta is reported either way, as is Pz alpha EC (beta
    -0.33, t = -0.54). "In isolation" is the Pz power model, judged in pz-power-alpha-eo; if alpha EO
    is not significant there, that is stated with the outcome. Open details as for
    combined-power-model.
  depends_on:
  - combined-power-model
  - pz-power-alpha-eo
- id: fig3-reliability-plateau
  statement: When the regressions are repeated on 10% to 100% of the recording, the average betas level
    off, and 30% to 50% of the data already gives stable predictions of BIS.
  source: Results, Reliability analysis, paragraph 2; Figure 3
  quote: the average beta values plateaued as the percentage of data increased. The results indicate
    that using between 30% and 50% of the total EEG recording duration provides reliable and stable
    predictions of trait anxiety
  criterion: >-
    For each percentage of the recording from 10 to 100, 100 bootstrapped linear regressions of BIS on
    the predictors of the Fz and Pz models, for oscillations and for power, with the mean standardised
    beta and its 95% interval (Results, Reliability analysis; Figure 3 legend, which gives a total of
    48 s for oscillations and 60 s for power). Steps of 10% are a standard choice. The paper gives no
    measure of the plateau, so these are readings built from what Figure 3 plots; a predictor has
    levelled off when (a) its mean beta at every percentage from the start point up lies inside the
    95% interval at 100%, or (b) its mean beta at 100% lies inside the 95% interval at every
    percentage from the start point up. The start point is 50% ("beyond this range") or 30%, the two
    ends the sentence gives. Judged on theta EO and alpha EO at Fz, oscillations, the predictors the
    paper relies on; the others are reported. Reproduced when both have levelled off; partially
    reproduced when one has. How a segment is drawn is open. The readings are (i) segments of data
    sampled with replacement from each participant's phases, or (ii) one contiguous segment at a
    random place, and in either case participants (iii) kept fixed or (iv) resampled too. Under (ii)
    with (iii) the interval at 100% has no width, so only (b) can be used. Whether intervals are
    percentiles of the 100 betas or of their mean is open as well; percentiles of the betas is the
    first reading. Open details A to H also apply.
- id: fig4a-alpha-eo-fz-correlations
  statement: Eyes-open alpha oscillations at Fz correlate negatively with BIS, STAI trait and TIPI
    neuroticism scores.
  source: Results, Correlations between eyes-open resting-state oscillations and anxiety
    questionnaires, paragraph 1; Table 3; Figure 4A
  quote: the negative correlations of all questionnaire scores with eyes-open resting states, both for
    frontal (Fz) ( Fig. 4A ) and parietal (Pz) electrodes, are significant in the α range
  statistics:
  - about: BIS
    test: Pearson correlation
    statistic: r = -0.37, df 45 as printed
    p: 0.05
    p_relation: "<"
    n: 46 participants
  - about: STAI trait
    test: Pearson correlation
    statistic: r = -0.31, df 50 as printed
    p: 0.05
    p_relation: "<"
    n: 51 participants
  - about: TIPI neuroticism
    test: Pearson correlation
    statistic: r = -0.36, df 50 as printed
    p: 0.05
    p_relation: "<"
    n: 51 participants
  expected:
  - quantity: r of alpha EO oscillations at Fz with BIS
    value: -0.37
    tolerance: 0.037
  - quantity: r of alpha EO oscillations at Fz with STAI trait
    value: -0.31
    tolerance: 0.031
  - quantity: r of alpha EO oscillations at Fz with TIPI neuroticism
    value: -0.36
    tolerance: 0.036
  criterion: >-
    The shared measures (Pepisode, alpha EO, Fz) and two-sided Pearson correlations, uncorrected
    (Methods, Statistical analysis; Table 3). Reproduced when all three are negative with p < 0.05 and
    within tolerance; partially reproduced when at least one is negative with p < 0.05 and the rest
    fall short of that or of tolerance. Open details A, B, E, F, G and H apply.
- id: table3-alpha-eo-pz-correlations
  statement: Eyes-open alpha oscillations at Pz correlate negatively with BIS and STAI trait scores;
    the correlation with TIPI neuroticism is also negative, but Table 3 marks it only as p < 0.1.
  source: Results, Correlations between eyes-open resting-state oscillations and anxiety
    questionnaires, paragraph 1; Table 3
  quote: the negative correlations of all questionnaire scores with eyes-open resting states, both for
    frontal (Fz) ( Fig. 4A ) and parietal (Pz) electrodes, are significant in the α range
  statistics:
  - about: BIS
    test: Pearson correlation
    statistic: r = -0.34, df 45 as printed
    p: 0.05
    p_relation: "<"
    n: 46 participants
  - about: STAI trait
    test: Pearson correlation
    statistic: r = -0.28, df 50 as printed
    p: 0.05
    p_relation: "<"
    n: 51 participants
  - about: TIPI neuroticism
    test: Pearson correlation
    statistic: r = -0.25, df 50 as printed
    p: 0.1
    p_relation: "<"
    n: 51 participants
  expected:
  - quantity: r of alpha EO oscillations at Pz with BIS
    value: -0.34
    tolerance: 0.034
  - quantity: r of alpha EO oscillations at Pz with STAI trait
    value: -0.28
    tolerance: 0.028
  - quantity: r of alpha EO oscillations at Pz with TIPI neuroticism
    value: -0.25
    tolerance: 0.025
  criterion: >-
    As fig4a-alpha-eo-fz-correlations, at Pz. The sentence says all three are significant and Table 3
    does not mark TIPI so; the table is followed. Reproduced when BIS and STAI are negative with
    p < 0.05, TIPI is negative, and all three are within tolerance; partially reproduced when BIS or
    STAI is negative with p < 0.05 and the rest does not hold. Open details as for that claim.
- id: fig4b-theta-not-correlated
  statement: Theta oscillations do not correlate significantly with any of the anxiety questionnaires;
    the nearest is a marginal positive correlation of eyes-open theta at Fz with BIS.
  source: Results, Correlations between eyes-open resting-state oscillations and anxiety
    questionnaires, paragraph 1; Table 3; Figure 4B
  quote: θ oscillations are not correlated with anxiety questionnaires; only a marginal but
    non-significant correlation is found between frontal midline θ recorded during eyes-open rest and
    BIS scores
  statistics:
  - about: theta EO at Fz with BIS
    test: Pearson correlation
    statistic: r = 0.25, df 45 as printed
    p: 0.091
    n: 46 participants
  criterion: >-
    A claim of absence, judged on the paper's test and threshold. The shared measures (Pepisode,
    theta) and two-sided Pearson correlations at alpha 0.05, uncorrected, for theta EO and EC at Fz
    and Pz with BIS, STAI trait and TIPI neuroticism, the twelve of Table 3. Reproduced when none has
    p < 0.05; not reproduced when any does. All twelve r values are reported beside Table 3, with that
    of theta EO at Fz with BIS (0.25) named. Open details A, B, E, F, G and H apply.
- id: fig5-sign-by-frequency
  statement: Across single frequencies, oscillations from 1 to 8 Hz are positively associated with BIS
    and those from 8 to 32 Hz more negatively, so the effects are not limited to theta and alpha.
  source: Results, Correlations between eyes-open resting-state oscillations and anxiety
    questionnaires, paragraph 2; Figure 5
  quote: Frequencies in the range of 1–8 Hz (which includes theta band) are positively associated with
    BIS, whereas frequencies in the range of 8–32 Hz (which includes alpha band) are more negatively
    associated with the BIS scores
  criterion: >-
    Pearson correlation of BIS with Pepisode at each sampled frequency (Methods, Statistical analysis;
    Figure 5). The sentence names no electrode or condition. It is judged on Fz during eyes-open rest,
    because the paragraph goes on to discuss Figure 5A (eyes open) and Table 3's band averages have
    the opposite signs for theta EO at Pz (-0.17) and for alpha EC at both electrodes; Pz and eyes
    closed are shown as variants. 8 Hz itself is judged in fig5a-8hz-follows-alpha and left out here.
    The paper states no summary, and the readings are (a) every frequency below 8 Hz has r above 0
    and every one above 8 Hz has r below 0, or (b) the mean r is above 0 below 8 Hz and below 0 above
    8 Hz. Reproduced when either holds; partially reproduced when the mean r is lower above 8 Hz than
    below it but one of the two signs is wrong. The frequencies past the p < 0.05 lines are reported.
    A frequency at which no participant has any Pepisode has no correlation and is left out, and
    said to be. Open details A, B, E, F, G and H apply.
- id: fig5a-8hz-follows-alpha
  statement: The correlation of BIS with eyes-open oscillations at 8 Hz follows the negative trend of
    alpha and not the positive one of theta, although 8 Hz is counted as theta.
  source: Results, Correlations between eyes-open resting-state oscillations and anxiety
    questionnaires, paragraph 2; Figure 5A
  quote: the correlation at all sampled frequencies demonstrated in Figure 5A reveals that the 8 Hz
    frequency aligns more closely with the negative correlation trend of the “alpha peak”
  criterion: >-
    From the correlations of fig5-sign-by-frequency at Fz, eyes open. The paper gives no measure of
    alignment, so the readings are (a) r at 8 Hz is below 0, or (b) r at 8 Hz is nearer to the mean r
    of the alpha frequencies (9 to 14 Hz) than to that of the other theta frequencies (4 Hz to below
    8 Hz). Reproduced when either holds. 8 Hz is a sampled frequency under reading A1; under A2 the
    nearest one, 7.4 Hz, is used and said to be. Open details A, B, E, F, G and H apply.
  depends_on:
  - fig5-sign-by-frequency
- id: asymmetry-osc-model-not-significant
  statement: Frontal alpha asymmetry in oscillations, at the mid-frontal and lateral-frontal pairs with
    eyes open and closed, does not predict BIS scores, as a model or by any single predictor.
  source: Results, Alpha asymmetry and anxiety, paragraph 1; Table 4; Figure 6
  quote: The model with all four predictors (F4–F3 α asymmetry EO, F4–F3 α asymmetry EC, F8–F7 α
    asymmetry EO, and F8–F7 α asymmetry EC) was not significant ( p = 0.107 ), nor were any of the
    individual predictors
  statistics:
  - test: multiple regression, overall F test
    p: 0.107
    n: 46 participants
  criterion: >-
    A claim of absence, judged on the paper's test and threshold. The shared regression with four
    predictors, the laterality quotient of alpha Pepisode for F4-F3 and F8-F7, EO and EC. The
    quotient is ln(right) minus ln(left) of the band average (Methods, Oscillation analysis).
    Reproduced when the F test and all four coefficient t tests have p of 0.05 or more; not reproduced
    when any has p < 0.05. R2 and the betas are reported beside Table 4 (-0.2, 0.18, -0.3, 0.06).
    Open detail I. The quotient has no value when a participant has no alpha episodes at an
    electrode, and the note of Table 4 speaks of the left electrode "subtracted from" the right. The
    readings are (I1) the difference of logarithms, with the number of undefined values reported, and
    (I2) the plain difference, right minus left. I1 is the Methods' formula and comes first. Open
    details A, B, E, F, G and H also apply.
- id: asymmetry-power-model-not-significant
  statement: Frontal alpha asymmetry in power does not predict BIS scores, as a model or by any single
    predictor.
  source: Results, Alpha asymmetry and anxiety, paragraph 1; Table 4
  quote: The same analysis on power instead of P e p i s o d e ( Table 4 ) was also not significant (
    p = 0.565 ), nor were any of the particular predictors
  statistics:
  - test: multiple regression, overall F test
    p: 0.565
    n: 46 participants
  criterion: >-
    A claim of absence, judged as asymmetry-osc-model-not-significant, with the laterality quotient of
    alpha power, ln(right) minus ln(left). Reproduced when the F test and all four coefficient t tests
    have p of 0.05 or more; not reproduced when any has p < 0.05. R2 and the betas are reported beside
    Table 4 (-0.61, 0.56, -0.02, 0.08). Here D concerns only whether the band average is taken before
    the logarithm, as the Methods describe and which comes first, or after it. Open details I2, A, B,
    C, F, G and H also apply.
- id: table5-lateral-asymmetry-bis
  statement: Greater rightward lateral-frontal (F8-F7) alpha oscillation asymmetry during eyes-open
    rest goes with lower overall BIS scores.
  source: Results, Alpha asymmetry and anxiety, paragraph 3; Table 5
  quote: We found greater lateral-frontal (F8–F7) oscillatory α asymmetry during eyes-open rest to be
    negatively correlated with overall BIS scores
  statistics:
  - test: Pearson correlation
    statistic: R = -0.352
    p: 0.016
    n: 46 participants
  expected:
    quantity: r of F8-F7 alpha oscillation asymmetry, eyes open, with BIS
    value: -0.352
    tolerance: 0.0352
  criterion: >-
    Two-sided Pearson correlation, uncorrected, of BIS with the F8-F7 laterality quotient of alpha
    Pepisode, eyes open, computed as in asymmetry-osc-model-not-significant. Reproduced when r is
    negative with p < 0.05 and within tolerance; partially reproduced when it is negative with
    p < 0.05 and outside. Open details as for that claim, I included.
- id: table5-lateral-asymmetry-fffs-only
  statement: Split by subscale, the correlation with eyes-open lateral-frontal alpha oscillation
    asymmetry is significant for the fear-related J-FFFS items but not for the anxiety-related J-BIS
    items.
  source: Results, Alpha asymmetry and anxiety, paragraph 3; Table 5
  quote: after splitting the BIS scale, this correlation only stayed significant for the J-FFFS BIS
    subscales ... but not for the J-BIS one
  statistics:
  - about: J-FFFS, as in Table 5 (the text prints R = -0.4, p = 0.01)
    test: Pearson correlation
    statistic: R = -0.396
    p: 0.006
    n: 46 participants
  - about: J-BIS, as in Table 5 (the text prints R = -0.24, p = 0.11)
    test: Pearson correlation
    statistic: R = -0.238
    p: 0.111
    n: 46 participants
  expected:
  - quantity: r of F8-F7 alpha oscillation asymmetry, eyes open, with J-FFFS
    value: -0.396
    tolerance: 0.0396
  - quantity: r of F8-F7 alpha oscillation asymmetry, eyes open, with J-BIS
    value: -0.238
    tolerance: 0.0238
  criterion: >-
    As table5-lateral-asymmetry-bis, with the J-FFFS score (items 12 and 18, reverse scored) and the
    J-BIS score (items 2, 3, 6, 9 and 15) (Methods, Behavioral protocol). Reproduced when J-FFFS is
    negative with p < 0.05, J-BIS has p of 0.05 or more, and both r values are within tolerance;
    partially reproduced when both significance results hold and an r is outside; not reproduced
    otherwise. The paper does not test the two correlations against each other. The score needs the
    single items or the subscale scores. Open details as for that claim.
- id: asymmetry-power-no-correlation
  statement: Alpha asymmetry in power does not correlate with the BIS scale or its subscales.
  source: Results, Alpha asymmetry and anxiety, paragraph 3
  quote: The relationship was not found between power asymmetry measures and BIS scales
  criterion: >-
    A claim of absence; the paper prints no values for it. Two-sided Pearson correlations at alpha
    0.05, uncorrected, as in Table 5, with the laterality quotient of alpha power computed as in
    asymmetry-power-model-not-significant. "The relationship" is that of the sentences before it, F8-F7
    with eyes open, against BIS, J-BIS and J-FFFS; "power asymmetry measures" in the plural can also
    mean all twelve pairs of Table 5's layout. It is judged on all twelve, as the sentence is
    written, with the three F8-F7 eyes-open ones shown as a variant. Reproduced when none has
    p < 0.05; not reproduced when any does. All r values are reported. Open details as for that
    claim.
E
python tools/claims_check.py claims/shalamberidze-2025.yaml paper/10.1162-imag.a.44.txt
grep -n "—\|–" claims/shalamberidze-2025.yaml | head; grep -nwi "rather" claims/shalamberidze-2025.yaml
python - <<'E'
import yaml
c=yaml.safe_load(open('claims/shalamberidze-2025.yaml'))['claims']
print(len(c),*[sum(k in x for x in c) for k in('quote','statistics','expected','criterion')])
E
git status --short; head -c 300 docs/protocol.md | grep Version
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/shalamberidze-2025.yaml` with 30 claims. The checker found all 30 quotes and all 27 p-values, with 0 problems.

**Text read**
- I read the full text as served by PubMed Central (PMC12319729), including the Methods, legends, Tables 1 to 5 and footnotes.
- The text cites no supplement. No PDF was supplied, so I did not see the figures.
- The paper links no code; it is available on request only. I did not open the dataset's files, only the archive description quoted in the repository's paper-match record.

**Counts**

| Claims | Quotes | With statistics | With expected values | With criteria |
|---|---|---|---|---|
| 30 | 30 | 21 | 19 | 30 |

**Open details shared by most claims, with the readings named** (best supported first)
- **A. Frequencies:** 20 steps, so 21 frequencies including 8 Hz; or 20 frequencies without 8 Hz.
- **B. The 12 s of shoulders:** 6 s at each end; or all at the start.
- **C. Power window:** 48 s; or 60 s.
- **D. Power scale:** log; or raw. The paper names no transform. I put log first by inference from the printed coefficients.
- **E. BOSC background fit:** one per recording; or one per condition or phase.
- **F. Reference:** common average; or Cz.
- **G. ICA removal, which was done by eye:** the authors' cleaned data if deposited; or ICLabel above 80%.
- **H. No reading in the paper:** filters, bad-electrode handling and the sensors standing for Fz, Pz and the others. For the sensors, the net maker's 10-20 equivalents are the standard choice.

**Open details in single claims**
- **Asymmetry:** log difference; or plain difference. The log is undefined when a participant has no alpha episodes.
- **Bayes factors:** the priors are not given. The readings are the JASP default with a beta binomial or a uniform model prior.
- **Figure 3 plateau:** the paper gives no measure of "plateaued" and does not say how segments were drawn. I named two measures, two start points and the sampling schemes.
- **Figure 5:** the electrode, condition and summary are not stated. It is judged on Fz with eyes open.
- **Power asymmetry correlations:** judged on all twelve pairs, with the three lateral eyes-open ones as a variant.

**Missing from the paper**
- It reports no values for the power asymmetry correlations and no direct test of eyes open against eyes closed as predictors.
- The Discussion says power and oscillations differ between eyes open and eyes closed, but the Results give no test or value. I made no claim of it.

**Inconsistencies, listed in the file's opening comment**
- **Pz power model:** p is 0.037 in the text and 0.013 in the table notes. I used 0.037, which suits the printed F.
- **Pz alpha oscillations:** the abstract says they did not predict BIS, but the Results give p = 0.032 for that predictor.
- **TIPI at Pz:** the text calls the correlation significant, but Table 3 marks it only as p < 0.1. I followed the table.
- **Participants:** 69 less 17 is 52, not 51.
- **BIS questionnaire:** the archive description names the RST-PQ, where the paper cites the BIS/BAS scale. The author should check the BIS items before scoring.

## End of run

11 turns, 4 minutes, $1.33 at API prices, result: success.
