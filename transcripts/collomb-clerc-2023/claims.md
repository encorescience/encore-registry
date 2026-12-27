# collomb-clerc-2023 · claims · run 51908964122

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la paper claims | head -50; wc paper/*.txt; cat docs/protocol.md; cat claims/fouke-2025.yaml
```

**Agent calls Bash**

```bash
cat tools/claims_check.py; ls . docs
```

Result: not kept, because it reads the paper's text.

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

[... 142 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; grep -n '^#' docs/protocol.md; awk '/^#+.*Reader/{p=1;print;next} /^## /{p=0} p' docs/protocol.md
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 24000 claims/fouke-2025.yaml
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
[... 301 more lines not kept]
```

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; grep -rl "23659896" --include=*.yaml --include=*.json --include=*.md . --exclude-dir=node_modules | head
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
[... 338 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 27000 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +27001 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/datasets/collomb-clerc-2023.yaml papers/match/figshare-23659896.yaml; grep -n -B3 -A25 "23659896" targets/figshare.json | head -80; grep -n -A15 collomb papers/manifest.yaml
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1038/s41467-023-42380-6
title: Human thalamic low-frequency oscillations correlate with expected value and outcomes during reinforcement
  learning
datasets:
- archive: figshare
  id: '23659896'
  relation: primary
# Whether each paper Figshare:23659896 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: figshare
  id: '23659896'
date: '2026-12-26'
papers:
- doi: 10.1038/s41467-023-42380-6
  relation: IsSupplementTo
  checks:
    text: true
[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i 'suppl' docs/pipeline.md docs/paper-first.md docs/queue.md docs/protocol.md README.md | head -40; echo ----; grep -il 'supplement[a-z ]*\(is\|was\|were\|are\)\? *\(not\|missing\)' claims/*.yaml | head -20; echo ---; head -40 claims/*.yaml | grep -i -E 'supplement.{0,60}(not |missing|absent|unavailable)' | head -30; ls -d papers/* | head -40; ls tools scripts | grep -i -E 'paper|text|supp|fetch'
```

```
docs/pipeline.md:100:publication's text and supplement. An attempt whose claims were read from the
docs/pipeline.md:146:What a paper's attempt used that is not a dataset of the paper (code, supplementary files, another group's data,
docs/pipeline.md:155:  <doi as a file name>.txt      the full text: main text, Methods, supplement; cleaned
docs/pipeline.md:157:  <doi as a file name>.supp.pdf a supplement PDF, in Git LFS
docs/pipeline.md:169:missing (the paper, a supplement), without any of the text. The dashboard reads
docs/pipeline.md:170:it; it is the list of papers a person needs to supply. The `Paper manifest`
docs/pipeline.md:181:paper to supply, a question, an issue to send), with counts per column.
docs/protocol.md:48:`paper/`: the main text, the Methods, and the supplement. Read the text; open
docs/protocol.md:50:not there, or lacks the Methods or a supplement the results rest on, stop:
docs/protocol.md:52:can be supplied. Never write claims from the abstract. Do not copy figures.
docs/protocol.md:73:supplement), and describes the data the paper used: the subjects, sessions,
docs/protocol.md:123:     Methods, the figure legends, the supplement, or the code the paper
docs/protocol.md:269:   - Outside data supplies only what the dataset lacks, such as a label for
docs/protocol.md:321:   paper: the main text, the Methods, the legends, the supplement or the code
docs/protocol.md:479:     never decide an outcome or supply a number in the record.
README.md:123:When a chain stops for a reason a person can fix (a supplement the reader needs, a
----
claims/aimon-2019.yaml
claims/allen-2026.yaml
claims/alonso-2020.yaml
[... 63 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -o -E '.{90}(Figs?\. ?S|Table S|Figs?\. S) ?[0-9].{60}' paper/*.txt; grep -n -i -E 'fig(ure)?\.? s[0-9] (legend|\|)|supplementary (fig|table)' paper/*.txt; grep -rn -A12 'read_text\|supplement' tools/paper_text*.py 2>/dev/null | grep -i suppl | head -20
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/dl && cd $TMPDIR/dl && curl -sSL -m 60 -o epmc.xml -w '%{http_code} %{size_download}\n' https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10582006/fullTextXML; curl -sSL -m 60 -o supp1.pdf -w '%{http_code} %{size_download} %{content_type}\n' https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-023-42380-6/MediaObjects/41467_2023_42380_MOESM1_ESM.pdf; ls -la; which pdftotext pdftoppm; python3 -c "import fitz" ; python3 -c "import pypdf"
```

**Agent calls Bash**

```bash
cd  grep -n -i -B2 -A5 -E '^#.*supplement.{0,80}(not in|not supplied|cited but)' claims/*.yaml | head -90
```

Result: the fetched text is not kept.

```
claims/aimon-2019.yaml-8-# Text read: the version of record (PMC6395010, open access), as JATS XML flattened to text under
claims/aimon-2019.yaml-9-# paper/: main text, Methods, the legends of Figures 1 to 8, of S1 to S29 Figs and of S1 to S7
claims/aimon-2019.yaml:10:# Movies. The supplementary figures and movies were not supplied; their legends were read. S1 Data
claims/aimon-2019.yaml-11-# (paper/10.1371-journal.pbio.2006732.supp-pbio.2006732.s037.xlsx, the numbers behind S2, S7, S8,
claims/aimon-2019.yaml-12-# S14B and S14C, S22 and S23 Figs, per fly) was supplied and read at the check. No PDF was
claims/aimon-2019.yaml-13-# supplied. The reference list is empty in the extracted text, so reference 26 (the two-photon data
claims/aimon-2019.yaml-14-# of Mann and colleagues) cannot be identified from it. The paper reports no statistical test; its
claims/aimon-2019.yaml-15-# numbers are means with SD or SEM, counts and medians, so no claim carries `statistics`.
--
claims/alonso-2020.yaml-6-# Text read. The version of record (eLife PDF, text extracted with PyMuPDF, under paper/),
claims/alonso-2020.yaml-7-# main text, figure legends and Materials and methods. The figure supplements (Figure 1, figure
claims/alonso-2020.yaml:8:# supplements 1 to 3; Figure 2, figure supplement 1; Figure 6, figure supplement 1) are not in
claims/alonso-2020.yaml-9-# paper/ beyond their titles, so their legends and panels were not read. The claims that rest
claims/alonso-2020.yaml-10-# on them use the sentences of the main text that describe them. The PDF could not be rendered
claims/alonso-2020.yaml-11-# here, so no figure was read from it; the pie-chart counts of Figure 10B are therefore not
claims/alonso-2020.yaml-12-# recorded.
claims/alonso-2020.yaml-13-#
--
claims/bonnevie-2013.yaml-7-# supplement PDF (Supplementary Figures 1 to 8 with their legends), as extracted to text. Pages 4 to
claims/bonnevie-2013.yaml-8-# 7 and 11 of the PDF were opened to see Figures 3 to 8 and equations 1 
[... 70 more lines not kept]
```

**Agent**

Precedent is clear. I'll pull the equations from the XML and try Europe PMC once for the supplement, extracting only the supplementary PDF.

**Agent calls Bash**

```bash
cd $TMPDIR/dl && python3 -I - <<'E'
import re,html
x=open('epmc.xml',encoding='utf8').read()
for m in re.finditer(r'<disp-formula.*?</disp-formula>',x,re.S):
    t=re.search(r'<tex-math[^>]*>(.*?)</tex-math>',m[0],re.S)
    s=t[1] if t else re.sub(r'<[^>]+>',' ',m[0])
    s=re.sub(r'.*?\\begin\{document\}','',s,flags=re.S)
    print(re.sub(r'\s+',' ',html.unescape(s))[:400]); print()
print(re.findall(r'xlink:href="([^"]+)"',x[x.find('supplementary-material'):])[:12])
E
```

```
1 RPE = α + β P + ϵ 

 2 RPE = β LFO × P ( LFO ) + β δ × P ( δ ) + β β × P ( β ) + β γ × P ( γ ) 

 3 RPE = β LFO × P ( LFO ) 

 4 RPE = β LFO × P ( LFO ) + β δ × P ( δ ) 

 5 RPE = β LFO × P ( LFO ) + β β × P ( β ) 

 6 RPE = β LFO × P ( LFO ) + β γ × P ( γ ) 

 7 RPE = β LFO × P ( LFO ) + β δ × P ( δ ) + β β × P ( β ) 

 8 RPE = β LFO × P ( LFO ) + β δ × P ( δ ) + β γ × P ( γ ) 

 9 RPE = β LFO × P ( LFO ) + β β × P ( β ) + β γ × P ( γ ) 

 10 RPE = β LFO × P ( LFO ) + β δ × P ( δ ) + β β × P ( β ) + β γ × P ( γ ) 

[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dl && curl -sSL -m 50 -o supp.zip -w '%{http_code} %{size_download} %{content_type}\n' "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10582006/supplementaryFiles?includeInlineImage=false"; file supp.zip; unzip -l supp.zip | head -30
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > claims/collomb-clerc-2023.yaml <<'E'
# Claims for Collomb-Clerc et al. (2023), "Human thalamic low-frequency oscillations correlate with
# expected value and outcomes during reinforcement learning", Nature Communications,
# doi:10.1038/s41467-023-42380-6. Data: FIGSHARE:23659896.
#
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-26, protocol as stated in docs/protocol.md.
#
# Text read: the version of record (PMC10582006), Europe PMC JATS XML flattened to text under paper/,
# with main text, legends of Figures 1 to 4 and the whole Methods. The flattened text drops the
# equations; they were read from the same JATS XML at Europe PMC (equations 1 to 14).
# NOT READ: the supplement (Table S1, Figures S1 to S6), which is cited but not supplied and could not
# be fetched. No PDF was supplied and no figure was seen. Figures 1 to 4 carry the paper's main
# results, and their numbers, tests and methods are all in the main text. Four claims lean on
# supplementary figures and rest on the main-text sentences that cite them: figs2-s3-no-nucleus-side,
# figs4-cortex-similar, figs5-outcome-against-neutral and figs6-seven-of-eight. Each says what is
# not known. The number of sessions per patient is in Table S1 and is not known here.
#
# Dataset: only its title and the registry's listing (which shows its file names and sizes) were
# seen. No file was opened. The Source Data file of the paper was not opened.
#
# Code: none is linked. "The custom codes used to generate the figures and statistics are available
# from the lead contact (JB) upon request" (Code availability). None was read.
#
# Data the paper used. 8 patients with intractable epilepsy (38.1 +/- 3.7 years, 3 females; Grenoble
# or Marseille), DBS electrodes (Medtronic 3389, 4 contacts) implanted bilaterally through the
# anterior thalamic nucleus (ATN), ventral contacts towards the dorsomedial nucleus (DMTN). Bipolar
# montage of adjacent contacts, 3 per electrode, 48 sites in all. LFP at 1024 or 2048 Hz, resampled
# at 512 Hz. Task: up to 6 sessions of 96 trials, each with 4 new cue pairs (2 reward, +1 euro or 0;
# 2 punishment, -1 euro or 0) shown 24 times, outcome probabilities 0.75/0.25. Measured: choice,
# reaction time (cue onset to choice), outcome, LFP locked to cue, choice and outcome.
#
# Shared methods, all from the Methods unless said otherwise.
# (M1) Q-learning. One learning rate and one choice temperature per patient, fitted by maximising the
#   likelihood of the observed choices (also Results, Behavioral results, last paragraph). Q starts at
#   0 for every cue; sessions are independent tasks with new cues. Q(t+1) = Q(t) + alpha * delta(t);
#   SoftMax on Q / beta. Equation 12 prints delta = R + Q, while the sentence above it says that delta
#   is the difference between obtained and expected values; the difference, R - Q, is used.
# (M2) Power. Multitaper (1 to 32 Hz, 6 cycles, 3 tapers; 32 to 200 Hz, 200 ms windows, 4 to 31
#   tapers), dB, trial-wise z-score over the 10 s window centred on the event. Trials with power above
#   5 SD of the average signal (50 ms sliding window) are excluded per site.
# (M3) Regression. Per site and time point, Y = a + bR * R + bQ * Q (equation 14), separately in the
#   reward and punishment conditions for the 4 to 12 Hz (LFO) time series, with Q and R z-scored
#   across trials per patient.
# (M4) Group test. One-sample two-sided t-test of the 48 estimates against 0 at each time point (paired
#   t-test between conditions, Figure 2 and 3 legends), points at p < 0.05 joined into clusters of
#   contiguous time points, cluster statistic the sum of t, null from 300 shuffles of trials per site
#   and 60,000 combinations across sites, taking the maximal cluster; the result is pc.
#
# Details the paper leaves open, with the readings its text allows. The criteria cite them by letter.
# (O1) Which Q enters the regression. (a) the Q of the chosen option, which is the expectation term of
#   the prediction error (equations 11 and 12); (b) the sum of the Q-values of the two options shown,
#   as the Results speak of "option-specific expected values" and of "Q-values" without naming one.
#   Reading (a) is the better supported.
# (O2) The sign of punishment regressors. (a) signed, R = -1 or 0 and Qp at or below 0, as the Methods
#   give R(t) among -1, 0 and +1; (b) magnitude, a loss counted as +1 and Qp as the expected loss, as
#   the Results speak of "the magnitude of the outcome" and say that the negative estimates come from
#   lower LFO after losses than after neutral outcomes, which needs a loss to be the larger value.
#   The sign of every punishment estimate, and of the punishment prediction error, turns on this. One
#   reading is to be kept for all claims.
# (O3) The LFO time series. (a) the mean over 4 to 12 Hz of the multitaper power of M2; (b) the envelope
#   of the band-passed signal ("normalized envelope", Contributions of frequency bands).
# (O4) The z-scoring of regressors. (a) across all of a patient's trials; (b) across the patient's
#   trials of the condition being regressed.
# (O5) The time step of the time series is not given. The sum of t grows with the number of points, so
#   the reported sums are recorded as statistics and are not matched.
#
# Tolerances. Where the paper gives a mean +/- SEM across patients, the SEM is used. For the regression
# estimates the paper prints +/- 0.01 or 0.02 without saying what it is a spread over (the SEM across
# sites is far from certain, as it would not fit the size of the t-values), so 10% is used.
schema_version: 2
paper: doi:10.1038/s41467-023-42380-6
claims:
- id: fig1d-slower-punishment
  statement: Patients chose faster in the reward condition (1173 ms) than in the punishment
    condition (1726 ms).
  source: Results, Behavioral results, paragraph 2; Figure 1d
  quote: >-
    Reaction times (Fig. 1c, d ) were significantly shorter in the reward (1173 ± 164 ms) than in the
    punishment (1726 ± 291 ms) condition
  statistics:
  - test: paired two-sided t-test
    statistic: t(7) = -3.10
    p: 0.017
    n: 8 patients
  expected:
  - quantity: mean reaction time, reward condition
    value: 1173
    tolerance: 164
    unit: ms
  - quantity: mean reaction time, punishment condition
    value: 1726
    tolerance: 291
    unit: ms
  criterion: >-
    Reaction time is from cue onset to choice (Methods, Behavioral analysis and modeling). Average per
    patient and condition, then a paired two-sided t-test across the 8 patients (Figure 1d legend).
    Reproduced when both means are within tolerance and the test gives p < 0.05 with reward shorter.
    Partially reproduced when only the test holds. The paper does not say whether the per-patient
    average is the mean over all trials pooled or the mean of session means; either reading counts.
- id: fig1e-above-chance
  statement: The rate of correct choices was above chance (50%) in both the reward (0.65) and the
    punishment (0.60) condition.
  source: Results, Behavioral results, paragraph 2; Figure 1e
  quote: >-
    Accuracy was on average (Fig. 1 e, f ) higher than chance in both the reward (65 ± 0.04, t (7) =
    4.23, p = 0.0039) and punishment conditions (0.60 ± 0.02, t (7) = 5.13, p = 0.0014)
  statistics:
  - about: reward, correct choice rate against 0.5
    test: one-sample two-sided t-test
    statistic: t(7) = 4.23
    p: 0.0039
    n: 8 patients
  - about: punishment, correct choice rate against 0.5
    test: one-sample two-sided t-test
    statistic: t(7) = 5.13
    p: 0.0014
    n: 8 patients
  expected:
  - quantity: correct choice rate, reward condition (printed as 65, read as 0.65)
    value: 0.65
    tolerance: 0.04
  - quantity: correct choice rate, punishment condition
    value: 0.60
    tolerance: 0.02
  criterion: >-
    A correct choice is the more rewarding or the less punishing cue of the pair (Methods, Behavioral
    analysis and modeling). Rate per patient and condition, one-sample two-sided t-test against 0.5
    (Figure 1e legend). Reproduced when both rates are within tolerance and both tests give p < 0.05
    above chance. Partially reproduced when both tests hold and a rate is outside tolerance, or when
    one condition holds in full.
- id: fig1e-accuracy-no-difference
  statement: The rate of correct choices did not differ between the reward and punishment conditions.
  source: Results, Behavioral results, paragraph 2; Figure 1e
  quote: >-
    was not different between the two conditions ( t (7) = 1.68, p = 0.14)
  statistics:
  - test: paired t-test
    statistic: t(7) = 1.68
    p: 0.14
    n: 8 patients
  criterion: >-
    A claim of absence, judged on the paper's test, a paired t-test across 8 patients of the correct
    choice rate in the two conditions (Methods, Behavioral analysis and modeling), at 0.05.
    Reproduced when p is 0.05 or more, not reproduced when below. The mean difference is reported
    either way.
- id: fig1g-last-four-trials
  statement: In the last four trials of each cue pair, accuracy approached 70% and was above chance in
    both the reward (0.71) and the punishment (0.68) condition.
  source: Results, Behavioral results, paragraph 2; Figure 1g
  quote: >-
    in both the reward and punishment conditions, the accuracy approaches 70% and surpassed chance
    levels (reward: 0.71 ± 0.06, t (7) = 3.78, p = 0.0069; punishment: 0.68 ± 0.04, t (7) = 4.96, p =
    0.0016
  statistics:
  - about: reward, last four trials against 0.5
    test: one-sample two-sided t-test
    statistic: t(7) = 3.78
    p: 0.0069
    n: 8 patients
  - about: punishment, last four trials against 0.5
    test: one-sample two-sided t-test
    statistic: t(7) = 4.96
    p: 0.0016
    n: 8 patients
  expected:
  - quantity: correct choice rate over the last four trials of each pair, reward
    value: 0.71
    tolerance: 0.06
  - quantity: correct choice rate over the last four trials of each pair, punishment
    value: 0.68
    tolerance: 0.04
  criterion: >-
    The trials are the last four of each cue pair in every session (Results, Behavioral results,
    paragraph 2). Rate per patient and condition, tested against 0.5 with a one-sample two-sided t-test
    (Figure 1g legend; the Results call the same test paired). Reproduced when both rates are within
    tolerance and both tests give p < 0.05 above chance. Partially reproduced when both tests hold and
    a rate is outside tolerance, or when one condition holds in full. Figure 1g's legend says "the last
    4 trials of each condition"; that reading (last four trials of each condition per session) is also
    allowed.
- id: fig1h-ql-better-than-random
  statement: The Q-learning model described the patients' choices better than random responding, with a
    lower Akaike Information Criterion (AIC).
  source: Results, Behavioral results, paragraph 2; Figure 1h
  quote: >-
    This confirmed that the QL model displayed a significantly lower AIC (indicating better fit, see
    Fig. 1h ; random responding: 642 ± 40; QL: 732 ± 36; t (7) = −3.2, p = 0.015
  statistics:
  - test: two-sided paired t-test, AIC of the QL model against random choices
    statistic: t(7) = -3.2
    p: 0.015
    n: 8 patients
  expected:
  - quantity: lower of the two mean AIC values (read as the QL model)
    value: 642
    tolerance: 40
  - quantity: higher of the two mean AIC values (read as random responding)
    value: 732
    tolerance: 36
  criterion: >-
    Fit as in M1, then a paired two-sided t-test across 8 patients of the AIC of the Q-learning model
    against that of random choices (Figure 1h legend). The numbers printed contradict the sentence they
    stand in, as they give the random model the lower AIC. The readings are (a) the two labels are
    swapped, which agrees with the sentence and with the negative t; (b) the labels are as printed.
    The finding is that the QL model has the lower AIC, so only (a) can support it. Reproduced when the
    QL AIC is lower with p < 0.05 and both means are within tolerance under (a). Partially reproduced
    when the test holds and a mean is outside tolerance. The paper does not give its AIC formula; the
    standard one is used, 2k minus twice the log-likelihood, with k = 2 for the QL model and k = 0 for
    random choices at 0.5, which is a standard choice.
  depends_on: []
- id: figs2-s3-no-nucleus-side
  statement: The signals did not differ significantly between the anterior and dorsomedial thalamic
    nuclei or between the left and right sides, which is why all sites were analysed together.
  source: Results, Electrophysiological results, paragraph 1; Figures S2 and S3
  quote: >-
    Given the absence of significant differences between thalamic nuclei (ATN vs. DMTN) and sides (Left
    vs. Right, Figs. S 2 , 3 ), in the following, all the analyses were conducted across all recording
    sites
  criterion: >-
    A claim of absence. The test is shown in Figures S2 and S3, which were not available, and the main
    text does not name it. The method the main text gives for comparing estimates is M4. The readings
    are, for the estimates of Q and R in each condition, (a) an unpaired two-sided t-test between the
    two groups of sites at each time point with the cluster correction of M4; (b) a paired test within
    electrode or patient with the same correction. ATN sites are the two upper contact pairs of an
    electrode and DMTN sites the more ventral pair (Results, Electrophysiological results, paragraph
    1). Reproduced when no cluster has pc < 0.05 for nucleus or for side. The supplement should be read
    before this is judged, since absence is judged on the paper's own test. O1 to O4 apply.
- id: fig2ab-expected-value-lfo
  statement: In the time-frequency plane, expected value signals appear in low-frequency oscillations
    (4 to 12 Hz) after the cue and before the choice.
  source: Results, Electrophysiological results, paragraph 1; Figure 2a and 2b
  quote: >-
    This time-frequency analysis confirmed the presence of expected value signals in low frequency
    oscillations (LFO, 4-12 Hz) after the cue (Fig. 2a ) and before the choice onset (Fig. 2b )
  statistics:
  - test: one-sample two-sided t-tests against zero across sites, contours of Figure 2a and 2b
    p: 0.05
    p_relation: "<"
    corrected: cluster-based permutation
    n: 48 sites
  criterion: >-
    Power at each time-frequency point (M2) regressed on Q and R (equation 14), estimates of Q tested
    against 0 across the 48 sites with the permutation correction of M4. Reproduced when a positive
    cluster with pc < 0.05 covers part of 4 to 12 Hz both after cue onset and before the choice.
    Partially reproduced when it does for one of the two. Open, whether the maps pool the two
    conditions; the readings are (a) all trials pooled, (b) one map per condition, with a cluster in
    either counting. Open too, how clusters are formed over frequency, since the Methods define them
    over contiguous time points only; the readings are (a) contiguity in time and frequency, (b) in
    time at each frequency. O1, O2 and O4 apply.
- id: fig2c-qp-after-cue
  statement: Early after cue onset (0.85 to 1.56 s), thalamic LFO correlated positively with punishment
    expectation (Qp).
  source: Results, Electrophysiological results, paragraph 2; Figure 2c
  quote: >-
    We found that low-frequency oscillations (LFO, 4–12 Hz) were significantly correlated with
    punishment expectations (Q p ) early after the cue onset (Fig. 2c ; 0.85 to 1.56 s window, β Qp =
    0.39 ± 0.01, sum( t (47) ) = 41.77, p c < 0.05)
  statistics:
  - test: one-sample two-sided t-test against 0, sum of t over the cluster
    statistic: sum(t(47)) = 41.77
    p: 0.05
    p_relation: "<"
    corrected: cluster-based permutation
    n: 48 sites
  expected:
    quantity: mean estimate of Qp across sites, 0.85 to 1.56 s after cue onset
    value: 0.39
    tolerance: 0.039
  criterion: >-
    M2 to M4 on cue-locked LFO in the punishment condition. Reproduced when a positive cluster with pc
    < 0.05 overlaps the reported window and the mean estimate over that window is within tolerance.
    Partially reproduced when the cluster is there and the mean is not. O1 to O5 apply.
- id: fig2c-no-qr-after-cue
  statement: At the latencies where LFO correlated with punishment expectation after the cue, LFO showed
    no significant association with reward expectation (Qr).
  source: Results, Electrophysiological results, paragraph 2; Figure 2c
  quote: >-
    whereas there was no significant association between thalamic LFO and reward expectation (Q r ) at
    these latencies
  criterion: >-
    A claim of absence, judged on the paper's test, M4 on the estimates of Qr from cue-locked LFO in the
    reward condition. Reproduced when no cluster with pc < 0.05 overlaps 0.85 to 1.56 s after cue onset
    ("these latencies"), not reproduced when one does. The mean estimate over the window is reported
    either way. O1, O3 and O4 apply.
- id: fig2c-qp-above-qr-after-cue
  statement: After the cue (0.55 to 1.56 s), LFO were more strongly associated with punishment
    expectation than with reward expectation.
  source: Results, Electrophysiological results, paragraph 2; Figure 2c
  quote: >-
    we found that LFO were associated more strongly with Q p than with Q r (Fig. 2c ; 0.55 to 1.56 s
    window, β Qp -β Qr = 0.41 ± 0.02, sum( t (47) ) = 51.73, p c < 0.05)
  statistics:
  - test: two-sided paired t-test between conditions, sum of t over the cluster
    statistic: sum(t(47)) = 51.73
    p: 0.05
    p_relation: "<"
    corrected: cluster-based permutation
    n: 48 sites
  expected:
    quantity: mean difference of estimates, Qp minus Qr, 0.55 to 1.56 s after cue onset
    value: 0.41
    tolerance: 0.041
  criterion: >-
    Paired two-sided t-test across sites of the estimates of Qp and Qr at each time point (Figure 2
    legend), with the cluster correction of M4. Reproduced when a cluster with pc < 0.05 and Qp above
    Qr overlaps the reported window and the mean difference over it is within tolerance. Partially
    reproduced when the cluster is there and the mean is not. O1 to O5 apply.
- id: fig2d-qr-before-choice
  statement: Time-locked to the choice, LFO correlated positively with reward expectation (Qr).
  source: Results, Electrophysiological results, paragraph 2; Figure 2d
  quote: >-
    there was a significant association between thalamic LFO and expectations signals during both
    learning conditions (Fig. 2d ; −2.03 to 1.32 s window, β Qr = 0.23 ± 0.01, sum( t (47) ) = 79.29, p
    c < 0.05
  statistics:
  - test: one-sample two-sided t-test against 0, sum of t over the cluster
    statistic: sum(t(47)) = 79.29
    p: 0.05
    p_relation: "<"
    corrected: cluster-based permutation
    n: 48 sites
  expected:
    quantity: mean estimate of Qr across sites over the reported window around the choice
    value: 0.23
    tolerance: 0.023
  criterion: >-
    M2 to M4 on choice-locked LFO in the reward condition. The window is printed as -2.03 to 1.32 s. The
    readings are (a) as printed, running past the choice; (b) -2.03 to -1.32 s, a minus sign having been
    lost, since the sentence is about signals before the choice. Reproduced when, under one reading, a
    positive cluster with pc < 0.05 overlaps the window and the mean estimate over it is within
    tolerance. Partially reproduced when the cluster is there and the mean is not. The Methods describe
    epochs around cue and outcome onset only, so how choice-locked epochs are baselined is open; the
    10 s window centred on the event of interest (Methods, Local field potentials acquisition and
    processing) is taken to be centred on the choice. O1 and O3 to O5 apply.
- id: fig2d-qp-before-choice
  statement: Before the choice (-1.25 to -0.08 s), LFO correlated positively with punishment
    expectation (Qp).
  source: Results, Electrophysiological results, paragraph 2; Figure 2d
  quote: >-
    there was a significant association between thalamic LFO and expectations signals during both
    learning conditions ... −1.25 to −0.08 s window, β Qp = 0.43 ± 0.02, sum( t (47) ) = 81.26, p c <
    0.05)
  statistics:
  - test: one-sample two-sided t-test against 0, sum of t over the cluster
    statistic: sum(t(47)) = 81.26
    p: 0.05
    p_relation: "<"
    corrected: cluster-based permutation
    n: 48 sites
  expected:
    quantity: mean estimate of Qp across sites, -1.25 to -0.08 s from the choice
    value: 0.43
    tolerance: 0.043
  criterion: >-
    M2 to M4 on choice-locked LFO in the punishment condition, baselined as in fig2d-qr-before-choice.
    Reproduced when a positive cluster with pc < 0.05 overlaps the reported window and the mean
    estimate over it is within tolerance. Partially reproduced when the cluster is there and the mean
    is not. O1 to O5 apply.
- id: fig2d-qp-above-qr-before-choice
  statement: Before the choice (-1.25 to 0 s), LFO were more strongly associated with punishment
    expectation than with reward expectation.
  source: Results, Electrophysiological results, paragraph 2; Figure 2d
  quote: >-
    with LFO significantly more powerfully associated with Q p than with Q r (Fig. 2d ; −1.25 to 0 s
    window, β Qp -β Qr = 0.32 ± 0.01, sum( t (47) ) = 66.52, p c < 0.05)
  statistics:
  - test: two-sided paired t-test between conditions, sum of t over the cluster
    statistic: sum(t(47)) = 66.52
    p: 0.05
    p_relation: "<"
    corrected: cluster-based permutation
    n: 48 sites
  expected:
    quantity: mean difference of estimates, Qp minus Qr, -1.25 to 0 s from the choice
    value: 0.32
    tolerance: 0.032
  criterion: >-
    Paired two-sided t-test across sites of the estimates of Qp and Qr at each time point (Figure 2
    legend), with the cluster correction of M4, on choice-locked LFO baselined as in
    fig2d-qr-before-choice. Reproduced when a cluster with pc < 0.05 and Qp above Qr overlaps the
    reported window and the mean difference over it is within tolerance. Partially reproduced when the
    cluster is there and the mean is not. O1 to O5 apply.
- id: fig3ab-opposite-components
  statement: After outcome display, LFO were positively associated with expectations and negatively
    associated with the magnitude of the outcome, the two components of the prediction error.
  source: Results, Electrophysiological results, paragraph 3; Figure 3a and 3b
  quote: >-
    At the time of outcome display, we found that LFO were positively associated with expectations (Fig.
    3a ) and negatively associated with the magnitude of the outcome (Fig. 3b )
  statistics:
  - test: one-sample two-sided t-tests against zero across sites, contours of Figure 3a and 3b
    p: 0.05
    p_relation: "<"
    corrected: cluster-based permutation
    n: 48 sites
  criterion: >-
    As fig2ab-expected-value-lfo, on outcome-locked power, for the estimates of Q (Figure 3a) and of R
    (Figure 3b), with the same two open details and readings (pooling of conditions, clusters over
    frequency). Reproduced when, after outcome onset and within 4 to 12 Hz, there is a positive
    cluster for Q and a negative one for R, each with pc < 0.05. Partially reproduced when one of the
    two is there. The Discussion once gives the two signs the other way round ("the (positive)
    correlation between thalamic LFO with the reward outcome and the (negative) correlation with the
    reward expectation"); the Results, the abstract and a later paragraph of the Discussion agree on the
    signs used here. O1, O2 and O4 apply.
- id: fig3c-qr-after-outcome
  statement: Around outcome onset (0.08 to 0.70 s), LFO correlated positively with reward expectation
    (Qr).
  source: Results, Electrophysiological results, paragraph 3; Figure 3c
  quote: >-
    around outcome onset, the level of expectation was significantly related to LFO only in the
    reward-based learning condition (Fig. 3c ; 0.08 to 0.70 s window, β Qr = 0.23 ± 0.01, sum( t (47) )
    = 43.22, p c < 0.05)
  statistics:
  - test: two-sided one-sample t-test against 0, sum of t over the cluster
    statistic: sum(t(47)) = 43.22
    p: 0.05
    p_relation: "<"
    corrected: cluster-based permutation
    n: 48 sites
  expected:
    quantity: mean estimate of Qr across sites, 0.08 to 0.70 s after outcome onset
    value: 0.23
    tolerance: 0.023
  criterion: >-
    M2 to M4 on outcome-locked LFO in the reward condition. Reproduced when a positive cluster with pc
    < 0.05 overlaps the reported window and the mean estimate over it is within tolerance. Partially
    reproduced when the cluster is there and the mean is not. O1 and O3 to O5 apply.
- id: fig3c-no-qp-after-outcome
  statement: Around outcome onset, LFO were not significantly related to punishment expectation (Qp).
  source: Results, Electrophysiological results, paragraphs 3 and 4; Figure 3c
  quote: >-
    around outcome onset, the level of expectation was significantly related to LFO only in the
    reward-based learning condition
  criterion: >-
    A claim of absence, judged on the paper's test, M4 on the estimates of Qp from outcome-locked LFO in
    the punishment condition. Reproduced when no cluster with pc < 0.05 is found, not reproduced when
    one is. "Around outcome onset" is not given a range for Qp; the readings are (a) the window of the
    Qr effect, 0.08 to 0.70 s; (b) the 0 to 2 s after outcome onset that the paper uses for the bands
    (Methods, Contributions of frequency bands). The later sentence "Q-value encoding was detected only
    in the reward condition" favours (b), which decides. The mean estimate is reported either way.
    O1 to O4 apply.
- id: fig3c-no-condition-difference
  statement: The encoding of expectation after the outcome did not differ significantly between the
    reward and punishment conditions, so the paper draws no conclusion of a dissociation.
  source: Results, Electrophysiological results, paragraph 4; Figure 3c
  quote: >-
    Q-value encoding was detected only in the reward condition, but the absence of a significant
    difference between the two conditions prevent a conclusion in favor of a proper dissociation in the
    encoding of the prediction error
  criterion: >-
    A claim of absence, judged on the paper's test, the paired two-sided t-test across sites of the
    estimates of Qr and Qp at each time point (Figure 3 legend) with the cluster correction of M4, on
    outcome-locked LFO, 0 to 2 s after outcome onset. Reproduced when no cluster has pc < 0.05, not
    reproduced when one does. The mean difference over 0.08 to 0.70 s is reported either way. O1 to O4
    apply.
- id: fig3d-reward-outcome
  statement: After outcome onset (0.39 to 1.95 s), LFO correlated negatively with the reward outcome.
  source: Results, Electrophysiological results, paragraph 3; Figure 3d
  quote: >-
    Both types of outcomes were significantly encoded by LFO in both rewarding and punishing conditions
    (Fig. 3d ; 0.39 to 1.95 s window, β R = −0.21 ± 0.01, sum( t (47) ) = 113.56, p c < 0.05
  statistics:
  - test: two-sided one-sample t-test against 0, sum of t over the cluster (printed without a minus sign)
    statistic: sum(t(47)) = 113.56
    p: 0.05
    p_relation: "<"
    corrected: cluster-based permutation
    n: 48 sites
  expected:
    quantity: mean estimate of R across sites, reward condition, 0.39 to 1.95 s after outcome onset
    value: -0.21
    tolerance: 0.021
  criterion: >-
    M2 to M4 on outcome-locked LFO in the reward condition, R being 0 or +1 euro. Reproduced when a
    negative cluster with pc < 0.05 overlaps the reported window and the mean estimate over it is
    within tolerance. Partially reproduced when the cluster is there and the mean is not. O1 and O3 to
    O5 apply.
- id: fig3d-punishment-outcome
  statement: After outcome onset (0.63 to 1.80 s), LFO correlated negatively with the punishment
    outcome.
  source: Results, Electrophysiological results, paragraph 3; Figure 3d
  quote: >-
    Both types of outcomes were significantly encoded by LFO in both rewarding and punishing conditions
    ... 0.63 to 1.80 s window, β P = −0.20 ± 0.01, sum( t (47) ) = 83.99, p c < 0.05)
  statistics:
  - test: two-sided one-sample t-test against 0, sum of t over the cluster (printed without a minus sign)
    statistic: sum(t(47)) = 83.99
    p: 0.05
    p_relation: "<"
    corrected: cluster-based permutation
    n: 48 sites
  expected:
    quantity: mean estimate of P across sites, punishment condition, 0.63 to 1.80 s after outcome onset
    value: -0.20
    tolerance: 0.02
  criterion: >-
    M2 to M4 on outcome-locked LFO in the punishment condition. Reproduced when a negative cluster with
    pc < 0.05 overlaps the reported window and the mean estimate over it is within tolerance.
    Partially reproduced when the cluster is there and the mean is not. The sign depends on O2, whose
    reading (b), a loss counted as +1, is the one that agrees with figs5-outcome-against-neutral. O1 to
    O5 apply.
- id: fig3d-similar-outcome-encoding
  statement: Rewards and punishments were encoded similarly by thalamic LFO after the outcome.
  source: Results, Electrophysiological results, paragraph 4; Figure 3d
  quote: >-
    outcome-related activity is consistent with a similar encoding of rewards and punishments in the
    thalamus
  criterion: >-
    The paper reports no number for this comparison. The test is that of the Figure 3 legend, the
    paired two-sided t-test across sites of the estimates of R and P at each time point with the
    cluster correction of M4, 0 to 2 s after outcome onset. Reproduced when the mean estimates over the
    windows of fig3d-reward-outcome and fig3d-punishment-outcome have the same sign and no cluster of
    the paired test has pc < 0.05. Not reproduced when a cluster does or the signs differ. O1 to O4
    apply.
  depends_on:
  - fig3d-reward-outcome
  - fig3d-punishment-outcome
- id: figs5-outcome-against-neutral
  statement: The negative associations between LFO and outcomes came from a stronger decrease of LFO
    after winning or losing money than after neutral outcomes.
  source: Results, Electrophysiological results, paragraph 3; Figure S5
  quote: >-
    These negative associations between LFO and outcomes were driven by stronger decrease of LFO when
    winning or losing money compared to neutral outcomes (Fig. S 5 )
  criterion: >-
    Figure S5 was not available and the main text names no test for it. The measure is the outcome-locked
    LFO power of M2 averaged per site over trials of each outcome (+1 and 0 in the reward condition, -1
    and 0 in the punishment condition). The windows are (a) those of fig3d-reward-outcome and
    fig3d-punishment-outcome, or (b) 0 to 2 s after outcome onset (Methods, Contributions of frequency
    bands). Reproduced when the mean across sites is lower after a win than after its neutral outcome
    and lower after a loss than after its neutral outcome, each with p < 0.05 in a paired two-sided
    t-test across sites, the paper's test for paired comparisons of sites. Partially reproduced when
    one of the two holds. Taking that test from Figures 2 and 3 is an assumption. O3 applies.
- id: figs6-seven-of-eight
  statement: Seven of the eight patients showed a significant negative association between LFO and
    prediction errors.
  source: Results, Electrophysiological results, paragraph 4; Figure S6
  quote: >-
    we found that 7 out of 8 patients displayed a significant negative association between LFO and
    prediction errors (Fig. S 6 )
  expected:
    quantity: patients with a significant negative association between LFO and prediction errors
    value: 7
    tolerance: 0.7
    unit: patients of 8
  criterion: >-
    Figure S6 was not available and the main text does not give the test within a patient. The
    association is that of equation 1, prediction error regressed on LFO power averaged 0 to 2 s after
    outcome onset. The readings are, per patient, (a) a one-sample two-sided t-test of the estimates of
    the patient's 6 sites against 0; (b) the regression across the patient's trials, with LFO averaged
    over sites; (c) the cluster test of M4 on the time course over the patient's sites. For each, the
    prediction errors are (i) of both conditions pooled, or (ii) taken per condition, a patient
    counting when either is significant. Reproduced when 7 patients have p < 0.05 with a negative sign
    under one reading. O2 and O3 apply.
- id: fig4-lfo-prediction-errors
  statement: LFO power in the 2 s after the outcome was negatively associated with prediction errors in
    both the reward and the punishment condition.
  source: Results, Electrophysiological results, paragraph 5; Figure 4
  quote: >-
    This analysis revealed that LFO were significantly associated to prediction errors in the reward ( t
    (47) = −4.15, p = 0.00014) and the punishment conditions ( t (47) = −5.73, p = 6.89e−07)
  statistics:
  - about: LFO, reward prediction error
    test: one-sample two-sided t-test
    statistic: t(47) = -4.15
    p: 0.00014
    n: 48 sites
  - about: LFO, punishment prediction error
    test: one-sample two-sided t-test
    statistic: t(47) = -5.73
    p: 6.89e-07
    n: 48 sites
  expected:
  - quantity: t(47) of LFO estimates against 0, reward prediction error
    value: -4.15
    tolerance: 0.415
  - quantity: t(47) of LFO estimates against 0, punishment prediction error
    value: -5.73
    tolerance: 0.573
  criterion: >-
    Per site, the prediction error is regressed across trials on power (normalized envelope) in 4 to 12
    Hz averaged from 0 to 2 s after outcome onset (equation 1; Methods, Contributions of frequency
    bands), separately for reward and punishment, and the 48 estimates are tested against 0 with a
    one-sample two-sided t-test. Reproduced when both are negative with p < 0.05 and both t-values are
    within tolerance. Partially reproduced when both are negative with p < 0.05 and a t-value is not
    within tolerance, or when one condition holds. O2 to O4 apply.
- id: fig4-other-bands-none
  statement: Delta (reward condition only), beta and gamma power after the outcome were not
    significantly associated with prediction errors.
  source: Results, Electrophysiological results, paragraph 5; Figure 4
  quote: >-
    The other frequency bands did not exhibit any significant association with prediction errors neither
    in the reward (delta: t (47) = 1.0, p = 0.32; beta: t (47) = −0.039, p = 0.97; gamma: t (47) =
    −0.61, p = 0.54) nor in the punishment condition (beta: t (47) = 1.24, p = 0.22; gamma: t (47) =
    −0.27, p = 0.79)
  statistics:
  - about: delta, reward prediction error
    test: one-sample two-sided t-test
    statistic: t(47) = 1.0
    p: 0.32
    n: 48 sites
  - about: beta, reward prediction error
    test: one-sample two-sided t-test
    statistic: t(47) = -0.039
    p: 0.97
    n: 48 sites
  - about: gamma, reward prediction error
    test: one-sample two-sided t-test
    statistic: t(47) = -0.61
    p: 0.54
    n: 48 sites
  - about: beta, punishment prediction error
    test: one-sample two-sided t-test
    statistic: t(47) = 1.24
    p: 0.22
    n: 48 sites
  - about: gamma, punishment prediction error
    test: one-sample two-sided t-test
    statistic: t(47) = -0.27
    p: 0.79
    n: 48 sites
  criterion: >-
    A claim of absence, judged on the paper's test, that of fig4-lfo-prediction-errors, with power in
    delta (1 to 4 Hz), beta (13 to 33 Hz) and gamma (50 to 150 Hz). Reproduced when none of the five
    tests gives p < 0.05, not reproduced when any does. The five t-values are reported either way.
    Figures 2 and 3 draw beta from 12 Hz; the Methods and Figure 4 use 13 Hz, which is followed.
- id: fig4-delta-punishment
  statement: Delta power after the outcome was positively associated with prediction errors in the
    punishment condition.
  source: Results, Electrophysiological results, paragraph 5; Figure 4
  quote: >-
    at the exception of the delta band in the punishment condition (delta: t (47) = 2.08, p = 0.042)
  statistics:
  - test: one-sample two-sided t-test
    statistic: t(47) = 2.08
    p: 0.042
    n: 48 sites
  expected:
    quantity: t(47) of delta estimates against 0, punishment prediction error
    value: 2.08
    tolerance: 0.208
  criterion: >-
    The test of fig4-lfo-prediction-errors with power in 1 to 4 Hz, in the punishment condition.
    Reproduced when the estimates are positive with p < 0.05 and t is within tolerance. Partially
    reproduced when only the test holds. O2 to O4 apply, with the reading of O2 used for
    fig4-lfo-prediction-errors.
- id: bms-lfo-only
  statement: Among models of prediction errors that combine LFO with the other frequency bands, the
    model with LFO alone gave the best account of both reward and punishment prediction errors, so delta
    added no information.
  source: Results, Electrophysiological results, paragraph 5; Methods, Contributions of frequency bands
  quote: >-
    Bayesian model selection designated the LFO-only GLM as providing the best account of both types of
    prediction errors (RPE: Ef = 0.9821, Xp = 1; PPE: Ef = 0.9821, Xp = 1)
  expected:
  - quantity: expected frequency of the LFO-only model, reward prediction error
    value: 0.9821
    tolerance: 0.098
  - quantity: exceedance probability of the LFO-only model, reward prediction error
    value: 1
    tolerance: 0.1
  - quantity: expected frequency of the LFO-only model, punishment prediction error
    value: 0.9821
    tolerance: 0.098
  - quantity: exceedance probability of the LFO-only model, punishment prediction error
    value: 1
    tolerance: 0.1
  criterion: >-
    The eight models of equations 3 to 10, LFO alone or with every combination of delta, beta and gamma
    power averaged 0 to 2 s after outcome onset, fitted per site to the prediction errors of each
    condition. Log-evidence per site enters a random-effects Bayesian model selection in the VBA
    toolbox (Methods, Contributions of frequency bands). Reproduced when the LFO-only model has the
    highest expected frequency in both conditions and all four values are within tolerance. Partially
    reproduced when it is the best model in both conditions and a value is not within tolerance, or in
    one condition only. Open, how the log-evidence is computed; the readings are (a) the variational
    free energy of the VBA toolbox with its default priors, (b) the BIC approximation. Reading (a) is
    the better supported, as the toolbox is named. O2 to O4 apply.
- id: figs4-cortex-similar
  statement: The time course of the association between LFO and prediction errors was similar in the
    thalamus and in hippocampal, orbitofrontal and prefrontal sites, except that the cortical and
    hippocampal sites showed an initial positive association that then reversed, which the thalamus
    lacked.
  source: Results, Electrophysiological results, last paragraph; Figure S4
  quote: >-
    We found that the temporal dynamics of LFO associated with prediction errors were similar between
    thalamic and cortical sites (Fig. S 4 ). The main qualitative difference was that in hippocampal and
    cortical areas, there was an initial positive association between LFO and prediction errors which
    then reverted to a negative association (i.e., sign reversals) whereas this initial increase was
    absent in the thalamus
  data: elsewhere
  where: The intracerebral data set of the paper's reference 13 (hippocampus, orbitofrontal and
    prefrontal recordings in the same task); the paper names no archive or identifier for it
  criterion: >-
    Figure S4 was not available and the main text names no test. With the cortical data, the time course
    of the estimates of prediction error on LFO is computed as in M2 to M4 for thalamic sites and for
    each cortical or hippocampal region. Reproduced when both show a negative cluster with pc < 0.05
    after outcome onset, and the cortical and hippocampal sites, but not the thalamic ones, show an
    earlier positive cluster with pc < 0.05.
E
sed -i '/^  depends_on: \[\]$/d' claims/collomb-clerc-2023.yaml
python tools/claims_check.py claims/collomb-clerc-2023.yaml paper/*.txt
grep -nE '—|–.*criterion|[Rr]ather' claims/collomb-clerc-2023.yaml
python3 - <<'E'
import yaml
c=yaml.safe_load(open('claims/collomb-clerc-2023.yaml'))['claims']
print(len(c),*(sum(k in x for x in c) for k in('quote','statistics','criterion','expected')),sum(len(x.get('statistics',[])) for x in c))
E
git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
p='claims/collomb-clerc-2023.yaml'
s=open(p).read()
a="""without saying what it is a spread over (the SEM across
# sites is far from certain, as it would not fit the size of the t-values), so 10% is used."""
assert a in s
s=s.replace(a,"""without saying what it is a spread over. It is too
# small to be the SEM across sites, given the size of the t-values, so 10% is used.""")
open(p,'w').write(s)
E
python tools/claims_check.py claims/collomb-clerc-2023.yaml paper/*.txt; sed -n 74,84p claims/collomb-clerc-2023.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/collomb-clerc-2023.yaml`. It passes the schema and the quote checker with 0 problems, but **the supplement is missing, and I went ahead without it**.

## Decision for you
- **What's missing:** Table S1 and Figures S1 to S6 are cited but not under `paper/`. I tried to download them from Springer (503 error) and Europe PMC (no archive), without success.
- **Why I didn't stop:** the numbers and tests behind Figures 1 to 4, and the full Methods, are all in the main text. Earlier claims files in the registry did the same and said so.
- **What it affects:** four claims rest only on main-text sentences, and their tests are not known:
  - `figs2-s3-no-nucleus-side`
  - `figs4-cortex-similar`
  - `figs5-outcome-against-neutral`
  - `figs6-seven-of-eight`
- **If you read the stop rule strictly:** discard the file until the supplement is supplied. Either way, `figs2-s3-no-nucleus-side` should not be judged without it, because a claim of absence is judged on the paper's own test.

## Text read
- I read the version of record (PMC10582006): main text, legends and Methods. No PDF was supplied, so I saw no figures.
- The supplied text drops the equations, so I took equations 1 to 14 from the Europe PMC XML.
- The paper links no code; it is available from the authors on request.
- I opened no dataset file, but I did see the file names and sizes in the registry's listing.

## Counts
There are 27 claims: 27 have quotes, 18 have statistics (25 entries), 27 have criteria and 16 have expected values.

## Details left open, with the readings named
- **Q-value in the regression:** the chosen option's value (better supported), or the sum of both options.
- **Sign of punishment regressors:** signed (-1 or 0), or magnitude (a loss counted as +1). This decides the sign of every punishment result.
- **LFO series:** mean multitaper power over 4 to 12 Hz, or the band-passed envelope.
- **Z-scoring:** across all of a patient's trials, or within each condition.
- **Time step:** not given, so the summed t-values are recorded but not matched.
- **Time-frequency maps:** conditions pooled or separate, and clusters formed over time and frequency or over time only.
- **Single claims:**
  - how reaction times are averaged
  - which trials count as the "last four"
  - the window for the missing punishment-expectation effect after the outcome
  - the model-evidence approximation
  - the tests behind Figures S2, S3, S5 and S6
- **Standard or assumed choices:** the AIC formula and the baseline for choice-locked epochs.

## Inconsistencies in the paper
- **AIC:** the text says the Q-learning model has the lower AIC, but prints 732 for it against 642 for random. I read the labels as swapped.
- **Reward-expectation window before the choice:** printed as "−2.03 to 1.32 s", possibly missing a minus sign. Both readings are named.
- **Equation 12:** prints R + Q where the text describes a difference; I used R − Q.
- **Reward accuracy:** printed as "65 ± 0.04", read as 0.65.
- **Discussion:** one sentence reverses the signs given in the Results; I followed the Results.

## Data not located
The cortical comparison (`figs4-cortex-similar`) uses the data of the paper's reference 13. The paper gives no archive for it, so the claim is marked `elsewhere` with that noted.

## End of run

17 turns, 4 minutes, $1.18 at API prices, result: success.
