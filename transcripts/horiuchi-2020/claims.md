# horiuchi-2020 · claims · run 51893446369

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -50; wc paper/*.txt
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
grep -n '^#' docs/protocol.md; ls -la paper; ls claims | head -80; wc paper/*.txt; sed -n '/^## .*[Rr]eader/,/^## .*[Aa]uthor/p' docs/protocol.md | head -c 28000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 24000 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +24001 paper/*.txt | head -c 27500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
pdftotext -layout paper/*.pdf $TMPDIR/s.txt; head -c 29000 $TMPDIR/s.txt; ls papers | head; cat papers/datasets/horiuchi-2020.yaml; grep -rl 11378433 --include=*.yaml --include=*.json --include=*.md . | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import json
d=json.load(open('targets/figshare.json'))
def f(o):
    if isinstance(o,dict):
        if '11378433' in str(o.get('id','')): print({k:str(v)[:1500] for k,v in o.items() if 'file' not in k.lower()}); return
        for v in o.values(): f(v)
    elif isinstance(o,list):
        for v in o: f(v)
f(d)
E
curl -sS -m 60 "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7002452/fullTextXML" -o $TMPDIR/x.xml; ls -la $TMPDIR/x.xml
python3 -I - $TMPDIR/x.xml <<'E'
import re,sys
s=open(sys.argv[1]).read()
for m in re.findall(r'<disp-formula.*?</disp-formula>',s,re.S): print(re.sub(r'\s+',' ',(re.findall(r'\\begin\{document\}(.*?)\\end',m,re.S) or [m])[0])[:600],'\n')
E
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
python3 -I - $TMPDIR/x.xml <<'E'
import re,sys
s=open(sys.argv[1]).read()
for m in re.findall(r'<mml:math.*?</mml:math>',s,re.S): 
    m=re.sub(r'<mml:mfrac>','FRAC{',m).replace('</mml:mfrac>','}').replace('<mml:msub>','').replace('</mml:mrow><mml:mrow>','|')
    print(re.sub(r'\s+',' ',re.sub(r'<[^>]+>','',m)))
E
sed -n 1,60p tools/claims_check.py; ls schema* ; grep -rn "supplement:\|text:" claims/*.yaml | head -3; grep -l "figshare" claims/*.yaml | head
```

**Agent calls Bash**

```bash
f=$(grep -l "archive: figshare" claims/*.yaml | head -1); echo $f; head -60 $f; ls tools; grep -rn "claims" --include=*.json -l schemas schema 2>/dev/null | head
```

```
pH|interval,θ= ∑|trial=1|30FRAC{pH|interval,trial|30}.
pH|interval=FRAC{pH|interval,0|∘+pH|interval,45|∘+…+pH|interval,315|∘|8}.
ΔpH|trial=pH|stim,trial−pH|interval.
ΔpH|θ= ∑|trial=1|30FRAC{ΔpH|trial|30}.
ΔpH=FRAC{ΔpH|0|∘+ΔpH|45|∘+…+ΔpH|315|∘|8}.
ΔΔpH=ΔpH|θ−ΔpH.
ΔΔpH|trial=ΔpH|trial−ΔpH.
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
[... 65 more lines not kept]
```

```
claims/mintal-2024.yaml
# Claims for "The Volebny Kompas Datasets on Slovak Voter and Party Positions" (Scientific Data, 2024),
# on Figshare item 24949470. The text read names the authors by initials only (J.M.M., K.B. and others).
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
# 2026-10-27, protocol as stated in docs/protocol.md.
#
# Text read: the version of record (open access, PMC11374779), as served by Europe PMC, in
# paper/10.1038-s41597-024-03777-0.txt: Background & Summary, Methods, Data Records, Technical
# Validation, Usage Notes, Code availability, Tables 1 and 2 and the figure titles. The text
# gives only the titles of Figs. 1 to 7, not their content, and there is no PDF, so the party
# placements of Figs. 2, 3 and 7 and the daily counts of Fig. 4 could not be read. The paper's
# one supplement, Supplementary Table 1 (the 39 statements, with the uni-dimensions,
# landscape axes and polarities assigned to them), is named but not in the text read. No
# claim's expected value rests on it; the claim on the uni-dimension and landscape
# placements needs its assignments, and the factor analysis needs its list of negatively
# worded statements (see those claims).
#
# Code read: none. The paper's code ("R code for pre-processing the data and conducting basic
# analysis", Code availability) is deposited in the same Figshare item as the data
# (doi:10.6084/m9.figshare.24949470), and the reader does not open the dataset's files. The
[... 98 more lines not kept]
```

**Agent calls Bash**

```bash
cat > claims/horiuchi-2020.yaml <<'E'
# Claims for Horiuchi, Agetsuma et al. (2020), Nature Communications, "CMOS-based bio-image sensor
# spatially resolves neural activity-dependent proton dynamics in the living brain", on Figshare
# item 11378433.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-26, protocol as stated in docs/protocol.md.
#
# Text read: the version of record (open access, PMC7002452), as served by Europe PMC, in
# paper/10.1038-s41467-020-14571-y.txt: main text, legends, Methods and Statistics, with the
# Supplementary Information (Supplementary Figs. 1 to 4 and their legends) appended. The text file
# drops Eqs. 1 to 7 of the Methods; they were read from the JATS XML of the same article at
# Europe PMC. No PDF of the main article was supplied, so Figs. 1 to 5 were read from their
# legends and the Results, not from the images. The Peer Review File and the Reporting Summary
# were not supplied; no claim rests on them. The dataset was known by its title only.
#
# Code read: none. The paper links no analysis code (analysis was in MATLAB, Methods) and has no
# code availability statement.
#
# Data the paper used. A CMOS proton image sensor, 128 x 32 pixels at 23.55 um pitch, 50 frames
# per s. Its voltage at each pixel is converted to pH with a voltage to pH standard curve. In vivo:
# n = 9 experiments in male C57BL/6 mice of 8 to 10 weeks, sensor inserted in the left V1 to about
# 2 mm. The mice were under urethane during the recording (Methods, Insertion of the proton image
# sensor), although the dataset's title says "awake brain". Control: n = 3 experiments with the
# sensor in HEPES-buffered saline (pH 7.4) and the same visual protocol. Protocol: 120 s of gray
# screen, then trials of a 2 s drifting grating and an 8 s gray screen, eight directions (0 to 315
# degrees in steps of 45), 30 trials per direction in random order. Bench characterization: pH
# calibration buffers, n = 12 sensors for the inter-pixel variation. Source data are said to
# be given for Figs. 2c, 2d, 4, 5b, 5c and Supplementary Figs. 1c, 1d, 3a and 4b (Data
# availability); the other recordings are "available from the author upon request".
#
# Measures (Methods, Data analysis for pH changes during visual stimulation, Eqs. 1 to 7), at each
# pixel. pH_interval is the mean pH in the intervals between stimuli, averaged over the 30 trials
# of an angle, then over the 8 angles. dpH_trial = pH_stim,trial - pH_interval. dpH_theta is
# the mean of dpH_trial over the 30 trials of an angle. dpH is the mean of dpH_theta over the 8
# angles. ddpH = dpH_theta - dpH (the "visual response at each angle"). ddpH_trial = dpH_trial -
# dpH. The criteria below use these names. By construction ddpH sums to zero over the eight angles
# at each pixel, so a rise for some directions implies a fall for others.
#
# Inconsistencies inside the paper, handled in the claims they touch: the two-way ANOVA of Fig. 5b
# is described as inside against outside the brain (Results) and as brain against HEPES saline
# (legend, Statistics), and its F is called an interaction though it has 1 numerator degree of
# freedom; the middle calibration buffer is pH 6.81 (Results) or 6.86 (Methods, Supplementary
# Fig. 1), and the highest is 9.18 or 10.01 (Supplementary Fig. 1a, b); the sensitivity is from
# five central pixels (Results, Methods) or from all pixels (Supplementary Fig. 1a legend).
#
# Not claimed: comparisons of size, coverage and resolution with other techniques (Discussion),
# which rest on cited values, and the clinical outlook.
schema_version: 2
dataset:
  archive: figshare
  id: "11378433"
paper: doi:10.1038/s41467-020-14571-y
claims:
- id: fig1-sensor-specifications
  statement: The insertable proton image sensor has 128 x 32 pixels in its pH-sensing area, a spatial
    resolution of 23.55 um per pixel and a temporal resolution of 50 frames per second.
  source: Results, Development of an insertion-type proton image sensor, paragraph 1; Figure 1b, 1c;
    Table 1
  quote: with 128 × 32 pixels in its pH-sensing area (Fig. 1b ). The spatial and temporal resolutions of
    our proton image sensor were 23.55 μm × 23.55 μm per pixel and 50 frames s −1
  expected:
  - quantity: pixels along the length of the sensing area
    value: 128
    tolerance: 0
  - quantity: pixels across the width of the sensing area
    value: 32
    tolerance: 0
  - quantity: pixel pitch
    value: 23.55
    tolerance: 2.355
    unit: um
  - quantity: frame rate
    value: 50
    tolerance: 5
    unit: frames/s
  criterion: Device specifications, stated and not tested in the paper. The pixel counts are exact
    design numbers, so their tolerance is zero. Reproduced when the recorded maps and time courses
    have these dimensions and this rate.
- id: suppfig1a-ph-sensitivity
  statement: The sensor's pH sensitivity is 51.6 mV per pH unit, above the 32.8 mV per pH unit of the
    previous 128 x 128 sensor.
  source: Results, Development of an insertion-type proton image sensor, paragraph 2; Supplementary
    Figure 1a
  quote: For the five central pixels, the pH sensitivity was determined to be 51.6 mV pH −1 (which includes
    readout circuit and charge transfer amplification) and thus surpassed that of the previous pH
    sensor (32.8 mV pH −1 )
  expected:
  - quantity: slope of voltage against pH (absolute value)
    value: 51.6
    tolerance: 5.16
    unit: mV/pH
  criterion: The slope of a linear regression of voltage readout on solution pH over the calibration
    buffers (Supplementary Fig. 1a legend). Two details are stated in two ways. Pixels, (a) the five
    central pixels (Results; Methods, Sensor and software development) or (b) the average over all
    pixels (Supplementary Fig. 1a legend). Buffers, (a) pH 4.01, 6.86 and 9.18 (Methods) or (b) pH
    4.01, 6.86 and 10.01 (Supplementary Fig. 1a legend). Reproduced when the slope is within
    tolerance under one combination. The 32.8 mV/pH of the previous sensor is a cited value
    (Futagawa et al. 2013) and is not tested.
- id: suppfig1b-defective-pixels
  statement: On average 2.89% of the sensor's pixels are defective, fewer than in the previous sensor
    (5.0%).
  source: Discussion, paragraph 3; Supplementary Figure 1b
  quote: Although we found some defective pixels in our sensor, as shown in the dark pixels in Supplementary
    Fig. 1b , the probability was 2.89%, which is smaller than that of our previous sensor (5.0%)
  expected:
  - quantity: average probability of a defective pixel
    value: 2.89
    tolerance: 0.289
    unit: percent
  criterion: The share of defective pixels of a sensor, averaged over sensors ("average defective
    probability", Supplementary Fig. 1b legend). Open in the paper, how a pixel is called defective
    (it says only that they are the dark pixels of the voltage image) and how many sensors are
    averaged. The readings are (a) the 12 sensors of Supplementary Fig. 1d and (b) the single
    representative sensor of Supplementary Fig. 1b. No threshold for "dark" can be taken from the
    paper, so any used is an assumption.
- id: suppfig1c-ph-levels-distinct
  statement: Across the pixels of a sensor, the output voltages at the three calibration pH values do not
    overlap and differ significantly for every pair of pH values.
  source: Results, Development of an insertion-type proton image sensor, paragraph 2; Supplementary
    Figure 1c
  quote: groups of pixel-by-pixel values at the three different pH conditions (pH 9.18, 6.81, and 4.01) did
    not overlap each other and were statistically distinct
  statistics:
  - about: output voltage over pixels, all pairs of the three pH conditions
    test: one-way ANOVA followed by Tukey's test
    p: 0.001
    p_relation: "<"
    n: 128 x 32 pixels of a representative sensor
  criterion: Over the pixels of the representative sensor, a one-way ANOVA of output voltage on pH
    condition followed by Tukey's test (Statistics; Supplementary Fig. 1c legend). Reproduced when
    all three pairs have p < 0.001 and the ranges (minimum to maximum) of the three voltage
    distributions do not overlap. The paper does not say whether defective pixels are in the
    distributions. The readings are (a) all 128 x 32 pixels, the n the legend gives, and (b)
    defective pixels left out. Partially reproduced when the tests hold and the ranges overlap under
    both readings.
- id: suppfig1d-inter-pixel-variation
  statement: Inter-pixel variation of the output voltage is low. Over 12 sensors its SD is 0.0061 at pH
    9.18, 0.0037 at pH 6.81 and 0.0171 at pH 4.01, below the SD of 0.027 of an earlier report.
  source: Results, Development of an insertion-type proton image sensor, paragraph 2; Supplementary
    Figure 1d
  quote: We further calculated the standard deviation (SD) over multiple devices ( n = 12 sensors in total;
    SD = 0.0061 ± 0.0013 (pH 9.18), 0.0037 ± 0.0027 (pH 6.81), 0.0171 ± 0.0117 (pH 4.01) as
    illustrated in Supplementary Fig. 1d ). These inter-pixel variations were relatively small when
    compared to the value (SD = 0.027) shown in the previous report
  expected:
  - quantity: mean over sensors of the inter-pixel SD, pH 9.18
    value: 0.0061
    tolerance: 0.0013
  - quantity: mean over sensors of the inter-pixel SD, pH 6.81
    value: 0.0037
    tolerance: 0.0027
  - quantity: mean over sensors of the inter-pixel SD, pH 4.01
    value: 0.0171
    tolerance: 0.0117
  criterion: For each sensor and buffer, the SD of the output voltage over pixels, then summarized over
    the 12 sensors (Supplementary Fig. 1d legend). The tolerances are the paper's own ± values. The
    paper gives no unit (the measure is a voltage output) and does not say whether the central value is a mean or a
    median, or whether ± is an SD or an SEM. The readings for the central value are (a) the mean and
    (b) the median, the center line of the box plot. Reproduced when all three values are within
    tolerance under one reading and each is below 0.027.
- id: suppfig2-insertion-depth
  statement: The photoelectric effect locates the brain surface on the sensor and shows that the sensor was
    inserted to about 2.0 mm from the brain surface.
  source: Results, Visualized pH changes in live animals by visual stimulus, paragraph 2; Supplementary
    Figure 2
  quote: After inserting the proton image sensor into the brain, we measured the depth of insertion to be
    approximately 2.0 mm from the brain surface using the photoelectric effect
  expected:
  - quantity: insertion depth from the brain surface
    value: 2.0
    tolerance: 0.2
    unit: mm
  criterion: The voltage averaged over the 10 s before exposure is subtracted from the voltage averaged
    over 10 s of white light, and the pixels outside the brain show the larger change (Methods,
    Insertion of the proton image sensor into the visual cortex). Depth is the number of pixels
    below that border times the 23.55 um pitch. The paper gives no threshold for the border and does
    not say whether 2.0 mm is one experiment or typical of the nine. The readings are (a) the
    representative experiment and (b) the average over experiments.
- id: suppfig3-histology-v1
  statement: Histology after the recordings shows the sensor's insertion tract within the primary visual
    cortex.
  source: Results, Visualized pH changes in live animals by visual stimulus, paragraph 2; Supplementary
    Figure 3
  quote: The insertion tract of the proton image sensor can clearly be seen within the primary visual cortex
    which indicates that it was inserted correctly
  criterion: Judged by eye in the paper, on one sagittal section, with no measure. Reproduced when the
    section image shows the tract and its position can be placed in V1. The paper names no atlas or
    landmark on the section, so placing it in V1 from the image alone is an assumption.
- id: fig2c-direction-specific-patterns
  statement: In the mouse V1, each of the eight drifting grating directions induces a distinct spatial
    pattern of pH change over the sensor's pixels.
  source: Results, Visualized pH changes in live animals by visual stimulus, paragraph 3; Figure 2c
  quote: our proton image sensor with its resolution of micrometers and milliseconds captured distinct
    spatial patterns of pH changes in the V1 induced by each of the eight differently oriented
    drifting gratings
  criterion: The measure is ddpH at each pixel and direction (Eq. 6; Fig. 2 legend), in the
    representative mouse. The paper shows the maps and gives no measure or test of how distinct they
    are. The readings its text allows are (a) direction dependence as the paper describes it for the
    pixel distributions (Results, Distribution of angle-specific pH changes, paragraph 1), where the
    maps shift to alkaline for some directions and to acidic for others; and (b) contrast with the
    saline control of Fig. 2d, where for every direction more pixels of the brain map than of the
    saline map lie outside the 95% interval of the saline values (Methods, Data analysis; interval
    readings as in fig4-more-pixels-beyond-threshold). Reproduced when both hold, partially
    reproduced when one does. As ddpH sums to zero over directions at each pixel, (a) alone is weak
    evidence.
- id: fig2d-no-change-in-saline
  statement: The same visual protocol with the sensor in HEPES-buffered saline gives no significant pH
    changes.
  source: Results, Visualized pH changes in live animals by visual stimulus, paragraph 3; Figure 2d
  quote: As expected, there were no significant changes in pH observed in the HEPES-buffered saline
    experiments
  criterion: A claim of absence for which the Results name no test. The paper applies two pixel tests to
    its saline data. The readings are (a) the one-sample t-test at each pixel and direction,
    p < 0.05 (Fig. 5a legend; Methods, Eq. 7), and (b) ddpH outside the 95% interval of the saline
    values (Methods, Data analysis; interval readings as in fig4-more-pixels-beyond-threshold). The
    paper calls the saline pixels that pass (b) the false-positive rate (Fig. 4 legend) but states no
    rate that would count as a change. The rate each test implies by chance is 5% of pixels, and it
    is used here as the limit; that limit is an assumption. Reproduced when, for the representative
    saline experiment, no more than 5% of the pixels pass, over the eight directions together. The
    share is reported per direction as well.
- id: fig3-more-large-changes-in-brain
  statement: In a representative mouse, more pixels show large pH changes than in HEPES-buffered saline, by
    an amount that depends on the grating direction.
  source: Results, Distribution of angle-specific pH changes by visual stimulus, paragraph 1; Figure 3a,
    3b
  quote: In live mice (Fig. 3a ), a greater number of pixels showed large pH changes, which were dependent
    on the direction of the drifting gratings as compared with HEPES-buffered saline experiments
  criterion: Per direction, the number of pixels whose ddpH lies outside the thresholds (red lines in Fig.
    3), in the representative mouse and in the representative saline experiment. The thresholds are
    the 95% interval of the saline values, with the readings named in
    fig4-more-pixels-beyond-threshold. Reproduced when the count is higher in the mouse for all eight
    directions; partially reproduced when it is higher only for the sum over directions. No test is
    reported. The counts per direction are shown, as the paper gives no measure of their dependence
    on direction.
- id: fig3a-direction-of-shift
  statement: In a representative mouse, the distribution of pH changes over pixels is shifted towards
    alkalinity for gratings at 0, 90 and 270 degrees and towards acidity at 45, 135 and 180 degrees.
  source: Results, Distribution of angle-specific pH changes by visual stimulus, paragraph 1; Figure 3a
  quote: In live mice, the distributions in the sizes of pH changes at individual pixels were shifted towards
    alkalinity in response to drifting gratings directions of 0°, 90°, and 270°, whereas these
    distributions were shifted towards acidity in response to drifting gratings directions of 45°,
    135°, and 180°
  criterion: The measure is the distribution over pixels of ddpH (Eq. 6; Methods, Data analysis) for each
    direction, where positive is alkaline. How the shift is judged is open. The readings are (a) the
    sign of the mean or median of ddpH over pixels and (b) which of the two thresholds of Fig. 3 more
    pixels exceed. Which pixels enter is also open, (i) all pixels or (ii) those in the brain, below
    the dotted border of Fig. 2c. Reproduced when all six named directions have the stated sign,
    partially reproduced when four or five do. The paper does not say whether the mouse of Fig. 3a is
    that of Fig. 2c; both are called representative, and using the Fig. 2c mouse is an assumption.
    The directions 225 and 315 degrees are not described and are only reported.
- id: fig3b-no-shift-in-saline
  statement: The direction-dependent shifts of the pH change distributions are not observed in
    HEPES-buffered saline.
  source: Results, Distribution of angle-specific pH changes by visual stimulus, paragraph 1; Figure 3b
  quote: In contrast, these direction-dependent pH changes were not observed in HEPES-buffered saline pH
    measurements, which was expected
  criterion: A claim of absence with no test reported; the paper compares the distribution of ddpH in one
    saline experiment with the red lines, the 95% interval of the saline values (Fig. 3 legend;
    interval readings as in fig4-more-pixels-beyond-threshold). Reproduced when, for each of the
    eight directions, the median ddpH over the pixels of the representative saline experiment lies
    inside that interval; not reproduced when any lies outside. The use of the median as the center
    of the distribution is an assumption. The medians are reported beside those of the mouse.
- id: fig4-more-pixels-beyond-threshold
  statement: Pooled over experiments, the proportion of pixels whose pH change exceeds the saline 95%
    interval is higher in mouse brains (n = 9) than in HEPES-buffered saline (n = 3), for the
    different grating directions.
  source: Results, Distribution of angle-specific pH changes by visual stimulus, paragraph 1; Figure 4a,
    4b
  quote: Next, we pooled this data across all experiments ( n = 9 experiments in brains, n = 3 in HEPES
    control), for each of the drifting gratings directions (Fig. 4 ). This confirmed that our sensor
    was able to detect brain state-specific patterns of pH change
  criterion: For each experiment and direction, the percentage of pixels whose ddpH (Eq. 6) exceeds the 95%
    confidence interval of the saline values (Methods, Data analysis; Fig. 4 legend). The paper
    reports no test and no numbers for this figure. Reproduced when the median over the nine brain
    experiments is higher than the median over the three saline experiments (the center lines of the
    box plots) for all eight directions; partially reproduced when it is for five to seven. How the
    interval is computed is open. The readings are (a) the range holding the central 95% of the
    saline pixel values, which fits the legend's remark that the saline proportions "suggest the
    false-positive rate"; (b) the mean of the saline values plus and minus 1.96 SD; and (c) the
    confidence interval of the mean itself, the literal wording ("95% confidence interval for the
    mean change in pH"). Each is taken per direction, as red lines are drawn on each histogram, from
    the saline values averaged over the three experiments (Fig. 3 legend). When the proportions
    themselves are at hand as source data, they are used as given and these readings do not matter.
- id: fig5a-significant-pixels-differ-by-direction
  statement: In a representative mouse, pixels with statistically significant acidic or alkaline changes
    are found during visual stimuli, and their spatial distribution differs with the direction of
    the stimulus.
  source: Figure 5a legend
  quote: Pixels with a significant decrease (acidic change, p < 0.05) are shown in blue, while pixels with a
    significant increase (alkaline change, p < 0.05) are marked in yellow. The spatial distribution
    differed depending on the direction of the stimulation
  criterion: At each pixel and direction, a one-sample t-test over the 30 trials, p < 0.05, not corrected
    for multiple comparisons as none is mentioned; a mean above the reference is alkaline, below it
    acidic. The reference is described in three ways. (a) The trial values dpH_trial against the mean
    over all directions and trials dpH, which equals ddpH_trial against zero (Fig. 5 legend). (b)
    ddpH_trial against dpH, as the Methods say literally (Methods, Data analysis, after Eq. 7). (c)
    The mean pH of the 30 trials of a direction against the pixel's mean over all directions and
    trials, averaged also over the nine mice or three saline samples (Statistics). Sidedness is not
    stated; two-sided is the standard choice, and both signs are reported. No measure of the
    difference between the maps is given. Reproduced when, under one reading, more than the 5% of
    pixels expected by chance are significant over the eight directions together and the sign
    that is in the majority is not the same for all directions. This rule for "differed" is
    an assumption, and the maps are shown.
- id: fig5b-anova-brain-vs-saline
  statement: The number of pixels with statistically significant pH changes, per grating direction, is
    higher in mouse brains than in HEPES-buffered saline (two-way ANOVA, F(1, 95) = 8.32, p =
    0.005).
  source: Results, Distribution of angle-specific pH changes by visual stimulus, paragraph 2; Figure 5b
  quote: Two-way ANOVA analyses revealed a significant difference between the number of pixels within the
    brain and those located outside the brain surface (interaction ... F (1, 95) = 8.32, p = 0.005)
  statistics:
  - about: number of significant pixels, brain against HEPES-buffered saline (called an interaction in
      the Results)
    test: two-way ANOVA
    statistic: F(1, 95) = 8.32
    p: 0.005
    n: 9 mouse and 3 HEPES-buffered saline experiments, 8 directions each
  expected:
  - quantity: F of the two-way ANOVA
    value: 8.32
    tolerance: 0.832
  criterion: A two-way ANOVA on the number of significant pixels (one-sample t-test, p < 0.05, as in
    fig5a-significant-pixels-differ-by-direction) with factors preparation and direction, one value
    per experiment and direction (Fig. 5b legend; Statistics). The groups are described in two ways,
    (a) mouse brain against HEPES saline (Fig. 5b legend; Statistics) and (b) pixels inside against
    outside the brain in the mice (Results). Reading (a) fits the printed degrees of freedom, as 12
    experiments by 8 directions give 96 values and 95 total degrees of freedom. The effect is also
    open, (i) the main effect of the group, which has the 1 numerator degree of freedom printed, or
    (ii) the interaction, as the Results call it, which would have 7. The measure is (1) the number
    of pixels (Fig. 5b legend) or (2) their relative abundance (Statistics), and the pixels counted
    are those of the whole sensing area or those in the brain. Reproduced when, under one
    combination, the effect has p < 0.01 (the legend's mark), F is within tolerance and the brain
    counts are higher; partially reproduced when the effect is significant at p < 0.05 with brain
    counts higher and F is outside tolerance.
- id: fig5c-pooled-brain-vs-saline
  statement: Pooled over all grating directions, the number of pixels with significant pH changes is higher
    in mouse brains than in HEPES-buffered saline (unpaired t-test, p < 0.001).
  source: Figure 5c legend; Results, Distribution of angle-specific pH changes by visual stimulus,
    paragraph 2
  quote: The number of pixels of significant changes in pH was pooled across all eight drifting gratings
    directions. An unpaired t -test indicated a significant difference between brain and
    HEPES-buffered samples (*** p < 0.001)
  statistics:
  - test: unpaired t-test
    p: 0.001
    p_relation: "<"
    n: 9 mouse and 3 HEPES-buffered saline experiments
  criterion: An unpaired t-test of the pixel counts of fig5b-anova-brain-vs-saline, pooled over the eight
    directions, brain against saline (Fig. 5c legend; Statistics). Pooling is open. The readings are
    (a) one value per experiment and direction, 72 against 24, and (b) one value per experiment,
    summed or averaged over directions, 9 against 3, the n the legend gives. The Results describe the
    groups as pixels inside against outside the brain, the legend and Statistics as brain against
    saline, and the latter is followed. The test is taken as the two-sided Student's t-test with equal
    variances, the standard reading of the name; Welch's version is shown as a variant. Reproduced
    when p < 0.001 with the brain higher under one reading, partially reproduced when only p < 0.05
    is reached.
- id: suppfig4a-three-response-types
  statement: In a representative experiment, pixels in the brain show alkaline, acidic or neutral responses
    to the visual stimulus, with pH changing over time around stimulus onset.
  source: Results, Temporal change in pH by visual stimulation, paragraph 1; Supplementary Figure 4a
  quote: The response pattern at each pixel was categorized as an alkaline response, acidic response, or
    neutral response based on whether the pH was statistically increased, decreased, or unchanged by
    visual stimulation. This clearly indicated the temporally dynamic change in pH at each pixel
  criterion: For the pixels in the brain of the representative experiment at 90 degrees (the data of Fig.
    2c, Supplementary Fig. 4a legend), a two-sample t-test at p < 0.05 of the 2 s before the stimulus
    against the 2 s stimulus across the 30 trials (Methods, Data analysis, last paragraph).
    Significant increases are alkaline, decreases acidic, the rest neutral. The value per trial is
    not stated; the mean over each 2 s window is the plain reading. The paper gives no counts.
    Reproduced when all three categories are present and more than the 5% of pixels expected by
    chance are alkaline or acidic together. That limit is an assumption.
- id: suppfig4b-time-constants
  statement: Over all pixels, directions and animals, brain pH changes within less than a second of visual
    stimulation, with fast time constants of 250.2 ms (alkaline) and 231.0 ms (acidic) and slow ones
    of 14.19 s and 6.99 s.
  source: Results, Temporal change in pH by visual stimulation, paragraph 1; Supplementary Figure 4b
  quote: calculated the time constant of acidic and alkaline change in brain pH during visual stimulation (
    τ alkali, fast = 250.2 ms, τ alkali, slow = 14.19 s, τ acid, fast = 231.0 ms, τ acid, slow = 6.99
    s). These results demonstrate that our sensor successfully detected the sub-second order temporal
    change in brain pH during visual stimulation
  expected:
  - quantity: alkaline response, fast time constant
    value: 250.2
    tolerance: 25.02
    unit: ms
  - quantity: alkaline response, slow time constant
    value: 14.19
    tolerance: 1.419
    unit: s
  - quantity: acidic response, fast time constant
    value: 231.0
    tolerance: 23.1
    unit: ms
  - quantity: acidic response, slow time constant
    value: 6.99
    tolerance: 0.699
    unit: s
  criterion: The time courses of the pixels in each category (suppfig4a-three-response-types), with the
    pre-stimulus mean subtracted, are summarized over all pixels, directions and the 9 animals, the
    line being the median over animals, and the activation phase from time zero is fitted with a
    two-component exponential equation (Supplementary Fig. 4b legend; Methods, Data analysis, last
    paragraph). Three details are open. The end of the activation phase, (a) the end of the 2 s
    stimulus or (b) the peak of the response. The trace fitted, (a) the median over animals that is
    drawn or (b) the individual animals together ("over all mouse samples", Methods). The equation,
    (a) a sum of two rising exponentials starting from zero or (b) the same with a free constant
    term. Starting values of the fit are not given; several are tried and the best fit kept.
    Reproduced when all four constants are within tolerance under one combination; partially
    reproduced when they are not, but both fast constants are below 1 s ("sub-second order") under
    every combination. The slow constants are longer than the 2 s stimulus, so the fit may constrain
    them poorly; the spread over the readings is reported.
E
python tools/claims_check.py claims/horiuchi-2020.yaml paper/*.txt; grep -nE "—|rather" claims/horiuchi-2020.yaml; git status --short; grep -n "Tukey\|turkey" paper/*.txt | head -3; grep -n "(interaction" paper/*.txt | cut -c1-20
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/horiuchi-2020.yaml` with 18 claims. The quote checker reports 18 quotes, 3 statistical values and 0 problems. I did not commit anything or open the dataset.

**Text read**
- **Article:** the version of record (Europe PMC, PMC7002452), including the main text, legends, Methods and Statistics.
- **Supplement:** the Supplementary Information (Supp. Figs. 1 to 4), as included in the text file.
- **Equations:** the text file drops Methods Eqs. 1 to 7, so I read them from the article's XML at Europe PMC.
- **Code:** the paper links no analysis code.

**Counts**

| Item | Claims |
|---|---|
| Quotes | 18 |
| Criteria | 18 |
| Reported statistics | 3 (Supp. Fig. 1c, Figs. 5b and 5c) |
| Expected values | 7 |

**Details the paper leaves open, with the readings named**
- **Saline 95% interval (Figs. 2c to 4):** central 95% of pixel values, mean ± 1.96 SD, or confidence interval of the mean.
- **Fig. 5a t-test reference:** the legend, the Methods and the Statistics section each describe it differently, so all three are named.
- **Fig. 5b ANOVA:**
  - Groups: the Results compare inside with outside the brain, while the legend and Statistics compare brain with saline. The printed F(1, 95) fits brain against saline.
  - Effect: it is called an interaction, but its 1 degree of freedom fits a main effect of group.
  - Measure: pixel number or relative abundance, over the whole sensor or only the pixels in the brain.
- **Fig. 5c pooling:** 72 against 24 values, or 9 against 3.
- **Fig. 3a shift:** sign of the mean or median, or which threshold more pixels exceed; all pixels or only those in the brain. The paper does not say whether this is the Fig. 2c mouse.
- **Supp. Fig. 4b fit:** end of the fitted window, trace fitted, and whether there is a constant term.
- **Calibration (Supp. Fig. 1):**
  - Sensitivity: five central pixels or all pixels, and top buffer pH 9.18 or 10.01.
  - Defective pixels: which sensors are averaged, and whether these pixels are included in the voltage distributions.
  - Inter-pixel SD: mean or median over sensors.
- **Insertion depth (Supp. Fig. 2):** one representative experiment or the average over experiments.

**Rules that are assumptions, marked as such in the file**
- The 5% chance limit for significant pixels (Figs. 2d, 5a and Supp. Fig. 4a).
- The rule for when the Fig. 5a maps "differ".
- The median as the centre of the distribution in Fig. 3b.

**Missing or limited**
- There was no PDF of the main article, so Figs. 1 to 5 were read from their legends and the Results.
- The paper gives no numbers or test for Fig. 4, and no test for Figs. 2c, 2d or 3.
- It gives no threshold for a defective pixel or for the brain surface border.
- The Peer Review File and Reporting Summary were not supplied; no claim needs them.
- The dataset title says "awake brain", but the Methods describe mice under urethane. This is noted in the opening comment.

## End of run

11 turns, 3 minutes, $0.95 at API prices, result: success.
