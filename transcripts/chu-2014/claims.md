# chu-2014 · claims · run 50974227141

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -60; wc paper/*.txt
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
cat tools/claims_check.py
```

```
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

import html
import re
import sys
import unicodedata
from pathlib import Path

[... 93 more lines not kept]
```

**Agent calls Grep**

```json
{
 "pattern": "^#",
 "path": "docs/protocol.md",
 "output_mode": "content"
}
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
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper claims | head -80; wc paper/*; cat schemas/claims.schema.json; ls
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 36,
 "limit": 165
}
```

```
36	[`transcripts/<paper>/`](https://github.com/encorescience/encore-registry/tree/main/transcripts). Records are filed under the paper's
37	key, its first author's surname and year (`tingley-2021`; papers/keys.yaml),
38	and the datasets it is tested on are listed in `papers/datasets/<paper>.yaml`
39	([paper-first.md](paper-first.md)). A dataset's folder name is its identifier
40	on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
41	pipeline is described in [pipeline.md](pipeline.md).
42	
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
[... 145 more lines not kept]
```

**Agent calls Bash**

```bash
cat paper/pvc-5.data-description.txt; sed -n 1,900p paper/10.1016-j.visres.2014.01.008.txt | grep -v '^\s*$' | cut -c1-400
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.visres.2014.01.008.txt",
 "limit": 1500
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.visres.2014.01.008.txt",
 "offset": 1501,
 "limit": 1500
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/pvc-5.data-description.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/datasets/chu-2014.yaml; grep -n -A8 'chu-2014' papers/keys.yaml; head -60 claims/coen-cagli-2015.yaml; python -c "import fitz" ; which pdftoppm
```

```
Exit code 1
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1016/j.visres.2014.01.008
title: Tuning dissimilarity explains short distance decline of spontaneous spike correlation in macaque
  V1
datasets:
- archive: crcns
  id: pvc-5
  relation: primary
113:  10.1016/j.visres.2014.01.008: chu-2014
114-  10.1016/j.xcrp.2025.102660: semenov-2025
115-  10.1021/acschemneuro.5c00071: amjad-2025
116-  10.1021/acssensors.5c01093: tian-2025
117-  10.1021/jacs.9b03505: riefolo-2019
118-  10.1038/72910: knierim-2000
119-  10.1038/nature06713: kay-2008
120-  10.1038/nature11129: churchland-2012
121-  10.1038/nature11911: bouchard-2013
# Claims for Coen-Cagli, Kohn & Schwartz (2015), "Flexible gating of contextual influences in
[... 63 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.visres.2014.01.008.txt",
 "offset": 3000
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
which pdftoppm mutool gs convert; python -c "import pypdfium2" 2>&1 | tail -1; grep -n -i "supplement\|github\|http" paper/10.1016-j.visres.2014.01.008.txt | grep -v dx.doi.org/10.1016/j.visres.2014.01.008
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n -i "supplement[^.]*\(not supplied\|not under\|missing\|not provided\|was not\|is not\|were not\|not available\|not in paper\)" claims/*.yaml | cut -c1-260 | head -50; echo ----; grep -n -i "line number\|proof" claims/*.yaml | cut -c1-240 | head -20; echo ---; grep -rn -i "supplement" docs/*.md .github/workflows/papers.yml | cut -c1-260 | head -40
```

```
claims/aimon-2019.yaml:10:# Movies. The supplementary figures and movies were not supplied; their legends were read. S1 Data
claims/aksenov-2026.yaml:468:    reported. The supplement's statistics were not read.
claims/aksenov-2026.yaml:593:  - Open. The supplement (Figures S1 to S4, Lasso details) is not under paper/; figs4-no-total-synchronization rests on Figure S4, whose statistics were not read.
claims/allen-2026.yaml:965:  criterion: The supplementary GSEA results file the claim cites was not available to the reader.
claims/alonso-2020.yaml:195:  criterion: The supplement's legend is not in the text read. For each of the 36 models, the
claims/alonso-2020.yaml:357:    Parameters used in this study). The supplement's legend is not in the text read, so the
claims/alonso-2020.yaml:420:    C over 60 min and back) is the alternative reading, as the supplement's legend is not in
claims/alonso-2020.yaml:552:  - Open, the figure supplements' legends are not in paper/, so the temperatures and windows of figs2, figs3, fig2s1 and fig6s1 rest on the main text; the Figure 10B pie-chart counts are not recorded.
claims/arbabi-2023.yaml:14:# Scala) and the supplementary panels were not read, so features of Figure 4G that the text does not
claims/arbabi-2023.yaml:310:    in 2-variable-analysis.Rmd (m8). Reproduced when p < 0.05. The supplement with Figure S3 was not
claims/asari-2009.yaml:10:# printed in the text or a legend. The online supplement (Supplemental Figures S1 to S10) was not
claims/asari-2009.yaml:690:  criterion: The supplement was not supplied, so its figure and any numbers are not known. From
claims/asari-2009.yaml:717:  - Open. The online supplement (Supplemental Figures S1 to S10) was not supplied; figs1-silence-probe is written from the Methods alone and its measure and numbers are unknown. The main findings rest on the main text and do not need
claims/blasing-2022.yaml:12:# and [44] for eplimited cannot be identified). The supplement (S1 to S5 Figs) was not
c
[... 73 more lines not kept]
```

**Agent calls Bash**

```bash
grep -rn -i "chu-2014\|visres.2014.01.008" --include=*.yaml --include=*.md --include=*.yml . 2>/dev/null | grep -v node_modules | cut -c1-250 | head -20; python3 - <<'E'
import re,zlib
d=open('paper/10.1016-j.visres.2014.01.008.pdf','rb').read()
print(len(d), d.count(b'/Type /Page'), d.count(b'/Type/Page'), d.count(b'/EmbeddedFile'))
E
pip list 2>/dev/null | grep -i -E "pdf|mupdf|poppler|yaml"
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.visres.2014.01.008.pdf",
 "pages": "11-16"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 3960,3985p papers/manifest.yaml; cat papers/match/crcns-pvc-5.yaml; sed -n 1,40p claims/ashworth-2025.yaml
```

```
version: version of record
    source: PDF supplied by a person
    pdf: true
    supplements: 0
  - doi: 10.1371/journal.pbio.0030342
    status: stored
    version: version of record, PMC1233414 (open access)
    source: europepmc fullTextXML
    pdf: false
    supplements: 4
  crcns-pvc-5:
  - doi: 10.1016/j.visres.2014.01.008
    status: stored
    version: version of record
    source: PDF supplied by a person
    pdf: true
    supplements: 0
  crcns-pvc-8:
  - doi: 10.1038/nn.4128
    status: stored
[... 63 more lines not kept]
```

**Agent calls Bash**

```bash
which chromium chrome google-chrome firefox libreoffice inkscape qpdf node; ls node_modules | grep -i -E "pdf|canvas|playwright|puppeteer"; ls ~/.cache/ms-playwright 2>/dev/null; python3 -c "import PIL, matplotlib, numpy, scipy; print('ok')"
```

```
Exit code 1
/usr/bin/chromium
/usr/bin/google-chrome
/usr/bin/firefox
/opt/hostedtoolcache/node/22.24.0/x64/bin/node
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import PIL, matplotlib, numpy, scipy; print('ok')
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'PIL'
```

**Agent calls Bash**

```bash
cd "$PWD"; P="file://$PWD/paper/10.1016-j.visres.2014.01.008.pdf"; for p in 11 13 15 16; do timeout 60 chromium --headless=new --no-sandbox --user-data-dir=$TMPDIR/cr --window-size=1400,1850 --virtual-time-budget=8000 --screenshot=$TMPDIR/p$p.png "$P#page=$p&view=Fit&toolbar=0&navpanes=0" 2>&1 | tail -2; done; ls -la $TMPDIR; echo $TMPDIR
```

Result: not kept, because it reads the paper's text.

**Agent**

The renders came out blank, because the virtual clock fired before the PDF viewer painted. I'll retry once in real time, with the pages in parallel.

**Agent calls Bash**

```bash
P="file://$PWD/paper/10.1016-j.visres.2014.01.008.pdf"; for p in 12 13 15 16; do timeout 25 chromium --headless=new --no-sandbox --user-data-dir=$TMPDIR/cr$p --window-size=1400,1850 --timeout=9000 --screenshot=$TMPDIR/q$p.png "$P#page=$p&view=Fit&toolbar=0&navpanes=0" >/dev/null 2>&1 & done; wait; ls -la $TMPDIR/q*.png
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/head.txt <<'EOF'
# Claims for Chu, Chien & Hung (2014), "Tuning dissimilarity explains short distance decline of
# spontaneous spike correlation in macaque V1", Vision Research 96, 113-132,
# doi:10.1016/j.visres.2014.01.008, on CRCNS data set pvc-5.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
# protocol as stated in docs/protocol.md.
#
# Text read: paper/10.1016-j.visres.2014.01.008.txt, main text, Methods, tables and legends. Its
# header calls it the version of record; its pages are the publisher's "article in press" proof
# (4 February 2014, 20 pages). The proof's line numbers fall inside the sentences and words broken
# at a line end have lost their hyphen, so quotes are cut with "..." at line ends.
# Not read: the supplementary material (Figs S1 to S3), which is cited but not supplied. The main
# text carries every number used here and the whole Methods; only figs1-temporal-cutoff,
# figs2-evoked-vs-spontaneous, od-third-monkey and part of fig8-layer4-od lean on it, and each says
# so. No figure was seen: the PDF could not be rendered in this run (no poppler; Chromium gave blank
# pages). Figure claims rest on the legends, the Results and the text extracted from the figures.
# The data description (paper/pvc-5.data-description.txt) was read only to know what the data set
# is meant to hold; no claim or criterion comes from it.
# Code: the paper links none. It names only the deposit at http://crcns.org/.
# p-values printed as powers of ten (10^-5, 10^-10, 10^-18, 10^-30, and 1.4*e-07 in Figure 6I) have
# a garbled or unusual form in the text, so the checker reports them; they were confirmed by reading.
#
# Data the paper used (Sections 2.1 to 2.4). Two Formosan macaques (Macaca cyclopis), M1 and M2,
# light thiopental anesthesia with muscle relaxant; a third monkey (M3) for histology and for an array placed
# across ocular dominance (OD) columns. 64-site arrays, 8 shanks by 8 sites, 0.2 mm spacing, 1.4 by
# 1.4 mm, normal to the V1 surface; in M1 and M2 along OD columns. Single units sorted with
# superparamagnetic clustering. 118 units (68 in M1, 50 in M2) and 3503 pairs (2278, 1225).
# Blocks: 15 min spontaneous activity with the screen off, recorded before the tuning blocks; OD
# (drifting color squarewave gratings to each eye, 4 orientations, 2 s on and 2 s off, 10 repeats);
# flashed static Gabors (8 spatial frequencies, 8 phases, 4 orientations, 20 repeats); binary
# m-sequence checkerboard (32 by 32, 0.22 deg, 42.5 Hz); color patches (8 hues, 4 luminances, 20
# repeats).
#
# Method fixed by the paper and used throughout ("the standard method" in the criteria):
# - Units: at least 500 spikes in the 15 min of spontaneous activity and a significant receptive
#   field in spike-triggered analysis (2.4.1).
# - CCH: 1 ms bins, -150.5 to 150.5 ms, coincidences divided by sqrt(N1 N2) (2.4.3).
# - Significance: 2020 jitters of the spike train with a 50 ms window; a pair is significant when
#   the CCH exceeds the per-bin maximum of the 2020 jitters in a bin within -50.5 to 50.5 ms
#   (2.4.3). Correlation probability (CP) is significant pairs / tested pairs. Correlation strength
#   (CS) is the peak within -50.5 to 50.5 ms of the CCH minus the jitter median, significant pairs
#   only (2.4.3, 3.3).
# - Factors: x1 OD similarity, 1 - |ODindexA - ODindexB| with ODindex = (rI - rC)/(rI + rC) from
#   evoked rates at 0.05 to 2.05 s, baseline -150 to -50 ms (2.4.4); x2 SF/phase/orientation, Pearson
#   correlation of the 256 evoked responses at 40 to 70 ms less the 0 to 30 ms baseline (2.4.5); x3
#   STRF, Pearson correlation of the two STAs over frames 2 to 4, 47 to 94 ms before the spike
#   (2.4.6); x4 color, Pearson correlation of the 32 evoked responses at 40 to 130 ms less the 0 to
#   30 ms baseline (2.4.7); x5 horizontal distance in mm (0 to 1.4 in steps of 0.2; 3.1.5).
# - GLM: logistic for significance (Eq. 1), linear on the natural log of CS (Eq. 2; the log is
#   natural since the prediction is defined as exp of the sum), with an offset per monkey (2.4.8).
# - Explained variance (EV): Eq. 6 on held-out pairs (Efron's pseudo R2 for CP; for CS the
#   prediction is exp of the sum, compared with the untransformed strength), averaged over random
#   splits within each animal. Cell cross-validation (the paper's main one) trains on pairs among half of the
#   cells and tests on pairs among the rest; pair cross-validation trains on 70% of pairs (2.4.10).
#
# Tolerances. The paper's plus or minus values for EV are SEMs over random splits. A faithful rerun
# draws new splits and would often miss one SEM, so the tolerance is the larger of 10% and two SEMs.
# Where 10% is finer than the printed digits, it is half of the last printed digit.
#
# Details the paper leaves open. O1 and up are cited by number in the criteria.
# - O1, the pair set. 2278 and 1225 are all the pairs that 68 and 50 units can form (68*67/2 and
#   50*49/2), yet 2.4.3 says that pairs from the same channel were not analyzed and 2.2 that 101
#   pairs of 3503 were excluded as double detections. Readings: (a) all 3503 pairs, as every reported
#   n implies; (b) without same-channel pairs; (c) without same-channel pairs and the 101.
# - O2, the number of splits. 200 (2.4.10, for EV) or 20 (2.4.10 and 2.4.11 for the AUC and
#   shuffling; Figs 9, 10 and 11). 200 is used for EV and 20 where a test's n is given as 20.
# - O3, the source of the beta coefficients in Tables 1 and 3. Readings: (a) the mean over the training
#   fits of the cell cross-validation; (b) one fit to all pairs of the monkey.
# - O4, the p-value of a factor "with cross-validation" (3.5.3), which no section defines. Readings:
#   (a) the coefficient's p-value in the training fits, its median over splits; (b) a z-test of the
#   coefficient, its mean over splits divided by its SD over splits, the form 2.4.10 gives for the
#   AUC; (c) the same z-test on the held-out EV against 0.
# - O5, one model per monkey or both together. 2.4.8 gives an offset for each monkey, Tables 1 and
#   3 give coefficients per monkey, Table 2 one likelihood for both. Per monkey is used except for
#   Table 2.
# - O6, the jitter's details: spikes redrawn within fixed 50 ms windows or moved at random by up to
#   25 ms either way; one train of the pair jittered ("the spike train") or both. 2.4.3 cites Smith & Kohn (2008).
EOF
cat > $TMPDIR/c.yaml <<'EOF'
schema_version: 2
paper: doi:10.1016/j.visres.2014.01.008
claims:
- id: sample-units-pairs
  statement: Of 195 sorted units, 169 fired at least 500 spikes in 15 min of spontaneous activity (107 of 117 in M1, 62 of 78 in M2), and 118 of these also had significant receptive fields (68 in M1, 50 in M2), giving 3503 cell pairs (2278 in M1, 1225 in M2).
  source: Section 2.4.1, Selection criterion for neurons in GLM; Results, paragraph 1
  quote: further reduced to 118 units (68 in M1, 50 in M2) that had ... yielding 3503 cell pairs ... (2278 in M1, 1225 in M2) in the final analysis
  expected:
  - {quantity: M1 units with at least 500 spontaneous spikes, value: 107, tolerance: 10.7, unit: units}
  - {quantity: M2 units with at least 500 spontaneous spikes, value: 62, tolerance: 6.2, unit: units}
  - {quantity: M1 units in the final analysis, value: 68, tolerance: 6.8, unit: units}
  - {quantity: M2 units in the final analysis, value: 50, tolerance: 5, unit: units}
  - {quantity: M1 pairs, value: 2278, tolerance: 227.8, unit: pairs}
  - {quantity: M2 pairs, value: 1225, tolerance: 122.5, unit: pairs}
  criterion: Counts after the two selections of 2.4.1. The pair counts are judged under the readings of O1. How a receptive field is found significant is given for the STC (above the 95th percentile of the variance explained after shuffling the stimulus sequence, 2.4.6) and not for the STA, which is open; the readings are (a) the same shuffle and percentile applied to the STA and (b) the unit set the authors kept, where it is recorded.
- id: double-detections
  statement: Of 3503 pairs tested, 101 (2.8%) had the narrow 1 ms cross-correlation peak taken as a possible double detection of one unit on two channels.
  source: Section 2.2, Electrophysiology, last paragraph
  quote: Of 3503 pairs tested, 101 (2.8%) ... were excluded as possible cases of multiple detection because they ... had narrow 1 ms peaks
  expected:
  - {quantity: pairs flagged as double detections, value: 101, tolerance: 10.1, unit: pairs}
  criterion: Section 2.2's rule on the 1 ms cross-correlogram, B0 > B(1) + B(-1) and B0 > 0.05 coincidences per spike pair, where B0 is the bin at 0, -1 or 1 ms (any of the three) and the others are its two neighbors. "Per spike pair" is read as the normalization of 2.4.3, division by sqrt(N1 N2). The block is not named; the spontaneous block is used, the one the correlations come from.
- id: figs1-temporal-cutoff
  statement: The high temporal frequency cutoff differs between the input layer (layer 4) and the output layers of V1, responses at high temporal frequency being missing outside layer 4.
  source: Section 2.4.2, Identification of cortical layers, paragraph 2; Figure S1D to S1H; Figure 8 legend
  quote: and found a difference in the high ... frequency cutoff between input and output layers
  criterion: Gratings at 1.7, 3.5, 7, 14 and 28 Hz (2.4.2). The paper gives no measure or test in the main text and Figure S1 was not supplied, so the method is open. Judged on the Figure 8 legend, which puts layer 4 at depths of about 1.0 and 1.2 mm "based on the lack of responses in other layers at high temporal frequencies". Reproduced when responses at the highest frequencies are found at those depths and not at the others.
- id: fig1de-od-depth
  statement: Ocular dominance is broadly distributed at each cortical depth in both monkeys, with a bias toward the contralateral eye that is greatest at 1.0 to 1.2 mm.
  source: Figure 1D and 1E; Results 3.1.1, Ocular dominance
  quote: The distribution was broad at each cortical depth (from 0.2 mm down to 1.6 mm, boxes show quartiles and extremes), with a bias towards contralateral units at 1.0–1.2 mm
  criterion: The OD index of 2.4.4 (negative is contralateral) per unit, by contact depth, per monkey. No test is given. Reproduced when, in both monkeys, the median OD index over all units is below 0 and the depth with the lowest median is 1.0 or 1.2 mm; partially reproduced when this holds in one monkey, or when the overall bias holds in both and the depth in neither.
- id: fig1f-od-similarity-skew
  statement: The OD similarity of cell pairs is skewed toward 1 (similar ocular dominance) but covers a broad range.
  source: Figure 1F; Results 3.1.1, Ocular dominance
  quote: was skewed toward 1 (both cells had similar OD) but included a ... broad range of similarities across the two monkeys (Fig. 1F)
  criterion: OD similarity of 2.4.4 over the 3503 pairs (O1). No measure is given for either word. Reproduced when the distribution has negative skewness with its histogram mode in the bins nearest 1, and has pairs both above and below 0.
- id: fig2g-3g-4h-unimodal-similarities
  statement: The pairwise similarities of SF/phase/orientation tuning, STRF and color tuning are each unimodally and broadly distributed.
  source: Results 3.2, Conversion to tuning similarity indices for the GLM; Figures 2G, 3G and 4H
  quote: tuning similarity indices were unimodally distributed. A few were ... skewed due to the placement of the electrode array
  criterion: x2, x3 and x4 of the standard method over the 3503 pairs (O1). The paper judges by eye from histograms and names no test. Reproduced when the histogram of each has a single peak. The histogram bins are not given; a standard choice is stated by the author and shown with a second width.
- id: strf-sta-stc-counts
  statement: Of the 118 cells with a significant STA or STC (70% of the cells), 81 (69%) had no significant STC and 37 (31%) had at least one.
  source: Results 3.1.3, Spatiotemporal receptive field (STRF), paragraph 2
  quote: 69% (81/118) were cells with no significant STC ... and 31% (37/118) were cells with at least one
  expected:
  - {quantity: cells with no significant STC, value: 81, tolerance: 8.1, unit: cells}
  - {quantity: cells with at least one significant STC, value: 37, tolerance: 3.7, unit: cells}
  criterion: STA and STC over 6 frames of 23.5 ms before the spike (141 ms); an STC eigenvector is significant when its explained variance exceeds the 95th percentile after shuffling the stimulus sequence, and STCs beyond the second are ignored (2.4.6). The number of shuffles is not given; a standard choice does. Whether the threshold is per eigenvalue rank (the Figure 3B legend shows a 5 to 95 percentile band for each rank) or on the largest eigenvalue is open, and both are run.
- id: color-tuned-cells
  statement: Of 118 cells, 36 (31%) were tuned to hue, 38 (32%) to luminance and 7 (6%) to the interaction of hue and luminance.
  source: Results 3.1.4, Chromatic and luminance preference, paragraph 2
  quote: Overall, 36/118 cells (31%) were tuned to hue, ... 38/118 cells (32%) to luminance, and 7/118 cells (6%)
  expected:
  - {quantity: cells tuned to hue, value: 36, tolerance: 3.6, unit: cells}
  - {quantity: cells tuned to luminance, value: 38, tolerance: 3.8, unit: cells}
  - {quantity: cells tuned to the interaction, value: 7, tolerance: 0.7, unit: cells}
  criterion: ANOVA per cell with hue (8) and luminance (4) and their interaction, on the color responses of 2.4.7 (40 to 130 ms less baseline) over the 20 repeats. The paper says only "ANOVA"; that the interaction is counted makes it two-way. The alpha level is not given; p < 0.05, the paper's level elsewhere (2.4.9), is an assumption.
- id: fig4fg-hue-luminance-preference
  statement: Preferred luminance is biased toward darker colors, and the distributions of preferred hue and luminance are similar in the two monkeys.
  source: Results 3.1.4, Chromatic and luminance preference, paragraph 2; Figure 4F and 4G
  quote: including a ... bias toward darker colors (Fig. 4G) ... Both chromatic and luminance histograms were similar across ... the two monkeys
  criterion: Preferred hue from a cosine fit to the hue responses at the cell's preferred luminance (Figure 4F legend); preferred luminance from the same response array. How the preferred luminance is chosen is open; the readings are (a) the luminance of the largest single response and (b) the luminance with the largest mean over hues. The legend has N = 124 cells, the Results 118; both sets are shown where they exist. No test is given. Reproduced when more cells prefer the two luminances at or below the background (27.8 and 23.4 cd/m2) than the two above it, in each monkey. The likeness of the monkeys has no stated test and is reported, not judged.
- id: fig5-similarity-declines-with-distance
  statement: The similarity of SF/phase/orientation tuning, STRF and color tuning declines with horizontal cortical distance in both monkeys, and OD similarity does not vary with distance.
  source: Figure 5; Results 3.1.5, Horizontal distance
  quote: Except for ocular dominance (A and B), most tuning similarities decline with horizontal cortical distance in both monkeys.
  criterion: x1 to x4 against x5 of the standard method, per monkey (O1). The paper shows boxplots and says "on average"; it names no test. Reproduced when, in both monkeys, the Pearson correlation with distance (the measure of Figure 10A and 10B) is negative for x2, x3 and x4 and closer to 0 for x1 than for any of them; partially reproduced when this holds in one monkey, or for two of the three tunings in both.
- id: firing-rates
  statement: Mean firing rate was 9.9 sp/s in M1 and 4.3 sp/s in M2.
  source: Results 3.3, paragraph 5; Section 2.4.8
  quote: (9.9 ± 0.1 sp/s in M1, 4.3 ± 0.1 sp/s in M2)
  expected:
  - {quantity: M1 mean firing rate, value: 9.9, tolerance: 0.99, unit: sp/s}
  - {quantity: M2 mean firing rate, value: 4.3, tolerance: 0.43, unit: sp/s}
  criterion: The paper does not say what the plus or minus 0.1 is, so the tolerance is 10%. The block and the averaging are open. Readings are the rate in the spontaneous block averaged over (a) the 118 units, (b) the 169 units with at least 500 spikes, or (c) pairs, each pair giving the mean of its two units.
- id: figs2-evoked-vs-spontaneous
  statement: Spike correlation strengths of the same pairs are highly correlated between visually evoked and spontaneous activity (r = 0.67 in M1, 0.54 in M2).
  source: Results, paragraph 1; Figure S2
  quote: Spike correlation strengths were highly ... correlated between visually evoked and spontaneous conditions ... r = 0.67 ... r = 0.54
  statistics:
  - {about: M1, test: Pearson correlation of log spike correlation strengths, statistic: r = 0.67, p: 1.0e-10, p_relation: "<"}
  - {about: M2, test: Pearson correlation of log spike correlation strengths, statistic: r = 0.54, p: 1.0e-10, p_relation: "<"}
  expected:
  - {quantity: M1 Pearson r, value: 0.67, tolerance: 0.067}
  - {quantity: M2 Pearson r, value: 0.54, tolerance: 0.054}
  criterion: Pearson correlation over pairs of log CS (standard method) in an evoked block against the spontaneous block. Figure S2 was not supplied, and the main text does not name the evoked block or the pairs. Readings for the block are (a) the OD block, the one the Discussion (4.4) uses for evoked correlations, and (b) each other tuning block; for the pairs, (a) those significant in both blocks and (b) all with a positive strength in both. 
- id: fig7-significant-fraction
  statement: Fast spike correlation was significant in 404 of 2278 pairs in M1 (18%) and 778 of 1225 pairs in M2 (64%).
  source: Figure 7 legend; Results 3.5.2, Correlation strength
  quote: 404/2278 pairs, 18% ... 778/1225, 64%
  expected:
  - {quantity: M1 significant pairs, value: 404, tolerance: 40.4, unit: pairs}
  - {quantity: M2 significant pairs, value: 778, tolerance: 77.8, unit: pairs}
  criterion: Significant pairs by the standard method, under the readings of O1 and O6.
- id: fig7-height-vs-significance
  statement: Correlogram peak height and correlation significance were more strongly associated in M1 than in M2.
  source: Figure 7 legend
  quote: Correlogram peak height and correlation significance were more strongly associated in M1 than in M2.
  criterion: Jitter-corrected peak height of all tested pairs against their binary significance, per monkey. The paper names no measure of the association. Readings are (a) the point-biserial (Pearson) correlation of height with significance and (b) the area under the ROC curve of height for significance, the measure 2.4.10 uses for binary significance. Reproduced when M1 has the higher value.
- id: fig6hi-raw-peak-declines
  statement: The raw CCH peak height of significant pairs declines with horizontal cortical distance in both monkeys.
  source: Figure 6H and 6I; Results 3.3, paragraph 3
  quote: Raw CCH peak height declined with horizontal cortical distance for both monkeys. Plots include significant pairs only.
  statistics:
  - {about: M1, test: correlation of raw CCH peak height with distance, statistic: r = -0.1, p: 0.05, n: 404 significant pairs}
  - {about: M2, test: correlation of raw CCH peak height with distance, statistic: r = -0.18, p: 1.4e-7, n: 778 significant pairs}
  expected:
  - {quantity: M1 correlation r, value: -0.1, tolerance: 0.05}
  - {quantity: M2 correlation r, value: -0.18, tolerance: 0.018}
  criterion: Correlation over significant pairs of the raw CCH peak (before jitter correction, within -50.5 to 50.5 ms) with x5. The r and p are text in the figure, which was not seen; the first printed is given to M1, which the p-values support (404 and 778 pairs). The type of correlation is not named; Pearson, the only one the paper names, is used. The M1 tolerance is half the last printed digit. Reproduced when r is negative with p at or below 0.05 (as printed for M1) and within tolerance in both monkeys; partially reproduced when both are negative at that level and a value is outside.
- id: fig6jk-cp-declines
  statement: Correlation probability declines with horizontal cortical distance in both monkeys (R = -0.9).
  source: Results 3.3, paragraph 4; Figure 6J and 6K
  quote: Correlation probability declined with distance in both monkeys ... (Fig. 6J and K, for M1 and M2 resp., both R = ... p < 0.001 based ... on mean correlation probability)
  statistics:
  - {about: M1, test: correlation of mean correlation probability with distance, statistic: R = -0.9, p: 0.001, p_relation: "<"}
  - {about: M2, test: correlation of mean correlation probability with distance, statistic: R = -0.9, p: 0.001, p_relation: "<"}
  expected:
  - {quantity: M1 correlation R, value: -0.9, tolerance: 0.09}
  - {quantity: M2 correlation R, value: -0.9, tolerance: 0.09}
  criterion: CP at each of the 8 distances (0 to 1.4 mm) from random subsamples of 64 pairs per distance in M1 and 40 in M2 (Figure 6 legend), correlated with distance (Pearson). The number of subsamples averaged is not given; a standard large number does, and the seed is stated. Readings of "mean correlation probability" are (a) the mean over subsamples at each distance, 8 points, and (b) CP of all pairs at each distance, 8 points. Reproduced when both monkeys have R within tolerance and p < 0.001; partially when R is negative with p < 0.05 in both.
- id: fig6lm-cs-weak-decline
  statement: Correlation strength is weakly correlated with horizontal distance in M1 (p = 0.02) but not in M2 (p = 0.11).
  source: Figure 6L and 6M legend; Results 3.3, paragraph 4
  quote: Correlation strength (correlogram peak height) was weakly correlated with distance in M1 (p = 0.02) but not M2 (p = 0.11).
  statistics:
  - {about: M1, test: correlation of correlation strength with distance, p: 0.02}
  - {about: M2, test: correlation of correlation strength with distance, p: 0.11}
  criterion: Correlation of CS with x5 over significant pairs, Pearson as for Figure 6H and 6I (not named). Open are whether CS is log-transformed (Section 2.4.8 fits its log; the figure's axis labels run 0.0002, 0.001, 0.01, 0.02, which suggests a log axis) and whether the pairs are all significant ones or those in the subsamples of the Figure 6 legend; each is run. Reproduced when M1 has a negative correlation with p < 0.05 and M2 has p > 0.05; partially reproduced when one of the two holds.
- id: fig8-od-pair-types
  statement: Many significant pairs are contra-contra, with slightly more contra-binocular than binocular-binocular pairs, while neither CP nor CS varies strongly across OD pairings.
  source: Results 3.4; Figure 8A, 8F and 8K
  quote: many significant pairs are ... with slightly more contra–binoc pairs than binoc–binoc ... pairs (Fig. 8A) ... Neither CP nor CS varied strongly across ... the range of OD interactions tested
  criterion: Significant pairs, CP and mean CS for each pairing of OD preference (Figure 8 legend). The limits between contralateral, binocular and ipsilateral are not in the text or legend and may be read from the axes of Figure 8, not seen here. Readings are (a) the bins of the figure's axes and (b) three equal parts of the OD index range from -1 to 1. Whether the monkeys are pooled is open and both are shown. Reproduced when contra-contra has the most significant pairs, and contra-binocular more than binocular-binocular. "Varied strongly" has no measure or test, so the ranges of CP and CS over pairings are reported, not judged.
- id: fig8-layer4-od
  statement: In layer 4, the number of significant pairs, CP and CS are dominated by contralateral input (contra-contra and contra-binocular pairs), so that OD matters for spike correlation there.
  source: Results 3.4; Figure 8B, 8G and 8L; Discussion 4.2, paragraph 2
  quote: When we analyzed only ... layer 4 (both cells within layer 4), OD was clearly a factor for the ... number of significant pairs (Fig. 8B), CP (Fig. 8G), and CS (Fig. 8L).
  criterion: As fig8-od-pair-types, for pairs with both cells at depths 1.0 and 1.2 mm, layer 4 in the Figure 8 legend. No test is given. Reproduced when contra-contra and contra-binocular are the two pairings with the highest count of significant pairs, the highest CP and the highest mean CS; partially reproduced for one or two of the three measures. The paper says that a third monkey confirms this (Figure S3, not supplied).
- id: fig8-color-pairs
  statement: Gray-gray pairs give the most significant pairs because color-insensitive cells are prevalent, but CP is higher for color-color pairs; the pattern is similar in layer 4.
  source: Results 3.4, paragraph 2; Figure 8C, 8D, 8H, 8I, 8M and 8N
  quote: higher number of significant pairs for gray–gray interactions ... CP is higher for color–color pairs (Fig. 8H)
  criterion: Color sensitivity from the contrast ratio of responses to achromatic and isoluminant drifting gratings, a block tested in one monkey only (Figure 8 legend). The limit between color and gray cells is not given; the readings are (a) the bins of the axes of Figure 8, not seen here, and (b) the ratio's sign. Reproduced when, over all layers, gray-gray has the most significant pairs and color-color a higher CP than gray-gray; the same comparison in layer 4 (1.0 and 1.2 mm) is reported. CS is reported and not judged, as the paper contradicts itself, "similar" across color-gray interactions in Results 3.4 and higher between color-color pairs in Discussion 4.4.
- id: fig8-depth
  statement: The number of significant pairs, CP and CS are higher for pairs at similar cortical depths, particularly near layer 4.
  source: Results 3.4, paragraph 2; Figure 8E, 8J and 8O
  quote: spike correlation are higher for pairs of neurons at similar depths, ... particularly near layer 4 (Fig. 8E, J, and O)
  criterion: The three measures by the depths of the two cells (contact depth, 0.2 mm steps). No test is given and "similar" is not defined. Readings are (a) the same depth against all others and (b) depths up to 0.2 mm apart, the paper's limit for "within-row" (2.4.11), against all others. Reproduced when CP, mean CS and the number of significant pairs per depth bin are all higher for similar depths, and the highest CP among them lies at 1.0 or 1.2 mm; partially reproduced when only the first part holds. Monkeys are shown apart and pooled, as the paper does not say which is plotted.
- id: fig9ac-cp-explained-variance
  statement: The combined logistic GLM explains 13.6% of the variance in correlation probability in M1 and 8.6% in M2 (Efron's pseudo R2, cross-validated across cells).
  source: Results 3.5.1, Correlation probability, paragraph 1; Figure 9A and 9C
  quote: The GLM predicted about 13.6 ± 0.5% of the variance in correlation ... probability in M1 and 8.6 ± 0.3% in M2
  expected:
  - {quantity: M1 explained variance of CP, value: 13.6, tolerance: 1.36, unit: percent}
  - {quantity: M2 explained variance of CP, value: 8.6, tolerance: 0.86, unit: percent}
  criterion: The standard method with all five factors (K = 5, Figure 9 legend), cell cross-validation, one model per monkey, under the readings of O1.
- id: cp-goodness-of-fit
  statement: The logistic model fits correlation probability about equally well in the two monkeys, with a non-significant Hosmer-Lemeshow test in each.
  source: Results 3.5.1, Correlation probability, paragraph 1
  quote: the goodness of fit (GOF) was similar across the two monkeys ... 11.38, p = 0.18 for M1 ... 13.34, p = 0.10 for M2
  statistics:
  - {about: M1, test: Hosmer-Lemeshow test, statistic: chi2 = 11.38, p: 0.18}
  - {about: M2, test: Hosmer-Lemeshow test, statistic: chi2 = 13.34, p: 0.10}
  criterion: A claim of absence, judged on the Hosmer-Lemeshow test of the five-factor logistic model per monkey. The number of groups is not stated; the printed chi2 and p agree with 8 degrees of freedom, that is ten groups. The Figure 9 legend says that goodness of fit was computed "by cross-validating across cells", so the test is made on held-out pairs, taking the median over splits; the test on the fit to all pairs is a variant. Reproduced when p > 0.05 in both monkeys.
- id: fig9bd-auc-above-chance
  statement: The GLM predicts which pairs are significantly correlated better than chance, with an area under the ROC curve of 0.69 in M1 and 0.63 in M2 across cells (0.70 and 0.65 across pairs).
  source: Results 3.5.1, Correlation probability, paragraph 2; Figure 9B and 9D
  quote: The area under the curve (AUC) was significantly higher than ... 0.69 and 0.70 for cell- and pair-wise cross-validation, ... 0.63 and 0.65, resp.
  statistics:
  - {about: AUC against 0.5 in both monkeys and both cross-validations, test: z-test, p: 1.0e-5, p_relation: "<", n: 20 resamples of the cross-validation}
  expected:
  - {quantity: "M1 AUC, cell cross-validation", value: 0.69, tolerance: 0.069}
  - {quantity: "M1 AUC, pair cross-validation", value: 0.70, tolerance: 0.07}
  - {quantity: "M2 AUC, cell cross-validation", value: 0.63, tolerance: 0.063}
  - {quantity: "M2 AUC, pair cross-validation", value: 0.65, tolerance: 0.065}
  criterion: ROC of the held-out significance against the predicted probability, five-factor model; z is the mean AUC minus 0.5 divided by the SD of the AUC over 20 resamples (2.4.10). Reproduced when all four AUCs are within tolerance with p < 0.05 by this test; partially reproduced when all four are significant and one or more is outside.
- id: fig9bd-auc-above-shuffled
  statement: The AUC is higher than expected from columnar or laminar organization alone, as modeled by shuffling within penetration (0.57 in M1, 0.54 in M2) and within row (0.53 and 0.52).
  source: Results 3.5.1, Correlation probability, paragraph 2; Figure 9B and 9D
  quote: It was also significantly higher than expected from ... columnar or layer-specific organization, based on vertical ... 0.53 for vertical and horizontal, resp. ... 0.54 and 0.52, resp.
  statistics:
  - {about: AUC of the model against each shuffling in both monkeys, test: two-tailed t-test, p: 1.0e-10, p_relation: "<", n: 20 cell-wise cross-validations}
  expected:
  - {quantity: "M1 AUC, vertical (within-penetration) shuffling", value: 0.57, tolerance: 0.057}
  - {quantity: "M1 AUC, horizontal (within-row) shuffling", value: 0.53, tolerance: 0.053}
  - {quantity: "M2 AUC, vertical (within-penetration) shuffling", value: 0.54, tolerance: 0.054}
  - {quantity: "M2 AUC, horizontal (within-row) shuffling", value: 0.52, tolerance: 0.052}
  criterion: Shuffling of 2.4.11. Each pair's significance and strength are replaced by those of another pair, whose neurons come from the same or an adjacent shank (within 0.2 mm horizontally) and have mean rates within 5 sp/s of the originals; within row, the limit is 0.2 mm vertically. 20 cell cross-validations of each, t-test between the two sets of AUCs. The Figure 9 legend calls the test paired and 2.4.11 only "a t-test"; both are run. Reproduced when the model's AUC is higher than each shuffled AUC at p < 0.05 in both monkeys and the shuffled AUCs are within tolerance; partially reproduced when only the comparisons hold.
- id: cs-explained-variance
  statement: The combined logarithmic GLM explains 14.2% of the variance in correlation strength in M1 and 12.9% in M2, cross-validated across cells.
  source: Results 3.5.2, Correlation strength, paragraph 1
  quote: For correlation strength (M1 404 pairs, M2 778 pairs, significant ... pairs only), the total explained variance ... 14.2 ± 0.5% in M1 and 12.9 ± 0.3% in M2
  expected:
  - {quantity: M1 explained variance of CS, value: 14.2, tolerance: 1.42, unit: percent}
  - {quantity: M2 explained variance of CS, value: 12.9, tolerance: 1.29, unit: percent}
  criterion: The standard method with all five factors on significant pairs, cell cross-validation, one model per monkey, under the readings of O1. Eq. 6 is computed with the prediction as exp of the sum (2.4.8); R2 on the log scale is a variant.
- id: cs-shuffled-near-chance
  statement: Within-penetration shuffling brings the explained variance of correlation strength to near chance (0.46% in M1, 0.48% in M2), significantly below that with the actual tunings.
  source: Results 3.5.2, Correlation strength, paragraph 2
  quote: prediction to near chance (total explained variance = 0.46% and ... 0.48% for M1 and M2, resp.) and was significantly worse than
  statistics:
  - {about: "M1, shuffled against actual tunings", test: t-test, p: 1.0e-30, p_relation: "<", n: 20 cross-validations of each}
  - {about: "M2, shuffled against actual tunings", test: t-test, p: 1.0e-18, p_relation: "<", n: 20 cross-validations of each}
  expected:
  - {quantity: "M1 explained variance of CS, shuffled", value: 0.46, tolerance: 0.046, unit: percent}
  - {quantity: "M2 explained variance of CS, shuffled", value: 0.48, tolerance: 0.048, unit: percent}
  criterion: The vertical shuffling of 2.4.11 (see fig9bd-auc-above-shuffled) on the model of cs-explained-variance, 20 cross-validations of each and a t-test between them. Reproduced when the shuffled EV is lower at p < 0.05 in both monkeys and the values are within tolerance; partially reproduced when only the test holds, which carries the finding.
- id: pair-cv-slightly-better
  statement: Cross-validation across pairs, which lets cells be reused, performs only slightly better than cross-validation across cells.
  source: Results 3.5, paragraph 1; Figure 9B and 9D
  quote: training on some pairs, testing on other pairs, but allowing for ... re-use of the same cells) only slightly increased performance
  criterion: EV and AUC of the five-factor model under the two cross-validations of 2.4.10. No size or test is given for "slightly"; the printed AUCs differ by 0.01 in M1 and 0.02 in M2. Reproduced when the mean AUC is higher across pairs in both monkeys, by no more than 0.02 with the 10% tolerance of the AUCs in fig9bd-auc-above-chance; the EV differences are reported.
- id: table1-od-non-significant
  statement: OD similarity is the least predictive factor and is not significant for either correlation probability or correlation strength in either monkey.
  source: Results 3.5.3, Beta coefficients, paragraph 1; Table 1; Results 3.5.4, last paragraphs
  quote: (OD) was the least predictive of all factors tested and was non-sig ... nificant for both correlation probability and correlation strength
  statistics:
  - {about: "OD in the single-factor model, CP and CS, both monkeys", test: single-factor GLM, p: 0.2, p_relation: ">"}
  criterion: A claim of absence, judged on the OD coefficient of the single-factor GLMs. The paper gives p > 0.2 (3.5.4), the screening level of 2.4.9, without naming the test of the coefficient; the p-value of the GLM coefficient is used, and the readings of O4 are shown. Reproduced when p > 0.2 for CP and CS in both monkeys; not reproduced when any is at or below 0.05; partially reproduced between.
- id: od-third-monkey
  statement: In a third monkey with the array across OD columns, OD similarity is not related to correlation probability (p = 0.2) and is weakly related to correlation strength (R2 = 0.008, p = 0.017).
  source: Results 3.5.3, Beta coefficients, paragraph 1; Discussion 4.2, paragraph 4; Figure S3
  quote: nificant relationship between OD and correlation probability ... (p = 0.2) and a weak but significant relationship for correlation ... = 0.008 cross-validated across cells, p = 0.017
  statistics:
  - {about: CP, test: single-factor GLM, p: 0.2}
  - {about: CS, test: single-factor GLM, statistic: R2 = 0.008, p: 0.017}
  expected:
  - {quantity: third monkey explained variance of CS by OD, value: 0.008, tolerance: 0.0008}
  criterion: Single-factor GLMs of the standard method on the third monkey, whose unit and pair counts the main text does not give (Figure S3 was not supplied). The test behind the p-values is open as in O4. Reproduced when p > 0.05 for CP, and for CS p < 0.05 with R2 within tolerance; partially reproduced when the two p-values fall so and R2 does not.
- id: table1-cp-single-factor-variance
  statement: Taken singly, SF/phase/orientation, STRF and color similarity each explain 2.2 to 6.5% of the variance in correlation probability, and horizontal distance less than 1%.
  source: Table 1 (explained variance of single factor, CP); Results 3.5.3, paragraph 2
  quote: Correlation probability was significantly associated with other ... receptive field properties including spatial frequency, phase, ... tation, STRF, and full field color similarity, explaining 2.2–6.5% of ... the variance
  expected:
  - {quantity: M1 SF/phase/orientation, value: 2.2, tolerance: 0.22, unit: percent}
  - {quantity: M2 SF/phase/orientation, value: 2.5, tolerance: 0.4, unit: percent}
  - {quantity: M1 STRF, value: 6.5, tolerance: 0.65, unit: percent}
  - {quantity: M2 STRF, value: 4.0, tolerance: 0.4, unit: percent}
  - {quantity: M1 color, value: 4.6, tolerance: 0.8, unit: percent}
  - {quantity: M2 color, value: 3.2, tolerance: 0.4, unit: percent}
  - {quantity: M1 horizontal distance, value: 0.8, tolerance: 0.2, unit: percent}
  - {quantity: M2 horizontal distance, value: 0.6, tolerance: 0.2, unit: percent}
  criterion: Single-factor logistic GLMs, cell cross-validation, one model per monkey, under the readings of O1. Reproduced when all eight values are within tolerance; partially reproduced when the three tunings each have p < 0.05 in both monkeys (O4) and explain more than distance does.
- id: table1-cs-single-factor-variance
  statement: Taken singly, color, SF/phase/orientation and STRF similarity explain 3.2 to 8.0% of the variance in correlation strength, and OD and horizontal distance are not significant.
  source: Table 1 (explained variance of single factor, CS); Results 3.5.3, paragraphs 2 and 3
  quote: was the best predictor of correlation strength (5.6–8.0% explained
  expected:
  - {quantity: M1 SF/phase/orientation, value: 4.4, tolerance: 1.6, unit: percent}
  - {quantity: M2 SF/phase/orientation, value: 4.8, tolerance: 0.6, unit: percent}
  - {quantity: M1 STRF, value: 3.2, tolerance: 1.4, unit: percent}
  - {quantity: M2 STRF, value: 3.8, tolerance: 0.8, unit: percent}
  - {quantity: M1 color, value: 8.0, tolerance: 1.6, unit: percent}
  - {quantity: M2 color, value: 5.6, tolerance: 1.0, unit: percent}
  criterion: Single-factor logarithmic GLMs on significant pairs, cell cross-validation, one model per monkey, under the readings of O1. Reproduced when all six values are within tolerance; partially reproduced when the three tunings each have p < 0.05 in both monkeys (O4). Distance and OD are judged in cv-distance-single-factor and table1-od-non-significant.
- id: table1-best-predictors
  statement: STRF similarity is the best single predictor of correlation probability with color second, and color (hue and luminance) similarity is the best single predictor of correlation strength, followed by SF/phase/orientation.
  source: Discussion 4.3, paragraph 1; Results 3.5.3, paragraph 2; Table 1
  quote: Although STRF was the best predictor of correlation probability, ... color (including luminance) was the best predictor of correlation ... strength (Table 1 explained variance values)
  depends_on: [table1-cp-single-factor-variance, table1-cs-single-factor-variance]
  criterion: Rank order of the cross-validated single-factor EVs. Reproduced when, in both monkeys, STRF ranks first and color second for CP, and color ranks first and SF/phase/orientation second for CS; partially reproduced when the first ranks hold in both monkeys, or the whole order in one.
- id: strf-sta-beats-energy
  statement: For the STRF factor, STA-to-STA similarity alone predicts correlation probability better than measures that combine STA and STC, such as receptive field energy (1.5% in M1 and 2.3% in M2).
  source: Results 3.5.3, Beta coefficients, paragraph 2; Section 2.4.6, last paragraph
  quote: For STRF, STA–STA similarity alone predicted better than the ... combination of STA and STC, including models based on receptive ... field energy (1.5% and 2.3% for M1 and M2, resp.)
  expected:
  - {quantity: M1 explained variance by RF energy similarity, value: 1.5, tolerance: 0.15, unit: percent}
  - {quantity: M2 explained variance by RF energy similarity, value: 2.3, tolerance: 0.23, unit: percent}
  criterion: RF energy is the square root of the sum of the squared significant STA and STC kernels, and its similarity the correlation between two cells' energies (2.4.6). The frames used for the energy are not given; frames 2 to 4 are used as for the STA. Whether the percentages are for CP or CS is not said; the reading is (a) CP, the subject of the sentences before, or (b) CS. Reproduced when the energy values are within tolerance under one reading and are below the EV of STA-STA in both monkeys; partially reproduced when only the order holds.
- id: orientation-sf-alone
  statement: Orientation similarity alone (7.4% in M1, 4.1% in M2) and spatial frequency similarity alone (3.6% and 2.8%) predict spike correlation, and phase similarity alone does not.
  source: Results 3.5.3, Beta coefficients, paragraph 2
  quote: frequency or orientation alone was predictive of spike correlation, ... but phase alone was not ... 7.4% and 4.1% for M1 and ... 3.6% and 2.8% for M1 and M2, resp. ... p = 0.26 M1, p = 0.09, M2
  statistics:
  - {about: "phase alone, M1", test: single-factor GLM, p: 0.26}
  - {about: "phase alone, M2", test: single-factor GLM, p: 0.09}
  expected:
  - {quantity: M1 explained variance by orientation, value: 7.4, tolerance: 0.74, unit: percent}
  - {quantity: M2 explained variance by orientation, value: 4.1, tolerance: 0.41, unit: percent}
  - {quantity: M1 explained variance by spatial frequency, value: 3.6, tolerance: 0.36, unit: percent}
  - {quantity: M2 explained variance by spatial frequency, value: 2.8, tolerance: 0.28, unit: percent}
  criterion: Single-factor GLMs with the similarity of one dimension. Two details are open. The measure is (a) CP or (b) CS, as the paper says only "spike correlation". The tuning to one dimension is taken from the 8 by 8 by 4 array (2.4.5) as (a) the mean over the other two dimensions or (b) the responses at the cell's preferred values of the other two, then Pearson correlation. Reproduced when, under one combination, the four values are within tolerance and phase has p > 0.05 in both monkeys (O4); partially reproduced when orientation and spatial frequency have p < 0.05 and phase does not, in both monkeys.
- id: table1-single-factor-betas
  statement: In single-factor models, the coefficients of the tuning similarities are positive and those of horizontal distance negative, for both measures and in both monkeys.
  source: Table 1 (beta coefficients, single factor)
  quote: The beta coefficient of each factor is shown for the single-factor model (regular font)
  expected:
  - {quantity: "CP M1 b1 (OD)", value: 0.2, tolerance: 0.05}
  - {quantity: "CP M2 b1 (OD)", value: 0.2, tolerance: 0.05}
  - {quantity: "CS M1 b1 (OD)", value: 0.09, tolerance: 0.009}
  - {quantity: "CS M2 b1 (OD)", value: 0.08, tolerance: 0.008}
  - {quantity: "CP M1 b2 (SF/phase/orientation)", value: 1.4, tolerance: 0.14}
  - {quantity: "CP M2 b2 (SF/phase/orientation)", value: 1.4, tolerance: 0.14}
  - {quantity: "CS M1 b2 (SF/phase/orientation)", value: 0.52, tolerance: 0.052}
  - {quantity: "CS M2 b2 (SF/phase/orientation)", value: 0.71, tolerance: 0.071}
  - {quantity: "CP M1 b3 (STRF)", value: 3.3, tolerance: 0.33}
  - {quantity: "CP M2 b3 (STRF)", value: 3.2, tolerance: 0.32}
  - {quantity: "CS M1 b3 (STRF)", value: 0.45, tolerance: 0.045}
  - {quantity: "CS M2 b3 (STRF)", value: 0.56, tolerance: 0.056}
  - {quantity: "CP M1 b4 (color)", value: 3.7, tolerance: 0.37}
  - {quantity: "CP M2 b4 (color)", value: 1.8, tolerance: 0.18}
  - {quantity: "CS M1 b4 (color)", value: 0.84, tolerance: 0.084}
  - {quantity: "CS M2 b4 (color)", value: 1.10, tolerance: 0.11}
  - {quantity: "CP M1 b5 (horizontal distance)", value: -0.7, tolerance: 0.07}
  - {quantity: "CP M2 b5 (horizontal distance)", value: -0.4, tolerance: 0.05}
  - {quantity: "CS M1 b5 (horizontal distance)", value: -0.16, tolerance: 0.016}
  - {quantity: "CS M2 b5 (horizontal distance)", value: -0.10, tolerance: 0.01}
  criterion: Single-factor GLMs per monkey, distance in mm, natural log for CS, under the readings of O1 and O3. The minus signs are garbled in the text and are taken from Results 3.5.3 ("i.e. negative beta coefficients"). Reproduced when all values are within tolerance under one reading; partially reproduced when all signs are as printed and at least half of the values are within tolerance.
- id: table1-combined-betas
  statement: In the five-factor model the coefficients of the tuning similarities stay positive, while those of horizontal distance shrink toward zero (CP -0.3 and -0.2; CS 0.00 and -0.01).
  source: Table 1 (beta coefficients, combined factors)
  quote: and for the combinedfactors model (boldface font, five factors)
  expected:
  - {quantity: "CP M1 b1 (OD)", value: 0.3, tolerance: 0.05}
  - {quantity: "CP M2 b1 (OD)", value: 0.4, tolerance: 0.05}
  - {quantity: "CS M1 b1 (OD)", value: 0.11, tolerance: 0.011}
  - {quantity: "CS M2 b1 (OD)", value: 0.13, tolerance: 0.013}
  - {quantity: "CP M1 b2 (SF/phase/orientation)", value: 0.7, tolerance: 0.07}
  - {quantity: "CP M2 b2 (SF/phase/orientation)", value: 1.2, tolerance: 0.12}
  - {quantity: "CS M1 b2 (SF/phase/orientation)", value: 0.47, tolerance: 0.047}
  - {quantity: "CS M2 b2 (SF/phase/orientation)", value: 0.60, tolerance: 0.06}
  - {quantity: "CP M1 b3 (STRF)", value: 2.7, tolerance: 0.27}
  - {quantity: "CP M2 b3 (STRF)", value: 1.6, tolerance: 0.16}
  - {quantity: "CS M1 b3 (STRF)", value: 0.28, tolerance: 0.028}
  - {quantity: "CS M2 b3 (STRF)", value: 0.35, tolerance: 0.035}
  - {quantity: "CP M1 b4 (color)", value: 3.0, tolerance: 0.3}
  - {quantity: "CP M2 b4 (color)", value: 1.7, tolerance: 0.17}
  - {quantity: "CS M1 b4 (color)", value: 0.73, tolerance: 0.073}
  - {quantity: "CS M2 b4 (color)", value: 0.94, tolerance: 0.094}
  - {quantity: "CP M1 b5 (horizontal distance)", value: -0.3, tolerance: 0.05}
  - {quantity: "CP M2 b5 (horizontal distance)", value: -0.2, tolerance: 0.05}
  - {quantity: "CS M1 b5 (horizontal distance)", value: 0.0, tolerance: 0.005}
  - {quantity: "CS M2 b5 (horizontal distance)", value: -0.01, tolerance: 0.005}
  criterion: The five-factor GLM per monkey, under the readings of O1 and O3. Reproduced when all values are within tolerance under one reading; partially reproduced when b1 to b4 are positive, b5 is closer to 0 than in the single-factor model for both measures in both monkeys, and at least half of the values are within tolerance.
- id: cv-distance-single-factor
  statement: As a single factor with cross-validation, horizontal distance weakly but significantly predicts correlation probability (p = 0.02 in M1, 0.04 in M2) and does not predict correlation strength (p = 0.07 and 0.21).
  source: Results 3.5.3, Beta coefficients, paragraph 3; Table 1
  quote: With cross-validation, this relationship was weakly ... (p = 0.02 and 0.04 for M1 and M2) for correlation probability ... but was non-significant for correlation strength (p = 0.07 and 0.21 ... for M1 and M2, single-factor GLM, Table 1)
  statistics:
  - {about: "CP, M1", test: "single-factor GLM, cross-validated", p: 0.02}
  - {about: "CP, M2", test: "single-factor GLM, cross-validated", p: 0.04}
  - {about: "CS, M1", test: "single-factor GLM, cross-validated", p: 0.07}
  - {about: "CS, M2", test: "single-factor GLM, cross-validated", p: 0.21}
  criterion: Single-factor GLMs on x5, cell cross-validation, per monkey. How a p-value is taken with cross-validation is not defined, and it can change the outcome; the readings are those of O4. Reproduced when, under the readings of O4, CP has p < 0.05 with a negative coefficient and CS has p > 0.05 in both monkeys; partially reproduced when this holds for one of the two measures in both monkeys.
- id: fig11ef-distance-adds-nothing
  statement: Horizontal cortical distance adds no significant explained variance beyond the tuning similarities, for correlation probability or correlation strength, in either monkey; nor does OD similarity.
  source: Results 3.5.4, Additivity/co-linearity of functional properties, paragraph 4; Figure 11E and 11F
  quote: Based on this test of additional contribution, horizontal ... cortical distance does not provide significant contributions beyond ... those provided by other factors, for both correlation probability ... and correlation strength (p > 0.1)
  statistics:
  - {about: "horizontal distance, five-factor model against four-factor model without it, CP and CS, both monkeys", test: unpaired t-test, p: 0.1, p_relation: ">", n: 20 cross-validations}
  criterion: The paper's main claim, and a claim of absence. The EV of the five-factor GLM over 20 cell cross-validations is compared by unpaired t-test (N = 20) with that of the four-factor GLM without x5, for CP and CS in each monkey (3.5.4; Figure 11 legend). Reproduced when p > 0.05 (the legend's limit for n.s.) in all four comparisons for distance; not reproduced when leaving distance out lowers EV at p < 0.05 in any. The change in EV is given either way, as are the four comparisons for OD, which the paper also reports as adding nothing. A variant uses the same splits for both models with a paired test, which is more sensitive.
- id: fig11ef-tunings-add
  statement: SF/phase/orientation, STRF and color similarity each add significant explained variance when added last to the other four factors, for both measures in both monkeys.
  source: Figure 11E and 11F; Results 3.5.4, paragraph 4
  quote: The additional contribution of each factor was measured as the difference in explained variance when all 5 factors were combined in the model, vs. when that factor was dropped (4 factor model).
  statistics:
  - {about: "each of the three tunings, five-factor model against four-factor model without it", test: unpaired t-test, p: 0.01, p_relation: "<", n: 20 cross-validations}
  criterion: As fig11ef-distance-adds-nothing, leaving out x2, x3 or x4. The figure was not seen; its extracted labels hold, per panel, six marks of significance (at least "**", p < 0.01) and four "n.s.", which with OD and distance not significant leaves the three tunings significant for CP and CS. Reproduced when dropping each lowers EV at p < 0.05 in all twelve comparisons; partially reproduced when it does in at least nine.
- id: fig11ad-order-of-factors
  statement: Adding STRF improves the explained variance whatever the factors already included, while adding horizontal distance makes negligible difference once about three factors are included, though it contributes when few are.
  source: Figure 11A to 11D legend; Discussion 4.1, paragraph 2
  quote: Note that in every case, adding STRF (red) improved performance, whereas adding horizontal distance resulted in negligible improvement after
  criterion: Cell cross-validated EV of the GLM for every subset of the five factors, CP and CS, per monkey (Figure 11 legend). Reproduced when adding x3 raises the mean EV for every subset without it, and adding x5 to any subset of three or more other factors gives no significant rise by the paper's unpaired t-test (N = 20, p > 0.05). The sign before "3 factors" is garbled in the text; the readings are three or more, and about three. "Negligible" has no stated measure; the test of Figure 11E and 11F is used. Partially reproduced when one of the two parts holds. The contribution of x5 alone is judged in cv-distance-single-factor.
- id: distance-equal-sampling
  statement: With the same number of pairs at each distance, distance and OD similarity remain weak and non-significant for correlation probability and correlation strength, so uneven sampling does not explain their weakness.
  source: Results 3.5.3, Beta coefficients, paragraph 4
  quote: the beta coefficients for both distance and ocular dominance were ... weak and non-significant with cross-validation, for both
  criterion: A claim of absence. GLMs on random subsamples of 64 pairs per distance in M1 and 40 in M2. The paper does not say whether the model has one factor or all five; both are run. The p-value with cross-validation is open as in O4, and the number of subsamples is not given. Reproduced when both coefficients have p > 0.05 for CP and CS in both monkeys; not reproduced when any has p < 0.05. For CS, whether the 64 or 40 pairs are drawn before or after keeping the significant pairs is open; before is the plain reading, as Figure 6 draws from tested pairs.
- id: vertical-diagonal-distance
  statement: Vertical distance and diagonal (contact-to-contact) distance are also non-significant factors in both monkeys.
  source: Results 3.5.3, Beta coefficients, paragraph 4
  quote: distance and diagonal (contact-to-contact) distance were also ... non-significant factors in both monkeys (p > 0.1)
  statistics:
  - {about: vertical and diagonal distance in both monkeys, test: GLM, p: 0.1, p_relation: ">"}
  criterion: A claim of absence. Vertical distance is the difference in contact depth and diagonal distance the straight line between contacts, each in place of x5. Whether the model has one factor or five is not said; both are run, for CP and CS, with p as in O4. Reproduced when p > 0.05 in all; the paper's p > 0.1 is noted either way.
- id: fig10ab-factor-correlations
  statement: OD similarity is uncorrelated with the other factors; STRF, color and SF/phase/orientation similarity are positively correlated with each other; STRF similarity is negatively correlated with horizontal distance.
  source: Results 3.5.4, Additivity/co-linearity of functional properties, paragraph 1; Figure 10A and 10B
  quote: overall pattern showed that ocular dominance similarity was ... uncorrelated with other factors. STRF, color, and ... tion similarity were positively correlated. STRF similarity and ... horizontal distance were negatively correlated
  criterion: Pearson R between x1 to x5 over pairs, per monkey (Figure 10 legend; O1). The figure shows R as color and gives no numbers or test. Reproduced when, in both monkeys, the three tunings are positively correlated in each pairing, STRF with distance is negative, and the absolute R of OD with every other factor is smaller than those four; partially reproduced when the signs hold in both monkeys and the OD part fails.
- id: fig10cd-reduced-additivity
  statement: The combined model explains less variance than the sum of the single-factor models (by 10 to 20%), as expected from collinear factors.
  source: Figure 10C and 10D; Results 3.5.4, paragraph 3
  quote: reduced the additivity of these factors, resulting in lower ... (by 10–20%) explained variance for combined factors
  statistics:
  - {about: "sum of single-factor models against combined model, CP and CS, both monkeys", test: unpaired t-test, p: 0.01, p_relation: "<", n: 20 repeats}
  criterion: Sum of the five single-factor EVs against the EV of the five-factor model, unpaired t-test over n = 20 cell cross-validations (Figure 10 legend), for CP and CS per monkey. The reduction is read as (a) a percentage of the summed EV or (b) percentage points. Range widened by 10% of each bound, 9 to 22. Reproduced when the combined EV is lower at p < 0.05 in all four and the reduction is within the range; partially reproduced when only the test holds. The paper's own Table 1 and totals give reductions of about 4% (CP, M1), 17% (CP, M2), 9% (CS, M1) and 9% (CS, M2) under (a), so the range is approximate.
- id: model-selection-three-factors
  statement: Model selection drops OD at the first screening and horizontal distance next, leaving SF/phase/orientation, STRF and color similarity.
  source: Results 3.5.4, last two paragraphs
  quote: During the model selection (see Section 2), only ocular ... was removed during the initial screening ... combined factors model based on the remaining four factors, ... izontal distance was non-significant (p > 0.05) and so was dropped
  statistics:
  - {about: horizontal distance in the four-factor model, test: GLM, p: 0.05, p_relation: ">"}
  criterion: The procedure of 2.4.9. Factors with p < 0.2 in single-factor models enter, then the factor with the highest p is removed until all have p < 0.05. The test of a coefficient is not named; the GLM coefficient's p-value is used and the readings of O4 are shown. Reproduced when the procedure ends with x2, x3 and x4 for both CP and CS in both monkeys; partially reproduced when it does in at least two of the four models and x5 is dropped in all.
- id: table2-likelihood-ratio
  statement: The five-factor model is not significantly more likely than the three-factor model without OD and distance, for correlation probability (p = 0.14) or correlation strength (p = 0.17).
  source: Table 2; Results 3.5.4, last two paragraphs
  quote: Reducing the combined factors model from 5 factors to the ... remaining 3 factors was also supported by likelihood ratio test
  statistics:
  - {about: CP, test: likelihood ratio test, statistic: chi2(2) = 2.6, p: 0.14}
  - {about: CS, test: likelihood ratio test, statistic: chi2(2) = 2.11, p: 0.17}
  criterion: A claim of absence, judged on the likelihood ratio test with 2 degrees of freedom between the three- and five-factor models, likelihoods as in Eqs. 4 and 5. Reproduced when p > 0.05 for CP and CS. Three things in Table 2 do not fit together and are to be noted. Its log-likelihood is lower for the five-factor model (-2056.1 against -2054.8 for CP, -1111.2 against -1110.2 for CS), which nested maximum likelihood fits cannot give, so the labels may be exchanged. The printed p-values are half of those of chi2(2) at 2.6 and 2.11 (0.27 and 0.35). It gives one likelihood for two monkeys; the readings are one model over both with (a) an offset per monkey (2.4.8) or (b) a single offset, and (c) the sum of the two monkeys' models, where the test has 4 degrees of freedom.
- id: table3-reduced-model-variance
  statement: The reduced three-factor model explains about as much variance as the five-factor model (CP 12.9% in M1 and 8.5% in M2; CS 14.2% and 13.2%).
  source: Table 3 (total EV)
  quote: Reduced model, combining only 3 factors without OD and horizontal cortical distance. Model performance is cross-validated across cells
  depends_on: [fig9ac-cp-explained-variance, cs-explained-variance]
  expected:
  - {quantity: "CP M1, three-factor model", value: 12.9, tolerance: 1.29, unit: percent}
  - {quantity: "CP M2, three-factor model", value: 8.5, tolerance: 1.0, unit: percent}
  - {quantity: "CS M1, three-factor model", value: 14.2, tolerance: 2.0, unit: percent}
  - {quantity: "CS M2, three-factor model", value: 13.2, tolerance: 1.32, unit: percent}
  criterion: The GLM with x2, x3 and x4, cell cross-validation, per monkey, under the readings of O1. Settled by the expected values. The difference from the five-factor model's EV is reported.
- id: table3-reduced-betas
  statement: The coefficients of the three-factor model do not differ from those of the five-factor model, except the STRF coefficient for correlation probability.
  source: Table 3 (coefficients); Results 3.5.4, last paragraph
  quote: Notably, all beta coefficients were not sig ... nificantly different across the two models, except for STRF
  statistics:
  - {about: "STRF coefficient for CP, three- against five-factor model, both monkeys", test: unpaired t-test, p: 0.05, p_relation: "<"}
  expected:
  - {quantity: "CP M1 b2 (SF/phase/orientation)", value: 0.79, tolerance: 0.079}
  - {quantity: "CP M2 b2 (SF/phase/orientation)", value: 1.34, tolerance: 0.134}
  - {quantity: "CS M1 b2 (SF/phase/orientation)", value: 0.48, tolerance: 0.048}
  - {quantity: "CS M2 b2 (SF/phase/orientation)", value: 0.62, tolerance: 0.062}
  - {quantity: "CP M1 b3 (STRF)", value: 3.18, tolerance: 0.318}
  - {quantity: "CP M2 b3 (STRF)", value: 1.77, tolerance: 0.177}
  - {quantity: "CS M1 b3 (STRF)", value: 0.28, tolerance: 0.028}
  - {quantity: "CS M2 b3 (STRF)", value: 0.57, tolerance: 0.057}
  - {quantity: "CP M1 b4 (color)", value: 2.96, tolerance: 0.296}
  - {quantity: "CP M2 b4 (color)", value: 1.72, tolerance: 0.172}
  - {quantity: "CS M1 b4 (color)", value: 0.73, tolerance: 0.073}
  - {quantity: "CS M2 b4 (color)", value: 0.95, tolerance: 0.095}
  criterion: Coefficients over the training fits of the cell cross-validation, three- against five-factor model, unpaired t-test per coefficient (3.5.4). The number of fits in the test is not given and sets its power; the readings are 20, as in the paper's other t-tests, and 200 (2.4.10). Reproduced when the coefficients are within tolerance (O1, O3) and only the STRF coefficient for CP differs at p < 0.05, in both monkeys; partially reproduced when one of the two parts holds.
- id: table3-consistent-across-monkeys
  statement: The precise coefficients vary between monkeys, but their relative magnitudes across the three tuning factors are the same.
  source: Table 3 legend
  quote: Although the precise beta coefficients varied across monkeys, their relative magnitudes across tuning factors were consistent.
  depends_on: [table3-reduced-betas]
  criterion: Rank order of b2, b3 and b4 of the three-factor model in each monkey. In Table 3 it is STRF, color, SF/phase/orientation for CP and color, SF/phase/orientation, STRF for CS. Reproduced when M1 and M2 have the same order for CP and the same order for CS; partially reproduced for one of the two. Whether the orders are those of Table 3 is reported.
- id: table3-similarity-scores
  statement: Mean pairwise similarity is low for each tuning factor (SF/phase/orientation 0.17 in M1 and 0.33 in M2; STRF 0.2 in both; color 0.07 and 0.08).
  source: Table 3 (tuning similarity scores)
  quote: Table 3 shows the beta ... coefficients, tuning similarity scores used as factor values
  expected:
  - {quantity: M1 mean SF/phase/orientation similarity, value: 0.17, tolerance: 0.017}
  - {quantity: M2 mean SF/phase/orientation similarity, value: 0.33, tolerance: 0.033}
  - {quantity: M1 mean STRF similarity, value: 0.2, tolerance: 0.05}
  - {quantity: M2 mean STRF similarity, value: 0.2, tolerance: 0.05}
  - {quantity: M1 mean color similarity, value: 0.07, tolerance: 0.007}
  - {quantity: M2 mean color similarity, value: 0.08, tolerance: 0.008}
  criterion: Mean of x2, x3 and x4 over all tested pairs, per monkey, under the readings of O1. The paper's plus or minus is the SD over pairs, a spread of the data and not an uncertainty of the mean, so it is not the tolerance. Whether the pairs are all tested pairs or the significant ones (the CS model) is not said; both are shown.
- id: hue-luminance-only-combined
  statement: Neither hue nor luminance similarity alone is a significant predictor of spike correlation; only the two in combination are.
  source: Discussion 4.3, paragraph 2
  quote: assessed individually, neither hue nor luminance was a significant ... predictor, and it was only in combination that they were
  criterion: A claim of absence for the two single dimensions, given in the Discussion without numbers or a stated test. Single-factor GLMs on the Pearson similarity of the hue tuning (8 values) and of the luminance tuning (4 values), against x4. The tuning to one dimension is (a) the mean over the other or (b) the responses at the cell's preferred value of the other; Figure 4C and 4F use (b) for hue. The measure (CP or CS) is not said and both are run; the p-value is as in O4. Reproduced when hue and luminance each have p > 0.05 and x4 has p < 0.05, in both monkeys; partially reproduced when this holds in one monkey.
- id: od-block-glm
  statement: With spike correlations measured during the OD stimulation block in M1, the GLM gives essentially the same result, with slightly lower explained variance (12.7% for CP, 11.7% for CS), OD and distance not significant, SF/phase/orientation highly significant, and color significant for CS but not CP.
  source: Discussion 4.4, paragraph 2
  quote: the OD block compared to spontaneous activity ... 12.7%, ... 11.7%, cross-validated across cells). Specifically, OD ... remained non-significant, and horizontal distance was also ... non-significant when other factors were included
  expected:
  - {quantity: "M1 explained variance of CP, OD block", value: 12.7, tolerance: 1.27, unit: percent}
  - {quantity: "M1 explained variance of CS, OD block", value: 11.7, tolerance: 1.17, unit: percent}
  criterion: The standard method with CP and CS from the OD block of M1. Whether whole-block spike trains or only the stimulus periods are used, and whether stimulus-locked correlation is removed beyond the 50 ms jitter, is not said; the readings are (a) the whole block and (b) the 2 s stimulus periods, with the jitter alone. The p-values are as in O4, in the five-factor model. Reproduced when both EVs are within tolerance, OD and distance have p > 0.05 for CP and CS, SF/phase/orientation has p < 0.05 for both, and color for CS only; partially reproduced when OD and distance are not significant and either EV or the other factors differ.
EOF
python3 - <<'E'
import yaml,os
t=os.environ['TMPDIR']
d=yaml.safe_load(open(t+'/c.yaml'))
def f(o):
    if isinstance(o,dict): return {k:f(v) for k,v in o.items()}
    if isinstance(o,list): return [f(v) for v in o]
    return o.strip() if isinstance(o,str) else o
b=yaml.dump(f(d),sort_keys=False,width=98,allow_unicode=True)
open('claims/chu-2014.yaml','w').write(open(t+'/head.txt').read()+b)
E
python tools/claims_check.py claims/chu-2014.yaml paper/10.1016-j.visres.2014.01.008.txt
grep -n -i "—\|rather" claims/chu-2014.yaml; grep -nE ".+: .+: " claims/chu-2014.yaml | head; awk 'length>101' claims/chu-2014.yaml|head; git status --short; sed -n 95,150p claims/chu-2014.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/fix.py <<'E'
import yaml,os,re,textwrap
t=os.environ['TMPDIR']
h=open(t+'/head.txt').read(); c=open(t+'/c.yaml').read()
def r(s,a,b):
    assert s.count(a)==1,(s.count(a),a); return s.replace(a,b)
h=r(h,"""# light thiopental anesthesia with muscle relaxant; a third monkey (M3) for histology and for an array placed
# across ocular dominance (OD) columns. 64-site""","""# light thiopental anesthesia with muscle relaxant. A third monkey had its array across ocular
# dominance (OD) columns; the histology is from "M3", not said to be the same animal. 64-site""")
h=r(h,"""#   splits within each animal. Cell cross-validation (the paper's main one) trains on pairs among half of the
#   cells and tests""","""#   splits within each animal. Cell cross-validation (the paper's main one) trains on pairs among
#   half of the cells and tests""")
h=r(h,"""# - O3, the source of the beta coefficients in Tables 1 and 3. Readings: (a) the mean over the training
#   fits""","""# - O3, the source of the beta coefficients in Tables 1 and 3. Readings: (a) the mean over the
#   training fits""")
h=r(h,'or both. 2.4.3 cites Smith & Kohn (2008).','or both. 2.4.3\n#   cites Smith & Kohn (2008). Readings: each of these.')
c=r(c,"quote: nificant relationship between","quote: We found no sig ... nificant relationship between")
c=r(c,"color, and ... tion similarity were","color, and ... similarity were") if "color, and ... tion similarity were" in c else c
c=r(c,"tion similarity were positively","similarity were positively")
c=r(c,"four factors, ... izontal","four factors, hor ... izontal")
c=r(c,"frequency, phase, ... tation, STRF","frequency, phase, orien ... tation, STRF")
c=r(c,"quote: was the best predictor of correlation strength","quote: Color tuning ... was the best predictor of correlation strength")
c=r(c,"quote: frequency or orientation alone","quote: Tuning similarity for spatial ... frequency or orientation alone")
c=r(c,"quote: (OD) was the least","quote: ocular dominance ... (OD) was the least")
c=r(c,"quote: distance and diagonal","quote: vertical ... distance and diagonal")
c=r(c,"quote: prediction to near chance","quote: Within-penetration shuffling (see Section 2) reduced the ... prediction to near chance")
c=r(c,"quote: spike correlation are higher","quote: All three measures of ... spike correlation are higher")
c=r(c,"quote: higher number of significant pairs for","quote: The prevalence of color-insensitive ... cells explains the ... higher number of significant pairs for")
c=r(c,"by no more than 0.02 with the 10% tolerance of the AUCs in fig9bd-auc-above-chance; the EV","and stays within 10% (the general tolerance, taken here as an assumption for \"slightly\") of the mean AUC across cells; the EV")
c=r(c,"(b) three equal parts of the OD index range from -1 to 1.","(b), an assumption for want of any stated limit, three equal parts of the OD index range from -1 to 1.")
c=r(c,"and (b) the ratio's sign.","and (b), an assumption, the sign of the ratio (which response is larger).")
def f(o):
    if isinstance(o,dict): return {k:f(v) for k,v in o.items()}
    if isinstance(o,list): return [f(v) for v in o]
    return o.strip() if isinstance(o,str) else o
b=yaml.dump(f(yaml.safe_load(c)),sort_keys=False,width=95,allow_unicode=True)
open('claims/chu-2014.yaml','w').write(h+b)
d=yaml.safe_load(open('claims/chu-2014.yaml'))['claims']
ids=[x['id'] for x in d]
print(len(ids),len(set(ids)),'stats',sum('statistics' in x for x in d),'expected',sum('expected' in x for x in d),'criteria',sum('criterion' in x for x in d))
print([y for x in d for y in x.get('depends_on',[]) if y not in ids])
E
python3 $TMPDIR/fix.py
python tools/claims_check.py claims/chu-2014.yaml paper/10.1016-j.visres.2014.01.008.txt
grep -n -i "—\|rather" claims/chu-2014.yaml; awk 'length>102' claims/chu-2014.yaml; grep -n "O[0-9]" claims/chu-2014.yaml | wc -l; sed -n 60,92p claims/chu-2014.yaml
grep -nE '^ .*"[^"]*: ' claims/chu-2014.yaml | head
```

Result: not kept, because it reads the paper's text.

**Agent**

The first replacement had already made the second one's edit, so I'm dropping the redundant line and rerunning.

**Agent calls Bash**

```bash
sed -i '/tion similarity were positively","similarity/d' $TMPDIR/fix.py
python3 $TMPDIR/fix.py && python tools/claims_check.py claims/chu-2014.yaml paper/10.1016-j.visres.2014.01.008.txt
echo "--- style"; grep -n -i "—\|rather" claims/chu-2014.yaml; awk 'length>112' claims/chu-2014.yaml; grep -nE "^  +[a-z_-]+: '|^  +(- )?[a-z_]+: \"" claims/chu-2014.yaml; tail -n +92 claims/chu-2014.yaml | grep -nE "[^a-z_:]: |[a-z] .*: " | grep -vE "^[0-9]+: *(- )?(id|statement|source|quote|criterion|about|test|statistic|quantity|value|n|p|unit|p_relation): [^:]*$" | head
grep -n -B1 -A3 "quote: .*\(Tuning similarity for spatial\|We found no\|During the model\|Color tuning\)" claims/chu-2014.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
p='claims/chu-2014.yaml'; s=open(p).read()
a='not said to be the same animal. 64-site arrays, 8 shanks by 8 sites, 0.2 mm spacing, 1.4 by\n# 1.4 mm,'
assert s.count(a)==1
s=s.replace(a,'not said to be the same animal.\n# 64-site arrays, 8 shanks by 8 sites, 0.2 mm spacing, 1.4 by 1.4 mm,')
open(p,'w').write(s)
E
python tools/claims_check.py claims/chu-2014.yaml paper/10.1016-j.visres.2014.01.008.txt | tail -1; sed -n 1,50p claims/chu-2014.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

`claims/chu-2014.yaml` is written with 53 claims. The second reader should first decide whether the missing supplement is acceptable, because I judged that it did not trigger the stop rule.

**Text read**
- I read the main text, Methods, tables and legends in full. The file is labelled version of record, but its pages are the publisher's "article in press" proof (4 February 2014).
- **Supplement:** Figs S1 to S3 are cited but were not supplied. The main text has the full Methods and every number used, and the main findings do not rest on the supplement.
- **Figures:** I saw none of them, because the PDF could not be rendered here. Figure claims rest on the legends, the Results and text extracted from the figures.
- **Code:** the paper links none.

**Counts**

| | Claims |
|---|---|
| Total | 53 |
| With a quote | 53 |
| With statistics | 19 |
| With expected values | 25 |
| With a criterion | 53 |

The checker finds every quote and reports no schema errors. It still exits non-zero on four p-values: 10^-10 three times and 1.4e-07 once. Their printed form is garbled or unusual, and I confirmed each by reading.

**Details the paper leaves open, with the readings named**
- **Pair set:** 2278 and 1225 are all the pairs that 68 and 50 units can form, yet the Methods exclude same-channel pairs and 101 double detections. Readings: all pairs; without same-channel pairs; without both.
- **p-value "with cross-validation":** never defined. Readings: median p over training fits; z-test of the coefficient; z-test of held-out explained variance.
- **Beta coefficients:** mean over training fits, or one fit to all pairs.
- **Number of splits:** 200 or 20, depending on the section.
- **Jitter:** fixed windows or moving each spike; one train or both.
- **Correlation probability or strength:** not stated for the single-dimension similarities, receptive field energy, or hue and luminance alone.
- **One factor or five:** not stated for the equal-sampling and vertical/diagonal distance tests.
- **Figure 8 class limits:** not in the text. Readings are the figure's own bins, or a fallback marked as an assumption.
- **Smaller points:** the STA significance test, the ANOVA alpha, the firing-rate averaging and the block used for evoked correlations are named in their criteria.

**Inconsistencies in the paper, noted in the criteria**
- **Table 2:** the five-factor model has a lower likelihood than the nested three-factor model, and the printed p-values are half those of chi2(2).
- **Figure 8M:** the Results call strength "similar" across color pairings; the Discussion calls it higher for color-color pairs.
- **"10–20%" loss of additivity:** the paper's own totals give about 4 to 17%.

**Missing material that claims needed**
- **Fig S1:** `figs1-temporal-cutoff`
- **Fig S2:** `figs2-evoked-vs-spontaneous`
- **Fig S3:** `od-third-monkey` and part of `fig8-layer4-od`
- **Figure 8 axes:** the OD and color pair claims

## End of run

25 turns, 7 minutes, $2.55 at API prices, result: success.
