# berg-2018 · claims · run 51807973306

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -80; wc paper/*.txt; cat tools/claims_check.py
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

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md; ls -laR paper | head -30; ls claims | head -100; wc paper/*.txt; cat tools/claims_check.py | head -150; awk '/^## Reader/{f=1;print;next} /^## /{f=0} f' docs/protocol.md
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 1,260p paper/10.7554-elife.34963.txt | cut -c1-20000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; cat papers/datasets/berg-2018.yaml; ls papers | head; grep -rl "nf5dr6c" --include=* . 2>/dev/null | head; cat claims/berg-2020.yaml | head -60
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
[... 416 more lines not kept]
```

**Agent calls Bash**

```bash
cut -c1-28000 paper/10.7554-elife.34963.txt | head -c 28000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 54000 paper/10.7554-elife.34963.txt | tail -c 26000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 80000 paper/10.7554-elife.34963.txt | tail -c 26000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +80000 paper/10.7554-elife.34963.txt; cat papers/match/dryad-nf5dr6c.yaml; grep -n -A12 "nf5dr6c" targets/dryad.json | cut -c1-3000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n -i -A14 "id: .*\(simul\|model\)" claims/*.yaml | grep -i "data:\|no recorded\|no data\|simulat" | head -30; grep -n -i "simulat\|theor" docs/protocol.md | head; grep -n "Bayes factor\|BF" claims/*.yaml | head -12; grep -n -A12 "where:" claims/*.yaml | grep where: | head -12; sed -n 2916,2960p targets/dryad.json | cut -c1-1500
```

```
claims/alonso-2020.yaml-59-    names the Methods give, and simulating them at 10 degrees C gives the control rhythm the
claims/alonso-2020.yaml-197-    supplement 2, 10 to 25 degrees C over 60 min, is the reading taken; simulations at the 16
claims/andrews-2024.yaml:166:- id: simulation-dampening
claims/andrews-2024.yaml-171-    3; Methods, Simulation Prototype
claims/andrews-2024.yaml-174-  data: elsewhere
claims/andrews-2024.yaml-176-    Simulation directory (model code, rerun)
claims/andrews-2024.yaml-177-  criterion: Run Simulation/simulation.py as published (NEST 3.4, NESTML, 1000 granule and 12
claims/andrews-2024.yaml-179-    Simulation Prototype) with the opsin fraction 0, 0.10, 0.25 and 0.50. The measure of
claims/atanas-2023.yaml:1124:- id: figs6a-simulated-control
claims/atanas-2023.yaml-1125-  statement: Neurons simulated without any change of encoding are almost never detected as changing,
claims/atanas-2023.yaml-1128-  quote: Simulated datasets are labeled ‘SBC’ for simulation-based calibrations. These are neurons
claims/atanas-2023.yaml-1129-    simulated from the CePNEM model, where ground-truth parameters were set to not have any encoding
claims/atanas-2023.yaml-1131-  criterion: The change test on simulated neurons (figs2a-calibration) with the same parameters in
claims/atanas-2023.yaml-1132-    both halves. The text gives no numbers. Reproduced when every simulated set has a lower fraction
claims/atanas-2023.yaml-1134-    recorded animals, and the simulated fraction is below the test's level of 5%.
claims/azimi-2020.yaml:982:- id: fig9s2-equal-spontaneous-simulation
claims/balakrishnan-2025.yaml:1492:- id: figs6a-d-simulated-kinematics
claims/balakrishnan-2025.yaml-1493-  statement: 'In simulations over 18 to 32 C, swim kinematics depend on temperature and direction as in
claims/balakrishnan-2025.yaml-1497-  quote: the modulation of swim kinematics by gradient position and movement direction in the simulations
claims/balakrishnan-2025.yaml-1505-  
[... 79 more lines not kept]
```

**Agent calls Bash**

```bash
cat > claims/berg-2018.yaml <<'EOF'
# Claims for van den Berg & Ma (2018), "A resource-rational theory of set size effects in human
# visual working memory", eLife 7:e34963, doi:10.7554/eLife.34963, on DRYAD:nf5dr6c.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
# protocol as stated in docs/protocol.md.
#
# Text read: the full text as served by Europe PMC (PMC6110611, open access JATS flattened to text,
# paper/10.7554-elife.34963.txt), with main text, figure legends, Tables 1 to 4, Materials and
# methods, Appendix 1 and the legend of Figure 2-figure supplement 1. No PDF was supplied, so the
# figures themselves were not seen, and any number printed only inside a figure is not used.
#
# Code: NOT read. The paper links one source, "Matlab code for model fitting and simulations", in
# the same Dryad deposit as the data (one zip file). Opening it would have shown the reader the
# dataset's files, so it was left closed. The details marked OPEN below are open in the text; where
# the deposited code settles one, the author follows the code and cites it (protocol, Reader, step 2).
#
# The data the paper used (Table 1). Nine published delayed-estimation experiments. A subject sees
# N items, and after a delay reports the feature of one probed item; the measured variable is the
# estimation error on each trial, with the set size N and the probing probability p_i of the probed
# item.
#   E1 Wilken & Ma 2004, color, N 1, 2, 4, 8, equal probing, 15 subjects
#   E2 Zhang & Luck 2008, color, N 1, 2, 3, 6, equal, 8 subjects
#   E3 Bays et al. 2009, color, N 1, 2, 4, 6, equal, 12 subjects
#   E4 van den Berg et al. 2012, orientation, N 1 to 8, equal, 6 subjects
#   E5 van den Berg et al. 2012, color (color wheel response), N 1 to 8, equal, 13 subjects
#   E6 van den Berg et al. 2012, color (scroll response), N 1 to 8, equal, 13 subjects
#   E7 Bays et al. 2009 in Table 1 (the text discusses it with Bays 2014), orientation, N 2, 4, 8,
#      one cued item three times as likely to be probed as any other, 7 subjects
#   E8 Emrich et al. 2017, color, N 4, unequal, 20 subjects
#   E9 Emrich et al. 2017, color, N 6, unequal, 20 subjects
# That is 67 subjects in E1-E6 and 47 in E7-E9. The paper says its deposit holds the data of E1-E7
# only. E8 and E9 come from Emrich et al. (2017), and the paper names no archive for them. Claims
# that pool E7 with E8 and E9 are marked `with_inputs`; claims on E8 or E9 alone are `elsewhere`.
# Four more data sets of the benchmark set (van den Berg et al. 2014) appear only in Figure
# 2-figure supplement 1.
#
# Methods shared by the criteria, cited there by letter.
#
# [M] The resource-rational model (Equations 10 to 13; Appendix 1). An error follows a Von Mises
#   distribution with mean 0 and concentration kappa, where J = kappa*I1(kappa)/I0(kappa) is the
#   resource (Fisher information), inverted numerically. J varies over trials with a gamma
#   distribution of mean Jbar and variability tau. The behavioral cost is |error|^beta. For each
#   item, Jbar_optimal minimizes p_i * (expected behavioral cost at Jbar, tau) + lambda * Jbar, with
#   alpha fixed at 1. Free parameters are beta, lambda, tau. In E1-E6 p_i = 1/N.
#   Gamma parameter: the text calls tau a "shape parameter" but adds that larger tau means more
#   variability, and that tau near 0 gives a model of fixed precision. With the mean fixed, only a
#   scale parameter does that (shape Jbar/tau, scale tau), so that reading is taken; tau as the
#   literal shape contradicts the paper's own description.
# [F] Fitting (Methods, Model fitting). Maximum likelihood per subject, sum over trials of
#   log p(error; p_i, parameters). The gamma is discretized into 50 equal-probability bins, the Von
#   Mises is computed at the central value of each bin, and the 50 are averaged. Jbar_optimal comes
#   from Matlab's fminsearch on Equation 11. Parameters are found with Bayesian optimization (Acerbi
#   & Ma 2017) from starting points chosen on a coarse grid. OPEN, and without expected effect on the
#   outcome: the grid and the bounds, and what "central value" means (standard choice, the quantile
#   at the middle of the bin's probability; the paper reports that more bins changed little). Any
#   optimizer that reaches the maximum likelihood gives the paper's estimate; the best likelihood
#   over several starts is kept.
#   OPEN: how orientation errors (E4, E7), which repeat every 180 degrees, are put on the circle of
#   the Von Mises. The model needs errors on the full circle, so the reading taken is that they are
#   doubled to -pi to pi, unless the deposited data or code show them already so scaled. Whether the
#   cost |error|^beta is then taken on the doubled error (a) or the original one (b) rescales lambda
#   by 2^beta and changes no likelihood; it matters only for lambda in Table 2.
# [A] Model comparison. AIC (Akaike 1974) = 2k - 2 log L per subject, k the number of free
#   parameters; the difference is averaged over subjects, and "X ± Y indicates mean ±s.e.m. across
#   subjects" (Results, equal probing probabilities, paragraph 2). Below, a positive difference
#   favors the main resource-rational model (Table 3 prints the opposite sign). The section reports
#   on E1-E6, so the subjects are the 67 of E1-E6. Tolerances are the paper's s.e.m.
#   Descriptive variants on E1-E6 keep all else the same and replace Jbar_optimal: power law, Jbar =
#   J1 * N^a (k = 3 with tau); fixed resource, Jbar = Jtotal/N (k = 2); non-parametric, one free Jbar
#   per set size (k = number of set sizes + 1).
# [N] Total resource. From the non-parametric fit, Jtotal(N) = N * Jbar(N) in E1-E6, and Jtotal(p) =
#   Jbar(p)/p in E7-E9, where one free Jbar is fitted per probing probability. N_peak or p_peak is,
#   for each subject, the tested set size or probability where Jtotal is largest.
# [B] Bayesian t-tests in JASP, Cauchy prior scale 0.707 (Methods, Statistical analyses). BF+0 is a
#   one-sided and BF01 a two-sided Bayes factor. Any program for the same default (JZS) Bayes factor
#   gives the same number. The `statistics` field has no place for a Bayes factor without a p-value
#   or interval, so Bayes factors are stated in the statement and the criterion.
schema_version: 2
paper: doi:10.7554/elife.34963
claims:
- id: theory-resource-falls-with-set-size
  statement: If the expected behavioral cost falls with resource at a diminishing rate, the optimal
    resource per item rises with probing probability, and so falls with set size when all items are
    equally likely to be probed. An item whose probing probability is below a threshold p0 gets no
    resource.
  source: Appendix 1, Conclusion (Claims 1 to 3); Theory, Set size effects result from cost
    minimization and are mediated by probing probability, paragraph 1; Figure 1
  quote: is a monotonically increasing function of p i . In particular, if p i = 1 N , then J ¯ optimal
    is a monotonically decreasing function of N
  criterion: A mathematical result that uses no recorded data. The proof is Appendix 1, Three
    scenarios. It is checked numerically with [M], solving Equation 11 over a grid of p from 0 to 1.
    The parameter sets are the subject-averaged estimates of Table 2 (the paper's own values).
    Reproduced when, for every set, the optimal resource is 0 up to p0 = lambda / |derivative of the
    expected behavioral cost at 0| and strictly increases above it.
- id: fig2de-example-set-size-effect
  statement: With lambda = 0.01, beta = 2 and almost no variability in precision, the total cost per
    item has a single minimum, and the resource at that minimum rises with probing probability and
    falls monotonically over set sizes 1, 2, 4 and 8.
  source: Figure 2D and 2E; Results, Model predictions for delayed-estimation tasks, paragraphs 4 and 5
  quote: The sum of these terms has a unique minimum ... which monotonically decreases with set size
  criterion: A simulation that uses no recorded data. [M] with the parameters of the Figure 2 legend,
    lambda = 0.01, beta = 2, tau near 0 (a single Von Mises at Jbar), and p = 1/N for N = 1, 2, 4, 8.
    Reproduced when the total cost has one minimum for each N and the optimal resource falls at every
    step of N.
- id: fig2bc-e5-errors-widen
  statement: In experiment E5 the distribution of estimation errors widens with set size, and the
    estimated resource per item falls.
  source: Figure 2B and 2C legend
  quote: The distribution of estimation errors in delayed-estimation experiments typically widens with
    set size (data from Experiment E5 in Table 1 ). ( C ) This suggests that the amount of resource per
    encoded item decreases with set size
  criterion: E5, set sizes 1 to 8. The width is the subject-averaged circular variance of the errors
    (the summary statistic of Figure 3B); the resource per item is the subject-averaged Jbar of the
    non-parametric fit ([F], [A]; the Figure 2 legend says the same model as Figure 3C). The paper gives no
    test, so the direction alone is judged. Reproduced when circular variance is higher and resource
    lower at set size 8 than at 1 and both have a Spearman correlation with set size of the stated
    sign over the eight means; whether every single step has that sign is reported. The rank
    correlation is a summary of direction that the paper does not name.
- id: fig3b-model-accounts-for-set-size
  statement: The resource-rational model accounts well for the circular variance and circular kurtosis
    of the estimation errors as a function of set size in E1-E6.
  source: Figure 3B and its legend; Results, Model fits to data from delayed-estimation experiments
    with equal probing probabilities, paragraph 1
  quote: Subject-averaged circular variance and kurtosis of the estimation error, as a function of set
    size and split by experiment. The maximum-likelihood fits of the model account well for the trends
    in these statistics
  criterion: Fit [M] by [F] to each subject of E1-E6. Compare the subject-averaged circular variance and
    kurtosis of the data (mean and s.e.m.) with those of the fitted distributions (mean and s.e.m.), as
    in Figure 3B. OPEN, the threshold for "well", as the paper gives none for this panel. The readings
    are (a) the two s.e.m. ranges the figure draws overlap at every set size, and (b) the fitted means
    follow the data's trend, with a positive correlation across set sizes within each experiment that
    has them. OPEN, the formula of circular kurtosis, which the text does not give; the standard
    choices are the mean of cos(2 * error) and the version normalized by the resultant length, used
    alike for data and model. Reproduced when circular variance and kurtosis meet a reading in all six
    experiments, partially reproduced when they do so in at least four.
- id: fig3a-best-and-worst-fits
  statement: Among the subjects of E1-E6, the model fits subject S10 of E6 worst and subject S4 of E4
    best, by R2 of the error histograms.
  source: Figure 3A legend
  quote: Maximum-likelihood fits to raw data of the worst-fitting and best-fitting subjects (subjects
    S10 in E6 and S4 in E4, respectively). Goodness of fit was measured as R 2 , computed for each
    subject by concatenating histograms across set sizes
  criterion: For each subject of E1-E6, R2 between the histogram of errors and the fitted distribution
    in the same bins, concatenated across set sizes (legend). OPEN, the histogram bins and whether R2 is
    (a) 1 minus residual over total sum of squares or (b) a squared correlation. Bins can change the
    ranking, so several counts (10 to 50 over the circle) are shown. Subject numbers are taken as the
    order of subjects in the deposit. Reproduced when S10 of E6 ranks lowest and S4 of E4 highest under
    one reading, partially reproduced when one of the two holds.
- id: table2-parameters-e1-e7
  statement: Subject-averaged maximum-likelihood estimates of beta, lambda and tau in E1-E7 are those of
    Table 2, and differ widely between experiments.
  source: Table 2, rows E1 to E7
  inferred: The numbers are in Table 2; the text only points to the table and states none of them.
  expected:
  - {quantity: beta E1, value: 1.87, tolerance: 0.29}
  - {quantity: lambda E1, value: 0.048, tolerance: 0.012}
  - {quantity: tau E1, value: 17.9, tolerance: 2.5}
  - {quantity: beta E2, value: 0.0133, tolerance: 0.0030}
  - {quantity: lambda E2, value: 0.000427, tolerance: 0.000083}
  - {quantity: tau E2, value: 14.8, tolerance: 1.1}
  - {quantity: beta E3, value: 0.138, tolerance: 0.042}
  - {quantity: lambda E3, value: 0.00278, tolerance: 0.00087}
  - {quantity: tau E3, value: 19.1, tolerance: 2.6}
  - {quantity: beta E4, value: 0.106, tolerance: 0.052}
  - {quantity: lambda E4, value: 0.0032, tolerance: 0.0014}
  - {quantity: tau E4, value: 8.2, tolerance: 1.8}
  - {quantity: beta E5, value: 0.356, tolerance: 0.085}
  - {quantity: lambda E5, value: 0.0058, tolerance: 0.0011}
  - {quantity: tau E5, value: 18.1, tolerance: 2.8}
  - {quantity: beta E6, value: 0.61, tolerance: 0.15}
  - {quantity: lambda E6, value: 0.0088, tolerance: 0.0015}
  - {quantity: tau E6, value: 7.4, tolerance: 1.3}
  - {quantity: beta E7, value: 1.19, tolerance: 0.51}
  - {quantity: lambda E7, value: 0.095, tolerance: 0.066}
  - {quantity: tau E7, value: 5.7, tolerance: 1.5}
  criterion: Fits of [M] by [F]; tolerances are the paper's s.e.m. across subjects. Lambda in E4 and E7
    is tried under both cost scalings of [F]. Reproduced when all 21 means are within tolerance,
    partially reproduced when at least 11 are, not reproduced otherwise. Beta and lambda can trade off
    in a fit, so the log likelihood at the author's estimates is reported per subject.
- id: table2-parameters-e8-e9
  statement: Subject-averaged maximum-likelihood estimates of beta, lambda and tau in E8 and E9 are those
    of Table 2.
  source: Table 2, rows E8 and E9
  inferred: The numbers are in Table 2; the text only points to the table and states none of them.
  data: elsewhere
  where: Data of Emrich et al. (2017); the paper names no archive or identifier for them
  expected:
  - {quantity: beta E8, value: 0.58, tolerance: 0.19}
  - {quantity: lambda E8, value: 0.0158, tolerance: 0.0066}
  - {quantity: tau E8, value: 27.0, tolerance: 3.7}
  - {quantity: beta E9, value: 0.93, tolerance: 0.25}
  - {quantity: lambda E9, value: 0.030, tolerance: 0.010}
  - {quantity: tau E9, value: 23.7, tolerance: 2.3}
  criterion: As table2-parameters-e1-e7, for E8 and E9. Reproduced when all six means are within the
    paper's s.e.m., partially reproduced when at least four are.
- id: aic-power-law
  statement: The resource-rational model fits E1-E6 about as well as the descriptive power-law model,
    with a small advantage (AIC difference 5.27 ± 0.70).
  source: Results, Model fits to data from delayed-estimation experiments with equal probing
    probabilities, paragraph 2; Table 3, row 1
  quote: the data provide similar support for both models, with a small advantage for the
    resource-rational model (ΔAIC = 5.27 ± 0.70
  expected:
    quantity: mean AIC difference, power law minus rational
    value: 5.27
    tolerance: 0.70
  criterion: The power-law model and AIC of [A], fits by [F], over the 67 subjects of E1-E6. Both models
    have three parameters, so the difference is one of likelihood alone. Reproduced when the mean
    is within tolerance, partially reproduced when it is outside but favors the rational model.
- id: aic-fixed-resource
  statement: The resource-rational model fits E1-E6 better than a model whose total resource is fixed
    and divided equally across items (AIC difference 13.9 ± 1.4).
  source: Results, Model fits to data from delayed-estimation experiments with equal probing
    probabilities, paragraph 2; Table 3, row 2
  quote: the resource-rational model also fits better than a model in which the total amount of resource
    is fixed and divided equally across items (ΔAIC = 13.9 ± 1.4)
  expected:
    quantity: mean AIC difference, fixed resource minus rational
    value: 13.9
    tolerance: 1.4
  criterion: The fixed-resource model and AIC of [A], fits by [F], over the 67 subjects of E1-E6.
    Reproduced when the mean is within tolerance, partially reproduced when it is outside but
    favors the rational model by more than its own s.e.m.
- id: aic-equal-precision-variants
  statement: Without variability in precision (tau fixed at 0.001), the rational model still beats the
    fixed-resource model (AIC difference 43.0 ± 6.8) and is on equal footing with the power-law
    model (2.0 ± 1.7 in favor of the power law).
  source: Results, Model fits to data from delayed-estimation experiments with equal probing
    probabilities, paragraph 3
  quote: the rational model has a substantial AIC advantage over a fixed-resource model (ΔAIC = 43.0 ±
    6.8) and is on equal footing with the power-law model (ΔAIC = 2.0 ± 1.7 in favor of the power-law
    model)
  expected:
  - quantity: mean AIC difference, equal-precision fixed resource minus equal-precision rational
    value: 43.0
    tolerance: 6.8
  - quantity: mean AIC difference, equal-precision rational minus equal-precision power law
    value: 2.0
    tolerance: 1.7
  criterion: The three models of [A] with tau fixed at 0.001 (Results), so one parameter fewer each, fits
    by [F], over the 67 subjects of E1-E6. Reproduced when both means are within tolerance,
    partially reproduced when one is.
- id: aic-variable-precision-needed
  statement: Each of the three equal-precision models (fixed resource, power law, rational) is
    outperformed by its variable-precision equivalent by over 100 AIC points (110 ± 10 for the
    rational model).
  source: Results, Model fits to data from delayed-estimation experiments with equal probing
    probabilities, paragraph 3; Table 3, row 4 for the rational model
  quote: all three equal-precision models (fixed resource, power law, rational) are outperformed by their
    variable-precision equivalents by over 100 AIC points
  expected:
    quantity: mean AIC difference, equal-precision rational minus rational
    value: 110
    tolerance: 10
  criterion: The fits of aic-equal-precision-variants against the same models with tau free, over the 67
    subjects of E1-E6. Reproduced when the three mean differences exceed 100 and that of the rational
    model is within tolerance of Table 3; partially reproduced when all three favor variable precision
    but a value misses.
- id: aic-nonparametric
  statement: A non-parametric model with free resource at each set size fits E1-E6 only marginally better
    than the rational model (AIC difference 3.49 ± 0.93 in favor of the non-parametric model).
  source: Results, Model fits to data from delayed-estimation experiments with equal probing
    probabilities, paragraph 4; Table 3, row 3
  quote: We find a marginal AIC difference, suggesting that the fits of the rational model cannot be
    improved much further without overfitting the data (ΔAIC = 3.49 ± 0.93, in favor of the
    non-parametric model)
  expected:
    quantity: mean AIC difference, rational minus non-parametric
    value: 3.49
    tolerance: 0.93
  criterion: The non-parametric model and AIC of [A], fits by [F], over the 67 subjects of E1-E6.
    Reproduced when the mean is within tolerance.
- id: fig3c-resource-estimates-match
  statement: The resource per item estimated by the non-parametric model closely matches the optimal
    resource in the fitted rational model.
  source: Results, Model fits to data from delayed-estimation experiments with equal probing
    probabilities, paragraph 4; Figure 3C
  quote: the estimated resource values in the non-parametric model closely match the optimal values in
    the rational model
  criterion: For each subject and set size of E1-E6, Jbar of the non-parametric fit against Jbar_optimal of
    the rational fit ([F], [A]). OPEN, the measure of "closely match"; the paper shows a scatter plot
    and gives no number. The legend says each dot represents estimates from a single subject, which
    can mean (a) one dot per subject and set size or (b) one per subject. Under each, the correlation
    and the median ratio of the two estimates are given. Reproduced when, under one reading, the
    correlation is positive and the median ratio is within 10% of 1 (the protocol's default tolerance).
- id: aic-parameter-free-cost
  statement: The power-law behavioral cost with a free exponent is favored over three parameter-free
    costs, the absolute error (AIC difference 14.0 ± 2.8), the squared error (24.4 ± 4.1) and minus the
    cosine of the error (19.5 ± 3.5).
  source: Results, Model fits to data from delayed-estimation experiments with equal probing
    probabilities, paragraph 5; Table 3, rows 5 to 7
  quote: Model comparison favors the original model with AIC differences of 14.0 ± 2.8, 24.4 ± 4.1, and
    19.5 ± 3.5, respectively
  expected:
  - quantity: mean AIC difference, absolute-error cost minus original
    value: 14.0
    tolerance: 2.8
  - quantity: mean AIC difference, squared-error cost minus original
    value: 24.4
    tolerance: 4.1
  - quantity: mean AIC difference, minus-cosine cost minus original
    value: 19.5
    tolerance: 3.5
  criterion: [M] with the cost replaced and two free parameters (lambda, tau), fits by [F], AIC by [A],
    over the 67 subjects of E1-E6. Reproduced when all three means are within tolerance, partially
    reproduced when all three favor the original model but a value misses.
- id: aic-sims-cost
  statement: The original model outperforms a variant with the two-parameter, saturating cost function
    of Sims (2015) (AIC difference 5.3 ± 1.8).
  source: Results, Model fits to data from delayed-estimation experiments with equal probing
    probabilities, paragraph 5; Table 3, row 8
  quote: this extra flexibility does not increase the goodness of fit sufficiently to justify the
    additional parameter, as the original model outperforms this variant with an AIC difference of 5.3 ±
    1.8
  expected:
    quantity: mean AIC difference, Sims (2015) cost minus original
    value: 5.3
    tolerance: 1.8
  criterion: As aic-parameter-free-cost, with the cost of Equation 5 in Sims (2015) and four free
    parameters. This paper cites the equation without printing it, so it is taken from Sims (2015) or
    from the deposited code. Reproduced when the mean is within tolerance, partially reproduced when
    it is outside but favors the original model.
- id: table3-cross-validation
  statement: Five-fold cross-validated log likelihoods agree with the AIC results in all eight
    comparisons of the rational model with its alternatives.
  source: Table 3 and its legend; Results, Model fits to data from delayed-estimation experiments with
    equal probing probabilities, paragraph 6
  quote: In all comparisons, these differences have opposite signs, which means that the AIC-based
    results are consistent with the cross-validation results
  depends_on:
  - aic-power-law
  - aic-fixed-resource
  - aic-variable-precision-needed
  - aic-nonparametric
  - aic-parameter-free-cost
  - aic-sims-cost
  expected:
  - {quantity: cross-validated log likelihood difference against power law, value: 2.59, tolerance: 0.39}
  - {quantity: cross-validated log likelihood difference against fixed resource, value: 8.4, tolerance: 1.0}
  - {quantity: cross-validated log likelihood difference against unconstrained, value: -1.26, tolerance: 0.49}
  - {quantity: cross-validated log likelihood difference against equal precision, value: 56, tolerance: 4.7}
  - {quantity: cross-validated log likelihood difference against absolute-error cost, value: 7.1, tolerance: 1.4}
  - {quantity: cross-validated log likelihood difference against squared-error cost, value: 12.2, tolerance: 2.0}
  - {quantity: cross-validated log likelihood difference against minus-cosine cost, value: 9.8, tolerance: 1.8}
  - {quantity: cross-validated log likelihood difference against Sims (2015) cost, value: 4.7, tolerance: 0.74}
  criterion: Methods, Model comparison using cross-validation. Each model is fitted by [F] to 80% of a
    subject's trials five times, leaving out trials 1, 6, 11 and so on in the first run, 2, 7, 12 and
    so on in the second, in the order of the subject's data. OPEN, how the five left-out log likelihoods
    are combined; the readings are (a) their sum and (b) their mean. The difference is main model minus
    alternative, averaged over the 67 subjects of E1-E6. Reproduced when, under one reading, all eight
    signs are opposite to the author's AIC differences (Table 3 sign) and all eight values are within
    the paper's s.e.m.; partially reproduced when the signs agree with the paper but a value misses.
- id: fig2s1-excluded-data-sets
  statement: The model also accounts well for circular variance and kurtosis in the four benchmark data
    sets left out of the main analyses (three from papers later retracted, one with only two set sizes).
  source: Figure 2-figure supplement 1; Results, Model fits to data from delayed-estimation experiments
    with equal probing probabilities, paragraph 1
  quote: Although we decided to leave those four datasets out of our main analyses, the model accounts
    well for them too
  data: elsewhere
  where: Benchmark set of van den Berg et al. (2014), data of Anderson et al. (2011), Anderson and Awh
    (2012) and Rademaker et al. (2012); the paper names no archive and says its deposit holds E1-E7
  criterion: As fig3b-model-accounts-for-set-size, on the four data sets, with the same readings.
    Reproduced when both statistics meet a reading in all four.
- id: fig3d-resource-per-item-decreases
  statement: The estimated resource per item decreases with set size in E1-E6.
  source: Results, Predicted effects of probing probability; Figure 3D (red)
  quote: Given that the amount of resource per item in E1-E6 decreases with N
  criterion: Subject-averaged Jbar per set size in each of E1-E6, from (a) the rational fit and (b) the
    non-parametric fit ([F], [A]); the text does not say which the sentence rests on, and the legend of
    Figure 3D does not either. The paper gives no test, so direction alone is judged. Reproduced when
    the mean falls from each set size to the next in all six experiments under one reading; partially
    reproduced when it is lower at the largest than at the smallest set size in all six but some step
    does not fall.
- id: fig3d-total-resource-non-monotonic
  statement: The total resource is higher at set size 3 than at set size 1 (BF+0 = 1.05e7) and than at
    set size 6 (BF+0 = 402), so that it varies non-monotonically with set size.
  source: Results, Non-monotonic relation between total resource and set size; Figure 3D (black)
  quote: These tests reveal strong evidence that the total amount of resource is higher at set size 3
    than at set sizes 1 (BF +0 =1.05·10 7 ) and 6 (BF +0 =4.02·10 2 )
  criterion: Jtotal of [N] at set sizes 1, 3 and 6 in the experiments that have all three, E2 and E4-E6
    (40 subjects). Two one-sided Bayesian paired t-tests [B], 3 above 1 and 3 above 6. A Bayes factor
    changes by orders of magnitude with small changes in the estimates, so the printed values are
    compared and not held to a tolerance. Reproduced when both BF+0 exceed 10, the usual bound for
    "strong evidence", the paper's words (it states no bound itself); partially reproduced when one does.
- id: n-peak
  statement: The set size at which a subject's total resource is largest averages 3.52 ± 0.18.
  source: Results, Non-monotonic relation between total resource and set size
  quote: is largest, which we denote by N peak , and find a subject-averaged value of 3.52 ± 0.18
  expected:
    quantity: mean N_peak
    value: 3.52
    tolerance: 0.18
  criterion: N_peak of [N]. OPEN, the subjects and the fit. The readings are (a) all 67 subjects of
    E1-E6, as the next section speaks of "the values of N peak in experiments E1-E6"; (b) the 40 subjects
    of E2 and E4-E6, the set of the preceding tests; each with Jtotal from the non-parametric fit (the
    "empirical" estimate that the passage is about) or, as (c), from the rational fit. Reproduced when
    the mean is within the paper's s.e.m. under one reading.
- id: p-peak-predicted
  statement: From N_peak in E1-E6, total resource is predicted to peak at a probing probability of 0.358
    ± 0.026.
  source: Results, Predicted effects of probing probability
  quote: Based on the values of N peak in experiments E1-E6, we find a prediction p peak = 0.358 ± 0.026
  depends_on:
  - n-peak
  expected:
    quantity: mean predicted p_peak
    value: 0.358
    tolerance: 0.026
  criterion: The mean over the 67 subjects of E1-E6 of 1/N_peak ([N]). The inverse is taken per subject,
    since the s.e.m. is across subjects and the inverse of the mean N_peak (1/3.52 = 0.284) is not the
    reported value. The fit readings are those of n-peak. Reproduced when the mean is within tolerance
    under one reading.
- id: fig4a-e7-precision-rises-with-probability
  statement: In E7 responses are more precise the higher the probing probability of the item, and the
    fitted model gives more resource to items with higher probing probability.
  source: Results, Model fits to data from delayed-estimation experiments with unequal probing
    probabilities, paragraph 2; Figure 4A top row and Figure 4B left
  quote: The subject data show a clear effect of p i ... the higher the probing probability of an item, the
    more precise the subject responses
  criterion: E7, seven subjects, probing probabilities 3/4 and 1/4 at N = 2, 1/2 and 1/6 at N = 4, 3/10 and
    1/10 at N = 8 for cued and uncued items (Results). Precision is judged by the subject-averaged
    circular variance of the errors at each of the six probabilities, the statistic of Figure 3B; the
    Figure 4 legend does not name the statistic drawn, which is OPEN. The paper gives no test.
    Reproduced when circular variance falls at every step up in probability and the subject-averaged
    Jbar_optimal of [M] rises; partially reproduced when a step fails but cued items have
    lower variance than uncued ones at all three set sizes.
- id: fig4a-e7-model-fit
  statement: The resource-rational model accounts well for the effect of probing probability in E7.
  source: Results, Model fits to data from delayed-estimation experiments with unequal probing
    probabilities, paragraph 2; Figure 4A top row
  quote: We find that the resource-rational model, Equation (11) , accounts well for this effect
  criterion: As fig3b-model-accounts-for-set-size with probing probability in place of set size, on the
    subjects of E7, with the same readings of "well". Reproduced when circular variance and
    kurtosis both meet a reading, partially reproduced when one does.
- id: fig4a-e8-e9-precision-and-fit
  statement: In E8 and E9 responses also become more precise with probing probability, and the model
    accounts well for this by giving an item more resource.
  source: Results, Model fits to data from delayed-estimation experiments with unequal probing
    probabilities, paragraph 3; Figure 4A and 4B
  quote: As in E7, responses become more precise with increasing p i and the model accounts well for this
  data: elsewhere
  where: Data of Emrich et al. (2017); the paper names no archive or identifier for them
  criterion: As fig4a-e7-precision-rises-with-probability and fig4a-e7-model-fit, for the nonzero
    probabilities of E8 (1/6, 2/9, 1/4, 1/3, 1/2, 1) and E9 (1/12, 1/10, 2/15, 1/6, 1/3, 1/2, 1); items
    with p = 0 are never probed. Reproduced when both parts hold in both experiments.
- id: aic-proportional-allocation
  statement: Over the 47 subjects of E7-E9 the model has a substantial advantage over the proposal of
    Emrich et al., a fixed total resource divided in proportion to probing probability (AIC difference
    18.0 ± 3.9).
  source: Results, Model fits to data from delayed-estimation experiments with unequal probing
    probabilities, paragraph 4
  quote: we find a substantial advantage of our model over the proposal by Emrich et al., with an AIC
    difference of 18.0 ± 3.9
  data: with_inputs
  expected:
    quantity: mean AIC difference, proportional allocation minus rational
    value: 18.0
    tolerance: 3.9
  criterion: The variant sets Jbar_i = p_i * Jtotal, with Jtotal and tau free (Results, same paragraph).
    Fits by [F], AIC as in [A], over the 47 subjects. The test needs E8 and E9 (Emrich et al. 2017);
    the value for the 7 subjects of E7 alone is not the paper's and is only reported. Reproduced when the
    mean is within tolerance, partially reproduced when it is outside but favors the rational model
    by more than its own s.e.m.
- id: aic-bays-allocation
  statement: The model cannot reliably be told apart from the proposal of Bays (2014), a fixed total
    resource distributed optimally; each is preferred in about half of the 47 subjects (27 against 20),
    and the mean AIC difference is negligible (1.8 ± 2.5 in favor of the rational model).
  source: Results, Model fits to data from delayed-estimation experiments with unequal probing
    probabilities, paragraph 4
  quote: "our model cannot reliably be distinguished from the proposal by Bays: either model is preferred
    in about half of the subjects (our model: 27; Bays: 20) and the subject-averaged AIC difference is
    negligible (1.8 ± 2.5 in favor of our model)"
  data: with_inputs
  expected:
  - quantity: mean AIC difference, Bays variant minus rational
    value: 1.8
    tolerance: 2.5
  - quantity: subjects better fit by the rational model
    value: 27
    tolerance: 2.7
  criterion: The variant finds the Jbar vector that minimizes the sum over items of p_i times the expected
    behavioral cost with the sum of Jbar fixed at Jtotal; its free parameters are beta, Jtotal and tau
    (Results, same paragraph). Fits by [F], AIC as in [A], over the 47 subjects of E7-E9; a subject
    prefers the model with the lower AIC. The test needs E8 and E9 (Emrich et al. 2017). Reproduced when
    the mean and the count are within tolerance (s.e.m. for the mean, 10% for the count), partially
    reproduced when one is.
- id: fig4b-p-peak-observed
  statement: Averaged over the subjects of E7-E9, estimated total resource is largest at a probing
    probability of 0.384 ± 0.037, close to the value of 0.358 predicted from E1-E6, and a Bayesian
    test supports there being no difference (BF01 = 4.27).
  source: Results, Model fits to data from delayed-estimation experiments with unequal probing
    probabilities, paragraph 5; Figure 4B (black)
  quote: is largest is 0.384 ± 0.037, which is close to the predicted value of 0.358 ± 0.026 (see previous
    section). Indeed, a Bayesian independent-samples t-test supports the null hypothesis that there is
    no difference (BF 01 = 4.27)
  data: with_inputs
  depends_on:
  - p-peak-predicted
  expected:
  - quantity: mean p_peak over E7-E9
    value: 0.384
    tolerance: 0.037
  - quantity: BF01, observed against predicted p_peak
    value: 4.27
    tolerance: 0.427
  criterion: p_peak of [N] over the 47 subjects of E7-E9, tested against the 67 values of 1/N_peak of
    p-peak-predicted with a two-sided Bayesian independent-samples t-test [B]. The test needs E8 and E9
    (Emrich et al. 2017). Reproduced when the mean is within the paper's s.e.m. and BF01 is within 10%;
    partially reproduced when the mean is within tolerance and BF01 is above 1 but misses.
- id: p0-zero-for-fixed-precision
  statement: In a model of fixed precision it is never optimal to give no resource to an item that may
    be probed (p0 = 0).
  source: Results, Is it ever optimal to not encode an item, paragraph 1; Appendix 1, Special case,
    fixed-precision model
  quote: we can prove that p 0 = 0, that is, it is never optimal to invest no resource (Appendix 1)
  criterion: A mathematical result that uses no recorded data. It is checked numerically by evaluating p0 =
    lambda / |derivative of the expected cost with respect to J| for tau near 0 as kappa goes to 0
    (Appendix 1, Equations 19 to 21), with cost |error|^beta and the average beta and lambda of the
    experiments in Table 2. Reproduced when p0 falls towards 0 as kappa does, for every set.
- id: p0-estimates
  statement: At the parameters fitted to the 47 subjects of E7-E9, the probing probability below which an
    item should get no resource averages 8.86 ± 0.54%, and in 8 subjects it is above the lowest
    probing probability of their experiment.
  source: Results, Is it ever optimal to not encode an item, paragraph 1
  quote: we estimate that p 0 (expressed as a percentage) equals 8.86 ± 0.54%. Moreover, we find that for 8
    of the 47 subjects, p 0 is larger than the lowest probing probability in the experiment
  data: with_inputs
  expected:
  - quantity: mean p0 over the 47 subjects
    value: 8.86
    tolerance: 0.54
    unit: '%'
  - quantity: subjects with p0 above the lowest probing probability
    value: 8
    tolerance: 0.8
  criterion: p0 per subject at the maximum-likelihood parameters of [F]. The paper defines p0 as lambda /
    |derivative of the expected behavioral cost at Jbar = 0| but says the variable-precision case was
    studied by simulation, so its computation is OPEN. The readings are (a) the formula with a numerical
    derivative at 0 and (b) the smallest p at which minimizing Equation 11 gives a resource above 0.
    The lowest probing probability is the lowest nonzero one (1/10 in E7, 1/6 in E8, 1/12 in E9), since
    an item with p = 0 is never probed and every positive p0 would exceed it. The test needs E8 and E9
    (Emrich et al. 2017). Reproduced when mean and count are within tolerance under one reading (s.e.m.
    and 10%), partially reproduced when one of the two is.
- id: guessing-below-p0
  statement: In the 8 subjects whose p0 exceeds the lowest probing probability, the errors on items with
    probing probability below p0 look uniform, and Kolmogorov-Smirnov tests do not reject uniformity in
    any case.
  source: Results, Is it ever optimal to not encode an item, paragraph 1
  quote: For these subjects, the error distributions on items with p i < p 0 look uniform (see Figure 4C
    for an example) and Kolmogorov-Smirnov tests for uniformity did not reject the null hypothesis in any
    of these cases ( p >0.05 in all tests)
  statistics:
  - test: Kolmogorov-Smirnov test for uniformity
    p: 0.05
    p_relation: ">"
    n: 8 subjects of E7-E9, items with probing probability below p0
  data: with_inputs
  depends_on:
  - p0-estimates
  criterion: A claim of absence, judged on the paper's test, a one-sample Kolmogorov-Smirnov test of the
    errors against the uniform distribution on the circle, at 0.05, for each subject of p0-estimates and
    each tested probability below their p0. OPEN, whether trials of all such probabilities of a subject
    are tested apart or pooled; Figure 4C reports one test per distribution, so they are tested apart.
    Reproduced when no test gives p < 0.05, not reproduced when any does; the statistics and trial
    counts are given either way. The test needs E8 and E9 (Emrich et al. 2017).
- id: fig4c-example-guessing-subject
  statement: In subject S4 of E9, p0 is estimated at 0.18, and the error histograms for the four lowest
    probing probabilities appear uniform (p > 0.23 in Kolmogorov-Smirnov tests).
  source: Figure 4C legend
  quote: The estimated value of p 0 was 0.18 for this subject, which was larger than the smallest probing
    probability in the experiment. The error histograms for items with the four lowest probing
    probabilities appear to be uniform for this subject, which is indicative of guessing (p>0.23
  statistics:
  - test: Kolmogorov-Smirnov test for uniformity
    p: 0.23
    p_relation: ">"
    n: four error distributions of one subject (S4 in E9)
  data: elsewhere
  where: Data of Emrich et al. (2017); the paper names no archive or identifier for them
  expected:
    quantity: p0 of subject S4 in E9
    value: 0.18
    tolerance: 0.018
  criterion: p0 as in p0-estimates, and the test of guessing-below-p0 on the four lowest nonzero
    probabilities of E9 (1/12, 1/10, 2/15, 1/6). Reproduced when p0 is within 10% and no test gives p <
    0.05.
- id: tau-optimum-near-zero
  statement: When resource and its variability are optimized together, the best variability consistently
    approaches 0, so any variability in precision is suboptimal under the proposed cost function.
  source: Discussion, Variability in resource assignment
  quote: we find estimates of τ that consistently approach 0, meaning that any variability in encoding
    precision is suboptimal under our proposed cost function
  criterion: Minimize Equation 11 over both Jbar and tau with [M] (Discussion). OPEN, the beta, lambda and p
    used. The readings are (a) the fitted parameters of the subjects and (b) the subject averages of
    Table 2, each at the probing probabilities of its experiment. Reproduced when the optimal
    tau goes to the lower bound of the search in every case under one reading. Cases whose optimal Jbar is 0
    are left out, as tau has no meaning there.
- id: fig5b-change-detection-regimes
  statement: In a simulated change detection task with two items, the optimal strategy is to encode
    neither item when the reward is low (0.05), one of the two when it is intermediate (0.20) and both
    with equal resource when it is high (0.35).
  source: Figure 5B legend and Figure 5C; Results, Predictions for a global task, whole-display change
    detection, paragraph 3
  quote: When reward is low (left), the optimal strategy is to encode neither of the two stimuli. When reward
    is high (right), the optimal strategy is to encode both stimuli with equal amounts of resource. For
    intermediate reward (center), the optimal strategy is to encode one of the two items, but not the
    other one
  criterion: A simulation that uses no recorded data. Equation 14 at N = 2, lambda = 0.01, tau near 0
    (legend), a change on half of the trials, equally likely in either item, with the Bayesian decision
    rule of Appendix 1 and the error probability by Monte Carlo. The rule as printed repeats the squared
    concentration of the first display inside the square root, where the rule needs the second display's
    as well; this is read as a misprint. OPEN, how reward enters, as Equation 14 has no reward term; it
    is read as multiplying the error probability ("units per correct trial"). OPEN, the distribution of
    change sizes, read as uniform on the circle (the paper takes items as uniformly distributed).
    Reproduced when the minimum lies at zero resource for both, at one item only, and at equal nonzero
    resource, for rewards 0.05, 0.20 and 0.35; partially reproduced when the three regimes appear in
    this order at other rewards.
- id: fig5d-change-detection-set-size
  statement: In the change detection model both the optimal number of encoded items and the resource per
    encoded item depend on set size, and the simulated responses resemble human data.
  source: Figure 5D; Results, Predictions for a global task, whole-display change detection, paragraph 4
  quote: The model predicts set size effects in both the number of encoded items (left, top) and the amount
    of resource with which these items are encoded (left, bottom)
  criterion: A simulation that uses no recorded data, as fig5b-change-detection-regimes with reward 1.5,
    under the paper's conjecture that all encoded items get the same resource, so that only the number
    of items and their resource are optimized. OPEN, the set sizes simulated, which the text does not
    give; 1 to 8, the range of E4-E6, is used. Reproduced when neither the optimal number nor the
    optimal resource is constant over set size. The likeness to human data is a comparison with Keshvari
    et al. (2013) without a measure, and is not judged.
- id: fig6-binary-feedback
  statement: In a simulated task with binary feedback and five items, the estimation error depends on the
    feedback threshold in a U shape between two regimes of guessing, and is very similar at the "high
    precision" and "low precision" thresholds of Nassar et al. (2018).
  source: Figure 6 legend; Discussion, Experimental predictions of incentive manipulations, paragraph 2
  quote: the model predicts that the average absolute estimation errors in these two conditions (black
    circles) are very similar to each other
  criterion: A simulation that uses no recorded data. [M] with a cost of 0 for errors below the threshold
    and 1 above it, p = 1/5, lambda = 0.08, tau = 30 (legend), over thresholds from 0 to pi. Nassar's
    thresholds are pi/8 and pi/3 (Discussion). Reproduced when the optimal resource is 0, and the
    expected absolute error pi/2, at very small and very large thresholds, the error between them first
    falls and then rises, and the errors at pi/8 and pi/3 differ by less than 10% (the protocol's
    default tolerance, as the paper gives no number); partially reproduced when only the shape holds.
EOF
python tools/claims_check.py claims/berg-2018.yaml paper/10.7554-elife.34963.txt
grep -n "—\|\brather\b" claims/berg-2018.yaml
python - <<'E'
import yaml
d=yaml.safe_load(open('claims/berg-2018.yaml'));c=d['claims']
for k in('quote','inferred','statistics','expected','criterion'):print(k,sum(k in x for x in c))
from collections import Counter;print(Counter(x.get('data','dataset') for x in c))
ids={x['id'] for x in c};print([y for x in c for y in x.get('depends_on',[]) if y not in ids])
E
git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -i 's/^  criterion: \[M\] with/  criterion: The model [M] with/' claims/berg-2018.yaml
python tools/claims_check.py claims/berg-2018.yaml paper/10.7554-elife.34963.txt
grep -n -i "—\|\brather\b" claims/berg-2018.yaml
python - <<'E'
import yaml
d=yaml.safe_load(open('claims/berg-2018.yaml'));c=d['claims']
for k in('quote','inferred','statistics','expected','criterion'):print(k,sum(k in x for x in c))
from collections import Counter;print(Counter(x.get('data','dataset') for x in c))
ids={x['id'] for x in c};print([y for x in c for y in x.get('depends_on',[]) if y not in ids])
for x in c:
  for k in('criterion','statement'):
    if '#' in x[k] or len(x[k])<60:print(x['id'],k)
E
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/berg-2018.yaml` with 35 claims. The quote checker reports 0 problems, and nothing was committed.

**Text read**
- I read the eLife full text as served by Europe PMC (PMC6110611): main text, legends, Tables 1 to 4, Methods, Appendix 1 and the legend of Figure 2-figure supplement 1.
- No PDF was supplied, so I did not see the figures. No claim uses a number printed only inside a figure.

**Counts**

| Item | Claims |
|---|---|
| Quotes | 33 (the 2 Table 2 claims carry `inferred` notes) |
| Statistics | 2 (Kolmogorov-Smirnov tests) |
| Expected values | 17 |
| Criteria | 35 |
| Data `dataset` | 26 (6 of them are theory or simulation, using no recorded data) |
| Data `with_inputs` | 5 |
| Data `elsewhere` | 4 |

The schema has no field for Bayes factors without a p-value. They are in the statements and criteria, and one is also an expected value.

**Missing or not read**
- **Code:** the paper's Matlab code is only in the same Dryad zip as the data, so I did not open it. It may settle several of the open details below.
- **E8 and E9 (Emrich et al. 2017):** the paper says its deposit holds E1 to E7 only and names no archive for these two. Nine claims are affected or involve other outside data; one of them rests on the four excluded benchmark data sets, which also have no location given.
- **Sims (2015) cost function:** it is cited but not printed.

**Details left open, with the readings named**
- **Orientation errors (E4, E7):** doubled onto the full circle, unless the data or code show them already scaled. The cost is taken on the doubled or the original error, which affects only lambda.
- **Fitting:** the grid, the bounds and the "central value" of each bin are not given. I named standard choices, which should not change outcomes.
- **"Accounts well" (Figures 3B, 4A):** s.e.m. ranges overlap at every point, or the fitted means follow the trend. The kurtosis formula has two versions.
- **Best and worst fits (Figure 3A):** R2 from residuals or as a squared correlation, with several bin counts.
- **"Closely match" (Figure 3C):** one dot per subject and set size, or one per subject.
- **Resource per item (Figure 3D):** from the rational or the non-parametric fit.
- **Cross-validation:** the five folds are summed or averaged.
- **Mean N_peak (3.52):** all 67 subjects or the 40 in the preceding tests, from the non-parametric or the rational fit.
- **p0:** from the formula's derivative at 0, or the smallest probability that gets any resource.
- **Uniformity tests:** pooled or separate per probability; I took separate, following Figure 4C.
- **Joint optimum of tau:** at each subject's fitted parameters or at the Table 2 averages.
- **Change detection simulation:** how reward enters, the distribution of change sizes and the set sizes are not given. I named one reading for each.

**For the second reader to check**
- The paper calls tau a "shape parameter" but says larger tau means more variability. I read it as a scale parameter, the only reading that fits that description.
- The printed change detection rule repeats one concentration term. I treated this as a misprint.
- Some pass thresholds are not the paper's, and the criteria say so where they apply. Examples are BF above 10 for "strong evidence" and 10% where the paper gives no number.

## End of run

13 turns, 4 minutes, $1.40 at API prices, result: success.
