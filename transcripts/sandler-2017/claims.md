# sandler-2017 · claims · run 51816136245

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
ls -la paper claims | head -60; wc paper/*; cat tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pcbi.1005624.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pcbi.1005624.supp-pcbi.1005624.s001.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; cat papers/datasets/sandler-2017.yaml; grep -rn -A8 "n410t\|sandler" papers/*.yaml | head -40; ls; pdftotext -v 2>&1 | head -1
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
[... 390 more lines not kept]
```

**Agent calls Bash**

```bash
git log -3 --format='%h %ad %s'; for f in bennett-2024 armstrong-2026; do head -60 claims/$f.yaml; echo ----; done; grep -L "^dataset:" claims/*.yaml | wc -l; ls -t entries | head -3; grep -rl "n410t" queue targets papers summaries 2>/dev/null | head
```

```
732587a1 Fri Dec 25 11:40:39 2026 -0500 Paper match for DRYAD:n410t: matched
# Claims for Bennett, Ouellette, Ramirez et al. (2024), "SHIELD: Skull-shaped hemispheric implants
# enabling large-scale electrophysiology datasets in the mouse brain", Neuron 112, 2869-2885, on
# dandiset 001051.
# Written by an agent (model "claude-opus-5-5", Claude Code in GitHub Actions), 2026-10-22, protocol
# pilot-10 as stated in docs/protocol.md.
#
# Text read: the version of record (PDF supplied by a person, extracted to paper/...txt), main text,
# figure legends, STAR Methods (pages e1 to e8) and the supplemental information (legends of Figures
# S1 to S6). The supplement holds figure legends only; its numbers are quoted from those legends.
#
# Code read: https://github.com/AllenInstitute/SHIELD_Dynamic_Gating_Analysis at commit 3c09a0dc
# (2024-07-22; Zenodo doi:10.5281/zenodo.11494005 per the paper). It holds
#   analysis_notebooks/DynamicGating_ephys_metrics.ipynb (Figures 1C, 4C to 4G, S4A; the list of 87
#     sessions passing ephys QC in cell 26, the counts 25 mice, 87 experiments, 467 insertions),
#   analysis_notebooks/DynamicGating_4hz_analysis.ipynb (Figures 7B to 7F and 8D to 8F),
#   batch_processing/run_4Hz_bursts.py and run_4Hz_analysis.py (alpha-event detection, CCGs, PSTHs,
#     pupil and running around events, random times), analysis_utils.py (event detector, CCG),
#   make_dg_unit_tensor*.py (spike tensors for image flashes and VISp events), run_im115_responses.py
#     (Figure 4G), run_rfs_dg.py (RF metrics via brain_observatory_utilities ReceptiveFieldMapping_VBN),
[... 111 more lines not kept]
```

**Agent calls Bash**

```bash
curl -sL -m 60 "https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.n410t" | python3 -I -c "
import json,sys
d=json.load(sys.stdin)
for k in ('title','abstract','versionNumber','publicationDate','lastModificationDate'): print(k,':',d.get(k))"
python3 - <<'E'
try:
    from scipy.stats import t
    for r2,p in [(.27,.052),(.265,.052),(.27,.063),(.38,.007),(.30,.032),(.39,.005)]:
        print(r2,p,[(n,round(2*t.sf((r2*(n-2)/(1-r2))**.5,n-2),4)) for n in range(11,21)])
except ImportError as e: print(e)
E
```

Result: the fetched text is not kept.

**Agent**

The paper links no code, and the supplement stops short of several details that the main text says it covers. Before writing, I'll check what sample sizes the reported R² and P pairs imply.

**Agent calls Bash**

```bash
python3 - <<'E'
from math import *
def p(r2,n):
    v=n-2; t=sqrt(r2*v/(1-r2)); c=gamma((v+1)/2)/(sqrt(v*pi)*gamma(v/2))
    N=20000; h=t/N; f=lambda x:c*(1+x*x/v)**(-(v+1)/2)
    s=f(0)+f(t)+sum((4 if i%2 else 2)*f(i*h) for i in range(1,N))
    return 1-2*s*h/3
for name,r2,q in [("S3a",.265,.052),("3c",.27,.063),("3d",.38,.007),("4c",.30,.032),("4d",.39,.005)]:
    print(name,r2,q,[(n,round(p(r2,n),3)) for n in range(12,20)])
E
grep -n "github\|osf\|code" -i paper/10.1371-journal.pcbi.1005624.txt | head
```

Result: not kept, because it reads the paper's text.

**Agent**

The implied sample sizes are only about 14 to 18 sessions, so I'll record that as an open point. Now I'll write the claims file.

**Agent calls Bash**

```bash
cat > claims/sandler-2017.yaml <<'EOF'
# Claims for Sandler, Fetterhoff, Hampson et al. (2017), "Cannabinoids disrupt memory encoding by
# functionally isolating hippocampal CA1 from CA3", PLoS Comput Biol, doi:10.1371/journal.pcbi.1005624,
# on DRYAD:n410t (doi:10.5061/dryad.n410t).
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
# protocol as stated in docs/protocol.md.
#
# Text read. The published article as served by Europe PMC (PMC5521875, open access JATS), with main
# text, Methods and legends of Figures 1 to 5 and S1 to S6, and the supplement "Supplementary
# methods" (pcbi.1005624.s001.pdf, 7 pages, called SM below). No PDF of the article was supplied, so
# the figures were not seen. No claim rests on a value read from a figure. The JATS text drops
# equation 1 of the main text; SM equation 3 gives the same model.
#
# Code. The paper links no code, so nothing below is settled by code.
#
# Data the paper used, as it reports them. 6 male Long-Evans rats, 4 to 6 months old, trained on a
# two-lever spatial delayed-nonmatch-to-sample (DNMS) task. Sample phase (left or right lever
# extended, 50% each, and pressed, the sample response), delay of 1 to 30 s with a nosepoke, then
# nonmatch phase (both levers, the opposite one is correct). 80 to 100 trials per daily 1 h session.
# 16 to 25 sessions per rat, "roughly evenly divided between control and THC sessions" (Methods,
# Experimental procedures). THC sessions follow 1 mg/kg i.p. THC by about 10 min; control sessions
# have no injection. Spikes of single units in left and right CA3 and CA1 (two arrays of 2 x 8
# wires), sorted across days in one file per rat, so a neuron keeps its identity over sessions (SM,
# Electrophysiological Monitoring). 189 neurons in all. No separation of principal cells and
# interneurons. The data were used before in references 21 and 22 of the paper (multifractality).
# The archive's description repeats the abstract and names no further contents.
#
# What the paper says is described but is not. The legend of Figure 3 sends the reader to the
# supplement for how reductions "relative to control sessions" were taken; SM does not say.
#
# SHARED METHOD. The criteria cite these blocks by letter. Each part gives its source. "Open" marks a
# detail that neither the paper nor SM fixes, followed by the readings the text allows. The first
# reading is the base. Run the base throughout, then change one open detail at a time from the base;
# the full product of readings is not required.
#
# Block S, statistics (SM, Statistical Analysis). Two samples are compared with the unpaired
#   Mann-Whitney U test "unless otherwise noted"; differences are Hodges-Lehmann shift estimates;
#   ratios are the antilog of the shift estimate of the log-transformed data; proportions are
#   compared with the chi-squared test. Two-sided. The paper states no alpha. It calls P = .052 and
#   P = .063 insignificant and P = .045 significant, so 0.05 is used.
#   Open, what a delta in % means. (1) For a proportion, percentage points, THC minus control, or
#   the relative change of the proportion. (2) For a continuous measure, the scale estimate (ratio)
#   minus 1, or the shift estimate in the measure's own units when that is itself a percentage or a
#   fraction. These are readings of a number, so a match under any of them counts.
#
# Block W, spikes used. "Only spiking activity around the sample phase of the task was used. Spikes
#   from multiple trials were sorted, time-stamped, and concatenated into a discretized binary time
#   series using a 4ms bin" (Methods, Experimental procedures).
#   Open, the window around the sample phase. SM uses activity up to 5 s after sample presentation
#   and a 2 s window around it (SM, Sample-Response Cell Identification). Readings (W1) -1 to +5 s
#   from sample presentation, the span SM's cell identification covers when its 2 s window is
#   centred; (W2) -1 to +1 s, that 2 s window; (W3) -5 to +5 s, symmetric about the presentation.
#
# Block F, sample-presentation cells (SM, Sample-Response Cell Identification; the main text calls
#   them sample-presentation cells). Perievent histogram around sample presentation, smoothed over 51
#   bins. Background mean and variance from 3.5 to 5 s after sample presentation. The cell qualifies
#   when its mean rate in the 2 s window around sample presentation is 4 standard deviations above
#   the background mean. Left and right levers are not separated.
#   Open. (F1) The bin width; 4 ms, the only bin the paper gives. (F2) The 2 s window; -1 to +1 s
#   ("around"), or 0 to +2 s. (F3) The standard deviation; over bins of the smoothed trial-averaged
#   histogram, or over bins of the unsmoothed one. (F4) The unit counted; each neuron in each
#   session, or each neuron once per condition (pooling its sessions of that condition).
#
# Block P, theta power of spike trains (Results, Changes in rate and temporal coding, paragraph 4;
#   Figure 1E legend). Theta is 4 to 7 Hz. Spectrum of each neuron's 4 ms binary train (Block W);
#   only neurons recorded in at least one control and one THC session; a neuron's results are
#   averaged over its sessions of a condition.
#   Open. (P1) The normalisation of the spectrum; divided by its total power (Figure 2C calls the
#   filter spectra normalized), or not normalised. (P2) The test; the unpaired Mann-Whitney U test
#   that SM makes the default, or, as the legend shows the "mean difference in individual cell
#   spectra", a paired Wilcoxon signed-rank test over cells with the mean paired difference as
#   delta. (P3) The spectral estimator; a standard Welch estimate with 1 Hz resolution or finer,
#   said to be a standard choice.
#
# Block M, the CA3 to CA1 models. One model for each CA1 neuron in each session (1068 in all).
#   Inputs are the CA3 neurons of the same session; output is the CA1 neuron's binary train.
#   - Linear model with constant, one feedforward filter per input and one feedback filter of the
#     output's own past, each expanded on L discrete Laguerre functions; memory 300 ms (75 bins of
#     4 ms), alpha 0.6; ordinary least squares (SM, Laguerre Expansion Technique, equations 1 to 4).
#     Feedforward lags start at 0 (SM equation 1; the first feedforward gPDM has its energy in the
#     first time bin). SM equation 2 also starts the feedback sum at lag 0, which would regress the
#     output on itself; the feedback filter is described as the effect of "past output spikes"
#     (Results, Systems analysis, paragraph 2), so its lags start at 1 bin.
#   - Input selection (SM, Model Selection). Split the data into training and testing sets. Fit one
#     single-input model per candidate, keep the input whose prediction has the highest Pearson
#     correlation rho with the output. Then add, one at a time, the input that raises rho most, and
#     stop when none raises it. At least one input is always kept.
#   - Significance (SM, Model Validation; Figure S4 legend). 40 surrogates, each with the inputs
#     randomly permuted against the output and the model fitted again. Fisher z of the true rho
#     against the mean and standard deviation of the surrogates' z. Significant when the one-sided P
#     that the true value is greater is below .0001.
#   - Only significant models give filters. Their selected inputs are the causally connected pairs.
#   - Excitatory index (EI) is the positive filter area over the total filter area (Results, Systems
#     analysis, paragraph 5), total area being positive plus absolute negative area.
#   - AUC of the ROC curve of the continuous prediction against the output spikes (SM, Statistical
#     Analysis).
#   Open. (M1) The number L of Laguerre functions. Three gPDMs "were sufficient" for each filter
#   population, so L is at least 3, and the finding is informative only above 3. Readings L = 4, 3,
#   5, 6. (M2) The split; first half training and second half testing, or alternate trials. (M3)
#   Which data rho is taken on; the testing set for selection and validation, or the training set
#   for selection and all data for validation. (M4) Which data the final filters are fitted on; the
#   training set, or all data. (M5) The permutation; time bins of the inputs, or whole trials of the
#   inputs. (M6) The spike window, Block W.
#
# Block T, theta power of filters (Results, Systems analysis, paragraph 4; Figure 3A and 3B, "same
#   format and analysis" as the spike train spectra of Figure 1E). Spectrum of each filter, power
#   summed over 4 to 7 Hz, control filters against THC filters by Block S over all filters of
#   significant models.
#   Open. (T1) The normalisation; divided by total power (Figure 2C, "Normalized filter spectra"), or
#   none. (T2) The band; 4 to 7 Hz, or 4 to 9 Hz, as the text also calls 8 to 9 Hz "the high theta
#   range" (Results, Systems analysis, paragraph 3).
#
# Block C, correlation with behaviour (legends of Figures 3C and 3D). Each point is one THC session.
#   One axis is the reduction of behavioural performance, the other the change in the session's
#   measure, both "taken relative to control sessions". Performance is the percentage of correct
#   (nonmatch) responses over all trials of the session (SM, DNMS Task). The session's measure is
#   its average over cells or filters of the session (Methods, Principal dynamic modes, for gPDMs).
#   R2 and P are read as those of a Pearson correlation (simple linear regression) over sessions.
#   Open. (C1) The control reference; the mean over all control sessions of the same animal, or the
#   nearest preceding control session of that animal. (C2) The change; a difference, or a percentage
#   of the control value. (C3) Which sessions; the text names no selection and gives no n. All THC
#   sessions with a defined value on both axes are used. With 16 to 25 sessions per rat, half of
#   them THC, that would be some 48 to 75 sessions, but the printed R2 and P agree for a Pearson
#   correlation only at about 14 or 15 points (Figures S3A, 3C, 4C) or 17 to 19 (Figures 3D, 4D). The paper does not say
#   which sessions were left out. Report n, and state this difference as a deviation.
#
# Block G, global principal dynamic modes (Methods, Principal dynamic modes; Results, PDM analysis).
#   All feedforward filters of significant models, from every animal, control and THC together, form
#   one matrix, all feedback filters another; the singular vectors of each are its gPDMs, in order of
#   singular value; three are kept. Strength in a filter is the dot product of gPDM and filter;
#   strength in a session is the average over its filters.
#   Open. (G1) Scaling before the SVD; filters as fitted, or each scaled to unit norm. (G2) The sign
#   of a singular vector is arbitrary. The text fixes it for the feedforward gPDMs (first and second
#   excitatory, third initially inhibitory) and not for the feedback gPDMs, for which the author is
#   to take the sign drawn in Figure 4B.
#
# OUTCOME RULES, used where a criterion names them.
#   Rule E (an effect with a size). Reproduced when the effect has the stated direction, P < 0.05 by
#   the named test, and its size is within tolerance under one of the number readings of Block S.
#   Partially reproduced when the direction and P < 0.05 hold but the size is outside tolerance. Not
#   reproduced otherwise.
#   Rule N (absence). Reproduced when the named test on the base reading gives P >= 0.05, not
#   reproduced when P < 0.05. The size of the difference is given either way. Other readings are
#   shown as variants.
#   Rule R (a significant correlation). Reproduced when the relation has the stated direction, P <
#   0.05, and R2 is within tolerance. Partially reproduced when the direction and P < 0.05 hold but
#   R2 is outside tolerance. Not reproduced otherwise.
#   Rule I (an insignificant trend). Reproduced when the relation has the stated direction, P >=
#   0.05, and R2 is within tolerance. Partially reproduced when it has the stated direction with P <
#   0.05. Not reproduced otherwise.
#
# Places where the paper is not consistent with itself. The abstract and Discussion say THC reduced
# feedforward excitation, while the Results find no significant change of feedforward EI (P = .14)
# and rest the statement on fewer connected pairs and significant models. The Results cite Figure S6
# for "THC was not found to influence the strength" of two feedforward gPDMs, while the legend of
# Figure S6 describes the same panels as correlations with behaviour.
#
# The overall conclusion (THC impairs memory encoding by functionally isolating CA1 from CA3) is an
# interpretation of the claims below and has no test of its own, so it is not listed as a claim.
schema_version: 2
paper: doi:10.1371/journal.pcbi.1005624
claims:
- id: fig1a-thc-impairs-performance
  statement: THC lowers performance on the DNMS task by about 12.2%, which the paper equates to a
    24.4% impairment relative to a baseline of 50%.
  source: Results, Changes in rate and temporal coding under cannabinoids, paragraph 1; Figure 1A
  quote: THC reduced rodent-performance on the DNMS task by about 12.2 ± .6% ( Fig 1a , [ 23 ]). This
    corresponds to a 24.4% impairment relative to baseline performance at 50%
  expected:
    quantity: reduction of the percentage of correct responses, control minus THC (tolerance is the
      paper's stated spread, whose kind it does not name)
    value: 12.2
    tolerance: 0.6
    unit: percentage points
  criterion: Performance is the percentage of nonmatch (correct) responses over all trials of a
    session (SM, DNMS Task). The reduction is in percentage points, since 12.2 over 50 is the 24.4%
    the paper gives. Figure 1A shows each animal and the mean over animals. How the 12.2 was
    averaged is not said. Readings of the number (a match under any counts) are (a) the mean over
    animals of each animal's control mean minus THC mean, (b) the mean over all control sessions
    minus the mean over all THC sessions, (c) the Hodges-Lehmann shift between control and THC
    sessions (Block S). The paper reports no test. Reproduced when the reduction is within
    tolerance under one reading. Partially reproduced when performance is lower under THC in the
    mean over animals but no reading is within tolerance. Not reproduced when it is not lower.
- id: fig1b-mfr-unchanged
  statement: Mean firing rates of CA3 and CA1 cells do not differ significantly between THC and
    control sessions.
  source: Results, Changes in rate and temporal coding under cannabinoids, paragraph 2; Figure 1B
  quote: There were no significant mean firing rate (MFR) differences between THC sessions and control
    sessions in either CA3 or CA1 cells (P = .502
  statistics:
  - test: unpaired Mann-Whitney U test (the default test of the supplementary methods)
    p: 0.502
  criterion: Rule N. Only neurons recorded in at least one control and one THC session, each
    neuron's rate averaged over its sessions of a condition (Figure 1 legend). Unpaired
    Mann-Whitney U test of control against THC values (Block S). One P value is printed for both
    areas, so the base is CA3 and CA1 neurons pooled over the entire session; CA3 alone, CA1 alone,
    and a paired Wilcoxon signed-rank test are shown as variants.
- id: mfr-unchanged-by-epoch-and-cell-type
  statement: The absence of a firing rate difference holds for the entire session and for the time
    around the sample phase, and for all cells and for sample-presentation cells only.
  source: Results, Changes in rate and temporal coding under cannabinoids, paragraph 2
  quote: No MFR differences were seen whether considering the entire session or only times around the
    DNMS sample phase, or whether considering all cells or only sample-presentation cells
  depends_on:
  - fig1b-mfr-unchanged
  criterion: The test of fig1b-mfr-unchanged in the four combinations of period (entire session;
    around the sample phase, Block W) and cells (all; sample-presentation cells, Block F).
    Reproduced when all four give P >= 0.05, partially reproduced when two or three do, not
    reproduced otherwise. Open, whether a sample-presentation cell must qualify in both conditions
    or in either; the base is either, as THC removes the property from some cells (Figure 1D), and
    both is shown as a variant. Windows W2 and W3 are shown as variants.
- id: fig1c-fewer-sample-cells
  statement: THC reduces the proportion of sample-presentation cells, by 13%.
  source: Results, Changes in rate and temporal coding under cannabinoids, paragraph 3; Figure 1C
  quote: THC reduced the proportion of sample-presentation cells in both CA3 and CA1 by roughly equal
    amounts (Δ = 13 ± 4%, P < .001
  statistics:
  - test: chi-squared test (the supplementary methods' test for proportions)
    p: 0.001
    p_relation: "<"
  expected:
    quantity: reduction of the proportion of sample-presentation cells under THC (tolerance is the
      paper's stated spread, whose kind it does not name)
    value: 13
    tolerance: 4
    unit: "%"
  criterion: Rule E. Cells classified by Block F, control against THC proportions by a chi-squared
    test (Block S). The number may be read as percentage points or as a relative change (Block S),
    and for CA3 and CA1 pooled or for each area. The test is on both areas pooled, with each area
    shown. The open details F2 to F4 are run one at a time.
- id: fig1c-equal-in-ca3-and-ca1
  statement: The reduction in the proportion of sample-presentation cells is present in both CA3 and
    CA1 and is roughly equal in the two areas.
  source: Results, Changes in rate and temporal coding under cannabinoids, paragraph 3; Figure 1C
  quote: THC reduced the proportion of sample-presentation cells in both CA3 and CA1 by roughly equal
    amounts
  depends_on:
  - fig1c-fewer-sample-cells
  criterion: Proportions as in fig1c-fewer-sample-cells, for each area. The paper names no test of
    equality. "Roughly equal" is judged by the paper's own spread, so the two reductions, in the
    unit that matched there (percentage points if neither did), must each lie within 13 ± 4%.
    Reproduced when both do and the chi-squared test gives P < 0.05 in each area (the figure marks
    P < .001). Partially reproduced when the proportion falls in both areas but this does not
    hold. Not reproduced when it does not fall in one of them.
- id: fig1d-cells-lose-sample-firing
  statement: Some sample-presentation cells lose all of their preferential firing in THC sessions.
  source: Results, Changes in rate and temporal coding under cannabinoids, paragraph 3; Figure 1D
  quote: Interestingly, some sample-presentation cells lost all of their preferential firing in THC
    sessions ( Fig 1d )
  depends_on:
  - fig1c-fewer-sample-cells
  criterion: The paper shows one example cell, which it does not identify, and gives no count or
    measure of a complete loss. Among neurons recorded in both conditions, count those that qualify
    as sample-presentation cells in control (Block F, sessions of a condition pooled) and do not
    under THC. Open, what "all" means. Readings are (a) the cell does not pass the Block F
    criterion under THC, (b) in addition its mean rate in the 2 s window under THC is not above its
    background mean. Reproduced when at least two cells ("some") meet the reading. The number that
    change in the opposite direction is reported beside it.
- id: figs3a-sample-cells-behavior-trend
  statement: The THC-induced reduction in sample-presentation cells shows a suggestive but
    insignificant relation to the behavioural deficit.
  source: Results, Changes in rate and temporal coding under cannabinoids, paragraph 3; Figure S3A
  quote: There was an insignificant trend connecting sample-presentation cell reduction with
    behavioral deficits ( R 2 = .27, P = .052
  statistics:
  - test: correlation across THC sessions (test not named)
    statistic: R2 = .27 (.265 in the legend of Figure S3)
    p: 0.052
  expected:
    quantity: R2 of reduction in sample-presentation cells against behavioural deficit
    value: 0.27
    tolerance: 0.027
  depends_on:
  - fig1a-thc-impairs-performance
  - fig1c-fewer-sample-cells
  criterion: Rule I, by Block C, with a larger reduction going with a larger deficit. The session's
    measure is its sample-presentation cells (Block F, per neuron and session). The legend of
    Figure S3 calls it the "decrease in the mean number of sample-presentation cells" and the
    Results the cell reduction. Readings are (a) the proportion of the session's cells, (b) their
    number.
- id: theta-rhythmic-cells
  statement: Several CA3 and CA1 neurons fire with theta band (4 to 7 Hz) rhythmicity.
  source: Results, Changes in rate and temporal coding under cannabinoids, paragraph 4
  quote: On faster timescales, it was found that several CA3 and CA1 neurons had theta band rhythmicity
    (4–7 Hz)
  criterion: The paper gives neither a count nor the rule by which a neuron was called rhythmic. The
    only analysis it describes is the spectrum (Block P). The readings are (a) the neuron's
    spectrum has its largest value between 2 and 20 Hz inside 4 to 7 Hz, the range of 2 to 20 Hz
    being this file's assumption, (b) the spectrum averaged over the area's neurons, as in Figures
    1E and S2, has a local maximum in 4 to 7 Hz. Reproduced when, in each of CA3 and CA1, at least
    three neurons ("several") meet (a) and (b) also holds. Partially reproduced when only one of
    the two holds in each area, or both hold in one area only.
- id: fig1e-ca1-theta-reduced
  statement: THC slightly but significantly reduces the theta power of CA1 spike trains, by 2.52%.
  source: Results, Changes in rate and temporal coding under cannabinoids, paragraph 4; Figure 1E
  quote: CA1 theta power was slightly but significantly reduced in THC sessions (Δ = 2.52% ... P = .004
  statistics:
  - test: unpaired Mann-Whitney U test with Hodges-Lehmann estimate (the default of the supplementary
      methods)
    p: 0.004
    ci:
      low: 0.61
      high: 4.4
      unit: "%"
  expected:
    quantity: reduction of CA1 theta power under THC (tolerance from the printed confidence interval,
      .61 to 4.4, whose level is not printed)
    value: 2.52
    tolerance: 1.9
    unit: "%"
  criterion: Rule E, by Blocks W and P, on CA1 neurons, power in 4 to 7 Hz. The number may be read as
    a relative change (scale estimate), as a shift in percentage points of normalised power, or as
    the mean over cells of the paired percentage difference. The windows of Block W and the details
    P1 and P2 are run one at a time.
- id: figs2-ca3-theta-reduced
  statement: THC reduces the theta power of CA3 spike trains, by 1.94%, slightly more weakly than in
    CA1.
  source: Results, Changes in rate and temporal coding under cannabinoids, paragraph 4; Figure S2
  quote: A similar, albeit slightly weaker, theta power reduction was seen in CA3 cells (Δ = 1.94%, P =
    .045
  statistics:
  - test: unpaired Mann-Whitney U test with Hodges-Lehmann estimate (the default of the supplementary
      methods)
    p: 0.045
  expected:
    quantity: reduction of CA3 theta power under THC
    value: 1.94
    tolerance: 0.194
    unit: "%"
  criterion: Rule E, with the measure, test and readings of fig1e-ca1-theta-reduced, on CA3 neurons.
    Whether the reduction is smaller than in CA1 is reported.
- id: fig1e-reduction-at-5-6-hz
  statement: In both CA1 and CA3 the significant reduction of theta power is at 5 to 6 Hz, below the
    observed theta peak.
  source: Results, Changes in rate and temporal coding under cannabinoids, paragraph 4; Figures 1E and
    S2
  quote: Interestingly, in both cases, the significant reduction of theta power occurred at 5–6Hz, which
    is lower than the observed theta peak
  depends_on:
  - fig1e-ca1-theta-reduced
  - figs2-ca3-theta-reduced
  criterion: As in the lower panel of Figure 1E, the mean over cells of the THC minus control
    difference of each cell's spectrum (Block P), with 99% confidence bounds (legend). How the
    bounds were made is not said; a normal interval of the mean over cells is the base and a
    bootstrap over cells a variant. For each area, the frequencies in the theta band (4 to 7 Hz)
    where the bounds exclude zero with lower power under THC, and the peak of the average control
    spectrum. Reproduced when, in both areas, such frequencies exist, all lie within 5 to 6 Hz give
    or take the frequency resolution, and lie below the peak. Partially reproduced when this holds
    in one area.
- id: figs3b-ca1-theta-not-related-to-behavior
  statement: The reduction of CA1 theta power is not correlated with the behavioural deficit.
  source: Results, Changes in rate and temporal coding under cannabinoids, paragraph 4; Figure S3B
  quote: the reduction in CA1 theta power was not found to be correlated with behavioral deficits in the
    DNMS task ( P = .674
  statistics:
  - test: correlation across THC sessions (test not named)
    p: 0.674
  depends_on:
  - fig1a-thc-impairs-performance
  - fig1e-ca1-theta-reduced
  criterion: Rule N, by Block C. The session's measure is the mean over its CA1 neurons of theta power
    (Blocks W and P, 4 to 7 Hz). R2 and n are reported.
- id: mvar-significant-models
  statement: About two thirds of the CA3 to CA1 models are significant (707 of 1068), giving 2139
    feedforward and 707 feedback filters.
  source: Results, Systems analysis, paragraph 3
  quote: All together 66% (707/1068) of all systems were found to be significant and 2139 feedforward
    and 707 feedback filters were obtained
  expected:
  - quantity: number of models (CA1 neurons summed over sessions)
    value: 1068
    tolerance: 107
  - quantity: percentage of models that are significant
    value: 66
    tolerance: 6.6
    unit: "%"
  - quantity: number of feedforward filters in significant models
    value: 2139
    tolerance: 214
  - quantity: number of feedback filters (one per significant model)
    value: 707
    tolerance: 71
  criterion: Models by Block M. Reproduced when all four numbers are within tolerance. Partially
    reproduced when the percentage of significant models is within tolerance and another number is
    not. Not reproduced when the percentage is outside tolerance. The details M1 to M6 are run one
    at a time. A CA1 neuron without a CA3 neuron in its session has no model and is not counted.
- id: thc-fewer-significant-models
  statement: THC reduces the number of significant CA3 to CA1 models per session, by 7.4%.
  source: Results, Systems analysis, paragraph 3
  quote: THC was found to reduce the number of significant models per session (Δ = −7.4%, P = .011
  statistics:
  - test: not named; the supplementary methods give the chi-squared test for proportions and the
      unpaired Mann-Whitney U test otherwise
    p: 0.011
  expected:
    quantity: change in significant models under THC
    value: -7.4
    tolerance: 0.74
    unit: "%"
  depends_on:
  - mvar-significant-models
  criterion: Rule E. The text does not say whether a proportion or a count is compared. Readings are
    (a) the proportion of models that are significant, pooled over the sessions of a condition, by
    a chi-squared test, (b) the percentage of significant models in each session, by the unpaired
    Mann-Whitney U test over sessions, (c) their number in each session, by the same test. The size
    is read by Block S, and a match under any reading counts, with the test of that same reading.
- id: auc-unaltered
  statement: The predictive power of the significant models, measured by AUC, does not differ between
    THC and control sessions.
  source: Results, Systems analysis, paragraph 3
  quote: the predictive power of significant models, as measured by AUC (see supplementary methods), was
    unaltered ( P = .24
  statistics:
  - test: unpaired Mann-Whitney U test (the default of the supplementary methods)
    p: 0.24
  depends_on:
  - mvar-significant-models
  criterion: Rule N. AUC of each significant model (Block M), control against THC models by the
    unpaired Mann-Whitney U test. The data the AUC is computed on are not named; the base is the
    data on which rho is taken (M3), and all data is a variant.
- id: fig2-example-system
  statement: In an example THC session with 4 CA3 and 6 CA1 neurons, one CA1 neuron has 3 CA3 inputs,
    two of them with excitatory filters that peak at 8 to 9 Hz, and a feedback filter with a
    refractory period of about 40 ms and a resonance at 3.5 Hz.
  source: Results, Systems analysis, paragraph 3; Figure 2A to 2C
  quote: The system also involves a feedback filter which shows a relatively long refractory period
    (∼40ms) followed oscillatory bursting activity ... Both feedforward excitatory filters were found
    to have peaks in the high theta range (8–9 Hz) ... the feedback filter has a low theta resonance
    of 3.5 Hz
  expected:
  - quantity: peak frequency of the two excitatory feedforward filters (the range 8 to 9 Hz, widened by
      10% of each bound, is 7.2 to 9.9 Hz)
    value: 8.5
    tolerance: 1.4
    unit: Hz
  - quantity: peak frequency of the feedback filter
    value: 3.5
    tolerance: 0.35
    unit: Hz
  - quantity: refractory period of the feedback filter
    value: 40
    tolerance: 4
    unit: ms
  depends_on:
  - mvar-significant-models
  criterion: The paper names neither the animal, the session nor the neurons. Candidates are THC
    sessions with exactly 4 CA3 and 6 CA1 neurons, and in them significant models (Block M) with
    exactly 3 selected inputs, in a session where exactly one of the 6 CA1 models is not
    significant (Figure 2A legend). The refractory period is read as the time from lag 0 until the
    feedback filter first rises above zero; peaks are the maxima of the filter spectra (Block T).
    Reproduced when a candidate has the two excitatory peaks inside 7.2 to 9.9 Hz and both feedback
    values within tolerance. Partially reproduced when a candidate matches some of these values. The
    number of candidates examined is reported.
- id: fig3ab-filter-theta-peaks
  statement: The average spectra of both the feedforward and the feedback filters have clear theta band
    peaks.
  source: Results, Systems analysis, paragraph 4; Figure 3A and 3B, top
  quote: Both feedforward and feedback spectra are found to have clear theta band peaks
  depends_on:
  - mvar-significant-models
  criterion: The average over all filters of significant models, for control and THC sessions apart
    (Figure 3 legend), of the filter spectra (Blocks M and T). The paper gives no test for a clear
    peak. Reproduced when each of the four averages (feedforward and feedback, control and THC) has
    a local maximum in the theta band. Partially reproduced when only the feedforward or only the
    feedback averages do. Both bands of T2 are run, since the text applies "theta" to both 4 to 7
    Hz and 8 to 9 Hz.
- id: fig3b-feedback-theta-reduced
  statement: THC reduces the theta power of the feedback filters, by 20.8%, about ten times the
    reduction seen in the CA1 spike trains.
  source: Results, Systems analysis, paragraph 4; Figure 3B
  quote: THC produced a significant decline in the theta power of the feedback filters (Δ = 20.8%, P <
    .001; Fig 3b ). Note that the feedback filter theta reduction is about 10x stronger than the
    theta reduction found in the CA1 spiketrain signals
  statistics:
  - test: unpaired Mann-Whitney U test with Hodges-Lehmann estimate (the default of the supplementary
      methods)
    p: 0.001
    p_relation: "<"
  expected:
    quantity: reduction of feedback filter theta power under THC
    value: 20.8
    tolerance: 2.08
    unit: "%"
  depends_on:
  - mvar-significant-models
  criterion: Rule E, by Blocks M, T and S, on the feedback filters of significant models. The size is
    read as a relative change (scale estimate) or, for normalised spectra, a shift in percentage
    points. The ratio to the CA1 spike train reduction (fig1e-ca1-theta-reduced) is reported; the
    paper's own numbers give 20.8 over 2.52, about 8.
- id: fig3a-feedforward-theta-unchanged
  statement: THC does not reduce the theta power of the feedforward filters.
  source: Results, Systems analysis, paragraph 4; Figure 3A
  quote: No reduction in theta power was found in the feedforward filters ( P = .61
  statistics:
  - test: unpaired Mann-Whitney U test (the default of the supplementary methods)
    p: 0.61
  depends_on:
  - mvar-significant-models
  criterion: Rule N, by Blocks M, T and S, on the feedforward filters of significant models.
- id: feedforward-ei-unchanged
  statement: THC has no significant effect on the excitatory index of the feedforward filters.
  source: Results, Systems analysis, paragraph 5
  quote: THC had no significant effect on feedforward EI ( P = .14
  statistics:
  - test: unpaired Mann-Whitney U test (the default of the supplementary methods)
    p: 0.14
  depends_on:
  - mvar-significant-models
  criterion: Rule N. EI of each feedforward filter of the significant models (Block M), control
    against THC filters by the unpaired Mann-Whitney U test.
- id: fig3c-feedforward-ei-behavior-trend
  statement: THC-induced decreases in feedforward excitatory index show an insignificant trend to go
    with larger behavioural deficits.
  source: Results, Systems analysis, paragraph 5; Figure 3C
  quote: there was an insignificant trend showing that THC-induced decreases in feedforward EI were
    correlated with behavioral deficits ( R 2 = .27, P = .063
  statistics:
  - test: correlation across THC sessions (test not named)
    statistic: R2 = .27
    p: 0.063
  expected:
    quantity: R2 of feedforward EI reduction against behavioural deficit
    value: 0.27
    tolerance: 0.027
  depends_on:
  - fig1a-thc-impairs-performance
  - mvar-significant-models
  criterion: Rule I, by Blocks M and C. The session's measure is the mean EI of its feedforward
    filters; a larger reduction goes with a larger deficit.
- id: thc-fewer-connected-pairs
  statement: THC reduces the number of causally connected CA3 and CA1 neuron pairs, by 8.9%.
  source: Results, Systems analysis, paragraph 5
  quote: THC reduced the number of casually connected CA3-CA1 neuronal pairs (Δ = −8.9%, P < .001
  statistics:
  - test: not named; the supplementary methods give the chi-squared test for proportions
    p: 0.001
    p_relation: "<"
  expected:
    quantity: change in connected CA3 and CA1 pairs under THC
    value: -8.9
    tolerance: 0.89
    unit: "%"
  depends_on:
  - mvar-significant-models
  criterion: Rule E. A pair is connected when the CA3 neuron is a selected input of the CA1 neuron's
    significant model (Block M). What the number is taken over is not said. Readings are (a) the
    proportion of all CA3 and CA1 pairs recorded in the same session that are connected, pooled
    over the sessions of a condition, by a chi-squared test, (b) that proportion in each session,
    by the unpaired Mann-Whitney U test, (c) the number of connected pairs in each session, by the
    same test. The size is read by Block S, and a match under any reading counts, with the test of
    that same reading.
- id: feedback-ei-increased
  statement: THC increases the excitatory index of the feedback filters, by 3.5%.
  source: Results, Systems analysis, paragraph 5
  quote: THC significantly increased feedback EI (Δ = 3.5%, P = .022
  statistics:
  - test: unpaired Mann-Whitney U test with Hodges-Lehmann estimate (the default of the supplementary
      methods)
    p: 0.022
  expected:
    quantity: increase of feedback EI under THC
    value: 3.5
    tolerance: 0.35
    unit: "%"
  depends_on:
  - mvar-significant-models
  criterion: Rule E. EI of each feedback filter of the significant models (Block M), control against
    THC filters (Block S). The size is read as a shift in percentage points of EI, which is a
    ratio, or as a relative change (scale estimate).
- id: fig3d-feedback-ei-behavior
  statement: Larger THC-induced increases in feedback excitatory index go with larger behavioural
    deficits.
  source: Results, Systems analysis, paragraph 5; Figure 3D
  quote: the increased feedback EI was correlated with behavioral deficits ( R 2 = .38, P = .007
  statistics:
  - test: correlation across THC sessions (test not named)
    statistic: R2 = .38
    p: 0.007
  expected:
    quantity: R2 of feedback EI increase against behavioural deficit
    value: 0.38
    tolerance: 0.038
  depends_on:
  - fig1a-thc-impairs-performance
  - mvar-significant-models
  criterion: Rule R, by Blocks M and C. The session's measure is the mean EI of its feedback filters; a
    larger increase goes with a larger deficit.
- id: three-gpdms-sufficient
  statement: Three global principal dynamic modes are sufficient to describe the feedforward filters,
    and three the feedback filters.
  source: Methods, Principal dynamic modes
  quote: It was found that 3 gPDMs were sufficient to describe the linear dynamics both the population
    of feedforward and feedback filters
  depends_on:
  - mvar-significant-models
  criterion: SVD by Block G. The paper gives neither the variance explained nor the rule by which three
    were found sufficient, or singular vectors "significant". No threshold can be taken from it, and
    with L = 3 the result holds by construction. The singular values, the fraction of the sum of
    squares that three modes explain, and the gain from a fourth are to be reported for each L
    above 3. The author decides, by protocol step 1.6, whether a defensible rule exists. Without
    one the claim is blocked as methods_underspecified.
- id: fig4a-feedforward-gpdm-shapes
  statement: The first feedforward gPDM has almost all its energy in the first time bin, the second is
    a sustained, oscillating excitation with a strong theta peak, and the third begins with an
    inhibitory phase.
  source: Results, PDM analysis, paragraph 2; Figure 4A
  quote: The first feedforward gPDM was found to have almost all its energy in the 1st time bin, with an
    immediate decline thereafter ... The third feedforward gPDM, which is characterized by an initial
    inhibitory phase ... The second feedforward gPDM which is characterized by sustained and
    oscillatory excitation was found to have a strong theta peak in the frequency domain
  depends_on:
  - mvar-significant-models
  criterion: Feedforward gPDMs by Block G. Three parts are judged. (a) First gPDM, the first 4 ms bin
    holds more of the energy (squared amplitude) than all other bins together; "almost all" has no
    number in the paper, and the fraction is reported. (b) Second gPDM, its spectrum has its highest
    peak in the theta band (T2, either band). (c) Third gPDM, signed so that its largest later lobe
    is positive, is negative at its start. Reproduced when all three hold, partially reproduced when
    two do, not reproduced otherwise. If the three shapes appear in another order, that is reported
    and counts as partially reproduced.
- id: fig4b-feedback-gpdm-shapes
  statement: The third feedback gPDM blocks theta, with a trough at 8 Hz in its spectrum, and
    counteracts the first, which promotes theta.
  source: Results, PDM analysis, paragraph 3; Figure 4B
  quote: the 3rd feedback gPDM was seen to be “theta-blocking” in the frequency domain due to its trough
    at 8 Hz. This gPDM counteracts the 1st “theta-promoting” feedback gPDM
  expected:
    quantity: frequency of the trough in the spectrum of the third feedback gPDM
    value: 8
    tolerance: 0.8
    unit: Hz
  depends_on:
  - mvar-significant-models
  criterion: Feedback gPDMs by Block G. "Theta-promoting" is not defined; it is read, by contrast with
    the trough of the third, as a peak of the spectrum in the theta band (T2, either band).
    Reproduced when the third gPDM's spectrum has a local minimum at 8 Hz within tolerance and the
    first has a local maximum in the theta band. Partially reproduced when one of the two holds.
- id: fig4c-second-feedforward-gpdm-behavior
  statement: Larger THC-induced declines in the strength of the second (theta) feedforward gPDM go with
    larger behavioural deficits.
  source: Results, PDM analysis, paragraph 2; Figure 4C
  quote: THC-induced declines in the strength of this gPDM were correlated with behavioral deficits ( R
    2 = .30, P = .032
  statistics:
  - test: correlation across THC sessions (test not named)
    statistic: R2 = .30
    p: 0.032
  expected:
    quantity: R2 of the decline of the second feedforward gPDM against behavioural deficit
    value: 0.30
    tolerance: 0.03
  depends_on:
  - fig1a-thc-impairs-performance
  - fig4a-feedforward-gpdm-shapes
  criterion: Rule R, by Blocks G and C. The gPDM is the second by singular value; if the mode with the
    described shape (sustained, oscillating, theta peak) has another rank, that mode is shown as a
    variant.
- id: fig4d-third-feedback-gpdm-behavior
  statement: Larger THC-induced increases in the strength of the third (theta-blocking) feedback gPDM
    go with larger behavioural deficits.
  source: Results, PDM analysis, paragraph 3; Figure 4D
  quote: THC-induced increases in the third feedback gPDM were correlated with behavioral deficits ( R 2
    = .39, P = .005
  statistics:
  - test: correlation across THC sessions (test not named)
    statistic: R2 = .39
    p: 0.005
  expected:
    quantity: R2 of the increase of the third feedback gPDM against behavioural deficit
    value: 0.39
    tolerance: 0.039
  depends_on:
  - fig1a-thc-impairs-performance
  - fig4b-feedback-gpdm-shapes
  criterion: Rule R, by Blocks G and C. The direction depends on the sign given to the gPDM (G2), to be
    taken from Figure 4B; R2 and P do not. If the mode with the trough at 8 Hz has another rank, it
    is shown as a variant.
- id: figs6-other-feedforward-gpdms
  statement: The first and third feedforward gPDMs show no significant relation of their THC-induced
    changes to the behavioural deficit.
  source: Results, PDM analysis, paragraph 2; Figure S6, top row
  quote: neither the first (middle column) nor third feedforward gPDM were found to be significantly
    correlated with THC induced behavioral deficits
  statistics:
  - about: first feedforward gPDM
    test: correlation across THC sessions (test not named)
    p: 0.76
  - about: third feedforward gPDM
    test: correlation across THC sessions (test not named)
    p: 0.60
  depends_on:
  - fig1a-thc-impairs-performance
  - fig4a-feedforward-gpdm-shapes
  criterion: Rule N for each of the two gPDMs, by Blocks G and C. Reproduced when both give P >= 0.05,
    partially reproduced when one does. The Results word the same P values as "THC was not found to
    influence the strength of either of these gPDMs", citing Figure S6, whose legend describes
    correlations with behaviour in the format of Figure 3, so the correlation is the test. A
    Mann-Whitney U test of the strengths, control against THC, is shown as a variant.
- id: figs6-other-feedback-gpdms
  statement: The first and second feedback gPDMs show no correlation of their THC-induced changes with
    the behavioural deficit.
  source: Results, PDM analysis, paragraph 3; Figure S6, bottom row
  quote: This correlation was not seen in either of the first two feedback gPDMs ( P = .32, P = .75
  statistics:
  - about: first feedback gPDM
    test: correlation across THC sessions (test not named)
    p: 0.32
  - about: second feedback gPDM
    test: correlation across THC sessions (test not named)
    p: 0.75
  depends_on:
  - fig1a-thc-impairs-performance
  - fig4b-feedback-gpdm-shapes
  criterion: Rule N for each of the two gPDMs, by Blocks G and C. Reproduced when both give P >= 0.05,
    partially reproduced when one does.
EOF
python tools/claims_check.py claims/sandler-2017.yaml paper/10.1371-journal.pcbi.1005624.txt
grep -nE "—|[Rr]ather" claims/sandler-2017.yaml
python -c "
import yaml;c=yaml.safe_load(open('claims/sandler-2017.yaml'))['claims'];print(len(c),[sum(k in x for x in c) for k in('quote','statistics','criterion','expected')]);ids={x['id'] for x in c};print([d for x in c for d in x.get('depends_on',[]) if d not in ids])"
git status --short; grep -n -i "author" paper/*.txt | head -3
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
p='claims/sandler-2017.yaml'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r('Claims for Sandler, Fetterhoff, Hampson et al. (2017)','Claims for Sandler et al. (2017)')
r('''correlation only at about 14 or 15 points (Figures S3A, 3C, 4C) or 17 to 19 (Figures 3D, 4D). The paper does not say
#   which sessions were left out.''','''correlation only at about 13 to 16 points (Figures S3A, 3C, 4C) or 17 to 19 (Figures 3D, 4D),
#   by this reader's calculation. The paper does not explain the difference.''')
r('''    spectrum has its largest value between 2 and 20 Hz inside 4 to 7 Hz, the range of 2 to 20 Hz
    being this file's assumption, (b)''','''    spectrum has its highest local maximum inside 4 to 7 Hz, (b)''')
open(p,'w').write(s)
E
python tools/claims_check.py claims/sandler-2017.yaml paper/10.1371-journal.pcbi.1005624.txt
awk 'length>105' claims/sandler-2017.yaml; git status --short scripts; ls -la scripts | head -4
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/sandler-2017.yaml`. The quote checker reports 0 problems, and nothing is committed or pushed.

**Text read**
- I read the published article as served by Europe PMC (PMC5521875): main text, Methods and all figure legends.
- I also read the 7-page Supplementary Methods PDF.
- No PDF of the article was supplied, so I did not see the figures. No claim rests on a value read from a figure.
- The paper links no code.
- From Dryad I read only the title, abstract and version dates. The abstract repeats the paper's.

**Claims**

| | Count |
|---|---|
| Claims | 31 |
| With a quote | 31 |
| With statistics | 19 (23 values) |
| With expected numbers | 16 |
| With a criterion | 31 |

Shared methods are in lettered blocks in the opening comment, and the criteria cite them. Open details are varied one at a time from a stated base reading.

**Details the paper leaves open, and the readings named**
- **Spike window around the sample phase:** -1 to +5 s, -1 to +1 s, or -5 to +5 s.
- **Sample-presentation cells:** where the 2 s window sits, which standard deviation is used, and whether cells are counted per session or per neuron. The histogram bin width is also unstated, so the paper's 4 ms bin is used.
- **CA3 to CA1 models:**
  - Number of Laguerre functions: 4, 3, 5 or 6. The paper only implies at least 3.
  - Train/test split: halves, or alternate trials.
  - Data used for the correlation and for the final fit: training set, testing set or all data, as listed in the file.
  - Shuffling: time bins, or whole trials.
- **Theta power:** normalised or not, 4 to 7 Hz or 4 to 9 Hz for the filters, and unpaired or paired test for the spike trains.
- **Meaning of "Δ %":** percentage points or relative change. For significant models and connected pairs, it is also unclear whether proportions or counts are compared.
- **Correlations with behaviour:** the control reference is the animal's mean or its nearest preceding control session, and the change is a difference or a percentage.
- **gPDMs (global principal dynamic modes):** scaling before the decomposition. The sign of the feedback modes has to be taken from Figure 4B.

**Judgement thresholds that are mine, not the paper's**
- "Some" cells is read as at least two, and "several" as at least three.
- "Almost all" the energy in the first bin is read as more than half.
- The rules for a partial reproduction are also mine.

**Missing or inconsistent in the paper**
- The Figure 3 legend says the supplement explains how reductions "relative to control sessions" were taken. It does not.
- The number of sessions in the correlations is never given. The printed R² and P values fit about 13 to 19 points by my calculation, but the described design implies about 48 to 75 THC sessions.
- No rule is given for why three gPDMs were "sufficient", so `three-gpdms-sufficient` may end up blocked as `methods_underspecified`.
- The example system in Figure 2 and the example cell in Figure 1D are not identified.
- Supplementary equation 2 starts the feedback sum at lag 0, which would regress the output on itself. The file starts it at 1 bin.
- The abstract says feedforward excitation fell, but the Results find no significant change in the feedforward excitatory index (P = .14).
- The Results and the Figure S6 legend describe the same P values as different tests. The file follows the legend, which describes correlations.

## End of run

12 turns, 4 minutes, $1.63 at API prices, result: success.
