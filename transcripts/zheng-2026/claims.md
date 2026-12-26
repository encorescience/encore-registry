# zheng-2026 · claims · run 51942523596

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -50; wc paper/*.txt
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
grep -n '^#' docs/protocol.md; awk '/^## Reader/{f=1} /^## /&&!/Reader/{f=0} f' docs/protocol.md; ls -la paper claims | head -60; wc paper/*.txt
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
 "file_path": "paper/10.1038-s41467-026-75826-8.txt",
 "limit": 190
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-026-75826-8.txt",
 "offset": 191
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; ls papers/datasets | grep -i zheng; cat papers/datasets/zheng-2026.yaml; grep -rl "ds008610" --include=*.y*ml --include=*.json --include=*.md . | head; git show --stat HEAD | head -30
```

```
total 1276
drwxr-xr-x  2 runner runner    4096 Dec 26 11:54 .
drwxr-xr-x 20 runner runner    4096 Dec 26 11:54 ..
-rw-r--r--  1 runner runner 1202317 Dec 26 11:54 10.1038-s41467-026-75826-8.supp-41467_2026_75826_MOESM1_ESM.pdf
-rw-r--r--  1 runner runner   90783 Dec 26 11:54 10.1038-s41467-026-75826-8.txt
zheng-2022.yaml
zheng-2024.yaml
zheng-2026.yaml
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1038/s41467-026-75826-8
title: Transcranial focused ultrasound modulates spiking, LFP, and BOLD activity in the primate thalamus
datasets:
- archive: openneuro
  id: ds008610
  relation: primary
grep: ./.mcp.json: Permission denied
./targets/openneuro.json
./papers/manifest.yaml
./papers/match/openneuro-ds008610.yaml
[... 32 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-026-75826-8.supp-41467_2026_75826_MOESM1_ESM.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import json
d=json.load(open('targets/openneuro.json'))
def f(o):
    if isinstance(o,dict):
        if 'ds008610' in str([v for v in o.values() if isinstance(v,str)]): print(json.dumps(o)[:2500]); return
        for v in o.values(): f(v)
    elif isinstance(o,list):
        for v in o: f(v)
    return
f(d)
if isinstance(d,dict) and 'ds008610' in d: print(d['ds008610'])
E
echo; curl -sS -m 40 https://api.figshare.com/v2/articles/32329938 | python3 -c "
import json,sys
d=json.load(sys.stdin);print(d.get('title'),'|',d.get('description'),[(f['name'],f['size']) for f in d.get('files',[])])"
curl -sS -m 40 https://openneuro.org/crn/graphql -H 'content-type: application/json' -d '{"query":"{dataset(id:\"ds008610\"){latestSnapshot{tag readme description{Name DatasetDOI}}}}"}'
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/fig; cd $TMPDIR/fig; for i in 1 2 3 5 6; do curl -sS -m 60 -L -o f$i.png -w "%{http_code} %{size_download} %{content_type}\n" "https://media.springernature.com/full/springer-static/image/art%3A10.1038%2Fs41467-026-75826-8/MediaObjects/41467_2026_75826_Fig${i}_HTML.png"; done; file *; cd  echo $TMPDIR
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
python3 - <<'E'
from math import comb,sqrt
from functools import lru_cache
import sys
def cdf(m,n,U):
    # counts of U via DP
    from collections import Counter
    # number of partitions fitting m x n
    dp=[[0]*(m*n+1) for _ in range(m+1)]
    dp[0][0]=1
    for v in range(1,m+n+1):
        for k in range(min(m,v),0,-1):
            for s in range(m*n,-1,-1):
                r=v-k
                if s>=r and r<=n: dp[k][s]+=dp[k-1][s-r]
    return sum(dp[m][:U+1])/comb(m+n,m)
for m,n,U in [(6,41,51),(5,41,0),(6,41,0),(4,41,27),(4,4,0)]: print(m,n,U,2*cdf(m,n,U),1-U/(m*n))
print(1-5946/(102*227),1-6101/(102*227), 102/1233,227/452)
try:
    from scipy import stats
    for d,n in [(.85,7),(.61,7),(1.18,35),(.69,35)]:
        t=d*sqrt(n); print(d,n,t,2*stats.t.sf(t,n-1))
except ImportError: print([(d,n,d*sqrt(n)) for d,n in [(.85,7),(.61,7),(1.18,35),(.69,35)]])
E
```

```
6 41 51 0.01975325336554173 0.7926829268292683
5 41 0 1.4590510040459484e-06 1.0
6 41 0 1.862618303037381e-07 1.0
4 41 27 0.025611597704620962 0.8353658536585366
4 4 0 0.02857142857142857 1.0
0.743197719616481 0.7365034119374623 0.0827250608272506 0.5022123893805309
[(0.85, 7, 2.248888614404902), (0.61, 7, 1.6139082997494003), (1.18, 35, 6.980974144057547), (0.69, 35, 4.082095050338735)]
```

**Agent calls Bash**

```bash
cat > claims/zheng-2026.yaml <<'E'
# Claims for Zheng et al. (2026), "Transcranial focused ultrasound modulates spiking, LFP, and
# BOLD activity in the primate thalamus", Nature Communications, on OPENNEURO:ds008610.
#
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub
# Actions"), 2026-12-26, protocol as stated in docs/protocol.md.
#
# Text read: the version of record as served by Europe PMC (PMC13500481, open access JATS,
# flattened), with its Results, figure legends, Discussion and Methods, and the Supplementary
# Information PDF (Figures S1 to S7, Tables S1 to S5), whose pages were also viewed. The images
# of the main figures were not available to the reader: anything shown only as a mark in a main
# figure (which 50-ms columns carry asterisks in Figure 3, the unmarked comparisons of Figure
# 6c and 6e to 6i) is named as unseen where it matters.
#
# Code: the paper links none and has no code availability statement. It says "custom-written
# codes in Matlab" with FieldTrip, Offline Sorter, NeuroExplorer and GraphPad Prism 10. The
# figshare record it cites (doi:10.6084/m9.figshare.32329938) lists source-data spreadsheets for
# Figures 1 to 6, S4 and S6 and no code. The spreadsheets were not opened.
#
# What the reader knew of the dataset: its title and the description (README) shown on its
# archive page, and, from the registry's target list, its counts of files by type. No data,
# event or metadata file was opened. The description says it holds the electrophysiology only
# (two monkeys, 32-channel recordings in VPL, 30 kHz spikes and 1 kHz LFP, FUS on VPL, FUS on
# insular cortex, tactile stimulation). It does not mention fMRI, or a no-FUS control.
#
# Data the paper used.
# fMRI: four monkeys, five sessions, 3 T, GE-EPI (TR 2 s, 1.43 x 1.43 x 2 mm), 493 volumes per
#   run; heat, heat + FUS and FUS alone, 7 epochs each, 16 s on and 30 s off. FUS on VPL: 2
#   animals, 7 runs. FUS on posterior insula: 3 animals, 35 runs. Targeted pressure 550 kPa.
#   The paper names no archive for the images.
# Electrophysiology: two monkeys, isoflurane, 32-channel linear array (100 um spacing) in the
#   hand region of the right VPL. FUS at 650 kHz, 500 ms bursts, 1 kHz PRF, 50% duty cycle, one
#   burst every 5 s, 20 to 50 trials per run, targeted pressure 1.00 to 1.05 MPa (subject 1) and
#   0.70 to 1.45 MPa (subject 2). LFP: 41 thalamus FUS runs (from 35 of 109 target locations), 15
#   no-FUS runs, 6 tactile runs, 4 insula FUS runs (3 locations). Tactile: 500 ms, on two
#   fingers D2 and D3 (Results) or one distal pad at 8 Hz (Methods).
# Spikes: 1233 units sorted under FUS, 102 responsive; 452 sorted under tactile, 227 responsive.
#
# Shared methods. Three claims carry the full method that others refer to:
#   LFP traces:  fig2e-tactile-lfp-larger
#   LFP power:   fig3-low-frequency-power-increase
#   Spikes:      fig5-responsive-unit-fractions
#
# Disagreements and inconsistencies inside the paper, for the author:
# - Figure 3 tests: the Results say two-tailed two-sample t-test, the legend two-tailed
#   Mann-Whitney. Statistical analysis says Welch's t-test for normal data, Mann-Whitney
#   otherwise. The legend's test is the main one here and the t-test is a named reading.
# - Figure 2e: the Results print p < 0.001, the legend p = 0.0198. U = 51 with 6 and 41 runs
#   gives p = 0.0198 (exact), so the legend's value is the consistent one.
# - Figure 2f: U = 0 and p = 1.46e-6 are the exact values for 5 against 41 runs, not 6 against
#   41 (1.86e-7), so one tactile run may be missing from the latency test.
# - Figure 5d and 5e: the printed superiority probabilities (0.692, 0.7068) do not follow from
#   the printed U with 102 and 227 units (0.743, 0.737).
# - Figure 1d: an effect size d_z of 0.85 over 7 runs gives a paired t of 2.25, not enough for
#   the printed p of 0.0023, so the unit of that test is not the run, and is not stated.
schema_version: 2
paper: doi:10.1038/s41467-026-75826-8
claims:
- id: fig1-tactile-bold-vpl-insula
  statement: Tactile stimulation of the hand activates both the VPL nucleus and the posterior
    insular cortex in fMRI, which defines the two ultrasound targets.
  source: Results, High precision targeting based on MR-ARFI, paragraph 1; Figure 1a
  quote: BOLD activation was detected at both the VPL and posterior insular cortex during tactile
    stimulation.
  criterion: From the fMRI under tactile stimulation (8 Hz, 30 s on and off blocks; Methods,
    Stimulation protocol), a GLM activation map as in Methods, MRI data acquisition and analysis.
    Reproduced when suprathreshold voxels (t > 2 with FDR-corrected q < 0.05, the threshold of
    the Figure 1b legend) lie in both the VPL and the posterior insula. The threshold for the
    tactile map itself is not stated. The paper names no archive for the images.
- id: fig1c-arfi-targeting
  statement: MR-ARFI confirms that the ultrasound beam reaches the VPL and the posterior insular
    cortex targets.
  source: Figure 1c and its legend; Results, High precision targeting based on MR-ARFI, paragraph 1
  quote: MR-ARFI (acoustic radiation force imaging) confirmed successful delivery of the FUS beam at
    the thalamic VPL target (top row) and posterior insular cortex target (bottom row).
  criterion: Shown in the paper by one representative case, with no test. It would be judged on
    the MR-ARFI displacement images, reproduced when the displacement focus overlaps the
    atlas-defined VPL and posterior insula for the respective target. How the focus is delimited
    is not stated. The paper names no archive for the images.
- id: fig1d-vpl-fus-bold-increase
  statement: Ultrasound on the VPL raises the BOLD signal in the VPL itself and in the posterior
    insular cortex.
  source: Figure 1d and its legend; Results, Ultrasound stimulation of the targeted thalamic nucleus
    elicits robust whole-brain fMRI BOLD activation, paragraph 1
  quote: At the FUS VPL location, comparisons between baseline and stimulus PSC yielded effect sizes
    of 0.85/0.61, p -values of 0.0023/0.0075, and 95% CIs of [0.28 0.55]/[0.15 0.55] for the VPL
    and Insula, respectively.
  statistics:
  - about: VPL, stimulation against baseline percentage signal change
    test: paired t-test
    statistic: Cohen's d_z = 0.85
    p: 0.0023
    ci:
      level: 0.95
      low: 0.28
      high: 0.55
    n: 2 animals, 7 runs
  - about: posterior insula, stimulation against baseline percentage signal change
    test: paired t-test
    statistic: Cohen's d_z = 0.61
    p: 0.0075
    ci:
      level: 0.95
      low: 0.15
      high: 0.55
    n: 2 animals, 7 runs
  criterion: Per region, the mean percentage signal change over the 16-s stimulation minus the
    baseline (6 s, 3 volumes before onset), tested with a paired t-test (Methods, MRI data
    acquisition and analysis). Reproduced when both regions increase at p < 0.05. Open is the unit
    of the test. The readings are (a) runs and (b) epochs pooled over runs; the printed effect
    size and p do not fit 7 runs. The extent of each region of interest is also not stated. The
    paper names no archive for the images.
- id: fig1d-vpl-stronger-faster-than-insula
  statement: Under ultrasound on the VPL, the BOLD increase in the VPL is larger and peaks earlier
    than that in the posterior insular cortex.
  source: Results, Ultrasound stimulation of the targeted thalamic nucleus elicits robust
    whole-brain fMRI BOLD activation, paragraph 1; Figure 1d
  quote: "BOLD signal increases in the thalamic VPL were stronger in amplitude (mean ± SEM: 0.342 ±
    0.015 for VPL and 0.26 ± 0.014 for posterior insular cortex) and reached their peak faster
    (time to peak: 6.32 ± 0.04 s) than those in the insular cortex (8.157 ± 0.039 s)"
  expected:
  - quantity: BOLD amplitude in VPL (tolerance is the printed SEM)
    value: 0.342
    tolerance: 0.015
    unit: percent signal change
  - quantity: BOLD amplitude in posterior insula (tolerance is the printed SEM)
    value: 0.26
    tolerance: 0.014
    unit: percent signal change
  - quantity: time to peak in VPL (tolerance is the printed SEM)
    value: 6.32
    tolerance: 0.04
    unit: s
  - quantity: time to peak in posterior insula (tolerance is the printed SEM)
    value: 8.157
    tolerance: 0.039
    unit: s
  criterion: Reproduced when the four values are within tolerance; partially reproduced when only
    the order holds (VPL larger and earlier). No test is reported for the difference. Open is
    where amplitude and time to peak are read. The readings are (a) the event-averaged time course
    and (b) the double-gamma function fitted to it (Figure 1 legend). The paper names no archive
    for the images.
- id: fig1e-insula-fus-bold-increase
  statement: Ultrasound on the posterior insular cortex raises the BOLD signal in both the VPL and
    the insula.
  source: Figure 1e and its legend
  quote: At the FUS insular location, effect sizes were 1.18/0.69, p -values were 0.0016/0.0047, and
    95% CIs were [0.56 0.79]/[0.19 0.56] for the VPL and Insula, respectively.
  statistics:
  - about: VPL, stimulation against baseline percentage signal change
    test: paired t-test
    statistic: Cohen's d_z = 1.18
    p: 0.0016
    ci:
      level: 0.95
      low: 0.56
      high: 0.79
    n: 3 animals, 35 runs
  - about: posterior insula, stimulation against baseline percentage signal change
    test: paired t-test
    statistic: Cohen's d_z = 0.69
    p: 0.0047
    ci:
      level: 0.95
      low: 0.19
      high: 0.56
    n: 3 animals, 35 runs
  criterion: As for fig1d-vpl-fus-bold-increase, with the same open unit of test and the same two
    readings. Reproduced when both regions increase at p < 0.05. The paper names no archive for the
    images.
- id: figs1-off-target-activation
  statement: Ultrasound on the VPL also activates 27 other brain regions, among them the insular
    cortex.
  source: Results, Ultrasound stimulation of the targeted thalamic nucleus elicits robust
    whole-brain fMRI BOLD activation, paragraph 1; Figure S1
  quote: elicited robust fMRI activation at 27 off-target brain regions, including the insular cortex
  expected:
    quantity: number of activated regions other than the VPL
    value: 27
    tolerance: 2.7
    unit: regions
  criterion: Group map of 2 monkeys and 7 runs in NMT v2 space, thresholded at t > 2 (Figure S1
    legend), counted over the 28 regions Figure S1 lists (the VPL and 27 others). Reproduced when
    the count is within tolerance and the insula is among them. How many voxels make a region
    active is not stated. The paper names no archive for the images.
- id: fig2c-tactile-lfp-onset-offset
  statement: A 500-ms tactile stimulus evokes LFP changes mainly at its onset and at its offset.
  source: Results, Ultrasound-evoked LFP signal changes in thalamic neurons, paragraph 1; Figure 2c
    and Figure 3c
  quote: evoked LFP power changes primarily at the stimulus onset (probe on) and offset (probe off)
    (Fig. 2c )
  depends_on:
  - fig3-low-frequency-power-increase
  criterion: The paper reports no test. Tactile runs, LFP power computed as in
    fig3-low-frequency-power-increase, broadband, in 50-ms steps, as percentage change from the
    baseline (500 ms before onset). Reproduced when the average over runs has a local maximum
    within 250 ms after onset and another within 250 ms after offset, each above the mean of the
    steps between 250 and 500 ms after onset. The 250 ms limit is the length of the paper's early
    response window (Figure S4) and of its spectral window; the paper sets no limit for this
    finding, so the outcome rests on that assumption.
- id: fig2d-fus-lfp-deflection
  statement: Ultrasound on the VPL evokes an LFP response with a negative deflection followed by a
    positive rebound during the 500 ms of stimulation, while the LFP stays near baseline without
    ultrasound.
  source: Results, Ultrasound-evoked LFP signal changes in thalamic neurons, paragraph 2; Figure 2d
  quote: FUS pulses elicited different LFP signal changes, with a marked increase in inward current
    amplitude (valley or negative-going deflection), followed by a rebound in outward current ...
    whereas the signal during the resting, no-FUS condition fluctuated near the baseline
  depends_on:
  - fig2e-tactile-lfp-larger
  criterion: Traces as in fig2e-tactile-lfp-larger, averaged over the 41 FUS runs and over the 15
    no-FUS runs. The paper reports no test for this panel. Two judgements the text allows are (a)
    on the group mean and SEM of Figure 2d, the FUS trace has a valley below and a later peak above
    the baseline mean, each by more than the SEM at that time, and the no-FUS trace departs less at
    both times; (b) the run-level valley-to-peak amplitude is larger under FUS than without it by a
    two-tailed Mann-Whitney test at p < 0.05, the paper's test for run-level LFP measures.
    Reproduced when both hold, partially reproduced when one does. The strongest channels are
    chosen in the no-FUS runs by the same rule as in the FUS runs.
- id: fig2e-tactile-lfp-larger
  statement: The z-scored valley-to-peak LFP amplitude is larger for tactile stimulation than for
    ultrasound on the VPL (15.33 against 10.37).
  source: Results, Ultrasound-evoked LFP signal changes in thalamic neurons, paragraph 3; Figure 2e
    and its legend
  quote: "the z-scored valley-to-peak amplitude of the tactile response (mean ± SEM: 15.33 ± 2.00) was
    significantly larger ( p < 0.001) than that of the FUS responses (10.37 ± 2.89"
  statistics:
  - about: tactile against FUS (Figure 2 legend)
    test: two-tailed Mann-Whitney test
    statistic: U = 51
    p: 0.0198
    n: 6 tactile and 41 FUS runs
  - about: tactile against FUS, as printed in the Results
    p: 0.001
    p_relation: "<"
  - about: superiority probability 0.793
    ci:
      level: 0.95
      low: 0.549
      high: 0.936
  expected:
  - quantity: z-scored valley-to-peak amplitude, tactile (tolerance is the printed SEM)
    value: 15.33
    tolerance: 2.0
    unit: z
  - quantity: z-scored valley-to-peak amplitude, FUS (tolerance is the printed SEM)
    value: 10.37
    tolerance: 2.89
    unit: z
  criterion: >-
    LFP trace method, used by every claim on LFP traces. From Methods, Electrophysiological data
    acquisition and analysis, Analysis. Raw LFP notch-filtered at 60 and 120 Hz, then band-passed
    1 to 150 Hz; trials cut from 1 s before to 1.5 s after onset; trials averaged within a run;
    valley-to-peak amplitude and latencies taken from the run average; the channels with the
    strongest LFP response in each run selected; one value per run. Test, two-tailed Mann-Whitney
    on runs (Figure 2 legend). Reproduced when tactile exceeds FUS at p < 0.05 and both means are
    within tolerance; partially reproduced when the test and direction hold and a mean does not.

    Open details and their readings. (1) Channels, number and measure of strength not stated;
    (a) the one channel with the largest valley-to-peak amplitude in the run average, (b) the
    mean over several of the strongest channels, the number being the author's stated
    assumption. (2) Z-score, not described; (a) the run average against the mean and SD over time
    of its own baseline, (b) single trials z-scored on their baseline before averaging. The
    baseline is the 500 ms before onset, which the Methods define for the power spectra. (3)
    Search window for valley and peak, not stated; the stimulation period, 0 to 500 ms, with (a)
    the peak as the maximum after the valley, as the text describes a valley followed by a
    rebound, or (b) valley and peak as the minimum and maximum of the window in either order. (4)
    The rule that kept 41 runs at 35 of 109 thalamus locations is not stated; (a) all FUS runs on
    the thalamus in the data, (b) the 41 runs of the paper if the data identify them. Filter type
    and order are not stated; FieldTrip's default (two-pass Butterworth) is a standard choice.
- id: fig2f-tactile-lfp-faster
  statement: The LFP response reaches its valley and its peak much sooner after tactile onset (about
    17 and 24 ms) than after ultrasound onset (about 144 and 341 ms).
  source: Results, Ultrasound-evoked LFP signal changes in thalamic neurons, paragraph 3; Figure 2f
    and its legend
  quote: For FUS stimulation, the latency (time-to-valley) of the primary LFP responses was 144.49 ±
    45.30 ms, and the average time-to-peak measure was 341.00 ± 99.01 ms after FUS stimulation
    onset (Fig. 2f ). In contrast, the time-to-valley and time-to-peak for tactile responses were
    much shorter-approximately 17.00 ± 2.00 and 23.80 ± 4.38 ms, respectively.
  statistics:
  - about: time to peak, tactile against FUS (Figure 2 legend)
    test: two-tailed Mann-Whitney test
    statistic: U = 0
    p: 1.46e-06
    n: 6 tactile and 41 FUS runs as stated
  - about: superiority probability 1, time to peak
    ci:
      level: 0.95
      low: 0.863
      high: 1
  - about: time to valley and time to peak, tactile against FUS (Results)
    p: 0.001
    p_relation: "<"
  expected:
  - quantity: time to valley, FUS (tolerance is the printed spread)
    value: 144.49
    tolerance: 45.3
    unit: ms
  - quantity: time to peak, FUS (tolerance is the printed spread)
    value: 341.0
    tolerance: 99.01
    unit: ms
  - quantity: time to valley, tactile (tolerance is the printed spread)
    value: 17.0
    tolerance: 2.0
    unit: ms
  - quantity: time to peak, tactile (tolerance is the printed spread)
    value: 23.8
    tolerance: 4.38
    unit: ms
  depends_on:
  - fig2e-tactile-lfp-larger
  criterion: Latencies from the run-averaged traces, with the method and the readings of
    fig2e-tactile-lfp-larger; two-tailed Mann-Whitney on runs. Reproduced when both latencies are
    shorter for tactile at p < 0.05 and the four means are within tolerance; partially reproduced
    when the tests and direction hold and a mean does not. The printed p for time to peak is the
    exact value for 5 tactile runs, so a tactile run may have been left out; that is reported and
    not used to select runs.
- id: fig3-low-frequency-power-increase
  statement: Compared with no ultrasound, ultrasound on the VPL raises LFP power in the broadband
    signal and in the delta, theta and alpha bands, and changes are mainly below 10 Hz.
  source: Results, Temporal features of ultrasound-induced LFP power spectrum in different frequency
    bands, paragraph 1; Figure 3a, 3b and 3d to 3i, top panels
  quote: FUS-induced LFP power changes occurred predominantly in the low-frequency range (<10 Hz; Fig.
    3a ) ... significant LFP power increases (red columns; * p < 0.05, ** p < 0.01; two-tailed
    two-sample t-test) were observed for broadband and all frequency bands except the high-frequency
    gamma band.
  statistics:
  - about: FUS against no-FUS, 50-ms columns marked with one asterisk
    test: two-tailed Mann-Whitney test (legend); two-tailed two-sample t-test (Results)
    p: 0.05
    p_relation: "<"
    n: 41 FUS and 15 no-FUS runs
  - about: FUS against no-FUS, 50-ms columns marked with two asterisks
    test: two-tailed Mann-Whitney test (legend); two-tailed two-sample t-test (Results)
    p: 0.01
    p_relation: "<"
    n: 41 FUS and 15 no-FUS runs
  criterion: >-
    LFP power method, used by every claim on LFP power. From Methods, Electrophysiological data
    acquisition and analysis, Analysis. LFP filtered and cut into trials as in
    fig2e-tactile-lfp-larger; spectra with FieldTrip ft_freqanalysis, Hanning window of 0.25 s, in
    50-ms steps (Figure 3 legend); for quantification, raw power divided by total power summed
    over 1 to 80 Hz, as a percentage; bands delta 1 to 4, theta 5 to 8, alpha 9 to 12, beta 13 to
    30 and gamma 31 to 80 Hz; one value per run. Test at each 50-ms step, two-tailed Mann-Whitney
    on runs (Figure 3 legend); no correction for multiple comparisons is mentioned. Reproduced
    when each of broadband, delta, theta and alpha has at least one step within 0 to 500 ms where
    FUS exceeds no-FUS at p < 0.05, and the largest mean percentage change from baseline under
    FUS lies below 10 Hz; partially reproduced when that holds for the spectral peak and one to
    three of the four signals. The paper does not say in the text how many steps are significant,
    so the number per band is reported.

    Open details and their readings. (1) The total used for normalisation; (a) the sum over 1 to
    80 Hz at the same time step, (b) the sum over 1 to 80 Hz and over all steps of the
    peri-event period. Under (a) broadband power is constant, so the broadband result can only be
    tested under (b) or on (c) the percentage change from baseline (subtract, then divide by, the
    mean of the 500 ms before onset), which the Methods give for presentation and the Results name
    as the quantity plotted. (2) Frequency grid; (a) the 4-Hz grid a 0.25-s window gives, (b)
    padding to 1 Hz so that the band limits can be met. (3) Test; the legend's Mann-Whitney is
    the main one and the two-sample t-test of the Results (Welch's, by Statistical analysis) is
    a second reading. (4) Channels and runs, as in fig2e-tactile-lfp-larger; the channels
    selected on the traces are the ones used for power. (5) Broadband limits, not stated; 1 to 80
    Hz, the range of the total. (6) Normalising before or after averaging over trials is not
    stated; averaging power over trials first follows the run-level description.
- id: fig3i-beta-gamma-limited
  statement: Ultrasound on the VPL does not raise gamma power against no ultrasound, and beta power
    differs only at the 100-ms time point.
  source: Results, Temporal features of ultrasound-induced LFP power spectrum in different frequency
    bands, paragraph 1; Figure 3h and 3i, top panels
  quote: were observed for broadband and all frequency bands except the high-frequency gamma band. A
    significant difference in the Beta band was detected only at the 100-ms time point
  statistics:
  - about: beta band, FUS against no-FUS at 100 ms
    test: two-tailed Mann-Whitney test (legend); two-tailed two-sample t-test (Results)
    p: 0.05
    p_relation: "<"
    n: 41 FUS and 15 no-FUS runs
  depends_on:
  - fig3-low-frequency-power-increase
  criterion: A claim of absence, judged on the paper's test alone, the two-tailed Mann-Whitney on
    runs at each 50-ms step at p < 0.05 without correction, with the power method of
    fig3-low-frequency-power-increase. Reproduced when no step within 0 to 500 ms has higher gamma
    power under FUS and the only significant beta step is the one at 100 ms; partially reproduced
    when one of the two holds; not reproduced when neither does. Whether "100 ms" labels the
    centre or an edge of the 50-ms column is not stated, so the column centred at 100 ms or either
    one with an edge there counts. The size of the differences is given either way.
- id: fig3-early-phase-stronger
  statement: The ultrasound-induced power increase is stronger in the first half of the stimulation
    (0 to 250 ms) than in the second half.
  source: Results, Temporal features of ultrasound-induced LFP power spectrum in different frequency
    bands, paragraph 1; Figure 3a
  quote: During the 500-ms FUS stimulation period, power increases were more pronounced during the
    early response phase (0–250 ms).
  depends_on:
  - fig3-low-frequency-power-increase
  criterion: No test is reported. With the power method of fig3-low-frequency-power-increase, the
    mean over the FUS runs in the early (0 to 250 ms) and late (250 to 500 ms) windows of Figure
    S4. Reproduced when the early mean exceeds the late one in each of delta, theta and alpha, the
    bands the Discussion names for this finding; partially reproduced when it does in one or two.
- id: figs4-window-comparison
  statement: In four time windows, ultrasound raises delta and theta power against no ultrasound in
    the early and late response windows and alpha power in the early window only, with no difference
    in beta or gamma, before stimulation or after it.
  source: Figure S4, panels a to e
  inferred: The marks of Figure S4 (three asterisks over delta and theta in windows 2 and 3 and over
    alpha in window 2, none elsewhere) are read from the supplement's figure. No sentence of the
    paper states them.
  statistics:
  - about: FUS against no-FUS, delta and theta in windows 2 and 3, alpha in window 2
    test: two-tailed Mann-Whitney test
    p: 0.001
    p_relation: "<"
    n: 41 FUS and 15 no-FUS runs
  depends_on:
  - fig3-low-frequency-power-increase
  criterion: Normalised power as in fig3-low-frequency-power-increase, averaged within baseline
    (-500 to 0 ms), early (0 to 250), late (250 to 500) and post (500 to 1000 ms) windows, as
    labelled in Figure S4; two-tailed Mann-Whitney on runs per band and window at p < 0.05, no
    correction mentioned. Reproduced when the five marked comparisons are significant with FUS
    higher and the other fifteen are not; partially reproduced when the five are and some of the
    others are too, or when three or four of the five are.
- id: fig3-tactile-fus-temporal-patterns
  statement: The time course of LFP power differs between tactile stimulation, which gives brief
    increases just after onset and offset, and ultrasound, in all frequency bands.
  source: Results, Temporal features of ultrasound-induced LFP power spectrum in different frequency
    bands, paragraph 2; Figure 3d to 3i, bottom panels
  quote: tactile stimulation (500-ms) evoked phasic power increases immediately after stimulus onset
    and offset. These temporal patterns were significantly different across all frequency bands from
    those observed with FUS-induced LFP power increases
  statistics:
  - about: FUS against tactile, 50-ms columns marked with one asterisk
    test: two-tailed Mann-Whitney test (legend); two-tailed two-sample t-test (Results)
    p: 0.05
    p_relation: "<"
    n: 41 FUS and 6 tactile runs
  - about: FUS against tactile, 50-ms columns marked with two asterisks
    test: two-tailed Mann-Whitney test (legend); two-tailed two-sample t-test (Results)
    p: 0.01
    p_relation: "<"
    n: 41 FUS and 6 tactile runs
  depends_on:
  - fig3-low-frequency-power-increase
  criterion: Power method, test and readings of fig3-low-frequency-power-increase, FUS against
    tactile runs. Reproduced when every one of delta, theta, alpha, beta and gamma has at least one
    50-ms step after onset with a difference at p < 0.05; partially reproduced for three or four
    bands. The span of steps tested is not stated in the text; the readings are (a) 0 to 500 ms
    and (b) 0 to 1000 ms, which takes in the offset response and the post window of Figure S4.
- id: fig4-channels-increase-rate
  statement: In a representative run, ultrasound raises the firing rate at nearly all of the 32
    channels.
  source: Results, Ultrasound-evoked spiking activity in thalamic neurons, paragraph 1; Figure 4b
  quote: robust increases in spiking rates, as indicated by peri-stimulus time histogram (PSTH) plots,
    were detected at nearly all electrode channels (Fig. 4b ).
  depends_on:
  - fig5-responsive-unit-fractions
  criterion: One run at a targeted pressure of 0.70 MPa, PSTHs over 30 trials, a channel counted when
    its rate during the 500 ms exceeds the 95% confidence limit (Figure 4 legend), with the unit and
    confidence-limit readings of fig5-responsive-unit-fractions. The run is not identified, and the
    text gives no count for "nearly all". Every run at 0.70 MPa is shown with its count of channels.
    Reproduced when one of them has an increase at 29 or more of 32 channels (90%, the registry's
    10% tolerance applied to all 32); partially reproduced at 17 to 28. This cut-off is an
    assumption.
- id: fig5-responsive-unit-fractions
  statement: Few sorted units respond to ultrasound on the VPL (102 of 1233, 8.27%), against half of
    the units under tactile stimulation (227 of 452, 50.2%).
  source: Methods, Electrophysiological data acquisition and analysis, Analysis, paragraph 2;
    Discussion, FUS-induced LFP activities are slower than tactile processing, paragraph 3
  quote: A total of 1233 units were sorted during FUS stimulation, and 102 units were responsive to
    FUS pulses (8.27%). A total of 452 units were sorted during tactile stimulation, and 227 units
    were tactile responsive (50.2%).
  expected:
  - quantity: units responsive to FUS
    value: 8.27
    tolerance: 0.827
    unit: percent of sorted units
  - quantity: units responsive to tactile stimulation
    value: 50.2
    tolerance: 5.02
    unit: percent of sorted units
  criterion: >-
    Spike method, used by every claim on spikes. From Methods, Electrophysiological data
    acquisition and analysis, Data acquisition and Analysis. Spike events detected online by
    amplitude threshold; units sorted in Offline Sorter with the Valley Seeking algorithm, outlier
    waveforms removed by hand; rates in 20-ms bins; a unit is responsive when its rate during the
    500-ms stimulation exceeds the upper bound of the 95% confidence interval of its baseline
    activity; the baseline for rates is the 250 ms before onset. Reproduced when both percentages
    are within tolerance; partially reproduced when only the order holds (FUS fraction below the
    tactile fraction).

    Open details and their readings. (1) Sorting parameters and the manual removal are not
    given, so the paper's sort cannot be repeated exactly; (a) the sorted unit labels stored with
    the recordings, if any, (b) a new Valley Seeking sort of the stored waveforms, a stated
    assumption. Unsorted threshold crossings per channel are not single units and are a variant
    only. (2) The rate compared with the bound; (a) the mean over the 500 ms ("mean firing rates
    exceeding 95% confidence interval", Figure 4 legend), (b) any single 20-ms bin within the
    500 ms, which a brief tactile response would need. (3) The bound; (a) the mean plus 1.96
    standard deviations of the baseline bins, (b) the mean plus 1.96 standard errors of the
    baseline bins, (c) the Poisson confidence limit of a histogram bin, the kind NeuroExplorer
    draws on its histograms. (4) Whether FUS on the insula is among the 1233 units is not
    stated; the readings are (a) thalamus runs only and (b) all FUS runs.
- id: fig5ab-sustained-vs-phasic-spiking
  statement: Spiking rises throughout the 500 ms of ultrasound, while tactile stimulation of the same
    length evokes brief spiking at onset and offset.
  source: Results, Ultrasound-evoked spiking activity in thalamic neurons, paragraph 1; Figure 5a to
    5c; Figure S6 A and C
  quote: Increased spiking activity-shown in the spike raster plots and PSTH plot of the spiking
    rate-was sustained throughout the 500-ms FUS stimulation period (Fig. 5a ). In contrast, tactile
    stimulation of the same duration elicited phasic spiking at stimulus onset and offset (Fig. 5b ).
  statistics:
  - about: FUS, stimulation period against baseline (mark in Figure S6A)
    p: 0.001
    p_relation: "<"
    n: 102 FUS-responsive units
  - about: tactile, bins after onset and after offset against baseline (marks in Figure S6C)
    p: 0.001
    p_relation: "<"
    n: 227 tactile-responsive units
  depends_on:
  - fig5-responsive-unit-fractions
  criterion: Responsive units of fig5-responsive-unit-fractions, group PSTH in 20-ms bins, each bin
    compared with baseline over units. Figure S6 marks the whole FUS period, and for tactile about
    four bins after onset and three after offset. Its legend names the two-tailed Mann-Whitney test.
    Reproduced when under FUS every fifth of the period (100 ms) has a mean rate above baseline at
    p < 0.05, and under tactile stimulation the bins of the first 100 ms and of the 100 ms after
    offset include significant increases while most bins from 100 to 500 ms have none; partially
    reproduced when one of the two holds. The 100-ms blocks are read from Figure S6C, where all
    marked bins fall within 100 ms of onset or offset. The baseline of the bin test is open; the
    readings are (a) 250 ms before onset (Methods) and (b) 500 ms before onset (Figure S6).
- id: fig5d-baseline-rate-lower
  statement: Units that respond to ultrasound have a lower baseline firing rate than units that
    respond to tactile stimulation.
  source: Results, Ultrasound-evoked spiking activity in thalamic neurons, paragraph 1; Figure 5d and
    its legend
  quote: Baseline firing rates for FUS were significantly lower than those for tactile stimulation,
    with a U-statistic of 5946, a p -value of 3.73e-8, a median difference of −0.3733
  statistics:
  - about: baseline firing rate, FUS-responsive against tactile-responsive
    test: two-tailed Mann-Whitney test
    statistic: U = 5946
    p: 3.73e-08
    n: 102 FUS-responsive and 227 tactile-responsive units
  - about: median difference -0.3733
    ci:
      level: 0.95
      low: -0.48
      high: -0.16
  - about: superiority probability 0.692
    ci:
      level: 0.95
      low: 0.63
      high: 0.751
  depends_on:
  - fig5-responsive-unit-fractions
  criterion: Mean rate over the 250 ms before onset (Methods), per responsive unit; two-tailed
    Mann-Whitney with units as independent observations. Reproduced when FUS-responsive units are
    lower at p < 0.05 and the median difference (FUS minus tactile, spikes per second) lies inside
    the printed 95% interval, -0.48 to -0.16; partially reproduced when only the test and direction
    hold. The selection of units has the readings of fig5-responsive-unit-fractions.
- id: fig5e-maximum-rate-higher
  statement: Units that respond to ultrasound reach a higher maximum firing rate during stimulation
    than units that respond to tactile stimulation.
  source: Results, Ultrasound-evoked spiking activity in thalamic neurons, paragraph 1; Figure 5e and
    its legend
  quote: Maximum firing rates for FUS were significantly greater than those for tactile stimulation,
    with a U-statistic of 6101, a p -value of 1.81e-9, a median difference of 14.07
  statistics:
  - about: maximum firing rate, FUS-responsive against tactile-responsive
    test: two-tailed Mann-Whitney test
    statistic: U = 6101
    p: 1.81e-09
    n: 102 FUS-responsive and 227 tactile-responsive units
  - about: median difference 14.07
    ci:
      level: 0.95
      low: 12.64
      high: 30
  - about: superiority probability 0.7068
    ci:
      level: 0.95
      low: 0.6454
      high: 0.7682
  depends_on:
  - fig5-responsive-unit-fractions
  criterion: Maximum of the unit's PSTH (20-ms bins) within the 500 ms of stimulation (Methods), so
    the response to tactile offset is outside it; two-tailed Mann-Whitney over units. Reproduced
    when FUS-responsive units are higher at p < 0.05 and the median difference (FUS minus tactile)
    lies inside the printed 95% interval, 12.64 to 30 spikes per second; partially reproduced when
    only the test and direction hold. The selection of units has the readings of
    fig5-responsive-unit-fractions.
- id: figs6-no-lasting-effect
  statement: Firing rates after stimulation do not differ from those before it, for ultrasound or for
    tactile stimulation.
  source: Results, Ultrasound-evoked spiking activity in thalamic neurons, paragraph 1; Figure S6 B
    and D
  quote: when comparing post-stimulus and pre-stimulus firing rates during FUS or tactile stimulation,
    no significant differences were observed (Fig. S6 )
  depends_on:
  - fig5-responsive-unit-fractions
  criterion: A claim of absence, judged on the paper's test, the two-tailed Mann-Whitney at p < 0.05
    (Figure S6 legend), over the responsive units, pre against post, separately for FUS and for
    tactile stimulation. Windows as shaded in Figure S6, 500 to 0 ms before onset against 500 to
    1000 ms (FUS) and about 600 to 1100 ms (tactile) after onset; the tactile edges are read from
    the drawing. Reproduced when neither test is significant; partially reproduced when one is; not
    reproduced when both are. A paired test is a variant. The legend says "run-level data" and also
    counts 102 and 227 units; units are the main reading because the Methods and the counts say so.
    The size of each difference is given either way.
- id: figs5-no-pulse-locking
  statement: Spikes evoked by ultrasound are not locked in time to the individual 1-kHz pulses, and
    their waveforms resemble those of tactile-evoked spikes, which argues against an artefact.
  source: Discussion, Technical considerations and limitations of the study, paragraph 2; Figure S5
  quote: FUS induced comparable spiking waveforms to tactile stimulation, with no millisecond-scale
    temporal locking to pulses (Fig. S5 ), arguing against recording artifacts.
  depends_on:
  - fig5-responsive-unit-fractions
  criterion: The paper shows this by eye, on 7 channels of one run at 1.00 MPa over five trials, with
    spikes in 0.5-ms bins against the pulse times (Figure S5b), and names no test or measure for
    locking or for likeness of waveforms. Any test is an assumption the author states. The view the
    paper gives is a histogram of spike times in 0.5-ms bins relative to pulse onset (1-ms cycle);
    reproduced when the two bins of the cycle, pulse on and pulse off, hold similar counts over the
    FUS-responsive units. If no defensible measure can be fixed, the claim is
    methods_underspecified.
- id: discussion-response-latency
  statement: LFP and spiking changes evoked by ultrasound typically start or peak no sooner than
    about 100 ms after onset.
  source: Discussion, FUS-induced LFP activities are slower than tactile processing, paragraph 2
  quote: the latency of measurable LFP or spiking changes is typically ≥100 ms.
  depends_on:
  - fig2e-tactile-lfp-larger
  - fig5-responsive-unit-fractions
  criterion: How this latency is measured is not stated, and no test is given. For the LFP it is the
    time to valley of Figure 2f, the one the Results call "the latency". For spikes the only onset
    rule the paper offers is the first 20-ms bin above the upper 95% limit of the baseline (Figure 4
    legend, with the readings of fig5-responsive-unit-fractions). "Typically" is read as the median.
    Reproduced when the median is at least 100 ms for the LFP over FUS runs and for spikes over
    FUS-responsive units; partially reproduced when it is for one of them. Figure S6A appears to
    show raised rates from the first bins, so the two may differ.
- id: fig6b-insula-fus-lfp-power
  statement: Ultrasound on the insular cortex changes the LFP recorded in the VPL, raising delta power
    in periods 2 and 3 and theta power in period 2 above baseline.
  source: Figure 6b, 6d, 6e and 6f and the Figure 6 legend; Results, Correspondence between spike, LFP,
    and fMRI in the context of the brain network, paragraph 1
  quote: For the delta band, power in periods 2 and 3 was greater than baseline, and for the theta
    band, power in period 2 was greater than baseline (all U = 0 and p = 0.0286).
  statistics:
  - about: delta in periods 2 and 3, and theta in period 2, each against baseline
    test: two-tailed Mann-Whitney test
    statistic: U = 0
    p: 0.0286
    n: 4 insula runs
  depends_on:
  - fig3-low-frequency-power-increase
  criterion: Runs with FUS on the insula, normalised power as in fig3-low-frequency-power-increase, a
    two-tailed Mann-Whitney test of the run values of each period against those of the baseline
    period. U = 0 and p = 0.0286 are the exact values for 4 against 4 runs, the smallest p that
    size can give. Reproduced when the three comparisons are significant at p < 0.05 with power
    above baseline; partially reproduced when one or two are. The periods are not defined in the
    legend; they are taken from Figure S4, where 1 is -500 to 0 ms, 2 is 0 to 250, 3 is 250 to 500
    and 4 is 500 to 1000 ms. With fewer than 4 runs in the data the test cannot reach p < 0.05.
- id: fig6c-time-to-valley-differs
  statement: The time to the LFP valley in the VPL differs between ultrasound on the insula and
    ultrasound on the thalamus.
  source: Figure 6c and the Figure 6 legend
  quote: indicates a p -value of 0.0249 (Mann–Whitney U test) for comparison between the
    time-to-valley of the insula and thalamus, with a U-statistic of 27 and a superiority probability
    of 0.8354
  statistics:
  - about: time to valley, insula against thalamus
    test: Mann-Whitney U test
    statistic: U = 27
    p: 0.0249
    n: 4 insula and 41 thalamus runs
  - about: superiority probability 0.8354
    ci:
      level: 0.95
      low: 0.6951
      high: 0.9512
  depends_on:
  - fig2e-tactile-lfp-larger
  criterion: Latencies as in fig2e-tactile-lfp-larger, with its readings; two-tailed Mann-Whitney on
    runs. Reproduced when p < 0.05 and the superiority probability of the later group is inside
    0.6951 to 0.9512; partially reproduced when only the test holds. The text does not say which
    target gives the longer latency, and the figure was not available to the reader, so the
    direction found is reported and is to be compared with Figure 6c.
- id: fig6-remote-similar-to-direct
  statement: Ultrasound on the insular cortex evokes responses in the VPL similar to those evoked by
    ultrasound on the VPL itself.
  source: Discussion, FUS neuromodulation of the brain network, paragraph 2; Figure 6c and 6e to 6i
  quote: remote FUS stimulation of the insular cortex produced thalamic responses similar to those
    evoked from direct VPL stimulation (Fig. 6 )
  depends_on:
  - fig2e-tactile-lfp-larger
  - fig3-low-frequency-power-increase
  criterion: Judged as an absence of difference on the paper's test, the two-tailed Mann-Whitney on 4
    insula against 41 thalamus runs. The Figure 6 legend reports a difference only for time to valley
    (fig6c-time-to-valley-differs), so the measures are the valley-to-peak amplitude and the time to
    peak of Figure 6c. Reproduced when neither differs at p < 0.05; partially reproduced when one
    does; not reproduced when both do. The band powers of Figure 6e to 6i are compared by the same
    test per period and reported, but not judged, because the text does not state their outcome.
    With 4 runs the test has little power, and the sizes of the differences are given.
- id: fig6j-insula-fus-spiking
  statement: Ultrasound on the insular cortex raises single-unit spiking in the VPL above baseline.
  source: Figure 6j and the Figure 6 legend; Discussion, FUS neuromodulation of the brain network,
    paragraph 2
  quote: Red asterisks (* or **) indicate bins with significantly increased firing rates relative to
    baseline. * p < 0.05 and ** p < 0.01.
  statistics:
  - about: firing rate against baseline, bins marked with one asterisk
    p: 0.05
    p_relation: "<"
  - about: firing rate against baseline, bins marked with two asterisks
    p: 0.01
    p_relation: "<"
  depends_on:
  - fig5-responsive-unit-fractions
  criterion: Units recorded in the VPL during FUS on the insula at 1.00 MPa, PSTH in 20-ms bins, each
    bin in 0 to 500 ms compared with baseline by a two-tailed Mann-Whitney test, the test the legend
    names for its comparisons; no correction is mentioned. Reproduced when bins within the 500 ms are
    significantly raised at p < 0.05 in greater number than the 5% expected by chance (more than one
    of 25); partially reproduced when the mean rate over the 500 ms is above baseline at p < 0.05
    but the bins are not. The number of units is not given (340 trials are), nor which bins are
    marked. Open are the observations; (a) responsive units, (b) all sorted units, (c) trials. The
    baseline is 250 ms before onset (Methods), with 500 ms (Figure S6) as a second reading.
- id: correspondence-spike-lfp-bold
  statement: Within the VPL, ultrasound evokes increases in BOLD, LFP power and spiking together, both
    when it is aimed at the VPL and when it is aimed at the posterior insular cortex.
  source: Results, Correspondence between spike, LFP, and fMRI in the context of the brain network,
    paragraph 1; Discussion, Spatial agreement between FUS-evoked BOLD, LFP, and spiking signals
  quote: These findings provide evidence of a direct correspondence between increases in fMRI signals
    and electrophysiological activity during the same FUS stimulation condition within the same VPL
    nucleus in each animal.
  depends_on:
  - fig1d-vpl-fus-bold-increase
  - fig1e-insula-fus-bold-increase
  - fig3-low-frequency-power-increase
  - fig5ab-sustained-vs-phasic-spiking
  - fig6b-insula-fus-lfp-power
  - fig6j-insula-fus-spiking
  criterion: The paper computes no measure of correspondence and says it intends no quantitative
    comparison between the modalities; the finding is that all three signals increase in the same
    nucleus. Reproduced when the six claims it depends on are reproduced for the VPL. It needs the
    fMRI, for which the paper names no archive; the electrophysiology alone cannot decide it.
- id: simulated-pressure-transmission
  statement: Acoustic simulations give a skull transmission of 45.7% in subject 1 and 53.8% in subject
    2, above the 39% assumed for the targeted pressures.
  source: Methods, FUS parameters and presentation paradigm for electrophysiology, paragraph 1; Tables
    S3 and S4
  quote: Our transcranial acoustic simulations (described below) at the geometric focus (unsteered) of
    the transducer showed transmission percentages of 45.7% in subject 1 and 53.8% in subject 2.
  expected:
  - quantity: transmission, subject 1
    value: 45.7
    tolerance: 4.57
    unit: percent
  - quantity: transmission, subject 2
    value: 53.8
    tolerance: 5.38
    unit: percent
  criterion: k-Wave simulation as in Methods, FUS simulations, peak pressure in a 10 x 10 x 10 mm box
    around the natural focus over the free-field pressure (1.23 of 2.69 MPa and 2.00 of 3.72 MPa,
    Tables S3 and S4). Reproduced when both values are within tolerance. It needs the subjects' CT and
    MR images and transducer registration, for which the paper names no archive.
- id: figs7-limited-heating
  statement: Simulated heating at the highest power used is 2.46 and 2.36 degrees C in the skull of the
    two subjects and below 2 degrees C in the brain.
  source: Methods, FUS simulations, paragraph 2; Figure S7
  quote: With subject 1, we measured an estimated 2.46 °C rise in the skull during the 150-s block with
    2.69 MPa free-field pressure. For subject 2 ... induced an estimated 2.36 °C rise in temperature
    in the skull. Maximum temperature increases in the brain remain below 2 °C for both subjects.
  expected:
  - quantity: maximum temperature rise in the skull, subject 1
    value: 2.46
    tolerance: 0.246
    unit: degrees C
  - quantity: maximum temperature rise in the skull, subject 2
    value: 2.36
    tolerance: 0.236
    unit: degrees C
  criterion: kWaveDiffusion simulation over the 150-s block with the parameters of Table S5. Reproduced
    when both skull values are within tolerance and the brain maximum stays below 2 degrees C in
    both subjects. It needs the CT images, for which the paper names no archive.
E
python tools/claims_check.py claims/zheng-2026.yaml paper/10.1038-s41467-026-75826-8.txt
python - <<'E'
import yaml
c=yaml.safe_load(open('claims/zheng-2026.yaml'))['claims'];ids={x['id'] for x in c}
print(len(c),*[(k,sum(k in x for x in c)) for k in('quote','inferred','statistics','expected','criterion')],[d for x in c for d in x.get('depends_on',[]) if d not in ids])
E
grep -niE '—|–|\brather\b' claims/zheng-2026.yaml; rm -rf $TMPDIR/fig; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
p='claims/zheng-2026.yaml';s=open(p).read()
for a,b in [("much shorter-approximately 17.00","much shorter ... 17.00"),
("Increased spiking activity-shown in the spike raster plots and PSTH plot of the spiking\n    rate-was sustained","Increased spiking activity ... was sustained"),
("LFP and spiking changes evoked by ultrasound typically start or peak no sooner than\n    about 100 ms after onset.","The latency of the LFP and spiking changes evoked by ultrasound is typically 100 ms or\n    more.")]:
    assert s.count(a)==1,a; s=s.replace(a,b)
open(p,'w').write(s)
E
python tools/claims_check.py claims/zheng-2026.yaml paper/10.1038-s41467-026-75826-8.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/zheng-2026.yaml` with 30 claims. The quote checker reports 0 problems, and nothing was committed.

**Text read**
- I read the version of record from Europe PMC (PMC13500481), including Methods and legends, and the Supplementary Information PDF (Figs S1 to S7, Tables S1 to S5).
- The paper links no code. The figshare record it cites lists only source-data spreadsheets, which I did not open.
- For the dataset, I read the title and the README on its archive page. The registry's target list also showed me file counts by type. No data, event or metadata file was opened.

**Counts:** 29 claims have quotes and 1 is inferred (Fig S4, whose significance marks no sentence states). 14 have statistics, 7 have expected values, and all 30 have criteria.

**Details the paper leaves open, with the readings named**

| Detail | Readings |
|---|---|
| "Strongest" LFP channels | single best channel; mean of several |
| Z-score | run average on its baseline; single trials before averaging |
| Valley and peak search, 0 to 500 ms | peak after the valley; minimum and maximum in either order |
| Which 41 runs were kept | all thalamus runs; the paper's 41 if identifiable |
| Power normalisation | total at each time step; total over the whole period; percentage change from baseline |
| Frequency grid | 4 Hz; padded to 1 Hz |
| Fig 3 test | Mann-Whitney (legend, main reading); t-test (Results) |
| Fig 3 FUS against tactile, time span tested | 0 to 500 ms; 0 to 1000 ms |
| Spike sorting | stored unit labels; new Valley Seeking sort |
| Rate compared for a responsive unit | mean over 500 ms; any 20-ms bin |
| 95% bound for a responsive unit | SD; SEM; Poisson |
| Units counted among the 1233 | thalamus runs only; all FUS runs |
| Baseline for spike bin tests | 250 ms; 500 ms |
| Observations in Fig 6j | responsive units; all units; trials |
| BOLD test unit | runs; epochs |
| BOLD amplitude and time to peak | averaged time course; fitted curve |

Five criteria rest on a cut-off or measure the paper does not give, and each says so:
- tactile onset and offset windows
- "nearly all" channels
- pulse locking
- the 100 ms latency
- the 100-ms blocks for sustained against phasic spiking

**Inconsistencies in the paper, recorded in the file**
- **Fig 2e:** the Results print p < 0.001 and the legend p = 0.0198. The legend's value fits the printed U.
- **Fig 2f:** the printed p is exact for 5 tactile runs, not the 6 stated.
- **Fig 5d and 5e:** the superiority probabilities do not follow from the printed U values and unit counts.
- **Fig 1d:** the printed p does not fit an n of 7 runs.

**Missing**
- **Main-figure images:** no PDF was supplied and the publisher's site returned 503. I could not see which bins are marked in Figs 3 and 6j, or which target has the longer time to valley in Fig 6c. A second reader with the figures should check these.
- **Archive for the images:** the paper names none for the fMRI, MR-ARFI or CT data. The README describes electrophysiology only, so the fMRI, targeting, simulation and cross-modality claims probably cannot be tested on this dataset.
- **No-FUS control runs:** the README does not mention them, and five claims compare against them.

## End of run

14 turns, 4 minutes, $1.54 at API prices, result: success.
