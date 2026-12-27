# zeydabadinezhad-2023 · claims · run 52001029486

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims tools; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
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
[... 413 more lines not kept]
```

**Agent calls Bash**

```bash
f=docs/protocol.md; grep -n '^#' $f; awk '/^#+ .*[Rr]eader/{p=1;print;next} /^## /{p=0} p' $f; ls -la paper claims schemas; wc paper/*.txt; cat schemas/claims.schema.json
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 45000 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 43,
 "limit": 156
}
```

```
43	## Reader
44	
45	### 1. Get the paper
46	
47	The workflow puts the paper's full text, and its PDF where there is one, under
48	`paper/`: the main text, the Methods, and the supplement. Read the text; open
49	the PDF only to read a figure or a table the text garbles. If the full text is
50	not there, or lacks the Methods or a supplement the results rest on, stop:
51	write no claims, and end with a report that names what is missing, so that it
52	can be supplied. Never write claims from the abstract. Do not copy figures.
53	Do not look at the dataset's data: its title and description on the archive
54	are enough to know which paper and which experiments it is meant to hold. A
55	data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
56	documentation) is a longer description, to be read for that alone; it is not
57	the paper, and no claim comes from it.
58	
59	### 2. Read the paper's code
60	
61	Read the code the paper links to before writing criteria. Say what it holds,
62	and record the repository and commit read. Where the Methods leave a choice
[... 136 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; cat schemas/claims.schema.json | head -c 15000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls paper/*.txt | head; head -c 24000 $(ls paper/*.txt | head -1)
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +24001 $(ls paper/*.txt | head -1) | head -c 28000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c 3500 paper/*.txt; grep -n -i 'github\|code\b' paper/*.txt | cut -c1-200; ls papers papers/datasets 2>/dev/null | grep -i -A2 zeyd; cat papers/datasets/zeyd* 2>/dev/null
mkdir -p $TMPDIR/s; for i in 1 2 3 4 5 6 7 8 9; do mkdir -p $TMPDIR/s/$i; unzip -q -o paper/*s00$i.docx -d $TMPDIR/s/$i; echo "== $i"; sed 's/<[^>]*>/ /g' $TMPDIR/s/$i/word/document.xml | tr -s ' \n' ' ' | cut -c1-1500; ls -la $TMPDIR/s/$i/word/media; done; echo $TMPDIR
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/f; cd $TMPDIR/f; for i in 1 2 3 4 5 7 8; do curl -sSL -m 60 -o g$i.png -w "%{http_code} %{content_type} %{size_download}\n" "https://journals.plos.org/plosone/article/figure/image?size=large&id=10.1371/journal.pone.0295297.g00$i"; done; curl -sSL -m 60 -o t2.png -w "%{http_code} %{size_download}\n" "https://journals.plos.org/plosone/article/figure/image?size=large&id=10.1371/journal.pone.0295297.t002"; file *; pwd
```

**Agent calls Bash**

```bash
curl -sSL -m 60 https://zenodo.org/api/records/8421901 | python3 -I -c "
import json,sys
d=json.load(sys.stdin); m=d.get('metadata',{}); print(m.get('title')); print(m.get('description')); print(m.get('related_identifiers'))"; curl -sSL -m 60 "https://api.pennsieve.io/discover/datasets/537" | python3 -I -c "
import json,sys
d=json.load(sys.stdin)
for k in ('name','description','version','externalPublications','doi','tags'): print(k, d.get(k))"
```

Result: the fetched text is not kept.

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f/g1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f/g2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f/g3.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f/g4.png"
}
```

Result: no output.

## Prompt

[Image: original 2100x1315, displayed at 2000x1252. Multiply coordinates by 1.05 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f/g5.png"
}
```

Result: no output.

**Message**

[Image: original 2100x1101, displayed at 2000x1049. Multiply coordinates by 1.05 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f/g7.png"
}
```

Result: no output.

**Message**

[Image: original 2100x197, displayed at 2000x188. Multiply coordinates by 1.05 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f/g8.png"
}
```

Result: no output.

**Message**

[Image: original 2100x1070, displayed at 2000x1019. Multiply coordinates by 1.05 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f/t2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/1/word/media/image1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/2/word/media/image1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/3/word/media/image1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/4/word/media/image1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/7/word/media/image1.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/8/word/media/image1.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/9/word/media/image1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/5/word/media/image1.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
tail -c 5200 paper/*.txt | head -c 1800; grep -n "S1\b\|Figure S1\|S2 demon" paper/*.txt | cut -c1-600; ls claims | wc -l; grep -L "^dataset:" claims/*.yaml | head -3
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > claims/zeydabadinezhad-2023.yaml <<'EOF'
# Claims for Zeydabadinezhad et al. (2023), PLOS ONE, doi:10.1371/journal.pone.0295297.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record, open access, as JATS from Europe PMC (PMC10691721), main text and
# Methods, and the supplement (S1 to S9 Figs, nine DOCX files, captions and images). Numbers printed only
# inside Figs 1 to 5, Fig 8 (the selection algorithm) and Table 2 were read from the publisher's figure
# images. The dataset's data and file list were not looked at, only its title and description.
#
# Code: the paper links none. It says only that the pre-processing was "written in Python" and that tuning
# used Optuna. Its data statement names Zenodo doi:10.5281/zenodo.8421901 (raw data and a readme, neither
# opened here). So no detail below comes from code.
#
# Data the paper used: seven adult male ferrets, awake and moving freely, with a vagus nerve cuff and
# serosal electrodes at four gastric sites (gastric1 to gastric4) and two duodenal sites. Only "gastric2"
# was analysed. Each session is 10 min of baseline then 10 min of VNS (biphasic, 0.5 mA, 0.1 ms). Each
# animal had VNS at 10 Hz and at 30 Hz on two different days, 14 sessions in all. EGG sampled at 2 kHz.
# Scenario 1 is baseline vs. VNS at 10 Hz, scenario 2 is baseline vs. VNS at 30 Hz.
#
# COMMON PIPELINE, cited by the criteria (Methods, sections as named):
#  P1 (Data pre-processing) gastric2; values beyond 1e8 uV removed; band-pass by index-blocked discrete
#     cosine transform, 0.01 to 0.5 Hz (S5 and S6 Fig captions); then a second threshold at 2000 uV; values
#     past a threshold are replaced by the mean of the signal.
#  P2 (Feature engineering) 1-minute windows "with 20-seconds overlap" in each 10-minute segment; windows
#     with removed-pct of 30% or more are dropped (Results, paragraph 1).
#  P3 (Table 1) the features. Table 1 gives 27; the 29 of the Methods are reached with MVN (entropy of the
#     multivariate normal) and Katz (fractal dimension), which Fig 1 shows. "minute" and removed_pct are
#     also in Fig 1 but are not among the 29. PSD by Welch's method at 0.1 cpm resolution; BP1 to BP3 are
#     3 to 8, 8 to 11 and 11 to 15 cpm. PFD is by the Appendix.
#  P4 (Feature selection, Table 2, Fig 8) ANOVA F-value, mutual information, L1 and L2 linear SVC, RFE
#     with Random Forest, backward and forward sequential selection, Random Forest permutation importance
#     (each in 5-fold cross validation) and variance threshold (on all data, weight 1/number selected).
#     Weights are scaled to sum to one, averaged over methods, sorted, normalised, and the fewest top
#     features whose weights reach a cumulative 0.9 are kept.
#  P5 (Model selection/training) stratified 80/20 split; default parameters; stratified 5-fold cross
#     validation without shuffling; the best model (Random Forest) then tuned with Optuna.
#  P6 (Model evaluation) two-sample Kolmogorov-Smirnov test between AUC distributions, alpha 0.05;
#     the labels are shuffled 1000 times.
#
# DETAILS THE PAPER LEAVES OPEN, with the readings its text allows. The first reading of each is the main
# one; each other reading is run with the rest held at the main one, and every result is shown.
#  O1 window step. (a) 20 s shared by neighbours, step 40 s, 14 windows per segment, as written; (b) step
#     20 s, 28 windows. Neither gives the paper's totals (kept plus discarded is 147 and 153, against 196
#     for (a) with 7 animals and 2 segments), so (c) windows without overlap (10 per segment, 140) is shown
#     as a variant; the paper's text does not support it.
#  O2 removed-pct. (a) percentage of the samples in the window replaced by either threshold; (b) by the
#     second threshold only. The paper says only "the percentage of removed signal after applying the
#     pre-processing steps".
#  O3 the replacing mean, and the sign of the threshold. (a) mean of the values within the threshold, on
#     absolute amplitude; (b) mean of the whole signal.
#  O4 sampling rate for the features. (a) the filtered signal at 2 kHz, as no resampling is described; (b)
#     the filtered signal downsampled, which its 0.5 Hz upper limit permits. It can change the entropy, LZ,
#     PFD, Katz, LL and Hjorth values.
#  O5 parameters of the entropy, LZ, Hurst and Katz measures (embedding, delay, tolerance), not given. Use
#     the defaults of a standard Python package and say which.
#  O6 Welch settings. A 1-minute window cannot resolve 0.1 cpm without zero padding. (a) one 1-minute
#     segment zero padded to 0.1 cpm; (b) shorter Welch segments, zero padded likewise.
#  O7 data used for feature selection and for the reported cross validation. (a) the 80% training set for
#     both; (b) all samples of the scenario for both. The Methods name the split but report no test-set score.
#  O8 Random Forest parameters. (a) defaults; (b) tuned with Optuna, whose search space is not given.
#  O9 how the plotted scores were "bootstrapped" (axis labels of Figs 3 and 5, S2, S4, S8 and S9 Figs; the
#     text speaks only of 5-fold cross validation). (a) samples resampled with replacement and the 5-fold
#     mean score taken each time, copies of a sample kept in one fold; (b) the five fold scores resampled
#     and averaged each time. The KS statistics 0.872 and 0.948 cannot come from five values against five.
#     The number of resamples is not given; 1000 is taken from the label shuffles of P6.
#  O10 the estimator, step and target size inside the sequential and recursive selectors, the variance
#     cut-off and any feature scaling, not given. Use library defaults, with features standardised for the
#     linear SVCs, and say so.
#  O11 "significance, as established by the Random Forest classifier" (Figs 2 and 4). (a) impurity
#     importance; (b) permutation importance. The bars of Fig 2 sum to about 1.46 and those of Fig 4 to
#     about 1.42, so they are not the impurity importances of one forest as they come, which sum to 1;
#     only their order is used.
# Windows of one animal and session fall in both training and test folds in the paper's scheme. A split
# that keeps each animal in one fold is worth showing as a variant; it is not the paper's test.
#
# Inconsistencies in the paper, for the author: (1) the Model evaluation text says VNS samples exceed
# baseline by about 15% at 10 Hz, but the counts are 61 baseline and 53 VNS; (2) 19.2% of data discarded
# does not equal 77 discarded of 300 samples; (3) Fig 1b carries the row labels of Fig 1a although the
# clustering differs, and shows RMS and variance as unrelated, so its labels appear to be wrong; (4) the
# order of the two KS statistics in the Results does not fit Fig 3 (see fig3-auc-selected-10hz).
schema_version: 2
paper: doi:10.1371/journal.pone.0295297
claims:
- id: sample-counts
  statement: After artifact rejection 223 one-minute samples remain, 114 for the 10 Hz scenario (61
    baseline, 53 VNS) and 109 for the 30 Hz scenario (51 baseline, 58 VNS).
  source: Methods, Feature selection, paragraph 1
  quote: we had a total of 223 samples and 29 features. For the first scenario, VNS at 10 Hz, we had 114
    samples (baseline = 61, during VNS = 53). For the second scenario, VNS at 30 Hz, we had 109 samples
    (baseline = 51, during VNS = 58)
  expected:
  - {quantity: baseline samples kept in the 10 Hz scenario, value: 61, tolerance: 6.1, unit: samples}
  - {quantity: VNS samples kept in the 10 Hz scenario, value: 53, tolerance: 5.3, unit: samples}
  - {quantity: baseline samples kept in the 30 Hz scenario, value: 51, tolerance: 5.1, unit: samples}
  - {quantity: VNS samples kept in the 30 Hz scenario, value: 58, tolerance: 5.8, unit: samples}
  criterion: Windows made and rejected by P1 and P2 (Methods, Data pre-processing and Feature
    engineering; the 30% limit from Results, paragraph 1), under the readings of O1, O2 and O3.
    Reproduced when all four counts are within tolerance under one reading; partially reproduced when
    two or three are.
- id: discarded-samples
  statement: More samples were discarded for VNS at 30 Hz than at 10 Hz (44 against 33), and 19.2% of
    the collected data was discarded overall.
  source: Discussion, paragraph 4 (counts) and paragraph 2 (19.2%)
  quote: The number of discarded samples was 33 and 44 for VNS at 10 Hz and 30 Hz, respectively.
  expected:
  - {quantity: samples discarded in the 10 Hz scenario, value: 33, tolerance: 3.3, unit: samples}
  - {quantity: samples discarded in the 30 Hz scenario, value: 44, tolerance: 4.4, unit: samples}
  - {quantity: share of the collected data discarded, value: 19.2, tolerance: 1.92, unit: "%"}
  criterion: Windows rejected by P1 and P2 under O1, O2 and O3. The counts can be read as (a) all
    windows of the scenario, baseline and VNS, or (b) the VNS windows alone. The 19.2% can be read as (a)
    rejected windows over all windows, or (b) recording time removed over all recording time. Reproduced
    when the three values are within tolerance under one reading of each; partially reproduced when
    only the order holds (more discarded at 30 Hz than at 10 Hz).
  depends_on: [sample-counts]
- id: figs7-vns-artifact-removed
  statement: Band-pass filtering removes the VNS artifacts from the recordings.
  source: Methods, Data pre-processing; S7 Fig, panels c and d
  quote: The VNS artifacts in the recordings were removed using this band-pass filtering
  criterion: The paper shows this on one 10 s example and gives no measure. Following S7 Fig, the
    gastric2 signal of VNS segments is shown before and after P1 (filter 0.01 to 0.5 Hz, S5 and S6 Fig
    captions). Reproduced when stimulus pulses at the VNS rate are visible in the raw signal and none is
    visible in the processed signal. The spectral power at 10 or 30 Hz before and after is reported as
    support; it is not a measure of the paper. The segment shown is not named, which is open; every
    VNS segment with visible pulses is examined.
- id: fig1-feature-clusters
  statement: The engineered features form clusters that are positively or negatively correlated with
    each other, in both scenarios.
  source: Figure 1; Results, paragraph 1
  quote: From these heatmaps it is evident that there are clusters of features that are positively or
    negatively correlated with each other.
  criterion: Per Methods, Feature selection, paragraph 1, the Spearman correlation matrix of the features
    (P3) over the kept samples of each scenario, turned into distances as 1 minus the coefficient and
    ordered by hierarchical clustering. The paper sets no threshold for a cluster, so the claim is judged
    on groups that Fig 1a shows, namely RMS, variance, MVN and DP positively correlated with each other;
    ApEn, SmEn and LZ positively correlated with each other; and BP1 negatively correlated with MF, MPF
    and BP2. Reproduced when every one of these pairs has the sign shown in the 10 Hz scenario, and the
    30 Hz heatmap also has groups of positive and of negative correlation. Pairs are not compared by name
    with Fig 1b, whose labels appear to be wrong (opening comment). The linkage method is not given and is
    open; average linkage is used, and it affects only the order of the rows. O4, O5 and O6 apply.
- id: fig1a-removed-pct-amplitude
  statement: In the 10 Hz scenario the percentage of removed signal is positively correlated with the
    variance and the RMS of the signal.
  source: Figure 1A; Results, paragraph 1
  quote: The correlation heatmap in Fig 1A suggests a positive correlation between ‘removed-pct’ and
    features such as variance and RMS.
  criterion: Spearman correlation (Methods, Feature selection, paragraph 1) of removed-pct with variance
    and with RMS over the 10 Hz scenario's samples. The paper reports no test or coefficient in the
    text. Reproduced when both coefficients are positive; their size is reported beside the colour of Fig
    1a (about 0.6). Whether the heatmap includes samples with removed-pct of 30% or more is open. The
    readings are (a) only the samples kept for training and (b) all samples. O2 applies.
- id: fig2-top-features-10hz
  statement: For baseline against VNS at 10 Hz, Sample Entropy is the most important selected feature
    and RMS the second.
  source: Figure 2; Results, paragraph 2
  quote: The Sample Entropy [ 20 ] (SmEn) of the signal emerged as the most significant feature, while Root
    Mean Square (RMS) was identified as the second most important attribute.
  criterion: Features selected by P4 for the 10 Hz scenario, ranked by a Random Forest trained on them
    (Figure 2 legend). Reproduced when SmEn ranks first and RMS second; partially reproduced when both
    are selected in another order. Open details with readings are O4, O5, O7, O8, O10 and O11. The
    ranking is averaged over random seeds, a standard choice, and its spread is reported.
- id: fig2-selected-set-10hz
  statement: The voting algorithm selects ten features for baseline against VNS at 10 Hz, namely SmEn,
    RMS, MVN, SVDEn, variance, line length, mode, dominant power, median and mean.
  source: Figure 2
  quote: Selected features via our feature selection algorithm for baseline vs. VNS at 10 Hz (first
    scenario) and organized in a descending sequence of significance, as established by the Random Forest
    classifier.
  expected:
  - {quantity: features selected for the 10 Hz scenario, value: 10, tolerance: 1, unit: features}
  criterion: P4 on the 10 Hz scenario, with cumulative weight 0.9. Reproduced when the number selected is
    within tolerance and at least nine of the ten named features are among them (the 10% tolerance
    applied to the set); partially reproduced when more than half are. The paper gives no measure of
    agreement between sets. O4, O5, O7 and O10 apply.
- id: fig2-amplitude-features-10hz
  statement: Most of the features selected for VNS at 10 Hz pertain to the amplitude of the signal.
  source: Results, paragraph 2; Figure 2; S1 Fig
  quote: In general, most of the features selected in this scenario pertain to the signal’s amplitude
  criterion: Of the features selected in fig2-selected-set-10hz, the share that describe amplitude. The
    paper does not list which these are. The readings are (a) RMS and line length ("TDFs pertinent to
    signal amplitudes") with the statistical features mean, variance, mode and median, which the Methods,
    Time domain features, derive from amplitude; (b) the same with dominant power. Reproduced when
    more than half of the selected features are in the group under one reading.
  depends_on: [fig2-selected-set-10hz]
- id: fig3-auc-selected-10hz
  statement: A Random Forest trained on the selected features separates baseline from VNS at 10 Hz with a
    mean AUC of 0.71, and its AUC values differ from those obtained with randomly chosen features (0.60)
    and with shuffled labels (0.49).
  source: Figure 3 (values printed in the figure); Results, paragraph 3
  quote: We conducted a two-sample Kolmogorov-Smirnov (KS) test [ 25 ] to assess the null hypothesis that
    the AUC values, derived from a 5-fold cross validation (CV) of the classifier trained with the selected
    features from Fig 2 , originate from the same distribution as the AUC values for the other two cases
    presented in Fig 3 . The obtained p-values were < 0.001 (with test statistic of 1.0 and 0.872,
    respectively)
  statistics:
  - about: selected features against the first of the two other cases (randomly chosen features, in the
      order of the text)
    test: two-sample Kolmogorov-Smirnov
    statistic: "1.0"
    p: 0.001
    p_relation: "<"
  - about: selected features against the second of the two other cases (shuffled labels, in the order of
      the text)
    test: two-sample Kolmogorov-Smirnov
    statistic: "0.872"
    p: 0.001
    p_relation: "<"
  expected:
  - {quantity: mean AUC with selected features, value: 0.71, tolerance: 0.071}
  - {quantity: mean AUC with randomly chosen features, value: 0.60, tolerance: 0.06}
  - {quantity: mean AUC with shuffled labels, value: 0.49, tolerance: 0.049}
  criterion: P5 and P6 on the 10 Hz scenario, with the features of fig2-selected-set-10hz as selected in the
    attempt (the ten features the paper names are shown as a variant), an equal number of randomly drawn
    features, and shuffled labels. Reproduced when the three means are within tolerance and the KS test
    gives p < 0.05 (Methods, Model evaluation) for both comparisons with the selected features higher;
    partially reproduced when the tests hold but a mean is outside tolerance. The KS statistics are
    reported but not required. In Fig 3 the shuffled-label values lie wholly below the selected-feature
    values while the random-feature values overlap them, so 1.0 may belong to shuffled labels and 0.872
    to random features, the reverse of the text's order. Whether one random draw of features or many was
    used is open; the readings are (a) a new draw per resample and (b) one draw. O7, O8 and O9 apply.
  depends_on: [fig2-selected-set-10hz]
- id: fig3-selection-improves-10hz
  statement: For VNS at 10 Hz, feature selection improves the classifier, with a mean AUC of 0.71 for
    the selected features against 0.63 for all features.
  source: Figure 3 (values printed in the figure); Results, paragraph 3; Discussion, paragraph 2
  quote: These findings indicate that our feature selection algorithm played an important role in augmenting
    the performance of the classifier
  expected:
  - {quantity: mean AUC with selected features, value: 0.71, tolerance: 0.071}
  - {quantity: mean AUC with all features, value: 0.63, tolerance: 0.063}
  criterion: The AUC distributions of fig3-auc-selected-10hz and of the same classifier on all 29
    features (Figure 3 legend). The paper reports no test for this pair. Reproduced when both means
    are within tolerance and the mean with selected features is the higher; partially reproduced when only
    the order holds. O7, O8 and O9 apply.
  depends_on: [fig3-auc-selected-10hz]
- id: fig4-top-feature-30hz
  statement: For baseline against VNS at 30 Hz, the Petrosian Fractal Dimension is the most important
    selected feature.
  source: Figure 4; Results, paragraph 4
  quote: the most important feature in the second scenario, Petrosian Fractal Dimension [ 26 ] (PFD), was
    originally introduced for the quantitative interpretation of epileptic EEG recordings
  criterion: Features selected by P4 for the 30 Hz scenario, ranked by a Random Forest trained on them
    (Figure 4 legend); PFD by the Appendix. Reproduced when PFD ranks first; partially reproduced when
    it is selected but not first. O4, O5, O7, O8, O10 and O11 apply; the ranking is averaged over random
    seeds, a standard choice.
- id: fig4-selected-set-30hz
  statement: The voting algorithm selects eleven features for baseline against VNS at 30 Hz, namely PFD,
    PrEn, DF, ApEn, DP, BP2, MF, Hjorth complexity, LZ, SmEn and SpEn.
  source: Figure 4
  quote: Selected features via our feature selection algorithm for baseline vs. VNS at 30 Hz (second
    scenario) and organized in a descending sequence of significance, as established by the Random Forest
    classifier.
  expected:
  - {quantity: features selected for the 30 Hz scenario, value: 11, tolerance: 1.1, unit: features}
  criterion: P4 on the 30 Hz scenario, with cumulative weight 0.9. Reproduced when the number selected is
    within tolerance and at least ten of the eleven named features are among them (the 10% tolerance
    applied to the set); partially reproduced when more than half are. The paper gives no measure of
    agreement between sets. O4, O5, O7 and O10 apply.
- id: fig4-entropy-frequency-features-30hz
  statement: Most of the features selected for VNS at 30 Hz are based on entropy or frequency, unlike
    those selected for 10 Hz.
  source: Results, paragraph 4; Figure 4
  quote: Contrary to the first scenario, Fig 4 reveals that the majority of the selected features for the
    second scenario, baseline vs. VNS at 30 Hz, are entropy and frequency based.
  criterion: Of the features selected in fig4-selected-set-30hz, the share that are entropies (ApEn, SmEn,
    PrEn, SVDEn, SpEn, MVN, by the names in Table 1 and the Figure 2 legend) or in the frequency domain
    column of Table 1. Reproduced when this is more than half at 30 Hz and the amplitude group of
    fig2-amplitude-features-10hz is not more than half at 30 Hz; partially reproduced when only the first
    holds. Whether LZ and PFD, which the Methods call measures of complexity, count as entropy based is open;
    the readings are (a) not counted and (b) counted.
  depends_on: [fig4-selected-set-30hz, fig2-amplitude-features-10hz]
- id: fig5-auc-selected-30hz
  statement: A Random Forest trained on the selected features separates baseline from VNS at 30 Hz with a
    mean AUC of 0.74, and its AUC values differ from those obtained with randomly chosen features (0.62)
    and with shuffled labels (0.50).
  source: Figure 5 (values printed in the figure); Results, last paragraph but one
  quote: Similar to the first scenario, the AUC values derived from a 5-fold CV of the classifier trained
    with the selected features in Fig 4 were statistically significantly different from the other two cases
    showed in Fig 5 (two-sample KS test, test statistic: 0.948 and p-value< 0.001)
  statistics:
  - about: selected features against the other two cases (one statistic is given for both)
    test: two-sample Kolmogorov-Smirnov
    statistic: "0.948"
    p: 0.001
    p_relation: "<"
  expected:
  - {quantity: mean AUC with selected features, value: 0.74, tolerance: 0.074}
  - {quantity: mean AUC with randomly chosen features, value: 0.62, tolerance: 0.062}
  - {quantity: mean AUC with shuffled labels, value: 0.50, tolerance: 0.05}
  criterion: As fig3-auc-selected-10hz, on the 30 Hz scenario with the features of fig4-selected-set-30hz.
    The other two cases are read as in the first scenario, randomly chosen features and shuffled labels.
    Reproduced when the three means are within tolerance and the KS test gives p < 0.05 (Methods, Model
    evaluation) for both comparisons with the selected features higher; partially reproduced when the tests
    hold but a mean is outside tolerance. O7, O8, O9 and the two readings of the random draw apply.
  depends_on: [fig4-selected-set-30hz]
- id: fig5-selection-improves-30hz
  statement: For VNS at 30 Hz, the classifier trained on the selected features has a higher mean AUC than
    the one trained on all features (0.74 against 0.67).
  source: Figure 5 (values printed in the figure); Discussion, paragraph 2
  quote: Our experiments demonstrated the efficacy of the voting algorithm, as evidenced by the enhancement
    in the AUC value of the trained classifier.
  expected:
  - {quantity: mean AUC with selected features, value: 0.74, tolerance: 0.074}
  - {quantity: mean AUC with all features, value: 0.67, tolerance: 0.067}
  criterion: As fig3-selection-improves-10hz, on the 30 Hz scenario (Figure 5 legend). The paper reports no
    test for this pair. Reproduced when both means are within tolerance and the mean with selected features
    is the higher; partially reproduced when only the order holds. O7, O8 and O9 apply.
  depends_on: [fig5-auc-selected-30hz]
- id: fig3-fig5-features-frequency-specific
  statement: The features that best characterise VNS depend on its frequency. Features selected for one
    stimulation frequency classify the other less well (mean AUC 0.60 against 0.71 at 10 Hz, and 0.60
    against 0.74 at 30 Hz).
  source: Figures 3 and 5, first and second boxes (values printed in the figures); Results, last paragraph
  quote: Furthermore, the frequency of VNS may modulate the alterations observed in EGG, manifesting either
    as changes in signal amplitude and energy, or as shifts in signal complexity and frequency contents.
  expected:
  - {quantity: mean AUC at 10 Hz with the features selected for 30 Hz, value: 0.60, tolerance: 0.06}
  - {quantity: mean AUC at 30 Hz with the features selected for 10 Hz, value: 0.60, tolerance: 0.06}
  criterion: The classifier of P5 trained in each scenario on the features selected for the other (Figure 3
    and 5 legends). The paper reports no test for these pairs. Reproduced when both means are within
    tolerance and each is below the mean for the scenario's own features; partially reproduced when the
    order holds in both scenarios but a mean is outside tolerance, or both hold in one scenario only. O7, O8
    and O9 apply.
  depends_on: [fig3-auc-selected-10hz, fig5-auc-selected-30hz]
- id: figs2-other-metrics-10hz
  statement: For VNS at 10 Hz the Random Forest on selected features reaches a mean accuracy of 0.64, F1 of
    0.63 and F2 of 0.63, above the other feature sets and shuffled labels.
  source: S2 Fig, panels a to c (values printed in the figure)
  quote: Figure S2 demonstrates the accuracy, f1-, and f2-score of the trained Random Forest for the first
    scenario (baseline vs. VNS at 10 Hz).
  expected:
  - {quantity: mean accuracy with selected features, value: 0.64, tolerance: 0.064}
  - {quantity: mean F1 with selected features, value: 0.63, tolerance: 0.063}
  - {quantity: mean F2 with selected features, value: 0.63, tolerance: 0.063}
  criterion: The classifiers of fig3-auc-selected-10hz scored by accuracy, F1 and F2 (Methods, Model
    evaluation). Reproduced when the three means are within tolerance and each is above the means of
    the other four cases of S2 Fig; partially reproduced when only one of these two holds. How F1 and F2 are
    averaged over the classes is open; the readings are (a) the score of the VNS class, class 1 in the
    Methods, and (b) the average over both classes weighted by their size. O7, O8 and O9 apply.
  depends_on: [fig3-auc-selected-10hz]
- id: figs4-other-metrics-30hz
  statement: For VNS at 30 Hz the Random Forest on selected features reaches a mean accuracy, F1 and F2 of
    0.68 each, above the other feature sets and shuffled labels.
  source: S4 Fig, panels a to c (values printed in the figure)
  quote: Figure S4 demonstrates the accuracy, f1-, and f2-score of the trained Random Forest for the second
    scenario (baseline vs. VNS at 30 Hz).
  expected:
  - {quantity: mean accuracy with selected features, value: 0.68, tolerance: 0.068}
  - {quantity: mean F1 with selected features, value: 0.68, tolerance: 0.068}
  - {quantity: mean F2 with selected features, value: 0.68, tolerance: 0.068}
  criterion: As figs2-other-metrics-10hz, on the 30 Hz scenario and S4 Fig, with the same two readings of
    the F-score average. Reproduced when the three means are within tolerance and each is above the
    means of the other four cases; partially reproduced when only one of these two holds.
  depends_on: [fig5-auc-selected-30hz]
- id: figs1-rms-by-condition
  statement: RMS amplitude is lower during VNS at 10 Hz than at baseline (difference 52.82 uV) and higher
    during VNS at 30 Hz (difference 33.42 uV), and the difference is larger at 10 Hz.
  source: S1 Fig and its text (means and quantiles printed in the figure)
  quote: RMS values of baseline were statistically significantly different from VNS at 10 Hz and VNS 30 Hz
    (p-values < 0.001 and t-statistic = 118.862 and -69.637, respectively). The difference between RMS values
    of baseline and VNS at 10 Hz was greater than of baseline and VNS at 30 Hz. (52.82 μV vs -33.42 μV)
  statistics:
  - about: bootstrapped RMS, baseline against VNS at 10 Hz
    test: t-test (t-statistic reported, type not named)
    statistic: t = 118.862
    p: 0.001
    p_relation: "<"
  - about: bootstrapped RMS, baseline against VNS at 30 Hz
    test: t-test (t-statistic reported, type not named)
    statistic: t = -69.637
    p: 0.001
    p_relation: "<"
  expected:
  - {quantity: mean RMS at baseline (95% quantiles 318.10 to 410.33), value: 363.04, tolerance: 44.94, unit: uV}
  - {quantity: mean RMS during VNS at 10 Hz (95% quantiles 240.07 to 387.40), value: 310.22, tolerance: 70.15, unit: uV}
  - {quantity: mean RMS during VNS at 30 Hz (95% quantiles 316.20 to 481.67), value: 396.46, tolerance: 80.26, unit: uV}
  - {quantity: baseline minus VNS at 10 Hz, value: 52.82, tolerance: 5.28, unit: uV}
  - {quantity: baseline minus VNS at 30 Hz, value: -33.42, tolerance: 3.34, unit: uV}
  criterion: RMS per kept window (P1, P2), its mean bootstrapped for baseline, 10 Hz and 30 Hz, and a
    t-test between the bootstrapped values (S1 Fig). The means have the shorter arm of the
    paper's 95% bootstrap quantiles as tolerance; the differences have 10%, as the paper gives no interval
    for them. Reproduced when all five values are within tolerance and both tests give p < 0.05 with the
    signs reported; partially reproduced when the signs, the tests and the order of the two differences
    hold but a value does not. Open details. The baseline, shown as one group, can be (a) the baseline
    windows of both scenarios pooled or (b) those of the same sessions as each VNS group. The number of
    resamples is not stated; 10000 is used, since the histogram bars of S1 Fig sum to about that and it
    gives the reported t from the printed quantiles. The size of t grows with that number, so t is reported
    but not required, and a t-test on the windows themselves is shown as a variant. O1, O2 and O3 apply.
- id: figs3-df-by-condition
  statement: Dominant frequency is higher during VNS than at baseline, by 0.59 cpm at 10 Hz and by 1.05 cpm
    at 30 Hz, and the difference is larger at 30 Hz.
  source: S3 Fig and its text (means and quantiles printed in the figure)
  quote: DF values of baseline were statistically significantly different from VNS at 10 Hz and VNS 30 Hz
    (p-values < 0.001 and t-statistic = -106.132 and -198.124, respectively). The difference between DF values
    of baseline and VNS at 30 Hz was greater than of baseline and VNS at 10 Hz. (-1.05 cpm vs -0.59 cpm)
  statistics:
  - about: bootstrapped DF, baseline against VNS at 10 Hz
    test: t-test (t-statistic reported, type not named)
    statistic: t = -106.132
    p: 0.001
    p_relation: "<"
  - about: bootstrapped DF, baseline against VNS at 30 Hz
    test: t-test (t-statistic reported, type not named)
    statistic: t = -198.124
    p: 0.001
    p_relation: "<"
  expected:
  - {quantity: mean DF at baseline (95% quantiles 5.93 to 7.11), value: 6.52, tolerance: 0.59, unit: cpm}
  - {quantity: mean DF during VNS at 10 Hz (95% quantiles 6.19 to 7.99), value: 7.11, tolerance: 0.88, unit: cpm}
  - {quantity: mean DF during VNS at 30 Hz (95% quantiles 6.71 to 8.38), value: 7.57, tolerance: 0.81, unit: cpm}
  - {quantity: baseline minus VNS at 10 Hz, value: -0.59, tolerance: 0.059, unit: cpm}
  - {quantity: baseline minus VNS at 30 Hz, value: -1.05, tolerance: 0.105, unit: cpm}
  criterion: DF is the frequency of the PSD peak (P3), per kept window; bootstrap, test, tolerances,
    readings of the baseline group and outcome rules as in figs1-rms-by-condition. The band searched for
    the peak is not stated. The readings are (a) the whole pass band, 0.01 to 0.5 Hz (0.6 to 30 cpm), and
    (b) 3 to 15 cpm, the span of BP1 to BP3. O6 applies.
- id: df-alone-not-informative
  statement: Dominant frequency alone is not informative enough to classify baseline and VNS states.
  source: Discussion, paragraph 2
  quote: our preliminary analysis showed that DF alone was not informative enough to classify between
    baseline and VNS states in our data
  criterion: The paper gives no number, classifier or test for this preliminary analysis. With the paper's
    own classifier and evaluation (P5, P6) and DF as the only feature, the readings of "not informative
    enough" are (a) the AUC values are not above those of shuffled labels by the KS test at 0.05 (Methods,
    Model evaluation), and (b) the mean AUC is below that of the selected features in the same scenario.
    Both are run in both scenarios and the AUC values reported. Reproduced when both hold in both
    scenarios and not reproduced when neither holds in either. When they disagree, the author adopts one
    as an assumption or blocks the claim as methods_underspecified. O7, O8 and O9 apply.
  depends_on: [fig3-auc-selected-10hz, fig5-auc-selected-30hz]
- id: figs8-figs9-random-forest-best
  statement: Random Forest classifies better than the SVM and Gaussian Naive Bayes in both scenarios (mean
    AUC 0.71, 0.67 and 0.54 at 10 Hz, and 0.74, 0.67 and 0.59 at 30 Hz).
  source: Methods, Model selection/training, paragraph 2; S8 and S9 Figs, panel a (values printed in the
    figures)
  quote: Our preliminary experiments showed that Random Forest was consistently performing better than the
    other classifiers we used.
  expected:
  - {quantity: mean AUC of the Random Forest at 10 Hz, value: 0.71, tolerance: 0.071}
  - {quantity: mean AUC of the SVM at 10 Hz, value: 0.67, tolerance: 0.067}
  - {quantity: mean AUC of Gaussian Naive Bayes at 10 Hz, value: 0.54, tolerance: 0.054}
  - {quantity: mean AUC of the Random Forest at 30 Hz, value: 0.74, tolerance: 0.074}
  - {quantity: mean AUC of the SVM at 30 Hz, value: 0.67, tolerance: 0.067}
  - {quantity: mean AUC of Gaussian Naive Bayes at 30 Hz, value: 0.59, tolerance: 0.059}
  criterion: The three classifiers on each scenario's selected features (S8 and S9 Fig captions), by P5.
    The paper reports no test. Reproduced when the six means are within tolerance and the Random Forest has
    the highest mean AUC, accuracy, F1 and F2 in both scenarios; partially reproduced when it has the
    highest mean AUC in both but another part fails. The kernel of the SVM shown is open; the readings are
    (a) linear and (b) radial, both named in the Methods. Whether features were scaled for the SVM is not
    stated; both are shown. The logistic regression the Methods also name has no reported score and is
    reported only. O7, O8 and O9 apply, and the F-score readings of figs2-other-metrics-10hz.
  depends_on: [fig3-auc-selected-10hz, fig5-auc-selected-30hz]
EOF
python tools/claims_check.py claims/zeydabadinezhad-2023.yaml paper/10.1371-journal.pone.0295297.txt
grep -n -i 'rather\|—' claims/zeydabadinezhad-2023.yaml
python - <<'E'
import yaml
c=yaml.safe_load(open('claims/zeydabadinezhad-2023.yaml'))['claims']
print(len(c),*[(k,sum(k in x for x in c)) for k in('quote','statistics','criterion','expected')])
ids={x['id'] for x in c};print([d for x in c for d in x.get('depends_on',[]) if d not in ids])
E
grep -n '^## Discussion' -A12 paper/*.txt | cut -c1-90; grep -n '^## Results' -A60 paper/*.txt | cut -c1-90 | grep -v -- '-$'; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

The colon inside the Fig 5 quote breaks a plain scalar, so I'll make that quote a folded block.

**Agent calls Bash**

```bash
python - <<'E'
p='claims/zeydabadinezhad-2023.yaml'
s=open(p).read()
a='  quote: Similar to the first scenario, the AUC'
assert s.count(a)==1
s=s.replace(a,'  quote: >-\n    Similar to the first scenario, the AUC')
a='copies of a\n#     sample kept in one fold'
s=s.replace('copies of a sample kept in one fold;','copies of a sample kept in one fold (a precaution\n#     the paper does not mention);')
open(p,'w').write(s)
E
python tools/claims_check.py claims/zeydabadinezhad-2023.yaml paper/10.1371-journal.pone.0295297.txt
grep -n -i 'rather\|—' claims/zeydabadinezhad-2023.yaml
python - <<'E'
import yaml
c=yaml.safe_load(open('claims/zeydabadinezhad-2023.yaml'))['claims']
print(len(c),*[(k,sum(k in x for x in c)) for k in('quote','statistics','criterion','expected')])
ids={x['id'] for x in c};print([d for x in c for d in x.get('depends_on',[]) if d not in ids])
E
ls -la scripts | head -5
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/zeydabadinezhad-2023.yaml`. The checker passes with 0 problems. Nothing was committed.

**Text read**
- I read the version of record (Europe PMC JATS, PMC10691721): main text, Methods and all nine supplement files (S1 to S9 Figs).
- There is no PDF under `paper/`. Numbers printed only inside Figs 1 to 5, plus Fig 8 and Table 2, came from the publisher's open-access figure images.
- The paper links no analysis code. I read only the titles and descriptions of SPARC:537 and the paper's Zenodo record, not their data.

**Counts**

| | Claims |
|---|---|
| Total | 22 |
| With a quote | 22 |
| With a criterion | 22 |
| With expected values | 14 |
| With statistics | 4 |

**Details left open, with the readings named in the file**
- **Window step:** 40 s as written, or 20 s. Neither gives the paper's sample totals, so non-overlapping windows are shown as a variant.
- **Percentage of signal removed:** counted over both thresholds or only the second. How the replacement mean is taken also has two readings.
- **Feature computation:** 2 kHz or downsampled, and two Welch settings. Entropy and complexity parameters are not given, so package defaults are used.
- **Data for selection and scoring:** the 80% training set, or all samples.
- **Random Forest:** default or tuned parameters (the search space is not given), and impurity or permutation importance.
- **"Bootstrapped" scores:** resampled samples, or resampled fold scores.
- **Selectors:** settings and feature scaling are not given, so library defaults are used.
- **Single claims:**
  - baseline group for RMS and dominant frequency (DF)
  - DF search band
  - which features count as amplitude or entropy
  - F-score averaging
  - SVM kernel
  - random feature draws
  - what "not informative enough" means for DF alone

**Missing from the paper**
- Analysis code, the tuning search space and the resample counts are missing.
- There is no number or test for the "DF alone" claim, and no test for selected against all features or for Random Forest against other classifiers.

**Inconsistencies in the paper, noted in the file**
- The text says VNS samples outnumber baseline at 10 Hz, but the counts are 53 VNS and 61 baseline.
- The stated 19.2% discarded does not match 77 of 300 samples.
- The row labels of Fig 1b appear to be wrong.
- The order of the two KS statistics for 10 Hz (1.0 and 0.872) does not fit Fig 3.

## End of run

35 turns, 4 minutes, $1.37 at API prices, result: success.
