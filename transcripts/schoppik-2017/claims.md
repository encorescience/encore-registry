# schoppik-2017 · claims · run 52060658840

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la paper claims tools | head -80; wc paper/*.txt; grep -n '^#' docs/protocol.md
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md"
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
[... 800 more lines not kept]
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
ls -la paper; cut -c1-6000 paper/*.txt | head -c 48000; cat papers/datasets/schoppik-2017.yaml; grep -n -A6 schoppik papers/keys.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +47900 paper/*.txt | head -c 48000; ls -la paper | tail -5; ls tools
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1523-jneurosci.1711-17.2017.txt",
 "limit": 125
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1523-jneurosci.1711-17.2017.txt",
 "offset": 126
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/datasets/schoppik-2017.yaml; grep -n -B3 -A8 schoppik papers/keys.yaml; ls tools; grep -rl 3372782 --include=* . 2>/dev/null | head
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1523/jneurosci.1711-17.2017
title: Gaze-Stabilizing Central Vestibular Neurons Project Asymmetrically to Extraocular Motoneuron Pools
datasets:
- archive: zenodo
  id: '3372782'
  relation: primary
520-  10.1523/jneurosci.1107-21.2021: ray-2022
521-  10.1523/jneurosci.1198-25.2025: pressler-2025
522-  10.1523/jneurosci.1350-21.2021: fritsche-2022
523:  10.1523/jneurosci.1711-17.2017: schoppik-2017
524-  10.1523/jneurosci.1777-23.2024: rodriguez-2024
525-  10.1523/jneurosci.1787-21.2022: baratham-2022
526-  10.1523/jneurosci.1893-23.2024: namima-2025
527-  10.1523/jneurosci.1962-14.2015: ito-2015
528-  10.1523/jneurosci.1985-18.2019: soda-2019
529-  10.1523/jneurosci.2150-21.2022: lohuis-2022
530-  10.1523/jneurosci.2218-24.2025: gao-2025
531-  10.1523/jneurosci.3013-19.2020: locatelli-2021
[... 61 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/zenodo.json'))
def f(o):
    if isinstance(o,dict):
        if '3372782' in str(o.get('id','')) or '3372782' in str(o.get('identifier','')):
            print({k:v for k,v in o.items() if k in('id','title','name','description','doi','version','paper','papers','notes')}); return
        for v in o.values(): f(v)
    elif isinstance(o,list):
        for v in o: f(v)
f(d)
E
head -60 tools/claims_check.py; head -45 claims/bhogal-2017.yaml; grep -L '^dataset:' claims/*.yaml | wc -l; grep -l 'archive: zenodo' claims/*.yaml | head -3; sed -n 1,40p claims/bianchi-2022.yaml; ls docs | head -50; ls schema* 2>/dev/null
```

```
{'id': '3372782', 'name': 'Gaze-Stabilizing Central Vestibular Neurons Project Asymmetrically to Extraocular Motoneuron Pools', 'doi': '10.5281/zenodo.3372782', 'version': None, 'description': 'ABSTRACT&nbsp;Within reflex circuits, specific anatomical projections allow central neurons to relay sensations to effectors that generate movements. A major challenge is to relate anatomical features of central neural populations, such as asymmetric connectivity, to the computations the populations perform. To address this problem, we mapped the anatomy, modeled the function, and discovered a new behavioral role for a genetically defined population of central vestibular neurons in rhombomeres 5&ndash;7 of larval zebrafish. First, we found that neurons within this central population project preferentially to motoneurons that move the eyes downward. Concordantly, when the entire population of asymmetrically projecting neurons was stimulated collectively, only downward eye rotations were observed, demonstrating a functional correlate of the anatomical bias. When these neurons are ablated, fish failed to rotate their eyes following either nose-up or nose-down body tilts. This asymmetrically projecting central population thus participates in both upward and downward gaze stabilization. In addition to projecting to motoneurons, central vestibular neurons also receive direct sensory input from peripheral afferents. To infer whether asymmetric projections can facilitate sensory encoding or motor output, we modeled differentially projecting sets of central vestibular neurons. Whereas motor command strength was independent of projection allocation, asymmetric projections enabled more accurate representation of nose-up stimuli. The model shows how asymmetric connectivity could enhance the representation of imbalance during nose-up postures while preserving gaze stabilization performance. Finally, we found that central vestibular neurons were necessary for a vital behavior requiring mai
[... 168 more lines not kept]
```

**Agent calls Bash**

```bash
curl -s https://zenodo.org/api/records/3372782 | python -c "
import json,sys
m=json.load(sys.stdin)['metadata']
print(m['title']);print(m.get('description'));print(m.get('version'),m.get('publication_date'),m.get('related_identifiers'),m.get('notes'),m.get('doi'))"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; ls -a claims/schoppik* 2>&1; sed -n 45,110p claims/bianchi-2022.yaml
python - <<'E'
from scipy.stats import wilcoxon, ranksums, spearmanr, t
from itertools import product, combinations
import numpy as np
def sr(n):
    c=np.zeros(n*(n+1)//2+1);c[0]=1
    for i in range(1,n+1):
        d=c.copy(); d[i:]+=c[:-i]; c=d
    return np.minimum(1,2*np.cumsum(c)/2**n)
for n in(5,10,14): print(n,[round(x,5) for x in sr(n)][:30])
def rs(n,m):
    from collections import Counter
    c={(0,0):1}
    for r in range(1,n+m+1):
        d=dict(c)
        for (k,s),v in c.items():
            if k<n: d[(k+1,s+r)]=d.get((k+1,s+r),0)+v
        c=d
    v=np.array([x for (k,s),x in sorted(c.items()) if k==n],float)
    return np.minimum(1,2*np.cumsum(v)/v.sum())
print([round(x,4) for x in rs(5,5)][:13]); print([round(x,3) for x in rs(14,14) if .7<x<.85])
r=.45;n=27;T=r*((n-2)/(1-r*r))**.5;print(2*t.sf(T,n-2))
E
```

**Agent calls Bash**

```bash
grep -il 'simulat' claims/*.yaml | head; sed -n 110,200p claims/bianchi-2022.yaml
```

```
Exit code 1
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
[... 217 more lines not kept]
```

```
claims/aksenov-2026.yaml
claims/alagapan-2016.yaml
claims/alonso-2020.yaml
claims/andrews-2024.yaml
claims/atanas-2023.yaml
claims/athalye-2023.yaml
claims/azimi-2020.yaml
claims/balakrishnan-2025.yaml
claims/baratham-2022.yaml
claims/belal-2026.yaml
    systematically with increasing current injection for all CA1 neurons recorded. DBL values, its
    progression with increasing current injections, and the maximum value (indicated by a dashed
    line in Fig. 1 ) were different in different neurons.
  criterion: DBL per trace as defined in the opening comment (Methods, Modeling), per cell and
    current under the repeat readings there, on the currents at which the trace has a DBL. The
    paper fixes no test of "increased systematically"; the Introduction calls the increase
    "large and transient" and Figure 1 marks each neuron's highest DBL, so a strictly
    monotonic curve is not required. Readings of "increased" for one cell, (a) the DBL at
    the highest current with a DBL exceeds that at the lowest such current, (b) the Spearman
    correlation between current and DBL over the cell's currents (or traces, under the
[... 81 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
s=json.load(open('schemas/claims.schema.json'))
print(json.dumps(s['properties']['claims']['items']['properties']['data'],indent=1)); print(json.dumps(s['$defs'],indent=1)[:3500])
def sr(n):
    N=n*(n+1)//2;c=[0]*(N+1);c[0]=1
    for i in range(1,n+1):
        for s in range(N,i-1,-1): c[s]+=c[s-i]
    o=[];a=0
    for x in c: a+=x;o.append(min(1,2*a/2**n))
    return o
for n in(5,10,14): print(n,[round(x,5) for x in sr(n)][:30])
def rs(n,m):
    c={(0,0):1}
    for r in range(1,n+m+1):
        d=dict(c)
        for (k,s),v in c.items():
            if k<n: d[(k+1,s+r)]=d.get((k+1,s+r),0)+v
        c=d
    v=[x for (k,s),x in sorted(c.items()) if k==n];T=sum(v);a=0;o=[]
    for x in v: a+=x;o.append(min(1,2*a/T))
    return o
print([round(x,4) for x in rs(5,5)][:13]); print([round(x,3) for x in rs(14,14) if .7<x<.85])
E
```

```
{
 "description": "What the claim's test uses: the dataset alone (`dataset`, the default); the dataset with names for its own codes taken from elsewhere (`with_labels`), which counts as the dataset; the dataset with other data from elsewhere (`with_inputs`), which is counted apart; or data the paper deposited in another public archive, which the dataset does not hold (`elsewhere`), counted apart from both. Outside sources that a test uses are listed under `inputs` in the attempt.",
 "enum": [
  "dataset",
  "with_labels",
  "with_inputs",
  "elsewhere"
 ]
}
{
 "expected": {
  "type": "object",
  "additionalProperties": false,
  "required": [
   "quantity",
   "value"
  ],
  "properties": {
   "quantity": {
    "type": "string"
[... 96 more lines not kept]
```

**Agent calls Bash**

```bash
cat > claims/schoppik-2017.yaml <<'E'
# Claims for Schoppik, Bianco, Prober, Douglass, Robson, Li, Greenwood, Soucy, Engert & Schier
# (2017), Journal of Neuroscience, doi:10.1523/JNEUROSCI.1711-17.2017.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-27, protocol as stated in docs/protocol.md.
#
# Text read: the full text in PubMed Central as served by Europe PMC (PMC5700419, open access
# JATS, flattened to paper/10.1523-jneurosci.1711-17.2017.txt): main text, Methods and figure
# legends. The supplement is six movies (Figures 2-1, 2-2, 7-1, 7-2, 9-1, 9-2); their legends are
# in the text and were read, the movies were not seen. No PDF was supplied, so the figures were
# not seen, only their legends and the Results sentences that cite them.
#
# Code: the paper links none. It names "custom MATLAB scripts" for the behavior and LabView
# software for the eye tracking, and gives no address for either, or for the model.
#
# Data the paper used. Larval zebrafish, 2 to 11 days post fertilization (dpf).
# - Anatomy (Figs 1 to 4). Confocal stacks of Tg(-6.7FRhcrtR:gal4VP16) fish on Tg(isl1:GFP); 27
#   singly labeled, traced vestibular neurons (5 to 7 dpf); 20 electroporated wild-type fish with
#   singly labeled neurons; one fish with two neurons traced at 5 and 11 dpf; synaptophysin puncta.
# - Tilts and lesions (Fig 5). Torsional angle of the left eye at 200 Hz, in the dark, with
#   platform velocity and acceleration. 10 cycles of 10 degree steps, 0 to -60, -60 to 60 and back
#   to 0 degrees (positive is nose-down), peak velocity 35 degrees/s, 5 s between steps. Laser
#   ablation of vestibular neurons, before and after, 14 fish (17 less 3 with a range under 10
#   degrees); facial nucleus (nVII) control lesions, 5 fish; nitroreductase (nfsb) and KillerRed
#   (KR) ablation, each against siblings, n = 5.
# - Channelrhodopsin (Fig 7), on the blind atoh7 background. Eye rotation after blue light of 1 us
#   to 100 ms every 5 s; 10 ChR2+ fish, 3 ChR2- siblings, 10 fish before and after ablation, 6 fish
#   with pan-neuronal expression, 27 sparsely labeled fish with their MLF fluorescence.
# - Model (Fig 8). A simulation; no recordings beyond the velocity profile of the step.
# - Swim bladder inflation at 144 hpf after ablation at 72 hpf (Fig 9), counts of fish.
#
# Definitions from the Methods, used by several criteria.
# - Statistics (Experimental design and statistical analysis): medians, with the median absolute
#   deviation (MAD) as spread; Wilcoxon rank sum test between groups (the paper's example is up
#   tilts against down); Wilcoxon signed rank test for a median different from zero (its example is
#   the change after a lesion); p < 0.05. The paper does not say one- or two-sided. The printed
#   p = 1.2e-4 at n = 14 and p = 0.008 at n = 5 are the smallest two-sided exact values of the
#   signed rank test (14 pairs) and rank sum test (5 against 5), so tests here are two-sided, exact.
# - Tilt response (Behavior): eye trace centered, cubic spline interpolation over missed frames,
#   velocity by differentiating, 4-pole low-pass Butterworth filter at 3 Hz; steps with horizontal
#   saccades or tracking failure excluded by hand; a fish's response to a step is the mean over its
#   repeats; gain from the peak eye velocity 375 to 1000 ms after the step starts, over the range
#   30 to -30 degrees ("the first three steps away from the horizontal meridian"). Steady state is
#   the mean eye position over the last 2 s of the step; range is the difference between the most
#   eccentric nose-up and nose-down steady states. Fish with a range under 10 degrees excluded.
# - Light response (Optical activation and analysis): traces processed as for tilts; fish with at
#   least 25 analyzable responses to a stimulus; size is the peak angular rotation over the first
#   2 s; significance compares the median activity in the 200 ms after the stimulus with the 200 ms
#   before it. Positive is eyes-down (Figure 7A legend).
#
# Details the paper leaves open, with the readings the criteria name by these labels.
# - GAIN-NORM, what peak eye velocity is divided by. The Methods equate gain with the peak eye
#   velocity. Readings (a) divided by the nominal peak platform velocity, 35 degrees/s; (b) divided
#   by the measured peak platform velocity of the step. A percent decrease is the same under (a)
#   and for undivided velocity.
# - GAIN-STEPS, which steps. Readings (a) only steps that move away from horizontal, 0 to 30 and 0
#   to -30, three each way, as the parenthesis says (main reading); (b) every step within the range
#   30 to -30, returning steps included.
# - GAIN-POOL, how a fish's steps become one gain. Readings (a) the median over steps, as the paper
#   reports expected values as medians (main reading); (b) the mean over steps.
# - Trial exclusion by hand cannot be repeated. Use the paper's exclusions where the data mark
#   them; otherwise readings (a) all trials and (b) trials without rapid deviations in position,
#   with the threshold stated as an assumption.
# - LIGHT-SIGN, what "peak" is for a response of either sign. Readings (a) the signed value of the
#   largest absolute deviation from the pre-stimulus baseline (main reading); (b) the largest
#   positive (eyes-down) deviation.
# - LIGHT-TEST, the test behind "significant" in one fish is not named. Readings (a) the signed
#   rank test on per-trial differences, after less before, the Methods' test for a median different
#   from zero (main reading); (b) the rank sum test of the after values against the before values.
#
# Model, as the Methods give it: population sizes 30, 42, 70, 105, 140, 168 and 180; 2 to 30 inputs
# per postsynaptic neuron; 80 postsynaptic neurons; rate function is the step's velocity profile
# (peak 35 degrees/s, 1 s) times 2 spikes/degree/s; 1 kHz; Poisson trains with a 2 ms refractory
# period, convolved with a decaying exponential; a random subset of the population summed for each
# postsynaptic neuron; threshold, then a 2 ms refractory period. Output strength is the average
# activity where the rate function is positive; encoding fidelity is the coefficient of
# determination between the rate function and the summed postsynaptic response. Open details.
# - MODEL-TAU. Readings (a) 1.5 s, as printed; (b) 1.5 ms. The Methods say a threshold of 1.8 takes
#   at least four spikes over 4 ms. Four unit spikes 1 ms apart sum to 1.91 and three to 1.78 with
#   1.5 ms, while with 1.5 s two spikes are enough, so the text's own example supports (b).
# - MODEL-THRESHOLD, "the minimum of an input of 1.8% or 95% of the cumulative distribution".
#   Readings (a) the smaller of 1.8 and the 95th percentile of the summed input, as printed; (b) the
#   larger of the two, which is what keeps the response from saturating as inputs increase, the
#   purpose the next sentences give. 1.8 is an absolute input, as the following sentence uses it.
# - MODEL-PROFILE, the shape of the velocity profile. Readings (a) the platform velocity recorded
#   for the steps, if the dataset holds it; (b) a smooth bell-shaped (raised cosine) pulse of 1 s
#   and peak 35 degrees/s, a stated choice.
# - MODEL-FIT, how the summed response is compared with the rate function. Readings (a) at the 1 kHz
#   steps of the model, unsmoothed; (b) both in 10 ms bins, a stated choice. No smoothing is given.
# - The number of repeated simulations is not given; averaging at least 20 per parameter pair is a
#   standard choice.
# Where the model readings disagree, MODEL-TAU (b) with MODEL-THRESHOLD (b) is the combination the
# text's own explanations support best; the outcome under it is then marked as an assumption.
schema_version: 2
paper: doi:10.1523/jneurosci.1711-17.2017
claims:
- id: fig1-labeled-population
  statement: Tg(-6.7FRhcrtR:gal4VP16) drives expression in about 200 neurons in rhombomeres 5 to 7,
    which form a subset of two bilateral vestibular nuclei, the tangential and the medial.
  source: Results, A genetically defined population of brainstem neurons, paragraph 2; Figure 1A to
    1C
  quote: we observed expression in ∼200 neurons that, in aggregate, comprise a subset of two bilateral
    vestibular nuclei
  expected:
    quantity: labeled neurons in rhombomeres 5 to 7
    value: 200
    tolerance: 20
    unit: neurons
  criterion: Labeled somata within rhombomeres 5 to 7, delineated by the rostro-caudal extent of the
    facial nucleus (Results, same sentence), counted in the tangential and medial nuclei. The paper
    does not say how they were counted, in how many fish, or whether 200 is the total of both
    sides. Readings (a) both sides together, as "bilateral" and "in aggregate" suggest; (b) each
    side. Reproduced when the count is within tolerance under one reading.
- id: fig1-axons-reach-niii-and-niv
  statement: Together, the axons of the labeled vestibular neurons cross the midline, ascend along
    the medial longitudinal fasciculus and project to both nIII, near its most ventral
    motoneurons, and nIV.
  source: Results, A genetically defined population of brainstem neurons, paragraphs 2 and 5; Figure
    1D to 1L
  quote: In aggregate, we observed that the axon bundle from these vestibular neurons crosses the
    midline, ascends rostrally along the MLF, and projects to extraocular motor nuclei nIII and nIV
  criterion: A qualitative finding from confocal stacks of Tg(-6.7FRhcrtR:gal4VP16);Tg(UAS-KillerRed);
    Tg(isl1:GFP) fish. Reproduced when the stacks show the labeled bundle crossing the midline and
    branches ending at the isl1:GFP somata of nIV and of the ventral part of nIII (the superior
    rectus motoneurons, the most ventral somata of nIII, Methods, Anatomy).
- id: fig2-majority-project-to-niv
  statement: Of 27 singly labeled vestibular neurons, 23 have a collateral to nIV (nose-up/eyes-down
    type) and the other 4 project exclusively to nIII.
  source: Results, A genetically defined population of brainstem neurons, paragraph 6; Figure 2 and
    its legend
  quote: We found that the overwhelming majority (23 of 27) of labeled vestibular neuron axons had a
    dorsal collateral projecting to nIV
  expected:
  - quantity: traced neurons
    value: 27
    tolerance: 0
    unit: neurons
  - quantity: neurons with a collateral to nIV
    value: 23
    tolerance: 0
    unit: neurons
  - quantity: neurons projecting exclusively to nIII
    value: 4
    tolerance: 0
    unit: neurons
  criterion: Neurons are classed by the presence or absence of a collateral to nIV (Results, same
    paragraph), and only those whose axon can be traced throughout to a distinct cell body count
    (Methods, Anatomy). Counts of the paper's own sample, so they are exact. Partially reproduced
    when the counts differ but more than half of the traced neurons project to nIV.
- id: text-ascending-only
  statement: Of the 27 labeled neurons, 25 have only an ascending axon, and 2 have a bifurcated axon
    that both ascends and descends along the MLF.
  source: Results, A genetically defined population of brainstem neurons, paragraph 6
  quote: The majority of labeled neurons (25 of 27) had only an ascending collateral; the remaining
    two had a bifurcated axon that both ascended and descended along the MLF.
  expected:
  - quantity: neurons with only an ascending axon
    value: 25
    tolerance: 0
    unit: neurons
  - quantity: neurons with an ascending and a descending axon
    value: 2
    tolerance: 0
    unit: neurons
- id: fig3-niv-collateral-stable
  statement: The collateral to nIV that marks a traced vestibular neuron is unchanged between 5 and 11
    dpf.
  source: Results, A genetically defined population of brainstem neurons, paragraph 6; Figure 3
  quote: By examining labeled neurons at two time points (5 and 11 dpf) we found that the
    characteristic collateral projection to nIV in traced vestibular neurons remained unaltered
  criterion: The paper shows two neurons of one fish, traced at 5 and 11 dpf, one with the
    projection to nIV and one without. A claim of absence of change with no test. Reproduced when each
    neuron traced at both ages has the same class, nIV collateral present or absent, at both.
- id: text-electroporated-niv
  statement: In wild-type fish with singly electroporated vestibular neurons, 15 of 20 neurons have a
    branch ascending along the MLF, and 12 of these 15 (80%) have a prominent projection to nIV.
  source: Results, A genetically defined population of brainstem neurons, paragraph 7
  quote: Of 20 electroporated animals with singly labeled neurons in the vestibular nuclei, 15 neurons
    had an ascending branch along the medial longitudinal fasciculus. Twelve of these (80%) had a
    prominent projection to nIV.
  expected:
  - quantity: neurons with an ascending branch, of 20 animals
    value: 15
    tolerance: 0
    unit: neurons
  - quantity: ascending neurons with a projection to nIV
    value: 12
    tolerance: 0
    unit: neurons
- id: fig4-presynaptic-puncta
  statement: Synaptophysin-labeled presynaptic puncta of the labeled neurons lie close to the
    somata and dendrites of superior oblique and superior rectus motoneurons.
  source: Results, A genetically defined population of brainstem neurons, paragraph 8; Figure 4
  quote: We confirmed the presence of presynaptic puncta proximal to the soma and dendrites of SO and
    SR motoneurons
  criterion: A qualitative finding from stacks of Tg(-6.7FRhcrtR:gal4VP16);Tg(5xUAS:sypb-GCaMP3) fish
    with motoneurons filled retrogradely from the orbit. Reproduced when puncta are seen next to
    filled motoneurons of both nIV (superior oblique) and nIII (superior rectus). The paper gives no
    distance or count.
- id: fig5b-vestibular-ablation-gain
  statement: Laser ablation of the labeled vestibular neurons nearly eliminates the vestibulo-ocular
    reflex to nose-up and to nose-down tilts, with a median decrease in gain of 94.5% in 14 fish.
  source: Results, Labeled vestibular neurons are collectively necessary, paragraph 1; Figure 5B
  quote: "Ablations eliminated nearly the entire response to body tilts (both nose-up and nose-down): the
    median decrease in vestibulo-ocular reflex gain was 94.5 ± 3.5%"
  statistics:
  - test: Wilcoxon signed rank test (named in the Methods for the change after a lesion)
    p: 0.00012
    n: 14 fish, before and after ablation
  expected:
    quantity: median decrease in gain, percent of the gain before the lesion
    value: 94.5
    tolerance: 3.5
    unit: percent
  criterion: Gain per fish before and after the lesion as in the opening comment (Methods, Behavior),
    for the 14 fish kept after excluding those with a range under 10 degrees (Methods, Lesions).
    The Methods define the decrease as the median gain before less the median gain after, over the
    median gain before. Readings of those medians (a) over a fish's steps, giving one percentage per
    fish whose median and MAD are 94.5 and 3.5 (main reading, as a spread is reported); (b) over
    fish, giving one percentage. GAIN-STEPS and GAIN-POOL are run under their readings, and GAIN-NORM
    where it matters. Reproduced when, under one reading, the decrease is within tolerance (the
    paper's MAD), the signed rank test of the change over fish has p < 0.05, and the same test has
    p < 0.05 for nose-up and for nose-down steps taken apart. Partially reproduced when the tests
    hold and the decrease is outside tolerance.
- id: text-postlesion-up-down-equal
  statement: After ablation of the vestibular neurons the remaining gain does not differ between
    nose-up (0.0165) and nose-down (0.02) rotations.
  source: Results, Labeled vestibular neurons are collectively necessary, paragraph 2
  quote: We saw no difference ( p = 0.77) in the postlesion gain for nose-up (0.0165 ± 0.0135) and
    nose-down (0.02 ± 0.0135) body rotations.
  statistics:
  - test: Wilcoxon rank sum test (named in the Methods for up against down tilts)
    p: 0.77
    n: 14 fish
  expected:
  - quantity: median gain after the lesion, nose-up
    value: 0.0165
    tolerance: 0.0135
  - quantity: median gain after the lesion, nose-down
    value: 0.02
    tolerance: 0.0135
  criterion: A claim of absence, judged on the paper's test, the rank sum test at p < 0.05 of the
    fish's nose-up gains against their nose-down gains after the lesion. The Methods name this test
    for "up tilts vs down". Gains as in fig5b-vestibular-ablation-gain, in the main reading of
    GAIN-STEPS and GAIN-POOL, and GAIN-NORM (a). Reproduced when the test finds no difference and both
    medians are within tolerance (the paper's MADs); partially reproduced when there is no difference
    but a median is outside. The other readings, and a signed rank test paired by fish, are shown
    as variants.
  depends_on:
  - fig5b-vestibular-ablation-gain
- id: fig5c-facial-lesion-gain
  statement: Control lesions of somata in the adjacent facial nucleus do not change the gain of the
    vestibulo-ocular reflex systematically.
  source: Results, Labeled vestibular neurons are collectively necessary, paragraph 2; Figure 5C
  quote: control lesions of somata in the adjacent facial nucleus (nVII) produced no systematic change
    in the gain ( n = 5, 38.5 ± 24.5%, p = 0.41)
  statistics:
  - test: Wilcoxon signed rank test (named in the Methods for the change after a lesion)
    p: 0.41
    n: 5 fish, before and after the lesion
  expected:
    quantity: median change in gain, percent of the gain before the lesion
    value: 38.5
    tolerance: 24.5
    unit: percent
  criterion: A claim of absence, judged on the signed rank test at p < 0.05 of the change in gain,
    computed as in fig5b-vestibular-ablation-gain in its main readings. Reproduced when the test
    finds no change; not reproduced when it does. Two things are open. (1) The sign of 38.5%.
    Readings (a) a decrease, as the Methods define the change; (b) an unsigned change, the median of
    the absolute percentages. The number is reported against both and does not decide the outcome.
    (2) What the test ran on. With 5 fish the two-sided exact signed rank test cannot give 0.41 (its
    nearest values are 0.3125 and 0.4375) and cannot give p < 0.05 at all (its smallest is 0.0625), so
    the paper's test had other units or another form. The test on nose-up and nose-down gains as
    separate values (n = 10) is shown as a variant, and the notes say that 5 fish give the test no
    power.
- id: fig5c-facial-lesion-range
  statement: Control lesions of the facial nucleus do not change the range of the vestibulo-ocular
    reflex systematically.
  source: Results, Labeled vestibular neurons are collectively necessary, paragraph 2
  quote: produced no systematic change in the gain ... or the range (31 ± 52%, p = 0.44
  statistics:
  - test: Wilcoxon signed rank test (named in the Methods for the change after a lesion)
    p: 0.44
    n: 5 fish, before and after the lesion
  expected:
    quantity: median change in range, percent of the range before the lesion
    value: 31
    tolerance: 52
    unit: percent
  criterion: A claim of absence, judged on the signed rank test at p < 0.05 of the change in range
    over the 5 fish. Range is the difference between the most eccentric nose-up and nose-down
    steady-state angles, each the mean eye position over the last 2 s of a step (Methods, Behavior),
    over all steps from -60 to 60 degrees, as the restriction to 30 degrees is stated for gain only.
    Reproduced when the test finds no change; not reproduced when it does. The sign of 31% is open as
    in fig5c-facial-lesion-gain, and the number is reported without deciding the outcome. The
    smallest p-value the test can give with 5 fish is 0.0625, which the notes say.
- id: fig5d-nitroreductase-ablation
  statement: After metronidazole, the vestibulo-ocular reflex is impaired in larvae that express
    nitroreductase in the labeled neurons compared with siblings that do not.
  source: Results, Labeled vestibular neurons are collectively necessary, paragraph 3; Figure 5D by
    its legend (the text cites Figure 5C)
  quote: After exposure to metronidazole, the vestibulo-ocular reflex was significantly impaired in
    larvae that expressed nfsb compared with their siblings that did not ( n = 5, p = 0.008
  statistics:
  - test: Wilcoxon rank sum test (named in the Methods for differences between groups)
    p: 0.008
    n: n = 5
  criterion: Gain per fish as in the opening comment, rank sum test of nfsb-expressing larvae against
    their siblings. "n = 5" is read as 5 fish in each group, since 0.008 is the exact two-sided
    p-value of complete separation of 5 against 5. Reproduced when p < 0.05 with the lower median gain
    in the nfsb group, under the readings of GAIN-STEPS and GAIN-POOL.
- id: fig5d-killerred-ablation
  statement: After green light on the hindbrain, the vestibulo-ocular reflex is impaired in larvae that
    express KillerRed in the labeled neurons compared with similarly exposed siblings.
  source: Results, Labeled vestibular neurons are collectively necessary, paragraph 3; Figure 5D by
    its legend (the text cites Figure 5C)
  quote: After exposing the hindbrain to green light, the vestibulo-ocular reflex was significantly
    impaired in larvae that expressed Killer Red compared with similarly exposed siblings ( n = 5, p =
    0.008
  statistics:
  - test: Wilcoxon rank sum test (named in the Methods for differences between groups)
    p: 0.008
    n: n = 5
  criterion: As fig5d-nitroreductase-ablation, for KillerRed larvae against siblings exposed to the
    same light. The legend names one wild-type sibling group (WT) beside nfsb and KR, so it is open
    whether each had its own. Readings (a) each its own siblings, as the text says (main reading); (b)
    one shared group. Reproduced when p < 0.05 with the lower median gain in the KillerRed group.
- id: text-saccades-spared
  statement: After ablation of the vestibular neurons, horizontal saccades and spontaneous jaw
    movements remain as in normal fish.
  source: Results, Labeled vestibular neurons are collectively necessary, paragraph 1; Methods, Lesions
  quote: Following ablation, qualitative observation revealed that horizontal eye saccades and
    spontaneous jaw movements were present as in normal fish.
  criterion: An observation under a stereomicroscope in every lesioned fish (Methods, Lesions), with no
    measure. Reproduced when the data hold, for each lesioned fish, a record or video in which both
    movements are present.
- id: fig7a-activation-eyes-down
  statement: In every fish with channelrhodopsin in the labeled neurons (n = 10), blue light rotates
    the eyes downward, as if the nose had moved up.
  source: Results, Labeled vestibular neurons, collectively activated, rotate the eyes down, paragraph
    3; Figure 7A
  quote: Strikingly, in every transgenic fish tested, the eyes rotated downward in response to blue
    light flashes, as if the nose of the fish had moved up.
  criterion: Peak angular rotation over the first 2 s after the flash (Methods, Optical activation and
    analysis), for each ChR2+ fish with at least 25 analyzable responses. The stimulus at which
    direction is judged is open. Readings (a) the 100 ms flash, the longest and the one shown in
    Figure 7B (main reading); (b) every duration at which the fish responds significantly
    (LIGHT-TEST). Peak as in LIGHT-SIGN (a), since (b) cannot be negative. Reproduced when the
    fish's median peak is eyes-down in every fish; partially reproduced when it is in more than
    half.
- id: fig7a-scales-with-duration
  statement: The size of the evoked eye rotation grows with the duration of the light flash, with a
    peak response of 45 degrees/s.
  source: Results, Labeled vestibular neurons, collectively activated, rotate the eyes down, paragraph
    3; Figure 7A
  quote: Across fish ( n = 10), the amplitude of eye rotation ( Fig. 7 A , black line) scaled with the
    duration of the light flash, with a peak response of 45°/s.
  expected:
    quantity: peak response, median across fish
    value: 45
    tolerance: 4.5
    unit: degrees/s
  criterion: Peak rotation per fish and duration (Methods, Optical activation and analysis), summarized
    across fish by the median (Figure 7A legend). No test of "scaled" is given. Readings (a) the
    Spearman correlation of duration with the median across fish is positive at p < 0.05, the
    correlation the paper uses for Figure 7D; (b) the medians never fall as duration grows and the
    longest exceeds the shortest. The 45 is printed as a velocity, while the Methods and the legend
    of 7A measure an angle. Readings (a) the peak eye velocity, in degrees/s, as printed; (b) the
    peak rotation, in degrees. For each, it is the median across fish at the duration where that is
    largest, or the largest value of any fish. Reproduced when the growth holds and 45 is matched
    under one reading; partially reproduced when only the growth holds.
- id: fig7a-controls-no-response
  statement: Siblings without channelrhodopsin (n = 3) do not respond to the light flashes.
  source: Results, Labeled vestibular neurons, collectively activated, rotate the eyes down, paragraph
    3; Figure 7A
  quote: Crucially, control siblings ( n = 3) not expressing ChR2 did not respond to light flashes
  criterion: A claim of absence. The paper's test of a response compares, within a fish, the median
    activity in the 200 ms after the stimulus with the 200 ms before it, at p < 0.05 (Methods, Optical
    activation and analysis, and Experimental design), by LIGHT-TEST (a), with (b) as a variant. It is
    applied to the longest flash, 100 ms. Reproduced when none of the 3 fish responds; not reproduced
    when any does. The median peak rotation at every duration is reported beside that of the ChR2+
    fish.
- id: fig7b-ablation-abolishes
  statement: Laser ablation of the channelrhodopsin-expressing vestibular neurons abolishes the
    light-evoked eye rotation (n = 10).
  source: Results, Labeled vestibular neurons, collectively activated, rotate the eyes down, paragraph
    3; Figure 7B
  quote: Laser-mediated ablation of vestibular neurons abolished the light-evoked eye rotation ( n =
    10, Fig. 7 B ).
  criterion: Responses to the 100 ms flash (Figure 7B legend) in the same fish before and after the
    ablation. No test is reported. From the Methods, (1) the signed rank test of the change in peak
    rotation over fish, and (2) the signed rank test over fish of the response after the lesion, as
    the median in the 200 ms after the flash less that in the 200 ms before. Reproduced when (1) shows
    a decrease at p < 0.05 and (2) finds no response at p < 0.05; partially reproduced when (1) holds and
    a response remains. The percent decrease of the median peak is reported.
- id: text-no-vertical-component
  statement: The light-evoked eye rotation has no systematic vertical component.
  source: Results, Labeled vestibular neurons, collectively activated, rotate the eyes down, paragraph
    3
  quote: We observed no systematic vertical component to the eye's rotation.
  criterion: A claim of absence with no measure or test in the paper. The tracking gives torsional
    angle only (Methods, Behavior), so vertical movement could only be read from the eye videos.
    Vertical is the direction set by superior against inferior muscles (Results, same section,
    paragraph 2). If videos or a vertical trace are available, the Methods' test applies, the signed
    rank test over fish of the vertical displacement after the flash. Reproduced when p is not below
    0.05; not reproduced when it is. Open are the displacement measure (centroid of the eye or of a
    tracked feature) and its window, for which the readings are the 200 ms after the flash and the
    peak over the first 2 s, as for torsion.
- id: fig7c-panneuronal-eyes-down
  statement: With channelrhodopsin in all neurons, light on the region of the vestibular nucleus also
    rotates the eyes downward, in all 6 fish.
  source: Results, Labeled vestibular neurons, collectively activated, rotate the eyes down, paragraph
    4; Figure 7C
  quote: In all fish tested ( n = 6), we evoked downward eye rotations in the torsional plane
    corresponding to nose-up tilts
  criterion: Each fish's average response to the 100 ms flash (Figure 7C legend), peak over the first 2 s
    (Methods). The legend and Movie 7-2 say that one fish's trace has a downward lobe where the
    tracker failed on a nasal movement, before the torsional response shows. So LIGHT-SIGN (a) and (b)
    are both run, and for that fish the sign is also taken after the lobe. Reproduced when all 6 fish
    are eyes-down, allowing that one fish to be judged after its lobe; partially reproduced when 4 or
    5 are.
- id: text-panneuronal-smaller
  statement: The downward rotation evoked by activating all neurons is smaller than that evoked by
    activating the labeled vestibular neurons alone.
  source: Discussion, paragraph 2; Figure 7B and 7C
  quote: it could explain the smaller downward eye movement we saw after collective activation of all
    neurons
  criterion: No number or test is given. Peak rotation over the first 2 s for the 100 ms flash in the 6
    pan-neuronal fish against the fish of Figure 7B before the lesion (n = 10), by the Methods' rank
    sum test between groups. Reproduced when the pan-neuronal median is lower at p < 0.05; partially
    reproduced when it is lower without reaching p < 0.05, as the paper claims no significance.
  depends_on:
  - fig7c-panneuronal-eyes-down
- id: text-sparse-fish-niv-collaterals
  statement: Of 27 sparsely labeled fish, 12 express channelrhodopsin in vestibular neurons, and all 12
    have labeled neurons with axon collaterals to nIV.
  source: Results, Labeled vestibular neurons, collectively activated, rotate the eyes down, paragraph
    5
  quote: Of 27 sparsely labeled fish, 12 had expression in vestibular neurons. As expected from the
    uneven anatomy, all 12 had neurons with axon collaterals to nIV.
  expected:
  - quantity: sparsely labeled fish
    value: 27
    tolerance: 0
    unit: fish
  - quantity: fish with expression in vestibular neurons
    value: 12
    tolerance: 0
    unit: fish
  - quantity: of these, fish with collaterals to nIV
    value: 12
    tolerance: 0
    unit: fish
- id: fig7d-sparse-activation
  statement: Light evokes a significant downward eye movement in 10 of the 12 fish with sparse
    expression in vestibular neurons, of 0.23 degrees.
  source: Results, Labeled vestibular neurons, collectively activated, rotate the eyes down, paragraph
    5; Figure 7D
  quote: we could evoke significant downward eye movements in 10 of 12 fish (0.23 ± 0.16°, p < 0.05
    relative to baseline for each fish
  expected:
  - quantity: fish with a significant downward response, of 12
    value: 10
    tolerance: 1
    unit: fish
  - quantity: median evoked rotation
    value: 0.23
    tolerance: 0.16
    unit: degrees
  criterion: Per fish, median activity in the 200 ms after the stimulus against the 200 ms before, at
    p < 0.05 (Methods, Optical activation and analysis), under both LIGHT-TEST readings. The flash
    duration is not given for these fish; the 100 ms flash of Figure 7B and 7C is the main reading, and
    the longest one each fish has is the other. The 0.23 can be read as the median over (a) the 10
    responding fish or (b) all 12, and the size as (a) the peak over the first 2 s ("evaluated and
    reported as above") or (b) the difference of the 200 ms medians. Reproduced when the count and,
    under one reading, the size are within tolerance (10% of the count; the paper's MAD).
- id: fig7d-mlf-predicts-response
  statement: Across the 27 sparsely labeled fish, the fluorescence of the MLF projection, an estimate
    of channelrhodopsin expression, predicts the size of the evoked eye rotation.
  source: Results, Labeled vestibular neurons, collectively activated, rotate the eyes down, paragraph
    5; Figure 7D
  quote: the intensity of the projection in the MLF, an estimate of ChR2 expression, predicted the
    magnitude of the evoked response (Spearman's rank correlation coefficient = 0.45, p = 0.02, n = 27)
  statistics:
  - test: Spearman's rank correlation
    statistic: rho = 0.45
    p: 0.02
    n: 27 fish
  expected:
    quantity: Spearman's rank correlation coefficient
    value: 0.45
    tolerance: 0.045
  criterion: MLF fluorescence is the summed intensity of the projection from behind nIV to rhombomere 4,
    in one image summing the slices that contain it, divided by the summed fluorescence of a region
    between the branches of the MLF (Methods, Optical activation and analysis). Evoked rotation per
    fish as in fig7d-sparse-activation, under both readings of its size. Reproduced when, under one
    reading, the coefficient is within tolerance and p < 0.05; partially reproduced when it is
    positive with p < 0.05 but outside tolerance.
- id: fig8c-output-independent-of-population
  statement: In the model, the strength of motoneuron output is set by the number of inputs per
    motoneuron and does not depend on the size of the vestibular population.
  source: Results, A simple model shows how biased vestibular populations, paragraph 2; Figure 8C
  quote: the key variable that determines the magnitude of motoneuron activity is the number of inputs
    per motoneuron, not the size of the vestibular population from which it is derived
  criterion: The model as in the opening comment (Methods, Model), run over all population sizes and 2
    to 30 inputs. Output strength is the average postsynaptic firing rate where the rate function is
    positive. The paper gives no test, so the rule states its comparison. Reproduced when the largest
    difference in output strength between population sizes, at any fixed number of inputs, is less
    than the smallest difference across numbers of inputs, at any fixed population size; partially
    reproduced when this holds for the medians of those differences only. Run under the MODEL-TAU,
    MODEL-THRESHOLD and MODEL-PROFILE readings.
- id: fig8c-output-saturates-with-inputs
  statement: In the model, a motoneuron's firing rate rises asymptotically with the number of
    vestibular inputs onto it.
  source: Results, A simple model shows how biased vestibular populations, paragraph 3; Figure 8C
  quote: increasing the number of vestibular inputs onto a single motoneuron increased its firing rate
    asymptotically
  criterion: Output strength as in fig8c-output-independent-of-population, averaged over population sizes,
    against 2 to 30 inputs. No test is given. "Asymptotically" is read as a rise that slows.
    Reproduced when the Spearman correlation of inputs with output strength is positive at p < 0.05 and
    the rise from 2 to 16 inputs exceeds the rise from 16 to 30, the two halves of the paper's
    range; partially reproduced when only the first holds. Same model readings.
- id: fig8b-small-population-temporal-structure
  statement: In the model, motoneurons driven by a small vestibular population show shared temporal
    structure in their activity, unlike those driven by a large one.
  source: Results, A simple model shows how biased vestibular populations, paragraph 4; Figure 8B
  quote: Temporal structure emerges in the activity patterns of postsynaptic neurons derived from small
    population sizes ( Fig. 8 B ). This similarity across motoneuron activity patterns reflected the
    coincidence of a limited set of inputs
  criterion: Figure 8B shows one simulation each for populations of 30 and 180; the number of inputs is not
    given. The paper has no measure of the similarity, so one is stated here, the mean pairwise
    correlation of the 80 postsynaptic spike trains (in 10 ms bins, a stated choice, with 1 ms as a
    variant). Reproduced when it is higher for 30 than for 180 neurons at every number of inputs from
    2 to 30 at which both fire; partially reproduced when it is at more than half of them. Same model
    readings.
- id: fig8d-larger-population-encodes-better
  statement: In the model, larger vestibular populations let motoneuron output explain more of the
    variance in the input rate function than smaller ones, by an amount that varies with the number of
    inputs.
  source: Results, A simple model shows how biased vestibular populations, paragraph 4; Figure 8D
  quote: Larger populations were indeed better than smaller populations, and performance varied with the
    precise number of presynaptic inputs
  criterion: Encoding fidelity is the coefficient of determination between the rate function and the
    summed postsynaptic response (Methods, Model). No test is given. Reproduced when the fidelity
    averaged over 2 to 30 inputs rises with population size (Spearman correlation over the seven sizes
    positive at p < 0.05) and is higher for 180 than for 30 neurons at more than half of the input
    numbers; partially reproduced when only 180 against 30 holds. The range of fidelity across input
    numbers is reported. The legend prints R and the text R squared; R squared is used, and the
    ordering is the same for a positive R. Run under all four model readings, MODEL-FIT included.
- id: text-basal-activity-keeps-advantage
  statement: Adding basal activity of 15% of the peak response to the model lowers the variance
    explained, but larger populations still represent the input better.
  source: Results, A simple model shows how biased vestibular populations, paragraph 4
  quote: Adding a basal level of activity equal to 15% of the peak response decreased R 2 but did not
    change the finding that larger populations were better at representing the input function.
  criterion: As fig8d-larger-population-encodes-better, with basal activity added. Where it is added is
    open. Readings (a) to the presynaptic rate function, as 15% of its peak (main reading); (b) to the
    postsynaptic activity, as random spikes at 15% of its peak rate. Reproduced when R squared averaged
    over the parameter grid is lower than without basal activity and the criterion of
    fig8d-larger-population-encodes-better still holds; partially reproduced when only one does. The
    window is where the original rate function is positive, as in the Methods.
  depends_on:
  - fig8d-larger-population-encodes-better
- id: fig9-early-laser-ablation-swim-bladder
  statement: Laser ablation of the vestibular neurons at 72 hpf, before the swim bladder inflates,
    leaves only 1 of 9 fish with an inflated swim bladder at 144 hpf, against 40 of 42 control
    siblings.
  source: Results, Premotor vestibular neurons are necessary for a vital and asymmetric postural
    behavior, paragraph 2; Figure 9
  quote: Only 1 of 9 lesioned fish (example in Fig. 9-1 ) had an inflated swim bladder, compared with 40
    of 42 control siblings
  expected:
  - quantity: lesioned fish with an inflated swim bladder, of 9
    value: 1
    tolerance: 0
    unit: fish
  - quantity: control siblings with an inflated swim bladder, of 42
    value: 40
    tolerance: 0
    unit: fish
- id: text-early-nitroreductase-swim-bladder
  statement: Chemogenetic ablation of the vestibular neurons at 72 hpf leaves only 1 of 36
    double-transgenic fish with an inflated swim bladder and alive, against 36 of 36 nonexpressing
    siblings.
  source: Results, Premotor vestibular neurons are necessary for a vital and asymmetric postural
    behavior, paragraph 3
  quote: only 1 of 36 double-transgenic fish inflated their swim bladder and survived, whereas 36 of 36
    of their nonexpressing siblings did
  expected:
  - quantity: double-transgenic fish that inflated the swim bladder and survived, of 36
    value: 1
    tolerance: 0
    unit: fish
  - quantity: nonexpressing siblings that did, of 36
    value: 36
    tolerance: 0
    unit: fish
- id: text-late-ablation-swim-bladder-normal
  statement: Fish that lose the vestibular neurons after the swim bladder has inflated keep normal swim
    bladders.
  source: Results, Premotor vestibular neurons are necessary for a vital and asymmetric postural
    behavior, paragraph 3
  quote: fish with postinflation loss of vestibular neurons (e.g., Fig. 5 ) maintain normal swim bladders
  criterion: An observation with no count or test. The paper points to the fish of Figure 5, ablated at 4
    to 5 dpf (Methods, Lesions). Reproduced when the data hold a record or images of these fish after
    the lesion and all have an inflated swim bladder. How long after the lesion they were examined is
    not given.
E
python tools/claims_check.py claims/schoppik-2017.yaml paper/10.1523-jneurosci.1711-17.2017.txt
grep -nE '—|\brather\b' claims/schoppik-2017.yaml
python - <<'E'
import yaml
c=yaml.safe_load(open('claims/schoppik-2017.yaml'))['claims']
print(len(c),*[sum(k in x for x in c) for k in('quote','statistics','criterion','expected')])
print([x['id'] for x in c if 'criterion' not in x])
import math
for tau in(1.5,): print([sum(math.exp(-i/tau) for i in range(n)) for n in(3,4)])
E
git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

Every quote passes. I'm making two wording fixes: the header's author list isn't in the supplied text, and one model rule is ambiguous.

**Agent calls Bash**

```bash
python - <<'E'
p='claims/schoppik-2017.yaml'
s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
r("""# Claims for Schoppik, Bianco, Prober, Douglass, Robson, Li, Greenwood, Soucy, Engert & Schier
# (2017), Journal of Neuroscience, doi:10.1523/JNEUROSCI.1711-17.2017.
""","""# Claims for Schoppik et al. (2017), Journal of Neuroscience, doi:10.1523/jneurosci.1711-17.2017.
""")
r("""Reproduced when the largest
    difference in output strength between population sizes, at any fixed number of inputs, is less
    than the smallest difference across numbers of inputs, at any fixed population size; partially
    reproduced when this holds for the medians of those differences only.""","""Two ranges
    (largest less smallest output strength) are taken, one over the population sizes at each fixed
    number of inputs, and one over the numbers of inputs at each fixed population size. Reproduced
    when the largest range over population sizes is less than the smallest range over inputs;
    partially reproduced when only the medians of the two sets of ranges are in that order.""")
open(p,'w').write(s)
E
python tools/claims_check.py claims/schoppik-2017.yaml paper/10.1523-jneurosci.1711-17.2017.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/schoppik-2017.yaml` with 32 claims. The quote checker passes with no problems.

**Text read**
- I read the full text from Europe PMC (PMC5700419, JATS), with the Methods and all figure legends.
- The supplement is six movies. I read their legends but did not see the movies.
- No PDF was supplied, so I did not see the figures.
- The paper links no code. It mentions custom MATLAB and LabView software without an address.
- From the archive I read only the title and description, which repeats the abstract and does not say what the files hold.

**Counts**

| | Claims |
|---|---|
| Total | 32 |
| With a quote | 32 |
| With statistics | 7 |
| With a criterion | 27 |
| With expected values | 14 |

The five claims without a criterion are exact counts, settled by their expected values.

**Details the paper leaves open, with the readings named**
- **Reflex gain:**
  - divided by the nominal or the measured platform velocity
  - only steps away from horizontal, or every step within ±30°
  - median or mean over steps
  - percent decrease taken per fish or from group medians
  - trials excluded by hand: all trials, or a stated threshold, where the data do not mark the exclusions
- **Light responses:**
  - sign of the "peak"
  - the test within each fish (signed rank or rank sum)
  - flash duration for the sparsely labeled fish
  - whether 0.23° is the median of 10 or 12 fish
- **"45°/s" (Fig 7A):** a velocity as printed, or an angle as the Methods measure it.
- **Facial nucleus control lesions:** the sign of the 38.5% and 31% changes is not given.
- **KillerRed controls:** their own siblings, or one group shared with nitroreductase.
- **Model:**
  - Time constant: 1.5 s as printed, or 1.5 ms, which is what the paper's own four-spike example fits.
  - Threshold: the minimum as printed, or the maximum, which fits its stated purpose.
  - Also open: the velocity profile, the binning of the fit, and where the 15% basal activity is added.
- **Labeled neurons:** whether "about 200" counts both sides or each side.

**Inconsistencies in the paper**
- The facial nucleus gain result (p = 0.41, n = 5) cannot come from an exact signed rank test on 5 fish. That test also cannot reach p < 0.05 with 5 fish, so these two "no change" claims have no power.
- The text cites Figure 5C for the nitroreductase and KillerRed results, but the legend puts them in 5D.

**Missing from the paper**
- There is no measure or test for "no systematic vertical component".
- There are no tests for the model comparisons, so those criteria use rules I stated, each marked as such in the file.
- "Scaled with duration", "abolished" and the smaller pan-neuronal response also have no reported test. Their criteria use the paper's general statistics section or its correlation test, plus an ordering rule I stated for "scaled".

## End of run

16 turns, 4 minutes, $1.61 at API prices, result: success.
