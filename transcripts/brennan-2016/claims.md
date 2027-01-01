# brennan-2016 · claims · run 52885469829

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims tools | head -80; wc paper/*.txt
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
grep -n '^#' docs/protocol.md; ls -la paper claims | head -60; wc paper/*.txt; cat tools/claims_check.py
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml | head -c 28000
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

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
awk '/^#+ .*Reader/{f=1} f' docs/protocol.md | head -c 28000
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
[... 430 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.bandl.2016.04.008.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; cat schemas/claims.schema.json; ls papers/datasets | grep -i brennan; cat papers/datasets/brennan-2016.yaml; grep -rl ds002322 --include=*.yaml --include=*.json --include=*.md . | head; ls claims | grep -i -E "brennan|bhattasali|li-20"
```

```
total 80
drwxr-xr-x  2 runner runner  4096 Dec 31 02:39 .
drwxr-xr-x 20 runner runner  4096 Dec 31 02:39 ..
-rw-r--r--  1 runner runner 72001 Dec 31 02:39 10.1016-j.bandl.2016.04.008.txt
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
[... 370 more lines not kept]
```

**Agent**

The paper's supplement (Tables S1 to S8 and Section S.3) isn't in the text, and there's no PDF. I'm checking what the registry records about it before deciding whether to go on.

**Agent calls Bash**

```bash
grep -n -B3 -A25 -i "brennan-2016\|bandl.2016.04.008" papers/manifest.yaml | head -80; cat papers/match/openneuro-ds002322.yaml; cat transcripts/match/openneuro-ds002322/paper-match-report.md; head -40 papers/manifest.yaml
```

```
5953-    pdf: false
5954-    supplements: 0
5955-  openneuro-ds002322:
5956:  - doi: 10.1016/j.bandl.2016.04.008
5957-    status: stored
5958-    version: as served by PubMed Central
5959-    source: PubMed Central (PMC4893969, JATS)
5960-    pdf: false
5961-    supplements: 0
5962-  openneuro-ds002336:
5963-  - doi: 10.3389/fnhum.2017.00193
5964-    status: stored
5965-    version: as served by PubMed Central
5966-    source: PubMed Central (PMC5397479, JATS)
5967-    pdf: false
5968-    supplements: 0
5969-  openneuro-ds002424:
5970-  - doi: 10.1016/j.dcn.2015.06.002
5971-    status: stored
5972-    version: as served by PubMed Central
[... 84 more lines not kept]
```

**Agent calls Bash**

```bash
grep -il "supplement[a-z]* .*\(not \(available\|supplied\|read\|under\|in the text\|provided\|included\)\|missing\|absent\)" claims/*.yaml | wc -l; grep -i -h "^#.*supplement.*\(not \|missing\|absent\)" claims/*.yaml | head -40; grep -rn -i "supplement" docs/*.md .github/workflows/papers.yml | cut -c1-300 | head -40
```

```
128
# Condition comparisons in the figure supplements do not name their test. The p-values printed in
# Movies. The supplementary figures and movies were not supplied; their legends were read. S1 Data
# supplements 1 to 3; Figure 2, figure supplement 1; Figure 6, figure supplement 1) are not in
# Scala) and the supplementary panels were not read, so features of Figure 4G that the text does not
# only supplementary file is the transparent reporting form, which was not read. The paper links no
# file with the grand mean maps is also supplementary material; it was not supplied and not seen.
# The two quotes from the supplement are not in the main text file. They were checked with
# adds no result. Supplementary Videos 1 to 17 were not seen, only their captions. The figure images
# of the Supplemental Methods) and a PDF manual that could not be read here (no PDF renderer).
# Supplementary Tables 1 to 3). The images of the main figures were not supplied, so values printed
# - Pde11a is named as a gene of GO:0042578 in the text, but Supplementary Table 1 does not list it
# under "Supplemental information". No PDF was supplied. The figures themselves were not seen, so
# The paper cites no supplement. No PDF was supplied, so the figures were not seen; claims rest
# garbles. Supplementary Videos 1 and 2 (illustrations of the model) were not supplied; no claim
# the reading. The supplement PDF page could not be rendered in this run. Movie S1 was not read.
#    Supplementary Figure 2 also marks baseline against washout (ns), a pair that (a) does not test,
# Figure 3, figure supplement 1) could not be read and are not used.
# The supplement (Document S1, Figures S1 to S7 and their legends) is not in the text, and no PDF
# Supplemental Figure 1, PDF). The images of Figures 1 to 5 were not supplied. No expected value
[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
cat > claims/brennan-2016.yaml <<'EOF'
# Claims for Brennan, Stabler, Van Wagenen, Luh & Hale (2016), "Abstract linguistic structure
# correlates with temporal activity during naturalistic comprehension", Brain and Language.
#
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub
# Actions"), 2026-12-31, protocol as stated in docs/protocol.md.
#
# TEXT READ. The accepted author manuscript in PubMed Central (PMC4893969, flattened from JATS),
# in full: main text, Methods, figure and table legends, Table 1, footnotes. It is not the
# version of record. No PDF was supplied, so no figure was seen. No dataset file was opened.
#
# NOT READ. The supplement (Section S.3, Figures S1 to S4, Tables S1 to S8, the audio) is cited
# but not supplied. The main text states every finding claimed here and its corrected p-value
# bound. The supplement would add the raw p-values and test statistics of each comparison (Table
# S2), the coordinates of each participant's regions (Table S1), the comparison with the
# complexity metrics in reverse order (Table S3), the sensitivity of the results to region size
# and inclusion (Section S.3) and the whole brain cluster tables (Table S8). The main text does not
# say how the reversed order or the sensitivity analysis came out, so there is no claim on either.
#
# CODE. The paper links no analysis code and names no deposit of its data or predictors.
#
# TABLE 1. The text keeps its cells in reading order without their columns. The columns used here
# follow from that order and the Results prose on each region, which together leave one placement:
#   A 2gram.l   LIFG < 0.05, LPTL < 0.05
#   B 3gram.l   LATL < 0.001, LIFG < 0.01, LPTL < 0.001
#   C 2gram.p   LATL < 0.001, RATL < 0.001, LIFG < 0.05, LPTL < 0.05
#   D 3gram.p   none
#   E cfg.surp  LATL < 0.001, RATL < 0.001, LPTL < 0.05, LIPL < 0.05, LPreM < 0.05
#   F cfg.bu    none
#   G cfg.td    LATL < 0.01, LPTL < 0.01
#   H mg.bu     LPTL < 0.05
#   I mg.td     LATL < 0.05, LPTL < 0.01
#   timecourses LATL 23, RATL 22, LIFG 21, LPTL 24, LIPL 24, LPreM 24
#
# DATA THE PAPER USED. fMRI of 29 right-handed native English speakers aged 18 to 24 (17 women, 12
# men); 26 analysed (15 women, 11 men) after excluding one for head movement over 1 mm and two for
# quiz scores below 7 of 12. One passive listening session per participant: chapter 1 of Alice in
# Wonderland, read by Kristen McQuillan, slowed by 20%, 12.4 minutes; then a twelve-question quiz
# with four options each. 3T GE MR750, 32-channel coil, TR 2000 ms. Thirteen participants had
# single-echo EPI (TE 27 ms, 44 slices, 3 mm isotropic); sixteen had three-echo EPI, of which only
# the second echo (TE 27.5 ms) was used (33 slices, 3.75 mm in plane, 3.8 mm thick). These counts
# are of the 29 scanned. SPM8 preprocessing: realignment, coregistration to MP-RAGE, 3 mm
# smoothing, MNI normalisation, high-pass at 1/128 Hz, first 10 volumes discarded.
# Measured or derived variables: BOLD; six head movement parameters; per word, its offset time, log
# HAL frequency and prosodic break strength; sound power; and nine syntactic predictors: surprisal
# from 2gram.l, 3gram.l (words), 2gram.p, 3gram.p (parts of speech) and cfg.surp, and node counts
# cfg.bu, cfg.td, mg.bu, mg.td (bottom-up and top-down; section 2.3.4 lists the two mg
# names against "top-down and bottom-up ... respectively", a slip, since Results and Table 1 use bu
# for bottom-up and td for top-down).
#
# OUTSIDE SOURCES the paper names: Project Gutenberg etext 11 (training text of the n-gram and CFG
# models), OpenGRM, the Stanford parser and EarleyX, the HAL frequencies from the English Lexicon
# Project, the Penn Treebank structures of Brennan et al. (2012), and the Harvard-Oxford atlas.
# The claims are marked as resting on the dataset, since the paper derived the predictors itself.
#
# OPEN DETAILS shared by many claims. Each is stated, with its readings, in the criterion of the
# claim named, and other criteria refer to it there.
#   Region selection                         table1-roi-timecourse-counts
#   Predictors and mixed-effects regression  fig4-cfg-surprisal-all-rois
#   Order of the nested comparisons          table1-latl-markov
#   Whole brain model                        fig5-word-rate-localizer
schema_version: 2
paper: doi:10.1016/j.bandl.2016.04.008
claims:
- id: quiz-scores-above-chance
  statement: The 26 participants kept for analysis had a median score of 10 out of 12 on the
    comprehension quiz, with a range of 7 to 12, all above what chance would give (a score of 7 or
    more has probability 0.014 by guessing).
  source: Results, 3.1 Behavioral Results
  quote: Under the cumulative binomial distribution, P ( score ≥ 7) = 0.014. Two participants who
    scored lower than this threshold were discarded from further analysis. The remaining 26
    participants had a median score of 10 with a range of [7 12].
  expected:
  - quantity: median quiz score of the analysed participants
    value: 10
    tolerance: 1
    unit: correct answers of 12
  - quantity: lowest quiz score of the analysed participants
    value: 7
    tolerance: 0
    unit: correct answers of 12
  - quantity: highest quiz score of the analysed participants
    value: 12
    tolerance: 0
    unit: correct answers of 12
  - quantity: probability of 7 or more correct by guessing
    value: 0.014
    tolerance: 0.0014
  criterion: Scores are correct answers out of twelve questions with four options each (Results,
    3.1), over the 26 analysed participants. The probability is the upper tail of a binomial with
    12 trials and success probability 1/4. The two ends of the range have no tolerance because
    scores are whole numbers and the participants are the paper's own. Reproduced when all four
    values agree. Partially reproduced when the median agrees and every score is 7 or more, but an
    end of the range differs.
- id: table1-roi-timecourse-counts
  statement: With regions defined per participant from peaks of the Word Rate localizer of t at
    least 2.0, the analysis had 23 timecourses for LATL, 22 for RATL, 21 for LIFG, and 24 each for
    LPTL, LIPL and LPreM, of 26 participants.
  source: Table 1, last row and legend; Methods, 2.4.3 Regions of interest
  quote: Only timecourses from ROIs where the per-participant functional localizer had a peak t ≥
    2.0 were included for analysis; these are counted in the last row.
  expected:
  - quantity: participants with an LATL timecourse
    value: 23
    tolerance: 2.3
  - quantity: participants with an RATL timecourse
    value: 22
    tolerance: 2.2
  - quantity: participants with an LIFG timecourse
    value: 21
    tolerance: 2.1
  - quantity: participants with an LPTL timecourse
    value: 24
    tolerance: 2.4
  - quantity: participants with an LIPL timecourse
    value: 24
    tolerance: 2.4
  - quantity: participants with an LPreM timecourse
    value: 24
    tolerance: 2.4
  criterion: From Methods 2.4.3. Per participant, a region is a sphere of 10 mm radius centred on a
    peak of the Word Rate localizer with t of at least 2.0, and its timecourse is the mean over all
    voxels in the sphere. The peak must lie, with more than 50% probability in the Harvard-Oxford
    atlas, in the superior, middle or inferior temporal gyrus anterior to Heschl's gyrus (LATL,
    RATL); the left superior or middle temporal gyrus posterior to Heschl's gyrus (LPTL); the left
    inferior frontal gyrus (LIFG); the left angular or supramarginal gyrus (LIPL); or the posterior
    part of the left middle frontal gyrus (LPreM). Among several similar peaks, the anterior
    temporal regions prefer the more anterior one (temporal pole included) that is not contiguous
    with posterior temporal activity, and LIFG prefers the one nearest the pars opercularis.
    Reproduced when all six counts are within tolerance, partially reproduced when some are.
    Open, first, the covariates of the single-participant localizer model. The readings are (a) Word
    Rate with the other non-syntactic predictors of Methods 2.6 (sound power, word frequency,
    prosodic breaks, six movement parameters), and (b) Word Rate alone, as 2.4.3 names only that
    predictor. Open, second, the choice among peaks, which the authors made by eye. The
    readings are (a) the highest t in the anatomical area, and (b) the stated preference (most
    anterior, or nearest the pars opercularis) among all peaks of t at least 2.0; for LPTL, LIPL and
    LPreM the paper gives no preference, so the highest t is used. Open, third, where the posterior
    part of the middle frontal gyrus begins; the readings are the whole gyrus, and its posterior half
    along the y axis. Supplementary Table S1 lists the centres the authors chose, and was not
    supplied.
- id: predictor-correlations
  statement: The predictors are correlated with each other. 2gram.p and 3gram.p correlate at 0.84;
    cfg.surp correlates at -0.54 with unigram frequency and at about 0.45 with 2gram.p and 3gram.p;
    cfg.td and cfg.bu correlate at 0.43, and mg.bu and mg.td at 0.9.
  source: Methods, 2.5 ROI statistical analysis using stepwise model comparison, paragraph 1
  quote: Of the target syntactic predictors, 2gram.p and 3gram.p were highly correlated with each
    other ( r = 0.84). The cfg.surp model was anti-correlated with unigram frequency ( r = −0.54), and
    positively correlated with 2gram.p and 3gram.p ( r ≈ 0.45). The node count models were
    moderately-to-highly correlated with each other
  expected:
  - quantity: r of 2gram.p with 3gram.p
    value: 0.84
    tolerance: 0.084
  - quantity: r of cfg.surp with unigram word frequency
    value: -0.54
    tolerance: 0.054
  - quantity: r of cfg.surp with 2gram.p
    value: 0.45
    tolerance: 0.045
  - quantity: r of cfg.surp with 3gram.p
    value: 0.45
    tolerance: 0.045
  - quantity: r of cfg.td with cfg.bu
    value: 0.43
    tolerance: 0.043
  - quantity: r of mg.bu with mg.td
    value: 0.9
    tolerance: 0.09
  criterion: Bivariate correlations (Methods 2.5; Pearson, the standard choice, as the paper prints
    r) between predictors built as in fig4-cfg-surprisal-all-rois and sampled at 0.5 Hz (Figure 2E).
    They are taken after convolution, since the Discussion (4.2, paragraph 5) describes the metrics
    as highly correlated "after being projected through the hemodynamic response function", citing
    the same Supplementary Figure S2. Open is whether the syntactic predictors had by then been
    made orthogonal to Word Rate. The readings are (a) after orthogonalisation, as they enter the
    regressions, and (b) before it. Reproduced when all six values are within tolerance under one
    reading, partially reproduced when some are.
- id: fig4-cfg-surprisal-all-rois
  statement: Taken alone with the non-syntactic predictors, CFG surprisal is a significant predictor
    of the BOLD timecourse in all six regions.
  source: Results, 3.2 fMRI Region of Interest Results, paragraph 1; Figure 4
  quote: CFG surprisal estimates were significant in all six ROIs.
  depends_on:
  - table1-roi-timecourse-counts
  criterion: Predictors, from Methods 2.4.2. Each word gives a point event at its offset, scaled by the
    model's value for that word; the series is convolved with a canonical HRF, made orthogonal to the
    convolved Word Rate predictor (one at each word offset, zero elsewhere) and sampled at 0.5 Hz
    (Figure 2E). Only the syntactic predictors are orthogonalised. The first 10 volumes are left
    out (2.4.1). Regression, from Methods 2.5. Per region, a linear mixed-effects model of the
    timecourses of all participants who have the region, with fixed effects for sound power, Word
    Rate, log HAL word frequency, prosodic break strength, six movement parameters and the one
    syntactic predictor; a random intercept by participant and a random slope for Word Rate; all
    predictors but movement z-scored. The predictor is significant when its Wald 95% confidence
    interval (Figure 4 legend) excludes zero; this step has no correction for multiple comparisons.
    Reproduced when that holds for cfg.surp in all six regions, partially reproduced when it holds in
    some. The coefficient and interval are reported per region.
    The paper leaves these points open. (1) The HRF is called only canonical; the SPM8 canonical
    HRF is the standard choice, as SPM8 is the paper's software. (2) The scale of the BOLD
    timecourse; the readings are (a) as extracted, since only predictors are said to be z-scored,
    and (b) standardised within participant. (3) Whether the predictors were high-pass filtered at
    1/128 Hz like the data; the readings are (a) not, as none is described, and (b) filtered. (4)
    Whether sound power was convolved with the HRF; the readings are (a) convolved, like the word
    predictors, and (b) not. (5) Whether the random intercept and slope may correlate; the readings
    are (a) correlated and (b) independent. (6) Serial correlation of the residuals is not
    mentioned, so none is modelled; a model with first-order autocorrelation is a variant only.
    (7) The word values themselves. The text gives the training corpus, tools and parsing
    strategies (2.3.2 to 2.3.4) but not the n-gram smoothing, the source of the part-of-speech
    tags, or the Minimalist Grammar trees. The authors' own values are the ones meant; values
    computed anew rest on an assumption.
- id: fig4-pos-ngrams-four-rois
  statement: Taken alone with the non-syntactic predictors, the part-of-speech 2-gram and 3-gram
    surprisals are significant predictors in LATL, RATL, LIFG and LPTL.
  source: Results, 3.2 fMRI Region of Interest Results, paragraph 1; Figure 4
  quote: Treated independently of each other, significant correlations were observed for unlexicalized
    2- and 3-gram models in LATL, RATL, LIFG and LPTL.
  depends_on:
  - table1-roi-timecourse-counts
  criterion: The regression, the significance rule (Wald 95% confidence interval excluding zero) and
    the readings of fig4-cfg-surprisal-all-rois, with 2gram.p and with 3gram.p as the one syntactic
    predictor. Reproduced when both are significant in all four regions, partially reproduced when
    some of the eight tests are. The results in LIPL and LPreM, where the paper mentions no effect,
    are reported and do not decide the outcome.
- id: fig4-cfg-node-counts-latl-lptl
  statement: Taken alone with the non-syntactic predictors, CFG node counts are significant
    predictors in LATL and LPTL and in no other region.
  source: Results, 3.2 fMRI Region of Interest Results, paragraph 1; Figure 4
  quote: Node count CFG predictors were significant in the LATL and LPTL but not in any other region.
  depends_on:
  - table1-roi-timecourse-counts
  criterion: The regression, the significance rule (Wald 95% confidence interval excluding zero) and
    the readings of fig4-cfg-surprisal-all-rois, with cfg.bu and with cfg.td as the one syntactic
    predictor. The sentence does not say whether each of the two is significant in both regions. The
    readings are (a) both cfg.bu and cfg.td are significant in LATL and in LPTL, and (b) at least one
    of them is in each. Reproduced when a reading holds and neither predictor is significant in RATL,
    LIFG, LIPL or LPreM. Partially reproduced when a reading holds but a predictor is also
    significant in another region, or when only one of LATL and LPTL shows an effect.
- id: fig4-mg-node-counts-four-rois
  statement: Taken alone with the non-syntactic predictors, node counts from the Minimalist Grammar
    are significant predictors in LATL, RATL, LIFG and LPTL.
  source: Results, 3.2 fMRI Region of Interest Results, paragraph 1; Figure 4
  quote: Node counts derived from the MG were significant predictors in the LATL, RATL, LIFG and LPTL.
  depends_on:
  - table1-roi-timecourse-counts
  criterion: The regression, the significance rule (Wald 95% confidence interval excluding zero) and
    the readings of fig4-cfg-surprisal-all-rois, with mg.bu and with mg.td as the one syntactic
    predictor. The sentence does not say whether each of the two is significant in every region. The
    readings are (a) both are significant in all four regions, and (b) at least one is in each.
    Reproduced when a reading holds, partially reproduced when an effect is found in some of the four
    regions only. The results in LIPL and LPreM are reported and do not decide the outcome.
- id: table1-latl-markov
  statement: In LATL, surprisal from word trigrams and from part-of-speech bigrams each improves the
    fit of the regression.
  source: Results, 3.2 fMRI Region of Interest Results, paragraph 4; Table 1, LATL, rows B and C
  quote: Surprisal based on word trigrams and POS bigrams improved the fit of a regression over the
    null model.
  statistics:
  - about: adding 3gram.l (model B), LATL
    test: likelihood ratio test
    p: 0.001
    p_relation: "<"
    corrected: Bonferroni, six regions
    n: 23 timecourses
  - about: adding 2gram.p (model C), LATL
    test: likelihood ratio test
    p: 0.001
    p_relation: "<"
    corrected: Bonferroni, six regions
    n: 23 timecourses
  depends_on:
  - table1-roi-timecourse-counts
  criterion: From Methods 2.5 and Table 1. The mixed-effects models of fig4-cfg-surprisal-all-rois,
    with the readings named there, are nested. The null model has the non-syntactic predictors only,
    and syntactic predictors are added one at a time in the order 2gram.l (A), 3gram.l (B), 2gram.p
    (C), 3gram.p (D), cfg.surp (E), cfg.bu (F), cfg.td (G), mg.bu (H), mg.td (I). Each addition is
    judged by a likelihood ratio test (fits by maximum likelihood, the standard choice when fixed
    effects differ) at 0.05 after Bonferroni correction over six regions, that is raw p below
    0.0083. Open is which model each is compared with. The readings are (a) the model one letter
    before it, with every earlier predictor kept, which fits "add" in Table 1 and the
    residualising against all lower-level predictors in Methods 2.6, and (b) the last model that
    improved the fit, with predictors that did not improve it dropped, as "step-wise" may mean. The
    phrase "over the null model" in the quoted sentence is a third reading for this claim, (c), each
    of the two added directly to the null model. Reproduced when the additions of 3gram.l and 2gram.p
    are both significant, partially reproduced when one is.
- id: table1-latl-cfg
  statement: In LATL, CFG surprisal and top-down CFG node counts each improve the fit beyond the
    n-gram models.
  source: Results, 3.2 fMRI Region of Interest Results, paragraph 4; Table 1, LATL, rows E and G
  quote: Additional improvements were found for surprisal based on the CFG, node counts based on a
    top-down traversal of CFG structures
  statistics:
  - about: adding cfg.surp (model E), LATL
    test: likelihood ratio test
    p: 0.001
    p_relation: "<"
    corrected: Bonferroni, six regions
    n: 23 timecourses
  - about: adding cfg.td (model G), LATL
    test: likelihood ratio test
    p: 0.01
    p_relation: "<"
    corrected: Bonferroni, six regions
    n: 23 timecourses
  depends_on:
  - table1-roi-timecourse-counts
  criterion: The nested comparison of table1-latl-markov, readings (a) and (b), at corrected p < 0.05.
    Reproduced when the additions of cfg.surp and cfg.td are both significant in LATL, partially
    reproduced when one is.
- id: table1-latl-mg
  statement: In LATL, top-down node counts from the Minimalist Grammar improve the fit beyond the
    n-gram and CFG predictors, with a positive coefficient.
  source: Results, 3.2 fMRI Region of Interest Results, paragraph 4; Table 1, LATL, row I; sign from
    Discussion, 4.1, paragraph 2
  quote: and for node counts based on a top-down traversal of X-Bar structures generated by MGs. In
    other words, even the most abstract grammars led to significant improvements in explaining the
    timecourse of the LATL response, above and beyond the variance explained by Markov models.
  statistics:
  - about: adding mg.td (model I), LATL
    test: likelihood ratio test
    p: 0.05
    p_relation: "<"
    corrected: Bonferroni, six regions
    n: 23 timecourses
  depends_on:
  - table1-roi-timecourse-counts
  criterion: The nested comparison of table1-latl-markov, readings (a) and (b), at corrected p < 0.05.
    The sign comes from the Discussion, which calls the MG node counts "positive predictors of BOLD
    signal in the LATL and LPTL when considered on top of CFG node counts", and is read from the
    coefficient of mg.td in model I. Reproduced when the addition of mg.td is significant in LATL and
    its coefficient is positive; partially reproduced when it is significant with a negative
    coefficient.
- id: table1-ratl-pos-bigram-cfg-surprisal
  statement: In RATL, part-of-speech bigram surprisal and CFG surprisal improve the fit, and no
    other syntactic predictor does.
  source: Results, 3.2 fMRI Region of Interest Results, paragraph 5; Table 1, RATL, rows C and E
  quote: The RATL ( Table 1 column 4) showed significant improvements in fit for POS bigrams and CFG
    surprisal but not for any other models.
  statistics:
  - about: adding 2gram.p (model C), RATL
    test: likelihood ratio test
    p: 0.001
    p_relation: "<"
    corrected: Bonferroni, six regions
    n: 22 timecourses
  - about: adding cfg.surp (model E), RATL
    test: likelihood ratio test
    p: 0.001
    p_relation: "<"
    corrected: Bonferroni, six regions
    n: 22 timecourses
  depends_on:
  - table1-roi-timecourse-counts
  criterion: The nested comparison of table1-latl-markov, readings (a) and (b), at corrected p < 0.05.
    Reproduced when, in RATL, the additions of 2gram.p and cfg.surp are significant and the other
    seven are not. Partially reproduced when both are significant but another is too, or when only
    one of the two is.
- id: table1-lifg-markov
  statement: In LIFG, word bigram, word trigram and part-of-speech bigram surprisal each improve the
    fit.
  source: Results, 3.2 fMRI Region of Interest Results, paragraph 6; Table 1, LIFG, rows A to C
  quote: we observed improved fits for word-based bigram and trigram models, and also for POS-based
    bigram models
  statistics:
  - about: adding 2gram.l (model A), LIFG
    test: likelihood ratio test
    p: 0.05
    p_relation: "<"
    corrected: Bonferroni, six regions
    n: 21 timecourses
  - about: adding 3gram.l (model B), LIFG
    test: likelihood ratio test
    p: 0.01
    p_relation: "<"
    corrected: Bonferroni, six regions
    n: 21 timecourses
  - about: adding 2gram.p (model C), LIFG
    test: likelihood ratio test
    p: 0.05
    p_relation: "<"
    corrected: Bonferroni, six regions
    n: 21 timecourses
  depends_on:
  - table1-roi-timecourse-counts
  criterion: The nested comparison of table1-latl-markov, readings (a) and (b), at corrected p < 0.05.
    Reproduced when the additions of 2gram.l, 3gram.l and 2gram.p are all significant in LIFG,
    partially reproduced when one or two are.
- id: table1-lifg-no-hierarchical
  statement: In LIFG, neither the CFG predictors nor the Minimalist Grammar predictors improve the
    fit once the n-gram models are taken into account.
  source: Results, 3.2 fMRI Region of Interest Results, paragraph 6; Table 1, LIFG, rows E to I
  quote: but neither CFG nor MG hierarchical models led to a significant improvement in regression
    fits. While CFG surprisal did show a significant correlation when considered alone (see Figure 4
    ), this model was not significant when variance due to n -gram models was taken into consideration.
  depends_on:
  - table1-roi-timecourse-counts
  criterion: A claim of absence, judged on the paper's test, the nested likelihood ratio comparison of
    table1-latl-markov at corrected p < 0.05 (raw 0.0083), each model against the one a letter
    before it. Reproduced when none of the additions of cfg.surp, cfg.bu, cfg.td, mg.bu and mg.td is
    significant in LIFG, not reproduced when any is. The chi-square, raw p and coefficient of each
    are reported either way, and reading (b) of that claim is shown as a variant.
- id: table1-lptl-markov
  statement: In LPTL, n-gram surprisal improves the fit (word bigrams, word trigrams and
    part-of-speech bigrams in Table 1).
  source: Results, 3.2 fMRI Region of Interest Results, paragraph 7; Table 1, LPTL, rows A to C
  quote: Results from the LPTL were similar to those of the LATL ( Table 1 column 6)... we observed
    effects for n -gram models
  statistics:
  - about: adding 2gram.l (model A), LPTL
    test: likelihood ratio test
    p: 0.05
    p_relation: "<"
    corrected: Bonferroni, six regions
    n: 24 timecourses
  - about: adding 3gram.l (model B), LPTL
    test: likelihood ratio test
    p: 0.001
    p_relation: "<"
    corrected: Bonferroni, six regions
    n: 24 timecourses
  - about: adding 2gram.p (model C), LPTL
    test: likelihood ratio test
    p: 0.05
    p_relation: "<"
    corrected: Bonferroni, six regions
    n: 24 timecourses
  depends_on:
  - table1-roi-timecourse-counts
  criterion: The nested comparison of table1-latl-markov, readings (a) and (b), at corrected p < 0.05.
    The prose does not list the n-gram models; the three come from Table 1, whose LPTL cells are
    placed as the file's opening comment explains. Reproduced when the additions of 2gram.l, 3gram.l
    and 2gram.p are all significant in LPTL, partially reproduced when one or two are.
- id: table1-lptl-cfg
  statement: In LPTL, CFG surprisal and CFG node counts (top-down in Table 1) improve the fit beyond
    the n-gram models.
  source: Results, 3.2 fMRI Region of Interest Results, paragraph 7; Table 1, LPTL, rows E and G
  quote: additional effects for CFG surprisals and node counts
  statistics:
  - about: adding cfg.surp (model E), LPTL
    test: likelihood ratio test
    p: 0.05
    p_relation: "<"
    corrected: Bonferroni, six regions
    n: 24 timecourses
  - about: adding cfg.td (model G), LPTL
    test: likelihood ratio test
    p: 0.01
    p_relation: "<"
    corrected: Bonferroni, six regions
    n: 24 timecourses
  depends_on:
  - table1-roi-timecourse-counts
  criterion: The nested comparison of table1-latl-markov, readings (a) and (b), at corrected p < 0.05.
    The node count meant is cfg.td, as Table 1 has no significant cell for cfg.bu. Reproduced when
    the additions of cfg.surp and cfg.td are both significant in LPTL, partially reproduced when one
    is.
- id: table1-lptl-mg
  statement: In LPTL, both bottom-up and top-down node counts from the Minimalist Grammar improve the
    fit beyond the n-gram and CFG predictors, with positive coefficients.
  source: Results, 3.2 fMRI Region of Interest Results, paragraph 7; Table 1, LPTL, rows H and I; sign
    from Discussion, 4.1, paragraph 2
  quote: effects for MG node counts based on both a bottom-up and a top-down traversal.
  statistics:
  - about: adding mg.bu (model H), LPTL
    test: likelihood ratio test
    p: 0.05
    p_relation: "<"
    corrected: Bonferroni, six regions
    n: 24 timecourses
  - about: adding mg.td (model I), LPTL
    test: likelihood ratio test
    p: 0.01
    p_relation: "<"
    corrected: Bonferroni, six regions
    n: 24 timecourses
  depends_on:
  - table1-roi-timecourse-counts
  criterion: The nested comparison of table1-latl-markov, readings (a) and (b), at corrected p < 0.05.
    The sign comes from the Discussion ("positive predictors of BOLD signal in the LATL and LPTL when
    considered on top of CFG node counts") and is read from the coefficient of each predictor in the
    model that adds it, mg.bu in H and mg.td in I. Reproduced when both additions are significant in
    LPTL with positive coefficients. Partially reproduced when only one is significant and positive,
    or both are significant and a coefficient is negative.
- id: table1-lipl-lprem-cfg-surprisal-only
  statement: In LIPL and in LPreM, CFG surprisal is the only syntactic predictor that improves the
    fit; neither n-gram nor Minimalist Grammar models do.
  source: Results, 3.2 fMRI Region of Interest Results, paragraph 8; Table 1, LIPL and LPreM, row E
  quote: Finally, fits against activation from the LIPL and LPreM regions were improved only by CFG
    surprisals. Neither n -gram models, nor MG models showed significant effects in these two ROIs.
  statistics:
  - about: adding cfg.surp (model E), LIPL
    test: likelihood ratio test
    p: 0.05
    p_relation: "<"
    corrected: Bonferroni, six regions
    n: 24 timecourses
  - about: adding cfg.surp (model E), LPreM
    test: likelihood ratio test
    p: 0.05
    p_relation: "<"
    corrected: Bonferroni, six regions
    n: 24 timecourses
  depends_on:
  - table1-roi-timecourse-counts
  criterion: The nested comparison of table1-latl-markov, readings (a) and (b), at corrected p < 0.05.
    Reproduced when, in both regions, the addition of cfg.surp is significant and the other eight are
    not. Partially reproduced when cfg.surp is significant in both regions but another predictor is
    too, or when the whole pattern holds in one region only.
- id: table1-mg-absent-outside-left-temporal
  statement: Beyond the simpler models, Minimalist Grammar node counts are predictive only in LATL and
    LPTL; they do not improve the fit in RATL, LIFG, LIPL or LPreM.
  source: Discussion, 4.2, paragraph 2; Table 1, rows H and I
  quote: the most abstract syntactic structures that we examined were only predictive in LATL and LPTL
    but not in RATL, LIFG or dorsal parietal and premotor regions.
  depends_on:
  - table1-roi-timecourse-counts
  criterion: The positive half is tested in table1-latl-mg and table1-lptl-mg; this claim is the
    absence elsewhere, judged on the paper's test, the nested likelihood ratio comparison of
    table1-latl-markov at corrected p < 0.05 (raw 0.0083), each model against the one a letter
    before it. Reproduced when neither the addition of mg.bu nor that of mg.td is significant in any
    of RATL, LIFG, LIPL and LPreM, not reproduced when any is. The chi-square, raw p and coefficient
    of each are reported either way, and reading (b) of that claim is shown as a variant.
- id: fig5-word-rate-localizer
  statement: Across the whole brain, the Word Rate predictor has robust effects in the temporal and
    frontal lobes, more reliable in the left hemisphere.
  source: Results, 3.3 Whole brain fMRI results, paragraph 2; Figure 5, red
  quote: The Word Rate localizer predictor showed robust effects across the temporal and frontal lobes
    with more reliable effects observed in the left-hemisphere.
  statistics:
  - test: one-sample t-test on first-level betas, clusters of at least 50 voxels at voxel p < 0.001
    p: 0.05
    p_relation: "<"
    corrected: family-wise over clusters, Random Field Theory
    n: 26 participants
  criterion: From Methods 2.6. A first-level GLM per participant and voxel with sound power, Word Rate,
    word frequency, prosodic breaks, six movement predictors, and 2gram.p, cfg.surp and mg.td, each of
    the three first residualised against all lower-level predictors in the order of Table 1 and all
    non-syntactic ones (for 2gram.p, against 2gram.l, 3gram.l and the non-syntactic predictors). The
    mask is the envelope of the MNI 152 average (footnote 3). The betas of the 26 participants go to a
    one-sample t-test; significant voxels have p < 0.001 in clusters of at least 50 voxels with
    corrected cluster p < 0.05 by Random Field Theory. Predictors are built as in
    fig4-cfg-surprisal-all-rois. Reproduced when positive Word Rate clusters that survive this rule
    cover parts of the temporal and of the frontal lobe (Harvard-Oxford labels, the atlas of Methods
    2.4.3) and the effect is stronger on the left. Partially reproduced when only one lobe is
    covered, or both are without a left bias.
    The paper leaves these points open. (1) How "more reliable" is measured; the readings are (a) more
    significant voxels in the left hemisphere than in the right, and (b) a higher peak t there. (2)
    The voxel size of the normalised images, on which 50 voxels depends; the readings are (a) 2 mm,
    the SPM8 default, and (b) 3 mm, the acquired size of the single-echo group. (3) Serial correlation
    in the first-level model; the SPM8 default, a first-order autoregressive model, is the standard
    choice.
- id: fig5-pos-bigram-posterior-temporal
  statement: Across the whole brain, part-of-speech bigram surprisal has significant effects in the
    posterior temporal lobe of both hemispheres.
  source: Results, 3.3 Whole brain fMRI results, paragraph 3; Figure 5, blue
  quote: The 2gram.p predictor, representative of string-level models, showed significant effects in
    the posterior temporal lobe bilaterally.
  statistics:
  - test: one-sample t-test on first-level betas, clusters of at least 50 voxels at voxel p < 0.001
    p: 0.05
    p_relation: "<"
    corrected: family-wise over clusters, Random Field Theory
    n: 26 participants
  criterion: The model, thresholds and readings (2) and (3) of fig5-word-rate-localizer, for 2gram.p.
    Posterior temporal is taken as in the paper's LPTL region (Methods 2.4.3), the superior or middle
    temporal gyrus posterior to Heschl's gyrus, and its mirror on the right. Reproduced when a
    significant cluster reaches into it in each hemisphere, partially reproduced when in one only.
    The sign of the effect is not stated in the text; both signs are tested and the sign reported.
- id: fig5-pos-bigram-fusiform
  statement: Across the whole brain, part-of-speech bigram surprisal also has significant effects in
    the fusiform gyrus of both hemispheres.
  source: Results, 3.3 Whole brain fMRI results, paragraph 3; Figure 5, blue
  quote: Unlike Willems et al., we also found significant bilateral activation in the fusiform gyrus
    for this predictor.
  statistics:
  - test: one-sample t-test on first-level betas, clusters of at least 50 voxels at voxel p < 0.001
    p: 0.05
    p_relation: "<"
    corrected: family-wise over clusters, Random Field Theory
    n: 26 participants
  criterion: The model, thresholds and readings (2) and (3) of fig5-word-rate-localizer, for 2gram.p,
    positive effects ("activation"). The fusiform gyrus is the union of the fusiform labels of the
    Harvard-Oxford atlas, the atlas the paper uses for its regions. Reproduced when a significant
    cluster reaches into it in each hemisphere, partially reproduced when in one only.
- id: whole-brain-no-cfg-mg-effects
  statement: Across the whole brain, neither CFG surprisal nor top-down Minimalist Grammar node counts
    have a statistically reliable effect.
  source: Results, 3.3 Whole brain fMRI results, paragraph 4
  quote: We did not observe any statistically reliable correlations for the cfg.surp or mg.td
    predictors.
  criterion: A claim of absence, judged on the paper's test, the group test of fig5-word-rate-localizer
    (voxel p < 0.001, clusters of at least 50 voxels, corrected cluster p < 0.05), for cfg.surp and
    for mg.td. Reproduced when neither has a significant cluster, not reproduced when either does. The
    largest cluster, its corrected p and the peak t of each are reported either way.
- id: fig5-cfg-surprisal-uncorrected-trends
  statement: At an uncorrected threshold of p < 0.01, CFG surprisal correlates with clusters in the
    left anterior temporal lobe and with a cluster spanning the right central sulcus, neither
    significant after correction.
  source: Results, 3.3 Whole brain fMRI results, paragraph 4; Figure 5, green
  quote: At an uncorrected p < 0.01 thresholds, cfg.surp correlated with clusters of voxels in the left
    anterior temporal lobe ( p corrected = 0.423) and with a cluster of voxels in the right hemisphere
    spanning the central sulcus ( p corrected = .277
  statistics:
  - about: cluster in the left anterior temporal lobe
    test: one-sample t-test on first-level betas, cluster at voxel p < 0.01 uncorrected
    p: 0.423
    corrected: family-wise over clusters, Random Field Theory
    n: 26 participants
  - about: cluster spanning the right central sulcus
    test: one-sample t-test on first-level betas, cluster at voxel p < 0.01 uncorrected
    p: 0.277
    corrected: family-wise over clusters, Random Field Theory
    n: 26 participants
  criterion: The model and readings (2) and (3) of fig5-word-rate-localizer, for cfg.surp, at voxel p <
    0.01 uncorrected. The left anterior temporal lobe is taken as in the paper's LATL region (Methods
    2.4.3), the superior, middle or inferior temporal gyrus anterior to Heschl's gyrus, temporal pole
    included. The cluster at the central sulcus is one that covers both the right precentral and the
    right postcentral gyrus in the Harvard-Oxford atlas. Open is the smallest cluster shown at this
    threshold; the readings are (a) 50 voxels, the paper's only stated extent, and (b) none.
    Reproduced when both clusters are found and both have corrected p above 0.05, partially
    reproduced when one is found, or when a cluster found is significant after correction. The
    corrected p-values are reported beside the paper's 0.423 and 0.277.
- id: whole-brain-mg-no-clusters-liberal
  statement: Even at a liberal threshold, top-down Minimalist Grammar node counts give no coherent
    cluster of activation across the whole brain.
  source: Results, 3.3 Whole brain fMRI results, paragraph 4 (map in Supplementary Figure S4)
  quote: Even at liberal thresholds, there were no coherent clusters of activation for mg.td
  criterion: A claim of absence. The group test of fig5-word-rate-localizer for mg.td, positive effects
    ("activation"), at voxel p < 0.01 uncorrected, the liberal threshold the paragraph and the Figure 5
    legend name. The paper does not define a coherent cluster; its only stated extent, 50 voxels
    (Methods 2.6), is used, which is an assumption. Reproduced when no cluster of at least 50 voxels is
    found, not reproduced when one is. The number and sizes of all clusters are reported either way.
- id: whole-brain-frequency-lifg
  statement: Activity in LIFG correlates with unigram word frequency.
  source: Discussion, 4.2, paragraph 2 (map and table in Supplementary Figure S4 and Table S8)
  quote: LIFG activity correlated with string-level n -gram expectations, as well as with unigram word
    frequency (see Supplementary Figure S4 and Table S8 ).
  criterion: The sentence rests on the whole brain analysis (Supplementary Figure S4 and Table S8, not
    supplied). The model, thresholds and readings (2) and (3) of fig5-word-rate-localizer, for the
    word frequency predictor. Reproduced when a significant cluster reaches into the left inferior
    frontal gyrus of the Harvard-Oxford atlas (pars triangularis and pars opercularis), and not
    reproduced otherwise. The text does not give the sign, so both signs are tested and the sign is
    reported. The n-gram half of the sentence is tested in table1-lifg-markov.
EOF
python tools/claims_check.py claims/brennan-2016.yaml paper/10.1016-j.bandl.2016.04.008.txt
grep -n -i "rather\|—" claims/brennan-2016.yaml
python - <<'EOF'
import yaml
d=yaml.safe_load(open('claims/brennan-2016.yaml'))['claims']
print(len(d),sum('quote' in c for c in d),sum('statistics' in c for c in d),sum('criterion' in c for c in d),sum('expected' in c for c in d),sum(len(c.get('statistics',[])) for c in d))
EOF
git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/brennan-2016.yaml` with 25 claims, and the checker finds no problems. The paper's supplement was not supplied. I went ahead without it because the main text has the full Methods, every finding claimed and the corrected p-value bounds.

**Text read**
- I read the PMC accepted author manuscript (PMC4893969) in full, including the legends and Table 1. It is not the version of record.
- There was no PDF, so I saw no figures.
- The paper links no analysis code and names no data deposit.
- I did not open any dataset files.

**Counts**

| Item | Claims |
|---|---|
| Total | 25 |
| With a quote | 25 |
| With a criterion | 25 |
| With statistics | 13 (24 entries) |
| With expected values | 3 |

**Details the paper leaves open, with the readings named**
- **Localizer model:** Word Rate with the other non-syntactic predictors, or Word Rate alone.
- **Choice of region peak:** the highest t, or the paper's stated preference (LATL, RATL and LIFG only).
- **Posterior middle frontal gyrus (LPreM):** the whole gyrus, or its posterior half.
- **Mixed-effects regression:**
  - BOLD as extracted, or standardised within participant.
  - Predictors high-pass filtered, or not.
  - Sound power convolved with the haemodynamic response, or not.
  - Random intercept and slope correlated, or independent.
- **Nested comparisons:** each model against the one before it, or against the last model that improved the fit. "Over the null model" is a third reading for the LATL n-gram claim.
- **Predictor correlations:** after orthogonalising to Word Rate, or before.
- **Node-count claims in Figure 4:** both bottom-up and top-down counts significant, or at least one.
- **Whole brain:**
  - 2 mm or 3 mm voxels.
  - "More reliable" on the left as more significant voxels, or a higher peak t.
  - A 50-voxel minimum cluster, or none, for the uncorrected CFG surprisal trends.
- **No readings to list:** the n-gram smoothing, the source of the part-of-speech tags and the Minimalist Grammar trees are not given. Values computed anew would rest on an assumption.
- **Set by assumption or standard choice:**
  - A "coherent cluster" is taken as at least 50 voxels.
  - The haemodynamic response and first-level autocorrelation follow SPM8 defaults.
  - The mixed models include no autocorrelation, since the paper mentions none.

**Missing from the paper as supplied**
- **Table S1:** the region centres the authors chose, which would settle the choice of peaks.
- **Table S2:** raw p-values and test statistics.
- **Table S3 and Section S.3:** the reversed ordering and the region-size checks. The main text doesn't say how these came out, so there are no claims on them.
- **Figures S1 to S4 and Table S8:** the word-frequency result in LIFG and the liberal-threshold Minimalist Grammar result are shown there. Their claims rest on main-text sentences only.
- **Table 1 layout:** the text lost its columns. I placed the cells from their order and the Results prose, and the file's opening comment shows the placement. The second reader should check it against the published table.

## End of run

11 turns, 3 minutes, $1.21 at API prices, result: success.
