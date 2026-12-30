# mishra-2022 · claims · run 52694447803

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
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md; awk '/^## .*Reader/{f=1;print;next} /^## /{f=0} f' docs/protocol.md; ls -la paper; wc paper/*.txt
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
 "file_path": "paper/10.3390-brainsci12060702.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; ls papers papers/datasets | head -40; cat papers/datasets/mishra-2022.yaml; grep -rl 003751 --include=* . | head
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
[... 403 more lines not kept]
```

**Agent**

The text is complete, but its reference list was stripped, and reference 47 (the online rejection sheet) may point to code. I'll look it up.

**Agent calls Bash**

```bash
cat papers/match/openneuro-ds003751.yaml; curl -sSL -m 60 "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9220998/fullTextXML" -o $TMPDIR/p.xml; ls -l $TMPDIR/p.xml; python3 - <<'E'
import re,os
t=open(os.environ['TMPDIR']+'/p.xml').read()
for m in re.finditer(r'<ref id="B(\d+)[^>]*>.*?</ref>',t,re.S):
    if int(re.search(r'B(\d+)',m[0])[1]) in (45,46,47,49,50,51,52): print(re.sub(r'<[^>]+>',' ',m[0]),re.findall(r'xlink:href="([^"]+)"',m[0]))
print(re.findall(r'<supplementary-material.*?</supplementary-material>',t,re.S)[:3], re.findall(r'https?://[^"<\s]*(?:github|osf|zenodo|figshare)[^"<\s]*',t))
E
```

**Agent calls ToolSearch**

```json
{
 "query": "select:WebFetch,WebSearch"
}
```

Result: the fetched text is not kept.

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR; python3 - <<'E'
import math,re
try:
    from scipy.stats import f
    for F,d in((4.91,220.69),(3.58,162.41),(3.82,231.07),(4.77,231.42),(5.98,224.08)): print(F,d,f.sf(F,1,d))
except ImportError:
    for F in (4.91,3.58,3.82,4.77,5.98): print(F,'normal approx',math.erfc(math.sqrt(F/2)))
for b,o in((.557,1.427),(.38,.783),(.407,.974),(.626,1.554)): print(b,o,math.exp(b))
print(re.findall(r'<graphic[^>]*>',open('p.xml').read()))
E
mkdir -p figs; curl -sSL -m 40 "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9220998/supplementaryFiles?includeInlineImage=true" -o figs/f.zip; ls -l figs; cd figs && python3 -I -m zipfile -e f.zip out && ls -l out
```

Result: the fetched text is not kept.

**Agent**

The archive of all figures timed out. I'll fetch only the three I need, in parallel with short timeouts.

**Agent calls Bash**

```bash
cd $TMPDIR/figs; for n in 4 5 6; do curl -sSL -m 15 -A "Mozilla/5.0" "https://europepmc.org/articles/PMC9220998/bin/brainsci-12-00702-g00$n.jpg" -o g$n.jpg & done; curl -sSL -m 15 -A "Mozilla/5.0" "https://www.mdpi.com/2076-3425/12/6/702" -o m.html & wait; file *
```

Result: the fetched text is not kept.

**Agent**

The figure files aren't reachable (I got HTML pages, not images), so Figure 4 to 6 display levels will be recorded as open. Now I'll write the claims.

**Agent calls Bash**

```bash
cat > claims/mishra-2022.yaml <<'E'
# Claims for Mishra, Srinivasan & Tiwary (2022), Brain Sciences 12(6), 702, "Cardiac-Brain
# Dynamics Depend on Context Familiarity and Their Interaction Predicts Experience of Emotional
# Arousal". The paper names OPENNEURO:ds003751 (v1.0.3) as its data.
#
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub
# Actions"), 2026-12-30, protocol as stated in docs/protocol.md. No data or files of the dataset
# were looked at.
#
# Text read: the version of record as served by PubMed Central (PMC9220998, JATS flattened to
# text), with its Methods, figure legends and Appendix A. The paper has no supplement. No PDF was
# supplied and the figure images could not be fetched, so Figures 3 to 6 were read from their
# legends and the text only. The paper links no analysis code. Its reference 47, cited for the
# manual rejection sheet, is the dataset itself, and reference 45 (osf.io/tgcj8) is the film clips.
#
# Data the paper used (Methods 2.1 to 2.5, 2.8): 43 participants recorded, 3 excluded for excessive
# movement, 40 analysed (3 female, mean age 23.3). Each saw nine emotional clips of 60 s out of a
# set of 15 (Table A1) and two non-emotional clips, which were not analysed. While watching they
# clicked the mouse when they felt an emotion. After each clip they rated valence, arousal and
# dominance (1 to 9) and liking, familiarity and relevance (1 to 5), and labelled each click with
# an emotion. EEG: 128-channel EGI HCGSN, 250 Hz, referenced to Cz. ECG: EGI physio box, two
# electrodes below the clavicles. There were 235 trials with at least one click, giving 235
# observations for 40 subjects.
#
# SHARED METHOD, cited by the criteria below. All of it is from the paper.
#   EEG (Methods 2.5.1): average reference; fifth-order Butterworth bandpass, 1 to 40 Hz; segments
#   from 6 s before to 1 s after each click; electrodes and samples with very high amplitude
#   removed by hand (the sheet is online, reference 47); ICA to remove eye blinks; automatic
#   channel rejection; a second ICA, keeping components whose ICLabel brain probability is above
#   0.3.
#   ECG (Methods 2.5.2): same bandpass and same segments; three recordings deleted on visual
#   inspection.
#   Power (Methods 2.6): FFT; the mean square of the amplitude of the frequencies in a band. EEG
#   bands: theta 4-8, alpha 8-13, lower beta 13-20, upper beta 20-30, gamma 30-40 Hz. ECG band:
#   midF 25-40 Hz.
#   Regions (Methods 2.7): left PF Fp1, AF3, AF7, E18, E21, E25; right PF Fp2, AF4, AF8, E8, E10,
#   E14; left FC FC1, FC3, FC5, E20; right FC FC2, FC4, FC6, E118; left PO O1, PO7, E66, E69, E73,
#   E74; right PO PO8, O2, E82, E84, E88, E89.
#   Observation (Methods 2.8): one per participant and stimulus with at least one click, the
#   average EEG power and average ECG power over that trial's clicks.
#   Linear model (Methods 2.8): lme4 in R, EEG power of one region and band as the response, ECG
#   midF power, familiarity and their interaction as fixed effects, random intercept for
#   participant, REML, Kenward-Roger F tests. Familiarity is numeric, as every F has 1 numerator
#   degree of freedom.
#   Logistic model (Methods 2.8): glmer in lme4, bobyqa, binomial, logit link; response is high
#   arousal (rating above 5) against low (5 or below); fixed effects are ECG midF power, EEG power,
#   familiarity and their interactions; random intercept for participant; Wald tests and intervals.
#   Threshold: the paper states no alpha and no correction for multiple tests. It calls results
#   with p up to 0.045 significant, so the criteria use an uncorrected p < 0.05.
#
# OPEN DETAILS, fixed by no part of the paper. Each reading is run, and an outcome that rests on
# one of them rests on an assumption.
#   O1 scale of the predictors and response. The readings are (a) raw power and raw 1 to 5
#      familiarity (Methods 2.8, "unstandardized" coefficients); (b) EEG and ECG power
#      standardized over the observations with raw familiarity (legends of Figures 4 to 6);
#      (c) all three standardized. Units of raw power and the FFT normalisation are not given, so
#      a raw coefficient can match only up to that factor. The paper mentions no log transform,
#      so none is used. The scale cannot change the test of the highest-order interaction; it can
#      change coefficients and the tests of lower-order terms.
#   O2 how a region's electrodes are "clubbed together". The readings are (a) power per electrode,
#      then the mean over the region; (b) the mean signal of the region, then its power.
#   O3 the three deleted ECG recordings are not identified, and all 40 subjects are still counted.
#      The readings are (a) recordings of three participants, whose trials are left out; (b) three
#      click segments or trials, left out.
#   O4 the automatic channel rejection has no named method or threshold, the ICA algorithm and
#      the rule for calling a first-pass component an eye blink are not given, and it is not said
#      whether removed channels are interpolated. The readings on removed channels are (a) left
#      out of the region mean; (b) interpolated. The paper gives nothing to choose a rejection
#      rule from; the author's choice is an assumption, to be shown beside a run with the manual
#      rejection alone.
#   O5 details unlikely to change an outcome, where a standard choice is enough: band edges
#      inclusive or not, filter phase, the FFT taper (none is mentioned), the random seed of ICA.
#   The Introduction says the interest is in the time "just before the experience", but Methods
#   2.5 fix the segment at -6 to 1 s, which is used; -6 to 0 s may be shown as a variant.
#
# Inconsistencies inside the paper, for whoever compares numbers. (1) F(1, 162.41) = 3.58 and
# F(1, 231.07) = 3.82 correspond to p of about 0.060 and 0.052, not the printed 0.043 and 0.045;
# the other three F and p pairs agree. (2) None of the printed odds in Results 3.3 equals exp(beta)
# (1.75, 1.46, 1.50 and 1.87 against 1.427, 0.783, 0.974 and 1.554), and two are below 1 with a
# positive beta. The betas agree with their SE, z and intervals, so beta is what is matched.
# (3) lme4 has no REML for a binomial glmer, though Methods 2.8 name REML; its maximum likelihood
# fit is used.
schema_version: 2
paper: doi:10.3390/brainsci12060702
claims:
- id: trials-with-clicks
  statement: Participants made at least one emotional click in 235 trials, which gives 235
    observations for 40 subjects.
  source: Methods 2.8, Statistical Analysis, paragraph 1
  quote: In total, there were 235 trials for which at least one emotional click was performed. Hence,
    there was a total of 235 observations for 40 subjects.
  expected:
  - quantity: emotional-video trials with at least one click
    value: 235
    tolerance: 23.5
    unit: trials
  - quantity: participants contributing observations
    value: 40
    tolerance: 4
    unit: participants
  criterion: Count the emotional-video trials (nine per participant, Methods 2.2 and 2.4) with at
    least one mouse click, over the analysed participants. The paper does not say whether the
    count is taken before or after trials are lost in pre-processing. The readings are (a) all
    trials with a click; (b) trials with a click left after artefact rejection and the ECG
    deletions. Reproduced when both numbers are within tolerance under one reading.
- id: stimulus-variance-zero
  statement: In a crossed design with random effects of subject and stimulus, the stimulus factor has
    zero variance, so the random-effect structure is one-dimensional (subject only).
  source: Methods 2.8, Statistical Analysis, paragraph 2
  quote: We found that the co-variance of stimulus factor was zero, which indicates that the random
    effect structure should be one dimensional (i.e., subject factor).
  depends_on:
  - trials-with-clicks
  criterion: Linear model of the shared method with an added random intercept for stimulus, checked
    with rePCA (Methods 2.8). The paper does not say which region and band the check was made on.
    The readings are (a) the four models of Figure 4, which include the right PO alpha model of
    Results 3.1; (b) all 30 models of six regions and five bands. Under a reading, the claim holds
    when the estimated stimulus variance is zero (a singular fit, with rePCA showing a
    stimulus component of zero) in every model. Reproduced when it holds under one reading;
    partially reproduced when it holds in at least half of the models of a reading; not
    reproduced otherwise. O2, O3 and O4 apply.
- id: ecg-main-effect-right-po-alpha
  statement: ECG power in the midF range is negatively related to alpha-band EEG power in the right
    parietooccipital region.
  source: Results 3.1, Main Effect of ECG Power in Mid-Frequency Range
  quote: We observed a significant regression between ECG power with the EEG power in the right PO region
    in the alpha band (F(1, 220.69) = 4.91, β = −0.73, p = 0.028). The relationship is negative
  statistics:
  - test: linear mixed model, F test of ECG midF power (Kenward-Roger)
    statistic: F(1, 220.69) = 4.91
    p: 0.028
    n: 235 observations for 40 subjects
  expected:
  - quantity: coefficient of ECG midF power on right PO alpha power
    value: -0.73
    tolerance: 0.073
  depends_on:
  - trials-with-clicks
  criterion: Linear model of the shared method for right PO alpha power, test of the ECG term. The
    paper does not say which fixed effects accompany ECG power in this test. The readings are (a)
    the ECG term of the model with familiarity and the interaction; (b) the ECG term with
    familiarity but no interaction; (c) ECG power alone. O1 changes the test under (a), as the
    term is then the slope where familiarity is zero. Reproduced when, under one reading, the
    coefficient is negative with p < 0.05 and within tolerance; partially reproduced when it is
    negative with p < 0.05 but its size does not match; not reproduced otherwise. O2, O3 and O4
    apply.
- id: fig4a-left-pf-gamma-interaction
  statement: The interaction between familiarity and midF ECG power predicts gamma power in the left
    prefrontal region, with a more positive ECG slope for more familiar stimuli.
  source: Results 3.2, paragraph 2; Figure 4a
  quote: The interaction between familiarity and power of cardiac activity in the midF range was a
    significant predictor of the left PF activity in the gamma band (F(1, 162.41) = 3.58, β = 0.083,
    p = 0.043). The regression coefficient for EEG power as a function of ECG midF power was more
    positive for the more familiar compared to the less familiar emotional stimulus.
  statistics:
  - test: linear mixed model, F test of the ECG midF power by familiarity interaction
      (Kenward-Roger)
    statistic: F(1, 162.41) = 3.58
    p: 0.043
    n: 235 observations for 40 subjects
  expected:
  - quantity: coefficient of the ECG by familiarity interaction on left PF gamma power
    value: 0.083
    tolerance: 0.0083
  depends_on:
  - trials-with-clicks
  criterion: Linear model of the shared method for left PF gamma power, Kenward-Roger F test of the
    interaction. Reproduced when the coefficient is positive with p < 0.05 and within tolerance
    under one reading of O1. Partially reproduced when it is positive with p < 0.05 but its size
    does not match, or when it is positive and F is within 10% of 3.58 but p is not below 0.05
    (the printed F gives p of about 0.060, not 0.043). Not reproduced otherwise. O2, O3 and O4
    apply.
- id: fig4b-right-fc-lower-beta-interaction
  statement: The interaction between familiarity and midF ECG power predicts lower beta power in the
    right frontocentral region; for highly familiar stimuli EEG power falls as ECG power rises.
  source: Results 3.2, paragraph 3; Figure 4b
  quote: The interaction between cardiac activity and familiarity had a significant effect on the lower
    beta activity in the right FC regions (F(1, 231.07) = 3.82, β = −0.079, p = 0.045). ... this
    correlation was negative; EEG power reduced with the increase in ECG power for highly familiar
    stimuli
  statistics:
  - test: linear mixed model, F test of the ECG midF power by familiarity interaction
      (Kenward-Roger)
    statistic: F(1, 231.07) = 3.82
    p: 0.045
    n: 235 observations for 40 subjects
  expected:
  - quantity: coefficient of the ECG by familiarity interaction on right FC lower beta power
    value: -0.079
    tolerance: 0.0079
  depends_on:
  - trials-with-clicks
  criterion: Linear model of the shared method for right FC lower beta power, Kenward-Roger F test of
    the interaction. Reproduced when the coefficient is negative with p < 0.05 and within
    tolerance under one reading of O1, and the fitted ECG slope at familiarity 5 (the top of the
    scale, Methods 2.3) is negative. Partially reproduced when the coefficient is negative with p
    < 0.05 but its size or the slope at familiarity 5 does not match, or when it is negative and
    F is within 10% of 3.82 but p is not below 0.05 (the printed F gives p of about 0.052, not
    0.045). Not reproduced otherwise. O2, O3 and O4 apply.
- id: fig4d-left-po-lower-beta-interaction
  statement: The interaction between familiarity and midF ECG power predicts lower beta power in the
    left parietooccipital region, with a more negative ECG slope for highly familiar stimuli.
  source: Results 3.2, paragraph 4; Figure 4d
  quote: The interaction between cardiac activity and familiarity was a significant predictor of lower
    beta activity in the left PO regions and alpha activity in the right PO regions (respectively,
    F(1, 231.42) = 4.77, β = −0.11, p = 0.03 ... For the highly familiar stimulus, the regression
    line is steeper (more negative) than for the less-familiar stimulus
  statistics:
  - test: linear mixed model, F test of the ECG midF power by familiarity interaction
      (Kenward-Roger)
    statistic: F(1, 231.42) = 4.77
    p: 0.03
    n: 235 observations for 40 subjects
  expected:
  - quantity: coefficient of the ECG by familiarity interaction on left PO lower beta power
    value: -0.11
    tolerance: 0.011
  depends_on:
  - trials-with-clicks
  criterion: Linear model of the shared method for left PO lower beta power, Kenward-Roger F test of
    the interaction. Reproduced when the coefficient is negative with p < 0.05 and within
    tolerance under one reading of O1; partially reproduced when it is negative with p < 0.05 but
    its size does not match; not reproduced otherwise. O2, O3 and O4 apply.
- id: fig4c-right-po-alpha-interaction
  statement: The interaction between familiarity and midF ECG power predicts alpha power in the right
    parietooccipital region, with a more negative ECG slope for highly familiar stimuli.
  source: Results 3.2, paragraph 4; Figure 4c
  quote: The interaction between cardiac activity and familiarity was a significant predictor of lower
    beta activity in the left PO regions and alpha activity in the right PO regions ... F(1, 224.08)
    = 5.98, β = −0.22, p = 0.015). ... For the highly familiar stimulus, the regression line is
    steeper (more negative) than for the less-familiar stimulus
  statistics:
  - test: linear mixed model, F test of the ECG midF power by familiarity interaction
      (Kenward-Roger)
    statistic: F(1, 224.08) = 5.98
    p: 0.015
    n: 235 observations for 40 subjects
  expected:
  - quantity: coefficient of the ECG by familiarity interaction on right PO alpha power
    value: -0.22
    tolerance: 0.022
  depends_on:
  - trials-with-clicks
  criterion: Linear model of the shared method for right PO alpha power, Kenward-Roger F test of the
    interaction. Reproduced when the coefficient is negative with p < 0.05 and within tolerance
    under one reading of O1; partially reproduced when it is negative with p < 0.05 but its size
    does not match; not reproduced otherwise. O2, O3 and O4 apply.
- id: fig4-coupling-stronger-with-familiarity
  statement: The relationship between ECG and EEG power is stronger when familiarity is high, across
    the four region and band pairs with a significant interaction.
  source: Results 3.2, paragraph 1; Discussion, paragraph 11; Figure 4
  quote: Overall, we observed that familiarity influences the cardiac–brain interactions such that there
    was a stronger relationship between the ECG and EEG powers with an increase in familiarity.
  depends_on:
  - fig4a-left-pf-gamma-interaction
  - fig4b-right-fc-lower-beta-interaction
  - fig4c-right-po-alpha-interaction
  - fig4d-left-po-lower-beta-interaction
  criterion: From the four linear models of Figure 4, the fitted slope of EEG power on ECG power at
    high and at low familiarity. The text does not give the familiarity values drawn in Figure 4.
    The readings are (a) the ends of the rating scale, 5 and 1 (Methods 2.3); (b) one standard
    deviation above and below the mean. A pair holds when the absolute slope is larger at high
    than at low familiarity. Reproduced when all four pairs hold under one reading; partially
    reproduced when two or three do; not reproduced otherwise. The tests of the interactions
    are judged in the claims this one depends on. O2, O3 and O4 apply.
- id: arousal-right-pf-gamma-three-way
  statement: The three-way interaction of midF ECG power, right prefrontal gamma power and familiarity
    predicts high arousal, with a positive coefficient.
  source: Results 3.3, paragraph 1; Figure 5
  quote: We observed the effect of interaction among ECG power in the midF range, gamma band power in the
    right PF region, and familiarity in predicting the odds of high arousal (odds = 1.427, β = 0.557
    , SE = 0.181, z = 3.078, 95%CI = [0.202 0.912], p = 0.002).
  statistics:
  - test: logistic mixed model, Wald test of the three-way interaction
    statistic: z = 3.078
    p: 0.002
    ci:
      level: 0.95
      low: 0.202
      high: 0.912
    n: 235 observations for 40 subjects
  expected:
  - quantity: coefficient of the ECG by EEG by familiarity interaction (log odds)
    value: 0.557
    tolerance: 0.355
  depends_on:
  - trials-with-clicks
  criterion: Logistic model of the shared method with right PF gamma power, Wald test of the
    three-way interaction. The tolerance is the half-width of the paper's 95% interval. Reproduced
    when the coefficient is positive with p < 0.05 and within tolerance under one reading of O1;
    partially reproduced when it is positive with p < 0.05 but its size does not match; not
    reproduced otherwise. The printed odds (1.427) is not exp(0.557), so it is not matched;
    exp(beta) is reported. O2, O3 and O4 apply.
- id: fig5-arousal-pattern-by-familiarity
  statement: At low familiarity, high arousal is more probable when ECG power is low and right
    prefrontal gamma power high, or the reverse. At high familiarity, high arousal is generally
    favoured; its probability rises with EEG power when ECG power is high, and is high at low
    EEG power when ECG power is low, falling little as EEG power increases.
  source: Results 3.3, paragraph 1; Figure 5
  quote: for low familiarity, the probability for arousal being higher is greater when ECG power is
    lower and EEG power is high. Furthermore, when ECG power is high and EEG power is low, the
    prediction probability is greater for high arousal. On the other hand, when familiarity is
    higher, the predictions generally favour higher arousal. However, when ECG power is low, the
    probability for higher arousal is high with less EEG power but it does not decrease that much
    with the increase in EEG power. When the ECG power is high, the probability for higher arousal
    increases with EEG
  depends_on:
  - arousal-right-pf-gamma-three-way
  criterion: Fitted probability of high arousal from the logistic model of
    arousal-right-pf-gamma-three-way, against standardized EEG power, for low and high
    standardized ECG power and low and high familiarity (Figure 5 legend). The text does not give
    the values drawn. The readings are, for familiarity, (a) 1 and 5, the ends of the scale, or
    (b) one standard deviation below and above the mean; for ECG and EEG power, (a) one standard
    deviation below and above the mean or (b) the lowest and highest observed values. Four parts
    are judged. (1) At low familiarity the probability rises with EEG power when ECG power is
    low, and falls with it when ECG power is high. (2) At high familiarity and high ECG power it
    rises with EEG power. (3) At high familiarity and low ECG power it falls with EEG power by
    less than it rises in part 2. (4) Averaged over the four corners of ECG and EEG power, it is
    above 0.5 at high familiarity. Reproduced when all four hold under one combination of
    readings; partially reproduced when part 1 and one other hold; not reproduced otherwise.
    O2, O3 and O4 apply.
- id: fig6-arousal-right-fc-lower-beta-by-familiarity
  statement: The interaction of right frontocentral lower beta power and familiarity predicts arousal;
    higher EEG power goes with lower arousal when familiarity is low and with higher arousal when
    familiarity is high.
  source: Results 3.3, paragraph 2; Figure 6
  quote: In the right FC regions, the interaction between lower beta EEG power and familiarity predicts
    arousal (odds = 0.783, β = 0.38 , SE = 0.187, z = 2.033, 95%CI = [0.014 0.747], p = 0.042). ...
    When familiarity is low, an increase in EEG power is associated with a decrease in arousal and
    vice versa when familiarity is high.
  statistics:
  - test: logistic mixed model, Wald test of the EEG power by familiarity interaction
    statistic: z = 2.033
    p: 0.042
    ci:
      level: 0.95
      low: 0.014
      high: 0.747
    n: 235 observations for 40 subjects
  expected:
  - quantity: coefficient of the EEG by familiarity interaction (log odds)
    value: 0.38
    tolerance: 0.3665
  depends_on:
  - trials-with-clicks
  criterion: Logistic model of the shared method with right FC lower beta power, Wald test of the EEG
    by familiarity term. The paper does not say whether the three-way term is in the model for
    this result. The readings are (a) the full model with all interactions, as Methods 2.8
    describe; (b) a model with EEG power, familiarity and their interaction only. O1 changes the
    test under (a). The tolerance is the half-width of the paper's 95% interval. Reproduced when,
    under one reading, the coefficient is positive with p < 0.05 and within tolerance, and the
    fitted EEG slope (at mean ECG power under reading a) is negative at familiarity 1 and
    positive at familiarity 5, the ends of the scale. Partially reproduced when the coefficient
    is positive with p < 0.05 but its size or the slopes do not match. Not reproduced otherwise.
    The printed odds (0.783) is not exp(0.38), so it is not matched. O2, O3 and O4 apply.
- id: arousal-left-fc-alpha
  statement: Alpha power in the left frontocentral region is a significant positive predictor of high
    arousal.
  source: Results 3.3, paragraph 3
  quote: The odds of predicting high arousal with alpha activity in the left FC regions are positive (odds
    = 0.974, β = 0.407 , SE = 0.19, z = 2.10, 95%CI = [0.027 0.786], p = 0.036).
  statistics:
  - test: logistic mixed model, Wald test of EEG power
    statistic: z = 2.10
    p: 0.036
    ci:
      level: 0.95
      low: 0.027
      high: 0.786
    n: 235 observations for 40 subjects
  expected:
  - quantity: coefficient of left FC alpha power (log odds)
    value: 0.407
    tolerance: 0.3795
  depends_on:
  - trials-with-clicks
  criterion: Logistic model of the shared method with left FC alpha power, Wald test of the EEG term.
    The paper does not say which other terms are in the model. The readings are (a) the EEG term
    of the full model with all interactions, as Methods 2.8 describe; (b) the EEG term with ECG
    power and familiarity but no interactions; (c) EEG power alone. O1 changes the test under
    (a). The tolerance is the half-width of the paper's 95% interval. Reproduced when, under one
    reading, the coefficient is positive with p < 0.05 and within tolerance; partially reproduced
    when it is positive with p < 0.05 but its size does not match; not reproduced otherwise. The
    printed odds (0.974) is not exp(0.407), so it is not matched. O2, O3 and O4 apply.
- id: arousal-left-po-lower-beta
  statement: Lower beta power in the left parietooccipital region is a significant positive predictor of
    high arousal.
  source: Results 3.3, paragraph 3
  quote: In addition, the lower beta activity in the left PO was also a significant predictor of high
    arousal (odds = 1.554, β = 0.626 , SE = 0.302, z = 2.072, 95%CI = [0.034 1.218], p = 0.038).
  statistics:
  - test: logistic mixed model, Wald test of EEG power
    statistic: z = 2.072
    p: 0.038
    ci:
      level: 0.95
      low: 0.034
      high: 1.218
    n: 235 observations for 40 subjects
  expected:
  - quantity: coefficient of left PO lower beta power (log odds)
    value: 0.626
    tolerance: 0.592
  depends_on:
  - trials-with-clicks
  criterion: Logistic model of the shared method with left PO lower beta power, Wald test of the EEG
    term. The paper does not say which other terms are in the model. The readings are (a) the EEG
    term of the full model with all interactions, as Methods 2.8 describe; (b) the EEG term with
    ECG power and familiarity but no interactions; (c) EEG power alone. O1 changes the test under
    (a). The tolerance is the half-width of the paper's 95% interval. Reproduced when, under one
    reading, the coefficient is positive with p < 0.05 and within tolerance; partially reproduced
    when it is positive with p < 0.05 but its size does not match; not reproduced otherwise. The
    printed odds (1.554) is not exp(0.626), so it is not matched. O2, O3 and O4 apply.
- id: arousal-left-po-no-familiarity-interaction
  statement: In the left parietooccipital region there is no significant interaction with familiarity in
    predicting emotional arousal.
  source: Discussion, paragraph 1
  quote: On the contrary, the posterior sites (left PO) had no significant interaction with familiarity in
    predicting emotional arousal.
  depends_on:
  - trials-with-clicks
  criterion: A claim of absence, judged on the paper's test, the Wald test in the full logistic model
    of the shared method (Methods 2.8), at p < 0.05 uncorrected. It is applied to left PO lower
    beta power, the left PO result the paper reports for arousal (Results 3.3, paragraph 3).
    Reproduced when neither the EEG by familiarity term nor the three-way term is significant;
    not reproduced when either is. The coefficients are given either way. The scale (O1) can
    change the test of the EEG by familiarity term; the test is judged with power standardized
    and familiarity raw, as in the legends of Figures 5 and 6, and the other scales are shown.
    The other four bands are shown as variants. O2, O3 and O4 apply.
- id: arousal-po-no-three-way
  statement: The interaction of familiarity and ECG power in predicting arousal, seen in the prefrontal
    region, is not present in the parietooccipital regions.
  source: Discussion, paragraph 10
  quote: The interaction with familiarity and ECG power in predicting arousal is not present in posterior
    (PO) regions
  depends_on:
  - trials-with-clicks
  criterion: A claim of absence, judged on the paper's test, the Wald test of the three-way
    interaction of ECG power, EEG power and familiarity in the logistic model of the shared method
    (Methods 2.8), at p < 0.05 uncorrected. It is applied to left and right PO in each of the five
    bands, as the sentence names the regions without a band. Reproduced when none of the ten tests
    is significant; not reproduced when any is. The coefficients are given either way. The scale
    (O1) cannot change this test. O2, O3 and O4 apply.
E
python tools/claims_check.py claims/mishra-2022.yaml paper/10.3390-brainsci12060702.txt
grep -nE '—|\brather\b' claims/mishra-2022.yaml
awk '/^## 4. Discussion/{f=1;next}/^## /{f=0} /^Experiment/{f=0} f&&NF{n++;print n": "substr($0,1,70)}' paper/*.txt
git status --short | head
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/mishra-2022.yaml` with 15 claims. The quote checker reports 0 problems, and nothing was committed.

**Text read**
- I read the version of record from PubMed Central (PMC9220998): main text, Methods, figure legends and Appendix A. The paper has no supplement.
- The paper links no analysis code. Reference 47, cited for the manual rejection sheet, is the dataset itself, so I did not open it. The OSF link holds the film clips.
- No PDF was supplied and I could not fetch the figure images. Figures 3 to 6 were read from their legends and the text only.

**Counts**

| Item | Claims (of 15) |
|---|---|
| Quote | 15 |
| Criterion | 15 |
| Expected values | 10 |
| Statistics | 9 (13 p-values and interval bounds from p, plus 4 intervals) |

Two claims are of absence: no interaction with familiarity in the parietooccipital regions when predicting arousal.

**Details the paper leaves open, with the readings named**
- **Scale of power and familiarity:** raw, power standardized only, or everything standardized. The text says "unstandardized", while the figure legends say "standardized". Units and FFT normalization are not given.
- **Pooling electrodes in a region:** average the power, or average the signal first.
- **The three deleted ECG recordings:** three participants, or three segments or trials. All 40 subjects are still counted.
- **Removed channels:** left out, or interpolated. The automatic rejection rule, the ICA algorithm and the eye-blink rule are not named, so the rejection rule will be the author's assumption, shown beside a run with manual rejection only.
- **Other terms in the lower-order models:** this affects the ECG main effect and three of the arousal results. Readings run from the full model down to reduced ones.
- **Values drawn in Figures 4 and 5:** familiarity at the scale ends or at ±1 SD, and power at ±1 SD or at the observed extremes.
- **Trial count:** the 235 trials are counted before or after artefact losses.
- **Stimulus variance check:** the four Figure 4 models, or all 30 models.

**Inconsistencies in the paper, noted in the file**
- **F and p disagree in two interactions:** F = 3.58 and 3.82 give p of about 0.060 and 0.052, not the printed 0.043 and 0.045. Those criteria allow a partial outcome when F matches but p is not below 0.05.
- **Odds do not match the coefficients:** none of the four printed odds equals exp(β). β agrees with its SE, z and interval, so β is what is matched.
- **REML for the logistic model:** the paper names it, but `lme4` does not offer it for that model, so the criteria use maximum likelihood.
- **Significance level:** the paper states no alpha and no correction for multiple tests. The criteria use an uncorrected p < 0.05.

**Missing from the paper:** analysis code, the full fixed-effect formulas and the automatic channel-rejection rule. The images of Figures 4 to 6 would help settle the drawn values.

## End of run

13 turns, 3 minutes, $0.97 at API prices, result: success.
