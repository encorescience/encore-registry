# mendoza-halliday-2024 · claims · run 51839857403

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -60; wc paper/*.txt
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
ls -la paper claims | head -60; wc paper/*.txt; grep -n '^#' docs/protocol.md; cat schemas/claims.schema.json; head -c 2500 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
awk '/^#+ .*Reader/{p=1;print;next} /^## /{p=0} p' docs/protocol.md | head -c 28000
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
ls -la paper papers/datasets/mendoza* 2>&1; cat papers/datasets/mendoza*; grep -rl "547d7wmfr" --include=* . 2>/dev/null | head; head -c 45000 paper/*.txt | tail -c 42600 > $TMPDIR/a; head -c 24000 $TMPDIR/a
```

**Agent calls Bash**

```bash
tail -c +26401 paper/*.txt | head -c 25000
```

**Agent calls Bash**

```bash
tail -c +51401 paper/*.txt | head -c 26000
```

**Agent calls Bash**

```bash
tail -c +77401 paper/*.txt | head -c 26000
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/match/dryad-547d7wmfr.yaml; grep -n -B3 -A25 "547d7wmfr" papers/manifest.yaml papers/triage.yaml | cut -c1-400; grep -n -i "supplement" docs/*.md .github/workflows/papers.yml | cut -c1-400; grep -il "supplement[a-z ]*\(is\|was\|were\|are\) not\|without the supplement\|not in the text" claims/*.yaml | wc -l; grep -n "S[1-6][A-J]* \|Table S1" paper/*.txt | grep -o ".\{60\}\(Table S1\|Fig\. S[1-6]\|Figure S[1-6]\).\{30\}"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
for f in claims/*.yaml; do awk '/^[^#]/{exit} {print}' $f | tr '\n' ' ' | sed 's/ # / /g' | grep -o -i "[^.]*supplement[^.]*\(not \|missing\|absent\|without\)[^.]*\." | sed "s|^|$f: |"; done | cut -c1-420 | head -50; ls tools; git log --oneline | head
```

```
claims/aimon-2019.yaml:  The supplementary figures and movies were not supplied; their legends were read.
claims/aksenov-2026.yaml:  The supplement (Figures S1 to S4, and the "Supplement" the Results cite for the Lasso regression) is not under paper/ and was not read.
claims/aksenov-2026.yaml:  Supplementary stimulation data (Figure S2) are not part of the claims.
claims/allen-2026.yaml:  The supplementary data files the Methods name ("Supplementary data: DET Results" and "GSEA results") are not under paper/; only the claim chronic-nachr-subunits-down rests on them.
claims/alonso-2020.yaml:  The figure supplements (Figure 1, figure supplements 1 to 3; Figure 2, figure supplement 1; Figure 6, figure supplement 1) are not in paper/ beyond their titles, so their legends and panels were not read.
claims/anderson-2025.yaml:  Its supplement section, and the PDF under paper/, hold a reviewer's report, which is not used.
claims/arbabi-2023.yaml:  Every claim below rests on numbers the main text states; the full tables of mixed-model results (Table S3, Berg and Gouwens; Table S4, Scala) and the supplementary panels were not read, so features of Figure 4G that the text does not name have no claim.
claims/asari-2009.yaml:  The online supplement (Supplemental Figures S1 to S10) was not supplied and was not read.
claims/azimi-2020.yaml:  The only supplementary file is the transparent reporting form, which was not read.
claims/bakalar-2023.yaml:  Supplemental Figures 1 and 2 are images (cerebellar staining; DAPI in the IHC regions) and were not read; no claim rests on them.
claims/bakalar-2023.yaml: sh and one script per step), six atlas versions (v1 to v3 are single-hemisphere sagittal atlases with 561 labels, matching the 561 regions of the Supplemental Methods) and a PDF manual that could not be read here (no PDF renderer).
claims/barzo-2025.yaml:  In Supplementary file 2 two cells are garbled by spreadsheet date parsing (SD of branched spines in late adulthood, SD of stubby s
[... 93 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c 700 paper/*.txt; python3 - <<'E'
import json
d=json.load(open('targets/dryad.json'))
def f(x):
    if isinstance(x,dict):
        if '547d7wmfr' in json.dumps({k:v for k,v in x.items() if not isinstance(v,(dict,list))}): 
            print(json.dumps({k:v for k,v in x.items() if 'file' not in k.lower()},indent=1)[:5000]); return
        for k,v in x.items():
            if '547d7wmfr' in k: print(k,json.dumps(v)[:4000])
            else: f(v)
    elif isinstance(x,list):
        for v in x: f(v)
f(d)
E
grep -n "ROC\|Cardillo\|Neural Decoding" paper/*.txt | cut -c1-120 | head; grep -n "MT/MST\|rather\|MT or" paper/*.txt | cut -c1-80 | head -3
sed -n 1,60p claims/burman-2023.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
from math import sqrt,erfc
for a,r,ns in [('LPFC',.029,(1271,1129)),('MT',.095,(938,884)),('MST',.16,(1865,1738)),('LIP',.40,(570,518))]:
    for n in ns:
        t=r*sqrt((n-2)/(1-r*r)); print(a,n,round(t,2),erfc(t/sqrt(2)))
E
```

```
LPFC 1271 1.03 0.30136882889210137
LPFC 1129 0.97 0.33007469384614646
MT 938 2.92 0.0035042933158841287
MT 884 2.83 0.004594427162476554
MST 1865 7.0 2.6313237593025946e-12
MST 1738 6.75 1.4436227624557613e-11
LIP 570 10.4 2.4415001941013194e-25
LIP 518 9.91 3.621692844090633e-23
```

**Agent calls Bash**

```bash
cat > claims/mendoza-halliday-2024.yaml <<'EOF'
# Claims for Mendoza-Halliday, Xu, Azevedo & Desimone (2024), Neuron, "Dissociable neuronal
# substrates of visual feature attention and working memory", whose data are in DRYAD:547d7wmfr.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-25, protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. paper/10.1016-j.neuron.2023.12.007.txt, from PubMed Central (PMC10939754, JATS XML):
# Summary, Introduction, Results, Discussion, STAR Methods and the legends of Figures 1 to 6. Its
# header calls it the version of record, but the text ends with the notice of an unedited accepted
# manuscript, so it is the accepted author manuscript. The reference list is empty in the text.
# Not supplied and not read: the supplement (Figures S1 to S6 with their legends, and Table S1)
# and any PDF. The main figures, their tests and the Methods are in the main text, so claims are
# written. Claims on supplementary figures rest on the main-text sentences that cite them, and say
# so. Values drawn only in figures (bar heights, percentages of Figure 2B, 5K, 6I) are not known
# here, so those claims carry a criterion and no expected values.
#
# Code. The key resources table puts the analysis code in the same Dryad deposit as the data
# (doi:10.5061/dryad.547d7wmfr) and links no other repository. A reader does not open the
# dataset's files, so the code was not read. Details marked open below may be settled by it: the
# author should look there first, and follow it where the Methods are silent.
#
# Data the paper used, as it reports them.
# Subjects: two male rhesus macaques, Sh and St. Task: WM-guided feature attention. Times from
# trial onset: fixation 0 to 1000 ms; cue (full-screen moving dots, one of two opposite directions;
# monkey Sh was also trained with four directions 90 degrees apart) 1000 to 1800 ms; delay 1800 to
# 5000 ms; test (two overlapping surfaces in opposite directions) from 5000 ms. Target speed change
# 900 to 2700 ms after test onset, preceded by a distractor change in half of the trials.
# Correct: lever release 120 to 580 ms after the target change. Other outcomes: distractor
# response, early response, no response. Three difficulty levels.
# Optogenetics: Jaws in left and right LPFC-p; lasers on in a random half of the trials, in the
# test period (test-opto, from test onset for 2 s or until the response) or in the delay
# (delay-opto, 2100 to 4100 ms), in separate sessions. Nine sessions in monkey St had unilateral
# test-period inactivation.
# Sessions disagree within the paper: Results, test-opto 22 (Sh) and 44 (St), delay-opto 30 and 39;
# Methods, test-opto 23 and 43, delay-opto 32 and 39.
# Neurons: spike times of sorted neurons in MT, MST, LIP and LPFC-p (both hemispheres).
#   Results, all direction-selective neurons: MT 938, MST 1865, LIP 570, LPFC-p 1271.
#   Methods, after exclusions: test-opto sessions LPFC-p 557, MT 395, MST 690, LIP 289; delay-opto
#   sessions LPFC-p 572, MT 489, MST 1048, LIP 229 (sums 1129, 884, 1738, 518).
#   Optogenetically modulated test-period rates, test-opto: LPFC-p 218, MT 211, MST 309, LIP 77.
#   Optogenetically modulated delay-period rates, delay-opto: LPFC-p 283, MT 291, MST 612, LIP 89.
#   Significant attention, control (both session types pooled): LPFC-p 402, MT 210, MST 487, LIP
#   319; test-opto: 221, 110, 230, 193; delay-opto: 218, 122, 307, 134.
#   Significant WM, control: LPFC-p 455, MST 592, LIP 268; delay-opto: 237, 334, 96.
#
# Methods shared by the criteria, cited as M1 to M9. All are from STAR Methods, "Electrophysiological
# data analysis", unless another place is named.
# M1 Rates and windows. Firing rate in 50 ms bins; one mean rate per trial and period: cue 1000 to
#    1800 ms, delay 2100 to 4100 ms, test 5000 to 5900 ms from trial onset. Correct and error trials
#    are both used (target, early, distractor and no responses).
# M2 Discriminability. auROC between the rates of trials with opposite cue directions, per period,
#    separately in control and opto trials; values below 0.5 are rectified to above 0.5. Sensory,
#    WM and attentional discriminability are the cue, delay and test values.
# M3 Four-direction sessions of monkey Sh. The pair of opposite directions with a significant auROC
#    is used, or the pair with the higher auROC when both are significant. Preferred direction is
#    the one of the pair with the higher mean activity. Open: the pair when neither is significant.
#    Readings: (a) the pair with the higher auROC; (b) the neuron counts as non-significant with
#    either pair, and its auROC is the mean of the two.
# M4 Significance of an auROC. "rectified auROC significantly higher than expected by chance". Open:
#    how it is computed and the alpha. Readings: (a) the P value for area above 0.5 of the Matlab
#    function ROC the Methods cite; (b) the observed rectified auROC against the distribution of
#    rectified auROCs after shuffling direction labels between trials, the paper's chance estimate.
#    Alpha is taken as 0.05, the threshold of the paper's other tests and legends. The number of
#    shuffles is not given; 1000 is a standard choice.
# M5 Neurons of Figure 2. Control trials; a significant auROC in at least one of the three periods;
#    neurons with a mean rate below 2 spikes/s or fewer than 10 trials per condition are left out.
#    Both session types are pooled. Open: the sample. Readings: (a) the neurons counted in the
#    Results (938, 1865, 570, 1271); (b) those counted in the Methods (884, 1738, 518, 1129). The P
#    values printed for Figure 2G (0.30 at r = 0.029, 0.004 at r = 0.095) fit the counts of (a).
# M6 Optogenetically modulated neurons. Among neurons with a significant auROC in any period in
#    control or opto trials, a two-way ANOVA of the period's rate on cue direction and optogenetic
#    condition; modulated when the main effect of condition or the interaction is significant (alpha
#    not stated, taken as 0.05). Open for monkey Sh: (a) the two directions of M3, or (b) all four.
# M7 Normalized rates. A neuron's rate over time in each condition divided by its mean over the whole
#    period of interest and all conditions compared.
# M8 auROC over time. Rates in 50 ms bins convolved in each trial with a 200 ms kernel, then auROC
#    per bin and neuron. Opto and control are compared across neurons at every test or delay period
#    bin by one-tailed Wilcoxon rank sum tests (opto lower); an effect needs two consecutive bins
#    with P < 0.05. Open: the kernel's shape, (a) a 200 ms boxcar, (b) a Gaussian with a 200 ms
#    standard deviation; and the bins tested, (i) the period windows of M1, (ii) the 2 s of laser
#    light (5000 to 7000 ms for the test, 2100 to 4100 ms for the delay).
# M9 Significant neurons compared between conditions (Figures 5J, 5K, 6H, 6I, 6K, 6L). Neurons
#    significant in control trials, pooled over both session types, against neurons significant in
#    opto trials, as independent samples; means by a one-tailed Wilcoxon rank sum test (opto lower).
#    Percentages: the test is not named. Readings: (a) the chi-square test for proportions that the
#    paper uses for its other proportions; (b) the same test one-tailed (opto lower), as the
#    Methods word the question. Open: the denominator. Readings: (i) neurons passing the rate and
#    trial-count exclusions; (ii) of these, the direction-selective neurons, with a significant
#    auROC in any period in control or opto trials.
#
# Not made into claims: the estimate of 5.1 million modulated LPFC-p neurons per session and the 50
# mm2 expression area (they rest on photographs and published neuron densities), the example neurons
# (Figures 1E, 1F, 2A, 5A, 6A) and Figure S1 (patch locations).
schema_version: 2
paper: doi:10.1016/j.neuron.2023.12.007
claims:
- id: fig1gh-lpfc-suppression-specific
  statement: Laser stimulation in the test or the delay period lowers the firing rates of LPFC-p
    neurons during the stimulated period only, without extending into neighboring periods.
  source: Results, Large-scale bilateral optogenetic inactivation of LPFC-p, paragraph 3; Figure 1G
    and 1H
  quote: We confirmed that optogenetic stimulation during the test or delay period decreased the
    firing rates of LPFC-p neurons specifically during the stimulated period, without extending into
    neighboring periods
  criterion: For all LPFC-p neurons of test-opto sessions (Figure 1G) and of delay-opto sessions
    (Figure 1H), each neuron's mean rate in the cue, delay and test periods (M1) in control and in
    opto trials. The paper names no test for these panels; the paired t-test it uses for the same
    comparison in Figure 4 is applied. Reproduced when opto rates are lower at P < 0.05 in the
    stimulated period of both session types and no other period is lower at P < 0.05. Partially
    reproduced when the stimulated periods are lower but another period is too. The interval after
    the laser within the delay (4100 to 5000 ms) is tested in figs5i-no-persistence.
- id: fig1i-one-third-modulated
  statement: Optogenetic stimulation significantly changes the firing rate of about one third of
    LPFC-p neurons, lowering it in 93.5% of these and raising it in 6.5%.
  source: Results, Large-scale bilateral optogenetic inactivation of LPFC-p, paragraph 3
  quote: Across sessions, optogenetic modulation had a significant effect on firing rates in
    approximately 1/3 of the neurons. Firing rates were significantly reduced in 93.5% and increased
    in 6.5% of those neurons.
  expected:
  - quantity: LPFC-p neurons with significant optogenetic modulation
    value: 33.3
    tolerance: 3.33
    unit: percent
  - quantity: modulated neurons whose rate is reduced
    value: 93.5
    tolerance: 9.35
    unit: percent
  criterion: The rate is that of the stimulated period (M1). The 6.5% increased is the complement of
    the 93.5% and is reported. Open are the test and the sample. Readings of the test are (a) the
    ANOVA of M6, main effect of condition or interaction; (b) its main effect of condition alone; (c) an
    unpaired t-test of opto against control trials at P < 0.05, the test the Methods use for
    latency. Readings of the sample are (i) all LPFC-p neurons and (ii) the direction-selective
    neurons, in both session types pooled ("across sessions"). Reproduced when both values are
    within tolerance under one reading; partially reproduced when only one of them is.
- id: fig1i-depth
  statement: The percentage of LPFC-p neurons modulated by the laser is similar across recording
    depths, and somewhat lower at deeper locations.
  source: Results, Large-scale bilateral optogenetic inactivation of LPFC-p, paragraph 3; Figure 1I
  quote: The percentage of modulated neurons was similar across recording depths, with a somewhat
    lower percentage at deeper recording locations
  depends_on:
  - fig1i-one-third-modulated
  criterion: Percentage of modulated LPFC-p neurons, as in fig1i-one-third-modulated, per depth bin.
    The paper reports no test, and the depth bins are drawn only in Figure 1I, which was not seen;
    the author takes them from the figure or the code. Reproduced when modulated neurons occur in
    every depth bin and the percentage in the deepest bin is below that over the other bins. The
    percentages of all bins are reported.
- id: latency-broad-narrow
  statement: Putative excitatory (broad-spiking) and putative inhibitory (narrow-spiking) LPFC-p
    neurons show the same mean latency of optogenetic modulation, 19 ms.
  source: Results, Large-scale bilateral optogenetic inactivation of LPFC-p, paragraph 4
  quote: putative excitatory (broad-spiking) and putative inhibitory (narrow-spiking) neurons showed
    the same mean latency of optogenetic modulation (19 ms
  expected:
  - quantity: mean modulation latency, broad-spiking neurons
    value: 19
    tolerance: 1.9
    unit: ms
  - quantity: mean modulation latency, narrow-spiking neurons
    value: 19
    tolerance: 1.9
    unit: ms
  criterion: Latency per neuron as in STAR Methods, a 20 ms window moved in 1 ms steps to the
    earliest window whose rate differs between opto and control trials by an unpaired t-test at P
    < 0.05, with significance in the next 4 steps too. Neurons are split at the trough of the bimodal
    distribution of trough-to-peak widths (Spike waveform analyses). Open are the time a window is
    given, (a) its start, (b) its center, (c) its end, all from laser onset; and the sessions, (i)
    test-opto, (ii) delay-opto, (iii) both. Reproduced when both means are within tolerance under
    one reading.
- id: fig2bc-sensory-decreases
  statement: Sensory discriminability of motion direction in the cue period, as the percentage of
    significant neurons and as the mean auROC, is highest in MT and decreases downstream.
  source: Results, Strength of working memory coding and feature attentional modulation across the
    visual processing stream, paragraph 2; Figure 2B and 2C
  quote: The percentage of neurons with significant sensory discriminability, and the mean sensory
    discriminability across all neurons, were highest in early visual cortex (MT) and followed a
    decreasing trend downstream
  criterion: Per area, the percentage of the neurons of M5 with a significant cue auROC (M4) and the
    mean cue auROC over all of them, in control trials. No test is reported, so the order of the
    areas decides. The paper's order of processing stages is MT, MST, LIP, LPFC-p (Introduction).
    Readings of the trend are (a) each area lower than the one before; (b) MT highest, and LIP and
    LPFC-p both lower than MST. Reproduced when both measures have MT highest and follow the trend
    under one reading; partially reproduced when MT is highest in both but a trend fails.
- id: fig2bc-wm-increases
  statement: WM discriminability in the delay, as the percentage of significant neurons and as the
    mean auROC, is very low in MT and increases progressively downstream.
  source: Results, Strength of working memory coding and feature attentional modulation across the
    visual processing stream, paragraph 2; Figure 2B and 2C
  quote: the percentage of neurons with significant WM discriminability, as well as the mean WM
    discriminability, were remarkably low in early visual cortex and increased progressively
    downstream
  criterion: As fig2bc-sensory-decreases, for the delay auROC. No test is reported. Readings of the
    increase are (a) each area higher than the one before in the order MT, MST, LIP, LPFC-p; (b) MT
    lowest, then MST, with LIP and LPFC-p both above MST, which allows LIP to exceed LPFC-p, as the
    Discussion says it does. Reproduced when both measures follow one reading; partially reproduced
    when MT is lowest in both but the rest of the order fails.
- id: fig2bc-attention-increases
  statement: Attentional discriminability in the test period, as the percentage of significant
    neurons and as the mean auROC, also increases downstream.
  source: Results, Strength of working memory coding and feature attentional modulation across the
    visual processing stream, paragraph 2; Figure 2B and 2C
  quote: Similarly, for attention, the percentage of significant neurons and mean discriminability
    also increased in a downstream progression
  criterion: As fig2bc-wm-increases, with the same two readings, for the test period auROC.
- id: fig2bc-mt-attention-not-wm
  statement: MT neurons show robust attentional discriminability but only rare and weak WM
    discriminability.
  source: Results, Neuron-level dissociation between working memory coding and attentional modulation,
    paragraph 1; Figure 2B and 2C
  quote: Among MT neurons, there was robust attentional discriminability but only rare and weak WM
    discriminability
  criterion: For the MT neurons of M5 in control trials, the percentage with significant (M4)
    attentional and WM discriminability and the two mean auROCs. No test is reported. Reproduced
    when attention exceeds WM in both measures; the mean auROCs expected by chance from shuffled
    direction labels (Figure 2C) are reported beside them. Partially reproduced when only one of
    the measures is higher for attention.
- id: disc-lip-stronger-than-lpfc
  statement: WM coding and feature attentional effects are both much stronger in LIP than in LPFC-p.
  source: Discussion, paragraph 7; Figure 2B and 2C
  quote: our study found that WM coding was much stronger in LIP than LPFC-p ... we found that feature
    attentional effects in LIP ... were much stronger than in LPFC-p
  criterion: From the values of fig2bc-wm-increases and fig2bc-attention-increases. No test is
    reported, and "much" is not defined. Reproduced when the percentage of significant neurons and
    the mean auROC are higher in LIP than in LPFC-p for both WM and attention; partially reproduced
    when that holds for one of the two signals. The sizes of the differences are reported.
  depends_on:
  - fig2bc-wm-increases
  - fig2bc-attention-increases
- id: figs2-both-monkeys
  statement: The progressions of sensory, WM and attentional discriminability across areas are
    similar in the two monkeys.
  source: Results, Strength of working memory coding and feature attentional modulation across the
    visual processing stream, paragraph 2; Figure S2
  quote: These results were similar for both monkeys
  criterion: Figure S2 was not read; the claim rests on the sentence that cites it. The percentages
    and means of fig2bc-sensory-decreases, fig2bc-wm-increases and fig2bc-attention-increases are
    computed for each monkey alone. Reproduced when each of the three claims, judged by its own
    criterion, has the same outcome in both monkeys as in the pooled data; partially reproduced
    when this holds for two of the three.
  depends_on:
  - fig2bc-sensory-decreases
  - fig2bc-wm-increases
  - fig2bc-attention-increases
- id: fig2f-both-is-minority
  statement: Most neurons with a WM or attention signal carry only one of them. "WM & attention"
    neurons are significantly fewer than "WM-only" and than "attention-only" neurons in every area
    except LIP.
  source: Results, Neuron-level dissociation between working memory coding and attentional modulation,
    paragraph 1; Figure 2F
  quote: The proportion of “WM & attention” neurons was significantly lower than “WM-only” and of
    “attention-only” neurons in all areas except LIP
  statistics:
  - test: Chi-square tests for proportions
    p: 0.05
    p_relation: "<"
    corrected: Bonferroni
  criterion: Neurons of M5 classed by the significance (M4) of their delay and test auROCs in control
    trials. Within each area, chi-square tests for proportions of "WM & attention" against each
    other class. Open are the denominator, (a) the neurons of the three classes together (the
    relative proportions of Figure 2F), (b) all neurons of M5; and the number of tests in the
    Bonferroni correction, (i) 8, two per area, (ii) 12, all pairs in each area, (iii) 3 per area.
    Reproduced when, in MT, MST and LPFC-p, "WM & attention" is significantly lower than both other
    classes, and in LIP it is not lower than both. MT has few WM neurons by the paper's own account,
    so a failure confined to the MT comparison with "WM-only" makes it partially reproduced. The
    alpha is not printed in the Figure 2F legend and is taken as 0.05, as for Figure 2G.
- id: fig2f-lip-highest-overlap
  statement: The proportion of "WM & attention" neurons differs significantly across areas and is by
    far the highest in LIP.
  source: Results, Neuron-level dissociation between working memory coding and attentional modulation,
    paragraph 1; Figure 2F
  quote: The proportion of “WM & attention” neurons differed significantly across areas, and was by
    far the highest in LIP
  statistics:
  - test: Chi-square tests for proportions
    p: 0.05
    p_relation: "<"
    corrected: Bonferroni
  depends_on:
  - fig2f-both-is-minority
  criterion: Classes and denominators as in fig2f-both-is-minority. Chi-square tests for proportions
    between areas, Bonferroni-corrected over the 6 pairs of areas, at 0.05. Reproduced when LIP has
    the highest proportion and differs significantly from each of the other three areas; partially
    reproduced when LIP is highest but differs significantly from only one or two of them.
- id: figs3-same-preference
  statement: In most "WM & attention" neurons the preferred motion direction is the same in the delay
    and test periods.
  source: Results, Neuron-level dissociation between working memory coding and attentional modulation,
    paragraph 1; Figure 2A, top, and Figure S3
  quote: in most “WM & attention” neurons, motion direction preference was the same during the delay
    and test periods
  depends_on:
  - fig2f-both-is-minority
  criterion: Figure S3 was not read; the claim rests on the sentence that cites it. For each "WM &
    attention" neuron in control trials, the direction of the pair (M3) with the higher mean rate in
    the delay and in the test period. Reproduced when the two agree in more than half of the
    neurons. Open is whether "most" is over (a) all areas pooled or (b) each area; both are shown.
- id: figs4a-wm-only-decoding
  statement: In "WM-only" populations of LPFC-p, MST and LIP, decoding of the direction in WM is high
    while decoding of the attended direction is near chance.
  source: Results, Neuron-level dissociation between working memory coding and attentional modulation,
    paragraph 1; Figure S4A
  quote: for “WM-only” neurons, population decoding of directions in WM was high but decoding of
    attended directions was near chance level
  depends_on:
  - fig2f-both-is-minority
  criterion: Figure S4 was not read. Method from Population decoding in STAR Methods, a maximum
    correlation coefficient classifier on z-scored rates in 400 ms bins at 100 ms steps, neurons
    with at least 15 trials per direction, 15 cross-validation splits, 30 resamples, performance as
    ROC area over all splits (chance 0.5), averaged over bins in the delay (2100 to 4100 ms) and in
    the test period (5000 to 5900 ms). Neurons of all sessions of an area are pooled, in control
    trials. Open is how the four directions of monkey Sh enter, (a) as preferred and antipreferred
    of the pair of M3, (b) with only the two directions both monkeys share. "High" and "near chance"
    are not defined and no test is reported. Readings are (i) attended decoding includes 0.5 within
    its mean ± standard error; (ii) it lies closer to 0.5 than to the WM decoding. Reproduced when
    WM decoding exceeds attended decoding and one reading holds in all three areas; partially
    reproduced when this is so in one or two areas.
- id: figs4b-attention-only-decoding
  statement: In "attention-only" populations of LPFC-p, MST and LIP, decoding of the attended
    direction is high while decoding of the direction in WM is near chance.
  source: Results, Neuron-level dissociation between working memory coding and attentional modulation,
    paragraph 1; Figure S4B
  quote: for “attention-only” neurons, population decoding was high for attended directions but near
    chance for directions in WM
  depends_on:
  - fig2f-both-is-minority
  criterion: As figs4a-wm-only-decoding, with the two signals exchanged.
- id: figs4c-combined-decoding
  statement: In the combined population of the three classes, decoding of the direction in WM and of
    the attended direction are both high.
  source: Results, Neuron-level dissociation between working memory coding and attentional modulation,
    paragraph 1; Figure S4C
  quote: in the combined population of “WM-only”, “attention-only”, and “WM & attention” neurons,
    decoding of directions in WM and attended directions were both high
  depends_on:
  - figs4a-wm-only-decoding
  - figs4b-attention-only-decoding
  criterion: Decoding as in figs4a-wm-only-decoding, for the three classes together. "High" is not
    defined. Reproduced when, in LPFC-p, MST and LIP, WM decoding exceeds that of the
    "attention-only" population and attended decoding exceeds that of the "WM-only" population;
    partially reproduced when this is so in one or two areas.
- id: fig2g-lpfc-no-correlation
  statement: In LPFC-p, WM and attentional discriminability are not significantly correlated across
    neurons.
  source: Results, Neuron-level dissociation between working memory coding and attentional modulation,
    paragraph 2; Figure 2G
  quote: In LPFC-p, there was no significant correlation (Spearman’s correlation coefficient r =
    0.029, P = 0.30)
  statistics:
  - test: Spearman's correlation
    statistic: r = 0.029
    p: 0.30
  criterion: A claim of absence, judged on the paper's test. Spearman's correlation, across the
    LPFC-p neurons of M5, between the rectified delay and test auROCs of control trials (M2, M3).
    Reproduced when P is 0.05 or more (threshold from the Figure 2G legend), not reproduced
    otherwise; r is reported beside the paper's 0.029. If the two samples of M5 disagree, sample
    (a), which fits the printed P value, decides.
- id: fig2g-mt-mst-weak-correlation
  statement: In MT and MST, WM and attentional discriminability are significantly but weakly
    correlated across neurons (r = 0.095 and 0.16).
  source: Results, Neuron-level dissociation between working memory coding and attentional modulation,
    paragraph 2; Figure 2G
  quote: "In both MT and MST, the correlation was significant but low (MT: r = 0.095, P = 0.004; MST:
    r = 0.16, P < 0.001)"
  statistics:
  - about: MT
    test: Spearman's correlation
    statistic: r = 0.095
    p: 0.004
  - about: MST
    test: Spearman's correlation
    statistic: r = 0.16
    p: 0.001
    p_relation: "<"
  expected:
  - quantity: Spearman r between WM and attention auROC, MT
    value: 0.095
    tolerance: 0.0095
  - quantity: Spearman r between WM and attention auROC, MST
    value: 0.16
    tolerance: 0.016
  criterion: Method as in fig2g-lpfc-no-correlation, under the samples of M5. Reproduced when both
    correlations are positive at P < 0.05 and both r are within tolerance; partially reproduced when
    both are positive and significant but an r is outside its tolerance.
- id: fig2g-lip-strong-correlation
  statement: In LIP, WM and attentional discriminability are significantly correlated across neurons,
    much more than in the other areas (r = 0.40).
  source: Results, Neuron-level dissociation between working memory coding and attentional modulation,
    paragraph 2; Figure 2G
  quote: the correlation in LIP was significant and much higher than other areas (r = 0.40, P < 0.001)
  statistics:
  - test: Spearman's correlation
    statistic: r = 0.40
    p: 0.001
    p_relation: "<"
  expected:
  - quantity: Spearman r between WM and attention auROC, LIP
    value: 0.40
    tolerance: 0.04
  criterion: Method as in fig2g-lpfc-no-correlation, under the samples of M5. Reproduced when r is
    within tolerance, P < 0.05 and r is the highest of the four areas (the paper reports no test
    between areas); partially reproduced when LIP is significant and highest but r is outside
    tolerance.
- id: fig3a-test-opto-performance
  statement: Bilateral LPFC-p inactivation in the test period lowers the percentage of correct trials
    in both monkeys, in 100% of sessions for Sh and 93% for St.
  source: Results, LPFC-p inactivation during sustained feature attention impaired task performance,
    paragraph 1; Figure 3A
  quote: The percentage of correct trials was lower in test-opto trials than control trials in 100% of
    the 22 recording sessions for monkey Sh and in 93% of the 44 sessions for monkey St. Mean percent
    correct trials across sessions was significantly lower in opto trials than control for both
    monkeys
  statistics:
  - about: monkey Sh
    test: one-tailed paired t-test
    p: 0.0001
    p_relation: "<"
    n: 22 sessions (Results; 23 in the Methods)
  - about: monkey St
    test: one-tailed paired t-test
    p: 0.0001
    p_relation: "<"
    n: 44 sessions (Results; 43 in the Methods)
  expected:
  - quantity: sessions with fewer correct trials under test-opto, monkey Sh
    value: 100
    tolerance: 10
    unit: percent
  - quantity: sessions with fewer correct trials under test-opto, monkey St
    value: 93
    tolerance: 9.3
    unit: percent
  criterion: Performance is correct trials over correct plus early, distractor and no-response
    errors; trials with a release before the test or a fixation loss are left out (Behavioral task
    and performance). Per monkey, a one-tailed paired t-test over bilateral test-opto sessions, opto
    lower than control. Reproduced when both monkeys have P < 0.05 and both percentages of sessions
    are within tolerance; partially reproduced when both tests hold but a percentage does not, or
    when one monkey's test holds.
- id: fig3b-test-opto-reaction-time
  statement: Test period inactivation raises the mean reaction time in both monkeys.
  source: Results, LPFC-p inactivation during sustained feature attention impaired task performance,
    paragraph 1; Figure 3B
  quote: mean reaction time across sessions was significantly higher in opto trials than control for
    both monkeys
  statistics:
  - about: monkey Sh
    test: one-tailed Wilcoxon Rank Sum Test
    p: 0.0044
    n: 22 sessions (Results; 23 in the Methods)
  - about: monkey St
    test: one-tailed Wilcoxon Rank Sum Test
    p: 0.0018
    n: 44 sessions (Results; 43 in the Methods)
  criterion: Reaction time is lever release minus target speed change onset, in correct trials
    (120 to 580 ms); the mean per session and condition. Per monkey, a one-tailed Wilcoxon rank sum
    test (unpaired, as named) over sessions, opto higher. Reproduced when both monkeys have P <
    0.05; partially reproduced when one has.
- id: fig3d-distractor-responses
  statement: In monkey St, which often responded to distractor changes (mean 8% of trials across
    sessions, maximum 28%), test period inactivation did not reduce distractor responses, which
    rose slightly and not significantly.
  source: Results, LPFC-p inactivation during sustained feature attention impaired task performance,
    paragraph 2; Figure 3D
  quote: made a considerable fraction of responses to the distractor speed changes (across-sessions
    mean = 8%; maximum = 28%) ... the percentage of distractor response trials slightly increased
    with inactivation (P = 0.08
  statistics:
  - test: paired t-test
    p: 0.08
    n: 44 sessions (Results; 43 in the Methods)
  expected:
  - quantity: distractor response trials, monkey St, mean across sessions
    value: 8
    tolerance: 0.8
    unit: percent
  - quantity: distractor response trials, monkey St, maximum across sessions
    value: 28
    tolerance: 2.8
    unit: percent
  criterion: Distractor responses are releases 120 to 580 ms after distractor onset, as a percentage
    of all correct and error trials. Paired t-test of opto against control over test-opto sessions.
    Open is which trials the 8% and 28% describe, (a) control trials, (b) all trials; and whether
    they are out of (i) all trials or (ii) trials with a distractor change. Reproduced when the
    opto percentage is not significantly lower than control at P < 0.05 and both numbers are within
    tolerance under one reading; partially reproduced when only the test part holds.
- id: fig3cd-early-errors-unchanged
  statement: Test period inactivation does not change the percentage of early responses in either
    monkey.
  source: Results, LPFC-p inactivation during sustained feature attention impaired task performance,
    paragraph 2; Figure 3C and 3D
  quote: For both monkeys, inactivation caused no significant change in the percentage of early error
    trials
  statistics:
  - about: monkey Sh
    test: paired t-test
    p: 0.16
    n: 22 sessions (Results; 23 in the Methods)
  - about: monkey St
    test: paired t-test
    p: 0.34
    n: 44 sessions (Results; 43 in the Methods)
  criterion: A claim of absence. Early responses are releases in the test period, after 900 ms and
    before the target change, that are not distractor responses, as a percentage of all correct and
    error trials. Paired t-test (two-tailed, as no tail is named) of opto against control over
    test-opto sessions, per monkey. Reproduced when neither monkey has P < 0.05, partially
    reproduced when one has, not reproduced when both have.
- id: fig3cd-no-response-increase
  statement: The loss of correct trials with test period inactivation is matched by a comparable
    increase in no-response errors in both monkeys.
  source: Results, LPFC-p inactivation during sustained feature attention impaired task performance,
    paragraph 2; Figure 3C and 3D
  quote: this decrease was accounted for by a comparable significant increase in no-response error
    trials
  statistics:
  - about: monkey Sh
    test: paired t-test
    p: 0.0001
    p_relation: "<"
    n: 22 sessions (Results; 23 in the Methods)
  - about: monkey St
    test: paired t-test
    p: 0.0001
    p_relation: "<"
    n: 44 sessions (Results; 43 in the Methods)
  depends_on:
  - fig3a-test-opto-performance
  criterion: No-response errors are trials with no release before the end of the response window, as a
    percentage of all correct and error trials. Paired t-test of opto against control over test-opto
    sessions, per monkey. "Comparable" is not defined; the mean rise in no-response trials is
    reported beside the mean fall in correct trials. Reproduced when the increase has P < 0.05 in
    both monkeys and is larger than the change in each other error type; partially reproduced when
    this holds in one monkey.
- id: fig3a-unilateral-contralateral
  statement: With unilateral inactivation in monkey St, performance is lower when the target change is
    in the hemifield contralateral to the inactivated hemisphere than when it is ipsilateral.
  source: Results, LPFC-p inactivation during sustained feature attention impaired task performance,
    paragraph 3; Figure 3A
  quote: mean performance across sessions was significantly lower in the contralateral than the
    ipsilateral condition
  statistics:
  - test: one-tailed paired t-test
    p: 0.023
    n: 9 sessions, monkey St
  criterion: The nine unilateral test-opto sessions; opto trials split by the hemifield of the target
    patch relative to the inactivated hemisphere. One-tailed paired t-test over sessions,
    contralateral lower. Reproduced when P < 0.05. Patches that span the vertical meridian are not
    mentioned; readings are (a) hemifield by the patch center, (b) such trials left out.
- id: fig3a-unilateral-intermediate
  statement: Performance with unilateral inactivation, ipsilateral or contralateral, lies between
    control and bilateral inactivation.
  source: Results, LPFC-p inactivation during sustained feature attention impaired task performance,
    paragraph 3; Figure 3A
  quote: mean performance across sessions in both unilateral inactivation conditions (ipsilateral and
    contralateral) was intermediate between the control and the bilateral inactivation conditions
  depends_on:
  - fig3a-unilateral-contralateral
  - fig3a-test-opto-performance
  criterion: No test is reported; the order of the means over sessions of monkey St decides.
    Reproduced when both unilateral means lie below control and above the bilateral opto mean;
    partially reproduced when one does. Open is the control, (a) control trials of the bilateral
    sessions, as drawn in Figure 3A, or (b) control trials of the unilateral sessions.
- id: fig3b-unilateral-reaction-time
  statement: With unilateral inactivation in monkey St, mean reaction times lie between control and
    bilateral inactivation, and are not significantly higher for contralateral than for ipsilateral
    targets.
  source: Results, LPFC-p inactivation during sustained feature attention impaired task performance,
    paragraph 3; Figure 3B
  quote: mean reaction times across sessions in the two unilateral inactivation conditions were
    intermediate between the control and bilateral inactivation conditions ... mean reaction time was
    not significantly higher in the contralateral than the ipsilateral condition
  statistics:
  - about: contralateral against ipsilateral
    test: one-tailed Wilcoxon Rank Sum Test
    p: 0.37
    n: 9 sessions, monkey St
  criterion: Session mean reaction times as in fig3b-test-opto-reaction-time, trials split as in
    fig3a-unilateral-contralateral, control read in the two ways of fig3a-unilateral-intermediate.
    Reproduced when both unilateral means lie between control and bilateral opto, and a one-tailed
    Wilcoxon rank sum test does not find contralateral higher than ipsilateral at P < 0.05;
    partially reproduced when only one part holds. The Methods word this test the other way
    (contralateral lower); that tail is shown as a variant, as it does not test the statement. The
    one-tailed tests of each unilateral condition against control and bilateral, which the paper
    calls marginal or non-significant, are reported.
- id: fig3e-delay-opto-performance
  statement: Inactivation in the delay period does not lower the percentage of correct trials in
    either monkey.
  source: Results, LPFC-p inactivation during the working memory delay did not impair task
    performance, paragraph 1; Figure 3E
  quote: For both monkeys, there was no significant decrease in the mean percentage of correct trials
  statistics:
  - about: monkey Sh
    test: one-tailed paired t-test
    p: 0.33
    n: 30 sessions (Results; 32 in the Methods)
  - about: monkey St
    test: one-tailed paired t-test
    p: 0.88
    n: 39 sessions
  criterion: A claim of absence. Performance as in fig3a-test-opto-performance; a one-tailed paired
    t-test over delay-opto sessions, opto lower than control, per monkey. Reproduced when neither
    monkey has P < 0.05, partially reproduced when one has, not reproduced when both have.
- id: fig3f-delay-opto-reaction-time
  statement: Inactivation in the delay period does not raise the mean reaction time in either monkey.
  source: Results, LPFC-p inactivation during the working memory delay did not impair task
    performance, paragraph 1; Figure 3F
  quote: nor a significant increase in the mean reaction time
  statistics:
  - about: monkey Sh
    test: one-tailed paired t-test (Results; one-tailed Wilcoxon Rank Sum Test in the Methods)
    p: 0.26
    n: 30 sessions (Results; 32 in the Methods)
  - about: monkey St
    test: one-tailed paired t-test (Results; one-tailed Wilcoxon Rank Sum Test in the Methods)
    p: 0.68
    n: 39 sessions
  criterion: A claim of absence. Session mean reaction times as in fig3b-test-opto-reaction-time, over
    delay-opto sessions, opto higher than control, per monkey. The paper names two tests, a
    one-tailed Wilcoxon rank sum test (Behavioral data analyses, with the reason that variances are
    unequal) and one-tailed paired t-tests (Results). The Methods' test decides and the other is
    shown as a variant. Reproduced when neither monkey has P < 0.05, partially reproduced when one
    has, not reproduced when both have.
- id: fig4i-lpfc-rate-decrease
  statement: Test period stimulation strongly lowers the test period firing rates of LPFC-p neurons.
  source: Results, Test period LPFC-p inactivation decreased attentional modulation of neuronal
    responses, paragraph 1; Figure 4A and 4I
  quote: optogenetic stimulation during the test period drastically decreased the firing rates of
    neurons in LPFC-p
  statistics:
  - test: paired t-test
    p: 0.05
    p_relation: "<"
    n: 218 neurons
  criterion: LPFC-p neurons with significant test period modulation (M6) in test-opto sessions. Each
    neuron's normalized rate (M7), averaged over the test period, in control and opto trials;
    paired t-test across neurons. Open is the window, (a) 5000 to 5900 ms (M1), (b) the 2 s of laser
    light from 5000 ms. Reproduced when opto is lower at P < 0.05.
- id: fig4i-remote-rate-decrease
  statement: Test period stimulation of LPFC-p also lowers the test period firing rates of neurons in
    MT, MST and LIP.
  source: Results, Test period LPFC-p inactivation decreased attentional modulation of neuronal
    responses, paragraph 1; Figure 4B to 4D and 4I
  quote: test period stimulation also led to a significant reduction in the firing rate of neurons in
    MT, MST, and LIP (to a lesser extent)
  statistics:
  - test: paired t-tests, one per area
    p: 0.05
    p_relation: "<"
    n: 211 MT, 309 MST and 77 LIP neurons
  criterion: As fig4i-lpfc-rate-decrease, in each of MT, MST and LIP. Reproduced when opto is lower at
    P < 0.05 in all three areas; partially reproduced when it is in one or two.
- id: fig4i-lip-weaker-decrease
  statement: The firing rate decrease caused by LPFC-p inactivation is weaker in LIP than in MT and
    MST.
  source: Discussion, paragraph 7; Figure 4I
  quote: LPFC-p inactivation caused weaker firing rate decreases in LIP neurons than in MST and MT
  depends_on:
  - fig4i-remote-rate-decrease
  criterion: No test is reported. From fig4i-remote-rate-decrease, the mean over neurons of control
    minus opto normalized rate per area in test-opto sessions, the comparison for which the Results
    say "to a lesser extent". Reproduced when it is smaller in LIP than in both MT and MST; partially
    reproduced when smaller than in one. The same values for delay-opto are shown as a variant.
- id: fig5fh-attention-reduced-lpfc-mst
  statement: Among neurons with optogenetically modulated rates, test period inactivation lowers
    attentional discriminability in LPFC-p and in MST.
  source: Results, Test period LPFC-p inactivation decreased attentional modulation of neuronal
    responses, paragraph 2; Figure 5B, 5D, 5F and 5H
  quote: Among those neurons, inactivation significantly decreased the strength of attentional effects
    in LPFC-p ... as well as in MST
  statistics:
  - test: one-tailed Wilcoxon rank sum tests per time bin, two consecutive bins
    p: 0.05
    p_relation: "<"
    n: 218 LPFC-p and 309 MST neurons
  criterion: Neurons of M6 in test-opto sessions, auROC over time and the per-bin test of M8.
    Reproduced when both areas have at least one pair of consecutive test period bins with lower
    opto auROC at P < 0.05; partially reproduced when one area has.
- id: fig5gi-attention-unchanged-mt-lip
  statement: Among neurons with optogenetically modulated rates, test period inactivation does not
    significantly lower attentional discriminability in MT or in LIP.
  source: Results, Test period LPFC-p inactivation decreased attentional modulation of neuronal
    responses, paragraph 3; Figure 5G and 5I
  quote: it did not significantly reduce the mean attentional effect across neurons with
    optogenetically-modulated firing rates
  criterion: A claim of absence, on the test of M8 for the MT and LIP neurons of M6 (211 and 77 in the
    paper). Reproduced when neither area has two consecutive test period bins with lower opto auROC
    at P < 0.05, partially reproduced when one has, not reproduced when both have. The kernel shape
    and bins open in M8 are each run; if they disagree, the author adopts one as an assumption.
- id: figs6ac-attention-index-negative
  statement: The attention auROC modulation index is shifted toward negative values in LPFC-p and MST,
    so that discriminability fell in the majority of their neurons.
  source: Results, Test period LPFC-p inactivation decreased attentional modulation of neuronal
    responses, paragraph 2; Figure S6A and S6C
  quote: the distribution of modulation indices across neurons was shifted towards the negative range
    in LPFC-p and MST ... for the majority of LPFC-p and MST neurons, attentional discriminability
    decreased with LPFC-p inactivation
  depends_on:
  - fig5fh-attention-reduced-lpfc-mst
  criterion: Figure S6 was not read. The index is (auROC opto minus auROC control) over auROC control
    per neuron and test period bin (STAR Methods; the equation is printed without its parentheses),
    for the neurons of fig5fh-attention-reduced-lpfc-mst. No test is reported. Reproduced when more
    than half of the neurons have a negative index in both areas; partially reproduced in one. Open
    is how bins are summed, (a) each neuron's mean index over the test period bins, (b) the share of
    negative indices per bin, more than half in most bins.
- id: fig5j-mean-attention-lower-lpfc-mst
  statement: In LPFC-p and MST, mean attentional discriminability across neurons with a significant
    attentional effect is lower in test-opto than in control trials.
  source: Results, Test period LPFC-p inactivation decreased attentional modulation of neuronal
    responses, paragraph 3; Figure 5J
  quote: the mean attentional discriminability was significantly lower across neurons with attentional
    modulation in the test-opto condition than neurons with attentional modulation in the control
    condition
  statistics:
  - test: one-tailed Wilcoxon rank sum tests, one per area
    p: 0.05
    p_relation: "<"
    n: LPFC-p 402 control and 221 test-opto neurons, MST 487 and 230
  criterion: M9 on the test period auROC (M1, M2) of neurons with a significant one (M4). Reproduced
    when opto is lower at P < 0.05 in both areas; partially reproduced when in one. Control trials of
    test-opto sessions alone are shown as a variant.
- id: fig5k-fewer-attention-neurons-lpfc-mst
  statement: In LPFC-p and MST, a lower percentage of neurons shows significant attentional modulation
    in test-opto than in control trials.
  source: Results, Test period LPFC-p inactivation decreased attentional modulation of neuronal
    responses, paragraph 3; Figure 5K
  quote: In both LPFC-p and MST, a lower percentage of neurons showed significant attentional
    modulation in the test-opto condition than the control
  statistics:
  - test: test of the percentages not named
    p: 0.05
    p_relation: "<"
  criterion: M9 on the percentage of neurons with a significant test period auROC, with its readings
    of the test and the denominator. Reproduced when the opto percentage is lower at P < 0.05 in both
    areas; partially reproduced when it is lower in both but significant in fewer.
- id: fig5jk-attention-unchanged-mt-lip
  statement: In MT and LIP, test period inactivation does not significantly lower the mean attentional
    discriminability of neurons with significant attentional effects, nor their percentage.
  source: Results, Test period LPFC-p inactivation decreased attentional modulation of neuronal
    responses, paragraph 3; Figure 5J and 5K
  quote: it did not significantly reduce the mean attentional effect ... nor across all neurons with
    significant attentional effects
  criterion: A claim of absence, on the tests of M9 for MT and LIP (control 210 and 319 neurons,
    test-opto 110 and 193 in the paper). The named test, the one-tailed Wilcoxon rank sum test of the
    means, decides. Reproduced when neither area is lower at P < 0.05, partially reproduced when one
    is, not reproduced when both are. The percentages, whose test the paper does not name, are
    reported under the readings of M9.
- id: fig5l-attention-only-reduced
  statement: In LPFC-p, MST and LIP, test period inactivation lowers mean attentional discriminability
    among "attention-only" neurons.
  source: Results, Test period LPFC-p inactivation decreased attentional modulation of neuronal
    responses, paragraph 4; Figure 5L
  quote: In all three areas, test period inactivation led to a significant reduction in mean
    attentional discriminability among “attention-only” neurons but not among “WM & attention”
    neurons
  statistics:
  - test: Wilcoxon rank sum tests, one per area
    p: 0.05
    p_relation: "<"
  criterion: Neurons with a significant test period auROC split by whether their delay auROC is
    significant (M4), compared between control and test-opto as in M9. Open are the trials that set
    the WM class of an opto neuron, (a) the opto trials themselves, whose delay had no laser, (b)
    the control trials of the same neuron; and the control sample, (i) both session types pooled, as
    for Figure 5J, (ii) test-opto sessions only. The tail is not stated for this panel; the one-tailed
    test of M9 is used. Reproduced when "attention-only" neurons have lower opto auROC at P < 0.05 in
    all three areas; partially reproduced when in one or two.
- id: fig5l-wm-attention-unchanged
  statement: In LPFC-p, MST and LIP, test period inactivation does not significantly lower mean
    attentional discriminability among "WM & attention" neurons.
  source: Results, Test period LPFC-p inactivation decreased attentional modulation of neuronal
    responses, paragraph 4; Figure 5L
  quote: LPFC-p inactivation reduced the strength of attentional signals in these three areas, but only
    in neurons with no WM coding
  criterion: A claim of absence, on the test and classes of fig5l-attention-only-reduced for "WM &
    attention" neurons. Reproduced when no area is lower at P < 0.05, partially reproduced when one
    is, not reproduced when two or more are. The numbers of neurons are reported, as this class is
    the smaller one.
- id: fig4j-delay-opto-rate-decrease
  statement: Delay period stimulation lowers delay period firing rates in LPFC-p and also in MT, MST
    and LIP.
  source: Results, Effects of delay period LPFC-p inactivation on firing rates and working memory
    coding, paragraph 1; Figure 4E to 4H and 4J
  quote: Stimulation significantly decreased firing rates not only in LPFC-p, but also distantly in MT,
    MST and LIP
  statistics:
  - test: paired t-tests, one per area
    p: 0.01
    p_relation: "<"
    n: 283 LPFC-p, 291 MT, 612 MST and 89 LIP neurons
  criterion: Neurons with significant delay period modulation (M6) in delay-opto sessions; normalized
    rate (M7) averaged over 2100 to 4100 ms (M1), control against opto, paired t-test per area.
    Reproduced when opto is lower at P < 0.05 in all four areas; partially reproduced when it is in
    LPFC-p and one or two others.
- id: figs5i-no-persistence
  statement: The rate decreases caused by delay period stimulation are absent in the rest of the delay
    after the laser is off.
  source: Results, Effects of delay period LPFC-p inactivation on firing rates and working memory
    coding, paragraph 1; Figure S5I
  quote: these firing rate decreases did not persist beyond the period of optogenetic stimulation ...
    they were absent during the post-stimulation interval of the delay period
  depends_on:
  - fig4j-delay-opto-rate-decrease
  criterion: A claim of absence. Figure S5 was not read, and its test is not known; the paired t-test
    of Figure 4J is used on the same neurons. The post-stimulation interval is 4100 to 5000 ms, from
    laser offset to test onset (Optogenetic stimulation). Reproduced when no area has lower opto rates
    at P < 0.05, partially reproduced when one has, not reproduced when two or more have.
- id: fig4k-test-rates-unchanged
  statement: Delay period stimulation does not change test period firing rates in LPFC-p, MST or LIP.
  source: Results, Delay period LPFC-p inactivation did not reduce attentional modulation, paragraph 1;
    Figure 4K
  quote: Delay period optogenetic stimulation did not modulate overall firing rates during the test
    period in any recorded area
  statistics:
  - test: paired t-tests, one per area
    p: 0.05
    p_relation: ">"
  criterion: A claim of absence. Delay-opto sessions, normalized rate (M7) averaged over 5000 to 5900
    ms (M1), control against opto, paired t-test per area. The neurons are open, (a) those with
    modulated delay period rates, as the Figure 4 legend says, (b) those with delay-opto modulation
    of test period rates, as the Methods say for Figure 4K. The legend's reading decides, since (b)
    selects neurons for the effect said to be absent. Reproduced when none of the three areas has P
    < 0.05, partially reproduced when one has, not reproduced when two or more have. MT, the
    exception the paper names, is in fig4k-mt-small-decrease.
- id: fig4k-mt-small-decrease
  statement: In MT, delay period stimulation causes a significant but very small (1.5%) reduction of
    test period firing rates.
  source: Results, Delay period LPFC-p inactivation did not reduce attentional modulation, paragraph 1;
    Figure 4K
  quote: a significant but very small 1.5% firing rate reduction was observed in MT
  statistics:
  - test: paired t-test
    p: 0.05
    p_relation: "<"
  expected:
  - quantity: reduction of MT test period rate, delay-opto against control
    value: 1.5
    tolerance: 0.15
    unit: percent
  criterion: As fig4k-test-rates-unchanged, for MT. The reduction is read as (a) the difference of the
    mean normalized rates over the control mean, (b) the mean over neurons of each neuron's percent
    change. Reproduced when the decrease has P < 0.05 and is within tolerance under one reading;
    partially reproduced when it is significant and outside tolerance.
- id: fig6f-mst-wm-reduced
  statement: Among MST neurons with optogenetically modulated rates, delay period inactivation lowers
    WM discriminability.
  source: Results, Effects of delay period LPFC-p inactivation on firing rates and working memory
    coding, paragraph 2; Figure 6C and 6F
  quote: Among those neurons in MST, delay period optogenetic stimulation caused a significant
    reduction in WM discriminability
  statistics:
  - test: one-tailed Wilcoxon rank sum tests per time bin, two consecutive bins
    p: 0.05
    p_relation: "<"
    n: 612 neurons
  criterion: MST neurons with modulated delay period rates (M6) in delay-opto sessions, auROC over time
    and per-bin test of M8. Reproduced when at least one pair of consecutive bins between 2100 and
    4100 ms has lower opto auROC at P < 0.05.
- id: fig6f-mst-effect-temporary
  statement: The loss of WM discriminability in MST is temporary and is gone soon after the laser is
    turned off.
  source: Results, Effects of delay period LPFC-p inactivation on firing rates and working memory
    coding, paragraph 2; Figure 6F and Figure S5I
  quote: the optogenetic effect on WM discriminability in MST was only temporary ... it was not visible
    soon after the offset of optogenetic stimulation
  depends_on:
  - fig6f-mst-wm-reduced
  criterion: A claim of absence, on the test of M8 applied to the bins from laser offset to test onset
    (4100 to 5000 ms), for the neurons of fig6f-mst-wm-reduced. "Soon" is not defined. Bins within 200
    ms of the offset share the kernel with laser bins and are shown apart. Reproduced when no pair of
    consecutive later bins has lower opto auROC at P < 0.05, not reproduced when one has.
- id: fig6h-mst-mean-wm-lower
  statement: In MST, mean WM discriminability across neurons with significant WM coding is lower in
    delay-opto than in control trials, also when neurons without rate modulation are included.
  source: Results, Effects of delay period LPFC-p inactivation on firing rates and working memory
    coding, paragraph 2; Figure 6H
  quote: mean WM auROC across neurons with significant WM discriminability in the delay-opto condition
    was significantly lower than across neurons with significant WM discriminability in the control
    condition, even when pooling neurons with and without an optogenetic effect on overall firing
    rates
  statistics:
  - test: one-tailed Wilcoxon rank sum test
    p: 0.05
    p_relation: "<"
    n: 592 control and 334 delay-opto neurons
  criterion: M9 on the delay auROC of MST neurons with a significant one (M4). Reproduced when opto is
    lower at P < 0.05.
- id: fig6i-mst-fewer-wm-neurons
  statement: In MST, a lower percentage of neurons shows significant WM discriminability in delay-opto
    than in control trials.
  source: Results, Effects of delay period LPFC-p inactivation on firing rates and working memory
    coding, paragraph 2; Figure 6I
  quote: a lower percentage of MST neurons showed significant WM discriminability in the delay-opto
    condition than the control condition
  statistics:
  - test: test of the percentages not named
    p: 0.05
    p_relation: "<"
  criterion: M9 on the percentage of MST neurons with a significant delay auROC, with its readings of
    the test and the denominator. Reproduced when the opto percentage is lower at P < 0.05; partially
    reproduced when it is lower without significance.
- id: fig6eg-wm-unchanged-lpfc-lip
  statement: In LPFC-p and LIP, delay period inactivation lowers firing rates but does not
    significantly lower WM discriminability.
  source: Results, Effects of delay period LPFC-p inactivation on firing rates and working memory
    coding, paragraph 2; Figure 6E, 6G, 6H and 6I
  quote: In LPFC-p and LIP, despite optogenetic stimulation causing an overall reduction in delay
    period firing rates ... this reduction was similar across cue direction conditions and did not
    lead to a significant reduction in WM discriminability
  depends_on:
  - fig4j-delay-opto-rate-decrease
  criterion: A claim of absence, on the paper's two named tests in each area. (1) M8 between 2100 and
    4100 ms for neurons with modulated delay rates (283 LPFC-p, 89 LIP in the paper; Figure 6E, 6G);
    (2) the one-tailed Wilcoxon rank sum test of M9 on the means of significant WM neurons (control
    455 and 268, delay-opto 237 and 96; Figure 6H). Reproduced when neither test finds lower opto
    values in either area; partially reproduced when both tests find none in one area only; not
    reproduced otherwise. The percentages of Figure 6I are reported under the readings of M9.
- id: figs6eg-wm-index
  statement: The WM auROC modulation index is shifted toward negative values in MST, but not in LPFC-p
    or LIP.
  source: Results, Effects of delay period LPFC-p inactivation on firing rates and working memory
    coding, paragraph 2; Figure S6E to S6G
  quote: the distribution of WM auROC modulation indices across neurons was shifted towards the
    negative range in MST, but not in LPFC-p or LIP
  depends_on:
  - fig6f-mst-wm-reduced
  - fig6eg-wm-unchanged-lpfc-lip
  criterion: Figure S6 was not read. Index as in figs6ac-attention-index-negative, on delay auROCs
    between 2100 and 4100 ms, for neurons with modulated delay rates, with the same two ways of
    summing bins. No test is reported, so "shifted" is open. Readings are (i) more than half of the
    neurons negative, the majority the paper names for the attention index; (ii) the median index
    in MST below that of both other areas. Reproduced when MST is shifted and LPFC-p and LIP are not
    under one reading; partially reproduced when MST is shifted and so is one of the others.
- id: figs6j-wm-decoding-unchanged
  statement: Population decoding of the direction in WM from LPFC-p and from LIP is not lowered by
    delay period inactivation.
  source: Results, Effects of delay period LPFC-p inactivation on firing rates and working memory
    coding, paragraph 2; Figure S6J
  quote: The absence of inactivation effects on WM coding in LPFC-p and LIP was further confirmed using
    a multivariate classification method to decode the memorized directions from population firing
    rate patterns
  criterion: A claim of absence. Figure S6 was not read. Decoding as in figs4a-wm-only-decoding, run
    apart on control and delay-opto trials, with 500 permutations that split the combined trials
    again into two conditions; per bin, P is the share of permutations with a larger control minus
    opto difference than the data, and decoding is lower in opto where P < 0.01 (Population
    decoding). Open are the neurons, (a) all direction-selective neurons, (b) neurons with modulated
    delay rates, (c) neurons with significant WM discriminability. Reproduced when no bin between
    2100 and 4100 ms is significant in either area, partially reproduced when that is so in one area,
    not reproduced otherwise.
- id: fig6j-mst-wm-only-reduced
  statement: In MST, delay period inactivation lowers mean WM discriminability among "WM-only" neurons
    but not among "WM & attention" neurons.
  source: Results, Effects of delay period LPFC-p inactivation on firing rates and working memory
    coding, paragraph 3; Figure 6J
  quote: In MST, inactivation during the delay period significantly decreased mean WM discriminability
    among “WM-only” neurons but not “WM & attention” neurons
  statistics:
  - about: MST "WM-only" neurons, delay-opto against control
    test: Wilcoxon rank sum test
    p: 0.05
    p_relation: "<"
  criterion: Neurons with a significant delay auROC split by whether their test period auROC is
    significant, compared between control and delay-opto as in M9. Open are the trials that set the
    attention class of an opto neuron, (a) the opto trials themselves, whose test period had no
    laser, (b) the control trials of the same neuron; and the control sample, (i) both session types
    pooled, (ii) delay-opto sessions only. Reproduced when "WM-only" neurons have lower opto auROC at
    P < 0.05 and "WM & attention" neurons do not; partially reproduced when both have.
- id: fig6j-lpfc-lip-no-effect
  statement: In LPFC-p and LIP, delay period inactivation does not change WM discriminability in
    "WM-only" or in "WM & attention" neurons.
  source: Results, Effects of delay period LPFC-p inactivation on firing rates and working memory
    coding, paragraph 3; Figure 6J
  quote: In LPFC-p and LIP, there was no significant effect on WM discriminability for any of these
    neuron types
  criterion: A claim of absence, on the test and classes of fig6j-mst-wm-only-reduced. Reproduced when
    none of the four comparisons (two areas, two classes) has lower opto auROC at P < 0.05, partially
    reproduced when one has, not reproduced when two or more have.
- id: fig6k-delay-opto-attention-strength
  statement: Delay period inactivation does not significantly lower the strength of attentional
    effects in any area.
  source: Results, Delay period LPFC-p inactivation did not reduce attentional modulation, paragraph 1;
    Figure 6K
  quote: did not significantly decrease the strength of attentional effects
  criterion: A claim of absence, on the one-tailed Wilcoxon rank sum test of M9 on the test period auROC
    of neurons with a significant one, control against delay-opto, in LPFC-p, MT, MST and LIP
    (control 402, 210, 487 and 319 neurons, delay-opto 218, 122, 307 and 134 in the paper).
    Reproduced when no area is lower at P < 0.05, partially reproduced when one is, not reproduced
    when two or more are.
- id: fig6l-delay-opto-attention-percentage
  statement: Delay period inactivation does not significantly lower the percentage of neurons with
    significant attentional effects in any area.
  source: Results, Delay period LPFC-p inactivation did not reduce attentional modulation, paragraph 1;
    Figure 6L
  quote: or the percentage of neurons with significant attentional effects ... in any area
  criterion: A claim of absence. M9 on the percentage of neurons with a significant test period auROC,
    control against delay-opto, in the four areas. The paper does not name the test; the readings of
    M9 are run, and if they disagree the author adopts one as an assumption. Reproduced when no area
    is lower at P < 0.05, partially reproduced when one is, not reproduced when two or more are.
- id: figs6hi-lpfc-response-subsets
  statement: In LPFC-p, the dissociation (test period inactivation lowers attentional modulation, delay
    period inactivation affects neither WM coding nor attentional modulation) also holds among
    neurons with a cue response and among neurons with delay activity.
  source: Results, Delay period LPFC-p inactivation did not reduce attentional modulation, paragraph 1;
    Figure S6H and S6I
  quote: this dissociation of effects was also present when limiting the analysis to LPFC-p neurons with
    a cue response or neurons with delay activity
  depends_on:
  - fig5j-mean-attention-lower-lpfc-mst
  - fig6eg-wm-unchanged-lpfc-lip
  - fig6k-delay-opto-attention-strength
  criterion: Figure S6 was not read. The one-tailed Wilcoxon rank sum tests of M9 for LPFC-p, on (1)
    attention, test-opto, (2) WM, delay-opto and (3) attention, delay-opto, within each subset. A
    neuron has a cue response, or delay activity, when its mean rate over trials is higher in the
    cue, or delay, period (M1) than in fixation (0 to 1000 ms) at P < 0.05. The Methods give two
    tests for this, (a) a one-tailed unpaired t-test and (b) paired t-tests across trials, the latter
    for these panels (which they number S6I and S6J); both are run. Reproduced when, in both
    subsets, (1) is lower at P < 0.05 and (2) and (3) are not; partially reproduced when this is so
    in one subset.
EOF
python tools/claims_check.py claims/mendoza-halliday-2024.yaml paper/10.1016-j.neuron.2023.12.007.txt
grep -n "—\|–\|[Rr]ather" claims/mendoza-halliday-2024.yaml
python3 - <<'E'
import yaml
c=yaml.safe_load(open('claims/mendoza-halliday-2024.yaml'))['claims'];ids=[x['id'] for x in c]
print(len(c),len(set(ids)),[k+':'+str(sum(k in x for x in c)) for k in('quote','statistics','criterion','expected')])
print([d for x in c for d in x.get('depends_on',[]) if d not in ids])
E
git status --short; grep -n "Mendoza\|Azevedo\|Xu" paper/*.txt | cut -c1-150
sed -n '/^## Discussion/,/^## STAR/p' paper/*.txt | grep -n . | cut -c1-90
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
p='claims/mendoza-halliday-2024.yaml';s=open(p).read()
a='''# Claims for Mendoza-Halliday, Xu, Azevedo & Desimone (2024), Neuron, "Dissociable neuronal
# substrates of visual feature attention and working memory", whose data are in DRYAD:547d7wmfr.
'''
b='''# Claims for doi:10.1016/j.neuron.2023.12.007, "Dissociable neuronal substrates of visual feature
# attention and working memory" (Neuron), whose data are in DRYAD:547d7wmfr.
'''
assert a in s
open(p,'w').write(s.replace(a,b))
E
python tools/claims_check.py claims/mendoza-halliday-2024.yaml paper/10.1016-j.neuron.2023.12.007.txt; head -5 claims/mendoza-halliday-2024.yaml; ls -la scripts .idea | head
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/mendoza-halliday-2024.yaml` with 56 claims, and the checker reports 0 problems. I didn't commit anything or open the dataset's files.

**Text read:** the full PubMed Central text (PMC10939754): main text, STAR Methods and the legends of Figures 1 to 6. Its header says "version of record", but it ends with an accepted-manuscript notice. The file records this.

**Counts:** all 56 claims have a quote and a criterion, 27 have statistics and 7 have expected values.

## Missing
- **Supplement (Figures S1 to S6, Table S1):** not supplied. I went ahead because the main figures, their tests and the Methods are all in the main text, as earlier claims files have done. Nine claims rest wholly or mainly on sentences citing Figures S2 to S6; their criteria say so, except `fig6f-mst-effect-temporary`, which also cites Figure 6F.
- **PDF:** none, so values only drawn in the figures (such as the percentages in 2B, 5K and 6I) have no expected values.
- **Analysis code:** it is in the same Dryad deposit as the data, so I did not read it. It may settle several of the open details below, and the file tells the author to look there first.
- **Reference list:** empty in the text, so the ROC function the Methods cite is not identified.

## Details left open, with the readings named
- **Significance of an auROC:** the ROC function's P value, or a label shuffle. The alpha is not stated, so 0.05 is assumed.
- **Neuron sample for Figure 2:** the counts in the Results or those in the Methods. The P values printed for Figure 2G fit the Results counts.
- **Monkey Sh's four directions:** which pair to use when neither is significant, and how all four enter the ANOVA and the decoding.
- **auROC over time:** the shape of the 200 ms kernel, and which time bins are tested.
- **Percentages in 5K, 6I and 6L:** the test is not named and the denominator is unclear.
- **Chi-square tests in 2F:** the denominator and the number of Bonferroni comparisons.
- **Neuron classes in 5L and 6J:** which trials define the class, and which control sample is used.
- **"One third modulated" and the 19 ms latency:** the test, the sample, and how a latency window is timed.
- **Vague wording:** "progressively", "high", "near chance", "shifted" and similar words have no test behind them, so the criteria judge by order or majority.
- **Smaller points:** the control for unilateral sessions, the trials behind the 8% and 28% distractor figures, and the neurons used for S6J.

## Contradictions within the paper
- **Session counts:** test-opto is 22 and 44 in the Results but 23 and 43 in the Methods; delay-opto for monkey Sh is 30 or 32.
- **Figure 3F test:** a paired t-test in the Results, a rank sum test in the Methods. The Methods decide.
- **Contralateral reaction time:** the tail of the test is worded in opposite directions. The Results' direction decides, because it matches the claim.
- **Figure 4K neurons:** the legend and the Methods select different neurons. The legend decides.
- **Cue-response test:** unpaired in one place and paired in another. Both are run.

## End of run

15 turns, 5 minutes, $1.73 at API prices, result: success.
