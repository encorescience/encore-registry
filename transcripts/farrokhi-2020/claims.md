# farrokhi-2020 · claims · run 51076591623

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la . paper claims docs tools | head -120; wc paper/*.txt docs/protocol.md claims/fouke-2025.yaml
```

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
 "file_path": "paper/10.1088-1741-2552-ab848b.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; cat paper/mc-1.data-description.txt; cat papers/datasets/farrokhi-2020.yaml; ls claims | grep -i -E "farrokhi|mc-1"; cat tools/claims_check.py | head -80; which pdftoppm; grep -rl "mc-1" papers | head; ls schemas
```

Result: not kept, because it reads the paper's text.

**Agent**

The paper links no code and no supplement. I'll check the schema and the figures whose content the text loses.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; sed -n 80,200p tools/claims_check.py; grep -n -i "farrokhi\|mc-1" -A12 papers/manifest.yaml | head -60; cat papers/match/crcns-mc-1.yaml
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
[... 396 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1088-1741-2552-ab848b.pdf",
 "pages": "5-6,9,13-24"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/fig; python -c "import fitz" 2>&1; python -c "import pypdfium2" 2>&1; python -c "import matplotlib,PIL" 2>&1; which mutool gs convert; pip download --no-deps pymupdf -d $TMPDIR/dl 2>&1 | tail -2
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import fitz
ModuleNotFoundError: No module named 'fitz'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pypdfium2
ModuleNotFoundError: No module named 'pypdfium2'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import matplotlib,PIL
ModuleNotFoundError: No module named 'matplotlib'
Saved /tmp/claude-1001/dl/pymupdf-2.3-cp311-abi3-manylinux_2_28_x86_64.whl
Successfully downloaded pymupdf
```

**Agent calls Bash**

```bash
cd $TMPDIR && python -m venv v && v/bin/pip install -q pymupdf 2>&1 | tail -2; cat > r.py <<'E'
import pymupdf,sys
d=pymupdf.open(sys.argv[1]);print(len(d))
for p in (5,6,9,13,14,15,16,17,18,19,20,21,22,23,24): d[p-1].get_pixmap(dpi=130).save(f"{sys.argv[2]}/p{p}.png")
E
v/bin/python -I r.py paper/10.1088-1741-2552-ab848b.pdf fig; ls $TMPDIR/fig; echo $TMPDIR
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/p6.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/p13.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/p14.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/p15.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/p16.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/p17.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/p18.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/p20.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/p21.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/p22.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/p23.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/p24.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/p9.png"
}
```

Result: no output.

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/p19.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/p5.png"
}
```

Result: no output.

Result: no output.

**Agent**

Figure 1(c) numbers the electrodes, which the map claims need. I'll zoom in.

**Agent calls Bash**

```bash
cd $TMPDIR && cat > z.py <<'E'
import pymupdf,sys
d=pymupdf.open(sys.argv[1])
s=72/130
d[4].get_pixmap(dpi=500,clip=pymupdf.Rect(410*s,145*s,610*s,475*s)).save("fig/z1.png")
d[12].get_pixmap(dpi=330,clip=pymupdf.Rect(110*s,125*s,980*s,480*s)).save("fig/z4.png")
E
v/bin/python -I z.py paper/10.1088-1741-2552-ab848b.pdf
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/z1.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/z4.png"
}
```

Result: not kept, because it reads the paper's text.

Result: no output.

Result: no output.

## Prompt

[Image: original 2209x902, displayed at 2000x817. Multiply coordinates by 1.10 to map to original image.]

**Agent**

That message only carries image scaling, so I'm carrying on. The figures are read, and I'll write the claims file now.

**Agent calls Bash**

```bash
cat > claims/farrokhi-2020.yaml <<'EOF'
# Claims for Farrokhi & Erfanian (2020), J. Neural Eng. 17 026042, on CRCNS mc-1.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
# protocol as stated in docs/protocol.md. The dataset's data and files were not looked at; its
# published description was read only to know which experiments it holds.
#
# TEXT READ. The full text under paper/ (main text, Methods, all 15 figures). Its header calls it the
# version of record, but every page is stamped "AUTHOR SUBMITTED MANUSCRIPT - JNE-103206.R2", so it is
# the revised manuscript and page numbers below are its own. The paper cites no supplement and links no
# code ("customized algorithms written in MATLAB", Results, paragraph 1). Figures 1 to 15 were
# read from the PDF where the text loses their content.
#
# DATA THE PAPER USED (sections 2.1 to 2.3). One adult male rhesus macaque. A 64-channel subdural ECoG
# array over the RIGHT hemisphere, primary motor to frontal cortex, sampled at 1 kHz. Wrist position
# (X backward-forward, Y right-left, Z down-up) by motion capture at 50 Hz, z-scored within each session.
# Food retrieval from an experimenter at random locations, no cues.
#   ipsilateral     right hand, 10 sessions of 15 min; first 10 min training, last 5 min testing
#   contralateral   left hand, 10 sessions of 15 min; first 10 min training, last 5 min testing
#   bilateral       hands alternate every 2 min, 6 sessions of 12 min; first 8 min training, last 4 testing
#
# COMMON METHOD, cited in the criteria as D1 to D8. All from the paper.
# D1 Low-level features u (2.3, 2.4.1). Common average reference over the channels. For each channel an
#    autoregressive power spectrum (order 20, modified covariance) of a 1 s interval, stepped by 100 ms.
#    Power averaged in 7 bands, then log transformed: delta 0.3-5, theta-alpha 5-15, beta 15-30,
#    gamma1 30-50, gamma2 50-100, gamma3 100-200, hfECoG 200-400 Hz. Each feature z-scored with the
#    training data's mean and variance. 64 channels x 7 bands = 448 features. (The Introduction says
#    0.1 Hz for the lowest edge; the Methods' 0.3 Hz is followed.)
# D2 Unilateral features (2.4.2, 1; Figure 3a). One PLS per direction (X, Y, Z) from u to the hand
#    position, giving x; one more, PLSs, from u to the state label (0 idle, 1 movement), giving xs. PLS
#    order by 10-fold cross-validation, minimum decoding error of a linear model.
# D3 Bilateral features (2.4.2, 2; Figure 3b). For each band, three one-versus-all LDA filters on its 64
#    channels (right hand movement, left hand movement, idle); the 21 outputs are v. One PLS per hand and
#    direction from v to position, and PLSs from v to the label (1 right, 0 idle, -1 left).
# D4 State-based decoder (2.4.3, 2.5; Figure 3). Estimate = sum over states k of P(k|xs) fk(x). P(k|xs)
#    by Bayes rule from one Gaussian per state (equation 8) and P(k) = Nk/N (equation 9). fk is a linear
#    model fitted by least squares to the training samples of state k (equation 10). K = 2 unilateral,
#    K = 3 bilateral. EM for a single Gaussian per labelled state gives the sample mean and covariance.
# D5 PLSR (3.5, paragraph 1). Trained on u (unilateral) or v (bilateral), latent variables by 10-fold
#    cross-validation with minimum prediction error.
# D6 Kalman filter (3.5, paragraph 1; reference 77, Wu et al. 2006). Trained on the PLS features
#    (unilateral) or LDA+PLS features (bilateral).
# D7 Performance (equations 11 and 12), on the testing data. r is the Pearson correlation of measured and
#    estimated trajectory (the square root missing from the printed denominator is taken as a misprint);
#    NRMS is the root mean squared error over the range of the measured trajectory.
# D8 Tests (Results, paragraph 1). "The Wilcoxon rank-sum test and Friedman test followed by
#    Tukey-Kramer post-hoc test", significance at p < 0.05.
#
# DETAILS THE PAPER LEAVES OPEN, cited in the criteria as O1 to O8. No code settles them. For each the
# base reading is listed first; the others are varied one at a time from the base, not in every
# combination. The outcome is the one they all give; where they differ, protocol, Reader, step 3 applies.
# O1 How samples are labelled idle or movement. No rule or threshold is given. Readings: (a) movement is
#    the whole cycle, from leaving the rest position to returning to it (2.2; Figure 2, where "Resting" is
#    its own phase; the dashed lines of Figure 7 enclose whole excursions); (b) movement is any time the
#    hand moves, by its speed (Introduction, on reference 71, idle being "when hand has no movement").
#    The threshold for either is not given: the author fixes one per reading, the same for all sessions
#    and methods, before decoding, states it as an assumption, and shows a lower and a higher one.
#    Bilateral samples are labelled by the hand that moves; samples where both do are counted and reported.
# O2 Where the 1 s interval lies about the sampling time t. Readings: (a) it ends at t; (b) it is centred
#    on t. ("at the sampling time t from the 1-s time interval", 2.4.1.) Position is taken at t.
# O3 How the 10 folds are formed. Readings: (a) contiguous blocks of the training data; (b) random
#    samples. The highest order searched is not given either: search until the error stops falling.
# O4 A constant in fk. Readings: (a) none, as equation 10 is printed; (b) a constant term added.
# O5 The Kalman state and observation. Readings: (a) position, velocity and acceleration, the state of
#    the method of reference 77 (named from general knowledge; that paper was not read here); (b) position
#    only. And (a) one filter per direction on that direction's PLS features, as Figure 3 keeps them apart;
#    (b) one filter for all directions on all their features together.
# O6 The unit of the tests and of the averages' spread. Readings: (a) each session and direction is a value
#    (30 unilateral, 18 per hand bilateral; Figure 11 plots these points, and in Figure 12 the spread of
#    "Average" exceeds that of each direction for contralateral r); (b) one value per session, the mean over
#    directions (10 or 6). The "±" is never defined; it is read as the standard deviation.
# O7 Which test goes with which comparison. The paper names the rank-sum test for ipsilateral against
#    contralateral (3.4, 4.1) and right against left hand (4.1). For three or more methods the readings are
#    (a) Friedman, blocks as in O6, then Tukey-Kramer; (b) pairwise rank-sum tests.
# O8 The mutual information estimator, and the samples used, are not given. Readings: (a) a histogram
#    estimate with equal-width bins; (b) a k-nearest-neighbour estimate; each on the whole session, with
#    the training data alone as a variant.
#
# TOLERANCES. For an average with a printed spread, the spread. Otherwise 10% of the value, but never
# less than 0.01: differences are between averages printed to two decimals, so rounding alone can move
# them by 0.01.
#
# ELECTRODE REGIONS, read from Figure 1(c), which numbers the electrodes 1 to 64 (posterior to anterior).
#   above Ps (anterior and lateral of it)  30 34 38 42 43 46 50 51 54 55 58 59 60 62 63 64
#   on Ps                                  27 35 47 52 56 61
#   between Ps and As, medial              31 36 39 40 41 44 45 48 49 53 57
#   on As                                  19 22 23 26 28 32 37
#   between Cs and As                      1 to 18, 20 21 24 25 29 33
# An unlabelled curve runs from 25 to 4; the label Cs is on the curve posterior and lateral to it. Whether
# the dataset's channel order is this numbering is for the author to establish.
#
# INCONSISTENCIES IN THE PAPER. Left hand, LDA+PLS, state-based: r in Z is 0.75 ± 0.07 (3.5.2, on Figure 14)
# and 0.77 ± 0.09 (on Figure 15), and the spread in Y 0.10 and 0.09, for what is described as the same
# analysis. The spread of the right hand's average r is 0.13 (4.1) and 0.14 (4.2), of its NRMS 0.04 and 0.03.
schema_version: 2
paper: doi:10.1088/1741-2552/ab848b
claims:
- id: fig4-informative-sites-low-bands
  statement: Mutual information between ECoG band power and hand trajectory is highest above the
    principal sulcus for the delta band, between the central and arcuate sulci for the theta-alpha and
    gamma1 bands, and in both regions for the beta band, for ipsilateral and contralateral movements.
  source: Results, 3.1 Spatial mutual information analysis, paragraph 1; Figure 4
  quote: the more informative regions for ipsilateral and contralateral movements are above the Ps for
    δ band; between the Cs and As for θ−α and γ1bands; and between the Cs and As and above the Ps for
    β band
  criterion: Mutual information between each low-level feature (D1) and the hand trajectory, per channel
    and band, averaged over the three directions and the 10 sessions of each paradigm (3.1). The
    estimator is open (O8), as is the interval's place (O2). Regions are those of Figure 1(c), listed in
    the opening comment; electrodes on a sulcus are left out. "Between the Cs and As" is read as (a)
    all electrodes from As to the labelled Cs, or (b) only those anterior to the unlabelled curve (7, 11
    to 13, 15 to 18, 20, 21, 24, 29, 33). The paper judges the maps by eye and gives no measure, so one is
    fixed here. A region is more informative when its mean over channels exceeds the mean over all
    channels outside the regions named for that band. Reproduced when this holds for all five
    band and region pairs (beta has two) in both paradigms; partially reproduced for at least six of
    the ten; not reproduced otherwise.
- id: fig4-high-bands-widespread
  statement: In the gamma2, gamma3 and hfECoG bands the information about hand trajectory is spread
    over all recording sites, for both ipsilateral and contralateral movements.
  source: Results, 3.1 Spatial mutual information analysis, paragraph 1; Figure 4
  quote: the relevant information in γ2, γ3, and hfECoG bands exists over all recording sites during both
    ipsilateral and contralateral movements
  criterion: Mutual information maps as in fig4-informative-sites-low-bands (D1, O2, O8). The paper gives
    no measure of spread, so one is fixed here. Coverage is the fraction of the 64 channels whose value
    is at least half of the band's largest channel value. Reproduced when, in both paradigms, the mean
    coverage of gamma2, gamma3 and hfECoG exceeds the mean coverage of delta, theta-alpha, beta and
    gamma1 (the contrast the Discussion, 4.4, draws); partially reproduced when in one. Coverage of every
    band is reported. Needs no electrode positions.
- id: fig4-ipsi-contra-maps-differ
  statement: The spatial distributions of mutual information in the theta-alpha and gamma1 bands differ
    between ipsilateral and contralateral movements.
  source: Results, 3.1 Spatial mutual information analysis, paragraph 1; Figure 4
  quote: the spatial distributions obtained in θ−α and γ1bands for ipsilateral and contralateral
    movements are different
  criterion: Mutual information maps as in fig4-informative-sites-low-bands (D1, O2, O8). No test or
    measure is given. "Different" is read against the delta and beta bands, whose maps the paper does not
    call different, as (a) in shape, the Pearson correlation over channels of the ipsilateral and
    contralateral maps is lower, or (b) in level, the mean absolute difference over channels divided by
    the band's mean is larger. Under a reading the claim holds when both theta-alpha and gamma1 differ
    more than both delta and beta. Reproduced when it holds; partially reproduced when only one of
    theta-alpha and gamma1 does. Needs no electrode positions.
- id: fig5-lda-patterns-differ
  statement: The spatial patterns of LDA weights for right hand movement, left hand movement and idle
    state differ from each other in all frequency bands.
  source: Results, 3.2 Spatial LDA mapping, paragraph 1; Figure 5
  quote: The results show that the spatial patterns of the three movement states in all frequency bands
    are different
  criterion: The three one-versus-all LDA filters per band (D3), trained on each bilateral session's
    training data, target state positive; weights averaged over the 6 sessions (3.2). Labels are open
    (O1), as is the interval's place (O2). The scaling of the weights is not given; correlation does not
    depend on one scale per map, but the average over sessions does, so readings are (a) weights as
    fitted and (b) weights scaled to unit norm per session. The paper gives no measure of difference, so
    one is fixed here. Two maps differ when their Pearson correlation over the 64 channels is below 0.5.
    Reproduced when all three pairs differ in all 7 bands; partially reproduced when in at least 4 bands.
- id: fig5-idle-weights-opposite-sign
  statement: The LDA weights of the idle state have signs different from those of the left or right hand
    movement states.
  source: Results, 3.2 Spatial LDA mapping, paragraph 1; Figure 5
  quote: the signs of the LDA weights of idle state are different from the LDA weights of the left or right
    hand movement states
  criterion: Averaged weights as in fig5-lda-patterns-differ (D3, O1, O2). No count is given. Per band, the
    fraction of the 64 channels at which the idle weight has the sign opposite to (a) the right hand
    weight and (b) the left hand weight. "Left or right" is read as either (a) or (b), or as both.
    Reproduced when, under a reading, the fraction exceeds one half in all 7 bands; partially reproduced
    when in at least 4.
- id: fig6-lda-separates-states
  statement: The features extracted by LDA separate idle, right hand and left hand movement states in the
    plane of their first two principal components, while the low-level features do not.
  source: Results, 3.2 Spatial LDA mapping, paragraph 2; Figure 6
  quote: The scatter plot produced from LDA shows distinction between the three movement states, while the
    scatter plot produced from the low-level features does not
  criterion: Bilateral sessions. Low-level features u (D1) and LDA outputs v (D3), each reduced by
    principal component analysis to its first two components (Figure 6 legend). Labels are open (O1), as is
    the interval's place (O2). The session shown, and whether its training or testing samples are drawn,
    are not given; readings are (a) training and (b) testing samples, in all 6 sessions. The paper judges by
    eye, so a measure is fixed here, the trace of the between-class scatter times the inverse
    within-class scatter of the three states in the plane. Reproduced when it is larger for v than for u
    in at least 5 of the 6 sessions; partially reproduced when in 3 or 4. The training reading favours v,
    which is fitted to the labels of those samples, and the notes say so.
- id: fig7-erd-theta-alpha-beta
  statement: Power in the theta-alpha and beta bands falls strongly during hand movement, both
    ipsilateral and contralateral.
  source: Results, 3.3 Spatial time-frequency analysis, paragraph 1; Figure 7; Discussion, 4.3
  quote: A strong event related desynchronization (ERD) was observed in θ−α and β band during ipsilateral
    and contralateral movement
  criterion: Figure 7 shows one unnamed session per paradigm as typical, by eye; section 4.3 states the
    finding in general, so it is tested over all 10 sessions of each. Normalised band power (D1),
    averaged over the 64 channels; for each session the mean over movement samples minus the mean over
    idle samples. Labels (O1) and the interval's place (O2) are open. The idle baseline is not given;
    readings are (a) all idle samples and (b) idle samples more than 6 s after a movement's end, as
    Figure 7 shows power changes just after movements. No test is given, so the session values are
    compared with zero by a Wilcoxon signed-rank test at p < 0.05 (a standard choice). Reproduced when
    the difference is negative and significant for both bands in both paradigms; partially reproduced
    when for two or three of the four.
- id: fig7-weak-ers-delta
  statement: Power in the delta band rises weakly during hand movement, for both ipsilateral and
    contralateral recordings.
  source: Results, 3.3 Spatial time-frequency analysis, paragraph 1; Figure 7; Discussion, 4.3
  quote: A weak event related synchronization (ERS) was observed in δ band during hand movement for both
    ipsilateral and contralateral recordings
  criterion: Measure, readings and test as in fig7-erd-theta-alpha-beta, for the delta band. "Weak" is read
    against the "strong" ERD, as a mean change smaller in size than those of theta-alpha and beta.
    Reproduced when the change is positive and significant in both paradigms and smaller in size;
    partially reproduced when positive and significant in one, or in both but not smaller.
- id: fig7-ers-gamma-after-movement
  statement: Power in the gamma and hfECoG bands rises strongly after the movement.
  source: Results, 3.3 Spatial time-frequency analysis, paragraph 1; Figure 7; Discussion, 4.3
  quote: A strong ERS was also occurred in γ and hfECoG bands after the movement
  criterion: Measure as in fig7-erd-theta-alpha-beta, for gamma1, gamma2, gamma3 and hfECoG, with the
    samples after each movement's end in place of the movement samples and idle samples outside that window
    as the baseline. The window is not given; in Figure 7 the rise starts at the movement's end and lasts
    some seconds, so the readings are (a) 0 to 3 s and (b) 0 to 6 s. The quoted rise in one contralateral
    session at 14.05-14.15 min, without movement, is not tested. Reproduced when the change is positive and
    significant (signed-rank over sessions, p < 0.05) for all four bands in both paradigms; partially
    reproduced when for at least four of the eight.
- id: fig8-contra-better-high-bands
  statement: Decoding from the gamma and hfECoG bands alone is significantly better for contralateral than
    for ipsilateral hand movement.
  source: Results, 3.4 Relative ipsilateral and contralateral kinematic information, paragraph 1;
    Figure 8; Discussion, 4.5
  quote: for high frequency bands including γ and hfECoG, contralateral hand movement was decoded
    significantly better than ipsilateral hand movement
  statistics:
  - test: Wilcoxon rank-sum test
    p: 0.001
    p_relation: "<"
    n: 10 ipsilateral and 10 contralateral sessions
  criterion: The state-based decoder (D2, D4) trained on the 64 features of one band at a time (4.5); r
    (D7) averaged over X, Y and Z. Open details O1 to O4 apply. Contralateral against ipsilateral r by the
    rank-sum test (3.4). Which bands are meant differs in the paper, (a) gamma1, gamma2, gamma3 and
    hfECoG (3.4) or (b) gamma2, gamma3 and hfECoG (4.5). Whether one p-value is per band or for the group
    is not said; readings are (i) a test per band and (ii) one test on the bands pooled, with units as
    in O6. Under (i) the finding needs p < 0.05 with contralateral higher in every band named, and under
    (ii) in the pooled test. Reproduced when it is found; partially reproduced when under (i) it is found
    in some of the bands only. The notes say whether p < 0.001 is reached.
- id: fig8-ipsi-better-low-bands
  statement: Decoding from the theta-alpha and beta bands alone is significantly better for ipsilateral
    than for contralateral hand movement.
  source: Results, 3.4 Relative ipsilateral and contralateral kinematic information, paragraph 1;
    Figure 8; Discussion, 4.5
  quote: for low frequency bands including θ−α and β, ipsilateral movement has better decoding performance
    than contralateral movement (p< 0.001)
  statistics:
  - test: Wilcoxon rank-sum test
    p: 0.001
    p_relation: "<"
    n: 10 ipsilateral and 10 contralateral sessions
  criterion: As fig8-contra-better-high-bands, for theta-alpha and beta, with ipsilateral higher. Reproduced
    when the finding holds in both bands (reading i) or in the pooled test (reading ii); partially
    reproduced when under (i) it holds in one band.
- id: fig8-ipsi-best-bands
  statement: For ipsilateral movement, decoding from the beta and gamma2 bands is significantly better than
    the median performance over bands.
  source: Results, 3.4 Relative ipsilateral and contralateral kinematic information, paragraph 1; Figure 8
  quote: For ipsilateral movement, the decoding performances for β and γ2 bands are significantly greater
    than the median performance (p< 0.001)
  statistics:
  - about: beta and gamma2 against the median performance
    p: 0.001
    p_relation: "<"
    n: 10 ipsilateral sessions
  criterion: Per-band r as in fig8-contra-better-high-bands (D2, D4, D7; O1 to O4). "Median performance" is
    the band whose average r is the median of the seven, as the "M" in Figure 8 marks one band
    (gamma3 for ipsilateral). The test is not named for this comparison; readings are (a) the rank-sum
    test named in the same paragraph and (b) Friedman over the seven bands then Tukey-Kramer (D8), units
    as in O6. Reproduced when beta and gamma2 are both significantly above the median band (p < 0.05) and
    are the two bands with the highest average r (4.5, "best decoding performance"); partially
    reproduced when this holds for one of them, or when both have the highest r without significance.
- id: fig8-contra-best-bands
  statement: For contralateral movement, decoding from the gamma2 and gamma3 bands is significantly better
    than the median performance over bands.
  source: Results, 3.4 Relative ipsilateral and contralateral kinematic information, paragraph 1; Figure 8
  quote: for contralateral, the performances for γ2 and γ3 bands are significantly greater than the median
    performance (p< 0.0001)
  statistics:
  - about: gamma2 and gamma3 against the median performance
    p: 0.0001
    p_relation: "<"
    n: 10 contralateral sessions
  criterion: As fig8-ipsi-best-bands, for contralateral sessions with gamma2 and gamma3 (Figure 8 marks
    hfECoG as the contralateral median band).
- id: fig9a-ipsi-example
  statement: In an example ipsilateral session the state-based method improves r over PLSR by 0.19, 0.19
    and 0.20 in X, Y and Z, and lowers NRMS by 0.02, 0.03 and 0.03.
  source: Results, 3.5.1 Ipsilateral and contralateral movements, paragraph 1; Figure 9(a)
  quote: the correlation coefficients enhanced by 0.19, 0.19, and 0.20 in X ... and the NRMS decoding errors
    by 0.02, 0.03, and 0.03
  expected:
  - {quantity: "r gain over PLSR, X", value: 0.19, tolerance: 0.019}
  - {quantity: "r gain over PLSR, Y", value: 0.19, tolerance: 0.019}
  - {quantity: "r gain over PLSR, Z", value: 0.20, tolerance: 0.02}
  - {quantity: "NRMS reduction from PLSR, X", value: 0.02, tolerance: 0.01}
  - {quantity: "NRMS reduction from PLSR, Y", value: 0.03, tolerance: 0.01}
  - {quantity: "NRMS reduction from PLSR, Z", value: 0.03, tolerance: 0.01}
  criterion: The session is not named. It is to be identified by its measured trajectory alone, never by
    its decoding result, as the ipsilateral session with a 3 min stretch of testing data holding exactly
    five reaches, peaking at about 0.1, 0.7, 1.35, 2.05 and 2.6 min (read from Figure 9(a)). If no session
    or several match, the claim cannot be judged. In that session, the state-based decoder (D2, D4)
    against PLSR (D5), with O1 to O4 open; r and NRMS (D7) over (a) the 3 min drawn or (b) the whole 5 min
    of testing data, as the paper does not say. Reproduced when all six values are within tolerance;
    partially reproduced when the state-based method is better on all six but sizes differ.
- id: fig9b-contra-example
  statement: In an example contralateral session the state-based method reaches r of 0.79, 0.81 and 0.90 in
    X, Y and Z against 0.55, 0.60 and 0.66 for PLSR, and lowers NRMS by 0.03, 0.03 and 0.06.
  source: Results, 3.5.1 Ipsilateral and contralateral movements, paragraph 2; Figure 9(b)
  quote: the correlation coefficients obtained using the state-based method are 0.79, 0.81, and 0.90 ...
    while they are 0.55, 0.60, and 0.66 for PLSR method ... The improvements in NRMS errors are 0.03, 0.03,
    and 0.06
  expected:
  - {quantity: "state-based r, X", value: 0.79, tolerance: 0.079}
  - {quantity: "state-based r, Y", value: 0.81, tolerance: 0.081}
  - {quantity: "state-based r, Z", value: 0.90, tolerance: 0.09}
  - {quantity: "PLSR r, X", value: 0.55, tolerance: 0.055}
  - {quantity: "PLSR r, Y", value: 0.60, tolerance: 0.06}
  - {quantity: "PLSR r, Z", value: 0.66, tolerance: 0.066}
  - {quantity: "NRMS reduction from PLSR, X", value: 0.03, tolerance: 0.01}
  - {quantity: "NRMS reduction from PLSR, Y", value: 0.03, tolerance: 0.01}
  - {quantity: "NRMS reduction from PLSR, Z", value: 0.06, tolerance: 0.01}
  criterion: As fig9a-ipsi-example, for the contralateral session whose measured trajectory has reaches
    peaking at about 0.4, 0.9, 1.05, 1.2, 1.8, 2.45 and 2.8 min of the stretch drawn (read from Figure
    9(b)). Reproduced when all nine values are within tolerance; partially reproduced when the state-based
    method has higher r and lower NRMS in all directions but values differ.
- id: fig10-contra-reach-example
  statement: For one contralateral reach, the state-based method gives the lowest NRMS in X and Y (0.13 and
    0.11) and PLSR the lowest in Z (0.09 against 0.10).
  source: Results, 3.5.1 Ipsilateral and contralateral movements, paragraph 3; Figure 10
  quote: For this trial of experiment, the best performance was achieved by the state-based method in X- and
    Y-directions, and by the PLSR in Z-direction
  expected:
  - {quantity: "state-based NRMS, X", value: 0.13, tolerance: 0.013}
  - {quantity: "state-based NRMS, Y", value: 0.11, tolerance: 0.011}
  - {quantity: "state-based NRMS, Z", value: 0.10, tolerance: 0.01}
  - {quantity: "Kalman NRMS, X", value: 0.17, tolerance: 0.017}
  - {quantity: "Kalman NRMS, Y", value: 0.22, tolerance: 0.022}
  - {quantity: "Kalman NRMS, Z", value: 0.25, tolerance: 0.025}
  - {quantity: "PLSR NRMS, X", value: 0.16, tolerance: 0.016}
  - {quantity: "PLSR NRMS, Y", value: 0.12, tolerance: 0.012}
  - {quantity: "PLSR NRMS, Z", value: 0.09, tolerance: 0.01}
  criterion: The session and the reach are not named, and the figure shows only a short path from rest to the
    food, without times. The claim can be judged only if the reach is identified from its measured path
    alone. Then the three decoders (D2, D4, D5, D6; O1 to O5) are compared by NRMS (D7), over (a) that
    segment or (b) the session's testing data, as the paper does not say which the printed values cover.
    Reproduced when the order of methods in each direction and all values match; partially reproduced
    when only the best method per direction matches. That some reach in the data shows this order is not
    enough.
- id: fig11ab-r-all-above-diagonal
  statement: In every ipsilateral and contralateral session and direction, the state-based method gives a
    higher r than the Kalman filter and PLSR.
  source: Results, 3.5.1 Ipsilateral and contralateral movements, paragraph 4; Figure 11(a) and 11(b)
  quote: For the correlation coefficients, all the results are over the diagonal line which indicates the
    method in y-axis (i.e. proposed method) outperforms the method in x-axis
  criterion: r (D7) of the state-based decoder (D2, D4), PLSR (D5) and Kalman filter (D6) for each session
    and direction, 30 points per paradigm and comparison as Figure 11 plots them, 120 in all; O1 to O5
    open. Reproduced when all 120 points have the state-based r higher; partially reproduced when more
    than half do in each of the four panels.
- id: fig11ab-nrms-below-diagonal
  statement: The state-based method gives a lower NRMS than the Kalman filter and PLSR in most ipsilateral
    results and in all contralateral results.
  source: Results, 3.5.1 Ipsilateral and contralateral movements, paragraph 4; Figure 11(a) and 11(b)
  quote: For NRMS errors, most of the results for the ipsilateral decoding and all the results for
    contralateral decoding are below the diagonal line
  criterion: NRMS (D7) for the points of fig11ab-r-all-above-diagonal. "Most" is read as more than half.
    Reproduced when the state-based NRMS is lower in more than half of the 30 ipsilateral points of each
    comparison and in all 30 contralateral points of each; partially reproduced when lower in more than
    half in each of the four panels.
- id: fig12-ipsi-performance
  statement: For ipsilateral movement, r averaged over directions and sessions is 0.76 with the state-based
    method, 0.66 with the Kalman filter and 0.63 with PLSR.
  source: Results, 3.5.1 Ipsilateral and contralateral movements, paragraph 5; Figure 12, left
  quote: For the ipsilateral movement, the average correlation coefficients over X-, Y-, and Z-directions are
    0.76 ± 0.07, 0.66 ± 0.08, and 0.63 ± 0.07 using the state-based, Kalman, and PLSR, respectively
  expected:
  - {quantity: "state-based r", value: 0.76, tolerance: 0.07}
  - {quantity: "Kalman r", value: 0.66, tolerance: 0.08}
  - {quantity: "PLSR r", value: 0.63, tolerance: 0.07}
  criterion: Decoders D2, D4, D5 and D6 and r of D7 on the testing data of the 10 ipsilateral sessions,
    averaged over sessions and directions; O1 to O5 open. Reproduced when all three averages are within
    tolerance; partially reproduced when the state-based one is and another is not.
- id: fig12-ipsi-improvement
  statement: For ipsilateral movement the state-based method improves r by 0.10 over the Kalman filter and by
    0.13 over PLSR, both significant.
  source: Results, 3.5.1 Ipsilateral and contralateral movements, paragraph 5; Figure 12, left
  quote: Compared to the Kalman filter and PLSR, the state-based method improves the correlation coefficients
    by 0.10 and 0.13 (p< 0.0001), respectively
  statistics:
  - about: r, state-based against Kalman and PLSR; the paper does not name the test for this comparison
    p: 0.0001
    p_relation: "<"
    n: 10 ipsilateral sessions
  expected:
  - {quantity: "r gain over Kalman", value: 0.10, tolerance: 0.01}
  - {quantity: "r gain over PLSR", value: 0.13, tolerance: 0.013}
  depends_on: [fig12-ipsi-performance]
  criterion: Values of fig12-ipsi-performance, tested as in D8 with O6 and O7 open. Reproduced when both gains
    are within tolerance and significant at p < 0.05; partially reproduced when both are positive and
    significant but a size differs, or only one is significant. The notes say whether p < 0.0001 is reached.
- id: fig12-contra-performance
  statement: For contralateral movement, r averaged over directions and sessions is 0.78 with the state-based
    method, 0.73 with the Kalman filter and 0.62 with PLSR.
  source: Results, 3.5.1 Ipsilateral and contralateral movements, paragraph 5; Figure 12, right
  quote: For the contralateral movements, the average correlation coefficients are 0.78 ± 0.09, 0.73 ± 0.08,
    and 0.62 ± 0.08 using the state-based method, Kalman and PLSR, respectively
  expected:
  - {quantity: "state-based r", value: 0.78, tolerance: 0.09}
  - {quantity: "Kalman r", value: 0.73, tolerance: 0.08}
  - {quantity: "PLSR r", value: 0.62, tolerance: 0.08}
  criterion: As fig12-ipsi-performance, for the 10 contralateral sessions.
- id: fig12-contra-improvement
  statement: For contralateral movement the state-based method improves r by 0.05 over the Kalman filter and
    by 0.16 over PLSR, both significant.
  source: Results, 3.5.1 Ipsilateral and contralateral movements, paragraph 5; Figure 12, right
  quote: The state-based method improves the average correlation coefficients over X-, Y-, and Z-directions by
    0.05 and 0.16 (p< 0.001), as compared to the Kalman filtering and PLSR
  statistics:
  - about: r, state-based against Kalman and PLSR; the paper does not name the test for this comparison
    p: 0.001
    p_relation: "<"
    n: 10 contralateral sessions
  expected:
  - {quantity: "r gain over Kalman", value: 0.05, tolerance: 0.01}
  - {quantity: "r gain over PLSR", value: 0.16, tolerance: 0.016}
  depends_on: [fig12-contra-performance]
  criterion: As fig12-ipsi-improvement, for the contralateral sessions. The notes say whether p < 0.001 is
    reached.
- id: fig12-unilateral-nrms
  statement: With the state-based method the NRMS error averaged over directions and sessions is 0.12 for both
    ipsilateral and contralateral movement.
  source: Discussion, 4.1 Decoding, paragraph 2; Figure 12, bottom
  quote: the average NRMS errors are 0.12 ± 0.03 and 0.12 ± 0.02
  expected:
  - {quantity: "NRMS, ipsilateral", value: 0.12, tolerance: 0.03}
  - {quantity: "NRMS, contralateral", value: 0.12, tolerance: 0.02}
  criterion: State-based decoder (D2, D4) and NRMS of D7 on the testing data, averaged over the 10 sessions and
    three directions; O1 to O4 open. Reproduced when both are within tolerance; partially when one is.
- id: fig12-unilateral-nrms-improvement
  statement: The state-based method performs significantly better than PLSR and Kalman filtering during
    unilateral movements, in NRMS error as in r.
  source: Discussion, 4.1 Decoding, paragraph 2; Figure 12, bottom
  quote: Compared to the PLSR and Kalman filtering, state-based method significantly improves the decoding
    performance (p< 0.05) during unilateral movements
  statistics:
  - about: decoding performance, state-based against PLSR and Kalman; test not named for this comparison
    p: 0.05
    p_relation: "<"
    n: 10 ipsilateral and 10 contralateral sessions
  criterion: The sentence follows both the r and the NRMS averages; r is tested in fig12-ipsi-improvement and
    fig12-contra-improvement, so NRMS is tested here. Decoders D2, D4, D5 and D6, NRMS of D7, tests of D8,
    with O1 to O7 open. Reproduced when the state-based NRMS is significantly lower (p < 0.05) than that of
    both methods in both paradigms; partially reproduced when in two or three of the four comparisons.
- id: ipsi-contra-no-difference
  statement: Decoding performance does not differ significantly between contralateral and ipsilateral
    movements.
  source: Discussion, 4.1 Decoding, paragraph 3
  quote: there is no significant difference between the decoding performance of the contralateral and
    ipsilateral movements
  statistics:
  - test: Wilcoxon rank-sum test
    p: 0.05
    p_relation: ">"
    n: 10 ipsilateral and 10 contralateral sessions
  depends_on: [fig12-ipsi-performance, fig12-contra-performance]
  criterion: A claim of absence, judged on the paper's test, the Wilcoxon rank-sum test at 0.05 (4.1), on the
    state-based decoder's performance with all bands (D2, D4, D7; O1 to O4). The measure is not named, so
    both r and NRMS are tested; the unit is open (O6). Reproduced when no test finds a difference; not
    reproduced when r and NRMS both differ; partially reproduced when one does. The sizes of the
    differences are given either way.
- id: fig13-bilateral-example
  statement: In an example bilateral session the state-based method decodes the right hand with NRMS of 0.11,
    0.12 and 0.10 in X, Y and Z, and the left hand with 0.16, 0.12 and 0.11.
  source: Results, 3.5.2 Bilateral movement, paragraph 1; Figure 13
  quote: For the right hand movements, the NRMS errors in X-, Y-, and Z-directions are 0.11, 0.12, and 0.10,
    while the NRMS errors of 0.16, 0.12, and 0.11 are achieved for the left hand movement
  expected:
  - {quantity: "NRMS, right hand, X", value: 0.11, tolerance: 0.011}
  - {quantity: "NRMS, right hand, Y", value: 0.12, tolerance: 0.012}
  - {quantity: "NRMS, right hand, Z", value: 0.10, tolerance: 0.01}
  - {quantity: "NRMS, left hand, X", value: 0.16, tolerance: 0.016}
  - {quantity: "NRMS, left hand, Y", value: 0.12, tolerance: 0.012}
  - {quantity: "NRMS, left hand, Z", value: 0.11, tolerance: 0.011}
  criterion: The session is not named. It is to be identified by its measured trajectories alone, as the
    bilateral session with a stretch of about 2.6 min of testing data in which the left hand peaks at about
    0.25, 0.6, 0.9 and 1.1 min and the right hand then at about 1.4, 1.8, 2.2 and 2.4 min (read from Figure
    13). If no session or several match, the claim cannot be judged. Decoder D3 and D4, NRMS of D7, O1 to O4
    open, over (a) the stretch drawn or (b) all 4 min of testing data. Reproduced when all six values are
    within tolerance; partially reproduced when at least three are.
- id: fig11c-bilateral-better-than-others
  statement: During bilateral movement the results of the state-based method differ significantly from, and are
    better than, those of PLSR and of the Kalman filter.
  source: Results, 3.5.2 Bilateral movement, paragraph 2; Figure 11(c); Discussion, 4.1, paragraph 3
  quote: there is a significant difference between the results obtained by the state-based and PLSR (p< .01) and
    between the state-based and Kalman (p< .0001)
  statistics:
  - about: state-based against PLSR; the paper does not name the test for this comparison
    p: 0.01
    p_relation: "<"
    n: 6 bilateral sessions
  - about: state-based against Kalman; the paper does not name the test for this comparison
    p: 0.0001
    p_relation: "<"
    n: 6 bilateral sessions
  criterion: Both hands together, as Figure 11(c) plots them (6 sessions, 2 hands, 3 directions, 36 points per
    comparison). Decoders D3 with D4, D5 and D6; r and NRMS of D7; tests of D8 with O1 to O7 open. The
    measure is not named, so r and NRMS are each tested. Reproduced when the state-based method is
    significantly better (p < 0.05) than both methods on both measures; partially reproduced when on at
    least one measure for each method. The notes give the p-values beside the paper's bounds.
- id: fig14-right-hand-performance
  statement: During bilateral movement the state-based method decodes the right hand with r of 0.60, 0.65 and
    0.77 and NRMS of 0.13, 0.12 and 0.12 in X, Y and Z.
  source: Results, 3.5.2 Bilateral movement, paragraph 3; Figure 14, left
  quote: the NRMS errors for decoding the right hand movement are 0.13 ± 0.05, 0.12 ± 0.04, and 0.12 ± 0.02 ...
    The correlation coefficients are 0.60 ± 0.11, 0.65 ± 0.14, and 0.77 ± 0.09 for the right hand
  expected:
  - {quantity: "r, X", value: 0.60, tolerance: 0.11}
  - {quantity: "r, Y", value: 0.65, tolerance: 0.14}
  - {quantity: "r, Z", value: 0.77, tolerance: 0.09}
  - {quantity: "NRMS, X", value: 0.13, tolerance: 0.05}
  - {quantity: "NRMS, Y", value: 0.12, tolerance: 0.04}
  - {quantity: "NRMS, Z", value: 0.12, tolerance: 0.02}
  criterion: Decoder D3 and D4, r and NRMS of D7 on the testing data, averaged over the 6 bilateral sessions; O1
    to O4 open. The testing data are read as all of the last 4 min (2.2), including the half in which the
    other hand is fed, as Figure 13 draws each hand through both. Reproduced when all six values are within
    tolerance; partially reproduced when at least three are.
- id: fig14-left-hand-performance
  statement: During bilateral movement the state-based method decodes the left hand with r of 0.56, 0.66 and
    0.75 and NRMS of 0.13, 0.11 and 0.13 in X, Y and Z.
  source: Results, 3.5.2 Bilateral movement, paragraph 3; Figure 14, right
  quote: for the left hand movements are 0.13 ± 0.04, 0.11 ± 0.02, and 0.13 ± 0.04 ... 0.56 ± 0.09, 0.66 ± 0.10,
    and 0.75 ± 0.07 for the left hand
  expected:
  - {quantity: "r, X", value: 0.56, tolerance: 0.09}
  - {quantity: "r, Y", value: 0.66, tolerance: 0.10}
  - {quantity: "r, Z", value: 0.75, tolerance: 0.07}
  - {quantity: "NRMS, X", value: 0.13, tolerance: 0.04}
  - {quantity: "NRMS, Y", value: 0.11, tolerance: 0.02}
  - {quantity: "NRMS, Z", value: 0.13, tolerance: 0.04}
  criterion: As fig14-right-hand-performance, for the left hand. For r in Z the paper also prints 0.77 ± 0.09 for
    the same analysis (3.5.2, paragraph 4); a value within either is a match.
- id: fig14-average-performance
  statement: Averaged over directions, bilateral decoding with the state-based method reaches r of 0.67 for the
    right hand and 0.66 for the left hand, with NRMS of 0.12 and 0.13.
  source: Discussion, 4.1 Decoding, paragraph 3; Figure 14
  quote: the average correlation coefficients for the right and left hand during bilateral movement are 0.67 ±
    0.13 and 0.66 ± 0.11, respectively, and the average of the NRMS errors are 0.12 ± 0.04 and 0.13 ± 0.03
  expected:
  - {quantity: "r, right hand", value: 0.67, tolerance: 0.13}
  - {quantity: "r, left hand", value: 0.66, tolerance: 0.11}
  - {quantity: "NRMS, right hand", value: 0.12, tolerance: 0.04}
  - {quantity: "NRMS, left hand", value: 0.13, tolerance: 0.03}
  criterion: The values of fig14-right-hand-performance and fig14-left-hand-performance averaged over directions
    and sessions (4.1). Reproduced when all four are within tolerance; partially when two or three are.
- id: fig14-right-hand-improvement
  statement: For the right hand during bilateral movement, the state-based method raises r by 0.14 over the
    Kalman filter and 0.15 over PLSR, and lowers NRMS by 0.10 and 0.02, all significant.
  source: Results, 3.5.2 Bilateral movement, paragraph 3; Figure 14, left
  quote: When compared to the Kalman filtering and PLSR, the state-based method significantly improves the
    correlation coefficients by 0.14 and 0.15 (p< 0.001), respectively, and decreases the average of the NRMS
    errors by 0.10 and 0.02 (p< 0.05) for the right hand
  statistics:
  - about: r, state-based against Kalman and PLSR; the paper does not name the test for this comparison
    p: 0.001
    p_relation: "<"
    n: 6 bilateral sessions
  - about: NRMS, state-based against Kalman and PLSR; the paper does not name the test for this comparison
    p: 0.05
    p_relation: "<"
    n: 6 bilateral sessions
  expected:
  - {quantity: "r gain over Kalman", value: 0.14, tolerance: 0.014}
  - {quantity: "r gain over PLSR", value: 0.15, tolerance: 0.015}
  - {quantity: "NRMS reduction from Kalman", value: 0.10, tolerance: 0.01}
  - {quantity: "NRMS reduction from PLSR", value: 0.02, tolerance: 0.01}
  criterion: Averages over directions and sessions of decoders D3 with D4, D5 and D6 (D7), tested as in D8; O1 to
    O7 open. Reproduced when all four differences are within tolerance and significant at p < 0.05; partially
    reproduced when all four have the stated sign and at least two are significant.
- id: fig14-left-hand-improvement
  statement: For the left hand during bilateral movement, the state-based method raises r by 0.14 over the Kalman
    filter and 0.13 over PLSR, and lowers NRMS by 0.08 and 0.01, all significant.
  source: Results, 3.5.2 Bilateral movement, paragraph 3; Figure 14, right
  quote: significantly improves the average of the correlation coefficients with respect to the Kalman and PLSR by
    0.14 and 0.13 (p< 0.001), respectively, and decreases the average of the NRMS errors by 0.08 and 0.01 (p<
    0.05)
  statistics:
  - about: r, state-based against Kalman and PLSR; the paper does not name the test for this comparison
    p: 0.001
    p_relation: "<"
    n: 6 bilateral sessions
  - about: NRMS, state-based against Kalman and PLSR; the paper does not name the test for this comparison
    p: 0.05
    p_relation: "<"
    n: 6 bilateral sessions
  expected:
  - {quantity: "r gain over Kalman", value: 0.14, tolerance: 0.014}
  - {quantity: "r gain over PLSR", value: 0.13, tolerance: 0.013}
  - {quantity: "NRMS reduction from Kalman", value: 0.08, tolerance: 0.01}
  - {quantity: "NRMS reduction from PLSR", value: 0.01, tolerance: 0.01}
  criterion: As fig14-right-hand-improvement, for the left hand. A zero or negative NRMS difference from PLSR does
    not count as a reduction, although the tolerance reaches zero.
- id: left-right-hand-no-difference
  statement: Decoding performance does not differ significantly between the left and right hand during bilateral
    movements.
  source: Discussion, 4.1 Decoding, paragraph 3
  quote: there is no significant difference between the decoding performance of ... the left and right hand during
    bilateral movements (p> 0.05, Wilcoxon rank-sum test)
  statistics:
  - test: Wilcoxon rank-sum test
    p: 0.05
    p_relation: ">"
    n: 6 bilateral sessions
  depends_on: [fig14-average-performance]
  criterion: A claim of absence, judged as ipsi-contra-no-difference with the same test (4.1), right against left
    hand, on r and NRMS of decoder D3 and D4; O1 to O4 and O6 open.
- id: fig15-right-hand-lda-pls-better
  statement: For the right hand during bilateral movement, LDA+PLS features raise r by 0.18 over PLS and 0.35 over
    PCA, and lower NRMS by 0.02 and 0.04, all significant, with the state-based decoder.
  source: Results, 3.5.2 Bilateral movement, paragraph 4; Figure 15, left
  quote: LDA+PLS significantly increases the average of the correlation coefficients for the right hand movement by
    0.18, and 0.35 (p< 0.0001), respectively, and decreases the average of the NRMS errors by 0.02 and 0.04 (p<
    0.001)
  statistics:
  - about: r, LDA+PLS against PLS and PCA; the paper does not name the test for this comparison
    p: 0.0001
    p_relation: "<"
    n: 6 bilateral sessions
  - about: NRMS, LDA+PLS against PLS and PCA; the paper does not name the test for this comparison
    p: 0.001
    p_relation: "<"
    n: 6 bilateral sessions
  expected:
  - {quantity: "r gain over PLS", value: 0.18, tolerance: 0.018}
  - {quantity: "r gain over PCA", value: 0.35, tolerance: 0.035}
  - {quantity: "NRMS reduction from PLS", value: 0.02, tolerance: 0.01}
  - {quantity: "NRMS reduction from PCA", value: 0.04, tolerance: 0.01}
  criterion: The state-based decoder (D4, K = 3) on four feature vectors (3.5.2, paragraph 4), LDA+PLS (D3), PLS and
    PCA applied to the low-level features u, and LDA+PCA, PCA applied to v. The numbers of components are chosen by
    10-fold cross-validation on the training data (O3). What feeds the state probability under PCA is not said;
    readings are (a) principal components, their number chosen for the state label as PLSs is, and (b) the
    same components as for the position. Averages over directions and sessions (D7), tested as in D8 over the
    four feature sets; O1 to O4, O6 and O7 open. Reproduced when all four differences are within tolerance and
    significant at p < 0.05; partially reproduced when all four have the stated sign and at least two are
    significant.
- id: fig15-left-hand-lda-pls-better
  statement: For the left hand during bilateral movement, LDA+PLS features raise r by 0.25 over PLS and 0.36 over
    PCA, and lower NRMS by 0.02 and 0.03, all significant, with the state-based decoder.
  source: Results, 3.5.2 Bilateral movement, paragraph 4; Figure 15, right
  quote: For the left hand movement, compared to the PLS and PCA, LDA+PLS increases the average of the correlation
    coefficients by 0.25 and 0.36 (p< 0.01), respectively, and decreases the average of the NRMS errors by 0.02 and
    0.03 (p< 0.001)
  statistics:
  - about: r, LDA+PLS against PLS and PCA; the paper does not name the test for this comparison
    p: 0.01
    p_relation: "<"
    n: 6 bilateral sessions
  - about: NRMS, LDA+PLS against PLS and PCA; the paper does not name the test for this comparison
    p: 0.001
    p_relation: "<"
    n: 6 bilateral sessions
  expected:
  - {quantity: "r gain over PLS", value: 0.25, tolerance: 0.025}
  - {quantity: "r gain over PCA", value: 0.36, tolerance: 0.036}
  - {quantity: "NRMS reduction from PLS", value: 0.02, tolerance: 0.01}
  - {quantity: "NRMS reduction from PCA", value: 0.03, tolerance: 0.01}
  criterion: As fig15-right-hand-lda-pls-better, for the left hand.
- id: fig15-lda-pca-no-difference
  statement: Decoding performance with LDA+PLS features does not differ significantly from that with LDA+PCA
    features.
  source: Results, 3.5.2 Bilateral movement, paragraph 4; Figure 15
  quote: there is no significant difference between the decoding performances of the LDA+PLS and LDA+PCA (p> 0.5)
  statistics:
  - about: LDA+PLS against LDA+PCA; the paper does not name the test for this comparison
    p: 0.5
    p_relation: ">"
    n: 6 bilateral sessions
  criterion: A claim of absence, on the features and decoder of fig15-right-hand-lda-pls-better. The paper's threshold
    is 0.05 (D8); the test for this comparison is not named, so the readings of O7 are both run, with O6. The measure
    and hand are not named, so r and NRMS are tested for each hand. Reproduced when no test finds a difference at
    0.05; partially reproduced when one of the four measure and hand pairs differs; not reproduced when more do. The
    sizes of the differences are given either way, and the notes say whether p exceeds 0.5.
EOF
python tools/claims_check.py claims/farrokhi-2020.yaml paper/10.1088-1741-2552-ab848b.txt; grep -n -i "—\|\brather\b" claims/farrokhi-2020.yaml; git status --short
python - <<'E'
import yaml
c=yaml.safe_load(open('claims/farrokhi-2020.yaml'))['claims']
print(len(c),*[sum(k in x for x in c) for k in('quote','inferred','statistics','expected','criterion')])
E
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/farrokhi-2020.yaml` with 36 claims, and the quote checker reports 0 problems. Nothing is committed.

**Text read**
- I read the full text with Methods and Figures 1 to 15, opening the PDF for the figures.
- The file header says "version of record", but every page is stamped as the author submitted manuscript, JNE-103206.R2. The claims file notes this.
- The paper cites no supplement and links no code. I read the dataset's published description, but none of its data or files.

**Counts**

| Field | Claims |
|---|---|
| Quotes | 36 |
| Statistics | 15 |
| Expected values | 16 |
| Criteria | 36 |

All claims use the paper's own recordings.

**Details left open, with the readings named**

For O1 to O7, the first reading is the base and the others are varied one at a time. The paper gives no preference for O8.

| | Open detail | Readings |
|---|---|---|
| O1 | Labelling idle and movement samples | Whole movement cycle, or hand in motion by speed. No threshold is given for either, so the author must assume one and vary it. |
| O2 | Place of the 1 s window | Ends at t, or centred on t |
| O3 | Cross-validation folds | Contiguous blocks, or random samples |
| O4 | Constant in the linear models | None (as equation 10 is printed), or added |
| O5 | Kalman filter | State of position, velocity and acceleration, or position only. One filter per direction, or one joint filter. |
| O6 | Unit for tests and spread | Session by direction, or session means. "±" is read as the standard deviation. |
| O7 | Test for comparing three or more methods | Friedman with Tukey-Kramer, or pairwise rank-sum |
| O8 | Mutual information estimator | Histogram, or nearest neighbour |

- **Single claims:** some criteria name further readings, such as which bands count as "high", the window after movement, the LDA weight scaling, and the PCA state features.
- **Measures fixed by me:** the paper judges Figures 4 to 7 by eye. I fixed a measure for those claims, and each criterion says which parts the paper does not give.
- **Kalman state:** the position, velocity and acceleration reading comes from general knowledge of reference 77, which I did not read.

**Missing from the paper**
- **Example sessions:** Figures 9, 10 and 13 do not name theirs. The criteria identify them from the measured trajectory alone, or the claim cannot be judged.
- **Test names:** most method comparisons, and the "median performance" comparison, do not say which test was used.
- **Electrode order:** Figure 1(c) numbers the electrodes, but whether the dataset's channels follow that order is for the author to establish.

**Inconsistencies in the paper**
- Left-hand r in Z is printed as both 0.75 ± 0.07 and 0.77 ± 0.09.
- Some spreads differ between sections.
- The high-frequency bands include gamma1 in the Results but not in the Discussion.

## End of run

30 turns, 5 minutes, $2.06 at API prices, result: success.
