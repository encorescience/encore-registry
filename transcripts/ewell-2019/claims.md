# ewell-2019 · claims · run 51876300317

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -80; wc paper/*.txt
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml tools/claims_check.py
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

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper claims; wc paper/*.txt; grep -n '^#' docs/protocol.md; cat schemas/claims.schema.json; ls datasets targets registry 2>/dev/null | head; grep -rl "c89124p" . --include=* 2>/dev/null | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
awk '/^## .*[Rr]eader/{p=1;print;next} /^## /{p=0} p' docs/protocol.md; sed -n 45,140p docs/protocol.md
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
[... 232 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; ls papers papers/datasets | head -20; cat papers/datasets/ewell-2019.yaml; cat schemas/claims.schema.json; grep -n 'c89124p' -r papers datasets* *.md *.yaml *.json 2>/dev/null | cut -c1-400 | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 24000 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 48000 paper/*.txt | tail -c 24000
```

**Agent calls Bash**

```bash
head -c 72000 paper/*.txt | tail -c 24000
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 98000 paper/*.txt | tail -c 26000; echo; echo =====; tail -c 24700 paper/*.txt | grep -n -i "suppl\|source data\|additional\|dryad\|github\|code" | cut -c1-500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/match/dryad-c89124p.yaml; sed -n 4765,4790p papers/manifest.yaml; grep -n -i "github\|gitlab\|source code\|source data\|custom" paper/*.txt | cut -c1-600
```

Result: not kept, because it reads the paper's text.

**Agent**

The paper's analysis code sits inside the Dryad deposit, whose files I'm not to open, so I'll work from the Methods text and say so in the file.

**Agent calls Bash**

```bash
sed -n '172,232p;300,440p' paper/*.txt | grep -v '^$' | awk '/Discussion/{next} 1' | cut -c1-9000 | tail -c 30000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls claims | head -400 | tail -5; grep -l -i "dryad.*code\|code.*dryad" claims/*.yaml | head; grep -c . claims/adams-2017.yaml; sed -n 1,60p claims/adams-2017.yaml
```

```
porniece-2025.yaml
powell-2021.yaml
prakash-2022.yaml
pressler-2025.yaml
prince-2025.yaml
claims/allen-2026.yaml
claims/blackwell-2020.yaml
claims/chin-2025.yaml
claims/findley-2021.yaml
claims/gou-2024.yaml
claims/hahn-2022.yaml
claims/liao-2023.yaml
claims/martinez-2022.yaml
claims/mendoza-halliday-2024.yaml
claims/rioult-pedotti-2015.yaml
440
# Claims for Adams (2017), PLoS ONE 12(11), e0188226, on PhysioNet tappy (Tappy Keystroke Data).
# Written by an agent (model claude-opus-5-5, Claude Code, runner GitHub Actions), 2026-12-03,
# protocol pilot-20 (docs/protocol.md, Reader).
#
[... 56 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
from math import sqrt
try:
    from scipy import stats as s
except Exception as e: s=None; print(e)
def chi(a,n,b,m,y):
    import itertools
    N=n+m;k=a+b;x=0
    for o,e in ((a,n*k/N),(n-a,n*(N-k)/N),(b,m*k/N),(m-b,m*(N-k)/N)): x+=(abs(o-e)-(.5 if y else 0))**2/e
    return x
for a in ((32,35,59,127),(30,35,73,177),(32,35,34,153),(59,127,34,153)): print(a,chi(*a,0),chi(*a,1),a[0]/a[1],a[2]/a[3])
if s:
    for n in (10,21): t=sqrt(.82*(n-2)/.18); print(n,2*s.t.sf(t,n-2))
    print(2*s.t.sf(2.2,14))
for n in range(55,75): print(n,[round(100*k/n,1) for k in (round(.6*n),round(.12*n),n-round(.6*n)-round(.12*n))],end=' ')
E
grep -n -i -B1 -A6 "code" claims/blackwell-2020.yaml claims/chin-2025.yaml claims/hahn-2022.yaml | head -70
```

```
No module named 'scipy'
(32, 35, 59, 127) 22.540788104938365 20.75108043780551 0.9142857142857143 0.4645669291338583
(30, 35, 73, 177) 23.135241321635196 21.389209987769448 0.8571428571428571 0.4124293785310734
(32, 35, 34, 153) 59.8832603947358 56.88399520762105 0.9142857142857143 0.2222222222222222
(59, 127, 34, 153) 18.373661259107024 17.297392514466264 0.4645669291338583 0.2222222222222222
55 [60.0, 12.7, 27.3] 56 [60.7, 12.5, 26.8] 57 [59.6, 12.3, 28.1] 58 [60.3, 12.1, 27.6] 59 [59.3, 11.9, 28.8] 60 [60.0, 11.7, 28.3] 61 [60.7, 11.5, 27.9] 62 [59.7, 11.3, 29.0] 63 [60.3, 12.7, 27.0] 64 [59.4, 12.5, 28.1] 65 [60.0, 12.3, 27.7] 66 [60.6, 12.1, 27.3] 67 [59.7, 11.9, 28.4] 68 [60.3, 11.8, 27.9] 69 [59.4, 11.6, 29.0] 70 [60.0, 11.4, 28.6] 71 [60.6, 12.7, 26.8] 72 [59.7, 12.5, 27.8] 73 [60.3, 12.3, 27.4] 74 [59.5, 12.2, 28.4] claims/blackwell-2020.yaml-2-# sound responses in the inferior colliculus", on Dryad doi:10.5061/dryad.1t61c80.
claims/blackwell-2020.yaml:3:# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
claims/blackwell-2020.yaml-4-# protocol as stated in docs/protocol.md.
claims/blackwell-2020.yaml-5-#
claims/blackwell-2020.yaml-6-# Text read: the version of record, from PubMed Central (PMC7062464, JATS XML flattened to text),
claims/blackwell-2020.yaml-7-# with the Results, figure legends, Discussion, Methods and Table 1. The figure supplements (Figure
claims/blackwell-2020.yaml-8-# 3, figure supplements 1 and 2; Figure 8, figure supplement 1) are in the text as legends; the
claims/blackwell-2020.yaml-9-# text names no other supplement. No PDF was supplied, so no figure image was seen: anything drawn
--
claims/blackwell-2020.yaml-12-#
claims/blackwell-2020.yaml:13:# Code: the Methods and Data availability say the spike data and code are both in the Dryad record.
claims/blackwell-2020.yaml:14:# The paper links no other repository. Readers may not open the dataset's files, so the code was
claims/blackwell-202
[... 57 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 60,200p claims/adams-2017.yaml; grep -n -i "code" docs/protocol.md docs/archives.md | cut -c1-260 | head -40
```

```
#   scaling and LDA fitted once on all 53 before the folds, the order in which the Pre-processing
#   section describes them; (c) one random 65:35 split, the model fitted on the 65% and
#   probabilities computed for all 53; (d) as (c) with metrics on the 35% test set only; (e) as
#   (a) or (b) with sensitivity, specificity, accuracy and AUC computed in each fold and averaged
#   over the ten folds, as "results from the ten k-folds were then averaged to produce a single
#   estimation" (Data reliability and cross-validation, paragraph 1) allows.
# - O2, Eq 2 (could change the outcome). Readings: (a) P_PD = (H + 1.2 L) / 2.2, a weighted mean,
#   where H and L are the mean probabilities of the Hold and Latency groups; (b) P_PD = (H + 1.2 L)
#   / 2.
# - O3, scikit-learn defaults. The version is not given; the data were collected to March 2017
#   and the paper appeared in November 2017. Readings: (a) current defaults; (b) the defaults of
#   the 2017 releases, 0.18 or 0.19 (for example logistic regression with liblinear, random
#   forest with 10 trees, SVC with gamma 'auto').
# - O4, latencies above 800 ms, which Table 1 calls a pause in typing. Readings: (a) dropped
#   before the latency features; (b) kept.
# - O5, the mean differences (Hold left minus right, LR minus RL, LL minus RR). Readings: (a)
#   signed; (b) absolute.
# - O6, the keystroke count for inclusion (2000 for Group A, 500 for Group B). Readings: (a) all
#   recorded keystrokes; (b) keystrokes left after the exclusions (for Group B, after removing
#   numeric, navigation and punctuation keys, which Table 6 says leaves counts at the lower end).
[... 148 more lines not kept]
```

**Agent calls Bash**

```bash
cat > claims/ewell-2019.yaml <<'EOF'
# Claims for Ewell, Fischer, Leibold, Leutgeb & Leutgeb (2019), "The impact of pathological
# high-frequency oscillations on hippocampal network activity in rats with chronic epilepsy",
# eLife, doi:10.7554/eLife.42148, on DRYAD:c89124p.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record, full text, from PubMed Central (PMC6386518, JATS XML flattened
# to paper/10.7554-elife.42148.txt), with Results, Discussion, Materials and methods, and the
# legends of all figures and figure supplements. No PDF or image was supplied, so no figure was
# seen. The tables of Figure 4 source data 1 to 3 (rates and p-value per neuron) and Figure 6
# source data 1 (medians and quartiles of the place coding measures per group) are in the text as
# legends only. No statement below rests on them; the Results give the counts and tests. The
# medians of Figure 6E to 6G are not in the text, so those claims carry no expected values.
#
# Code: Data and software availability puts the high-frequency oscillation (HFO) detection code
# in the Dryad record with the data. The paper links no other code of its own; it names MClust
# (sorting) and Chronux (spectral analysis). Readers may not open the dataset's files, so the code
# was NOT read. A detail called open below is open in the paper's text. Where the deposited code
# settles it, the author follows the code (docs/protocol.md, Reader, step 2) and shows the other
# readings as variants.
#
# Data the paper used.
# - Eight male Wistar rats, 6 to 12 months old, 4 made epileptic with repeated low-dose kainate and
#   4 controls not injected. One session per control rat; 3, 5, 2 and 3 sessions in the epileptic
#   rats (13 in all, of which the HFO analyses use 12).
# - A session is two to four 10 min foraging epochs in an open arena (circle 1 m across, or square
#   0.8 x 0.8 m), preceded and followed by rest, with 5 min rests in a holding box between epochs.
# - Right dorsal hippocampus, 14 tetrodes. 12 in the CA1 cell layer for single units and LFP, one
#   in stratum radiatum for LFP, one cortical reference. Position from head LEDs at 30 Hz.
# - Units sorted by hand in MClust, each counted on one day only; 35 CA1 principal neurons in
#   controls and 177 in epileptic rats.
# - Events: 1414 control ripples; 1616 ripple-like events and 923 pathological HFOs (pHFOs) in
#   epileptic rats. In foraging with tracking, 691, 293 and 490; 231 pHFOs at 5 cm/s or faster.
#
# Methods the paper fixes, cited by the criteria as M1 to M6.
# - M1, detection (Methods, Detection of high-frequency oscillations). CA1 cell layer LFP;
#   equiripple FIR (firpm) with stopband 0 to 140 Hz, passband 150 to 800 Hz, stopband from 810 Hz,
#   stopband attenuation 5.6e-4, passband 2.8e-2, weights 51.2 and 1; RMS in a sliding window of
#   5 points (2.5 ms); periods with RMS above its mean by more than 3.5 SD; periods within 6 ms
#   merged; at least five peaks each above 3 SD of the rectified filtered LFP; kept only when the
#   peak FFT power above 150 Hz exceeds the peak power from 75 to 125 Hz.
# - M2, features and classes (Methods, Classification). Envelope amplitude is the maximum absolute
#   value of the 500 ms centred on the event after a 0.2 to 40 Hz band-pass. Peak frequency is the
#   frequency above 150 Hz with most FFT power, the FFT taken over 40 to 600 Hz. Both are divided by
#   their maximum over the data set, and the events of epileptic rats are split by k-means with
#   k = 2. The cluster with lower frequency and smaller envelope is ripple-like, the other pHFO.
# - M3, modulation (Methods, Neuron modulation). Neurons recorded with at least 10 events; spikes
#   from 500 ms before to 500 ms after each event in 20 ms bins; per event, the mean rate from 500
#   to 400 ms before against the mean rate of the 100 ms centred on the event; Wilcoxon signed-rank
#   test over events, modulated at p < 0.05.
# - M4, rate maps (Methods, Neuronal firing rate map). 5 x 5 cm bins, spikes over occupancy,
#   smoothed with the printed 5 x 5 kernel; bins never within 2.5 cm of the path, or occupied for
#   less than 150 ms, are unvisited. The Methods name no speed threshold, so none is applied.
# - M5, map measures (Methods). Per neuron and foraging epoch with a peak rate of at least 2 Hz.
#   Spatial information per spike (Skaggs), sum over bins of P (r/R) log2(r/R); the equation is
#   garbled in the text and is read as the Skaggs formula the Methods cite. Within-session
#   correlation, Pearson between the maps of the two halves over bins visited in both. Sparsity,
#   (sum P r)^2 / sum P r^2, larger for more dispersed firing.
# - M6, theta (Methods, Analysis of theta oscillations). Stratum radiatum LFP, 4 s centred on each
#   pHFO at running speeds of 5 cm/s or faster; the central 200 ms set to the mean of the 10 min
#   recording; Morlet wavelets over 4 to 20 Hz; mean power over 7 to 11 Hz in baseline (2.0 to 1.0 s
#   before), before (0.6 to 0.1 s before) and after (0.1 to 0.6 s after).
#
# Details the paper's text leaves open, cited by the criteria as O1 to O14.
# - O1, channels used for detection. Readings: (a) one CA1 cell layer tetrode per session, as the
#   Figure 2 supplement 1D legend describes its plots; (b) all CA1 cell layer tetrodes of a session,
#   pooled. The text has no rule for choosing the tetrode in (a).
# - O2, the stretch over which the mean and SD of M1 are taken. Readings: (a) the whole session;
#   (b) each rest or foraging epoch by itself.
# - O3, the time of an event. Readings: (a) its largest filtered peak (Figure 1B legend, "centered
#   on its peak voltage amplitude"); (b) the middle of the detected period.
# - O4, the data the FFT is taken on. Readings: (a) the 500 ms segment of M2 ("the FFT of the data
#   segment"); (b) the detected event alone ("the FFT for each event", said of the check in M1).
# - O5, k-means. The maximum used to normalize is that of (a) all epileptic events or (b) epileptic
#   and control events together. Starting centroids were placed by eye on the densest points of the
#   feature plot and are not given; the two density peaks are used, and the result from random
#   starts is shown too. Squared Euclidean distance, the Matlab default, is a standard choice.
# - O6, ROC. Readings: (a) a sliding threshold on the feature itself, as Methods, ROC
#   discrimination, explains it; (b) a Matlab patternnet classifier on the feature followed by roc,
#   which the same section names. Network size and training split are not given.
# - O7, running speed. Smoothing is not stated. Readings: (a) speed between 30 Hz position samples
#   at the event time; (b) mean speed over 500 ms centred on the event, the segment length of M2.
# - O8, what counts as modulated in M3. Readings: (a) p < 0.05 in either direction, as the Methods
#   and source data legends ("significantly changed rate") have it; (b) p < 0.05 with a higher rate
#   during events ("increasing their firing rate", Results).
# - O9, the bins of M3. 20 ms bins from -500 ms do not have edges at -50 and +50 ms. Readings:
#   (a) spikes counted directly in the 100 ms; (b) the mean of the six bins centred from -50 to +50 ms.
#   The "period" with at least 10 events is read as (a) the session or (b) a rest or foraging epoch.
# - O10, principal neurons. The text has no rule that separates them from interneurons. The labels
#   or selection the authors supply are used; without them the choice is an assumption.
# - O11, the overall mean rate R of the information score, "mean firing rate across the spatial
#   map". Readings: (a) weighted by occupancy, sum P r, as in Skaggs; (b) the plain mean over bins.
# - O12, foraging epochs. The analysis kept those with "100% coverage of the spatial arena", which is
#   not defined. Readings: (a) epochs in which every arena bin is visited by the rule of M4; (b) all
#   foraging epochs. In M4, smoothing next to unvisited bins is either (a) renormalized over visited
#   bins or (b) not.
# - O13, spikes "during pHFOs" in Figure 7. Readings: (a) within the detected period of M1; (b)
#   within the 100 ms centred on the event, the "during HFO" window of M3.
# - O14, isolation measures. The waveform features behind L-ratio and isolation distance are not
#   stated. The counts (203 and 795) exceed the neurons (35 and 177), so the unit of analysis is
#   open. Readings: (a) one value per neuron and epoch; (b) one value per sorted cluster, all kinds.
#
# Where the paper disagrees with itself.
# - Figure 1D: the Results report an unpaired t-test, the legend a Wilcoxon rank-sum test.
# - Figure 4E: 34/153 is 22%, printed as 21%.
# - Figure 5D: the Results give 59 neurons modulated by at least one event type, but also 59 of 127
#   modulated by ripple-like events (Figure 4D). No whole number out of 59 rounds to 60%. A total of
#   67 (59 ripple-like plus 8 pHFO only) does give 60, 12 and 28%.
# - Figure 7H: the legend says the fit uses only maps that improved significantly (10 of 21), but
#   R2 = 0.82 gives the printed p of about 1.6e-8 with 21 points, not with 10.
#
# Expected values carry 10% tolerance unless a criterion says otherwise. The interquartile ranges
# the paper prints describe the spread of events or cells, not the uncertainty of a median, so they
# are not used as tolerances.
schema_version: 2
paper: doi:10.7554/elife.42148
claims:
- id: fig1d-amplitude-variability
  statement: Within recording sessions, the peak amplitudes of high-frequency oscillations vary
    more in epileptic than in control rats (coefficient of variation 0.5 against 0.3).
  source: Results, Ripple-like oscillations and pHFOs occur in CA1 of the same animal, paragraph 1;
    Figure 1D
  quote: In contrast, in animals with epilepsy the amplitudes of high-frequency oscillations within
    recording sessions varied more substantially (ctrl, n = 4; mean ± SEM, 0.3 ± 0.01; epileptic, n
    = 12; mean ± SEM, 0.5 ± 0.05)
  statistics:
  - test: Unpaired t-test (Results); the legend names a Wilcoxon Rank Sum test
    statistic: tstat = -2.2, d.f. = 14
    p: 0.04
    n: 4 control and 12 epileptic sessions
  expected:
  - quantity: mean coefficient of variation, control sessions
    value: 0.3
    tolerance: 0.05
  - quantity: mean coefficient of variation, epileptic sessions
    value: 0.5
    tolerance: 0.05
  criterion: Events by M1, before classification. For each session with at least 20 events (Figure
    1D legend), the SD over the mean of the events' peak amplitudes in the filtered LFP. Sessions
    are compared with the unpaired t-test of the Results, whose statistic the paper prints; the
    Wilcoxon rank-sum test of the legend is the other reading. O1 and O2 are open and each reading
    is run. The tolerance is 0.05 because the means are printed to one decimal. Reproduced when,
    under one reading, the epileptic mean is higher with p < 0.05 and both means are within
    tolerance; partially reproduced when it is higher with p < 0.05 but a mean is out of tolerance;
    not reproduced otherwise.
- id: fig1s2b-no-hfo-in-radiatum
  statement: Large interictal spikes recorded in stratum radiatum do not give false high-frequency
    oscillation detections when filtered, although the cell layer shows detections at that time.
  source: Figure 1, figure supplement 2A and 2B, legend
  quote: Note that at this recording location, the interictal spikes are larger in amplitude than in
    ( A ) and do not contain detectable HFOs ... Importantly, filtering this signal, as shown to the
    right, did not introduce false HFOs.
  criterion: M1 run in the same way on simultaneous cell layer and stratum radiatum LFP of epileptic
    rats. The paper shows one example recording and gives no count. Reproduced when at least one
    epileptic recording with pHFOs in the cell layer has no radiatum detection overlapping any of
    them; partially reproduced when no recording is free of them but every recording has fewer
    detections in radiatum than in the cell layer; not reproduced otherwise. The share of cell layer
    pHFOs with a radiatum detection is reported for every session. O1 and O2 are open and each
    reading is run.
- id: fig1s2cd-simulated-artifacts
  statement: Simulated step (4000 μV) and biphasic (-3000 to 3000 μV) artifacts added to a cell layer
    recording cause oscillations after filtering, but are not detected as high-frequency oscillations.
  source: Figure 1, figure supplement 2C and 2D, legend
  quote: Filtering this signal introduced oscillation events (right), but there were not a sufficient
    number of large amplitude cycles to cause the signal to be classified as an HFO event ... but
    again the oscillation was not detected as a HFO event as it did not reach our criteria for
    number of large amplitude cycles
  criterion: As the legend describes, 4000 μV is added to the second half of a CA1 cell layer trace,
    and separately a biphasic artifact from -3000 to 3000 μV is added; M1 is then run. The trace, its
    length and the duration of the biphasic artifact are not given. Readings for that duration are
    (a) one sample per phase and (b) a step to -3000 then to 3000 μV that lasts. The trace is a
    stretch with no detected event, and the result over many such stretches is reported. Reproduced
    when neither artifact is detected in the majority of stretches under one reading; partially
    reproduced when that holds for one of the two artifacts; not reproduced otherwise. The number of
    peaks above 3 SD is reported.
- id: fig2ab-two-event-clusters
  statement: Plotted by envelope amplitude and peak frequency, high-frequency oscillations of control
    rats form one cluster and those of epileptic rats form two.
  source: Results, Ripple-like oscillations and pHFOs occur in CA1 of the same animal, paragraph 2;
    Figure 2A and 2B
  quote: events from control animals ('ripples') clustered into one area and events from animals with
    epilepsy indeed clustered into two areas
  criterion: Events by M1, features by M2, pooled over sessions of each group as in Figure 2A and 2B.
    The paper judges the number of clusters from density plots and names no test, bin or smoothing.
    Reproduced when the density map of control events has one peak, and that of epileptic events has
    two, one inside the interquartile ranges the Results print for ripple-like events (168.7 to 199.1
    Hz, 148.9 to 377.2 μV) and one inside those for pHFOs (233.7 to 264.1 Hz, 407.3 to 647.4 μV).
    Partially reproduced when there are one and two peaks but not at those places; not reproduced
    otherwise. The plotting bin and smoothing are a standard choice, and the peak count is shown for
    several. O1 to O4 are open and each reading is run.
- id: fig2ce-ripple-like-overlap
  statement: One of the two k-means groups in epileptic rats, the ripple-like events, overlaps control
    ripples in both peak frequency (median 184.9 against 185.8 Hz) and envelope amplitude (median
    253.8 against 244.9 μV).
  source: Results, Ripple-like oscillations and pHFOs occur in CA1 of the same animal, paragraph 3;
    Figure 2C and 2E
  quote: Interestingly, one group, which we refer to as 'ripple-like', had substantial overlap with
    control ripples for both peak frequency and envelope amplitude
  expected:
  - quantity: control ripples, median peak frequency
    value: 185.8
    tolerance: 18.58
    unit: Hz
  - quantity: control ripples, median envelope amplitude
    value: 244.9
    tolerance: 24.49
    unit: μV
  - quantity: ripple-like events, median peak frequency
    value: 184.9
    tolerance: 18.49
    unit: Hz
  - quantity: ripple-like events, median envelope amplitude
    value: 253.8
    tolerance: 25.38
    unit: μV
  criterion: Events by M1, features and classes by M2, pooled over sessions. O1 to O5 are open and
    each reading is run. Reproduced when all four medians are within tolerance under one reading;
    partially reproduced when both frequency medians or both envelope medians are; not reproduced
    otherwise. The counts (1414 control ripples, 1616 ripple-like) and interquartile ranges are
    reported beside the paper's. The overlap itself is judged in fig2df-roc-ripple-like.
- id: fig2ce-phfo-values
  statement: The other group, the pHFOs, has higher peak frequencies (median 245.9 Hz) and larger
    envelopes (median 520.0 μV) and overlaps little with control ripples.
  source: Results, Ripple-like oscillations and pHFOs occur in CA1 of the same animal, paragraph 3;
    Figure 2C and 2E
  quote: were associated with large amplitude envelopes (interictal spikes) and had minor overlap with
    control ripples ( Figure 2C & E ) (pHFO n = 923, peak frequency median, 245.9 Hz; IQR,
    233.7–264.1 Hz; envelope median, 520.0 μV; IQR, 407.3–647.4 μV)
  expected:
  - quantity: pHFOs, median peak frequency
    value: 245.9
    tolerance: 24.59
    unit: Hz
  - quantity: pHFOs, median envelope amplitude
    value: 520.0
    tolerance: 52
    unit: μV
  criterion: Events by M1, features and classes by M2, pooled over sessions. O1 to O5 are open and
    each reading is run. Reproduced when both medians are within tolerance under one reading;
    partially reproduced when one is, and both exceed the control medians; not reproduced otherwise.
    The count (923) and interquartile ranges are reported beside the paper's.
- id: fig2df-roc-phfo
  statement: A binary classifier separates pHFOs from control ripples with high accuracy, on peak
    frequency and on envelope amplitude.
  source: Results, Ripple-like oscillations and pHFOs occur in CA1 of the same animal, paragraph 3;
    Figure 2D and 2F
  quote: A binary classifier was able to distinguish pHFOs from control ripples with high accuracy, as
    shown by a receiver operator curve (ROC) in the far left quadrant of the ROC plot
  depends_on:
  - fig2ce-phfo-values
  criterion: ROC of pHFOs against control ripples, once on peak frequency and once on envelope
    amplitude, judged by the area under the curve, where the Methods call values above 0.8 acceptable
    discrimination (ROC discrimination). The paper prints no area. O6 is open and both readings are
    run. Reproduced when both areas exceed 0.8; partially reproduced when one does; not reproduced
    when neither does.
- id: fig2df-roc-ripple-like
  statement: The same classifier cannot separate ripple-like events from control ripples, on peak
    frequency or on envelope amplitude.
  source: Results, Ripple-like oscillations and pHFOs occur in CA1 of the same animal, paragraph 3;
    Figure 2D and 2F
  quote: In contrast, the classifier was unable to distinguish ripple-like from control-ripple, as
    shown by the curve along the identity line that indicates equal numbers of false positive and
    true positive classifications
  depends_on:
  - fig2ce-ripple-like-overlap
  criterion: A claim of absence, judged on the paper's measure. ROC of ripple-like events against
    control ripples on each feature, as in fig2df-roc-phfo. The Methods take an area under the curve
    above 0.8 as acceptable discrimination. Reproduced when neither area exceeds 0.8, in either
    direction; not reproduced when one does. The areas are reported, with their distance from 0.5,
    the identity line. O6 is open and both readings are run.
- id: fig2s1d-both-types-each-rat
  statement: Ripple-like events and pHFOs both occur in every epileptic rat, within one recording
    session.
  source: Results, Ripple-like oscillations and pHFOs occur in CA1 of the same animal, paragraph 3;
    Figure 2, figure supplement 1D
  quote: Both groups were present in individual epileptic rats, even in the same recording session
  depends_on:
  - fig2ce-ripple-like-overlap
  - fig2ce-phfo-values
  criterion: Events by M1 and classes by M2, clustered over the entire data set as the Methods say,
    then counted per session on one CA1 cell layer tetrode (Figure 2, figure supplement 1D legend).
    Reproduced when each of the four epileptic rats has at least one session with events of both
    classes; partially reproduced when two or three do; not reproduced otherwise. Counts per session
    are reported. O2 to O5 are open and each reading is run.
- id: fig3a-phfo-all-speeds
  statement: During foraging pHFOs occur over the whole range of running speeds (median 4.7 cm/s), at
    higher speeds than control ripples (median 0.8 cm/s).
  source: Results, pHFOs are not brain state dependent, paragraph 1; Figure 3A
  quote: In contrast, pHFOs occurred over the entire range of running speeds (pHFO n = 490; median
    speed, 4.7 cm/s; IQR, 1.9–7.4 cm/s)
  statistics:
  - about: speed at events, three event types
    test: Kruskal-Wallis ANOVA
    statistic: Chi-sq = 337.4, d.f. = 2
    p: 5.3e-74
    n: 691 control ripples, 293 ripple-like events, 490 pHFOs
  - about: control ripples against pHFOs
    test: Tukey Kramer multiple comparison test after Kruskal-Wallis ANOVA
    p: 0.05
    p_relation: "<"
    corrected: Tukey Kramer
  depends_on:
  - fig2ce-phfo-values
  expected:
  - quantity: median running speed at pHFOs
    value: 4.7
    tolerance: 0.47
    unit: cm/s
  - quantity: median running speed at control ripples
    value: 0.8
    tolerance: 0.08
    unit: cm/s
  criterion: Running speed at each event in foraging epochs with tracking, events pooled within type; a
    Kruskal-Wallis test over the three types, then Tukey-Kramer comparisons at p < 0.05 (Results). O1
    to O5 and O7 are open and each reading is run. Reproduced when, under one reading, the
    Kruskal-Wallis test and the pHFO against control comparison are significant with pHFOs faster, and
    both medians are within tolerance; partially reproduced when the tests hold but a median is out of
    tolerance; not reproduced otherwise.
- id: fig3a-ripple-like-immobility
  statement: Ripple-like events occur mostly during immobility (median 0.5 cm/s), as control ripples
    do (median 0.8 cm/s), with no significant difference between the two.
  source: Results, pHFOs are not brain state dependent, paragraph 1; Figure 3A
  quote: Ripple-like events in epileptic animals retained the same association with immobility as
    observed in the healthy brain ( Figure 3A ) (ctrl ripples n = 691; median speed, 0.8 cm/s; IQR,
    0.6–1.9 cm/s; ripple-like n = 293; median speed, 0.5 cm/s; IQR, 0.2–3.1 cm/s)
  statistics:
  - about: control ripples against ripple-like events
    test: Tukey Kramer multiple comparison test after Kruskal-Wallis ANOVA
    p: 0.05
    p_relation: ">"
    corrected: Tukey Kramer
    n: 691 control ripples and 293 ripple-like events
  depends_on:
  - fig2ce-ripple-like-overlap
  criterion: A claim of absence, judged on the paper's test. The Tukey-Kramer comparison of control
    ripples with ripple-like events, after the Kruskal-Wallis test of fig3a-phfo-all-speeds, at p <
    0.05. Reproduced when it is not significant; not reproduced when it is. The two medians are
    reported beside the paper's 0.8 and 0.5 cm/s. O1 to O5 and O7 are open and each reading is run.
- id: fig3-foraging-speed-similar
  statement: Epileptic and control rats run at similar speeds during foraging (medians 6.4 and 5.6
    cm/s).
  source: Results, pHFOs are not brain state dependent, paragraph 1
  quote: the two groups ran at similar speeds during foraging periods (ctrl n = 13 10 min foraging
    periods, median speed 5.6 cm/s; IQR, 5.1–6.9 cm/s; epileptic n = 35 10 min foraging periods,
    median speed 6.4 cm/s; IQR 4.4–7.6 cm/s
  statistics:
  - test: Wilcoxon Rank Sum test
    statistic: z-value = -0.4
    p: 0.7
    n: 13 control and 35 epileptic 10 min foraging periods
  criterion: A claim of absence, judged on the paper's test. One speed per 10 min foraging period,
    control against epileptic periods, Wilcoxon rank-sum test; the threshold is p < 0.05, which the
    paper uses throughout. Whether a period's speed is (a) its median or (b) its mean is not stated,
    and both are run. Reproduced when the test is not significant; not reproduced when it is. The
    group medians are reported beside the paper's.
- id: fig3b-event-rates-by-state
  statement: Control ripples and ripple-like events have high rates only during immobility and in the
    rest box, while pHFOs occur at about the same rate at rest and at all running speeds.
  source: Results, pHFOs are not brain state dependent, paragraph 1; Figure 3B
  quote: high rates of ripple and ripple-like events were observed only during periods of immobility and
    rest, whereas rates of pHFOs were at approximately the same level during rest as over the entire
    range of running speeds
  depends_on:
  - fig2ce-ripple-like-overlap
  - fig2ce-phfo-values
  criterion: Per event type, events divided by the time spent in the rest box and in each running speed
    bin of the foraging epochs (Figure 3B legend). The paper reports no test, bin width or bound for
    "approximately". The movement range is taken as 5 cm/s or faster, the paper's own definition of
    moving quickly (Results, paragraph on theta). Reproduced when the rates of control ripples and of
    ripple-like events are higher in the rest box and in the lowest speed bin than at 5 cm/s or faster,
    and the ratio of the rest box rate to the rate at 5 cm/s or faster is closer to 1 for pHFOs than for
    either of them; partially reproduced when only one of the two parts holds; not reproduced otherwise.
    Speed bins of 1 cm/s are a standard choice, and other widths are shown. Whether rates are (a) pooled
    over sessions or (b) averaged over sessions is not stated, and both are run. O1 to O5 and O7 are
    open and each reading is run.
- id: fig3d-theta-before-phfo
  statement: In the half second before pHFOs that occur during running, theta power in stratum radiatum
    does not differ from baseline (median change 10.9 μV2).
  source: Results, pHFOs are not brain state dependent, paragraph 2; Figure 3C and 3D
  quote: LFP recorded in stratum radiatum was characterized by robust theta oscillations leading up to
    the pHFO (median power change between baseline and the period immediately preceding the pHFO, 10.9
    μV 2 ; IQR, −51.5–74.6 μV 2 , n.s., p = 0.08
  statistics:
  - test: Wilcoxon signed rank test
    statistic: z-value = 1.6
    p: 0.08
    n: 231 pHFOs at running speeds of 5 cm/s or faster
  depends_on:
  - fig2ce-phfo-values
  criterion: A claim of absence, judged on the paper's test. Theta power by M6, before against baseline
    per pHFO, Wilcoxon signed-rank test at p < 0.05. Reproduced when it is not significant; not
    reproduced when it is. The median change is reported beside 10.9 μV2. The width of the Morlet
    wavelets and the scaling of power are not given; a width of 6 cycles is a standard choice, and other
    widths are shown. O7 decides which pHFOs are at 5 cm/s or faster, and each reading is run.
- id: fig3d-theta-suppressed-after-phfo
  statement: Theta power in stratum radiatum falls below baseline in the half second after pHFOs that
    occur during running (median reduction 98.0 μV2).
  source: Results, pHFOs are not brain state dependent, paragraph 2; Figure 3C and 3D
  quote: followed by a transient suppression of theta oscillations for several hundred ms after the event
    (median reduction from baseline, 98.0 μV 2 ; IQR, 21.3–206.2 μV 2 , p = 4.7×10 −29
  statistics:
  - test: Wilcoxon signed rank test
    statistic: z-value = 11.2
    p: 4.7e-29
    n: 231 pHFOs at running speeds of 5 cm/s or faster
  depends_on:
  - fig2ce-phfo-values
  expected:
    quantity: median reduction in theta power from baseline to after the pHFO
    value: 98.0
    tolerance: 9.8
    unit: μV2
  criterion: Theta power by M6, after against baseline per pHFO, Wilcoxon signed-rank test. The width
    of the Morlet wavelets and the scaling of power are not given; a width of 6 cycles is a standard
    choice, and other widths are shown. O7 decides which pHFOs are at 5 cm/s or faster, and each reading
    is run. Reproduced when power is lower after the pHFO with p < 0.05 and the median reduction is
    within tolerance; partially reproduced when the test holds but the size does not, as it depends on
    the open scaling; not reproduced otherwise.
- id: fig3d-speed-unchanged-around-phfo
  statement: Running speed stays the same around these pHFOs (median change from baseline 0 cm/s both
    before and after).
  source: Results, pHFOs are not brain state dependent, paragraph 2; Figure 3D
  quote: Even though running speed was consistent around the time of the pHFO (median speed change from
    baseline to before the pHFO 0 cm/s; IQR −2–3 cm/s; from baseline to after the pHFO, 0 cm/s; IQR
    −3–3 cm/s)
  depends_on:
  - fig2ce-phfo-values
  expected:
  - quantity: median speed change, baseline to before the pHFO
    value: 0
    tolerance: 0.5
    unit: cm/s
  - quantity: median speed change, baseline to after the pHFO
    value: 0
    tolerance: 0.5
    unit: cm/s
  criterion: Mean speed in the three windows of M6 for the pHFOs at 5 cm/s or faster, as change from
    baseline. The tolerance is 0.5 cm/s because the medians are printed as whole numbers. The paper
    gives no test for speed in the text. O7 is open and each reading is run. Reproduced when both medians
    are within tolerance; partially reproduced when one is; not reproduced otherwise.
- id: fig3s1c-layer-coherence-similar
  statement: Theta coherence between stratum radiatum and stratum pyramidale does not differ between
    control and epileptic rats.
  source: Figure 3, figure supplement 1C, legend
  quote: No difference was observed in the coherence of the two recording sites (stratum radiatum and
    stratum pyramidale) between control and epileptic rats
  statistics:
  - test: Wilcoxon Rank Sum Test
    statistic: z = 0.4
    p: 0.67
    n: 10 control and 12 epilepsy
  criterion: A claim of absence, judged on the paper's test. Coherence between simultaneous stratum
    pyramidale and stratum radiatum LFP in each foraging session, at the frequency where it is highest,
    7 to 9 Hz (legend, panels A and B); control against epileptic, Wilcoxon rank-sum test at p < 0.05.
    Reproduced when it is not significant; not reproduced when it is. The spectral settings are not
    given; the default tapers of Chronux, which the paper names, are a standard choice. The unit of
    the 10 and 12 is not named; it is read as foraging sessions, as in panel B, and the paper does not
    say how these were chosen. All foraging sessions with both layers are used.
- id: fig3s1e-phase-preference-differs
  statement: The theta phase at which interictal spikes and pHFOs occur is modulated in 3 of 4 epileptic
    rats, but the preferred phase differs between rats (62.1, -63.5 and -56.8 degrees).
  source: Figure 3, figure supplement 1E, legend; Results, pHFOs are not brain state dependent,
    paragraph 2
  quote: The distribution of theta phase associated with interictal spike/pHFO occurrence shows a clear
    phase modulation in 3 of four animals (Raleigh Test), however the phase modulation was inconsistent
    between animals (for the three that reached significance; mean phase ± SEM; 62.1 ± 9.7,–63.5 ±
    7.0,–56.8 ± 13.3)
  depends_on:
  - fig2ce-phfo-values
  expected:
  - quantity: epileptic rats with significant phase modulation
    value: 3
    tolerance: 0
  - quantity: mean phase, first rat listed
    value: 62.1
    tolerance: 9.7
    unit: degrees
  - quantity: mean phase, second rat listed
    value: -63.5
    tolerance: 7.0
    unit: degrees
  - quantity: mean phase, third rat listed
    value: -56.8
    tolerance: 13.3
    unit: degrees
  criterion: Per pHFO at 5 cm/s or faster, the two seconds of stratum radiatum LFP before it, cut at the
    onset of the interictal spike; only spikes above 5 SD of the first second (the paper drops 45 of
    231); theta phase from the Hilbert transform of a causal 4 to 12 Hz Butterworth filter, corrected by
    its offset from a zero-phase filter and extrapolated over the last six cycles (Methods, Analysis of
    theta oscillations). Phases are expressed relative to stratum pyramidale theta, 0 being its peak
    (legend), using the lag of the two layers in each session (panel B). Rayleigh test per rat at p <
    0.05. The spike onset was set with user input and the filter order is not given. Readings for the
    onset are (a) the last crossing of the 5 SD threshold and (b) the last return to baseline before
    that crossing. The mean phases have the printed SEM as tolerance; the paper does not name the rats,
    so the three phases are matched in any order. Reproduced when three rats are significant and their
    phases match; partially reproduced when at least two are significant with mean phases that differ
    beyond the sum of their SEMs; not reproduced otherwise. O7 is open and each reading is run.
- id: fig4c-control-ripple-modulated
  statement: In control rats 91% of CA1 principal neurons (32 of 35) are modulated by ripples, raising
    their firing rate.
  source: Results, Sparse activation of CA1 principal cells, paragraph 1; Figure 4C
  quote: In control animals, most principal neurons were ripple-modulated, increasing their firing rate
    during ripples (32/35, or 91%)
  expected:
    quantity: control principal neurons modulated by ripples
    value: 91
    tolerance: 9.1
    unit: percent
  criterion: Modulation by M3 on control ripples from M1. O1 to O3 and O8 to O10 are open and each
    reading is run. Reproduced when the share is within tolerance under one reading; partially
    reproduced when it is outside but above half ("most"); not reproduced otherwise.
- id: fig4d-fewer-ripple-like-modulated
  statement: In epileptic rats a smaller share of principal neurons is modulated by ripple-like events
    (59 of 127, 46%) than by ripples in controls (91%).
  source: Results, Sparse activation of CA1 principal cells, paragraph 1; Figure 4D
  quote: in animals with chronic epilepsy, a smaller proportion of principal cells were modulated by
    ripple-like events (59/127, or 46% compared to 91%
  statistics:
  - test: Chi-square test
    statistic: chi-sq = 22.5
    p: 2.1e-6
    n: 127 neurons in epileptic rats and 35 in control rats
  depends_on:
  - fig2ce-ripple-like-overlap
  - fig4c-control-ripple-modulated
  expected:
    quantity: principal neurons in epileptic rats modulated by ripple-like events
    value: 46
    tolerance: 4.6
    unit: percent
  criterion: Modulation by M3 on ripple-like events from M1 and M2; the shares in epileptic and control
    rats compared with a chi-square test. The printed 22.5 is what the counts give without continuity
    correction, so none is applied. O1 to O5 and O8 to O10 are open and each reading is run. Reproduced
    when, under one reading, the share is within tolerance and lower than in controls with p < 0.05;
    partially reproduced when the test holds but the share is out of tolerance; not reproduced
    otherwise.
- id: fig4e-sparser-in-phfo
  statement: Still fewer principal neurons are modulated by pHFOs (34 of 153, printed as 21%) than by
    ripple-like events (46%).
  source: Results, Sparse activation of CA1 principal cells, paragraph 1; Figure 4E
  quote: an even sparser activation of neurons was observed during pHFOs, with only 34/153, or 21%
    participating
  depends_on:
  - fig2ce-phfo-values
  - fig4d-fewer-ripple-like-modulated
  expected:
    quantity: principal neurons in epileptic rats modulated by pHFOs
    value: 21
    tolerance: 2.1
    unit: percent
  criterion: Modulation by M3 on pHFOs from M1 and M2. The printed share is 21% while 34/153 is 22.2%;
    both lie within the tolerance. The paper reports no test of pHFOs against ripple-like events. O1 to
    O5 and O8 to O10 are open and each reading is run. Reproduced when, under one reading, the share is
    within tolerance and below the ripple-like share; partially reproduced when it is only below it;
    not reproduced otherwise.
- id: fig5d-distinct-subnetworks
  statement: Among neurons recorded with enough events of both types, most modulated neurons respond to
    one type only (60% only ripple-like, 12% only pHFO), and 28% to both.
  source: Results, Sparse activation of CA1 principal cells, last paragraph; Figure 5D; Discussion,
    paragraph 3 (28%)
  quote: Thus, more than two thirds of modulated neurons were modulated by only one event type (60% by
    only ripple-like, 12% by only pHFO, Figure 5D )
  depends_on:
  - fig4d-fewer-ripple-like-modulated
  - fig4e-sparser-in-phfo
  expected:
  - quantity: modulated neurons modulated only by ripple-like events
    value: 60
    tolerance: 6
    unit: percent
  - quantity: modulated neurons modulated only by pHFOs
    value: 12
    tolerance: 1.2
    unit: percent
  - quantity: modulated neurons modulated by both
    value: 28
    tolerance: 2.8
    unit: percent
  criterion: Modulation by M3 for each event type, in neurons with at least 10 events of both types (127
    in the paper). The denominator is neurons modulated by at least one type. The Results put it at 59,
    the number Figure 4D gives for ripple-like modulation alone; the printed percentages fit 67 and not
    59, so the count is reported and not used to judge. O1 to O5 and O8 to O10 are open and each reading
    is run. Reproduced when all three shares are within tolerance under one reading; partially
    reproduced when more than two thirds are modulated by one type only and ripple-like only is the
    largest group; not reproduced otherwise.
- id: fig4s1c-l-ratio-similar
  statement: Cluster quality by L-ratio is the same in control and epileptic rats (medians 0.0023 and
    0.0025).
  source: Figure 4, figure supplement 1C, legend
  quote: L-Ratio was the same for clusters recorded in control (n = 203; median, IQR, 0.0023,
    0.0009–0.0076) and in epileptic animals (n = 795; median, IQR, 0.0025
  statistics:
  - test: Wilcoxon Rank Sum Test
    statistic: z-value = -0.6
    p: 0.54
    n: 203 control and 795 epileptic clusters
  criterion: A claim of absence, judged on the paper's test. L-ratio of each cluster, control against
    epileptic, Wilcoxon rank-sum test at p < 0.05. Reproduced when it is not significant; not reproduced
    when it is. The medians are reported beside the paper's. The measure needs all spikes of each
    tetrode, noise included. O14 is open and each reading is run.
- id: fig4s1d-isolation-distance
  statement: Isolation distance is large in both groups (above 10 for 98.7% of clusters) and larger in
    epileptic than in control rats (medians 48.6 and 24.7).
  source: Figure 4, figure supplement 1D, legend
  quote: Isolation distance was large in control and epileptic animals (98.7% of clusters had isolation
    distance > 10 cm). In epileptic animals, the isolation distance (n = 795; median, IQR, 48.6,
    32.6–78.3) was larger than in controls (n = 203; median, IQR, 24.7, 17.1–43.3)
  statistics:
  - test: Wilcoxon Rank Sum Test
    statistic: z-value = -11.2
    p: 5.1e-29
    n: 203 control and 795 epileptic clusters
  expected:
  - quantity: clusters with isolation distance above 10
    value: 98.7
    tolerance: 9.87
    unit: percent
  - quantity: median isolation distance, epileptic
    value: 48.6
    tolerance: 4.86
  - quantity: median isolation distance, control
    value: 24.7
    tolerance: 2.47
  criterion: Isolation distance of each cluster, control against epileptic, Wilcoxon rank-sum test. The
    printed unit, cm, is taken as a slip, as the measure has no unit of length. The measure needs all
    spikes of each tetrode, noise included. O14 is open and each reading is run. Reproduced when, under
    one reading, epileptic clusters have larger distances with p < 0.05 and the three values are within
    tolerance; partially reproduced when the test holds but a value is out of tolerance; not reproduced
    otherwise.
- id: fig4s1f-waveform-stability
  statement: The change in waveform amplitude from the first to the second rest session is the same for
    cells of control and epileptic rats.
  source: Figure 4, figure supplement 1F, legend
  quote: Changes in waveform amplitude from the first to the second rest session were the same for cells
    recorded in control (n = 35; median, IQR, 0.7–1.6 – 9.1) and epileptic animals (n = 177; median,
    IQR, 1.8,–4.1 – 10.8)(not significant
  statistics:
  - test: Wilcoxon Rank Sum Test
    statistic: z-value = -0.57
    p: 0.57
    n: 35 control and 177 epileptic neurons
  criterion: A claim of absence, judged on the paper's test. Per neuron, the change in amplitude of the
    average waveform between Rest 1 and Rest 2, on the channel with the largest waveform in the first
    session (legend, panel E); control against epileptic, Wilcoxon rank-sum test at p < 0.05. Reproduced
    when it is not significant; not reproduced when it is. The unit of the change is not given; readings
    are (a) percent of the Rest 1 amplitude and (b) μV. The medians, 0.7 and 1.8, are reported beside
    those found. O10 applies.
- id: fig6-exploration-similar
  statement: Control and epileptic rats explore the arena alike, spending the same mean time per spatial
    bin (2.1 and 2.2 s).
  source: Results, Fewer active neurons and reduced spatial information, paragraph 1
  quote: Exploration of the environment did not differ between the two groups of animals (mean time spent
    in each spatial bin ± SEM; Ctrl, 2.1 ± 0.03 s, n = 2560 spatial bins; Epilepsy, 2.2 ± 0.03 s, n =
    6656 spatial bins
  statistics:
  - test: Unpaired t-test
    statistic: d.f. = 9214
    p: 0.08
    n: 2560 control and 6656 epilepsy spatial bins
  criterion: A claim of absence, judged on the paper's test. Time in each 5 x 5 cm bin (M4) of the
    foraging epochs analysed, bins pooled over epochs, control against epileptic, unpaired t-test at p <
    0.05. Reproduced when it is not significant; not reproduced when it is. The means are reported beside
    the paper's. The bin counts are 10 and 26 times 256, the number of 5 cm bins in the 0.8 m square
    arena, while the speed comparison has 13 and 35 epochs; the text does not say which epochs were
    used. Readings (a) epochs in the square arena; (b) all epochs that pass O12.
- id: fig6c-fewer-active-neurons
  statement: Fewer principal neurons are active during foraging (peak rate above 2 Hz) in epileptic rats
    (73 of 177) than in control rats (30 of 35).
  source: Results, Fewer active neurons and reduced spatial information, paragraph 1; Figure 6C
  quote: we also observed a smaller proportion of 'active' neurons (neurons with peak rates > 2 Hz) during
    foraging sessions in animals with epilepsy ( Figure 6C ) (73/177 active in animals with epilepsy,
    compared to 30/35 in control animals
  statistics:
  - test: Chi square test
    statistic: chi-sq = 23.1
    p: 1.5e-6
    p_relation: "<"
    n: 177 neurons in epileptic rats and 35 in control rats
  expected:
  - quantity: active neurons, epileptic rats (73/177)
    value: 41.2
    tolerance: 4.12
    unit: percent
  - quantity: active neurons, control rats (30/35)
    value: 85.7
    tolerance: 8.57
    unit: percent
  criterion: Rate maps by M4. A neuron is active when at least one of its maps has a peak above 2 Hz, over
    all single units tracked across rest and foraging (Methods, Proportion of active neurons); the peak
    is that of the smoothed map. Shares compared with a chi-square test, without continuity correction,
    which gives the printed 23.1. O10 and O12 are open and each reading is run. Reproduced when, under
    one reading, both shares are within tolerance and the epileptic share is lower with p < 0.05;
    partially reproduced when the test holds but a share is out of tolerance; not reproduced otherwise.
- id: fig6d-lower-spatial-information
  statement: Active neurons carry less spatial information in epileptic rats (median 0.5 bits) than in
    control rats (median 1.7 bits).
  source: Results, Fewer active neurons and reduced spatial information, paragraph 1; Figure 6D
  quote: active neurons in animals with epilepsy (peak rates > 2 Hz) had significantly less spatial
    information compared to active neurons recorded from control animals (epilepsy n = 73; median spatial
    information, 0.5 bits; IQR, 0.3–1.0 bits; ctrl n = 30; median spatial information, 1.7 bits
  statistics:
  - test: Wilcoxon rank sum test
    statistic: z-value = 5.5
    p: 3.0e-8
    n: 73 epileptic and 30 control neurons
  depends_on:
  - fig6c-fewer-active-neurons
  expected:
  - quantity: median spatial information, epileptic
    value: 0.5
    tolerance: 0.05
    unit: bits
  - quantity: median spatial information, control
    value: 1.7
    tolerance: 0.17
    unit: bits
  criterion: Spatial information by M5, one value per active neuron, from the foraging session with its
    highest rate (Figure 6C legend; the n of 73 and 30 is one per neuron). Wilcoxon rank-sum test. O10 to
    O12 are open and each reading is run. Reproduced when, under one reading, the epileptic values are
    lower with p < 0.05 and both medians are within tolerance; partially reproduced when the test holds
    but a median is out of tolerance; not reproduced otherwise.
- id: fig6e-information-by-modulation
  statement: Neurons of epileptic rats, whether modulated only by ripple-like events or by pHFOs, have
    lower spatial information than ripple-modulated neurons of control rats.
  source: Results, Fewer active neurons and reduced spatial information, paragraph 2; Figure 6E
  quote: Generally, all neurons in animals with epilepsy that were active during foraging had reduced
    spatial information ( Figure 6E ), reduced stability of place-related activity ( Figure 6F ), and
    larger more dispersed place-related activity ( Figure 6G ) compared to neurons recorded in control
    animals)
  statistics:
  - about: spatial information, three neuron groups
    test: Kruskal-Wallis ANOVA
    statistic: Chi-sq = 59.1, d.f. = 2
    p: 1.4e-13
  - about: each epileptic group against control
    test: Tukey Kramer multiple comparison test after Kruskal-Wallis ANOVA
    p: 0.05
    p_relation: "<"
    corrected: Tukey Kramer
  depends_on:
  - fig4c-control-ripple-modulated
  - fig5d-distinct-subnetworks
  criterion: Three groups (Figure 6E to 6G legend), control neurons modulated by ripples; epileptic neurons
    modulated only by ripple-like events; epileptic neurons modulated by pHFOs, alone or with
    ripple-like events. Spatial information by M5, one value per neuron and foraging period (Figure 6
    source data 1 legend). Kruskal-Wallis test, then Tukey-Kramer comparisons at p < 0.05. O1 to O5 and
    O8 to O12 are open and each reading is run. Reproduced when the Kruskal-Wallis test is significant
    and both epileptic groups are significantly lower than control; partially reproduced when one is;
    not reproduced otherwise. The group medians are in Figure 6 source data 1, which was not supplied.
- id: fig6f-stability-by-modulation
  statement: Neurons of epileptic rats, whether modulated only by ripple-like events or by pHFOs, have
    less stable spatial firing within a session than ripple-modulated neurons of control rats.
  source: Results, Fewer active neurons and reduced spatial information, paragraph 2; Figure 6F
  quote: Generally, all neurons in animals with epilepsy that were active during foraging had reduced
    spatial information ( Figure 6E ), reduced stability of place-related activity ( Figure 6F )
  statistics:
  - about: within-session spatial correlation, three neuron groups
    test: Kruskal-Wallis ANOVA
    statistic: Chi-sq = 66.2, d.f. = 2
    p: 4.2e-15
  - about: each epileptic group against control
    test: Tukey Kramer multiple comparison test after Kruskal-Wallis ANOVA
    p: 0.05
    p_relation: "<"
    corrected: Tukey Kramer
  depends_on:
  - fig4c-control-ripple-modulated
  - fig5d-distinct-subnetworks
  criterion: Groups, sampling and tests as in fig6e-information-by-modulation, on the within-session
    spatial correlation of M5. O1 to O5, O8 to O10 and O12 are open and each reading is run. Reproduced
    when the Kruskal-Wallis test is significant and both epileptic groups have significantly lower
    correlations than control; partially reproduced when one has; not reproduced otherwise.
- id: fig6g-dispersion-by-modulation
  statement: Neurons of epileptic rats, whether modulated only by ripple-like events or by pHFOs, have
    larger, more dispersed place-related firing than ripple-modulated neurons of control rats.
  source: Results, Fewer active neurons and reduced spatial information, paragraph 2; Figure 6G
  quote: larger more dispersed place-related activity ( Figure 6G ) compared to neurons recorded in
    control animals)
  statistics:
  - about: spatial sparsity, three neuron groups
    test: Kruskal-Wallis ANOVA
    statistic: Chi-sq = 53.0, d.f. = 2
    p: 3.9e-12
  - about: each epileptic group against control
    test: Tukey Kramer multiple comparison test after Kruskal-Wallis ANOVA
    p: 0.05
    p_relation: "<"
    corrected: Tukey Kramer
  depends_on:
  - fig4c-control-ripple-modulated
  - fig5d-distinct-subnetworks
  criterion: Groups, sampling and tests as in fig6e-information-by-modulation, on the spatial sparsity of
    M5, the only measure of dispersion the Methods define; larger values mean more dispersed firing. O1
    to O5, O8 to O10 and O12 are open and each reading is run. Reproduced when the Kruskal-Wallis test
    is significant and both epileptic groups have significantly larger sparsity values than control;
    partially reproduced when one has; not reproduced otherwise.
- id: fig6efg-similar-across-event-types
  statement: Within epileptic rats, several place coding measures are comparable between neurons modulated
    by ripple-like events and those modulated by pHFOs.
  source: Results, Fewer active neurons and reduced spatial information, paragraph 2; Figure 6E to 6G
  quote: Interestingly, several parameters used to quantify place coding were comparable between neurons
    modulated by ripple-like versus those modulated by pHFOs
  depends_on:
  - fig6e-information-by-modulation
  - fig6f-stability-by-modulation
  - fig6g-dispersion-by-modulation
  criterion: A claim of absence, judged on the paper's test, the Tukey-Kramer comparison (p < 0.05) of
    ripple-like only against pHFO-modulated neurons after the Kruskal-Wallis tests of the three claims
    above. The paper says "several" measures and does not name one that differs, so all three of
    Figure 6E to 6G are judged. Reproduced when none of the three comparisons is significant; not
    reproduced when any is. The group medians and the comparisons are reported for each measure.
- id: fig7c-phfo-locations-random
  statement: In 9 of 11 foraging sessions pHFOs occur at random places, carrying no more spatial
    information than shuffled pHFO times.
  source: Results, pHFOs during foraging partially disrupt hippocampal place coding, paragraph 1; Figure
    7A to 7C
  quote: In 9 out of 11 sessions, pHFOs occurred randomly throughout the environment, and thus carried the
    same amount of spatial information as when pHFO times were shuffled
  depends_on:
  - fig2ce-phfo-values
  expected:
    quantity: foraging sessions with pHFO spatial information within the shuffled range (9/11)
    value: 81.8
    tolerance: 8.18
    unit: percent
  criterion: For each foraging session with more than 15 pHFOs, a rate map of pHFOs over position (M4) and
    its spatial information (M5), against 1000 shuffles of pHFO times (Results). A session is random when
    its value lies between the 5th and 95th percentiles of the shuffles (Figure 7C legend). How times
    were shuffled is open. Readings (a) each pHFO moved to a random time in the session; (b) the whole
    train shifted by a random offset, wrapping at the end; the text ("randomly shuffled when pHFOs
    occurred") favors (a). O1 to O5, O11 and O12 are open and each reading is run. Reproduced when the
    share of random sessions is within tolerance under one reading; partially reproduced when it is
    outside but above half; not reproduced otherwise. The number of sessions (11) is reported.
- id: fig7d-no-difference-with-phfos
  statement: In epileptic rats, spatial information does not differ between maps from foraging epochs with
    pHFOs and maps from epochs free of them (medians 0.5 bits in both).
  source: Results, pHFOs during foraging partially disrupt hippocampal place coding, paragraph 1; Figure 7D
  quote: we first compared the spatial information of individual neuron's maps from foraging epochs when
    pHFOs occurred to maps that were free of pHFOs ( Figure 7D ). No difference was observed between these
    two conditions.
  statistics:
  - about: epochs with pHFOs against pHFO-free epochs
    test: Tukey Kramer multiple comparison test after Kruskal-Wallis ANOVA
    p: 0.05
    p_relation: ">"
    corrected: Tukey Kramer
    n: 83 maps with pHFOs and 59 maps without
  depends_on:
  - fig2ce-phfo-values
  criterion: A claim of absence, judged on the paper's test. Spatial information by M5 per neuron and
    foraging epoch, in three groups (control, epileptic with pHFOs, epileptic without); Kruskal-Wallis
    test, then the Tukey-Kramer comparison of the two epileptic groups at p < 0.05. Reproduced when it is
    not significant; not reproduced when it is. The medians are reported beside the paper's. Which epochs
    count as having pHFOs is open. Readings (a) any pHFO; (b) more than 15, as for Figure 7A to 7C, with
    epochs of 1 to 15 left out. O1 to O5 and O10 to O12 are open and each reading is run.
- id: fig7d-epileptic-below-control
  statement: Both kinds of maps from epileptic rats, with and without pHFOs, carry less spatial information
    (medians 0.5 bits) than maps from control rats (median 1.7 bits).
  source: Results, pHFOs during foraging partially disrupt hippocampal place coding, paragraph 1; Figure 7D
  quote: both distributions from epileptic animals were significantly different than from control animals
  statistics:
  - about: spatial information, three groups of maps
    test: Kruskal-Wallis ANOVA
    statistic: chi-sq = 87.4
    p: 1.1e-19
    n: 93 control maps, 83 maps with pHFOs, 59 pHFO-free maps
  - about: each epileptic group against control
    test: Tukey Kramer multiple comparison test after Kruskal-Wallis ANOVA
    p: 0.05
    p_relation: "<"
    corrected: Tukey Kramer
  depends_on:
  - fig2ce-phfo-values
  expected:
  - quantity: median spatial information, control maps
    value: 1.7
    tolerance: 0.17
    unit: bits
  - quantity: median spatial information, epileptic maps with pHFOs
    value: 0.5
    tolerance: 0.05
    unit: bits
  - quantity: median spatial information, epileptic pHFO-free maps
    value: 0.5
    tolerance: 0.05
    unit: bits
  criterion: Groups, measure, tests and open readings as in fig7d-no-difference-with-phfos. Reproduced when,
    under one reading, both epileptic groups are significantly lower than control and the three medians
    are within tolerance; partially reproduced when both are significantly lower but a median is out of
    tolerance, or when one group is significantly lower; not reproduced otherwise.
- id: fig7f-targeted-beats-random-removal
  statement: For 10 of 21 maps of neurons that spike during pHFOs, removing the spikes that fell in pHFOs
    raises spatial information more than removing as many spikes at random.
  source: Results, pHFOs during foraging partially disrupt hippocampal place coding, paragraph 2; Figure 7F
  quote: For 10/21 maps, the improvement in spatial information after removing spikes that occurred during
    pHFOs was greater than could be expected by random down-sampling
  depends_on:
  - fig2ce-phfo-values
  expected:
    quantity: maps improved beyond random down-sampling (10/21)
    value: 47.6
    tolerance: 4.76
    unit: percent
  criterion: Neurons with at least 1% of their spikes during pHFOs, in foraging epochs with pHFOs (Results;
    Figure 7E legend). Spatial information (M5) after removing the spikes during pHFOs, against 1000 random
    removals of the same number of spikes per map. The cutoff for "greater than could be expected" is not
    stated. Readings (a) above the 95th percentile of the random values, the bound drawn in Figure 7C; (b)
    above the 97.5th percentile, a two-sided 0.05. O1 to O5 and O10 to O13 are open and each reading is
    run. Reproduced when the share is within tolerance under one reading; partially reproduced when it is
    outside but above the share chance alone gives (5% or 2.5%) by a one-sided binomial test at p < 0.05;
    not reproduced otherwise. The number of maps (21) and of spikes removed (median 14) are reported.
- id: fig7g-information-rises-after-removal
  statement: Over all 21 maps, removing the spikes that fell in pHFOs gives a small but significant rise in
    spatial information (0.02).
  source: Results, pHFOs during foraging partially disrupt hippocampal place coding, paragraph 2; Figure 7G
  quote: When considering all 21 maps after removing spikes during pHFO, there was a small but significant
    increase in spatial information (increase of 0.02; IQR 0.01–0.08
  statistics:
  - test: Wilcoxon Sign Rank Test
    statistic: z-value = 3.9
    p: 9.2e-5
    n: 21 maps
  depends_on:
  - fig7f-targeted-beats-random-removal
  expected:
    quantity: median increase in spatial information after targeted removal
    value: 0.02
    tolerance: 0.005
    unit: bits
  criterion: The maps of fig7f-targeted-beats-random-removal, spatial information before against after the
    targeted removal, Wilcoxon signed-rank test. The increase is read as a median, as the Statistics
    section says of values given with an interquartile range. The tolerance is 0.005 because the value is
    printed to two decimals. O1 to O5 and O10 to O13 are open and each reading is run. Reproduced when,
    under one reading, information rises with p < 0.05 and the median is within tolerance; partially
    reproduced when the test holds but the size does not; not reproduced otherwise.
- id: fig7h-improvement-scales-with-spikes
  statement: The gain in spatial information grows with the percentage of a neuron's spikes that fell in
    pHFOs (R2 = 0.82).
  source: Results, pHFOs during foraging partially disrupt hippocampal place coding, paragraph 2; Figure 7H
  quote: there was a positive relationship between the improvement in spatial information and the percentage
    of total pHFO-related spikes that were removed ( Figure 7H , R 2 = 0.82
  statistics:
  - test: linear fit
    statistic: R2 = 0.82
    p: 1.6e-8
    p_relation: "<"
  depends_on:
  - fig7f-targeted-beats-random-removal
  expected:
    quantity: R2 of the linear fit
    value: 0.82
    tolerance: 0.082
  criterion: Linear fit of the gain in spatial information after targeted removal on the percentage of the
    neuron's spikes that fell in pHFOs. The maps fitted are open. Readings (a) only maps improved beyond
    random down-sampling, as the Results and the Figure 7H legend say (10 maps); (b) all 21 maps, the
    number with which R2 = 0.82 gives the printed p. O1 to O5 and O10 to O13 are open and each reading is
    run. Reproduced when, under one reading, the slope is positive with p < 0.05 and R2 is within
    tolerance; partially reproduced when the slope is positive with p < 0.05 but R2 is out of tolerance;
    not reproduced otherwise.
EOF
python tools/claims_check.py claims/ewell-2019.yaml paper/10.7554-elife.42148.txt
grep -n -i "rather\|—\|–" claims/ewell-2019.yaml | grep -vi "IQR\|[0-9]–\|,–\|– " 
python3 - <<'E'
import yaml,math
d=yaml.safe_load(open('claims/ewell-2019.yaml'))['claims'];ids={c['id'] for c in d}
print(len(d),*[sum(k in c for c in d) for k in('quote','statistics','criterion','expected')],[x for c in d for x in c.get('depends_on',[]) if x not in ids])
def p(n,r2=.82):
    v=n-2;t=math.sqrt(r2*v/(1-r2));c=math.gamma((v+1)/2)/math.sqrt(v*math.pi)/math.gamma(v/2)
    h=.001;return 2*sum(c*(1+(t+h*(i+.5))**2/v)**(-(v+1)/2)*h for i in range(300000))
print(p(10),p(21))
E
grep -n -o "2.1 \*10.\{5\}\|1.5 \*10.\{5\}\|1.6 \* 10.\{5\}\|5.1 \* 10.\{5\}\|9.2×10.\{5\}" paper/*.txt | sort -u; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/ewell-2019.yaml` with 38 claims. The analysis code was not read, because it sits inside the Dryad record, whose files I was not to open.

**Text read**
- I read the version of record in full (PMC6386518, JATS flattened): Results, Discussion, Methods, and the legends of all figures, figure supplements and source data.
- No PDF or images were supplied, so I saw no figures.

**Claims**
- All 38 have quotes and criteria, 21 have statistics, and 19 have expected values.
- The checker finds every quote and reports no schema errors, but it still exits non-zero on four p-values whose printed form it does not recognise. I confirmed each in the text: 2.1 *10⁻⁶, 1.5 *10⁻⁶, 3.0×10⁻⁸ and 1.6 * 10⁻⁸.

**Left open by the paper, with the readings named (O1 to O14 in the file)**

| Detail | Readings |
|---|---|
| Detection channel | one CA1 tetrode, or all pooled |
| Stretch for mean and SD | session, or epoch |
| Event time | largest filtered peak, or middle of the event |
| FFT segment | 500 ms, or the event alone |
| k-means normalization | epileptic events only, or with controls; the by-eye starting centroids are not given |
| ROC | sliding threshold, or `patternnet` |
| Running speed at events | between position samples, or 500 ms mean |
| "Modulated" | either direction, or increases only |
| Modulation bins; the period needing 10 events | exact 100 ms, or six bins; session, or epoch |
| Principal neuron selection | no rule given; the authors' labels, otherwise an assumption |
| Mean rate in the information score | occupancy-weighted, or plain mean |
| "100% coverage"; smoothing at unvisited bins | every bin visited, or all epochs; renormalized, or not |
| Spikes "during pHFOs" | detected period, or 100 ms |
| Unit for cluster quality | neuron and epoch, or sorted cluster |

Some criteria name further open details:
- **With readings:** artifact duration, speed per foraging period, rate averaging, spike onset for theta phase, unit of waveform change, arena epochs, pHFO shuffling, which epochs count as having pHFOs, and the down-sampling cutoff.
- **With a standard choice:** wavelet width and coherence settings.

**Where the paper disagrees with itself**
- **Figure 1D:** the text reports a t-test, the legend a rank-sum test.
- **Figure 4E:** 34/153 is 22%, printed as 21%.
- **Figure 5D:** the 60, 12 and 28% shares fit 67 neurons, not the stated 59.
- **Figure 7H:** the printed p fits all 21 maps, not the 10 the legend describes.

**Missing**
- **Deposited code:** it may settle some of the open detection details. The file tells the author to follow it where it does.
- **Source data tables for Figures 4 and 6:** only their legends were supplied. The Results give the counts and tests, so I did not stop. The group medians for Figure 6E to 6G are absent, so those claims have no expected values.

## End of run

16 turns, 5 minutes, $1.80 at API prices, result: success.
