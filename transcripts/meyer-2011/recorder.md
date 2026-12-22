# meyer-2011 · recorder · run 51010675735

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; python tools/readme_row.py meyer-2011; ls -la transcripts/meyer-2011 summaries | head -60; cat docs/pilot-notes/knierim-2000-02.md
```

**Agent calls Bash**

```bash
cat attempts/meyer-2011-01.yaml
```

```
<persisted-output>
Output too large (42.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2d9d5836-f635-4f50-8092-2430cf747bf0/tool-results/btyicmqda.txt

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

```
<persisted-output>
Output too large (110.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2d9d5836-f635-4f50-8092-2430cf747bf0/tool-results/blaijb5ci.txt

Preview (first 2KB):
schema_version: 3
id: meyer-2011-01
datasets:
- archive: crcns
  id: pfc-3
  version: unversioned
  doi: 10.6080/K0ZW1HVD
  relation: primary
paper: doi:10.1523/jneurosci.6798-10.2011
date: 2026-12-22
entry: meyer-2011
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/meyer-2011.yaml; grep -n -B3 -A40 'pfc-3' targets/dandisets.json | head -120
```

```
<persisted-output>
Output too large (81.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2d9d5836-f635-4f50-8092-2430cf747bf0/tool-results/bu437delt.txt

Preview (first 2KB):
# Claims for Meyer, Qi, Stanford & Constantinidis (2011), J Neurosci 31(17):6266-6276, "Stimulus
# Selectivity in Dorsal and Ventral Prefrontal Cortex after Training in Working Memory Tasks", on
# CRCNS data set pfc-3 (doi:10.6080/K0ZW1HVD).
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
# protocol as stated in docs/protocol.md (Reader).
#
# Text read: the version of record, as supplied under paper/ (PyMuPDF text of the journal PDF), in
# full. The article cites no supplement and links no analysis code, so none was read. The extracted
# text loses the signs <, >, =, +, - and chi; they were read from the rendered PDF pages 3 to 9, as
# were Figures 2 to 11. Quotes avoid the lost signs. The checker does not find the p < 10^-5 of
# Figure 10A, whose exponent sign is lost in the text; it was confirmed on PDF page 8. The data set's own description
# (paper/pfc-3.data-description.txt) was read only to learn which experiments it is meant to hold.
#
# Data the paper used. Four male rhesus monkeys, naive to any task. Single neurons in dorsal
# prefrontal cortex (both banks of the principal sulcus, its extension back to the arcuate sulcus,
# and the superior convexity) and ventral prefrontal cortex (inferior convexity, more than 2 mm
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/meyer-2011/author-report.md; for f in transcripts/meyer-2011/*-report.md; do case $f in *author-report.md) ;; *) echo "=== $f"; cat $f;; esac; done
```

```
<persisted-output>
Output too large (39.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2d9d5836-f635-4f50-8092-2430cf747bf0/tool-results/bfjoq7td7.txt

Preview (first 2KB):
The attempt on Meyer et al. (2011) is finished. The entry passes its checks, the notebook runs from a clean environment in 70 s, and the handover package is built. Of 52 claims, 17 are reproduced, 10 partially reproduced, 1 not reproduced and 24 blocked.

## 1. Outcomes

† marks an outcome that rests on an assumption: it holds under some of the readings the claims file names and not under others.

| Claim | Outcome |
|---|---|
| fig3a-visual-incidence-pre | Partial |
| spatial-incidence-pre | Reproduced † |
| fig5a-spatial-si-pre | Reproduced † (2 of 24 readings, weak) |
| shape-incidence-no-difference-pre | **Not reproduced** |
| fig5a-shape-si-pre | Reproduced † |
| shape-si-pre-spatially-selective, shape-si-pre-fovea | Partial † |
| fig4-example-neuron | Reproduced (the neuron is ELV073_1668) |
| integrative-neurons-all-monkeys | Reproduced |
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2d9d5836-f635-4f50-8092-2430cf747bf0/tool-results; head -c 29000 $D/btyicmqda.txt
```

```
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
detection of early Parkinson's Disease using multiple characteristics of
finger movement while typing" (PLoS ONE 12(11):e0188226), computes 27 hold
time and latency features from keystrokes that 217 people with and without
PD logged at home with the Tappy app, passes them through LDA and an
[... 383 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2d9d5836-f635-4f50-8092-2430cf747bf0/tool-results; tail -c +29001 $D/btyicmqda.txt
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
[... 188 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2d9d5836-f635-4f50-8092-2430cf747bf0/tool-results; head -c 28000 $D/bfjoq7td7.txt
```

```
The attempt on Meyer et al. (2011) is finished. The entry passes its checks, the notebook runs from a clean environment in 70 s, and the handover package is built. Of 52 claims, 17 are reproduced, 10 partially reproduced, 1 not reproduced and 24 blocked.

## 1. Outcomes

† marks an outcome that rests on an assumption: it holds under some of the readings the claims file names and not under others.

| Claim | Outcome |
|---|---|
| fig3a-visual-incidence-pre | Partial |
| spatial-incidence-pre | Reproduced † |
| fig5a-spatial-si-pre | Reproduced † (2 of 24 readings, weak) |
| shape-incidence-no-difference-pre | **Not reproduced** |
| fig5a-shape-si-pre | Reproduced † |
| shape-si-pre-spatially-selective, shape-si-pre-fovea | Partial † |
| fig4-example-neuron | Reproduced (the neuron is ELV073_1668) |
| integrative-neurons-all-monkeys | Reproduced |
| fig3a-delay-incidence-pre, delay-spatial-si-pre | Partial † |
| delay-spatial-incidence-pre, delay-shape-incidence-pre | Partial |
| fig3c-visual-incidence-post, fig8-stimulus-rate-post, fig8-baseline-erodes-contrast | Reproduced † |
| fig9-selective-proportions-decline, spatial-incidence-post, fig9a-both-selective-dorsal-decrease | Reproduced † |
[... 262 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2d9d5836-f635-4f50-8092-2430cf747bf0/tool-results; tail -c +28001 $D/bfjoq7td7.txt
```

```
this rule. `fig5a-spatial-si-pre`, `spatial-incidence-pre`, `fig8-delay-rate-post`, `recruitment-ventral-delay` and `fig9-selective-proportions-decline` should be described as reading-dependent.

6. **[does not affect a conclusion]** Cell 29 treats missing choice-target times after spatial training as at odds with the paper. The paper says one monkey did a delayed-response variant in which "no choice targets appeared". AD may be that monkey, and the notebook does not mention this. The workbook's Training column and its note "Added ADR sets from SPATIAL training" support the label.

7. **[does not affect a conclusion]** Cell 26: the second reading of `behavioral-performance` (correct trials over all trials started) can be approximated. The shares are about 63% (spatial) and 57% (feature), far from 92 and 84%. The notebook prints them by monkey but does not compare them with the claim. The first reading stays untestable.

8. **[does not affect a conclusion]** Correct trials only: the notebook assumes every stored trial is correct and never states this as an assumption. In cell 5, 2,320 of 236,779 after-all-tasks trials have no reward time. They are neither examined nor excluded.

9. **[does not affect a conclusion]** `stable_trials`: block size is a stated assumption. The double-size variant (`cut2`) is computed but shown only for the three absence claims and the list comparison. In my test the function cut 4.9% of stable synthetic files, as expected.

10. **[does not affect a conclusion]** Cell 109 applies the CD1 layout to all conjunction sets. The uniform match pattern in cell 16 makes this plausible but does not prove it. The result is labelled as not deciding.

11. **[does not affect a conclusion]** Neurons with two sets of one kind (about 90) use the first set. This is stated, but no alternative is run.

**Checks that passed**
- `_anova`, `_t_up`, `chi2` and `anova2` (types 2 and 3) agree with scipy or statsmodels.
- `_measure` recovers a planted best location.

[... 136 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29000 attempts/meyer-2011-01.yaml
```

```
schema_version: 3
id: meyer-2011-01
datasets:
- archive: crcns
  id: pfc-3
  version: unversioned
  doi: 10.6080/K0ZW1HVD
  relation: primary
paper: doi:10.1523/jneurosci.6798-10.2011
date: 2026-12-22
entry: meyer-2011
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 404 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 attempts/meyer-2011-01.yaml | head -c 29000
```

```
come: blocked
  blocked_by: data_missing
  notebook: reproduce_meyer_2011.ipynb
  output: claim:fig6-delay-rate-feature-spatial-training
  notes: 'The recordings of monkey BE after spatial training are not in the data set. It holds 73 neurons
    of monkey AD where the paper has 339 of AD and BE, and the claim is about the two monkeys pooled.
    The data set''s list of responsive neurons names 60 neurons that have no file, which with the 20 listed
    for AD make the paper''s 80. For AD alone, not a test of the claim: delay activity above fixation
    over all shapes is 0.79 before and 0.09 spikes/s after in dorsal, and 0.19 and 0.81 in ventral neurons.'
- claim: delay-spatial-incidence-spatial-training
  outcome: blocked
  blocked_by: data_missing
  notebook: reproduce_meyer_2011.ipynb
  output: claim:delay-spatial-incidence-spatial-training
  notes: 'The recordings of monkey BE after spatial training are not in the data set. It holds 73 neurons
    of monkey AD where the paper has 339 of AD and BE, and the claim is about the two monkeys pooled.
    The data set''s list of responsive neurons names 60 neurons that have no file, which with the 20 listed
    for AD make the paper''s 80. For AD alone, not a test of the claim: 32.3% before and 9.1% after of
    dorsal neurons with delay activity are spatially selective, and 30.8% of ventral ones after.'
- claim: delay-shape-incidence-spatial-training
[... 376 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +58001 attempts/meyer-2011-01.yaml | head -c 29000
```

**Agent calls Bash**

```bash
tail -c +87001 attempts/meyer-2011-01.yaml
```

```
true
    outcome: reproduced
    reason: All 48 "ratio" combinations have 4 of 4 pairs. Under Max − Min in spikes/s at most 1 of 4
      pairs holds (cell 66).
    response: No change to the outcome. The grid now also runs count-all and count-both. All 96 ratio
      combinations have four of four pairs, and at most one pair holds with the difference in spikes/s.
  - claim: fig9-selective-proportions-decline
    agrees: true
    outcome: reproduced
    reason: Reproduced (fragile). All six proportions fall in 6 of 24. In the main reading 4 of 6 fall,
      and ventral is flat (15.8 to 16.9%, 12.9 to 13.0%) (cell 68).
    response: No change to the outcome. The grid now also runs count-all and count-both. 14 of 48 combinations
      match. The conclusion now calls the outcome dependent on the reading (problem 5).
  - claim: spatial-incidence-post
    agrees: true
    outcome: reproduced
    reason: 56.1 vs 22.2%, p = 1e-7, in 6 of 24 (cell 70).
    response: No change to the outcome. The grid now also runs count-all and count-both. 6 of 48 combinations
      match, none with count-both.
  - claim: fig9a-both-selective-dorsal-decrease
[... 479 more lines not kept]
```

```
ne kind (90 cases), the first is used. The last gives the same outcome.
- claim: delay-shape-incidence-post
  outcome: reproduced
  notebook: reproduce_meyer_2011.ipynb
  output: claim:delay-shape-incidence-post
  measured:
  - 16.1
  - 9.2
  assumed: true
  notes: 'This outcome depends on the reading. Both percentages match under 8 of 48 combinations, for
    example 16.1% dorsal (51 of 316) and 9.2% ventral (16 of 174). The match in values sits badly with
    the word "comparable", because in five of the eight the areas still differ at p < 0.05 (p is 0.022
    to 0.12 over the eight). The main reading gives 15.3 and 7.7%, and there the two differ too (p = 0.0098).
    With the data set''s own list of responsive neurons as the selection (a variant, not deciding), 16.5
    and 10.9% match with p = 0.16 when all trials are kept and all neurons counted, and 4 of 16 combinations
    match in all. With stable-cut the lists give 17.3 and 11.8%, where the ventral share is above the
    tolerance. Question for the paper''s authors: which test, on which stimuli and trials, defined a responsive
    neuron, how were unstable recordings truncated, and over which neurons was this taken?'
  deviations:
  - Assumption. The outcome holds under some of the readings the criterion names and not under others;
[... 445 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29000 claims/meyer-2011.yaml
```

```
# Claims for Meyer, Qi, Stanford & Constantinidis (2011), J Neurosci 31(17):6266-6276, "Stimulus
# Selectivity in Dorsal and Ventral Prefrontal Cortex after Training in Working Memory Tasks", on
# CRCNS data set pfc-3 (doi:10.6080/K0ZW1HVD).
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
# protocol as stated in docs/protocol.md (Reader).
#
# Text read: the version of record, as supplied under paper/ (PyMuPDF text of the journal PDF), in
# full. The article cites no supplement and links no analysis code, so none was read. The extracted
# text loses the signs <, >, =, +, - and chi; they were read from the rendered PDF pages 3 to 9, as
# were Figures 2 to 11. Quotes avoid the lost signs. The checker does not find the p < 10^-5 of
# Figure 10A, whose exponent sign is lost in the text; it was confirmed on PDF page 8. The data set's own description
# (paper/pfc-3.data-description.txt) was read only to learn which experiments it is meant to hold.
#
# Data the paper used. Four male rhesus monkeys, naive to any task. Single neurons in dorsal
# prefrontal cortex (both banks of the principal sulcus, its extension back to the arcuate sulcus,
# and the superior convexity) and ventral prefrontal cortex (inferior convexity, more than 2 mm
# from the center of the principal sulcus). Two stimulus sets: spatial (a white 2 degree square at
# one of nine places on a 3 x 3 grid, 10 degree spacing) and feature (eight white shapes at one
# place, the best place of the neuron or the fovea). Trial: fixation (1 s), first stimulus (0.5 s),
# first delay (1.5 s), second stimulus (0.5 s), second delay (1.5 s), then choice targets in the
[... 436 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 claims/meyer-2011.yaml | grep -nE '^ *- id:|statement|importance|blocked|central|quote|source|figure' | cut -c1-260 | head -c 28000
```

```
2:  quote: there was a decrease in the percentage of neurons with spatially selective responses (from 70 to
26:- id: fig5ab-spatial-si-spatial-training
27:  statement: After spatial training the mean spatial selectivity index of dorsal neurons decreases.
28:  source: Results, Spatial task training, Visual responses, paragraph 1; Figure 5A and 5B, Locations
29:  quote: a decrease in the magnitude of selectivity (Fig. 5A,B) as evidenced by a significant decrease in
43:- id: fig5ab-shape-si-spatial-training
44:  statement: After spatial training, in which the feature set was still viewed passively, the mean shape
46:  source: Results, Spatial task training, Visual responses, paragraph 1; Figure 5A and 5B, Features
47:  quote: We observed a decrease in magnitude of shape selectivity as well (Fig. 5A,B), which was
66:- id: si-decrease-multiunit-snr
67:  statement: The decrease in selectivity index after spatial training, for both regions and both stimulus
69:  source: Results, Spatial task training, Visual responses, paragraph 1; Materials and Methods, Data
71:  quote: a decrease in selectivity for both regions and stimulus types was evident when we calculated SI
84:- id: fig7-generalized-increase
85:  statement: After spatial training the firing rate rises for effective and ineffective stimuli alike, in
87:  source: Results, Spatial task training, Visual responses, paragraph 2; Figure 7A to 7D
88:  quote: Although the firing rate during spatial stimulus presentation increased after training, this was
105:- id: fig3b-delay-incidence-spatial-training
106:  statement: After spatial training more neurons have elevated delay activity, from 21 to 27% in dorsal
108:  source: Results, Spatial task training, Delay responses, paragraph 1; Figure 3B
[... 124 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o):
    if isinstance(o,dict):
        if any(isinstance(v,str) and 'pfc-3' in v for v in o.values()): print(json.dumps(o,indent=1)[:4000]); return
        for k,v in o.items():
            if 'pfc-3' in k: print(k,json.dumps(v,indent=1)[:4000])
            else: w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)
E
ls transcripts/meyer-2011; ls summaries | tail -5; for f in $(ls -t summaries/* | head -4); do echo "== $f"; cat $f; done
```

```
author-report.md
author-revise-1-report.md
author-revise-1.md
author-revise-2-report.md
author-revise-2.md
author.md
claims-check-report.md
claims-check.md
claims-report.md
claims.md
verifier-1-report.md
verifier-1.md
verifier-2-report.md
verifier-2.md
zhong-2026-01.md
zhu-2022-01.md
zhu-2023-02.md
zhuang-2025-01.md
zynudheen-2026-01.md
== summaries/zandvakili-2015-01.md
[... 7 more lines not kept]
```

**Agent**

The dataset search printed nothing, so I'm checking how the targets file names this dataset.

**Agent calls Bash**

```bash
grep -n -i 'pfc-3\|pfc3' -r targets | cut -c1-600 | head; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
print(type(d), list(d)[:8] if isinstance(d,dict) else d[0])
def w(o,p=''):
    if isinstance(o,dict):
        for k,v in o.items():
            if 'pfc' in str(k).lower(): print(p,k,str(v)[:1500])
            w(v,p+'/'+str(k))
    elif isinstance(o,list):
        for i,v in enumerate(o):
            if isinstance(v,(dict,list)): w(v,p+f'[{i}]')
            elif 'pfc' in str(v).lower(): print(p,v)
    elif 'pfc' in str(o).lower() or 'K0ZW1HVD' in str(o): print(p,str(o)[:300])
w(d)
E
ls targets; cat summaries/README.md; git status --short
```

```
targets/crcns.json:2812:   "id": "pfc-3",
targets/crcns.json:2814:   "url": "http://crcns.org/data-sets/pfc/pfc-3",
<class 'dict'> ['schema_version', 'generated', 'source', 'counts', 'targets']
/targets[32]/name Polymer probe recordings from hippocampus (LFP), OFC, NAc, and mPFC
/targets[92]/name Novel-familiar-novel WTrack (CA1-PFC)
/targets[370]/name 'Theta-paced stimulation of the thalamic nucleus reuniens entrains mPFC-HPC oscillations and facilitates the acquisition of extinction memories' data
/targets[370]/papers[0]/title Theta-paced stimulation of the thalamic nucleus reuniens entrains mPFC-HPC oscillations and facilitates the acquisition of extinction memories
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
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 claims/meyer-2011.yaml | grep -A9 -E '^  statement' | grep -vE 'quote' | head -c 24000; grep -rl 'crcns' -i docs/pilot-notes | head; wc -l docs/pilot-notes/a*-01.md | tail -8
```

```
statement: After spatial training the mean spatial selectivity index of dorsal neurons decreases.
  source: Results, Spatial task training, Visual responses, paragraph 1; Figure 5A and 5B, Locations
    the average SI value
  statistics:
  - test: t test
    p: 0.005
    p_relation: "<"
  depends_on:
  - fig5a-spatial-si-pre
--
  statement: After spatial training, in which the feature set was still viewed passively, the mean shape
    selectivity index decreases in both dorsal and ventral prefrontal cortex.
  source: Results, Spatial task training, Visual responses, paragraph 1; Figure 5A and 5B, Features
    significant for both dorsal prefrontal cortex and ventral prefrontal cortex
  statistics:
  - about: dorsal, before against after spatial training
    test: t test
    p: 0.005
    p_relation: "<"
--
[... 347 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 2800,2850p targets/crcns.json; grep -c catalystneuro targets/crcns.json
cat > docs/pilot-notes/meyer-2011-01.md <<'E'
# meyer-2011, Meyer et al. 2011

Seventeen claims reproduced on the dataset, eleven partially, one not
reproduced and 23 blocked, 14 for missing data, eight for insufficient metadata
and one, `latency-no-difference-pre`, for underspecified methods. Twenty
outcomes rest on an assumption, 19 of them on one of the readings the claims
file names for details the paper leaves open and
`shape-no-region-difference-trained` on the block size used to cut unstable
recordings. The first verification round agreed with 51 of the 52 outcomes and
gave `shape-no-region-difference-trained` as partially reproduced where the
record had blocked; the author took it. The second round agreed with all 52,
and nothing was proposed after it, so there was no third round. CRCNS pfc-3 is
recorded as `unversioned`. The paper, Meyer, Qi, Stanford and Constantinidis,
"Stimulus Selectivity in Dorsal and Ventral Prefrontal Cortex after Training in
Working Memory Tasks" (J Neurosci 31(17):6266-6276), records single neurons in
four monkeys before training, after spatial training and after training in
spatial, feature and conjunction tasks, and reports that before training dorsal
neurons respond more often and are more selective for location while ventral
neurons are more selective for shape, and that training recruits more neurons
and raises firing rates but lowers selectivity. The claims before training and
after all tasks could mostly be tested; those on the stage after spatial
training, the parts of dorsal cortex, the hemispheres, the conjunction task and
behavior could not. The claims were written from the version of record; the
paper cites no supplement and links no code. The readings cover the
responsiveness test, the cut to stable trials, the neurons counted, the base of
the percentages and the pretraining group, up to 96 combinations for most
claims and 192 at most, and most criteria accept a match under one. Nine of the
17 reproduced outcomes fail under the main reading, the weakest being
`recruitment-ventral-delay` (7 of 96 combinations), `spatial-incidence-pre` and
`fig5a-spatial-si-pre` (4 of 48 each). Before training, 46.7% of dorsal and
23.0% of ventral neurons respond to the stimuli against 37 and 9%, so
`fig3a-visual-incidence-pre` is partial, though dorsal is higher under all 24
combinations. After all tasks the stimulus rates rise, more so in ventral
neurons (83 of 96 combinations), and the selectivity index falls for location
(p = 1.5e-06) and shape (p = 0.0075) in the main reading; the contrast ratio
falls because both the best and the worst rates rise, and their absolute
difference is not eroded. `shape-incidence-no-difference-pre` is not reproduced:
25.0% of responsive dorsal and 11.5% of ventral neurons are shape selective
(p = 0.0014). The sheet TaskResponses appears to hold the authors' own lists of
responsive neurons, and with them, as a variant that decides nothing, the 18
percentages compared differ from the paper's by 1.4 points on average against
9.9 with the main reading, seven claims would become reproduced, this one among
them (p = 0.13), and two would no longer be met. The record therefore puts the
shortfalls down to an unspecified test more than a conflict with the data, and
for the shape claim only in part, as the lists' shares in the main reading's
numbers of neurons would give p = 0.028. Round 1 found that a reading of the
neurons counted had been left out, that the main reading's false-positive rate
was not reported and that several outcomes depended on the reading; in reply
the reading was added, which changed no outcome, and a simulation showed that
the main reading selects 16 to 22% of neurons without a response for the
stimulus and 31 to 38% for the delay. Round 2 found four `measured` values that
were not those of the adopted reading, an unstated dependence on Student's test
in `shape-si-pre-spatially-selective` and sentences the outputs did not support,
which were corrected, and would have rated the duplicate units critical, which
the author took. The author asked a reader no questions. The author's work took
about 20 minutes, and the notebook ran in 70 s at first and 75 s after the first
revision. The first parser stopped on files with an empty `MatData` and one
development script had a variable clash, both fixed before the final runs.

The recordings of monkey BE after spatial training are not in the dataset
(major): the files hold 73 neurons of that stage, all from AD, where the paper
has 339 from AD and BE, and TaskResponses names 60 neurons with visual responses
that have no file, which with the 20 listed for AD make the paper's 80. This
blocks 12 claims. 186 pairs of files in 23 sessions hold the same unit under two
neuron numbers, with identical spike times in every trial with at least three
spikes of the shorter file, and nothing in the files marks them (critical);
`SummaryDatabase.xlsx` never lists both files of a pair, so an analysis of the
listed neurons is not affected, but for 156 pairs it lists neither. A neuron's
position is given only as dorsal or ventral, with no part of dorsal cortex,
hemisphere, electrode or spike waveform (major). The 265 conjunction files are
not in `SummaryDatabase.xlsx`, and locations and shapes are given for one
example set only (major). No field gives the outcome of a trial and no trial is
marked as an error, so performance and response bias cannot be computed (major).
3380 of the 7931 files with trials are not listed in `SummaryDatabase.xlsx`, and
2164 of them belong to 867 neurons listed nowhere, so their area and training
stage are unknown (major). 18 neurons after training in all tasks are listed
once as dorsal and once as ventral (major). The files of AD after spatial
training have no choice-target times, like those from passive viewing, and
whether the monkey performed a task in them is not settled, while 40 files from
before training have target times (major). In SCR001 there is no fixation
period, 90 trials in 18 listed files have a short first delay, 31 files have an
empty `MatData` and 79 are logs of processing messages; TaskResponses is not
described; and the sheets list 1345 neurons before training and 1028 after all
tasks, where the paper has 1365 and 1012 (all minor). In the paper, the loss of
the regional difference in shape selectivity is put down to a decrease in dorsal
cortex and, two paragraphs later, in ventral cortex; the data show the larger
decrease in ventral neurons (-0.091 against -0.025 in mean index). Four
questions are put to the paper's authors: how responsive neurons were selected,
how trials were grouped and cut for stability, what the percentages and the 25%
and 31% differences are taken over with which monkeys form each pretraining
group, and how latency was measured.

The author's points on the protocol: it does not cover a dataset that holds the
authors' own selection when the criterion names other readings, and the lists
were shown as a variant; the criteria accept a match under any one reading where
the protocol asks for agreement or an assumption, and mixed results were marked
as assumed; no rule says that a lone match among up to 96 combinations is weak
evidence, and the number of matching combinations is given in the notes; it is
unclear whether a claim about two pooled monkeys should be tested on one, and
those claims were blocked; `blocked_by` takes one value where several reasons
apply; one recording deposited as two is a `critical` example, but the sheets
never list both files of a pair, and it was first rated `major`; and the Figure 4
criterion does not say how to treat equal rates, and either order was accepted.
E
cat > summaries/meyer-2011-01.md <<'E'
Most of the paper's main findings that could be tested hold up in this data, several only under some readings of its methods. Before training, dorsal prefrontal neurons were more often responsive and spatially selective, while ventral neurons had stronger shape selectivity; after training in all tasks, firing rates rose and selectivity fell. Shape-selective neurons were more common in dorsal cortex before training (25.0% against 11.5%), where the paper finds no difference, at least partly because its test for responsive neurons is not specified. The effects of spatial training alone could not be tested, as one monkey's recordings are missing. Nor could the localization of training effects to the principal sulcus, as the data give no finer recording positions.
E
wc -w summaries/meyer-2011-01.md; grep -nE '—|–|\brather\b|\*\*' docs/pilot-notes/meyer-2011-01.md summaries/meyer-2011-01.md; awk 'length>81' docs/pilot-notes/meyer-2011-01.md
python - <<'E'
import yaml,collections
a=yaml.safe_load(open('attempts/meyer-2011-01.yaml'))
o=a['outcomes'];print(collections.Counter((x['outcome'],x.get('blocked_by')) for x in o),sum(bool(x.get('assumed')) for x in o))
E
git status --short docs summaries
```

```
"papers": [
    {
     "doi": "10.7554/elife.18834",
     "title": "Measurements and models of electric fields in the in vivo human brain during transcranial electric stimulation",
     "relation": "IsDescribedBy",
     "resource_type": "JournalArticle",
     "preprint": false
    }
   ],
   "catalystneuro": []
  },
  {
   "id": "pfc-3",
   "name": "Single-neuron spike train recordings from macaque prefrontal cortex during a visual working memory task before and after training.",
   "url": "http://crcns.org/data-sets/pfc/pfc-3",
   "doi": "10.6080/K0ZW1HVD",
   "published_version": null,
   "asset_count": 5,
   "size_gb": 0.22,
   "data_standards": [
[... 36 more lines not kept]
```

**Agent**

# meyer-2011, Meyer et al. 2011

Seventeen claims reproduced on the dataset, eleven partially, one not reproduced and 23 blocked, 14 for missing data, eight for insufficient metadata and one, `latency-no-difference-pre`, for underspecified methods. Twenty outcomes rest on an assumption, 19 of them on one of the readings the claims file names for details the paper leaves open and `shape-no-region-difference-trained` on the block size used to cut unstable recordings. The first verification round agreed with 51 of the 52 outcomes and gave `shape-no-region-difference-trained` as partially reproduced where the record had blocked; the author took it. The second round agreed with all 52, and nothing was proposed after it, so there was no third round. CRCNS pfc-3 is recorded as `unversioned`. The paper, Meyer, Qi, Stanford and Constantinidis, "Stimulus Selectivity in Dorsal and Ventral Prefrontal Cortex after Training in Working Memory Tasks" (J Neurosci 31(17):6266-6276), records single neurons in four monkeys before training, after spatial training and after training in spatial, feature and conjunction tasks, and reports that before training dorsal neurons respond more often and are more selective for location while ventral neurons are more selective for shape, and that training recruits more neurons and raises firing rates but lowers selectivity. The claims before training and after all tasks could mostly be tested; those on the stage after spatial training, the parts of dorsal cortex, the hemispheres, the conjunction task and behavior could not. The claims were written from the version of record; the paper cites no supplement and links no code. The readings cover the responsiveness test, the cut to stable trials, the neurons counted, the base of the percentages and the pretraining group, up to 96 combinations for most claims and 192 at most, and most criteria accept a match under one. Nine of the 17 reproduced outcomes fail under the main reading, the weakest being `recruitment-ventral-delay` (7 of 96 combinations), `spatial-incidence-pre` and `fig5a-spatial-si-pre` (4 of 48 each). Before training, 46.7% of dorsal and 23.0% of ventral neurons respond to the stimuli against 37 and 9%, so `fig3a-visual-incidence-pre` is partial, though dorsal is higher under all 24 combinations. After all tasks the stimulus rates rise, more so in ventral neurons (83 of 96 combinations), and the selectivity index falls for location (p = 1.5e-06) and shape (p = 0.0075) in the main reading; the contrast ratio falls because both the best and the worst rates rise, and their absolute difference is not eroded. `shape-incidence-no-difference-pre` is not reproduced: 25.0% of responsive dorsal and 11.5% of ventral neurons are shape selective (p = 0.0014). The sheet TaskResponses appears to hold the authors' own lists of responsive neurons, and with them, as a variant that decides nothing, the 18 percentages compared differ from the paper's by 1.4 points on average against 9.9 with the main reading, seven claims would become reproduced, this one among them (p = 0.13), and two would no longer be met. The record therefore puts the shortfalls down to an unspecified test more than a conflict with the data, and for the shape claim only in part, as the lists' shares in the main reading's numbers of neurons would give p = 0.028. Round 1 found that a reading of the neurons counted had been left out, that the main reading's false-positive rate was not reported and that several outcomes depended on the reading; in reply the reading was added, which changed no outcome, and a simulation showed that the main reading selects 16 to 22% of neurons without a response for the stimulus and 31 to 38% for the delay. Round 2 found four `measured` values that were not those of the adopted reading, an unstated dependence on Student's test in `shape-si-pre-spatially-selective` and sentences the outputs did not support, which were corrected, and would have rated the duplicate units critical, which the author took. The author asked a reader no questions. The author's work took about 20 minutes, and the notebook ran in 70 s at first and 75 s after the first revision. The first parser stopped on files with an empty `MatData` and one development script had a variable clash, both fixed before the final runs.

The recordings of monkey BE after spatial training are not in the dataset (major): the files hold 73 neurons of that stage, all from AD, where the paper has 339 from AD and BE, and TaskResponses names 60 neurons with visual responses that have no file, which with the 20 listed for AD make the paper's 80. This blocks 12 claims. 186 pairs of files in 23 sessions hold the same unit under two neuron numbers, with identical spike times in every trial with at least three spikes of the shorter file, and nothing in the files marks them (critical); `SummaryDatabase.xlsx` never lists both files of a pair, so an analysis of the listed neurons is not affected, but for 156 pairs it lists neither. A neuron's position is given only as dorsal or ventral, with no part of dorsal cortex, hemisphere, electrode or spike waveform (major). The 265 conjunction files are not in `SummaryDatabase.xlsx`, and locations and shapes are given for one example set only (major). No field gives the outcome of a trial and no trial is marked as an error, so performance and response bias cannot be computed (major). 3380 of the 7931 files with trials are not listed in `SummaryDatabase.xlsx`, and 2164 of them belong to 867 neurons listed nowhere, so their area and training stage are unknown (major). 18 neurons after training in all tasks are listed once as dorsal and once as ventral (major). The files of AD after spatial training have no choice-target times, like those from passive viewing, and whether the monkey performed a task in them is not settled, while 40 files from before training have target times (major). In SCR001 there is no fixation period, 90 trials in 18 listed files have a short first delay, 31 files have an empty `MatData` and 79 are logs of processing messages; TaskResponses is not described; and the sheets list 1345 neurons before training and 1028 after all tasks, where the paper has 1365 and 1012 (all minor). In the paper, the loss of the regional difference in shape selectivity is put down to a decrease in dorsal cortex and, two paragraphs later, in ventral cortex; the data show the larger decrease in ventral neurons (-0.091 against -0.025 in mean index). Four questions are put to the paper's authors: how responsive neurons were selected, how trials were grouped and cut for stability, what the percentages and the 25% and 31% differences are taken over with which monkeys form each pretraining group, and how latency was measured.

The author's points on the protocol: it does not cover a dataset that holds the authors' own selection when the criterion names other readings, and the lists were shown as a variant; the criteria accept a match under any one reading where the protocol asks for agreement or an assumption, and mixed results were marked as assumed; no rule says that a lone match among up to 96 combinations is weak evidence, and the number of matching combinations is given in the notes; it is unclear whether a claim about two pooled monkeys should be tested on one, and those claims were blocked; `blocked_by` takes one value where several reasons apply; one recording deposited as two is a `critical` example, but the sheets never list both files of a pair, and it was first rated `major`; and the Figure 4 criterion does not say how to treat equal rates, and either order was accepted.

**Summary** (`summaries/meyer-2011-01.md`)

Most of the paper's main findings that could be tested hold up in this data, several only under some readings of its methods. Before training, dorsal prefrontal neurons were more often responsive and spatially selective, while ventral neurons had stronger shape selectivity; after training in all tasks, firing rates rose and selectivity fell. Shape-selective neurons were more common in dorsal cortex before training (25.0% against 11.5%), where the paper finds no difference, at least partly because its test for responsive neurons is not specified. The effects of spatial training alone could not be tested, as one monkey's recordings are missing. Nor could the localization of training effects to the principal sulcus, as the data give no finer recording positions.

**Source note (not in either file):** pfc-3 has no entry in `targets/dandisets.json`. I took its `catalystneuro` field from `targets/crcns.json`, where it is empty, so the notes have no conversion sentence.

## End of run

19 turns, 1 minutes, $1.21 at API prices, result: success.
