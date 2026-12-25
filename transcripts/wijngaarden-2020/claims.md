# wijngaarden-2020 · claims · run 51856193402

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper claims | head -50; wc paper/*.txt; cat docs/protocol.md; wc claims/fouke-2025.yaml tools/claims_check.py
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
grep -n '^#' docs/protocol.md; awk '/^#+ .*Reader/{f=1} f' docs/protocol.md | head -c 28000; git status --short; ls -la paper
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
[... 465 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 27000 paper/10.7554-elife.59816.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 54000 paper/10.7554-elife.59816.txt | tail -c 27000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 81000 paper/10.7554-elife.59816.txt | tail -c 27000
```

**Agent calls Bash**

```bash
head -c 108000 paper/10.7554-elife.59816.txt | tail -c 27000
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 132000 paper/10.7554-elife.59816.txt | tail -c 24000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +132000 paper/10.7554-elife.59816.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -no -i 'github[^ ]*\|source code[^.]*\|Supplementary file[^.]*\|zenodo[^ ]*' paper/*.txt | sort | uniq -c; cat papers/datasets/wijngaarden-2020.yaml; ls; ls schema* 2>/dev/null; sed -n 1,140p tools/claims_check.py; grep -rn "8cz8w9gnj" --include=* . -l | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/emd; cd $TMPDIR/emd; curl -sSL -m 30 https://raw.githubusercontent.com/dkoslicki/EMDeBruijn/master/README.md | head -c 3000; echo; curl -sSL -m 30 'https://api.github.com/repos/dkoslicki/EMDeBruijn/git/trees/master?recursive=1' | grep -E '"path"|"sha"' | head -80; curl -sSL -m 30 'https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.8cz8w9gnj' | python3 -I -c "
import json,sys
d=json.load(sys.stdin)
for k in ('title','abstract','methods','usageNotes','versionNumber','relatedWorks'): print(k,':',d.get(k))"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/emd; B=https://raw.githubusercontent.com/dkoslicki/EMDeBruijn/master; curl -sSL -m 30 'https://api.github.com/repos/dkoslicki/EMDeBruijn/commits?per_page=2' | grep -E '"sha"|"date"' | head -6; curl -sSL -m 30 'https://api.github.com/repos/dkoslicki/EMDeBruijn/git/trees/master?recursive=1' | grep '"path"' | grep -E '\.m"'; for f in RunFastEMDAllPairwise.m RunEMDeBruijn.m FastEMD/README.txt FastEMD/demo_FastEMD1.m FastEMD/demo_FastEMD_compute.m FastEMD/emd_hat_gd_metric_mex.m; do echo "== $f"; curl -sSL -m 30 $B/$f | head -90; done
```

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; cat papers/match/dryad-8cz8w9gnj.yaml | head -60; grep -n -i "chance\|null" docs/protocol.md | head -20; ls -t claims | head -3; git log --format=%s -5 -- claims
```

Result: the fetched text is not kept.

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
[... 358 more lines not kept]
```

**Agent calls Bash**

```bash
cat > claims/wijngaarden-2020.yaml <<'EOF'
# Claims for van Wijngaarden, Babl & Ito (2020), "Entorhinal-retrosplenial circuits for
# allocentric-egocentric transformation of boundary coding", eLife 9:e59816.
#
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub
# Actions"), 2026-12-25, protocol as stated in docs/protocol.md.
#
# Text read: the version of record, full text from PubMed Central (JATS XML, PMC7609058), with
# the Methods and the legends of all figure supplements. The images of the figures were not
# available (no PDF was supplied), so numbers printed only inside a figure (the Venn counts of
# Figure 1, figure supplement 2C and the proportions of Figure 6B, for example) were not read.
#
# Dataset: the paper names one deposit for its raw data, Dryad doi:10.5061/dryad.8cz8w9gnj. Its
# title and its description on the archive (abstract, methods and usage notes, which name the
# deposited variables) were read; no data file was opened or listed. The criteria below follow
# the paper and were not fitted to that description.
#
# Code: the paper links no analysis code of its own. It links two tools. KiloSort is the spike
# sorter. EMDeBruijn (github.com/dkoslicki/EMDeBruijn, commit c745c94) is the wrapper of the
# FastEMD code used for the Earth Mover's Distance; RunEMDeBruijn.m and the FastEMD README, help
# text and first demo were read. They take the ground distance matrix as an input, so they do not
# say which ground distance the paper used between spatial bins, nor how it was normalised.
#
# Data the paper used, as it reports them:
# - 19 male Long-Evans rats. Eight had tetrodes in RSC, four in the left and four in the right
#   hemisphere (Subjects; Figure 1, figure supplement 1 shows seven animals, with rats 50, 97, 167
#   and 224 right and 246, 247 and 293 left). One had a silicon probe in S1 barrel field. Four
#   were DREADDs rats (169 and 170 recorded in MEC with hM4Di in RSC; 171 and 217 recorded in RSC
#   with hM4Di in MEC). Four were optogenetic rats recorded in RSC (302 and 303 eNpHR3.0 in MEC with
#   light in RSC; 300 and 301 retrograde Jaws with light at MEC). Two more were laser controls
#   without opsin.
# - 5415 RSC neurons from eight animals in 82 sessions; 485 are border cells.
# - Rats foraged in square arenas of 50, 100 or 120 cm, in sessions of 10 to 15 min separated by 5
#   min of rest. Manipulations ran as A-B-B-A' (A regular, B manipulated), except the drop edge,
#   and the opsin experiments, which ran as A-B-A'. The manipulations were an added wall, an added
#   object, darkness, removal of the walls (drop edge), a 90 degree rotation of the set-up with
#   its cue lights, whisker trimming, a novel arena and room, and arenas of other shapes.
# - Measured variables: spike times of sorted units, position and head direction from two LEDs at
#   25 Hz (infrared markers in darkness), and from them spatial rate maps, boundary rate maps,
#   EMD scores, spatial correlations, mean vector lengths (MVL) and self-motion maps.
#
# Conventions used below:
# - "All values mentioned in the text are medians +/- SEM", and "All statistical tests were
#   two-sided and non-parametric unless stated otherwise" (Methods, Statistical procedures).
# - The tolerance of an expected value is the SEM the paper prints with it. Where it prints none it
#   is 10% of the value, unless a comment gives another reason.
# - R1 and R2 are the first and last regular sessions; W, O, D and Drop are the added wall, object,
#   dark and drop-edge sessions.
# - Claims of absence carry no expected values, as they are judged on the paper's test alone; the
#   paper's numbers are in the statement.
schema_version: 2
paper: doi:10.7554/elife.59816
claims:

# ---------------------------------------------------------------- Figure 1: RSC border cells
- id: fig1e-null-cutoff
  statement: >-
    The 1st percentile of the spike-shuffled null distribution of EMD scores against the boundary
    template is 0.191, and it stays the same whatever the overall firing rate of the cells
    included.
  source: >-
    Results, RSC cells fire near the maze perimeter at specific distances, last paragraph; Figure
    1E; Figure 1, figure supplement 2F
  quote: >-
    Border cells were defined as cells with a low dissimilarity EMD score below the 1st percentile
    of a spike-shuffled null distribution of 0.191, and an average firing rate (FR) above 0.5 Hz.
    Null distributions of EMD scores were invariant to the overall FR of cells included, giving a
    consistent criterion across cells
  expected:
  # 10% would span a fifth of the range of scores the paper shows (0.14 to 0.23). The tolerance is
  # the smallest change of score the paper interprets (0.181 to 0.186, Figure 5D).
  - quantity: 1st percentile of the shuffled EMD scores
    value: 0.191
    tolerance: 0.005
  criterion: >-
    Methods, RSC border cells. Rate maps in 4 x 4 cm bins (spikes over time spent), smoothed with a
    2D Gaussian of width 1 bin and scaled to sum to 1. The boundary template is a 25 x 25 matrix, 1
    in the outer ring and 0 elsewhere, smoothed with the same kernel and scaled to sum to 1. The
    score is the Earth Mover's Distance between map and template, on a scale from 0 (identical) to
    1 (maximal difference). The null has 32,000 permutations; each draws a spike train at random
    and shifts it in time along the trajectory by at least 4 s and less than the trial length,
    wrapping the excess. Reproduced when the 1st percentile is within tolerance and the 1st
    percentiles computed separately for cells in the four quartiles of overall firing rate (Figure
    1, figure supplement 2F) are each within the same tolerance of 0.191; partially reproduced when
    only the first holds. Open in the paper and its linked code: the ground distance between bins
    and its scaling to 0 to 1. The readings are (a) Euclidean distance divided by the largest
    distance between two bins (corner to corner); (b) Euclidean distance divided by the side of the
    map; (c) city-block distance divided by its largest value; (d) a thresholded distance divided
    by its threshold, as the FastEMD help recommends, with no threshold given in the paper. The
    printed cut-off of 0.191 and the printed range of scores (0.14 to 0.23, Figure 1, figure
    supplement 2G) show which reading the paper used. Also open: whether "width of 1 bin" is the
    standard deviation of the kernel (the usual sense) or its size, how unvisited bins are filled,
    and how maps of 50 and 120 cm arenas are matched to a 25 x 25 template (rescaled to 25 bins, or
    a template of the arena's own size).
- id: fig1e-border-cell-fraction
  statement: >-
    485 of 5415 recorded RSC cells (9.0%) are border cells, with an EMD score to the boundary
    template below the cut-off and an average firing rate above 0.5 Hz.
  source: >-
    Results, RSC cells fire near the maze perimeter at specific distances, last paragraph; Figure
    1E and 1F
  quote: In total, 485 out of 5415 RSC cells (9.0%) passed this criterion
  expected:
  - quantity: RSC cells classified as border cells
    value: 9.0
    tolerance: 0.9
    unit: percent
  - quantity: RSC cells recorded
    value: 5415
    tolerance: 541.5
    unit: cells
  - quantity: RSC border cells
    value: 485
    tolerance: 48.5
    unit: cells
  criterion: >-
    Methods, RSC border cells. A border cell has an EMD score (as in fig1e-null-cutoff) below the
    1st percentile of the null, printed as 0.191 (0.1906 in Figure 1, figure supplement 2B), in all
    regular sessions, and an average firing rate of at least 0.5 Hz. Reproduced when the percentage
    and both counts are within tolerance; partially reproduced when the percentage is within
    tolerance and a count is not. Open: the average firing rate can be read as (a) the rate over
    the entire recording day (the average of the Figure 1G legend), or (b) the rate in each regular
    session.
- id: figs1-2d-emd-independent-of-rate
  statement: >-
    The EMD score of a cell is unrelated to its overall firing rate (Pearson's r = 0.037, p =
    0.42).
  source: >-
    Results, RSC cells fire near the maze perimeter at specific distances, last paragraph; Figure
    1, figure supplement 2D
  quote: >-
    neurons showed no relationship between their overall spiking rate and associated EMD score
    (Pearson’s correlation: r = 0.037, p=0.42
  statistics:
  - test: Pearson's correlation
    statistic: r = 0.037
    p: 0.42
  criterion: >-
    A claim of absence, judged on the paper's test. Pearson's correlation between overall firing
    rate and EMD score. Reproduced when p is 0.05 or more, not reproduced when p < 0.05; r is given
    either way. The sentence does not say whether it covers the border cells or all cells. The
    printed r and p fit about 480 cells, not 5415 (for which r = 0.037 gives p < 0.01), so the test
    is on the border cells; the correlation over all cells is shown as a variant.
  depends_on:
  - fig1e-border-cell-fraction
- id: figs1-2e-emd-against-distance
  statement: >-
    A border cell's EMD score correlates weakly with its preferred firing distance (r = 0.17),
    cells tuned nearer the wall being more similar to the template.
  source: Figure 1, figure supplement 2E
  quote: >-
    A small correlation (r = 0.17) exists between a border cell’s EMD score and its preferred
    firing distance, as cells with lower distance tuning are more similar to the boundary template
  expected:
  - quantity: correlation of EMD score with preferred distance
    value: 0.17
    tolerance: 0.017
  criterion: >-
    Over the border cells, the correlation of EMD score with preferred distance, the distance of
    the bin of maximal firing in the boundary rate map (4 cm by 20 degree bins, smoothed with a
    Gaussian of one bin; Methods, Border rate maps). Reproduced when r is within tolerance;
    partially reproduced when r is positive with p < 0.05 but outside it. Open: the kind of
    correlation is not named. The readings are (a) Pearson, as in panel D of the same figure, and
    (b) Spearman.
  depends_on:
  - fig1e-border-cell-fraction
- id: figs1-2c-border-score-misses-cells
  statement: >-
    The original border score identifies only a small fraction of the RSC border cells found with
    the EMD method.
  source: >-
    Results, RSC cells fire near the maze perimeter at specific distances, first paragraph after
    the figure legends; Figure 1, figure supplement 2A to 2C
  quote: >-
    Typical border cell classification using the original border score ( Solstad et al., 2008 )
    identified only a small fraction of border cells in RSC, as this score is based on the
    occupancy of a single firing field along a wall and is strongly biased to connected bins
  criterion: >-
    Border score as in Methods, MEC border cells: fields are continuous regions of at least 200
    square cm and at most 70% of the arena where the rate exceeds 30% of the peak; for each wall b
    = (cM - dM) / (cM + dM), with cM the largest coverage of the wall by one field and dM the mean
    distance of the field's bins to the nearest wall; the largest of the four is taken. A cell
    passes with a score above 0.5 and an average rate of at least 0.5 Hz. The text gives no number
    for "a small fraction" (the counts are drawn in panel C). It is read here as fewer than half
    of the EMD border cells passing the border score. Reproduced when that holds; the percentage
    and the overlap of the two sets are reported. Open: whether the score must pass in either of
    two sessions (as the Methods state for MEC cells) or in all regular sessions (as for the EMD);
    and the unit of dM, which Solstad et al. (2008), the source cited, normalises.
  depends_on:
  - fig1e-border-cell-fraction
- id: fig1g-rate-not-different
  statement: >-
    Border cells and other recorded RSC cells have similar average firing rates (2.97 against 3.25
    Hz, p = 0.955).
  source: >-
    Results, RSC cells fire near the maze perimeter at specific distances, last paragraph; Figure
    1G
  quote: >-
    Selected border cells had a similar distribution of average firing rates compared to other
    recorded cells (border cells: FR = 2.97 ± 0.20 Hz, others: FR = 3.25 ± 0.07 Hz; Wilcoxon
    ranksum test: z = 0.057, p=0.955
  statistics:
  - test: Wilcoxon rank-sum test
    statistic: z = 0.057
    p: 0.955
  criterion: >-
    A claim of absence, judged on the paper's test, a two-sided Wilcoxon rank-sum test on the
    average firing rate over the entire recording day (Figure 1G legend) of border cells against
    all other recorded cells. Reproduced when p is 0.05 or more, not reproduced when p < 0.05. The
    medians and SEMs of both groups are given beside the paper's. The comparison with only those
    other cells that also pass 0.5 Hz is shown as a variant, as the 0.5 Hz criterion applies to
    border cells alone.
  depends_on:
  - fig1e-border-cell-fraction
- id: fig1h-spatial-correlation-higher
  statement: >-
    Rate maps of border cells are more stable between the first and last recording sessions than
    those of other cells (spatial correlation 0.52 against 0.20).
  source: >-
    Results, RSC cells fire near the maze perimeter at specific distances, last paragraph; Figure
    1H
  quote: >-
    had significantly higher spatial correlations between the first and last recording sessions
    (border cells: r = 0.52 ± 0.008, others: r = 0.20 ± 0.003; Wilcoxon ranksum test: z = −24.50
  statistics:
  - test: Wilcoxon rank-sum test
    statistic: z = -24.50
    p: 1.6e-132
  expected:
  - quantity: median spatial correlation, border cells
    value: 0.52
    tolerance: 0.008
  - quantity: median spatial correlation, other cells
    value: 0.20
    tolerance: 0.003
  criterion: >-
    Per cell, the correlation between the spatial rate maps (4 cm bins, smoothed; Methods, RSC
    border cells) of the first and last regular sessions of the day. Reproduced when a two-sided
    Wilcoxon rank-sum test of border against other cells gives p < 0.05 with border cells higher,
    and both medians are within tolerance; partially reproduced when the test holds and a median
    is outside its tolerance. The paper does not name the correlation; Pearson's over bins is the
    standard choice and the one the archive's description of the dataset names.
  depends_on:
  - fig1e-border-cell-fraction
- id: figs1-3ab-waveforms-and-layers
  statement: >-
    Border cells were found in both the granular and the dysgranular RSC, and their waveforms
    resemble those of other cells recorded on the same tetrodes.
  source: >-
    Results, RSC cells fire near the maze perimeter at specific distances, last paragraph; Figure
    1, figure supplement 3A and 3B
  quote: >-
    Border cells were recorded across the granular and dysgranular regions of the RSC, and had
    waveform properties similar to other cells recorded on the same tetrodes
  criterion: >-
    Reproduced when border cells are present in both regions and no waveform property compared
    differs between border cells and the other cells of the same tetrodes. Open: the text names
    neither the waveform properties nor a test for them. The paper's test for two groups of cells
    elsewhere is the two-sided Wilcoxon rank-sum test, at p < 0.05; the properties are the axes of
    panel A, which could not be read here.
  depends_on:
  - fig1e-border-cell-fraction
- id: figs1-3c-independent-features
  statement: >-
    Wall distance, running speed and head direction are independent features of RSC firing in
    linear-nonlinear models. Each occurs alone in some cells, and a substantial number of cells
    combine them.
  source: >-
    Figure 1, figure supplement 3C; Results, RSC cells fire near the maze perimeter at specific
    distances, last paragraph
  quote: >-
    Results show that boundary, speed, and head-direction encoding in RSC are independent features,
    as they can be expressed in isolation, combined with a substantial number of neurons that
    display conjunctive coding
  criterion: >-
    Figure 1, figure supplement 3C legend. Linear-nonlinear models of each cell's rate with three
    variables, distance to the closest boundary, running speed and allocentric head direction;
    forward search from one variable, adding another when the performance (log-likelihood) rises
    significantly under ten-fold cross-validation. Reproduced when cells are selected for each
    single variable alone and others for two or more variables; the counts of all classes are
    reported. Open: the cells included (all RSC cells or the border cells), the bins of each
    variable, any smoothness penalty, the test and its threshold, and how folds are formed. The
    paper refers for the method to Hardcastle et al. (2017), whose procedure is the reading it
    supports.
- id: figs1-3de-cluster-quality
  statement: >-
    The recorded clusters have a median isolation distance of 15.39 and a median L-ratio of 0.67.
  source: Figure 1, figure supplement 3D and 3E
  quote: >-
    Tetrode cluster quality metrics that quantify the isolation distance (median = 15.39, IQR =
    11.26–26.26) and L-ratio (median = 0.67, IQR = 0.17–1.51), based on Kilosort single vector
    decomposition (SVD) factor loadings
  expected:
  # The IQRs describe the spread over cells, not the uncertainty of the medians, so 10% is used.
  - quantity: median isolation distance
    value: 15.39
    tolerance: 1.54
  - quantity: median L-ratio
    value: 0.67
    tolerance: 0.067
  criterion: >-
    Isolation distance and L-ratio (Schmitzer-Torbert et al., 2005) of each cluster on its Kilosort
    SVD factor loadings, as the legend states. Reproduced when both medians are within tolerance,
    partially when one is. Open: which cells are pooled, (a) all recorded RSC cells or (b) the
    border cells.
- id: figs1-3g-low-speed-rate
  statement: >-
    Border cells fire less than other RSC cells at low running speeds, between 0 and 12 cm/s.
  source: >-
    Results, RSC cells fire near the maze perimeter at specific distances, last paragraph; Figure
    1, figure supplement 3G
  quote: >-
    While firing of RSC border cells was additionally modulated by the running speed of the animal,
    with lower firing rates in the low-speed range (p<0.05 in the range of 0–12 cm/s; Wilcoxon
    ranksum test
  statistics:
  - about: border against other cells, speeds of 0 to 12 cm/s
    test: Wilcoxon rank-sum test
    p: 0.05
    p_relation: "<"
  criterion: >-
    Firing rate as a function of running speed for border cells and other recorded cells, compared
    in each speed bin with a two-sided Wilcoxon rank-sum test. Reproduced when border cells are
    lower at p < 0.05 in every bin from 0 to 12 cm/s; partially reproduced when they are in some of
    these bins. Open: the width of the speed bins, the smoothing of speed, and whether rates are
    (a) in Hz or (b) normalised per cell.
  depends_on:
  - fig1e-border-cell-fraction
- id: figs1-3fh-speed-uniform
  statement: >-
    The animals' running speed does not depend on the distance to the wall between 5 and 45 cm.
  source: >-
    Results, RSC cells fire near the maze perimeter at specific distances, last paragraph; Figure
    1, figure supplement 3F and 3H
  quote: >-
    the animal’s average speed was uniform across space and unrelated to the distance to any
    boundary (non-significant in the range of 5–45 cm; Wilcoxon ranksum test against overall
    median; Bonferroni-corrected α = 0.005
  statistics:
  - about: speed at each wall distance from 5 to 45 cm against the overall median
    test: Wilcoxon rank-sum test
    p: 0.005
    p_relation: ">"
    corrected: Bonferroni, alpha = 0.005
  criterion: >-
    A claim of absence, judged on the paper's test. Running speed in bins of distance to the
    closest wall, each compared with the overall median by a Wilcoxon rank-sum test at alpha =
    0.005. Reproduced when no bin between 5 and 45 cm is significant, not reproduced when one is.
    The corrected alpha implies ten tests, so 5 cm bins from 0 to 50 cm. Open: the sample, read as
    one average speed per session and bin (an "average speed").
- id: figs1-4g-novel-arena
  statement: >-
    Border cells fire at a similar rate in a novel arena and room from the start of the session
    (1.98 Hz familiar, 2.30 Hz first half novel, 1.71 Hz second half novel).
  source: >-
    Results, RSC cells fire near the maze perimeter at specific distances, last paragraph; Figure
    1, figure supplement 4D to 4G
  quote: >-
    Border cells showed activity already from the beginning of the session and did not need time
    for adaptation in a novel arena and experimental room (first-half familiar session, FR = 1.98 ±
    0.42 Hz; first-half novel session, FR = 2.30 ± 0.53 Hz, p=0.56; second half novel session, FR =
    1.71 ± 0.54 Hz, p=0.68; Wilcoxon signed-rank test; n = 14 border cells
  statistics:
  - about: first half novel against first half familiar
    test: Wilcoxon signed-rank test
    p: 0.56
    n: 14 border cells
  - about: second half novel session
    test: Wilcoxon signed-rank test
    p: 0.68
    n: 14 border cells
  criterion: >-
    A claim of absence, judged on the paper's test, two-sided Wilcoxon signed-rank tests of the
    border cells' rates in the first and the second half of the novel session, each against the
    first half of the familiar session (the only familiar rate printed). Reproduced when both have
    p of 0.05 or more, not reproduced when either has p < 0.05. The medians are reported.
- id: figs1-4ac-arena-shapes
  statement: >-
    Border cells keep firing along the walls when the arena is made hexagonal, circular or
    triangular.
  source: >-
    Results, Border cells form new firing fields nearby added walls but not objects, paragraph 1,
    last sentence; Figure 1, figure supplement 4A to 4C
  quote: >-
    Recordings performed in arenas with a hexagonal, circular, or triangular shape further
    confirmed the adaptation of firing fields of RSC border cells to the spatial layout of
    boundaries
  criterion: >-
    The paper shows example rate maps and gives no measure, count or test. Its own measure for a
    change of layout is the EMD score to a template of the new layout (Results, Border cells form
    new firing fields; Methods, RSC border cells). Reproduced when, for cells classified as border
    cells in the square arena, the score to a template with weight along the perimeter of the new
    shape is below the 1st percentile of a shuffled null (built as in fig1e-null-cutoff for that
    shape) in more than half of the cells, for each shape. That use of the measure and the majority
    rule are not in the paper, so an outcome rests on them as an assumption.

# ---------------------------------------------------------------- Figure 2: added wall and object
- id: fig2c-new-field-at-wall
  statement: >-
    Border cells fire more around a wall added inside the arena than at the same place without it
    (1.58 against 1.19 Hz).
  source: >-
    Results, Border cells form new firing fields nearby added walls but not objects, paragraph 1;
    Figure 2C
  quote: >-
    their firing rate inside a region-of-interest (ROI; 15 × 5 spatial bins) around the wall
    increased significantly in the added wall sessions (Regular: FR = 1.19 ± 0.13 Hz; Added wall:
    FR = 1.58 ± 0.21 Hz; Wilcoxon signed-rank test: z = −2.67, p=0.0076; n = 42 border cells
  statistics:
  - test: Wilcoxon signed-rank test
    statistic: z = -2.67
    p: 0.0076
    n: 42 border cells
  expected:
  - quantity: median rate in the region of interest, regular sessions
    value: 1.19
    tolerance: 0.13
    unit: Hz
  - quantity: median rate in the region of interest, added wall sessions
    value: 1.58
    tolerance: 0.21
    unit: Hz
  criterion: >-
    Border cells are classified on the regular sessions only (Methods, RSC border cells). Mean rate
    in a region of 15 x 5 spatial bins around the added wall (50 cm long, from the middle of one
    outer wall to the centre; Methods, Behavioral methods), paired per cell. Reproduced when a
    two-sided Wilcoxon signed-rank test gives p < 0.05 with the added wall higher and both medians
    are within tolerance; partially reproduced when the test holds and a median is outside. Open:
    which sessions stand for each type in the A-B-B-A' design. The readings are (a) the mean of the
    two sessions of each type, and (b) R1 against W1.
- id: fig2d-correlation-drops-with-wall
  statement: >-
    Spatial correlations of border cells fall between regular and added wall sessions (0.25)
    compared with two regular sessions (0.51), and stay high between two added wall sessions
    (0.47).
  source: >-
    Results, Border cells form new firing fields nearby added walls but not objects, paragraph 1;
    Figure 2D
  quote: >-
    This was accompanied by a sharp drop in spatial correlations between rate maps of regular
    versus added wall sessions (Reg-Reg: r = 0.51 ± 0.04, Reg-Wall: r = 0.25 ± 0.04 ... while
    correlations remained high when comparing within session types (Wall-Wall: r = 0.47 ± 0.03
  statistics:
  - about: Reg-Reg against Reg-Wall
    test: Wilcoxon signed-rank test
    statistic: z = 4.43
    p: 9.31e-6
    corrected: Bonferroni, alpha = 0.025
    n: 42 border cells
  - about: Reg-Reg against Wall-Wall
    test: Wilcoxon signed-rank test
    statistic: z = 0.63
    p: 0.53
    corrected: Bonferroni, alpha = 0.025
    n: 42 border cells
  expected:
  - quantity: median spatial correlation, regular with regular
    value: 0.51
    tolerance: 0.04
  - quantity: median spatial correlation, regular with added wall
    value: 0.25
    tolerance: 0.04
  - quantity: median spatial correlation, added wall with added wall
    value: 0.47
    tolerance: 0.03
  criterion: >-
    Correlations of spatial rate maps between sessions, per border cell, compared with two-sided
    Wilcoxon signed-rank tests at alpha = 0.025. Reproduced when Reg-Wall is lower than Reg-Reg at
    p < 0.025, Wall-Wall does not differ from Reg-Reg at that level, and the three medians are
    within tolerance; partially reproduced when the first test holds but another part does not.
    Reg-Reg is R1 with R2 and Wall-Wall is W1 with W2, the only pairs of the design. Open: the
    Reg-Wall value, read as (a) the mean over the four regular and wall pairs, or (b) R1 with W1.
- id: fig2e-boundary-emd-rises-with-wall
  statement: >-
    With a wall added, border cells' rate maps become less similar to the original boundary
    template (normalised score 1.178 and 1.223) and return to it when the wall is removed (1.016).
  source: >-
    Results, Border cells form new firing fields nearby added walls but not objects, paragraph 1;
    Figure 2E
  quote: >-
    The EMD metric furthermore showed a significant increase in dissimilarity between rate maps of
    these added wall sessions and the original boundary template (Normalized boundary EMD score:
    R1, 1.0 ± 0, W1, 1.178 ± 0.03, W2, 1.223 ± 0.03, R2, 1.016 ± 0.01
  statistics:
  - about: four sessions
    test: Friedman test
    statistic: X2(3) = 77.9
    p: 8.6e-17
    n: 42 border cells
  - about: R1 against W1
    test: post hoc Wilcoxon signed-rank test
    statistic: z = -5.35
    p: 9.0e-8
    corrected: Bonferroni, alpha = 0.017
  - about: R1 against W2
    test: post hoc Wilcoxon signed-rank test
    statistic: z = -5.58
    p: 2.37e-8
    corrected: Bonferroni, alpha = 0.017
  - about: R1 against R2
    test: post hoc Wilcoxon signed-rank test
    statistic: z = -1.27
    p: 0.20
    corrected: Bonferroni, alpha = 0.017
  expected:
  - quantity: normalised boundary EMD score, W1
    value: 1.178
    tolerance: 0.03
  - quantity: normalised boundary EMD score, W2
    value: 1.223
    tolerance: 0.03
  - quantity: normalised boundary EMD score, R2
    value: 1.016
    tolerance: 0.01
  criterion: >-
    EMD scores to the boundary template as in fig1e-null-cutoff, divided per cell by the score of
    R1 (R1 is printed as 1.0 with no spread). Reproduced when the Friedman test over the four
    sessions has p < 0.05, W1 and W2 exceed R1 by signed-rank tests at p < 0.017, R2 does not
    differ from R1 at that level, and the medians are within tolerance; partially reproduced when
    the Friedman test and both wall sessions hold but another part does not.
- id: fig2e-wall-emd-falls-with-wall
  statement: >-
    With a wall added, the rate maps become more similar to a template that includes the added wall
    (normalised score 0.918 and 0.934).
  source: >-
    Results, Border cells form new firing fields nearby added walls but not objects, paragraph 1;
    Figure 2E
  quote: >-
    the dissimilarity between the same rate maps and an ‘added wall’ template decreased
    significantly (Normalized wall EMD score: R1, 1.0 ± 0, W1, 0.918 ± 0.02, W2, 0.934 ± 0.03, R2,
    1.057 ± 0.02
  statistics:
  - about: four sessions
    test: Friedman test
    statistic: X2(3) = 33.7
    p: 2.3e-7
    n: 42 border cells
  - about: R1 against W1
    test: post hoc Wilcoxon signed-rank test
    statistic: z = -3.89
    p: 9.8e-5
    corrected: Bonferroni, alpha = 0.017
  - about: R1 against W2
    test: post hoc Wilcoxon signed-rank test
    statistic: z = 2.59
    p: 0.0095
    corrected: Bonferroni, alpha = 0.017
  - about: R1 against R2
    test: post hoc Wilcoxon signed-rank test
    statistic: z = -2.22
    p: 0.027
    corrected: Bonferroni, alpha = 0.017
  expected:
  - quantity: normalised added-wall EMD score, W1
    value: 0.918
    tolerance: 0.02
  - quantity: normalised added-wall EMD score, W2
    value: 0.934
    tolerance: 0.03
  - quantity: normalised added-wall EMD score, R2
    value: 1.057
    tolerance: 0.02
  criterion: >-
    As in fig2e-boundary-emd-rises-with-wall, with a template that has additional weight at the
    place of the added wall (Methods, RSC border cells). Reproduced when the Friedman test has p <
    0.05, W1 and W2 are below R1 by signed-rank tests at p < 0.017, and the medians are within
    tolerance; partially reproduced when the tests hold and a median is outside, or when only one
    wall session is below R1. Open: the weight and width given to the wall in the template. The
    readings are (a) a line of bins with the value 1, like the outer ring, before smoothing; and
    (b) the bins next to the wall on both sides with the value 1.
- id: fig2h-no-field-at-object
  statement: >-
    Border cells do not fire more around an added object (1.42 Hz with it, 1.39 Hz without, p =
    0.53).
  source: >-
    Results, Border cells form new firing fields nearby added walls but not objects, paragraph 2;
    Figure 2H
  quote: >-
    did not fire whenever objects were inside their receptive field (Circular ROI, eight bins in
    diameter; Regular: FR = 1.39 ± 0.26 Hz; Added object: FR = 1.42 ± 0.21 Hz; Wilcoxon signed-rank
    test: z = −0.63, p=0.53; n = 23 border cells
  statistics:
  - test: Wilcoxon signed-rank test
    statistic: z = -0.63
    p: 0.53
    n: 23 border cells
  criterion: >-
    A claim of absence, judged on the paper's test, a two-sided Wilcoxon signed-rank test of the
    border cells' rate in a circular region eight bins in diameter around the object, regular
    against object sessions. Reproduced when p is 0.05 or more, not reproduced when p < 0.05. The
    medians are given beside the paper's. The paper does not say whether the two sessions of each
    type are averaged; their mean is the main analysis, as the text compares session types, and R1
    against O1 is shown as a variant.
- id: fig2j-boundary-emd-rises-with-object
  statement: >-
    An added object makes the rate maps less similar to the boundary template (normalised score
    1.097 and 1.079), and this reverses when it is removed (1.024).
  source: >-
    Results, Border cells form new firing fields nearby added walls but not objects, paragraph 2;
    Figure 2J
  quote: >-
    EMD analyses however showed a significant increase in dissimilarity to the boundary template in
    the object sessions (Normalized boundary EMD score: R1, 1.0 ± 0, O1, 1.097 ± 0.031, O2, 1.079 ±
    0.028, R2, 1.024 ± 0.021
  statistics:
  - about: four sessions
    test: Friedman test
    statistic: X2(3) = 14.7
    p: 0.002
    n: 23 border cells
  - about: R1 against O1
    test: post hoc Wilcoxon signed-rank test
    statistic: z = -2.74
    p: 0.006
    corrected: Bonferroni, alpha = 0.017
  - about: R1 against O2
    test: post hoc Wilcoxon signed-rank test
    statistic: z = -2.62
    p: 0.009
    corrected: Bonferroni, alpha = 0.017
  - about: R1 against R2
    test: post hoc Wilcoxon signed-rank test
    statistic: z = -1.00
    p: 0.32
    corrected: Bonferroni, alpha = 0.017
  expected:
  - quantity: normalised boundary EMD score, O1
    value: 1.097
    tolerance: 0.031
  - quantity: normalised boundary EMD score, O2
    value: 1.079
    tolerance: 0.028
  - quantity: normalised boundary EMD score, R2
    value: 1.024
    tolerance: 0.021
  criterion: >-
    Scores to the boundary template as in fig1e-null-cutoff, divided per cell by R1. Reproduced
    when the Friedman test has p < 0.05, O1 and O2 exceed R1 by signed-rank tests at p < 0.017, R2
    does not differ from R1 at that level, and the medians are within tolerance; partially
    reproduced when the Friedman test and both object sessions hold but another part does not.
- id: fig2j-object-emd-unchanged
  statement: >-
    The rate maps do not become more similar to a template with the object (normalised score 1.026,
    0.995 and 0.990; Friedman p = 0.51).
  source: >-
    Results, Border cells form new firing fields nearby added walls but not objects, paragraph 2;
    Figure 2J
  quote: >-
    fitting an ‘object’ template did not lead to a decrease in dissimilarity during object sessions
    (Normalized object EMD score: R1, 1.0 ± 0, O1, 1.026 ± 0.026, O2, 0.995 ± 0.029, R2, 0.990 ±
    0.025; Friedman test: X 2 (3)=2.32, p=0.51
  statistics:
  - test: Friedman test
    statistic: X2(3) = 2.32
    p: 0.51
    n: 23 border cells
  criterion: >-
    A claim of absence, judged on the paper's test, a Friedman test over the four sessions of the
    scores to a template with additional weight at the place of the object (Methods, RSC border
    cells), divided per cell by R1. Reproduced when p is 0.05 or more, not reproduced when p <
    0.05. The weight of the object in the template is not given; the value 1 in the bins the object
    covers (10 cm in diameter), like the outer ring, is the reading the Methods support.
- id: fig2i-correlation-kept-with-object
  statement: >-
    Spatial correlations do not drop between regular and object sessions, either in the outer rows
    of the map (0.45 against 0.36) or in the inner area around the object (0.33 against 0.29).
  source: >-
    Results, Border cells form new firing fields nearby added walls but not objects, paragraph 2;
    Figure 2I
  quote: >-
    The maintenance of original firing fields was further confirmed by spatial correlations across
    session types that did not drop when comparing rate maps between regular and object sessions,
    neither for the outer rows of pixels adjacent to the walls ... nor the inner area surrounding
    the object
  statistics:
  - about: outer rows, Reg-Reg against Object-Object
    test: Wilcoxon signed-rank test
    statistic: z = -0.88
    p: 0.38
    corrected: Bonferroni, alpha = 0.017
    n: 23 border cells
  - about: outer rows, Reg-Object against Reg-Reg
    test: Wilcoxon signed-rank test
    statistic: z = -1.28
    p: 0.20
    corrected: Bonferroni, alpha = 0.017
    n: 23 border cells
  - about: outer rows, Reg-Object, second comparison (printed as "comparing with R-O")
    test: Wilcoxon signed-rank test
    statistic: z = 1.16
    p: 0.25
    corrected: Bonferroni, alpha = 0.017
    n: 23 border cells
  - about: inner area, Reg-Reg against Object-Object
    test: Wilcoxon signed-rank test
    statistic: z = -1.58
    p: 0.11
    corrected: Bonferroni, alpha = 0.017
    n: 23 border cells
  - about: inner area, Reg-Object against Reg-Reg
    test: Wilcoxon signed-rank test
    statistic: z = -0.49
    p: 0.63
    corrected: Bonferroni, alpha = 0.017
    n: 23 border cells
  - about: inner area, Reg-Object, second comparison (printed as "comparing with R-O")
    test: Wilcoxon signed-rank test
    statistic: z = 1.16
    p: 0.25
    corrected: Bonferroni, alpha = 0.017
    n: 23 border cells
  criterion: >-
    A claim of absence, judged on the paper's test. The rate map is split into an outer ring of four
    rows and the remaining inner area (Figure 2I legend), and correlations between sessions are
    computed in each. Two-sided Wilcoxon signed-rank tests at alpha = 0.017 compare Reg-Reg,
    Reg-Object and Object-Object. Reproduced when no comparison in either area is significant, not
    reproduced when one is. The second comparison of Reg-Object is printed as "comparing with
    R-O", taken here to mean Object-Object, the only pair left. Reg-Object is the mean over the
    regular and object pairs; R1 with O1 is shown as a variant, as the paper does not say.

# ---------------------------------------------------------------- Figure 3: darkness, drop edge, whiskers
- id: fig3d-emd-unchanged-in-dark
  statement: >-
    Border cells keep their EMD scores in darkness (0.183, 0.185, 0.177 and 0.182 over the four
    sessions; Friedman p = 0.75).
  source: >-
    Results, Border cells retain their tuning in darkness and are not driven directly by whisker
    sensation, paragraph 1; Figure 3D
  quote: >-
    observed no significant changes in EMD dissimilarity scores across the sessions (Boundary EMD
    score: R1, 0.183 ± 0.001, D1, 0.185 ± 0.003, D2, 0.177 ± 0.003, R2, 0.182 ± 0.002; Friedman
    test: X 2 (3)=1.23, p=0.75; n = 21 border cells
  statistics:
  - test: Friedman test
    statistic: X2(3) = 1.23
    p: 0.75
    n: 21 border cells
  criterion: >-
    A claim of absence, judged on the paper's test, a Friedman test over the four sessions (R1, D1,
    D2, R2) of the border cells' EMD scores to the boundary template (as in fig1e-null-cutoff).
    Reproduced when p is 0.05 or more, not reproduced when p < 0.05. The medians are given beside
    the paper's.
- id: fig3c-correlation-kept-in-dark
  statement: >-
    Spatial correlations of border cells do not change between light and dark sessions (Reg-Reg
    0.42, Reg-Dark 0.38, Dark-Dark 0.42).
  source: >-
    Results, Border cells retain their tuning in darkness and are not driven directly by whisker
    sensation, paragraph 1; Figure 3C
  quote: >-
    There were also no changes across spatial correlations between different session types (Reg-Reg:
    r = 0.42 ± 0.03, Reg-Dark: r = 0.38 ± 0.03; Wilcoxon signed-rank test z = 0.61, p=0.54;
    Dark-Dark: r = 0.42 ± 0.05, Wilcoxon signed-rank test with Reg-Reg correlation, z = 1.20,
    p=0.23
  statistics:
  - about: Reg-Reg against Reg-Dark
    test: Wilcoxon signed-rank test
    statistic: z = 0.61
    p: 0.54
    corrected: Bonferroni, alpha = 0.025
    n: 21 border cells
  - about: Reg-Reg against Dark-Dark
    test: Wilcoxon signed-rank test
    statistic: z = 1.20
    p: 0.23
    corrected: Bonferroni, alpha = 0.025
    n: 21 border cells
  criterion: >-
    A claim of absence, judged on the paper's test, two-sided Wilcoxon signed-rank tests at alpha =
    0.025 of Reg-Dark and of Dark-Dark against Reg-Reg. Reproduced when neither is significant, not
    reproduced when one is. Reg-Dark is the mean over the regular and dark pairs; R1 with D1 is
    shown as a variant, as the paper does not say which pairs it used.
- id: fig3g-majority-unaffected-by-drop-edge
  statement: >-
    With the walls removed and only a drop edge left, 17 of 25 border cells keep their EMD scores
    (0.183, 0.186 and 0.183; Friedman p = 0.10).
  source: >-
    Results, Border cells retain their tuning in darkness and are not driven directly by whisker
    sensation, paragraph 2; Figure 3G
  quote: >-
    The EMD scores showed that the majority of border cells were unaffected by the wall removal,
    with no significant changes in the drop-edge session (Unaffected cells: boundary EMD score: R1,
    0.183 ± 0.002, Drop, 0.186 ± 0.003, R2, 0.183 ± 0.001; Friedman test: X 2 (2)=4.59, p=0.10; n =
    17 border cells
  statistics:
  - about: unaffected cells, three sessions
    test: Friedman test
    statistic: X2(2) = 4.59
    p: 0.10
    n: 17 border cells
  expected:
  - quantity: border cells unaffected by the removal of the walls (17 of 25)
    value: 68
    tolerance: 6.8
    unit: percent
  criterion: >-
    A cell is affected when its EMD score rises in the drop-edge session by more than the 95th
    percentile of a null distribution of change, computed from the differences between the first
    and last regular sessions (Results, same paragraph); the others are unaffected. Reproduced when
    the percentage of unaffected cells is within tolerance and the Friedman test over R1, Drop and
    R2 on these cells has p of 0.05 or more; partially reproduced when more than half of the cells
    are unaffected but the percentage is outside tolerance or the Friedman test is significant.
    Open: the null of change. The readings are (a) the R2 minus R1 differences of the 25 border
    cells; (b) those of all cells recorded in these sessions; (c) those of all RSC border cells.
    The sign of the difference (signed or absolute) is open too. The rise in the drop-edge session
    is taken from R1, the comparison the paper tests.
- id: fig3g-subset-affected-by-drop-edge
  statement: >-
    In the other 8 of 25 border cells the EMD score rises when the walls are removed (0.169 to
    0.202) and returns when they are put back (0.175).
  source: >-
    Results, Border cells retain their tuning in darkness and are not driven directly by whisker
    sensation, paragraph 2; Figure 3G
  quote: >-
    a subset of cells had disrupted firing nearby the boundary edges (n = 8/25 affected cells ...
    boundary EMD score: R1, 0.169 ± 0.008, Drop, 0.202 ± 0.004, R2, 0.175 ± 0.006; Friedman test: X
    2 (2)=11.0, p=0.004
  statistics:
  - about: affected cells, three sessions
    test: Friedman test
    statistic: X2(2) = 11.0
    p: 0.004
    n: 8 border cells
  - about: R1 against Drop
    test: post hoc Wilcoxon signed-rank test
    statistic: z = -2.95
    p: 0.003
    corrected: Bonferroni, alpha = 0.025
  - about: R1 against R2
    test: post hoc Wilcoxon signed-rank test
    statistic: z = 0
    p: 1.0
    corrected: Bonferroni, alpha = 0.025
  expected:
  - quantity: EMD score of affected cells, R1
    value: 0.169
    tolerance: 0.008
  - quantity: EMD score of affected cells, drop edge
    value: 0.202
    tolerance: 0.004
  - quantity: EMD score of affected cells, R2
    value: 0.175
    tolerance: 0.006
  criterion: >-
    Affected cells as in fig3g-majority-unaffected-by-drop-edge, with its readings. Reproduced when
    the Friedman test has p < 0.05, Drop exceeds R1 by a signed-rank test at p < 0.025, R2 does not
    differ from R1 at that level, and the medians are within tolerance; partially reproduced when
    the tests hold and a median is outside. The rise of these cells follows in part from how they
    are chosen, so the return in R2 is the informative part. The printed z of -2.95 cannot come
    from a signed-rank test on 8 cells, whose largest |z| is 2.52 (exact p 0.008), so the
    statistic itself is not to be matched.
  depends_on:
  - fig3g-majority-unaffected-by-drop-edge
- id: fig3h-correlations-drop-edge
  statement: >-
    Spatial correlations between regular and drop-edge sessions stay high in the unaffected cells
    (0.45 against 0.50 between regular sessions) and fall in the affected cells (0.14 against
    0.57).
  source: >-
    Results, Border cells retain their tuning in darkness and are not driven directly by whisker
    sensation, paragraph 2; Figure 3H
  quote: >-
    Unaffected cells: Reg-Reg, r = 0.50 ± 0.04, Reg-Drop, r = 0.45 ± 0.04; Wilcoxon signed-rank
    test: z = 1.21, p=0.23; Affected cells: Reg-Reg, r = 0.57 ± 0.05, Reg-Drop, r = 0.14 ± 0.07;
    Wilcoxon signed-rank test: p=0.008
  statistics:
  - about: unaffected cells, Reg-Reg against Reg-Drop
    test: Wilcoxon signed-rank test
    statistic: z = 1.21
    p: 0.23
    n: 17 border cells
  - about: affected cells, Reg-Reg against Reg-Drop
    test: Wilcoxon signed-rank test
    p: 0.008
    n: 8 border cells
  expected:
  - quantity: spatial correlation, unaffected cells, regular with regular
    value: 0.50
    tolerance: 0.04
  - quantity: spatial correlation, unaffected cells, regular with drop edge
    value: 0.45
    tolerance: 0.04
  - quantity: spatial correlation, affected cells, regular with regular
    value: 0.57
    tolerance: 0.05
  - quantity: spatial correlation, affected cells, regular with drop edge
    value: 0.14
    tolerance: 0.07
  criterion: >-
    Two-sided Wilcoxon signed-rank tests of Reg-Drop against Reg-Reg in each group. Reproduced when
    the affected cells fall at p < 0.05, the unaffected cells do not differ at that level, and the
    medians are within tolerance; partially reproduced when the affected cells fall but another
    part does not hold. Open: Reg-Drop is read as (a) the mean of R1 with Drop and R2 with Drop, or
    (b) R1 with Drop.
  depends_on:
  - fig3g-majority-unaffected-by-drop-edge
- id: figs3-1b-whisker-trimming-proportion
  statement: >-
    Trimming the whiskers does not change the proportion of RSC border cells (29 of 276 before, 23
    of 285 after, p = 0.32).
  source: >-
    Results, Border cells retain their tuning in darkness and are not driven directly by whisker
    sensation, paragraph 3; Figure 3, figure supplement 1B
  quote: >-
    We did not observe a significant change in the proportion of border cells in RSC after the
    trimming of whiskers (intact whiskers: 29/276 cells classified as border cells, boundary EMD
    score = 0.183 ± 0.002; trimmed whiskers: 23/285 cells classified as border cells, boundary EMD
    score = 0.186 ± 0.005; change in proportion of border cells: z = 1.00, p=0.32, binomial test
  statistics:
  - test: binomial test
    statistic: z = 1.00
    p: 0.32
    n: 276 cells before and 285 after trimming
  criterion: >-
    A claim of absence, judged on the paper's test. Border cells are classified in the session
    before and in the session after trimming (EMD below the 1st percentile of the null and at least
    0.5 Hz), and the two proportions are compared. The paper calls the test binomial and prints a
    z; a two-sided z test for two proportions on the printed counts gives z of about 1.0, so it is
    that test. Reproduced when p is 0.05 or more, not reproduced when p < 0.05.
- id: figs3-1c-whisker-trimming-rate
  statement: >-
    Trimming the whiskers does not change the firing rate of RSC border cells (1.58 Hz before, 1.16
    Hz after, p = 0.30).
  source: >-
    Results, Border cells retain their tuning in darkness and are not driven directly by whisker
    sensation, paragraph 3; Figure 3, figure supplement 1C
  quote: >-
    nor did we see a change in the overall firing rates (before: FR = 1.58 ± 0.38; after: FR = 1.16
    ± 0.47; Wilcoxon signed-rank test: z = 1.04, p=0.30
  statistics:
  - test: Wilcoxon signed-rank test
    statistic: z = 1.04
    p: 0.30
  criterion: >-
    A claim of absence, judged on the paper's test, a two-sided Wilcoxon signed-rank test of the
    border cells' firing rates before against after trimming. Reproduced when p is 0.05 or more,
    not reproduced when p < 0.05. The paper does not say which cells are paired. The main analysis
    takes cells that are border cells in either session (49 cells are named for the same experiment
    in Results, RSC cells have biased directional tuning, paragraph 2); those that are border cells
    before trimming are a variant.
- id: figs3-1g-s1-border-cells
  statement: >-
    23 of 173 cells in the barrel field of the somatosensory cortex meet the border cell criteria.
  source: >-
    Results, Border cells retain their tuning in darkness and are not driven directly by whisker
    sensation, paragraph 3; Figure 3, figure supplement 1G
  quote: >-
    we were able to identify a subpopulation of cells that fired nearby boundaries in the
    somatosensory cortex (n = 23/173 cells classified as border cells using the same criteria
  expected:
  - quantity: S1 barrel field cells classified as border cells (23 of 173)
    value: 13.3
    tolerance: 1.33
    unit: percent
  criterion: >-
    The criteria of fig1e-border-cell-fraction applied to the S1 cells in the regular sessions.
    Reproduced when the percentage is within tolerance. Open: whether the EMD cut-off is (a) the
    printed 0.191 or (b) the 1st percentile of a null made from the S1 cells.
- id: figs3-1h-s1-fires-at-objects
  statement: >-
    Unlike RSC border cells, S1 border cells fire at added objects. Their scores rise for the
    boundary template (1.067 and 1.084) and fall for the object template (0.977 and 0.967).
  source: >-
    Results, Border cells retain their tuning in darkness and are not driven directly by whisker
    sensation, paragraph 3; Figure 3, figure supplement 1H
  quote: >-
    S1bf neurons fired consistently near added objects when introduced into the arena, highlighting
    the selective tuning of RSC border cells to boundaries but not objects (Normalized boundary EMD
    score: R1, 1.0 ± 0, O1, 1.067 ± 0.01, O2, 1.084 ± 0.01, R2, 0.971 ± 0.01 ... Normalized object
    EMD score: R1, 1.0 ± 0 O1, 0.977 ± 0.005, O2, 0.967 ± 0.005, R2, 1.015 ± 0.004
  statistics:
  - about: boundary template, four sessions
    test: Friedman test
    statistic: X2(3) = 47.1
    p: 3.3e-10
    n: 23 S1 border cells
  - about: boundary template, R1 against O1
    test: post hoc Wilcoxon signed-rank test
    statistic: z = -3.65
    p: 2.6e-4
    corrected: Bonferroni, alpha = 0.017
  - about: boundary template, R1 against O2
    test: post hoc Wilcoxon signed-rank test
    statistic: z = -3.89
    p: 9.9e-5
    corrected: Bonferroni, alpha = 0.017
  - about: boundary template, R1 against R2
    test: post hoc Wilcoxon signed-rank test
    statistic: z = 2.95
    p: 0.003
    corrected: Bonferroni, alpha = 0.017
  - about: object template, four sessions
    test: Friedman test
    statistic: X2(3) = 47.5
    p: 2.7e-10
    n: 23 S1 border cells
  - about: object template, R1 against O1
    test: post hoc Wilcoxon signed-rank test
    statistic: z = 3.50
    p: 4.7e-4
    corrected: Bonferroni, alpha = 0.017
  - about: object template, R1 against O2
    test: post hoc Wilcoxon signed-rank test
    statistic: z = 3.80
    p: 1.4e-4
    corrected: Bonferroni, alpha = 0.017
  - about: object template, R1 against R2
    test: post hoc Wilcoxon signed-rank test
    statistic: z = -3.16
    p: 0.002
    corrected: Bonferroni, alpha = 0.017
  expected:
  - quantity: normalised boundary EMD score, O1
    value: 1.067
    tolerance: 0.01
  - quantity: normalised boundary EMD score, O2
    value: 1.084
    tolerance: 0.01
  - quantity: normalised object EMD score, O1
    value: 0.977
    tolerance: 0.005
  - quantity: normalised object EMD score, O2
    value: 0.967
    tolerance: 0.005
  criterion: >-
    Scores and templates as in fig2j-boundary-emd-rises-with-object and fig2j-object-emd-unchanged.
    Reproduced when, for both templates, the Friedman test has p < 0.05 and O1 and O2 differ from
    R1 at p < 0.017 (higher for the boundary template, lower for the object template), and the
    medians are within tolerance; partially reproduced when the tests hold and a median is
    outside, or when only one template behaves so.
  depends_on:
  - figs3-1g-s1-border-cells

# ---------------------------------------------------------------- Figure 4: egocentric tuning
- id: figs4-1a-egocentric-fraction
  statement: >-
    190 of the 485 border cells (39.2%) are significantly tuned to the egocentric direction of the
    wall.
  source: >-
    Results, Egocentric border cells are invariant following the rotations of allocentric place and
    head-direction cells, paragraph 2; Figure 4, figure supplement 1A and 1B
  quote: >-
    190 out of 485 neurons (39.2%) had significant egocentric directional tuning, with mean vector
    lengths above the 95th percentile of a spike-shuffled distribution in all regular sessions
  expected:
  - quantity: border cells with egocentric directional tuning
    value: 39.2
    tolerance: 3.92
    unit: percent
  criterion: >-
    Methods, Border rate maps. The angle of the closest wall relative to the animal's heading at
    each spike, with the animal within 20 cm of a wall, gives a mean vector length (MVL). A cell is
    tuned when its MVL exceeds the 95th percentile of 1000 shuffles with randomly time-shifted
    spikes, in all regular sessions. Reproduced when the percentage of border cells that are tuned
    is within tolerance.
  depends_on:
  - fig1e-border-cell-fraction
- id: figs4-1a-tuned-cells-with-distance
  statement: >-
    Only 190 of the 666 RSC cells with egocentric direction tuning (28.5%) are also border cells by
    the EMD score.
  source: >-
    Results, Egocentric border cells are invariant following the rotations of allocentric place and
    head-direction cells, paragraph 2; Figure 4, figure supplement 1A
  quote: >-
    Conversely, only 190 out of 666 directionally-tuned cells (28.5%) had additional
    boundary-distance tuning
  expected:
  - quantity: directionally tuned cells that are border cells
    value: 28.5
    tolerance: 2.85
    unit: percent
  - quantity: RSC cells with egocentric directional tuning
    value: 666
    tolerance: 66.6
    unit: cells
  criterion: >-
    Directional tuning as in figs4-1a-egocentric-fraction, over all recorded RSC cells. Reproduced
    when the percentage and the count are within tolerance; partially reproduced when the
    percentage is and the count is not. Open: whether the 666 cells must also fire at 0.5 Hz or
    more. The readings are (a) no rate criterion, as the Methods state none for this tuning, and
    (b) the 0.5 Hz criterion of border cells.
  depends_on:
  - fig1e-border-cell-fraction
- id: fig4g-head-direction-cells-rotate
  statement: >-
    Head-direction cells in RSC shift their tuning when the set-up and its cue lights are rotated
    by 90 degrees (median shift 62.9 degrees), although less than the full rotation.
  source: >-
    Results, Egocentric border cells are invariant following the rotations of allocentric place and
    head-direction cells, paragraph 3; Figure 4G
  quote: >-
    all allocentric head-direction (HD) cells rotated their tuning curves accordingly, although not
    a full 90° (A-A’: median shift = 2.6°, z = 1.23, p=0.23; B1-B2: median shift = 0.8°, z = 0.61,
    p=0.54; A-B1: median shift = 62.9°
  statistics:
  - about: shift from A to A'
    test: Wilcoxon signed-rank test
    statistic: z = 1.23
    p: 0.23
    corrected: Bonferroni, alpha = 0.013
    n: 28 head-direction cells
  - about: shift from B1 to B2
    test: Wilcoxon signed-rank test
    statistic: z = 0.61
    p: 0.54
    corrected: Bonferroni, alpha = 0.013
    n: 28 head-direction cells
  - about: shift from A to B1
    test: Wilcoxon signed-rank test
    statistic: z = 4.62
    p: 3.8e-6
    corrected: Bonferroni, alpha = 0.013
    n: 28 head-direction cells
  - about: shift from A to B1 rotated back
    test: Wilcoxon signed-rank test
    statistic: z = -3.07
    p: 0.002
    corrected: Bonferroni, alpha = 0.013
    n: 28 head-direction cells
  expected:
  - quantity: median shift of head-direction cells, A to B1
    value: 62.9
    tolerance: 6.29
    unit: degrees
  - quantity: median shift of head-direction cells, A to B1 rotated back
    value: -27.3
    tolerance: 2.73
    unit: degrees
  criterion: >-
    Head-direction cells have an MVL above the 95th percentile of 1000 shuffles with time-shifted
    spikes; their preferred direction is the circular mean of head direction at spike times
    (Methods, Head-direction cells). The shift is the change of preferred direction between
    sessions, tested against zero with a two-sided Wilcoxon signed-rank test at alpha = 0.013.
    Reproduced when A to B1 differs from zero, A to A' and B1 to B2 do not, and the two medians are
    within tolerance; partially reproduced when the tests hold and a median is outside, or when A
    to B1 shifts but another session pair does too. Shifts are positive in the direction of the
    rotation of the set-up (clockwise). Open: in which sessions a cell must pass, read as (a) all
    regular sessions, the rule for the paper's other tuned cells, or (b) session A.
- id: fig4g-border-cells-keep-direction
  statement: >-
    Border cells keep their egocentric preferred direction when the set-up is rotated (median shift
    0 degrees between A and B1).
  source: >-
    Results, Egocentric border cells are invariant following the rotations of allocentric place and
    head-direction cells, paragraph 3; Figure 4E to 4G
  quote: >-
    The preferred direction of all border cells that had significant directional tuning, in
    contrast, remained unchanged (two representative cells in Figure 4E,F ; A-A’: median shift =
    0°, z = 0.14, p=0.89; B1-B2: median shift = 0°, z = −1.21, p=0.22; A-B1: median shift = 0°, z =
    2.42, p=0.015; A-B1 rotated: median shift = −68°
  statistics:
  - about: shift from A to A'
    test: Wilcoxon signed-rank test
    statistic: z = 0.14
    p: 0.89
    corrected: Bonferroni, alpha = 0.013
    n: 31 directionally tuned border cells
  - about: shift from B1 to B2
    test: Wilcoxon signed-rank test
    statistic: z = -1.21
    p: 0.22
    corrected: Bonferroni, alpha = 0.013
    n: 31 directionally tuned border cells
  - about: shift from A to B1
    test: Wilcoxon signed-rank test
    statistic: z = 2.42
    p: 0.015
    corrected: Bonferroni, alpha = 0.013
    n: 31 directionally tuned border cells
  - about: shift from A to B1 rotated back
    test: Wilcoxon signed-rank test
    statistic: z = -3.74
    p: 1.8e-4
    corrected: Bonferroni, alpha = 0.013
    n: 31 directionally tuned border cells
  criterion: >-
    A claim of absence, judged on the paper's test. For border cells with egocentric tuning (as in
    figs4-1a-egocentric-fraction), the shift of the preferred direction, the angle of the bin of
    maximal rate in the boundary rate map (20 degree bins; Methods, Border rate maps), from A to
    B1, tested against zero with a two-sided Wilcoxon signed-rank test at alpha = 0.013. Reproduced
    when it is not significant, not reproduced when it is. The printed p of 0.015 lies just above
    that alpha, so the median shift and the shifts of the other session pairs are given either
    way, with the comparison after rotating B1 back (paper, -68 degrees).
- id: fig4h-spatial-cells-rotate
  statement: >-
    RSC cells with stable spatial firing that are not border cells rotate with the set-up. Their
    maps correlate less between A and B (0.48) than between A and A' (0.63), and as well once B is
    rotated back (0.70).
  source: >-
    Results, Egocentric border cells are invariant following the rotations of allocentric place and
    head-direction cells, paragraph 3; Figure 4H
  quote: >-
    rotated along with head-direction cells in RSC (two example cells in Figure 4H ; spatial
    correlations: A-A’, r = 0.63 ± 0.018, A-B, r = 0.48 ± 0.058, Wilcoxon signed-rank test: z =
    3.52, p=4.4 × 10 −4 ; A-B rotated, r = 0.70 ± 0.033, Wilcoxon signed-rank test: z = −1.07,
    p=0.29; n = 32/384 spatially stable cells
  statistics:
  - about: A-A' against A-B
    test: Wilcoxon signed-rank test
    statistic: z = 3.52
    p: 4.4e-4
    n: 32 spatially stable cells
  - about: A-A' against A-B rotated back
    test: Wilcoxon signed-rank test
    statistic: z = -1.07
    p: 0.29
    n: 32 spatially stable cells
  expected:
  - quantity: spatial correlation, A with A'
    value: 0.63
    tolerance: 0.018
  - quantity: spatial correlation, A with B
    value: 0.48
    tolerance: 0.058
  - quantity: spatial correlation, A with B rotated back
    value: 0.70
    tolerance: 0.033
  - quantity: spatially stable cells among the cells recorded (32 of 384)
    value: 8.3
    tolerance: 0.83
    unit: percent
  criterion: >-
    Spatially stable cells have a spatial correlation (A with A') above the 99th percentile of a
    distribution made with time-shifted spikes and are not border cells (Results, same paragraph;
    Figure 4H legend). B is rotated by 90 degrees opposite to the physical rotation. Reproduced
    when A-B is below A-A' at p < 0.05 by a two-sided Wilcoxon signed-rank test, A-B rotated does
    not differ from A-A' at that level, and the medians and the percentage are within tolerance;
    partially reproduced when the tests hold and a number is outside. Open: "A-B" is read as (a) A
    with B1, as for the head-direction cells, or (b) the mean of A with B1 and A with B2; and the
    null is (c) one per cell or (d) pooled over cells.
- id: fig4j-distance-tuning
  statement: >-
    Most RSC border cells prefer distances very near the wall, with a main peak at 5 cm, and some
    have fields up to 20 cm away.
  source: >-
    Results, RSC cells have biased directional tuning to boundaries in the contralateral side of
    the recorded hemisphere, paragraph 1; Figure 4J
  quote: >-
    Across the population, cells were tuned predominantly to the very near proximity (main peak at
    5 cm; Figure 4J ), although some cells had fields at extended distances up to 20 cm away from
    the wall
  expected:
  # The boundary rate map has 4 cm distance bins, so a peak cannot be placed more finely.
  - quantity: main peak of the distribution of preferred distances
    value: 5
    tolerance: 4
    unit: cm
  criterion: >-
    Preferred distance is the distance of the bin of maximal rate in the boundary rate map (4 cm by
    20 degree bins, smoothed with a Gaussian of one bin; Methods, Border rate maps). Reproduced
    when the peak of the distribution over all border cells is within tolerance, more than half of
    the cells prefer 10 cm or less, and some prefer 10 to 20 cm; partially reproduced when only the
    peak is within tolerance. "Predominantly" is read as more than half; the 10 cm bound is half
    the 20 cm the paper gives as the extent, and the full distribution is shown so that another
    bound can be read off it.
  depends_on:
  - fig1e-border-cell-fraction
- id: figs4-1c-template-range
  statement: >-
    The boundary template classifies simulated cells as border cells when they fire up to 18 cm
    from the wall.
  source: >-
    Results, RSC cells have biased directional tuning to boundaries in the contralateral side of
    the recorded hemisphere, paragraph 1; Figure 4, figure supplement 1C
  quote: >-
    we simulated a set of synthetic neurons that fire at specific wall distances using all
    behavioral data, and found that our boundary template was able to classify cells with firing
    fields up to 18 cm away from the walls
  expected:
  - quantity: largest simulated firing distance classified as a border cell
    value: 18
    tolerance: 2
    unit: cm
  criterion: >-
    Synthetic spikes are placed at set distances from the wall, in steps of 2 cm, on the recorded
    trajectories of all sessions, and the EMD score of each map is computed (Figure 4, figure
    supplement 1C legend). Reproduced when the largest distance at which the mean score is below
    0.191 is within tolerance, which is one step of the simulation. Open: the number of spikes and
    the width of the simulated field. The readings are (a) spikes at every sample within one step
    (2 cm) of the set distance, and (b) spikes drawn from a Gaussian of one 4 cm bin around it.
- id: figs4-1d-far-templates
  statement: >-
    Templates with fields further from the wall add few border cells, so most RSC border cells are
    tuned to distances close to the wall.
  source: >-
    Results, RSC cells have biased directional tuning to boundaries in the contralateral side of
    the recorded hemisphere, paragraph 1; Figure 4, figure supplement 1D
  quote: >-
    cell classification using new templates with fields at increasing distances did not yield a
    substantial new number of cells
  criterion: >-
    Cells are classified with templates whose ring lies at increasing distances from the wall
    (Figure 4, figure supplement 1D legend; its template 3 reaches 12 cm, so consecutive templates
    are taken one 4 cm bin apart). Reproduced when the templates beyond the original add fewer
    cells than the original template finds and the cells the templates up to 12 cm find include
    more than half of the original border cells. Open: the subset of data used, the number of
    templates and the cut-off for each, read as (a) 0.191 for all or (b) the 1st percentile of a
    null for each template. "Substantial" and "most" have no number in the text, so the bounds are
    a reading.
- id: fig4i-hemispheric-bias
  statement: >-
    The preferred wall directions of border cells are biased by hemisphere towards the
    contralateral side (mean -114 degrees in the left hemisphere, 41 degrees in the right).
  source: >-
    Results, RSC cells have biased directional tuning to boundaries in the contralateral side of
    the recorded hemisphere, paragraph 2; Figure 4I
  quote: >-
    we observed a disproportionately biased distribution of preferred directions, dependent on the
    hemisphere where cells were recorded (Left hemisphere: mean direction = −114°, z = 3.16,
    p=0.041; n = 41 directionally-tuned border cells; Right hemisphere: mean direction = 41°, z =
    38.8, p=9.1 × 10 −19 ; n = 149 directionally-tuned border cells; Rayleigh test; comparing both
    distributions: two-sample Kuiper test, k = 3.1 × 10 3 , p=0.001 ... The majority of border
    cells were tuned to the contralateral side of the recorded hemisphere
  statistics:
  - about: left hemisphere
    test: Rayleigh test
    statistic: z = 3.16
    p: 0.041
    n: 41 directionally tuned border cells
  - about: right hemisphere
    test: Rayleigh test
    statistic: z = 38.8
    p: 9.1e-19
    n: 149 directionally tuned border cells
  - about: left against right hemisphere
    test: two-sample Kuiper test
    statistic: k = 3.1 x 10^3
    p: 0.001
  expected:
  # 10% of an angle depends on where zero is put. The tolerance is one angle bin of the boundary
  # rate map (20 degrees; Methods, Border rate maps).
  - quantity: mean preferred direction, left hemisphere
    value: -114
    tolerance: 20
    unit: degrees
  - quantity: mean preferred direction, right hemisphere
    value: 41
    tolerance: 20
    unit: degrees
  criterion: >-
    Preferred direction is the angle of the bin of maximal rate in the boundary rate map (Methods,
    Border rate maps), for border cells with egocentric tuning, by hemisphere. Reproduced when each
    hemisphere's distribution is non-uniform by a Rayleigh test at p < 0.05, the two differ by a
    two-sample Kuiper test at p < 0.05, more than half of the cells of each hemisphere prefer the
    contralateral side, and both means are within tolerance; partially reproduced when the Kuiper
    test and the contralateral majority hold but another part does not. The sign convention follows
    from the paper's own statement that the bias is contralateral, which holds for the printed
    means when 0 is straight ahead and positive angles are to the animal's left.
  depends_on:
  - figs4-1a-egocentric-fraction
- id: figs3-1-trimming-direction-tuning
  statement: >-
    Whisker trimming does not change the directional tuning of border cells, either in the number
    of tuned cells (7 of 49 before, 10 of 49 after) or in MVL (0.538 against 0.502).
  source: >-
    Results, RSC cells have biased directional tuning to boundaries in the contralateral side of
    the recorded hemisphere, paragraph 2
  quote: >-
    a loss of tactile sensation by whisker trimming had no effect on the extent of directional
    tuning of border cells (before trimming: 7/49 cells had significant directional tuning, MVL =
    0.538 ± 0.06; after trimming: 10/49 cells were significantly tuned, MVL = 0.502 ± 0.08; change
    in MVL: t(6) = 1.80, p=0.12, t-test; change in cell proportion: z = 1.05, p=0.29, binomial test
  statistics:
  - about: change in MVL
    test: t-test
    statistic: t(6) = 1.80
    p: 0.12
    n: 7 cells
  - about: change in the proportion of tuned cells
    test: binomial test
    statistic: z = 1.05
    p: 0.29
    n: 49 cells
  criterion: >-
    A claim of absence, judged on the paper's two tests. Tuning is as in
    figs4-1a-egocentric-fraction, in the session before and in the session after trimming. The
    change in MVL is a paired t-test (6 degrees of freedom, so the 7 cells tuned before trimming)
    and the change in proportion a two-proportion z test. Reproduced when both have p of 0.05 or
    more, not reproduced when either has p < 0.05. The 49 cells are not defined; they are taken as
    the cells that are border cells before or after trimming (29 and 23 are printed for the two
    sessions).
- id: fig3-darkness-direction-tuning
  statement: >-
    Darkness does not change the directional tuning of border cells, either in MVL (0.326 in light,
    0.318 in darkness) or in the number of tuned cells.
  source: >-
    Results, RSC cells have biased directional tuning to boundaries in the contralateral side of
    the recorded hemisphere, paragraph 2
  quote: >-
    nor did recording in complete darkness affect the directional tuning of cells (light
    conditions: 5/21 cells had significant directional tuning, MVL = 0.326 ± 0.07; darkness: 4/5
    cells maintained their tuning, 2/16 cells were tuned only in darkness, MVL = 0.318 ± 0.05;
    change in MVL: t(4) = −0.51, p=0.64, t-test; change in cell proportion: z = 0.33, p=0.75,
    binomial test
  statistics:
  - about: change in MVL
    test: t-test
    statistic: t(4) = -0.51
    p: 0.64
    n: 5 cells
  - about: change in the proportion of tuned cells
    test: binomial test
    statistic: z = 0.33
    p: 0.75
    n: 21 cells
  criterion: >-
    A claim of absence, judged on the paper's two tests, a paired t-test of MVL on the cells tuned
    in light (4 degrees of freedom, so 5 cells) and a two-proportion z test of the number tuned in
    light against darkness (5 and 6 of 21). Tuning is as in figs4-1a-egocentric-fraction.
    Reproduced when both have p of 0.05 or more, not reproduced when either has p < 0.05. The paper
    does not say how the two sessions of each condition are combined; a cell is taken as tuned when
    it passes in both, the paper's rule for regular sessions, and its MVL as the mean of the two.

# ---------------------------------------------------------------- Figure 5: MEC and RSC inactivation
- id: fig5b-dreadds-effective
  statement: >-
    The DREADDs agonist lowers the firing of many cells near the injection site, 26 of 44 (59%) in
    MEC, to 47.2% of baseline, and 14 of 20 (70%) in RSC, to 53.0%.
  source: >-
    Figure 5, figure supplement 1; Figure 5B and 5G; Results, Inhibition of MEC input disrupts
    border coding in RSC but not vice versa, paragraph 2
  quote: >-
    70% (14/20) of the recorded cells near the injection site in RSC significantly reduced their
    firing rates to 53.0 ± 6.4% of their baseline firing, whereas 59% (26/44) of the MEC cells
    decreased their spiking rate to 47.2 ± 5.5% of baseline
  expected:
  - quantity: MEC cells with significantly lower firing
    value: 59
    tolerance: 5.9
    unit: percent
  - quantity: firing of the affected MEC cells relative to baseline
    value: 47.2
    tolerance: 5.5
    unit: percent
  - quantity: RSC cells with significantly lower firing
    value: 70
    tolerance: 7
    unit: percent
  - quantity: firing of the affected RSC cells relative to baseline
    value: 53.0
    tolerance: 6.4
    unit: percent
  criterion: >-
    For each cell recorded at the injected site, a Wilcoxon rank-sum test at p < 0.05 of its rate
    0 to 10 min against 30 to 40 min after the injection (Figure 5, figure supplement 1 legend).
    Reproduced when the four numbers are within tolerance, partially reproduced when those of one
    region are. Open: the time bin of the rates that enter the test, for which the paper gives
    none (1 min bins are a plain choice; other widths are shown), and the baseline, read as the
    first 10 min.
- id: figs5-1-dreadds-speed-unchanged
  statement: The DREADDs agonist does not change the animals' running speed.
  source: Figure 5, figure supplement 1
  quote: >-
    DREADDs-mediated inactivation did not significantly affect the animal’s running speed (p>0.05
    in Friedman test)
  statistics:
  - test: Friedman test
    p: 0.05
    p_relation: ">"
  criterion: >-
    A claim of absence, judged on the paper's test, a Friedman test of running speed before against
    after the injection. Reproduced when p > 0.05 in each animal, not reproduced otherwise. The
    legend compares probability densities of speed and names neither the blocks nor the bins of the
    test; it is taken per animal, as the plots are, with sessions as blocks.
- id: fig5d-mec-inhibition-raises-emd
  statement: >-
    Pharmacogenetic inhibition of MEC worsens the border tuning of RSC border cells (EMD score
    0.181 before, 0.186 after).
  source: >-
    Results, Inhibition of MEC input disrupts border coding in RSC but not vice versa, paragraph 2;
    Figure 5D
  quote: >-
    worsening border tuning that resulted in higher EMD scores (before: EMD score = 0.181 ± 0.002,
    after: EMD score = 0.186 ± 0.003; Wilcoxon signed-rank test: z = −2.40, p=0.016; n = 102 border
    cells
  statistics:
  - test: Wilcoxon signed-rank test
    statistic: z = -2.40
    p: 0.016
    n: 102 border cells
  expected:
  - quantity: median EMD score before the agonist
    value: 0.181
    tolerance: 0.002
  - quantity: median EMD score after the agonist
    value: 0.186
    tolerance: 0.003
  criterion: >-
    Border cells are classified on the regular session before the agonist only (Methods, RSC border
    cells); the later session starts at least 30 min after the injection (Methods, Behavioral
    methods). Reproduced when a two-sided Wilcoxon signed-rank test gives p < 0.05 with the score
    higher after, and both medians are within tolerance; partially reproduced when the test holds
    and a median is outside.
- id: fig5e-mec-inhibition-lowers-rate
  statement: >-
    Pharmacogenetic inhibition of MEC lowers the firing rate of RSC border cells (1.52 to 1.12 Hz).
  source: >-
    Results, Inhibition of MEC input disrupts border coding in RSC but not vice versa, paragraph 2;
    Figure 5E
  quote: >-
    lower overall firing rates after the manipulation (before: FR = 1.52 ± 0.20 Hz, after: FR =
    1.12 ± 0.24 Hz, Wilcoxon signed-rank test: z = 3.15, p=0.0016
  statistics:
  - test: Wilcoxon signed-rank test
    statistic: z = 3.15
    p: 0.0016
    n: 102 border cells
  expected:
  - quantity: median firing rate before the agonist
    value: 1.52
    tolerance: 0.20
    unit: Hz
  - quantity: median firing rate after the agonist
    value: 1.12
    tolerance: 0.24
    unit: Hz
  criterion: >-
    The cells and sessions of fig5d-mec-inhibition-raises-emd. Reproduced when a two-sided Wilcoxon
    signed-rank test gives p < 0.05 with the rate lower after, and both medians are within
    tolerance; partially reproduced when the test holds and a median is outside.
  depends_on:
  - fig5d-mec-inhibition-raises-emd
- id: fig5i-rsc-inhibition-spares-mec-tuning
  statement: >-
    Pharmacogenetic inhibition of RSC does not change the border tuning of MEC border cells (border
    score 0.53 before and after, p = 0.57).
  source: >-
    Results, Inhibition of MEC input disrupts border coding in RSC but not vice versa, paragraph 2;
    Figure 5H and 5I
  quote: >-
    RSC inhibition had no significant effect on MEC border cell tuning (before: border score = 0.53
    ± 0.013, after: border score = 0.53 ± 0.01; Wilcoxon signed-rank test: z = 0.56, p=0.57; n = 83
    border cells
  statistics:
  - test: Wilcoxon signed-rank test
    statistic: z = 0.56
    p: 0.57
    n: 83 border cells
  criterion: >-
    A claim of absence, judged on the paper's test, a two-sided Wilcoxon signed-rank test of the
    border score before against after the agonist. MEC border cells have a border score above 0.5 in
    either of the two sessions and an average rate of at least 0.5 Hz; the score is computed as in
    figs1-2c-border-score-misses-cells (Methods, MEC border cells). Reproduced when p is 0.05 or
    more, not reproduced when p < 0.05. The medians are given beside the paper's.
- id: fig5j-rsc-inhibition-spares-mec-rate
  statement: >-
    Pharmacogenetic inhibition of RSC does not change the firing rate of MEC border cells (1.33 Hz
    before, 1.27 Hz after, p = 0.76).
  source: >-
    Results, Inhibition of MEC input disrupts border coding in RSC but not vice versa, paragraph 2;
    Figure 5J
  quote: >-
    or average firing rates (before: FR = 1.33 ± 0.11 Hz, after: FR = 1.27 ± 0.12 Hz; Wilcoxon
    signed-rank test: z = −0.31, p=0.76
  statistics:
  - test: Wilcoxon signed-rank test
    statistic: z = -0.31
    p: 0.76
    n: 83 border cells
  criterion: >-
    A claim of absence, judged on the paper's test, a two-sided Wilcoxon signed-rank test of the
    firing rates of the cells of fig5i-rsc-inhibition-spares-mec-tuning before against after the
    agonist. Reproduced when p is 0.05 or more, not reproduced when p < 0.05.
  depends_on:
  - fig5i-rsc-inhibition-spares-mec-tuning
- id: fig5o-axon-terminal-inhibition
  statement: >-
    Optogenetic inhibition of MEC axon terminals in RSC raises the EMD scores of RSC border cells
    (0.187 to 0.203), which recover after the light is turned off (0.190).
  source: >-
    Results, Inhibition of MEC input disrupts border coding in RSC but not vice versa, paragraph 3;
    Figure 5O
  quote: >-
    resulting in an increase in EMD dissimilarity scores across the population, both for
    axon-terminal inhibition (Boundary EMD score: laser OFF 1 , 0.187 ± 0.003, laser ON, 0.203 ±
    0.003, laser OFF 2 , 0.190 ± 0.005; Friedman test: X 2 (2)=6.9, p=0.032
  statistics:
  - about: three sessions
    test: Friedman test
    statistic: X2(2) = 6.9
    p: 0.032
    n: 34 border cells
  - about: OFF1 against ON
    test: post hoc Wilcoxon signed-rank test
    statistic: z = -3.45
    p: 5.7e-4
    corrected: Bonferroni, alpha = 0.025
  - about: OFF1 against OFF2
    test: post hoc Wilcoxon signed-rank test
    statistic: z = -1.55
    p: 0.12
    corrected: Bonferroni, alpha = 0.025
  expected:
  - quantity: EMD score, laser OFF1
    value: 0.187
    tolerance: 0.003
  - quantity: EMD score, laser ON
    value: 0.203
    tolerance: 0.003
  - quantity: EMD score, laser OFF2
    value: 0.190
    tolerance: 0.005
  criterion: >-
    The eNpHR3.0 rats (302 and 303). Border cells are classified on the laser-off sessions; the
    rate may fall below 0.5 Hz with the laser on (Results, same paragraph). Reproduced when the
    Friedman test has p < 0.05, ON exceeds OFF1 by a signed-rank test at p < 0.025, OFF2 does not
    differ from OFF1 at that level, and the medians are within tolerance; partially reproduced when
    the Friedman test and ON against OFF1 hold but another part does not.
- id: fig5o-cell-body-inhibition
  statement: >-
    Optogenetic inhibition of the MEC neurons that project to RSC raises the EMD scores of RSC
    border cells (0.184 to 0.192), with only a partial recovery afterwards (0.189).
  source: >-
    Results, Inhibition of MEC input disrupts border coding in RSC but not vice versa, paragraph 3;
    Figure 5O
  quote: >-
    cell-body inhibition (Boundary EMD score: laser OFF 1 , 0.184 ± 0.002, laser ON, 0.192 ± 0.002,
    laser OFF 2 , 0.189 ± 0.002; Friedman test: X 2 (2)=24.5 ... that partially recovered after
    turning laser light off
  statistics:
  - about: three sessions
    test: Friedman test
    statistic: X2(2) = 24.5
    p: 4.7e-6
    n: 141 border cells
  - about: OFF1 against ON
    test: post hoc Wilcoxon signed-rank test
    statistic: z = -4.97
    p: 6.7e-7
    corrected: Bonferroni, alpha = 0.025
  - about: OFF1 against OFF2
    test: post hoc Wilcoxon signed-rank test
    statistic: z = -4.11
    p: 4.0e-5
    corrected: Bonferroni, alpha = 0.025
  expected:
  - quantity: EMD score, laser OFF1
    value: 0.184
    tolerance: 0.002
  - quantity: EMD score, laser ON
    value: 0.192
    tolerance: 0.002
  - quantity: EMD score, laser OFF2
    value: 0.189
    tolerance: 0.002
  criterion: >-
    The Jaws rats (300 and 301), with cells selected as in fig5o-axon-terminal-inhibition.
    Reproduced when the Friedman test has p < 0.05, ON exceeds OFF1 by a signed-rank test at p <
    0.025, the median of OFF2 lies between those of OFF1 and ON, and the medians are within
    tolerance; partially reproduced when the Friedman test and ON against OFF1 hold but another
    part does not.
- id: fig5o-not-from-low-rates
  statement: >-
    The rise of EMD scores under cell-body inhibition remains when cells firing below 0.5 Hz with
    the laser on are left out (138 of 141 cells kept; 0.183 to 0.192).
  source: >-
    Results, Inhibition of MEC input disrupts border coding in RSC but not vice versa, paragraph 3,
    last sentence
  quote: >-
    we repeated the EMD analysis after excluding all cells with an average firing rate below 0.5 Hz
    in the laser ON session (axon-terminal inhibition, identical results with 34/34 cells;
    cell-body inhibition, Boundary EMD score: laser OFF 1 , 0.183 ± 0.002, laser ON, 0.192 ± 0.002,
    laser OFF 2 , 0.189 ± 0.002
  statistics:
  - about: cell-body inhibition, three sessions
    test: Friedman test
    statistic: X2(2) = 26.9
    p: 1.4e-6
    n: 138 border cells
  - about: cell-body inhibition, OFF1 against ON
    test: post hoc Wilcoxon signed-rank test
    statistic: z = -5.26
    p: 1.4e-7
    corrected: Bonferroni, alpha = 0.025
  - about: cell-body inhibition, OFF1 against OFF2
    test: post hoc Wilcoxon signed-rank test
    statistic: z = -4.51
    p: 6.6e-6
    corrected: Bonferroni, alpha = 0.025
  expected:
  - quantity: EMD score, laser OFF1
    value: 0.183
    tolerance: 0.002
  - quantity: EMD score, laser ON
    value: 0.192
    tolerance: 0.002
  - quantity: EMD score, laser OFF2
    value: 0.189
    tolerance: 0.002
  criterion: >-
    As fig5o-cell-body-inhibition, without the cells that fire below 0.5 Hz in the laser ON
    session. Reproduced when the Friedman test has p < 0.05, ON exceeds OFF1 at p < 0.025 and the
    medians are within tolerance; partially reproduced when the tests hold and a median is outside.
  depends_on:
  - fig5o-cell-body-inhibition
- id: figs5-3a-opto-rate-unchanged
  statement: >-
    Optogenetic inhibition of MEC input does not change the firing rate of RSC border cells
    (normalised rate 0.94 with the laser on and 0.96 afterwards).
  source: >-
    Results, Inhibition of MEC input disrupts border coding in RSC but not vice versa, paragraph 3;
    Figure 5, figure supplement 3A
  quote: >-
    there were no significant changes in the overall firing rates of RSC border cells (Laser ON:
    normalized FR = 0.94 ± 0.04, Wilcoxon signed-rank test: z = 1.68, p=0.09; laser OFF 2 :
    normalized FR = 0.96 ± 0.04, Wilcoxon signed-rank test: z = −1.80, p=0.07
  statistics:
  - about: laser ON
    test: Wilcoxon signed-rank test
    statistic: z = 1.68
    p: 0.09
  - about: laser OFF2
    test: Wilcoxon signed-rank test
    statistic: z = -1.80
    p: 0.07
  criterion: >-
    A claim of absence, judged on the paper's test, two-sided Wilcoxon signed-rank tests of the
    border cells' rates with the laser ON and in OFF2, each normalised by and compared with OFF1.
    Reproduced when both have p of 0.05 or more, not reproduced when either has p < 0.05. The cells
    are not stated. The figure legend names the inactivation of MEC neurons that project to RSC, so
    the main analysis is on the cell-body experiment; the two experiments pooled are a variant.
  depends_on:
  - fig5o-cell-body-inhibition
- id: figs5-3df-opto-behaviour-unchanged
  statement: >-
    Optogenetic inhibition of MEC does not change the animals' running speed, head direction or
    distance to the nearest wall.
  source: Figure 5, figure supplement 3D to 3F
  quote: >-
    Inhibition of MEC did not result in any observable changes in the animal’s behavior, with no
    changes in the running speed ( D ), head-direction ( E ) nor distance to the nearest boundary (
    F )
  criterion: >-
    A claim of absence for which the paper names no test ("no observable changes"). Its test for
    three sessions elsewhere in the same experiment is the Friedman test. Reproduced when a
    Friedman test over OFF1, ON and OFF2, with one value per recording day, has p of 0.05 or more
    for the median running speed, for the median distance to the nearest wall and for the MVL of
    head direction; not reproduced when any has p < 0.05. That test is a reading of the paper, not
    its statement, so an outcome rests on an assumption.
- id: figs5-4d-laser-control-emd
  statement: >-
    Without opsin, laser light does not change the EMD scores of RSC border cells (0.173, 0.176,
    0.174 and 0.170; Friedman p = 0.14).
  source: >-
    Results, Inhibition of MEC input disrupts border coding in RSC but not vice versa, paragraph 4;
    Figure 5, figure supplement 4D
  quote: >-
    with no changes for the neurons in their EMD scores (Boundary EMD score: laser OFF 1 , 0.173 ±
    0.002, laser ON 1 , 0.176 ± 0.003, laser ON 2 , 0.174 ± 0.004, laser OFF 2 , 0.170 ± 0.001;
    Friedman test: X 2 (3)=5.44, p=0.14; n = 33 border cells
  statistics:
  - test: Friedman test
    statistic: X2(3) = 5.44
    p: 0.14
    n: 33 border cells
  criterion: >-
    A claim of absence, judged on the paper's test, a Friedman test over the four sessions (OFF1,
    ON1, ON2, OFF2) of the EMD scores of border cells in the two control animals. Reproduced when p
    is 0.05 or more, not reproduced when p < 0.05.
- id: figs5-4c-laser-control-rate
  statement: >-
    Without opsin, laser light does not change the firing rate of RSC border cells (2.95, 2.43,
    2.39 and 2.78 Hz; Friedman p = 0.45).
  source: >-
    Results, Inhibition of MEC input disrupts border coding in RSC but not vice versa, paragraph 4;
    Figure 5, figure supplement 4C
  quote: >-
    or overall firing rates (FR: laser OFF 1 , 2.95 ± 0.72, laser ON 1 , 2.43 ± 0.75, laser ON 2 ,
    2.39 ± 0.88, laser OFF 2 , 2.78 ± 0.68; Friedman test: X 2 (3)=2.64, p=0.45
  statistics:
  - test: Friedman test
    statistic: X2(3) = 2.64
    p: 0.45
    n: 33 border cells
  criterion: >-
    A claim of absence, judged on the paper's test, a Friedman test over the four sessions of the
    firing rates of the cells of figs5-4d-laser-control-emd. Reproduced when p is 0.05 or more, not
    reproduced when p < 0.05.
  depends_on:
  - figs5-4d-laser-control-emd
- id: figs5-3gi-head-direction-spared
  statement: >-
    Optogenetic inhibition of MEC does not affect the head-direction cells of RSC, in firing rate,
    mean vector length or preferred direction.
  source: >-
    Results, Inhibition of MEC input disrupts border coding in RSC but not vice versa, paragraph 5;
    Figure 5, figure supplement 3G to 3I
  quote: >-
    our optogenetic manipulations did not affect allocentric head-direction tuning in RSC, with no
    changes in firing rate ... mean vector length ... nor a shift in the preferred direction
  statistics:
  - about: firing rate, three sessions
    test: Friedman test
    statistic: X2(2) = 0.17
    p: 0.92
    n: 47 head-direction cells
  - about: mean vector length, three sessions
    test: Friedman test
    statistic: X2(2) = 6.64
    p: 0.036
    n: 47 head-direction cells
  - about: mean vector length, OFF1 against ON
    test: post hoc Wilcoxon signed-rank test
    statistic: z = 2.17
    p: 0.030
    corrected: Bonferroni, alpha = 0.025
  - about: mean vector length, OFF1 against OFF2
    test: post hoc Wilcoxon signed-rank test
    statistic: z = 1.92
    p: 0.055
    corrected: Bonferroni, alpha = 0.025
  - about: shift in preferred direction, OFF1 to ON
    test: Wilcoxon signed-rank test
    statistic: z = 0.95
    p: 0.34
    corrected: Bonferroni, alpha = 0.025
  - about: shift in preferred direction, OFF1 to OFF2 (printed as a rank-sum test)
    test: Wilcoxon ranksum test
    statistic: z = 0.20
    p: 0.84
    corrected: Bonferroni, alpha = 0.025
  criterion: >-
    A claim of absence, judged on the paper's tests. Head-direction cells as in
    fig4g-head-direction-cells-rotate (Methods, Head-direction cells). Reproduced when (1) the
    Friedman test on firing rate has p of 0.05 or more, (2) MVL does not differ between OFF1 and ON
    by a signed-rank test at alpha = 0.025, and (3) the shift of preferred direction from OFF1 to
    ON does not differ from zero by a signed-rank test at alpha = 0.025; not reproduced when any is
    significant. For MVL the paper's own Friedman test is significant (p = 0.036) and its
    conclusion rests on the post hoc tests, so these decide. The medians (rate 1.86, 1.68 and 1.91;
    MVL 0.29, 0.26 and 0.28) are given beside the results.
- id: figs5-3c-spatial-cells-disrupted
  statement: >-
    Optogenetic inhibition of MEC disrupts spatially stable cells of RSC that are not border cells
    (spatial correlation 0.44 between laser off and on, against 0.59 between the two laser-off
    sessions).
  source: >-
    Results, Inhibition of MEC input disrupts border coding in RSC but not vice versa, paragraph 5;
    Figure 5, figure supplement 3C
  quote: >-
    spatial correlations significantly dropped during laser on sessions (spatial correlations:
    laser OFF1-OFF2, r = 0.59 ± 0.02, laser OFF1-ON, r = 0.44 ± 0.03; Wilcoxon signed-rank test: z
    = 5.87, p=4.5 × 10 −9 ; n = 83 spatial cells
  statistics:
  - test: Wilcoxon signed-rank test
    statistic: z = 5.87
    p: 4.5e-9
    n: 83 spatial cells
  expected:
  - quantity: spatial correlation, OFF1 with OFF2
    value: 0.59
    tolerance: 0.02
  - quantity: spatial correlation, OFF1 with ON
    value: 0.44
    tolerance: 0.03
  criterion: >-
    Spatial cells have a correlation between the maps of the two laser-off sessions above the 99th
    percentile of a shuffled distribution and are not border cells (Figure 5, figure supplement 3C
    legend). Reproduced when OFF1-ON is below OFF1-OFF2 at p < 0.05 by a two-sided Wilcoxon
    signed-rank test and both medians are within tolerance; partially reproduced when the test
    holds and a median is outside. Choosing cells for a high OFF1-OFF2 correlation favours this
    result, so the same comparison for cells chosen without it is reported as well. Open: the null
    is (a) one per cell or (b) pooled, and the two optogenetic experiments are taken together, as
    the paper names none.

# ---------------------------------------------------------------- Figure 6: RSC against MEC
- id: figs6-1c-walls-uniform-in-rsc
  statement: >-
    RSC border cells fire about equally at all four walls while MEC border cells favour some of
    them (coefficient of variation of rate over walls 0.103 against 0.458).
  source: >-
    Results, RSC border coding is more local and correlated with the animal's future motion,
    paragraph 1; Figure 6A; Figure 6, figure supplement 1C
  quote: >-
    indicating allocentric representations of boundaries (two examples shown in Figure 6A ;
    variance between average FR near each wall: RSC, CV = 0.103 ± 0.004, MEC, CV = 0.458 ± 0.02;
    Wilcoxon ranksum test: z = −13.25
  statistics:
  - test: Wilcoxon rank-sum test
    statistic: z = -13.25
    p: 4.6e-40
  expected:
  - quantity: coefficient of variation over walls, RSC border cells
    value: 0.103
    tolerance: 0.004
  - quantity: coefficient of variation over walls, MEC border cells
    value: 0.458
    tolerance: 0.02
  criterion: >-
    Per border cell, the coefficient of variation (standard deviation over mean) of the average
    firing rates along the four walls. Reproduced when RSC is below MEC at p < 0.05 by a two-sided
    Wilcoxon rank-sum test and both medians are within tolerance; partially reproduced when the
    test holds and a median is outside. RSC border cells are those of fig1e-border-cell-fraction
    and MEC border cells those of the border score (Methods, MEC border cells) in regular sessions.
    Open: how near is "near each wall". The readings are (a) within 20 cm, the distance the paper
    uses for direction tuning and for its decoder, and (b) the outer ring of 4 cm bins, as in the
    boundary template.
- id: figs6-1d-peak-rate
  statement: >-
    RSC border cells have lower peak firing rates than MEC border cells (4.02 against 5.30 Hz).
  source: >-
    Results, RSC border coding is more local and correlated with the animal's future motion,
    paragraph 2; Figure 6, figure supplement 1D
  quote: >-
    The peak firing rates of border cells in RSC were lower than in MEC (RSC: FR = 4.02 ± 0.53 Hz,
    MEC: FR = 5.30 ± 0.47 Hz, Wilcoxon ranksum test: z = 2.79, p=0.0053
  statistics:
  - test: Wilcoxon rank-sum test
    statistic: z = 2.79
    p: 0.0053
  expected:
  - quantity: median peak firing rate, RSC border cells
    value: 4.02
    tolerance: 0.53
    unit: Hz
  - quantity: median peak firing rate, MEC border cells
    value: 5.30
    tolerance: 0.47
    unit: Hz
  criterion: >-
    Reproduced when RSC is below MEC at p < 0.05 by a two-sided Wilcoxon rank-sum test and both
    medians are within tolerance; partially reproduced when the test holds and a median is outside.
    Open: the map whose peak is taken, read as (a) the largest bin of the smoothed spatial rate map
    or (b) the largest bin of the rate against wall distance, as the sentence goes on to peak
    distance tuning.
- id: fig6b-directional-tuning-types
  statement: >-
    Nearly all directionally selective border cells in RSC are tuned to the egocentric direction of
    the wall, while MEC border cells are often tuned to allocentric head direction.
  source: >-
    Results, RSC border coding is more local and correlated with the animal's future motion,
    paragraph 2; Figure 6B
  quote: >-
    nearly all directionally-selective border cells in RSC have egocentric directional tuning,
    while MEC border cells show a high degree of conjunctive selectivity to allocentric
    head-direction
  criterion: >-
    Border cells of each region are tested for egocentric wall tuning (MVL within 20 cm of a wall
    above the 95th percentile of 1000 time-shifted shuffles; Methods, Border rate maps) and for
    allocentric tuning (head-direction MVL above the 95th percentile of its shuffles; Methods,
    Head-direction cells). The text prints no percentages. "Nearly all" is read as at least 80% of
    the RSC border cells with either tuning having the egocentric one, and "a high degree" as a
    larger proportion of allocentric tuning among MEC than among RSC border cells. Reproduced when
    both hold, partially when one does; all proportions are reported. Both bounds are a reading of
    the words, so an outcome rests on them as an assumption.
- id: fig6c-rsc-decodes-near-distances
  statement: >-
    The distance to the wall can be decoded from RSC border cells above chance (20%) from 0 to 20
    cm, and falls to chance from 30 to 50 cm.
  source: >-
    Results, RSC border coding is more local and correlated with the animal's future motion,
    paragraph 2; Figure 6C
  quote: >-
    performed with high accuracy for both MEC and RSC in the lower distance range (p<0.05 for 0–20
    cm, compared with a chance level of 20% ... decoding performance from RSC activity dropped to
    chance level in the higher distance range (p>0.05 for 30–50 cm
  statistics:
  - about: RSC, 0 to 20 cm, against a chance level of 20%
    p: 0.05
    p_relation: "<"
  - about: RSC, 30 to 50 cm, against a chance level of 20%
    p: 0.05
    p_relation: ">"
  criterion: >-
    Methods, Decoding analysis. For each cell, the wall with the largest coverage by firing fields
    and the head direction (5 degree steps) with the highest rate within 20 cm of it; samples at
    that head direction, more than 25 cm from other walls, in five ranges of 10 cm from 0 to 50 cm,
    each cut into 20 segments in time with the mean rate in each. 20 cells are drawn at random and
    their segments shuffled per cell; a linear support vector machine is trained on all segments
    but one and tested on that one, for every segment; the whole is repeated 1000 times.
    Reproduced when accuracy is above 20% at p < 0.05 in the 0 to 10 and 10 to 20 cm ranges and not
    in the 30 to 40 and 40 to 50 cm ranges; partially reproduced when only the first part holds.
    The 20 to 30 cm range, which the text leaves out, is reported. Open: the test. The readings are
    (a) p as the fraction of the 1000 resamples at or below 20%, which the "bootstrap resampling
    method" of the Methods suggests; and (b) a t-test, the only test the Figure 6 legend names. Also
    open: how wide a band around the optimal head direction is kept, for which no reading has
    support in the text, so results are shown for several widths; and the sessions pooled.
- id: fig6c-mec-decodes-far-distances
  statement: >-
    The distance to the wall can be decoded from MEC border cells above chance over the whole range
    of 0 to 50 cm.
  source: >-
    Results, RSC border coding is more local and correlated with the animal's future motion,
    paragraph 2; Figure 6C
  quote: >-
    MEC computes distance information that extends toward the center of the arena, with decoding
    performance above chance-level until the maximum range of 50 cm (p<0.05 for 0–50 cm
  statistics:
  - about: MEC, 0 to 50 cm, against a chance level of 20%
    p: 0.05
    p_relation: "<"
  criterion: >-
    The decoder and the readings of fig6c-rsc-decodes-near-distances, on MEC border cells (Methods,
    MEC border cells). Reproduced when accuracy is above 20% at p < 0.05 in all five ranges;
    partially reproduced when it is beyond 30 cm in one range only.
- id: fig6c-speed-control
  statement: >-
    The animals' running speed does not differ between the five distance ranges used for decoding
    (p = 0.519).
  source: >-
    Results, RSC border coding is more local and correlated with the animal's future motion,
    paragraph 2
  quote: >-
    the animal’s running speed was not significantly different across distance bins (Kruskal-Wallis
    test: X 2 (4)=3.24, p=0.519
  statistics:
  - test: Kruskal-Wallis test
    statistic: X2(4) = 3.24
    p: 0.519
  criterion: >-
    A claim of absence, judged on the paper's test, a Kruskal-Wallis test of running speed over the
    five 10 cm ranges from 0 to 50 cm (4 degrees of freedom). Reproduced when p is 0.05 or more,
    not reproduced when p < 0.05. The sample is not stated; it is taken as one average speed per
    session and range, on the samples that enter the decoder.
- id: figs6-1ab-population-vectors
  statement: >-
    Population vector correlations between wall distances decay at a similar rate in MEC and RSC
    within 0 to 20 cm, and faster in MEC beyond 20 cm.
  source: >-
    Figure 6, figure supplement 1A and 1B; Results, RSC border coding is more local and correlated
    with the animal's future motion, paragraph 2
  quote: >-
    Population vector correlations decay from the diagonal to distal bins at a similar rate for MEC
    and RSC border cells in the small wall-distance range of 0–20 cm. In the larger distance range,
    decay is stronger for MEC
  criterion: >-
    Rates of the border cells of each region binned by wall distance; the correlation between the
    population vectors of each pair of distance bins, as a function of the separation of the bins,
    separately for distances of 0 to 20 cm and beyond 20 cm. Reproduced when, beyond 20 cm, the
    mean correlation at non-zero separations is lower in MEC than in RSC, and this difference is
    larger than the one within 0 to 20 cm; partially reproduced when only the first holds. Open:
    the width of the distance bins (4 cm in the boundary rate maps), whether rates are normalised
    per cell, and the test, as the legend names none for this panel.
- id: fig6f-rsc-prospective-motion
  statement: >-
    RSC border cells carry most information about the animal's own motion when their spikes are
    shifted 50 to 300 ms earlier, so their firing precedes the movement.
  source: >-
    Results, RSC border coding is more local and correlated with the animal's future motion,
    paragraph 3; Figure 6E and 6F
  quote: >-
    spikes of RSC border cells tend to precede a particular movement of the animal, as the amount
    of information present in motion maps is maximal when shifting spikes earlier in time (p<0.05
    for the time lag range of −300 to −50 ms compared to shuffled data
  statistics:
  - about: motion information at lags of -300 to -50 ms against shuffled data
    test: t-test
    p: 0.05
    p_relation: "<"
  criterion: >-
    Methods, Self-motion maps. Movement direction from the change of position over 100 ms (50 ms
    before to 50 ms after), relative to head direction; self-motion maps in 3 cm/s bins, spikes
    over time spent; information as the sum over bins of p (rate / mean rate) log2 (rate / mean
    rate); spikes shifted stepwise from -1000 to +1000 ms; at each lag a shuffle that shifts spikes
    by at least 4 s, averaged over 10 repeats. Reproduced when the mean information over RSC border
    cells peaks at a lag between -300 and -50 ms and exceeds the shuffle at p < 0.05 (t-test, Figure
    6 legend) at the lags in that range; partially reproduced when the peak is in the range but the
    test fails at some of its lags. Negative lags are spikes moved earlier (Figure 6E and 6F
    legends). Open: the step of the lags (a multiple of 50 ms from the printed range) and the form
    of the t-test, read as (a) paired over cells, data against shuffle, or (b) one-sample on the
    difference normalised per cell.
  depends_on:
  - fig1e-border-cell-fraction
- id: fig6g-mec-not-prospective
  statement: >-
    MEC border cells show no such shift; their motion information peaks at zero lag.
  source: >-
    Results, RSC border coding is more local and correlated with the animal's future motion,
    paragraph 3; Figure 6G
  quote: >-
    This shift was not observed in motion rate maps of MEC border cells, which peaks at zero time
    lag
  expected:
  # 10% of zero is zero. The tolerance is the edge of the range the paper gives for RSC (-50 ms).
  - quantity: lag of the peak motion information, MEC border cells
    value: 0
    tolerance: 50
    unit: ms
  criterion: >-
    The analysis of fig6f-rsc-prospective-motion on MEC border cells (Methods, MEC border cells).
    Reproduced when the mean information over cells peaks strictly between -50 and +50 ms. Whether
    the information exceeds the shuffle at any lag is reported, with the lag of the peak.
- id: fig6h-rsc-precedes-ipsilateral-turns
  statement: >-
    RSC border cells fire about 200 ms before the animal turns, cells of the right hemisphere
    before right turns and cells of the left hemisphere before left turns.
  source: >-
    Results, RSC border coding is more local and correlated with the animal's future motion,
    paragraph 3; Figure 6H
  quote: >-
    revealed consistent turning behavior of the animal 200 ms after cell firing ( Figure 6H ). The
    direction of turning was opposite for cells recorded in different hemispheres, where border
    cells in right RSC fired prospective to right turns, while spikes in left RSC preceded left
    turns
  statistics:
  - about: change of moving direction around spikes
    test: t-test
    p: 0.05
    p_relation: "<"
  expected:
  # The change of direction is measured over 250 ms bins (Figure 6H legend), so the lag cannot be
  # placed to 10%. The tolerance is half of such a bin.
  - quantity: lag of the largest change of moving direction after RSC spikes
    value: 200
    tolerance: 125
    unit: ms
  criterion: >-
    Spike-triggered average of the change of moving direction, the difference of moving directions
    in 250 ms bins with right turns positive (Figure 6H legend), per border cell, then over the
    cells of each hemisphere. Reproduced when the average after the spike is positive for right and
    negative for left RSC, each at p < 0.05 by a t-test over cells at its peak, and both peaks are
    within tolerance; partially reproduced when that holds for one hemisphere. Open: the test,
    read as (a) a one-sample t-test against zero in each hemisphere or (b) a two-sample t-test of
    left against right; the step of the lags; and whether all border cells or only those with
    egocentric tuning enter (the text says border cells, which is the main reading).
  depends_on:
  - fig1e-border-cell-fraction
- id: fig6i-mec-not-locked-to-turns
  statement: MEC border cell spikes are not locked to changes of the animal's moving direction.
  source: >-
    Figure 6I; Results, RSC border coding is more local and correlated with the animal's future
    motion, paragraph 3
  quote: MEC spikes by contrast were not locked to any change in the animal’s behavior
  criterion: >-
    A claim of absence, judged on the test the Figure 6 legend names, a t-test at p < 0.05. The
    analysis of fig6h-rsc-precedes-ipsilateral-turns on MEC border cells, with a one-sample t-test
    against zero over cells at each lag. Reproduced when no lag within 1 s after the spike is
    significant, not reproduced when one is. The span is the largest shift the paper uses for
    motion (Methods, Self-motion maps); the paper states no span or correction for this panel, so
    the lags that pass and the size of the average are reported.
- id: figs6-1g-simulated-cells-not-prospective
  statement: >-
    Simulated cells with egocentric border tuning, placed on the recorded trajectories, do not fire
    before turns, so the prospective firing of RSC cells does not follow from behaviour near walls.
  source: >-
    Figure 6, figure supplement 1F and 1G; Results, RSC border coding is more local and correlated
    with the animal's future motion, paragraph 3
  quote: >-
    Simulated cells did not show prospective activity before a change in direction, as the original
    peak at +200 ms disappeared
  criterion: >-
    Figure 6, figure supplement 1F and 1G legend. Spikes from a non-uniform Poisson process at times
    when the animal is at a distance of 5 to 20 cm from a wall (drawn at random for each cell) and
    has a set orientation to it (width 0.5 pi, shifted by 90 degrees for each neighbouring wall), on
    all sessions used for Figure 6H, with as many cells as were recorded in each. A claim of
    absence, judged with the analysis of fig6h-rsc-precedes-ipsilateral-turns. Reproduced when the
    average at the lag where the recorded cells peak does not differ from zero (t-test, p of 0.05 or
    more), not reproduced when it does. Open: the rate of the simulated cells, and the orientation
    given to each. The readings are (a) drawn at random for each cell and (b) matched to the
    preferred directions of the recorded cells of that hemisphere.
  depends_on:
  - fig6h-rsc-precedes-ipsilateral-turns
EOF
python tools/claims_check.py claims/wijngaarden-2020.yaml paper/10.7554-elife.59816.txt
grep -nE '—|[Rr]ather' claims/wijngaarden-2020.yaml
python - <<'E'
import yaml,math
d=yaml.safe_load(open('claims/wijngaarden-2020.yaml'))['claims'];ids=[c['id'] for c in d]
print(len(ids),len(set(ids)),*[sum(k in c for c in d) for k in('quote','inferred','statistics','criterion','expected')])
print([x for c in d for x in c.get('depends_on',[]) if x not in ids])
from math import sqrt,erfc
def z(a,n,b,m):
  p=(a+b)/(n+m);v=(a/n-b/m)/sqrt(p*(1-p)*(1/n+1/m));return v,erfc(abs(v)/sqrt(2))
print(z(29,276,23,285),z(7,49,10,49),z(5,21,6,21))
for n in(485,5415):
  t=.037*sqrt((n-2)/(1-.037**2));print(n,t,erfc(t/sqrt(2)))
E
git status --short claims
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
import re
p='claims/wijngaarden-2020.yaml';s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("""    change in MVL is a paired t-test (6 degrees of freedom, so the 7 cells tuned before trimming)
    and the change in proportion a two-proportion z test. Reproduced""","""    change in MVL is a paired t-test (6 degrees of freedom, so the 7 cells tuned before trimming)
    and the change in proportion a two-proportion z test, the form that fits the paper's "binomial
    test" in figs3-1b-whisker-trimming-proportion. On the counts printed here that form gives z =
    0.80, not 1.05, so the statistic itself is not to be matched; a binomial test of one count
    against the other proportion is shown as a variant. Reproduced""")
r("""    light against darkness (5 and 6 of 21). Tuning""","""    light against darkness (5 and 6 of 21; the printed counts give z = 0.35, close to the paper's
    0.33). Tuning""")
r("""and 224 right and 246, 247 and 293 left). One had""","""and 224 right and 246, 247 and 293 left; the archive's description gives the left animals as
#   246 to 294). One had""")
for i in ['figs6-1c-walls-uniform-in-rsc','figs6-1d-peak-rate','fig6b-directional-tuning-types','fig6c-rsc-decodes-near-distances','figs6-1ab-population-vectors','figs4-1d-far-templates']:
    a=s.index('- id: '+i+'\n'); b=s.index('\n- id: ',a+5)
    blk=s[a:b]; assert 'depends_on' not in blk
    s=s[:b]+'\n  depends_on:\n  - fig1e-border-cell-fraction'+s[b:]
open(p,'w').write(s)
E
python tools/claims_check.py claims/wijngaarden-2020.yaml paper/10.7554-elife.59816.txt
grep -no 'p=9.0 × 10 −8\|p=4.0 × 10 −5' paper/*.txt; grep -nE '—|[Rr]ather' claims/wijngaarden-2020.yaml; sed -n 25,40p claims/wijngaarden-2020.yaml; git status --short claims questions papers
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/wijngaarden-2020.yaml` and did not commit it. It holds 69 claims and passes the schema. All 69 quotes were found word for word.

The checker still exits non-zero because it can't find two p-values. I confirmed both by reading: they are printed as "9.0 × 10 −8" and "4.0 × 10 −5", with a trailing zero the checker doesn't handle.

**Text read**
- I read the version of record (PMC7609058 full text), with the Methods and the legends of all figure supplements.
- The paper links no analysis code of its own. I read parts of the linked EMDeBruijn/FastEMD code (commit c745c94); it does not fix how the paper used it.
- On Dryad I read only the title and description, including the usage notes that name the deposited variables. I opened no data file.

**Counts**

| Claims | With quote | With statistics | With criterion | With expected values |
|---|---|---|---|---|
| 69 | 69 | 48 | 69 | 33 |

**Main details the paper leaves open** (the readings are in each criterion)
- **EMD score:** the ground distance and its scaling to 0–1. There are four readings, and the printed 0.191 cut-off can tell them apart. The kernel width, unvisited bins and arenas that are not 100 cm are also open.
- **Firing-rate criterion:** the whole day or each session.
- **Manipulation sessions:** the two sessions of a type averaged, or only the first pair. The weight of the added wall in its template is also open.
- **Drop edge:** which cells form the null used to call a cell "affected".
- **Rotation:** which sessions select head-direction cells, which pairs make up "A-B", and whether the null is per cell or pooled.
- **Decoder:** the test (bootstrap or t-test). The width of the head-direction band has no supported reading, so several widths are to be shown.
- **Motion and turning:** the lag step and the form of the t-test.
- **RSC against MEC:** what counts as "near each wall", and which map gives the peak rate.
- **Linear-nonlinear models:** bins, test and folds, which the paper leaves to Hardcastle et al. (2017).

**Bounds I set:** where the paper gives only words or no test, the bound is my reading. This affects arena shapes, the "small fraction" found by the border score, far templates, the "nearly all" of Figure 6B, waveforms, and behaviour under laser light. Most of these criteria say so.

**Missing or inconsistent in the paper**
- No PDF was supplied, so numbers printed only in figures were not read, such as the Venn counts and the Figure 6B proportions.
- The number of MEC border cells used in Figure 6 is not stated.
- The text says eight RSC animals, but the histology supplement shows seven.
- Two printed z values do not fit their samples: −2.95 for 8 drop-edge cells (the largest possible is 2.52), and 1.05 for 7 against 10 of 49 cells (0.80 by a two-proportion test). The criteria say not to match these.

## End of run

16 turns, 8 minutes, $2.48 at API prices, result: success.
