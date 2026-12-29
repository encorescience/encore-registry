# emmorey-2025 · claims · run 52522804351

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; cat docs/protocol.md
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py | head -80; ls claims | head -50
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
[... 431 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md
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
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
awk '/^## .*[Rr]eader/{p=1;print;next} /^## /{p=0} p' docs/protocol.md | head -c 28000
```

**Agent calls Bash**

```bash
head -c 29000 paper/*.txt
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

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +29001 paper/*.txt | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; tail -c +58001 paper/*.txt | head -c 1500; ls claims | grep -i emm; grep -l "archive: openneuro" claims/*.yaml | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +59500 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls papers papers/datasets | grep -i emmorey; cat papers/datasets/emmorey-2025.yaml papers/emmorey-2025* 2>/dev/null; head -60 claims/dimakopoulos-2022.yaml; sed -n 80,200p tools/claims_check.py
```

```
emmorey-2025.yaml
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1016/j.neuropsychologia.2025.109171
title: 'Assessing sensitivity to semantic and syntactic information in deaf readers: An ERP study'
datasets:
- archive: openneuro
  id: ds005296
  relation: primary
# Claims for Dimakopoulos, Megevand, Stieglitz, Imbach & Sarnthein (2022), eLife 11:e78677,
# on OpenNeuro ds004752.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
# 2026-10-28, protocol pilot-12 as stated in docs/protocol.md.
#
# Text read: the version of record, full text from Europe PMC (PMC9374435, full-text XML converted
# to text): main text, figure legends, Table 1 and Materials and methods. The supplement is
# given by its descriptions only: Supplementary file 1 (coordinates of the hippocampal electrode
# tips, and the ECoG locations of Participants 1 to 4) and the legends of Figure 1, figure
# supplement 1 and Figure 4, figure supplement 1 are not in the text. No claim below rests on
# their content beyond what the main text states.
[... 82 more lines not kept]
```

**Agent**

The text is complete, but it names no electrodes for the 15 analysed sites. They appear only in Figure 2, so I'll try once to get that figure from the article page.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/fig; cd $TMPDIR/fig; curl -sSL -m 60 -A "Mozilla/5.0" -o a.html -w "%{http_code} %{size_download}\n" https://pmc.ncbi.nlm.nih.gov/articles/PMC12302020/; grep -oE 'https://[^"]+\.(jpg|png|gif)' a.html | sort -u | head -20; curl -sSL -m 60 -o e.xml -w "%{http_code} %{size_download}\n" https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12302020/fullTextXML; grep -oE '<(graphic|supplementary-material|media)[^>]*>' e.xml | head -20; grep -oiE '.{80}(github|osf\.io|supplementary).{80}' e.xml | head
```

Result: the fetched text is not kept.

**Agent**

The XML shows this is an NIH author manuscript, with no supplement and no code link. I'll fetch Figure 2 from two sources in parallel, with short timeouts.

**Agent calls Bash**

```bash
cd $TMPDIR/fig; (curl -sSL -m 30 -o f2.jpg -w "epmc %{http_code} %{size_download} %{content_type}\n" https://europepmc.org/articles/PMC12302020/bin/nihms-2096386-f0002.jpg) & (curl -sSL -m 45 -o s.zip -w "zip %{http_code} %{size_download} %{content_type}\n" "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12302020/supplementaryFiles?includeInlineImage=true") & wait; file f2.jpg s.zip; unzip -l s.zip | head -30; pwd; grep -oE '<(fn|title|custom-meta|pub-id|article-id)[^>]*>[^<]{0,200}' e.xml | head -30
```

Result: the fetched text is not kept.

**Agent**

Both sources refused or timed out, so Figure 2's site list stays open, with the readings named. The text itself is complete and I can write the claims now.

**Agent calls Bash**

```bash
cat > claims/emmorey-2025.yaml <<'EOF'
# Claims for Emmorey, Akers, Martinez, Midgley & Holcomb (2025), Neuropsychologia,
# doi:10.1016/j.neuropsychologia.2025.109171, on OpenNeuro ds005296.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-29, protocol pilot-20 as stated in docs/protocol.md.
#
# Text read: the full text in PubMed Central (PMC12302020, the NIH author manuscript
# NIHMS2096386): main text, Methods, figure legends and Tables 1 to 7. The text cites no
# supplement. No PDF and no figure image was available, so nothing below is read from a plot.
# Figure 2, which marks the 15 analysed sites, could not be seen (see "Sites").
#
# Code: the paper links none. Its data statement names only the stimuli and raw EEG on
# OpenNeuro (ds005296, v1.0.0).
#
# Data the paper used: 66 participants recorded, 62 analysed: 31 deaf ASL signers (mean age
# 33.1 years) and 31 hearing monolingual English speakers (mean age 32.0 years). Two hearing
# and two deaf participants were excluded (artifact rates in three, one deaf participant
# misunderstood the task); the paper does not identify them. Each participant has scores on
# the PPVT, Woodcock-Johnson IV (WJ) Passage Comprehension and Reading Fluency, years of
# education, and, if deaf, the ASL-SRT. Task: 180 sentences shown word by word (600 ms word,
# 200 ms blank), each followed by an acceptability judgment. Six sentence types: 1 control for
# types 2 to 4; 2 semantic violation; 3 verb agreement violation; 4 double (semantic and
# agreement) violation; 5 word order violation; 6 control for type 5. There are 30 sentences of
# each violation type, which leaves 60 controls. EEG: 29 scalp channels, one electrode under the
# left eye, one beside the right eye, left mastoid (reference) and right mastoid (active), 500 Hz,
# with event codes for each word.
#
# THE ERP METHOD, used by every ERP criterion below. From Methods, Data acquisition and
# analysis, unless another place is named.
# - Trials: all trials of a condition without artifact. The only trial rejection the paper
#   states is for artifacts, so correct and incorrect judgments are both kept.
# - Epochs: time-locked to the critical word (the matrix verb in types 1 to 4, the word after
#   the verb in types 5 and 6) or to the sentence-final word, with a 100 ms pre-stimulus
#   baseline. The baseline is stated for the critical word; the paper gives no other for the
#   final word, so the same is used.
# - Trials with artifact, including eye movements and blinks, within 1000 ms after word onset
#   are removed.
# - Averages per participant and condition, low-pass filtered at 15 Hz.
# - Measure: mean amplitude, N400 350 to 550 ms and P600 600 to 900 ms at the critical word;
#   N400 at the final word. ("Mean" is stated for the correlations: "taking the mean activity
#   of the violation condition minus the control condition".)
# - THE GROUP ANOVA: Group (deaf, hearing) x Violation (control, violation) x Laterality (left,
#   middle, right) x Anteriority (prefrontal, frontal, central, parietal, occipital), one for
#   each violation type, window and word position; Greenhouse-Geisser correction for effects
#   with more than one numerator degree of freedom. Only effects that involve Violation are
#   examined. Types 2, 3 and 4 are compared with type 1, and type 5 with type 6.
# - THE WITHIN-GROUP ANOVA: the same without Group, in one group.
# - "Significant" is p < 0.05. The paper states no alpha; it calls p = .0492 significant and
#   p = .0718, .066 and .072 a trend or marginal.
# - Direction of an effect: violation minus control, averaged over the sites of the ANOVA.
# - Central-posterior sites: C3, P3, O1, Cz, Pz, Oz, C4, P4, O2, as the paper names them.
#
# DETAILS THE PAPER LEAVES OPEN, with the readings it allows. The author runs each; the outcome
# is the one they all give, and when they differ docs/protocol.md, Reader, step 3 applies.
# - Sites: the text says 15 channels in a 3 by 5 grid and leaves their names to Figure 2. The
#   nine central-posterior sites named in the text are the central, parietal and occipital rows.
#   For the other two rows the readings are (a) FP1, FPz, FP2 and F3, Fz, F4, the midline sites
#   and their nearest lateral neighbours, as in the rows that are named; (b) the sites joined by
#   black lines in Figure 2, if the author can see it and they differ, which then replaces (a).
# - Reference: the left mastoid was the recording reference and the right mastoid was recorded
#   as an active site; no re-referencing is stated. Readings: (a) left mastoid, as recorded;
#   (b) the average of the two mastoids.
# - Final-word N400 window: (a) 350 to 550 ms (the Methods give one N400 window, and the
#   legends of Figures 4 to 7 give it for the final word); (b) 350 to 500 ms (the headings of
#   the final-word Results). The Methods come first.
# - Artifact criterion: no channels, method or threshold are given. Readings: (a) an amplitude
#   threshold on the two eye channels; (b) the same on the eye and the 29 scalp channels. The
#   threshold is the one that brings the mean rejection rates nearest to those the paper
#   reports (9.3% deaf, 7.8% hearing). The trial counts printed with these rates (11.4 and 8.7)
#   imply about 122 and 111 trials per participant, not 180, and the paper does not explain it.
# - High-pass filter: none is stated and the recording was from DC, so none is applied; a run
#   with one is a variant.
# - Low-pass filter type and order: not stated; a standard zero-phase filter is used.
# - Excluded participants: not identified. If the dataset holds more than 31 per group and does
#   not mark them, those with the highest rejection rates are the reading the paper supports
#   for three of the four.
#
# THE D-PRIME METHOD, used by every behavioural criterion on d'. The paper says only "we
# calculated d' scores" (Results, Behavioral results). Read as z(hit rate) minus z(false alarm
# rate), a hit being a violation sentence judged unacceptable and a false alarm a control
# sentence judged unacceptable. Open, with readings:
# - Control sentences for the false alarm rate: (a) each violation's own control (type 1 for
#   types 2 to 4, type 6 for type 5; all controls for the overall d'); (b) all controls pooled,
#   as Table 3 has a single "Control sentences" row.
# - Rates of 0 or 1: (a) replaced by 1/(2N) and 1 - 1/(2N); (b) the log-linear correction (add
#   0.5 to counts and 1 to trial numbers).
#
# THE CORRELATION METHOD (Methods, Data acquisition and analysis, last paragraph; Table 5). ERP
# magnitude is violation minus control, averaged over the nine central-posterior sites, for
# semantic N400, double N400, agreement P600, double P600 and word order P600 at the critical
# word, and the N400 at the final word. It is correlated with the WJ Passage Comprehension
# score in each group (n = 31). The paper prints "correlation coefficients (r)", read as
# Pearson. The test is two-tailed: r = .327 with n = 31 gives the printed p = .072 only so.
#
# Inconsistencies in the paper that bear on the claims:
# - The Discussion (paragraph 2) says only the hearing readers showed an association between
#   reading ability and sensitivity to word order violations. The Results and Table 4 say only
#   the deaf readers did. The Results and Table 4 are followed.
# - The t-tests of d' print t(60) from -1.57 to -3.96 with all p < .002, but t(60) = -1.57 gives
#   p = .06 one-tailed and .12 two-tailed.
# - The Conclusion says P600 amplitude for word order violations was related to reading ability
#   in hearing readers; Table 5 gives r = -.153, not marked significant. Table 5 is followed.
# - The coefficients of Tables 6 and 7 are headed as beta, but with years of education alone
#   R2 = .032 and .079 imply standardised values of .18 and .28, not .289 and .406, so they are
#   read as unstandardised.
schema_version: 2
paper: doi:10.1016/j.neuropsychologia.2025.109171
claims:
- id: table1-groups-reading-matched
  statement: The deaf and hearing groups did not differ significantly in English vocabulary,
    passage comprehension or reading fluency.
  source: Methods, Participants, paragraph 2; Table 1
  quote: The participant groups did not differ significantly in their English proficiency.
  statistics:
  - about: PPVT, hearing against deaf
    test: t-test
    p: 0.104
    n: 31 hearing and 31 deaf participants
  - about: WJ Passage Comprehension, hearing against deaf
    test: t-test
    p: 0.093
    n: 31 hearing and 31 deaf participants
  - about: WJ Reading Fluency, hearing against deaf
    test: t-test
    p: 0.083
    n: 31 hearing and 31 deaf participants
  criterion: A claim of absence, judged on the paper's test, a t-test between the groups for each
    of the three scores (Table 1). Reproduced when none has p < 0.05; not reproduced when any
    does. The paper does not say whether the tests are one-tailed; the means and SDs of Table 1
    give p near the printed values only for a one-tailed test, so that is used, and the
    two-tailed p is shown. The group means and SDs are reported beside Table 1 (hearing against
    deaf, PPVT 202.3 and 198.1, Passage Comprehension 37.2 and 35.6, Reading Fluency 73.4 and
    78.9).
- id: table3-accuracy
  statement: Mean accuracy in the acceptability judgment task was 79 to 92% for control, semantic,
    double and word order sentences in both groups, and much lower for agreement violations (37%
    in deaf and 46% in hearing readers).
  source: Table 3; Results, Behavioral results, paragraph 1
  inferred: The numbers are in Table 3 only; the Results refer to the table without stating them,
    and the Discussion repeats only the 46% of the hearing readers.
  expected:
  - quantity: deaf, control sentences, percent correct
    value: 88
    tolerance: 8.8
    unit: "%"
  - quantity: deaf, semantic violations, percent correct
    value: 79
    tolerance: 7.9
    unit: "%"
  - quantity: deaf, agreement violations, percent correct
    value: 37
    tolerance: 3.7
    unit: "%"
  - quantity: deaf, double violations, percent correct
    value: 86
    tolerance: 8.6
    unit: "%"
  - quantity: deaf, word order violations, percent correct
    value: 84
    tolerance: 8.4
    unit: "%"
  - quantity: hearing, control sentences, percent correct
    value: 92
    tolerance: 9.2
    unit: "%"
  - quantity: hearing, semantic violations, percent correct
    value: 86
    tolerance: 8.6
    unit: "%"
  - quantity: hearing, agreement violations, percent correct
    value: 46
    tolerance: 4.6
    unit: "%"
  - quantity: hearing, double violations, percent correct
    value: 88
    tolerance: 8.8
    unit: "%"
  - quantity: hearing, word order violations, percent correct
    value: 92
    tolerance: 9.2
    unit: "%"
  criterion: Percent correct per participant and condition, averaged over the participants of a
    group (Table 3). Practice trials are left out (Methods, Procedure). Tolerances are 10% of the
    value; the SDs of Table 3 describe the spread between participants, not the uncertainty of
    the mean. The control row can be read as (a) both control types pooled or (b) type 1 alone.
    Reproduced when all ten means are within tolerance under one reading; partially reproduced
    when at least seven are.
- id: fig3-hearing-better-dprime
  statement: Hearing readers were more sensitive (higher d') than deaf readers to semantic, double
    and word order violations, and to violations overall.
  source: Results, Behavioral results, paragraph 1; Figure 3
  quote: Hearing participants performed significantly better on all sentence violations (t(60)
    values ranged from −1.57 to −3.96, all p s < .002), except for agreement violations
  statistics:
  - about: d' of deaf against hearing readers, semantic, double, word order and overall
    test: t-test
    statistic: t(60) from -1.57 to -3.96
    p: 0.002
    p_relation: "<"
    n: 31 deaf and 31 hearing participants
  criterion: The d-prime method of the opening comment, then a t-test between the groups with 60
    degrees of freedom for each of the four d' scores (Results, Behavioral results, paragraph 1).
    The paper does not state the tails; its t(60) = -0.43 with p = .34 for agreement is a
    one-tailed value, so the tests are one-tailed (hearing higher), with the two-tailed p shown.
    Reproduced when all four have p < 0.05 with hearing higher; partially reproduced when two or
    three do; not reproduced otherwise. The printed t of -1.57 does not agree with the printed
    p < .002, and this is reported with the result.
- id: fig3-agreement-dprime-no-group-difference
  statement: Deaf and hearing readers did not differ in sensitivity (d') to verb agreement
    violations, which both groups detected poorly.
  source: Results, Behavioral results, paragraph 1; Figure 3
  quote: except for agreement violations, where both groups had low (near chance) accuracy (t(60),
    −0.43, p = .34)
  statistics:
  - test: t-test
    statistic: t(60) = -0.43
    p: 0.34
    n: 31 deaf and 31 hearing participants
  criterion: A claim of absence, judged on the paper's test, a t-test between the groups on the d'
    for agreement violations (the d-prime method of the opening comment), one-tailed as the
    printed t and p imply. Reproduced when p is 0.05 or more; not reproduced when p < 0.05. The
    two-tailed p and the difference in d' are shown.
- id: dprime-agreement-lowest
  statement: In both groups d' was lower for agreement violations than for semantic, double or word
    order violations.
  source: Results, Behavioral results, paragraph 2; Figure 3
  quote: For both deaf and hearing participants, d’ scores were lower for agreement violations than
    for either semantic, double, or word order violations
  statistics:
  - about: agreement against each other violation type, in each group
    test: Tukey post hoc
    p: 0.0001
    p_relation: "<"
    n: 31 participants in each group
  criterion: The d-prime method of the opening comment, then Tukey tests over the four violation
    types, separately for each group (Results, Behavioral results, paragraph 2). The paper does
    not name the ANOVA behind them. Readings are (a) a repeated-measures one-way ANOVA with the
    participant as a factor, its error term used for Tukey; (b) a one-way ANOVA that treats the
    types as independent. Reproduced when all six comparisons (three per group) have p < 0.05
    with agreement lower; partially reproduced when all three hold in one group only.
- id: dprime-semantic-double-no-difference
  statement: In neither group did d' differ between semantic and double violations, and in deaf
    readers word order violations did not differ from semantic or double violations.
  source: Results, Behavioral results, paragraph 2
  quote: For both groups, there were no significant differences between semantic violations and
    double violations ... For the deaf group, there were no differences between word order
    violations and either semantic or double violations
  statistics:
  - about: semantic against double violations, each group
    test: Tukey post hoc
    p: 0.2
    p_relation: ">"
    n: 31 participants in each group
  - about: word order against semantic and double violations, deaf group
    test: Tukey post hoc
    p: 0.2
    p_relation: ">"
    n: 31 deaf participants
  criterion: A claim of absence, judged on the paper's Tukey tests, run as in
    dprime-agreement-lowest with the same two readings of the error term. Reproduced when none of
    the four comparisons has p < 0.05; not reproduced when any does. The differences in d' are
    reported.
- id: dprime-hearing-word-order-highest
  statement: Hearing readers were more sensitive to word order violations than to semantic or
    double violations.
  source: Results, Behavioral results, paragraph 2
  quote: hearing participants performed better on word order violations than semantic violations (
    p = .0002) and double violations ( p = .0004)
  statistics:
  - about: word order against semantic violations, hearing group
    test: Tukey post hoc
    p: 0.0002
    n: 31 hearing participants
  - about: word order against double violations, hearing group
    test: Tukey post hoc
    p: 0.0004
    n: 31 hearing participants
  criterion: Tukey tests on d' in the hearing group, run as in dprime-agreement-lowest with the
    same two readings of the error term. Reproduced when both comparisons have p < 0.05 with word
    order higher; partially reproduced when one does.
- id: table4-reading-dprime-semantic-double-overall
  statement: In both groups better reading comprehension went with higher sensitivity (d') to
    semantic violations, to double violations and to violations overall.
  source: Results, Behavioral results, paragraph 3; Table 4
  quote: For both groups, reading comprehension skill was positively correlated with sensitivity to
    semantic violations, double violations, and overall sensitivity.
  statistics:
  - about: semantic violation d', deaf
    test: correlation
    statistic: r = .502
    p: 0.01
    p_relation: "<"
    n: 31 deaf participants
  - about: semantic violation d', hearing
    test: correlation
    statistic: r = .481
    p: 0.01
    p_relation: "<"
    n: 31 hearing participants
  - about: double violation d', deaf
    test: correlation
    statistic: r = .498
    p: 0.01
    p_relation: "<"
    n: 31 deaf participants
  - about: double violation d', hearing
    test: correlation
    statistic: r = .509
    p: 0.01
    p_relation: "<"
    n: 31 hearing participants
  - about: overall d', deaf
    test: correlation
    statistic: r = .602
    p: 0.001
    p_relation: "<"
    n: 31 deaf participants
  - about: overall d', hearing
    test: correlation
    statistic: r = .457
    p: 0.01
    p_relation: "<"
    n: 31 hearing participants
  criterion: The d-prime method of the opening comment; Pearson correlation of d' with the WJ
    Passage Comprehension score in each group (Results, Behavioral results, paragraph 3; Table
    4), two-tailed as for Table 5. Reproduced when all six are positive with p < 0.05; partially
    reproduced when at least three are. The coefficients are reported beside those of Table 4.
- id: table4-reading-dprime-agreement-none
  statement: Reading comprehension did not correlate with sensitivity (d') to agreement violations
    in either group.
  source: Results, Behavioral results, paragraph 3; Table 4
  quote: Reading skill did not correlate with sensitivity to agreement violations for either group
  criterion: A claim of absence, judged on the paper's correlation, computed as in
    table4-reading-dprime-semantic-double-overall. Reproduced when neither group has p < 0.05; not
    reproduced when either does. The coefficients are reported beside those of Table 4 (deaf
    .008, hearing .295).
- id: table4-reading-dprime-word-order-deaf-only
  statement: Sensitivity (d') to word order violations was correlated with reading comprehension in
    the deaf readers only.
  source: Results, Behavioral results, paragraph 3; Table 4
  quote: sensitivity to word order violations was correlated with reading skill only for the deaf
    participants
  statistics:
  - about: word order violation d', deaf
    test: correlation
    statistic: r = .645
    p: 0.001
    p_relation: "<"
    n: 31 deaf participants
  criterion: Correlation computed as in table4-reading-dprime-semantic-double-overall. Reproduced
    when it is positive with p < 0.05 in the deaf group and has p of 0.05 or more in the hearing
    group (Table 4, r = .282, not marked significant); partially reproduced when it is
    significant in both; not reproduced when it is not significant in the deaf group. The
    Discussion (paragraph 2) states the opposite pattern; the Results and Table 4 agree with each
    other and are followed.
- id: fig4-semantic-n400
  statement: Across groups, semantic violations produced a larger negativity than control sentences
    in the N400 window at the critical word.
  source: Results, Semantic violations, N400 epoch, critical word; Figure 4A and 4B
  quote: There was a main effect of Semantic violation (F(1,60) = 10.52, p = .0019 ... semantic
    violations produced a larger negativity compared to control sentences.
  statistics:
  - test: ANOVA, main effect of Violation
    statistic: F(1,60) = 10.52
    p: 0.0019
    n: 31 deaf and 31 hearing participants
  criterion: The group ANOVA of the opening comment, type 2 against type 1, critical word, 350 to
    550 ms. Reproduced when the main effect of Violation has p < 0.05 and violation minus control
    is negative.
- id: fig4-semantic-n400-group-interaction
  statement: The N400 effect of semantic violations was larger in deaf than in hearing readers.
  source: Results, Semantic violations, N400 epoch, critical word; Discussion, paragraph 3; Figure
    4A and 4B
  quote: There were also significant interactions between Group and Semantic violation (F(1,60) =
    4.03, p = .0492 ... and between Group, Semantic violation, and Laterality (F(2,120) = 6.26, p =
    .0071
  statistics:
  - about: Group x Violation
    test: ANOVA interaction
    statistic: F(1,60) = 4.03
    p: 0.0492
    n: 31 deaf and 31 hearing participants
  - about: Group x Violation x Laterality
    test: ANOVA interaction
    statistic: F(2,120) = 6.26
    p: 0.0071
    corrected: Greenhouse-Geisser (sphericity)
    n: 31 deaf and 31 hearing participants
  criterion: The same ANOVA as fig4-semantic-n400. Reproduced when Group x Violation has p < 0.05
    and violation minus control is more negative in the deaf group; partially reproduced when
    only Group x Violation x Laterality has p < 0.05, with the deaf effect the more negative.
- id: fig4a-semantic-n400-deaf
  statement: Deaf readers showed an N400 effect to semantic violations, largest over
    central-posterior sites.
  source: Results, Semantic violations, N400 epoch, critical word; Figure 4A
  quote: The deaf participants showed a significant main effect of Semantic violation (F(1,30) =
    13.27, p = .001 ... These interactions indicated a larger negativity for semantic violations
    towards the central posterior regions of the head in deaf participants.
  statistics:
  - about: main effect of Violation
    test: within-subjects ANOVA
    statistic: F(1,30) = 13.27
    p: 0.001
    n: 31 deaf participants
  - about: Violation x Laterality
    test: within-subjects ANOVA
    statistic: F(2,60) = 5.23
    p: 0.018
    corrected: Greenhouse-Geisser (sphericity)
    n: 31 deaf participants
  - about: Violation x Anteriority
    test: within-subjects ANOVA
    statistic: F(4,120) = 6.43
    p: 0.0033
    corrected: Greenhouse-Geisser (sphericity)
    n: 31 deaf participants
  criterion: The within-group ANOVA of the opening comment in the deaf group, type 2 against type 1,
    critical word, 350 to 550 ms. Reproduced when the main effect of Violation has p < 0.05 with a
    negative difference, both interactions have p < 0.05, and the difference is more negative over
    the nine central-posterior sites than over the other six; partially reproduced when the main
    effect holds and the rest does not.
- id: fig4b-semantic-n400-hearing-trend
  statement: Hearing readers showed no significant N400 effect to semantic violations, only a trend
    in its interaction with Anteriority.
  source: Results, Semantic violations, N400 epoch, critical word; Figure 4B
  quote: the hearing participants showed only a trend for a semantic violation effect in the
    Semantic violation × Anteriority interaction (F(4,120) = 2.88, p = .0718
  statistics:
  - about: Violation x Anteriority
    test: within-subjects ANOVA
    statistic: F(4,120) = 2.88
    p: 0.0718
    corrected: Greenhouse-Geisser (sphericity)
    n: 31 hearing participants
  criterion: A claim of absence, judged on the paper's test, the within-group ANOVA of the opening
    comment in the hearing group, type 2 against type 1, critical word, 350 to 550 ms. Reproduced
    when no effect that involves Violation has p < 0.05; not reproduced when any does. The size
    of the difference and the p of Violation x Anteriority are reported.
- id: semantic-control-n400-no-group-difference
  statement: The N400 response to the correct target words did not differ between deaf and hearing
    readers.
  source: Discussion, paragraph 3
  quote: a post hoc comparison of the N400 response to the correct target words indicated no
    difference between the deaf and hearing readers ( p = .2345)
  statistics:
  - test: post hoc comparison, test not named
    p: 0.2345
    n: 31 deaf and 31 hearing participants
  criterion: A claim of absence. The paper names neither the test nor the sites. Taken as the
    difference between the groups in mean amplitude for type 1 sentences, critical word, 350 to
    550 ms, by a two-sample t-test (with two groups the same as the Group effect of an ANOVA).
    Readings of the sites are (a) the 15 sites of the ANOVAs and (b) the nine central-posterior
    sites. Reproduced when p is 0.05 or more; not reproduced when p < 0.05. The size of the
    difference is reported.
- id: fig4b-semantic-p600-hearing-right
  statement: In the P600 window semantic violations had no main effect, but hearing readers showed a
    greater positivity to them over right hemisphere sites, and the groups differed in this.
  source: Results, Semantic violations, P600 epoch, critical word; Figure 4B
  quote: there was a significant three-way interaction between Group, Semantic violation, and
    Laterality (F(2,120) = 5.2, p = .01 ... the hearing readers showed a significant interaction
    between Semantic violation and Laterality (F(2,60) = 3.8, p = .0365 ... greater positivity for
    semantic violations over right hemisphere sites
  statistics:
  - about: main effect of Violation, both groups
    test: ANOVA
    p: 0.55
    n: 31 deaf and 31 hearing participants
  - about: Group x Violation x Laterality
    test: ANOVA interaction
    statistic: F(2,120) = 5.2
    p: 0.01
    corrected: Greenhouse-Geisser (sphericity)
    n: 31 deaf and 31 hearing participants
  - about: Violation x Laterality, hearing group
    test: within-subjects ANOVA
    statistic: F(2,60) = 3.8
    p: 0.0365
    corrected: Greenhouse-Geisser (sphericity)
    n: 31 hearing participants
  criterion: The group ANOVA and the within-group ANOVA (hearing) of the opening comment, type 2
    against type 1, critical word, 600 to 900 ms. Reproduced when Group x Violation x Laterality
    and, in the hearing group, Violation x Laterality have p < 0.05, and the hearing group's
    violation minus control is more positive over the five right than the five left sites;
    partially reproduced when only the hearing group's part holds. The main effect of Violation is
    reported.
- id: fig4a-semantic-p600-deaf-none
  statement: Deaf readers showed no effect of semantic violations in the P600 window.
  source: Results, Semantic violations, P600 epoch, critical word; Figure 4A
  quote: The deaf readers showed no significant Semantic effects in the P600 window
  statistics:
  - about: all effects that involve Violation, deaf group
    test: within-subjects ANOVA
    p: 0.1
    p_relation: ">"
    n: 31 deaf participants
  criterion: A claim of absence, judged on the paper's test, the within-group ANOVA of the opening
    comment in the deaf group, type 2 against type 1, critical word, 600 to 900 ms. Reproduced
    when no effect that involves Violation has p < 0.05; not reproduced when any does. The size of
    the difference is reported.
- id: fig4cd-semantic-final-n400
  statement: The final word of sentences with a semantic violation elicited a larger negativity than
    the final word of control sentences.
  source: Results, Semantic violations, Final word; Figure 4C and 4D
  quote: There was a main effect of Semantic violation (F(1,60) = 13.21, p = .0006 ... semantic
    violations produced larger sentence ending negativities than control sentences
  statistics:
  - test: ANOVA, main effect of Violation
    statistic: F(1,60) = 13.21
    p: 0.0006
    n: 31 deaf and 31 hearing participants
  criterion: The group ANOVA of the opening comment, type 2 against type 1, final word, with both
    readings of the final-word window (350 to 550 ms, 350 to 500 ms). Reproduced when the main
    effect of Violation has p < 0.05 and violation minus control is negative.
- id: fig5-agreement-n400-none
  statement: Verb agreement violations had no effect in the N400 window at the critical word in
    either group.
  source: Results, Agreement violations, N400 epoch, critical word; Figure 5A and 5B
  quote: There were no significant effects or interactions time-locked to the critical word that
    included the Agreement violation factor
  statistics:
  - about: all effects that involve Violation
    test: ANOVA
    p: 0.15
    p_relation: ">"
    n: 31 deaf and 31 hearing participants
  criterion: A claim of absence, judged on the paper's test, the group ANOVA of the opening comment,
    type 3 against type 1, critical word, 350 to 550 ms. Reproduced when no effect that involves
    Violation has p < 0.05; not reproduced when any does. The size of the difference in each group
    is reported.
- id: fig5-agreement-p600-group-interaction
  statement: The P600 effect of verb agreement violations differed between the groups, being larger
    in hearing than in deaf readers.
  source: Results, Agreement violations, P600 epoch, critical word; Figure 5A and 5B
  quote: There was not a significant main effect of Agreement violation ( p = .12), but there was a
    significant two-way interaction between Group and Agreement violation (F(1,60) = 5.41, p =
    .0234
  statistics:
  - about: main effect of Violation
    test: ANOVA
    p: 0.12
    n: 31 deaf and 31 hearing participants
  - about: Group x Violation
    test: ANOVA interaction
    statistic: F(1,60) = 5.41
    p: 0.0234
    n: 31 deaf and 31 hearing participants
  criterion: The group ANOVA of the opening comment, type 3 against type 1, critical word, 600 to
    900 ms. Reproduced when Group x Violation has p < 0.05 and violation minus control is more
    positive in the hearing group. The main effect of Violation is reported.
- id: fig5b-agreement-p600-hearing
  statement: Hearing readers showed a P600 to verb agreement violations, a larger positivity than to
    control sentences.
  source: Results, Agreement violations, P600 epoch, critical word; Figure 5B
  quote: for the hearing readers, there was a significant main effect for Agreement violation
    (F(1,30) = 6.61, p = .0153 ... with agreement violations producing a larger positivity compared
    to control sentences
  statistics:
  - test: within-subjects ANOVA, main effect of Violation
    statistic: F(1,30) = 6.61
    p: 0.0153
    n: 31 hearing participants
  criterion: The within-group ANOVA of the opening comment in the hearing group, type 3 against type
    1, critical word, 600 to 900 ms. Reproduced when the main effect of Violation has p < 0.05 and
    violation minus control is positive.
- id: fig5a-agreement-p600-deaf-none
  statement: Deaf readers showed no P600 effect to verb agreement violations.
  source: Results, Agreement violations, P600 epoch, critical word; Figure 5A
  quote: The deaf readers showed no significant effects of Agreement
  statistics:
  - about: all effects that involve Violation, deaf group
    test: within-subjects ANOVA
    p: 0.36
    p_relation: ">"
    n: 31 deaf participants
  criterion: A claim of absence, judged on the paper's test, the within-group ANOVA of the opening
    comment in the deaf group, type 3 against type 1, critical word, 600 to 900 ms. Reproduced
    when no effect that involves Violation has p < 0.05; not reproduced when any does. The size of
    the difference is reported.
- id: fig5cd-agreement-final-n400
  statement: The final word of sentences with a verb agreement violation elicited a larger
    negativity than the final word of control sentences.
  source: Results, Agreement violations, Final word; Figure 5C and 5D
  quote: There was a significant main effect of Agreement violation (F(1,60) = 7.1, p = .0099 ...
    with agreement violations exhibiting stronger negativity than control sentences
  statistics:
  - test: ANOVA, main effect of Violation
    statistic: F(1,60) = 7.1
    p: 0.0099
    n: 31 deaf and 31 hearing participants
  criterion: The group ANOVA of the opening comment, type 3 against type 1, final word, with both
    readings of the final-word window (350 to 550 ms, 350 to 500 ms). Reproduced when the main
    effect of Violation has p < 0.05 and violation minus control is negative. The difference in
    each group is reported.
- id: fig6-double-n400
  statement: Across groups, double violations produced a larger negativity than control sentences in
    the N400 window at the critical word.
  source: Results, Double violations, N400 epoch, critical word; Figure 6A and 6B
  quote: There was a significant main effect of Double violations (F(1,60) = 21.61, p < .0001 ...
    with double violations producing larger negativities than control sentences
  statistics:
  - about: main effect of Violation
    test: ANOVA
    statistic: F(1,60) = 21.61
    p: 0.0001
    p_relation: "<"
    n: 31 deaf and 31 hearing participants
  - about: Group x Violation x Laterality
    test: ANOVA interaction
    statistic: F(2,120) = 4.23
    p: 0.0255
    corrected: Greenhouse-Geisser (sphericity)
    n: 31 deaf and 31 hearing participants
  criterion: The group ANOVA of the opening comment, type 4 against type 1, critical word, 350 to
    550 ms. Reproduced when the main effect of Violation has p < 0.05 and violation minus control
    is negative. The Group x Violation x Laterality interaction is reported.
- id: fig6a-double-n400-deaf
  statement: Deaf readers showed an N400 effect to double violations, largest over central-posterior
    sites.
  source: Results, Double violations, N400 epoch, critical word; Figure 6A
  quote: The deaf readers showed a significant main effect of Double violations (F(1,30) = 23.02, p
    < .0001 ... double violations produced larger negativities towards the central posterior part
    of the head
  statistics:
  - about: main effect of Violation
    test: within-subjects ANOVA
    statistic: F(1,30) = 23.02
    p: 0.0001
    p_relation: "<"
    n: 31 deaf participants
  - about: Violation x Laterality x Anteriority
    test: within-subjects ANOVA
    statistic: F(8,240) = 3.52
    p: 0.0079
    corrected: Greenhouse-Geisser (sphericity)
    n: 31 deaf participants
  criterion: The within-group ANOVA of the opening comment in the deaf group, type 4 against type 1,
    critical word, 350 to 550 ms. Reproduced when the main effect of Violation has p < 0.05 with a
    negative difference, the three-way interaction has p < 0.05, and the difference is more
    negative over the nine central-posterior sites than over the other six; partially reproduced
    when the main effect holds and the rest does not.
- id: fig6b-double-n400-hearing
  statement: Hearing readers showed larger negativities to double violations towards
    central-posterior sites in the N400 window.
  source: Results, Double violations, N400 epoch, critical word; Figure 6B
  quote: The hearing readers exhibited a significant interaction between Double violations and
    Anteriority (F(4,120) = 6.08, p = .006 ... with larger negativities for double violations
    towards the central posterior region
  statistics:
  - about: Violation x Anteriority
    test: within-subjects ANOVA
    statistic: F(4,120) = 6.08
    p: 0.006
    corrected: Greenhouse-Geisser (sphericity)
    n: 31 hearing participants
  criterion: The within-group ANOVA of the opening comment in the hearing group, type 4 against type
    1, critical word, 350 to 550 ms. Reproduced when Violation x Anteriority has p < 0.05,
    violation minus control is negative over the nine central-posterior sites, and it is more
    negative there than over the other six.
- id: fig6-double-p600-group-interaction
  statement: The effect of double violations in the P600 window differed between the groups, being
    more positive in hearing than in deaf readers, with no main effect across groups.
  source: Results, Double violations, P600 epoch, critical word; Figure 6A and 6B
  quote: There was no significant main effect for Double violations ( p = .97); however there was a
    significant interaction between Group and Double violations (F(1,60) = 4.26, p = .0434 ... and
    between Group, Double violations, and Laterality (F(2,120) = 3.47, p = .0368
  statistics:
  - about: main effect of Violation
    test: ANOVA
    p: 0.97
    n: 31 deaf and 31 hearing participants
  - about: Group x Violation
    test: ANOVA interaction
    statistic: F(1,60) = 4.26
    p: 0.0434
    n: 31 deaf and 31 hearing participants
  - about: Group x Violation x Laterality
    test: ANOVA interaction
    statistic: F(2,120) = 3.47
    p: 0.0368
    corrected: Greenhouse-Geisser (sphericity)
    n: 31 deaf and 31 hearing participants
  criterion: The group ANOVA of the opening comment, type 4 against type 1, critical word, 600 to
    900 ms. Reproduced when Group x Violation has p < 0.05 and violation minus control is more
    positive in the hearing group; partially reproduced when only Group x Violation x Laterality
    has p < 0.05, with the hearing effect the more positive. The main effect of Violation is
    reported.
- id: fig6a-double-p600-deaf-right-negativity
  statement: In the P600 window deaf readers showed no positivity to double violations but a
    stronger negativity towards the right side of the head.
  source: Results, Double violations, P600 epoch, critical word; Figure 6A
  quote: The deaf readers showed a significant three-way interaction between Double violations,
    Laterality, and Anteriority (8,240) = 2.71, p = .0263 ... double violations exhibited stronger
    negativities towards the right side of the head
  statistics:
  - about: Violation x Laterality x Anteriority
    test: within-subjects ANOVA
    statistic: F(8,240) = 2.71
    p: 0.0263
    corrected: Greenhouse-Geisser (sphericity)
    n: 31 deaf participants
  criterion: The within-group ANOVA of the opening comment in the deaf group, type 4 against type 1,
    critical word, 600 to 900 ms. Reproduced when the three-way interaction has p < 0.05 and
    violation minus control is negative over the five right sites and more negative there than
    over the five left sites.
- id: fig6b-double-p600-hearing-posterior
  statement: Hearing readers showed a P600 to double violations when only the nine central-posterior
    sites were analysed (an exploratory test), and no significant effect over all 15 sites.
  source: Results, Double violations, P600 epoch, critical word; Figure 6B
  quote: The hearing readers showed no significant Double violation effects ... we conducted a
    separate exploratory analysis including only the posterior electrodes ... which revealed that
    the hearing readers exhibited a significant main effect of Double violations (F(1,30) = 4.83,
    p = .0358
  statistics:
  - about: all effects that involve Violation, 15 sites
    test: within-subjects ANOVA
    p: 0.12
    p_relation: ">"
    n: 31 hearing participants
  - about: main effect of Violation, nine central-posterior sites
    test: within-subjects ANOVA
    statistic: F(1,30) = 4.83
    p: 0.0358
    n: 31 hearing participants
  criterion: Hearing group, type 4 against type 1, critical word, 600 to 900 ms, a within-subjects
    ANOVA with Violation, Laterality (three levels) and Anteriority (central, parietal,
    occipital) on the nine sites the paper lists. Reproduced when the main effect of Violation
    has p < 0.05 and violation minus control is positive. The within-group ANOVA over the 15 sites
    is run and reported beside it (paper, all p > .12); a significant effect there does not
    count against the claim if it is a positivity.
- id: fig6cd-double-final-n400
  statement: The final word of sentences with a double violation elicited a larger negativity than
    the final word of control sentences.
  source: Results, Double violations, Final word; Figure 6C and 6D
  quote: There was a significant main effect of Double violations (F(1,60) = 16.07, p = .0002 ...
    double violations produced larger negativities compared to control sentences
  statistics:
  - test: ANOVA, main effect of Violation
    statistic: F(1,60) = 16.07
    p: 0.0002
    n: 31 deaf and 31 hearing participants
  criterion: The group ANOVA of the opening comment, type 4 against type 1, final word, with both
    readings of the final-word window (350 to 550 ms, 350 to 500 ms). Reproduced when the main
    effect of Violation has p < 0.05 and violation minus control is negative.
- id: fig7a-word-order-n400-deaf-right
  statement: Deaf readers showed a right-lateralized negativity to word order violations in the N400
    window at the critical word.
  source: Results, Word order violations, N400 epoch, critical word; Figure 7A
  quote: for the deaf readers there was a significant Word Order by Laterality interaction (F (2,60)
    = 8.52, p = .002 ... deaf readers exhibited a right-lateralized N400 effect, with word order
    violations producing a larger negativity than control sentences
  statistics:
  - about: Violation x Laterality, deaf group
    test: within-subjects ANOVA
    statistic: F(2,60) = 8.52
    p: 0.002
    corrected: Greenhouse-Geisser (sphericity)
    n: 31 deaf participants
  - about: Group x Violation x Anteriority (marginal)
    test: ANOVA interaction
    statistic: F(4,240) = 2.87
    p: 0.066
    corrected: Greenhouse-Geisser (sphericity)
    n: 31 deaf and 31 hearing participants
  criterion: The within-group ANOVA of the opening comment in the deaf group, type 5 against type 6,
    critical word, 350 to 550 ms. Reproduced when Violation x Laterality has p < 0.05 and violation
    minus control is negative over the five right sites and more negative there than over the five
    left sites. The group ANOVA's effects are reported.
- id: fig7b-word-order-n400-hearing-none
  statement: Hearing readers showed no such effect of word order violations in the N400 window.
  source: Results, Word order violations, N400 epoch, critical word; Figure 7B
  quote: For the hearing readers, there were no significant interactions with Word Order
  statistics:
  - about: interactions with Violation, hearing group
    test: within-subjects ANOVA
    p: 0.108
    p_relation: ">"
    n: 31 hearing participants
  criterion: A claim of absence, judged on the paper's test, the within-group ANOVA of the opening
    comment in the hearing group, type 5 against type 6, critical word, 350 to 550 ms. Reproduced
    when no interaction with Violation has p < 0.05; not reproduced when any does. The paper gives
    no main effect for this group, so that is reported and does not decide. The size of the
    difference is reported.
- id: fig7-word-order-p600
  statement: Word order violations produced a larger positivity (P600) than control sentences across
    groups, with no significant difference between the groups.
  source: Results, Word order violations, P600 epoch, critical word; Figure 7A and 7B
  quote: There was a significant main effect of Word Order violation (F(1,60) = 22.84, p < .0001 ...
    with word order violations producing a larger positivity compared to control sentences; however
    there were no significant Group and Word Order violation interactions
  statistics:
  - about: main effect of Violation
    test: ANOVA
    statistic: F(1,60) = 22.84
    p: 0.0001
    p_relation: "<"
    n: 31 deaf and 31 hearing participants
  - about: interactions of Group and Violation
    test: ANOVA interaction
    p: 0.09
    p_relation: ">"
    n: 31 deaf and 31 hearing participants
  criterion: The group ANOVA of the opening comment, type 5 against type 6, critical word, 600 to
    900 ms. Reproduced when the main effect of Violation has p < 0.05 with a positive difference
    and no interaction that involves both Group and Violation has p < 0.05; partially reproduced
    when the main effect holds and such an interaction is significant.
- id: fig7a-word-order-p600-deaf
  statement: Deaf readers showed a P600 to word order violations.
  source: Results, Word order violations, P600 epoch, critical word; Figure 7A
  quote: The deaf readers showed a significant main effect of Word Order (F(1,30) = 18.58, p = .0002
    ... with word order violations being more positive than control sentences.
  statistics:
  - about: main effect of Violation
    test: within-subjects ANOVA
    statistic: F(1,30) = 18.58
    p: 0.0002
    n: 31 deaf participants
  criterion: The within-group ANOVA of the opening comment in the deaf group, type 5 against type 6,
    critical word, 600 to 900 ms. Reproduced when the main effect of Violation has p < 0.05 and
    violation minus control is positive. The interactions with scalp site (paper, all p > .07) are
    reported.
- id: fig7b-word-order-p600-hearing
  statement: Hearing readers showed a P600 to word order violations, larger at posterior sites.
  source: Results, Word order violations, P600 epoch, critical word; Figure 7B
  quote: For the hearing readers there also was a significant main effect for Word Order (F(1,30) =
    6.3, p = .0177 ... there was a significant interaction between Word Order and Anteriority
    (F(4,120) = 6, p = .0071 ... with word order violations showing a larger positivity at
    posterior electrodes
  statistics:
  - about: main effect of Violation
    test: within-subjects ANOVA
    statistic: F(1,30) = 6.3
    p: 0.0177
    n: 31 hearing participants
  - about: Violation x Anteriority
    test: within-subjects ANOVA
    statistic: F(4,120) = 6
    p: 0.0071
    corrected: Greenhouse-Geisser (sphericity)
    n: 31 hearing participants
  criterion: The within-group ANOVA of the opening comment in the hearing group, type 5 against type
    6, critical word, 600 to 900 ms. Reproduced when the main effect of Violation has p < 0.05 with
    a positive difference, Violation x Anteriority has p < 0.05, and the difference is more
    positive over the nine central-posterior sites (which the paper also calls "the posterior
    electrodes") than over the other six; partially reproduced when only the main effect holds.
- id: fig7cd-word-order-final-n400
  statement: The final word of sentences with a word order violation elicited a larger negativity
    than the final word of control sentences.
  source: Results, Word order violations, Final word; Figure 7C and 7D
  quote: There was a significant main effect of Word Order violations (F(1,60) = 70.75, p < .0001 ...
    word order violations produced a larger negativity compared to control sentences.
  statistics:
  - test: ANOVA, main effect of Violation
    statistic: F(1,60) = 70.75
    p: 0.0001
    p_relation: "<"
    n: 31 deaf and 31 hearing participants
  criterion: The group ANOVA of the opening comment, type 5 against type 6, final word, with both
    readings of the final-word window (350 to 550 ms, 350 to 500 ms). Reproduced when the main
    effect of Violation has p < 0.05 and violation minus control is negative.
- id: final-word-n400-no-group-difference
  statement: The sentence-final N400 effects did not differ between deaf and hearing readers for any
    of the four violation types.
  source: Results, Final word paragraphs of the Semantic, Agreement, Double and Word order
    violations sections; Figures 4 to 7, panels C and D
  quote: this effect did not interact with the group factor ... There were no significant
    interactions between Agreement violation and Group ... There were no significant interactions
    between Double violations and group ... There were no significant interactions between Word
    Order violations and Group
  statistics:
  - about: interactions of Group and Violation, semantic
    test: ANOVA interaction
    p: 0.43
    p_relation: ">"
    n: 31 deaf and 31 hearing participants
  - about: interactions of Group and Violation, agreement
    test: ANOVA interaction
    p: 0.1
    p_relation: ">"
    n: 31 deaf and 31 hearing participants
  - about: interactions of Group and Violation, double
    test: ANOVA interaction
    p: 0.15
    p_relation: ">"
    n: 31 deaf and 31 hearing participants
  - about: interactions of Group and Violation, word order
    test: ANOVA interaction
    p: 0.12
    p_relation: ">"
    n: 31 deaf and 31 hearing participants
  criterion: A claim of absence, judged on the paper's tests, the four final-word group ANOVAs of the
    opening comment, with the window of the Methods (350 to 550 ms) and that of the Results
    headings (350 to 500 ms) both shown. Reproduced when no interaction that involves both Group
    and Violation has p < 0.05 in any of the four; not reproduced when any does. The size of the
    effect in each group is reported.
- id: table5-deaf-erp-reading-none
  statement: In deaf readers no ERP effect at the critical word correlated with reading
    comprehension.
  source: Results, Correlation results, paragraph 1; Table 5
  quote: For the deaf readers, ERP magnitudes did not correlate with reading scores for the critical
    word or the final word.
  criterion: A claim of absence, judged on the paper's test, the correlation method of the opening
    comment, for the five critical-word magnitudes in the deaf group. Reproduced when none has p <
    0.05; not reproduced when any does. The coefficients are reported beside those of Table 5
    (semantic N400 -.031, agreement P600 .268, double N400 .124, double P600 .059, word order P600
    .140). The final word is judged in table5-final-word-reading-none.
- id: table5-hearing-semantic-n400-reading
  statement: In hearing readers the semantic N400 magnitude correlated positively with reading
    comprehension, so that better readers had a smaller N400 effect.
  source: Results, Correlation results, paragraph 1; Table 5
  quote: For the hearing readers, there was a positive correlation between reading scores and the
    magnitude of the semantic violation N400 ... such that as reading scores increased, the
    magnitude of the semantic N400 effect decreased
  statistics:
  - about: semantic N400 magnitude and WJ Passage Comprehension, hearing
    test: correlation
    statistic: r = .374
    p: 0.05
    p_relation: "<"
    n: 31 hearing participants
  criterion: The correlation method of the opening comment, type 2 minus type 1, critical word, 350 to
    550 ms, hearing group. Reproduced when r is positive with p < 0.05. The coefficient is reported
    beside that of Table 5.
- id: table5-hearing-p600-reading
  statement: In hearing readers better reading comprehension went with a larger P600 to double
    violations and, marginally, to verb agreement violations.
  source: Results, Correlation results, paragraph 1; Table 5
  quote: there was a positive correlation between reading scores and the magnitude of ... the verb
    agreement violation P600 (marginal effect), and the double violation P600
  statistics:
  - about: agreement P600 magnitude and WJ Passage Comprehension, hearing
    test: correlation
    statistic: r = .327
    p: 0.072
    n: 31 hearing participants
  - about: double P600 magnitude and WJ Passage Comprehension, hearing
    test: correlation
    statistic: r = .446
    p: 0.05
    p_relation: "<"
    n: 31 hearing participants
  criterion: The correlation method of the opening comment, types 3 and 4 minus type 1, critical word,
    600 to 900 ms, hearing group. Reproduced when the double P600 has a positive r with p < 0.05
    and the agreement P600 a positive r with p < 0.1 (the paper calls p = .072 marginal);
    partially reproduced when one of the two holds. The coefficients are reported beside those of
    Table 5.
- id: table5-final-word-reading-none
  statement: In neither group did the N400 effect at the final word correlate with reading
    comprehension, for any violation type.
  source: Results, Correlation results, paragraph 1; Table 5
  quote: Neither the deaf nor hearing readers exhibited a correlation between reading ability and
    the magnitude of the N400 at final word for any of the violation conditions.
  criterion: A claim of absence, judged on the paper's test, the correlation method of the opening
    comment, for the final-word N400 of the four violation types in each group (eight
    correlations), with both readings of the final-word window shown. Reproduced when none has p <
    0.05; not reproduced when any does. Table 5 has two final-word values for double violations (in
    its rows Double N400 and Double P600) and does not say how they differ; the text speaks only of
    the N400, which is what is judged. The coefficients are reported beside those of Table 5.
- id: table7-hearing-agreement-p600-predicts-reading
  statement: In a multiple regression, the P600 to verb agreement violations marginally predicted
    higher reading comprehension in hearing readers, and not in deaf readers.
  source: Results, Correlation results, paragraph 2; Tables 6 and 7, Block 2
  quote: for only the hearing readers the magnitude of the P600 elicited by verb agreement
    violations alone marginally predicted higher reading scores ( p = .064)
  statistics:
  - about: agreement P600 as predictor, hearing
    test: multiple regression coefficient
    statistic: coefficient .394 (SE .203), t = 1.939
    p: 0.064
    n: 31 hearing participants
  - about: agreement P600 as predictor, deaf
    test: multiple regression coefficient
    statistic: coefficient .804 (SE .478), t = 1.683
    p: 0.104
    n: 31 deaf participants
  criterion: Ordinary least squares in each group, WJ Passage Comprehension on years of education,
    semantic N400, agreement P600 and word order P600 magnitudes at the critical word (Tables 6
    and 7, Block 2), magnitudes from the correlation method of the opening comment. Reproduced
    when the agreement P600 coefficient is positive with p < 0.1 (the paper calls p = .064
    marginal) in the hearing group and has p of 0.1 or more in the deaf group; partially reproduced
    when it is so in the hearing group and also has p < 0.1 in the deaf group. The Discussion gives
    p = .734 for the deaf readers where Table 6 gives .104; both are above the threshold and the
    table is followed.
- id: table6-7-other-predictors-none
  statement: In the multiple regressions years of education did not predict reading comprehension in
    either group, the N400 did not predict it in deaf readers, and the N400 and P600 to double
    violations did not predict it in either group.
  source: Results, Correlation results, paragraph 2; Tables 6 and 7
  quote: years of education did not predict reading scores for either group, and there was no
    relationship between the amplitude of the N400 effect and reading skill for the deaf readers
    ... the amplitude of the N400 and P600 effects elicited by the double violation condition did
    not predict reading scores for either group
  statistics:
  - about: years of education alone (Block 1), deaf
    test: regression coefficient
    statistic: coefficient .289 (SE .293), t = .984
    p: 0.333
    n: 31 deaf participants
  - about: years of education alone (Block 1), hearing
    test: regression coefficient
    statistic: coefficient .406 (SE .259), t = 1.57
    p: 0.127
    n: 31 hearing participants
  - about: semantic N400 (Block 2), deaf
    test: multiple regression coefficient
    statistic: coefficient -.407 (SE .416), t = -.978
    p: 0.337
    n: 31 deaf participants
  - about: double N400 (Block 3), deaf
    test: multiple regression coefficient
    statistic: coefficient .299 (SE .521), t = .574
    p: 0.571
    n: 31 deaf participants
  - about: double P600 (Block 3), deaf
    test: multiple regression coefficient
    statistic: coefficient -.019 (SE .400), t = -.047
    p: 0.963
    n: 31 deaf participants
  - about: double N400 (Block 3), hearing
    test: multiple regression coefficient
    statistic: coefficient .016 (SE .234), t = .069
    p: 0.945
    n: 31 hearing participants
  - about: double P600 (Block 3), hearing
    test: multiple regression coefficient
    statistic: coefficient .196 (SE .336), t = .583
    p: 0.564
    n: 31 hearing participants
  criterion: A claim of absence, judged on the paper's regressions in each group. Block 1 has years of
    education alone; Block 2 is as in table7-hearing-agreement-p600-predicts-reading; Block 3 has
    years of education, double N400 and double P600 (Tables 6 and 7). Reproduced when none of the
    seven coefficients listed under statistics, nor years of education in Blocks 2 and 3, has p <
    0.05; not reproduced when any does. The coefficients are reported.
EOF
python tools/claims_check.py claims/emmorey-2025.yaml paper/*.txt
grep -nE '—|[Rr]ather' claims/emmorey-2025.yaml
python - <<'E'
import yaml
c=yaml.safe_load(open('claims/emmorey-2025.yaml'))['claims']
for k in('quote','inferred','statistics','expected','criterion'):print(k,sum(k in x for x in c))
E
python -c "
from scipy import stats as s
print(s.t.sf(1.57,60),s.t.sf(.43,60),s.t.cdf(-.734,26))" ; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

The file passes the checker. I'll check the arithmetic behind the header notes using the standard library.

**Agent calls Bash**

```bash
python - <<'E'
import math
def sf(t,v,n=20000,U=60):
    c=math.exp(math.lgamma((v+1)/2)-math.lgamma(v/2))/math.sqrt(v*math.pi)
    h=(U-t)/n
    return h*c*sum((1 if 0<i<n else .5)*(1+(t+i*h)**2/v)**(-(v+1)/2) for i in range(n+1))
print("t1.57",sf(1.57,60),"t.43",sf(.43,60))
r=.327;t=r*math.sqrt(29/(1-r*r));print("r.327 two-tailed",2*sf(t,29))
for n,a,sa,b,sb in[("PPVT",202.3,11.5,198.1,15.9),("PC",37.2,3.3,35.6,5.2),("RF",78.9,18.3,73.4,13.1)]:
    t=(a-b)/math.sqrt((sa*sa+sb*sb)/31);print(n,"one",sf(t,60),"two",2*sf(t,60))
print(math.sqrt(.032),math.sqrt(.079),11.4/.093,8.7/.078)
E
```

```
t1.57 0.06083724807669932 t.43 0.3343681770610542
r.327 two-tailed 0.0725631737224751
PPVT one 0.11903638775026516 two 0.23807277550053033
PC one 0.07662490836806969 two 0.15324981673613938
RF one 0.08935343225404067 two 0.17870686450808135
0.17888543819998318 0.2810693864511039 122.58064516129032 111.53846153846153
```

**Agent calls Bash**

```bash
sed -i 's/imply about 122 and 111 trials/imply about 123 and 112 trials/' claims/emmorey-2025.yaml && grep -n "123 and 112" claims/emmorey-2025.yaml && python tools/claims_check.py claims/emmorey-2025.yaml paper/*.txt; rm -rf "$TMPDIR/fig"
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/emmorey-2025.yaml` with 43 claims. The checker reports 0 problems, and nothing is committed.

## Text read
- **Version:** I read the PubMed Central full text (PMC12302020, the NIH author manuscript), including the Methods, figure legends and Tables 1 to 7.
- **Supplement and code:** the text cites no supplement and links no code.
- **Dataset:** I did not look at its files or its archive page.

## Claims
| | Count |
|---|---|
| Claims | 43 |
| With a quote | 42 |
| Marked `inferred` (Table 3 accuracies, stated in no sentence) | 1 |
| With statistics | 39 |
| With a criterion | 43 |
| With expected values (Table 3, 10% tolerance) | 1 |

The four claims without statistics are Table 3 and three absences of correlation for which the paper prints no p-value.

## Details left open, and the readings named
- **Analysed sites:** the text names only 9 of the 15.
  - Reading (a) adds FP1, FPz, FP2 and F3, Fz, F4.
  - Reading (b) is the sites marked in Figure 2, which replaces (a) if the author can see it and they differ.
- **Reference:** left mastoid as recorded, or the average of the two mastoids.
- **Final-word N400 window:** 350 to 550 ms (Methods and legends) or 350 to 500 ms (Results headings).
- **Artifact rejection:** a threshold on the eye channels only, or on the eye and scalp channels, set to match the reported rejection rates.
- **d' scores:** false alarms from each violation's own controls or from all controls pooled, and two corrections for rates of 0 or 1.
- **Tukey tests:** a repeated-measures or an independent error term.
- **Table 3 control row:** both control types pooled, or type 1 only.
- **Control-word N400 comparison:** 15 or 9 sites; the paper does not name the test.
- **No readings needed:** the paper states no high-pass filter, so none is applied. A standard zero-phase low-pass filter is used.
- **Tails of the t-tests:** not stated. I used one-tailed because the printed p-values fit that.

## Missing from the paper
- **Figure 2:** there is no PDF or figure image. I tried to fetch it from Europe PMC, but one request was refused and the other timed out. Supplying it would settle the site list.
- **Excluded participants:** the four are not identified.

## Contradictions in the paper, noted in the file
- **Word order d' and reading:** the Discussion says the link is in hearing readers, but the Results and Table 4 say deaf readers. I followed the Results.
- **Word order P600 and reading:** the conclusion claims a link in hearing readers that Table 5 does not show. I followed the table.
- **d' group tests:** the printed t(60) = −1.57 does not fit the printed p < .002.
- **Agreement P600 in the deaf regression:** p is .734 in the Discussion and .104 in Table 6. I followed the table.
- **Rejected trials:** the printed counts and percentages imply about 123 and 112 trials per participant, not 180.

## End of run

15 turns, 5 minutes, $1.39 at API prices, result: success.
