# day-2011 · recorder · run 51701969202

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; ls -t summaries | head; python tools/readme_row.py day-2011; ls -la transcripts/day-2011 attempts/day-2011*; wc claims/day-2011.yaml attempts/day-2011-01.yaml transcripts/day-2011/*report.md; grep -n 'am-1"' targets/dandisets.json
```

```
<persisted-output>
Output too large (38.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8ae35c36-1a95-4daf-87f5-0c0ccea907fa/tool-results/blmab3e29.txt

Preview (first 2KB):
== docs/pilot-notes/adams-2017-01.md
# adams-2017, Adams et al. 2017

Three claims reproduced on the dataset and seven not reproduced; the four
claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
`with_inputs`) are counted apart, with one reproduced and three not
reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
`table3-analysis-subset`, that a PD participant with an empty Impact field
counts as Mild, and `individual-features-unreliable` and
`under-400-words-sufficient`, on the readings and cleaning used where the
criterion fixes only the evaluation scheme. The first verification round
agreed with 14 of the 15 outcomes and gave `group-b-subset` as blocked where
the record had not reproduced; the author took it. The second round agreed
with all 15, and nothing was proposed after it, so there was no third round.
It pins version 1.0.0, the only version. The paper, Adams, "High-accuracy
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/day-2011.yaml; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(x):
    if isinstance(x,dict):
        if any(isinstance(v,str) and v.lower() in('crcns:am-1','am-1') for v in x.values()): print(json.dumps(x,indent=1))
        for k,v in x.items():
            if k.lower() in('crcns:am-1','am-1'): print(k,json.dumps(v,indent=1))
            w(v)
    elif isinstance(x,list):
        for v in x: w(v)
w(d)
E
```

```
<persisted-output>
Output too large (40.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8ae35c36-1a95-4daf-87f5-0c0ccea907fa/tool-results/ba88vfvfz.txt

Preview (first 2KB):
# Claims for Day, Kerrigan, Aoki & Nick (2011), J Neurophysiol 106:3205-3215, on CRCNS am-1.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
# protocol as stated in docs/protocol.md. The writer did not look at the dataset's data or files.
# Its description (paper/am-1.data-description.txt) was read, including the table there that lists
# sessions, birds, ages, identified units and antidromic latencies. No claim, expected value or
# criterion comes from it.
#
# Text read: the version of record, as a text extraction of the publisher's PDF, with the PDF.
# The extraction prints "<", ">", "=", "+/-" and Greek letters as a replacement glyph. They were
# read from rendered PDF pages 2 to 9, and quotes are cut around them. The paper refers to no
# supplement.
#
# Code read: none. The paper links no analysis code of its own. It names MClust 3.5
# (A. D. Redish) and KlustaKwik (K. Harris) for spike sorting and otherwise says "custom software".
#
# Data the paper used. Male zebra finches under urethane anesthesia, head-fixed. HVC of the right
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/day-2011-01.yaml
```

```
<persisted-output>
Output too large (55.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8ae35c36-1a95-4daf-87f5-0c0ccea907fa/tool-results/bvrhpl4kc.txt

Preview (first 2KB):
schema_version: 3
id: day-2011-01
datasets:
- archive: crcns
  id: am-1
  version: unversioned
  doi: 10.6080/K0SF2T3M
  relation: primary
paper: doi:10.1152/jn.00468.2011
date: 2026-12-22
entry: day-2011
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
for f in transcripts/day-2011/*report.md; do echo "=== $f"; cat $f; done; for f in $(git log --diff-filter=A --name-only --format= -- summaries | head -n 3); do echo "== $f"; cat $f; done
```

```
<persisted-output>
Output too large (38.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8ae35c36-1a95-4daf-87f5-0c0ccea907fa/tool-results/blsgrlyfw.txt

Preview (first 2KB):
=== transcripts/day-2011/author-report.md
The day-2011 attempt is finished through step 6. The full run and check pass with 0 errors, and the handover is in `executed/day-2011/handover/`. I have not verified my own work or committed anything.

## 1. Outcomes
There are 22 claims: 11 reproduced, 6 partially reproduced, 1 not reproduced and 4 blocked. "(A)" marks an outcome that rests on an assumption.

| Claim | Outcome | Measured (paper) |
|---|---|---|
| results-antidromic-yield | blocked, data missing | needs all 41 birds |
| results-final-sample | partially (A) | 13 units, 6 HVCX, 7 HVCRA, 9 animals (12, 5, 7, 9) |
| results-units-and-sessions | partially (A) | 127 units, 12 sessions, 4 to 21 each (134, 12, 5 to 21) |
| fig2-hvcx-ensemble | partially | 21 units (15) |
| fig3-hvcra-ensemble | partially | 17 units (15) |
| fig4-hvcra-burst-captured | reproduced (A) | 4 of 4 bursts complete |
| results-hvcra-burst-rate | blocked, methods underspecified | no named reading gives 248 ± 121 Hz |
| fig5a-example-latency | reproduced | 8.09 ms, 120 us (8.09, 119) |
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8ae35c36-1a95-4daf-87f5-0c0ccea907fa/tool-results; head -c 29000 $D/blmab3e29.txt | tail -c 27000
```

```
192 combinations under any seed: the best is 83.0% accuracy (AUC 0.90), and
only in schemes where test participants enter the fitting; with
pre-processing inside the folds accuracy is at most 58.5% (AUC 0.53). The
same biased schemes give median accuracies of 78% to 81% on random features.
The latency, ensemble, LDA, weight, single-feature and 400-word claims fail
under the every-reading rule, and the single-feature comparison cannot tell
features apart, as the ensemble is below the 62.3% of calling everyone
non-PD. Group B gives at most 75.9% accuracy and AUC 0.635 in 256
combinations under the claim seed, and the clinician and combined abstract claims fail. The two
Welch ANOVAs (Figs 7 and 9) reproduce only when P_PD is grouped by predicted
class, cut from P_PD itself, which gives a large F by construction (118 of
120 Group A readings on random features); grouped by true status they do
not, and the record says the match is not evidence. Round 1 found that
circular grouping, that schemes b, c and e-b are biased upward, that the
Group B levodopa reading rested on an unmarked assumption, and that the
no-LDA arm is in effect a seven-model ensemble, as QDA failed in 436 of 480
group fits; in reply a random-feature baseline was added, the Fig 7 and Fig 9
question went to a reader in `questions/adams-2017.yaml`, and a new check of
the Group B data found 819 rows in 78 of the 116 files with negative press
times that gave latencies of about 1.4e12 ms; these rows are now dropped, as
[... 354 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8ae35c36-1a95-4daf-87f5-0c0ccea907fa/tool-results; tail -c +29000 $D/blmab3e29.txt; tail -c 2500 $D/ba88vfvfz.txt
```

```
the deposit holds the paper's
models under the names the Methods give and that they give the control rhythm
they were fitted to, is counted apart and was not reproduced (3 of 38 models
within tolerance at 10 °C, against the criterion's 18). Eight outcomes rest on
an assumption, most on the -20 mV spike threshold and the test of firing order,
which the paper does not give, and `fig2-lp-spike-amplitude-threshold` on a rule
for where the spike region of the voltage distribution begins. The first
verification round agreed with 22 of the 23 outcomes and gave
`fig8-up-down-ramps` as not reproduced (provisional) where the record had
blocked; the author kept blocked, and the second round withdrew the objection on
the printed time estimate. The second round agreed with 21 outcomes and held
that `fig6s1-crash-mechanisms` should be blocked for missing data where the
record had not reproduced; the author proposed that change, and a third round
reviewed that one claim and agreed. It pins version 94811, the only published
version. The paper, Alonso and Marder, "Temperature compensation in a small
rhythmic circuit" (eLife 9:e55470), simulates a three-cell model of the
crustacean pyloric network (PD, LP and PY, each with eight currents and
temperature sensitivities set by Q10 values) and reports that 36 models keep a
triphasic rhythm from 10 to 25 °C, with burst frequency rising at a Q10 near 2
while duty cycles and phases stay approximately constant, that the currents
[... 140 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 28000 attempts/day-2011-01.yaml
```

```
schema_version: 3
id: day-2011-01
datasets:
- archive: crcns
  id: am-1
  version: unversioned
  doi: 10.6080/K0SF2T3M
  relation: primary
paper: doi:10.1152/jn.00468.2011
date: 2026-12-22
entry: day-2011
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 416 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28001 attempts/day-2011-01.yaml
```

```
t about
    0.118), so the bars look like means with SD. The HVCRA means, 0.031 to 0.034 and 0.010 to 0.011, do
    not match; the paper''s 43 pairs are not identified. Question for the authors: are the bars of Fig.
    9 means and SD, and which pairs are in D?'
  deviations:
  - The paper does not list its sample. It is sought in the twelve sessions of adults over 130 days recorded
    before the paper was accepted (3 September 2011, title page); the five later adult sessions cannot
    be in it and are a variant.
  - Spontaneous spikes are those of the full spike train between stimulation epochs (stretches of over
    60 s without a stimulus, from 100 ms after it), not the authors' `spktimes`, which cover different
    periods on different tetrodes in some sessions. The 60 s is a choice made here; the longest stretch
    alone is a variant.
  - The measured values are the medians of the first reading (a, projection train shuffled once).
findings:
- kind: metadata_error
  severity: major
  statement: The `spktimes` of the cluster files, documented as the spike times of each unit, leave out
    part of the recording in eight sessions. In seven (1649, 6035, 6077, 6293, 7626, 8926, 9306) the period
    they cover differs between tetrodes of one session. In 5846 11 of the 16 units, on all four tetrodes,
    are cut to the same 641 to about 1308 s, and the other five are not. In 1649 the three tetrodes hold
[... 444 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8ae35c36-1a95-4daf-87f5-0c0ccea907fa/tool-results; head -c 28000 $D/blsgrlyfw.txt
```

```
=== transcripts/day-2011/author-report.md
The day-2011 attempt is finished through step 6. The full run and check pass with 0 errors, and the handover is in `executed/day-2011/handover/`. I have not verified my own work or committed anything.

## 1. Outcomes
There are 22 claims: 11 reproduced, 6 partially reproduced, 1 not reproduced and 4 blocked. "(A)" marks an outcome that rests on an assumption.

| Claim | Outcome | Measured (paper) |
|---|---|---|
| results-antidromic-yield | blocked, data missing | needs all 41 birds |
| results-final-sample | partially (A) | 13 units, 6 HVCX, 7 HVCRA, 9 animals (12, 5, 7, 9) |
| results-units-and-sessions | partially (A) | 127 units, 12 sessions, 4 to 21 each (134, 12, 5 to 21) |
| fig2-hvcx-ensemble | partially | 21 units (15) |
| fig3-hvcra-ensemble | partially | 17 units (15) |
| fig4-hvcra-burst-captured | reproduced (A) | 4 of 4 bursts complete |
| results-hvcra-burst-rate | blocked, methods underspecified | no named reading gives 248 ± 121 Hz |
| fig5a-example-latency | reproduced | 8.09 ms, 120 us (8.09, 119) |
| fig5b-collision | reproduced | antidromic spike in 0 of 31 collision trials, 49 of 52 others |
| results-latency-hvcx | reproduced (A) | 3.38 to 9.92, mean 5.34 ± 2.32 ms (3.4 to 9.9, 5.1 ± 2.4) |
| results-latency-hvcra | reproduced (A) | 3.52 to 8.09, mean 5.40 ± 1.80 ms (3.5 to 8.1, 5.4 ± 1.7) |
| results-latency-variability | reproduced (A) | 0.081 ± 0.032 and 0.073 ± 0.027 ms (0.078 ± 0.035, 0.072 ± 0.027) |
[... 272 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8ae35c36-1a95-4daf-87f5-0c0ccea907fa/tool-results; tail -c +28001 $D/blsgrlyfw.txt
```

```
ly_reproduced, assumed | yes | 13/6/7/9 against 12/5/7/9 (cell 17). The assumptions are stated and reasonable, but see 2.1 on 6741. |
| results-units-and-sessions | partially_reproduced, assumed | yes | 127 units, 12 sessions, 4 to 21 per session (cell 19). |
| fig2-hvcx-ensemble | not_reproduced | yes | 21 units against 15 (cell 21). |
| fig3-hvcra-ensemble | not_reproduced | yes | 17 units, or 16 on 8 features, against 15 (cell 21). |
| fig4-hvcra-burst-captured | reproduced, assumed | yes | 4 of 4 bursts are complete (cell 23). The waveform rule is stated, and rejected crossings are now printed. |
| results-hvcra-burst-rate | blocked, methods_underspecified | yes | 0 of 8 named readings match (cell 25). |
| fig5a-example-latency | reproduced | yes | 8.09 ms and 120 us (cell 27). |
| fig5b-collision | reproduced | yes | 0 of 31 collision trials, 49 of 52 others (cell 29). |
| results-latency-hvcx | reproduced, assumed | yes | All four values match in every reading (cell 31). |
| results-latency-hvcra | reproduced, assumed | yes | Fails only from the artefact, on the SD (1.96 ms). |
| results-latency-variability | reproduced, assumed | yes | All four values match (cell 33). The assumption is reasonable but not fully stated; see 2.1. |
| fig6ab-hvcra-cluster-isolated | partially_reproduced | yes | The cut-offs pass and the printed values are not met on 12 features (cell 35). |
| fig6c-waveforms-similar | reproduced | yes | The figure and the printed intervals show it (cell 37). |
| fig6d-coclustering | partially_reproduced | yes | 69% of antidromic spikes are within the farthest spontaneous spike (cell 39). |
| fig7-three-hvcx-simultaneous | reproduced | yes | The latencies match and nine windows qualify (cell 41). |
| fig8-unit-prefers-bos, fig8-hvcx-precise-to-bos | blocked, data_missing | yes | R-493 is absent (cell 3). |
| fig9ab-active-in-population-bursts | reproduced, assumed | yes | HVCX in five birds, HVCRA in four (cell 43). The window definition comes fro
[... 98 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 28000 claims/day-2011.yaml
```

```
# Claims for Day, Kerrigan, Aoki & Nick (2011), J Neurophysiol 106:3205-3215, on CRCNS am-1.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
# protocol as stated in docs/protocol.md. The writer did not look at the dataset's data or files.
# Its description (paper/am-1.data-description.txt) was read, including the table there that lists
# sessions, birds, ages, identified units and antidromic latencies. No claim, expected value or
# criterion comes from it.
#
# Text read: the version of record, as a text extraction of the publisher's PDF, with the PDF.
# The extraction prints "<", ">", "=", "+/-" and Greek letters as a replacement glyph. They were
# read from rendered PDF pages 2 to 9, and quotes are cut around them. The paper refers to no
# supplement.
#
# Code read: none. The paper links no analysis code of its own. It names MClust 3.5
# (A. D. Redish) and KlustaKwik (K. Harris) for spike sorting and otherwise says "custom software".
#
# Data the paper used. Male zebra finches under urethane anesthesia, head-fixed. HVC of the right
# hemisphere recorded with a 4-tetrode NeuroNexus array (a4x1, shanks 150 um apart, rostrocaudal),
# 15 channels (one site of one tetrode was given up to record sound), 22.05 kHz, 300 to 10,000 Hz,
# in 10- to 15-min sessions. Bipolar electrodes in Area X and RA, one stimulated at a time, single
# 200-us monophasic pulses at 0.5 Hz, 20 to 400 uA, at the beginning and end of each session, with
[... 480 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28001 claims/day-2011.yaml
```

```
example, so one such window is enough. Reproduced when the three latencies match and such a
    window exists; partially reproduced when only the latencies do.
- id: fig8-unit-prefers-bos
  statement: >-
    An unidentified HVC unit recorded with an HVCX responds more to playback of the bird's own song
    than to reversed song, conspecific song or silence (bird R-493, 166 days).
  source: Figure 8, A2 to D2 and A3 to D3; Results, Auditory playback
  quote: >-
    One unidentified unit responds more to BOS (Fig. 8, A2 and A3) than to other songs
  criterion: >-
    Bird R-493, age 166 days (Fig. 8 legend), 15 trials of each of bird's own song (BOS), reversed
    BOS, conspecific song and silence (Methods, Recording and electrical stimulation). Dot rasters
    in 1-ms bins, summed over trials and smoothed with a 5-ms moving average (Methods, Auditory
    analyses). The paper gives no response measure or test. The readings are (a) the highest peak
    of the smoothed histogram, which is what sets A3 apart in the figure, and (b) the mean firing
    rate during the stimulus. Reproduced when the unit's value for BOS exceeds that for each of the
    other three under both; when they disagree, (a) is the reading the figure supports. The paper does not say how the unit is
    numbered. It is a unit not identified as a projection neuron, in the session of the HVCX, and
    its waveform is drawn on four channels (Fig. 8E) where that of the HVCX is drawn on three
    (Fig. 8F). Among the units that fit, it is found by its raster (Fig. 8, A2 to D2). This picks
[... 161 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
s=open('targets/dandisets.json').read()
d=json.loads(s)
def w(x,p=''):
    if isinstance(x,dict):
        for k,v in x.items():
            if 'am-1' in str(k) or (isinstance(v,str) and v.endswith('am-1')): print(p,k,json.dumps(x if isinstance(v,str) else v,indent=1)[:5000]); 
            w(v,p+'/'+str(k))
    elif isinstance(x,list):
        for i,v in enumerate(x): w(v,p+'/'+str(i))
w(d)
E
grep -n -A12 'am-1\b' targets/dandisets.json | head -60; ls summaries/day-2011* docs/pilot-notes/day-2011*
```

```
Exit code 2
ls: cannot access 'summaries/day-2011*': No such file or directory
ls: cannot access 'docs/pilot-notes/day-2011*': No such file or directory
```

**Agent calls Bash**

```bash
ls targets; grep -rlni 'am-1\b\|jn.00468' targets | head; grep -n -i -B12 -A12 'jn.00468\|K0SF2T3M\|am-1"' targets/*.json | cut -c1-600 | head -80; python -c "
import json;d=json.load(open('targets/dandisets.json'));print(type(d),list(d)[:5] if isinstance(d,dict) else d[0])" | cut -c1-1500; grep -c crcns -i targets/dandisets.json; grep -rn 'targets/dandisets\|crcns.json' docs/agents/recorder.md docs/*.md | head
```

```
contributors.yaml
crcns.json
dandisets.json
description_papers.yaml
dryad.json
ebrains.json
ebrains_choices.yaml
figshare.json
openneuro.json
osf.json
physionet.json
pilot.yaml
reuse.yaml
reuse_datasets.json
sparc.json
zenodo.json
targets/crcns.json
targets/sparc.json
targets/crcns.json-3337-   "papers": [
targets/crcns.json-3338-    {
[... 47 more lines not kept]
```

**Agent calls Bash**

```bash
cat > "$TMPDIR/n.py" <<'E'
import textwrap
P=["""Eleven claims reproduced on the dataset, four partially, three not reproduced and four blocked, three for missing data and one, `results-hvcra-burst-rate`, as `methods_underspecified`. Seven outcomes rest on an assumption, most on which sessions, cluster features and stimulation trials the paper used. The first verification round agreed with 20 of the 22 outcomes and gave `fig2-hvcx-ensemble` and `fig3-hvcra-ensemble` as not reproduced where the record had partially reproduced; the author took both. The second round agreed with all 22, and nothing was proposed after it, so there was no third round. CRCNS gives am-1 no version, recorded as `unversioned`. The paper, Day, Kerrigan, Aoki and Nick, "Identification of single neurons in a forebrain network" (J Neurophysiol 106:3205-3215), records HVC of urethane-anesthetized zebra finches with four-tetrode arrays, identifies neurons projecting to Area X (HVCX) and RA (HVCRA) among the sorted units by antidromic stimulation and collision tests, and reports their latencies, cluster isolation, an example of song responses, and that both types are more likely to fire within 5 ms of a spike of another HVC unit than expected from shuffled intervals. The claims were written from the version of record; the paper refers to no supplement and links no analysis code of its own, and it does not list the 12 units and 12 sessions of its final sample. The attempt sought them in the twelve sessions of adults over 130 days recorded before the paper was accepted, with the five later adult sessions as a variant. That gives 13 units (6 HVCX and 7 HVCRA) from 9 animals, against 12 (5 and 7) from 9, and 127 units with 4 to 21 per session, against 134 with 5 to 21, so both sample claims are partial. The antidromic latencies reproduce, 3.38 to 9.92 ms (mean 5.34, SD 2.32) for HVCX and 3.52 to 8.09 ms (mean 5.40, SD 1.80) for HVCRA, as do the example unit of Figure 5 (8.09 ms, 120 us), its collision test (an antidromic spike in 0 of 31 collision trials and 49 of 52 others) and the three HVCX of Figure 7 (9.47, 10.85 and 6.68 ms). The conditional probability is above shuffled in all eight readings under all five seeds for both types, over 83 HVCX pairs (P from 5.8e-6 to 4.7e-5) and 53 HVCRA pairs (P from 9.4e-9 to 6.5e-7), against 86 and 43 pairs in the paper; with one value per neuron the recorded mean is higher in 6 of 6 HVCX and 6 of 7 HVCRA (P = 0.031 for each). The bar heights of Figure 9 are not reproduced: the recorded medians are 0.0069 and 0.0172 against 0.034 and 0.027, and the HVCX bars match means under one reading (0.0340) while the HVCRA bars match neither. The sessions of Figures 2 and 3 hold 21 and 17 units where the figures say 15. The L-ratio and isolation distance of Figure 6 pass the paper's cut-offs on the twelve sorting features but do not give the printed 0.001 and 120.9, which energy and first component alone do (0.00097 and 120.87); on those eight features the sample is the reported 12 units, but the 9.9 ms unit of the latency range drops out. Figure 6D is partial, as 69% of the antidromic spikes lie within the distance of the farthest spontaneous spike. The burst rate of 248 +/- 121 Hz is met by none of the eight named readings, and only by pooled rates at burst limits of 7 to 9 ms once intervals under 1 ms are dropped. The two playback claims of Figure 8 lack their bird (R-493), and the yield claim lacks the 41 implanted birds, as the deposit holds only 21, all with an identified unit. Round 1 found that the variability match rests on the choice of trials, that the collision-test reading of the sample had not been run and that the HVCX effect of Figure 9C is uneven across sessions; in reply the reading was run, with the same counts, and leave-one-out tests, a variant without double detections and a test with one value per neuron were added. Round 2 found that the HVCX variability match was credited to the authors' lists of trials but turned on 6741 T4C4, which has no list; the text now rests first on the five units with a list (0.0870 +/- 0.0322 ms), which match without it. One question went to a reader in `questions/day-2011.yaml`, whether the Figure 6 criterion should name the eight features. The notebook took 7.2 minutes in the author's last run, 5 to 7 minutes of it streaming raw recordings, and about 6 minutes at the end; the first full run stopped on an undefined name in the Figure 6D cell, which was fixed.""",
"""The `spktimes` of the cluster files, documented as each unit's spike times, leave out part of the recording in eight sessions (major): in seven the period covered differs between tetrodes of one session, in 1649 with no overlap at all, and in 5846 11 of the 16 units are cut, so that units look silent while others fire; `spktimesWithStim` in the same files and the .t files hold the full trains. The deposited stimulus times are not at a fixed point of the stimulus (major): most are 0.1 to 0.2 ms after the artefact begins, but 7 of 48 in session 6741, 4 of 40 in 8588 and 36 of 37 on tetrode 4 of 6644 are over 0.5 ms after it, mostly about 0.8 ms, which shortens the latencies and inflates their variability. The target (Area X or RA) and the current of each stimulus are not given (major), and the playback session of Figure 8 is not in the dataset (major). The README gives 3.67 ms and 37 us for the HVCX of session 6741, where its deposited spikes give a median of 4.17 ms; the 3.67 ms comes from superseded stimulus times left in the deposit, whose SD is 366 us in a 1.6 ms window, so the 37 us is likely a misprint, though the README has no variance for that row to confirm it. The paper's HVCX variability (0.078 +/- 0.035 ms) is what the README values give with 37 us, and with 366 us they give 0.133 +/- 0.118 ms. Other README latencies leave out spikes that the lists on file hold, and two variances are not the square of the SD. The zip of session 6293 is dated 122010 where the recording started on 14 December 2010, the variables inside the files are not described, the raw recordings are named .txt but are binary, and nothing says which sessions and units the paper used (all minor). In the paper, the Methods say central tendencies are medians except where noted, while the HVCX bars of Figure 9C match means. The questions put to the paper's authors are which 12 units are in the sample and whether the cluster measures used energy and first component only, how a burst and its rate are defined, how antidromic spikes were selected for the latencies and whether 37 us was a misprint, and which conditional probability, shuffle and 43 HVCRA pairs are behind Figure 9.""",
"""The author's points on the protocol: the claims file makes twelve features decisive for Figure 6 although eight give the printed values, and it was followed with the eight as a variant; the protocol does not say whether sessions recorded after the paper was accepted may be excluded, and five were, with a variant that includes them; it is unclear whether a claim is not reproduced or blocked when every named reading fails but one in between matches, and the burst rate was blocked; isolation distance is undefined for clusters holding over half of a tetrode's events, and all three were counted as passing; with zero tolerance on a count, partially or not reproduced is a judgement; "within the cloud" in Figure 6D has no number, and Mahalanobis distance with the farthest spontaneous spike as the edge was used; the Figure 9 bar criterion takes medians only, so the match of the means could only be a variant and a finding; and `crcns.md` has no advice on large raw files and expects a `docs/` folder where am-1 keeps its documentation at top level."""]
S="""The paper's main findings mostly hold up in this data: neurons projecting to Area X and to RA can be identified among tetrode-sorted HVC units by antidromic stimulation, and both types fire near other units' spikes more often than shuffled trains predict. Antidromic latencies, the collision test and the example with three identified neurons also reproduced. The sizes of the firing probabilities did not: the median for Area X-projecting neurons was 0.0069 against about 0.034 in the paper's figure, whose bars may show means. Unit counts matched only in part, as the paper does not list its sample. Responses to the bird's own song could not be tested because the playback session is not deposited, nor could the burst rate, because the paper defines no burst."""
w=lambda t:textwrap.fill(' '.join(t.split()),79,break_long_words=False,break_on_hyphens=False)
open('docs/pilot-notes/day-2011-01.md','w').write('# day-2011, Day et al. 2011\n\n'+'\n\n'.join(map(w,P))+'\n')
open('summaries/day-2011-01.md','w').write(S+'\n')
print(len(S.split()),[len(p.split()) for p in P])
E
python "$TMPDIR/n.py"; grep -nE '—|–|\brather\b|\*\*' docs/pilot-notes/day-2011-01.md summaries/day-2011-01.md; git status --short; awk 'END{print NR}' summaries/adams-2017-01.md
```

```
126 [787, 407, 183]
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
?? .vscode
?? .zprofile
?? .zshrc
?? docs/pilot-notes/day-2011-01.md
?? scripts
?? summaries/day-2011-01.md
1
```

**Agent**

The notes are drafted. The summary is 126 words, over the 120 limit, so I'm trimming it and fixing one unclear phrase in the notes.

**Agent calls Bash**

```bash
cd "$PWD"; python - <<'E'
import os
p=os.environ['TMPDIR']+'/n.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("while the HVCRA bars match neither.","while the HVCRA bars match neither means nor medians.")
i=s.index('S="""'); j=s.index('"""',i+5)
s=s[:i]+'''S="""The paper's main findings mostly hold up in this data. Antidromic stimulation identifies neurons projecting to Area X and to RA among tetrode-sorted HVC units, with the reported latencies and collision test, and both types fire near other units' spikes more often than shuffled trains predict. The sizes of those firing probabilities did not reproduce: the median for Area X-projecting neurons was 0.0069 against about 0.034 in the paper's figure, whose bars may show means. Unit counts matched only in part, as the paper does not list its sample. Responses to the bird's own song could not be tested because the playback session is not deposited, nor could the burst rate, because the paper defines no burst.'''+s[j:]
open(p,'w').write(s)
E
python "$TMPDIR/n.py"; cat docs/pilot-notes/day-2011-01.md summaries/day-2011-01.md; git status --short -uno
```

```
117 [790, 407, 183]
# day-2011, Day et al. 2011

Eleven claims reproduced on the dataset, four partially, three not reproduced
and four blocked, three for missing data and one, `results-hvcra-burst-rate`,
as `methods_underspecified`. Seven outcomes rest on an assumption, most on
which sessions, cluster features and stimulation trials the paper used. The
first verification round agreed with 20 of the 22 outcomes and gave
`fig2-hvcx-ensemble` and `fig3-hvcra-ensemble` as not reproduced where the
record had partially reproduced; the author took both. The second round agreed
with all 22, and nothing was proposed after it, so there was no third round.
CRCNS gives am-1 no version, recorded as `unversioned`. The paper, Day,
Kerrigan, Aoki and Nick, "Identification of single neurons in a forebrain
network" (J Neurophysiol 106:3205-3215), records HVC of urethane-anesthetized
zebra finches with four-tetrode arrays, identifies neurons projecting to Area X
(HVCX) and RA (HVCRA) among the sorted units by antidromic stimulation and
collision tests, and reports their latencies, cluster isolation, an example of
song responses, and that both types are more likely to fire within 5 ms of a
spike of another HVC unit than expected from shuffled intervals. The claims
were written from the version of record; the paper refers to no supplement and
[... 88 more lines not kept]
```

**Agent**

The record also has a match to the burst rate at 20 ms when double detections are kept, so "only by pooled rates" in the notes is wrong. I'm fixing that sentence.

**Agent calls Bash**

```bash
python - <<'E'
import os
p=os.environ['TMPDIR']+'/n.py'; s=open(p).read()
a="and only by pooled rates at burst limits of 7 to 9 ms once intervals under 1 ms are dropped."
assert s.count(a)==1
s=s.replace(a,"but by pooled rates at burst limits of 7 to 9 ms once intervals under 1 ms are dropped, and by one rate over units at 20 ms (246 +/- 133 Hz) if they are kept, so the outcome would follow from the limit chosen.")
open(p,'w').write(s)
E
python "$TMPDIR/n.py"; grep -n -A5 'burst rate of 248' docs/pilot-notes/day-2011-01.md; cat summaries/day-2011-01.md | wc
```

```
117 [815, 407, 183]
44:farthest spontaneous spike. The burst rate of 248 +/- 121 Hz is met by none of
45-the eight named readings, but by pooled rates at burst limits of 7 to 9 ms once
46-intervals under 1 ms are dropped, and by one rate over units at 20 ms (246 +/-
47-133 Hz) if they are kept, so the outcome would follow from the limit chosen.
48-The two playback claims of Figure 8 lack their bird (R-493), and the yield
49-claim lacks the 41 implanted birds, as the deposit holds only 21, all with an
      1     117     710
```

**Agent**

I wrote both files, `docs/pilot-notes/day-2011-01.md` and `summaries/day-2011-01.md`, and changed nothing else in the repository. I have not committed anything.

The dataset's entry is in `targets/crcns.json`, not `targets/dandisets.json`, which has no CRCNS entries. I used the `crcns.json` entry. Its `catalystneuro` field is empty, so the notes do not have the conversion sentence.

## Notes

# day-2011, Day et al. 2011

Eleven claims reproduced on the dataset, four partially, three not reproduced and four blocked, three for missing data and one, `results-hvcra-burst-rate`, as `methods_underspecified`. Seven outcomes rest on an assumption, most on which sessions, cluster features and stimulation trials the paper used. The first verification round agreed with 20 of the 22 outcomes and gave `fig2-hvcx-ensemble` and `fig3-hvcra-ensemble` as not reproduced where the record had partially reproduced; the author took both. The second round agreed with all 22, and nothing was proposed after it, so there was no third round. CRCNS gives am-1 no version, recorded as `unversioned`. The paper, Day, Kerrigan, Aoki and Nick, "Identification of single neurons in a forebrain network" (J Neurophysiol 106:3205-3215), records HVC of urethane-anesthetized zebra finches with four-tetrode arrays, identifies neurons projecting to Area X (HVCX) and RA (HVCRA) among the sorted units by antidromic stimulation and collision tests, and reports their latencies, cluster isolation, an example of song responses, and that both types are more likely to fire within 5 ms of a spike of another HVC unit than expected from shuffled intervals. The claims were written from the version of record; the paper refers to no supplement and links no analysis code of its own, and it does not list the 12 units and 12 sessions of its final sample. The attempt sought them in the twelve sessions of adults over 130 days recorded before the paper was accepted, with the five later adult sessions as a variant. That gives 13 units (6 HVCX and 7 HVCRA) from 9 animals, against 12 (5 and 7) from 9, and 127 units with 4 to 21 per session, against 134 with 5 to 21, so both sample claims are partial. The antidromic latencies reproduce, 3.38 to 9.92 ms (mean 5.34, SD 2.32) for HVCX and 3.52 to 8.09 ms (mean 5.40, SD 1.80) for HVCRA, as do the example unit of Figure 5 (8.09 ms, 120 us), its collision test (an antidromic spike in 0 of 31 collision trials and 49 of 52 others) and the three HVCX of Figure 7 (9.47, 10.85 and 6.68 ms). The conditional probability is above shuffled in all eight readings under all five seeds for both types, over 83 HVCX pairs (P from 5.8e-6 to 4.7e-5) and 53 HVCRA pairs (P from 9.4e-9 to 6.5e-7), against 86 and 43 pairs in the paper; with one value per neuron the recorded mean is higher in 6 of 6 HVCX and 6 of 7 HVCRA (P = 0.031 for each). The bar heights of Figure 9 are not reproduced: the recorded medians are 0.0069 and 0.0172 against 0.034 and 0.027, and the HVCX bars match means under one reading (0.0340) while the HVCRA bars match neither means nor medians. The sessions of Figures 2 and 3 hold 21 and 17 units where the figures say 15. The L-ratio and isolation distance of Figure 6 pass the paper's cut-offs on the twelve sorting features but do not give the printed 0.001 and 120.9, which energy and first component alone do (0.00097 and 120.87); on those eight features the sample is the reported 12 units, but the 9.9 ms unit of the latency range drops out. Figure 6D is partial, as 69% of the antidromic spikes lie within the distance of the farthest spontaneous spike. The burst rate of 248 +/- 121 Hz is met by none of the eight named readings, but by pooled rates at burst limits of 7 to 9 ms once intervals under 1 ms are dropped, and by one rate over units at 20 ms (246 +/- 133 Hz) if they are kept, so the outcome would follow from the limit chosen. The two playback claims of Figure 8 lack their bird (R-493), and the yield claim lacks the 41 implanted birds, as the deposit holds only 21, all with an identified unit. Round 1 found that the variability match rests on the choice of trials, that the collision-test reading of the sample had not been run and that the HVCX effect of Figure 9C is uneven across sessions; in reply the reading was run, with the same counts, and leave-one-out tests, a variant without double detections and a test with one value per neuron were added. Round 2 found that the HVCX variability match was credited to the authors' lists of trials but turned on 6741 T4C4, which has no list; the text now rests first on the five units with a list (0.0870 +/- 0.0322 ms), which match without it. One question went to a reader in `questions/day-2011.yaml`, whether the Figure 6 criterion should name the eight features. The notebook took 7.2 minutes in the author's last run, 5 to 7 minutes of it streaming raw recordings, and about 6 minutes at the end; the first full run stopped on an undefined name in the Figure 6D cell, which was fixed.

The `spktimes` of the cluster files, documented as each unit's spike times, leave out part of the recording in eight sessions (major): in seven the period covered differs between tetrodes of one session, in 1649 with no overlap at all, and in 5846 11 of the 16 units are cut, so that units look silent while others fire; `spktimesWithStim` in the same files and the .t files hold the full trains. The deposited stimulus times are not at a fixed point of the stimulus (major): most are 0.1 to 0.2 ms after the artefact begins, but 7 of 48 in session 6741, 4 of 40 in 8588 and 36 of 37 on tetrode 4 of 6644 are over 0.5 ms after it, mostly about 0.8 ms, which shortens the latencies and inflates their variability. The target (Area X or RA) and the current of each stimulus are not given (major), and the playback session of Figure 8 is not in the dataset (major). The README gives 3.67 ms and 37 us for the HVCX of session 6741, where its deposited spikes give a median of 4.17 ms; the 3.67 ms comes from superseded stimulus times left in the deposit, whose SD is 366 us in a 1.6 ms window, so the 37 us is likely a misprint, though the README has no variance for that row to confirm it. The paper's HVCX variability (0.078 +/- 0.035 ms) is what the README values give with 37 us, and with 366 us they give 0.133 +/- 0.118 ms. Other README latencies leave out spikes that the lists on file hold, and two variances are not the square of the SD. The zip of session 6293 is dated 122010 where the recording started on 14 December 2010, the variables inside the files are not described, the raw recordings are named .txt but are binary, and nothing says which sessions and units the paper used (all minor). In the paper, the Methods say central tendencies are medians except where noted, while the HVCX bars of Figure 9C match means. The questions put to the paper's authors are which 12 units are in the sample and whether the cluster measures used energy and first component only, how a burst and its rate are defined, how antidromic spikes were selected for the latencies and whether 37 us was a misprint, and which conditional probability, shuffle and 43 HVCRA pairs are behind Figure 9.

The author's points on the protocol: the claims file makes twelve features decisive for Figure 6 although eight give the printed values, and it was followed with the eight as a variant; the protocol does not say whether sessions recorded after the paper was accepted may be excluded, and five were, with a variant that includes them; it is unclear whether a claim is not reproduced or blocked when every named reading fails but one in between matches, and the burst rate was blocked; isolation distance is undefined for clusters holding over half of a tetrode's events, and all three were counted as passing; with zero tolerance on a count, partially or not reproduced is a judgement; "within the cloud" in Figure 6D has no number, and Mahalanobis distance with the farthest spontaneous spike as the edge was used; the Figure 9 bar criterion takes medians only, so the match of the means could only be a variant and a finding; and `crcns.md` has no advice on large raw files and expects a `docs/` folder where am-1 keeps its documentation at top level.

## Summary

The paper's main findings mostly hold up in this data. Antidromic stimulation identifies neurons projecting to Area X and to RA among tetrode-sorted HVC units, with the reported latencies and collision test, and both types fire near other units' spikes more often than shuffled trains predict. The sizes of those firing probabilities did not reproduce: the median for Area X-projecting neurons was 0.0069 against about 0.034 in the paper's figure, whose bars may show means. Unit counts matched only in part, as the paper does not list its sample. Responses to the bird's own song could not be tested because the playback session is not deposited, nor could the burst rate, because the paper defines no burst.

## End of run

18 turns, 2 minutes, $1.07 at API prices, result: success.
