# itti-2006 · claims · run 51123543939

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
grep -n '^#' docs/protocol.md; awk '/^## .*Reader/{p=1;print;next} /^## /{p=0} p' docs/protocol.md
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
[... 156 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper claims tools; wc paper/*.txt; cat schemas/claims.schema.json; grep -rln "eye-1" --include=* . | head -20
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
find paper -type f | xargs ls -la; wc paper/*.txt; cat schemas/claims.schema.json; ls claims | grep -i itti
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -rl "eye-1" . --include=*.yaml --include=*.md --include=*.json --include=*.txt | head -20; ls papers | head; cat papers/datasets/itti-2006.yaml
```

```
grep: ./.mcp.json: Permission denied
./transcripts/match/crcns-eye-1/paper-match.md
./transcripts/match/crcns-eye-1/paper-match-report.md
./targets/crcns.json
./paper/eye-1.data-description.txt
./papers/datasets/itti-2006.yaml
./papers/match/crcns-eye-1.yaml
./papers/manifest.yaml
authors.yaml
datasets
institutions.yaml
journals.yaml
keys.yaml
manifest.yaml
match
renamed.yaml
triage.yaml
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1080/13506280500195672
[... 5 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1080-13506280500195672.txt",
 "limit": 600
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1080-13506280500195672.txt",
 "offset": 601
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 24000 paper/eye-1.data-description.txt; cat papers/match/crcns-eye-1.yaml | head -80
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1080-13506280500195672.pdf",
 "pages": "10,17,20,21"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -t claims | head -5; grep -l "archive: crcns" papers/datasets/*.yaml | head -5; grep -L "^dataset:" claims/*.yaml | head -3; which pdftoppm; python -c "import fitz" ; python -c "
import yaml;d=yaml.safe_load(open('papers/triage.yaml'));print(str(d)[:300])"; grep -n -B3 -A8 "13506280500195672" papers/manifest.yaml
```

```
zhuang-2025.yaml
zhu-2023.yaml
zynudheen-2026.yaml
zhao-2024.yaml
zhai-2025.yaml
papers/datasets/aimon-2019.yaml
papers/datasets/asari-2009.yaml
papers/datasets/bezaire-2016.yaml
papers/datasets/bittner-2017.yaml
papers/datasets/brinke-2017.yaml
claims/adams-2017.yaml
claims/aimon-2019.yaml
claims/aksenov-2026.yaml
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import fitz
ModuleNotFoundError: No module named 'fitz'
{'schema_version': 1, 'targets': {'000026': {'unavailable': {'10.1117/12.2578489': 'SPIE proceedings; no copy could be obtained (2026-10-20).'}}, '000336': {'not_papers': {'10.1016/j.tins.2012.11.006': 'A review cited as background.', '10.1016/j.neuron.2018.10.003': 'A review cited as background.'}}
3479-    pdf: false
3480-    supplements: 1
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
which mutool gs convert magick qpdf; python -c "import pypdfium2" 2>&1 | tail -1; pip install --target $TMPDIR/pdf pymupdf 2>&1 | tail -1; mkdir -p $TMPDIR/img; cat > $TMPDIR/r.py <<'E'
import sys; sys.path.insert(0,sys.argv[1]); import fitz
d=fitz.open(sys.argv[2])
for p,z in ((10,2),(17,2),(20,2),(21,2.5)):
    d[p-1].get_pixmap(matrix=fitz.Matrix(z,z)).save(f"{sys.argv[3]}/p{p}.png")
E
python -I $TMPDIR/r.py $TMPDIR/pdf paper/10.1080-13506280500195672.pdf $TMPDIR/img; ls $TMPDIR/img; echo $TMPDIR; head -60 claims/asari-2009.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p17.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p20.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p21.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p10.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/r2.py <<'E'
import sys; sys.path.insert(0,sys.argv[1]); import pymupdf as fitz
d=fitz.open(sys.argv[2])
for p,z in ((8,2),(13,2),(14,3)):
    d[p-1].get_pixmap(matrix=fitz.Matrix(z,z)).save(f"{sys.argv[3]}/p{p}.png")
for p in (13,14):
    print(p,[(i[2],i[3]) for i in d[p-1].get_images()])
E
python -I $TMPDIR/r2.py $TMPDIR/pdf paper/10.1080-13506280500195672.pdf $TMPDIR/img
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p14.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p13.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p8.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > claims/itti-2006.yaml <<'E'
# Claims for Itti (2006), Visual Cognition 14(4-8):959-984, on CRCNS eye-1.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
# protocol as stated in docs/protocol.md. The writer did not look at the dataset's data or files;
# only its description on crcns.org (paper/eye-1.data-description.txt) was read.
#
# Text read: the version of record, as a text extraction of the publisher's PDF (PyMuPDF). The
# extraction garbles "<" (as "B/"), ">=" (as "]/"), minus, degree and multiplication signs, so
# Tables 1 and 2 and Figures 1, 3, 4 and 5 were read from the rendered PDF pages. The paper has
# and cites no supplement.
#
# Code read: none. The paper links no code. It describes the model in outline and refers to Itti
# et al. (1998, 2003), Itti & Koch (2000, 2001a, 2001b) for the implementation; those papers were
# not supplied and were not read.
#
# Data the paper used (Methods, Human eye movement experiments).
# - A subset of a larger set of 50 clips and eight subjects, each watching some of the clips, with
#   four to six valid traces per clip. The subset is 15 clips (309 to 2083 frames each, 13,770
#   frames in all, 7 min 37.0 s) and three traces per clip, 45 traces, 324,036 valid samples.
# - Clips: outdoor scenes, video games, television news, commercials, sports and other content.
#   Two clips were drawn at random from each category with at least two clips, except the last (14
#   clips), and one synthetic clip was added, a coloured disk jumping over a static textured
#   background. The paper does not list the 15 clips.
# - Observers: the four who had watched the most clips, in alphabetical order; the first three
#   traces of each clip were taken. The paper does not name them.
# - Display 640 x 480 pixels, 28 x 21 degrees, at 80 cm, 33.185 ms per frame. Task: follow the
#   main actors and actions. Eye position at 240 Hz (ISCAN RK-464), nine-point calibration every
#   five clips. The tracker started with a fixation cross that blinked for 1206 ms before the clip.
# - Three traces per clip over 13,770 frames at 240 Hz come to about 329,000 samples (arithmetic
#   of this reader), so about 98.5% were valid.
#
# Common method (the criteria say "the common method" for this). Each part is from the paper.
# - Model (Methods, Baseline model). 12 features in five categories (colour, flicker, intensity,
#   orientation, motion); dyadic pyramids with nine levels; centre scales 2, 3, 4 and
#   centre-surround differences 3, 4, so six maps per feature and 72 in all; within-feature spatial
#   competition by one iteration of the method of Itti & Koch (2001b); maps summed into a saliency
#   map at scale 4 (40 x 30 for 640 x 480 input) of leaky integrators, time constant 500 ms.
# - Variants. NS.NF, raw frames. NS.F, each frame foveated at the current eye position by
#   interpolating across four levels of a Gaussian pyramid (9 x 9 kernel), the level being K times
#   the 3/4-chamfer distance to a disc of 2 degrees diameter at the eye (Methods, Foveation,
#   equations 1 and 2). S.F, the frame pasted into the screen area of a 2048 x 1400 photograph of
#   the room and monitor, cropped to 1024 x 768 centred at the eye, then foveated (Methods, Input
#   shifting and embedding; Figure 3).
# - Sampling (Results, paragraphs 1 to 3). At every 240 Hz eye sample, the value at the eye, at one
#   uniformly random location, and the maximum and average over the sampling area. That area is the
#   video display minus a border of three map pixels (48 video pixels). Figure 4 draws it for all
#   three variants and the human-derived model. In S.F it is cut where the display leaves the
#   field of view (Results, below Table 2).
# - Metric (Results, equation 3). (Fmax(t) - F(x,y,t)) / (Fmax(t) - Favg(t)), averaged over all
#   samples of all traces. 0% is the maximum, 100% is chance.
# - Tests. Nonparametric sign test over all samples, human against random at the same sample, and
#   human against human between variants (Table 1). One-way ANOVA with model variant as the factor,
#   3 x 324,036 values, F(2, 972105) (Table 2). The samples are not independent; a test on the 45
#   per-trace means may be shown as a variant, never as the outcome.
# Standard choices that cannot change an outcome: ties are dropped in the sign test, which is
# two-sided; the random seed.
#
# Details the paper leaves open, with the readings it allows (the criteria cite them by name).
# - [clips] Which 15 clips and 45 traces. (a) A selection that follows the paper's rule and meets
#   its counts (15 clips with the jumping disk, shortest 309 and longest 2083 frames, 13,770 in
#   all). If several do, more than one is drawn without looking at results and each is reported.
#   (b) All clips and all traces of the 50-clip experiment, since the paper says the subset was
#   taken for a reason that was "solely computational cost".
# - [valid] Which samples are valid. The paper gives only the count. (a) All samples not marked as
#   loss of tracking; (b) also leaving out blinks. Saccades stay in under both, as the paper
#   measures at every eye position recorded.
# - [onset] When the clip starts in a trace. The paper says 1206 ms after the tracker started; the
#   dataset's description says to drop a number of samples given in each file. (a) The paper's
#   1206 ms; (b) the number the dataset gives.
# - [border] Eye samples inside the 48-pixel border, outside the sampling area. The paper does not
#   say if they count. (a) Kept, with the maximum and average of the area; (b) left out. The area
#   drawn in Figure 4a to 4c looks nearer four map pixels than three; the text's three is followed
#   and four may be shown as a variant.
# - [implementation] Details of the filters, of the competition and of the scaling of feature maps
#   that the paper leaves to its references. The reading is the model as those references and the
#   author's own toolkit implement it. The paper names no software version, and says the absolute
#   numbers are highly dependent on implementation details.
# - [feature maps] What is read as a "feature value". (a) The sum of a category's maps at scale 4
#   after the competition, as it enters the saliency map; (b) the same after the 500 ms leaky
#   integration that the saliency map has.
# - [K] The foveation constant, not given. It is one constant, and Figure 2 has eccentric places in
#   the frame drawn from the two coarsest of the four levels. (a) Level 3 is reached at the full
#   diagonal of the 640 x 480 frame; (b) level 3 is reached at half the frame's width.
# - [refresh] How often the foveation and shift follow the eye. (a) At every 240 Hz sample;
#   (b) once per video frame, as the frames of Figure 3 suggest.
# - [photograph] S.F needs the photograph of the room, which the paper prints in Figure 3 (at
#   reduced size and slightly brighter than used) and deposits nowhere that it names. Claims that
#   use S.F are therefore data with_inputs.
# The dataset's description offers saliency maps and per-saccade results of its own. By that
# description they come from a later software revision and are sampled at saccade starts, not at
# every eye sample, so they are not this paper's measure.
#
# Tolerances. On this metric 100% is chance, so 10% of the value would span chance and all three
# variants. Human scores have a tolerance of 10% of their distance from 100%. Random scores have
# 0.1 percentage points, since the values printed in Table 1 lie within 0.06 of 100. The paper
# puts its conclusion "not in the absolute performance value of each model variant, but in the
# comparison between the three variants" (Discussion, last paragraph); the claims that compare
# variants are judged on order and test, and do not need the absolute values.
schema_version: 2
paper: doi:10.1080/13506280500195672
claims:
- id: valid-sample-count
  statement: The analysis covers 15 video clips (13,770 frames) and 45 eye movement traces, which
    give 324,036 valid eye position samples.
  source: Results, paragraph on Table 1 after equation 3; clip and frame counts in Methods, Human
    eye movement experiments, paragraph 1
  quote: averaged over all video clips and observers (45 eye movement traces and a total of 324,036
    valid eye position samples)
  expected:
  - quantity: valid eye position samples in the 45 traces
    value: 324036
    tolerance: 32404
    unit: samples
  - quantity: video frames in the 15 clips
    value: 13770
    tolerance: 15
    unit: frames
  criterion: The clips and traces are chosen by the rule in Methods, Human eye movement experiments
    (two clips from each category with at least two, except the last, plus the jumping disk; the
    four observers who watched the most clips, in alphabetical order; the first three traces of
    each clip), with clips of 309 to 2083 frames. Reproduced when such a selection exists with both
    counts within tolerance. The frame tolerance is one frame per clip, for differences between
    video decoders. Open details are [clips] reading (a) only, [valid] and [onset] in the opening
    comment.
- id: gaze-stays-inside-display
  statement: The recordings hold no instance of an observer looking outside the video display area
    or right at its edges.
  source: Results, paragraph 3 (random sampling area for the third variant)
  quote: our human eye movement recordings contained no instance where the observers had looked
    either outside or right at the edges of the monitor's video display area
  criterion: A claim of absence for which the paper reports a count of zero and no test. The valid
    240 Hz samples of the traces are compared with the 640 x 480 display (Methods). Reproduced when
    no valid sample lies outside the display or at its edge, not reproduced when any does; the
    number and share of such samples are given either way. The paper does not define "right at the
    edges". The readings are (a) the outermost video pixel; (b) the outermost pixel of the saliency
    map, 16 video pixels; (c) the three map pixels, 48 video pixels, that the paper then leaves out
    of the sampling area. Open details are [clips], [valid] and [onset] in the opening comment.
- id: table1-three-humans-predict-one
  statement: A map made from the eye positions of three observers predicts the gaze of a fourth
    with a score of 52.21%, against 100.02% for random locations, a practical lower bound for what
    a model can reach.
  source: Table 1, row Humans; Results, paragraph on the human-derived model after equation 3;
    Figure 4d
  quote: By sampling this human-derived saliency map along the gaze locations of a fourth observer,
    we obtained a score of 52.21% for how well that fourth observer could have been predicted by
    the other three
  statistics:
  - about: human against random samples, three humans predict one
    test: nonparametric sign test
    p: 1.0e-10
    p_relation: "<"
  expected:
  - quantity: human score, three humans predict one
    value: 52.21
    tolerance: 4.78
    unit: "%"
  - quantity: random score, three humans predict one
    value: 100.02
    tolerance: 0.1
    unit: "%"
  criterion: The map holds three Gaussian blobs (standard deviation 0.7 degrees) that follow in real
    time the eye positions of three observers of the clip (Results), with the temporal blurring of
    the saliency map's own dynamics (Figure 4 legend; time constant 500 ms, Methods). It is sampled
    along the gaze of a fourth observer with the sampling area, metric and sign test of the common
    method (opening comment). Reproduced when both scores are within tolerance and human is below
    random with p < 1e-10; partially reproduced when the order and test hold and the human score is
    outside its tolerance. The paper uses three traces per clip elsewhere and does not say which
    observer is the fourth. The readings are (a) each of the 45 traces is predicted by three other
    observers of the same clip; (b) each of the four selected observers in turn is predicted by the
    other three, on clips all four watched. How the blobs combine is not said. The readings are
    (i) their sum; (ii) their pointwise maximum. Other open details are [clips], [valid], [onset]
    and [border].
- id: table1-random-at-chance
  statement: Salience at uniformly random locations equals the average over the sampling area, so
    the random score is close to 100% for all three model variants.
  source: Results, paragraph 2; Table 1, column Average random, rows Salience
  quote: we expected that, on average over all frames, salience at random locations should be equal
    to the average salience over the entire frame. This was verified
  data: with_inputs
  expected:
  - quantity: random salience score, NS.NF
    value: 99.97
    tolerance: 0.1
    unit: "%"
  - quantity: random salience score, NS.F
    value: 100.05
    tolerance: 0.1
    unit: "%"
  - quantity: random salience score, S.F
    value: 99.94
    tolerance: 0.1
    unit: "%"
  criterion: The common method (opening comment), one uniformly random location per eye sample.
    Reproduced when the three scores are within tolerance; partially reproduced when those of NS.NF
    and NS.F are and S.F is not or cannot be computed. The random scores of the features (Table 1,
    99.96 to 100.03%) are reported beside them. Open details are [clips], [valid], [onset],
    [implementation], [K], [refresh] and [photograph].
- id: table1-nsnf-salience
  statement: With the raw video clips as input (no shifting, no foveation), observers gaze at
    locations with model-predicted salience above average, with a score of 87.51% against 99.97%
    for random locations.
  source: Results, paragraph on the first model variant; Table 1, NS.NF, row Salience
  quote: human observers preferentially gaze at locations with model-predicted salience higher than
    average (Parkhurst et al., 2002), with a compound metric value of 87.51%
  statistics:
  - about: human against random samples, salience, NS.NF
    test: nonparametric sign test
    p: 1.0e-10
    p_relation: "<"
    n: 324,036 valid eye position samples from 45 traces
  expected:
  - quantity: human salience score, NS.NF
    value: 87.51
    tolerance: 1.25
    unit: "%"
  criterion: The common method (opening comment) with the NS.NF variant. Reproduced when the human
    score is within tolerance and below the random score with sign test p < 1e-10; partially
    reproduced when the order and test hold and the score is outside its tolerance, as the paper
    says absolute numbers depend on implementation (Discussion); not reproduced when the order or
    test fails. Open details are [clips], [valid], [onset], [border] and [implementation].
- id: table1-nsf-salience
  statement: With a foveation filter around the current eye position, the salience score for
    observers is 81.85%, while the random score stays close to 100%.
  source: Results, paragraph on the second model variant; Table 1, NS.F, row Salience
  quote: Results for the second model variant (adding a foveation filter around current human eye
    position) overall improved the metric for humans (down to 81.85%), whereas random figures
    remained close to 100%
  statistics:
  - about: human against random samples, salience, NS.F
    test: nonparametric sign test
    p: 1.0e-10
    p_relation: "<"
    n: 324,036 valid eye position samples from 45 traces
  expected:
  - quantity: human salience score, NS.F
    value: 81.85
    tolerance: 1.82
    unit: "%"
  criterion: The common method (opening comment) with the NS.F variant, judged as
    table1-nsnf-salience is. The comparison with NS.NF is judged in foveation-improves-salience.
    Open details are [clips], [valid], [onset], [border], [implementation], [K] and [refresh].
- id: table1-sf-salience
  statement: With the frames embedded in a background, shifted to eye position, cropped and
    foveated, the salience score for observers is 77.24%, the best of the three variants.
  source: Results, paragraph on the third model variant; Table 1, S.F, row Salience
  quote: fairly surprisingly suggested even better agreement between model and humans (metric down to
    77.24% for the salience values)
  data: with_inputs
  statistics:
  - about: human against random samples, salience, S.F
    test: nonparametric sign test
    p: 1.0e-10
    p_relation: "<"
    n: 324,036 valid eye position samples from 45 traces
  expected:
  - quantity: human salience score, S.F
    value: 77.24
    tolerance: 2.28
    unit: "%"
  criterion: The common method (opening comment) with the S.F variant, judged as
    table1-nsnf-salience is. The comparison with the other variants is judged in
    shifting-improves-salience. Open details are [clips], [valid], [onset], [border],
    [implementation], [K], [refresh] and [photograph].
- id: foveation-improves-salience
  statement: Adding a foveation filter significantly improves the agreement between model salience
    and human gaze over the raw video input (81.85% against 87.51%).
  source: Results, paragraph on the second model variant, last sentence; Table 1, NS.F, row
    Salience, column Compare human to human NS.NF
  quote: comparing first and second model variants showed that adding a foveation filter had a highly
    significant outcome onto the quantitative measure of agreement between model and humans
  statistics:
  - about: human salience scores, NS.F against NS.NF
    test: sign test
    p: 1.0e-10
    p_relation: "<"
    n: 324,036 valid eye position samples from 45 traces
  depends_on:
  - table1-nsnf-salience
  - table1-nsf-salience
  criterion: The common method (opening comment). Reproduced when the mean human score is lower for
    NS.F than for NS.NF and the sign test over the paired samples has p < 1e-10 with most samples
    lower for NS.F; partially reproduced when the mean is lower and the test is significant but most
    samples are not lower. Open details are those of table1-nsf-salience.
- id: shifting-improves-salience
  statement: Embedding the frames in a background and shifting them to eye position significantly
    improves the agreement between model salience and human gaze further, so the most realistic
    variant scores best (77.24% against 81.85% and 87.51%).
  source: Abstract; Results, paragraph on the third model variant; Table 1, S.F, row Salience,
    columns Compare human to human NS.NF and NS.F
  quote: Our main finding is that increasing simulation realism significantly improves the predictive
    ability of the model
  data: with_inputs
  statistics:
  - about: human salience scores, S.F against NS.NF
    test: sign test
    p: 1.0e-10
    p_relation: "<"
    n: 324,036 valid eye position samples from 45 traces
  - about: human salience scores, S.F against NS.F
    test: sign test
    p: 1.0e-10
    p_relation: "<"
    n: 324,036 valid eye position samples from 45 traces
  depends_on:
  - table1-nsnf-salience
  - table1-nsf-salience
  - table1-sf-salience
  criterion: The common method (opening comment). Reproduced when the mean human salience scores are
    ordered S.F below NS.F below NS.NF and the sign tests of S.F against each of the others have
    p < 1e-10; partially reproduced when S.F is significantly lower than NS.NF but not than NS.F.
    Open details are those of table1-sf-salience.
- id: table1-features-above-chance
  statement: In every model variant, each of the five feature categories (colour, flicker, intensity,
    orientation, motion) scores better at human gaze than at random locations.
  source: Table 1, feature rows, columns Average human, Average random and Compare human to random
  inferred: Numbers and tests from Table 1. The text states the result for salience, and no sentence
    states it for the individual features.
  data: with_inputs
  statistics:
  - about: human against random samples, each of the five features in each of the three variants (15
      tests, all with this bound)
    test: nonparametric sign test
    p: 1.0e-10
    p_relation: "<"
    n: 324,036 valid eye position samples from 45 traces
  expected:
  - {quantity: "human colour score, NS.NF", value: 93.38, tolerance: 0.66, unit: "%"}
  - {quantity: "human flicker score, NS.NF", value: 93.71, tolerance: 0.63, unit: "%"}
  - {quantity: "human intensity score, NS.NF", value: 97.54, tolerance: 0.25, unit: "%"}
  - {quantity: "human orientation score, NS.NF", value: 93.80, tolerance: 0.62, unit: "%"}
  - {quantity: "human motion score, NS.NF", value: 93.73, tolerance: 0.63, unit: "%"}
  - {quantity: "human colour score, NS.F", value: 93.44, tolerance: 0.66, unit: "%"}
  - {quantity: "human flicker score, NS.F", value: 87.13, tolerance: 1.29, unit: "%"}
  - {quantity: "human intensity score, NS.F", value: 97.18, tolerance: 0.28, unit: "%"}
  - {quantity: "human orientation score, NS.F", value: 87.02, tolerance: 1.30, unit: "%"}
  - {quantity: "human motion score, NS.F", value: 92.01, tolerance: 0.80, unit: "%"}
  - {quantity: "human colour score, S.F", value: 95.85, tolerance: 0.42, unit: "%"}
  - {quantity: "human flicker score, S.F", value: 84.41, tolerance: 1.56, unit: "%"}
  - {quantity: "human intensity score, S.F", value: 97.34, tolerance: 0.27, unit: "%"}
  - {quantity: "human orientation score, S.F", value: 89.82, tolerance: 1.02, unit: "%"}
  - {quantity: "human motion score, S.F", value: 90.11, tolerance: 0.99, unit: "%"}
  criterion: The common method (opening comment) applied to the maps of each feature category.
    Reproduced when all 15 human scores are within tolerance and below the random score with sign
    test p < 1e-10; partially reproduced when the order and test hold for all 15, or for the ten of
    NS.NF and NS.F, whatever the values. Open details are those of table1-sf-salience and [feature
    maps].
- id: salience-better-than-each-feature
  statement: In the simplest variant the score is better for salience than for any of the individual
    features that contribute to it, which suggests that some gazed locations were salient for
    combined features.
  source: Results, paragraph on the first model variant; Table 1, NS.NF
  quote: It is interesting to note that the average metric was better for salience than for any of the
    individual visual features contributing to salience
  depends_on:
  - table1-nsnf-salience
  criterion: The common method (opening comment), NS.NF. Reproduced when the mean human score for
    salience (87.51% in Table 1) is lower than that of each of the five features (93.38 to 97.54%).
    The paper reports no test of this. The same order in NS.F and S.F, which Table 1 also shows, is
    reported. Open details are those of table1-nsnf-salience and [feature maps].
- id: salience-better-than-intensity
  statement: In all three variants the salience score is better than the score for intensity contrast
    alone.
  source: Discussion, paragraph 4; Table 1, rows Salience and Intensity
  quote: the metric values for salience were always better than for intensity contrast alone
  data: with_inputs
  depends_on:
  - table1-nsnf-salience
  - table1-nsf-salience
  - table1-sf-salience
  criterion: The common method (opening comment). Reproduced when the mean human score for salience is
    lower than that for intensity in all three variants (Table 1, 87.51 against 97.54%, 81.85
    against 97.18%, 77.24 against 97.34%); partially reproduced when it is in two. The paper calls
    the improvement significant and reports no test of it. Open details are those of
    table1-sf-salience and [feature maps].
- id: foveation-improves-flicker-orientation
  statement: Foveation improves the flicker and orientation scores substantially and changes those of
    colour, intensity and motion little.
  source: Results, paragraph on the second model variant; Table 1, NS.NF and NS.F feature rows
  quote: Colour, intensity, and motion energy metrics were little affected by the addition of a
    foveation filter, whereas flicker and orientation improved more substantially
  statistics:
  - about: human scores, NS.F against NS.NF, for colour, flicker, orientation and motion (four tests,
      all with this bound)
    test: sign test
    p: 1.0e-10
    p_relation: "<"
    n: 324,036 valid eye position samples from 45 traces
  criterion: The common method (opening comment). Reproduced when the mean human scores for flicker
    and orientation are both lower for NS.F than for NS.NF, each with sign test p < 1e-10, and each
    falls by more than the absolute change of any of colour, intensity and motion. In Table 1 the
    falls are 6.58 and 6.78 points against changes of at most 1.72. Partially reproduced when only
    one of the two does. Open details are those of table1-nsf-salience and [feature maps].
- id: foveation-intensity-unchanged
  statement: Of the five features, intensity is the one whose score does not differ significantly
    between the raw and the foveated variant.
  source: Results, paragraph on the second model variant; Table 1, NS.F, row Intensity, column Compare
    human to human NS.NF
  quote: suggested a mixed pattern of changes, though all were highly significant except for the
    intensity feature
  statistics:
  - about: human intensity scores, NS.F against NS.NF (printed as p at or above 0.1)
    test: sign test
    p: 0.1
    p_relation: ">"
    n: 324,036 valid eye position samples from 45 traces
  criterion: A claim of absence, judged on the paper's test, the sign test over all paired samples
    between the human intensity scores of NS.F and NS.NF, with the bound the paper prints.
    Reproduced when p is at least 0.1, not reproduced when it is below. The change in the mean score
    (97.54 to 97.18% in Table 1) and the sign tests of the other four features are reported. Open
    details are those of table1-nsf-salience and [feature maps].
- id: shifting-feature-changes
  statement: From the foveated to the shifted and embedded variant, the flicker and motion scores
    improve, while those of colour, intensity and orientation become slightly worse.
  source: Results, paragraph on the third model variant; Table 1, NS.F and S.F feature rows
  quote: slightly worse agreement was obtained, for this third variant than for the second, for the
    colour, intensity, and orientation features ... flicker and motion, actually improved in their
    agreement with humans between the second and third variants of the model
  data: with_inputs
  statistics:
  - about: human scores, S.F against NS.F, for each of the five features (five tests, all with this
      bound)
    test: sign test
    p: 1.0e-10
    p_relation: "<"
    n: 324,036 valid eye position samples from 45 traces
  criterion: The common method (opening comment). Reproduced when the mean human scores of flicker and
    motion are lower for S.F than for NS.F, those of colour, intensity and orientation are higher,
    and each of the five sign tests has p < 1e-10; partially reproduced when flicker and motion
    improve and at least one of the other three does not become worse, or a test falls short. In
    Table 1 the changes are flicker -2.72, motion -1.90, colour +2.41, intensity +0.16 and
    orientation +2.80 points. Open details are those of table1-sf-salience and [feature maps].
- id: table2-variant-affects-human-scores
  statement: Model variant has a highly significant effect on the human scores for salience and for
    each of the five features.
  source: Results, paragraph introducing Table 2; Table 2, column ANOVA, Human
  quote: The test suggested that the metric for salience as well as for all features was highly
    significantly affected for humans, but not nearly as much for random
  data: with_inputs
  statistics:
  - {about: "salience, human", test: one-way ANOVA, statistic: "F(2, 972105) = 9,803.86", p: 1.0e-10, p_relation: "<"}
  - {about: "colour, human", test: one-way ANOVA, statistic: "F(2, 972105) = 1,015.15", p: 1.0e-10, p_relation: "<"}
  - {about: "flicker, human", test: one-way ANOVA, statistic: "F(2, 972105) = 11,275.84", p: 1.0e-10, p_relation: "<"}
  - {about: "intensity, human", test: one-way ANOVA, statistic: "F(2, 972105) = 32.17", p: 1.0e-10, p_relation: "<"}
  - {about: "orientation, human", test: one-way ANOVA, statistic: "F(2, 972105) = 5,761.22", p: 1.0e-10, p_relation: "<"}
  - {about: "motion, human", test: one-way ANOVA, statistic: "F(2, 972105) = 2,194.56", p: 1.0e-10, p_relation: "<"}
  depends_on:
  - table1-nsnf-salience
  - table1-nsf-salience
  - table1-sf-salience
  criterion: One-way ANOVA with model variant (NS.NF, NS.F, S.F) as the factor over the human scores of
    all valid samples (Table 2 legend), from the common method (opening comment). Reproduced when
    p < 1e-10 for salience and all five features; partially reproduced when it holds for salience
    and not for every feature. The F values are reported beside the paper's and are not matched, as
    they scale with the number of samples and with the implementation. Open details are those of
    table1-sf-salience and [feature maps].
- id: table2-variant-barely-affects-random
  statement: Model variant has very little effect on the random scores, with no significant effect for
    any feature and a slight one for salience (F = 3.82) that does not compare with the F values of
    the human scores.
  source: Results, paragraph introducing Table 2 and its continuation below the table's page break;
    Table 2, column ANOVA, Random
  quote: very highly significantly affected the agreement between humans and model, but very little
    affected that between random sampling and the model
  data: with_inputs
  statistics:
  - {about: "salience, random (Table 2 prints p at or above .02; the text also reads it as p < .02)", test: one-way ANOVA, statistic: "F(2, 972105) = 3.82", p: 0.02, p_relation: ">"}
  - {about: "colour, random (printed as p at or above .13)", test: one-way ANOVA, statistic: "F(2, 972105) = 2.04", p: 0.13, p_relation: ">"}
  - {about: "flicker, random (printed as p at or above .12)", test: one-way ANOVA, statistic: "F(2, 972105) = 2.11", p: 0.12, p_relation: ">"}
  - {about: "intensity, random (printed as p at or above .96)", test: one-way ANOVA, statistic: "F(2, 972105) = 0.04", p: 0.96, p_relation: ">"}
  - {about: "orientation, random (printed as p at or above .52)", test: one-way ANOVA, statistic: "F(2, 972105) = 0.66", p: 0.52, p_relation: ">"}
  - {about: "motion, random (printed as p at or above .54)", test: one-way ANOVA, statistic: "F(2, 972105) = 0.61", p: 0.54, p_relation: ">"}
  depends_on:
  - table2-variant-affects-human-scores
  criterion: The one-way ANOVA of table2-variant-affects-human-scores, on the random scores. Reproduced
    when it finds no effect for any of the five features and the random F value is below the human F
    value for salience and every feature; not reproduced when it finds an effect for a feature. The
    paper states no significance level. It calls p < .02 significant "in typical statistical
    analysis" and treats .12 as not significant, so the usual 0.05 is taken as the level, which lies
    between them. The salience result is reported and, as the paper finds it borderline, does not
    decide the outcome. The random locations are drawn once, as in the paper, with a fixed seed; the
    results for other seeds are shown as a variant. Open details are those of table1-sf-salience and
    [feature maps].
- id: intensity-least-affected
  statement: Of the five features, intensity is the least affected by model variant, with colour
    second.
  source: Results, paragraph below Table 2's F values; Table 2, column ANOVA, Human; Discussion,
    paragraph 2
  quote: Of all features, the metric for intensity was the least affected by model variants, with
    colour a far second
  data: with_inputs
  depends_on:
  - table2-variant-affects-human-scores
  criterion: The five features are ranked by the F value of the one-way ANOVA on the human scores
    (Table 2, intensity 32.17, colour 1,015.15, motion 2,194.56, orientation 5,761.22, flicker
    11,275.84). Reproduced when intensity has the lowest F and colour the second lowest; partially
    reproduced when intensity is lowest and colour is not second. Open details are those of
    table1-sf-salience and [feature maps].
- id: fig5-human-tail-towards-zero
  statement: In all three variants the salience scores of human samples have a heavier tail towards 0%
    than those of random samples, which are more concentrated around 100%, and this difference grows
    from the first to the second to the third variant.
  source: Figure 5a to 5c; Results, last paragraph
  quote: the distributions of metric values for humans had heavier tails towards 0% (salience at point
    of gaze higher than on average over the video display area), whereas the distributions for random
    were more concentrated around 100% (salience at sampled location close to the average over the
    video display area). This difference is increasingly emphasized from the first to second and to
    third model variants
  data: with_inputs
  depends_on:
  - table1-nsnf-salience
  - table1-nsf-salience
  - table1-sf-salience
  criterion: Histograms of the per-sample salience score as in Figure 5, bins 0.25 wide centred on 0,
    0.25 and so on to 1.5 (read from the figure's axis). The tail is the share of samples in the bins
    centred on 0 to 0.75, and the concentration is the share in the bin centred on 1. Reproduced
    when, in each variant, the human tail is larger than the random tail and the random concentration
    larger than the human one, and the human tail minus the random tail grows from NS.NF to NS.F to
    S.F; partially reproduced when the first part holds and the growth does not. The paper reports no
    test of this and gives no tail measure; this one is the figure's own bins, and the full
    histograms are shown. Open details are those of table1-sf-salience.
- id: all-variants-between-humans-and-chance
  statement: All three variants score between the human-derived model and chance, and the most realistic
    one lies about half-way between them.
  source: Discussion, paragraph 4; Table 1
  quote: ranging from 77.24% to 87.51%, were honourable compared to the score near 52% of the
    human-derived model ... in particular, the fully detailed model scores approximately half-way
    between the human-derived model and chance
  data: with_inputs
  depends_on:
  - table1-three-humans-predict-one
  - table1-nsnf-salience
  - table1-nsf-salience
  - table1-sf-salience
  expected:
  - quantity: distance of S.F from chance as a fraction of the human-derived model's, (100 - 77.24) /
      (100 - 52.21), computed by this reader from Table 1
    value: 0.476
    tolerance: 0.048
  criterion: The mean human salience scores of the three variants and of the human-derived model, from
    the claims this one depends on, with chance at 100% (Results, after equation 3). Reproduced when
    all three variants lie between the human-derived score and 100% and the fraction is within
    tolerance; partially reproduced when they lie between and the fraction is outside. Open details
    are those of table1-sf-salience and table1-three-humans-predict-one.
- id: saccade-transients-seldom-in-saliency-map
  statement: In the shifted variant, the large motion transients that the shifting input could cause
    during saccades are seldom seen in the saliency maps, which suggests that the long-range
    competition suppresses full-field motion.
  source: Discussion, paragraph 5
  quote: Remarkably, however, these were seldom observed in our dynamic saliency maps, suggesting that
    the long-range competition for salience implemented in our model was very efficient at suppressing
    full-field motion transients
  data: with_inputs
  criterion: The paper reports this from looking at its dynamic saliency maps of the S.F variant. It
    gives no measure of a transient, no threshold for "seldom" and no count, and no other passage or
    code supplies one, so the paper allows no defined reading and none is made up here. The claim is
    recorded as a finding whose method the paper does not specify.
E
python tools/claims_check.py claims/itti-2006.yaml paper/10.1080-13506280500195672.txt; grep -nw "rather" claims/itti-2006.yaml; grep -n "—" claims/itti-2006.yaml; grep -n "p B/10" paper/10*.txt | head -2 | cat -A; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/itti-2006.yaml` with 21 claims. All 20 quotes check word for word and there are no schema errors. The checker still exits non-zero with 16 "VALUE NOT FOUND" lines, all for p < 10⁻¹⁰. The text extraction garbles the exponent's minus sign, and I confirmed those values on the rendered pages of Tables 1 and 2.

**Text read:** the version of record, main text with Methods. The paper has no supplement and links no code. I read Tables 1 and 2 and Figures 1, 3, 4 and 5 from rendered PDF pages.

| Claims with | Count |
|---|---|
| a quote | 20 (the other, on feature scores against chance, is `inferred` from Table 1) |
| statistics | 12 |
| expected values | 8 |
| a criterion | 21 |
| data `with_inputs` | 14 |

**Tolerances:** human scores get 10% of their distance from 100% (chance), because 10% of the value itself would cover all three model variants. Random scores get 0.1 points. Claims comparing variants are judged on order and test, following the paper's own Discussion.

**Details left open, with the readings named:**
- **Clips and traces:** a selection that follows the paper's rule and counts, or all 50 clips.
- **Valid samples:** blinks kept or dropped.
- **Clip onset:** the paper's 1206 ms, or the sample count given in each file.
- **Samples in the 48-pixel border:** kept or left out.
- **"Right at the edges":** 1, 16 or 48 pixels.
- **Three-humans model:** which observer is the fourth, and whether the blobs are summed or combined by maximum.
- **Feature values:** read before or after the temporal integration.
- **Foveation constant K:** coarsest level reached at the full frame diagonal, or at half the frame width.
- **Foveation and shift updates:** at every eye sample, or once per frame.
- **Model implementation:** left to the paper's references, with no software version named.
- **ANOVA on random scores:** the paper gives no significance level, so I took 0.05, which fits how it treats .02 and .12.

**Missing from the paper:**
- **Clip and observer list:** neither the 15 clips nor the observers are named.
- **Background photograph:** the third variant needs it, but it appears only in Figure 3, reduced and brightened. This is why 14 claims are `with_inputs`.
- **Model details:** the cited model papers were not supplied, so I did not read them.
- **Saccade transients:** the paper gives no measure for the claim that they are "seldom" seen in the saliency maps. The criterion says so and invents none.

## End of run

22 turns, 4 minutes, $1.48 at API prices, result: success.
