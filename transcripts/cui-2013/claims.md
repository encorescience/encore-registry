# cui-2013 · claims · run 51072141212

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims tools; wc paper/*.txt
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
grep -n '^#' docs/protocol.md; ls -la paper claims tools schemas; wc paper/*.txt
```

**Agent calls Bash**

```bash
cat schemas/claims.schema.json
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
[... 333 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
awk '/^#+ .*Reader/{f=1;print;next} /^## /{if(f)exit} f' docs/protocol.md | head -c 29000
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
ls -la paper papers 2>/dev/null | head -20; wc paper/*; ls papers/datasets/ | grep -i cui; cat papers/datasets/cui-2013.yaml; ls claims | grep -i -E 'cui|mt-1'; grep -rl "mt-1" --include=*.yaml . | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
f=$(ls paper/*.txt | grep -v data-desc | head -1); head -c 28000 "$f"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
f=$(ls paper/*.txt | grep -v data-desc | head -1); tail -c +28001 "$f" | head -c 28000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
f=$(ls paper/*.txt | grep -v data-desc | head -1); tail -c +56001 "$f" | head -c 28000
```

Result: not kept, because it reads the paper's text.

**Agent**

The paper names no code. I'll check that, then read the dataset description, a recent claims file for current conventions, and the figure pages whose symbols are garbled.

**Agent calls Bash**

```bash
cat paper/mt-1.data-description.txt; cat papers/match/crcns-mt-1.yaml; grep -n -i -E 'supplement|github|code |available|http|www' paper/10*.txt | head -20; ls -t claims | head -5; grep -l "crcns" claims/*.yaml papers/datasets/*.yaml | head; which pdftoppm; python -c "import fitz; print(fitz.__doc__)"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 9000 claims/asari-2009.yaml; echo; echo ======; head -60 claims/azcorra-2023.yaml
```

```
# Claims for Asari & Zador (2009), J Neurophysiol 102:2638-2656, on CRCNS ac-1.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-11-10,
# protocol pilot-14 as stated in docs/protocol.md. The writer did not look at the dataset's data or
# files; only its description on crcns.org (paper/ac-1.data-description.txt) was read.
#
# Text read: the version of record, as a text extraction of the publisher's PDF (PyMuPDF), with
# the PDF. The extraction garbles some symbols (Greek letters, "<", ">", "~", "=" and "+/-" print
# as a replacement glyph); they were read from context, and quotes are cut around them. The PDF
# pages could not be rendered in this run, so figure axes were not read; every value used here is
# printed in the text or a legend. The online supplement (Supplemental Figures S1 to S10) was not
# supplied and was not read. The main findings rest on the main-text Figures 2 to 9 and their
# legends; the supplement holds example traces (S2 to S10) and the "silence probe" analysis (S1),
# whose one claim (figs1-silence-probe) is quoted from the Methods only.
#
# Code read: none. The paper links no code; it says all analysis was done in MATLAB.
#
# Data the paper used. Long-Evans rats, 20 to 28 days old, anesthetized with ketamine and
# medetomidine; in vivo blind patch recordings sampled at 10 kHz.
# - A1 current clamp (whole cell): 194 cells in 139 animals, of which 123 met the analysis
#   criterion (at least 4 repeats of a probe tested with at least 2 conditioning stimuli). By
[... 182 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1523-jneurosci.0203-13.2013.pdf",
 "pages": "2,4,6-11"
}
```

Result: not kept, because it reads the paper's text.

**Agent**

The pages can't be rendered with poppler here, so I'll see which other PDF tools are available.

**Agent calls Bash**

```bash
which gs mutool pdftotext convert magick qpdf node google-chrome chromium firefox; pip list 2>/dev/null | grep -i -E 'pdf|pillow|mupdf|fonttools|numpy'; cat requirements*.txt pyproject.toml 2>/dev/null | grep -i pdf; ls ~/.cache/uv 2>/dev/null | head -3; python -m pip download --no-deps -d "$TMPDIR/whl" pypdfium2 2>&1 | tail -3
```

**Agent calls Bash**

```bash
grep -n '�' paper/10*.txt | sed -n '1,200p' | cut -c1-170
```

```
/opt/hostedtoolcache/node/22.24.0/x64/bin/node
/usr/bin/google-chrome
/usr/bin/chromium
/usr/bin/firefox
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 4.1/4.1 MB 87.9 MB/s  0:00:00
Saved /tmp/claude-1001/whl/pypdfium2-5.16.0-py3-none-manylinux_2_17_x86_64.manylinux2014_x86_64.whl
Successfully downloaded pypdfium2
```

Result: not kept, because it reads the paper's text.

**Agent**

A PDF renderer downloaded fine. I'll unpack it in the temp directory and view the pages.

**Agent calls Bash**

```bash
cd "$TMPDIR" && mkdir -p lib pages && python -m zipfile -e whl/pypdfium2*.whl lib && pip download --no-deps -d whl pillow -q 2>&1 | tail -1; python -m zipfile -e whl/pillow*.whl lib
cat > r.py <<'E'
import sys,os
T=os.environ['TMPDIR'];sys.path.insert(0,T+'/lib')
import pypdfium2 as p
d=p.PdfDocument(sys.argv[1])
for i in (2,4,6,7,8,9,10,11,12): d[i-1].render(scale=2.2).to_pil().convert('RGB').save(f'{T}/pages/p{i}.png')
E
python r.py paper/10.1523-jneurosci.0203-13.2013.pdf; ls -la pages; pwd
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pages/p2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pages/p4.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pages/p7.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pages/p8.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pages/p9.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pages/p11.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pages/p12.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pages/p6.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pages/p10.png"
}
```

Result: no output.

**Agent**

The paper links no code and refers to no supplement, and the rendered pages settle the garbled symbols. Now I'll write the claims file.

**Agent calls Bash**

```bash
cat > claims/cui-2013.yaml <<'EOF'
# Claims for Cui, Liu, Khawaja, Pack & Butts (2013), J Neurosci 33(42):16715-16728, on CRCNS mt-1.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
# protocol pilot-20 as stated in docs/protocol.md. The writer did not look at the dataset's data or
# files; only its description on crcns.org (paper/mt-1.data-description.txt) was read.
#
# Text read: the version of record, as a text extraction of the publisher's PDF (PyMuPDF), with
# the PDF. The paper refers to no supplement. The extraction garbles symbols ("=", "<", ">", "+/-",
# minus and Greek letters print as one replacement glyph); they were read from the rendered PDF
# pages, and quotes are cut around them. Values said to be read from a figure are approximate.
# Code read: none. The paper links no code and gives no data location. The dataset's description
# lists Matlab demonstration functions; they are files of the dataset and were not opened.
#
# Data the paper used (Methods, Electrophysiology; Visual stimuli; Data analyses).
# - Two adult rhesus macaques, M1 and M2 (one female, one male), fixating within 2 degrees of a
#   point. 102 well-isolated single units in area MT, 63 (M1) and 18 (M2) on single electrodes and
#   21 (M1) on a multisite linear array. 94 units kept.
# - Continuous optic flow, a random-dot field whose velocity field is a random combination of six
#   components (horizontal and vertical translation, expansion, rotation, two shears), each
#   low-pass filtered Gaussian noise (cutoff 2 or 5 Hz). For 84 units (M1), shown in an aperture of
#   8 to 20 degrees moving slowly around the receptive field; for 18 units (M2), full screen or a
#   static 30-degree aperture. Refresh 60 Hz (73 units, M1) or 75 Hz (11 M1, 18 M2). Blocks of 6 or
#   8 min, all different, median about 18 min per unit.
# - For 20 units, a repeated 5-s segment with the aperture centered on the receptive field.
# - Before the optic flow, direction, speed and size tuning with random-dot motion.
# - Eye position at 500 Hz; 53 recordings had eye signals good enough for the eye movement analysis.
#
# THE FIT (Methods, Data analyses and Modeling of MT neurons). Criteria that say "the fit" mean this.
# - Spikes in 25-ms bins. Data from 100 ms before a fixation break (gaze more than 1.5 degrees from
#   the fixation point) to 500 ms after recovery left out; only fixations longer than 1 s used.
# - The recording is cut into 10-s segments, split at random, 80% to fit and 20% to cross-validate.
# - Poisson log-likelihood (Eq. 1), rate r = F[g - b] with F = log(1 + exp(.)) (Eq. 2).
# - Velocity field sampled on a 15 x 15 grid at 2 degrees. Subunit output is a speed-tuning function
#   times a direction-tuning function (Eq. 3). Speed tuning is a sum of 10 tent functions with
#   centers equally spaced on a log scale; direction tuning is exp[b cos(theta - theta_p)] (Eq. 6).
# - MO model, one component with spatial weights and a temporal kernel of 40 parameters at 25 ms
#   (Eq. 5). ES model, an excitatory component (weights >= 0) plus direction-selective suppression
#   (DS-Sup, Eq. 7) and/or non-direction-selective suppression (NS-Sup, Eq. 8, no direction
#   tuning), with weights <= 0, each with its own speed tuning, weights and kernel.
# - Parameter sets optimized in alternation. Excitation is fitted first, from a kernel of 1 over 50
#   to 150 ms and 0 elsewhere, b = 1, speed tuning linear on the log scale, and the best of 8
#   directions; DS-Sup is added from the direction that most improves the model, NS-Sup is
#   optimized together with the rest.
# - Penalties. Second derivative or Laplacian on the kernel and speed tuning, the same strength for
#   all cells; squared slope to the four neighbors ("smoothness") and absolute value ("sparseness")
#   on the spatial weights; smoothness set per cell and component on a reserved 20% of the fitting
#   data.
# - Four models per cell (excitation only; with DS-Sup; with NS-Sup; with both). The best
#   cross-validated one is the cell's model. No margin or test is asked of the difference.
#
# DETAILS THE PAPER LEAVES OPEN in the fit, with the readings run. Criteria cite them by label.
# O1. LLx percentages. Eq. 1 is "up to an additive constant", and a percentage needs a zero. The
#     axis of Figure 4B is LLx in bits/spk. Readings are (a) LLx is the gain over the null model
#     that predicts the mean rate (named in Data analyses), per spike in bits, and the improvement
#     is (ES - MO)/MO; (b) the same gain with the improvement divided by the value of the model with
#     both components, as the legend of Figure 3F words it.
# O2. The reference. Improvements are "over the MO model", while the four models compared start from
#     "only excitation". Eqs. 5 and 6 and Eq. 7 without suppression have the same form, but only the
#     excitatory weights are said to be constrained positive. Readings are (a) the two are one model;
#     (b) the MO model has spatial weights free in sign.
# O3. Penalty strengths. No value is given, nor how the common strengths and the sparseness strength
#     were chosen. Readings are (a) sparseness common to all cells, like the kernel and speed
#     penalties; (b) sparseness chosen with smoothness on the reserved 20%. The search grid is a
#     standard choice.
# O4. Temporal kernel range. 40 parameters at 25 ms cover 1 s; Figures 2E and 3D plot 0 to 600 ms.
#     Readings are (a) 40 lags from 0 ms, main; (b) lags to 600 ms.
# O5. Position of the 30-degree grid. Readings are (a) centered on the mean aperture position (the
#     receptive field center for the moving aperture, Visual stimuli); (b) centered on the screen.
#     Points outside the aperture have no motion and are given zero speed, where the speed tuning
#     drawn in Figures 2C and 3B is zero.
# O6. Tent centers for speed. Only the log spacing and the number (10) are given; Figures 2C and 3B
#     draw 0 to 16 degrees/s. A standard choice covering the speeds shown is used.
# O7. The random split has no seed; one is fixed, and the spread over at least 5 splits is shown.
# O8. The printed parameter counts do not add up. 225 + 40 + 10 + 2 + 1 is 278, but the MO model is
#     said to have 307 (917 with both components). The text says "NS-Sup" for both the 306 and the
#     304 added parameters; the first must be DS-Sup. The described components are followed.
# O9. "+/-" is not defined except once as an SE (Results, Selectivity and coding, paragraph 2). It
#     is taken as the paper's uncertainty of the average, and is the tolerance where printed.
# O10. The average of a percentage improvement. Results give medians (25.3%, 26.2%) and the legend of
#     Figure 4 other values (22.0%, 21.7%) for the same data. Where the paper does not say which is
#     meant, mean and median over cells are both run.
# O11. Tests not named. The panels of Figure 5B to 5E give p-values with no test. The paper's tests
#     for paired values are the Wilcoxon signed-rank test (Figures 4 and 7A) and the t test
#     (Figures 7 and 8). Readings are (a) Wilcoxon signed-rank, main; (b) paired t test.
#
# Inconsistencies in the paper. The Discussion says "for the majority of the cells" the best model
# has both suppressive components, against 33 of 94 in the Results; the Results are followed. The
# Abstract's "approximately one-third" with opposite overlapping suppression is 15 of 55 in the
# Results. Methods cite a Figure 5G that does not exist.
#
# Statements left without a claim, as the paper gives neither a number nor a measure: the
# reliability of responses to repeats (Fig. 1B, one neuron), relaxing the same tuning at all
# positions (data not shown), the effect of eye movements on responses (data not shown), and
# orthogonal DS-Sup being usually confined to one side of the receptive field (Fig. 6B).
schema_version: 2
paper: doi:10.1523/jneurosci.0203-13.2013
claims:
- id: methods-recordings
  statement: The sample is 102 single MT units, 63 (M1) and 18 (M2) on single electrodes and 21 (M1)
    on a multisite array; 84 were tested with a moving aperture and 18 without, 20 also with
    repeats of a 5-s segment, for a median of about 18 min per unit.
  source: Methods, Electrophysiology recordings and behavioral task; Methods, Visual stimuli,
    paragraphs 1 and 2
  quote: Extracellular recordings were performed on 102 well-isolated single units in area MT ...
    For the majority of cells ... the stimulus was displayed in a slowly moving aperture ... the data
    were thus combined to form a longer continuous stimulus with a median length of ... 18 min/unit
    ... For a subset of recordings ... we showed a repeated short segment of the stimulus (5 s)
  expected:
  - quantity: single units recorded
    value: 102
    tolerance: 0
  - quantity: units with the moving aperture
    value: 84
    tolerance: 0
  - quantity: units with full-screen or static 30-degree aperture
    value: 18
    tolerance: 0
  - quantity: units at a 60-Hz refresh rate
    value: 73
    tolerance: 0
  - quantity: units with repeats of a 5-s segment
    value: 20
    tolerance: 0
  - quantity: median stimulus duration per unit
    value: 18
    tolerance: 1.8
    unit: min
  criterion: Counts of units by aperture condition, refresh rate and presence of repeats, as the
    Methods define them. Tolerance 0 for counts, as they define the sample; 10% for the duration,
    printed as approximate. The paper does not say whether the 18 min is before or after removing
    fixation breaks. Both readings are run (whole stimulus, as "length" of the "continuous
    stimulus" suggests, and the data kept for the fit), and the value holds under either.

- id: methods-exclusions
  statement: Eight of the 102 units were excluded, two from M1 because a null model predicting the
    mean rate outperformed all stimulus-dependent models and six from M2 because the fitted
    receptive field did not align with the hand-mapped center, leaving 94.
  source: Methods, Data analyses, paragraph 2
  quote: Of the 102 units recorded, we excluded eight units for the following reasons. From monkey
    M1, two units were excluded because they did not have a consistent stimulus-dependent response
    ... We also excluded six units recorded from monkey M2, in which the measured receptive field did
    not align with the hand-mapped receptive field center ... The remaining 94 units were included
    for this study
  expected:
  - quantity: M1 units for which the null model beats every stimulus-dependent model
    value: 2
    tolerance: 0
  - quantity: M2 units with under 30% of excitatory weight within 7.5 degrees of the receptive
      field center
    value: 6
    tolerance: 0
  criterion: The fit, then the two rules of Data analyses, paragraph 2. A unit fails the first when
    the null model's cross-validated likelihood is above that of all the models fitted, and an M2
    unit fails the second when less than 30% of its summed excitatory weights lie within 7.5
    degrees of the hand-mapped center. Tolerance 0, as the counts define the sample. Which model's
    excitatory weights are meant is not said; the readings are the excitation-only fit and the
    selected model. O3, O5 and O7 apply. The units that fail are listed, as the later claims use the
    rest.

- id: methods-fixational-eye-movements
  statement: During fixation the median drift speed was 1.515 degrees/s, small against a typical
    stimulus speed of about 20 degrees/s, and microsaccades occurred at 1.77 Hz.
  source: Methods, Data analyses, paragraph 4
  quote: The speed of fixational drift was small during fixation (median, 1.515 ... 0.090°/s)
    compared with the typical speed of the stimulus ... Microsaccades were detected using the
    algorithm proposed previously (Engbert and Mergenthaler, 2006) and were observed to occur with
    a frequency of 1.77 ... 0.10 Hz during the experiment
  expected:
  - quantity: median drift speed during fixation
    value: 1.515
    tolerance: 0.09
    unit: degrees/s
  - quantity: microsaccade frequency
    value: 1.77
    tolerance: 0.1
    unit: Hz
  criterion: On the 53 recordings with eye signals of sufficient quality, sampled at 500 Hz (Methods,
    Electrophysiology), microsaccades by the algorithm of Engbert and Mergenthaler (2006), drift
    speed over fixation outside microsaccades. Tolerances are the printed uncertainties (O9). The
    paper does not give the algorithm's threshold multiplier and minimum duration (the cited
    paper's values are used, stated as an assumption), the smoothing of eye velocity, or how the 53
    were chosen. The median may be over time within a recording and then over recordings, or over
    recordings of each one's mean; both are run. Eye position at a coarser sampling than 500 Hz
    cannot support the algorithm, and the microsaccade part is then blocked.

- id: subunit-formulation-equivalent
  statement: A model whose subunits respond to the velocity projected onto the preferred direction
    (Eq. 4) does not perform differently from the model with separate speed and direction tuning
    (Eq. 3).
  source: Results, Hierarchical modeling framework for MT neurons, paragraph 4; Methods, Modeling of
    MT neurons, Eqs. 3 and 4
  quote: Alternative formulations of MT processing, such as ones in which V1 cells only respond to
    the velocity component projected onto their preferred velocities ... do not substantively change
    the model performance (Wilcoxon's rank-sum test on the crossvalidated likelihood across the
    population between models of each type
  statistics:
  - test: Wilcoxon's rank-sum test on cross-validated likelihood across the population
    p: 0.1
    p_relation: ">"
  criterion: A claim of absence, judged on the paper's test. The MO model fitted with Eq. 3 and with
    Eq. 4 to the units kept, cross-validated likelihood per cell, and a Wilcoxon rank-sum test
    between the two sets. Reproduced when p > 0.05, not reproduced otherwise; the median difference
    is given either way, and a paired signed-rank test is shown as a variant. The paper does not
    describe the function f of Eq. 4; the same 10 tent functions are used on projected velocity, a
    choice stated as an assumption. The likelihood is per spike (O1).

- id: fig2h-preferred-direction
  statement: The preferred direction of the MO model fitted to optic flow agrees with the preferred
    direction measured with random-dot motion (r = 0.97 over 84 neurons).
  source: Figure 2H and legend; Results, Hierarchical modeling framework for MT neurons, paragraph 5
  quote: The model predicted direction preferences are highly correlated with the measured ones
    across the population of neurons in the study
  statistics:
  - test: correlation of model and measured preferred directions (test not named)
    statistic: r = 0.97
    p: 1.0e-49
    p_relation: "<"
    n: 84 neurons
  expected:
  - quantity: correlation of model and measured preferred directions
    value: 0.97
    tolerance: 0.097
  criterion: Measured preferred direction from the average firing rate against direction of
    random-dot motion (Figure 1C legend). Model direction from the fit of the MO model. Reproduced when r is
    within tolerance (at most 1). Open details and readings. The model's direction is theta_p of Eq. 6
    or the peak of a simulated direction-tuning curve (Figure 2G). The measured one is the vector
    average or the peak of a fitted curve. The correlation is Pearson's on angles from 0 to 360 as
    plotted, Pearson's after unwrapping differences to within 180 degrees, or a circular
    correlation. The rule that picks 84 of the 94 neurons is not given; all neurons with a measured
    direction tuning are used. The test needs the random-dot direction tuning; the optic flow data
    alone cannot give the measured direction.

- id: fig3-example-neuron
  statement: For an example neuron, DS-Sup has a similar preferred direction to excitation but an
    asymmetric surround footprint that hardly overlaps it, NS-Sup has a central and a more distant
    part, both kernels lag excitation slightly, and the ES model predicts much better than the MO
    model.
  source: Figure 3B to 3G; Results, Extension of the hierarchical modeling framework with
    suppression, paragraph 3
  quote: has a DS-Sup component with similar direction preference as excitation (Fig. 3C) but forms an
    asymmetric surround structure that is essentially non-overlapping with the excitatory region
    ... The temporal kernels of both suppressive components are slightly delayed relative to
    excitation ... it has a much better cross-validated performance than the MO model
  criterion: The paper does not say which unit this is. It can be judged only if the unit can be
    identified, by the panels of Figures 2 and 3 (direction tuning peaking near 110 degrees at about 80
    Hz, excitatory weights and improvements over the MO model of about 9% with DS-Sup, 10% with NS-Sup and
    13% with both, read from Figure 3F). Reproduced when the fit of that unit selects both
    components, with a preferred direction difference in the antagonistic group of
    fig5f-group-counts and later peaks of both suppressive kernels. Otherwise it is
    blocked, as no other unit can stand for it.

- id: fig4a-explained-variance
  statement: On the repeated segment the models explain 34.5% of the variance of the response, and
    adding suppression improves explained variance significantly, by 22.0% on average and 25.3% in
    the median.
  source: Figure 4A and legend; Results, Extension of the hierarchical modeling framework with
    suppression, paragraph 4
  quote: This analysis reveals that the models can explain 34.5 ... 3.1% of the variance of the
    response ... the improvement of model performance after inclusion of suppression is significant
    using both metrics and corresponds to a median of 25.3% of explained variance
  statistics:
  - about: R2 of the ES against the MO model, paired
    test: Wilcoxon's signed-rank test
    p: 0.05
    p_relation: "<"
    n: 20 recordings with repeats (Methods)
  expected:
  - quantity: explained variance of the ES model
    value: 34.5
    tolerance: 3.1
    unit: "%"
  - quantity: median improvement of explained variance, ES over MO
    value: 25.3
    tolerance: 2.53
    unit: "%"
  - quantity: average improvement of explained variance, ES over MO
    value: 22.0
    tolerance: 11.7
    unit: "%"
  criterion: The fit on the continuous stimulus, then the rate predicted for the repeated 5-s segment
    against the peristimulus time histogram of the repeats in 25-ms bins, for the recordings with
    repeats. R2 is one minus the residual over the total variance of the histogram; the paper
    mentions no noise correction, and none is applied. Reproduced when the signed-rank test has p <
    0.05 with ES higher and the three values are within tolerance; partially reproduced when the
    test holds and a value does not. Open details and readings. "The models" explaining 34.5% are
    taken as the ES models (their median in Figure 4A is about 0.35), with mean and median over cells
    both run (O10). The ES model is each cell's selected model or the model with both components.
    O2 applies.

- id: fig4b-likelihood-improvement
  statement: For the same neurons, adding suppression improves the cross-validated likelihood
    significantly, by 21.7% on average and 26.2% in the median.
  source: Figure 4B and legend; Results, Extension of the hierarchical modeling framework with
    suppression, paragraph 4
  quote: Cross-validated likelihood (LLx) for the MO and ES models, showing a similar trend as in A.
    Percentage improvement is 21.7 ... 5.0%
  statistics:
  - about: LLx of the ES against the MO model, paired
    test: Wilcoxon's signed-rank test
    p: 0.05
    p_relation: "<"
    n: 20 recordings with repeats (Methods)
  expected:
  - quantity: average improvement of LLx, ES over MO
    value: 21.7
    tolerance: 5.0
    unit: "%"
  - quantity: median improvement of LLx, ES over MO
    value: 26.2
    tolerance: 2.62
    unit: "%"
  criterion: The fit, on the recordings with repeats, LLx on the held-out 20% of segments. Reproduced
    when the signed-rank test has p < 0.05 with ES higher and both values are within tolerance under
    one reading; partially reproduced when the test holds and a value does not. The readings are O1
    (zero of LLx), O2 (reference model), and the ES model as each cell's selected model or as the
    model with both components.

- id: fig4c-metrics-correlate
  statement: Across neurons, the improvement in cross-validated likelihood correlates with the
    improvement in explained variance (r = 0.55).
  source: Figure 4C and legend; Results, Extension of the hierarchical modeling framework with
    suppression, paragraph 4
  quote: A comparison between the two metrics shows the correlation between them
  statistics:
  - test: correlation (test not named)
    statistic: r = 0.55
    p: 0.05
    p_relation: "<"
    n: 20 recordings with repeats (Methods)
  expected:
  - quantity: correlation of LLx improvement and R2 improvement
    value: 0.55
    tolerance: 0.055
  depends_on:
  - fig4a-explained-variance
  - fig4b-likelihood-improvement
  criterion: Correlation over cells of the two percentage improvements, which are the axes of Figure
    4C. The line drawn in the panel and the symbol R point to Pearson's coefficient, the main
    reading; Spearman's is the other. Reproduced when r is within tolerance and p < 0.05; partially
    reproduced when r is positive with p < 0.05 outside tolerance. The readings of the two claims
    it uses apply.

- id: suppression-improves-most
  statement: Adding suppression improves the model for 81 of 94 neurons; the best model has both
    DS-Sup and NS-Sup in 33, only DS-Sup in 29 and only NS-Sup in 19.
  source: Results, Properties of suppressions in MT, paragraph 1
  quote: Across the population of cells from which we recorded, the addition of one or both types of
    suppression improves model prediction for most of the neurons (81 of 94). For one-third of the
    neurons, the best model has both DS-Sup and NS-Sup (33 of 94 ... the best model either only has
    DS-Sup (29 of 94 ... or only has NS-Sup (19 of 94
  expected:
  - quantity: fraction of neurons improved by suppression (printed as 81 of 94)
    value: 0.862
    tolerance: 0.0862
  - quantity: fraction with both DS-Sup and NS-Sup (33 of 94)
    value: 0.351
    tolerance: 0.0351
  - quantity: fraction with only DS-Sup (29 of 94)
    value: 0.309
    tolerance: 0.0309
  - quantity: fraction with only NS-Sup (19 of 94)
    value: 0.202
    tolerance: 0.0202
  depends_on:
  - methods-exclusions
  criterion: The fit of the four models of Methods, Modeling of MT neurons, on the units kept, each
    unit given the model with the best cross-validated likelihood. "Improves" means the best model
    has a suppressive component. Values are fractions of the units kept, so that they compare if
    the number of units differs from 94. Reproduced when all four are within tolerance; partially
    reproduced when the first is. O2 to O7 apply; the reading of O2 matters only if the
    reference is not the excitation-only model. The spread over random splits is reported.

- id: best-model-likelihood-gain
  statement: The best model improves cross-validated likelihood by 14.6% in neurons with both
    suppressive components, 11.9% in those with only DS-Sup and 15.8% in those with only NS-Sup.
  source: Results, Properties of suppressions in MT, paragraph 1
  quote: the best model has both DS-Sup and NS-Sup (33 of 94, LLx improvement ... 14.6 ... 3.2%) ...
    LLx improvement ... 11.9 ... 5.3%) or only has NS-Sup (19 of 94, LLx improvement ... 15.8 ... 9.1%)
  expected:
  - quantity: LLx improvement, neurons with both components
    value: 14.6
    tolerance: 3.2
    unit: "%"
  - quantity: LLx improvement, neurons with only DS-Sup
    value: 11.9
    tolerance: 5.3
    unit: "%"
  - quantity: LLx improvement, neurons with only NS-Sup
    value: 15.8
    tolerance: 9.1
    unit: "%"
  depends_on:
  - suppression-improves-most
  criterion: Percentage improvement of LLx of each neuron's best model, averaged within the three
    groups. Tolerances are the printed uncertainties (O9). The reference is taken as the MO model,
    as in Figure 5A. The average is not named (O10). For the same 33 neurons the legend of Figure
    5A gives 20.7% "on average" while the median drawn there is near 14.6%, so the median is the
    better supported reading and the mean the other. O1 and O2 apply. Reproduced when the three
    values are within tolerance under one reading; partially reproduced when two are.

- id: fig5a-both-components-add
  statement: In the 33 neurons with both components, DS-Sup alone improves the likelihood over the MO
    model by 12.4%, NS-Sup alone by 12.1% and both by 20.7%, and the model with both is
    significantly better than either with one.
  source: Figure 5A and legend; Results, Properties of suppressions in MT, paragraph 1
  quote: Including only DS-Sup on average increases the LLx by 12.4% (left); the improvement is 12.1%
    for a model with only NS-Sup (middle) and 20.7% for a model with both DS-Sup and NS-Sup (right)
  expected:
  - quantity: average LLx improvement with DS-Sup only
    value: 12.4
    tolerance: 1.24
    unit: "%"
  - quantity: average LLx improvement with NS-Sup only
    value: 12.1
    tolerance: 1.21
    unit: "%"
  - quantity: average LLx improvement with both
    value: 20.7
    tolerance: 2.07
    unit: "%"
  depends_on:
  - suppression-improves-most
  criterion: Mean over the neurons whose best model has both components ("on average", legend), with O1
    and O2 as readings. The Results say there was "a significant improvement" over models with one
    component but give no test or p-value; the test is that of Figure 4B for the same measure, a
    Wilcoxon signed-rank test at p < 0.05, run against each single-component model. Reproduced when
    both tests hold and the three means are within tolerance under one reading; partially
    reproduced when both tests hold only. The neurons were selected because the model with both was
    best, so the direction of this comparison is built in; the notes say so.

- id: fig5b-circular-variance
  statement: Refitted without a fixed form, the direction tuning of NS-Sup is almost flat (circular
    variance close to 1), while DS-Sup has a circular variance comparable to that of excitation.
  source: Figure 5B and legend; Results, Properties of suppressions in MT, paragraph 2
  quote: The resulting direction tuning of the NS-Sup components are indeed flat in almost every
    case, reflected as a circular variance very close to unity (Fig. 5B). In contrast, the direction
    tuning of DS-Sup fit in the same way has a circular variance comparable with that of the
    excitatory component
  statistics:
  - about: excitation against DS-Sup (one asterisk in Figure 5B)
    p: 0.05
    p_relation: "<"
    n: 33 neurons (Methods)
  - about: DS-Sup against NS-Sup (two asterisks in Figure 5B)
    p: 1.0e-6
    p_relation: "<"
    n: 33 neurons (Methods)
  expected:
  - quantity: median circular variance of excitation (read from Figure 5B)
    value: 0.66
    tolerance: 0.066
  - quantity: median circular variance of DS-Sup (read from Figure 5B)
    value: 0.72
    tolerance: 0.072
  - quantity: median circular variance of NS-Sup (read from Figure 5B)
    value: 0.95
    tolerance: 0.095
  depends_on:
  - suppression-improves-most
  criterion: In the neurons with both components (Methods, Measurement of the properties of
    suppressive components), direction tuning of each component refitted with tent functions and
    circular variance 1 - |R| from Eq. 9. Reproduced when the three medians are within
    tolerance and NS-Sup exceeds DS-Sup at p < 0.05; partially reproduced when that test holds and a
    median is outside. The figure marks excitation and DS-Sup as different at p < 0.05
    although the text calls them comparable, so that test is reported and does not decide. The test
    is not named (O11). The number of direction tents, and whether the other parts of the model are
    held fixed in the refit, are not given. The readings are held fixed ("refitting the
    direction-tuning curves") and refined in alternation; 8 to 16 tents are checked.

- id: fig5c-suppression-delayed
  statement: Both suppressive components lag excitation, DS-Sup by 12.6 ms and NS-Sup by 25.5 ms, and
    NS-Sup lags DS-Sup.
  source: Figure 5C and legend; Results, Properties of suppressions in MT, paragraph 3
  quote: Both types of suppression are delayed relative to excitation, with latency relative to
    excitation for DS-Sup (left; 12.6 ... 4.0 ms) and NS-Sup (right; 25.5 ... 6.9 ms). NS-Sup is
    further delayed relative to DS-Sup
  statistics:
  - about: excitation against DS-Sup latency (two asterisks in Figure 5C)
    p: 0.001
    p_relation: "<"
    n: 33 neurons (Methods)
  - about: DS-Sup against NS-Sup latency (two asterisks in Figure 5C)
    p: 0.001
    p_relation: "<"
    n: 33 neurons (Methods)
  expected:
  - quantity: latency of DS-Sup relative to excitation
    value: 12.6
    tolerance: 4.0
    unit: ms
  - quantity: latency of NS-Sup relative to excitation
    value: 25.5
    tolerance: 6.9
    unit: ms
  depends_on:
  - suppression-improves-most
  criterion: In the neurons with both components, latency is the peak of a cubic spline through five
    points around the peak of each temporal kernel (Methods, Measurement of the properties of
    suppressive components), and the relative latency is the within-neuron difference. Reproduced
    when both differences are within tolerance (the printed uncertainties, O9) and both comparisons
    have p < 0.05; partially reproduced when the order excitation, DS-Sup, NS-Sup holds with p < 0.05
    for both but a value is outside. The test is not named (O11), and the average is not (mean and
    median run, O10). O4 applies.

- id: fig5d-nssup-farther
  statement: The spatial weights of NS-Sup lie farther from the center of excitation than those of
    DS-Sup.
  source: Figure 5D and legend; Results, Properties of suppressions in MT, paragraph 3
  quote: Average distance from the receptive field center for DS-Sup (x-axis) and NS-Sup ( y-axis), in
    units of receptive field size. NS-Sup is farther away from the center than DS-Sup
  statistics:
  - test: not named
    p: 0.001
    p_relation: "<"
    n: 33 neurons (Methods)
  depends_on:
  - suppression-improves-most
  criterion: In the neurons with both components, the distance D_ES of Eq. 10 from the center of mass
    of the excitatory weights, for DS-Sup and NS-Sup. Reproduced when NS-Sup is larger at p < 0.05
    under the paired tests of O11. Open details and readings. Eq. 10 as printed is not divided by the
    summed weight, but the text calls it a weighted distance and the axis an average distance; the
    weights are normalized to sum to 1 (main) or used raw. "Receptive field size" is not defined;
    it is the spread of the excitatory weights (Eq. 11 applied to excitation) or the measured size
    from size tuning, and the unscaled distance is shown too, as the unit is the same for both
    components of a neuron. O5 applies, since the grid bounds how far NS-Sup can lie.

- id: fig5e-nssup-more-dispersed
  statement: The spatial weights of NS-Sup are more dispersed around their own center than those of
    DS-Sup.
  source: Figure 5E and legend; Results, Properties of suppressions in MT, paragraph 3
  quote: NS-Sup is more dispersed than DS-Sup, as demonstrated by measuring the distance from the
    centroid of DS-Sup (x-axis) and NS-Sup ( y-axis)
  statistics:
  - test: not named
    p: 0.001
    p_relation: "<"
    n: 33 neurons (Methods)
  depends_on:
  - suppression-improves-most
  criterion: As fig5d-nssup-farther, with the dispersion of Eq. 11, the weighted distance of each
    component's weights from that component's own center of mass. Reproduced when NS-Sup is larger
    at p < 0.05 under the paired tests of O11. The readings on normalizing the weights and on
    receptive field size are those of fig5d-nssup-farther.

- id: fig5f-group-counts
  statement: Among 55 neurons with DS-Sup, 23 have antagonistic suppression (direction preference
    close to that of excitation), 17 orthogonal and 15 opponent; differences near 0 and near 180
    degrees are the most common, and the distribution is continuous.
  source: Figure 5F and legend; Results, Diversity of MT selectivity reflected in DS-Sup, paragraphs
    1 to 4
  quote: resulting in a population size of 55. It is most common for MT neurons to have suppression
    and excitation with matching tuning ... as well as with opposite preference ... Nevertheless,
    this distribution is continuous ... Cells with antagonistic suppression represent the majority
    of our population (23 of 55) ... Orthogonal suppression is found in a proportion of MT neurons
    (17 of 55 ... cells with opponent suppression comprise the rest of MT neurons in the population
    in which we detected DS-Sup (15 of 55)
  expected:
  - quantity: fraction with antagonistic suppression (printed as 23 of 55)
    value: 0.418
    tolerance: 0.0418
  - quantity: fraction with orthogonal suppression (17 of 55)
    value: 0.309
    tolerance: 0.0309
  - quantity: fraction with opponent suppression (15 of 55)
    value: 0.273
    tolerance: 0.0273
  depends_on:
  - suppression-improves-most
  criterion: Neurons whose best model has DS-Sup, one neuron kept per multisite electrode experiment
    (Methods, Data analyses, paragraph 3), direction difference between the theta_p of DS-Sup and of
    excitation folded to 0 to 180 degrees. Reproduced when the three fractions are within
    tolerance under one reading; partially reproduced when matching and opposite tuning are the two
    most common (the outer 30-degree bins of the marginal histogram in Figure 5F hold more neurons
    than any inner bin but the second) and a fraction is outside. The group boundaries are not
    given. The readings are (a) 45 and 135 degrees, which the colors in Figure 5F follow; (b) the same with
    opponent cells also asked to overlap ("overlapping opponent suppression", legend), with the
    Overlap of Eq. 12 at or above the lowest drawn for that group, about 0.33. Which neuron is kept per
    multisite experiment is not said; at least 1000 random choices are run and the median fractions
    used, with their range.

- id: fig5f-opponent-overlaps
  statement: Opponent DS-Sup typically coincides in space with excitation, unlike antagonistic and
    orthogonal DS-Sup, which tend to be offset from it.
  source: Figure 5F and 6C; Results, Diversity of MT selectivity reflected in DS-Sup, paragraph 4;
    Results, Selectivity and coding of complex optic flow, last paragraph
  quote: DS-Sup is typically colocalized with excitation for these cells ... opponent suppression
    tends to have high degree of overlap with excitation and thus little spatial offset
  depends_on:
  - fig5f-group-counts
  criterion: Overlap index of Eq. 12 between excitatory and DS-Sup weights, for the neurons and groups
    of fig5f-group-counts. The paper reports no test, so the claim is judged on the order the text
    states. Reproduced when the median overlap of the opponent group is above that of each of the
    other two groups; partially reproduced when it is above one of them. A Mann-Whitney U test
    against the other groups pooled, the paper's test between groups of cells, is shown.
    Group boundaries by reading (a) of fig5f-group-counts only, as reading (b) selects on overlap.

- id: fig6a-antagonistic-with-nssup
  statement: In most neurons with antagonistic suppression, NS-Sup is also detected, at a farther
    distance from the center.
  source: Figure 6A; Results, Diversity of MT selectivity reflected in DS-Sup, paragraph 2
  quote: In most cases, NS-Sup can also be detected at a farther distance from the center, suggesting
    that MT surrounds can be decomposed into a direction-selective and a more distant non-selective
    component
  depends_on:
  - fig5f-group-counts
  - fig5d-nssup-farther
  criterion: Among the antagonistic neurons of fig5f-group-counts, those whose best model also has
    NS-Sup and in which the distance of Eq. 10 is larger for NS-Sup than for DS-Sup. "Most" is read
    as more than half. The denominator can be (a) all antagonistic neurons or (b) those with
    NS-Sup detected. Reproduced when the share is above one half under either reading; both are
    reported.

- id: size-tuning-nssup-strength
  statement: Size tuning is not limited to neurons with antagonistic suppression, and only the
    strength of NS-Sup correlates with its extent (r = 0.50).
  source: Results, Diversity of MT selectivity reflected in DS-Sup, paragraph 2
  quote: size tuning is not limited to cells with antagonistic suppression, and only the strength of
    NS-Sup is significantly correlated with the extent of size tuning
  statistics:
  - about: strength of NS-Sup against extent of size tuning
    test: correlation (test not named)
    statistic: r = 0.50
    p: 0.05
    p_relation: "<"
  expected:
  - quantity: correlation of NS-Sup strength and extent of size tuning
    value: 0.5
    tolerance: 0.05
  depends_on:
  - suppression-improves-most
  criterion: The test needs the size tuning measured with random dots (Methods, Visual stimuli),
    which the continuous optic flow data do not contain. Reproduced when the correlation for
    NS-Sup is within tolerance with p < 0.05 and that for DS-Sup has p > 0.05. The paper defines
    neither the strength of a component nor the extent of size tuning, nor the number of neurons.
    For strength, the quantities it computes per component are the summed spatial weight and the
    improvement of LLx on adding the component; both are run. For extent, it names none; the drop
    from the peak to the largest size, as a fraction of the peak, is a standard index and rests on
    an assumption. If no choice is defensible the claim is blocked as methods_underspecified.

- id: opponent-below-baseline
  statement: In the measured direction tuning, the firing rate in the nonpreferred direction falls
    further below baseline in neurons with opponent suppression than in the other neurons.
  source: Results, Diversity of MT selectivity reflected in DS-Sup, paragraph 4
  quote: we calculated the amount of suppression relative to the baseline firing rate in the
    nonpreferred direction. We find that the amount of suppression below baseline is significantly
    larger for cells with opponent suppression compared with the rest of the cells in the population
  statistics:
  - test: Mann-Whitney U test
    p: 0.05
    p_relation: "<"
  depends_on:
  - fig5f-group-counts
  criterion: From the direction tuning measured with random dots, baseline rate minus the rate in the
    nonpreferred direction, opponent neurons against the rest, Mann-Whitney U test. Reproduced when
    p < 0.05 with the opponent group larger. The test needs the random-dot tuning data and a
    baseline rate. Open details and readings. The amount is in spikes/s or as a fraction of the
    baseline. The nonpreferred direction is that opposite the measured preferred one or the one
    with the lowest rate. "The rest of the cells in the population" is the other neurons with
    DS-Sup (the population of that paragraph) or all other neurons kept. How the baseline was
    measured is not said.

- id: fig7a-flow-correlations
  statement: Models with suppression predict the correlation of the neural response with each of the
    six optic flow components better than the MO model does.
  source: Figure 7A and legend; Results, Selectivity and coding of complex optic flow, paragraph 1
  quote: Because MT responses are significantly correlated with nontranslational flow components in
    many cases, the models with suppressive components predicted their correlation with each optic
    flow component better than the MO model (Fig. 7A)
  statistics:
  - about: horizontal and vertical translation, expansion and rotation (two asterisks each in
      Figure 7A)
    test: Wilcoxon's signed-rank test
    p: 0.001
    p_relation: "<"
    n: 33 neurons
  - about: the two shears (one asterisk each in Figure 7A)
    test: Wilcoxon's signed-rank test
    p: 0.05
    p_relation: "<"
    n: 33 neurons
  depends_on:
  - suppression-improves-most
  criterion: In the neurons with both components, the correlation coefficient of each flow component
    with the measured response, with the MO prediction and with the prediction of the ES model with
    both components; the error is the absolute difference between predicted and measured
    coefficients (axis of Figure 7A). Reproduced when the error is smaller for the ES model at p <
    0.05 (signed-rank) for all six components; partially reproduced for three to five; not
    reproduced below three. Open details and readings. The lag between flow and response is not
    given; it is the lag of the peak of the neuron's excitatory kernel, or the flow component is
    convolved with that kernel, or it is zero. The data are the cross-validation segments, used for
    all the paper's model evaluation (main), or all data. How many neurons have a measured
    correlation with a nontranslational component at p < 0.05 is reported.

- id: fig7b-mo-es-diverge
  statement: The outputs of the MO and ES models of the same neuron are highly correlated for purely
    translational stimuli (r about 0.91) and diverge as nontranslational flow is added, to 0.67
    when the stimulus has no translation.
  source: Figure 7B and legend; Results, Selectivity and coding of complex optic flow, paragraph 2
  quote: for stimuli that consist of only translation, the outputs of the MO and ES models are highly
    correlated ... However, the correlation between the two models decreases as more nontranslational
    optic flow is introduced into the stimulus (Fig. 7B). When the stimulus is composed of only
    nontranslational components, the average correlation coefficient is only 0.67, with an SE of 0.06
  statistics:
  - about: MO to ES correlation against percentage of nontranslational flow
    test: Spearman's rank correlation
    statistic: rho = -0.38
    p: 1.0e-11
    p_relation: "<"
    n: 33 neurons
  expected:
  - quantity: mean correlation of MO and ES outputs, translation only
    value: 0.91
    tolerance: 0.06
  - quantity: mean correlation of MO and ES outputs, no translation
    value: 0.67
    tolerance: 0.06
  - quantity: Spearman correlation of that coefficient with the percentage of nontranslational flow
    value: -0.38
    tolerance: 0.038
  depends_on:
  - suppression-improves-most
  criterion: Methods, Measurement of the selectivity of MT neurons for nontranslational optic flow.
    For each neuron with both components, both models are given random combinations of flow
    components centered on the receptive field, the nontranslational fraction going from 0 to 1 (in
    steps of 0.1, Figure 7B), 200 samples per level, and their outputs are correlated at each level.
    The Spearman correlation is over neurons and levels. Reproduced when the three values are within
    tolerance under one reading; partially reproduced when the Spearman correlation is negative
    with p < 0.05 and a value is outside. The legend prints 0.92 +/- 0.05 for translation only, and
    the figure shows about 0.70 at 100%; both lie within the tolerances. Open details and readings. The
    amplitude of the components is not given; it follows the recorded stimulus. The fraction is of
    power (axis of Figure 7B) or of amplitude. The output is the firing rate or the generating
    signal. Samples are constant in time. The stimulus fills the model's grid or the unit's
    aperture.

- id: fig7b-dssup-drives-divergence
  statement: The divergence from the MO model comes from DS-Sup. Models with only DS-Sup behave like
    the full ES model, while models with only NS-Sup stay more correlated with the MO model.
  source: Figure 7B and legend; Results, Selectivity and coding of complex optic flow, paragraph 2
  quote: models with excitation and DS-Sup alone (Fig. 7B, blue) are similar to the full ES models,
    whereas models with only excitation and NS-Sup (red) are generally more correlated to the MO
    models
  statistics:
  - about: models with only NS-Sup, higher correlation with the MO model at every nonzero percentage
      of nontranslational flow
    test: t test
    p: 0.05
    p_relation: "<"
    n: 33 neurons
  - about: models with only DS-Sup, correlation with the MO model against percentage of
      nontranslational flow
    test: Spearman's rank correlation
    statistic: rho = -0.36
    p: 1.0e-11
    p_relation: "<"
    n: 33 neurons
  expected:
  - quantity: Spearman correlation of the DS-Sup-only to MO coefficient with the percentage of
      nontranslational flow
    value: -0.36
    tolerance: 0.036
  depends_on:
  - fig7b-mo-es-diverge
  criterion: The simulation and readings of fig7b-mo-es-diverge, with the models fitted with only
    DS-Sup and only NS-Sup for the same neurons. Reproduced when the NS-Sup model's correlation with
    the MO model is higher by t test at p < 0.05 at all ten nonzero levels and the Spearman value
    is within tolerance; partially reproduced when the NS-Sup model is higher at p < 0.05 at more
    than half of the levels. The paper does not say what the NS-Sup model is compared with (the
    full ES model, main, as the sentence contrasts it with that; or the DS-Sup model) nor whether the t test
    is paired (paired, as the neurons are the same, and unpaired are run). It gives no test that
    DS-Sup-only and full models are alike; their mean difference per level is reported.

- id: fig7c-mo-follows-translation
  statement: The MO model's output is more correlated with the translational components of the
    stimulus than the ES model's, most of all at 10 to 40% nontranslational flow; DS-Sup alone
    accounts for this, and NS-Sup alone does not.
  source: Figure 7C and legend; Results, Selectivity and coding of complex optic flow, paragraph 3
  quote: In general, the MO model outputs are much more correlated with the translational components
    than the ES models (Fig. 7C). The difference is most significant when a moderate amount of
    complex optic flow is introduced (10–40%). Consistent with Figure 7B, we find that DS-Sup alone
    is enough to explain this difference, whereas models with only NS-Sup mostly resemble behaviors
    of the MO models
  statistics:
  - about: MO against ES model at 10 to 60% nontranslational flow (two asterisks in Figure 7C)
    test: t test
    p: 0.001
    p_relation: "<"
    n: 33 neurons
  - about: MO against ES model at 70 and 80% nontranslational flow (one asterisk in Figure 7C)
    test: t test
    p: 0.05
    p_relation: "<"
    n: 33 neurons
  depends_on:
  - fig7b-mo-es-diverge
  criterion: The simulation of fig7b-mo-es-diverge, correlating each model's output with the
    translational component of the stimulus. Reproduced when the MO model is higher than the ES
    model and than the DS-Sup-only model by t test at p < 0.05 at 10, 20, 30 and 40%, and the
    MO and NS-Sup-only models do not differ at p < 0.05 at those levels; partially reproduced when only
    the comparison with the ES model holds. Open details and readings. There are two translational
    components and one coefficient; it is the correlation with translation along the neuron's
    preferred direction, the multiple correlation with both, or the mean of the two. The t test is
    paired or unpaired.

- id: fig8c-es-decodes-better
  statement: A linear decoder recovers the 3D velocity of a simulated object with less error from ES
    model responses than from MO model responses, along all three dimensions.
  source: Figure 8C and legend; Results, Selectivity and coding of complex optic flow, last paragraph
  quote: Using outputs of ES models gives better reconstruction performance along all three
    dimensions than using the MO models population
  statistics:
  - about: normalized error, ES against MO, each of vx, vy and vz
    test: t test
    p: 0.05
    p_relation: "<"
    n: 20 repeats of 200 randomly drawn virtual models (Methods)
  depends_on:
  - suppression-improves-most
  criterion: Methods, Population decoding simulations. Each neuron with both components is copied on
    a 5 x 5 grid (5-degree spacing) and in 4 rotations (100 copies). An object covering the central
    20 degrees at 5 m moves in 200 random 3D directions at 0.87 to 2.62 m/s; thresholds are set for a
    mean of 20 Hz. A least-squares linear decoder on 200 randomly drawn copies gives the root mean
    squared error over the range of each velocity component, 20 times. Reproduced when the full ES
    model has the lower error at p < 0.05 (t test over repeats) for vx, vy and vz; partially
    reproduced for one or two. Open details and readings. With 200 stimuli and 200 model cells an
    unregularized decoder tested on its own training data can fit them almost exactly, which the
    errors plotted (about 4 to 6, taken as percent) exclude, and the paper does not say what prevents
    it. The readings are (a) error on held-out motions, (b) error on the training motions with
    Poisson noise in the responses, and (c) the training error without noise, as the Methods
    literally read. The t test is unpaired (main) or paired by draw. Whether one draw of cells
    serves all models is a variant.

- id: fig8c-nssup-no-further-gain
  statement: Adding NS-Sup to a model that has DS-Sup does not improve the decoding further.
  source: Figure 8C; Results, Selectivity and coding of complex optic flow, last paragraph
  quote: decoding performance using the ES model responses is significantly greater (i.e., less
    decoding error; Fig. 8C) compared with that using the MO model, whereas additional incorporation
    of NS-Sup does not further improve the performance
  depends_on:
  - fig8c-es-decodes-better
  criterion: A claim of absence. The simulation of fig8c-es-decodes-better, with the ES model with
    only DS-Sup against the ES model with both. The paper reports no test for this pair; the test
    is the one of the panel, a t test at p < 0.05 over the 20 repeats. Reproduced when the full
    model's error is not significantly lower for any of vx, vy and vz; not reproduced when it is
    for any. The size of the difference is given either way. The medians drawn in Figure 8C for vz
    are clearly lower for the full model (about 4.4 against 4.9), which the text does not discuss;
    the notes say so. The reading of the error is the one adopted in fig8c-es-decodes-better.

- id: fig8d-gain-depends-on-type
  statement: The decoding gain of the ES model is significant when only cells with antagonistic or
    only cells with orthogonal suppression are used, and absent for cells with opponent suppression.
  source: Figure 8D and legend; Results, Selectivity and coding of complex optic flow, last paragraph
  quote: Significant improvements of reconstruction are observed for cells with antagonistic
    suppression and orthogonal suppression but not for cells with opponent suppression
  statistics:
  - about: improvement of the full ES over the MO model, antagonistic and orthogonal cells
    test: t test
    p: 0.01
    p_relation: "<"
    n: 20 repeats (Methods)
  - about: improvement of the full ES over the MO model, opponent cells
    test: t test
    p: 0.05
    p_relation: ">"
    n: 20 repeats (Methods)
  depends_on:
  - fig5f-group-counts
  - fig8c-es-decodes-better
  criterion: The simulation of fig8c-es-decodes-better with the 200 virtual models drawn from the
    copies of one group of cells at a time (Methods, "from a subset of the population"), groups as in
    fig5f-group-counts. The measure is the percentage reduction of error from the MO to the full ES
    model. Reproduced when the reduction is above zero by t test at p < 0.05 for vx, vy and vz in the
    antagonistic and in the orthogonal group, and not significantly above zero for any of the three
    in the opponent group; partially reproduced when both positive groups hold but the opponent
    group also gains. The number of cells per group among the 33 is not given. The bracket in
    Figure 8D spans the three dimensions, so the test may be per dimension (main) or on the
    dimensions pooled; both are run.

- id: decoding-degrades-off-center
  statement: Decoding by both models gets significantly worse when the stimulus is not at the center
    of the receptive field.
  source: Results, Selectivity and coding of complex optic flow, last paragraph
  quote: Note that the performance of both models significantly degrades when stimuli are not
    presented in the center of the receptive field
  depends_on:
  - fig8c-es-decodes-better
  criterion: The simulation of fig8c-es-decodes-better with the object displaced from the center.
    The paper shows no data and gives neither the displacement, the test nor whether the decoder is
    trained at the center or at the new position. The readings are a decoder trained at the center and tested off
    center (the comparison with position-tolerant decoding from MST suggests it), and one trained
    and tested off center. Displacements of 5 and 10 degrees, one and two steps of the paper's
    grid, are an assumption. Reproduced when error rises for both models at p < 0.05 (t test, as in
    Figure 8) for vx, vy and vz under one reading at both displacements.
EOF
python tools/claims_check.py claims/cui-2013.yaml paper/10.1523-jneurosci.0203-13.2013.txt
grep -n -i 'rather\|—\|–' claims/cui-2013.yaml; git status --short
python - <<'E'
import yaml
d=yaml.safe_load(open('claims/cui-2013.yaml'))['claims']
ids={c['id'] for c in d}
print(len(d),*[sum(k in c for c in d) for k in('quote','statistics','criterion','expected','inferred')])
print([x for c in d for x in c.get('depends_on',[]) if x not in ids])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
p='claims/cui-2013.yaml';s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
r("""    in which we detected DS-Sup (15 of 55)
""","""    in which we detected ... (15 of 55)
""")
r("""  quote: Because MT responses are significantly correlated with nontranslational flow components in
    many cases, the models with suppressive components predicted their correlation with each optic
    flow component better than the MO model (Fig. 7A)""","""  quote: the models with suppressive components predicted their correlation with each optic flow
    component better than the MO model (Fig. 7A)""")
open(p,'w').write(s)
E
python tools/claims_check.py claims/cui-2013.yaml paper/10.1523-jneurosci.0203-13.2013.txt; awk 'length>105' claims/cui-2013.yaml | head; ls -la scripts; git log --oneline -1 -- scripts
```

Result: not kept, because it reads the paper's text.

**Agent**

I've written `claims/cui-2013.yaml` with 29 claims, and all 29 quotes pass the checker. The checker still exits non-zero on three p-values. The text extraction garbles their exponents, so I confirmed them on the rendered PDF pages: p < 10⁻⁶ (Fig. 5B) and p < 10⁻¹¹ twice (Fig. 7B). Nothing is committed.

**Text read:** the version of record (J Neurosci 33(42):16715–16728), full text with Methods. The extraction garbles symbols such as =, <, > and ±, so I read those from PDF pages rendered with a library I downloaded to the temp directory. The paper refers to no supplement and links no code. I read the dataset's description, but not its data or files.

**Counts:** all 29 claims have a quote and a criterion, 17 have statistics and 16 have expected values. None are `inferred`.

**Details the paper leaves open** (O-labels are defined in the file's opening comment)

| Detail | Readings named |
|---|---|
| Zero of the likelihood percentages (O1) | gain over the null model, relative to the MO (motion-opponency) model or to the full model |
| Reference model (O2) | MO is the same as excitation-only, or has weights free in sign |
| Penalty strengths (O3) | sparseness common to all cells, or set per cell |
| Kernel range (O4) | 1 s, or 600 ms |
| Grid center (O5) | mean aperture position, or screen |
| Average of an improvement (O10) | mean or median |
| Unnamed tests, Fig. 5B–E (O11) | Wilcoxon signed-rank, or paired t test |
| Boundaries of the three suppression groups, Fig. 5F | 45°/135°, or the same plus an overlap floor for opponent cells |
| Unit kept per multisite experiment | at least 1000 random choices |
| Distance and dispersion, Fig. 5D–E | weights normalized or raw; receptive field size from excitatory spread or size tuning |
| Lag between flow and response, Fig. 7A | kernel peak, kernel convolution, or zero |
| Simulated stimuli, Fig. 7B–C | power or amplitude; firing rate or generating signal; three ways to combine the two translations |
| Decoder error, Fig. 8 | held-out motions, training motions with Poisson noise, or noiseless training error |

- **Decoder:** as literally described, it could fit its 200 training stimuli almost exactly, which contradicts the errors plotted.
- **Speed-tuning centers and random split:** standard choices are used.

**Missing from the paper**
- Size-tuning extent and NS-Sup (non-direction-selective suppression) strength are not defined, so that claim may end up blocked.
- The example neuron of Figs. 2–3 is not identified.
- The off-center decoding claim has no data, displacement or test.
- The microsaccade algorithm's parameters are not given.
- Three claims need the random-dot tuning measurements, which the dataset description does not list: preferred direction, size tuning and suppression below baseline.

**Inconsistencies in the paper, noted in the file**
- The MO model is said to have 307 parameters, but the listed parts add up to 278.
- The Discussion says most cells have both kinds of suppression, but the Results give 33 of 94.
- The 14.6% and 20.7% improvements describe the same 33 cells, probably as median and mean.
- The text calls the tuning width of direction-selective suppression (DS-Sup) "comparable" to excitation, but Fig. 5B marks the difference as p < 0.05.

## End of run

27 turns, 5 minutes, $1.82 at API prices, result: success.
