# willmore-2010 · claims · run 51796941671

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -50; cat tools/claims_check.py; wc paper/*.txt
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml
```

Result: not kept, because it reads the paper's text.

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md; ls -la paper; ls claims | head -80; wc paper/*.txt; wc claims/fouke-2025.yaml tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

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
 "file_path": "paper/10.1523-jneurosci.4099-09.2010.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/v2-1.data-description.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; grep -l -i crcns claims/*.yaml | head; grep -n -i -A12 crcns docs/archives.md | head -80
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
[... 356 more lines not kept]
```

**Agent calls Bash**

```bash
cat papers/datasets/willmore-2010.yaml; grep -rn -A6 "willmore-2010" papers/*.yaml | head -30; grep -rln "pvc-4" claims papers docs | head; head -60 claims/coen-cagli-2015.yaml; grep -n "^dataset" claims/*.yaml | wc -l; git status --short
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1523/jneurosci.4099-09.2010
title: Neural Representation of Natural Images in Visual Area V2
datasets:
- archive: crcns
  id: v2-1
  relation: primary
papers/keys.yaml:469:  10.1523/jneurosci.4099-09.2010: willmore-2010
papers/keys.yaml-470-  10.1523/jneurosci.5680-12.2013: quattrocolo-2013
papers/keys.yaml-471-  10.1523/jneurosci.6157-08.2009: ito-2009
papers/keys.yaml-472-  10.1523/jneurosci.6798-10.2011: meyer-2011
papers/keys.yaml-473-  10.1523/jneurosci.6801-10.2011: nishimoto-2011
papers/keys.yaml-474-  10.21203/rs.3.rs-11136357/v1: mansvelder-2026
papers/keys.yaml-475-  10.21203/rs.3.rs-11447300/v1: yang-2026
papers/manifest.yaml
papers/match/crcns-pvc-4.yaml
papers/datasets/vinje-2000.yaml
# Claims for Coen-Cagli, Kohn & Schwartz (2015), "Flexible gating of contextual influences in
# natural vision", Nature Neuroscience 18, 1648-1655, doi:10.1038/nn.4128, on CRCNS data set pvc-8
[... 70 more lines not kept]
```

**Agent calls Bash**

```bash
cat > claims/willmore-2010.yaml <<'EOF'
# Claims for Willmore, Prenger & Gallant (2010), "Neural Representation of Natural Images in Visual
# Area V2", Journal of Neuroscience 30(6), 2102-2114, doi:10.1523/jneurosci.4099-09.2010, on CRCNS
# data set v2-1.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
# protocol as stated in docs/protocol.md (Reader), version pilot-20.
#
# Text read: the version of record as the PubMed Central article page, flattened to text under
# paper/ (main text, Materials and Methods, figure legends, Table 1). The text cites no supplement.
# No PDF was supplied, so no figure was seen, and the displayed equations are missing from the text:
# the STRF model, the loss, the two boosting updates, and the definition of the excitation index E
# in the Figure 6 inset. The prose around each one says what it does; see E below. The data set's
# description (paper/v2-1.data-description.txt) was read only to know what it holds; no claim comes
# from it.
#
# Code: the paper links none. It cites other papers for the wavelet transform (BWT, Willmore et al.,
# 2008), for boosting (Friedman, 2001) and for explainable variance (David and Gallant, 2005). Those
# were not read. Every method below comes from the Methods, Results, legends and Table 1.
#
# Data the paper used (Methods, Data collection; Results, paragraph 1): well isolated single neurons
# in parafoveal V1 (46) and V2 (96) of three awake, fixating male Macaca mulatta, single tungsten
# electrodes. CRF diameters 0.5 to 10.4 deg (median 2.2), eccentricities 0.1 to 49 deg (median 3.1).
# Stimuli: long random sequences of circular grayscale natural image patches (Corel library), a new
# image in every 16.7 ms frame, centered on the CRF, patch size two to four CRF diameters, outer 10%
# of the radius blended into gray, shown in 3 to 5 s segments, one per fixation trial. Trials with
# eye deviation over 0.5 deg were excluded and the first 196 ms of each trial discarded. Per neuron,
# a training set of 8000 to 80,000 images and a separate cross-validation set of 600 images, none of
# them in the training set, each presented at least 10 times. Variables: spikes per frame, the image
# in each frame, the CRF size relative to the image, the area and the animal.
# The data set's description says that it holds V2 cells, that V1 cells from the same laboratory are
# in CRCNS pvc-4, and that its stimulus classes are gratings, natural images (NatRev) and simulated
# saccades over natural images (Nat). The paper describes only the rapid random sequence of natural
# images, and does not say that its 46 V1 neurons are those of pvc-4.
#
# THE STRF PIPELINE, used by every claim ("the standard STRF" below), with where each part is from:
# - Each image is decomposed by the BWT over a region of 3 r x 3 r, r being the CRF diameter, into
#   729 responses: odd and even wavelets, four orientations, scales f, 3f and 9f (Figure 1 legend;
#   Methods, STRF estimation).
# - Each response is half-wave rectified, positive and negative parts apart, giving 1458 channels,
#   whose means and SDs are standardized (Methods, STRF estimation).
# - The response is a weighted linear sum of the channels at 10 time lags, 14,580 weights in all
#   (Methods, STRF estimation; Cluster analysis).
# - L2Boost from a zero vector, mean-square-error loss, step of 1% of the SD of the PSTH, one
#   coefficient per iteration, the one with the largest gradient (Methods, Boosting).
# - Two subsets of 10% of the data are reserved; fitting stops when predictions of the first start
#   to decrease; the second measures predictions (Methods, Boosting).
# - Positive weights are excitatory, negative weights suppressive (Methods, Boosting).
# - E is "a contrast ratio between the summed excitatory (h+) and suppressive (h-) weights assigned
#   to the wavelets in each STRF" (Figure 6 legend). The formula itself is in the figure inset. In
#   the form of the paper's other contrast index, C (Figure 6 legend, f), it reads
#   E = (sum h+ - sum |h-|) / (sum h+ + sum |h-|), 1 for pure excitation and -1 for pure suppression.
#
# OPEN DETAILS OF THE PIPELINE, fixed by no passage of the paper, and the readings it allows. The
# criteria call them P1 to P6. The notebook runs the readings; the first of each is the one the
# text supports best.
# - P1, image to wavelet grid. 729 coefficients imply a grid of 27 x 27 pixels, and the resampling
#   is not described. (a) The region of 3 r x 3 r, padded with the gray background where the patch
#   is smaller (Figure 1 legend); (b) the whole patch, taken as "approximately" 3 r across.
#   Four orientations, two symmetries and 1 + 9 + 81 positions make 728 wavelets, so one coefficient
#   of the 729 has no orientation; its class in the cluster analysis is not given. (a) Left out of
#   the classes; (b) left out of the model.
# - P2, lags. The text says "10 time lags" and "0, 16.7, ... 167.8 ms", but ten steps of 16.7 ms end
#   at 150 ms. (a) Ten lags, 0 to 9 frames, as the 14,580 weights require; (b) 0 to 10 frames.
# - P3, the reserved 10% subsets. (a) Contiguous blocks; (b) whole trials or frames at random.
# - P4, stopping. (a) The iteration with the best prediction of the first reserved set; (b) the
#   first iteration after which that prediction falls. Whether "prediction" is the correlation or
#   the mean-square error is not said either.
# - P5, the STRF taken per neuron. STRFs were estimated for 10 jackknives of the training set
#   (Methods, Boosting, last paragraph), and the text does not say which STRF enters the figures.
#   (a) One fit to the training data; (b) the mean of the ten jackknife STRFs.
# - P6, lags summed for E, C and Figure 7. (a) All lags, as "the total strength of negative
#   coefficients in each kernel" says of Figure 8a; (b) the peak latency only, as in Figure 5.
# The sign of a boosting step is that of the gradient, and the coefficient is the one with the
# largest absolute gradient; the text says only "maximizes the gradient", and negative weights are
# impossible otherwise. The PSTH mean is removed before fitting, a standard choice.
#
# Places where the paper disagrees with itself, noted in the claims they touch: n = 139 for the
# chi-square of Figure 4 against 142 neurons; p < 0.01 in the text against p = 0.014 in Table 1 for
# the BWT + center-surround model; "seven other STRF models" in the Table 1 legend against nine
# alternatives in its rows; "equal to or lower than" against 0.31 for the same center-surround model
# in V2; "r = 0.39" in the text for what Table 1 calls a proportion of explainable variance.
#
# Tolerances: 10% of the reported value, except for E. For E the paper gives its own uncertainty,
# the jackknife SEMs of 0.073 in V1 and 0.064 in V2 (Methods, Boosting), used for every median E.
# They were measured for the rectified BWT and are carried to the other models of Table 1, for which
# the paper gives none, because 10% of an E near zero is far below the repeatability of E.
#
# Not made into claims: the simulation with model neurons, mentioned in one sentence without
# methods, showing that contrast normalization appears as cross-orientation suppression (Results,
# Spatial tuning of one-half of V2 neurons, paragraph 1), and the prediction of rectified Gabor
# filters, mentioned without a number (Results, Wavelet STRFs, paragraph 3).
schema_version: 2
paper: doi:10.1523/jneurosci.4099-09.2010
claims:
- id: strf-prediction-accuracy
  statement: The rectified BWT STRFs predict responses to natural images that were not used to fit
    them, accounting for 40% of the explainable variance in V1 and 30% in V2.
  source: Results, Wavelet STRFs predict V2 responses to complex stimuli, paragraph 3; Table 1, row 1
  quote: The STRFs generally provide good predictions of responses to the cross-validation set,
    accounting for 40% (V1) and 30% (V2) of explainable variance
  expected:
  - quantity: proportion of explainable variance accounted for, V1
    value: 0.40
    tolerance: 0.04
  - quantity: proportion of explainable variance accounted for, V2
    value: 0.30
    tolerance: 0.03
  criterion: The standard STRF of each neuron (opening comment) predicts the frame-by-frame response
    to the cross-validation set of 600 images shown at least 10 times (Methods, Cross-validation of
    STRFs). Explainable variance comes from the mutual correlation between responses to the
    repeats, and the prediction is a fraction of it (same section). Open are (1) the summary
    across neurons, with the readings (a) mean and (b) median; (2) the exact ceiling formula, which
    the paper takes from David and Gallant (2005) without stating it, to be taken from that paper;
    (3) the quantity, with the readings (a) squared correlation divided by the explainable
    fraction of variance, as Table 1 is headed, and (b) the correlation itself, as the text writes
    "r = 0.39 in V1; r = 0.30 in V2" for the logistic model; (4) the validation data, with the
    readings (a) the separate repeated set and (b) the second reserved 10% (Methods, Boosting). P1
    to P5 apply. Reproduced when both areas are within tolerance under one reading; partially
    reproduced when one area is.
- id: prediction-no-area-difference
  statement: The explainable variance accounted for by the STRFs does not differ significantly
    between V1 and V2.
  source: Results, Wavelet STRFs predict V2 responses to complex stimuli, paragraph 3
  quote: The difference in explainable variance between V1 and V2 is not significant
  statistics:
  - test: Kruskal-Wallis one-way ANOVA
    statistic: df = 141
    p: 0.16
    n: 46 V1 and 96 V2 neurons
  criterion: A claim of absence, judged on the paper's test, a Kruskal-Wallis one-way ANOVA of the
    neurons' proportions of explainable variance (strf-prediction-accuracy) by area. The threshold
    is p < 0.05, the one the paper states for its V1 against V2 tests (Table 1 legend). Reproduced
    when the test is not significant, not reproduced when it is. The two medians are reported.
- id: prediction-no-cluster-difference
  statement: The explainable variance accounted for by the STRFs does not differ significantly
    between the clusters of neurons.
  source: Results, Wavelet STRFs predict V2 responses to complex stimuli, paragraph 3
  quote: differences in explainable variance between clusters (see below) are also not significant by
    the same measure
  depends_on:
  - fig4-two-clusters
  criterion: A claim of absence, judged on the paper's test ("the same measure"), a Kruskal-Wallis
    one-way ANOVA at p < 0.05 of the proportions of explainable variance by cluster. The paper gives
    no p-value and does not say which clusters. The readings are clusters A against B, and the four
    subclusters A1, A2, B1 and B2. The first is judged, as "clusters" is the paper's word for A and
    B; the second is shown as a variant.
- id: prediction-correlation
  statement: The correlation between the actual and the predicted response is typically about 0.3.
  source: Results, Wavelet STRFs predict V2 responses to complex stimuli, paragraph 3
  quote: We find that the typical coefficient between the actual neural response and the predicted
    response is ∼0.3. Such a correlation coefficient is significant at a vanishingly small value
  statistics:
  - about: a correlation coefficient of about 0.3 between actual and predicted response
    p: 1.0e-7
    p_relation: "<"
  expected:
    quantity: typical correlation between actual and predicted response
    value: 0.3
    tolerance: 0.03
  criterion: The correlation (Pearson's r, Figure 8 legend) between the predicted and the actual
    response at frame resolution, on data not used for fitting. "Typical" is not defined; the
    readings are the median and the mean over all V1 and V2 neurons. The validation data have the
    two readings given in strf-prediction-accuracy. Reproduced when one reading is within tolerance.
- id: jackknife-excitation-index
  statement: STRF estimation is consistent over 10 jackknives of the training set; the jackknife mean
    and SEM of the excitation index are 0.71 and 0.073 for V1, and 0.25 and 0.064 for V2.
  source: Methods, Boosting, last paragraph
  quote: For V1, the jackknife estimates of the mean and SEM of E were 0.71 and 0.073, respectively.
    For V2, the jackknife estimates of the mean and SEM of E were 0.25 and 0.064
  expected:
  - quantity: jackknife mean of E, V1
    value: 0.71
    tolerance: 0.073
  - quantity: jackknife SEM of E, V1
    value: 0.073
    tolerance: 0.0073
  - quantity: jackknife mean of E, V2
    value: 0.25
    tolerance: 0.064
  - quantity: jackknife SEM of E, V2
    value: 0.064
    tolerance: 0.0064
  criterion: The STRF of each neuron is estimated for 10 jackknives of the training set and E is
    calculated for each (Methods, Boosting). The tolerance of each mean is the paper's own SEM. How
    the values are combined is open. The readings are (a) E averaged over the neurons of an area for
    each jackknife, then the jackknife mean and SEM over the ten averages; (b) the mean and jackknife
    SEM per neuron, then averaged over neurons; (c) as (a) with the median over neurons. P1 to P4 and
    P6 apply. Reproduced when all four values are within tolerance under one reading; partially
    reproduced when the two means are.
- id: table1-bwt-predicts-best
  statement: The rectified BWT model predicts V1 and V2 responses as well as or better than nine
    alternative STRF models that differ in spatial structure, output nonlinearity or contrast gain
    control.
  source: Table 1, column "Proportion of explainable variance accounted for", and its legend
  quote: In all cases, the predictions of the rectified BWT model are similar or better than those of
    the alternative models.
  expected:
  - quantity: explainable variance, BWT + center-surround, V1
    value: 0.40
    tolerance: 0.04
  - quantity: explainable variance, BWT + center-surround, V2
    value: 0.31
    tolerance: 0.031
  - quantity: explainable variance, rectified difference-of-Gaussians, V1
    value: 0.25
    tolerance: 0.025
  - quantity: explainable variance, rectified difference-of-Gaussians, V2
    value: 0.20
    tolerance: 0.02
  - quantity: explainable variance, rectified pixels, V1
    value: 0.21
    tolerance: 0.021
  - quantity: explainable variance, rectified pixels, V2
    value: 0.17
    tolerance: 0.017
  - quantity: explainable variance, rectified with positive threshold, V1
    value: 0.39
    tolerance: 0.039
  - quantity: explainable variance, rectified with positive threshold, V2
    value: 0.30
    tolerance: 0.03
  - quantity: explainable variance, half-squaring, V1
    value: 0.17
    tolerance: 0.017
  - quantity: explainable variance, half-squaring, V2
    value: 0.10
    tolerance: 0.01
  - quantity: explainable variance, logistic, V1
    value: 0.39
    tolerance: 0.039
  - quantity: explainable variance, logistic, V2
    value: 0.30
    tolerance: 0.03
  - quantity: explainable variance, contrast filter, V1
    value: 0.40
    tolerance: 0.04
  - quantity: explainable variance, contrast filter, V2
    value: 0.29
    tolerance: 0.029
  - quantity: explainable variance, contrast normalized, V1
    value: 0.31
    tolerance: 0.031
  - quantity: explainable variance, contrast normalized, V2
    value: 0.24
    tolerance: 0.024
  criterion: Each model is defined in Methods, Alternative STRF models, fit as the standard STRF is,
    and scored as in strf-prediction-accuracy; the linear model has its own claim,
    table1-linear-model. "Similar" is not defined; by the paper's own table it covers the
    center-surround model at 0.31 against 0.30 in V2, so an alternative counts as better only when
    it exceeds the rectified BWT by more than the 10% tolerance. Reproduced when no alternative is
    better in either area; partially reproduced when that holds in one area. The number of table
    values within tolerance is reported beside this, and does not decide it. Open are the filter
    sizes of the center-surround models at each scale (Methods give a two pixel center and an eight
    pixel surround for the difference-of-Gaussians, three scales without sizes for the other) and the
    fitting of the logistic slope; the simplest choice is a stated assumption.
- id: table1-linear-model
  statement: A linear model, the BWT without rectification, predicts responses very poorly in both
    areas (0.11 in V1, 0.09 in V2) and is the only model that shows no significant difference in
    excitation index between V1 and V2.
  source: Table 1, row 7; Results, Increased suppression in V2 relative to V1 does not result from an
    inappropriate choice of output nonlinearity, paragraph 2
  quote: This model is notable because it fits the data extremely poorly in both V1 and V2. ...
    Furthermore, the differences in excitation index between V1 and V2 are not significant for this
    model.
  statistics:
  - about: excitation index, V1 against V2, linear model
    test: Kruskal-Wallis one-way ANOVA
    statistic: df = 141
    p: 0.52
    n: 46 V1 and 96 V2 neurons
  expected:
  - quantity: explainable variance, linear model, V1
    value: 0.11
    tolerance: 0.011
  - quantity: explainable variance, linear model, V2
    value: 0.09
    tolerance: 0.009
  - quantity: median E, linear model, V1
    value: -0.07
    tolerance: 0.073
  - quantity: median E, linear model, V2
    value: 0.01
    tolerance: 0.064
  criterion: The model is the full set of BWT filters without rectification (Methods, Alternative STRF
    models), fit and scored as the standard STRF, with E from its positive and negative weights. The
    part on E is an absence, judged on the paper's Kruskal-Wallis test at p < 0.05 (Table 1 legend).
    Reproduced when that test is not significant and the linear model accounts for less explainable
    variance than the rectified BWT, and than every other model fitted, in both areas (Discussion,
    Effect of model structure, "by far the worst predictions"); partially reproduced when one of the
    two parts holds. Agreement with the expected values is reported beside this.
- id: fig4-two-clusters
  statement: Hierarchical clustering of the STRFs of the 46 V1 and 96 V2 neurons, described
    independently of their basic tuning, divides them into two significantly separated major clusters,
    A and B.
  source: Figure 4; Results, The V2 population is heterogeneous
  quote: Neurons in the combined sample are divided into two significantly separated major clusters
  statistics:
  - about: separation of clusters A and B
    test: randomization test, 1000 reshuffles
    p: 0.001
    p_relation: "<"
    n: 46 V1 and 96 V2 neurons
  criterion: From Methods, Cluster analysis, and the Figure 3 legend. For each standard STRF, t' is the
    peak latency, from the SD of the STRF (read as the lag at which the SD over wavelets is largest);
    lags from 0 to t' + 16.7 ms are transient and those from t' + 33.3 ms sustained. The weights are
    summed in 25 classes, which are sign (2) by orientation relative to the primary wavelet (on,
    off/45, cross/90) by location (CRF, nCRF) by transient or sustained, and the primary wavelet
    alone. Each vector is scaled to length 1, Euclidean distances are taken, and Ward linkage is
    applied. The 25-dimensional vectors are reshuffled 1000 times, the clustering repeated and the
    maximum cluster separation compared with the observed one. Reproduced when p < 0.001 for the
    top division; partially reproduced when p is below the 0.01 criterion marked in Figure 4 only.
    Open are (1) the reshuffle, with the readings (a) each of the 25 dimensions permuted over neurons
    on its own and (b) the 25 values permuted within each neuron; (2) the primary wavelet, which is
    "the strongest BWT coefficient" in the Methods and "the strongest excitatory wavelet" in the
    Figure 3 legend, both to be run, the second preferred as the 25 classes are described with it;
    (3) the location of a wavelet, given only for Figure 6f as the central square at scale level 2,
    so that finer wavelets inside that square are in the CRF, and the coarsest ones, which cover the
    whole region, are read as (a) CRF or (b) nCRF; (4) whether the primary wavelet is one rectified
    channel or its four phases, both to be run. P1 to P5 apply.
- id: fig4-area-distribution
  statement: V1 neurons fall mostly in cluster A (36 of 46, 78%), while V2 neurons are split about
    evenly between the clusters (41 of 96, 43%, in cluster A and 55, 57%, in cluster B); the
    distributions differ significantly. About half of V2 is thus similar to V1 and half is distinct.
  source: Figure 4; Results, The V2 population is heterogeneous
  quote: V1 neurons (white rectangles) tend to fall in cluster A (36 of 46; 78%), whereas V2 neurons
    (black rectangles) are evenly distributed between the two clusters (41 of 96; 43% in cluster A,
    remainder in cluster B). The difference in the distribution of V1 and V2 neurons across the two
    clusters is significant
  statistics:
  - test: chi-square test
    statistic: chi2 = 15.19, df = 1
    p: 9.6e-5
    n: 139 as printed; the sample is 142 neurons
  expected:
  - quantity: V1 neurons in cluster A
    value: 78
    tolerance: 7.8
    unit: "%"
  - quantity: V2 neurons in cluster A
    value: 43
    tolerance: 4.3
    unit: "%"
  - quantity: chi-square of area by cluster
    value: 15.19
    tolerance: 1.519
  depends_on:
  - fig4-two-clusters
  criterion: The two top clusters of fig4-two-clusters, A being the one with the larger share of the V1
    neurons. A chi-square test (df = 1) on the 2 by 2 table of area and cluster. Reproduced when both
    percentages are within tolerance and the test has p < 0.05 with V1 more often in A; partially
    reproduced when only the test holds. The paper does not say whether a continuity correction was
    used, nor why n is 139. Its own counts give 15.84 without the correction and 14.44 with it, both
    within the tolerance of the printed 15.19, so both are shown.
- id: fig4-subclusters
  statement: Each major cluster has two significant subclusters, A1 and A2, and B1 and B2.
  source: Figure 4 legend
  quote: Cluster A has two significant subclusters, A1 and A2 ( p = 0.043; randomization test). ...
    Cluster B also has two significant ( p < 0.001; randomization test) subclusters.
  statistics:
  - about: subclusters A1 and A2
    test: randomization test
    p: 0.043
  - about: subclusters B1 and B2
    test: randomization test
    p: 0.001
    p_relation: "<"
  depends_on:
  - fig4-two-clusters
  criterion: '"The same procedure" as for the top division (Methods, Cluster analysis, last paragraph),
    1000 reshuffles, applied to the next division within A and within B. Reproduced when both have p <
    0.05, the level at which the paper calls p = 0.043 significant; partially reproduced when one
    has. Which vectors are reshuffled is open. The readings are (a) those of the cluster being
    divided only and (b) the complete sample, with the separation at the same level of the tree
    compared. The readings of fig4-two-clusters apply.'
- id: fig7-suppression-by-subcluster
  statement: Neurons of subclusters A1 and A2 show very little suppressive tuning, those of B1 and B2
    show strong suppressive tuning, and suppression is strongest in B2.
  source: Figure 7
  quote: Neurons in subclusters A1 and A2 are dominated by tuning at 0° (i.e., parallel to the strongest
    excitatory wavelet in their STRFs) and show very little suppressive tuning. ... but they also
    have strong suppressive tuning. Suppression is strongest in subcluster B2.
  depends_on:
  - fig4-two-clusters
  - fig4-subclusters
  criterion: Per neuron, the positive and the negative weights are summed separately at 0, 45 and 90
    degrees from the strongest excitatory wavelet, then averaged over the neurons of each subcluster,
    with the SEM (Figure 7 legend). The paper gives no test and no numbers in the text, so the order
    of the means is judged. B2 is the subcluster of B with the stronger suppression by definition, so
    its rank among all four is what is tested. Reproduced when the mean summed suppression, over the
    three orientations, is larger in B1 and in B2 than in A1 and in A2, and largest in B2. Partially
    reproduced when it is larger in B than in A but one subcluster breaks the order. Whether the sums
    are normalized per neuron is open. The readings are (a) raw weights and (b) the STRF vector of
    length 1 used for clustering. P6 applies.
- id: fig7-excitation-similar
  statement: The excitatory orientation tuning of the strongly suppressed neurons (subclusters B1 and
    B2) is similar to that of A1 and A2, dominated by the orientation of the strongest excitatory
    wavelet; the clusters differ in suppression.
  source: Figure 7
  quote: Neurons in subclusters B1 and B2 have excitatory tuning similar to those in subclusters A1 and
    A2
  depends_on:
  - fig4-two-clusters
  - fig4-subclusters
  criterion: The mean excitatory sums of fig7-suppression-by-subcluster at 0, 45 and 90 degrees. The
    paper gives no test of similarity. Its own description is judged, that tuning is dominated by 0
    degrees. Reproduced when the excitatory mean is largest at 0 degrees in all four subclusters;
    partially reproduced when it is in three. The share of excitation at 0 degrees is reported for
    each subcluster with its SEM. That this is what "similar" means is an assumption. The strongest
    excitatory wavelet adds to the 0 degree sum by construction, so the result without it is shown
    as a variant.
- id: fig4-a2-broad-orientation
  statement: Neurons of subcluster A1 have conventional excitatory tuning with little suppression,
    while those of subcluster A2 are weakly (broadly) tuned for orientation.
  source: Figure 4 legend; Results, Spatial tuning of one-half of V2 neurons is similar to that found in
    V1, paragraph 2
  quote: Neurons in subcluster A1 have conventional excitatory tuning and minimal suppressive tuning,
    whereas neurons in subcluster A2 are weakly tuned for orientation.
  depends_on:
  - fig4-two-clusters
  - fig4-subclusters
  criterion: Uses the excitatory sums of Figure 7 at 0, 45 and 90 degrees. The paper gives no index of
    tuning strength and no test, and A1 and A2 have no other definition, so A2 is the subcluster of
    A with the weaker orientation tuning and only the size of the difference can be tested. Tuning
    strength is read as (a) the share of excitation at 0 degrees or (b) the 0 degree sum minus the 90
    degree sum over their total. Reproduced when the two subclusters differ in it by a
    Kruskal-Wallis one-way ANOVA (the paper's test for its other index, E) at p < 0.05. The test is
    an assumption.
- id: fig6ab-excitation-index
  statement: Suppressive tuning is stronger in V2 than in V1; the median excitation index is 0.73 in V1
    and 0.28 in V2, a significant difference.
  source: Figure 6, a and b; Results, One-half of V2 neurons are distinguished by strong suppression,
    paragraph 2; Table 1, row 1
  quote: The median excitation index of the V1 sample ( Fig. 6 a , 0.73) is significantly higher than the
    median of the V2 sample ( Fig. 6 b , 0.28)
  statistics:
  - test: Kruskal-Wallis one-way ANOVA
    statistic: df = 141
    p: 0.0042
    n: 46 V1 and 96 V2 neurons
  expected:
  - quantity: median E, V1
    value: 0.73
    tolerance: 0.073
  - quantity: median E, V2
    value: 0.28
    tolerance: 0.064
  criterion: E per neuron from the standard STRF, as defined in the opening comment from the Figure 6
    legend. The tolerances are the paper's jackknife SEMs of E. A Kruskal-Wallis one-way ANOVA of E by
    area. Reproduced when both medians are within tolerance and the test has p < 0.05 with V1 higher;
    partially reproduced when the test holds and a median is outside. P1 to P6 apply.
- id: fig6bc-bimodal
  statement: The distribution of the excitation index is significantly non-unimodal in V2 and in the
    combined V1 and V2 sample, which the paper takes as two distinct groups of neurons in V2.
  source: Figure 6, b and c; Results, One-half of V2 neurons are distinguished by strong suppression,
    paragraph 3
  quote: The overall V1–V2 distribution is significantly non-unimodal at p = 0.005, and the V2
    distribution is significantly non-unimodal at p = 0.002.
  statistics:
  - about: V1 and V2 combined
    test: Hartigan's dip test, 1000 bootstraps
    p: 0.005
    n: 46 V1 and 96 V2 neurons
  - about: V2
    test: Hartigan's dip test, 1000 bootstraps
    p: 0.002
    n: 96 V2 neurons
  criterion: Hartigan's dip test with 1000 bootstraps on E (Figure 6 legend), for V2 and for the
    combined sample. Reproduced when both have p < 0.05; partially reproduced when one has. The
    bootstrap null is not named; the uniform distribution is the standard choice for this test.
- id: fig6a-v1-unimodal
  statement: The distribution of the excitation index in V1 is not significantly non-unimodal, so that V1
    is relatively homogeneous.
  source: Figure 6a; Results, One-half of V2 neurons are distinguished by strong suppression, paragraph 3
  quote: The V1 distribution is not significantly non-unimodal ( p = 0.70). ... V1, however, is
    relatively homogeneous.
  statistics:
  - test: Hartigan's dip test, 1000 bootstraps
    p: 0.7
    n: 46 V1 neurons
  criterion: A claim of absence, judged on the paper's test, Hartigan's dip test with 1000 bootstraps on
    E of the V1 neurons, at p < 0.05. Reproduced when it is not significant and not reproduced when it
    is. The dip statistic is reported.
- id: fig6c-cluster-b-more-suppressed
  statement: Neurons of cluster B have significantly stronger tuned suppression (lower excitation index)
    than those of cluster A.
  source: Figure 6c
  quote: Cluster B (pink, orange) contains neurons with significantly stronger tuned suppression than
    cluster A
  statistics:
  - test: Welch's t test
    statistic: df = 121
    p: 0.001
    p_relation: "<"
    n: 77 neurons in cluster A and 65 in cluster B
  depends_on:
  - fig4-two-clusters
  criterion: Welch's t test on E between all neurons of cluster A and all of cluster B (Figure 6c
    legend). Reproduced when p < 0.001 with E lower in B; partially reproduced when p is between 0.001
    and 0.05 with E lower in B. The paper prints p as far below 0.001.
- id: fig6de-no-animal-difference
  statement: The excitation index does not differ significantly between animals, in V1 or in V2.
  source: Figure 6, d and e
  quote: No significant differences in the excitation index were found for different animals in this
    study.
  criterion: A claim of absence. The paper names no test here. The Kruskal-Wallis one-way ANOVA at p <
    0.05, its test for every other comparison of E between groups of neurons, is used, by animal and
    for each area apart as the two panels are. Reproduced when neither area shows a difference;
    partially reproduced when one does. The choice of test is an assumption. The medians per animal
    are reported.
- id: fig6f-suppression-in-crf
  statement: For most V2 neurons the suppressive weights lie mainly inside the classical receptive field,
    so the suppression is not surround suppression.
  source: Figure 6f; Results, Suppression in V2 is tuned, paragraph 5
  quote: For most V2 neurons, the suppressive coefficients are mainly found in the CRF (values >0). This
    indicates that the tuned suppression we observe in V2 cannot accurately be described as surround
    suppression.
  criterion: For each V2 neuron, C = (sum h_CRF - sum h_nCRF) / (sum h_CRF + sum h_nCRF) over the
    suppressive weights, the CRF being the central square of the STRF at scale level 2 and the nCRF the
    surrounding squares (Figure 6 legend). Reproduced when C > 0 in more than half of the V2 neurons
    that have suppressive weights. Which scales enter is open. The readings are (a) the wavelets of
    scale level 2 only; (b) levels 2 and 3, a level 3 wavelet being in the CRF when it lies in the
    central square; (c) as (b) with the coarsest wavelets counted in the CRF. P1, P5 and P6 apply.
- id: fig5a-v1-example
  statement: A typical V1 neuron (cluster A) has one strong excitatory wavelet channel inside the CRF,
    vertical, of medium spatial frequency and phase-invariant, with weak suppression at the orthogonal
    orientation.
  source: Figure 5a; Results, Spatial tuning of one-half of V2 neurons is similar to that found in V1,
    paragraph 1
  quote: The strongest excitatory wavelet channel (i.e., channel that is positively weighted) in this STRF
    (left-hand panel, top) is vertical, medium spatial frequency, phase-invariant, and located within
    the CRF. The STRF also contains suppressive low-frequency horizontal channels within the CRF
  depends_on:
  - fig4-two-clusters
  - fig4-subclusters
  criterion: One example cell, which the text does not identify by name; its E is marked in Figure 6a, not
    in the text. If the cell cannot be identified, the claim can only be judged as existence. Reproduced
    when a V1 neuron of subcluster A1 has, at its peak latency, its strongest excitatory wavelet vertical,
    at the middle scale and in the central square, positive weights at all four phases, and suppressive
    weights that are strongest at the horizontal orientation and smaller in sum than the excitatory ones.
- id: cluster-a-single-channel
  statement: Most neurons of cluster A are dominated by a single excitatory wavelet channel, with weak
    suppression at 90 degrees to the primary excitatory orientation (subcluster A1).
  source: Results, Spatial tuning of one-half of V2 neurons is similar to that found in V1, paragraph 2
  quote: The STRFs of most of these neurons are dominated by a single excitatory wavelet channel, and they
    show weak suppression at 90° to the primary excitatory orientation (subcluster A1).
  depends_on:
  - fig4-two-clusters
  - fig4-subclusters
  criterion: A wavelet channel is the group of rectified wavelets of one orientation, frequency and position
    over phases (Results, Wavelet STRFs, paragraph 2). The paper defines neither "dominated" nor "weak".
    Dominated is read as (a) the strongest channel holds more than half of the excitatory weight or (b)
    its weight is more than twice that of the next. Weak suppression is read as summed suppression below
    summed excitation (E > 0), and its orientation as the relative orientation with the largest
    suppressive sum. Reproduced when more than half of the neurons of cluster A are dominated by one
    channel and the mean suppression of A1 is largest at 90 degrees; partially reproduced when one part
    holds. These readings are assumptions.
- id: fig5b-v2-example
  statement: A typical strongly suppressed V2 neuron (cluster B, subcluster B2) has simple excitatory
    tuning like that of V1, vertical, of medium spatial frequency and within the CRF, together with several
    strong suppressive channels at diverse orientations and spatial frequencies, inside and outside the
    CRF.
  source: Figure 5b; Results, One-half of V2 neurons are distinguished by strong suppression, paragraph 1
  quote: However, the STRF of this cluster B neuron also contains several strong suppressive channels at
    diverse orientations and spatial frequencies, both within and outside the CRF
  depends_on:
  - fig4-two-clusters
  - fig4-subclusters
  criterion: One example cell, which the text does not identify by name; its E is marked in Figure 6b, not
    in the text. If the cell cannot be identified, the claim can only be judged as existence. Reproduced
    when a V2 neuron of subcluster B2 has, at its peak latency, its strongest excitatory wavelet vertical,
    at the middle scale and in the central square, and suppressive channels at two or more orientations,
    at two or more scales, and both inside and outside the central square.
- id: cluster-b-few-excitatory-many-suppressive
  statement: Most neurons of cluster B have excitatory tuning dominated by a small number of wavelet
    channels and strong suppressive tuning from a larger number of channels.
  source: Results, One-half of V2 neurons are distinguished by strong suppression, paragraph 1
  quote: Most of the neurons in cluster B have a similar pattern of excitatory and suppressive structure ...
    their excitatory tuning is dominated by a small number of wavelet channels and is accompanied by strong
    suppressive tuning from a larger number of wavelet channels.
  depends_on:
  - fig4-two-clusters
  criterion: Per neuron of cluster B, the number of suppressive and of excitatory wavelet channels, a
    channel being the wavelets of one orientation, frequency and position over phases (Results, Wavelet
    STRFs, paragraph 2). Reproduced when suppressive channels outnumber excitatory ones in more than half of
    the neurons. How a channel is counted is open. The readings are (a) every channel whose summed weight
    of that sign is not zero, as boosting gives sparse weights (Methods, Boosting), and (b) the
    smallest number of channels that holds half of the summed weight of that sign.
- id: suppression-diverse
  statement: The pattern of suppression across the strongly suppressed V2 neurons is diverse, even after
    normalizing for the primary excitatory orientation.
  source: Results, Suppressive tuning in V2 confers selectivity for higher-order image structure, paragraph 6
  quote: The pattern of suppression observed across the entire sample of strongly suppressed V2 neurons is
    diverse, even after normalizing for the primary excitatory orientation.
  depends_on:
  - fig4-two-clusters
  criterion: The paper gives no measure, figure or test for this. What it allows is a description, the
    suppressive weights of each V2 neuron of cluster B at 0, 45 and 90 degrees from its primary
    orientation, inside and outside the CRF (the classes of Methods, Cluster analysis). Diverse is read as
    (a) no single one of these six classes is the strongest suppressive class in more than half of the
    neurons, or (b) the mean pairwise distance between the neurons' suppressive class vectors, scaled to
    length 1, is larger than that between their excitatory ones. Both are assumptions.
- id: table1-spatial-structure
  statement: The stronger suppression in V2 does not depend on the spatial structure of the model's filters;
    with center-surround filters added, with difference-of-Gaussians or with single pixels, the excitation
    index is still significantly higher in V1 than in V2.
  source: Table 1, rows 2 to 4; Results, Increased suppression in V2 relative to V1 is not a modeling
    artifact, paragraph 3
  quote: The values of excitation index in V1 and V2 vary somewhat from model to model. However, in all
    cases, there is a significant difference in excitation index between V1 and V2
  statistics:
  - about: BWT + center-surround, V1 against V2
    test: Kruskal-Wallis one-way ANOVA
    statistic: df = 141
    p: 0.014
  - about: rectified difference-of-Gaussians, V1 against V2
    test: Kruskal-Wallis one-way ANOVA
    statistic: df = 141
    p: 1.0e-5
  - about: rectified pixels, V1 against V2
    test: Kruskal-Wallis one-way ANOVA
    statistic: df = 141
    p: 0.0001
  expected:
  - quantity: median E, BWT + center-surround, V1
    value: 0.75
    tolerance: 0.073
  - quantity: median E, BWT + center-surround, V2
    value: 0.32
    tolerance: 0.064
  - quantity: median E, rectified difference-of-Gaussians, V1
    value: 0.47
    tolerance: 0.073
  - quantity: median E, rectified difference-of-Gaussians, V2
    value: 0.18
    tolerance: 0.064
  - quantity: median E, rectified pixels, V1
    value: 0.48
    tolerance: 0.073
  - quantity: median E, rectified pixels, V2
    value: 0.07
    tolerance: 0.064
  criterion: The three models of Methods, Alternative STRF models, fit as the standard STRF, with E as in
    fig6ab-excitation-index and a Kruskal-Wallis one-way ANOVA by area for each. Reproduced when all three
    have p < 0.05 with V1 higher; partially reproduced when one or two have. The threshold is that of the
    Table 1 legend; the text says p < 0.01 for these models, but the table prints p = 0.014 for the first.
    Agreement with the expected medians is reported beside this. The open filter sizes are named in
    table1-bwt-predicts-best.
- id: table1-output-nonlinearity
  statement: The stronger suppression in V2 does not depend on the choice of output nonlinearity; with a
    positive threshold or with half-squaring, the excitation index is still significantly higher in V1 than
    in V2.
  source: Table 1, rows 5 and 6; Results, Increased suppression in V2 relative to V1 does not result from an
    inappropriate choice of output nonlinearity, paragraph 2
  quote: The values of excitation index in V1 and V2 are similar to those for the rectified BWT model, and in
    all cases, there is a significant difference in excitation index between V1 and V2
  statistics:
  - about: rectified with positive threshold, V1 against V2
    test: Kruskal-Wallis one-way ANOVA
    statistic: df = 141
    p: 0.0001
  - about: half-squaring, V1 against V2
    test: Kruskal-Wallis one-way ANOVA
    statistic: df = 141
    p: 0.039
  expected:
  - quantity: median E, rectified with positive threshold, V1
    value: 0.81
    tolerance: 0.073
  - quantity: median E, rectified with positive threshold, V2
    value: 0.30
    tolerance: 0.064
  - quantity: median E, half-squaring, V1
    value: 0.91
    tolerance: 0.073
  - quantity: median E, half-squaring, V2
    value: 0.47
    tolerance: 0.064
  criterion: The two models of Methods, Alternative STRF models (threshold at each filter's mean response to
    the entire image set; half-squared filter outputs), fit as the standard STRF, with a Kruskal-Wallis
    one-way ANOVA of E by area for each. Reproduced when both have p < 0.05 with V1 higher; partially
    reproduced when one has. Agreement with the expected medians is reported beside this. Whether the
    threshold is the mean of the filter's response before or after rectification is open. The readings
    are (a) after, as the Methods name the rectified responses first, and (b) before.
- id: table1-logistic-threshold
  statement: The stronger suppression in V2 does not merely reflect a higher response threshold; a logistic
    model that fits a variable soft threshold gives similar predictions and a similar difference in
    excitation index between V1 and V2.
  source: Table 1, row 8; Results, Suppression in V2 is tuned, paragraph 3
  quote: the logistic model produces similar STRFs to the rectified BWT model, provides similar predictions (
    r = 0.39 in V1; r = 0.30 in V2) ( Table 1 , row 8), and results in similar differences in excitation
    index between V1 and V2
  statistics:
  - about: excitation index, V1 against V2, logistic model
    test: Kruskal-Wallis one-way ANOVA
    statistic: df = 141
    p: 0.001
  expected:
  - quantity: median E, logistic, V1
    value: 0.50
    tolerance: 0.073
  - quantity: median E, logistic, V2
    value: 0.15
    tolerance: 0.064
  criterion: The rectified BWT model fit by logistic in place of linear regression (Methods, Alternative
    STRF models). Reproduced when a Kruskal-Wallis one-way ANOVA of E by area has p < 0.05 with V1 higher
    and the model's explainable variance is no more than 10% above that of the rectified BWT in either area
    (the paper's argument is that a threshold effect would make the logistic model predict better);
    partially reproduced when only the test holds. Agreement with the expected medians is reported beside
    this. How the logistic model was boosted (its loss, and the scale and offset of the sigmoid) is not
    given. The readings are (a) boosting on the logistic loss and (b) the mean-square-error loss through a
    sigmoid with fitted scale and offset.
- id: table1-contrast-normalization
  statement: The stronger suppression in V2 does not merely reflect stronger contrast normalization; adding a
    contrast filter or normalizing image contrast does not improve predictions, and reduces but does not
    remove the difference in excitation index between V1 and V2.
  source: Table 1, rows 9 and 10; Results, Suppression in V2 is tuned, paragraph 4
  quote: In both cases, the difference in excitation index does decrease ... However, both models continue to
    show a significant difference in excitation index between V1 and V2 at p < 0.05
  statistics:
  - about: contrast filter model, V1 against V2
    test: Kruskal-Wallis one-way ANOVA
    statistic: df = 141
    p: 0.009
  - about: contrast normalized model, V1 against V2
    test: Kruskal-Wallis one-way ANOVA
    statistic: df = 141
    p: 0.049
  expected:
  - quantity: median E, contrast filter, V1
    value: 0.58
    tolerance: 0.073
  - quantity: median E, contrast filter, V2
    value: 0.28
    tolerance: 0.064
  - quantity: median E, contrast normalized, V1
    value: 0.63
    tolerance: 0.073
  - quantity: median E, contrast normalized, V2
    value: 0.38
    tolerance: 0.064
  criterion: The two models of Methods, Alternative STRF models (one extra filter equal to the SD of each
    image's pixels, without output nonlinearity; each image contrast-normalized before the BWT). Reproduced
    when, for both, a Kruskal-Wallis one-way ANOVA of E by area has p < 0.05 with V1 higher, and the
    difference of the median E is smaller than for the rectified BWT; partially reproduced when the tests
    hold but a difference does not decrease, or when one model meets both. Agreement with the expected
    medians is reported beside this. Open are (1) whether the weight of the contrast filter counts in E,
    with the readings (a) no, as E sums the weights "assigned to the wavelets" (Figure 6 legend), and (b)
    yes; (2) the normalization, read as the image minus its mean divided by the SD of its pixels, the
    measure of contrast the paper uses for the other model.
- id: fig8a-no-strength-bias
  statement: V2 neurons tend to have stronger negative weights than V1 neurons whatever the overall strength
    of the weights, so the difference between the areas is not an artifact of overall coefficient strength.
  source: Figure 8a; Results, Increased suppression in V2 relative to V1 is not a modeling artifact, last two
    paragraphs
  quote: V2 neurons (filled circles) tend to have stronger negative coefficients than V1 neurons (open
    circles), regardless of the overall strength of the coefficients.
  criterion: The log of the summed negative weights (absolute value) against the log of the summed positive
    weights of each standard STRF (Figure 8 legend). The paper shows a scattergram without a test. The
    readings are (a) a linear regression of the first on the second with a term for area, whose term is
    positive for V2 at p < 0.05, and (b) neurons split at the median of the total weight, V2 having the
    lower median E in both halves ("distributed across the range of possible values"). Reproduced when the
    readings hold. Both are assumptions, as the paper names no test. Neurons without negative weights have
    no log and are counted apart.
- id: fig8b-no-fit-quality-bias
  statement: The excitation index has no strong relationship with the quality of the fit, measured by the
    prediction correlation coefficient.
  source: Figure 8b; Results, Increased suppression in V2 relative to V1 is not a modeling artifact, last
    paragraph
  quote: In fact, we find that there is no strong relationship, indicating that the difference between
    excitation index in V1 and V2 is not merely an artifact of fit quality.
  criterion: E against the prediction correlation coefficient (Pearson's r between predicted and actual
    response, Figure 8 legend) over all V1 and V2 neurons. A claim of absence for which the paper names no
    test, measure or threshold. The readings are (a) no "systematic relationship" (Results), a
    correlation between the two that is not significant at p < 0.05, and (b) no "strong relationship"
    (legend), a correlation whose square is below 0.5, so that fit quality explains less than half of
    the variance of E. The outcome rests on an assumption, and the correlation is reported either way,
    for all neurons and for each area. The validation data have the readings of strf-prediction-accuracy.
- id: fig9-suppression-increases-selectivity
  statement: Suppressive tuning increases stimulus selectivity; a strongly suppressed V2 neuron is predicted
    to respond strongly to a smaller proportion of natural images, and not at all to more of them, than a
    weakly suppressed V1 neuron.
  source: Figure 9; Results, Suppressive tuning in V2 confers selectivity for higher-order image structure,
    paragraphs 2, 3 and 5
  quote: The maps shown in Figure 9 suggest that many more stimuli are likely to elicit a strong response from
    the weakly suppressed V1 neuron than from the strongly suppressed V2 neuron
  depends_on:
  - fig4-two-clusters
  criterion: Each standard STRF is split into an excitatory and a suppressive hyperchannel, both filter a
    large set of natural images, and the predicted response is the excitatory minus the suppressive
    response (Results, same section, paragraphs 1 and 2). The paper used 40,000 images, whose choice it
    does not give; images of the neuron's own stimulus set are used as an assumption. It compares the
    two example cells of Figure 5, which the text does not identify, so the comparison is read as
    (a) the V1 neurons of cluster A against the V2 neurons of cluster B, and (b) the two cells if they
    can be identified. The bounds of the "strong" and "no response" regions are not given. No response
    is read as a predicted response of zero or less, and strong as more than half of the neuron's
    maximum predicted response over the images. Reproduced when the median fraction of strong images is
    lower, and that of no-response images higher, in the strongly suppressed neurons; partially
    reproduced when one holds. The lag is open, the readings being the peak latency (Figure 5 legend)
    and the sum over lags.
- id: fig9b-suppressive-channel-twice
  statement: The suppressive hyperchannel of the example strongly suppressed V2 neuron is about twice as
    strong as that of the example V1 neuron, both neurons being excited by vertical and suppressed by
    horizontal structure.
  source: Figure 9; Results, Suppressive tuning in V2 confers selectivity for higher-order image structure,
    paragraph 3
  quote: the excitatory hyperchannel of this neuron is tuned for vertical structure and the suppressive
    hyperchannel is tuned for horizontal structure. However, the suppressive hyperchannel is approximately
    twice as strong here as in Figure 9 a
  expected:
    quantity: suppressive hyperchannel strength, example V2 neuron over example V1 neuron
    value: 2
    tolerance: 0.2
  criterion: A statement on two example cells that the text does not identify, so it can be judged only if
    the cells can be identified. Strength is not defined. The readings are (a) the range of suppressive
    hyperchannel responses over the images (the y-axis of Figure 9) and (b) the summed suppressive weight.
    Reproduced when one reading is within tolerance and the orientations are as stated.
- id: fig10-frequency-pooling
  statement: Some neurons of cluster B pool information across spatial frequencies at a single orientation,
    often over several octaves, which could support selectivity for illusory contours.
  source: Figure 10; Results, Frequency pooling in V2 may support illusory contour selectivity
  quote: Some of the neurons that we observed in cluster B do appear to pool information across spatial
    frequency at a single orientation ( Fig. 10 ). In the neurons that have this property, frequency
    pooling often spans several octaves.
  depends_on:
  - fig4-two-clusters
  criterion: The paper shows one V2 neuron, whose excitatory STRF is tuned for horizontal at several
    spatial scales, inside and beyond the CRF (Figure 10 legend), and gives neither a count nor a rule.
    Read as existence. Reproduced when at least one V2 neuron of cluster B has excitatory weights at two
    or more of the three scales at one orientation, that orientation being the one with the largest
    excitatory sum at each of those scales, and both inside and beyond the CRF. One step of scale is a
    factor of three in frequency, 1.6 octaves, so "several octaves" needs all three scales; the number of
    neurons that meet the rule with two and with three scales is reported. The rule is an assumption.
EOF
python tools/claims_check.py claims/willmore-2010.yaml paper/10.1523-jneurosci.4099-09.2010.txt
grep -nP '—|–|\brather\b' claims/willmore-2010.yaml
python - <<'E'
import yaml
d=yaml.safe_load(open('claims/willmore-2010.yaml'))['claims']
for k in('quote','statistics','criterion','expected'):print(k,sum(k in c for c in d))
ids={c['id'] for c in d};print([x for c in d for x in c.get('depends_on',[]) if x not in ids])
from scipy.stats import chi2_contingency as f
print([f([[36,10],[41,55]],correction=b)[:2] for b in(0,1)])
E
git status --short claims
```

Result: not kept, because it reads the paper's text.

**Agent**

The file passes the quote checker with no problems. I'm now checking the chi-square values I worked out by hand, and adding a missing verdict rule to one criterion.

**Agent calls Bash**

```bash
python - <<'E'
p='claims/willmore-2010.yaml'
s=open(p).read()
a="    length 1, is larger than that between their excitatory ones. Both are assumptions.\n"
assert s.count(a)==1
s=s.replace(a,"    length 1, is larger than that between their excitatory ones. Reproduced when both readings hold;\n    when they disagree the author adopts one or blocks the claim (protocol, step 3). Both are assumptions.\n")
open(p,'w').write(s)
A,B,C,D=36,10,41,55;n=142;m=46*96*77*65
print((A*D-B*C)**2*n/m,(abs(A*D-B*C)-n/2)**2*n/m)
E
python tools/claims_check.py claims/willmore-2010.yaml paper/10.1523-jneurosci.4099-09.2010.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/willmore-2010.yaml` with 33 claims, and `tools/claims_check.py` reports 0 problems. A second reader has not checked it yet.

**Text read**
- I read the version of record (the PubMed Central page as text): main text, Methods, legends and Table 1. It cites no supplement and links no code.
- I read the data set description only to see what the data set holds.

**Counts**

| Item | Claims |
|---|---|
| Quote | 33 |
| Statistics | 14 (20 p-values) |
| Expected values | 12 |
| Criterion | 33 |

**Missing from the paper text**
- **Figures:** no PDF was supplied, so I saw no figures.
- **Equations:** all displayed equations are missing, including the definition of the excitation index E (Figure 6 inset). I reconstructed E from its legend ("contrast ratio" of summed weights) and the form of index C. A second reader should check it against the PDF.
- **Example cells:** the text does not name the cells in Figures 5 and 9, so three claims about them may only be testable as existence, or not at all. The Figure 9 selectivity claim has a cluster comparison as its main reading.
- **Cited methods:** the explainable-variance formula is only cited (David and Gallant, 2005), and I did not read that paper.

**V1 data:** the description says this data set holds V2 cells and that V1 cells are in CRCNS pvc-4. The paper does not say its 46 V1 neurons are those, and most of the main claims compare V1 with V2.

**Details left open, with readings named in the file**
- **Model fitting:**
  - how images map to the 27 x 27 grid, and the wavelet coefficient without an orientation
  - 10 or 11 time lags
  - how the reserved 10% subsets are formed, and the stopping rule
  - one fit or the jackknife mean, and which lags are summed
- **Prediction score:** mean or median, squared or plain correlation, and which validation data.
- **Clustering:** how vectors are reshuffled, how the primary wavelet is chosen, whether the coarsest wavelets count as inside the receptive field, and how the subcluster test is done.
- **Alternative models:** threshold before or after rectification, how the logistic model was fitted, and whether the contrast weight counts in E. Center-surround filter sizes are also open, but no readings are named; the simplest choice is a stated assumption.
- **No test or measure given:** differences between animals, Figures 7, 8, 9 and 10, subcluster A2 tuning, channel dominance and counts, and the diversity of suppression. These criteria rest on assumptions, marked in most of them.

**Inconsistencies in the paper, noted in the file**
- The Figure 4 chi-square gives n = 139, but the sample is 142. The paper's counts give 15.84, or 14.44 with continuity correction, against the printed 15.19.
- The text says p < 0.01 where Table 1 prints p = 0.014.
- The Table 1 legend says "seven" alternative models, but the table lists nine.
- The text says no spatial model predicts better, but Table 1 gives 0.31 against 0.30 for one in V2.

**Tolerances:** 10% throughout, except median and jackknife-mean E values, which use the paper's jackknife SEMs (0.073 in V1, 0.064 in V2). I carried those over to the alternative models, for which the paper gives none.

## End of run

13 turns, 4 minutes, $1.35 at API prices, result: success.
