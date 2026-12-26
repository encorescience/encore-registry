# goard-2016 · claims · run 51889533108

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
Exit code 1
bwrap: Can't find source path .git/config.worktree.lock: No such file or directory
```

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md; awk '/^#+ .*Reader/{p=1;print;next} /^## /{p=0} p' docs/protocol.md
```

**Agent calls Read**

```json
{
 "file_path": "claims/fouke-2025.yaml"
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
[... 156 more lines not kept]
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
cat tools/claims_check.py; ls -la paper; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 60000 paper/*.txt | awk '{print NR": "$0}' > $TMPDIR/a; head -c 24000 $TMPDIR/a
```

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; ls papers papers/datasets | head -40; ls papers/datasets | grep -i goard; cat papers/datasets/goard*
```

Result: not kept, because it reads the paper's text.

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
[... 382 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os,glob
L=open(glob.glob('paper/*.txt')[0]).read().split('\n')
out=[];seen=''
for i,l in enumerate(L,1):
    if len(l)<3 or i<43: seen+=l+'\n';continue
    if l.strip('# ')in seen and not l.startswith('##') : continue
    if l.startswith('## Ref'): out.append(f'{i} STOP');break
    seen+=l+'\n'; out.append(f'{i}: {l}')
t='\n'.join(out);d=os.environ['TMPDIR']
print(len(t))
for k in range(0,len(t),28000): open(f'{d}/p{k//28000}','w').write(t[k:k+28000])
E
cat $TMPDIR/p0
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat $TMPDIR/p1
```

**Agent calls Bash**

```bash
cat $TMPDIR/p2
```

```
Pearson correlation between hit and false alarm trials, V1: 0.23 ± 0.03, PPC: 0.47 ± 0.01, fMC: 0.46 ± 0.02). 10.7554/eLife.13764.017 Figure 6. Error responses and population coding of task variables. ( A ) Responses of all target-preferring neurons (6-s delay trials only) in all three regions (V1: top, blue; PPC: middle, green; fMC: bottom, red) to correct target trials (Hit, middle), error trials with the same stimulus but different response (Miss, left), and error trials with the same response but different stimulus (False alarm, right). Color bars indicate normalized ΔF/F (0 to 1). ( B ) Ideal observer performance (area under the receiver operator characteristic, auROC) in estimating the stimulus identity (target, non-target) based only on the neural activity of significantly enhanced neurons in V1 (left), PPC (middle), and fMC (right), including randomly sampled correct and error trials). Line shading indicates neuron population size used for the decoding (dark to light blue: n = 1 to 100 neurons; see legend). ( C ) Ideal observer performance in estimating the behavioral choice (lick, no-lick) based only on the neural activity of significantly enhanced neurons in V1 (left), PPC (middle), and fMC (right), including randomly sampled correct and error trials). Line shading indicates neuron population size used for the decoding (dark to light red: n = 1 to 100 neurons). ( D ) Re-plot of stimulus identity and behavioral choice decoding performance for n = 100 neurons, with line boundaries indicating mean ± bootstrap-estimated S.E.M. Dotted lines indicate upper 95% confidence interval for 1000 permutations with shuffled labels. DOI: http://dx.doi.org/10.7554/eLife.13764.017
201: ## Error responses and population coding of task variables.
207: To quantify the encoding of task variables as a function of time in each region, we used an ideal observer analysis to determine how well we could decode the stimulus identity independent of the behavioral choice ( Figure 6B ) a
[... 22 more lines not kept]
```

```
ole they may play in task performance. One possibility is that suppression of spontaneously active neurons may reduce any ongoing task-irrelevant activity, and thereby improve the readout of task-relevant population activity by higher-order neurons.
295: Third, we found that despite the heterogeneity observed in the single-unit activity, when the populations of neurons within each region are analyzed as a whole, they exhibit distinct coding dynamics of task-relevant variables ( Figure 6 , Figure 7 ). Specifically, the V1 population predominantly encodes the stimulus identity, particularly early in the trial. Similar to previous research in non-human primates ( Park et al., 2014 ) and rodents ( Raposo et al., 2014 ), we find multiplexed encoding of stimulus identity and behavioral choice in PPC. However, we find that the dynamics of the stimulus identity and behavioral choice encoding in PPC are distinct, with choice encoding lagging slightly, and lasting throughout the delay period. The fMC predominantly encodes behavioral choice, beginning early in the trial and lasting throughout the delay period until after the motor response is made, in accord with choice-related activity observed in premotor regions in earlier rodent ( Erlich et al., 2011 ; Guo et al., 2013 , Li et al., 2015 ) and non-human primate studies ( Hernandez et al., 2010 ).
297: Fourth, we find that PPC is necessary for performance during the stimulus epoch of the task ( Figure 9 ), in contrast to several recent pharmacological and optogenetic perturbation studies in rodents ( Guo et al., 2013 ; Erlich et al., 2015 ), which found that inactivation of PPC had no effect on behavioral performance in sensorimotor decision tasks. Why does PPC appear to play a critical role in some tasks but not in others? One possibility is that PPC plays a greater role for some sensory modalities than others during sensorimotor decision tasks, perhaps due to differences in anatomy (e.g., S1 directly projects to motor regi
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/p3 $TMPDIR/p4; ls $TMPDIR
```

```
onality reduction ( Figure 7 ) was performed as previously described ( Mante et al., 2013 ). Briefly, we first used principal components analysis to obtain a ‘de-noised’ estimate of the most prominent response patterns in the population. We then used linear regression to define de-mixed task-related axes of stimulus (y-axis) and choice (x-axis) from the principal components. Average population responses in the two-dimensional state space were plotted for hit and CR trials as a function of time throughout the trial. To reduce noise from experiments with very few error trials, only experiments that had at least three error trials of each type (miss, false alarm) were included in the analysis. To quantify population coding along the stimulus and choice dimensions ( Figure 7D ), we simply subtracted the CR trajectory from the hit trajectory along the stimulus (blue) and choice (red) axes. Chance difference levels were determined by calculating the 95% confidence interval for 1000 permutations with shuffled trial labels.
357: ## Electrophysiology methods
359: For in vivo anesthetized electrophysiology experiments ( Figure 8A,B ), we used procedures similar to those previously described ( Wilson et al., 2012 ). Briefly, transgenic VGAT-ChR2-EYFP mice (n = 2) were anesthetized with isoflurane (1.5%), with body temperature maintained at 37.5°C with a heating blanket. A metal head plate was attached to the skull using superglue and dental acrylic, and a 1 mm craniotomy was performed over V1. The dosage of anesthesia was then lowered (1%) before beginning electrophysiology.
361: Recordings were made using custom software written in Matlab (Mathworks) controlling a MultiClamp 700B Amplifier (Axon) that measured differences between a glass pipette electrode inserted into the brain at 27º and an Ag/AgCl ground pellet electrode positioned in the same solution as the brain. Borosilicate pipettes (outer diameter = 1.5 mm, inner diameter = 1.17 mm) were pulled using a Sutter P-2000 
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
curl -sS -m 40 'https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.km140' | python3 -c "
import json,sys
d=json.load(sys.stdin)
for k in('title','abstract','methods','usageNotes','keywords'):print(k,':',d.get(k))"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
grep -n -i 'code\b\|github\|osf' paper/*.txt | cut -c1-150 | head; ls papers/match | grep -i km140; git log --stat -1 | head -20; ls claims | tail -5; pip list 2>/dev/null | grep -i -E "yaml|jsonschema"
```

Result: not kept, because it reads the paper's text.

**Agent**

The full text is complete: main text, Methods, and all figure and supplement legends. It links no analysis code and comes with no PDF. I'm writing the claims now.

**Agent calls Bash**

```bash
cat > claims/goard-2016.yaml <<'E'
# Claims for Goard, Pho, Woodson & Sur (2016), eLife 5:e13764, doi:10.7554/eLife.13764.
#
# Text read: the version of record, full text from PubMed Central (PMC4974053, JATS XML flattened,
# stored 2026-12-20), with its Results, all figure legends, Methods, and the figure supplements,
# whose legends are in the same text. The paper has no other supplement. No PDF was supplied, so
# no figure image was seen: a value shown only in a plot (the class shares of Figure 3C beyond
# those the text gives, the bars of Figure 4D and 4E, the d-prime by delay of Figure 1C) is not
# recorded here.
#
# Code: the paper names no code repository. All analysis was in MATLAB (Methods, Image analysis).
# The Methods and legends are therefore the only source of method, and no code variant is named.
#
# Dataset: DRYAD:km140 (doi:10.5061/dryad.km140). Its archive title and abstract repeat the
# paper's; its usage note describes calcium imaging data from V1, PPC and fMC during the visual
# delayed response task. That note, returned with the description, also gave the name of the one
# deposited file (Goard_DFF_data.zip). No file list was opened and no data were seen. The
# description names no photoinhibition, video, electrophysiology or histology data.
#
# The data the paper used, as the paper reports them:
# - Imaging. Head-fixed wild-type male mice (8 mice pooled in Figure 5A), GCaMP6s in layer 2/3 of
#   V1 (5 mice), PPC (6) and fMC (4); some mice had more than one region. 26 imaging sessions of
#   10 min, four planes 20 or 25 um apart at a stack rate of 5 Hz (0.2 s per sample); 9,150 active
#   neurons. dF/F both uncorrected and neuropil corrected (F_soma - 0.7 x F_neuropil), F0 the mode
#   of the raw fluorescence density.
# - Task. Go/no-go, 2 s drifting grating (target 0 degrees, non-target 90 degrees), delay of 0, 3
#   or 6 s, spout in reach for 1.5 s. Trials are hit, miss, correct reject (CR) or false alarm (FA).
#   Epochs from stimulus onset at 0 s: stimulus 0 to 2 s, delay 2 to 2, 5 or 8 s, response the
#   next 1.5 s. Baseline is the 1 s before stimulus onset.
# - Behaviour. 80 sessions from 8 mice (Figure 1C). Sessions with d' of 1 or less, or hit rate
#   minus false alarm rate of 30% or less, were discarded (Methods, Behavior).
# - Photoinhibition. VGAT-ChR2-EYFP mice, bilateral windows over V1, PPC or fMC (4 mice each),
#   delays of 0, 2 or 4 s, laser on half of the 4 s delay trials, in one epoch.
# - Also video of 3 mice, silicon probe recordings in V1 of 2 mice, cell-attached recordings of 10
#   neurons in 2 mice, and c-Fos and Arc histology.
#
# Inconsistencies in the paper that bear on the criteria:
# - The Figure 4 legend says a Wilcoxon signed-rank test was used for all its tests; the Results
#   give a rank-sum test for Figure 4C. Enhanced and suppressed neurons are separate groups, which
#   a signed-rank test cannot compare, so the rank-sum test is used.
# - The Results say V1 neurons preferred go and no-go trials "in roughly equal numbers"; the
#   Discussion gives 65.3% target-preferring and calls it a moderate bias.
# - The Results say all three regions hold "almost all" response types, the Discussion all types.
#
# Tolerances: the paper's own spread (its s.e.m., or its printed +/-) when it gives one, otherwise
# 10% of the value. Bounds of time intervals have at least one imaging sample (0.2 s), as a
# reported bound cannot be finer than the 5 Hz sampling.
#
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub
# Actions"), 2026-12-26, protocol as stated in docs/protocol.md.
schema_version: 2
paper: doi:10.7554/elife.13764
claims:
- id: fig1c-performance-above-chance
  statement: >-
    Trained mice discriminate the target from the non-target well above chance at all three delay
    durations (0, 3 and 6 s), with performance decreasing slightly as the delay grows.
  source: Results, Calcium imaging during a memory-guided sensorimotor decision task, paragraph 1; Figure 1C
  quote: >-
    Performance decreased slightly with longer delays, but was well above chance for all delay
    durations
  statistics:
  - about: d-prime against chance, 0 s delay
    test: t-test
    p: 1.0e-9
    p_relation: "<"
    n: 8 mice across 80 sessions
  - about: d-prime against chance, 3 s delay
    test: t-test
    p: 1.0e-9
    p_relation: "<"
    n: 8 mice across 80 sessions
  - about: d-prime against chance, 6 s delay
    test: t-test
    p: 1.0e-9
    p_relation: "<"
    n: 8 mice across 80 sessions
  criterion: >-
    Per session and delay, d-prime from the hit rate and the false alarm rate (Results, paragraph
    1), over sessions passing the performance criterion (d' > 1 and hit rate minus false alarm
    rate > 30%; Methods, Behavior). A two-sided t-test (Methods, General statistics) of the
    session values against 0, the d-prime of chance, for each delay. Reproduced when d-prime is
    above 0 at p < 10^-9 for all three delays and mean d-prime falls from 0 to 3 to 6 s;
    partially reproduced when all are above 0 at p < 0.05 but the p bound or the fall is not met.
    Open in the paper is the treatment of rates of 0 or 1, for which d-prime is infinite. The
    readings are (a) such session and delay values are left out, (b) rates are moved half a trial
    from 0 or 1, a standard correction. The unit of the test is read as the session, from "n = 8
    mice across 80 sessions".
- id: fig1s1-no-delay-movement
  statement: >-
    Video shows no more hit-specific movement or postural change in the delay epoch than before
    the stimulus, while both epochs differ from the response epoch.
  source: Figure 1 figure supplement 1C, legend; Results, Calcium imaging during a memory-guided sensorimotor decision task, paragraph 1
  quote: >-
    The average pixel-wise difference during the Delay epoch was not significantly different from
    the Pre epoch, (p = 0.39), but both Pre and Delay were significantly different from the
    Response epoch (p = 0.005 and p = 0.009, respectively
  statistics:
  - about: delay against pre-stimulus epoch
    test: t-test
    p: 0.39
    n: 5 sessions, 3040 frames from 41 trials across 3 mice
  - about: pre-stimulus against response epoch
    test: t-test
    p: 0.005
    n: 5 sessions, 3040 frames from 41 trials across 3 mice
  - about: delay against response epoch
    test: t-test
    p: 0.009
    n: 5 sessions, 3040 frames from 41 trials across 3 mice
  criterion: >-
    Needs the video frames. Per session and epoch, the absolute difference of the hit and CR
    difference maps, each taken against a CR template that leaves out the current frame, averaged
    over pixels (Methods, Behavior). Two-sided t-tests over sessions at p < 0.05. Reproduced when
    delay and pre-stimulus do not differ and each differs from response. The paper does not say
    whether the t-tests are paired. The readings are (a) paired by session and (b) unpaired.
- id: fig1s2-v1-orientation-tuning
  statement: >-
    Most active V1 neurons imaged with volume scanning are orientation selective, responding to a
    preferred orientation in both drift directions and not to the orthogonal one.
  source: Figure 1 figure supplement 2B and 2C, legend
  quote: >-
    Note that most neurons respond both to a preferred orientation and direction and to the
    opposite direction, but not the orthogonal orientation. ... Histogram of OSI showing the
    majority of active V1 neurons exhibit orientation selectivity.
  criterion: >-
    Needs the responses of V1 neurons to gratings in 30 degree steps (4 s on, 4 s off, 6
    repeats), which are not the task recordings. OSI = (Rpref - Rorth)/(Rpref + Rorth) from
    integrated responses, as in the legend. The paper gives no OSI threshold for "selective".
    The readings are (a) OSI > 0.33, the response at the preferred orientation being at least
    twice the orthogonal one, and (b) OSI > 0.5, both common conventions and not the paper's.
    Reproduced when more than half of the active neurons pass.
- id: fig1s3-weak-interneuron-signals
  statement: >-
    With volume scanning, calcium signals of PV+ and SOM+ interneurons are considerably smaller
    than those of putative excitatory neurons.
  source: Results, Calcium imaging during a memory-guided sensorimotor decision task, paragraph 4; Figure 1 figure supplement 3
  quote: >-
    interneuron calcium signals measured with volume scanning were considerably smaller than
    tdTomato-negative (putatively excitatory) neurons
  criterion: >-
    Needs imaging from PV-Cre and SOM-Cre mice crossed with floxed tdTomato. Event rate during
    5 min of random gratings, events being sustained transients more than 2 standard deviations
    above baseline (legend, panel D). Reproduced when the median event rate is lower in PV+ and
    in SOM+ neurons than in tdTomato-negative neurons. The paper reports no test and does not
    say how long a transient must last to be sustained.
- id: fig1-active-neurons
  statement: >-
    Volume imaging yielded 9,150 active neurons over 26 sessions (352 per session), of which
    2,695 were in V1, 3,552 in PPC and 2,903 in fMC.
  source: Results, Calcium imaging during a memory-guided sensorimotor decision task, paragraph 4
  quote: >-
    (26 sessions, active neurons per session: 352 ± 40, mean ± s.e.m.). A total of 9,150 active
    neurons were imaged in regions V1 ( n = 2,695 neurons), PPC ( n = 3,552), and fMC ( n = 2,903)
  expected:
  - quantity: imaging sessions
    value: 26
    tolerance: 2.6
  - quantity: active neurons per session, mean
    value: 352
    tolerance: 40
  - quantity: active neurons, all regions
    value: 9150
    tolerance: 915
  - quantity: active neurons, V1
    value: 2695
    tolerance: 269.5
  - quantity: active neurons, PPC
    value: 3552
    tolerance: 355.2
  - quantity: active neurons, fMC
    value: 2903
    tolerance: 290.3
  criterion: >-
    Counts of neurons as segmented by the authors, after removal of redundant neurons (dF/F
    correlation > 0.5 and distance < 12.5 um in the XY plane; Methods, 2-Photon imaging). The
    paper does not say whether a recording of V1 and PPC in one window counts as one session or
    two, so both counts are readings.
- id: fig1-responsive-neurons
  statement: >-
    About a third of active neurons (3,049 of 9,150, 33.3%) have trial-locked responses that
    differ significantly from baseline, 1,169 in V1, 1,287 in PPC and 593 in fMC.
  source: >-
    Results, Calcium imaging during a memory-guided sensorimotor decision task, paragraph 4;
    counts per region from the Figure 3C legend
  quote: >-
    of which 3,049 (33.3%) exhibited trial-locked responses significantly different from baseline
    ... Proportion of neurons in V1 ( n = 1169), PPC ( n = 1287) and fMC ( n = 593) of each
    response class
  depends_on:
  - fig1-active-neurons
  expected:
  - quantity: significantly responsive neurons, all regions
    value: 3049
    tolerance: 304.9
  - quantity: responsive share of active neurons
    value: 33.3
    tolerance: 3.33
    unit: "%"
  - quantity: responsive neurons, V1
    value: 1169
    tolerance: 116.9
  - quantity: responsive neurons, PPC
    value: 1287
    tolerance: 128.7
  - quantity: responsive neurons, fMC
    value: 593
    tolerance: 59.3
  criterion: >-
    Selection from Methods, Analysis of task-driven responses. Each 5 Hz sample of hit trials and
    of CR trials, per delay, is compared with baseline by a two-sided Wilcoxon signed-rank test
    at p < 0.05. A neuron is responsive when at least 10 samples are significant in the same
    direction for at least 2 of the 3 delays, for hit or for CR trials, in both the uncorrected
    and the corrected dF/F. Positive is enhanced, negative is suppressed. The corrected dF/F is
    used in all later analyses. Baseline is the 1 s before stimulus onset, the window the same
    section gives for normalization. Open in the paper, with the readings its text allows:
    (1) the pairing, being (a) each trial's sample against that trial's mean baseline, or (b)
    each trial's sample against the mean baseline over trials; (2) the 10 samples, being (a) any
    10, as written, or (b) 10 consecutive, as the argument from slow decay "over 10 or more
    samples" suggests; (3) the samples tested, being (a) stimulus onset to the end of the
    response epoch, or (b) stimulus onset to the end of the recorded trial; (4) a neuron passing
    in both directions, being (a) given the direction with more significant samples, or (b)
    counted as enhanced. Reproduced when the total, the share and the three regional counts are
    within tolerance under one combination of readings; partially reproduced when the total and
    share are and a region is not. The reading that best matches these counts is not to be
    chosen by the outcome of any later claim.
- id: fig3-suppressed-share
  statement: >-
    A sizable fraction of responsive neurons is suppressed during the task (975 of 3,049,
    32.0%), much more often in V1 (53%) and fMC (39%) than in PPC (9%).
  source: >-
    Results, Suppressed neurons exhibit non-selective responses, paragraph 1; shares per region in
    Results, Single neurons exhibit heterogeneous trial-evoked responses, paragraphs 1 to 3
  quote: neurons exhibiting suppressed activity (975/3049 neurons, 32.0%
  depends_on:
  - fig1-responsive-neurons
  expected:
  - quantity: suppressed share of responsive neurons, all regions
    value: 32.0
    tolerance: 3.2
    unit: "%"
  - quantity: suppressed share of responsive neurons, V1
    value: 53
    tolerance: 5.3
    unit: "%"
  - quantity: suppressed share of responsive neurons, PPC
    value: 9
    tolerance: 0.9
    unit: "%"
  - quantity: suppressed share of responsive neurons, fMC
    value: 39
    tolerance: 3.9
    unit: "%"
  criterion: >-
    Suppressed neurons are those significant in the negative direction in fig1-responsive-neurons,
    under the same readings. The denominator is all responsive neurons of the region, as the
    legends' counts imply (624 suppressed of 1169 in V1, 120 of 1287 in PPC, 231 of 593 in fMC;
    Figure 3C and Figure 5 figure supplement 1). Reproduced when all four shares are within
    tolerance; partially reproduced when the overall share is and PPC has the lowest share.
- id: fig2s1-suppressed-units-ephys
  statement: >-
    Single-unit recordings in V1 during behavior confirm suppressed responses, in 10 of 21 units.
  source: Results, Single neurons exhibit heterogeneous trial-evoked responses, paragraph 1; Figure 2 figure supplement 1
  quote: >-
    we carried out single-unit electrophysiological recordings in two mice using silicon probes in
    V1 during behavior and found a sizable fraction of neurons with suppressed responses during
    behavior (10/21 single units
  expected:
  - quantity: suppressed units of 21
    value: 10
    tolerance: 1
  criterion: >-
    Needs the V1 silicon probe recordings. The paper does not say how a unit was judged
    suppressed. The one reading its text supports is the imaging test of Methods, Analysis of
    task-driven responses, applied to firing rates, and the bin for the rates is open.
- id: fig3a-six-response-types
  statement: >-
    Hierarchical clustering of responsive neurons gives six response types, four enhanced (Stim
    only, Resp only, Stim+Resp, Delay) and two suppressed (Supp. Delay early, Supp. Delay late).
  source: Results, Single neurons exhibit heterogeneous trial-evoked responses, paragraph 4; Figure 3A and 3B
  quote: >-
    Hierarchical clustering revealed six distinct response types, four of them exhibiting enhanced
    activity and two exhibiting suppressed activity
  depends_on:
  - fig1-responsive-neurons
  expected:
  - quantity: variance explained by the first 20 principal components
    value: 98
    tolerance: 9.8
    unit: "%"
  criterion: >-
    From Methods, Analysis of task-driven responses, paragraph 2. Responsive neurons of all
    regions are pooled; each neuron's trial-averaged response to its preferred trial type
    (correct trials only; Figure 3A legend) is normalized (baseline subtracted, divided by the
    maximum for enhanced or the minimum for suppressed neurons); the first 20 principal
    components are clustered by Ward's method with Euclidean distance and cut at six clusters.
    Each neuron is then reassigned once to the cluster whose mean response it correlates with
    most (Pearson). Normalizing a suppressed neuron by its minimum would make it positive, so
    its sign is kept negative, as Figure 3 separates the two groups. The paper set K = 6 by
    inspection (average traces overlap for K > 6), so K is given and is not tested. Open are (1)
    the input, being (a) the three delays joined end to end, as the averages of Figure 3B cover
    all delays, or (b) the 6 s delay alone, as in Figure 3A; (2) the rule that names a cluster,
    being (a) inspection of its average traces, as the paper did, or (b) the epochs in which its
    average exceeds 1 standard deviation of baseline, the threshold the Methods use for latency;
    and the measure of preference, with the readings given in fig5b-go-preference. Reproduced
    when the six clusters are four of enhanced and two of suppressed average response and the
    enhanced ones show the four named patterns (stimulus epoch only, response epoch only, both,
    and sustained through the delay); partially reproduced when the four and two split holds and
    a pattern is missing.
- id: fig3c-v1-stim-only
  statement: >-
    Most enhanced V1 neurons (63%) respond during the stimulus epoch only, and 37% are active in
    other task epochs.
  source: Results, Single neurons exhibit heterogeneous trial-evoked responses, paragraph 1; Figure 3C
  quote: >-
    The majority (63%, ... of V1 neurons with increased task-evoked activity exhibited robust and
    reliable responses during the stimulus epoch but not during other epochs of the task ...
    there was also a sizable fraction (37%) of neurons that exhibited activity during the other
    task epochs
  depends_on:
  - fig3a-six-response-types
  expected:
  - quantity: Stim only share of enhanced V1 neurons
    value: 63
    tolerance: 6.3
    unit: "%"
  - quantity: share of enhanced V1 neurons in the other enhanced classes
    value: 37
    tolerance: 3.7
    unit: "%"
  criterion: >-
    Shares from the classes of fig3a-six-response-types after reassignment, which the Methods say
    was done for Figure 3C. The denominator is enhanced V1 neurons ("neurons with increased
    task-evoked activity"), read as (a) neurons in the four enhanced classes or (b) neurons of
    positive significant response. Reproduced when both shares are within tolerance under one
    reading; partially reproduced when Stim only holds more than half and is out of tolerance.
- id: fig3c-ppc-heterogeneous
  statement: >-
    In PPC, 48% of enhanced neurons are active in both the stimulus and the response epoch, and
    11% show delay-dependent enhanced activity.
  source: Results, Single neurons exhibit heterogeneous trial-evoked responses, paragraph 2; Figure 3C
  quote: >-
    a large number (48% of enhanced neurons) of neurons exhibiting activity during both stimulus
    and response epochs ... as well as some neurons (11% of enhanced neurons) exhibiting
    delay-dependent enhanced activity
  depends_on:
  - fig3a-six-response-types
  expected:
  - quantity: Stim+Resp share of enhanced PPC neurons
    value: 48
    tolerance: 4.8
    unit: "%"
  - quantity: Delay share of enhanced PPC neurons
    value: 11
    tolerance: 1.1
    unit: "%"
  criterion: >-
    Shares as in fig3c-v1-stim-only, with the same two readings of the denominator. Reproduced
    when both shares are within tolerance under one reading; partially reproduced when one is.
- id: fig3c-fmc-response-and-delay
  statement: >-
    In fMC, a plurality of enhanced neurons (47%) respond only during the response epoch, and 33%
    also respond in a sustained manner through the delay.
  source: Results, Single neurons exhibit heterogeneous trial-evoked responses, paragraph 3; Figure 3C
  quote: >-
    a plurality (47% of enhanced neurons) of neurons responded solely during the response epoch
    ... a substantial fraction (33% of enhanced neurons) of neurons responded not only during the
    response epoch, but also in a sustained manner throughout the delay period
  depends_on:
  - fig3a-six-response-types
  expected:
  - quantity: Resp only share of enhanced fMC neurons
    value: 47
    tolerance: 4.7
    unit: "%"
  - quantity: Delay share of enhanced fMC neurons
    value: 33
    tolerance: 3.3
    unit: "%"
  criterion: >-
    Shares as in fig3c-v1-stim-only, with the same two readings of the denominator; the 33% is
    read as the Delay class. Reproduced when both shares are within tolerance under one reading
    and Resp only is the largest enhanced class; partially reproduced when Resp only is the
    largest and a share is out of tolerance.
- id: fig3c-regional-differences
  statement: >-
    Response types differ between regions, V1 having many Stim only and Supp. Delay early
    neurons and fMC more Delay, Resp only and Supp. Delay late neurons, yet each region holds
    almost all types.
  source: Results, Single neurons exhibit heterogeneous trial-evoked responses, paragraph 4; Figure 3C
  quote: >-
    There were clear differences in both enhanced and suppressed response types between regions,
    such as V1 containing a large number of ‘ Stim only ’ and ‘Supp. Delay early ’ neurons, while
    fMC had greater numbers of ‘ Delay ’, ‘ Resp only ’, and ‘ Supp. Delay late ’ neurons ...
    with all three regions containing a fraction of almost all response types
  depends_on:
  - fig3a-six-response-types
  criterion: >-
    Class shares of all responsive neurons per region, as Figure 3C plots them. The paper reports
    no test. The comparison is read as (a) V1 against fMC, which the sentence contrasts, or (b)
    each named region against both others. Reproduced when, under one reading, the shares of Stim
    only and Supp. Delay early are higher in V1, those of Delay, Resp only and Supp. Delay late
    are higher in fMC, and each region has neurons in at least five of the six types ("almost
    all"). Partially reproduced when at least three of the five orderings hold.
- id: fig2-sustained-delay-activity
  statement: >-
    A fraction of neurons, mostly in PPC and fMC, has sustained activity whose duration varies
    with the length of the delay.
  source: Discussion, paragraph 2; Results, Single neurons exhibit heterogeneous trial-evoked responses, paragraphs 2 and 3; Figure 2G, 2J and 2K
  quote: >-
    a fraction of neurons (mostly in PPC and fMC) exhibit sustained activity that varies
    parametrically with delay duration
  depends_on:
  - fig3a-six-response-types
  criterion: >-
    The neurons are read as the Delay class of fig3a-six-response-types. Dependence on delay is
    the paper's own measure, the slope of a first order polynomial fitted to integrated dF/F
    against delay duration (Methods, Analysis of task-driven responses, paragraph 3), with the
    integration windows named in fig4e-delay-modulation. "Mostly in PPC and fMC" is read as (a)
    more than half of all Delay class neurons, or (b) a larger share of the enhanced neurons in
    each of PPC and fMC than in V1. Reproduced when most Delay class neurons have a positive
    slope in PPC and in fMC and (a) or (b) holds; partially reproduced when only the slope part
    holds.
- id: disc-steady-state-delay-activity
  statement: >-
    Delay activity is steady-state and not sequential, as the vast majority of delay-sensitive
    neurons become active early in the trial and stay active or ramp through the delay.
  source: Discussion, paragraph 4; Figure 2G, 2J and 2K
  quote: >-
    we found evidence in our task for steady-state representation of motor choice, with the vast
    majority of delay-sensitive neurons becoming active early in the trial and exhibiting
    persistent or ramping activity throughout the delay period
  depends_on:
  - fig3a-six-response-types
  criterion: >-
    The paper shows this with example neurons and gives no measure. Delay-sensitive neurons are
    read as the Delay class. For 6 s delay trials the onset is the paper's latency (Methods; first
    of 1000 consecutive ms above 1 standard deviation of baseline, on data upsampled to 1000 Hz).
    "Early in the trial" is read as (a) within the stimulus epoch, before 2 s, or (b) before
    3.4 s, the end of the period the Results call early for stimulus encoding in PPC. Persistent
    or ramping activity is read as mean dF/F staying above that same threshold on average in both
    halves of the delay. Reproduced when more than half of the neurons, the least "vast majority"
    can mean, meet both conditions under (a) and (b). The share is reported.
- id: fig4c-enhanced-more-selective
  statement: >-
    Enhanced neurons are significantly more selective for trial type than suppressed neurons in
    V1, PPC and fMC.
  source: Results, Suppressed neurons exhibit non-selective responses, paragraph 1; Figure 4C
  quote: >-
    enhanced neurons were significantly more selective than suppressed neurons in all three
    regions ( Figure 4C ; V1: Enh. median SI = 0.67, Supp. median SI = 0.16, p<10 –9 ; PPC: Enh.
    median SI = 0.91, Supp. median SI = 0.31, p<10 –9 ; fMC: Enh. median SI = 0.99, Supp. median
    SI = 0.53, p<10 –9 ; Wilcoxon rank-sum test)
  depends_on:
  - fig1-responsive-neurons
  statistics:
  - about: V1, enhanced against suppressed
    test: Wilcoxon rank-sum test
    p: 1.0e-9
    p_relation: "<"
  - about: PPC, enhanced against suppressed
    test: Wilcoxon rank-sum test
    p: 1.0e-9
    p_relation: "<"
  - about: fMC, enhanced against suppressed
    test: Wilcoxon rank-sum test
    p: 1.0e-9
    p_relation: "<"
  expected:
  - quantity: median selectivity index, V1 enhanced
    value: 0.67
    tolerance: 0.067
  - quantity: median selectivity index, V1 suppressed
    value: 0.16
    tolerance: 0.016
  - quantity: median selectivity index, PPC enhanced
    value: 0.91
    tolerance: 0.091
  - quantity: median selectivity index, PPC suppressed
    value: 0.31
    tolerance: 0.031
  - quantity: median selectivity index, fMC enhanced
    value: 0.99
    tolerance: 0.099
  - quantity: median selectivity index, fMC suppressed
    value: 0.53
    tolerance: 0.053
  criterion: >-
    SI = (Rpref - Rnonpref)/(Rpref + Rnonpref) per neuron (Methods, Analysis of task-driven
    responses, paragraph 3), from corrected dF/F averaged over correct trials (hit and CR; Results
    and Figure 4 legend), with suppressed responses taken as positive in the direction of
    suppression. Enhanced against suppressed by a two-sided Wilcoxon rank-sum test per region. Open are
    (1) the response R, being (a) baseline-subtracted dF/F integrated over the trial, as the paper
    integrates responses for OSI and delay modulation, or (b) the peak of the trial-averaged
    response; (2) the delays, being (a) all three averaged or (b) the 6 s delay alone; (3) a
    non-preferred response of opposite sign, which takes SI above 1, being (a) set to 0, so that
    SI stays within the 0 to 1 the Results state, or (b) such neurons left out. The integration
    runs from stimulus onset to the end of the response epoch. Reproduced when all three tests
    give p < 10^-9 with enhanced higher and all six medians are within tolerance under one
    combination; partially reproduced when enhanced is higher at p < 0.05 after Bonferroni
    correction in all three regions and a median is out of tolerance.
- id: fig4d-suppressed-latency-slow
  statement: >-
    Suppressed neurons have slow response latencies (above 400 ms), unrelated to the latency of
    the enhanced population of the same region.
  source: Results, Suppressed neurons exhibit non-selective responses, paragraph 2; Figure 4D
  quote: >-
    the latencies were slow (>400 ms) and uncorrelated to the enhanced population latency in the
    cortical region
  depends_on:
  - fig1-responsive-neurons
  criterion: >-
    Modal latency of the suppressed neurons of each region, by the method of
    fig5d-latency-order, with onset below baseline, and with its readings. Reproduced when it exceeds 400 ms in V1, PPC and
    fMC; partially reproduced when it does in two. The paper gives no correlation coefficient or
    test for "uncorrelated", and three regions cannot support one, so that part is reported as
    the order of the regions in the two populations and does not decide the outcome.
- id: fig4d-latency-differs-v1-ppc
  statement: Response latencies of enhanced and suppressed populations differ in V1 and in PPC.
  source: Figure 4D legend
  quote: Latencies for enhanced and suppressed populations differ in V1 and PPC, but not fMC.
  depends_on:
  - fig1-responsive-neurons
  criterion: >-
    Latency per neuron as in fig5d-latency-order. The legend names a Wilcoxon signed-rank test
    with Bonferroni correction, which cannot compare two separate groups, so the two-sided Wilcoxon
    rank-sum test of the same figure's panel C (Results) and of Methods, General statistics is
    used; this is recorded as a deviation. No p-value is printed. Open are (1) the delays, being
    (a) each neuron's latency averaged across delays, as the Results average latencies, or (b)
    the 6 s delay; (2) the correction, being over (a) the three regions or (b) three regions
    and three delays. Reproduced when corrected p < 0.05 in both regions; partially reproduced
    when it is in one.
- id: fig4d-latency-same-fmc
  statement: Response latencies of enhanced and suppressed populations do not differ in fMC.
  source: Figure 4D legend
  quote: Latencies for enhanced and suppressed populations differ in V1 and PPC, but not fMC.
  depends_on:
  - fig1-responsive-neurons
  criterion: >-
    A claim of absence, on the test of fig4d-latency-differs-v1-ppc in fMC (two-sided Wilcoxon
    rank-sum in place of the unusable signed-rank test, Bonferroni correction, p < 0.05), with
    latencies averaged across delays and corrected over the three regions; the other readings
    are shown as variants. Reproduced when the test finds no difference, not reproduced when it
    does. The difference in modal and in median latency is given either way.
- id: fig4e-delay-modulation
  statement: >-
    Delay modulation of enhanced neurons increases from V1 to PPC to fMC, while suppressed
    neurons are strongly delay modulated in all three regions.
  source: Figure 4E legend; Results, Suppressed neurons exhibit non-selective responses, paragraph 2
  quote: >-
    The delay modulation increases for enhanced neurons from V1 to PPC to fMC, but is high in all
    three regions for suppressed neurons.
  depends_on:
  - fig1-responsive-neurons
  criterion: >-
    From Methods, Analysis of task-driven responses, paragraph 3. Per neuron, a first order
    polynomial fitted to integrated dF/F against delay (0, 3, 6 s); DMI = (npos - nneg)/(npos +
    nneg) over enhanced neurons and (nneg - npos)/(npos + nneg) over suppressed neurons, from the
    counts of positive and negative slopes. Preferred trial type, correct trials. The integration
    window is open, being (a) stimulus onset to the end of the response epoch of each delay, or
    (b) one fixed window for all delays, from stimulus onset to the end of the 6 s delay trial's
    response epoch, where the recorded trials reach it. The paper gives no number or threshold
    for "high". It says the pattern holds in suppressed neurons even where enhanced neurons of
    the region lack it, so high is read as DMI above 0 with a 95% bootstrap interval (1,000
    resamplings of neurons, as in Methods, General statistics) that excludes 0. Reproduced when
    enhanced DMI rises from V1 to PPC to fMC, suppressed DMI is high in all three regions, and it
    exceeds the enhanced DMI in V1; partially reproduced when only the enhanced or only the
    suppressed part holds.
- id: fig5b-go-preference
  statement: >-
    PPC and fMC neurons are strongly biased toward go (hit) trials (95.5% and 97.2%
    target-preferring), while V1 has only a moderate bias (65.3%).
  source: Discussion, paragraph 3; Results, Enhanced neurons show regional differences despite local heterogeneity, paragraph 2; Figure 5B
  quote: >-
    while V1 exhibited a moderate bias toward Hit trials (65.3% target-preferring), PPC and fMC
    exhibited much stronger biases toward Hit trials (95.5% and 97.2% target-selective,
    respectively)
  depends_on:
  - fig1-responsive-neurons
  expected:
  - quantity: hit-preferring share, V1
    value: 65.3
    tolerance: 6.53
    unit: "%"
  - quantity: hit-preferring share, PPC
    value: 95.5
    tolerance: 9.55
    unit: "%"
  - quantity: hit-preferring share, fMC
    value: 97.2
    tolerance: 9.72
    unit: "%"
  criterion: >-
    Share of neurons whose preferred trial type is hit and not CR, correct trials only. The paper
    does not define preference. The readings are the larger (a) baseline-subtracted dF/F
    integrated from stimulus onset to the end of the response epoch, averaged over delays, as the
    paper integrates responses elsewhere, or (b) peak of the trial-averaged dF/F. The denominator
    is (a) enhanced neurons, the subject of the paragraph and of Figure 5A, or (b) all
    task-responsive neurons, as the Figure 5B legend words it. Reproduced when all three shares
    are within tolerance and V1 is the lowest, under one combination; partially reproduced when
    V1 is the lowest and a share is out of tolerance.
- id: fig5c-regional-dynamics
  statement: >-
    On average V1 neurons are active mainly during the stimulus epoch, PPC and fMC responses span
    stimulus, delay and response epochs, and sustained delay activity is most prevalent in fMC.
  source: Results, Enhanced neurons show regional differences despite local heterogeneity, paragraph 2; Figure 5C
  quote: >-
    V1 neurons were predominantly active during the stimulus epoch, while PPC and fMC exhibited
    more heterogeneous responses spanning stimulus, delay, and response epochs. Although sustained
    delay-period activity could be observed across all cortical regions, it was most prevalent in
    fMC
  depends_on:
  - fig1-responsive-neurons
  - fig3a-six-response-types
  criterion: >-
    Mean over the enhanced neurons of each region of the preferred, correct-trial response,
    normalized to the neuron's peak (Figure 5A legend; Methods), per delay, with bootstrap s.e.m.
    (1,000 resamplings), averaged within each epoch. The paper reports no test. The delay
    average is taken over (a) the whole delay, or (b) its last second, as the Methods say GCaMP6s
    transients stay above baseline for more than 3 s and carry stimulus responses into the delay.
    Reproduced when, for the 3 and 6 s delays, V1's mean is higher in the stimulus epoch than in
    the delay and the response epochs, fMC's delay mean is higher than V1's and PPC's, and the
    Delay class share of enhanced neurons (Figure 3C) is highest in fMC. Partially reproduced
    when two of these three parts hold.
- id: fig5d-latency-order
  statement: >-
    Latency to significant response increases from V1 (89 ms) to PPC (244 ms) to fMC (827 ms) for
    all delays, with all pairs of regions significantly different.
  source: Results, Enhanced neurons show regional differences despite local heterogeneity, paragraph 2; Figure 5D
  quote: >-
    the first mode of the latency distribution increasing from V1 to PPC to fMC for all delay
    durations (V1: 89 ± 10 ms, PPC: 244 ± 15 ms, fMC: 827 ± 177 ms, mean across delays; regions all
    significantly different
  depends_on:
  - fig1-responsive-neurons
  statistics:
  - about: V1 against PPC
    test: Wilcoxon rank-sum test
    p: 1.0e-9
    p_relation: "<"
  - about: V1 against fMC
    test: Wilcoxon rank-sum test
    p: 1.0e-9
    p_relation: "<"
  - about: PPC against fMC
    test: Wilcoxon rank-sum test
    p: 1.0e-9
    p_relation: "<"
  expected:
  - quantity: modal latency, V1, mean across delays
    value: 89
    tolerance: 10
    unit: ms
  - quantity: modal latency, PPC, mean across delays
    value: 244
    tolerance: 15
    unit: ms
  - quantity: modal latency, fMC, mean across delays
    value: 827
    tolerance: 177
    unit: ms
  criterion: >-
    From Methods, Analysis of task-driven responses, paragraph 3. Each enhanced neuron's mean
    dF/F is upsampled to 1000 Hz by linear interpolation; its latency is the first of 1000
    consecutive samples more than 1 standard deviation above mean baseline dF/F. Only neurons with
    significant responses during the stimulus or delay epochs are used (Figure 5D legend). The
    regional latency is the first mode of the latency density, per delay, then averaged over the
    three delays. Regions are compared per delay by two-sided Wilcoxon rank-sum tests on neuron
    latencies. Open are (1) the density estimate, being (a) a Gaussian kernel at the
    normal-reference bandwidth, a standard choice, (b) the same at half that bandwidth, since the
    paper calls the distributions highly skewed, or (c) the first peak of a histogram as plotted
    in Figure 5D, whose bin the text does not give; (2) the baseline standard deviation, being
    taken over (a) the baseline samples of the neuron's mean trace or (b) all baseline samples of
    its single trials; (3) the trials averaged, being (a) preferred correct trials, as in Figure
    5A, or (b) all correct trials. Reproduced when the three modes are within tolerance in the
    order V1, PPC, fMC and all three tests give p < 10^-9 at every delay, under one combination;
    partially reproduced when the order holds at every delay with Bonferroni corrected p < 0.05
    and a mode or the p bound is missed. The Methods call the values approximate because they rest
    on interpolated 5 Hz data.
- id: fig6a-miss-hit-correlation
  statement: >-
    V1 neurons respond similarly on hit and miss trials, which share a stimulus (correlation
    0.47), while PPC (0.05) and fMC (0.06) neurons respond very differently.
  source: Results, Population error-trial analysis reveals distinct encoding dynamics in each region, paragraph 1; Figure 6A
  quote: >-
    V1 neurons exhibit similar responses to correct and error trials with the same stimulus, while
    neurons in PPC and fMC show very different responses on the two trial types ... Pearson
    correlation between miss and hit trials, V1: 0.47 ± 0.03, PPC: 0.05 ± 0.01, fMC: 0.06 ± 0.02
  depends_on:
  - fig5b-go-preference
  expected:
  - quantity: Pearson correlation, miss and hit, V1
    value: 0.47
    tolerance: 0.03
  - quantity: Pearson correlation, miss and hit, PPC
    value: 0.05
    tolerance: 0.01
  - quantity: Pearson correlation, miss and hit, fMC
    value: 0.06
    tolerance: 0.02
  criterion: >-
    Target-preferring enhanced neurons, 6 s delay trials only (Figure 6A legend), trial-averaged
    responses per trial type. The paper does not say what the correlation runs over. The readings
    are (a) per neuron, over time samples between its mean hit and mean miss traces, then the
    mean and s.e.m. over neurons; (b) one correlation over all neurons and time samples of the
    normalized responses plotted in Figure 6A, with a bootstrap s.e.m. over neurons; (c) over
    neurons at each time sample, averaged over time. The time span is read as (a) the whole
    plotted trial with its baseline, or (b) stimulus onset to the end of the response epoch.
    Neurons from sessions without a miss trial at the 6 s delay have no value and are left out.
    Whether the three-error-trial rule of Figure 6B applies here is not said; both are shown.
    Reproduced when all three values are within tolerance under one combination; partially
    reproduced when V1's correlation exceeds PPC's and fMC's and a value is out of tolerance.
- id: fig6a-hit-fa-correlation
  statement: >-
    PPC (0.47) and fMC (0.46) neurons respond more similarly than V1 neurons (0.23) on hit and
    false alarm trials, which share a motor response.
  source: Results, Population error-trial analysis reveals distinct encoding dynamics in each region, paragraph 1; Figure 6A
  quote: >-
    Neuronal responses in PPC and fMC appear to exhibit more similarity than V1 for trial types
    with the same motor response ... Pearson correlation between hit and false alarm trials, V1:
    0.23 ± 0.03, PPC: 0.47 ± 0.01, fMC: 0.46 ± 0.02
  depends_on:
  - fig5b-go-preference
  expected:
  - quantity: Pearson correlation, hit and false alarm, V1
    value: 0.23
    tolerance: 0.03
  - quantity: Pearson correlation, hit and false alarm, PPC
    value: 0.47
    tolerance: 0.01
  - quantity: Pearson correlation, hit and false alarm, fMC
    value: 0.46
    tolerance: 0.02
  criterion: >-
    As fig6a-miss-hit-correlation, with false alarm trials in place of miss trials and the same
    readings. Reproduced when all three values are within tolerance under one combination;
    partially reproduced when PPC's and fMC's correlations both exceed V1's and a value is out of
    tolerance.
- id: fig6-v1-stimulus
  statement: >-
    Stimulus identity can be decoded perfectly from enough V1 neurons, peaking during the
    stimulus and then declining, and above chance from 0.2 to 9.2 s.
  source: Results, Population error-trial analysis reveals distinct encoding dynamics in each region, paragraph 2; Figure 6B and 6D, left
  quote: >-
    In V1, stimulus identity could be decoded with perfect accuracy given a sufficient number of
    neurons ... The stimulus identity encoding peaked during the visual stimulus and then gradually
    declined throughout the trial (statistically significant from baseline from 0.2–9.2 s
  depends_on:
  - fig1-responsive-neurons
  expected:
  - quantity: peak auROC for stimulus identity, V1, 100 neurons
    value: 1.0
    tolerance: 0.1
  - quantity: start of significant stimulus decoding, V1
    value: 0.2
    tolerance: 0.2
    unit: s
  - quantity: end of significant stimulus decoding, V1
    value: 9.2
    tolerance: 0.92
    unit: s
  criterion: >-
    From Methods, Population encoding of task-related variables, paragraph 1. Enhanced neurons
    only (Figure 6B legend), from experiments with at least three miss and three false alarm
    trials. At each time sample, the Euclidean distance of each correct trial's population
    vector to the mean of the other correct trials of its type, and of each error trial to the
    mean of all those correct trials; the area under the ROC of the two sets of distances is the
    auROC. For stimulus identity the pairs share a response and differ in stimulus (miss with CR,
    false alarm with hit). Populations are 1, 5, 10, 50 or 100 randomly drawn neurons, averaged
    over 1000 draws; significance and intervals use 100 neurons (Figure 6D). A time sample is
    significant when the mean auROC exceeds the 95% confidence interval of 1000 permutations with
    shuffled trial labels for at least 3 consecutive samples. Time is from stimulus onset and the
    trials are 6 s delay trials, both inferred from the 10 s axis and from the response epoch
    being placed after 8 s. Open are (1) the population, being (a) neurons pooled over sessions
    and mice, as the Results say of the population analyses, with trials of each type drawn at
    random within each neuron's session, or (b) neurons drawn within a session, with auROC
    averaged over sessions; (2) the two trial pairs, being (a) auROC computed for each and
    averaged, or (b) their distances pooled into one ROC; (3) the bound, being (a) the 97.5th
    percentile of the permutations, the upper limit of a two-sided 95% interval, or (b) the 95th;
    (4) the signal, being (a) corrected dF/F or (b) normalized dF/F, which the Methods use "for
    some analyses". The number of trials drawn per type is not given; the smallest number
    available across the pooled sessions is a standard choice. Reproduced when the peak auROC is
    within tolerance and falls in the stimulus epoch and both bounds of the interval are within
    tolerance under one combination; partially reproduced when the peak part holds and a bound
    does not.
- id: fig6-v1-choice-weak
  statement: >-
    Behavioral choice is only weakly encoded in V1, growing through the trial and peaking in the
    response period, above chance from 4.8 to 6.8 s and 8.4 to 10.0 s.
  source: Results, Population error-trial analysis reveals distinct encoding dynamics in each region, paragraph 2; Figure 6C and 6D, left
  quote: >-
    while behavioral choice was only weakly encoded ... while the behavioral choice encoding
    gradually increased, peaking during the response period (statistically significant from 4.8 to
    6.8 s and from 8.4 to 10.0 s
  depends_on:
  - fig6-v1-stimulus
  expected:
  - quantity: start of first significant choice interval, V1
    value: 4.8
    tolerance: 0.48
    unit: s
  - quantity: end of first significant choice interval, V1
    value: 6.8
    tolerance: 0.68
    unit: s
  - quantity: start of second significant choice interval, V1
    value: 8.4
    tolerance: 0.84
    unit: s
  - quantity: end of second significant choice interval, V1
    value: 10.0
    tolerance: 1.0
    unit: s
  criterion: >-
    Method and readings of fig6-v1-stimulus, with pairs that share a stimulus and differ in
    response (hit with miss, CR with false alarm), as the Methods say for choice. Weak is read as
    a lower peak auROC than for stimulus identity in V1, the comparison the sentence makes.
    Reproduced when choice peaks lower than stimulus, peaks after 8 s, and the significant
    intervals match within tolerance under one combination; partially reproduced when the two
    peak conditions hold and the intervals do not.
- id: fig6-ppc-stimulus
  statement: >-
    In PPC stimulus identity is decoded with moderate success, mainly early in the trial (above
    chance 0.6 to 3.4 s and 7.2 to 10.0 s), and much more weakly than in V1.
  source: Results, Population error-trial analysis reveals distinct encoding dynamics in each region, paragraph 2; Figure 6B and 6D, middle
  quote: >-
    while the stimulus identity was predominantly encoded early in the trial (statistically
    significant from 0.6–3.4 s and 7.2–10.0 s) ... the stimulus encoding is much weaker in PPC
    than in V1
  depends_on:
  - fig6-v1-stimulus
  expected:
  - quantity: start of first significant stimulus interval, PPC
    value: 0.6
    tolerance: 0.2
    unit: s
  - quantity: end of first significant stimulus interval, PPC
    value: 3.4
    tolerance: 0.34
    unit: s
  - quantity: start of second significant stimulus interval, PPC
    value: 7.2
    tolerance: 0.72
    unit: s
  - quantity: end of second significant stimulus interval, PPC
    value: 10.0
    tolerance: 1.0
    unit: s
  criterion: >-
    Method and readings of fig6-v1-stimulus, in PPC. Reproduced when the peak auROC for stimulus
    is lower in PPC than in V1 with 100 neurons and the significant intervals match within
    tolerance under one combination; partially reproduced when the PPC peak is lower and stimulus
    is significant within the stimulus epoch and the intervals do not match.
- id: fig6-ppc-choice
  statement: >-
    In PPC behavioral choice is decoded from slightly later than stimulus identity and stays high
    to the end of the trial (above chance 1.4 to 10.0 s), peaking early in the licking response.
  source: Results, Population error-trial analysis reveals distinct encoding dynamics in each region, paragraph 2; Figure 6C and 6D, middle
  quote: >-
    the behavioral choice encoding slightly lagged the stimulus identity encoding, and remained
    high throughout the trial, peaking during the early part of the licking response (statistically
    significant from 1.4–10.0 s
  depends_on:
  - fig6-v1-stimulus
  - fig6-ppc-stimulus
  expected:
  - quantity: start of significant choice decoding, PPC
    value: 1.4
    tolerance: 0.2
    unit: s
  - quantity: end of significant choice decoding, PPC
    value: 10.0
    tolerance: 1.0
    unit: s
  criterion: >-
    Method and readings of fig6-v1-stimulus, with the choice pairs of fig6-v1-choice-weak, in PPC.
    Reproduced when choice becomes significant later than stimulus identity, both bounds are
    within tolerance, and choice peaks within the response epoch (8 to 9.5 s), under one
    combination; partially reproduced when the lag holds and choice is significant in the delay
    and response epochs and a bound or the peak does not match.
- id: fig6-fmc-stimulus-absent
  statement: >-
    In fMC stimulus identity cannot be decoded above chance for most of the trial, only during the
    response epoch (8.8 to 9.4 s).
  source: Results, Population error-trial analysis reveals distinct encoding dynamics in each region, paragraph 2; Figure 6B and 6D, right
  quote: >-
    in fMC the stimulus identity could not be decoded above chance for the majority of the trial
    ... stimulus identity decoding was only above chance during the response epoch (statistically
    significant from 8.8–9.4 s
  depends_on:
  - fig6-v1-stimulus
  expected:
  - quantity: start of significant stimulus decoding, fMC
    value: 8.8
    tolerance: 0.88
    unit: s
  - quantity: end of significant stimulus decoding, fMC
    value: 9.4
    tolerance: 0.94
    unit: s
  criterion: >-
    Method of fig6-v1-stimulus, in fMC. The claim is of absence before the response epoch, judged
    on the paper's permutation test (mean auROC above the shuffled 95% interval for at least 3
    consecutive samples) with the first reading of each open point there; the other readings are
    shown as variants. Reproduced when no sample before 8 s is significant and an interval in
    the response epoch matches within tolerance; partially reproduced when no sample before 8 s is
    significant and the later interval is absent or does not match; not reproduced when a sample
    before 8 s is significant. The peak auROC in the stimulus and delay epochs is given either way.
- id: fig6-fmc-choice
  statement: >-
    Behavioral choice is decoded more accurately in fMC than in V1 or PPC, throughout the delay
    and response epochs (above chance 3.0 to 10.0 s).
  source: Results, Population error-trial analysis reveals distinct encoding dynamics in each region, paragraph 2; Figure 6C and 6D, right
  quote: >-
    the behavioral choice could be decoded with greater accuracy in fMC than in other regions ...
    the behavioral choice could be decoded throughout the delay and response epochs (statistically
    significant from 3.0–10.0 s
  depends_on:
  - fig6-v1-stimulus
  - fig6-v1-choice-weak
  - fig6-ppc-choice
  expected:
  - quantity: start of significant choice decoding, fMC
    value: 3.0
    tolerance: 0.3
    unit: s
  - quantity: end of significant choice decoding, fMC
    value: 10.0
    tolerance: 1.0
    unit: s
  criterion: >-
    Method and readings of fig6-v1-stimulus, with the choice pairs of fig6-v1-choice-weak, in fMC.
    Greater accuracy is read as (a) the peak auROC with 100 neurons or (b) the mean auROC over
    the delay and response epochs. Reproduced when fMC exceeds V1 and PPC under (a) or (b) and
    both bounds are within tolerance under one combination; partially reproduced when one of the
    two parts holds.
- id: fig7ad-v1-stimulus-axis
  statement: >-
    Targeted dimensionality reduction shows that the V1 population principally encodes stimulus
    identity.
  source: Results, Population error-trial analysis reveals distinct encoding dynamics in each region, paragraph 3; Figure 7A and 7D
  quote: >-
    we found once again that V1 principally encodes the stimulus identity
  depends_on:
  - fig1-responsive-neurons
  criterion: >-
    From Methods, Population encoding of task-related variables, paragraph 2, after Mante et al.
    (2013), which it follows. Enhanced neurons (the Results contrast this analysis with one on
    suppressed neurons) from experiments with at least three miss and three false alarm trials.
    Principal components give a de-noised subspace, linear regression defines stimulus and choice
    axes made orthogonal, and the hit minus CR distance along each axis is taken over time. The
    chance level is the upper 95% confidence interval of 1000 permutations with shuffled trial
    labels. 6 s delay trials are inferred, as Figure 7D is compared with Figure 6D. Open are (1)
    the regression, being (a) that of Mante et al., of each neuron's response on stimulus and
    choice, with coefficients projected into the subspace, or (b) of the principal component
    scores on stimulus and choice, as the Figure 7 legend words it; (2) the number of components,
    being (a) the number Mante et al. used or (b) 20, the number this paper uses to de-noise for
    clustering; (3) the axis kept unchanged when the two are made orthogonal, being (a) stimulus
    or (b) choice; (4) the bound, as in fig6-v1-stimulus. Reproduced when the V1 distance along
    the stimulus axis exceeds chance during the stimulus epoch and its peak over the trial is
    larger than the peak along the choice axis under all these readings; partially reproduced
    when they disagree.
- id: fig7be-ppc-mixed
  statement: >-
    Targeted dimensionality reduction shows that the PPC population encodes a mixture of stimulus
    identity and behavioral choice.
  source: Results, Population error-trial analysis reveals distinct encoding dynamics in each region, paragraph 3; Figure 7B and 7E
  quote: >-
    PPC encodes a mixture of stimulus identity and behavioral choice
  depends_on:
  - fig7ad-v1-stimulus-axis
  criterion: >-
    Method and readings of fig7ad-v1-stimulus-axis, in PPC. The Figure 7B legend says hit and CR
    trajectories diverge along both axes during the stimulus and along the choice axis during the
    response. Reproduced when the distance exceeds chance along both axes during the stimulus
    epoch and along the choice axis during the response epoch under all these readings; partially
    reproduced when they disagree, or when both axes exceed chance only at other times.
- id: fig7cf-fmc-choice-axis
  statement: >-
    Targeted dimensionality reduction shows that the fMC population predominantly encodes
    behavioral choice through the stimulus, delay and response epochs.
  source: Results, Population error-trial analysis reveals distinct encoding dynamics in each region, paragraph 3; Figure 7C and 7F
  quote: >-
    fMC predominantly encodes the behavioral choice throughout the stimulus, delay, and response
    epochs
  depends_on:
  - fig7ad-v1-stimulus-axis
  criterion: >-
    Method and readings of fig7ad-v1-stimulus-axis, in fMC. Reproduced when, in each of the three
    epochs, the mean distance along the choice axis is larger than along the stimulus axis and
    the choice distance exceeds chance for at least 3 consecutive samples (the paper's rule for
    Figure 6), under all these readings; partially reproduced when they disagree or when this
    holds in two epochs.
- id: fig7-suppressed-little-coding
  statement: >-
    Suppressed neurons carry little information about stimulus or choice, except for a small
    amount of choice encoding in fMC.
  source: Results, Population error-trial analysis reveals distinct encoding dynamics in each region, paragraph 3 (data not shown)
  quote: >-
    Carrying out the same analysis with the populations of suppressed neurons in each region ...
    revealed that there was little coding of task-relevant variables, with the exception of a small
    amount of behavioral choice encoding in fMC (data not shown)
  depends_on:
  - fig7ad-v1-stimulus-axis
  criterion: >-
    The analysis of fig7ad-v1-stimulus-axis on suppressed neurons, judged with the first reading of
    each open point there, the others shown as variants. The paper gives no measure for "little".
    It is read as no epoch in which the hit minus CR distance exceeds the shuffled 95% interval
    for at least 3 consecutive samples. Reproduced when that holds for both axes in V1 and PPC
    and for the stimulus axis in fMC, and choice in fMC exceeds chance; partially reproduced when
    some of these exceed chance and their peak distances are smaller than those of the region's
    enhanced neurons, matched in number. Peak distances are given either way.
- id: fig8b-complete-silencing
  statement: >-
    Blue light in VGAT-ChR2-EYFP mice eliminates all spikes of regular-spiking V1 neurons during
    the laser, even with a preferred grating on screen.
  source: Results, Photoinhibition of specific cortical regions, paragraph 1; Figure 8B
  quote: >-
    completely eliminating spikes during the laser stimulation period in all recorded neurons, even
    during presentation of a drifting grating stimulus of the preferred orientation
  criterion: >-
    Needs the cell-attached recordings (10 neurons, 2 mice; Figure 8 legend). Reproduced when the
    firing rate in the laser period of laser on trials is 0 for every neuron. Spikes were detected
    with manually set thresholds (Methods, Electrophysiology methods), which are not given.
- id: fig8d-local-cfos-reduction
  statement: >-
    Laser light reduces c-Fos through all cortical layers under the window in VGAT-ChR2-EYFP mice
    but not wild-type mice, within 500 um of the window edge and not in subcortical regions.
  source: Results, Photoinhibition of specific cortical regions, paragraph 1; Figure 8D and 8E
  quote: >-
    VGAT-ChR2-EYFP mice (but not wild-type controls) showed dramatically reduced expression of
    c-Fos throughout all layers of the cortex underlying our cranial window ... The suppression was
    confined to within 500 μm laterally from the edge of the window, and did not spread past the
    white matter into subcortical regions.
  criterion: >-
    Needs the histology images. The paper shows example slices (3 mice) and gives no measure of
    c-Fos expression or of the edge of the reduction, so the claim can be judged only by eye.
- id: fig8s1-v1-inhibition-control
  statement: >-
    In a task without a delay, laser stimulation of V1 during the stimulus impairs a
    VGAT-ChR2-EYFP mouse and not a wild-type mouse.
  source: Figure 8 figure supplement 1B and 1C, legend
  quote: >-
    Bilateral laser stimulation significantly impairs behavior in a VGAT-ChR2-EYFP mouse, causing
    performance to fall near chance levels (Δ d’ = -1.41, p = 0.002, n = 6 sessions). Laser
    stimulation has no effect on performance for a wild-type control mouse (Δ d’ = +0.14, p = 0.27,
    n = 8 sessions).
  statistics:
  - about: VGAT-ChR2-EYFP mouse, laser on against off
    test: paired t-test
    p: 0.002
    n: 6 sessions
  - about: wild-type mouse, laser on against off
    test: paired t-test
    p: 0.27
    n: 8 sessions
  expected:
  - quantity: change in d-prime, VGAT-ChR2-EYFP mouse
    value: -1.41
    tolerance: 0.141
  criterion: >-
    Needs the photoinhibition behaviour. Two-sided paired t-test over sessions of d-prime on laser on
    and laser off trials (legend; Methods, General statistics), at p < 0.05. Reproduced when the
    VGAT-ChR2-EYFP mouse's change is significant and within tolerance and the wild-type mouse's
    is not significant; its size is given either way.
- id: fig8s1-no-lasting-effect
  statement: >-
    Inhibiting V1 for 2 s before the stimulus has no effect on performance, unlike inhibition
    during the stimulus in the same mouse.
  source: Figure 8 figure supplement 1E and 1F, legend; Results, Photoinhibition of specific cortical regions, paragraph 2
  quote: >-
    Laser stimulation during the 2 s prior to the stimulus epoch had no significant effect on
    performance (Δ d’ = -0.15, p = 0.51, n = 8 sessions) compared to laser stimulation during the
    stimulus period for the same mouse (Δ d’ = -1.93, p = 0.003, n = 8 sessions).
  statistics:
  - about: laser before the stimulus, on against off
    test: paired t-test
    p: 0.51
    n: 8 sessions
  - about: laser during the stimulus, on against off
    test: paired t-test
    p: 0.003
    n: 8 sessions
  expected:
  - quantity: change in d-prime, laser during the stimulus
    value: -1.93
    tolerance: 0.193
  criterion: >-
    Needs the photoinhibition behaviour. Test as in fig8s1-v1-inhibition-control. Reproduced when
    the change with laser before the stimulus is not significant and that with laser during the
    stimulus is significant and within tolerance; the size of the first is given either way.
- id: fig9c-v1-stimulus-needed
  statement: >-
    Inhibiting V1 during the stimulus epoch sharply reduces performance (d-prime 1.51 to 0.21).
  source: Results, Photoinhibition of specific cortical regions, paragraph 4; Figure 9C, top left
  quote: >-
    V1 ( Figure 9C,D , top row) was necessary during the stimulus epoch, with laser stimulation
    dramatically reducing the animal’s ability to perform the task (stimulus: d’ OFF = 1.51 ± 0.11,
    d’ ON : 0.21 ± 0.11, p<10 −3
  statistics:
  - test: paired t-test
    p: 0.001
    p_relation: "<"
    corrected: Bonferroni
    n: 4 mice; number of sessions not given
  expected:
  - quantity: d-prime, laser off, V1 stimulus epoch
    value: 1.51
    tolerance: 0.11
  - quantity: d-prime, laser on, V1 stimulus epoch
    value: 0.21
    tolerance: 0.11
  criterion: >-
    Needs the photoinhibition behaviour. d-prime from hit and false alarm rates on interleaved
    laser off and laser on trials of the 4 s delay (Methods, Photoinhibition), in sessions whose
    laser off trials have d' > 1 and hit rate minus false alarm rate > 30% (Methods, Behavior).
    Two-sided paired t-test with Bonferroni correction (Results; Figure 9 legend), at corrected p
    < 0.05. Open are (1) the unit, being (a) sessions, which Figure 9D plots as lines, or (b)
    mice; (2) the number of comparisons corrected for, being (a) the 9 region and epoch pairs or
    (b) the 3 epochs of a region; (3) rates of 0 or 1, as in fig1c-performance-above-chance; (4)
    the laser off trials, being (a) those of the 4 s delay or (b) those of all delays. Reproduced
    when both values are within tolerance and the test is significant under one combination;
    partially reproduced when only the test is met.
- id: fig9c-v1-delay-response-not-needed
  statement: >-
    Inhibiting V1 during the delay or the response epoch has no significant effect on performance.
  source: Results, Photoinhibition of specific cortical regions, paragraph 4; Figure 9C, top row
  quote: >-
    inactivation of V1 during the delay or response epochs had no effect (delay: Δd’ = 0.47, p=0.41,
    response: Δd’ = 0.23, p=1.0)
  statistics:
  - about: delay epoch
    test: paired t-test
    p: 0.41
    corrected: Bonferroni
  - about: response epoch
    test: paired t-test
    p: 1.0
    corrected: Bonferroni
  criterion: >-
    A claim of absence, on the paper's test as in fig9c-v1-stimulus-needed (paired t-test,
    Bonferroni correction, p < 0.05), with the first reading of each open point there. Reproduced
    when neither epoch is significant, partially when one is. The change in d-prime is given
    either way (the paper has 0.47 and 0.23, without saying which way it is subtracted).
- id: fig9c-ppc-stimulus-needed
  statement: >-
    Inhibiting PPC during the stimulus epoch sharply reduces performance (d-prime 1.81 to 0.27).
  source: Results, Photoinhibition of specific cortical regions, paragraph 4; Figure 9C, middle left
  quote: >-
    Activity in PPC ( Figure 9C,D ; middle row) was also necessary during the stimulus epoch
    (stimulus: d’ OFF = 1.81 ± 0.16, d’ ON : 0.27 ± 0.12, p<10 −3
  statistics:
  - test: paired t-test
    p: 0.001
    p_relation: "<"
    corrected: Bonferroni
    n: 4 mice; number of sessions not given
  expected:
  - quantity: d-prime, laser off, PPC stimulus epoch
    value: 1.81
    tolerance: 0.16
  - quantity: d-prime, laser on, PPC stimulus epoch
    value: 0.27
    tolerance: 0.12
  criterion: >-
    Method, readings and outcomes of fig9c-v1-stimulus-needed, in PPC.
- id: fig9c-ppc-delay-response-not-needed
  statement: >-
    Inhibiting PPC during the delay or the response epoch has no significant effect on
    performance, despite the activity of PPC neurons in those epochs.
  source: Results, Photoinhibition of specific cortical regions, paragraph 4; Figure 9C, middle row
  quote: >-
    despite the high level of activity in many PPC neurons during the delay and response periods ...
    inactivation of PPC during these periods had no effect on behavior (delay: Δd’ = 0.03, p=1.0,
    response: Δd’ = 0.24, p=0.79)
  statistics:
  - about: delay epoch
    test: paired t-test
    p: 1.0
    corrected: Bonferroni
  - about: response epoch
    test: paired t-test
    p: 0.79
    corrected: Bonferroni
  criterion: >-
    A claim of absence, judged as in fig9c-v1-delay-response-not-needed, in PPC. The change in
    d-prime is given either way (the paper has 0.03 and 0.24).
- id: fig9c-fmc-all-epochs-needed
  statement: >-
    Inhibiting fMC during the stimulus, the delay or the response epoch abolishes performance.
  source: Results, Photoinhibition of specific cortical regions, paragraph 4; Figure 9C, bottom row
  quote: >-
    suppression of fMC ( Figure 9C and D ; bottom row) during any of the three trial epochs
    completely abolished performance in the task (stimulus: d’ OFF = 1.37 ± 0.10, d’ ON : −0.05 ±
    0.13, p<10 −4 ; delay: d’ OFF = 1.60 ± 0.10, d’ ON : 0.32 ± 0.23, p<10 −4 ; response: d’ OFF =
    1.60 ± 0.17, d’ ON : -0.06 ± 0.05, p<10 −3
  statistics:
  - about: stimulus epoch
    test: paired t-test
    p: 0.0001
    p_relation: "<"
    corrected: Bonferroni
  - about: delay epoch
    test: paired t-test
    p: 0.0001
    p_relation: "<"
    corrected: Bonferroni
  - about: response epoch
    test: paired t-test
    p: 0.001
    p_relation: "<"
    corrected: Bonferroni
  expected:
  - quantity: d-prime, laser off, fMC stimulus epoch
    value: 1.37
    tolerance: 0.10
  - quantity: d-prime, laser on, fMC stimulus epoch
    value: -0.05
    tolerance: 0.13
  - quantity: d-prime, laser off, fMC delay epoch
    value: 1.60
    tolerance: 0.10
  - quantity: d-prime, laser on, fMC delay epoch
    value: 0.32
    tolerance: 0.23
  - quantity: d-prime, laser off, fMC response epoch
    value: 1.60
    tolerance: 0.17
  - quantity: d-prime, laser on, fMC response epoch
    value: -0.06
    tolerance: 0.05
  criterion: >-
    Method and readings of fig9c-v1-stimulus-needed, in fMC. Reproduced when all six values are
    within tolerance and all three epochs are significant under one combination; partially
    reproduced when all three epochs are significant and a value is out of tolerance.
- id: fig9d-fmc-lick-rate
  statement: >-
    Inhibiting fMC during the response epoch abolishes licking, while inhibiting it during the
    stimulus or delay epoch lowers performance without lowering the lick rate.
  source: Results, Photoinhibition of specific cortical regions, paragraph 5; Figure 9D, bottom row
  quote: >-
    licking behavior was abolished during laser ON trials ... light stimulation affected
    performance without decreasing lick rate
  depends_on:
  - fig9c-fmc-all-epochs-needed
  criterion: >-
    Needs the photoinhibition behaviour. Hit rate and false alarm rate on laser on and laser off
    trials, each compared by a two-sided paired t-test with Bonferroni correction at p < 0.05
    (Figure 9D legend), with the readings of fig9c-v1-stimulus-needed. Lick rate is read as (a) the
    share of all trials, target and non-target, with a lick, or (b) hit rate and false alarm rate
    both. Response epoch part met when lick rate falls significantly and is near 0, for which the
    paper gives no number, so the value is reported. Stimulus and delay part met when lick rate
    does not fall significantly. Reproduced when both parts are met, partially when one is.
- id: fig9s1-brief-stimulus
  statement: >-
    With a 250 ms stimulus, inhibition during the stimulus still impairs performance for V1, PPC
    and fMC.
  source: Figure 9 figure supplement 1B, legend; Results, Photoinhibition of specific cortical regions, paragraph 6
  quote: >-
    Performance was significantly impaired for V1 (Δ d’ = -1.08, p = 0.048, n = 5 sessions), PPC (Δ
    d’ = -1.09, p = 0.009, n = 6 sessions), and fMC (Δ d’ = -1.08, p = 0.003, n = 5 sessions).
  statistics:
  - about: V1
    test: paired t-test
    p: 0.048
    n: 5 sessions
  - about: PPC
    test: paired t-test
    p: 0.009
    n: 6 sessions
  - about: fMC
    test: paired t-test
    p: 0.003
    n: 5 sessions
  expected:
  - quantity: change in d-prime, V1
    value: -1.08
    tolerance: 0.108
  - quantity: change in d-prime, PPC
    value: -1.09
    tolerance: 0.109
  - quantity: change in d-prime, fMC
    value: -1.08
    tolerance: 0.108
  criterion: >-
    Needs the behaviour of the 250 ms stimulus and 1 s delay task. Two-sided paired t-test over
    sessions of d-prime with laser on and off. The legend names no test; the Results say paired
    t-tests with Bonferroni correction were used for all behavioural tests, and do not say whether
    these p-values are corrected. The readings are (a) p as computed and (b) corrected for the
    three regions. Reproduced when all three changes are within tolerance and significant at p <
    0.05 under one reading; partially reproduced when all fall significantly and a value is out
    of tolerance.
E
python tools/claims_check.py claims/goard-2016.yaml paper/10.7554-elife.13764.txt
grep -n -i -w 'rather\|genuinely\|actually' claims/goard-2016.yaml; grep -n '—' claims/goard-2016.yaml
python - <<'E'
import yaml
c=yaml.safe_load(open('claims/goard-2016.yaml'))['claims'];ids=[x['id'] for x in c]
print(len(c),len(set(ids)),sum('statistics'in x for x in c),sum('criterion'in x for x in c),sum('expected'in x for x in c),[d for x in c for d in x.get('depends_on',[]) if d not in ids])
E
git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
p='claims/goard-2016.yaml';s=open(p).read()
a=s.index('    integrated responses, as in the legend. The paper gives no OSI threshold');b=s.index('- id: fig1s3-weak')
s=s[:a]+'''    integrated responses, as in the legend. Reproduced when more than half of the active neurons
    are selective. The paper gives no OSI threshold for "selective" and its text supports no
    particular one, so this part of the method is underspecified. The OSI distribution is to be
    reported.
'''+s[b:]
open(p,'w').write(s)
E
python tools/claims_check.py claims/goard-2016.yaml paper/10.7554-elife.13764.txt; grep -n -A12 'id: fig1s2' claims/goard-2016.yaml | tail -4; git status --short scripts; ls -la scripts | head -4
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/goard-2016.yaml` with 46 claims, and the checker reports 0 problems. It is not committed.

**Text read**
- I read the eLife version of record as PMC full text (PMC4974053): main text, Methods, and all figure and figure-supplement legends. There is no other supplement.
- The paper links no analysis code, so the criteria rest on the Methods, Results and legends.
- No PDF was supplied, so I saw no figure images.
- From Dryad I read the title, abstract and usage note. The note also shows the name of the deposited file (`Goard_DFF_data.zip`). I opened no file list and no data, and the file's opening comment records this.

**Counts**

| Claims | Quotes | With statistics | With expected values | With a criterion |
|---|---|---|---|---|
| 46 | 46 | 12 | 25 | 46 |

By the archive's description, the dataset holds only the calcium imaging. These 14 claims need other recordings, though whether the dataset has them is for the author to confirm:
- **Photoinhibition behaviour:** 9 claims
- **Silencing recordings and c-Fos histology:** 2 claims
- **Video:** 1 claim
- **V1 silicon-probe recordings:** 1 claim
- **Interneuron imaging:** 1 claim

The V1 orientation-tuning claim needs grating responses that are not part of the task recordings. The d-prime claim rests on 80 behavioural sessions, against 26 imaging sessions.

**Details the paper leaves open, with the readings named**
- **Responsive neurons:** how samples are paired with baseline, whether the 10 samples must be consecutive, which window is tested, and neurons significant in both directions.
- **Preferred trial type and selectivity:** integrated or peak response, which delays, and non-preferred responses of opposite sign.
- **Clustering:** three delays joined or 6 s only, how clusters are named, and the denominator for class shares.
- **Latency:** the density estimate for the first mode, the source of the baseline SD, and which trials are averaged.
- **Delay modulation:** the integration window, and what counts as "high".
- **Figure 5C:** delay activity averaged over the whole delay or its last second.
- **Figure 6A correlations:** per neuron over time, pooled, or across neurons at each time point, plus the time span.
- **Decoding:** neurons pooled across sessions or drawn within one, how the two trial pairs combine, the permutation bound, and the signal used.
- **Dimensionality reduction:** the form of the regression, the number of components, and which axis is kept when they are made orthogonal.
- **Behaviour:** rates of 0 or 1, sessions or mice as the unit, the Bonferroni count, and which laser-off trials are used.

**Inconsistencies in the paper**
- The Figure 4 legend names a signed-rank test for comparisons between separate groups. I used the rank-sum test given in the Results and marked it as a deviation for Figure 4D.
- The Results say V1 preferred go and no-go trials "in roughly equal numbers", but the Discussion gives 65.3% target-preferring.

**Missing from the paper**
- Session counts for Figure 9.
- p-values for Figure 4D and 4E.
- A threshold for calling a V1 neuron orientation selective.
- A test for suppressed units in the V1 recordings.
- A measure of c-Fos reduction.
- A statistic for "uncorrelated" latencies.
- Values shown only in plots (Figures 1C, 3C, 4D and 4E), which are not recorded.

## End of run

16 turns, 5 minutes, $1.76 at API prices, result: success.
