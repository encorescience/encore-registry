# touryan-2005 · claims · run 50973734593

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper claims tools docs; wc paper/*.txt; cat docs/protocol.md; cat tools/claims_check.py | head -150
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
ls -la paper; wc paper/*; wc docs/protocol.md; grep -n '^#' docs/protocol.md; ls claims | grep -i -E 'touryan|felsen|coen'; ls tools docs; grep -rl "pvc-2" --include=* . 2>/dev/null | grep -v '^./.git/' | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "limit": 375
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
[... 355 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.neuron.2005.01.029.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/datasets/touryan-2005.yaml papers/match/crcns-pvc-2.yaml; cat tools/claims_check.py; grep -n -A25 'pvc-2' targets/crcns.json | cut -c1-1500; head -12 paper/pvc-2.data-description.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat paper/pvc-2.data-description.txt; grep -il "supplement.*\(not supplied\|not available\|missing\|not under\|not read\)" claims/*.yaml | head; grep -ih -A2 "supplement.*\(not supplied\|not available\|missing\|not under\|not read\)" claims/*.yaml | head -60; cat schemas/claims.schema.json; pdftoppm -v 2>&1 | head -1; python -c "import fitz" ; grep -n -i "code\|software" paper/10.*.txt | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.neuron.2005.01.029.pdf",
 "pages": "2-6"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.neuron.2005.01.029.pdf",
 "pages": "9-10"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
pip download pymupdf --no-deps -d $TMPDIR/w 2>&1 | tail -3; which mutool gs pdftotext convert magick qpdf
```

```
Exit code 1
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 69.0/69.0 MB 139.4 MB/s  0:00:00
Saved /tmp/claude-1001/w/pymupdf-2.3-cp311-abi3-manylinux_2_28_x86_64.whl
Successfully downloaded pymupdf
```

**Agent calls Bash**

```bash
pip install -q --target $TMPDIR/lib $TMPDIR/w/*.whl 2>&1 | tail -2
mkdir -p $TMPDIR/img; cat > $TMPDIR/r.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import fitz
d=fitz.open(sys.argv[2])
print(len(d))
for i in (2,3,4,5,8,9): d[i].get_pixmap(dpi=130).save(f"{sys.argv[3]}/p{i+1}.png")
p=d[9]; r=p.rect; p.get_pixmap(dpi=220,clip=fitz.Rect(0,r.height*.62,r.width/2,r.height*.95)).save(f"{sys.argv[3]}/eq.png")
E
python -I $TMPDIR/r.py $TMPDIR/lib paper/*.pdf $TMPDIR/img; echo $TMPDIR; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/eq.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p3.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p4.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p5.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p6.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p9.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/r2.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import pymupdf as fitz
d=fitz.open(sys.argv[2]); p=d[6]; r=p.rect
p.get_pixmap(dpi=170,clip=fitz.Rect(0,0,r.width,r.height*.62)).save(sys.argv[3]+"/p7.png")
p=d[2]; p.get_pixmap(dpi=400,clip=fitz.Rect(r.width*.58,r.height*.27,r.width*.9,r.height*.41)).save(sys.argv[3]+"/f3b.png")
E
python -I $TMPDIR/r2.py $TMPDIR/lib paper/*.pdf $TMPDIR/img
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p7.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/f3b.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > claims/touryan-2005.yaml <<'E'
# Claims for Touryan, Felsen & Dan (2005), "Spatial Structure of Complex Cell Receptive Fields
# Measured with Natural Images", Neuron 45, 781-791, tested on CRCNS:pvc-2.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record, main text and Experimental Procedures in full
# (paper/10.1016-j.neuron.2005.01.029.txt), with the PDF pages opened for Figures 2 to 8 and for the
# equations the text garbles. Supplement: two figures (S1 and S2, simulations of model cells) that are
# not under paper/ and were not read. No result on recorded cells rests on them. The two claims about
# them (figs1-, figs2-) are written from what the main text says and give no numbers.
# The paper links to no analysis code. pvc-2's documentation (its readme) was read as a description
# only; no data file was opened, and no claim comes from the readme.
#
# DATA THE PAPER USED
# Single units in area 17 (V1) of anesthetized adult cats (2 to 6.5 kg), tungsten electrodes, all
# layers. 25 complex cells form the main sample (Figures 2E and 4B), 14 of the complex cells were
# also tested with random stimuli (Figure 7). The number of cats is not given.
# Cell selection (Recording): excluded when the mean rate to natural images was below 1 spike/s or
# when responses were not significantly correlated between repeats of the same stimulus; simple cells
# (clear ON and OFF subregions and first harmonic to DC ratio above 1 for the best drifting grating)
# excluded. Cells with no significant eigenvector are left out of Figure 2E (legend).
# Natural image ensemble: 24,000 patches of 12 x 12 pixels from the van Hateren and Ruderman movie
# database, in random order; three distinct ensembles; mean removed and every image scaled to a
# root-mean-square contrast of 0.32, with luminance coded from -1 to 1. Each image was shown for five
# frames at 120 Hz (24 Hz, printed as 41.8 ms per image, 16.7 min per ensemble); two to four repeats.
# Random stimulus ensemble: made for each cell, 24,000 frames matched frame by frame to the natural
# images in global contrast and in the contrast of the cell's significant eigenvectors, otherwise
# random, with an essentially flat power spectrum. Random stimuli built in another way (for example
# with the natural power spectrum, or natural phases with a flat spectrum) are not this ensemble.
# Drifting gratings: measured orientation and spatial frequency tuning. The Methods give no grating
# parameters and refer to Touryan et al. (2002) for animal procedures only.
#
# METHOD THE PAPER FIXES (referred to below as "the paper's STC")
# M1. Spike-triggered ensemble: the image one stimulus frame (41.8 ms) before each spike (Results,
#     paragraph 1; Figure 1), only at that delay, over all two to four repeats.
# M2. Whitening (Modified STC Analysis for Natural Images): Sw = S U D, with U and l the eigenvectors
#     and eigenvalues of the stimulus correlation matrix and D = diag(1/sqrt(l)). Only the
#     eigenvectors with the largest l, up to a cutoff given as a percentage of 144, are normalized
#     (35% is 50 of 144). Eigenvectors of the spike-triggered correlation matrix C = (1/N) sum of
#     Sm Sn are taken in the whitened space and returned to pixels as V = Vw' D U^-1.
# M3. Significant eigenvectors (Identification of Significant Eigenvectors; Figure 2A and 2B), both
#     criteria required. First, the eigenvalue is above the mean + 10 SD of the control eigenvalues
#     from 50 random spike trains with the same number of spikes. Second, take the differences
#     between neighboring eigenvalues; the control interval is the mean +/- 10 SD of the differences
#     among eigenvalues that did not pass the first criterion; when the difference between ranks k
#     and k+1 is beyond the interval, ranks 1 to k pass.
# M4. Feature contrast is the dot product of the unit-norm eigenvector and the image divided by
#     sqrt(144). The contrast-response function is the mean rate at the M1 delay at each feature
#     contrast, fitted by r(x) = b|x|^g + r0 for positive and negative contrasts separately.
# M5. Derived tuning (Prediction of Tuning Properties): dot products of each eigenvector with
#     sinusoidal gratings over orientations at the subunit's optimal spatial frequency (or over
#     spatial frequencies), converted to a response by the contrast-response function; with two or
#     more significant eigenvectors, the curves of the first two are added. A Gaussian fitted to each
#     orientation curve gives the preferred orientation (peak) and bandwidth (width at half height).
#
# DETAILS THE PAPER LEAVES OPEN, WITH THE READINGS IT ALLOWS
# O1. Cutoff of the main analysis. 35% is said to be the reasonable compromise for the population and
#     is the only value named for population results besides 60% in the random-stimulus comparison;
#     the text does not say outright that Figures 2 to 4 and 6 use it. Reading: 35%. The result at
#     60% is shown as a variant.
# O2. How components beyond the cutoff are treated. They are "not normalized", and Figure 5A shows
#     them present but attenuated. Readings: (a) their entry in D is 1, with S in the units -1 to 1;
#     (b) their entry in D is the value at the cutoff, 1/sqrt(l at the cutoff), so that the scale is
#     continuous. Setting them to zero contradicts Figure 5A and is not a reading.
#     Removing each image's mean leaves 143 components; a component with zero variance is dropped.
# O3. Random spike trains: "random spike timing" with the same number of spikes. Standard choice:
#     each spike is assigned to an image presentation uniformly at random. Seed free.
#     Control mean and SD are taken per rank, as the lines of Figure 2A vary with rank.
# O4. "Significantly correlated" between repeats: no test or threshold is given. Readings: (a) the
#     Pearson correlation of spike counts per image between repeats has p < 0.05; (b) no cell is
#     removed on this ground.
# O5. Bins of the contrast-response function: Figure 3B shows about 15 equally spaced bins from
#     -0.08 to 0.08. Readings: (a) equal-width bins as in Figure 3B; (b) bins with equal numbers of
#     images. Whether the fit is weighted is not said; unweighted is used, weighting by 1/SEM shown.
# O6. Grating phase in M5 is not given. Readings: (a) the response is averaged over all phases, as
#     for the mean rate to a drifting grating; (b) the phase giving the largest dot product is used.
#     The grating contrast is not given either. Readings: (a) root-mean-square contrast 0.32, as the
#     images; (b) contrast scaled so that the largest feature contrast equals the largest one measured.
# O7. Spatial profile along the axis perpendicular to the preferred orientation (Figure 3A).
#     Readings: (a) the eigenvector summed along the preferred orientation; (b) a cut through the
#     center of its envelope.
# O8. The 1000 validation frames (Figure 6): which ones is not given. Readings: (a) the last 1000;
#     (b) the first 1000; (c) the mean over all 24 held-out blocks of 1000.
# O9. The prediction from the linear RF (Figure 6B). Readings: (a) the linear RF's dot product with
#     each image; (b) that value passed through the linear RF's own contrast-response function,
#     fitted on the 23,000 training frames as in M4.
# O10. The tests behind the p-values of the natural against random comparison are not named. Readings:
#     (a) Wilcoxon signed rank, the only test the paper names, on the 14 pairs; (b) paired t-test.
#     Two-sided, 0.05.
# Thresholds in criteria that the paper does not give are marked there as this file's own.
schema_version: 2
paper: doi:10.1016/j.neuron.2005.01.029
claims:
- id: fig2e-two-significant-eigenvectors
  statement: Most complex cells (18 of 25) have two significant eigenvectors in the spike-triggered
    correlation analysis of their responses to natural images.
  source: Results, Subunits of Complex Cell RFs, paragraph 1; Figure 2E
  quote: The majority of the complex cells that we analyzed (18/ ... 25) had two significant
    eigenvectors (Figure 2E)
  expected:
  - quantity: fraction of cells with exactly two significant eigenvectors (18/25)
    value: 0.72
    tolerance: 0.072
  criterion: The paper's STC (M1 to M3) on the natural image responses of each complex cell that
    passes the Recording selection, at the 35% cutoff (O1), under both readings of O2 and of O4.
    The denominator is the cells with at least one significant eigenvector (Figure 2E legend).
    Reproduced when the fraction is within tolerance; partially reproduced (this file's rule) when
    two is the most common number and holds for more than half of the cells but the fraction is
    outside tolerance.
- id: fig2e-one-or-more-than-two
  statement: A few complex cells have only one significant eigenvector (4 of 25), and a few have more
    than two (3 of 25).
  source: Results, Subunits of Complex Cell RFs, paragraph 1; Figure 2E
  quote: For a few complex cells (4/25), we found only one ... significant eigenvector ... For the
    cells with more than two significant eigenvectors (3/25)
  expected:
  - quantity: fraction of cells with one significant eigenvector (4/25)
    value: 0.16
    tolerance: 0.04
  - quantity: fraction of cells with more than two significant eigenvectors (3/25)
    value: 0.12
    tolerance: 0.04
  criterion: Same analysis and denominator as fig2e-two-significant-eigenvectors. The tolerance is one
    cell in 25, as 10% of these counts is less than one cell.
  depends_on:
  - fig2e-two-significant-eigenvectors
- id: fig2c-oriented-on-off-subregions
  statement: The significant eigenvectors have oriented ON and OFF subregions, resembling the receptive
    fields of simple cells.
  source: Results, paragraph 1 (before Subunits of Complex Cell RFs); Figure 2C
  quote: These eigenvectors exhibit oriented ON and OFF sub ... regions, resembling the RFs of simple
    cells
  criterion: The paper shows this with example eigenvectors and gives no measure. All significant
    eigenvectors are shown as images (M1 to M3, 35% cutoff). As a measure, the orientation tuning
    derived from the first two eigenvectors (M5) is fitted with a Gaussian. Reproduced (this file's
    rule) when for most cells the derived bandwidth is below 90 degrees, the range of Figure 4B, and
    the profile perpendicular to the preferred orientation (O7) has at least one positive and one
    negative lobe.
  depends_on:
  - fig2e-two-significant-eigenvectors
- id: fig2d-linear-rf-no-structure
  statement: The linear receptive field computed with a modified spike-triggered average fails to reveal
    the spatial structure of the complex cell receptive field.
  source: Results, paragraph 1 (before Subunits of Complex Cell RFs); Figure 2D
  quote: In contrast, the linear RF measured with a ... modified STA analysis (Theunissen et al., 2000)
    failed ... to reveal the spatial structure of the complex cell RF
  criterion: The linear RF is the mean of the spike-triggered images (M1) corrected for the stimulus
    correlations with the same normalization and cutoff as the STC (Discussion, which names the
    cutoff as also used in modified STA methods). The paper judges the absence of structure by eye
    and names no test. The linear RFs are shown beside the eigenvectors, and as a measure (this
    file's own) the largest absolute pixel of each is compared with the mean + 10 SD of the same
    quantity from 50 random spike trains, the control of M3. Reproduced when most cells with
    significant eigenvectors have a linear RF within that control; the fraction is reported.
  depends_on:
  - fig2e-two-significant-eigenvectors
- id: fig3a-gabor-profiles
  statement: For cells with two significant eigenvectors, the profiles perpendicular to the preferred
    orientation are well approximated by Gabor functions, with similar spatial frequencies for the two.
  source: Results, Subunits of Complex Cell RFs, paragraph 1; Figure 3A
  quote: the significant eigenvectors along the axis perpendicular to the preferred orientation and
    found them to be ... well approximated by Gabor functions (Figure 3A). In all ... cases, the Gabor
    fits for the two significant ... eigenvectors exhibited similar spatial frequencies
  criterion: Cells with exactly two significant eigenvectors (35% cutoff). A Gabor function is fitted
    to each profile (both readings of O7), separately for the two eigenvectors, as the paper compares
    their fitted frequencies. The paper gives no measure of fit or of similarity. Reproduced (this
    file's rule) when the median variance explained by the fits is at least 0.8 and the two fitted
    frequencies differ by less than 20% of their mean in most cells; both distributions are shown.
  depends_on:
  - fig2e-two-significant-eigenvectors
- id: fig3a-quadrature-phase
  statement: The Gabor fits of the two significant eigenvectors of a cell differ in spatial phase by
    about 90 degrees (89.5 +/- 5.8, mean +/- SD).
  source: Results, Subunits of Complex Cell RFs, paragraph 1; Figure 3A
  quote: eigenvectors exhibited similar spatial frequencies, but a phase ... difference of approximately
    90° (89.5° ± 5.8°, mean ±
  expected:
  - quantity: mean phase difference between the two eigenvectors
    value: 89.5
    tolerance: 5.8
    unit: degrees
  criterion: Cells with exactly two significant eigenvectors, Gabor fits as in fig3a-gabor-profiles.
    The absolute phase difference is folded to 0 to 180 degrees, as the sign of an eigenvector is
    arbitrary. The paper does not say what the phase is measured from. Readings are (a) the two
    Gabors share one center and width, and phases are measured from that center; (b) centers and
    widths are fitted separately, and both phases are measured from a common point on the axis. The
    tolerance is the paper's SD. The SD over cells is reported.
  depends_on:
  - fig3a-gabor-profiles
- id: fig3b-polarity-invariant-response
  statement: In all cells the firing rate increases with feature contrast at both positive and negative
    polarities.
  source: Results, Subunits of Complex Cell RFs, paragraph 2; Figure 3B
  quote: For all cells, the firing rate was found to increase ... with feature contrast at both positive
    and negative ... polarities
  criterion: Contrast-response functions of each significant eigenvector as in M4, under both readings
    of O5, from all repeats. An increase is a fit with b > 0 and g > 0 at that polarity. The paper
    names no test. Reproduced when this holds at both polarities for the significant eigenvectors of
    every cell; partially reproduced (this file's rule) when it holds for at least 90% of cells.
  depends_on:
  - fig2e-two-significant-eigenvectors
- id: fig3b-exponent
  statement: The mean exponent of the power functions fitted to the feature contrast-response functions
    is 1.65 +/- 0.35.
  source: Results, Subunits of Complex Cell RFs, paragraph 2; Figure 3B
  quote: For these complex cells, the mean expo ... nent (g) was 1.65 ± 0.35
  expected:
  - quantity: mean exponent g
    value: 1.65
    tolerance: 0.35
  criterion: Fits as in fig3b-polarity-invariant-response. The tolerance is the spread the paper prints,
    which it does not name as SD or SEM. What is averaged is not said. Readings are (a) the mean over
    all fits (cells, eigenvectors and polarities); (b) the mean over cells of each cell's mean
    exponent.
  depends_on:
  - fig3b-polarity-invariant-response
- id: fig4b-preferred-orientation
  statement: The preferred orientation derived from the significant eigenvectors closely matches the one
    measured with drifting gratings (r = 0.996, mean absolute difference 3.6 degrees, 25 cells).
  source: Results, Prediction of Tuning Properties and Responses to Natural Images, paragraph 1; Figure 4B
    (upper plot)
  quote: matched the measured tuning in both the preferred orientation (Figure 4B ... upper plot, r =
    0.996; mean absolute difference = 3.6°)
  expected:
  - quantity: correlation of derived and measured preferred orientation
    value: 0.996
    tolerance: 0.0996
  - quantity: mean absolute difference in preferred orientation
    value: 3.6
    tolerance: 0.36
    unit: degrees
  criterion: Derived tuning as in M5 at the 35% cutoff, under the readings of O2 and O6; measured
    tuning from the drifting grating responses; both fitted with a Gaussian. Differences are taken on
    the 180 degree circle. Whether r treats orientation as circular is not said; the reading is the
    Pearson r on angles from 0 to 180 degrees as plotted in Figure 4B, with the circular correlation
    shown as a variant. Reproduced when both values are within tolerance or the difference is smaller
    than 3.6 degrees with r within tolerance.
  depends_on:
  - fig2e-two-significant-eigenvectors
- id: fig4b-tuning-bandwidth
  statement: The orientation tuning bandwidth derived from the significant eigenvectors correlates with
    the measured one (r = 0.71, mean absolute difference 6.3 degrees, 25 cells).
  source: Results, Prediction of Tuning Properties and Responses to Natural Images, paragraph 1; Figure 4B
    (lower plot)
  quote: and the tuning bandwidth (Figure ... lower plot, r = 0.71; mean absolute difference = ... 6.3°)
  expected:
  - quantity: correlation of derived and measured bandwidth
    value: 0.71
    tolerance: 0.071
  - quantity: mean absolute difference in bandwidth
    value: 6.3
    tolerance: 0.63
    unit: degrees
  criterion: As in fig4b-preferred-orientation, with the bandwidth as the width at half height of the
    fitted Gaussian. Half height is read (a) above the fitted baseline or (b) above zero, as the paper
    does not say whether the Gaussian has an offset. Reproduced when both values are within tolerance.
  depends_on:
  - fig2e-two-significant-eigenvectors
- id: fig4-tuning-curve-dot-product
  statement: The derived and measured orientation tuning curves of each cell have a dot product of 0.95
    +/- 0.04 (mean +/- SD, 25 cells).
  source: Results, Prediction of Tuning Properties and Responses to Natural Images, paragraph 1
  quote: The dot product between the derived and the measured tuning curves for each cell was 0.95 ± 0.04
    (mean ± SD, n = 25)
  expected:
  - quantity: mean dot product of derived and measured tuning curves
    value: 0.95
    tolerance: 0.04
  criterion: Curves as in fig4b-preferred-orientation, at the orientations measured, each scaled to unit
    length before the dot product (the paper does not state the scaling, but a mean of 0.95 with an
    upper limit of 1 implies it). Whether a baseline is removed first is not said; the readings are
    (a) curves as they are and (b) the minimum of each subtracted. The tolerance is the paper's SD.
  depends_on:
  - fig2e-two-significant-eigenvectors
- id: fig5b-subregions-widen-at-low-cutoff
  statement: As the normalization cutoff decreases, the ON and OFF subregions and the envelope of the
    eigenvectors widen systematically, while their orientation stays constant.
  source: Results, Prediction of Tuning Properties and Responses to Natural Images, paragraph 2; Figure 5B
  quote: orientations of the eigenvectors remained constant, the ... widths of the ON and OFF subregions
    and the size of ... the RF envelope increased systematically with the ... decreasing cutoff value
  criterion: Shown in the paper for one example cell. The eigenvectors are computed at the cutoffs of
    Figure 5A (60%, 40% and 20%). From the Gabor fits of fig3a-gabor-profiles, subregion width is half
    the period and envelope size is the width of the Gaussian. Reproduced (this file's rule) when the
    median over cells of both increases from 60% to 40% to 20%. The change of orientation is judged in
    fig5c-orientation-tuning-stable.
  depends_on:
  - fig2e-two-significant-eigenvectors
- id: fig5c-orientation-tuning-stable
  statement: The orientation tuning derived from the eigenvectors varies only slightly with the
    normalization cutoff.
  source: Results, Prediction of Tuning Properties and Responses to Natural Images, paragraph 2; Figure 5C
  quote: that while the derived orientation tuning varied only ... slightly, spatial frequency tuning was
    more sensitive to ... the cutoff parameter
  criterion: Derived orientation tuning (M5) at the cutoffs 60%, 40% and 20% of Figure 5. The paper gives
    no measure of "slightly" and no test. Reproduced (this file's rule) when the median over cells of
    the absolute change in preferred orientation from 60% to 20% is no larger than 3.6 degrees, the
    paper's own mean difference between derived and measured orientation.
  depends_on:
  - fig2e-two-significant-eigenvectors
- id: fig5d-spatial-frequency-bias
  statement: At low cutoff values the derived spatial frequency tuning is biased toward low frequencies.
  source: Results, Prediction of Tuning Properties and Responses to Natural Images, paragraph 2; Figure 5D
  quote: noise amplification, but the derived spatial frequency ... tuning was biased toward low
    frequencies (Figure 5D)
  criterion: Peak of the derived spatial frequency tuning (M5) at the cutoffs 60%, 40% and 20%. The paper
    names no test. Reproduced (this file's rule) when the median peak frequency over cells is lower at
    20% than at 60% and most cells change in that direction. The measured tuning from gratings, where
    available, is shown for comparison, as in Figure 5D.
  depends_on:
  - fig2e-two-significant-eigenvectors
- id: fig6a-prediction-below-upper-bound
  statement: For most cells the responses to natural images predicted from the significant eigenvectors
    correlate with the measured responses less than the estimated upper bound allows.
  source: Results, Prediction of Tuning Properties and Responses to Natural Images, paragraph 3; Figure 6A
  quote: For most cells the prediction based on the eigen ... vectors did not reach the upper bound,
    indicating that ... the significant eigenvectors did not account for all of
  criterion: Eigenvectors and contrast-response functions computed from 23,000 frames, prediction by
    adding the responses of the first two significant eigenvectors, and correlation with the measured
    response averaged over repeats on the other 1000 frames (O8). Upper bound as in Estimation of Upper
    Bound, r^2(A, R_M) = 2 / (1 + sqrt(1 / r^2(R_1, R_2))), with R_1 and R_2 the averages of two halves
    of the M repeats, averaged over all possible splits when M > 2; its square root is compared with
    the correlation. The equation needs an even M, and the paper does not say what was done with
    three repeats; the reading is to use pairs of repeats. Whether the bound uses all frames or
    the 1000 is not said; both are run. Reproduced when more than half of the cells lie below the bound.
  depends_on:
  - fig2e-two-significant-eigenvectors
- id: fig6b-eigenvectors-beat-linear-rf
  statement: The prediction of responses to natural images from the significant eigenvectors is better than
    that from the linear receptive field for most complex cells (p < 0.0001, Wilcoxon signed rank test).
  source: Results, Prediction of Tuning Properties and Responses to Natural Images, paragraph 3; Figure 6B
  quote: the prediction based on the significant eigenvectors ... was better than that based on the linear
    RF computed ... for the population, p < 0.0001, Wilcoxon ... signed rank test
  statistics:
  - test: Wilcoxon signed rank test
    p: 0.0001
    p_relation: "<"
  criterion: Correlation coefficients on the 1000 validation frames, as in
    fig6a-prediction-below-upper-bound, for the eigenvector prediction and for the linear RF of
    fig2d-linear-rf-no-structure computed from the same 23,000 frames, under the readings of O8 and O9.
    Reproduced when the eigenvector prediction is higher in more than half of the cells and the
    Wilcoxon signed rank test over cells gives p < 0.05. With fewer cells than in the paper p < 0.0001
    may be out of reach, so the paper's bound is reported but not required.
  depends_on:
  - fig2e-two-significant-eigenvectors
- id: fig7-firing-rate-not-different
  statement: The mean firing rate does not differ significantly between natural images and contrast-matched
    random stimuli (p > 0.50).
  source: Results, RFs Measured with Natural Images and Random Stimuli, paragraph 1
  quote: mean firing rate (p > 0.50) or the burst fraction ... although we found no significant difference
    in either the
  statistics:
  - p: 0.5
    p_relation: ">"
    n: 14 complex cells
  criterion: A claim of absence. Mean rate of each cell over the natural and over the contrast-matched
    random ensemble, compared across cells. The paper does not name its test (O10); the Wilcoxon signed
    rank test, the one it names elsewhere, decides, and the paired t-test is shown. Reproduced when p
    is 0.05 or more, not reproduced when it is below. The size of the difference is reported.
- id: fig7-burst-fraction-not-different
  statement: The burst fraction does not differ significantly between natural images and contrast-matched
    random stimuli (p > 0.95).
  source: Results, RFs Measured with Natural Images and Random Stimuli, paragraph 1
  quote: or the burst fraction (defined ... as the fraction of spikes within groups of two or more ...
    p > 0.95)
  statistics:
  - p: 0.95
    p_relation: ">"
    n: 14 complex cells
  criterion: A claim of absence. Burst fraction is the fraction of spikes within groups of two or more
    spikes with interspike intervals of 8 ms or less. Test and decision as in
    fig7-firing-rate-not-different.
- id: fig7-signal-to-noise-higher-natural
  statement: The signal-to-noise ratio of the responses, measured as the correlation between repeats of the
    same stimulus, is noticeably higher for natural images than for contrast-matched random stimuli,
    though not significantly (p = 0.057).
  source: Results, RFs Measured with Natural Images and Random Stimuli, paragraph 1
  quote: the signal-to-noise ratio of ... the responses (measured by the correlation coefficient ... between
    repeated trials of the same stimulus) was noticeably higher for the natural images than for the
    contrast-matched random stimuli (although not statistically ... p = 0.057)
  statistics:
  - p: 0.057
    n: 14 complex cells
  criterion: For each cell and ensemble, the Pearson correlation of the responses to repeats, averaged over
    pairs of repeats. The response bin is not given; the reading is spike counts per image (41.8 ms), the
    unit of the paper's other response measures. Reproduced when the median over cells is higher for
    natural images; the p-value is reported under both readings of O10 and does not decide, as the
    paper's own is not significant.
- id: fig7-success-rate
  statement: Natural images are more effective for mapping complex cells. Significant eigenvectors were found
    in all 14 cells with natural images but in only 6 of the 14 with random stimuli.
  source: Results, RFs Measured with Natural Images and Random Stimuli, paragraph 1
  quote: natural images allowed a higher success rate in mapping ... significant eigenvectors were found for
    all the cells ... from their responses to natural images, whereas with ... the random stimuli,
    significant eigenvectors were identified only for 6 of the 14 cells
  expected:
  - quantity: fraction of cells with significant eigenvectors, natural images (14/14)
    value: 1.0
    tolerance: 0.1
  - quantity: fraction of cells with significant eigenvectors, random stimuli (6/14)
    value: 0.429
    tolerance: 0.072
  criterion: Cells tested with both ensembles. Natural images, the paper's STC at the 35% cutoff. Random
    stimuli, STC without whitening (STC Analysis for White-Noise Stimuli). Which significance criteria
    were used for the random stimuli is not said outright. Readings are (a) the first criterion of M3
    only, as Identification of Significant Eigenvectors says is enough for white noise; (b) both. The
    tolerance for random stimuli is one cell in 14, as 10% is less than one cell. Partially reproduced
    (this file's rule) when the fraction is higher for natural images but a value is outside tolerance.
- id: fig7c-preferred-orientation-agrees
  statement: For the six cells with significant eigenvectors under both stimuli, the spatial structure and the
    derived tuning are comparable; preferred orientation agrees (r = 0.998, mean absolute difference 3.3
    degrees).
  source: Results, RFs Measured with Natural Images and Random Stimuli, paragraph 1; Figure 7B and 7C
  quote: For these six cells, the ... spatial structure of the eigenvectors (Figure 7B) and the ... derived
    tuning properties (Figure 7C) were comparable ... For preferred orientation, r = 0.998 and the mean
    absolute difference = 3.3°
  expected:
  - quantity: correlation of preferred orientation, natural against random
    value: 0.998
    tolerance: 0.0998
  - quantity: mean absolute difference in preferred orientation
    value: 3.3
    tolerance: 0.33
    unit: degrees
  criterion: Cells with significant eigenvectors under both ensembles (fig7-success-rate). Preferred
    orientation from the derived tuning (M5, O6) of each ensemble, natural images at 35% cutoff as in
    Figure 7B, differences on the 180 degree circle. Reproduced when r is within tolerance and the mean
    difference is within tolerance or smaller. The eigenvectors are shown side by side; the paper gives
    no measure of their similarity, so they do not decide.
  depends_on:
  - fig7-success-rate
- id: fig7c-spatial-frequency-depends-on-cutoff
  statement: Preferred spatial frequencies from natural images and random stimuli are highly correlated, with a
    regression slope that depends on the cutoff (35%, r = 0.993 and slope 0.52; 60%, r = 0.999 and slope
    0.85).
  source: Results, RFs Measured with Natural Images and Random Stimuli, paragraph 1
  quote: with 35% cutoff, r = 0.993 and least-squares regression ... slope = 0.52; with 60% cutoff, r = 0.999
    and slope = ... 0.85
  expected:
  - quantity: correlation of preferred spatial frequency, 35% cutoff
    value: 0.993
    tolerance: 0.0993
  - quantity: regression slope, 35% cutoff
    value: 0.52
    tolerance: 0.052
  - quantity: correlation of preferred spatial frequency, 60% cutoff
    value: 0.999
    tolerance: 0.0999
  - quantity: regression slope, 60% cutoff
    value: 0.85
    tolerance: 0.085
  criterion: Same cells as fig7c-preferred-orientation-agrees, peak of the derived spatial frequency tuning,
    natural images at 35% and at 60% cutoff. Which variable is regressed on which is not said. Readings are
    (a) natural on random, which fits the stated bias of natural image RFs toward low frequencies; (b)
    random on natural. The regression has an intercept in the main reading, and a fit through the origin
    is a further reading. Partially reproduced (this file's rule) when both correlations are within
    tolerance and the slope is nearer 1 at 60% than at 35% but a slope is outside tolerance.
  depends_on:
  - fig7-success-rate
- id: fig7-linear-rf-no-structure
  statement: For the 14 cells tested with both ensembles, the linear receptive fields from either random stimuli
    or natural images show no clear spatial structure.
  source: Results, RFs Measured with Natural Images and Random Stimuli, paragraph 1
  quote: For these 14 cells, the ... linear RFs computed from the responses to either random stimuli or natural
    images (see Figure 2D) exhibited ... no clear spatial structure
  criterion: As in fig2d-linear-rf-no-structure, for each ensemble. For the random stimuli the linear RF is the
    plain spike-triggered average, as their power spectrum is essentially flat (Random Stimulus Ensemble).
    Reproduced when most cells are within the control for both ensembles.
- id: fig8e-no-suppressive-eigenvectors
  statement: No complex cell has a significant suppressive eigenvector, that is, no eigenvalue is significantly
    smaller than control.
  source: Discussion, paragraph 2; Figure 8E
  quote: no eigenvalues were significantly smaller than control, and the eigenvectors with lowest eigenvalues
    (larger circles) lacked spatial structure. This was also ... true for all other complex cells in the
    present ... study
  criterion: A claim of absence, judged on the paper's own criteria (M3) applied to the low end of the spectrum
    of the natural image responses. A suppressive eigenvector is significant when its eigenvalue is below
    the mean - 10 SD of the control and it stands apart by the difference between neighboring eigenvalues.
    The cutoff is 100%, as the Figure 8B legend sets it to detect suppressive subunits; that Figure 8E
    uses the same is not said, and 35% is shown as a variant. Reproduced when no cell has one, not
    reproduced when any does. Cells with eigenvalues below the first bound alone are reported.
- id: fig8bc-simulated-suppression-needs-spikes
  statement: In a simulated complex cell with two excitatory and two suppressive subunits, the analysis recovers
    the suppressive subunits at 15 spikes/s but not at 2 spikes/s.
  source: Discussion, paragraph 2; Figure 8A to 8C
  quote: At a lower firing rate (2 spikes/s), STC ... analysis failed to isolate the suppressive ei ... STC is
    well suited for detecting ... a small number of subunits that strongly affect the re
  criterion: Simulation on the natural image ensemble. Model of Figure 8A, R = sum of F(k.s) over the excitatory
    subunits divided by sigma + sum of F_j(k_j.s) over the suppressive ones, scaled to a mean of 15 or 2
    spikes/s; analysis at 100% cutoff, significance as in fig8e-no-suppressive-eigenvectors. Subunit shapes
    can be read only from the images of Figure 8A (two excitatory Gabors 90 degrees apart in phase, two
    suppressive ones at the orthogonal orientation). The functions F, sigma, the spike generator and the
    amount of data are not given. Readings are F as a square (energy model) or a power with the mean
    exponent 1.65; Poisson spikes; two to four repeats of 24,000 images; sigma is varied and every value
    shown. Reproduced when two suppressive eigenvectors are significant at 15 spikes/s and none at 2.
- id: fig8d-many-suppressive-subunits-missed
  statement: With 30 suppressive subunits in the model cell, the analysis fails to isolate the suppressive
    eigenvectors even at 15 spikes/s.
  source: Discussion, paragraph 2; Figure 8D
  quote: For a model cell with a firing rate of 15 ... spikes/s but 30 suppressive subunits, STC ... analysis
    failed to isolate the suppressive
  criterion: As in fig8bc-simulated-suppression-needs-spikes at 15 spikes/s, with 30 suppressive subunits. Their
    shapes are not given or shown; the reading is Gabors that tile orientation, phase and position with the
    total suppression kept equal to that of the two-subunit model. Reproduced when no suppressive
    eigenvector is significant.
  depends_on:
  - fig8bc-simulated-suppression-needs-spikes
- id: methods-spatiotemporal-same-profile
  statement: In a subset of cells with a high signal-to-noise ratio, the full spatiotemporal analysis does not
    significantly change the spatial profile of the significant eigenvectors.
  source: Experimental Procedures, Identification of Significant Eigenvectors, paragraph 2
  quote: noise ratio in their responses, we found that performing the full ... spatiotemporal analysis did not
    significantly change the spatial ... profile of the significant eigenvectors
  criterion: The paper shows no data for this and gives neither the subset, the number of frames, nor a test.
    Cells are ranked by the correlation between repeats and the upper half is used. The STC is run on the
    images at one, two and three frames before the spike together, and the spatial profile at the 41.8 ms
    frame is compared with the eigenvectors of the spatial analysis. Reproduced (this file's rule) when the
    median absolute correlation between the two is at least 0.9. All of these choices are this file's, so
    the outcome rests on an assumption.
  depends_on:
  - fig2e-two-significant-eigenvectors
- id: figs1-normalization-needed
  statement: Without normalizing the natural images by their power spectrum, the analysis does not identify the
    subunits of a simulated complex cell; with it, it does.
  source: Experimental Procedures, Modified STC Analysis for Natural Images, paragraph 1 (Figure S1, not read)
  quote: As shown in Figure S1, normalization is crucial for the ... successful identification of the model cell
    subunits
  criterion: Figure S1 was not supplied, so its model and results are not known. From the main text alone, a model
    complex cell responds to the natural image ensemble, and the STC is run with and without the whitening of
    M2. The reading for the model is the energy model of the Discussion with two excitatory Gabor subunits 90
    degrees apart (Figure 8A). Reproduced (this file's rule) when the two significant eigenvectors span the
    model subunits with normalization (each subunit's projection on them at least 0.9) and do not without it.
- id: figs2-second-criterion-reduces-false-positives
  statement: With natural images, the first significance criterion alone gives many false positives in simulated
    cells, and adding the second makes the identification more reliable.
  source: Experimental Procedures, Identification of Significant Eigenvectors, paragraph 1 (Figure S2, not read)
  quote: a significant number of false positives (Figure S2). Our simulation ... studies showed that adding the
    second criterion significantly im ... proves the reliability of the identification procedure
  criterion: Figure S2 was not supplied, so its model and results are not known. From the main text alone, the model
    cell of figs1-normalization-needed is analysed at the 35% cutoff over repeated simulations. False
    positives are significant eigenvectors beyond the two of the model. Reproduced when the first criterion
    alone gives more false positives than both criteria together, with the two true subunits still found.
E
python tools/claims_check.py claims/touryan-2005.yaml paper/10.1016-j.neuron.2005.01.029.txt; grep -n -i 'rather\|—' claims/touryan-2005.yaml; grep -c 'statistics:' claims/touryan-2005.yaml; grep -c '  criterion:' claims/touryan-2005.yaml; grep -c '  expected:' claims/touryan-2005.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/touryan-2005.yaml` with 29 claims. The quote checker reports 29 quotes, 4 statistical values and 0 problems.

**Text read**
- I read the version of record in full: main text and Experimental Procedures. I also opened PDF pages 3 to 7, 9 and 10 for Figures 2 to 8 and the garbled equations.
- **Supplement missing:** Figures S1 and S2 (simulations of model cells) are not under `paper/`. No result on recorded cells rests on them, so I went on. If you read the stop rule more strictly, supply the supplement. The two claims about it, `figs1-normalization-needed` and `figs2-second-criterion-reduces-false-positives`, are written from the main text and say so.
- The paper links to no code. I read the pvc-2 readme as a description only and opened no data.

**Counts**
- All 29 claims have a quote and a criterion.
- 10 have expected values.
- 4 have statistics. The paper's other support is r values, means and SDs without tests.

**Details left open, with the readings named** (O1 to O10 in the header, the rest in the criteria)

| Detail | Readings |
|---|---|
| Cutoff of the main analysis | 35%, with 60% as a variant |
| Components beyond the cutoff | Left at unit scale, or scaled by the value at the cutoff |
| Timing of random spike trains | Uniform at random (a standard choice) |
| "Significantly correlated" repeats | Pearson p < 0.05, or no exclusion |
| Contrast-response bins | Equal width, or equal count |
| Grating phase | Averaged over phases, or best phase |
| Grating contrast | RMS 0.32, or matched to the measured range |
| Spatial profile | Summed along the preferred orientation, or a cut through the center |
| Phase reference for the Gabor fits | Shared center, or a common point on the axis |
| Mean exponent | Over all fits, or per cell |
| Bandwidth half height | Above baseline, or above zero |
| Tuning curve dot product | Curves as they are, or minimum subtracted |
| 1000 validation frames | Last, first, or all held-out blocks |
| Linear prediction | Plain dot product, or through its contrast-response function |
| Upper bound frames | All frames, or the 1000 |
| Tests in the natural against random comparison | Wilcoxon signed rank, or paired t-test |
| Significance criteria for random stimuli | First criterion only, or both |
| Spatial frequency regression | Natural on random, or the reverse; with or without intercept |

**Missing from the paper that claims needed**
- **Gratings:** no parameters for the drifting gratings.
- **Figure 8 simulations:** no response functions, sigma, spike generator, or shapes of the 30 suppressive subunits.
- **Spatiotemporal check:** no subset, number of frames or test. That outcome will rest on an assumption.
- **Qualitative findings:** no measure for "well approximated", "slightly" or "no clear spatial structure". The thresholds I set are marked as this file's own.

**For the author run:** the paper's random stimuli were made for each cell, matched in contrast, with a flat spectrum. The readme describes natural-phase and random-phase images instead, so the Figure 7 claims may not be testable on pvc-2.

## End of run

22 turns, 3 minutes, $1.41 at API prices, result: success.
