# speed-2020 · claims · run 51895660264

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -40; wc paper/*; cat tools/claims_check.py | head -80
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml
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
[... 301 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md; awk '/^#+ .*Reader/{f=1;print;next} /^## /{f=0} f' docs/protocol.md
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
ls -la paper claims | head -40; wc paper/*.txt; head -c 1500 paper/*.txt; cat tools/claims_check.py | head -120; ls . schema* 2>/dev/null
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 1,75p paper/*.txt | cut -c1-30000 | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat paper/*.txt | tail -c +29000 | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat paper/*.txt | tail -c +58000; ls -la paper
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; grep -rl "12568577\|speed-2020" papers queue targets summaries questions docs 2>/dev/null | head; tail -40 claims/bakker-2025.yaml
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
[... 378 more lines not kept]
```

**Agent**

The supplement isn't under `paper/`. I'll check what the registry records about it and how earlier runs handled the same gap before deciding whether to stop.

**Agent calls Bash**

```bash
cat papers/datasets/speed-2020.yaml papers/match/figshare-12568577.yaml; grep -n -B3 -A12 "speed-2020" papers/manifest.yaml papers/keys.yaml; grep -n -A25 '12568577' targets/figshare.json | cut -c1-3000 | head -60
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1038/s41467-020-14355-4
title: Spatial attention enhances network, cellular and subthreshold responses in mouse visual cortex
datasets:
- archive: figshare
  id: '12568577'
  relation: primary
# Whether each paper Figshare:12568577 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: figshare
  id: '12568577'
date: '2026-12-26'
papers:
- doi: 10.1038/s41467-020-14355-4
  relation: given
  checks:
    text: true
    title_in_text: true
[... 57 more lines not kept]
```

**Agent calls Bash**

```bash
grep -il "supplement[a-z ]*\(is\|was\|were\)\? *\(not\|missing\|unavailable\)" claims/*.yaml | wc -l; grep -ihE "^#.*supplement" claims/*.yaml | grep -iE "not (under|in|supplied|available|read|held|part|provided|present)|missing|without" | head -40; grep -n -i "supplement" docs/*.md .github/workflows/papers.yml tools/*.py | head -60
```

```
72
# Movies. The supplementary figures and movies were not supplied; their legends were read. S1 Data
# supplements 1 to 3; Figure 2, figure supplement 1; Figure 6, figure supplement 1) are not in
# ST6). The version of record was not read. The text cross-references its supplementary tables
# STAR Methods. No PDF was supplied. Missing: the supplement. Document S1 (Figures S1 to S7 and
# Scala) and the supplementary panels were not read, so features of Figure 4G that the text does not
# only supplementary file is the transparent reporting form, which was not read. The paper links no
# Not supplied and not read: the Supplementary Information (SI Data 1 and 2, the one-page summaries
# garbles. Supplementary Videos 1 and 2 (illustrations of the model) were not supplied; no claim
# the reading. The supplement PDF page could not be rendered in this run. Movie S1 was not read.
# Missing. The supplement (Supplementary Tables ST1 to ST8, Supplementary Figures S1 to S11) is
# data), and Figure 2, figure supplement 1, which describes the range of dynamics without a finding
# The supplement (Document S1, Figures S1 to S7 and their legends) is not in the text, and no PDF
# were not seen; panels are described from their legends and the Results. Missing: Supplementary
# Supplementary Figures 3 to 5; purified protein, Supplementary Table 2) are not in the data set;
# everything below is read from the text and legends. Not in the text: the Supplemental Information
# Not read: the supplementary material (Figs S1 to S3), which is cited but not supplied. The main
# Not supplied: the online supplement (Supplementary Figs. 1 to 6, Supplementary Videos 1 to 3).
# blocked as data missing), on the supplementary tables (data: elsewhere), or on Chen et al.
# supplemental PDF (NIHMS2025370-supplement-1.pdf, legends of Figures S1 to S7). Not in the
[... 55 more lines not kept]
```

**Agent**

Precedent is to proceed when the main text and Methods stand on their own, and to name the missing supplement. The supplement is public, so I'll first try to get it from the publisher or Europe PMC.

**Agent calls Bash**

```bash
cd "$TMPDIR" && mkdir -p supp && cd supp && for u in "https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-020-14355-4/MediaObjects/41467_2020_14355_MOESM1_ESM.pdf" "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6981183/supplementaryFiles"; do echo "$u"; curl -sSL -m 90 -o "f$((++i))" -w "%{http_code} %{content_type} %{size_download}\n" "$u"; done; file *; which pdftotext pdftoppm; python -c "import fitz" ; python -c "import pypdf"
```

```
Exit code 1
https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-020-14355-4/MediaObjects/41467_2020_14355_MOESM1_ESM.pdf
503 text/html; charset=utf-8 8739
https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6981183/supplementaryFiles
curl: (28) Operation timed out after 90000 milliseconds with 1210844 bytes received
200 application/zip 1210844
f1: HTML document, ASCII text, with very long lines (6192)
f2: Zip archive data, at least v2.0 to extract, compression method=deflate
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import fitz
ModuleNotFoundError: No module named 'fitz'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pypdf
ModuleNotFoundError: No module named 'pypdf'
```

**Agent**

Europe PMC works but is slow, and the publisher returned a 503. I'll try the other public copies in parallel with short timeouts, and check what can read a PDF here.

**Agent calls Bash**

```bash
cd "$TMPDIR/supp"
S="https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-020-14355-4/MediaObjects/41467_2020_14355_MOESM1_ESM.pdf"
curl -sSL -m 50 -o s1.pdf -w "springer %{http_code} %{content_type} %{size_download}\n" "$S" &
curl -sSL -m 50 -o oa.xml -w "oa %{http_code} %{size_download}\n" "https://www.ncbi.nlm.nih.gov/pmc/utils/oa/oa.fcgi?id=PMC6981183" &
curl -sSL -m 50 -o s3.pdf -w "s3 %{http_code} %{content_type} %{size_download}\n" "https://pmc-oa-opendata.s3.amazonaws.com/?list-type=2&prefix=PMC6981183" &
curl -sSL -m 50 -o epmc.zip -w "epmc %{http_code} %{size_download} %{speed_download}\n" "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6981183/supplementaryFiles" &
wait
file *; head -c 900 oa.xml; echo; head -c 2500 s3.pdf; echo
unzip -l epmc.zip 2>&1 | tail -30
which pdftotext mutool gs qpdf node; python -c "import pdfplumber" 2>&1 | tail -1; ls node_modules | grep -i pdf
```

Result: the fetched text is not kept.

**Agent**

The PMC open-data bucket holds the article's own files.

**Agent calls Bash**

```bash
cd "$TMPDIR/supp"
grep -o '<Key>[^<]*' s3.pdf | sed 's/<Key>//'
for k in $(grep -o '<Key>[^<]*' s3.pdf | sed 's/<Key>//' | grep -E 'ESM|Fig[1-7]'); do curl -sS -m 50 -O "https://pmc-oa-opendata.s3.amazonaws.com/$k" & done; wait; ls -la; file *ESM*
python -m venv v >/dev/null 2>&1; timeout 60 v/bin/pip install -q pymupdf 2>&1 | tail -2; v/bin/python -I -c "import fitz;print(fitz.__doc__)"
```

Result: the fetched text is not kept.

**Agent**

The supplement is in hand.

**Agent calls Bash**

```bash
cd "$TMPDIR/supp"; cat > ../x.py <<'E'
import sys,pymupdf
for p in sys.argv[1:]:
    d=pymupdf.open(p); open(p+'.txt','w').write("\n".join(f"[page {i+1}]\n"+q.get_text() for i,q in enumerate(d))); print(p,len(d))
E
v/bin/python -I ../x.py *ESM.pdf; wc *.txt; cat *MOESM1*.txt
```

```
41467_2020_14355_MOESM1_ESM.pdf 12
41467_2020_14355_MOESM2_ESM.pdf 12
41467_2020_14355_MOESM3_ESM.pdf 2
  219  1428  9468 41467_2020_14355_MOESM1_ESM.pdf.txt
  420  4381 28479 41467_2020_14355_MOESM2_ESM.pdf.txt
   52   507  3500 41467_2020_14355_MOESM3_ESM.pdf.txt
  691  6316 41447 total
[page 1]
Spatial attention enhances network, cellular and subthreshold 
responses in mouse visual cortex  
Speed et al. 
 
Supplementary Figures 1-11 
 
 
 
 
 
 
 
[... 207 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/supp"; cat *MOESM3*.txt | head -c 9000; echo; echo =====PEER; grep -n -iE "noise corr|trial 1|trials 1|first trial|bootstrap|median|outlier|sign test|baseline|peak|criterion|consecutive|smooth|normaliz|per neuron|sample size| n =" *MOESM2*.txt | cut -c1-260 | head -120
```

```
[page 1]
1
nature research | reporting summary
October 2018
Corresponding author(s):
Last updated by author(s):
Reporting Summary
Nature Research wishes to improve the reproducibility of the work that we publish. This form provides structure for consistency and transparency
in reporting. For further information on Nature Research policies, seeAuthors & Referees and theEditorial Policy Checklist .
Statistics
For all statistical analyses, confirm that the following items are present in the figure legend, table legend, main text, or Methods section.
n/a
Confirmed
The exact sample size (n) for each experimental group/condition, given as a discrete number and unit of measurement
A statement on whether measurements were taken from distinct samples or whether the same sample was measured repeatedly
The statistical test(s) used AND whether they are one- or two-sided
Only common tests should be described solely by name; describe more complex techniques in the Methods section.
A description of all covariates tested
A description of any assumptions or corrections, such as tests of normality and adjustment for multiple comparisons
A full description of the statistical parameters including central tendency (e.g. means) or other basic estimates (e.g. regression coefficient)
[... 38 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/41467_2020_14355_Fig1_HTML.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/41467_2020_14355_Fig3_HTML.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/41467_2020_14355_Fig7_HTML.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/41467_2020_14355_Fig4_HTML.jpg"
}
```

Result: no output.

**Agent**

Read. The peer review file may settle some method details, so I'll read it along with the remaining two figures.

**Agent calls Bash**

```bash
cd "$TMPDIR/supp"; cat *MOESM2*.txt | grep -v '^\s*$' | tr '\n' ' ' | fold -s -w 400
```

```
[page 1] Editorial Note: This manuscript has been previously reviewed at another journal that is not operating a  transparent peer review scheme. This document only contains reviewer comments and rebuttal letters for  versions considered at Nature Communications.  Reviewers' Comments:  Reviewer #1:  Remarks to the Author:  The authors have addressed many of the issues I previously raised. The new 
plots of false alarm rates  and sensitivity improve the presentation substantially. I strongly recommend adding the first R1 figure  (R1-5) to the manuscript, ideally in the main text. These data on behavior across contrasts greatly  improves the characterization of what the animals are doing, and will be valuable to readers.  One point deserves further discussion. In R1-8, the authors say that 
stimulus-evoked activity  continues after the stimulus is extinguished. The more critical point is that the spatially selective  activity _enhancement_ appears to continue after the stimulus is extinguished. This is a difference  from primate studies of spatial attention which often report a change in gain, that is, a change in the  stimulus-evoked spike rate response. And the issue is important 
given how the authors compare  mouse and primate models of attention. While the data shown makes it a little hard for me to judge  how strong the effect is, this topic should be addressed in the text, and presenting a panel of data in  the text/supp info might also be useful.  Reviewer #2:  Remarks to the Author:  The authors improved some aspects of this manuscript. Specifically, careful 
rewording of the task is an  improvement as is inclusion of more detailed information about the task and probe stimuli.  Unfortunately, the major concerns raised by multiple reviewers were not adequately addressed in this  revision.  The first major concern, raised by all three reviewers, was that this work is largely replication of prior  studies with minimal new insight. The only findings that 
have no
[... 67 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/41467_2020_14355_Fig2_HTML.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/41467_2020_14355_Fig5_HTML.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/41467_2020_14355_Fig6_HTML.jpg"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > claims/speed-2020.yaml <<'E'
# Claims for Speed, Del Rosario, Mikail & Haider (2020), "Spatial attention enhances network,
# cellular and subthreshold responses in mouse visual cortex", Nature Communications,
# doi:10.1038/s41467-020-14355-4. Tested on FIGSHARE:12568577.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md.
#
# Text read. The version of record (PubMed Central, PMC6981183) as supplied under paper/: main
# text, legends and Methods. The supplement was not under paper/. It was fetched on 2026-12-26 from
# the PMC open-access bucket (pmc-oa-opendata, PMC6981183.1): Supplementary Information
# (41467_2020_14355_MOESM1_ESM.pdf, Supplementary Figures 1 to 11 with legends; the legends were
# read, the panels were not viewed), the peer review file (MOESM2) and the reporting summary
# (MOESM3). Main Figures 1 to 7 were viewed as images from the same place. Every quote is from the
# main text. The p-values of Supplementary Figures 3 and 5 (0.16, 0.12, 0.31) are printed only in
# the supplement, so the checker finds them only when the supplement's text is given to it as well.
#
# Code. The paper links none: data and code are "available from the corresponding author upon
# reasonable request". The archive describes FIGSHARE:12568577 as the data and code that replicate
# each main text figure. That code is among the dataset's files, which a reader may not open, so it
# was not read. It is the paper's own analysis code: where a criterion below names a detail as open
# and that code fixes it, the code selects among the readings. The paper also refers to its prior
# study (Speed et al. 2019, Cell Reports, reference 12) for spike sorting, pupil analysis and noise
# correlations; that paper was not read.
#
# Data the paper used.
# - Task: head-fixed, stationary mice lick to report a Gabor grating at one of two places, binocular
#   (central 25 degrees either side of the vertical meridian) or monocular (60 to 90 degrees), in
#   alternating blocks of 10 to 25 (about 25) trials at one place. Contrasts 2 to 75% binocular, 7
#   to 90% monocular, combined within a location for the main figures; 20% of trials are blanks (0%
#   contrast). Reward at the first lick in the stimulus window (1 to 1.5 s). A hit is a lick in the
#   window, a miss is no lick or a late lick, a false alarm is a lick on a blank trial.
# - Probes: task-irrelevant vertical bars, 10 degrees wide, 5% contrast from grey, black or white,
#   0.1 s long at 0.3 s intervals, one at a time at one of 16 places, in the intertrial interval.
#   Responses to the three central probes of the receptive field (RF), center and one either side,
#   are combined. Recordings are in monocular V1, so monocular blocks are "detect inside RF" and
#   binocular blocks are "detect outside RF".
# - Recordings: 32-site silicon probes, 21 sessions in 15 male C57BL6J mice during the task; 67 fast
#   spiking (FS, spike width below 0.57 ms) and 225 regular spiking (RS) neurons. Outside the task, 7
#   sessions in 4 mice, 39 FS and 81 RS neurons. Whole-cell recordings of 5 L2/3 neurons in the task.
#   Pupil video at 30 Hz in a subset. Neural analysis uses correct detection trials only.
# - Behavior by contrast, 3 mice, 58 sessions, over 18,000 trials. Optogenetic inactivation of
#   monocular V1, 2 PV-cre x Ai32 mice, 10 days, 1575 trials.
#
# Rules shared by the criteria.
# - Tests: Wilcoxon rank-sum for unpaired and signed-rank for paired data unless another is named
#   (Methods, Data analysis and statistics). The legends mark p < 0.05 as significant, and that
#   threshold is used. The paper does not say whether tests are one-sided or two-sided; two-sided, the
#   default of MATLAB's ranksum and signrank, is the standard choice.
# - Tolerances: the paper's printed s.e.m. where there is one, otherwise 10% of the value. Exceptions
#   are explained in the claim.
# - Where a claim has expected values and a test, it is reproduced when, under one reading, all values
#   are within tolerance and the test agrees; partially reproduced when the test agrees and the
#   direction is right but a value is outside tolerance; not reproduced otherwise.
#
# Details the paper leaves open, named again in the claims they touch.
# - Trial number within a block. The readings are (a) the position among all stimulus trials of the
#   block, and (b) the position among correct detection trials ("first to fifth correct detection
#   trials", Results, Behavioral improvement is not due to arousal or motivation). For hit, miss and
#   false alarm rates only (a) is possible.
# - "First to fifth" trials in the text against Trials(1-3) and Trials(4-6) in the legends. The
#   legends' groups, which name the groups tested, are the main reading; trial 1 against trial 5 is
#   the second.
# - The number taken as the LFP response. The readings are (a) the peak negativity of the early
#   response (the bracket in Fig. 1j is on the early trough), and (b) the mean LFP from 0.075 to
#   0.15 s after onset (the window of Supplementary Fig. 4c).
# - The length of the pre-stimulus baseline subtracted from the LFP. No reading is given; the
#   pre-stimulus stretch the figure shows is the standard choice.
# - The sample of each rank-sum test (blocks, sessions, neurons or trials), which most legends omit.
schema_version: 2
dataset:
  archive: figshare
  id: "12568577"
  doi: 10.35092/yhjc.12568577.v1
paper: doi:10.1038/s41467-020-14355-4
claims:
- id: fig1b-dprime-increases-with-contrast
  statement: Monocular detection sensitivity (d') increases with stimulus contrast.
  source: Figure 1b; Supplementary Figure 1a and 1b
  quote: Monocular detection sensitivity (d’) increases as a function of contrast ( n = 3 mice, 58
    behavioral sessions, >18,000 trials)
  criterion: >-
    The paper reports no test. d' is computed from the hit rate at each contrast and the false alarm
    rate on blank trials (Methods, Behavioral training), averaged over sessions, and fitted with a
    psychometric curve (Fig. 1b legend). Reproduced when the fitted curve rises with contrast and
    the mean d' at the highest contrasts (48 and 65%, Fig. 1b) is above that at the lowest (7%). The
    form of the curve is not given; a sigmoid with free floor and ceiling is a standard choice that
    cannot change the direction.
- id: fig1c-v1-inactivation-abolishes-monocular
  statement: Optogenetic inhibition of monocular V1 impairs monocular detection sensitivity, from
    a d' of 1.13 to -0.36, which is not above chance level.
  source: Figure 1c; Supplementary Figure 1c; Results, Spatial context improves trial-by-trial
    detection performance, last paragraph
  quote: Optogenetic inhibition of monocular V1 (interleaved on 25% of trials) significantly impaired
    monocular detection sensitivity (d’, 1.13 ± 0.19 to −0.36 ± 0.18; mean ± SD; p < 0.01; Wilcoxon
    signed-rank test; n = 10 days and 1575 trials)
  statistics:
  - about: d' with against without inactivation
    test: Wilcoxon signed-rank test
    p: 0.01
    p_relation: "<"
    n: 10 days, 1575 trials, 2 mice
  - about: d' during inactivation against chance level
    test: sign test
    p: 0.01
    p_relation: "<"
    n: 10 days
  expected:
  - quantity: monocular d', control trials
    value: 1.13
    tolerance: 0.19
  - quantity: monocular d', inactivation trials
    value: -0.36
    tolerance: 0.18
  criterion: >-
    Per day, monocular d' on control and on light trials; signed-rank test over days (Fig. 1c
    legend). Reproduced when both means are within tolerance, d' is lower with light at p < 0.05, and
    d' with light is not significantly above 0. The legend says d' during inactivation "was not
    significantly different from chance level (p < 0.01, sign test)", which contradicts itself; the
    sign test against 0 is reported either way and a significant result below 0 does not count
    against the claim.
- id: figs1d-binocular-detection-spared
  statement: During the same inactivation of monocular V1, binocular detection is reduced but stays
    above chance (d' 1.67 to 0.99), so the loss of detection is selective for monocular stimuli.
  source: Supplementary Figure 1d; Results, Spatial context improves trial-by-trial detection
    performance, last paragraph
  quote: optogenetically inactivating monocular primary visual cortex (V1) selectively abolished
    monocular detection
  statistics:
  - about: binocular d' during inactivation against chance level
    test: sign test
    p: 0.001
    p_relation: "<"
  - about: binocular d' with against without inactivation
    test: Wilcoxon signed-rank test
    p: 0.04
  expected:
  - quantity: binocular d', control trials
    value: 1.67
    tolerance: 0.12
  - quantity: binocular d', inactivation trials
    value: 0.99
    tolerance: 0.19
  criterion: >-
    Per day, as for monocular detection (fig1c-v1-inactivation-abolishes-monocular), with the tests
    of the Supplementary Fig. 1d legend. Reproduced when both means are within tolerance and
    binocular d' during inactivation is above 0 by the sign test at p < 0.05. The numbers are in the
    Supplementary Fig. 1d legend.
- id: fig1d-example-session-reaction-times
  statement: In the example session the mean reaction time is 0.49 s for binocular and 0.68 s for
    monocular stimuli.
  source: Figure 1d
  quote: "Reaction times: binocular, 0.49 ± 0.08 s; monocular, 0.68 ± 0.1 s"
  expected:
  - quantity: mean reaction time, binocular block
    value: 0.49
    tolerance: 0.08
    unit: s
  - quantity: mean reaction time, monocular block
    value: 0.68
    tolerance: 0.1
    unit: s
- id: fig1e-reaction-time-improves
  statement: Reaction time to monocular stimuli shortens over consecutive trials within a block,
    with a time constant of about 4.5 trials.
  source: Figure 1e; Results, Spatial context improves trial-by-trial detection performance, last
    paragraph
  quote: Reaction time improves significantly across consecutive trials within block (15 mice; 143
    blocks; p < 0.05, Wilcoxon rank-sum test, throughout figure). Mean ± s.e.m., monocular trials.
    Time constant (τ) of improvement = 4.5 trials (exponential fit)
  statistics:
  - test: Wilcoxon rank-sum test
    p: 0.05
    p_relation: "<"
    n: 15 mice, 143 blocks
  expected:
  - quantity: time constant of the exponential fit
    value: 4.5
    tolerance: 0.5
    unit: trials
  criterion: >-
    Reaction time is the first lick in the stimulus window (Fig. 1d), on correct monocular trials,
    averaged over blocks at each trial position; a decaying exponential is fitted to the means over
    the positions shown (1 to 11, Fig. 1e). The tolerance of 0.5 covers the paper's own two values,
    4.5 (legend) and 5 (Fig. 1e, Results). Which trials the rank-sum test compares is not stated; the
    readings are (a) Trials 1 to 3 against 4 to 6, as in Fig. 1f, and (b) trial 1 against trial 5.
    Whether the exponential has a free offset is open; the readings are with and without one.
    Reproduced when, under one reading, later trials are faster at p < 0.05 and the time constant is
    within tolerance; partially when only the test holds.
- id: fig1f-hit-miss-false-alarm-rates
  statement: From trials 1 to 3 to trials 4 to 6 of a block, the hit rate rises by 27% and the miss
    rate falls by 50%, both significantly, while the false alarm rate falls by 16%, which is not
    significant.
  source: Figure 1f, left
  quote: Left, hit rate increases 27% ( p < 0.001, rank-sum test), miss rate decreases 50% ( p <
    0.001), false alarm rate decreases 16% ( p = 0.4) from Trials (1–3) to Trials (4–6)
  statistics:
  - about: hit rate
    test: Wilcoxon rank-sum test
    p: 0.001
    p_relation: "<"
  - about: miss rate
    test: Wilcoxon rank-sum test
    p: 0.001
    p_relation: "<"
  - about: false alarm rate
    test: Wilcoxon rank-sum test
    p: 0.4
  expected:
  - quantity: change in hit rate
    value: 27
    tolerance: 2.7
    unit: "%"
  - quantity: change in miss rate
    value: -50
    tolerance: 5
    unit: "%"
  - quantity: change in false alarm rate
    value: -16
    tolerance: 1.6
    unit: "%"
  criterion: >-
    Monocular blocks of the recording sessions, "same trials as in e" (Fig. 1f legend). Rates as the
    Methods define them (Behavioral training). The change is relative, (Trials 4 to 6 minus Trials 1
    to 3) over Trials 1 to 3, the form the legend of Fig. 1g to 1j writes out. The sample of the
    rank-sum test is not stated; the readings are (a) one rate per block and (b) one rate per
    session. Reproduced when all three changes are within tolerance, hit and miss rates change at p <
    0.05 and the false alarm rate does not.
- id: fig1f-dprime-improves
  statement: Detection sensitivity (d') rises within a block, from 1.1 on trials 1 to 3 to 1.6 on
    trials 4 to 6.
  source: Figure 1f, right; Results, Spatial context improves trial-by-trial detection performance,
    last paragraph
  quote: Consequently, detection sensitivity (d’) improved significantly within five trials (Fig. 1f
    ; from 1.1 ± 0.1 to 1.6 ± 0.1; mean ± s.e.m.; p < 0.001, Wilcoxon rank-sum test)
  statistics:
  - test: Wilcoxon rank-sum test
    p: 0.001
    p_relation: "<"
  expected:
  - quantity: d', trials 1 to 3
    value: 1.1
    tolerance: 0.1
  - quantity: d', trials 4 to 6
    value: 1.6
    tolerance: 0.1
  criterion: >-
    d' from hit rates and the false alarm rate on blank trials (Methods, Behavioral training), same
    monocular trials as fig1f-hit-miss-false-alarm-rates. How rates of 0 or 1 are handled is not
    stated, and it can change d'; the readings are (a) leaving out samples with such a rate and (b)
    replacing them by half a trial from 0 or 1. The sample is open; the readings are per block and
    per session. Reproduced when, under one combination, both means are within tolerance and the
    rise has p < 0.05.
- id: text-criterion-decreases
  statement: The decision criterion falls from 0.37 on the first trials to 0.22 on the fifth, as mice
    respond more often later in the block.
  source: Results, Spatial context improves trial-by-trial detection performance, last paragraph
  quote: Criterion also decreased significantly from first (0.37 ± 0.04) to fifth trials (0.22 ±
    0.03; p < 0.001, rank-sum test)
  statistics:
  - test: Wilcoxon rank-sum test
    p: 0.001
    p_relation: "<"
  expected:
  - quantity: criterion, first trials
    value: 0.37
    tolerance: 0.04
  - quantity: criterion, fifth trials
    value: 0.22
    tolerance: 0.03
  criterion: >-
    The paper does not give the formula. The signal detection criterion that goes with its d'
    (Methods, Behavioral training), minus half the sum of the z-scored hit and false alarm rates, is
    the standard definition. The readings for the trials are Trials 1 to 3 against 4 to 6 and trial 1
    against trial 5; for the sample and for rates of 0 or 1, those of fig1f-dprime-improves.
    Reproduced when, under one combination, both means are within tolerance and the fall has p < 0.05.
- id: fig1gj-l4-lfp-response-increases
  statement: The layer 4 LFP response to detected monocular stimuli grows by 72% from trials 1 to 3
    to trials 4 to 6 of the block, on correct trials.
  source: Figure 1g to 1j; Results, Neural response amplitude increases with improved detection
  quote: LFP response increases significantly from trials 1 to 3 ( g , gray) to trials 4 to 6 ( j ,
    black; 72% increase; [Trials (4–6) Trial (1–3) ]/Trial (1–3) ; p < 0.01, sign test)
  statistics:
  - test: sign test
    p: 0.01
    p_relation: "<"
    n: 15 mice, 21 recording sessions
  expected:
  - quantity: increase in L4 LFP response, trials 4 to 6 over trials 1 to 3
    value: 72
    tolerance: 7.2
    unit: "%"
  criterion: >-
    LFP band-passed 0.3 to 200 Hz, mean pre-stimulus LFP subtracted from each response, averaged over
    correct monocular trials of a session and then over sessions (Methods, Spike sorting and LFP
    analysis; Fig. 1 legend). Sign test over sessions. The response measure is open; the readings are
    the early peak negativity and the mean from 0.075 to 0.15 s. The 72% is open too; the readings
    are the change of the session-averaged response and the mean of the sessions' changes. Trial
    position has readings (a) and (b) of the header. Reproduced when, under one combination, the
    increase is within tolerance and the sign test has p < 0.05. The Results call the same number a
    change "from Trial 1 to 5", shown as a variant.
- id: figs2-lfp-increase-most-prominent-l4
  statement: The growth of the LFP response within the block occurs on the earliest part of the
    response across all cortical layers and is most prominent in layer 4.
  source: Results, Neural response amplitude increases with improved detection; Supplementary Figure
    2
  quote: This occurred on the earliest portion of the sensory response across all cortical layers, but
    most prominently in L4 (Supplementary Fig. 2 )
  criterion: >-
    The paper reports no test. With the measures of fig1gj-l4-lfp-response-increases in each layer
    group the paper names (L2/3, L4, L5/6), layers from current source density analysis (Methods).
    Reproduced when, under one reading, the response is larger on Trials 4 to 6 than on Trials 1 to 3
    in every group and the increase is largest in L4; partially when only one of the two holds. The
    paper does not say whether the comparison of layers is in mV or in percent; both are readings.
- id: fig2ab-pupil-area-stable
  statement: Pupil area before stimulus onset does not change from the first to the fifth correct
    trial of a block.
  source: Figure 2a and 2b; Results, Behavioral improvement is not due to arousal or motivation
  quote: Average pupil area before stimulus onset does not change from first to fifth trial (0.03 ±
    0.17% versus 0.04 ± 0.07%, p = 0.10). In total, 426 correct monocular detection blocks in 22
    sessions
  statistics:
  - test: Wilcoxon signed-rank test
    p: 0.1
    n: 426 correct monocular detection blocks in 22 sessions
  criterion: >-
    A claim of absence. Pupil area as percent deviation from the session mean (Methods, Pupil
    analysis), averaged over the 0.5 s before stimulus onset (Fig. 2a), on correct monocular trials;
    trial 1 against trial 5. The legend names the signed-rank test for panel c and none for this one;
    the Methods use it for paired data. Reproduced when p >= 0.05. The two means are reported beside
    the paper's 0.03 and 0.04%, and the change beside its "<0.1% change from mean".
- id: fig2c-pupil-position-stable
  statement: Pupil position before stimulus onset changes by less than 2 degrees from the first to
    the fifth trial, an order of magnitude less than the 20 degree extent of the stimulus.
  source: Figure 2c and 2d
  quote: In the same trials, pupil position before stimulus onset changes <2° (Trial 1, 1.6 ± 3.6°
    versus 0.14 ± 2.4°, relative to mean position across entire session; p = 0.02 , Wilcoxon
    signed-rank test)
  statistics:
  - test: Wilcoxon signed-rank test
    p: 0.02
    n: 426 correct monocular detection blocks in 22 sessions
  expected:
  - quantity: pupil position relative to session mean, trial 1
    value: 1.6
    tolerance: 0.16
    unit: degrees
  - quantity: pupil position relative to session mean, trial 5
    value: 0.14
    tolerance: 0.014
    unit: degrees
  criterion: >-
    Azimuth of the pupil relative to its session mean (Methods, Pupil analysis), before stimulus
    onset, on the trials of fig2ab-pupil-area-stable. The printed spreads (3.6 and 2.4 degrees) are
    larger than the values and would accept anything, so the tolerance is 10%. Reproduced when the
    mean change from trial 1 to trial 5 is below 2 degrees and both means are within tolerance;
    partially when only the change is below 2 degrees. The signed-rank p is reported; the claim is
    about the size of the change, which the paper itself finds significant.
- id: figs3-licking-does-not-increase
  statement: Neither stray licks before the stimulus nor licks after reward increase over the trials
    of a block, which argues against growing motivation.
  source: Results, Behavioral improvement is not due to arousal or motivation; Supplementary Figure
    3a and 3b
  quote: there was no increase in stray “anticipatory” licking preceding stimulus onset, and no
    increase in consummatory lick vigor on rewards from first to fifth trials (Supplementary Fig. 3 )
  statistics:
  - about: fraction of trials with unrewarded licks against trial position
    test: t-test for significant correlation
    p: 0.16
  - about: number of consummatory licks against trial position
    test: t-test for significant correlation
    p: 0.12
  criterion: >-
    A claim of absence, judged on the test of the Supplementary Fig. 3 legend, the t-test of the
    correlation with trial position in the block, for (1) the fraction of trials with unrewarded licks
    in the inter-stimulus interval and (2) the number of licks after reward delivery. Reproduced when
    neither shows a positive correlation at p < 0.05. Whether the correlation is over trial positions
    or over single trials, and how many positions enter, is not stated; the means per position (the
    points plotted) are the main reading and single trials the variant.
- id: fig3b-lfp-probe-response-inside-rf
  statement: When mice detect stimuli inside the RF, the L4 LFP response to task-irrelevant probes in
    the RF grows over the trials of the block, by 79%.
  source: Figure 3b, right; Results, Neural response enhancements are spatially specific, last
    paragraph
  quote: Right, during detect inside RF trials, LFP responses to same probes are significantly
    enhanced across consecutive trials (79 ± 38%; p < 0.05, Wilcoxon rank-sum test, throughout
    figure)
  statistics:
  - test: Wilcoxon rank-sum test
    p: 0.05
    p_relation: "<"
    n: 15 mice, 21 recording sessions
  expected:
  - quantity: increase in LFP probe response, detect inside RF
    value: 79
    tolerance: 38
    unit: "%"
  criterion: >-
    Probes at the three central RF positions in the interval before correct monocular detection (Fig.
    3a legend; Methods, Stimulus properties), L4 LFP with the pre-stimulus mean subtracted, averaged
    per session. Trials 1 to 3 against Trials 4 to 6, rank-sum test over sessions. The response
    measure has the two readings of the header. Reproduced when, under one reading, the increase is
    within tolerance and p < 0.05. The same 79% is given in Fig. 7d for detect inside against outside
    RF on Trials 4 to 6; that comparison is fig7d-lfp-inside-vs-outside.
- id: fig3b-lfp-probe-response-outside-rf
  statement: When mice detect stimuli outside the RF, LFP responses to the same probes inside the RF
    do not change over the trials of the block.
  source: Figure 3b, left
  quote: Left, during detect outside RF trials, LFP responses to probes inside the RF are not
    different on Trials (1–3) (gray) versus Trials (4–6) (black)
  criterion: >-
    A claim of absence, judged on the rank-sum test the legend names for the whole figure, with the
    measure and sample of fig3b-lfp-probe-response-inside-rf, on binocular blocks. Reproduced when p
    >= 0.05; not reproduced when p < 0.05.
- id: figs4c-lfp-rf-larger-inside
  statement: Averaged over the monocular RF, LFP responses to probes are larger (more negative) on
    detect inside RF trials than on detect outside RF trials.
  source: Supplementary Figure 4c
  inferred: Stated only in the legend of Supplementary Figure 4c, which is not in the text the quote
    checker is run on. The unit prints as "V" after a lost symbol and is read as microvolts.
  statistics:
  - test: Wilcoxon signed-rank test
    p: 0.001
    p_relation: "<"
  expected:
  - quantity: mean LFP response, detect inside RF
    value: -20.9
    tolerance: 0.73
    unit: microvolts
  - quantity: mean LFP response, detect outside RF
    value: -15.6
    tolerance: 0.53
    unit: microvolts
  criterion: >-
    LFP aligned to probes before correct detection, averaged over probe positions from 0 to 100
    degrees and over 0.075 to 0.15 s; signed-rank test (Supplementary Fig. 4c legend). The paired
    sample is not stated; the readings are recording sessions, and the position by time points of the
    averaged map. Reproduced when both means are within tolerance and inside is more negative at p <
    0.05 under one reading.
- id: text-modulation-stronger-near-rf-center
  statement: Modulation of probe responses tends to be stronger at sites whose RF is within 10
    degrees of the center of the detected grating, by 85%, without reaching significance.
  source: Results, Neural response enhancements are spatially specific, last paragraph
  quote: Probe responses tended to be strongest at sites where neuronal RFs were well-aligned with the
    detected stimulus location (85% greater modulation when RF location was <10° away from center of
    detected grating stimulus, versus >10° away, p = 0.07, rank-sum test)
  statistics:
  - test: Wilcoxon rank-sum test
    p: 0.07
  expected:
  - quantity: greater modulation for RFs within 10 degrees than beyond
    value: 85
    tolerance: 8.5
    unit: "%"
  criterion: >-
    Sessions split by the distance between RF center and grating center (10 degrees). The modulation
    is not defined at this sentence; the readings are the change from Trials 1 to 3 to Trials 4 to 6
    on detect inside RF trials (Fig. 3b) and the difference between detect inside and outside RF (Fig.
    7d), both for the L4 LFP. A tendency, so reproduced when, under one reading, modulation is larger
    within 10 degrees by an amount within tolerance, with the rank-sum p reported beside 0.07;
    partially when only the direction holds.
- id: figs5-probes-do-not-affect-behavior
  statement: Probes do not elicit licking and do not affect detection of the gratings.
  source: Results, Neural response enhancements are spatially specific, paragraph 1; Supplementary
    Figure 5
  quote: following probe onset inside the RF there was no increase in licking, and stimulus detection
    accuracy was unaffected (Supplementary Fig. 5 )
  statistics:
  - about: hit rate with against without a probe overlapping the grating
    test: Wilcoxon signed-rank test
    p: 0.31
  expected:
  - quantity: hit rate, probe overlapping the grating
    value: 0.78
    tolerance: 0.078
  - quantity: hit rate, no overlap
    value: 0.78
    tolerance: 0.078
  criterion: >-
    A claim of absence, judged on the signed-rank test of the Supplementary Fig. 5b legend, hit rate
    with against without an overlapping probe, paired by session (the pairing unit is not stated;
    sessions are the standard choice). Reproduced when p >= 0.05. The printed spreads (0.33 and 0.26,
    s.d.) are too wide to test the hit rates, so 10% is used; the rates are reported and do not
    decide. No test is given for licking, so the lick rate after probes is shown beside that after
    gratings.
- id: fig4-arousal-does-not-explain-enhancement
  statement: On detect inside RF trials, LFP responses to probes are similar on low and high arousal
    trials, and both are much smaller than the enhanced response later in the block.
  source: Figure 4b and 4c; Results, Enhanced neural responses to probes are not due to arousal
  quote: during detection inside the RF, probes evoked similar amplitude LFP responses in low or high
    arousal trials; in both cases, LFP responses sorted by arousal level were much smaller than the
    enhanced LFP responses on the fifth trial of detection inside the RF
  depends_on:
  - fig3b-lfp-probe-response-inside-rf
  criterion: >-
    Correct trials of detection inside the RF split into quartiles of pre-stimulus pupil area; LFP
    responses to RF probes in the 1st and 4th quartiles, against Trials 4 to 6 (Fig. 4 legend). The
    paper reports no test and gives no threshold for "similar" or "much smaller". Judged with the
    paper's general unpaired test, the rank-sum over sessions, first against fourth quartile, and with
    the response measures of the header. Reproduced when the quartiles do not differ (p >= 0.05) and
    both mean responses are smaller than that of Trials 4 to 6; partially when one of the two holds.
    Whether quartiles are formed per session or over the pooled trials is open; both are readings.
- id: fig3c-fs-probe-response-inside-rf
  statement: Detection inside the RF increases the response of FS neurons to probes in the RF by 1.1
    spikes per second.
  source: Figure 3c
  quote: Detection inside the RF increased FS probe responses by 1.1 ± 0.4 spikes per s per trial ( p
    < 0.001, rank-sum test )
  statistics:
  - test: Wilcoxon rank-sum test
    p: 0.001
    p_relation: "<"
    n: 67 FS neurons, all layers
  expected:
  - quantity: increase in FS probe response
    value: 1.1
    tolerance: 0.4
    unit: spikes/s
  criterion: >-
    Firing in 25 ms bins (Methods, Spike sorting and LFP analysis) after probes at the three central
    RF positions before correct detection. The comparison behind the number is not stated; the
    readings are (a) Trials 4 to 6 against 1 to 3 on detect inside RF trials (the curves of Fig. 3c;
    "from the first to fifth trials", Results) and (b) detect inside against outside RF on Trials 4 to
    6 (Fig. 3e, Fig. 7d legend). The window has the readings 0 to 0.15 s (Fig. 3e, early) and 0 to 0.3
    s. The sample of the test has the readings neurons, recordings, and single-trial population
    responses ("spikes per s per trial"). Reproduced when, under one combination, the increase is
    within tolerance with p < 0.05.
- id: fig3d-rs-probe-response-inside-rf
  statement: Detection inside the RF increases the response of RS neurons to probes in the RF by 0.2
    spikes per second.
  source: Figure 3d
  quote: Detection inside the RF increased RS probe responses by 0.2 ± 0.1 spikes per s per trial ( p
    < 0.001, rank-sum test )
  statistics:
  - test: Wilcoxon rank-sum test
    p: 0.001
    p_relation: "<"
    n: 225 RS neurons, all layers
  expected:
  - quantity: increase in RS probe response
    value: 0.2
    tolerance: 0.1
    unit: spikes/s
  criterion: As for fig3c-fs-probe-response-inside-rf, with the same readings, for RS neurons.
- id: fig3cd-no-change-outside-rf
  statement: On detect outside RF trials, FS and RS responses to the same probes do not change over
    the trials of the block.
  source: Figure 3c and 3d, left; Results, Enhancement of excitatory and inhibitory neuron responses
  quote: again, there was no change in responses to these same probes across trials with detection
    outside the RF
  criterion: >-
    A claim of absence. No p-value is given; the rank-sum test named for the figure is used, Trials 1
    to 3 against Trials 4 to 6 on binocular blocks, for FS and RS separately, over 0 to 0.15 s and
    0.15 to 0.3 s (the windows of Fig. 3e and 3f), with the sample that
    fig3c-fs-probe-response-inside-rf settles on. Reproduced when no comparison has p < 0.05; partially
    when one cell type shows no change and the other does.
- id: fig3e-fs-early-and-late
  statement: FS neurons respond more to probes on detect inside than on detect outside RF trials,
    both early (below 0.15 s, 4.4 against 3.3 spikes per second) and late (0.15 to 0.3 s, 4.8 against
    3.1).
  source: Figure 3e
  quote: "FS neurons show enhanced probe responses for both early (<0.15 s; out: 3.3 ± 0.2 vs in: 4.4
    ± 0.2 spikes per second, p < 0.001 rank-sum test) and late sensory activity (0.15–0.3 s; out: 3.1
    ± 0.2 vs in: 4.8 ± 0.2 spikes per second, p < 0.001, rank-sum test)"
  statistics:
  - about: early, inside against outside
    test: Wilcoxon rank-sum test
    p: 0.001
    p_relation: "<"
  - about: late, inside against outside
    test: Wilcoxon rank-sum test
    p: 0.001
    p_relation: "<"
  expected:
  - quantity: FS early response, detect outside RF
    value: 3.3
    tolerance: 0.2
    unit: spikes/s
  - quantity: FS early response, detect inside RF
    value: 4.4
    tolerance: 0.2
    unit: spikes/s
  - quantity: FS late response, detect outside RF
    value: 3.1
    tolerance: 0.2
    unit: spikes/s
  - quantity: FS late response, detect inside RF
    value: 4.8
    tolerance: 0.2
    unit: spikes/s
  criterion: >-
    Mean firing rate after RF probes before correct detection on Trials 4 to 6 (Fig. 7d legend says so
    for these bars), from 0 to 0.15 s and 0.15 to 0.3 s after probe onset. The sample of the test has
    the readings of fig3c-fs-probe-response-inside-rf. Reproduced when all four means are within
    tolerance and both differences have p < 0.05 under one reading.
- id: fig3f-rs-early-and-late
  statement: RS neurons respond more to probes on detect inside than on detect outside RF trials, both
    early (2.08 against 1.8 spikes per second) and late (2.13 against 1.8).
  source: Figure 3f
  quote: "for RS neurons early (out: 1.8 ± 0.06 vs in: 2.08 ± 0.05 spikes per second, p < 0.001,
    rank-sum test), late (out: 1.8 ± 0.04 vs in: 2.13 ± 0.07 spikes per second, p < 0.001, rank-sum
    test)"
  statistics:
  - about: early, inside against outside
    test: Wilcoxon rank-sum test
    p: 0.001
    p_relation: "<"
  - about: late, inside against outside
    test: Wilcoxon rank-sum test
    p: 0.001
    p_relation: "<"
  expected:
  - quantity: RS early response, detect outside RF
    value: 1.8
    tolerance: 0.06
    unit: spikes/s
  - quantity: RS early response, detect inside RF
    value: 2.08
    tolerance: 0.05
    unit: spikes/s
  - quantity: RS late response, detect outside RF
    value: 1.8
    tolerance: 0.05
    unit: spikes/s
  - quantity: RS late response, detect inside RF
    value: 2.13
    tolerance: 0.07
    unit: spikes/s
  criterion: >-
    As for fig3e-fs-early-and-late, for RS neurons. The tolerance of the late outside value is 0.05,
    the rounding of the printed 1.8, as its s.e.m. (0.04) is smaller than that.
- id: fig3ef-late-greater-than-early
  statement: On detect inside RF trials, late activity (0.15 to 0.3 s) is slightly but significantly
    greater than early activity in both FS and RS neurons.
  source: Figure 3e and 3f; Results, Enhancement of excitatory and inhibitory neuron responses
  quote: Like the LFP, sensory response enhancements were prominent at short latency (<0.15 s) and
    slightly but significantly larger at longer latencies (0.15–0.3 s)
  statistics:
  - about: FS neurons, late against early
    test: Wilcoxon rank-sum test
    p: 0.05
    p_relation: "<"
  - about: RS neurons, late against early
    test: Wilcoxon rank-sum test
    p: 0.05
    p_relation: "<"
  criterion: >-
    Late against early firing on detect inside RF trials, from the measures of fig3e-fs-early-and-late
    and fig3f-rs-early-and-late, with the rank-sum test the legend names and the same readings of the
    sample. Reproduced when late is greater at p < 0.05 in both cell types; partially when in one.
- id: text-fs-enhanced-more-than-rs
  statement: FS neurons show greater enhancement of probe responses (32%) than RS neurons (13%).
  source: Results, Enhancement of excitatory and inhibitory neuron responses; Figure 7d
  quote: FS neurons showed greater enhancement (32 ± 0.01%) than RS neurons (13 ± 0.0004%)
  expected:
  - quantity: enhancement of FS probe responses
    value: 32
    tolerance: 3.2
    unit: "%"
  - quantity: enhancement of RS probe responses
    value: 13
    tolerance: 1.3
    unit: "%"
  criterion: >-
    The increase is relative to the detect outside RF response on Trials 4 to 6 (Fig. 7d legend),
    early window (the FS and RS bars of Fig. 7d are those of Fig. 3e and 3f, early). The printed
    errors (0.01 and 0.0004%) are below the rounding of the values, so 10% is used. A second reading,
    from the first to the fifth trials on detect inside RF trials, is allowed by the sentence before
    the quote. Reproduced when both are within tolerance under one reading; partially when FS
    enhancement is only larger than RS.
- id: figs10-contrast-gain-over-response-gain
  statement: The enhancement of RS and FS responses is more consistent with contrast gain than with
    response gain.
  source: Results, Enhancement of excitatory and inhibitory neuron responses; Supplementary Figure
    10a and 10b
  quote: By comparing this spatial contextual modulation of probe responses to contrast response
    functions (Supplementary Fig. 9 ), we found that RS and FS response enhancement was more
    consistent with contrast gain 40 than response gain 41 (Supplementary Fig. 10 )
  expected:
  - quantity: FS prediction error, contrast gain, 75% contrast
    value: 1.6
    tolerance: 2.0
    unit: "%"
  - quantity: FS prediction error, contrast gain, 100% contrast
    value: 15.9
    tolerance: 1.0
    unit: "%"
  - quantity: FS prediction error, response gain, 75% contrast
    value: 23.1
    tolerance: 2.0
    unit: "%"
  - quantity: FS prediction error, response gain, 100% contrast
    value: 36.3
    tolerance: 1.0
    unit: "%"
  - quantity: RS prediction error, contrast gain, 75% contrast
    value: 33.6
    tolerance: 11.7
    unit: "%"
  - quantity: RS prediction error, contrast gain, 100% contrast
    value: 16.2
    tolerance: 1.0
    unit: "%"
  - quantity: RS prediction error, response gain, 75% contrast
    value: 9.6
    tolerance: 1.4
    unit: "%"
  - quantity: RS prediction error, response gain, 100% contrast
    value: 4.8
    tolerance: 0.1
    unit: "%"
  criterion: >-
    Contrast response functions from probes outside the task (39 FS, 81 RS neurons) are shifted left
    (contrast gain) or multiplied (response gain) to match the detect inside RF response to 5% probes,
    then used to predict in-task responses to high contrast gratings (Methods, Gain modulation
    analysis). The error is open; the readings are (predicted minus measured) over predicted (Methods)
    and over measured (Supplementary Fig. 10 legend). The form of the fitted function is not given;
    the hyperbolic ratio and a sigmoid are the readings. Reproduced when contrast gain has the smaller
    error at both contrasts in both cell types; partially when in one cell type. The paper contradicts
    itself here. The Supplementary Fig. 10b legend says that for RS neurons contrast gain predicts
    "less accurately" than response gain, so the paper's own numbers support the sentence for FS
    neurons only. The order of the two errors (75 then 100% contrast) is read from the legend.
- id: figs10-lfp-contrast-gain
  statement: The enhancement of L4 LFP probe responses resembles contrast gain of 20%, which predicts
    responses to high contrast gratings better than response gain does.
  source: Supplementary Figure 10c and 10d
  inferred: Stated only in the legend of Supplementary Figure 10, which is not in the text the quote
    checker is run on.
  statistics:
  - about: detect inside RF mean response (0.15 mV) against the contrast response function
    test: rank-sum test
    p: 0.05
    p_relation: "<"
  expected:
  - quantity: equivalent contrast gain, L4 LFP
    value: 20.0
    tolerance: 2.0
    unit: "% contrast"
  criterion: >-
    As for figs10-contrast-gain-over-response-gain, for the L4 LFP (7 recordings, 4 mice outside the
    task). Reproduced when the equivalent gain is within tolerance and contrast gain has the smaller
    error at both 75 and 100% contrast (paper, 3.4 and 2.9% against 51.0 and 54.0%); partially when
    only the order of the errors holds.
- id: figs7-no-firing-increase-on-blanks
  statement: On blank trials, RS and FS firing rates do not increase before or after the expected
    stimulus, early or late in the block, whether or not the mouse licks.
  source: Results, Stimulus expectation alone does not explain RS or FS spiking; Supplementary Figure
    7
  quote: Indeed, there was no increase in RS or FS firing rates preceding or following the onset of a
    blank stimulus on first or fifth trials within the block (Supplementary Fig 7 )
  criterion: >-
    A claim of absence. The test is the p-value of the linear correlation of population firing rate
    with time before blank onset (peer review file, response R2-3; "t-test for correlation",
    Supplementary Fig. 8 legend), for RS and FS neurons, false alarm and correct reject trials, early
    and late in the block. Reproduced when none of the eight has a significant positive slope at p <
    0.05. Early and late are Trials 1 to 3 and 4 to 6, "exactly as analyzed in the main Results" (same
    response). The length of the window before onset is not given in the text; the interval plotted in
    Supplementary Fig. 7 is to be used. The legend describes panels a and b both as false alarm
    trials; b is read as correct rejects, as the response to reviewers has it.
- id: figs8-blank-rates-inside-vs-outside
  statement: Firing on blank trials does not differ between detection inside and outside the RF, for
    FS (2.6 against 4.32 spikes per second) or RS neurons (1.9 against 1.9).
  source: Results, Stimulus expectation alone does not explain RS or FS spiking; Supplementary Figure
    8
  quote: "we found no evidence for firing rate increases on blank trials sorted for detection inside
    versus outside the RF (Supplementary Fig. 8 , FS detect outside RF: 4.32 ± 1.2; detect inside RF:
    2.6 ± 0.7 spikes per second, p = 0.6; RS detect outside RF: 1.9 ± 0.2; detect inside RF: 1.9 ± 0.2
    spikes per second, p = 0.7, signed-rank test)"
  statistics:
  - about: FS neurons, inside against outside
    test: Wilcoxon signed-rank test
    p: 0.6
  - about: RS neurons, inside against outside
    test: Wilcoxon signed-rank test
    p: 0.7
  expected:
  - quantity: FS rate on blanks, detect outside RF
    value: 4.32
    tolerance: 1.2
    unit: spikes/s
  - quantity: FS rate on blanks, detect inside RF
    value: 2.6
    tolerance: 0.7
    unit: spikes/s
  - quantity: RS rate on blanks, detect outside RF
    value: 1.9
    tolerance: 0.2
    unit: spikes/s
  - quantity: RS rate on blanks, detect inside RF
    value: 1.9
    tolerance: 0.2
    unit: spikes/s
  criterion: >-
    A claim of absence, judged on the paper's signed-rank test, inside against outside RF, paired by
    neuron. Reproduced when neither cell type has a higher rate inside at p < 0.05; the rates are
    reported beside the paper's. The window in which rates are taken is not stated; the readings are
    before and after blank onset. The Supplementary Fig. 8 legend adds one exception, a rise before the
    blank for FS neurons on detect outside RF trials (p < 0.01), which does not count against the
    claim.
- id: text-noise-correlations-reduced
  statement: Pooled over cell types and layers, pairwise noise correlations during probe responses are
    lower when mice detect inside the RF (0.017) than outside it (0.021).
  source: Results, Spatial context reduces noise correlations inside the RF
  quote: "Detection inside the RF selectively reduced pairwise noise correlations during probe
    responses 20 (detect outside RF: 0.021 ± 0.001; detect inside RF: 0.017 ± 0.001; n = 1500 pairs,
    aggregated across cell types and layers; p < 0.01, rank-sum test)"
  statistics:
  - test: Wilcoxon rank-sum test
    p: 0.01
    p_relation: "<"
    n: 1500 pairs
  expected:
  - quantity: peak noise correlation, detect outside RF
    value: 0.021
    tolerance: 0.001
  - quantity: peak noise correlation, detect inside RF
    value: 0.017
    tolerance: 0.001
  criterion: >-
    Methods, Correlations. Spike trains smoothed with a 20 ms Gaussian, from 0.1 s before a probe to
    the onset of the next, probes within 10 degrees of the RF center; each neuron's mean probe response
    subtracted; cross-correlation at all lags with MATLAB xcorr, "coeff"; peak values compared by
    rank-sum test over pairs. Two details are open. Whether 20 ms is the s.d. or the full width of the
    Gaussian (the s.d. is the standard choice, the width a reading), and whether the peak is the value
    at zero lag (where the curves of Fig. 5 peak) or each pair's maximum. Reproduced when, under one
    reading, both means are within tolerance and inside is lower at p < 0.05.
- id: fig5a-noise-correlation-rs-rs
  statement: Peak noise correlations between RS neurons do not differ between detection inside (0.0137)
    and outside the RF (0.0143).
  source: Figure 5a
  quote: "No significant difference in peak noise correlations (detect outside RF: 0.0143 ± 0.001;
    detect inside RF: 0.0137 ± 0.001; p = 0.98, Wilcoxon rank-sum test throughout figure)"
  statistics:
  - test: Wilcoxon rank-sum test
    p: 0.98
    n: 797 RS pairs
  expected:
  - quantity: peak noise correlation RS-RS, detect outside RF
    value: 0.0143
    tolerance: 0.001
  - quantity: peak noise correlation RS-RS, detect inside RF
    value: 0.0137
    tolerance: 0.001
  criterion: >-
    A claim of absence, judged on the paper's rank-sum test over pairs, with the measure of
    text-noise-correlations-reduced. Reproduced when p >= 0.05; the means are reported beside the
    paper's.
- id: fig5b-noise-correlation-fs-fs
  statement: Peak noise correlations between FS neurons do not differ significantly between detection
    inside (0.020) and outside the RF (0.029).
  source: Figure 5b
  quote: "No significant difference in peak noise correlations (detect outside RF: 0.029 ± 0.004;
    detect inside RF: 0.020 ± 0.003; p = 0.23, rank-sum test)"
  statistics:
  - test: Wilcoxon rank-sum test
    p: 0.23
    n: 95 FS pairs
  expected:
  - quantity: peak noise correlation FS-FS, detect outside RF
    value: 0.029
    tolerance: 0.004
  - quantity: peak noise correlation FS-FS, detect inside RF
    value: 0.020
    tolerance: 0.003
  criterion: >-
    A claim of absence, judged on the paper's rank-sum test over pairs, with the measure of
    text-noise-correlations-reduced. Reproduced when p >= 0.05; the means are reported beside the
    paper's.
- id: fig5c-noise-correlation-fs-rs
  statement: Peak noise correlations between RS and FS neurons are lower when mice detect inside the RF
    (0.022) than outside it (0.029).
  source: Figure 5c
  quote: "Significant reduction in peak noise correlations during trials of detection inside RF (detect
    outside RF: 0.029 ± 0.002; detect inside RF: 0.022 ± 0.001; p < 0.001, rank-sum test)"
  statistics:
  - test: Wilcoxon rank-sum test
    p: 0.001
    p_relation: "<"
    n: 608 RS-FS pairs
  expected:
  - quantity: peak noise correlation RS-FS, detect outside RF
    value: 0.029
    tolerance: 0.002
  - quantity: peak noise correlation RS-FS, detect inside RF
    value: 0.022
    tolerance: 0.001
  criterion: >-
    Measure, test and readings of text-noise-correlations-reduced, on RS-FS pairs. Reproduced when both
    means are within tolerance and inside is lower at p < 0.05.
- id: fig6b-l4-low-frequency-power
  statement: LFP power from 0 to 10 Hz in layer 4 during the detected stimulus falls from trial 1 to
    trial 5 of detection inside the RF (modulation index -0.07).
  source: Figure 6b; Results, Spatial context reduces low-frequency activity inside the RF
  quote: LFP power in low-frequency bands (<10 Hz) significantly decreased from first to fifth trials
    of detection inside the RF, in both L4 (Fig. 6 ; modulation index (MI):−0.07 ± 0.06, p < 0.05,
    Wilcoxon signed-rank test)
  statistics:
  - test: Wilcoxon signed-rank test
    p: 0.05
    p_relation: "<"
    n: 15 mice, 21 recording sessions
  expected:
  - quantity: modulation index of 0 to 10 Hz power, L4
    value: -0.07
    tolerance: 0.06
  criterion: >-
    Power by MATLAB pwelch on single correct trials, integrated from 0 to 10 Hz; MI is (Trial 5 minus
    Trial 1) over (Trial 5 plus Trial 1) (Methods, Spike sorting and LFP analysis). Signed-rank test of
    the sessions' MI against zero. Open are the stretch of LFP used, with the readings stimulus onset
    to offset on each trial ("during the detected stimulus", Results) and 0 to 0.35 s (about the span
    of Fig. 6a), and the pwelch segment length, where MATLAB's default is the standard choice.
    Reproduced when, under one reading, the mean MI is within tolerance and below zero at p < 0.05.
- id: fig6b-l56-low-frequency-power
  statement: LFP power from 0 to 10 Hz in layers 5/6 falls from trial 1 to trial 5 of detection inside
    the RF (modulation index -0.12).
  source: Figure 6b; Results, Spatial context reduces low-frequency activity inside the RF
  quote: and also in L5/6 (MI = −0.12 ± 0.05, p < 0.05, signed-rank test)
  statistics:
  - test: Wilcoxon signed-rank test
    p: 0.05
    p_relation: "<"
    n: 15 mice, 21 recording sessions
  expected:
  - quantity: modulation index of 0 to 10 Hz power, L5/6
    value: -0.12
    tolerance: 0.05
  criterion: As for fig6b-l4-low-frequency-power, with the same readings, in L5/6.
- id: text-l23-low-frequency-power
  statement: LFP power from 0 to 10 Hz in layers 2/3 is not significantly modulated from trial 1 to
    trial 5 (modulation index -0.09).
  source: Results, Spatial context reduces low-frequency activity inside the RF
  quote: with no significant modulation in L2/3 (MI = −0.09 ± 0.09, p = 0.70, signed-rank test)
  statistics:
  - test: Wilcoxon signed-rank test
    p: 0.7
  expected:
  - quantity: modulation index of 0 to 10 Hz power, L2/3
    value: -0.09
    tolerance: 0.09
  criterion: >-
    A claim of absence, judged on the paper's signed-rank test with the measure of
    fig6b-l4-low-frequency-power in L2/3. Reproduced when p >= 0.05; the mean MI is reported beside the
    paper's.
- id: text-gamma-not-modulated-across-trials
  statement: Stimulus-driven gamma activity does not change significantly over successive trials of
    detection inside the RF.
  source: Results, Spatial context reduces low-frequency activity inside the RF
  quote: We also examined stimulus-driven modulation of gamma frequencies, but this was not
    significantly different across successive trials of detection inside the RF
  criterion: >-
    A claim of absence without a reported value or test. The measure and signed-rank test of
    fig6b-l4-low-frequency-power are used on gamma power, trial 1 against trial 5. The paper gives no
    limits for the gamma band anywhere, and no text supports a particular choice. If the deposited code
    does not fix the band, the claim is methods_underspecified. Reproduced when p >= 0.05.
- id: text-gamma-larger-inside-rf
  statement: LFP gamma power is larger for stimuli inside the RF (24.6 dB) than outside it (24.0 dB).
  source: Results, Spatial context reduces low-frequency activity inside the RF
  quote: LFP gamma power was significantly larger for stimuli appearing inside versus outside the RF
    (24.6 ± 4.0 dB inside RF vs 24.0 ± 5.1 dB outside RF, p < 0.05, signed-rank test)
  statistics:
  - test: Wilcoxon signed-rank test
    p: 0.05
    p_relation: "<"
  expected:
  - quantity: gamma power, stimulus inside RF
    value: 24.6
    tolerance: 2.46
    unit: dB
  - quantity: gamma power, stimulus outside RF
    value: 24.0
    tolerance: 2.4
    unit: dB
  criterion: >-
    Gamma power by pwelch during the grating, monocular against binocular trials, paired by session.
    The band limits, the layer and the reference of the dB scale are not given; the band has no reading
    the text supports (see text-gamma-not-modulated-across-trials). The printed spreads are far wider
    than the difference, so 10% is used. Reproduced when both are within tolerance and inside is larger
    at p < 0.05.
- id: fig7a-vm-predicted-from-lfp
  statement: Membrane potential responses predicted from the LFP are more depolarized for detection
    inside than outside the RF, reaching about 1 mV.
  source: Figure 7a; Results, Spatial context elicits membrane potential depolarization, paragraph 1
  quote: we predicted directly from the LFP responses (Supplementary Fig. 11 ) that detection inside
    the RF should depolarize membrane potential responses to probes by ~1 mV
  data: with_inputs
  criterion: >-
    LFP probe responses are convolved with the average LFP to membrane potential coupling filter from
    simultaneous recordings in awake V1 (Supplementary Fig. 11c legend; Haider et al. 2016, Neuron,
    reference 44). That filter is outside data, and the paper names no public deposit of it. The paper
    reports no test. "By ~1 mV" can be read as the peak of the inside response (about 0.8 mV in Fig.
    7a) or as the difference between inside and outside. Reproduced when the predicted peak is larger
    inside than outside and, under one reading, rounds to 1 mV; partially when only the order holds.
- id: fig7c-vm-depolarization
  statement: Detection inside the RF depolarizes V1 neurons, with a tonic component of 4.9 mV and a
    transient probe-evoked component of 2.2 mV.
  source: Figure 7c; Results, Spatial context elicits membrane potential depolarization, paragraph 2
  quote: "detection inside the RF evoked depolarization with two components: a tonic depolarization of
    4.9 ± 0.4 mV, and a transient probe-evoked depolarization of 2.2 ± 0.3 mV (Fig. 7c ; p < 0.001 for
    both, signed-rank test)"
  statistics:
  - about: tonic depolarization
    test: Wilcoxon signed-rank test
    p: 0.001
    p_relation: "<"
  - about: transient probe-evoked depolarization
    test: Wilcoxon signed-rank test
    p: 0.001
    p_relation: "<"
    n: 5 neurons
  expected:
  - quantity: tonic depolarization, inside minus outside
    value: 4.9
    tolerance: 0.4
    unit: mV
  - quantity: transient depolarization, inside minus outside
    value: 2.2
    tolerance: 0.3
    unit: mV
  criterion: >-
    Membrane potential responses to RF probes. The transient is inside minus outside from 0.1 to 0.2 s
    after probe onset, after DC subtraction (Fig. 7c legend). The tonic part is the difference in the
    level removed by that subtraction; its window is not given, with the readings the time before probe
    onset and the whole response. A signed-rank test on 5 neurons cannot reach p < 0.001 (its smallest
    two-sided p is 0.0625), so the paper's sample is something else that it does not state; the
    readings are single probe presentations or trials, and time points of the mean response. Reproduced
    when, under one reading, both values are within tolerance and p < 0.05. The difference per neuron
    is shown as well.
- id: fig7d-vm-transient-percent
  statement: The transient probe-evoked depolarization is 108% larger on detect inside than on detect
    outside RF trials.
  source: Figure 7d; Results, Spatial context elicits membrane potential depolarization, last paragraph
  quote: Mean probe-evoked transient depolarization increased by 108 ± 20% ( p < 0.001)
  depends_on:
  - fig7c-vm-depolarization
  statistics:
  - test: Wilcoxon signed-rank test
    p: 0.001
    p_relation: "<"
  expected:
  - quantity: increase in transient depolarization, inside over outside
    value: 108
    tolerance: 20
    unit: "%"
  criterion: >-
    Mean depolarization over the baseline on each side, relative increase from outside to inside. The
    window for this panel is not stated; the reading is 0.1 to 0.2 s, that of Fig. 7c. The bars of Fig.
    7d (about 0.8 and 1.6 mV, read from the figure) differ by less than the 2.2 mV of Fig. 7c, so the
    two may not be the same measure; the peak of the response is the second reading. The sample of the
    test has the readings of fig7c-vm-depolarization. Reproduced when, under one reading, the increase is
    within tolerance and p < 0.05.
- id: fig7d-vm-sd-increases
  statement: Spontaneous membrane potential fluctuations are larger in blocks of detection inside the
    RF (SD 2.5 mV) than outside it (2.1 mV).
  source: Results, Spatial context elicits membrane potential depolarization, paragraph 2; Figure 7d
  quote: spontaneous membrane potential fluctuations (V m SD) slightly but significantly increased
    during blocks of detection inside versus outside the RF (Fig. 7d ; 2.5 ± 0.1 vs 2.1 ± 0.1 mV; p =
    0.01, signed-rank test)
  statistics:
  - test: Wilcoxon signed-rank test
    p: 0.01
  expected:
  - quantity: spontaneous SD of membrane potential, detect inside RF
    value: 2.5
    tolerance: 0.1
    unit: mV
  - quantity: spontaneous SD of membrane potential, detect outside RF
    value: 2.1
    tolerance: 0.1
    unit: mV
  criterion: >-
    SD of the membrane potential in spontaneous periods of each block type. The paper does not define
    the periods or say how spikes are removed; the reading its figures allow is the time before probe
    onset in the interval before correct detection. The legend of Fig. 7d gives the same change as 23 ±
    1.1%, while 2.1 to 2.5 mV is 19%; both are compared. Reproduced when both SDs are within tolerance,
    or the increase is within 2.3 points of 23%, and the increase has p < 0.05; partially when only the
    test holds.
- id: fig7d-lfp-inside-vs-outside
  statement: The LFP response to probes on trials 4 to 6 is larger on detect inside RF trials (0.15 mV)
    than on detect outside RF trials (0.08 mV).
  source: Figure 7d
  quote: LFP bar plots (Out vs In) values are 0.08 ± 0.02 mv (Out) and 0.15 ± 0.03 mV (In), p < 0.05
    (Wilcoxon signed-rank test)
  statistics:
  - test: Wilcoxon signed-rank test
    p: 0.05
    p_relation: "<"
  expected:
  - quantity: LFP probe response, detect outside RF
    value: 0.08
    tolerance: 0.02
    unit: mV
  - quantity: LFP probe response, detect inside RF
    value: 0.15
    tolerance: 0.03
    unit: mV
  criterion: >-
    L4 LFP response to RF probes on Trials 4 to 6 (Fig. 7d legend), paired by session, given as a
    positive size. The response measure has the two readings of the header. The legend says one outlier
    was not plotted; it is kept in the test, as only the plot left it out. Reproduced when, under one
    reading, both values are within tolerance and inside is larger at p < 0.05.
- id: fig7d-lfp-modulated-more-than-spiking
  statement: Spatial context modulates probe-evoked LFP responses (79%) more than FS (32%) or RS
    responses (13%) recorded at the same time.
  source: Figure 7d; Results, Spatial context elicits membrane potential depolarization, last paragraph
  quote: Spatial contextual modulation of probe-evoked LFP responses (79 ± 0.3%) significantly larger
    than for FS (32 ± 0.01%) or RS responses (13 ± 0.0004%; p < 0.05; Kruskal–Wallis nonparametric
    ANOVA
  depends_on:
  - text-fs-enhanced-more-than-rs
  - fig7d-lfp-inside-vs-outside
  statistics:
  - test: Kruskal-Wallis nonparametric ANOVA
    p: 0.05
    p_relation: "<"
  expected:
  - quantity: modulation of LFP probe responses
    value: 79
    tolerance: 7.9
    unit: "%"
  - quantity: modulation of FS probe responses
    value: 32
    tolerance: 3.2
    unit: "%"
  - quantity: modulation of RS probe responses
    value: 13
    tolerance: 1.3
    unit: "%"
  criterion: >-
    Percent change from detect outside to detect inside RF on Trials 4 to 6 for LFP, FS and RS,
    compared with a Kruskal-Wallis test (Fig. 7d legend). The printed errors are below the rounding of
    the values and the LFP one disagrees with Fig. 3b (79 ± 38%), so 10% is used. The samples are not
    stated; the readings are one value per session for each signal, and sessions for the LFP with
    neurons for FS and RS. No post hoc test is named. Reproduced when, under one reading, the values are
    within tolerance, p < 0.05 and the LFP modulation is the largest; partially when only the test and
    the order LFP, FS, RS hold.
- id: figs6-spike-widths-bimodal
  statement: Spike widths are bimodal and separate at 0.57 ms into 106 FS and 306 RS neurons, 67 and 225
    of them recorded during the task.
  source: Methods, Spike sorting and LFP analysis; Methods, Data analysis and statistics; Supplementary
    Figure 6; Figure 3c and 3d
  quote: Histograms of peak-to-trough spike widths were bimodal (Supplementary Fig. 6 ); FS neurons had
    width <0.57 ms, with broader units classified as RS
  expected:
  - quantity: FS neurons recorded during the task
    value: 67
    tolerance: 0
  - quantity: RS neurons recorded during the task
    value: 225
    tolerance: 0
  criterion: >-
    Counts are exact, so the tolerance is zero. Reproduced when the threshold of 0.57 ms on
    peak-to-trough width gives both counts and it lies in the trough between two modes of the histogram
    (Supplementary Fig. 6b legend); partially when only one holds. The paper names no test of
    bimodality.
- id: figs11a-vm-and-lfp-tuning-overlap-stimulus
  statement: The spatial tuning of membrane potential and LFP responses to probes overlaps the location
    of the monocular stimulus.
  source: Supplementary Figure 11a; Supplementary Figure 4a
  inferred: Stated in the legends of Supplementary Figures 4 and 11, which are not in the text the quote
    checker is run on. The main text says only that the recordings' RFs were in monocular V1.
  criterion: >-
    Tuning is the maximum response to probes at each of the 16 positions during correct detection trials
    (Supplementary Fig. 11a legend). Reproduced when the position of the largest mean response, for
    membrane potential and for LFP, lies within the extent of the monocular stimuli, 71 ± 28 degrees
    (Supplementary Fig. 4a legend); partially when for one of them.
- id: figs11b-vm-rate-power-law
  statement: In awake V1 neurons, membrane potential and spike rate are related by a power law with an
    exponent of 1.3, so that 1 to 2 mV of depolarization gives a small but measurable rise in rate.
  source: Results, Spatial context elicits membrane potential depolarization, paragraph 2;
    Supplementary Figure 11b
  quote: Based upon the measured power law relationship between V m and spike rate in excitatory neurons,
    1–2 mV of synaptic depolarization produced small but measurable increases in spike rate
    (Supplementary Fig. 11 )
  data: with_inputs
  expected:
  - quantity: power law exponent
    value: 1.3
    tolerance: 0.13
  criterion: >-
    The fit uses 6 neurons with stimulus-evoked rates above 0.1 spikes/s from the awake V1 recordings of
    Haider et al. 2016 (Supplementary Fig. 11b legend), an earlier dataset for which the paper names no
    public deposit. Settled by the exponent.
- id: text-fano-factor-not-reduced
  statement: The variability of single-neuron spiking (such as the Fano factor) does not decrease with
    detection inside the RF.
  source: Discussion, paragraph on the cellular level
  quote: Unlike primate V4, we did not observe decreased variability of single-neuron spike statistics
    (e.g., Fano factor)
  criterion: >-
    A claim of absence without a reported value, test or method. The paper's general paired test, the
    signed-rank, is applied to each neuron's Fano factor (variance over mean of its spike count) on
    detect inside against outside RF trials. The counting window is open; the readings are the early (0
    to 0.15 s) and late (0.15 to 0.3 s) windows of Fig. 3e. Reproduced when the Fano factor is not lower
    inside at p < 0.05. As the readings rest on other analyses of the paper, the outcome rests on an
    assumption.
E
T=paper/10.1038-s41467-020-14355-4.txt
python tools/claims_check.py claims/speed-2020.yaml $T; python tools/claims_check.py claims/speed-2020.yaml $T $TMPDIR/supp/41467_2020_14355_MOESM1_ESM.pdf.txt
python - <<'E'
import yaml;c=yaml.safe_load(open('claims/speed-2020.yaml'))['claims'];ids=[x['id'] for x in c]
print(len(c),len(set(ids)),{k:sum(k in x for x in c) for k in('quote','inferred','statistics','criterion','expected')},[d for x in c for d in x.get('depends_on',[]) if d not in ids])
E
grep -nE "—|\brather\b" claims/speed-2020.yaml; git status --short
grep -n -i "Mikail\|N.M\." $T | cut -c1-100; grep -A3 -i '"authors"' targets/figshare.json | grep -i -A3 speed | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd "$TMPDIR/supp"; curl -sS -m 40 -O https://pmc-oa-opendata.s3.amazonaws.com/PMC6981183.1/PMC6981183.1.xml; grep -oE '<contrib contrib-type="author".{0,400}' PMC6981183.1.xml | grep -oE '<surname>[^<]*</surname> *<given-names>[^<]*' 
cat > ../r.py <<'E'
import pymupdf,sys
d=pymupdf.open(sys.argv[1])
for i in (4,8,9,11,12): d[i-1].get_pixmap(dpi=80).save(f"p{i}.png")
E
v/bin/python -I ../r.py 41467_2020_14355_MOESM1_ESM.pdf; ls p*.png
cd - >/dev/null; ls -la scripts | head -5
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd "$TMPDIR/supp"; grep -oE '<surname>[^<]*</surname>.{0,60}' PMC6981183.1.xml | head -5; grep -m3 -oE 'Mikail.{0,40}' PMC6981183.1.xml; head -c 300 PMC6981183.1.txt; grep -o '"citation[^}]*' PMC6981183.1.json | head -3
```

```
<surname>Speed</surname><given-names initials="A">Anderson</given-names></name><xref
<surname>Del Rosario</surname><given-names initials="J">Joseph</given-names></name><xref r
<surname>Mikail</surname><given-names initials="N">Navid</given-names></name><xref re
<surname>Haider</surname><given-names initials="B">Bilal</given-names></name><address
<surname>Haider</surname><given-names>Bilal</given-names></name></principal-award-rec
Mikail</surname><given-names initials="N">Navi
head: cannot open 'PMC6981183.1.txt' for reading: No such file or directory
grep: PMC6981183.1.json: No such file or directory
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/p8.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/p9.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/p4.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/p11.png"
}
```

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
import re
p='claims/speed-2020.yaml'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:50]); s=s.replace(a,b)
r("""(41467_2020_14355_MOESM1_ESM.pdf, Supplementary Figures 1 to 11 with legends; the legends were
# read, the panels were not viewed), the peer review file (MOESM2) and the reporting summary
# (MOESM3).""","""(41467_2020_14355_MOESM1_ESM.pdf, Supplementary Figures 1 to 11; all legends were read, and the
# panels of Supplementary Figures 3, 7, 8 and 10 viewed), the peer review file (MOESM2) and the
# reporting summary (MOESM3).""")
r("""Whether the correlation is over trial positions
    or over single trials, and how many positions enter, is not stated; the means per position (the
    points plotted) are the main reading and single trials the variant.""","""Trial positions 1 to 7 enter, as plotted
    in Supplementary Fig. 3. Whether the correlation is over the seven means or over single trials is
    not stated; the means (the points the line is fitted to in the figure) are used, and single trials
    are shown as a variant.""")
a=s.index("    A claim of absence. The test is the p-value of the linear correlation"); b=s.index("- id: figs8-blank-rates")
s=s[:a]+"""    A claim of absence. The test is the p-value of the linear correlation of population firing rate
    with time (peer review file, response R2-3; "t-test for correlation", Supplementary Fig. 8 legend),
    for RS and FS neurons, false alarm and correct reject trials, Trials 1 to 3 and Trials 4 to 6. The
    trial groups and the window, 0.4 s before to 0.2 s after blank onset, are those of the panels of
    Supplementary Fig. 7. Reproduced when none of the eight has a positive slope at p < 0.05; a
    significant fall does not count, as the claim is of no increase (the panels show one, FS neurons on
    correct reject trials 1 to 3, p = 0.02). The legend describes panels a and b both as false alarm
    trials; the panels label b as correct reject trials. Whether the fitted line spans the whole window
    or only the time before onset is read from the figure, where it spans the whole; the time before
    onset is shown as a variant.
"""+s[b:]
r("""The window in which rates are taken is not stated; the readings are
    before and after blank onset.""","""The window in which rates are taken is not stated; the readings are
    the 0.4 s before blank onset, the 0.2 s after it, and both together (the span of Supplementary Fig.
    8). Which trials are used is not stated either; the readings are all blank trials, false alarms and
    correct rejects. Absence is judged on all blank trials over the whole span, with the others shown.""")
open(p,'w').write(s)
E
python $TMPDIR/e.py
T=paper/10.1038-s41467-020-14355-4.txt
python tools/claims_check.py claims/speed-2020.yaml $T; python tools/claims_check.py claims/speed-2020.yaml $T $TMPDIR/supp/41467_2020_14355_MOESM1_ESM.pdf.txt
grep -nE "—|\brather\b" claims/speed-2020.yaml; git diff --stat; ls -la claims/speed-2020.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/speed-2020.yaml` with 49 claims, and it's ready for the second reader. The supplement was not under `paper/`, so I fetched it, and it should be added there. Nothing was committed or pushed, and I did not open the dataset or its files.

**Text read**
- **Main paper:** the version of record (PMC6981183), including main text, legends and Methods. I viewed Figures 1 to 7 as images.
- **Supplement:** fetched from PubMed Central's open-access bucket. I read all the legends of Supplementary Figures 1 to 11 and viewed the panels of 3, 7, 8 and 10. I also read the peer review file and the reporting summary.
- **Code:** the paper links none. The archive describes the dataset as including the authors' figure code, so I did not read it. The file says that code should choose among the named readings wherever it settles an open detail.

**Counts**

| | Claims |
|---|---|
| Total | 49 |
| With a quote | 46 |
| Inferred, stated only in supplement legends | 3 |
| With statistics | 34 |
| With expected values | 36 |
| With a criterion | 48 |

The claim without a criterion (Fig. 1d) is settled by its expected values.

**Quote check:** every quote passes against the main text. That run still reports 2 problems: p = 0.16 and p = 0.31, which are printed only in the supplement. With the supplement's text added, it reports none.

**Details left open, with the readings named**
- **Trial number in a block:** position among all trials, or among correct trials.
- **"First to fifth" trials:** trials 1–3 against 4–6, or trial 1 against trial 5.
- **LFP response size:** early negative peak, or mean from 0.075 to 0.15 s.
- **Sample for each test:** blocks, sessions, neurons or single trials, depending on the claim.
- **d' and criterion:** how hit or false alarm rates of 0 or 1 are handled.
- **Spiking increase (Fig. 3c, 3d):** across trials, or inside against outside the receptive field.
- **Noise correlations:** what the 20 ms filter width means, and how the peak is defined.
- **Low-frequency power:** the time window used.
- **Contrast gain:** the error denominator and the curve form.
- **Membrane potential:** the tonic and spontaneous windows, and the sample.
- **Fano factor:** the counting window.

**Contradictions in the paper, recorded in the claims**
- The main text says RS neurons fit contrast gain better, but Supplementary Fig. 10b says response gain predicts them better.
- Fig. 1c calls d' "not significantly different from chance" with p < 0.01.
- The rise in membrane potential SD is given as 23%, but the printed values give 19%.
- A signed-rank test on 5 neurons cannot reach the reported p < 0.001.

**Missing from the paper**
- **Gamma band:** its limits are never given. The claim of no change across trials is marked `methods_underspecified` unless the authors' code fixes the band. The inside-against-outside gamma claim has the same gap.
- **Outside data:** the LFP-to-membrane-potential filter and the power-law fit rest on Haider et al. 2016, and the paper names no public deposit for either.
- **Prior study:** the paper cites Speed et al. 2019 for some methods, and I did not read it.

## End of run

32 turns, 7 minutes, $1.96 at API prices, result: success.
