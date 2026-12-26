# mittag-2022 · claims · run 51928444375

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -60; wc paper/*.txt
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

**Agent calls Bash**

```bash
cat tools/claims_check.py
```

```
"""Check a claims file against the full text of its paper.

    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]

Validates the file against schemas/claims.schema.json, checks every quote word for word
(fragments split on "...", found in order) and looks for every recorded p-value and
confidence-interval bound in the text. The text may be plain text, HTML or JATS XML; several
files (a paper and its supplement) are searched together. A value printed in a form the
checker does not know (a garbled PDF glyph, "p = 0.04, 0.05 and 0.16") is reported, to be
confirmed by reading. Exits non-zero on any problem.
"""

from __future__ import annotations

import html
import re
import sys
import unicodedata
from pathlib import Path

[... 93 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md; awk '/^#+ .*[Rr]eader/{f=1} f&&/^## /&&!/[Rr]eader/{f=0} f' docs/protocol.md; ls -la paper; ls claims | wc -l; ls claims | head -50; wc paper/*.txt; cat schemas/claims.schema.json
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.3390-ijerph19031180.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls papers papers/datasets | grep -n mittag; cat papers/datasets/mittag-2022.yaml papers/mittag-2022* 2>/dev/null; grep -rl "ds004229" --include=* . 2>/dev/null | grep -v '^./.git/' | head; sed -n 1,40p claims/bech-2026.yaml
```

```
386:mittag-2022.yaml
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.3390/ijerph19031180
title: Reduced Theta Sampling in Infants at Risk for Dyslexia across the Sensitive Period of Native Phoneme
  Learning
datasets:
- archive: openneuro
  id: ds004229
  relation: primary
./targets/openneuro.json
./papers/manifest.yaml
./papers/match/openneuro-ds004229.yaml
./papers/datasets/mittag-2022.yaml
./transcripts/match/openneuro-ds004229/paper-match-report.md
./transcripts/match/openneuro-ds004229/paper-match.md
# Claims for Bech, Dard, Lebert, Smith, Bisi, Renard, Crochet & Petersen, "Retrosplenial cortex
# enables context-dependent goal-directed sensorimotor transformation", eLife reviewed preprint
# doi:10.7554/eLife.109717, on dandiset 001847.
#
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json,yaml
d=json.load(open('targets/openneuro.json'))
def w(o):
    if isinstance(o,dict):
        if any('ds004229' in str(v) for v in o.values() if not isinstance(v,(dict,list))) : print(str({k:(v if len(str(v))<3000 else str(v)[:3000]) for k,v in o.items()})); return
        for k,v in o.items():
            if k=='ds004229': print(v)
            else: w(v)
    elif isinstance(o,list):
        for x in o: w(x)
w(d)
E
grep -n -A12 'ds004229' papers/manifest.yaml | head -40; cat papers/match/openneuro-ds004229.yaml
grep -n -i 'supplement\|github\|code' paper/*.txt | cut -c1-200
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
curl -sS -m 40 https://openneuro.org/crn/graphql -H 'content-type: application/json' -d '{"query":"{dataset(id:\"ds004229\"){name latestSnapshot{tag readme description{Name DatasetDOI ReferencesAndLinks HowToAcknowledge}}}}"}' | head -c 6000; echo; curl -sS -m 40 "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8835181/fullTextXML" | grep -oiE '(supplementary-material|github[^<"]*|osf\.io[^<"]*|xlink:href="[^"]*")' | grep -v 'doi.org\|pubmed' | sort | uniq -c | head -30
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > claims/mittag-2022.yaml <<'E'
# Claims for Mittag, Larson, Taulu, Clarke & Kuhl (2022), "Reduced Theta Sampling in Infants at
# Risk for Dyslexia across the Sensitive Period of Native Phoneme Learning", Int. J. Environ. Res.
# Public Health 19(3), 1180, doi:10.3390/ijerph19031180.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md (Reader, steps 1 to 4). The reader saw only the title and
# description of the dataset on the archive, and none of its data.
#
# Text read: the version of record as served by Europe PMC (PMC8835181, open access JATS), full
# text with Methods, tables and figure legends (paper/10.3390-ijerph19031180.txt). The text cites
# no supplement and none is recorded for it. No PDF was supplied, so the figures were not seen, and
# nothing here is read off a figure.
#
# Code: the paper links to no analysis code, so none was read. The Methods name MNE-Python 0.19.2,
# MaxFilter, FreeSurfer and statsmodels.
#
# The data the paper used. Final sample of 53 infants from English-speaking homes: 24 at 6 months
# (12 at risk for dyslexia, 12 control) and 29 at 12 months (14 at risk, 15 control). Three infants
# took part at both ages. Risk means a biological parent with diagnosed dyslexia and a further
# first-degree relative with dyslexia or reading problems. MEG: 306-channel Elekta Neuromag, 0.03
# to 330 Hz analog filter, 1.2 kHz, continuous head position, about 100 digitized head points.
# Stimulus: white noise with its amplitude modulated at a rate rising linearly from 2 to 80 Hz over
# 6 s, with 300 ms of unmodulated noise before and after (6.6 s in all), 1 to 1.2 s silence between
# stimuli, 65 dB SPL. Infants with fewer than 60 epochs were excluded. Behaviour: MacArthur-Bates
# CDI parent reports, infant form at 13 and 15 months (words understood, words produced, early,
# late and total gestures), toddler form at 18, 21, 24, 27 and 30 months. Parents: WASI-II and
# Woodcock-Johnson IV scores for 62 of 80 parents. SES: Hollingshead index for 46 of 53 families.
# The Data Availability Statement says the data are on a University of Washington server, on request.
#
# The locking measure, used by most claims ("locking" below), from Methods 2.6:
#   tSSS (8 s window, correlation limit 0.95), movement compensation, transformation to the median
#   head position, and cardiac suppression with two magnetometer and two gradiometer projectors.
#   Time-frequency responses (TFRs) of the stimulus AM envelope and of the sensor or source data by
#   Morlet wavelets, 2 to 80 Hz in 0.5 Hz steps, each of fixed 1 s duration, with a 40 ms lag
#   between stimulus and brain response. Each frequency z-scored against its baseline mean and
#   standard deviation. The TFR cropped to a band: theta 4-7, alpha 8-12, low beta 13-25, high beta
#   25-35, low gamma 35-50, high gamma 50-80 Hz. Per hemisphere, the variance in the cropped
#   stimulus TFR explained by the cropped TFRs of all its sensors (coefficient of multiple
#   correlation); in source space the same per vertex over its three orientations.
#   Source space: 14-month template MRI scaled to the digitized head, BEM from the inner skull, 4098
#   vertices per hemisphere, noise covariance from -0.2 to 0 s, minimum norm with dSPM,
#   regularization 1/9, depth weighting 0.8, free orientation.
#
# Details of that measure the paper leaves open, with the readings its text allows. The author runs
# those that could change an outcome:
#   O1 Order of averaging. The TFR is taken (a) of each infant's average over epochs ("evoked"
#      responses, steady-state), or (b) of single epochs and then averaged.
#   O2 Baseline of the z-score. The only baseline window given is -0.2 to 0 s, stated for the noise
#      covariance. Readings: (a) that window; (b) the whole silent interval before the stimulus
#      (1 s at least), as the wavelets last 1 s.
#   O3 Cropping. The TFR is cropped (a) in frequency only, keeping all times of the sweep; or (b) in
#      frequency and to the times when the modulation rate is in the band. The text says "cropping
#      the TFR to six different frequency bands", which fits (a) best; the remark that 2-3 Hz lasts
#      only 150 ms of the sweep is what allows (b).
#   O4 Value. The Methods call the measure "correlation coefficients (r2)" and "variance explained",
#      while the model formula names it "corr". Readings: (a) r2; (b) its square root, r.
#   O5 Space. The Methods say the left and right hemisphere sensors were correlated for the model;
#      the Results speak of "the entire brain surface" and Figure 3 is in source space. Readings:
#      (a) one value per hemisphere from its sensors; (b) the mean over a hemisphere's vertices.
#   Also not stated: the sensor type(s) used (magnetometers, gradiometers or both), epoch rejection,
#   any digital filter, whether the TFR holds power or amplitude (the Figure 2 legend says
#   "oscillatory power"), and whether 1 s is the full wavelet length or another width.
schema_version: 2
paper: doi:10.3390/ijerph19031180
claims:
- id: sec32-reliable-assr
  statement: White noise amplitude-modulated at a rate rising from 2 to 80 Hz evokes a reliable
    auditory steady-state response with high signal-to-noise ratio in every infant.
  source: Results 3.2, ASSR Reliability, sentence 1; Figure 2A and 2B
  quote: AM white noise ranging from 2 to 80 Hz evoked reliable ASSRs with high signal-to-noise
    ratio in all infants participating in this study.
  criterion: Per infant, the baseline z-scored TFR of the sensor data and the locking per hemisphere
    in each of the six bands, computed as in Methods 2.6 (opening comment). The paper gives no
    measure of reliability or signal-to-noise ratio, no test and no threshold, so what counts as
    reliable is open. The references its Methods do supply give two readings. (a) Against the
    baseline, the z-scored TFR is above zero (above the baseline mean) along the modulation rate of
    the stimulus, shifted by the 40 ms lag, in the temporal sensors; the example in Figure 2B is
    the right temporal sensor MEG2421. (b) Against the stimulus, the TFR correlates positively with
    the TFR of the stimulus AM in those sensors. Reproduced when the reading holds in every infant
    tested, and not reproduced when an infant lacks the response. The size of the z-score and of
    the locking is given for each infant, since the paper sets no level for high. The variance
    explained by many sensors is positive by construction and is not evidence by itself. Open
    details O1 to O4 apply, as does which sensors count as temporal beyond MEG2421. An outcome
    here rests on an assumption about the level that counts as reliable.
- id: fig2c-auditory-cortex-maximum
  statement: In the grand average over infants, the correlation of the source-space response with the
    stimulus modulation in the 3 to 5 Hz band is maximal in the auditory cortices.
  source: Figure 2C legend; Results 3.2, ASSR Reliability, sentence 2
  quote: surface map for grand-average (GA) 3–5 Hz band correlation confirming maximal locking of
    the AM stimulus in the auditory cortices
  criterion: Source-space locking per vertex as in Methods 2.6 (opening comment), with the TFR
    cropped to 3-5 Hz as the Figure 2 legend says, averaged over infants. Reproduced when the vertex
    with the largest value lies in auditory cortex in both hemispheres; partially reproduced when it
    does in one. The paper names no atlas or label for auditory cortex, so its extent is open. The
    readings are (a) Heschl's gyrus alone (primary auditory cortex) and (b) Heschl's gyrus with the
    superior temporal gyrus and plane. The 3-5 Hz band differs from the 4-7 Hz theta band of the
    analysis, and includes part of the 2-3 Hz range the Methods leave out; the map at 4-7 Hz is a
    variant. Open details O1 to O4 apply.
- id: fig3-theta-reduced-at-risk
  statement: Stimulus locking at theta (4-7 Hz) is lower in infants at risk for dyslexia than in
    control infants, with a model coefficient of -0.14.
  source: Results 3.3, LME Modelling; Table 2, row 4-7 Hz; Figure 3
  quote: Groups were significantly different at the theta band (4–7 Hz), with larger locking for
    control infants than for at-risk infants over the entire brain surface ( r = −0.14, n = 53, p <
    0.001)
  statistics:
  - about: group difference at 4-7 Hz (frequency by group term)
    test: linear mixed-effects model
    statistic: coefficient = -0.14, SE = 0.026, z = -5.387
    p: 0.001
    p_relation: "<"
    corrected: Bonferroni over six bands (threshold 0.0083)
    ci:
      level: 0.95
      low: -0.192
      high: -0.089
    n: 53 infants (26 at risk, 27 control)
  expected:
  - quantity: coefficient of the at-risk group at 4-7 Hz (at risk minus control), tolerance from the
      reported 95% confidence interval (-0.192 to -0.089)
    value: -0.14
    tolerance: 0.052
  criterion: Locking per infant, hemisphere and band as in Methods 2.6 (opening comment), in a linear
    mixed-effects model in statsmodels with the formula the Methods give, "corr ~ freq:group + freq
    + hemi + age". Bonferroni over the six bands (0.05/6 = 0.0083, Table 2 footnote). Reproduced when
    the coefficient is within tolerance and p < 0.0083; partially reproduced when it is negative
    with p < 0.0083 but outside the tolerance. The random effects are not stated. The readings are
    (a) a random intercept per infant, which the Methods suggest by calling the factors within
    subject, and (b) a random intercept per recording, which differs for the three infants
    seen at both ages. Open details O1 to O5 apply; the coefficient depends on O4 and O5 directly.
- id: disc41-theta-reduced-at-both-ages
  statement: Theta locking is weaker in at-risk than in control infants at 6 months and at 12 months.
  source: Discussion 4.1, paragraph 1, sentence 1; also Abstract and Introduction, last paragraph
  quote: Typical sampling at theta was reflected in stronger stimulus locking for control than for
    at-risk infants at 6 and 12 months.
  depends_on:
  - fig3-theta-reduced-at-risk
  criterion: The paper reports no test within either age. Its model has age as a main effect and no
    interaction of age with group (Methods 2.6), and Figure 3 collapses the ages. The readings are
    (a) the group effect at theta of that model, over both ages, which is the test of
    fig3-theta-reduced-at-risk; and (b) mean theta locking (over hemispheres) lower in the at-risk
    group within each age taken alone. For (b), the same model without the age term is fitted
    within each age, and its theta coefficient and p-value are given. Reproduced under (b) when the
    difference is negative at both ages, partially reproduced when at one. The paper gives no
    significance for the separate ages, so none is required.
- id: table2-alpha-beta-no-group-difference
  statement: At-risk and control infants do not differ in stimulus locking at alpha (8-12 Hz), low
    beta (13-25 Hz) or high beta (25-35 Hz) after Bonferroni correction.
  source: Results 3.3, LME Modelling, last sentence; Table 2, rows 8-12, 13-25 and 25-35 Hz
  quote: Results for the groups at other bands were nonsignificant after Bonferroni correction ( p =
    0.014–0.633).
  statistics:
  - about: group difference at 8-12 Hz
    test: linear mixed-effects model
    statistic: coefficient = -0.064, SE = 0.026, z = -2.46
    p: 0.014
    ci: {level: 0.95, low: -0.115, high: -0.013}
    n: 53 infants
  - about: group difference at 13-25 Hz
    test: linear mixed-effects model
    statistic: coefficient = -0.026, SE = 0.026, z = -1.002
    p: 0.316
    ci: {level: 0.95, low: -0.077, high: 0.025}
    n: 53 infants
  - about: group difference at 25-35 Hz
    test: linear mixed-effects model
    statistic: coefficient = 0.012, SE = 0.026, z = 0.477
    p: 0.633
    ci: {level: 0.95, low: -0.039, high: 0.064}
    n: 53 infants
  criterion: A claim of absence, judged on the paper's test, the model of fig3-theta-reduced-at-risk
    at the Bonferroni threshold 0.0083 (Table 2 footnote). Reproduced when none of the three
    frequency by group terms has p < 0.0083, and not reproduced when any does. The coefficients are
    given either way. The alpha difference is below 0.05 before correction in the paper.
- id: table2-gamma-no-group-difference
  statement: At-risk and control infants do not differ in stimulus locking at low gamma (35-50 Hz) or
    high gamma (50-80 Hz), against the authors' hypothesis.
  source: Discussion 4.2, sentence 1; Table 2, rows 35-50 and 50-80 Hz; Results 3.3
  quote: we found no significant differences between the groups for auditory sampling at gamma
  statistics:
  - about: group difference at 35-50 Hz
    test: linear mixed-effects model
    statistic: coefficient = -0.014, SE = 0.026, z = -0.539
    p: 0.59
    ci: {level: 0.95, low: -0.065, high: 0.037}
    n: 53 infants
  - about: group difference at 50-80 Hz
    test: linear mixed-effects model
    statistic: coefficient = -0.013, SE = 0.026, z = -0.488
    p: 0.626
    ci: {level: 0.95, low: -0.064, high: 0.038}
    n: 53 infants
  criterion: A claim of absence, judged on the paper's test, the model of fig3-theta-reduced-at-risk
    at the Bonferroni threshold 0.0083 (Table 2 footnote). Reproduced when neither frequency by group
    term has p < 0.0083, and not reproduced when either does. The coefficients are given either way.
- id: disc41-no-hemisphere-effect
  statement: Theta locking does not differ between the left and right hemispheres in control or in
    at-risk infants.
  source: Discussion 4.1, paragraph 3, sentence 1
  quote: We found no effects of hemisphere for theta locking in both control and at-risk infants
  criterion: A claim of absence for which the paper prints no statistic and names no separate test.
    Table 2 omits the hemisphere term. The only test of hemisphere in the Methods (2.6) is the
    main effect "hemi" in the model of fig3-theta-reduced-at-risk, over all bands and both groups, so
    the claim is judged on that term. Reproduced when it has p of 0.05 or more, and not
    reproduced below. The threshold is an assumption, as the paper states one only for the group
    terms. The cleaner test, left against right theta locking within each group, is shown as a
    variant, with the size of the difference.
- id: fig4-at-risk-left-theta-words-understood
  statement: In at-risk infants, stronger left-hemisphere theta locking goes with fewer words
    understood at 13 and at 15 months.
  source: Results 3.4, Correlations with Later Language Skills, paragraph 1, sentence 3; Figure 4
  quote: Left theta locking predicted the number of words understood in infants at risk for dyslexia
    at 13 (Pearson r = −0.468, n = 25, p = 0.018) and 15 months ( r = −0.481, n = 25, p = 0.015)
  statistics:
  - about: left theta locking against words understood at 13 months, at-risk infants
    test: Pearson correlation
    statistic: r = -0.468
    p: 0.018
    n: 25 infants
  - about: left theta locking against words understood at 15 months, at-risk infants
    test: Pearson correlation
    statistic: r = -0.481
    p: 0.015
    n: 25 infants
  expected:
  - {quantity: "Pearson r, left theta, words understood at 13 months, at risk", value: -0.468, tolerance: 0.047}
  - {quantity: "Pearson r, left theta, words understood at 15 months, at risk", value: -0.481, tolerance: 0.048}
  criterion: Pearson correlation across the at-risk infants of both ages together (Methods 2.7) between
    left-hemisphere theta locking (Methods 2.6, opening comment) and the CDI infant form count of
    words understood. Reproduced when both r are within tolerance with p < 0.05 (Figure 4 legend);
    partially reproduced when both are negative with p < 0.05 but one or both are outside, or when
    one of the two months holds. The paper mentions no correction for the number of correlations.
    Open details O1 to O5 apply. The paper does not say which infant is missing from n = 25.
- id: fig4-control-right-theta-words-understood
  statement: In control infants, stronger right-hemisphere theta locking goes with fewer words
    understood at 15 months.
  source: Results 3.4, Correlations with Later Language Skills, paragraph 1, sentence 3; Figure 4
  quote: right theta locking predicted the same measure in control infants at 15 months ( r =
    −0.449, n = 25, p = 0.024)
  statistics:
  - test: Pearson correlation
    statistic: r = -0.449
    p: 0.024
    n: 25 infants
  expected:
  - {quantity: "Pearson r, right theta, words understood at 15 months, control", value: -0.449, tolerance: 0.045}
  criterion: Test, threshold and open details as in fig4-at-risk-left-theta-words-understood, across
    the control infants of both ages, with right-hemisphere theta locking. Reproduced when r is
    within tolerance with p < 0.05; partially reproduced when r is negative with p < 0.05 but
    outside the tolerance.
- id: fig4-control-theta-gestures
  statement: In control infants, stronger theta locking goes with fewer gestures at 15 months, for all
    gestures and early gestures in both hemispheres and for late gestures in the right hemisphere.
  source: Results 3.4, Correlations with Later Language Skills, paragraph 1, sentence 5; Figure 4
  quote: >-
    left and right theta locking in control infants predicted the number of gestures at 15 months
    (left: r = −0.427, n = 25, p = 0.033; right: r = −0.452, n = 25, p = 0.023), with effects for
    both early (left: r = −0.421, n = 25, p = 0.036; right: r = −0.449, n = 25, p = 0.024) and late
    gestures (right: r = −0.403, n = 25, p = 0.046)
  statistics:
  - about: left theta against all gestures
    test: Pearson correlation
    statistic: r = -0.427
    p: 0.033
    n: 25 infants
  - about: right theta against all gestures
    test: Pearson correlation
    statistic: r = -0.452
    p: 0.023
    n: 25 infants
  - about: left theta against early gestures
    test: Pearson correlation
    statistic: r = -0.421
    p: 0.036
    n: 25 infants
  - about: right theta against early gestures
    test: Pearson correlation
    statistic: r = -0.449
    p: 0.024
    n: 25 infants
  - about: right theta against late gestures
    test: Pearson correlation
    statistic: r = -0.403
    p: 0.046
    n: 25 infants
  expected:
  - {quantity: "Pearson r, left theta, all gestures at 15 months, control", value: -0.427, tolerance: 0.043}
  - {quantity: "Pearson r, right theta, all gestures at 15 months, control", value: -0.452, tolerance: 0.045}
  - {quantity: "Pearson r, left theta, early gestures at 15 months, control", value: -0.421, tolerance: 0.042}
  - {quantity: "Pearson r, right theta, early gestures at 15 months, control", value: -0.449, tolerance: 0.045}
  - {quantity: "Pearson r, right theta, late gestures at 15 months, control", value: -0.403, tolerance: 0.04}
  criterion: Test, threshold and open details as in fig4-at-risk-left-theta-words-understood, across
    the control infants of both ages, with the CDI infant form counts of early gestures, late
    gestures and their sum (Methods 2.7). Reproduced when all five r are within tolerance with
    p < 0.05; partially reproduced when at least one is negative with p < 0.05.
- id: fig4-at-risk-left-theta-late-gestures
  statement: In at-risk infants, theta locking is linked to gestures only for the left hemisphere and
    late gestures, where stronger locking goes with fewer gestures.
  source: Results 3.4, Correlations with Later Language Skills, paragraph 1, sentence 6; Figure 4
    legend (15 months)
  quote: This result was less consistent for infants at risk for dyslexia, with left theta locking
    solely linked to late gestures ( r = −0.452, n = 25, p = 0.023).
  statistics:
  - test: Pearson correlation
    statistic: r = -0.452
    p: 0.023
    n: 25 infants
  expected:
  - {quantity: "Pearson r, left theta, late gestures at 15 months, at risk", value: -0.452, tolerance: 0.045}
  criterion: Test, threshold and open details as in fig4-at-risk-left-theta-words-understood, across
    the at-risk infants of both ages, with the gesture counts of fig4-control-theta-gestures.
    Reproduced when r for left theta and late gestures at 15 months is within tolerance with
    p < 0.05, and the other gesture correlations of the group (early and all, both hemispheres, and
    late in the right) have p of 0.05 or more; partially reproduced when the late gesture
    correlation is negative with p < 0.05 but another part fails.
- id: disc43-gesture-correlation-counts
  statement: Of twelve correlations between theta locking and gestures in each group, six are
    significant in control infants and one in at-risk infants.
  source: Discussion 4.3, paragraph 2, sentence 4
  quote: significances in ASSR-CDI correlations for gestures were more consistent in control infants
    (six out of twelve correlations reached significance), whereas they were less pronounced for
    at-risk infants, with only one out of twelve correlations reaching significance
  depends_on:
  - fig4-control-theta-gestures
  - fig4-at-risk-left-theta-late-gestures
  expected:
  - {quantity: significant gesture correlations of twelve in control infants, value: 6, tolerance: 0.6}
  - {quantity: significant gesture correlations of twelve in at-risk infants, value: 1, tolerance: 0.1}
  criterion: The paper does not list the twelve. The reading its Methods (2.7) allow is two hemispheres
    by three gesture scores (early, late, sum) by two months (13 and 15), each a Pearson correlation
    at p < 0.05 as in fig4-control-theta-gestures. The Results report only five significant ones in
    control infants, so the sixth is not identified. Reproduced when both counts match; partially
    reproduced when they do not but the control count is the larger.
- id: disc43-gesture-means-similar
  statement: The average number of gestures is similar in control and at-risk infants (33.44 and 36.64).
  source: Discussion 4.3, paragraph 2, last sentence
  quote: >-
    the average number of gestures was similar for both groups (control: 33.44; at-risk: 36.64)
  expected:
  - {quantity: mean number of gestures in control infants, value: 33.44, tolerance: 3.34}
  - {quantity: mean number of gestures in at-risk infants, value: 36.64, tolerance: 3.66}
  criterion: Mean over infants of the CDI infant form gesture sum. The month is not stated. The readings
    are (a) 15 months, the month the sentence before it and the Results discuss, (b) 13 months, and
    (c) both months together. Reproduced when both means are within tolerance under one reading. The
    paper gives no test or threshold for similar, so the values settle the claim and the difference
    is given.
- id: fig4-control-left-theta-combined-words
  statement: In control infants, stronger left-hemisphere theta locking goes with a lower percentile of
    combined words at 18, 21, 24 and 27 months.
  source: Results 3.4, Correlations with Later Language Skills, paragraph 2, sentence 1; Figure 4
  quote: a significant link between left theta locking in control infants and later percentile of
    combined words at 18 months ( r = −0.398, n = 26, p = 0.044), 21 months ( r = −0.412, n = 27, p =
    0.033), 24 months ( r = −0.421, n = 26, p = 0.032), and 27 months ( r = −0.421, n = 26, p = 0.032)
  statistics:
  - about: 18 months
    test: Pearson correlation
    statistic: r = -0.398
    p: 0.044
    n: 26 infants
  - about: 21 months
    test: Pearson correlation
    statistic: r = -0.412
    p: 0.033
    n: 27 infants
  - about: 24 months
    test: Pearson correlation
    statistic: r = -0.421
    p: 0.032
    n: 26 infants
  - about: 27 months
    test: Pearson correlation
    statistic: r = -0.421
    p: 0.032
    n: 26 infants
  expected:
  - {quantity: "Pearson r, left theta, combined words at 18 months, control", value: -0.398, tolerance: 0.04}
  - {quantity: "Pearson r, left theta, combined words at 21 months, control", value: -0.412, tolerance: 0.041}
  - {quantity: "Pearson r, left theta, combined words at 24 months, control", value: -0.421, tolerance: 0.042}
  - {quantity: "Pearson r, left theta, combined words at 27 months, control", value: -0.421, tolerance: 0.042}
  criterion: Test, threshold and open details as in fig4-at-risk-left-theta-words-understood, across
    the control infants of both ages, with the percentile of combined words on the CDI toddler form.
    That score is not among the subsections the Methods (2.7) list (words produced, irregular words,
    grammatical complexity, M3L). The readings are (a) the percentile for the form's question on
    whether the child combines words, which the wording fits best, and (b) the percentile of M3L, the
    listed score that measures word combinations. Reproduced when all four r are within tolerance
    with p < 0.05; partially reproduced when at least one is negative with p < 0.05.
- id: fig4-at-risk-left-theta-combined-words
  statement: In at-risk infants, stronger left-hemisphere theta locking goes with a lower percentile of
    combined words at 21 months, and not at the other months tested.
  source: Results 3.4, Correlations with Later Language Skills, paragraph 2, sentence 2; Figure 4
  quote: the same correlation pattern for at-risk infants at 21 months ( r = −0.515, n = 25, p =
    0.008), but not for the other measurement points
  statistics:
  - about: 21 months
    test: Pearson correlation
    statistic: r = -0.515
    p: 0.008
    n: 25 infants
  expected:
  - {quantity: "Pearson r, left theta, combined words at 21 months, at risk", value: -0.515, tolerance: 0.052}
  criterion: Test, threshold, score and open details as in fig4-control-left-theta-combined-words,
    across the at-risk infants of both ages. Reproduced when r at 21 months is within tolerance with
    p < 0.05 and the correlations at 18, 24, 27 and 30 months have p of 0.05 or more; partially
    reproduced when r at 21 months is negative with p < 0.05 but another part fails.
- id: disc43-words-understood-by-age
  statement: The link between theta locking and words understood comes from the 6-month-olds in the
    control group and from the 12-month-olds in the at-risk group.
  source: Discussion 4.3, paragraph 1, sentence 2
  quote: this effect likely stems from the 6-month-old infants in the control group, r = −0.566, n =
    11, p = 0.069; 12-month-old, p = 0.44 (15 months), and from the 12-month-old infants in the
    at-risk group, r = −0.473, n = 14, p = 0.087; 6-month-old, p = 0.133 (13 months), r = −0.57, n =
    14, p = 0.033; 6-month-old, p = 0.218 (15 months)
  statistics:
  - {about: "control, 6-month-olds, words at 15 months", test: Pearson correlation, statistic: r = -0.566, p: 0.069, n: 11 infants}
  - {about: "control, 12-month-olds, words at 15 months", test: Pearson correlation, p: 0.44}
  - {about: "at risk, 12-month-olds, words at 13 months", test: Pearson correlation, statistic: r = -0.473, p: 0.087, n: 14 infants}
  - {about: "at risk, 6-month-olds, words at 13 months", test: Pearson correlation, p: 0.133}
  - {about: "at risk, 12-month-olds, words at 15 months", test: Pearson correlation, statistic: r = -0.57, p: 0.033, n: 14 infants}
  - {about: "at risk, 6-month-olds, words at 15 months", test: Pearson correlation, p: 0.218}
  depends_on:
  - fig4-at-risk-left-theta-words-understood
  - fig4-control-right-theta-words-understood
  expected:
  - {quantity: "Pearson r, control 6-month-olds, words at 15 months", value: -0.566, tolerance: 0.057}
  - {quantity: "Pearson r, at-risk 12-month-olds, words at 13 months", value: -0.473, tolerance: 0.047}
  - {quantity: "Pearson r, at-risk 12-month-olds, words at 15 months", value: -0.57, tolerance: 0.057}
  criterion: The correlations of the two claims this depends on, split by age at MEG. The hemisphere is
    not restated here; it is taken as that of the pooled result (right for control, left for at risk),
    the effect the sentence explains. Reproduced when the three r are within tolerance and each has a
    smaller p-value than the other age group of the same infants and month; partially reproduced
    when only the order of the p-values holds. Significance is not required, as only one of the
    three is below 0.05 in the paper.
- id: disc43-gestures-by-age
  statement: The link between theta locking and gestures at 15 months comes from the 6-month-olds in the
    control group and from the 12-month-olds in the at-risk group.
  source: Discussion 4.3, paragraph 2, sentence 2
  quote: >-
    control infants were significant in their ASSR-CDI correlations at 6 months ( r = −0.566–−0.8, n =
    11, p = 0.003–0.07) but not at 12 months ( p = 0.347–0.848), whereas at-risk infants showed the
    reverse (12 months: r = −0.494, n = 14, p = 0.073; 6 months: p = 0.212)
  statistics:
  - {about: "control, 6-month-olds, strongest of the range", test: Pearson correlation, statistic: r = -0.8, p: 0.003, n: 11 infants}
  - {about: "control, 6-month-olds, weakest of the range", test: Pearson correlation, statistic: r = -0.566, p: 0.07, n: 11 infants}
  - {about: "control, 12-month-olds, lowest p of the range", test: Pearson correlation, p: 0.347}
  - {about: "control, 12-month-olds, highest p of the range", test: Pearson correlation, p: 0.848}
  - {about: "at risk, 12-month-olds", test: Pearson correlation, statistic: r = -0.494, p: 0.073, n: 14 infants}
  - {about: "at risk, 6-month-olds", test: Pearson correlation, p: 0.212}
  depends_on:
  - fig4-control-theta-gestures
  - fig4-at-risk-left-theta-late-gestures
  expected:
  - quantity: Pearson r, control 6-month-olds, middle of the reported range (-0.8 to -0.566); the
      tolerance spans the range widened by 10% of each bound (-0.88 to -0.509)
    value: -0.6945
    tolerance: 0.1855
  - {quantity: "Pearson r, at-risk 12-month-olds, late gestures", value: -0.494, tolerance: 0.049}
  criterion: The correlations of the two claims this depends on, split by age at MEG. The paper does not
    list which control correlations form the range. The readings are (a) the five significant in the
    pooled control group in the Results, and (b) all six at 15 months (two hemispheres by early, late
    and all gestures). For at risk it is left theta and late gestures, the only pooled effect.
    Reproduced when under one reading every control r at 6 months is in the widened range, the
    at-risk r at 12 months is within tolerance, and no correlation of the other age has p < 0.05;
    partially reproduced when this holds in one of the two risk groups. The paper calls the control
    range significant although it runs to p = 0.07, so p < 0.05 is not required of each.
- id: disc43-combined-words-by-age
  statement: The link between theta locking and the percentile of combined words at 18 to 27 months
    comes from the 12-month-olds, and not the 6-month-olds, in both groups.
  source: Discussion 4.3, paragraph 3, sentence 1
  quote: it stemmed from the 12-month-old data ( r = −0.464–−0.536, n = 14–15, p = 0.048–0.12) and not
    from the 6-month-old data ( p = 0.12–0.19) in both groups
  statistics:
  - {about: "12-month-olds, strongest correlation and lowest p of the ranges", test: Pearson correlation, statistic: r = -0.536, p: 0.048, n: 14 to 15 infants}
  - {about: "12-month-olds, weakest correlation and highest p of the ranges", test: Pearson correlation, statistic: r = -0.464, p: 0.12, n: 14 to 15 infants}
  - {about: "6-month-olds, lowest p of the range", test: Pearson correlation, p: 0.12}
  - {about: "6-month-olds, highest p of the range", test: Pearson correlation, p: 0.19}
  depends_on:
  - fig4-control-left-theta-combined-words
  - fig4-at-risk-left-theta-combined-words
  expected:
  - quantity: Pearson r, 12-month-olds, middle of the reported range (-0.536 to -0.464); the tolerance
      spans the range widened by 10% of each bound (-0.59 to -0.418)
    value: -0.504
    tolerance: 0.086
  criterion: The correlations of the two claims this depends on, split by age at MEG. The paper does not
    list which ones form the ranges. The readings are (a) the five significant in the pooled groups
    (control at 18, 21, 24 and 27 months, at risk at 21 months), and (b) both groups at all four
    months. Reproduced when under one reading every r of the 12-month-olds is in the widened range and
    no correlation of the 6-month-olds has p < 0.05; partially reproduced when all r of the
    12-month-olds are negative with smaller p-values than those of the 6-month-olds.
- id: table1-parents-with-dyslexia-poorer
  statement: Parents with dyslexia score lower than control parents on verbal IQ, reading, basic reading,
    spelling and long-term retrieval, and read words and pseudowords more slowly, among parents of
    both 6- and 12-month-old infants.
  source: Results 3.1, Cognitive Testing; Table 1
  quote: showed significantly poorer, yet above average, VCIs and were significantly different from
    control parents in reading (LW; PC), basic reading (LW; WA), reading speed for words and
    pseudowords, spelling, and long-term retrieval
  statistics:
  - {about: "VCI, parents of 6-month-olds", test: ANOVA, statistic: F = 4.270, p: 0.048, n: 8 parents with dyslexia and 22 control parents}
  - {about: "reading, parents of 6-month-olds", test: ANOVA, statistic: F = 12.616, p: 0.001, n: 8 and 22 parents}
  - {about: "basic reading, parents of 6-month-olds", test: ANOVA, statistic: F = 11.384, p: 0.002, n: 8 and 22 parents}
  - {about: "reading speed (words), parents of 6-month-olds", test: ANOVA, statistic: F = 4.459, p: 0.044, n: 8 and 22 parents}
  - {about: "reading speed (pseudowords), parents of 6-month-olds", test: ANOVA, statistic: F = 4.296, p: 0.048, n: 8 and 22 parents}
  - {about: "spelling, parents of 6-month-olds", test: ANOVA, statistic: F = 6.998, p: 0.013, n: 8 and 22 parents}
  - {about: "long-term retrieval, parents of 6-month-olds", test: ANOVA, statistic: F = 4.755, p: 0.038, n: 8 and 22 parents}
  - {about: "VCI, parents of 12-month-olds", test: ANOVA, statistic: F = 4.915, p: 0.034, n: 10 parents with dyslexia and 22 control parents}
  - {about: "reading, parents of 12-month-olds", test: ANOVA, statistic: F = 12.383, p: 0.001, n: 10 and 22 parents}
  - {about: "basic reading, parents of 12-month-olds", test: ANOVA, statistic: F = 21.417, p: 0.001, p_relation: "<", n: 10 and 22 parents}
  - {about: "reading speed (words), parents of 12-month-olds", test: ANOVA, statistic: F = 21.172, p: 0.001, p_relation: "<", n: 10 and 22 parents}
  - {about: "reading speed (pseudowords), parents of 12-month-olds", test: ANOVA, statistic: F = 25.987, p: 0.001, p_relation: "<", n: 10 and 22 parents}
  - {about: "spelling, parents of 12-month-olds", test: ANOVA, statistic: F = 26.571, p: 0.001, p_relation: "<", n: 10 and 22 parents}
  - {about: "long-term retrieval, parents of 12-month-olds", test: ANOVA, statistic: F = 5.727, p: 0.023, n: 10 and 22 parents}
  criterion: For each of the seven measures and each infant age, the F test of Table 1 between parents
    with dyslexia and control parents. The table prints F without naming the test; its footnote e
    names an ANCOVA for the values after controlling for FSIQ-2, so the uncontrolled F is read as a
    one-way ANOVA. The threshold is not stated and is taken as 0.05, which every uncontrolled value
    meets. Reproduced when all fourteen have p < 0.05 in the stated direction (reading speed is in
    seconds, so higher is poorer); partially reproduced when at least half do. The ANCOVA is a
    variant; in the paper it leaves several measures above 0.05 (VCI in the 12-month group,
    reading speeds in the 6-month group, long-term retrieval in both). The degrees of freedom in the
    footnotes, F(1,29) and F(1,31), are one more than the 30 and 32 parents allow for the
    uncontrolled test.
- id: table1-parents-matched
  statement: Parents with dyslexia and control parents do not differ in age, sex ratio or full-scale IQ.
  source: Results 3.1, Cognitive Testing; Table 1, rows Age, Sex ratio and FSIQ-2
  quote: Parents with dyslexia did not significantly differ from control parents in age, gender, and
    FSIQ-2
  statistics:
  - {about: "age, parents of 6-month-olds", test: ANOVA, statistic: F = 0.164, p: 0.689, n: 8 parents with dyslexia and 22 control parents}
  - {about: "sex ratio, parents of 6-month-olds", test: Pearson's chi-square, statistic: chi2(1) = 0.368, p: 0.544, n: 8 and 22 parents}
  - {about: "FSIQ-2, parents of 6-month-olds", test: ANOVA, statistic: F = 0.601, p: 0.445, n: 8 and 22 parents}
  - {about: "age, parents of 12-month-olds", test: ANOVA, statistic: F = 2.545, p: 0.121, n: 10 parents with dyslexia and 22 control parents}
  - {about: "sex ratio, parents of 12-month-olds", test: Pearson's chi-square, statistic: chi2(1) = 0.681, p: 0.409, n: 10 and 22 parents}
  - {about: "FSIQ-2, parents of 12-month-olds", test: ANOVA, statistic: F = 3.594, p: 0.068, n: 10 and 22 parents}
  criterion: A claim of absence, judged on the tests of Table 1 for each infant age, the F test (read as
    a one-way ANOVA, see table1-parents-with-dyslexia-poorer) for age and FSIQ-2 and Pearson's
    chi-square for sex. The threshold is not stated and is taken as 0.05. Reproduced when none of
    the six has p < 0.05, and not reproduced when any does. The differences are given either way.
- id: methods-infant-groups-matched
  statement: At-risk and control infants do not differ in age at test or sex at either age, nor their
    families in socioeconomic status.
  source: Methods 2.1, Participants, paragraph 2, last sentence; Methods 2.3, Socioeconomic Status
  quote: Mean age and gender were not significantly different between at-risk and control infants ...
    Two-way ANOVA yielded no significant differences in SES between groups ( p = 0.7) and ages ( p =
    0.169)
  statistics:
  - {about: "age, 6-month-olds", test: one-way ANOVA, p: 0.135, n: 12 at-risk and 12 control infants}
  - {about: "age, 12-month-olds", test: one-way ANOVA, p: 0.457, n: 14 at-risk and 15 control infants}
  - {about: "sex, 6-month-olds", test: Pearson's chi-square, statistic: chi2(1) = 0.0, p: 1.0, n: 12 and 12 infants}
  - {about: "sex, 12-month-olds", test: Pearson's chi-square, statistic: chi2(1) = 0.042, p: 0.837, n: 14 and 15 infants}
  - {about: "SES, at-risk against control", test: two-way ANOVA, p: 0.7, n: 46 of 53 families}
  - {about: "SES, families of 6- against 12-month-olds", test: two-way ANOVA, p: 0.169, n: 46 of 53 families}
  criterion: A claim of absence, judged on the paper's tests (Methods 2.1 and 2.3), one-way ANOVA of age
    and Pearson's chi-square of sex between risk groups within each age, and a two-way ANOVA of the
    Hollingshead index on risk group and age. The threshold is not stated and is taken as 0.05.
    Reproduced when no test has p < 0.05, and not reproduced when any does. The differences are given
    either way. Whether the two-way ANOVA includes the interaction is not stated; both are run.
E
python tools/claims_check.py claims/mittag-2022.yaml paper/10.3390-ijerph19031180.txt
grep -n -i 'rather\|—' claims/mittag-2022.yaml
python3 - <<'E'
import yaml
c=yaml.safe_load(open('claims/mittag-2022.yaml'))['claims']
print(len(c),*[sum(k in x for x in c) for k in('quote','statistics','criterion','expected')])
ids={x['id'] for x in c}; print([d for x in c for d in x.get('depends_on',[]) if d not in ids])
# printed r, n -> p consistency
from math import sqrt
try:
    from scipy import stats
    for r,n in [(.468,25),(.481,25),(.449,25),(.427,25),(.452,25),(.403,25),(.398,26),(.412,27),(.421,26),(.515,25),(.566,11),(.8,11),(.464,14),(.464,15),(.536,14)]:
        print(r,n,round(2*stats.t.sf(r*sqrt((n-2)/(1-r*r)),n-2),3))
except ImportError: print('no scipy')
E
git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

The claims file passes the checker with 0 problems. I'm correcting one sentence: the paper gives the three infants seen at both ages for the recruited sample, not the final 53.

**Agent calls Bash**

```bash
python3 - <<'E'
p='claims/mittag-2022.yaml'; s=open(p).read()
for a,b in [("""(12 at risk for dyslexia, 12 control) and 29 at 12 months (14 at risk, 15 control). Three infants
# took part at both ages. Risk means""","""(12 at risk for dyslexia, 12 control) and 29 at 12 months (14 at risk, 15 control). Three of the
# infants recruited (31 and 48) took part at both ages; whether they are in the final sample is not
# said. Risk means"""),
("which differs for the three infants\n    seen at both ages.","which differs only if infants\n    seen at both ages (three of those recruited) are in the final sample.")]:
    assert s.count(a)==1; s=s.replace(a,b)
open(p,'w').write(s)
E
python tools/claims_check.py claims/mittag-2022.yaml paper/10.3390-ijerph19031180.txt; git diff --stat
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/mittag-2022.yaml`, and the checker reports 0 problems. Nothing is committed.

**Text read**
- I read the version of record from Europe PMC (PMC8835181, JATS full text), including the Methods, tables and figure legends.
- The text cites no supplement. No PDF was supplied, so I did not see the figures and took nothing from them.
- The paper links to no analysis code, so I read none.

**Claims**

There are 21 claims:

| Field | Claims |
|---|---|
| Quote | 21 |
| Statistics | 15 |
| Criterion | 21 |
| Expected values | 12 |

They cover:
- response reliability and where locking is strongest
- the group differences by frequency band
- the hemisphere and age statements
- the correlations with later language scores, pooled and split by age
- the tests of the parents and the group matching

**Details the paper leaves open, with the readings named**
- **Averaging:** time-frequency responses of the averaged epochs, or of single epochs then averaged.
- **Baseline for z-scoring:** -0.2 to 0 s, or the whole silent interval before the stimulus.
- **Band cropping:** in frequency only, or in frequency and time.
- **Locking value:** r², or r.
- **Space:** sensors per hemisphere, or the mean over source vertices.
- **"Reliable" response:** the paper gives no measure or threshold. The readings are a response above baseline, or a positive correlation with the stimulus. Any outcome rests on an assumption.
- **Auditory cortex:** Heschl's gyrus alone, or with the superior temporal gyrus and plane.
- **Random effects in the model:** an intercept per infant, or per recording.
- **Reduced theta "at 6 and 12 months":** the pooled model, or the difference within each age. The paper reports no test by age.
- **Percentile of combined words:** the form's question on combining words, or M3L.
- **Month of the gesture means:** 15 months, 13 months, or both.
- **Age-split ranges:** the correlations significant in the pooled groups, or all of them.
- **SES test:** a two-way ANOVA with or without the interaction.
- **No readings to list:** sensor type, epoch rejection, digital filter, power or amplitude, and the wavelet width definition are noted as not stated.

**Missing or inconsistent in the paper**
- No statistic is given for the absence of a hemisphere effect. I judge it on the model's hemisphere term, with 0.05 as an assumed threshold.
- The Discussion counts six significant gesture correlations in controls, but the Results list five.
- The degrees of freedom in the Table 1 footnotes are one more than the parent counts allow.

**Limit for the attempt**

The archive describes the dataset as MEG from a single infant. On that description, only the reliability claim looks testable, and only in that infant. The paper says the full data are held at the University of Washington, on request.

## End of run

11 turns, 3 minutes, $1.13 at API prices, result: success.
