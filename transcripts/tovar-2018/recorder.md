# tovar-2018 · recorder · run 51157550847

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; ls summaries | head; ls transcripts/tovar-2018; python tools/readme_row.py tovar-2018; cat docs/pilot-notes/knierim-2000-02.md | head -5
```

**Agent calls Bash**

```bash
cat attempts/tovar-2018-01.yaml
```

```
<persisted-output>
Output too large (37KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0d82f018-a321-454d-91f2-05b95005471a/tool-results/b082ldyw8.txt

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
Output too large (106.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0d82f018-a321-454d-91f2-05b95005471a/tool-results/b5rrh1u90.txt

Preview (first 2KB):
schema_version: 3
id: tovar-2018-01
datasets:
- archive: crcns
  id: hc-15
  version: unversioned
  doi: 10.6080/K0VT1Q8N
  relation: primary
paper: doi:10.1152/jn.00659.2017
date: '2026-12-22'
entry: tovar-2018
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/tovar-2018.yaml; python3 -c "
import json
d=json.load(open('targets/dandisets.json'))
def w(x):
    if isinstance(x,dict):
        if any(isinstance(v,str) and 'hc-15' in v for v in x.values()): print(json.dumps(x,indent=1)[:5000])
        for k,v in x.items():
            if 'hc-15' in k: print(k,json.dumps(v)[:5000])
            w(v)
    elif isinstance(x,list):
        for v in x: w(v)
w(d)"
```

```
<persisted-output>
Output too large (66.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0d82f018-a321-454d-91f2-05b95005471a/tool-results/b09kb8ndi.txt

Preview (first 2KB):
# Claims for Tovar, Bridges, Wu, Randall, Audouard, Jang, Hansma & Kosik (2018), J Neurophysiol
# 120:306-320, "Action potential propagation recorded from single axonal arbors using
# multielectrode arrays", doi:10.1152/jn.00659.2017. Its data are in CRCNS hc-15
# (doi:10.6080/K0VT1Q8N).
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record (PyMuPDF text of the journal PDF, supplied under paper/), whole.
# The paper cites no supplement. The PDF's pages 3 to 11 were rendered to read the figures and the
# signs that the text prints as a replacement character (plus/minus, minus, =, <, >). The quotes are
# cut with "..." at those signs. The dataset's files were not looked at; the archive's title and
# data description were read to know which experiments it is meant to hold.
#
# Code read: https://github.com/dbridges/mea-tools (linked in the Methods), commit
# 047958363df9d02ac5c33d28d8f2835a001c27cb. It holds spike detection, OPTICS spike sorting, a
# tagger of co-firing electrode pairs, averaging around co-occurring spikes and a viewer (Python,
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/tovar-2018; wc *report.md; cat author-report.md
```

```
60   779  6191 author-report.md
   30   527  3150 author-revise-1-report.md
   24   424  2515 author-revise-2-report.md
   30   427  2573 claims-check-report.md
   40   488  2914 claims-report.md
  113  2305 13939 verifier-1-report.md
  102  1515  9037 verifier-2-report.md
  399  6465 40319 total
The attempt on Tovar et al. (2018) is written, passes the entry checks and runs from a clean environment. The verifier's handover package is built. Of 53 claims, 27 are reproduced, 10 partially reproduced, 8 not reproduced and 8 blocked. The examples with a printed electrode map match closely, but most outcomes over many signals rest on an assumption.

## 1. Outcomes

`*` marks the 26 outcomes that rest on an assumption.

| Outcome | Claims |
|---|---|
| Reproduced (27) | propagation-signals-in-every-recording\*, fig1c-f9-f10-offset, fig1d-latency-range, fig1d-next-occurrence-longer, consecutive-electrode-interval\*, fig1-example-velocity, fig1f-first-electrode-peak-scaled\*, fig2a-signals-per-recording\*, fig2b-electrodes-per-signal\*, spike-count-reduction\*, fig2d-firing-frequency\*, fig3a-cooccurrence-count, fig3c-latency-grows-with-distance\*, fig3c-mean-velocity\*, fig4b-temperature-example, fig4b-linear-fits, fig6c-ttx-amplitude-unchanged\*, ttx-array-isi, fig6de-ttx-example, detection-falls-with-amplitude\*, fig7b-emergence-and-elimination, fig7b-components-differ, fig7c-d6-always-first, fig7d-d6-amplitude-increase\*, fig7g-d6-spike-narrows, fig7h-latency-falls-then-rises, fig7h-f11-stable\* |
| Partially reproduced (10) | fig1c-invariant-order, fig1c-first-electrode-waveform, fig1e-first-electrode-largest\*, doubled-spacing\*, fig2e-sorting-efficiency\*, fig3a-averaging-reveals-electrodes\*, averaging-expands-signals\*, ttx-single-neuron-isi\*, fig7b-stable-electrodes, fig7e-expansion-contraction\* |
| Not reproduced (8) | fig1b-cooccurrence-count, fig1d-latency-cv, fig1f-shallow-amplitude-decline\*, electrodes-affected-share\*, fig4c-five-percent-per-degree\*, fig
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls summaries | head; ls -t summaries | wc -l; ls transcripts/tovar-2018; python tools/readme_row.py tovar-2018; head -8 docs/pilot-notes/knierim-2000-02.md; cat transcripts/tovar-2018/author-revise-*-report.md
```

**Agent calls Bash**

```bash
cd  cat transcripts/tovar-2018/verifier-1-report.md transcripts/tovar-2018/verifier-2-report.md
```

```
README.md
adams-2017-01.md
aimon-2019-01.md
alasfour-2024-01.md
allen-2026-01.md
alonso-2020-01.md
alvarez-estevez-2022-01.md
amjad-2025-01.md
amjad-2025-02.md
andreassen-2022-01.md
569
author-report.md
author-revise-1-report.md
author-revise-1.md
author-revise-2-report.md
author-revise-2.md
author.md
claims-check-report.md
claims-check.md
claims-report.md
[... 68 more lines not kept]
```

```
**Basis.** I worked from the notebook outputs, `mea.py`, the claims file, the paper, the archive's file list, and the linked mea-tools commit. I also ran `mea.py` on synthetic data. `docs/protocol.md`, `docs/archives/` and the attempt record were not supplied. The claims file has 53 claims: 45 tested and 8 blocked.

## A. Outcomes

Where FIND readings disagree and the criterion does not accept either one, I used the notebook's stated choice, FIND (b), except where noted. "By the letter" means the criterion is met but I consider the evidence weak.

| Claim | Outcome | Reason |
|---|---|---|
| propagation-signals-in-every-recording | reproduced | FIND (b) finds at least 5 signals in all 23 recordings. FIND (a) finds only 1 in three of them. |
| fig1b-cooccurrence-count | not_reproduced | Best count is 1526 (demo4, PAIR), 4 below the 1530 bound; all-six is 1044. The code's default two-polarity detection gives 1898, so this is a near miss that depends on detection. |
| fig1c-invariant-order | partially_reproduced | The paper's order is the most frequent (92.2, 47.6, 80.8%), but exceptions occur under both readings. |
| fig1c-first-electrode-waveform | partially_reproduced | F9 has the smallest relative initial positive peak, but E7 has a larger negative peak than F9 in all three recordings (stored-voltage demo2 by only 0.1 uV). |
| fig1c-f9-f10-offset | reproduced | 0.264 to 0.325 ms. |
| fig1d-latency-range | reproduced | demo4 mean is 1.098 ms, in the paper's order. This is marginal: demo2 is 1.123, and all medians and averages are 1.125 to 1.186, outside 0.9 to 1.1. |
| fig1d-latency-cv | not_reproduced | At most 2 of 5 CVs are in range, and 3 are needed for partial. Only a robust variant outside the criterion fits (demo4, 5 of 5). |
| fig1d-next-occurrence-longer | reproduced | Reading (a) ratios are all at least 15.6. Reading (b) fails. |
| consecutive-electrode-interval | reproduced | 0.067 ms (a) and 0.134 ms (b), both inside 0.03 to 0.33. |
| fig1-example-veloci
[... 197 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat transcripts/tovar-2018/claims-*report.md; python3 -c "
import json
d=json.load(open('targets/dandisets.json'))
def w(x):
    if isinstance(x,dict):
        if any(isinstance(v,str) and 'hc-15' in v for v in x.values()): print(json.dumps(x,indent=1)[:5000])
        for k,v in x.items():
            if 'hc-15' in k: print(k,json.dumps(v)[:5000])
            w(v)
    elif isinstance(x,list):
        for v in x: w(v)
w(d)"
```

```
`claims/tovar-2018.yaml` is ready for an attempt (`ready: true`). I made corrections in eight claims and two parts of the header, and recorded them under `checks`.

**Checker:** `claims/tovar-2018.yaml: 53 claims, 53 quotes, 2 statistical values, 0 problems`

I read the paper's full text, the rendered figures and the linked code at the cited commit. A pixel check confirmed eight of the ten electrode maps. It misread 1A and 6D, which I confirmed by eye. Every main finding has a claim, and no claim comes from another source. No claim ids or expected values changed.

**Changes**
- **Header, electrode pairs:** the second electrodes F6, H4, H3 and D5 (Figs 4A, 6D, 7A, 7C) come from the archive's data description, not the paper. The file now says so and adds a variant based on the paper alone.
- **Header, conflicts inside the paper:** I added four:
  - Fig 2A plots two recordings with only one signal.
  - The legend of Fig 2B counts 544 signals, but Fig 2A implies about 565.
  - Fig 7F plots 19 signals at 15 days, but the text says 18.
  - The text cites a Figure 3E that does not exist.
- **`propagation-signals-in-every-recording`, `fig7f-signal-lifetimes`:** the criteria now note the figure conflicts above; the rules are unchanged.
- **`fig1d-latency-cv`:** the 2.5 ms window is now marked as this file's choice, not the paper's.
- **`fig4c-five-percent-per-degree`:** the criterion now says how the 30 °C point enters the fit.
- **`fig6c-ttx-amplitude-unchanged`:**
  - "Did not reduce" is now "had no effect", as in the legend, and any effect counts against the claim.
  - The microvolt scale and the form of the ANOVA are named as choices.
- **`fig6f-ttx-slows-propagation`:** the slope without TTX was expected but missing from the rule; all four slopes now count.
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
cd  git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5; f=$(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); wc -w $f; set -- $f; cat $1 $2
```

```
docs/pilot-notes/adams-2017-01.md
docs/pilot-notes/aimon-2019-01.md
docs/pilot-notes/alasfour-2024-01.md
docs/pilot-notes/allen-2026-01.md
docs/pilot-notes/alonso-2020-01.md
 1134 docs/pilot-notes/adams-2017-01.md
 1230 docs/pilot-notes/aimon-2019-01.md
 1255 docs/pilot-notes/alasfour-2024-01.md
 1196 docs/pilot-notes/allen-2026-01.md
 1459 docs/pilot-notes/alonso-2020-01.md
 6274 total
# adams-2017, Adams et al. 2017

Three claims reproduced on the dataset and seven not reproduced; the four
claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
`with_inputs`) are counted apart, with one reproduced and three not
reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
`table3-analysis-subset`, that a PD participant with an empty Impact field
counts as Mild, and `individual-features-unreliable` and
[... 183 more lines not kept]
```

**Agent calls Bash**

```bash
cd  f=$(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); set -- $f; cat $3 $4
```

```
# alasfour-2024, Alasfour et al. 2024

One claim reproduced on the dataset and one not reproduced; the 28 claims that
also use the electrode-to-ROI projection matrices of Peterson et al. (2021a) on
Figshare (`with_inputs`) are counted apart, with 19 reproduced and 9 partially
reproduced, and the link claim `roi-projection-link`, which the author added,
is partially reproduced. No claim is blocked. 28 outcomes rest on an
assumption, the main reading of the details the paper leaves open, and many on
a criterion met under few of the readings. The first verification round agreed
with all 31 outcomes but raised problems that bore on them; in reply three
outcomes changed, and the second round agreed with all 31. Nothing was proposed
after it, so there was no third round. It pins version 0.220127.0436. The
paper, Alasfour and Gilja, "Consistent spectro-spatial features of human ECoG
successfully decode naturalistic behavioral states" (Front. Hum. Neurosci.
18:1388267), decodes talking against watching TV with LDA from the band power
(theta, alpha, beta, low and high gamma) of eight regions in five AJILE12
participants, and reports that inferior temporal high gamma decodes best at
69%, that region and band both affect accuracy with no interaction, which
bands rise and fall during talking, a three-class analysis with using
electronics, and per-participant accuracies above 70% when regions are
[... 181 more lines not kept]
```

**Agent calls Bash**

```bash
cd  f=$(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); set -- $f; cat $5; for s in $(ls summaries/*.md | tail -3); do echo "== $s"; cat $s; done
```

```
# alonso-2020, Alonso et al. 2020

Eight claims reproduced on the dataset, five partially, five not reproduced and
four blocked, three for missing data and one, `fig8-up-down-ramps`, as too large
to run; the link claim `deposit-models`, that the deposit holds the paper's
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
[... 97 more lines not kept]
```

**Agent calls Bash**

```bash
cd  wc -c attempts/tovar-2018-01.yaml; head -c 29000 attempts/tovar-2018-01.yaml
```

```
109031 attempts/tovar-2018-01.yaml
schema_version: 3
id: tovar-2018-01
datasets:
- archive: crcns
  id: hc-15
  version: unversioned
  doi: 10.6080/K0VT1Q8N
  relation: primary
paper: doi:10.1152/jn.00659.2017
date: '2026-12-22'
entry: tovar-2018
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
[... 419 more lines not kept]
```

**Agent calls Bash**

```bash
cd  tail -c +29001 attempts/tovar-2018-01.yaml | head -c 29000
```

```
rays, so not independent, where
    the paper's number comes from a larger set that is not deposited.
- claim: fig3c-latency-grows-with-distance
  outcome: reproduced
  notebook: reproduce_tovar_2018.ipynb
  output: claim:fig3c-latency-grows-with-distance
  notes: 'Latency rises with distance in 66.3% of 163 signals under FIND (b) and 63.0% of 46 under FIND
    (a), and in the pooled data (0.26 and 0.70 ms per mm). The trend is weak, with a pooled r of 0.07
    and 0.17 and a median r per signal of 0.21 and 0.17. One signal per reading has too few electrodes
    for a fit (at least three besides the index) and is left out. The arrays agree under FIND (b) (52
    to 87% positive), less so under FIND (a). Restricted to superthreshold electrodes it is clearer under
    FIND (b) (84.3% of 70 signals, median r 0.77). Question for the paper''s authors: by what rule were
    signals enumerated, and which averaged electrodes counted as carrying a spike?'
  assumed: true
  deviations:
  - Signals are found by FIND, adapted from the code's tagger, since the paper found them by eye. The
    criterion lets either reading of FIND decide. Resting on this rule is an assumption.
  - 'Assumed: an electrode carries a spike in an average when its negative peak passes six times the expected
    noise of the average (CONSTITUENTS b). The paper judged this by eye and prints no map for these signals.'
  - The index electrode is the signal's first electrode in FIND; taking the earliest averaged peak of
[... 390 more lines not kept]
```

**Agent calls Bash**

```bash
cd  tail -c +58001 attempts/tovar-2018-01.yaml | head -c 29000
```

```
s with peaks of 2 to 5 uV come before it.
  deviations:
  - CONSTITUENTS reading (a), the electrodes filled in the paper's map, decides, as the criterion allows
    either reading. Reading (b) is shown.
  - Maps exist for three of the seven days, so the outcome rests on those.
  - The electrodes of the three printed maps taken together on every day are a variant of this attempt.
- claim: fig7d-d6-amplitude-increase
  outcome: reproduced
  notebook: reproduce_tovar_2018.ipynb
  output: claim:fig7d-d6-amplitude-increase
  notes: 'The spike at D6 grows from 57.1 uV at 11 DIV to 168.7 at 15 DIV and is 97.1 at 26 DIV, larger
    on every later day than on the first. Its positive peak before the spike is 0.013 to 0.065 of the
    negative one, against 0.31 to 1.16 at G8 and 0.37 to 0.73 at the median of the others, on each day.
    Question for the paper''s authors: by what rule were signals enumerated, and which averaged electrodes
    counted as carrying a spike?'
  assumed: true
  deviations:
  - 'Assumed: an electrode carries a spike in an average when its negative peak passes six times the expected
    noise of the average (CONSTITUENTS b). The paper judged this by eye. It prints maps of this signal
    for 11, 17 and 26 DIV only (Figure 7C), so rule (b) picks the other electrodes whose median D6 is
[... 467 more lines not kept]
```

**Agent calls Bash**

```bash
cd  tail -c +87001 attempts/tovar-2018-01.yaml
```

```
IV. Expansion, gains and
      losses hold, and variants (100 averaged, at least 5 uV) do show a fall.
    response: Changed from partially reproduced to not reproduced. The criterion asks for a fall by 26
      DIV and names no partial result. The parts that hold and the variants that show a fall stay in the
      text.
  - claim: fig7f-signal-lifetimes
    agrees: true
    outcome: not_reproduced
    reason: No signal lasts all seven days, and 75 to 80% last one day. (Problem 6) Cells 106 and 108.
      Lifetimes rest on one of the paper's four arrays and on automatic re-detection. The D6/D5 pair has
      687 to 3863 co-occurrences on every day, yet no signal is found on all seven days. The failures
      partly measure instability of FIND, not loss of signals. (C) for each signal and day, the co-occurrence
      count and the FIND rule that failed. This would separate lost signals from missed detections.
    response: Added, for each signal and day, the co-occurrences and the rule that failed. On 35 of 210
      missing days (FIND b, match b) the pair still passes and was grouped otherwise, as D5 with D6 from
      17 DIV on. On 130 an electrode had fewer than 15 spikes. Counting the days on which the pair passes,
      2 of 37 last throughout and 21 of 37 one day. The text separates the two causes and drops the statement
      that the matching rule is the likely one. Outcome unchanged.
  - claim: lost-signals-do-not-return
    agrees: true
[... 403 more lines not kept]
```

**Agent calls Bash**

```bash
cd  head -c 29500 claims/tovar-2018.yaml
```

**Agent calls Bash**

```bash
cd  tail -c +29501 claims/tovar-2018.yaml | head -c 29500
```

```
# Claims for Tovar, Bridges, Wu, Randall, Audouard, Jang, Hansma & Kosik (2018), J Neurophysiol
# 120:306-320, "Action potential propagation recorded from single axonal arbors using
# multielectrode arrays", doi:10.1152/jn.00659.2017. Its data are in CRCNS hc-15
# (doi:10.6080/K0VT1Q8N).
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record (PyMuPDF text of the journal PDF, supplied under paper/), whole.
# The paper cites no supplement. The PDF's pages 3 to 11 were rendered to read the figures and the
# signs that the text prints as a replacement character (plus/minus, minus, =, <, >). The quotes are
# cut with "..." at those signs. The dataset's files were not looked at; the archive's title and
# data description were read to know which experiments it is meant to hold.
#
# Code read: https://github.com/dbridges/mea-tools (linked in the Methods), commit
# 047958363df9d02ac5c33d28d8f2835a001c27cb. It holds spike detection, OPTICS spike sorting, a
# tagger of co-firing electrode pairs, averaging around co-occurring spikes and a viewer (Python,
# pymea/), and a Mathematica library of imports, plots and burst statistics. It holds no script for
# a figure of the paper, no routine that decides which electrodes of an average carry a spike, no
# latency fits, no burstiness index and no statistical test. Those were done by eye, in Igor or in
# scripts that are not public.
[... 427 more lines not kept]
```

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

**Agent calls Bash**

```bash
tail -c +29501 claims/tovar-2018.yaml | head -c 29500
```

```
f at least 0.9
    value: 70
    tolerance: 7
    unit: percent
  depends_on:
  - fig2a-signals-per-recording
  criterion: The measure is the number of co-occurrences between two electrodes in sorted over unsorted
    spike trains (legend of Figure 2E). Sorting as in the code (sort_spikes), on 3-ms filtered
    waveforms, two principal components, OPTICS with the code's parameters and its automatic
    cut. Which sorted units of the two electrodes are counted is not stated. Reading, the pair of units
    with most co-occurrences, one per electrode; variant, one electrode sorted and the other unsorted.
    Reproduced within tolerance; partially reproduced when more than half of the signals reach 0.9.
- id: fig3a-cooccurrence-count
  statement: In the example of Figure 3A, D9 and F9 had more than 1,900 co-occurring spikes in 180 s.
  source: Results, Action potential propagation in single neurons at multiple sites, paragraph 1; Figure
    3A
  quote: This electrode pair had more than 1,900 co-occurring spikes in 180 s of recording.
  expected:
  - quantity: co-occurrences of D9 and F9 in 180 s (reported as more than 1,900)
    value: 1900
[... 435 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +59001 claims/tovar-2018.yaml | head -c 29500
```

```
ny signals being detected throughout the 15-day time window (18 signals), and almost as
    many being detected only on a single day (17 signals)
  expected:
  - quantity: share of signals detected throughout the 15 days (18 of 68)
    value: 26.5
    tolerance: 2.65
    unit: percent
  - quantity: share of signals detected on one day only (17 of 68)
    value: 25.0
    tolerance: 2.5
    unit: percent
  criterion: Signals by FIND on each day; signals on different days are the same when they share the sequence
    of electrodes, which the paper calls the signal's fingerprint. How much of a sequence has to
    recur is open. Readings, (a) the same index electrode and at least one other electrode in the same
    order; (b) the same two electrodes with most co-occurrences. Reproduced when both shares are
    within tolerance under one reading; partially reproduced when the lifetimes have their two largest
    counts at one day and at the full period but a share is outside. Figure 7F plots 19 signals at 15
    days where the Results say 18; 19 of 68 (27.9%) is inside the tolerance too.
- id: lost-signals-do-not-return
  statement: Once a propagation signal was no longer detected, it never reappeared at a later time.
[... 92 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i 'hc-15' -B8 -A25 targets/dandisets.json | head -80; grep -rl -i 'hc-15' targets | head; python3 -c "
import json
d=json.load(open('targets/dandisets.json'));print(type(d),str(d)[:1500])"; grep -rn -i "crcns" docs/pilot-notes/*.md | head -8; cat summaries/README.md | head -30; git status --short | head
```

```
targets/crcns.json
<class 'dict'> {'schema_version': 1, 'generated': '2026-12-08T09:25:19+00:00', 'source': 'https://api.dandiarchive.org/api', 'counts': {'public_dandisets': 691, 'with_a_paper': 374, 'with_a_published_version': 325, 'papers': 387, 'converted_by_catalystneuro': 52}, 'targets': [{'dandiset': '000003', 'name': 'Physiological Properties and Behavioral Correlates of Hippocampal Granule Cells and Mossy Cells', 'published_version': '0.261122.2143', 'asset_count': 101, 'size_gb': 1887.65, 'data_standards': ['Neurodata Without Borders (NWB)'], 'species': ['Mus musculus - House mouse'], 'approaches': ['behavioral approach', 'electrophysiological approach'], 'papers': [{'doi': '10.1016/j.neuron.2016.12.011', 'title': 'Physiological Properties and Behavioral Correlates of Hippocampal Granule Cells and Mossy Cells', 'relation': 'IsDescribedBy', 'resource_type': 'JournalArticle', 'preprint': False}], 'catalystneuro': ['contributor Baker, Cody of CatalystNeuro']}, {'dandiset': '000004', 'name': 'A NWB-based dataset and processing pipeline of human single-neuron activity during a declarative memory task', 'published_version': '0.220126.1852', 'asset_count': 87, 'size_gb': 6.2, 'data_standards': ['Neurodata Without Borders (NWB)'], 'species': ['Human'], 'approaches': ['electrophysiological approach'], 'papers': [{'doi': '10.1038/s41597-020-0415-9', 'title': 'A NWB-based dataset and processing pipeline of human single-neuron activity during a declarative memory task', 'relation': 'IsDescribedBy', 'resource_ty
docs/pilot-notes/aimon-2019-01.md:20:that one claim and agreed. CRCNS has one published state of fly-1, recorded as
docs/pilot-notes/asari-2009-01.md:8:third round. CRCNS data sets carry no version, so the record gives
docs/pilot-notes/asari-2009-02.md:8:and a third round reviewed that one claim and agreed. CRCNS data sets carry
docs/pilot-notes/bezaire-2016-01.md:99:The author's points on the protocol: crcns.md describes zip archives read in
docs/pilot-notes/b
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
grep -c '^  assumed: true' attempts/tovar-2018-01.yaml
cat > docs/pilot-notes/tovar-2018-01.md <<'EOF'
# tovar-2018, Tovar et al. 2018

Twenty-six claims reproduced on the dataset, nine partially, ten not reproduced
and eight blocked, seven for missing data and one, `ttx-burstiness-index`, for
underspecified methods. 26 outcomes rest on an assumption, most on the rule
used to find propagation signals or the rule for which electrodes carry a spike
in an averaged signal, both of which the paper did by eye. The first
verification round agreed with 50 of the 53 outcomes and gave
`fig1f-first-electrode-peak-scaled` as partially reproduced where the record had
reproduced, and `fig7b-stable-electrodes` and `fig7e-expansion-contraction` as
not reproduced where it had partially reproduced; the author took all three. The
second round agreed with all 53, and nothing was proposed after it, so there was
no third round. The version is recorded as `unversioned`. The paper, Tovar,
Bridges, Wu, Randall, Audouard, Jang, Hansma and Kosik, "Action potential
propagation recorded from single axonal arbors using multielectrode arrays" (J
Neurophysiol 120:306-320), records cultured mouse hippocampal neurons on
120-electrode arrays, takes groups of electrodes whose spikes repeatedly co-occur
in sequence as one neuron's action potential travelling along its axon, and
reports how common these propagation signals are, how averaging reveals more of
the arbor, that conduction speeds up by about 5% per degree and slows in TTX,
and how single arbors change over hours and days. The claims were written from
the version of record, which cites no supplement; the linked code
(dbridges/mea-tools) was read for method details and has no figure scripts,
latency fits, burstiness index or tests. The examples with a printed electrode
map match closely: warming gives slopes of 0.145 at 33 °C and 0.246 at 36 °C
against 0.147 and 0.246, with velocity up 17.0% and 32.6%, the TTX example slows
with dose (-0.141, -0.230 and -0.403 in 3, 5 and 10 nM), and the pooled median
interspike intervals are 79.5, 21.7 and 19.0 ms against 78.6, 21.9 and 19.0. The
claims over many signals are weaker. Signals were found by two readings of the
code's pair tagger, (a) connected sets of pairs and (b) an index electrode with
the electrodes it leads, and no one reading reproduces both panels of Figure 2:
signals per recording pass only under (a), 4.105 against a lower edge of 4.1,
and electrodes per signal only under (b), 3.30 against 4.1. The mean velocity of
0.80 m/s is reproduced by the letter only, as 34% of the fits are negative and
leaving out the four largest speeds of 163 gives 0.26. The rise per degree
(1.70% against 5.2) and the slowing in TTX across signals (mean slopes 0.525,
0.391 and 0.590, where the paper has -0.14, -0.21 and -0.39) are not reproduced,
which the record puts down to the assumed electrode rule at least as much as to
the paper's claims: it admits small dips, and a peak can jump from one dip to
another between recordings. Keeping each peak within 0.5 ms of its control time
gives 3.95% per degree, but the evidence for slowing depends on the variant and
is weak. The example's co-occurrence count misses by 4 events (1,526 against
1,700), and its latencies vary more than the paper says unless the tails are
removed. In the arbor followed for 15 days the D6 claims and the latency changes
reproduce, but the electrode count does not fall by 26 days in vitro (44 at 21
and 26), no signal is found on all seven days, 75.0 to 80.0% are found on one
day only, and three to five signals return after a gap. The blocked claims need
the recording of Figure 2C, human iPSC-derived neurons, a second 30 °C recording,
steps of 2 °C, the axon image, 20 nM TTX or a temperature series in TTX, and the
burstiness index is defined only by a citation whose text was not available.
Round 1 found that reading (b) favours a largest first electrode by
construction, that it had been chosen for its closeness to a tested result, that
the electrode rule lets peaks jump, and that the lifetime failures partly measure
the instability of the signal finding; in reply groups formed without spike
counts, fits with restricted peak windows and a day-by-day account of missing
signals were added, the file decoder was checked against a plain h5py read in all
23 files and the port of the spike sorting against the authors' code on 24
electrodes, and two questions went to a reader in `questions/tovar-2018.yaml`
(whether the Figure 3A test should use spikes before averaging, and whether
signals should be indexed by the earliest electrode). Round 2 found sentences the
outputs did not support, chiefly on the slowing in TTX, which were corrected, and
noted that the TTX amplitude test could miss a fall: with peaks held within 0.5
ms the subthreshold ratio in 10 nM is 0.869 (p = 0.029), though the second
control also falls, to 0.903, so a modest fall is not excluded. The two clean
runs of the first version took 8 and 9 minutes, with about 6 GB in the largest
process, and the final one 724 s. One early development run stopped on the
author's own range check, because a saturated electrode reached the converter's
limit; the check was fixed, and nothing failed in the final run.

Every one of the 23 files names its array 120MEA200/30iR, with 200 um between
electrodes, where the paper and the data description state 100 um (major); the
voltages cannot settle which is right, the attempt uses 100 um, and at 200 um
every distance and velocity would double. The recording the data description
calls hour 25 (2015_10_07_11299_0012) begins 15.0 h after hour 0 by the files' own
start times, while the hour 6 file begins 6.05 h after it as described; the paper
gives a 25-h window and also speaks of a change over 14 h (major). The dataset
holds the paper's example recordings only, and not all of those: the second 30 °C
recording of Figure 4B, the hourly recordings of Figure 7B between hours 6 and
25, the second TTX array, the 20 nM TTX recording, the temperature series in steps
of 2 °C, the iPSC recordings and three of the four arrays followed for 15 days are
not there (major), though the archive presents the deposit as examples. The 23
recordings come from six arrays, so the population values do not rest on
independent recordings. Electrode H7 of 2016_02_26_11316_0004 reaches the limits
of the 16-bit converter in 1,612 samples, an artefact (minor). The data
description names six files of the long series with the ending _0001 that in the
archive end in _0002 to _0007, and lists two electrode pairs with few co-occurring
spikes, C4 and B4 (9 and 3 events) and G11 and G10 (14 and 12) (minor). The linked
code detects positive as well as negative peaks by default, which the Methods do
not describe, and with both the Figure 1 example has 1,898 co-occurrences in place
of 1,526. In the paper, the P value of Figure 1F and the r2 of Figure 4C differ
between Results and legend, 70.4% is not a whole number of 28 groups, Figure 7F
shows 19 signals at 15 days where the Results give 18, and the Results cite a
Figure 3E that does not exist. Four questions are put to the paper's authors: by
what rule signals were enumerated and separated, which averaged electrodes were
counted and fitted and whether outlying points were left out, what formula and
weights the burstiness index used and how it was applied across electrodes, and
which recording is Figure 1 and whether events were excluded.

The author's points on the protocol: some criteria give no rule for a partial
result, and partially reproduced was used when one of several conditions held and
not reproduced when a single condition failed; the claims file accepts either
reading for some claims and is silent for others, where one reading was adopted
for all; it does not cover a named reading that fails its own control, as the
electrode rule does between two control recordings, and the outcome it gives was
kept with the variants beside it; the claims file defines the index electrode in
two ways, and the signal-finding definition was used; `measured` cannot leave out
one expected value, and it was omitted for `ttx-array-isi`, where only one of the
two cultures is deposited; it does not say how far to search for a method defined
only in a paywalled citation, and the claim was blocked after the abstract, a
later preprint and the code were checked; and it is unclear whether data the
archive never promised counts as `data_missing`, which was recorded as major with
a note that the deposit is presented as examples.
EOF
cat > summaries/tovar-2018-01.md <<'EOF'
Spikes that travel in sequence across electrodes, read as one neuron's action potential moving along its axon, were found in every recording, but not all of the paper's findings about them held up. In the worked examples, warming sped up conduction (by 32.6% at 36 °C, as reported) and TTX slowed it. Across many signals, the 5% rise per degree and the slowing in TTX did not reproduce, most likely because the paper does not say which electrodes were fitted. Signals lasting the full 15 days, and lost signals never returning, also did not reproduce, partly because an automatic rule replaced the authors' detection by eye. Resolving 2 °C steps could not be tested, as those recordings are not in the dataset.
EOF
wc -w docs/pilot-notes/tovar-2018-01.md summaries/tovar-2018-01.md
grep -n -i -E 'rather|—|\*\*' docs/pilot-notes/tovar-2018-01.md summaries/tovar-2018-01.md
awk 'length>84' docs/pilot-notes/tovar-2018-01.md; git status --short docs summaries claims attempts entries
```

```
26
1458 docs/pilot-notes/tovar-2018-01.md
 122 summaries/tovar-2018-01.md
1580 total
?? docs/pilot-notes/tovar-2018-01.md
?? summaries/tovar-2018-01.md
```

**Agent calls Bash**

```bash
python3 - <<'EOF'
p='docs/pilot-notes/tovar-2018-01.md'
s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
r("""The example's co-occurrence count misses by 4 events (1,526 against
1,700), and its latencies vary more than the paper says unless the tails are
removed. In the arbor followed for 15 days the D6 claims and the latency changes
reproduce,""","""The Figure 1 example has 1,526 co-occurrences against
1,700, 4 events short of the tolerance, and its latencies vary more than the
paper says; with the tails removed they come near its range in two of the three
recordings. In the arbor followed for 15 days the claims on electrode D6 and the
latency changes reproduce,""")
r("""interspike intervals are 79.5, 21.7 and 19.0 ms against 78.6, 21.9 and 19.0. The
claims""","""interspike intervals are 79.5, 21.7 and 19.0 ms in control, 5 and 10 nM TTX
against 78.6, 21.9 and 19.0. The claims""")
open(p,'w').write(s)
open('summaries/tovar-2018-01.md','w').write("""Spikes travelling in sequence across electrodes, read as one neuron's action potential moving along its axon, were found in every recording, but only some of the paper's findings about them held up. In the worked examples, warming sped up conduction (by 32.6% at 36 °C, as reported) and TTX slowed it. Across many signals, the 5% rise per degree and the slowing in TTX did not reproduce, most likely because the paper does not say which electrodes were fitted. The reported signal lifetimes over 15 days did not reproduce either, partly because an automatic rule replaced detection by eye. Resolving 2 °C steps could not be tested, as those recordings are not in the dataset.
""")
EOF
wc -w summaries/tovar-2018-01.md; cat docs/pilot-notes/tovar-2018-01.md summaries/tovar-2018-01.md
```

```
115 summaries/tovar-2018-01.md
# tovar-2018, Tovar et al. 2018

Twenty-six claims reproduced on the dataset, nine partially, ten not reproduced
and eight blocked, seven for missing data and one, `ttx-burstiness-index`, for
underspecified methods. 26 outcomes rest on an assumption, most on the rule
used to find propagation signals or the rule for which electrodes carry a spike
in an averaged signal, both of which the paper did by eye. The first
verification round agreed with 50 of the 53 outcomes and gave
`fig1f-first-electrode-peak-scaled` as partially reproduced where the record had
reproduced, and `fig7b-stable-electrodes` and `fig7e-expansion-contraction` as
not reproduced where it had partially reproduced; the author took all three. The
second round agreed with all 53, and nothing was proposed after it, so there was
no third round. The version is recorded as `unversioned`. The paper, Tovar,
Bridges, Wu, Randall, Audouard, Jang, Hansma and Kosik, "Action potential
propagation recorded from single axonal arbors using multielectrode arrays" (J
Neurophysiol 120:306-320), records cultured mouse hippocampal neurons on
120-electrode arrays, takes groups of electrodes whose spikes repeatedly co-occur
in sequence as one neuron's action potential travelling along its axon, and
reports how common these propagation signals are, how averaging reveals more of
[... 95 more lines not kept]
```

**Agent**

The two files are written; I'm evening out the line wrapping before I finish.

**Agent calls Bash**

```bash
python3 - <<'EOF'
import textwrap
p='docs/pilot-notes/tovar-2018-01.md'
ps=open(p).read().strip().split('\n\n')
out=[ps[0]]+[textwrap.fill(' '.join(x.split()),79,break_on_hyphens=False,break_long_words=False) for x in ps[1:]]
open(p,'w').write('\n\n'.join(out)+'\n')
EOF
awk 'length>82' docs/pilot-notes/tovar-2018-01.md; grep -c '' docs/pilot-notes/tovar-2018-01.md; git status --short docs summaries attempts entries claims
```

```
117
?? docs/pilot-notes/tovar-2018-01.md
?? summaries/tovar-2018-01.md
```

**Agent**

# tovar-2018, Tovar et al. 2018

Twenty-six claims reproduced on the dataset, nine partially, ten not reproduced and eight blocked, seven for missing data and one, `ttx-burstiness-index`, for underspecified methods. 26 outcomes rest on an assumption, most on the rule used to find propagation signals or the rule for which electrodes carry a spike in an averaged signal, both of which the paper did by eye. The first verification round agreed with 50 of the 53 outcomes and gave `fig1f-first-electrode-peak-scaled` as partially reproduced where the record had reproduced, and `fig7b-stable-electrodes` and `fig7e-expansion-contraction` as not reproduced where it had partially reproduced; the author took all three. The second round agreed with all 53, and nothing was proposed after it, so there was no third round. The version is recorded as `unversioned`. The paper, Tovar, Bridges, Wu, Randall, Audouard, Jang, Hansma and Kosik, "Action potential propagation recorded from single axonal arbors using multielectrode arrays" (J Neurophysiol 120:306-320), records cultured mouse hippocampal neurons on 120-electrode arrays, takes groups of electrodes whose spikes repeatedly co-occur in sequence as one neuron's action potential travelling along its axon, and reports how common these propagation signals are, how averaging reveals more of the arbor, that conduction speeds up by about 5% per degree and slows in TTX, and how single arbors change over hours and days. The claims were written from the version of record, which cites no supplement; the linked code (dbridges/mea-tools) was read for method details and has no figure scripts, latency fits, burstiness index or tests. The examples with a printed electrode map match closely: warming gives slopes of 0.145 at 33 °C and 0.246 at 36 °C against 0.147 and 0.246, with velocity up 17.0% and 32.6%, the TTX example slows with dose (-0.141, -0.230 and -0.403 in 3, 5 and 10 nM), and the pooled median interspike intervals are 79.5, 21.7 and 19.0 ms in control, 5 and 10 nM TTX against 78.6, 21.9 and 19.0. The claims over many signals are weaker. Signals were found by two readings of the code's pair tagger, (a) connected sets of pairs and (b) an index electrode with the electrodes it leads, and no one reading reproduces both panels of Figure 2: signals per recording pass only under (a), 4.105 against a lower edge of 4.1, and electrodes per signal only under (b), 3.30 against 4.1. The mean velocity of 0.80 m/s is reproduced by the letter only, as 34% of the fits are negative and leaving out the four largest speeds of 163 gives 0.26. The rise per degree (1.70% against 5.2) and the slowing in TTX across signals (mean slopes 0.525, 0.391 and 0.590, where the paper has -0.14, -0.21 and -0.39) are not reproduced, which the record puts down to the assumed electrode rule at least as much as to the paper's claims: it admits small dips, and a peak can jump from one dip to another between recordings. Keeping each peak within 0.5 ms of its control time gives 3.95% per degree, but the evidence for slowing depends on the variant and is weak. The Figure 1 example has 1,526 co-occurrences against 1,700, 4 events short of the tolerance, and its latencies vary more than the paper says; with the tails removed they come near its range in two of the three recordings. In the arbor followed for 15 days the claims on electrode D6 and the latency changes reproduce, but the electrode count does not fall by 26 days in vitro (44 at 21 and 26), no signal is found on all seven days, 75.0 to 80.0% are found on one day only, and three to five signals return after a gap. The blocked claims need the recording of Figure 2C, human iPSC-derived neurons, a second 30 °C recording, steps of 2 °C, the axon image, 20 nM TTX or a temperature series in TTX, and the burstiness index is defined only by a citation whose text was not available. Round 1 found that reading (b) favours a largest first electrode by construction, that it had been chosen for its closeness to a tested result, that the electrode rule lets peaks jump, and that the lifetime failures partly measure the instability of the signal finding; in reply groups formed without spike counts, fits with restricted peak windows and a day-by-day account of missing signals were added, the file decoder was checked against a plain h5py read in all 23 files and the port of the spike sorting against the authors' code on 24 electrodes, and two questions went to a reader in `questions/tovar-2018.yaml` (whether the Figure 3A test should use spikes before averaging, and whether signals should be indexed by the earliest electrode). Round 2 found sentences the outputs did not support, chiefly on the slowing in TTX, which were corrected, and noted that the TTX amplitude test could miss a fall: with peaks held within 0.5 ms the subthreshold ratio in 10 nM is 0.869 (p = 0.029), though the second control also falls, to 0.903, so a modest fall is not excluded. The two clean runs of the first version took 8 and 9 minutes, with about 6 GB in the largest process, and the final one 724 s. One early development run stopped on the author's own range check, because a saturated electrode reached the converter's limit; the check was fixed, and nothing failed in the final run.

Every one of the 23 files names its array 120MEA200/30iR, with 200 um between electrodes, where the paper and the data description state 100 um (major); the voltages cannot settle which is right, the attempt uses 100 um, and at 200 um every distance and velocity would double. The recording the data description calls hour 25 (2015_10_07_11299_0012) begins 15.0 h after hour 0 by the files' own start times, while the hour 6 file begins 6.05 h after it as described; the paper gives a 25-h window and also speaks of a change over 14 h (major). The dataset holds the paper's example recordings only, and not all of those: the second 30 °C recording of Figure 4B, the hourly recordings of Figure 7B between hours 6 and 25, the second TTX array, the 20 nM TTX recording, the temperature series in steps of 2 °C, the iPSC recordings and three of the four arrays followed for 15 days are not there (major), though the archive presents the deposit as examples. The 23 recordings come from six arrays, so the population values do not rest on independent recordings. Electrode H7 of 2016_02_26_11316_0004 reaches the limits of the 16-bit converter in 1,612 samples, an artefact (minor). The data description names six files of the long series with the ending _0001 that in the archive end in _0002 to _0007, and lists two electrode pairs with few co-occurring spikes, C4 and B4 (9 and 3 events) and G11 and G10 (14 and 12) (minor). The linked code detects positive as well as negative peaks by default, which the Methods do not describe, and with both the Figure 1 example has 1,898 co-occurrences in place of 1,526. In the paper, the P value of Figure 1F and the r2 of Figure 4C differ between Results and legend, 70.4% is not a whole number of 28 groups, Figure 7F shows 19 signals at 15 days where the Results give 18, and the Results cite a Figure 3E that does not exist. Four questions are put to the paper's authors: by what rule signals were enumerated and separated, which averaged electrodes were counted and fitted and whether outlying points were left out, what formula and weights the burstiness index used and how it was applied across electrodes, and which recording is Figure 1 and whether events were excluded.

The author's points on the protocol: some criteria give no rule for a partial result, and partially reproduced was used when one of several conditions held and not reproduced when a single condition failed; the claims file accepts either reading for some claims and is silent for others, where one reading was adopted for all; it does not cover a named reading that fails its own control, as the electrode rule does between two control recordings, and the outcome it gives was kept with the variants beside it; the claims file defines the index electrode in two ways, and the signal-finding definition was used; `measured` cannot leave out one expected value, and it was omitted for `ttx-array-isi`, where only one of the two cultures is deposited; it does not say how far to search for a method defined only in a paywalled citation, and the claim was blocked after the abstract, a later preprint and the code were checked; and it is unclear whether data the archive never promised counts as `data_missing`, which was recorded as major with a note that the deposit is presented as examples.

---

Spikes travelling in sequence across electrodes, read as one neuron's action potential moving along its axon, were found in every recording, but only some of the paper's findings about them held up. In the worked examples, warming sped up conduction (by 32.6% at 36 °C, as reported) and TTX slowed it. Across many signals, the 5% rise per degree and the slowing in TTX did not reproduce, most likely because the paper does not say which electrodes were fitted. The reported signal lifetimes over 15 days did not reproduce either, partly because an automatic rule replaced detection by eye. Resolving 2 °C steps could not be tested, as those recordings are not in the dataset.

## End of run

23 turns, 2 minutes, $1.34 at API prices, result: success.
