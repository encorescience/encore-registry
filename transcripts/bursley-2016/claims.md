# bursley-2016 · claims · run 52813111339

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la . paper claims | head -80; wc paper/*.txt; cat docs/protocol.md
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
ls -la paper; wc paper/*.txt; grep -n '^#' docs/protocol.md; cat schemas/claims.schema.json; ls claims | grep -i -E 'burs|ds000'
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
awk '/^#+ .*Reader/{p=1;print;next} /^## /{p=0} p' docs/protocol.md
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

**Agent calls Bash**

```bash
head -c 24000 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +24001 paper/*.txt; ls papers/datasets | grep -i burs; cat papers/datasets/bursley-2016.yaml papers/*/bursley* ; ls claims | tail -5
```

Result: not kept, because it reads the paper's text.

**Agent**

The text has the Methods. I'll check the article's own page for a supplement, a data statement or a code link, since the flattened text may have dropped them.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/p; cd $TMPDIR/p; curl -sSL -m 60 -o a.xml "https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0127522&type=manuscript"; ls -la; head -c 300 a.xml; echo; grep -o -i -E '.{200}(supplementary-material|openfmri|github|data-availability|Data Availability|osf\.io|corrected-article|figshare).{300}' a.xml | head -20
```

**Agent calls Bash**

```bash
cd  grep -l -i 'openneuro\|SPM' claims/*.yaml | head; git log --oneline | head -3; f=$(grep -l -i 'SPM' claims/*.yaml | head -1); [ -n "$f" ] && head -120 $f
```

Result: the fetched text is not kept.

**Agent calls ToolSearch**

```json
{
 "query": "select:WebFetch"
}
```

```
claims/alatorre-cruz-2022.yaml
claims/anjum-2024.yaml
claims/arsenault-2019.yaml
claims/bai-2025.yaml
claims/bennett-2024.yaml
claims/bjerke-2021.yaml
claims/brands-2024.yaml
claims/bressan-2026.yaml
claims/campbell-2023.yaml
claims/capurro-2026.yaml
4207f55b Paper match for OPENNEURO:ds000168: matched
# Claims for Arsenault & Vanduffel (2019), Nature Communications 10:3591, "Ventral midbrain
# stimulation induces perceptual learning and cortical plasticity in primates",
# doi:10.1038/s41467-019-11527-9, on EBRAINS dataset 12x0-nby (doi:10.25493/12X0-NBY).
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-15,
# protocol as stated in docs/protocol.md (Reader), version pilot-20.
#
# Text read: the version of record as served by Europe PMC (PMC6689065, open access JATS XML
# flattened to text), in paper/10.1038-s41467-019-11527-9.txt, with its Results, figure legends
# and Methods, and the Supplementary Information (41467_2019_11527_MOESM1_ESM.pdf, from the
[... 111 more lines not kept]
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/p; grep -n -i -E 'supplementary-material|openfmri|github|data-availability|Data Availability|osf\.io|corrected|figshare|custom-meta|Supporting' a.xml | cut -c1-900; grep -n -A3 -E '<pub-date|<volume>|<elocation|<title-group|<author-notes|<funding-st' a.xml | cut -c1-600 | head -50; echo; sed 's/<[^>]*>/ /g' a.xml | grep -n -i -E 'rank-sum|52\.0|available' | cut -c1-500
```

```
128:<custom-meta-group>
129:<custom-meta id="data-availability">
130:<meta-name>Data Availability</meta-name>
131:<meta-value>Underlying data have been uploaded to OpenfMRI at the following URL: <ext-link ext-link-type="uri" xlink:href="https://openfmri.org/dataset/ds000168/" xlink:type="simple">https://openfmri.org/dataset/ds000168/</ext-link>.</meta-value>
132:</custom-meta>
133:</custom-meta-group>
183:<p>After the preprocessing steps listed above, functional images were spatially smoothed with an 8-mm<sup>3</sup> full-width at half-maximum (FWHM) Gaussian kernel. First-level statistical analyses were performed using a general linear model (GLM). A design matrix was fitted for each subject including all task conditions across all runs, with six motion parameters included as regressors, leaving fixation as an implicit baseline. Task conditions were modeled as epochs (see MRI Procedure for task lengths). In order to identify regions of interest (ROIs) involved in image/name pair encoding, we conducted a contrast of encoding in all paired-associates tasks &gt; baseline. Single-subject contrast maps were then submitted to a second-level random-effects group analysis (thresholded at <italic>P</italic> &lt; 0.05, familywise error- (FWE-) corrected, voxelwise; <italic>k</italic> voxels pe
298:<p>We demonstrate that a brief, active period of post-encoding offline processing boosts associative learning. Specifically, subjects correctly identified more fictitious animal image-name pairs after performing a distractor task for two minutes than they did when no opportunity for offline processing was provided, signifying the first demonstration of absolute improvements in associative memory performance following offline processing. Consistent with predictions regarding the neural underpinnings of this improvement, multivariate analyses revealed that during the distractor period left DLPFC and PrC contained information associated with the offline processing of learned material.
[... 55 more lines not kept]
```

**Agent calls WebFetch**

```json
{
 "url": "https://openneuro.org/crn/graphql?query={dataset(id:\"ds000168\"){name,latestSnapshot{tag,readme,description{Name,DatasetDOI,ReferencesAndLinks}}}}",
 "prompt": "Return the dataset title, readme/description text, DOI and references verbatim."
}
```

Result: the fetched text is not kept.

**Agent**

No supplement and no linked code exist. Next I'll look at the dataset's title and description, plus Figures 2 and 4 for values that only the figures show.

**Agent calls Bash**

```bash
cd $TMPDIR/p; curl -sS -m 60 -H 'content-type: application/json' https://openneuro.org/crn/graphql -d '{"query":"{dataset(id:\"ds000168\"){name latestSnapshot{tag readme description{Name DatasetDOI ReferencesAndLinks}}}}"}' | head -c 5000; echo
for i in 2 4; do curl -sSL -m 60 -o f$i.png "https://journals.plos.org/plosone/article/figure/image?size=large&id=10.1371/journal.pone.0127522.g00$i"; done; file f*.png; echo $PWD
sed -n 135,300p a.xml | sed 's/<[^>]*>//g' > v.txt; sed 's/ \([,.)]\)/\1/g' v.txt | wc -w
grep -n -i -E 'license|correction' a.xml | cut -c1-200 | head
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p/f4.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p/f2.png"
}
```

Result: no output.

## Prompt

[Image: original 2982x2313, displayed at 2000x1551. Multiply coordinates by 1.49 to map to original image.]

**Agent calls Bash**

```bash
python3 - <<'E'
from math import *
# numeric t survival
def sf(t,df,N=200000,U=200):
    c=exp(lgamma((df+1)/2)-lgamma(df/2))/sqrt(df*pi);h=(U-t)/N
    return h*sum(c*(1+(t+(i+.5)*h)**2/df)**(-(df+1)/2) for i in range(N))
for t in(2.142,.729,1.091):print(t,2*sf(t,34))
for df in(33,42,46):print(df,sf(-.31*sqrt(df/(1-.31**2)),df))
for z in(1.99,2.5,1.53,1.89):print(z,erfc(z/sqrt(2))/2)
E
cat > claims/bursley-2016.yaml <<'E'
# Claims for Bursley, Nestor, Tarr & Creswell (2016), PLOS ONE 11(4):e0127522, "Awake, Offline
# Processing during Associative Learning", doi:10.1371/journal.pone.0127522, on OpenNeuro
# ds000168.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
# protocol as stated in docs/protocol.md (Reader).
#
# Text read: the version of record as served by PubMed Central (PMC4847934, JATS flattened to
# text), in paper/10.1371-journal.pone.0127522.txt, with its Methods, Results, legends and
# Table 1. The publisher's JATS XML was searched for a supplement and for code: it lists neither.
# Its data availability statement gives only https://openfmri.org/dataset/ds000168/. The publisher's
# images of Figures 2 and 4 were viewed. No code was read, as the paper links none; it names SPM8,
# MATLAB R2011b and "custom MATLAB scripts".
# Of the dataset, only the archive's title and readme were read. The readme says the data are
# structural and functional MRI from 35 healthy volunteers, and describes per-subject accuracy
# scores for the two distractor-condition memory tests, the immediate-recall test, the two
# distractor vocabulary tasks and the two independent vocabulary tasks. It names no reaction times.
#
# Data the paper used, as it reports them.
# - Subjects: 41 recruited (18 females, aged 18 to 35, right-handed); 5 excluded for head movement
#   and 1 for (un)familiarity with the animal stimuli; final sample 35.
# - Tasks, one 528-volume run (1,320 s, TR 2.5 s): the distractor-task condition twice, the
#   immediate-recall condition once, an independent vocabulary task twice, and one 60 s trivia
#   block, with 15 s fixation before each task and at the end. Order was either distractor,
#   independent, immediate, trivia, independent, distractor; or independent, distractor, immediate,
#   trivia, distractor, independent. A second 528-volume run held a "fast mapping" learning task
#   whose results are not reported.
# - Encoding: 16 fictitious animal images with names, 3.75 s each, shown twice (120 s, 48
#   volumes). Vocabulary task: 120 s, one synonym item per 8 s (15 items). Probe: 16 three-choice
#   trials of 5 s (80 s). Each preceded by a 5 s instruction screen; 5 s bonus screen after a probe.
# - MRI: Siemens 3T Verio, 32 channels; EPI with 42 axial slices, 64 x 64, TE 30 ms, 3 mm
#   isotropic; MP-RAGE at 1 mm.
# - Measured: number of animals identified (of 16), vocabulary accuracy (of 15) and reaction time,
#   BOLD.
#
# Readings that several claims share:
# - A subject's distractor-condition or vocabulary score is taken as the mean over the two
#   occurrences of the task. The text does not say so, but Figure 2 plots half-integer values for the
#   distractor condition only, and the vocabulary means are given out of 15.
# - The Methods name a one-tailed Wilcoxon signed-rank test for the pattern analyses; the Results
#   call the same tests "Wilcoxon rank-sum". The Methods are followed; a rank-sum test is a variant.
#
# Inconsistencies in the text, left as found: signed-rank against rank-sum, as above; the MP-RAGE
# TE is printed as 409 ms; the correlation of the temporal proximity analysis has 33 degrees of
# freedom, while an encoding period has 48 volumes.
schema_version: 2
paper: doi:10.1371/journal.pone.0127522
claims:
- id: fig2-distractor-improves-recall
  statement: Subjects identified more animal image/name pairs after the two-minute distractor task
    (mean 8.73 of 16) than when tested immediately after encoding (mean 7.94).
  source: Results, Behavioral Results, paragraph 1; Figure 2
  quote: performance in the distractor task condition (mean number of animals identified = 8.73,
    standard deviation = 1.75 ... was superior to performance in the immediate recall condition
    (mean number of animals identified = 7.94, std. dev. = 1.88
  statistics:
  - test: two-tailed, paired-samples t-test
    statistic: t(34) = 2.142
    p: 0.040
    n: 35 subjects
  expected:
  - quantity: mean animals identified, distractor-task condition
    value: 8.73
    tolerance: 0.873
  - quantity: mean animals identified, immediate-recall condition
    value: 7.94
    tolerance: 0.794
  - quantity: paired t (34 degrees of freedom), distractor minus immediate
    value: 2.142
    tolerance: 0.2142
  criterion: Number of correct probe trials per subject and condition, compared with a two-tailed
    paired-samples t-test (Methods, Behavioral Data Analysis). The distractor condition was run
    twice and the text does not say how the two were combined; the mean of the two is used, as
    Figure 2 plots half-integer values for that condition. Reproduced when the distractor mean is
    higher with p < 0.05 and the three expected values are within tolerance; partially reproduced
    when the difference is significant in that direction but a value is outside tolerance; not
    reproduced otherwise.
- id: vocabulary-accuracy-no-difference
  statement: Accuracy on the vocabulary task did not differ between the distractor-condition
    (mean 7.41 of 15) and independent (mean 7.16 of 15) vocabulary tasks.
  source: Results, Behavioral Results, paragraph 2
  quote: There was no difference in accuracy (paired-samples t-test; t (34) = 0.729, P = 0.471) ...
    between the distractor-condition (mean accuracy = 7.41 / 15, std. dev. = 2.54 ... and
    independent (mean accuracy = 7.16 / 15, std. dev. = 2.68
  statistics:
  - test: two-tailed, paired-samples t-test
    statistic: t(34) = 0.729
    p: 0.471
    n: 35 subjects
  expected:
  - quantity: mean correct of 15, distractor-condition vocabulary task
    value: 7.41
    tolerance: 0.741
  - quantity: mean correct of 15, independent vocabulary task
    value: 7.16
    tolerance: 0.716
  criterion: A claim of absence, judged on the paper's test, a two-tailed paired-samples t-test on
    the number of correct responses per subject (Methods, Behavioral Data Analysis). The paper
    does not say how a task's two occurrences were combined; the mean of the two is used, as the
    printed means are out of 15. (The sum gives the same t.) The paper states no alpha for this
    test; 0.05 is the level it uses elsewhere. Reproduced when p >= 0.05, not reproduced when
    p < 0.05. The two means, the mean difference and t are reported either way and compared with
    the printed ones.
- id: vocabulary-rt-no-difference
  statement: Reaction time on the vocabulary task did not differ between the distractor-condition
    (mean 4.25 s) and independent (mean 4.16 s) vocabulary tasks.
  source: Results, Behavioral Results, paragraph 2
  quote: There was no difference in accuracy ... or reaction time (paired-samples t -test; t (34)
    = 1.091, P = 0.283) between the distractor-condition ... mean reaction time = 4.25 seconds,
    std. dev. = 0.68) and independent ... mean reaction time = 4.16 seconds, std. dev. = 0.57
  statistics:
  - test: paired-samples t-test
    statistic: t(34) = 1.091
    p: 0.283
    n: 35 subjects
  expected:
  - quantity: mean reaction time, distractor-condition vocabulary task
    value: 4.25
    tolerance: 0.425
    unit: s
  - quantity: mean reaction time, independent vocabulary task
    value: 4.16
    tolerance: 0.416
    unit: s
  criterion: A claim of absence, judged on the paper's test, a paired-samples t-test on each
    subject's reaction times in the two vocabulary tasks (Results), two-tailed as the printed P
    implies. The Methods do not describe the reaction time analysis. Open are which trials enter,
    (a) all answered trials or (b) correct trials only, and how a subject's value is formed, (i)
    the mean or (ii) the median over trials of both occurrences. The mean over all answered trials
    is the plainest reading of "mean reaction time" and decides; the others are shown as variants.
    Reproduced when p >= 0.05 (the level the paper uses elsewhere), not reproduced when p < 0.05.
    The means, their difference and t are reported either way.
- id: fig3-encoding-clusters
  statement: Paired-associates encoding against baseline activated clusters in the precuneus (PrC),
    left middle frontal gyrus, left DLPFC and right precentral gyrus.
  source: Results, Regions Implicated in Offline Memory Processing, paragraph 1; Figure 3; Table 1
  quote: This analysis identified clusters in PrC, left middle frontal gyrus, left DLPFC, and right
    precentral gyrus
  criterion: From the Methods (MRI Preprocessing; Univariate Functional Localizer), SPM8
    realignment to the first image, coregistration, segmentation and normalization to MNI space,
    smoothing at 8 mm FWHM, a per-subject GLM with all task conditions as epochs and six motion
    regressors, fixation as implicit baseline, the contrast of encoding in all paired-associates
    tasks (both conditions) > baseline, and a random-effects group analysis at voxelwise
    FWE-corrected P < 0.05 with more than 20 voxels per cluster. A cluster counts as found when a
    suprathreshold cluster of that size has a peak within 15 mm (the paper's ROI radius) of the
    Table 1 coordinate. Reproduced when all four are found, partially reproduced for two or three,
    not reproduced for fewer. Further clusters are reported, as Table 1 lists only these four.
    Open in the paper are (1) the runs modeled, since "across all runs" allows (a) both functional
    runs or (b) the paired-associates run alone, which holds every condition of the contrast; and
    (2) whether instruction, bonus and trivia screens have regressors of their own, (a) yes, as
    "all task conditions" may include them, or (b) no, leaving them in the baseline. Each is run
    where the data allow. The hemodynamic response function, high-pass filter and
    autocorrelation model are not stated; the SPM8 defaults (canonical, 128 s, AR(1)) are used as a
    standard choice. Voxels are 3 mm after normalization, as "15-mm (5-voxel)" implies.
- id: table1-encoding-peaks
  statement: The four encoding clusters have peak t-values of 7.59 (PrC), 6.98 (left middle frontal
    gyrus), 6.45 (left DLPFC) and 6.43 (right precentral gyrus), and sizes of 116, 118, 37 and 107
    voxels.
  source: Table 1
  inferred: Numbers from Table 1; no sentence of the paper states the t-values or cluster sizes.
  depends_on:
  - fig3-encoding-clusters
  expected:
  - quantity: peak t, PrC (-18, -82, 40)
    value: 7.59
    tolerance: 0.759
  - quantity: peak t, left middle frontal gyrus (-27, 2, 61)
    value: 6.98
    tolerance: 0.698
  - quantity: peak t, left DLPFC (-51, 8, 37)
    value: 6.45
    tolerance: 0.645
  - quantity: peak t, right precentral gyrus (30, -7, 40)
    value: 6.43
    tolerance: 0.643
  - quantity: cluster size, PrC
    value: 116
    tolerance: 11.6
    unit: voxels
  - quantity: cluster size, left middle frontal gyrus
    value: 118
    tolerance: 11.8
    unit: voxels
  - quantity: cluster size, left DLPFC
    value: 37
    tolerance: 3.7
    unit: voxels
  - quantity: cluster size, right precentral gyrus
    value: 107
    tolerance: 10.7
    unit: voxels
  criterion: Peaks and cluster sizes from the group map of fig3-encoding-clusters, with the same
    readings, each cluster matched to Table 1 by the 15 mm rule given there. Reproduced when, under
    one reading, all eight values are within tolerance; partially reproduced when the four
    t-values are but a cluster size is not; not reproduced otherwise.
- id: fig4-dlpfc-discriminates-vocabulary-tasks
  statement: Activity patterns in left DLPFC discriminate the distractor-condition vocabulary task
    from the independent vocabulary task above chance.
  source: Results, Regions Implicated in Offline Memory Processing, paragraph 2; Figure 4 (green
    bars)
  quote: Indeed, both left DLPFC (Wilcoxon rank-sum Z = 1.99, P = 0.023) and PrC ... contained local
    information sufficient for a linear classifier to discriminate between the tasks
  statistics:
  - test: one-tailed Wilcoxon signed-rank test of d' > 0 (Methods; "rank-sum" in the Results)
    statistic: Z = 1.99
    p: 0.023
    n: 35 subjects
  criterion: From the Methods (Multivariate Analyses), on normalized, unsmoothed images without
    deconvolution, a sphere of 15 mm (5 voxel) radius around the Table 1 peak (-51, 8, 37); from
    each 48-volume vocabulary block the first 4 volumes dropped, leaving 44; patterns centered
    around their means within and across voxels; a linear SVM trained on one block of each
    vocabulary task and tested on the remaining two (88 training and 88 testing patterns);
    performance as d'; and a one-tailed Wilcoxon signed-rank test of d' > 0 over subjects.
    Reproduced when p < 0.05, not reproduced otherwise. Z and the mean d' (about 0.30 as read
    from Figure 4) are reported beside the paper's. Open details that could change the outcome,
    each reading to be run, are as follows. (1) Centering, the volumes over which a voxel's mean is
    taken, (a) each 44-volume block, (b) all four blocks, or (c) the training set and the testing
    set each on its own; the mean over voxels is removed from each volume in all three. (2) Folds,
    (a) two, the first block of each task against the second of each and the reverse, or (b) all
    four pairings of one block per task. (3) d' over folds, (a) from hits and false alarms pooled
    or (b) computed per fold and averaged. (4) The SVM cost and software are not given; C = 1, a
    common package default, is a standard choice, and a hard margin (very large C) is the other
    reading. The correction for hit or false alarm rates of 0 or 1 is not given either; half a
    count is a standard choice. A sphere at the peak found in fig3-encoding-clusters and a
    rank-sum test are variants.
- id: fig4-prc-discriminates-vocabulary-tasks
  statement: Activity patterns in the precuneus (PrC) discriminate the distractor-condition
    vocabulary task from the independent vocabulary task above chance.
  source: Results, Regions Implicated in Offline Memory Processing, paragraph 2; Figure 4 (green
    bars)
  quote: Indeed, both left DLPFC ... and PrC ( Z = 2.50, P = 0.006) contained local information
    sufficient for a linear classifier to discriminate between the tasks
  statistics:
  - test: one-tailed Wilcoxon signed-rank test of d' > 0 (Methods; "rank-sum" in the Results)
    statistic: Z = 2.50
    p: 0.006
    n: 35 subjects
  criterion: The method, open details and readings of fig4-dlpfc-discriminates-vocabulary-tasks
    (Methods, Multivariate Analyses), with the sphere at the PrC peak of Table 1 (-18, -82, 40).
    Reproduced when p < 0.05 with d' above 0, not reproduced otherwise. Z and the mean d' (about
    0.43 as read from Figure 4) are reported beside the paper's.
- id: fig4-mfg-marginal-discrimination
  statement: Discrimination of the two vocabulary tasks in left middle frontal gyrus was only
    marginally significant.
  source: Results, Regions Implicated in Offline Memory Processing, paragraph 2; Figure 4 (green
    bars)
  quote: Local information contained in left middle frontal gyrus was marginally significant for
    discrimination ( Z = 1.53, P = 0.063)
  statistics:
  - test: one-tailed Wilcoxon signed-rank test of d' > 0 (Methods)
    statistic: Z = 1.53
    p: 0.063
    n: 35 subjects
  criterion: The method, open details and readings of fig4-dlpfc-discriminates-vocabulary-tasks
    (Methods, Multivariate Analyses), with the sphere at the left middle frontal peak of Table 1
    (-27, 2, 61). The paper does not define "marginally significant"; it is read here as a
    one-tailed p from 0.05 up to 0.10. Reproduced when p falls there, partially reproduced when
    p < 0.05 (above chance, but not marginal), not reproduced when p >= 0.10. Z and the mean d'
    (about 0.15 as read from Figure 4) are reported beside the paper's.
- id: fig4-precentral-no-discrimination
  statement: Discrimination of the two vocabulary tasks in right precentral gyrus was not above
    chance.
  source: Figure 4 and its legend (green bars)
  quote: Classification performance in left DLPFC, PrC, left middle frontal gyrus (MFG), and right
    precentral gyrus ... In the former analysis, classification performance was significantly
    better than chance in left DLPFC and PrC.
  criterion: A claim of absence, judged on the paper's test, the one-tailed Wilcoxon signed-rank
    test of d' > 0 (Methods, Multivariate Analyses), with the method and open details of
    fig4-dlpfc-discriminates-vocabulary-tasks and the sphere at the right precentral peak of
    Table 1 (30, -7, 40). Reproduced when p >= 0.05, not reproduced when p < 0.05. The paper prints
    no Z or P for this region; Figure 4 shows a mean d' below 0 (about -0.21), and the mean d'
    is reported beside it.
- id: hippocampus-no-discrimination
  statement: Left and right hippocampal ROIs, defined post hoc, did not hold information sufficient to
    discriminate the two vocabulary tasks.
  source: Results, Regions Implicated in Offline Memory Processing, paragraph 2
  quote: The left and right hippocampal ROIs defined post hoc did not contain local information
    sufficient for discrimination.
  criterion: A claim of absence, judged on the paper's test, the one-tailed Wilcoxon signed-rank
    test of d' > 0 (Methods, Multivariate Analyses), with the method and open details of
    fig4-dlpfc-discriminates-vocabulary-tasks, in each hippocampus. Reproduced when p >= 0.05 on
    both sides, not reproduced when p < 0.05 on either. The paper prints no Z or P. It says only
    that the ROIs are "anatomically defined"; the readings are (a) a hippocampus mask from a
    standard atlas in MNI space, or (b) each subject's own hippocampus segmented from the
    structural image. The atlas mask is closest to the normalized group analysis and decides; the
    other is a variant. The mean d' is reported for each side.
- id: fig4-dlpfc-encoding-classified-as-distractor
  statement: Activity during encoding in left DLPFC was classified more often as the
    distractor-condition vocabulary task than as the independent one (52.0% of the time), which the
    paper takes as reactivation of encoded representations during offline processing.
  source: Results, Regions Implicated in Offline Memory Processing, last paragraph; Figure 4 (blue
    bars)
  quote: activity during encoding in left DLPFC was classified significantly more often as the
    distractor-condition vocabulary task than as the independent vocabulary task (52.0% overall
    classification as the distractor-condition task; Wilcoxon rank-sum Z = 1.89, P = 0.030)
  statistics:
  - test: one-tailed Wilcoxon signed-rank test against 50% (Methods; "rank-sum" in the Results)
    statistic: Z = 1.89
    p: 0.030
    n: 35 subjects
  expected:
  - quantity: encoding volumes classified as the distractor-condition vocabulary task, left DLPFC
    value: 52.0
    tolerance: 1.0
    unit: percent
  depends_on:
  - fig4-dlpfc-discriminates-vocabulary-tasks
  criterion: From the Methods (Multivariate Analyses) and Results, the linear SVM of
    fig4-dlpfc-discriminates-vocabulary-tasks, trained on the two vocabulary tasks and tested on
    encoding volumes in the same sphere; per subject, the percentage classified as
    distractor-condition; a one-tailed Wilcoxon signed-rank test of these against 50%. Reproduced
    when p < 0.05 and the mean percentage is within tolerance; partially reproduced when p < 0.05
    with the mean outside it; not reproduced otherwise. The tolerance is the standard error shown
    in Figure 4 (about 1 point), as 10% of the value would reach below chance. Besides the
    centering and SVM cost readings of that claim, open are (1) the training set, (a) all four
    vocabulary blocks or (b) the training blocks of each fold, with the percentages averaged over
    folds; (2) the encoding volumes, (a) the first 4 of each 48 dropped, as for the vocabulary
    blocks, or (b) all 48; and (3) the centering of the encoding volumes, (a) on their own means
    or (b) on the voxel means of the training data. The encoding blocks are the two of the
    distractor-task condition, as the Methods say data from the immediate-recall condition were
    "not used for pattern analysis"; all three blocks are a variant.
- id: fig4-prc-encoding-not-above-chance
  statement: In PrC, the other region that discriminated the vocabulary tasks, encoding activity was
    not classified as the distractor-condition vocabulary task above chance.
  source: Figure 4 and its legend (blue bars)
  quote: In the latter analysis, encoding activity was classified as the distractor-condition
    vocabulary task significantly above chance frequency in left DLPFC. Note that only ROIs with
    above-chance classification performance in the first multivariate analysis were used in the
    second analysis.
  depends_on:
  - fig4-prc-discriminates-vocabulary-tasks
  criterion: A claim of absence, judged on the paper's test, the one-tailed Wilcoxon signed-rank
    test against 50% (Methods, Multivariate Analyses), with the method and open details of
    fig4-dlpfc-encoding-classified-as-distractor in the PrC sphere. Reproduced when p >= 0.05,
    not reproduced when p < 0.05. The paper prints no Z or P for PrC; Figure 4 marks only the
    left DLPFC bar as significant and shows PrC at about 50.5%. The mean percentage is reported
    beside it.
- id: no-temporal-proximity-effect
  statement: The proportion of encoding activity in left DLPFC classified as the distractor-condition
    vocabulary task did not increase over the encoding period, which argues against temporal
    proximity as the explanation of the reactivation result.
  source: Results, Temporal Proximity of Encoding and Vocabulary Tasks
  quote: We found no evidence of such a positive correlation between classification proportion and
    volume number of the encoding period ( r (33) = –0.31, P = 0.964)
  statistics:
  - test: correlation (the printed P is that of a one-tailed test for a positive r)
    statistic: r(33) = -0.31
    p: 0.964
  depends_on:
  - fig4-dlpfc-encoding-classified-as-distractor
  criterion: A claim of absence, judged on the paper's test, a correlation between the proportion of
    encoding volumes classified as the distractor-condition vocabulary task in left DLPFC and the
    volume number within the encoding period (Results), one-tailed for a positive r, as the
    printed r and P imply. The classifier and its open details are those of
    fig4-dlpfc-encoding-classified-as-distractor. Reproduced when p >= 0.05, not reproduced when
    p < 0.05; r is reported either way. The type of correlation is not named; Pearson is used, as
    the paper writes r. The unit of the test is open, because 33 degrees of freedom mean 35
    points while an encoding period has 48 volumes, or 44 without the first 4. The readings are
    (a) one point per volume, the proportion taken over subjects and encoding blocks, on all the
    volumes classified; or (b) one correlation per subject over volumes, averaged over the 35
    subjects, with r tested on 33 degrees of freedom. Reading (a) is what the sentence describes
    and decides; (b) is shown beside it. No text says which 35 volumes a per-volume test with 33
    degrees of freedom would use.
E
python tools/claims_check.py claims/bursley-2016.yaml paper/10.1371-journal.pone.0127522.txt
grep -n -i -E '—|\brather\b' claims/bursley-2016.yaml; grep -A3 -i '<surname>' $TMPDIR/p/a.xml | sed 's/<[^>]*>//g' | head -24; git status --short | head
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/bursley-2016.yaml` with 13 claims. The quote checker reports 0 problems, and nothing was committed.

**Text read**
- I read the version of record (PMC4847934, main text with Methods, legends and Table 1).
- The publisher's XML lists no supplement and links no code, so every method detail comes from the paper.
- I viewed the publisher's images of Figures 2 and 4.
- Of the dataset, I read only the archive title and readme. The readme describes scans from 35 subjects and accuracy scores, but does not mention reaction times.

**Counts**

| | Claims |
|---|---|
| Total | 13 |
| With a quote | 12 |
| Marked `inferred` (Table 1 t-values and cluster sizes) | 1 |
| With statistics | 8 |
| With a criterion | 13 |
| With expected values | 5 |

Six claims are claims of absence, judged on the paper's own test.

**Details the paper leaves open, with the readings named**
- **Combining the two task occurrences:** I use the per-subject mean. Figure 2's half-integer values support this for recall, and the "/ 15" means support it for vocabulary.
- **Reaction time:** all answered trials or correct trials only, and mean or median. The mean over answered trials decides.
- **Localizer:** both functional runs or only the paired-associates run, and instruction, bonus and trivia screens modelled or not. SPM8 defaults fill the unstated settings.
- **Classifier for the vocabulary tasks:**
  - centering per block, over all blocks, or per training and testing set
  - two or four folds
  - d' pooled or averaged over folds
  - SVM cost of C = 1 or a hard margin
- **Classifier applied to encoding:**
  - trained on all blocks or per fold
  - first 4 volumes dropped or kept
  - centered on the encoding volumes' own means or on the training means
- **"Marginally significant":** not defined in the paper; I read it as one-tailed p from 0.05 up to 0.10.
- **Hippocampus:** an atlas mask or each subject's own segmentation. The atlas mask decides.
- **Temporal proximity correlation:** one point per volume, or one correlation per subject. The per-volume reading decides.

**Missing or inconsistent in the paper**
- No Z or P is printed for the right precentral gyrus, the hippocampus, or encoding classification in PrC. Mean d' values appear only in Figure 4, so I read them off by eye.
- The Methods say Wilcoxon signed-rank, but the Results say rank-sum. I followed the Methods and kept rank-sum as a variant.
- The correlation is given as r(33), which means 35 points, but an encoding period has 48 volumes. The paper does not explain this.
- The SVM software and cost, the hippocampal mask source and the correction for extreme d' rates are not given.

## End of run

17 turns, 3 minutes, $1.04 at API prices, result: success.
