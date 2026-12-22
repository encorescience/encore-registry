# meyer-2011 · claims · run 50984385037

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
grep -n '^#' docs/protocol.md; awk '/^#+ .*Reader/{f=1;print;next} /^## /{f=0} f' docs/protocol.md; ls -la paper claims tools schemas; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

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

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 1,
 "limit": 198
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
[... 178 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper claims tools | head -80; wc paper/*.txt; which pdftotext pdftoppm
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper papers/datasets/meyer* papers/datasets/*pfc* claims/meyer* claims/*2011*; cat papers/datasets/meyer-2011.yaml; grep -l -i "pfc-3" -r papers claims | head; sed -n 1,330p paper/10.1523*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 331,640p paper/10.1523*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 641,880p paper/10.1523*.txt | cut -c1-600; cat paper/pfc-3*.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

The full text includes the Methods, cites no supplement, and links no code. I'll open the figure pages next.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1523-jneurosci.6798-10.2011.pdf",
 "pages": "4-9"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 1,75p claims/gu-2011.yaml; cat papers/match/crcns-pfc-3.yaml; python3 -c "import fitz" ; which pdftoppm
```

```
Exit code 1
# Claims for Gu, Liu, Fetsch, Yang, Fok, Sunkara, DeAngelis & Angelaki (2011), Neuron 71:750-761,
# "Perceptual Learning Reduces Interneuronal Correlations in Macaque Visual Cortex", on CRCNS data
# set stc-1 (doi:10.6080/K07P8WKF).
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-11-06,
# protocol as stated in docs/protocol.md (Reader).
#
# Text read: the version of record, as supplied under paper/ (PyMuPDF text of the journal PDF),
# with its Results, Discussion, Experimental Procedures and the legends of Figures 1 to 8, and
# the Supplemental Information PDF (legends of Figures S1 to S8). The article says the
# Supplemental Information "includes Experimental Procedures and eight figures"; the supplement
# as supplied, whose own contents page lists only the eight figures, holds no further
# procedures, so the Experimental Procedures of the article are taken as the whole Methods.
# The PDF could not be rendered here; the extracted text prints degree signs, minus signs and
# "approximately" as a replacement character, and quotes avoid those places. The paper links no
# analysis code, so none was read.
#
# Data the paper used. Eight male rhesus monkeys (Macaca mulatta): three "naive" animals trained
# only to fixate, and five "trained" animals extensively trained in a vestibular and visual
# heading discrimination task (left or right of straight ahead) before recording. Pairs of
[... 87 more lines not kept]
```

**Agent calls Bash**

```bash
which mutool gs convert magick chromium google-chrome firefox libreoffice uv pip node; python -c "import pypdfium2" ; python3 -c "import numpy, PIL, matplotlib; print('ok')"; python -c "import yaml, jsonschema; print('yaml ok')"; pip download pypdfium2 -d $TMPDIR/w 2>&1 | tail -3
```

```
/usr/bin/chromium
/usr/bin/google-chrome
/usr/bin/firefox
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
/opt/hostedtoolcache/Python/3.13.18/x64/bin/pip
/opt/hostedtoolcache/node/22.24.0/x64/bin/node
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pypdfium2
ModuleNotFoundError: No module named 'pypdfium2'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import numpy, PIL, matplotlib; print('ok')
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'numpy'
yaml ok
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 4.1/4.1 MB 74.1 MB/s  0:00:00
Saved /tmp/claude-1001/w/pypdfium2-5.16.0-py3-none-manylinux_2_17_x86_64.manylinux2014_x86_64.whl
Successfully downloaded pypdfium2
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/lib $TMPDIR/img && pip install -q --target $TMPDIR/lib pypdfium2 pillow 2>&1 | tail -1
PYTHONPATH=$TMPDIR/lib python - <<'E'
import pypdfium2 as p,os
d=p.PdfDocument("paper/10.1523-jneurosci.6798-10.2011.pdf")
for i in (3,5,6,7,8):
    im=d[i].render(scale=200/72).to_pil(); im.save(f"{os.environ['TMPDIR']}/img/p{i+1}.png"); print(i+1,im.size)
E
echo $TMPDIR
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p4.png"
}
```

Result: no output.

## Prompt

[Image: original 1625x2175, displayed at 1494x2000. Multiply coordinates by 1.09 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p6.png"
}
```

Result: no output.

**Message**

[Image: original 1625x2175, displayed at 1494x2000. Multiply coordinates by 1.09 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p7.png"
}
```

Result: no output.

**Message**

[Image: original 1625x2175, displayed at 1494x2000. Multiply coordinates by 1.09 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p8.png"
}
```

Result: no output.

**Message**

[Image: original 1625x2175, displayed at 1494x2000. Multiply coordinates by 1.09 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p9.png"
}
```

Result: no output.

**Message**

[Image: original 1625x2175, displayed at 1494x2000. Multiply coordinates by 1.09 to map to original image.]

**Agent calls Bash**

```bash
PYTHONPATH=$TMPDIR/lib python - <<'E'
import pypdfium2 as p,os
d=p.PdfDocument("paper/10.1523-jneurosci.6798-10.2011.pdf")
for i in (2,4):
    d[i].render(scale=200/72).to_pil().save(f"{os.environ['TMPDIR']}/img/p{i+1}.png")
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
import math
def z(a,n,b,m):
    p=(a+b)/(n+m); x=(a/n-b/m)/math.sqrt(p*(1-p)*(1/n+1/m)); return x, math.erfc(abs(x)/2**.5)
print(z(287,776,55,589)); print(z(73.5,171,3.3,82)); print(z(201,287,28.7,61)); print(z(201,287,13.75,55)); print(z(.22*776,776,.14*589,589))
print(z(19,95,55,589), z(.58*308,308,.82*195,195))
E
```

```
(11.674730814433847, 1.7160808858083781e-31)
(6.307816746163036, 2.829990023200235e-10)
(3.441752612239638, 0.0005779585499245531)
(6.329778595364612, 2.4551322936042284e-10)
(3.7662824096611995, 0.00016569635976825545)
(3.1046387408808487, 0.0019051155538878756) (-5.590527141503121, 2.2638129484026614e-08)
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p3.png"
}
```

Result: no output.

**Message**

[Image: original 1625x2175, displayed at 1494x2000. Multiply coordinates by 1.09 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p5.png"
}
```

Result: no output.

**Message**

[Image: original 1625x2175, displayed at 1494x2000. Multiply coordinates by 1.09 to map to original image.]

**Agent**

The PDF pages settle the glyphs the text garbles, including the printed p = 0.05 for the 70 to 47% change. I'm writing the claims file now.

**Agent calls Bash**

```bash
cat > claims/meyer-2011.yaml <<'EOF'
# Claims for Meyer, Qi, Stanford & Constantinidis (2011), J Neurosci 31(17):6266-6276, "Stimulus
# Selectivity in Dorsal and Ventral Prefrontal Cortex after Training in Working Memory Tasks", on
# CRCNS data set pfc-3 (doi:10.6080/K0ZW1HVD).
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
# protocol as stated in docs/protocol.md (Reader).
#
# Text read: the version of record, as supplied under paper/ (PyMuPDF text of the journal PDF), in
# full. The article cites no supplement and links no analysis code, so none was read. The extracted
# text loses the signs <, >, =, +, - and chi; they were read from the rendered PDF pages 3 to 9, as
# were Figures 2 to 11. Quotes avoid the lost signs. The data set's own description
# (paper/pfc-3.data-description.txt) was read only to learn which experiments it is meant to hold.
#
# Data the paper used. Four male rhesus monkeys, naive to any task. Single neurons in dorsal
# prefrontal cortex (both banks of the principal sulcus, its extension back to the arcuate sulcus,
# and the superior convexity) and ventral prefrontal cortex (inferior convexity, more than 2 mm
# from the center of the principal sulcus). Two stimulus sets: spatial (a white 2 degree square at
# one of nine places on a 3 x 3 grid, 10 degree spacing) and feature (eight white shapes at one
# place, the best place of the neuron or the fovea). Trial: fixation (1 s), first stimulus (0.5 s),
# first delay (1.5 s), second stimulus (0.5 s), second delay (1.5 s), then choice targets in the
# trained tasks. Typically 20 presentations per location or shape. Three stages:
#   before training, passive viewing, four monkeys, 1365 neurons;
#   after spatial training, monkeys AD and BE, 339 neurons, feature set still viewed passively;
#   after training in the spatial, feature and conjunction tasks, monkeys EL and AD, 1012 neurons.
# One monkey, not named, was trained in a variant of the delayed response task in place of the
# spatial match/non-match task. The fourth monkey is not named. AD belongs to both trained stages.
# The region totals are not printed; the percentages and counts imply about 776 dorsal and 589
# ventral neurons before training, 244 and 95 after spatial training, and 608 and 404 after all
# tasks (the first pair adds to 1365, and 776 is the 500 principal sulcus plus 276 superior-lateral
# neurons of the last Results section).
#
# Shared method, from Materials and Methods, Data analysis: firing rate per task epoch; a neuron is
# responsive when its rate in the epoch is above that of the 1 s of fixation (paired t test, p <
# 0.05) for a spatial or a shape stimulus; correct trials only; spatial (shape) selectivity is an
# ANOVA over the nine locations (eight shapes) on the rate during the first stimulus, p < 0.05; the
# selectivity index SI is (Max - Min)/(Max + Min) of the neuron's mean rates per stimulus. Delay
# results use the first delay, the one that follows the stimulus whose selectivity is tested.
#
# Details the paper leaves open. The readings have names here, and the criteria use the names. The
# first reading of each group is the main one, the one the text best supports. It decides the
# claims of absence.
#   Responsiveness test. resp-any, each stimulus of either set is tested over its own trials and one
#     significant increase is enough ("for either a spatial or a shape stimulus"; "another stimulus
#     presentation in the same task epoch"); resp-pooled, all trials of a set are tested together,
#     and either set is enough; resp-best, only the stimulus with the highest mean rate of each set
#     is tested. No correction for the number of stimuli is mentioned, so none is made.
#   Stable trials. The Methods truncate recordings whose baseline rate depends on the trial
#     sequence (ANOVA, p < 0.05), without the grouping of trials or the rule for truncation.
#     stable-cut, one-way ANOVA of the fixation rate over successive blocks of trials, and, when
#     significant, the longest run of blocks for which it is not is kept; stable-all, all correct
#     trials are kept.
#   Neurons counted. count-all, every neuron recorded with at least one of the two sets; count-both,
#     only neurons recorded with both.
#   Base of selectivity percentages and mean SI. base-either, neurons responsive in the epoch to
#     either set ("visually responsive neurons (287 dorsal and 55 ventral)"), of those recorded with
#     the set in question; base-set, neurons responsive to that set.
#   Pretraining group in a comparison with a trained stage. pre-same, the monkeys of that trained
#     stage only; pre-four, all four monkeys. Figure 9 and the delay counts after all tasks state
#     pre-same; the spatial selectivity after spatial training repeats the four-monkey 70%.
#   Tests. t tests between groups are two-sample and two-sided; Student (main) or Welch.
#     Chi-square tests on 2 x 2 tables without (main) or with the continuity correction.
#
# Tolerances: 10% of the reported value, or half a unit of the last printed digit where that is
# larger, since the paper rounds to it. Percentages are in percentage points.
#
# Inconsistencies in the paper: the Results cite Figure 5B, and the Discussion Figure 3A, for the
# shape SI before training, which is in Figure 5A; the superior-lateral shape SI before training is
# printed as 0.35 and as 0.34; the legend and the axis labels of Figure 10A give the two tasks in
# opposite order; the printed p values of two chi-square tests do not follow from the printed
# percentages and counts (see delay-spatial-incidence-pre and spatial-incidence-spatial-training).
schema_version: 2
paper: doi:10.1523/jneurosci.6798-10.2011
claims:
- id: fig3a-visual-incidence-pre
  statement: Before training, a higher percentage of dorsal (37%, 287 neurons) than ventral (9%, 55
    neurons) prefrontal neurons respond to visual stimuli with an increased firing rate.
  source: Results, Pretraining results, Visual responses, paragraph 1; Figure 3A
  quote: The percentage of neurons exhibiting such visual responses was significantly higher ... in
    the dorsal (37%, ... than in the ventral region (9%, ... of the prefrontal cortex (Fig. 3A)
  statistics:
  - test: chi-square test
    p: 1.0e-20
    p_relation: "<"
    n: 287 responsive dorsal and 55 responsive ventral neurons, of 1365 recorded
  expected:
  - quantity: dorsal neurons with visual responses before training
    value: 37
    tolerance: 3.7
    unit: '%'
  - quantity: ventral neurons with visual responses before training
    value: 9
    tolerance: 0.9
    unit: '%'
  criterion: Neurons of the four monkeys before training, pooled (Figure 3 legend). The rate in the
    0.5 s of the first stimulus is compared with the rate in the 1 s of fixation of the same trials,
    paired t test, p < 0.05, increases only (Methods, Data analysis; Results, same paragraph). The
    paper leaves open the unit of the test (resp-any, resp-pooled, resp-best), the truncation to
    stable trials (stable-cut, stable-all) and the neurons counted (count-all, count-both), as
    defined in the opening comment. Reproduced when, under one combination of readings, both
    percentages are within tolerance and the chi-square test of region by responsive has p < 0.05
    with dorsal higher. Partially reproduced when the test holds with dorsal higher but no
    combination puts both percentages within tolerance. The p value is reported beside the paper's
    bound, and the counts beside 287 and 55.
- id: spatial-incidence-pre
  statement: Before training, 70% of visually responsive dorsal neurons but only 25% of visually
    responsive ventral neurons are selective for stimulus location.
  source: Results, Pretraining results, Visual responses, paragraph 3
  quote: spatial selectivity was more strongly associated with the dorsal region, where 70% of visually
    responsive neurons exhibited significantly different responses across the nine stimulus locations
    tested ... In contrast, only 25% of visually responsive neurons in the ventral regions showed
    spatial selectivity
  statistics:
  - test: chi-square test
    p: 0.005
    p_relation: "<"
    n: 287 dorsal and 55 ventral visually responsive neurons
  depends_on:
  - fig3a-visual-incidence-pre
  expected:
  - quantity: spatially selective share of responsive dorsal neurons before training
    value: 70
    tolerance: 7
    unit: '%'
  - quantity: spatially selective share of responsive ventral neurons before training
    value: 25
    tolerance: 2.5
    unit: '%'
  criterion: Visually responsive neurons as in fig3a-visual-incidence-pre, under its readings. One-way
    ANOVA of the rate in the 0.5 s of the first stimulus over the nine locations, selective when p <
    0.05 (Methods, Data analysis). The base of the percentage is open between base-either and
    base-set. Reproduced when, under one combination of readings, both percentages are within
    tolerance and the chi-square test of region by selective has p < 0.05 with dorsal higher.
    Partially reproduced when the test holds with dorsal higher but the percentages do not match.
- id: fig5a-spatial-si-pre
  statement: Before training, the mean spatial selectivity index of visually responsive neurons is
    higher in dorsal than in ventral prefrontal cortex.
  source: Results, Pretraining results, Visual responses, paragraph 3; Figure 5A, Locations
  quote: The average selectivity index (SI), which quantified the magnitude of selectivity, indicated
    that dorsal neurons were more selective
  statistics:
  - test: t test
    p: 0.05
    p_relation: "<"
  depends_on:
  - fig3a-visual-incidence-pre
  expected:
  - quantity: mean spatial SI of ventral neurons before training (printed in Results, Specialization
      within the dorsal prefrontal cortex, paragraph 2)
    value: 0.55
    tolerance: 0.055
  criterion: SI = (Max - Min)/(Max + Min) of the mean rates in the 0.5 s of the first stimulus over the
    nine locations (Methods, Data analysis), for visually responsive neurons as in
    fig3a-visual-incidence-pre, selective or not (Results, "neurons responding to visual stimuli").
    Open are its readings, base-either or base-set, and Student or Welch. Reproduced when, under
    one combination, the t test has p < 0.05 with the dorsal mean higher and the ventral mean is
    within tolerance; partially reproduced when only the test and its direction hold. The dorsal
    mean is not printed; Figure 5A shows about 0.64, and the value found is reported beside it.
- id: latency-no-difference-pre
  statement: Before training, response latencies to the stimuli do not differ significantly between
    dorsal and ventral prefrontal cortex.
  source: Results, Pretraining results, Visual responses, paragraph 3 (data not shown)
  quote: Response latencies to the stimuli did not differ significantly between areas (data not shown)
  depends_on:
  - fig3a-visual-incidence-pre
  criterion: A claim of absence for which the paper gives no latency definition, no test, no
    threshold and no values, and it links no code. No reading of its text supplies them, so as
    written the claim cannot be judged from the paper's method (methods_underspecified). If an
    author computes a latency, it is shown as an illustration and does not decide the claim.
- id: shape-incidence-no-difference-pre
  statement: Before training, the percentage of shape-selective neurons among visually responsive
    neurons does not differ significantly between dorsal and ventral prefrontal cortex.
  source: Results, Pretraining results, Visual responses, paragraph 4
  quote: With regard to shape selectivity, we observed no significant differences in the percentage of
    shape-selective neurons across regions
  depends_on:
  - fig3a-visual-incidence-pre
  expected:
  - quantity: shape-selective share of responsive ventral neurons before training (printed in Results,
      Specialization within the dorsal prefrontal cortex, paragraph 2)
    value: 26
    tolerance: 2.6
    unit: '%'
  criterion: A claim of absence. One-way ANOVA of the first-stimulus rate over the eight shapes, p <
    0.05 (Methods, Data analysis), for visually responsive neurons. The sentence names no test; the
    paper compares every other pair of percentages with a chi-square test at 0.05, which is taken
    here. Judged on the main readings alone (resp-any, stable-cut, count-all, base-either, no
    continuity correction). Reproduced when the chi-square test of region by selective has p >= 0.05,
    not reproduced when p < 0.05. The size of the difference, the other readings and the ventral
    percentage beside its expected value are reported and do not decide.
- id: fig5a-shape-si-pre
  statement: Before training, the mean shape selectivity index of visually responsive neurons is higher
    in ventral than in dorsal prefrontal cortex.
  source: Results, Pretraining results, Visual responses, paragraph 4; Figure 5A, Features (the text
    cites Figure 5B, which shows the data after spatial training)
  quote: significant differences in terms of the magnitude of selectivity; neurons encountered in the
    ventral prefrontal cortex (Fig. 5B) were most selective for our feature set
  statistics:
  - test: t test
    p: 0.05
    p_relation: "<"
  depends_on:
  - fig3a-visual-incidence-pre
  expected:
  - quantity: mean shape SI of ventral neurons before training (printed in Results, Specialization
      within the dorsal prefrontal cortex, paragraph 2)
    value: 0.49
    tolerance: 0.049
  criterion: As fig5a-spatial-si-pre, with the SI over the eight shapes of the feature set (Methods,
    Data analysis, same index for shape), and the same readings. Reproduced when, under one
    combination, the t test has p < 0.05 with the ventral mean higher and the ventral mean is within
    tolerance; partially reproduced when only the test and its direction hold. The dorsal mean is
    not printed; Figure 5A shows about 0.41.
- id: shape-si-pre-spatially-selective
  statement: Before training, among spatially selective neurons whose feature set was shown inside the
    receptive field, shape selectivity is higher in ventral than in dorsal prefrontal cortex, with a
    25% difference between the mean indices.
  source: Results, Pretraining results, Visual responses, paragraph 4
  quote: we relied on responses obtained from stimulus presentations in the receptive field at locations
    where firing rates with ... of the maximum response were obtained during presentation of the
    spatial set. This analysis confirmed that shape selectivity was significantly higher for ventral
    than for dorsal prefrontal neurons before training
  statistics:
  - test: t test
    p: 0.05
    p_relation: "<"
  depends_on:
  - fig3a-visual-incidence-pre
  - spatial-incidence-pre
  - fig5a-shape-si-pre
  expected:
  - quantity: difference in mean shape SI between ventral and dorsal, spatially selective neurons
    value: 25
    tolerance: 2.5
    unit: '%'
  criterion: Visually responsive neurons with significant spatial selectivity (as in
    spatial-incidence-pre), kept when the feature set was shown at a location whose mean
    first-stimulus rate in the spatial set exceeds 50% of the neuron's maximum over the nine
    locations (Results, same paragraph). Shape SI as in fig5a-shape-si-pre. The paper does not say
    what the 25% is relative to. The readings are the ventral minus dorsal difference divided by
    (a) the dorsal mean, (b) the ventral mean, or (c) the mean of the two. The readings of
    fig5a-shape-si-pre stay open too. Reproduced when, under one combination, the t test has p <
    0.05 with ventral higher and the difference is within tolerance; partially reproduced when only
    the test and its direction hold.
- id: shape-si-pre-fovea
  statement: Before training, among neurons without spatial selectivity tested with the feature set at
    the fovea, shape selectivity is also higher in ventral than in dorsal prefrontal cortex, with a
    larger (31%) difference between the mean indices.
  source: Results, Pretraining results, Visual responses, paragraph 4
  quote: we examined neurons that did not exhibit spatial selectivity. For these, we relied on responses
    obtained from presentation of the feature set at the fovea. Regional difference was also
    significant ... and even more pronounced for this group of neurons (31% difference in mean SI
    values between ventral and dorsal regions vs 25% for the corresponding groups with significant
    spatial selectivity)
  statistics:
  - test: t test
    p: 0.05
    p_relation: "<"
  depends_on:
  - fig3a-visual-incidence-pre
  - spatial-incidence-pre
  - shape-si-pre-spatially-selective
  expected:
  - quantity: difference in mean shape SI between ventral and dorsal, neurons without spatial selectivity
    value: 31
    tolerance: 3.1
    unit: '%'
  criterion: Visually responsive neurons whose ANOVA over the nine locations is not significant (p >=
    0.05) and whose feature set was shown at the fovea (Results, same paragraph). Shape SI, the t test
    and the three readings of the percentage as in shape-si-pre-spatially-selective. Reproduced when,
    under one combination, the t test has p < 0.05 with ventral higher, the difference is within
    tolerance and it exceeds the one of the spatially selective group under the same combination;
    partially reproduced when the test and its direction hold but not the rest.
- id: fig4-example-neuron
  statement: An example dorsal prefrontal neuron recorded before training is selective for location,
    responding best to a stimulus right of fixation, and also, more broadly, for shape.
  source: Figure 4A and 4B; Results, Pretraining results, Visual responses, paragraph 2
  quote: The neuron was highly selective for spatial locations, responding best to a stimulus appearing
    directly to the right of the fixation point (Fig. 4A). The neuron was also significantly selective
    for shapes
  criterion: The paper does not identify the neuron. It is sought among the dorsal neurons before
    training with a significant ANOVA over the nine locations and over the eight shapes (p < 0.05,
    Methods and Figure 4 legend), the highest rate at the location right of fixation, the feature set
    shown at that location, and the shapes in the order of Figure 4B by response during the stimulus
    (plus, number sign, H, inverted Y, square, triangle, diamond, circle when the left column is read
    before the right; plus, square, number sign, triangle, H, diamond, inverted Y, circle when it is
    read row by row). Reproduced when one neuron meets all of these under either order; partially
    reproduced when neurons meet all but the order, since the example cannot then be told apart.
- id: integrative-neurons-all-monkeys
  statement: Before training, neurons selective for both location and shape are found in all four
    monkeys, dorsal neurons can be shape selective and ventral neurons spatially selective.
  source: Results, Pretraining results, Visual responses, paragraph 5
  quote: some dorsal prefrontal neurons exhibited shape selectivity (and ventral neurons exhibited
    spatial selectivity). We also encountered integrative neurons, selective for both types of stimuli
    (Fig. 4) in all four of the monkeys
  depends_on:
  - fig3a-visual-incidence-pre
  criterion: Visually responsive neurons recorded with both sets, with a significant ANOVA (p < 0.05)
    over the nine locations and over the eight shapes in the first-stimulus period (Methods, Data
    analysis). Reproduced when, under one combination of the readings of fig3a-visual-incidence-pre,
    each of the four monkeys has at least one such neuron, at least one dorsal neuron is shape
    selective and at least one ventral neuron is spatially selective. Partially reproduced when the
    last two hold and fewer than four monkeys have a neuron selective for both. The counts per
    monkey are reported.
- id: fig3a-delay-incidence-pre
  statement: Before training, a higher percentage of dorsal (22%) than ventral (14%) neurons have
    elevated activity in the delay period.
  source: Results, Pretraining results, Delay period responses, paragraph 1; Figure 3A
  quote: Dorsal prefrontal cortex contained a significantly higher percentage of neurons with delay
    period responses (22%) than did ventral prefrontal cortex (14%)
  statistics:
  - test: chi-square test
    p: 0.005
    p_relation: "<"
  expected:
  - quantity: dorsal neurons with delay period responses before training
    value: 22
    tolerance: 2.2
    unit: '%'
  - quantity: ventral neurons with delay period responses before training
    value: 14
    tolerance: 1.4
    unit: '%'
  criterion: As fig3a-visual-incidence-pre, with the rate in the 1.5 s of the first delay in place of
    the first stimulus, and the same readings. The text does not say which of the two delays counts;
    the first is used because it follows the stimulus whose selectivity is tested ("selectivity for
    the properties of the preceding stimulus"), and a test that accepts either delay is named as a
    second reading. Reproduced when, under one combination, both percentages are within tolerance
    and the chi-square test has p < 0.05 with dorsal higher; partially reproduced when only the test
    and its direction hold.
- id: delay-spatial-incidence-pre
  statement: Before training, 43% of dorsal but only 4% of ventral neurons with delay period activity
    are selective for stimulus location in the delay.
  source: Results, Pretraining results, Delay period responses, paragraph 1
  quote: 43% of dorsal neurons exhibited significant selectivity for locations ... whereas only 4% of
    ventral neurons exhibited spatial selectivity, which constituted a significant difference
  statistics:
  - test: chi-square test
    p: 1.0e-20
    p_relation: "<"
  depends_on:
  - fig3a-delay-incidence-pre
  expected:
  - quantity: spatially selective share of dorsal neurons with delay activity before training
    value: 43
    tolerance: 4.3
    unit: '%'
  - quantity: spatially selective share of ventral neurons with delay activity before training
    value: 4
    tolerance: 0.5
    unit: '%'
  criterion: Neurons with elevated delay activity as in fig3a-delay-incidence-pre ("Among neurons with
    delay period activity"), under its readings, with base-either or base-set. One-way ANOVA of the
    first-delay rate over the nine locations of the first stimulus, p < 0.05. Reproduced when, under
    one combination, both percentages are within tolerance and the chi-square test has p < 0.05 with
    dorsal higher; partially reproduced when only the test and its direction hold. The printed bound
    of 1e-20 is not required, because the paper's own percentages (about 171 dorsal and 82 ventral
    neurons with delay activity) give a p value near 1e-10; the p value found is reported.
- id: delay-spatial-si-pre
  statement: Before training, neurons with delay period activity have a higher mean spatial selectivity
    index in the delay in dorsal (0.43) than in ventral (0.30) prefrontal cortex.
  source: Results, Pretraining results, Delay period responses, paragraph 1
  quote: The magnitude of spatial selectivity was also different as evidenced by a significantly higher
    mean SI value for dorsal compared to ventral neurons (0.43 vs 0.30
  statistics:
  - test: t test
    p: 0.005
    p_relation: "<"
  depends_on:
  - fig3a-delay-incidence-pre
  expected:
  - quantity: mean spatial SI in the delay, dorsal, before training
    value: 0.43
    tolerance: 0.043
  - quantity: mean spatial SI in the delay, ventral, before training
    value: 0.30
    tolerance: 0.03
  criterion: SI of the mean first-delay rates over the nine locations (index of Methods, Data analysis,
    applied to the delay), for the neurons and readings of delay-spatial-incidence-pre, and Student or
    Welch. Reproduced when, under one combination, both means are within tolerance and the t test has
    p < 0.05 with dorsal higher; partially reproduced when only the test and its direction hold.
- id: delay-shape-incidence-pre
  statement: Before training, 27% of dorsal and 9% of ventral neurons with delay period activity are
    selective for shape in the delay.
  source: Results, Pretraining results, Delay period responses, paragraph 1
  quote: Twenty-seven percent of dorsal and 9% of ventral neurons with significantly elevated delay
    period activity exhibited shape selectivity in the delay period
  depends_on:
  - fig3a-delay-incidence-pre
  expected:
  - quantity: shape-selective share of dorsal neurons with delay activity before training
    value: 27
    tolerance: 2.7
    unit: '%'
  - quantity: shape-selective share of ventral neurons with delay activity before training
    value: 9
    tolerance: 0.9
    unit: '%'
  criterion: One-way ANOVA of the first-delay rate over the eight shapes, p < 0.05, for the neurons and
    readings of delay-spatial-incidence-pre. Reproduced when both percentages are within tolerance
    under one combination of readings; partially reproduced when dorsal is higher than ventral under
    the main readings but no combination matches both. The paper gives no test for this pair.
- id: fig3b-visual-incidence-spatial-training
  statement: After spatial training, 25% (61) of dorsal and 20% (19) of ventral neurons have visual
    responses, a significant increase over the pretraining percentage in ventral prefrontal cortex.
  source: Results, Spatial task training, Visual responses, paragraph 1; Figure 3B
  quote: After training on a spatial working memory task, 25% (61) of dorsal prefrontal neurons and 20%
    (19) of ventral prefrontal neurons exhibited significant visual responses (Fig. 3B). This
    represented a significant increase in the percentage of visually responsive neurons in ventral
    prefrontal cortex
  statistics:
  - about: ventral prefrontal cortex, before against after spatial training
    test: chi-square test
    p: 0.005
    p_relation: "<"
  depends_on:
  - fig3a-visual-incidence-pre
  expected:
  - quantity: dorsal neurons with visual responses after spatial training
    value: 25
    tolerance: 2.5
    unit: '%'
  - quantity: ventral neurons with visual responses after spatial training
    value: 20
    tolerance: 2
    unit: '%'
  criterion: Visual responses and readings as in fig3a-visual-incidence-pre, for the neurons recorded in
    monkeys AD and BE after spatial training and before the other tasks, correct trials only. The
    pretraining group of the test is open between pre-four and pre-same. Reproduced when, under one
    combination, both percentages are within tolerance and the chi-square test of stage by responsive
    in ventral neurons has p < 0.05 with the trained stage higher; partially reproduced when only the
    test and its direction hold.
- id: fig6-stimulus-rate-spatial-training
  statement: The firing rate of visually responsive neurons during the stimulus is higher after spatial
    training than before it.
  source: Results, Spatial task training, Visual responses, paragraph 1; Figure 6
  quote: The overall firing rate of visually responsive neurons increased after training (Fig. 6)
  depends_on:
  - fig3a-visual-incidence-pre
  - fig3b-visual-incidence-spatial-training
  criterion: Mean rate in the 0.5 s of the first stimulus over visually responsive neurons, selective or
    not (Figure 6 legend), per region and stimulus set, before and after spatial training. The paper
    gives no test and no values, so the direction decides. Open are what "overall" averages, (a) the
    rate over all stimuli of the set or (b) the rate for the best stimulus drawn by the heavy lines of
    Figure 6; pre-same or pre-four (the Figure 6 legend does not say); and the readings of
    fig3a-visual-incidence-pre. Reproduced when, under one combination, the mean is higher after
    training in all four region and set pairs; partially reproduced for two or three of them. A
    two-sided t test per pair is reported and does not decide.
- id: spatial-incidence-spatial-training
  statement: After spatial training the percentage of spatially selective dorsal neurons falls from 70
    to 47%, a change at the margin of significance.
  source: Results, Spatial task training, Visual responses, paragraph 1
  quote: there was a decrease in the percentage of neurons with spatially selective responses (from 70 to
    47%) that represented a change at the margin of statistical significance
  statistics:
  - test: chi-square test
    p: 0.05
  depends_on:
  - spatial-incidence-pre
  - fig3b-visual-incidence-spatial-training
  expected:
  - quantity: spatially selective share of responsive dorsal neurons before training
    value: 70
    tolerance: 7
    unit: '%'
  - quantity: spatially selective share of responsive dorsal neurons after spatial training
    value: 47
    tolerance: 4.7
    unit: '%'
  criterion: Selectivity and readings as in spatial-incidence-pre, in dorsal neurons before and after
    spatial training, with pre-four (whose value is the 70% of spatial-incidence-pre) or pre-same.
    Reproduced when, under one combination, both percentages are within tolerance, which makes the
    trained stage lower; partially reproduced when the trained stage is lower under the main readings
    but no combination matches both. The chi-square p value is reported beside the printed p = 0.05
    and does not decide. The printed percentages with 287 and 61 neurons give p near 0.0006, so the
    paper's test must rest on other counts, which it does not give.
- id: fig5ab-spatial-si-spatial-training
  statement: After spatial training the mean spatial selectivity index of dorsal neurons decreases.
  source: Results, Spatial task training, Visual responses, paragraph 1; Figure 5A and 5B, Locations
  quote: a decrease in the magnitude of selectivity (Fig. 5A,B) as evidenced by a significant decrease in
    the average SI value
  statistics:
  - test: t test
    p: 0.005
    p_relation: "<"
  depends_on:
  - fig5a-spatial-si-pre
  - fig3b-visual-incidence-spatial-training
  criterion: Spatial SI and readings as in fig5a-spatial-si-pre, in visually responsive dorsal neurons.
    The pretraining group is pre-four (Figure 5A, "Data from monkeys before training") or pre-same.
    Reproduced when, under one combination, the t test between stages has p < 0.05 with the trained
    stage lower. The means are not printed; Figure 5 shows about 0.64 before and 0.51 after, and the
    values found are reported beside them.
- id: fig5ab-shape-si-spatial-training
  statement: After spatial training, in which the feature set was still viewed passively, the mean shape
    selectivity index decreases in both dorsal and ventral prefrontal cortex.
  source: Results, Spatial task training, Visual responses, paragraph 1; Figure 5A and 5B, Features
  quote: We observed a decrease in magnitude of shape selectivity as well (Fig. 5A,B), which was
    significant for both dorsal prefrontal cortex and ventral prefrontal cortex
  statistics:
  - about: dorsal, before against after spatial training
    test: t test
    p: 0.005
    p_relation: "<"
  - about: ventral, before against after spatial training
    test: t test
    p: 0.005
    p_relation: "<"
  depends_on:
  - fig5a-shape-si-pre
  - fig3b-visual-incidence-spatial-training
  criterion: Shape SI and readings as in fig5a-shape-si-pre, with pre-four or pre-same. Reproduced when,
    under one combination, the t test between stages has p < 0.05 with the trained stage lower in both
    regions; partially reproduced when that holds in one region only. Figure 5 shows about 0.41 to
    0.30 in dorsal and 0.49 to 0.35 in ventral cortex; the paper prints no value for the trained
    stage.
- id: si-decrease-multiunit-snr
  statement: The decrease in selectivity index after spatial training, for both regions and both stimulus
    sets, is also present in multiunit records and in neurons matched for signal-to-noise ratio.
  source: Results, Spatial task training, Visual responses, paragraph 1; Materials and Methods, Data
    analysis, last paragraph
  quote: a decrease in selectivity for both regions and stimulus types was evident when we calculated SI
    values based on multiunit records and on samples of neurons matched for signal-to-noise ratios
  depends_on:
  - fig5ab-spatial-si-spatial-training
  - fig5ab-shape-si-spatial-training
  criterion: Two controls (Methods, last paragraph). Multiunit, the spikes of all neurons of one
    electrode are pooled and treated as one neuron. Matched, only neurons with a signal-to-noise ratio
    above 6 (peak-to-trough amplitude of the mean waveform over the SD of the first 10 points, 0.25
    ms, of each waveform) are kept, which needs spike waveforms. The rest is as in the two claims this
    one depends on. The sentence gives no test, so the direction decides. Reproduced when, under one
    combination of readings, the mean SI is lower after training for both regions and both sets in
    both controls; partially reproduced when that holds in one control, or when only one control can
    be computed and it holds there.
- id: fig7-generalized-increase
  statement: After spatial training the firing rate rises for effective and ineffective stimuli alike, in
    both regions and for both stimulus sets, which reduces the contrast between best and worst.
  source: Results, Spatial task training, Visual responses, paragraph 2; Figure 7A to 7D
  quote: Although the firing rate during spatial stimulus presentation increased after training, this was
    the result of a generalized increase of activity observed both for effective and ineffective stimuli
    (Fig. 7A,B). This decreased the contrast between the best and worst stimulus response
  depends_on:
  - fig6-stimulus-rate-spatial-training
  criterion: Per visually responsive neuron, first-stimulus rates with the eight outer locations rotated
    so that the best is at position 5, the fovea apart, and the shapes ranked from best to worst
    (Figure 7 legend); averaged over neurons per region and stage. The legend does not say what is
    done when the fovea is the best location; the readings are (a) the best outer location is put at
    position 5 all the same, (b) such neurons are left out. The Gaussian fit is a drawing and is not
    tested. Pre-same or pre-four and the readings of fig3a-visual-incidence-pre are open. Reproduced
    when, under one combination, the mean rate is higher after training for the best and for the worst
    stimulus (position 5 and the mean of the other outer positions; rank 1 and rank 8) in all four
    region and set pairs; partially reproduced for two or three pairs. The paper gives no test.
- id: fig3b-delay-incidence-spatial-training
  statement: After spatial training more neurons have elevated delay activity, from 21 to 27% in dorsal
    and from 15 to 27% in ventral prefrontal cortex.
  source: Results, Spatial task training, Delay responses, paragraph 1; Figure 3B
  quote: Recordings after training revealed an increase in the number of neurons with significantly
    elevated activity in the delay period (from 21 to 27% in dorsal prefrontal cortex and from 15 to 27%
    in ventral prefrontal cortex)
  depends_on:
  - fig3a-delay-incidence-pre
  expected:
  - quantity: dorsal neurons with delay responses before training, comparison group
    value: 21
    tolerance: 2.1
    unit: '%'
  - quantity: dorsal neurons with delay responses after spatial training
    value: 27
    tolerance: 2.7
    unit: '%'
  - quantity: ventral neurons with delay responses before training, comparison group
    value: 15
    tolerance: 1.5
    unit: '%'
  - quantity: ventral neurons with delay responses after spatial training
    value: 27
    tolerance: 2.7
    unit: '%'
  criterion: Delay responses and readings as in fig3a-delay-incidence-pre. The pretraining values differ
    from the four-monkey 22 and 14%, which points to pre-same (AD and BE); pre-four is the other
    reading. Reproduced when all four percentages are within tolerance under one combination;
    partially reproduced when the percentage rises in both regions under the main readings but no
    combination matches all four. The paper gives no test for this change.
- id: fig6-delay-rate-spatial-training
  statement: After spatial training, delay period activity above baseline following the spatial stimuli
    increases significantly in dorsal and in ventral prefrontal cortex.
  source: Results, Spatial task training, Delay responses, paragraph 1; Figure 6A and 6B
  quote: Even after subtracting the baseline fixation firing rate, delay period activity following the
    spatial stimuli increased significantly after training
  statistics:
  - about: dorsal, before against after spatial training
    test: t test
    p: 0.05
    p_relation: "<"
  - about: ventral, before against after spatial training
    test: t test
    p: 0.05
    p_relation: "<"
  depends_on:
  - fig3a-visual-incidence-pre
  - fig3b-visual-incidence-spatial-training
  criterion: Neurons with significant responses during the stimulus (Results, same paragraph), mean rate
    in the 1.5 s of the first delay minus the mean rate in the 1 s of fixation, spatial set. Which
    stimuli enter is open; the readings are (a) the trials of the best stimulus of the neuron (heavy
    lines of Figure 6) and (b) all stimuli of the set. Pre-same or pre-four, Student or Welch and the
    readings of fig3a-visual-incidence-pre are open too. Reproduced when, under one combination, the t
    test between stages has p < 0.05 with the trained stage higher in both regions; partially
    reproduced when that holds in one region only.
- id: fig6-delay-rate-feature-spatial-training
  statement: After spatial training, delay period activity above baseline following the feature stimuli,
    which were still viewed passively, is slightly lower (by 0.9 spikes/s in dorsal and 0.4 in ventral
    cortex), so that the increase is greater for the spatial stimuli.
  source: Results, Spatial task training, Delay responses, paragraph 1; Figure 6C and 6D
  quote: On the other hand, delay period activity (over the baseline) following the feature stimuli was
    actually slightly lower after training in the spatial working memory task
  depends_on:
  - fig6-delay-rate-spatial-training
  expected:
  - quantity: change in dorsal delay activity above baseline, feature set, after minus before
    value: -0.9
    tolerance: 0.09
    unit: spikes/s
  - quantity: change in ventral delay activity above baseline, feature set, after minus before
    value: -0.4
    tolerance: 0.05
    unit: spikes/s
  criterion: As fig6-delay-rate-spatial-training for the feature set, with the same readings. Reproduced
    when, under one combination, both changes are within tolerance and the change for the spatial set
    is greater than that for the feature set in both regions. Partially reproduced when, under one
    combination, the feature change is negative and smaller than the spatial change in both regions,
    without matching the values. The paper gives no test for this change.
- id: delay-spatial-incidence-spatial-training
  statement: After spatial training the percentage of dorsal neurons with spatial selectivity in the delay
    falls (37 to 27%) and stays higher than in ventral prefrontal cortex (17%).
  source: Results, Spatial task training, Delay responses, paragraph 2
  quote: The percentage of neurons with delay period spatial selectivity in the dorsal prefrontal cortex
    declined after training in the spatial working memory task (37% pre vs 27% post) ... The percentage
    of dorsal prefrontal neurons with spatial selectivity in the delay period (27%) continued to be
    higher than the equivalent percentage of ventral prefrontal neurons (17%)
  depends_on:
  - delay-spatial-incidence-pre
  - fig3b-delay-incidence-spatial-training
  expected:
  - quantity: dorsal neurons spatially selective in the delay before training, comparison group
    value: 37
    tolerance: 3.7
    unit: '%'
  - quantity: dorsal neurons spatially selective in the delay after spatial training
    value: 27
    tolerance: 2.7
    unit: '%'
  - quantity: ventral neurons spatially selective in the delay after spatial training
    value: 17
    tolerance: 1.7
    unit: '%'
  criterion: Selectivity and readings as in delay-spatial-incidence-pre (neurons with delay activity as
    the base). The 37% differs from the 43% of all four monkeys, which points to pre-same; pre-four is
    the other reading. Reproduced when the three percentages are within tolerance under one
    combination; partially reproduced when both orders (before above after, dorsal above ventral) hold
    under the main readings without such a match. The paper gives no test here.
- id: delay-shape-incidence-spatial-training
  statement: After spatial training, 4% of dorsal and 15% of ventral neurons are selective for shape in the
    delay.
  source: Results, Spatial task training, Delay responses, paragraph 2
  quote: Four and fifteen percent of dorsal and ventral prefrontal neurons were significantly selective for
    shapes during the delay period, respectively
  depends_on:
  - delay-shape-incidence-pre
  - fig3b-delay-incidence-spatial-training
  expected:
  - quantity: dorsal neurons shape selective in the delay after spatial training
    value: 4
    tolerance: 0.5
    unit: '%'
  - quantity: ventral neurons shape selective in the delay after spatial training
    value: 15
    tolerance: 1.5
    unit: '%'
  criterion: Selectivity and readings as in delay-shape-incidence-pre, after spatial training.
    Reproduced when both percentages are within tolerance under one combination of readings; partially
    reproduced when ventral is higher than dorsal under the main readings without such a match.
- id: behavioral-performance
  statement: In the recorded sessions after training in all tasks, average performance is 92% in the
    spatial, 84% in the feature and 82% in the conjunction task.
  source: Results, Feature and conjunction task training, paragraph 1
  quote: Average performance in the behavioral sessions that contributed to the present dataset was 92% for
    the spatial task, 84% for the feature task, and 82% for the conjunction task
  expected:
  - quantity: performance, spatial task
    value: 92
    tolerance: 9.2
    unit: '%'
  - quantity: performance, feature task
    value: 84
    tolerance: 8.4
    unit: '%'
  - quantity: performance, conjunction task
    value: 82
    tolerance: 8.2
    unit: '%'
  criterion: Monkeys EL and AD after training in all three tasks. It needs error trials as well as correct
    ones. Performance is not defined; the reading is correct trials over trials completed to the
    choice, and the alternative is over all trials started, with breaks of fixation as errors. The
    average is over sessions ("in the behavioral sessions"), or over all trials pooled. Reproduced when
    the three values are within tolerance under one reading; partially reproduced for two of three.
- id: response-bias
  statement: The two monkeys trained in the conjunction task have response biases near zero (-0.03 and
    -0.10), as they do in the spatial and feature sets after training (-0.14 and 0.01).
  source: Materials and Methods, Working memory tasks, last paragraph
  quote: These were both near 0, indicating that neither monkey developed a considerable response bias.
    Similar values were obtained for the spatial and feature sets after training
  expected:
  - quantity: response bias c, conjunction task, one monkey
    value: -0.03
    tolerance: 0.005
  - quantity: response bias c, conjunction task, the other monkey
    value: -0.10
    tolerance: 0.01
  - quantity: response bias c, spatial and feature sets, one monkey
    value: -0.14
    tolerance: 0.014
  - quantity: response bias c, spatial and feature sets, the other monkey
    value: 0.01
    tolerance: 0.005
  criterion: c = 0.5 (Zh + Zf), with Zh and Zf the z-scores of the hit rate and the false alarm rate for
    match presentations (Methods, same place, sign read from the PDF). It needs error trials and the
    choice made. The paper does not say which monkey has which value, nor whether rates are pooled over
    sessions or c is averaged over sessions; either assignment and either average is accepted.
    Reproduced when all four values are within tolerance under one reading. Partially reproduced when
    they are not, but every value is no farther from zero than 0.14, the largest the paper calls near
    zero.
- id: fig3c-visual-incidence-post
  statement: After training in all three tasks, 47% (286) of dorsal and 22% (87) of ventral neurons
    respond to the visual stimuli.
  source: Results, Feature and conjunction task training, Visual responses, paragraph 1; Figure 3C
  quote: After training the monkeys in all three working memory tasks, 47% (286) of dorsal and 22% (87) of
    ventral prefrontal neurons were driven by the visual stimuli (Fig. 3C)
  depends_on:
  - fig3a-visual-incidence-pre
  expected:
  - quantity: dorsal neurons with visual responses after all tasks
    value: 47
    tolerance: 4.7
    unit: '%'
  - quantity: ventral neurons with visual responses after all tasks
    value: 22
    tolerance: 2.2
    unit: '%'
  criterion: Visual responses and readings as in fig3a-visual-incidence-pre, in the spatial and feature sets
    ("This analysis evaluated responses to the spatial and feature sets", Visual responses, paragraph
    4), for monkeys EL and AD after training in all tasks, correct trials only. Reproduced when both
    percentages are within tolerance under one combination of readings; partially reproduced when
    dorsal is higher than ventral under the main readings without such a match. The counts are
    reported beside 286 and 87.
- id: fig8-stimulus-rate-post
  statement: After training in all tasks, firing rates during the stimulus are higher than before training,
    particularly in ventral prefrontal cortex.
  source: Results, Feature and conjunction task training, Visual responses, paragraph 1; Figure 8
  quote: firing rates during the stimulus presentation increased, particularly for the ventral prefrontal
    cortex (Fig. 8)
  depends_on:
  - fig3a-visual-incidence-pre
  - fig3c-visual-incidence-post
  criterion: As fig6-stimulus-rate-spatial-training, for the stage after all tasks, with the same readings
    (mean over all stimuli or best stimulus; pre-same or pre-four). The paper gives no test and no
    values. Reproduced when, under one combination, the mean first-stimulus rate is higher after
    training in both regions and both sets, and the increase in spikes/s is larger in ventral than in
    dorsal neurons for both sets; partially reproduced when it is higher in ventral neurons for both
    sets but the rest does not hold.
- id: fig8-baseline-erodes-contrast
  statement: After training in all tasks, the decrease in selectivity comes from an increase in baseline
    responses that reduces the difference between best and worst responses.
  source: Results, Feature and conjunction task training, Visual responses, paragraph 3; Figure 8
  quote: the decrease in stimulus selectivity was the result of an increase in baseline responses that
    eroded the difference between best and worst responses (Fig. 8)
  depends_on:
  - fig8-stimulus-rate-post
  criterion: Visually responsive neurons before and after training in all tasks, per region and set. The
    paper gives no test and no values. "Baseline" can be read as (a) the rate in the 1 s of fixation or
    (b) the rate for the worst stimulus during its presentation, and the eroded difference as the ratio
    (Max - Min)/(Max + Min) of the population mean rates, the paper's contrast, or as Max - Min in
    spikes/s. Pre-same or pre-four. Reproduced when, under one combination, the baseline is higher and
    the difference smaller after training in all four region and set pairs; partially reproduced for
    two or three pairs.
- id: fig9-selective-proportions-decline
  statement: Compared with the same monkeys before training, the proportions of visually responsive neurons
    selective for location, for shape and for both are lower after training in all tasks, in both
    regions.
  source: Results, Feature and conjunction task training, Visual responses, paragraph 2; Figure 9A and 9B
  quote: we saw a decline in the proportion of neurons selective for spatial and shape information compared
    to the same proportions before any training (Fig. 9). This was true for both the dorsal prefrontal
    cortex and the ventral prefrontal cortex
  depends_on:
  - spatial-incidence-pre
  - fig3c-visual-incidence-post
  criterion: Selectivity and readings as in spatial-incidence-pre and shape-incidence-no-difference-pre, a
    neuron selective for both when both ANOVAs have p < 0.05. Monkeys EL and AD at both stages (Figure
    9 legend, "Data from the same monkeys"). The text gives no test for the decline of each single
    proportion, so the direction decides. Reproduced when, under one combination, all six proportions
    (location, shape and both, in each region) are lower after training; partially reproduced for
    three to five. Figure 9 shows about 80 to 58, 38 to 24 and 33 to 17% in dorsal, and 38 to 24, 37
    to 12 and 13 to 4% in ventral cortex, reported beside the values found.
- id: spatial-incidence-post
  statement: After training in all tasks, a greater proportion of dorsal (58%) than ventral (24%) visually
    responsive neurons is spatially selective.
  source: Results, Feature and conjunction task training, Visual responses, paragraph 2; Figure 9
  quote: Still, a greater proportion of dorsal neurons than ventral neurons was spatially selective (58 to
    24%
  statistics:
  - test: chi-square test
    p: 0.005
    p_relation: "<"
  depends_on:
  - fig3c-visual-incidence-post
  expected:
  - quantity: spatially selective share of responsive dorsal neurons after all tasks
    value: 58
    tolerance: 5.8
    unit: '%'
  - quantity: spatially selective share of responsive ventral neurons after all tasks
    value: 24
    tolerance: 2.4
    unit: '%'
  criterion: As spatial-incidence-pre, with its readings, for the neurons of fig3c-visual-incidence-post.
    Reproduced when, under one combination, both percentages are within tolerance and the chi-square
    test of region by selective has p < 0.05 with dorsal higher; partially reproduced when only the
    test and its direction hold.
- id: fig9a-both-selective-dorsal-decrease
  statement: The proportion of dorsal neurons selective for both location and shape decreases significantly
    after training in all tasks.
  source: Results, Feature and conjunction task training, Visual responses, paragraph 2; Figure 9A, Both
  quote: The decrease of these integrative neurons reached statistical significance in the dorsal prefrontal
    cortex
  statistics:
  - test: chi-square test
    p: 0.05
    p_relation: "<"
  depends_on:
  - fig9-selective-proportions-decline
  criterion: Dorsal visually responsive neurons of monkeys EL and AD (Figure 9 legend), selective for both
    sets as in fig9-selective-proportions-decline, with its readings. The base is all responsive
    neurons or only those recorded with both sets. Reproduced when, under one combination, the
    chi-square test of stage by selective for both has p < 0.05 with the trained stage lower.
- id: hemisphere-control
  statement: In one monkey after training, the percentages of selective dorsal neurons are nearly the same
    in the resampled and the newly sampled hemisphere (57 and 59% for location, 21 and 28% for shape),
    and the new hemisphere has fewer spatially selective neurons than before training (82%).
  source: Results, Feature and conjunction task training, Visual responses, paragraph 2
  quote: We found virtually identical percentages of neurons that were selective for the stimuli in the
    resampled and newly sampled hemisphere (57 and 59% for spatial stimuli and 21 and 28% for feature
    stimuli, respectively). The percentage of neurons with spatial selectivity in the newly sampled
    hemisphere alone was significantly diminished
  statistics:
  - about: spatial selectivity, newly sampled hemisphere after training against the same monkey before
    test: chi-square test
    p: 0.05
    p_relation: "<"
    n: 308 dorsal neurons recorded in the newly sampled hemisphere (167 in the resampled one)
  depends_on:
  - spatial-incidence-pre
  - fig3c-visual-incidence-post
  expected:
  - quantity: spatially selective, resampled hemisphere
    value: 57
    tolerance: 5.7
    unit: '%'
  - quantity: spatially selective, newly sampled hemisphere
    value: 59
    tolerance: 5.9
    unit: '%'
  - quantity: shape selective, resampled hemisphere
    value: 21
    tolerance: 2.1
    unit: '%'
  - quantity: shape selective, newly sampled hemisphere
    value: 28
    tolerance: 2.8
    unit: '%'
  - quantity: spatially selective in this monkey before training
    value: 82
    tolerance: 8.2
    unit: '%'
  - quantity: shape selective in this monkey before training
    value: 46
    tolerance: 4.6
    unit: '%'
  criterion: Dorsal neurons of the one monkey recorded in both hemispheres after training, which the paper
    does not name (EL or AD, the two monkeys of this stage). It needs the hemisphere of each neuron.
    Selectivity and readings as in spatial-incidence-pre. The counts 167 and 308 can be all neurons
    recorded or the visually responsive ones. Reproduced when, under one combination, the six
    percentages are within tolerance and the chi-square test of the new hemisphere against the same
    monkey before training has p < 0.05 with the trained stage lower; partially reproduced when only
    the test and its direction hold.
- id: selective-proportions-multiunit-snr
  statement: The decrease after training in all tasks in the percentage of units selective for location and
    shape is also present in multiunit records and in neurons matched for signal-to-noise ratio.
  source: Results, Feature and conjunction task training, Visual responses, paragraph 2
  quote: Repeating the analysis for multiunit records and samples of neurons matched for signal-to-noise
    ratio also indicated a decrease in the percentage of units selective for locations and shapes
  depends_on:
  - fig9-selective-proportions-decline
  criterion: The controls of si-decrease-multiunit-snr (Methods, last paragraph) applied to the percentages of
    fig9-selective-proportions-decline. The paper gives no test and no values, and does not say whether
    regions were pooled; the readings are each region apart or both pooled. Reproduced when, under one
    combination, the percentages selective for location and for shape are both lower after training in
    both controls; partially reproduced when that holds in one control, or when only one control can be
    computed and it holds there.
- id: fig5c-si-decrease-post
  statement: The magnitude of spatial and of shape selectivity decreases after training in all tasks, in both
    regions.
  source: Results, Feature and conjunction task training, Visual responses, paragraph 3; Figure 5A and 5C
  quote: the magnitude of stimulus selectivity also decreased after training (Fig. 5C). This was true for both
    prefrontal subdivisions and for both types of information
  statistics:
  - about: spatial SI, main effect of training
    test: two-way ANOVA
    p: 0.005
    p_relation: "<"
  - about: shape SI, main effect of training
    test: two-way ANOVA
    p: 0.005
    p_relation: "<"
  depends_on:
  - fig5a-spatial-si-pre
  - fig5a-shape-si-pre
  - fig3c-visual-incidence-post
  criterion: SI per visually responsive neuron as in fig5a-spatial-si-pre and fig5a-shape-si-pre, with their
    readings. One two-way ANOVA per set with factors training stage and region. The paper does not name
    the second factor; region is taken from "both prefrontal subdivisions", and the ANOVA was reported
    for "spatial and feature information" apart. The sums of squares are not named; the readings are
    type II and type III, with the interaction in the model. The pretraining group is pre-four (Figure
    5A) or pre-same (as in Figure 9). Reproduced when, under one combination, the main effect of
    training has p < 0.05 for both sets and the mean SI is lower after training in both regions for
    both sets; partially reproduced when the effect holds with a lower mean for one set only, or for
    both sets without the decrease in each region. Figure 5C shows about 0.59 and 0.44 (spatial,
    dorsal and ventral) and 0.41 and 0.36 (shape).
- id: fig5c-spatial-si-region-post
  statement: After training in all tasks the mean spatial selectivity index remains higher in dorsal than in
    ventral prefrontal cortex.
  source: Results, Feature and conjunction task training, Visual responses, paragraph 3; Figure 5C, Locations
  quote: The difference in the magnitude of spatial selectivity between dorsal prefrontal cortex and ventral
    prefrontal cortex remained significant
  statistics:
  - test: t test
    p: 0.005
    p_relation: "<"
  depends_on:
  - fig3c-visual-incidence-post
  criterion: Spatial SI, t test and readings as in fig5a-spatial-si-pre, for the neurons of
    fig3c-visual-incidence-post. Reproduced when, under one combination, the t test between regions has p
    < 0.05 with dorsal higher.
- id: fig5c-shape-si-no-difference-post
  statement: After training in all tasks the shape selectivity index no longer differs significantly between
    dorsal and ventral prefrontal cortex.
  source: Results, Feature and conjunction task training, Visual responses, paragraph 3; Figure 5C, Features
  quote: the decrease in shape selectivity in dorsal prefrontal cortex after training rendered the difference
    between dorsal and ventral areas nonsignificant
  statistics:
  - test: t test
    p: 0.05
    p_relation: ">"
  depends_on:
  - fig3c-visual-incidence-post
  criterion: A claim of absence, judged on the paper's t test between regions at 0.05, on the shape SI of
    visually responsive neurons after all tasks, under the main readings alone (resp-any, stable-cut,
    base-either, Student). Reproduced when p >= 0.05, not reproduced when p < 0.05. The size of the
    difference and the other readings are reported and do not decide. The text blames the decrease in
    dorsal cortex here and in ventral cortex in the paragraph on Figure 10; which region changed more is
    reported.
- id: fig10a-conjunction-spatial-contrast
  statement: The spatial contrast ratio for the two locations of the conjunction set is higher in dorsal than
    in ventral prefrontal cortex, and does not depend on whether they are tested in the spatial or the
    conjunction task.
  source: Results, Feature and conjunction task training, Visual responses, paragraph 4; Figure 10A
  quote: confirmed a significant effect of region ... but no significant effect of task and no significant
    interaction
  statistics:
  - about: main effect of region
    test: two-way ANOVA
    p: 1.0e-5
    p_relation: "<"
  depends_on:
  - fig3c-visual-incidence-post
  criterion: Monkeys EL and AD after all tasks, neurons recorded with the spatial and a conjunction set. The
    ratio (Max - Min)/(Max + Min) of the mean first-stimulus rates at the best and worst of the two cue
    locations of the conjunction set, and the same ratio at the same two locations in the spatial set
    (Results, same paragraph). Two-way ANOVA with factors region and task, with interaction. Open are
    the neurons (visually responsive in the spatial and feature sets, the paper's population for
    selectivity, as main; or all neurons recorded with both sets), and whether best and worst are fixed
    by the conjunction set (main, "for the best and worst spatial location tested in the conjunction
    task"), which lets the spatial ratio be negative, or found anew in each set. The two features of the
    set are averaged. The ANOVA is an ordinary one without repeated measures (main, none are mentioned),
    or with neuron as a repeated factor. The two parts that are absences (task, interaction) are judged
    on the main readings. Reproduced when under them region has p < 0.05 with dorsal higher and both
    task and interaction have p >= 0.05; partially reproduced when only the region effect holds.
- id: fig10b-conjunction-shape-contrast
  statement: The shape contrast ratio for the features of the conjunction set does not differ between regions
    after training, and is lower in the conjunction task than in the feature task.
  source: Results, Feature and conjunction task training, Visual responses, paragraph 5; Figure 10B
  quote: Analysis of responses from the conjunction task in the same fashion confirmed this finding (Fig.
    10B). A further decrease in the average selectivity index for features was observed in the
    conjunction task compared to the feature task
  depends_on:
  - fig10a-conjunction-spatial-contrast
  criterion: As fig10a-conjunction-spatial-contrast ("in the same fashion"), with the two shapes of the
    conjunction set, the feature set in place of the spatial set, the two locations averaged, and the
    same main readings. Two-way ANOVA with factors region and task. No p value is printed; the
    threshold is the paper's 0.05. Reproduced when the region effect has p >= 0.05 (the absence, "no
    significant difference in terms of shape selectivity between areas") and the mean ratio over all
    neurons is lower in the conjunction than in the feature task; partially reproduced when one of the
    two holds. The p value of the task effect is reported, since the paper does not say that the
    decrease was tested.
- id: delay-incidence-post
  statement: In the same animals, neurons with delay period activity become more frequent after training in
    all tasks, from 23 to 41% in dorsal and from 13 to 32% in ventral prefrontal cortex.
  source: Results, Feature and conjunction task training, Delay responses, paragraph 1; Figure 3C
  quote: 'we found a significant increase of neurons with delay period activity across the prefrontal cortex
    (comparing the same animals before any training and after training in all tasks): 23 versus 41% in the
    dorsal prefrontal cortex and 13 versus 32% in the ventral prefrontal cortex. The increase was
    significant for both areas'
  statistics:
  - about: dorsal, before against after training in all tasks
    test: chi-square test
    p: 0.005
    p_relation: "<"
  - about: ventral, before against after training in all tasks
    test: chi-square test
    p: 0.005
    p_relation: "<"
  depends_on:
  - fig3a-delay-incidence-pre
  expected:
  - quantity: dorsal neurons with delay responses before training, monkeys EL and AD
    value: 23
    tolerance: 2.3
    unit: '%'
  - quantity: dorsal neurons with delay responses after all tasks
    value: 41
    tolerance: 4.1
    unit: '%'
  - quantity: ventral neurons with delay responses before training, monkeys EL and AD
    value: 13
    tolerance: 1.3
    unit: '%'
  - quantity: ventral neurons with delay responses after all tasks
    value: 32
    tolerance: 3.2
    unit: '%'
  criterion: Delay responses and readings as in fig3a-delay-incidence-pre, monkeys EL and AD at both stages
    (stated in the sentence). Reproduced when, under one combination, the four percentages are within
    tolerance and the chi-square test of stage by responsive has p < 0.05 with the trained stage higher
    in both regions; partially reproduced when the tests and directions hold without such a match, or
    hold in one region only.
- id: fig8-delay-rate-post
  statement: Firing rate in the delay period is higher after training in all tasks, particularly in ventral
    prefrontal cortex.
  source: Results, Feature and conjunction task training, Delay responses, paragraph 1; Figure 8
  quote: Firing rate in the delay period also increased, particularly in the ventral prefrontal cortex (Fig.
    8)
  depends_on:
  - fig3a-visual-incidence-pre
  - fig3c-visual-incidence-post
  criterion: Visually responsive neurons (Figure 8 legend), mean rate in the 1.5 s of the first delay, not
    baseline corrected (Figure 8 shows raw rates), per region and set. Open are the best stimulus or all
    stimuli, pre-same or pre-four, and the readings of fig3a-visual-incidence-pre. No test and no values
    are given. Reproduced when, under one combination, the mean is higher after training in both regions
    and both sets, and the increase in spikes/s is larger in ventral than in dorsal neurons for both
    sets; partially reproduced when all four increase but the ventral increase is not the larger for
    both sets.
- id: delay-spatial-selectivity-post
  statement: After training in all tasks, neurons with delay activity are more often spatially selective in
    the delay in dorsal (44%) than in ventral (11%) prefrontal cortex, and have a higher mean spatial
    index (0.45 against 0.32).
  source: Results, Feature and conjunction task training, Delay responses, paragraph 2
  quote: We observed a higher percentage of dorsal (44%) than ventral prefrontal neurons (11%) with spatial
    selectivity in the delay period and a greater magnitude of spatial selectivity among neurons with
    delay period activity
  statistics:
  - about: mean spatial SI in the delay, dorsal against ventral
    test: t test
    p: 0.05
    p_relation: "<"
  depends_on:
  - delay-incidence-post
  expected:
  - quantity: dorsal neurons spatially selective in the delay after all tasks
    value: 44
    tolerance: 4.4
    unit: '%'
  - quantity: ventral neurons spatially selective in the delay after all tasks
    value: 11
    tolerance: 1.1
    unit: '%'
  - quantity: mean spatial SI in the delay, dorsal, after all tasks
    value: 0.45
    tolerance: 0.045
  - quantity: mean spatial SI in the delay, ventral, after all tasks
    value: 0.32
    tolerance: 0.032
  criterion: As delay-spatial-incidence-pre and delay-spatial-si-pre, with their readings, after training in
    all tasks. Reproduced when, under one combination, the four values are within tolerance and the t
    test on the SI has p < 0.05 with dorsal higher; partially reproduced when the t test holds and the
    dorsal percentage is higher, without such a match.
- id: delay-shape-incidence-post
  statement: After training in all tasks, comparable percentages of dorsal (17%) and ventral (10%) neurons are
    selective for shape in the delay.
  source: Results, Feature and conjunction task training, Delay responses, paragraph 2
  quote: Comparable percentages of neurons in the two areas were selective for shapes (17 vs 10%)
  depends_on:
  - delay-incidence-post
  expected:
  - quantity: dorsal neurons shape selective in the delay after all tasks
    value: 17
    tolerance: 1.7
    unit: '%'
  - quantity: ventral neurons shape selective in the delay after all tasks
    value: 10
    tolerance: 1
    unit: '%'
  criterion: As delay-shape-incidence-pre, with its readings, after training in all tasks. "Comparable" is
    given no test, so the two values decide. Reproduced when both percentages are within tolerance under
    one combination of readings. Partially reproduced when no combination matches both and, under the
    main readings, a chi-square test of region by selective, the paper's test for percentages, has p >=
    0.05. That p value is reported in any case.
- id: delay-both-selective-pre-post
  statement: The percentage of neurons selective for both location and shape in the delay is the same before
    and after training in all tasks (7 and 7%, both regions pooled).
  source: Results, Feature and conjunction task training, Delay responses, paragraph 2
  quote: In terms of neurons selective for both locations and shapes, we saw no difference compared to the
    pretraining stage (7% pre, 7% post, pooled from both prefrontal subdivisions)
  depends_on:
  - delay-incidence-post
  expected:
  - quantity: neurons selective for both in the delay before training
    value: 7
    tolerance: 0.7
    unit: '%'
  - quantity: neurons selective for both in the delay after all tasks
    value: 7
    tolerance: 0.7
    unit: '%'
  criterion: Dorsal and ventral neurons with delay activity pooled, with both first-delay ANOVAs (nine
    locations, eight shapes) at p < 0.05. A claim of absence for which no test is named; the chi-square
    test at 0.05, the paper's test for percentages, is taken. It is judged on the main readings, with
    pre-same as main because the paragraph before compares "the same animals". Reproduced when the
    chi-square test of stage has p >= 0.05 and both percentages are within tolerance; partially
    reproduced when p >= 0.05 but the percentages do not match; not reproduced when p < 0.05. The other
    readings, pre-four among them, are shown.
- id: principal-superior-incidence-pre
  statement: Before training, the principal sulcus and superior-lateral parts of dorsal prefrontal cortex have
    similar percentages of responsive (39 and 33%), spatially selective (72 and 65%) and shape-selective
    (38 and 29%) neurons.
  source: Results, Specialization within the dorsal prefrontal cortex, paragraph 2
  quote: Before training, functional properties of the two regions were virtually identical. Similar
    percentages of neurons were activated by stimulus presentation in the principal sulcus ... (39 and 33%
    respectively, vs 9% for the ventral prefrontal cortex). Also, similar percentages of neurons were
    selective for spatial locations
  depends_on:
  - fig3a-visual-incidence-pre
  - spatial-incidence-pre
  expected:
  - quantity: responsive, principal sulcus
    value: 39
    tolerance: 3.9
    unit: '%'
  - quantity: responsive, superior-lateral
    value: 33
    tolerance: 3.3
    unit: '%'
  - quantity: spatially selective, principal sulcus
    value: 72
    tolerance: 7.2
    unit: '%'
  - quantity: spatially selective, superior-lateral
    value: 65
    tolerance: 6.5
    unit: '%'
  - quantity: shape selective, principal sulcus
    value: 38
    tolerance: 3.8
    unit: '%'
  - quantity: shape selective, superior-lateral
    value: 29
    tolerance: 2.9
    unit: '%'
  criterion: The 500 principal sulcus and 276 superior-lateral neurons before training (three monkeys). It
    needs the part of dorsal cortex each neuron came from; the paper puts the principal sulcus zone
    within 2 mm of its center (Methods, Anatomical localization). Whether the zone behind the sulcus
    counts with it is not said; since 500 and 276 add up to the implied 776 dorsal neurons, it is in one
    of the two, and with the principal sulcus is the main reading, "the extension of this zone" (Methods).
    Responses, selectivity and readings as in the claims this one depends on. "Similar" is given no test,
    so the values decide. Reproduced when the six percentages are within tolerance under one combination
    of readings; partially reproduced for three to five. Chi-square tests are reported and do not decide.
- id: principal-superior-si-pre
  statement: Before training, the spatial selectivity index is higher in the principal sulcus (0.66) than in the
    superior-lateral part (0.59) and ventral cortex (0.55), and the shape index is lowest in the
    superior-lateral part (0.35, against 0.44 and 0.49).
  source: Results, Specialization within the dorsal prefrontal cortex, paragraph 2
  quote: The principal sulcus region exhibited a higher magnitude of spatial selectivity than the superior
    lateral prefrontal cortex (0.66 and 0.59 vs 0.55 for the ventral prefrontal cortex),whereas shape
    selectivity was lowest for the superior-lateral cortex (0.44 and 0.35 vs 0.49 for the ventral
    prefrontal cortex)
  depends_on:
  - principal-superior-incidence-pre
  - fig5a-spatial-si-pre
  - fig5a-shape-si-pre
  expected:
  - quantity: mean spatial SI, principal sulcus
    value: 0.66
    tolerance: 0.066
  - quantity: mean spatial SI, superior-lateral
    value: 0.59
    tolerance: 0.059
  - quantity: mean spatial SI, ventral
    value: 0.55
    tolerance: 0.055
  - quantity: mean shape SI, principal sulcus
    value: 0.44
    tolerance: 0.044
  - quantity: mean shape SI, superior-lateral
    value: 0.35
    tolerance: 0.035
  - quantity: mean shape SI, ventral
    value: 0.49
    tolerance: 0.049
  criterion: SI and readings as in fig5a-spatial-si-pre and fig5a-shape-si-pre, with the parts of dorsal cortex
    of principal-superior-incidence-pre. Reproduced when, under one combination, the six means are within
    tolerance and in the paper's order (spatial, principal sulcus above superior-lateral; shape,
    superior-lateral below the other two); partially reproduced when the order holds without such a match.
    The paper gives no test.
- id: fig11-rate-principal-superior-post
  statement: The increase in firing rate after training is found in the principal sulcus region, while the
    average firing rate of superior-lateral neurons is essentially unchanged.
  source: Results, Specialization within the dorsal prefrontal cortex, paragraph 3; Figure 11
  quote: We found that the increase in firing rate and decrease in stimulus selectivity that we reported for the
    dorsal prefrontal cortex as a whole was localized in the principal sulcus region. The average firing
    rate of superior-lateral neurons remained essentially unchanged
  depends_on:
  - principal-superior-incidence-pre
  criterion: Visually responsive neurons before training and after either kind of training, the two trained
    stages pooled (Figure 11 legend, "after training in either of the working memory tasks"; 700
    principal sulcus and 146 superior-lateral neurons). The paper gives no test, no values and no epoch.
    The readings for the epoch are (a) the first stimulus, (b) the first delay and (c) fixation, first
    stimulus and first delay together, as drawn in Figure 11. The readings for the stimuli are the best
    stimulus or all, and for the pretraining group the three monkeys of the paragraph before, or only
    those also recorded after training. Reproduced when, under one combination, for both sets, the mean
    rate rises in the principal sulcus region and its change is larger than the absolute change in the
    superior-lateral part; partially reproduced for one set only. As the superior-lateral half is an
    absence without a test, its change and a two-sided t test, the paper's test for rates, are reported
    beside it.
- id: superior-lateral-selectivity-unchanged
  statement: Selectivity does not decline after training among superior-lateral neurons (mean index 0.59 before
    and 0.62 after for location, 0.34 and 0.41 for shape), while it does in the principal sulcus region.
  source: Results, Specialization within the dorsal prefrontal cortex, paragraph 3
  quote: We also saw no decline in either spatial or shape selectivity among superior-lateral neurons
  depends_on:
  - principal-superior-si-pre
  - fig11-rate-principal-superior-post
  expected:
  - quantity: mean spatial SI, superior-lateral, before training
    value: 0.59
    tolerance: 0.059
  - quantity: mean spatial SI, superior-lateral, after training
    value: 0.62
    tolerance: 0.062
  - quantity: mean shape SI, superior-lateral, before training
    value: 0.34
    tolerance: 0.034
  - quantity: mean shape SI, superior-lateral, after training
    value: 0.41
    tolerance: 0.041
  criterion: SI as in principal-superior-si-pre, stages as in fig11-rate-principal-superior-post. No test is
    named for the absence of a decline; the t test at 0.05, the paper's test for the SI, is taken, under
    the main readings. Reproduced when, in the superior-lateral part, neither index is lower after
    training with p < 0.05, the mean of both indices is lower after training in the principal sulcus
    region, and the four means are within tolerance under one combination of readings; partially
    reproduced when the first of these holds but not all the rest; not reproduced when either index
    declines with p < 0.05. The paper prints the shape value before training as 0.34 here and 0.35 one
    paragraph earlier.
EOF
python tools/claims_check.py claims/meyer-2011.yaml paper/10.1523-jneurosci.6798-10.2011.txt
grep -niE '\brather\b|—' claims/meyer-2011.yaml
python - <<'E'
import yaml
d=yaml.safe_load(open('claims/meyer-2011.yaml'))['claims']; ids=[c['id'] for c in d]
print(len(ids),len(set(ids)),[ (c['id'],x) for i,c in enumerate(d) for x in c.get('depends_on',[]) if x not in ids])
for k in('quote','statistics','criterion','expected'): print(k,sum(k in c for c in d))
E
git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
p='claims/meyer-2011.yaml'; s=open(p).read()
for a,b in (("spatial selectivity. For these, we relied","spatial selectivity. For ... these, we relied"),
 ("decrease in shape selectivity in dorsal prefrontal cortex after training rendered","decrease in shape selectivity in dorsal prefrontal ... cortex after training rendered")):
    assert s.count(a)==1; s=s.replace(a,b)
open(p,'w').write(s)
E
python tools/claims_check.py claims/meyer-2011.yaml paper/10.1523-jneurosci.6798-10.2011.txt
grep -n "effect of region" paper/10*.txt | cat -A | cut -c1-120; ls -la scripts | head -4
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
p='claims/meyer-2011.yaml'; s=open(p).read()
a="# were Figures 2 to 11. Quotes avoid the lost signs."
assert s.count(a)==1
s=s.replace(a,a+" The checker does not find the p < 10^-5 of\n# Figure 10A, whose exponent sign is lost in the text; it was confirmed on PDF page 8.")
open(p,'w').write(s)
E
python tools/claims_check.py claims/meyer-2011.yaml paper/10.1523-jneurosci.6798-10.2011.txt; sed -n 8,16p claims/meyer-2011.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/meyer-2011.yaml` with 50 claims, and it fits the schema. Every quote matches the text word for word. The checker still exits with one problem: it can't find p < 10⁻⁵ (Figure 10A) because the text extraction lost the exponent's minus sign. I confirmed that value on PDF page 8 and noted it in the file.

**Text read:** the version of record in full, including the Methods. The paper cites no supplement and links no code. The extracted text loses signs such as <, >, = and minus, so I read those and the figures from PDF pages 3 to 9. I used the data set's description only to see which experiments it should hold, and did not look at the data.

| Claims | Count |
|---|---|
| Total | 50 |
| With quotes | 50 |
| With statistics | 23 |
| With expected values | 29 |
| With criteria | 50 |

**Details the paper leaves open, with the readings named (main reading first):**
- **Responsiveness test:** each stimulus tested separately, all trials of a set pooled, or the best stimulus only.
- **Unstable recordings:** cut to a stable run of trials, or all correct trials kept. The paper gives no rule for the cut.
- **Neurons counted:** those recorded with either stimulus set, or only those recorded with both.
- **Base for selectivity:** neurons responsive to either set, or to the set in question.
- **Pretraining comparison group:** the same monkeys or all four. The main reading is the same monkeys, and individual claims say where the paper points to one or the other.
- **Test variants:** Student or Welch t test, and chi-square without or with continuity correction.
- **Single claims:** these cover the stimuli and epoch averaged for firing rates, what the 25% and 31% index differences are relative to, the Figure 10 ANOVA design, and how performance and response bias are averaged.

**Missing from the paper:**
- **Response latency:** no definition, test or values are given, so that claim can't be judged by the paper's method.
- **Values shown only in figures:** several means, such as the dorsal selectivity index before training, are not printed. I give approximate figure readings in the criteria, not as expected values.
- **Unnamed subjects and neurons:** the paper does not name the fourth monkey, the one trained on the delayed response variant, the one recorded in both hemispheres, or the example neuron in Figure 4.

**Inconsistencies in the paper, noted in the file:**
- **Two chi-square p values don't follow from the printed percentages and counts:**
  - Delay spatial selectivity before training is printed as p < 10⁻²⁰; the numbers give about 10⁻¹⁰.
  - The drop from 70 to 47% is printed as p = 0.05; the numbers give about 0.0006.
- **Shape index before training:** it is cited to the wrong figure panels.
- **Superior-lateral shape index:** it is printed as both 0.35 and 0.34.
- **Figure 10A:** the legend and axis labels give the two tasks in opposite order.

## End of run

33 turns, 5 minutes, $2.00 at API prices, result: success.
