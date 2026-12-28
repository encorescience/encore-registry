# linde-2025 · claims · run 51926343129

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper; wc paper/*.txt; head -c 1500 paper/*.txt
```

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
 "file_path": "tools/claims_check.py"
}
```

```
1	"""Check a claims file against the full text of its paper.
2	
3	    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]
4	
5	Validates the file against schemas/claims.schema.json, checks every quote word for word
6	(fragments split on "...", found in order) and looks for every recorded p-value and
7	confidence-interval bound in the text. The text may be plain text, HTML or JATS XML; several
8	files (a paper and its supplement) are searched together. A value printed in a form the
9	checker does not know (a garbled PDF glyph, "p = 0.04, 0.05 and 0.16") is reported, to be
10	confirmed by reading. Exits non-zero on any problem.
11	"""
12	
13	from __future__ import annotations
14	
15	import html
16	import re
17	import sys
18	import unicodedata
19	from pathlib import Path
20	
[... 93 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md; awk '/^## /{p=0} /^## .*[Rr]eader/{p=1} p' docs/protocol.md; ls -la paper; wc paper/*.txt; cat schemas/claims.schema.json
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1101-2025.11.18.689032.txt",
 "limit": 1150,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1101-2025.11.18.689032.txt",
 "offset": 1151,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls papers papers/datasets 2>/dev/null | grep -i linde; cat papers/datasets/linde-2025.yaml papers/linde-2025* 2>/dev/null; grep -rl "31245388" --include=* . 2>/dev/null | head; ls claims | tail -5; tail -40 docs/archives.md
```

```
linde-2025.yaml
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1101/2025.11.18.689032
title: DNMT1 Coordinates PV Interneuron–Glia Coupling to Maintain Cortical Network Stability and Regulate
  Behavior
datasets:
- archive: figshare
  id: '31245388'
  relation: primary
./.git/index
./targets/figshare.json
./papers/manifest.yaml
./papers/match/figshare-31245388.yaml
./papers/datasets/linde-2025.yaml
./transcripts/match/figshare-31245388/paper-match.md
zhu-2022.yaml
zhu-2023.yaml
zhu-2026.yaml
zhuang-2025.yaml
[... 41 more lines not kept]
```

**Agent**

The text is complete: Methods, legends and Extended Data are all there. Next I'll get the dataset's title and description only, and view the figure pages.

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/figshare.json'))
d=d if isinstance(d,list) else next(v for v in d.values() if isinstance(v,list))
for t in d:
    if str(t.get('id'))=='31245388':
        print(list(t)); print({k:t[k] for k in t if k in('name','title','description','doi','papers')})
E
mkdir -p $TMPDIR/p; which pdftoppm; python -c "import fitz" ; pdftoppm -r 110 -f 28 -l 46 -png paper/*.pdf $TMPDIR/p/p; ls $TMPDIR/p; echo $TMPDIR
grep -n -iE "github|figshare|availab|GEO|GSE" paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
curl -sS -m 30 https://api.figshare.com/v2/articles/31245388/versions/2 | python -c "import json,sys;d=json.load(sys.stdin);print(d['title']);print(d['description']);print(d.get('references'),d.get('related_materials'))"
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1101-2025.11.18.689032.pdf",
 "pages": "28-32"
}
```

Result: the fetched text is not kept.

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1101-2025.11.18.689032.pdf",
 "pages": "33-46"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
which mutool gs convert magick pdftocairo; pip list 2>/dev/null | grep -iE "pdf|pillow|mupdf|fitz"; pip install -q --target $TMPDIR/py pymupdf 2>&1 | tail -3; cd $TMPDIR && PYTHONPATH=$TMPDIR/py python - <<'E'
import fitz,os
d=fitz.open('paper/10.1101-2025.11.18.689032.pdf')
os.makedirs('p',exist_ok=True)
for i in list(range(27,40))+[43,44,45]:
    d[i].get_pixmap(dpi=130).save(f'p/{i+1}.png')
print(len(d))
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p/28.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p/30.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p/31.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p/33.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p/35.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p/38.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p/39.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p/40.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p/44.png"
}
```

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR && PYTHONPATH=$TMPDIR/py python -W ignore - <<'E'
import fitz
d=fitz.open('paper/10.1101-2025.11.18.689032.pdf')
p=d[27]; k=72/130
p.get_pixmap(dpi=330,clip=fitz.Rect(130*k,130*k,960*k,320*k)).save('p/f1a.png')
p.get_pixmap(dpi=330,clip=fitz.Rect(130*k,310*k,960*k,500*k)).save('p/f1b.png')
p=d[37]
p.get_pixmap(dpi=330,clip=fitz.Rect(165*k,165*k,960*k,400*k)).save('p/e1.png')
p.get_pixmap(dpi=330,clip=fitz.Rect(165*k,395*k,960*k,630*k)).save('p/e1b.png')
E
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p/45.png"
}
```

Result: not kept, because it reads the paper's text.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p/f1a.png"
}
```

Result: no output.

## Prompt

[Image: original 2107x483, displayed at 2000x458. Multiply coordinates by 1.05 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p/f1b.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p/e1.png"
}
```

Result: no output.

**Message**

[Image: original 2019x598, displayed at 2000x592. Multiply coordinates by 1.01 to map to original image.]

Result: no output.

**Message**

[Image: original 2107x484, displayed at 2000x459. Multiply coordinates by 1.05 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p/e1b.png"
}
```

Result: no output.

**Message**

[Image: original 2019x598, displayed at 2000x592. Multiply coordinates by 1.01 to map to original image.]

**Agent calls Bash**

```bash
cd $TMPDIR && PYTHONPATH=$TMPDIR/py python -W ignore - <<'E'
import fitz
d=fitz.open('paper/10.1101-2025.11.18.689032.pdf')
k=72/130
d[34].get_pixmap(dpi=250,clip=fitz.Rect(130*k,715*k,945*k,1075*k)).save('p/f5e.png')
d[34].get_pixmap(dpi=250,clip=fitz.Rect(130*k,135*k,640*k,400*k)).save('p/f5a.png')
E
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p/f5e.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p/f5a.png"
}
```

Result: not kept, because it reads the paper's text.

Result: no output.

Result: no output.

**Agent**

Fig. 5e does show NRG1-ERBB4 from OPCs as increased, while the text says it is diminished. I'll record that in the claim. Writing the file now.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; cat > $TMPDIR/w/head.txt <<'E'
# Claims for Linde, Yildiz, et al. & Zimmer-Bensch (2025), "DNMT1 Coordinates PV Interneuron-Glia
# Coupling to Maintain Cortical Network Stability and Regulate Behavior".
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-26, protocol as stated in docs/protocol.md.
#
# Text read: the bioRxiv preprint posted November 19, 2025 (10.1101/2025.11.18.689032), full text with
# Methods, Extended Data Figures 1 to 8 and Extended Data Tables 1 and 2, all in one PDF. Figures 1, 2,
# 3, 4 and 5 and Extended Data Figures 1, 2, 3, 6 and 7 were also read as images. Supplementary Videos
# 1 and 2 were not supplied; no claim rests on them.
# Code: the paper has no data or code availability section and links no analysis code. It says the
# spikes and LFPs were analysed with "custom Matlab code (2020b, MathWorks)". So a detail the Methods
# and legends leave out is open, and is named as open in the criterion.
# Dataset: only its title and description on figshare were read. They say it holds Neuropixels
# recordings, with pre-processed LFP and spiking data, from 4 mice that are PV-Cre or PV-specific Dnmt1
# knockout. No file list or data were seen.
#
# Data the paper used.
#   Genotypes: Pvalb-Cre/tdTomato (control, Ctrl) and Pvalb-Cre/tdTomato/Dnmt1 loxP2 (knockout, KO);
#     male mice of 3 to 6 months unless stated.
#   Naive recordings (Figure 1, Extended Data Figure 1): 2 mice per genotype, about 6 months old, awake
#     and head-fixed, Neuropixels 1.0 in V1 and S1, four consecutive days, "n = 8 recordings from 2 mice
#     per genotype". ChR2 in PV cells. Spikes above 300 Hz at 30 kHz; LFP 0.5 to 100 Hz at 2.5 kHz.
#     Kilosort 2.5, curated in phy. Stimuli: 0.1-s full-field noise patterns shown twice per trial 0.5 s
#     apart; 5-s full-field drifting square-wave gratings (0.04 cycles per degree) for gamma; air puffs
#     for S1; a 3-s 488-nm optogenetic pulse (1 s rising, 1 s at 10 mW, 1 s falling) alone and combined
#     with sensory stimuli; 50 trials of each type in random order, 3 to 5 s between trials; and 20
#     optotagging sequences of 10-ms pulses at 5 Hz for 1 s (2 mW).
#   Trained mice (Extended Data Figure 2e to j): 3 Ctrl and 4 KO, ALM recordings, visual evidence
#     accumulation task.
#   Behaviour, hormones, histology: group sizes are given with each claim.
#   Single-nucleus RNA-seq: neocortex of 3 mice per genotype, pooled per genotype. Bulk RNA-seq: named
#     in the Results with no Methods.
#
# How open details are judged. A detail the paper does not fix is named as open, with the readings its
# text allows. The analysis runs each. The outcome is the one they all give; when they differ, the author
# adopts the reading the paper best supports, as an assumption, as docs/protocol.md says. "Significant"
# is p < 0.05, the level printed with the asterisk in the legends of Figure 6 and Extended Data Figure 7;
# the other legends print "* p < 0.5", read here as a misprint. Tests are two-sided: the Methods say so
# for the t-test and are silent for the others.
#
# Medians drawn in the figures are not printed as numbers. Where a criterion gives one, it is a reading
# by eye from the plot, for comparison only, and is never a target.
#
# Inconsistencies in the paper that touch a claim.
#   Figure 1d: the legend says "relative change"; the axis is in Hz.
#   Figure 1g and 1h: the control response peaks near 65 ms in g and near 35 ms in h.
#   Extended Data Figure 2: the legend calls the behaviour panel i and the firing-rate panel j; the
#     drawn panels and the Results have them the other way round. The drawn letters are used here.
#   Figure 5e: the Results say NRG1-ERBB4 signaling from OPCs to PV cells was diminished; the figure
#     plots it as the largest increase.
#   Figures 3e, 3f, Extended Data Figures 3 and 6 mark significance by symbols with no test or p-value.
#   Hormones: 6 mice per genotype in the Methods, 19 and 16 in the legend of Extended Data Figure 3.
#   The Discussion cites Extended Data Figure 4 for food intake and hormones, shown in Figure 3 there.
#
# Quotes: the PDF text has a line number after every line of the main text, so "..." in a quote often
# marks only a line number between two adjacent words, and not words left out.
E
cat > $TMPDIR/w/c.yaml <<'E'
schema_version: 2
paper: doi:10.1101/2025.11.18.689032
claims:
- id: fig1b-pv-spontaneous-rate
  statement: Optotagged PV interneurons in V1 have higher spontaneous firing rates in KO than in control mice.
  source: Figure 1b; Results, Dnmt1 deletion in PV interneurons alters cortical network activity, paragraph 2
  quote: Their spontaneous firing rates were significantly increased in KO mice
  statistics:
  - {test: Wilcoxon rank-sum test, p: 0.0297, n: 54 Ctrl and 37 KO PV neurons}
  criterion: >-
    PV cells as the Methods identify them, by responses at under 2 ms to the 10-ms laser pulses and a higher
    firing rate during the 3-s optogenetic pulse; if the dataset marks the authors' PV cells, that marking
    is used first. A Wilcoxon rank-sum test over neurons (Figure 1b legend). Reproduced when p < 0.05 with
    the KO median higher; not reproduced otherwise. The counts are reported beside 54 and 37, and the
    medians beside the plotted ones (about 1.8 and 3.8 Hz, by eye). Open, how a short-latency response and
    a rate increase were tested; the paper names no statistic or threshold. Open, the period that counts as
    spontaneous. Readings are (a) the 1 s before stimulus or laser onset, the only baseline the Methods
    define; (b) all time between trials; (c) the whole recording.
- id: fig1c-all-spontaneous-rate
  statement: Spontaneous firing rates of all recorded V1 neurons are higher in KO than in control mice.
  source: Figure 1c; Results, Dnmt1 deletion in PV interneurons alters cortical network activity, paragraph 2
  quote: Spontaneous firing rates of V1 neurons were significantly higher in KO mice compared to control mice
  statistics:
  - {test: Wilcoxon rank-sum test, p: 5.72e-19, n: 838 Ctrl and 448 KO neurons}
  criterion: >-
    All sorted and curated V1 units, PV cells included ("all recorded cortical neurons, including excitatory
    cells", Results). A Wilcoxon rank-sum test over neurons (Figure 1c legend). Reproduced when p < 0.05
    with the KO median higher; not reproduced otherwise. Counts are reported beside 838 and 448, medians
    beside the plotted ones (about 2 and 4.5 Hz, by eye). Open, the spontaneous period, with the readings
    (a) the 1 s before stimulus or laser onset, the only baseline the Methods define; (b) all time between
    trials; (c) the whole recording. Open, how units were assigned to V1; Figure 1g plots depths of 0 to
    1 mm, and the dataset's own area or depth labels are used where it has them. Open, whether curation kept
    single units only or multi-unit clusters too; both are shown if both are present.
- id: fig1d-pv-inhibition-weaker
  statement: Optogenetic activation of PV interneurons reduces the firing of inhibited V1 neurons less in KO than in control mice.
  source: Figure 1d; Results, Dnmt1 deletion in PV interneurons alters cortical network activity, paragraph 2
  quote: PV-induced inhibition was significantly weaker in KO mice
  statistics:
  - {test: Wilcoxon rank-sum test, p: 3.0e-06, n: 332 Ctrl and 238 KO inhibited neurons}
  criterion: >-
    For each V1 neuron, the trial-averaged response to the 3-s optogenetic pulse given alone, as a PETH of
    10-ms bins minus the mean over the 1 s before laser onset (Methods, Neuropixels recordings). Neurons
    inhibited by the laser are kept, and a Wilcoxon rank-sum test compares their change between genotypes
    (Figure 1d legend). Reproduced when p < 0.05 with the KO median closer to zero; not reproduced
    otherwise. Counts are reported beside 332 and 238, medians beside the plotted ones (about -2.2 and
    -1.7 Hz, by eye). Open, which neurons count as inhibited. Readings are (a) any with a lower mean rate
    during the pulse; (b) those with a significant decrease across trials at p < 0.05. Open, the window
    measured, with the readings (a) the whole 3-s pulse and (b) the 1 s at peak power. Open, the unit, with
    the readings (a) change in Hz, as the axis has it, and (b) change relative to baseline, as the legend
    says. The Hz axis is the reading the plotted data support.
- id: fig1f-visual-peak-weaker
  statement: The peak firing rate of V1 neurons after visual stimulation is lower in KO than in control mice.
  source: Figure 1e and 1f; Results, Dnmt1 deletion in PV interneurons alters cortical network activity, paragraph 3
  quote: KO mice had significantly weaker sensory responses compared to control mice
  statistics:
  - {test: Wilcoxon rank-sum test, p: 1.1e-15, n: 293 Ctrl and 74 KO neurons}
  criterion: >-
    For each V1 neuron, the maximum of its trial-averaged response to the 0.1-s noise pattern without laser,
    as a PETH of 10-ms bins (Methods) with baseline subtracted. The Methods define the baseline as the 1 s
    before laser onset; for visual trials the 1 s before stimulus onset is its counterpart. A Wilcoxon
    rank-sum test over neurons (Figure 1f legend). Reproduced when p < 0.05 with the KO median lower; not
    reproduced otherwise. Counts are reported beside 293 and 74, medians beside the plotted ones (about 31
    and 13 Hz, by eye). Open, the selection. The counts are far below the 838 and 448 neurons of Figure 1c,
    so only some neurons were used, and no rule is given. Readings are (a) neurons that respond to the
    stimulus by the ROC measure of Extended Data Figure 1c; (b) all V1 neurons, as the legend's words "V1
    neurons" allow. Open, the search window, with the readings (a) 0 to 0.2 s, the range of peak times
    plotted in Extended Data Figure 1a, and (b) 0 to 0.5 s, up to the second presentation. Open, whether
    the first presentation or both are used; both are shown.
- id: edfig1a-visual-peak-delayed
  statement: V1 firing peaks later after visual stimulation in KO than in control mice.
  source: Extended Data Figure 1a
  quote: Time of peak firing rate in response to visual stimulation increased in Pvalb-Cre/tdTomato/Dnmt1 loxP2 (KO) mice
  statistics:
  - {test: Wilcoxon rank-sum test, p: 2.0e-26}
  criterion: >-
    The time after stimulus onset of the peak measured in fig1f-visual-peak-weaker, for the same neurons and
    under the same readings of selection, search window and presentation (Extended Data Figure 1a to 1c
    quantify the traces of Figure 1e). A Wilcoxon rank-sum test over neurons (legend). Reproduced when
    p < 0.05 with the KO median later; not reproduced otherwise. The medians are reported beside the plotted
    ones (about 60 and 115 ms, by eye). The number of neurons in this panel is not given.
  depends_on: [fig1f-visual-peak-weaker]
- id: edfig1b-visual-response-broader
  statement: Visual responses of V1 neurons are less precise in time in KO mice, with a larger width at half maximum.
  source: Extended Data Figure 1b
  quote: Stimulus responses of mice were less precise as reflected in an increased width at half maximum height
  statistics:
  - {test: Wilcoxon rank-sum test, p: 1.4e-07}
  criterion: >-
    The full width at half maximum of the peak measured in fig1f-visual-peak-weaker, for the same neurons
    and readings. A Wilcoxon rank-sum test over neurons (legend). Reproduced when p < 0.05 with the KO
    median larger; not reproduced otherwise. The medians are reported beside the plotted ones (about 13 and
    33 ms, by eye). Open, the time resolution. The Methods give 10-ms bins, but the plot has control widths
    from a few ms to 30 ms, which 10-ms bins give only with interpolation between bins or a finer PETH.
    Readings are (a) 10-ms bins with linear interpolation at the half-maximum crossings and (b) 1-ms bins,
    with any smoothing stated. The number of neurons is not given.
  depends_on: [fig1f-visual-peak-weaker]
- id: edfig1c-fewer-responsive
  statement: A smaller share of V1 neurons responds to the visual stimulus in KO than in control mice (22% against 31%).
  source: Extended Data Figure 1c; Results, Dnmt1 deletion in PV interneurons alters cortical network activity, paragraph 3
  quote: The area under the receiver operator characteristic curve (AUC) implies that in response to stimulation, fewer cells were involved in the cortical processing of KO mice (nCtrl = 31%, nKO = 22%
  statistics:
  - {test: Wilcoxon rank-sum test, p: 0.00061}
  expected:
  - {quantity: V1 neurons responding to the visual stimulus in control mice, value: 31, tolerance: 3.1, unit: '%'}
  - {quantity: V1 neurons responding to the visual stimulus in KO mice, value: 22, tolerance: 2.2, unit: '%'}
  criterion: >-
    For each V1 neuron, the area under the ROC curve that separates its activity after the visual stimulus
    from its activity without it (legend). Neurons are split into responsive and not, and the shares are
    compared by a Wilcoxon rank-sum test (legend). Reproduced when both shares are within tolerance and the
    KO share is lower at p < 0.05; partially reproduced when the KO share is lower at p < 0.05 but a share
    is outside tolerance; not reproduced otherwise. Open, what the ROC compares; the paper does not say.
    Readings are spike counts per trial after onset against (a) the same length of time before onset in the
    same trials and (b) trials without a visual stimulus. Open, the window, with the readings 0 to 0.1 s
    (stimulus duration), 0 to 0.2 s (peak times in Extended Data Figure 1a) and 0 to 0.5 s (up to the second
    presentation). Open, what makes a neuron responsive. The plotted values are all above about 0.54, so
    only neurons with increased activity were kept; the reading is an AUC above 0.5 that is significant at
    p < 0.05, by the rank-sum test, which is the test of the AUC. Open, what the reported rank-sum test was
    run on; the reading is each neuron's responsive or not label, by genotype.
- id: edfig1c-lower-specificity
  statement: Visual responses of V1 neurons are less specific in KO mice, with a lower ROC area under the curve.
  source: Extended Data Figure 1c
  quote: with a lower specificity (Wilcoxon rank-sum test
  statistics:
  - {test: Wilcoxon rank-sum test, p: 0.00014}
  criterion: >-
    The AUC of edfig1c-fewer-responsive, compared between genotypes by a Wilcoxon rank-sum test over neurons
    (legend), under the same readings of comparison, window and responsiveness. Reproduced when p < 0.05 with
    the KO median lower; not reproduced otherwise. Medians are reported beside the plotted ones (about 0.65
    and 0.61, by eye). Open, which neurons enter. Readings are (a) the responsive neurons, which the plotted
    values support, and (b) all V1 neurons.
  depends_on: [edfig1c-fewer-responsive]
- id: fig1g-control-laminar
  statement: In control mice the visual response in V1 is laminar, earliest and strongest in layer 4 (0.3 to 0.5 mm deep) and then in the superficial and deep layers.
  source: Figure 1g; Results, Dnmt1 deletion in PV interneurons alters cortical network activity, paragraph 3
  quote: showed a well-defined laminar organization, with the earliest and strongest responses in layer 4 (0.3 – 0.5 mm) and subsequent activation of the superficial and infragranular layers
  criterion: >-
    LFP and CSD of control V1 by depth, as in the Methods. The LFP is averaged over noise-pattern trials and
    baseline-corrected, contacts at the same depth are averaged, and the CSD is the spline inverse CSD of
    Pettersen et al. with 0.3 S/m within and above cortex, smoothed by a Gaussian of 0.1 mm s.d. The maps
    are averaged over control recordings (Figure 1g). Reproduced when the strongest CSD sink lies between
    0.27 and 0.55 mm (the reported range widened by 10% of each bound) and the sink there comes no later than
    the sinks above and below; partially reproduced when only one of the two holds. The paper reports no
    test, and this rule follows its words. The depth of the largest negative LFP is reported too. Open, how
    the earliest response was measured, with the readings (a) time of the sink's peak and (b) time it
    reaches half its peak. Open, how the cortical surface (depth 0) was found; the dataset's own depths are
    used where given. Open, the source diameter of the inverse CSD, which the Methods do not give.
- id: fig1h-lfp-reduced
  statement: The visually evoked LFP in V1 is smaller in KO than in control mice across cortical layers.
  source: Figure 1g and 1h; Results, Dnmt1 deletion in PV interneurons alters cortical network activity, paragraph 3
  quote: In contrast, excitatory responses across all cortical layers were reduced in KO mice
  criterion: >-
    The LFP averaged over noise-pattern trials without laser, baseline-corrected (Methods), and averaged over
    depth within cortex for each recording, then shown as mean and SEM across recordings (Figure 1h legend).
    The excitatory response is the first negative deflection after onset, which Figure 1h plots within 0 to
    0.25 s. The paper reports no test, so the rule follows its display. Reproduced when the KO mean
    deflection is smaller than the control one with mean plus or minus SEM not overlapping, and it is smaller
    in the superficial, layer 4 and deep thirds of Figure 1g (above 0.3 mm, 0.3 to 0.5 mm, below 0.5 mm);
    partially reproduced when it is smaller but the SEMs overlap or one depth range fails. The peaks are
    reported beside the plotted ones (about -70 and -33 uV, by eye). Open, the length of the LFP baseline,
    read as the 1 s before onset given for the PETHs ("similarly baseline-corrected"). Open, whether the peak
    is taken from each recording or from the mean trace; both are shown. The cortical depth range is that
    plotted in Figure 1g, 0 to 1 mm.
- id: fig1h-rebound-absent
  statement: The positive (inhibitory) rebound that follows the visually evoked LFP response in control mice is absent in KO mice.
  source: Figure 1h; Results, Dnmt1 deletion in PV interneurons alters cortical network activity, paragraph 3
  quote: the inhibitory rebound component typically associated with feedback inhibition was absent (Fig. 1h)
  criterion: >-
    The depth-averaged V1 LFP of fig1h-lfp-reduced. The rebound is the positive deflection after the first
    negative one, before 0.25 s, the end of the plotted trace. The paper names no test or threshold for its
    absence, so the rule follows its display of mean and SEM across recordings. Reproduced when the control
    mean trace rises above zero by more than its SEM in this period and the KO mean trace does not; not
    reproduced when the KO trace does so too, or the control trace does not. The size of both is given
    (about +16 and 0 uV in the figure, by eye). The baseline is open as in fig1h-lfp-reduced.
  depends_on: [fig1h-lfp-reduced]
- id: fig1ij-gamma-reduced
  statement: Visually evoked gamma oscillations (30 to 90 Hz) in V1 are strongly reduced in KO mice.
  source: Figure 1i and 1j; Results, DNMT1 deficiency in PV interneurons impairs gamma synchrony, paragraph 1
  quote: KO mice displayed strongly diminished gamma oscillations (30–90 Hz) in comparison to control mice
  criterion: >-
    The percent change of V1 LFP power during the 5-s drifting gratings, the stimulus the Methods give for
    gamma, from baseline (Figure 1i legend), averaged over cortical depth and shown as mean and SEM (Figure
    1j). The paper reports no test, so the rule follows its display. Each recording's change is averaged
    over 30 to 90 Hz. Reproduced when the KO mean is lower than the control mean with mean plus or minus SEM
    not overlapping; partially reproduced when it is lower but they overlap; not reproduced otherwise. Open,
    the spectral estimator, which the paper does not name; a multitaper and a Welch estimate are both run.
    Open, the baseline, read as the 1 s before stimulus onset as for the PETHs. Open, the response window,
    with the readings (a) the whole 5 s and (b) the 5 s without the first 0.5 s, to leave out the onset
    response. Open, what the SEM is across, read as recordings, as in Figure 1h. The LFP is filtered at 0.5
    to 100 Hz (Methods), and the band lies within it.
- id: fig1ij-low-frequency-shift
  statement: Visually evoked oscillations lie in the gamma band in control mice, and at much lower frequencies (below 20 Hz) in KO mice.
  source: Figure 1i and 1j
  quote: Visually evoked oscillations in control mice matched the gamma band (30–90 Hz), while in KO mice oscillations of much lower frequencies (< 20 Hz) occurred
  criterion: >-
    The spectra of fig1ij-gamma-reduced, under the same readings. Reproduced when the largest change in the
    KO mean spectrum is below 20 Hz, and the control spectrum has its largest change within 30 to 90 Hz, or a
    peak within that band that the KO spectrum lacks; partially reproduced when only the KO part or only the
    control part holds. The second form for controls is allowed because the plotted control spectrum is
    highest near 25 Hz, just below the band the legend names, with a further peak near 70 Hz (by eye). The
    paper reports no test.
  depends_on: [fig1ij-gamma-reduced]
- id: edfig1de-s1-control-response
  statement: In control mice whisker stimulation evokes a brief S1 response that is largest in layer 5 and is followed by a positive (inhibitory) rebound.
  source: Extended Data Figure 1d and 1e; Results, Dnmt1 deletion in PV interneurons alters cortical network activity, paragraph 4
  quote: In controls, tactile input evoked robust and temporally precise responses, peaking in layer 5, followed by a characteristic inhibitory rebound reflecting feedback inhibition
  criterion: >-
    LFP and CSD of control S1 for air puffs alone, computed as in fig1g-control-laminar. Reproduced when the
    strongest response lies in layer 5 and the depth-averaged LFP rises above zero by more than its SEM
    across recordings after the first negative deflection; partially reproduced when one holds. The paper
    reports no test. Open, the depth of layer 5, which the paper does not give; the plotted control maximum is
    near 0.8 mm (by eye), and the dataset's own layer labels are used where it has them. Readings of
    "response" are (a) the CSD sink and (b) the negative LFP. The air-puff duration and strength are not in
    the Methods.
- id: edfig1de-s1-response-altered
  statement: In KO mice the S1 response to whisker stimulation is weaker, less precise in time and prolonged, and lacks the inhibitory rebound.
  source: Extended Data Figure 1d and 1e; Results, Dnmt1 deletion in PV interneurons alters cortical network activity, paragraph 4
  quote: Dnmt1 KO mice showed markedly weaker and less temporally precise responses that were prolonged and lacked the inhibitory rebound
  criterion: >-
    The depth-averaged S1 LFP for air puffs alone, as mean and SEM across recordings (Extended Data Figure
    1e). The paper reports no test, so the rule follows its display. Three parts are judged, (1) the KO
    negative peak is smaller than the control one with mean plus or minus SEM not overlapping; (2) the KO
    negative deflection lasts longer; (3) the control mean rises above zero by more than its SEM after the
    negative peak and the KO mean does not, within the plotted 0.5 s. Reproduced when all three hold,
    partially reproduced when one or two do. Open, how duration was measured, with the readings (a) full
    width at half maximum, the measure of Extended Data Figure 1b, and (b) time until the trace returns to
    baseline. The LFP baseline is open as in fig1h-lfp-reduced.
- id: edfig1f-s1-pv-suppression
  statement: Activating PV interneurons during whisker stimulation strongly reduces the S1 response peak in control mice and has little effect in KO mice.
  source: Extended Data Figure 1f; Results, Dnmt1 deletion in PV interneurons alters cortical network activity, paragraph 4
  quote: while PV activation strongly suppressed peak responses in controls, it had little effect in KO mice
  criterion: >-
    The negative peak of the depth-averaged S1 LFP for air puffs with concurrent laser (Extended Data Figure
    1f) against air puffs alone (Extended Data Figure 1e). The paper reports no test or threshold for "little
    effect". Reproduced when the control peak is smaller with the laser, with mean plus or minus SEM across
    recordings not overlapping, and the KO reduction is smaller than the control one with KO mean plus or
    minus SEM overlapping between conditions; partially reproduced when the KO reduction is smaller but the
    KO SEMs do not overlap; not reproduced otherwise. Open, the measure of the reduction, with the readings
    (a) in uV and (b) as a percentage of the peak without laser. Open, when the air puff comes within the 3-s
    laser pulse; the recorded trial times settle it.
  depends_on: [edfig1de-s1-control-response, edfig1de-s1-response-altered]
- id: edfig2bcd-water-maze
  statement: KO and control mice learn the Morris water maze equally well, with no effect of genotype on success rate, swimming distance or path efficiency.
  source: Extended Data Figure 2b to 2d
  quote: Mice of both genotypes similarly improved their success rate across sessions ... Mice of both genotypes similarly improved their swimming distances ... did not differ in knockout mice
  statistics:
  - {about: success rate, test: Binomial test, p: 0.716, n: 8 mice per genotype}
  - {about: 'swimming distance, genotype', test: repeated-measures two-way ANOVA, p: 0.63, n: 8 mice per genotype}
  - {about: 'swimming distance, sessions', test: repeated-measures two-way ANOVA, p: 1.3e-22, n: 8 mice per genotype}
  - {about: 'swimming distance, genotype by session', test: repeated-measures two-way ANOVA, p: 0.92, n: 8 mice per genotype}
  - {about: 'path efficiency, genotype', test: repeated-measures two-way ANOVA, p: 0.11, n: 8 mice per genotype}
  - {about: 'path efficiency, sessions', test: repeated-measures two-way ANOVA, p: 7.9e-15, n: 8 mice per genotype}
  - {about: 'path efficiency, genotype by session', test: repeated-measures two-way ANOVA, p: 0.36, n: 8 mice per genotype}
  criterion: >-
    A claim of absence, judged on the paper's tests (legend), a binomial test on success rate and
    repeated-measures two-way ANOVAs (genotype, session) on swimming distance and path efficiency. Reproduced
    when no genotype or interaction effect has p < 0.05; not reproduced when any does. The session effects
    are reported. How the binomial test was set up is not stated.
- id: edfig2fg-task-learning
  statement: KO mice learn and perform the visual evidence accumulation task as well as control mice.
  source: Extended Data Figure 2f and 2g; Results, Dnmt1 deletion in PV interneurons alters cortical network activity, paragraph 5
  quote: KO mice acquired the visual evidence accumulation task as efficiently as controls, with no differences in learning curves or performance
  criterion: >-
    A claim of absence for 3 control and 4 KO mice. The figure marks the learning curves (fraction correct by
    session) and the psychometric curves (fraction correct by difference in cues) "n.s." with no test named.
    The Methods' general rule is a two-way ANOVA for normally distributed data. Reproduced when neither
    measure has a genotype effect at p < 0.05; not reproduced when either does. The choice of test is open.
- id: edfig2h-alm-visual-weaker
  statement: ALM neurons of trained mice respond less to visual stimulation in KO than in control mice.
  source: Extended Data Figure 2h
  quote: Firing rates of ALM neurons in response to visual stimulation in trained mice showed weaker signals in knockout compared to control mice
  statistics:
  - {test: 'not named, marked ** in the figure', p: 0.01, p_relation: '<'}
  criterion: >-
    The baseline-subtracted firing rate of ALM neurons in response to visual stimuli (Methods; axis "Change
    in firing rate"), compared over neurons by a Wilcoxon rank-sum test, the test of the matching V1 panel
    (Figure 1f). Reproduced when p < 0.05 with the KO median lower. Open, the test, the selection of neurons,
    the response window, and whether the stimuli are the noise patterns the Methods name for ALM or the task
    cues; the paper fixes none.
- id: edfig2i-alm-pv-inhibition-weaker
  statement: Optogenetic activation of PV interneurons inhibits ALM neurons less in KO than in control mice.
  source: Extended Data Figure 2, drawn panel i (panel j in the legend)
  quote: PV-induced inhibition was significantly weaker in knockout mice compared to control animals
  statistics:
  - {test: 'not named, marked ** in the figure', p: 0.01, p_relation: '<'}
  criterion: >-
    As fig1d-pv-inhibition-weaker, for ALM neurons inhibited during the laser, baseline-corrected (legend),
    with the same open details and readings. The test is not named and is read as the Wilcoxon rank-sum test
    of Figure 1d. Reproduced when p < 0.05 with the KO median closer to zero.
- id: edfig2j-alm-pv-impairs-decisions
  statement: Activating PV interneurons in ALM lowers task performance in both control and KO mice.
  source: Extended Data Figure 2, drawn panel j (panel i in the legend)
  quote: Optogenetic activation of PV cells in the ALM likewise impaired decision-making in control (n = 3, top) and knockout (n = 2, bottom) mice
  statistics:
  - {about: 'control, light on against off', test: 'not named, marked *** in the figure', p: 0.001, p_relation: '<', n: 3 mice}
  - {about: 'KO, light on against off', test: 'not named, marked *** in the figure', p: 0.001, p_relation: '<', n: 2 mice}
  criterion: >-
    The fraction of correct responses with light on against light off, by genotype. Reproduced when it is
    lower with light on in both genotypes at p < 0.05; partially reproduced when in one. The test is not
    named, and with 3 and 2 mice it is probably over trials or sessions; the paper does not say which.
- id: ed-tables-depression-models
  statement: The bulk RNA-seq changes in KO mice overlap with genes changed in other mouse lines, some of which show depression- or anxiety-related behavior.
  source: Extended Data Tables 1 and 2; Results, DNMT1 deficiency in PV interneurons impairs gamma synchrony, paragraph 2
  quote: bulk RNA sequencing also revealed transcriptional changes in Pvalb-Cre/Dnmt1 KO mice resembling those in models of depression and anxiety
  data: with_inputs
  criterion: >-
    Enrichment of the up- and downregulated genes for gene sets of other mouse lines. The strongest entries
    marked as depression or anxiety models are the Htt HTT exon1 142Q mouse for upregulated genes (21 genes,
    5-fold, FDR 2.70E-06) and the Htt CAG 7/16 knock-in for downregulated genes (14 genes, 5.4-fold, FDR
    4.90E-05). Reproduced when both are enriched at FDR < 0.05. The paper has no Methods for the bulk
    RNA-seq, and names neither the enrichment tool, the gene-set source nor the thresholds, so the claim
    cannot be tested from the paper alone.
- id: fig2b-home-cage-activity
  statement: KO mice are less active in their home cage than control mice.
  source: Figure 2a and 2b
  quote: Comparison of multiple 30-min time intervals revealed consistently lower activity levels of KO mice
  statistics:
  - {about: genotype, test: two-way ANOVA, p: 1.9e-05, n: 6 mice per genotype}
  - {about: time bin, test: two-way ANOVA, p: 0.98, n: 6 mice per genotype}
  - {about: genotype by time bin, test: two-way ANOVA, p: 0.91, n: 6 mice per genotype}
  criterion: >-
    The area of pixels that differ between every fifth video frame, in 30-min periods, for 3 cages of 2 mice
    per genotype (Methods, Home cage activity), on the log scale of Figure 2b. Reproduced when a two-way
    ANOVA (genotype, time bin) has a genotype effect at p < 0.05 with KO lower.
- id: fig2c-rotarod
  statement: KO mice perform normally on the rotarod.
  source: Figure 2c
  quote: with increasing velocity showed no apparent motor deficits in knockout mice
  statistics:
  - {test: ANOVA, p: 0.31, n: 13 Ctrl and 11 KO mice}
  criterion: >-
    A claim of absence, judged on the paper's ANOVA of latency to fall over three trials per mouse (Methods,
    Rotarod). Reproduced when the genotype effect has p of 0.05 or more; not reproduced below. Whether the
    trials were averaged by mouse is not stated; the plot shows more points than mice.
- id: fig2d-wire-hang
  statement: KO mice fall sooner than control mice in the wire hang test.
  source: Figure 2d
  quote: hang test showed a significantly reduced latency to fall in KO mice
  statistics:
  - {test: ANOVA, p: 3.0e-06, n: 13 Ctrl and 11 KO mice}
  criterion: >-
    The latency to fall over three trials of at most 5 min per mouse (Methods, Wire hang test), compared by
    ANOVA (legend). Reproduced when p < 0.05 with KO shorter.
- id: fig2e-body-weight
  statement: KO mice weigh more than control mice.
  source: Figure 2e
  quote: Body weights were elevated for KO mice compared to controls
  statistics:
  - {test: ANOVA, p: 0.0068, n: 43 Ctrl and 33 KO mice}
  criterion: Body weight compared by ANOVA (legend). Reproduced when p < 0.05 with KO heavier.
- id: edfig3-food-intake
  statement: KO mice eat as much as control mice, whether group-housed or housed alone.
  source: Extended Data Figure 3a and 3b
  quote: mice had the same food consumption rates (n = 8 mice per genotype) ... both the absolute feed intake as well as the absolute water intake were not altered
  criterion: >-
    A claim of absence for pellet weight eaten per mouse and day in group-housed mice (4 cages of 2 per
    genotype) and for the absolute food and water intake of single-housed mice (4 Ctrl and 6 KO) (Methods,
    Food intake). The figure marks them "n.s." and names no test; the Methods' general rule is a two-tailed
    Student's t-test for normal data and a Wilcoxon rank-sum test otherwise. Reproduced when none has
    p < 0.05; not reproduced when any does.
- id: edfig3c-relative-intake
  statement: Relative to body weight, KO mice eat and drink less than control mice.
  source: Extended Data Figure 3c
  quote: the respective intake relative to the animals' body weight showed a significant reduction in food and water intake in knockout mice
  criterion: >-
    Daily food and water intake per gram of body weight in single-housed mice (4 Ctrl and 6 KO). The figure
    marks both with one asterisk and names no test; the readings are a two-tailed Student's t-test and a
    Wilcoxon rank-sum test (Methods, Statistics). Reproduced when both measures are lower in KO at p < 0.05;
    partially reproduced when one is.
- id: edfig3d-hormones
  statement: Leptin is raised in the blood of KO mice, while the other hormones measured, including ghrelin, insulin and PYY, are unchanged.
  source: Extended Data Figure 3d
  quote: Blood levels of various appetite-regulating hormones were unaltered by the Dnmt1-knockout (n(Control) = 19, n(Knockout) = 16). Prominently, only leptin levels were increased in knockout mice
  statistics:
  - {about: leptin, test: 'not named, marked *** in the figure', p: 0.001, p_relation: '<', n: '19 Ctrl and 16 KO in the legend, 6 per genotype in the Methods'}
  criterion: >-
    Blood concentrations of ghrelin, GLP-1, glucagon, insulin, leptin, PYY and TNF-alpha from the Luminex
    assay (Methods). Reproduced when leptin is higher in KO at p < 0.05 and no other differs at p < 0.05;
    partially reproduced when leptin is higher but another differs too. The test is not named; the readings
    are a two-tailed Student's t-test and a Wilcoxon rank-sum test (Methods, Statistics).
- id: edfig4-pv-hypothalamus-count
  statement: The distribution and number of PV cells in subcortical regions that regulate appetite are unchanged in KO mice.
  source: Extended Data Figure 4a and 4b
  quote: Quantitative comparisons of PV interneurons in these ... regions revealed no differences between control and knockout animals
  criterion: >-
    A claim of absence for counts of tdTomato-positive cells per region in coronal slices of 4 Ctrl and 3 KO
    mice. No test is named in the legend. Reproduced when no region differs at p < 0.05, by the tests the
    Methods allow for two groups (Student's t-test or Wilcoxon rank-sum); not reproduced when one does.
- id: edfig5-pv-pomc-agrp
  statement: PV cells in the arcuate nucleus do not overlap with POMC neurons and overlap only partly with the GABA-expressing (putative AgRP) cells.
  source: Extended Data Figure 5; Results, DNMT1 deficiency in PV interneurons impairs gamma synchrony, paragraph 2
  quote: The tdTomato-labeling (white arrows) did not overlap with the β-endorphin staining in both Pvalb-Cre/tdTomato (control) and knockout mice
  criterion: >-
    Overlap of tdTomato with beta-endorphin and with GABA staining. The paper shows example images and gives
    no counts. Reproduced when no tdTomato-positive cell is beta-endorphin positive and some but not all are
    GABA positive. The GABA staining shown is from the anterior hypothalamic nucleus of a control mouse,
    while the Results speak of the arcuate nucleus and AgRP.
- id: fig2f-nest-building
  statement: KO mice build poorer nests than control mice.
  source: Figure 2f
  quote: Nest-building capacities were significantly decreased in KO (n = 25) versus control mice
  statistics:
  - {about: genotype, test: generalized estimating equation model, p: 0.006, n: 24 Ctrl and 25 KO mice}
  criterion: >-
    Nest scores from 1 to 5, two tests a week apart per mouse (Methods, Nest-building test), in a generalized
    estimating equation model (legend). Reproduced when the genotype effect has p < 0.05 with KO lower. The
    model's family and working correlation are not stated.
- id: fig2g-coat-state
  statement: KO mice have a worse coat state than control mice.
  source: Figure 2g
  quote: significantly higher rankings of the knockout mice, indicating worsened fur care
  statistics:
  - {test: Mann-Whitney U test, p: 0.026, n: 12 mice per genotype}
  criterion: >-
    The coat score over seven body regions, each 0, 0.5 or 1 (Methods, Coat state), compared by a
    Mann-Whitney U test (legend). Reproduced when p < 0.05 with KO higher.
- id: fig3a-wheel-running
  statement: KO mice run less on a voluntary wheel than control mice, above all in the dark phase.
  source: Figure 3a; Results, DNMT1 deficiency in PV interneurons impairs gamma synchrony, paragraph 3
  quote: voluntary wheel running was strongly reduced (Fig. 3a), particularly during the dark phase
  criterion: >-
    Wheel turns per hour over up to three nights in 11 Ctrl and 9 KO mice (Methods, Voluntary wheel running),
    averaged by genotype (Figure 3a). The paper reports no test. Reproduced when the KO mean is below the
    control mean in the dark phase and the difference is larger there than in the light phase; partially
    reproduced when only the first holds.
- id: fig3b-mounting
  statement: KO males spend less time mounting females than control males.
  source: Figure 3b
  quote: revealed that KO males spent significantly less time trying to mount the females
  statistics:
  - {test: Student's t-test, p: 0.019, n: 8 mice per genotype}
  criterion: >-
    The time spent mounting in a 10-min encounter (Methods, Interaction test), compared by Student's t-test
    (legend). Reproduced when p < 0.05 with KO lower.
- id: fig3b-social-sniffing
  statement: KO and control males spend similar time sniffing females.
  source: Figure 3b
  quote: they spent similar times sniffing their conspecifics
  statistics:
  - {test: Student's t-test, p: 0.44, n: 8 mice per genotype}
  criterion: >-
    A claim of absence, judged on the paper's Student's t-test of sniffing time in the same encounters.
    Reproduced when p is 0.05 or more; not reproduced below.
- id: fig3c-urine-sniffing
  statement: Female urine increases sniffing time in control males but not in KO males.
  source: Figure 3c
  quote: pooled urine from female C57B/6J mice significantly increased time spent sniffing in control but not in KO mice
  statistics:
  - {about: genotype by stimulant type, test: linear mixed effects model, p: 0.048, n: 8 mice per genotype}
  - {about: 'Ctrl, water against urine', test: Tukey post-hoc test, p: 0.0017, n: 8 mice}
  - {about: 'KO, water against urine', test: Tukey post-hoc test, p: 0.25, n: 8 mice}
  - {about: 'water, Ctrl against KO', test: Tukey post-hoc test, p: 1.0, n: 8 mice per genotype}
  - {about: 'urine, Ctrl against KO', test: Tukey post-hoc test, p: 0.0413, n: 8 mice per genotype}
  criterion: >-
    Sniffing time in 3 min for water and then urine (Methods, Female urine sniffing test), in a linear mixed
    effects model with genotype, stimulant type and their interaction, and Tukey post-hoc tests (legend).
    Reproduced when the interaction and the control difference have p < 0.05 and the KO difference does not.
    The random effects are not stated; the mouse is the reading the repeated design supports.
- id: fig3e-arena-latency
  statement: KO mice take longer than control mice to approach the food pellet in the novelty-suppressed feeding arena.
  source: Figure 3e
  quote: KO mice displayed a significantly increased latency to approach the presented food pellet in the arena compared to controls
  criterion: >-
    The latency in the arena after 24 h without food, 10 mice per genotype (Methods, Novelty-suppressed
    feeding test). Reproduced when KO is longer at p < 0.05. The figure marks one asterisk and names no test;
    the readings are a two-tailed Student's t-test and a Wilcoxon rank-sum test (Methods, Statistics).
- id: fig3d-forage-near-walls
  statement: In the arena KO mice stay closer to the walls, with a larger mean distance to the pellet.
  source: Figure 3d; Results, Dnmt1 deletion in PV interneurons leads to increased anxiety, paragraph 2
  quote: foraged closer to the walls of the arena, reflected by an increased mean distance to the pellet
  criterion: >-
    The mean distance of the tracked mouse to the pellet until it approaches the pellet (Figure 3d, tracked
    with DeepLabCut). Reproduced when the mean over KO mice is larger. The paper reports neither the
    distances nor a test, and does not say which tracked body part was used.
- id: fig3f-home-cage-latency
  statement: In their home cage, food-deprived KO mice approach the pellet faster than control mice.
  source: Figure 3f
  quote: KO mice approached the same food pellet significantly faster than control mice
  criterion: >-
    The latency in the home cage straight after the arena test, 10 mice per genotype. Reproduced when KO is
    shorter at p < 0.05. The test is not named, with the same readings as in fig3e-arena-latency.
- id: edfig6-weight-loss-consumption
  statement: Weight loss after food deprivation, and the amount eaten in 5 min in the home cage, are similar in the two genotypes.
  source: Extended Data Figure 6a and 6b
  quote: lost similar amounts of weight after food deprivation. (b) In their home cages, mice of both genotypes consumed similar amounts of the pellet in a 5-min time window
  criterion: >-
    A claim of absence for lost weight over initial weight and pellet weight eaten, 10 mice per genotype. The
    figure marks both "n.s." with no test named; the readings are a two-tailed Student's t-test and a
    Wilcoxon rank-sum test (Methods, Statistics). Reproduced when neither differs at p < 0.05; not reproduced
    when either does.
- id: fig4ab-cell-types
  statement: Clustering of cortical nuclei yields the expected neuronal and glial cell types, including excitatory neurons, PV and other interneurons, oligodendrocytes, astrocytes and microglia.
  source: Figure 4a and 4b
  quote: revealed the expected diversity of neuronal and glial cell types, including excitatory neurons, PV and non-PV interneurons, oligodendrocytes, astrocytes, and microglia
  criterion: >-
    Leiden clusters from Trailmaker with default parameters, clusters under 0.3% of nuclei removed, annotated
    from the top 50 up- and downregulated markers per cluster (Wilcoxon rank-sum, presto) against published
    markers (Methods, Single-nucleus RNA sequencing). Reproduced when every type named in the statement has a
    cluster with its marker in Figure 4b.
- id: edfig7-excitatory-proportions
  statement: KO cortex has larger shares of layer 2/3 IT and layer 4 sensory neurons and a smaller share of layer 5/6 IT neurons.
  source: Extended Data Figure 7; Results, Single-nucleus transcriptomics, paragraph 3
  quote: Population analysis revealed increased proportions of layer 2/3 intratelencephalic (IT) and layer 4 sensory neurons, combined with a marked reduction in layer 5/6 IT neurons
  statistics:
  - {about: layer 2/3 IT, test: two-sample proportion test, p: 0.0082}
  - {about: layer 4 sensory, test: two-sample proportion test, p: 0.0142}
  - {about: layer 5/6 IT, test: two-sample proportion test, p: 7.0582e-12}
  criterion: >-
    The share of each cluster among all cells of a genotype, compared by a two-sample proportion test
    (legend). Reproduced when all three differ at p < 0.05 in the stated direction; partially reproduced when
    two do. The paper cautions that these shifts may be partly technical. Other clusters it reports as
    different are deep-layer ET, corticospinal types I and II, astrocytes and endothelial cells.
  depends_on: [fig4ab-cell-types]
- id: fig4c-deg-layers-4-6
  statement: Many genes are differentially expressed in KO mice, most prominently in excitatory neurons of layers 4 to 6.
  source: Figure 4c
  quote: transcriptional alterations across multiple cell types between samples from control and KO mice, with prominent changes in excitatory neurons of layers 4–6
  criterion: >-
    Differentially expressed genes per cluster at log2 fold change of 0.26 or more in size and adjusted
    p < 0.05 (Figure 4c legend). Reproduced when the four clusters of Figure 4c (layer 4 sensory, layer 5/6
    IT, layer 5a IT, layer 6 CT) are among those with the most such genes. The paper prints no counts, and
    does not name the test between genotypes.
  depends_on: [fig4ab-cell-types]
- id: fig4d-layer4-go
  statement: Genes changed in layer 4 excitatory neurons are enriched for synaptic transmission, structure and organization.
  source: Figure 4d
  quote: in the layer 4 sensory neurons reveal an enrichment for biological processes related to synaptic transmission, organization, and activity
  data: with_inputs
  criterion: >-
    Gene ontology (biological process) enrichment of the layer 4 genes of fig4c-deg-layers-4-6. Reproduced
    when terms for synaptic transmission and for synapse organization or structure, as listed in Figure 4d,
    are enriched at adjusted p < 0.05. The tool and the background gene set are not named.
  depends_on: [fig4c-deg-layers-4-6]
- id: fig4ef-pv-output-shift
  statement: In KO mice inferred signaling from PV interneurons rises most toward layer 4 neurons, rises modestly toward layer 5/6 IT and layer 6 CT neurons, and falls slightly toward layer 2/3 IT and deep-layer ET neurons.
  source: Figure 4e and 4f; Results, Single-nucleus transcriptomics, paragraph 6
  quote: Outputs from PV cells were prominently increased toward ... layer 4 sensory neurons ... Modest increases occurred toward layer 5/6 IT and layer 6 corticothalamic neurons, whereas projections to layer 2/3 IT ... were slightly reduced
  data: with_inputs
  criterion: >-
    CellChat 1.6.1 with the CellChat database (Methods), run per genotype on the annotated clusters, and the
    KO minus control interaction strength from PV interneurons (Figure 4e and 4f). Reproduced when the
    largest increase among excitatory targets is to layer 4 and the other signs match; partially reproduced
    when only the layer 4 part holds. The CellChat parameters are not stated.
  depends_on: [fig4ab-cell-types]
- id: fig4ef-pv-input-decline
  statement: In KO mice inferred signaling from several excitatory neuron types to PV interneurons falls.
  source: Figure 4e and 4f; Results, Single-nucleus transcriptomics, paragraph 6
  quote: inputs from multiple excitatory neurons to PV interneurons declined
  data: with_inputs
  criterion: >-
    From the CellChat comparison of fig4ef-pv-output-shift, the KO minus control interaction strength from
    each excitatory cluster to PV interneurons. "Multiple" is read as at least two. Reproduced when at least
    two decline and more decline than rise; partially reproduced when at least two decline but as many or
    more rise.
  depends_on: [fig4ab-cell-types]
- id: fig5a-perineuronal-oligodendrocytes
  statement: Pdgfc-positive (perineuronal) cells among newly mature oligodendrocytes are fewer in KO cortex, while the overall share of oligodendrocyte-lineage cells is unchanged.
  source: Figure 5a; Results, Single-nucleus transcriptomics, paragraph 7
  quote: The Pdgfc-expressing population within newly mature oligodendrocytes, representing perineuronal oligodendrocytes, is significantly reduced in the KO cortex
  statistics:
  - {about: Pdgfc-positive newly mature oligodendrocytes, test: two-sample proportion test, p: 0.005}
  criterion: >-
    The share of Pdgfc-positive newly mature oligodendrocytes among all cells of a genotype (Figure 5a axis,
    "of total"), compared by a two-sample proportion test (legend). Reproduced when KO is lower at p < 0.05
    and the lineage clusters of Extended Data Figure 7 (OPC, newly mature, myelinating) do not differ by the
    same test; partially reproduced when only the first holds. Open, the expression that makes a cell
    Pdgfc-positive, read as any count above zero.
  depends_on: [fig4ab-cell-types]
- id: edfig8-perineuronal-genes
  statement: Perineuronal oligodendrocytes of KO mice express less Sgk1, Fkbp5, Bcl2l1, Htra1, Mobp and Zbtb16.
  source: Extended Data Figure 8; Results, Single-nucleus transcriptomics, paragraph 7
  quote: downregulated genes implicated in stress-resilience, ECM-remodeling, and structural programs (Sgk1, Fkbp5, Bcl2l1, Htra1, Mobp, Zbtb16)
  criterion: >-
    Differential expression in the Pdgfc-positive newly mature oligodendrocytes at log2 fold change of 0.26
    or more in size and adjusted p < 0.05 (legend). Reproduced when all six genes are downregulated by these
    limits; partially reproduced when at least three are. The test is not named.
  depends_on: [fig5a-perineuronal-oligodendrocytes]
- id: fig5b-pv-opc-decoupling
  statement: Inferred signaling between PV interneurons and oligodendrocyte precursor cells falls in both directions in KO mice.
  source: Figure 5b; Results, Single-nucleus transcriptomics, paragraph 7
  quote: decoupling of the PV–oligodendrocyte precursor cells (OPC) axis with decreased signaling in both directions
  data: with_inputs
  criterion: >-
    CellChat 1.6.1 as in fig4ef-pv-output-shift, with perineuronal oligodendrocytes as their own group (Figure
    5b). Reproduced when the KO minus control interaction strength is below zero from PV to OPC and from OPC
    to PV; partially reproduced when in one direction.
  depends_on: [fig5a-perineuronal-oligodendrocytes]
- id: fig5de-incoming-more-altered
  statement: Signaling changes in KO mice are more extensive from oligodendroglial cells to PV interneurons than from PV interneurons to oligodendroglial cells.
  source: Figure 5d and 5e; Results, Single-nucleus transcriptomics, paragraph 8
  quote: more extensive alterations were detected in the incoming direction
  data: with_inputs
  criterion: >-
    From the CellChat comparison of fig5b-pv-opc-decoupling, the number of ligand-receptor pair and cell type
    combinations whose communication probability changes, incoming (Figure 5e) against outgoing (Figure 5d).
    Reproduced when more change in the incoming direction. The size of change needed to count is not stated.
  depends_on: [fig5b-pv-opc-decoupling]
- id: fig5d-pv-to-opc-pairs
  statement: From PV interneurons to OPCs, NRXN2-NLGN1 signaling rises and CNTN1-NRCAM signaling falls in KO mice.
  source: Figure 5d; Results, Single-nucleus transcriptomics, paragraph 8
  quote: NRXN2–NLGN1 signaling was increased in Dnmt1 KO samples, whereas CNTN1–NRCAM communication was reduced
  data: with_inputs
  criterion: >-
    From the CellChat comparison of fig5b-pv-opc-decoupling, the KO minus control communication probability of
    each pair. Reproduced when NRXN2-NLGN1 is above zero and CNTN1-NRCAM below zero for PV to OPC; partially
    reproduced when one is.
  depends_on: [fig5b-pv-opc-decoupling]
- id: fig5e-nrg1-erbb4
  statement: NRG1-ERBB4 signaling from OPCs to PV interneurons falls in KO mice, as the Results state.
  source: Results, Single-nucleus transcriptomics, paragraph 9; Figure 5e
  quote: NRG1–ERBB4 signaling from OPCs to PV interneurons was significantly diminished
  data: with_inputs
  criterion: >-
    The KO minus control communication probability of NRG1-ERBB4 from OPC to PV. The claim follows the text,
    so it is reproduced when the change is below zero and not reproduced when above. Figure 5e contradicts
    the text and plots this pair among the increases, with the largest change in the panel (about 0.06). An
    increase would agree with the figure, and is to be reported so.
  depends_on: [fig5b-pv-opc-decoupling]
- id: fig5e-glia-to-pv-pairs
  statement: Toward PV interneurons, semaphorin-plexin signaling from differentiated oligodendrocytes rises in KO mice, while PTPRM-PTPRM from perineuronal oligodendrocytes and neurexin-neuroligin and TNR-integrin signaling from OPCs fall.
  source: Figure 5e; Results, Single-nucleus transcriptomics, paragraph 9
  quote: signaling was enhanced, particularly from differentiated oligodendrocyte populations ... PTPRM–PTPRM signaling from ... perineuronal oligodendrocytes to PV cells, as well as NRXN–NGLN signaling from ... OPCs, was reduced (Fig. 5e) ... attenuated TNR–integrin inputs onto PV
  data: with_inputs
  criterion: >-
    The KO minus control communication probabilities of the pairs in Figure 5e. Four parts are judged, (1)
    SEMA6A and SEMA6D with their plexins from perineuronal, newly mature and myelinating oligodendrocytes are
    above zero; (2) PTPRM-PTPRM from perineuronal oligodendrocytes is below zero; (3) the neurexin-neuroligin
    pairs plotted for OPCs are below zero; (4) TNR with ITGA9 and ITGB1 from OPCs is below zero. Reproduced
    when all four hold, partially reproduced when two or three do. The Results write NGLN; the figure lists
    NLGN genes. Figure 5e also has increases of PTPRM-PTPRM from the other cell types, which the text does
    not mention.
  depends_on: [fig5b-pv-opc-decoupling]
- id: fig6e-wfa-density
  statement: The intensity of WFA-labeled perineuronal nets is lower in the neocortex of KO mice.
  source: Figure 6e
  quote: Mean corrected WFA signal density is reduced in the neocortex of KO mice
  statistics:
  - {test: paired Student's t-test, p: 0.046, n: 3 biological replicates with 3 slices each per group}
  criterion: >-
    The WFA integrated density in manually drawn regions, background-corrected and divided by area (Methods,
    Microscopy and image analysis), compared by a paired Student's t-test (legend). Reproduced when p < 0.05
    with KO lower. How the replicates were paired is not stated.
- id: fig6f-enwrapped-fraction
  statement: The fraction of S1 PV interneurons enwrapped by perineuronal nets is unchanged in KO mice.
  source: Figure 6f
  quote: of PV interneurons enwrapped by PNNs in S1 of KO mice is unchanged
  statistics:
  - {test: paired Student's t-test, p: 0.277, n: 3 biological replicates with 8 slices per genotype}
  criterion: >-
    A claim of absence, judged on the paper's paired Student's t-test of the fraction of PV cells with WFA
    signal around them (legend; QuPath, Methods). Reproduced when p is 0.05 or more; not reproduced below.
    The QuPath script is described as developed for the study and is not linked.
E
cat > $TMPDIR/w/build.py <<'E'
import re,sys,yaml,unicodedata
sys.path.insert(0,'tools')
from claims_check import norm
raw=open('paper/10.1101-2025.11.18.689032.txt',encoding='utf-8').read().split('\n')
FOOT=('preprint (which was not','The copyright holder','this version posted',';','https://doi.org/10.1101/2025.11.18','doi:','bioRxiv preprint','=== page')
out=[]
for l in raw:
    s=l.strip()
    if re.fullmatch(r'\d{1,4}',s) or any(s==f or (len(f)>3 and s.startswith(f)) for f in FOOT): out.append('\x01')
    elif s: out.append(s)
T=' '.join(out)
C={'-':'[-–—−]',"'":"['’‘]",'–':'[-–—−]','’':"['’‘]"}
def esc(ch): return C.get(ch,re.escape(ch))
def fix(q,i):
    res=[];pos=0
    for frag in [f.strip() for f in q.split('...')]:
        words=[''.join(esc(c) for c in w) for w in frag.split()]
        rx=re.compile(r'[ \x01]+'.join(words))
        # hyphen at line end glued with marker
        m=rx.search(T,pos)
        if not m: print('NO',i,frag); res.append(frag); continue
        pos=m.end()
        res.append(re.sub(r' (\x01 ?)+',' ... ',m.group(0)))
    return ' ... '.join(res)
d=yaml.safe_load(open(sys.argv[1]))
for c in d['claims']:
    if 'quote' in c: c['quote']=re.sub(r'\s+',' ',fix(c['quote'],c['id']))
order=['id','kind','statement','source','quote','inferred','statistics','data','where','depends_on','expected','criterion']
d['claims']=[{k:c[k] for k in order if k in c} for c in d['claims']]
body=yaml.safe_dump(d,sort_keys=False,width=95,allow_unicode=True)
open('claims/linde-2025.yaml','w').write(open(sys.argv[2]).read()+body)
E
python $TMPDIR/w/build.py $TMPDIR/w/c.yaml $TMPDIR/w/head.txt && python tools/claims_check.py claims/linde-2025.yaml paper/10.1101-2025.11.18.689032.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
import os
p=os.environ['TMPDIR']+'/w/c.yaml'; s=open(p).read()
a="""Open, the response window,
    with the readings (a) the whole 5 s and (b) the 5 s without the first 0.5 s, to leave out the onset
    response."""
assert a in s
s=s.replace(a,"""Open, the response window,
    read as the whole 5 s of the grating, the only duration the paper gives.""")
open(p,'w').write(s)
E
python $TMPDIR/w/build.py $TMPDIR/w/c.yaml $TMPDIR/w/head.txt && python tools/claims_check.py claims/linde-2025.yaml paper/10.1101-2025.11.18.689032.txt
python -c "
import yaml;d=yaml.safe_load(open('claims/linde-2025.yaml'))
C=d['claims'];ids={c['id'] for c in C}
print(len(C),sum('quote' in c for c in C),sum('statistics' in c for c in C),sum('criterion' in c for c in C),sum('expected' in c for c in C))
print([x for c in C for x in c.get('depends_on',[]) if x not in ids])
for c in C: print(c['id'],'|',c['quote'])
"; grep -nE "—|[Rr]ather" claims/linde-2025.yaml; sed -n 60,125p claims/linde-2025.yaml; git status --short; ls tests | grep -i claim
```

Result: not kept, because it reads the paper's text.

**Agent**

I've written `claims/linde-2025.yaml`. The checker finds all 56 quotes and all 41 recorded p-values in the text, with 0 problems. This is a first reader's file and still needs the second reader's check.

**Text read**
- I read the bioRxiv preprint posted November 19, 2025 in full: main text, Methods, Extended Data Figures 1 to 8 and Extended Data Tables 1 and 2. I viewed Figures 1 to 5 and Extended Data Figures 1, 2, 3, 6 and 7 as images.
- Supplementary Videos 1 and 2 were not supplied. No claim rests on them.
- The paper links no analysis code and has no data or code availability section.
- I read only the dataset's title and description on figshare. They describe Neuropixels recordings, with LFP and spiking data, from 4 mice.

**Claims**

| | Count |
|---|---|
| Claims | 56 |
| With a quote | 56 |
| With statistics | 26 |
| With a criterion | 56 |
| With expected values | 1 (31% against 22% responsive neurons) |

The first 17 claims cover the V1 and S1 recordings of Figure 1 and Extended Data Figure 1. These match the dataset's description best. The rest cover the ALM recordings, behaviour, hormones, histology and sequencing.

**Open details and the readings named**
- **Spontaneous period:** 1 s before stimulus or laser onset, all time between trials, or the whole recording.
- **PV cells:** no statistic is given for the short-latency response or the rate increase. The authors' own labels come first if the dataset has them.
- **Neurons inhibited by the laser:** any decrease, or a significant one. The window is the 3-s pulse or the 1 s at peak power, and the unit is Hz or relative change.
- **Visual responses:** responsive neurons or all V1 neurons; a window of 0 to 0.2 s or 0 to 0.5 s; first or both presentations; 10-ms bins with interpolation or 1-ms bins for the width.
- **ROC measure:** compared with the time before onset or with trials without a stimulus, over three windows. The rule for calling a neuron responsive is also open.
- **LFP and CSD:** the baseline length, surface depth, layer 5 depth, CSD source diameter, and how response onset and duration were measured.
- **Gamma:** the spectral estimator and baseline are not given, and the response window is read as the whole 5-s grating.
- **LFP, gamma and S1 results:** the paper reports no test, so I set rules that follow its plots of mean and SEM. The second reader should look at these first.
- **Tests not named:** the ALM panels, arena and home-cage latency, food intake, hormones and Extended Data Figure 6.

**Missing from the paper**
- Methods for the bulk RNA-seq, so that claim cannot be tested from the paper alone.
- Air-puff parameters, CellChat settings and the QuPath script.
- Printed medians. The values I read from plots are for comparison only and are never targets.

**Inconsistencies recorded in the file**
- The text says NRG1-ERBB4 signaling from OPCs to PV cells fell, but Figure 5e plots it as the largest increase. The claim follows the text and says so.
- The legend of Extended Data Figure 2 swaps panels i and j.
- The control V1 response peaks near 65 ms in Figure 1g and near 35 ms in Figure 1h.
- Hormone group sizes are 6 per genotype in the Methods, but 19 and 16 in the legend.
- Several legends print "* p < 0.5". I read this as 0.05.

## End of run

37 turns, 5 minutes, $2.19 at API prices, result: success.
