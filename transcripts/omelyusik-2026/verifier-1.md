# omelyusik-2026 · verifier-1 · run 52537944127

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -laR . | grep -v '^c' | head -60; wc -c paper/* *.py *.y* *.md 2>/dev/null
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 24000 omelyusik-2026.yaml
```

**Agent calls Bash**

```bash
tail -c +24001 omelyusik-2026.yaml | head -c 24000
```

```
# Claims for Omelyusik, Davis, Nair, Noudoost, Hackett, Smith, Rahimpour, Rolston & Kundu,
# "Frontotemporal bursting supports human working memory", NeuroImage 327 (2026), 121718, on
# OPENNEURO:ds006136.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-29, protocol as stated in docs/protocol.md (pilot-20).
#
# Text read: the full text as served by PubMed Central (PMC13143355, open access, JATS flattened
# to paper/10.1016-j.neuroimage.2026.121718.txt), with main text, Methods, Tables 1 and 2 and
# the legends of Figures 1 to 5; and the supplement (NIHMS2147048-supplement-1.docx, SI Methods
# and Results, Figures S1 to S18 with their images, Tables S1 and S2). No PDF was supplied, so
# the images of main Figures 1 to 5 were not seen. Quotes marked "supplement" in `source` are in
# the docx, not in the .txt; check them against text extracted from the docx.
#
# Code read: github.com/V-Marco/FT-bursting-WM, commit ba9ab099e8bd19a64af156172f8b90e64e312b1d
# (utils.py, figure_23.ipynb, figure_4.ipynb, figure_5.ipynb, matlab_scripts), and the package it
# requires, github.com/V-Marco/burst_toolbox, commit bc43e00dd1ff2d9b3929a2f345e4bbc93bd62054
# (dsp.py, bursts.py, stats.py, coupling.py). They cover Figures 2 to 5. They hold no code for
# the behaviour, the Spearman correlations, the trial-balanced PBC, the mutual information, or
# the choice of broadband-modulated channels. Listing the notebooks also showed the first rows
# of the printed LFP and power tables; no use was made of them. The stored figure outputs of the
[... 359 more lines not kept]
```

```
trials
  criterion: As fig2c-lmfg-burst-rate, for RMTG beta. Reproduced when beta has a positive cluster in
    encoding and in the delay; partially reproduced when in one of them only.
- id: figs3-rmtg-delay-rate
  statement: In RMTG the delay-period trial-by-trial burst rate is 0.72 bursts per second for high
    gamma and 0.19 for beta.
  source: Results, Bursting also occurs in the human lateral temporal lobe during WM, paragraph 1;
    Figure S3a
  quote: Mean delay-period trial-by-trial burst rates were 0.72 ± 0.23 bursts per second for high
    gamma bursts and 0.19 ± 0.1 bursts per second for beta bursts
  expected:
  - quantity: RMTG high gamma burst rate, delay, correct trials
    value: 0.72
    tolerance: 0.23
    unit: bursts/s
  - quantity: RMTG beta burst rate, delay, correct trials
    value: 0.19
    tolerance: 0.1
    unit: bursts/s
  criterion: As figs3-lmfg-delay-rate, for the 30 channels of RMTG, whose bars in Figure S3a show
[... 420 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +48001 omelyusik-2026.yaml
```

```
The modes are the two phase bins with the
    highest mean density, labelled by the left edge (code). The tolerance is one bin of 20 degrees,
    the resolution of the measure. Each direction's two modes are matched in either order.
    Reproduced when all four match under one reading of the correction; partially reproduced when
    the two modes of LMFG phase and RMTG bursts match and the others do not.
- id: figs9-pbc-performance
  statement: With trial numbers balanced, delay-period PBC between LMFG beta phase and RMTG high gamma
    bursts is higher in correct than in incorrect trials.
  source: Results, Phase-burst coupling, paragraph 2; Figure S9; supplement, PBC versus WM performance
  quote: frontotemporal beta-high gamma PBC between left PFC and RMTG was elevated for correct compared
    to incorrect trials during the delay period
  statistics:
  - about: correct against incorrect over time
    test: cluster-based permutation test
    p: 0.05
    p_relation: "<"
    corrected: cluster
    n: 66 channel pairs, 2 subjects
  - about: delay, correct against incorrect (printed on Figure S9a)
    test: post-hoc pairwise test after 2-way ANOVA
[... 363 more lines not kept]
```

**Agent calls Bash**

```bash
cat owm.py | head -c 28000
```

```
"""Loading and measures for OPENNEURO:ds006136 (Omelyusik et al. 2026), snapshot 1.0.1.

Where each parameter comes from. "Criterion" is claims/omelyusik-2026.yaml, whose opening comment
defines POWER, BURSTS, PERIODS, CLUSTER-FIX, CLUSTER-PERF, N-a, N-b, GLME, PBC and the readings, and
cites the paper or its code for each. "Code" is github.com/V-Marco/FT-bursting-WM at ba9ab09 and the
package it requires, github.com/V-Marco/burst_toolbox at bc43e00.

- Bands 12-30 and 70-140 Hz, filter order 5 (criterion POWER; Methods, Detection of
  broadband-modulated channels). Order 6 is the toolbox's (dsp.py), a variant.
- Burst threshold, baseline trials, durations and extension: criterion BURSTS; the steps are those
  of toolbox bursts.py, detect_bursts. One detail differs. In the toolbox a run above threshold that
  touches the first or last sample of a trial is never tested for duration, so short ones stay. The
  Methods ask for "at least 3 cycles" of every burst, so the main result tests those runs too
  (`edge=False`); the variants "toolbox edges" keep them (`edge=True`), with order 5 and with order 6.
- Phase: Hilbert angle after an order 6 band-pass (criterion PBC; coupling.py).
- Cluster tests: criterion CLUSTER-FIX and CLUSTER-PERF. Swapping the members of a pair flips the
  sign of their difference, so permutations are sign flips. When all 2^n flips number fewer than the
  permutations asked for they are all used, as scipy's permutation_test does (the function the code
  calls). A permutation without a cluster counts as a largest cluster of 0 in N-a (Maris and
  Oostenveld 2007, cited by the Methods); the code drops it, as N-b does here.
[... 594 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28001 owm.py; mkdir -p $TMPDIR/s; cat > $TMPDIR/s/nb.py <<'E'
import json
n=json.load(open('reproduce_omelyusik_2026.ipynb'))
for i,c in enumerate(n['cells']):
    print(f"\n=== [{i}] {c['cell_type']} ec={c.get('execution_count')}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain') or o.get('traceback') or ''
        print('--- OUT',o['output_type'],list(o.get('data',{}).keys())); print(''.join(t))
E
python3 $TMPDIR/s/nb.py > $TMPDIR/s/nb.txt; wc -c $TMPDIR/s/nb.txt; echo $TMPDIR
```

```
j])
                       + nll(r.x - E[i] - E[j])) / (4 * h * h)
    s = r.x[1] / np.sqrt(np.linalg.inv(H)[1, 1])
    return r.x[1], s, 2 * stats.norm.sf(abs(s))


# ---------------------------------------------------------------- GLME claims
CODINGS = {f"G-a, ref {p} {q}": (i, j) for i, p in enumerate("FED") for j, q in enumerate(("correct", "incorrect"))}
CODINGS["G-b, effects"] = None
ADOPTED = "G-a, ref F incorrect"  # an assumption, made in the notebook's section "The coding of the GLMEs"
RATE_PERIODS = {"D to 6000": {"F": (100, 1000), "E": (1000, 2500), "D": (2500, 6000)},
                "D to 6500": {"F": (100, 1000), "E": (1000, 2500), "D": (2500, 6500)}}


def rate_cells(chans, region, band, mode, kind="bursts", periods=PERIODS, cut="out"):
    """Channel by period by performance values, and the subjects. mode "sub": 1/trial rate less its mean over
    200 to 800 ms; "raw": as it is; "trial": trial-by-trial rate in bursts per second."""
    cs = select(chans, region)
    if mode == "trial":
        c = [trial_rates(cs, band, p, periods, cut, kind) for p in ("correct", "incorrect")]
[... 48 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/s; head -c 29000 nb.txt
```

```
=== [0] markdown ec=None
# Frontotemporal bursting in human working memory (Omelyusik et al. 2026)

Paper. Omelyusik, Davis, Nair, Noudoost, Hackett, Smith, Rahimpour, Rolston and Kundu, "Frontotemporal bursting supports human working memory", NeuroImage 327 (2026), 121718, [doi:10.1016/j.neuroimage.2026.121718](https://doi.org/10.1016/j.neuroimage.2026.121718).

Dataset. OpenNeuro [ds006136](https://openneuro.org/datasets/ds006136/versions/1.0.1), snapshot 1.0.1 (doi:10.18112/openneuro.ds006136.v1.0.1), read from the archive as it is needed and never written to disk.

Why this version. The paper cites 1.0.0. This notebook pins 1.0.1, the newest snapshot, which was named in the request for this attempt. All EDF files are the same in both. Snapshot 1.0.1 adds 14 tables that give the number of each kept trial, and without them the trials of two channels cannot be paired, which every coupling analysis needs. The cell `finding-trialids-missing-in-1-0-0` shows the difference.

Text the claims were written from. The full text at PubMed Central (PMC13143355) and the supplement (NIHMS2147048), with the paper's code. The claims, their expected values and their criteria are in `claims/omelyusik-2026.yaml`, written before this analysis.

From outside the dataset. Method details come from the paper's code, [V-Marco/FT-bursting-WM](https://github.com/V-Marco/FT-bursting-WM) at commit ba9ab09, and the toolbox it requires, [V-Marco/burst_toolbox](https://github.com/V-Marco/burst_toolbox) at bc43e00. No data come from there. The helper `owm.py` says where each parameter comes from.

Terms. LMFG, RMFG, LMTG and RMTG are the left and right middle frontal and middle temporal gyri. Beta is 12 to 30 Hz and high gamma 70 to 140 Hz. A trial has fixation (F, 0 to 1000 ms), encoding (E, 1000 to 2500 ms) and delay (D, 2500 to 6500 ms). "Correct" is 3 of 3 items and "incorrect" 0 or 1. PBC is phase-burst coupling.

| Claim | Status |
|---|---|
| fig1b-performance | tested |
| behaviour-no-lea
[... 410 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/s; tail -c +29001 nb.txt | head -c 29000
```

```
b4ccca9399804f8  sub-MU3/ieeg/sub-MU3_task-OWM_channels.tsv
f0195245c510793d6a06780d9a3b42f1ca84a10c  sub-MU3/ieeg/sub-MU3_electrodes.tsv
573f44ebb3ba74724833c3b344e68ff5ea5abdd0  sub-MU3/ieeg/sub-MU3_task-OWM_ieeg.json
af073bd3caeaab79aa0a9ce4285a6c645a5254b4  sourcedata/sub-MU3_task-OWM_performance.tsv
30a79d3cb248484d5618de59cac03a279cbad81f  sourcedata/sub-MU3_task-OWM_trialids.tsv
SHA256E-s9275202--c7cb4512e7079a7da1e8708e1bec1a2a2681f04cd990ec911042c547a5f124db.edf  sub-MU4/ieeg/sub-MU4_task-OWM_ieeg.edf
e1a92a2c9ea33bd01d5ccef8aaf5feb4447a49d5  sub-MU4/ieeg/sub-MU4_task-OWM_channels.tsv
c0c1c208d8784d0627eb3f1357c3e0d50e1af773  sub-MU4/ieeg/sub-MU4_electrodes.tsv
0cd6942a0d9c6cec7196561d9c7ea2ccf1b2b465  sub-MU4/ieeg/sub-MU4_task-OWM_ieeg.json
54e7b78b9b52a296b1cd3ca388b412b29ebf19aa  sourcedata/sub-MU4_task-OWM_performance.tsv
80bc3251395efddfa8d59529ba4f85109b07bfb1  sourcedata/sub-MU4_task-OWM_trialids.tsv
SHA256E-s15394672--1e78232cf646386bfdbc1231b46f3295371e790a9f5469942761718714e80a3f.edf  sub-MU5/ieeg/sub-MU5_task-OWM_ieeg.edf
e7ba6496287ec3c2ba9160d9766403d0f5923abf  sub-MU5/ieeg/sub-MU5_task-OWM_channels.tsv
b3ea9789bd618d65812816381cc57e103bd56cf4  sub-MU5/ieeg/sub-MU5_electrodes.tsv
72767dab21537e8e6f3ebebb600de9a75229624b  sub-MU5/ieeg/sub-MU5_task-OWM_ieeg.json
89c315df2469635d7f049619ab3a734fb9db81c6  sourcedata/sub-MU5_task-OWM_performance.tsv
53eafcae4d951fdd1299cb164cb374efc28827b7  sourcedata/sub-MU5_task-OWM_trialids.tsv
SHA256E-s16618130--d227682c2e5c2bfb64aad25ee2954f79480c2272533817f1800261fdbd8f2114.edf  sub-MU6/ieeg/sub-MU6_task-OWM_ieeg.edf
f24d75a919209a41d064eda6602c66d2076f3ec8  sub-MU6/ieeg/sub-MU6_task-OWM_channels.tsv
cc017d55e4c616477db275831039ca4eaf59be3b  sub-MU6/ieeg/sub-MU6_electrodes.tsv
[... 431 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/s; tail -c +58001 nb.txt | head -c 29000
```

**Agent calls Bash**

```bash
cd $TMPDIR/s; tail -c +87001 nb.txt | head -c 29000
```

```
to 6498 ms: partially reproduced; N-b, q 0.95: reproduced; N-b, q 0.975: reproduced; toolbox edges: partially reproduced; toolbox edges, order 6: partially reproduced; seed +1000: partially reproduced; seed +2000: partially reproduced; seed +3000: partially reproduced; seed +4000: partially reproduced
   OUTCOME partially reproduced; the five seeds agree


=== [41] markdown ec=None
### figs4a-rmfg-power

**Claim.** In RMFG, trial-averaged beta power falls relative to fixation during encoding only, and high gamma power does not change.

> Trial-averaged beta power decreased relative to fixation only during encoding and there was no change in high gamma power compared to baseline

(Results, Humans show bursts of power in PFC during WM, paragraph 2; Figure S4a)

=== [42] code ec=23
def rule(beta, gamma):
    if not has(beta, -1, *E_): return NOT
    return REP if not has(beta, 0, *LATE) and absent(gamma) == REP else PART
against_fixation("figs4a-rmfg-power", powers, "RMFG", ("beta", "gamma"), rule);
--- OUT stream []
-- RMFG, beta
[... 439 more lines not kept]
```

```
e p < 0.05; mean r -0.001 (SD 0.017); share of shifts with mean r at or beyond the observed: 0.02
OUTCOME reproduced


=== [64] markdown ec=None
### figs6d-lmtg-anticorrelation

**Claim.** In LMTG, high gamma and beta burst rates are weakly anticorrelated over the trial (average r = -0.01, p < 0.05 in 12 of 15 channels).

> Anticorrelation of high gamma and beta burst rates over the trial (average r = -0.01 with ps < 0.05 for 12 / 15 channels)

(Figure S6d legend (supplement); Discussion, Bursting in PFC and multisensory areas during human WM)

=== [65] code ec=35
verdict(*anticorrelation("figs6d-lmtg-anticorrelation", "LMTG", UTAH, (-0.01, 0.005), (12, 1.2), -1), -1)
--- OUT stream []
-- LMTG, 15 channels; expected r -0.01 within 0.005, 12 channels within 1.2
   main                   T-a: r over all -0.0083, over significant -0.0108; p < 0.05 in 12, of which negative 7; matches: T-a K-a V-a, T-a K-a V-b
      r by channel: {'P1': [-0.05, 0.06, -0.08, -0.05, 0.03], 'P2': [0.01], 'P3': [0.0, -0.01, -0.03], 'P4': [-0.06, 0.09, -0.09, 0.12], 'P5': [0.13, -0.2]}
   main                   T-b: r over all -0.0158, over significant -0.0165; p < 0.05 in 11, of which negative 7; matches: none
[... 435 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/s; tail -c +116001 nb.txt | head -c 29000
```

```
reported, does not decide); paper: period F = 6.05, interaction F = 3.76
-- LMTG gamma: 15 channels or pairs, DF2 = 84
   means, correct   -0.001508 -0.003176 -0.005016 | incorrect 0.004244 0.01735 0.006065
   G-a, ref F correct     period F=0.28 p=0.7541   performance F=1.52 p=0.2209   interaction F=2.57 p=0.0822 
   G-a, ref F incorrect   period F=4.64 p=0.0123*  performance F=1.52 p=0.2209   interaction F=2.57 p=0.0822 
   G-a, ref E correct     period F=0.28 p=0.7541   performance F=19.37 p=0.0000*  interaction F=2.57 p=0.0822 
   G-a, ref E incorrect   period F=4.64 p=0.0123*  performance F=19.37 p=0.0000*  interaction F=2.57 p=0.0822 
   G-a, ref D correct     period F=0.28 p=0.7541   performance F=5.65 p=0.0198*  interaction F=2.57 p=0.0822 
   G-a, ref D incorrect   period F=4.64 p=0.0123*  performance F=5.65 p=0.0198*  interaction F=2.57 p=0.0822 
   G-b, effects           period F=2.34 p=0.1021   performance F=21.39 p=0.0000*  interaction F=2.57 p=0.0822 


=== [86] markdown ec=None
### figs16-scales-with-number-correct

**Claim.** LMFG high gamma and RMTG beta burst rates scale with the number of items correct; they differ less from correct trials when incorrect trials are those with fewer than 3 items correct than when they are those with fewer than 2.

> in LMFG, the high gamma burst rate was higher for correct trials and scaled with the number of correct responses

(Discussion, Bursting in PFC and multisensory areas during human WM, paragraph 1; Figure S16; supplement, Burst rate versus number correct)
[... 356 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/s; tail -c +145001 nb.txt | head -c 29000
```

**Agent calls Bash**

```bash
cd $TMPDIR/s; tail -c +174001 nb.txt | head -c 29000
```

**Agent calls Bash**

```bash
cd $TMPDIR/s; tail -c +203001 nb.txt
```

```
-a, ref E correct: partially reproduced; G-a, ref E incorrect: partially reproduced; G-a, ref D correct: partially reproduced; G-a, ref D incorrect: partially reproduced; G-b, effects: partially reproduced
   OUTCOME under the adopted coding (G-a, ref F incorrect): partially reproduced; every coding agrees

==== delay D to 6500, bursts across a border left out
-- RMTG beta: 30 channels or pairs, DF2 = 174
   means, correct   0.0974 0.1507 0.1871 | incorrect 0.06061 0.09188 0.1089
   G-a, ref F correct     period F=11.39 p=0.0000*  performance F=3.78 p=0.0534   interaction F=1.20 p=0.3029 
   G-a, ref F incorrect   period F=3.35 p=0.0373*  performance F=3.78 p=0.0534   interaction F=1.20 p=0.3029 
   G-a, ref E correct     period F=11.39 p=0.0000*  performance F=9.67 p=0.0022*  interaction F=1.20 p=0.3029 
   G-a, ref E incorrect   period F=3.35 p=0.0373*  performance F=9.67 p=0.0022*  interaction F=1.20 p=0.3029 
   G-a, ref D correct     period F=11.39 p=0.0000*  performance F=17.11 p=0.0001*  interaction F=1.20 p=0.3029 
   G-a, ref D incorrect   period F=3.35 p=0.0373*  performance F=17.11 p=0.0001*  interaction F=1.20 p=0.3029 
   G-b, effects           period F=13.54 p=0.0000*  performance F=28.16 p=0.0000*  interaction F=1.20 p=0.3029 

--- OUT stream []
   Tukey: RMTG beta, F to D, correct +0.090 p = 0.0006; RMTG beta, D, correct less incorrect +0.078 p = 0.0041; LMFG gamma, F to D, correct +0.690 p = 0.0670
   outcome by coding: G-a, ref F correct: partially reproduced; G-a, ref F incorrect: partially reproduced; G-a, ref E correct: partially reproduced; G-a, ref E incorrect: partially reproduced; G-a, ref D correct: partially reproduced; G-a, ref D incorrect: partially reproduced; G-b, effects: partially reproduced
   OUTCOME under the adopted coding (G-a, ref F incorrect): partially reproduced; every coding agrees

==== delay D to 6500, bursts across a border counted
[... 424 more lines not kept]
```

```
ples per pair 1130 to 10379
bursts_code, LMFG phase, RMTG bursts, (b) p < 1.7e-07: 7 of 66, 10.6%; by subject {'P1': 3, 'P6': 4} ; burst samples per pair 1130 to 10379

--- OUT stream []
bursts_code, RMTG phase, LMFG bursts, (a) p < 7.6e-04: 26 of 66, 39.4%; by subject {'P1': 8, 'P6': 18} ; burst samples per pair 2059 to 36525
bursts_code, RMTG phase, LMFG bursts, (b) p < 1.7e-07: 10 of 66, 15.2%; by subject {'P1': 4, 'P6': 6} ; burst samples per pair 2059 to 36525
   mean of the two directions: {'a': 40.91, 'b': 12.88} ; paper 13 within 1.3


=== [120] markdown ec=None
### fig5d-preferred-phase

**Claim.** In correct trials, delay-period RMTG high gamma bursts gather at the peak of LMFG beta (top two modes 40 and 0 degrees), and LMFG bursts at other phases of RMTG beta (-20 and 80 degrees).

> the gamma bursts in RMTG were at the peaks of beta phase in LMFG during correct trials. Namely, the modes of the distributions varied between directional ROI pairs (top 2 modes, degrees: beta (LMFG) – high gamma (RMTG): 40, 0; beta (RMTG) – high gamma (LMFG): −20, 80

(Results, Phase-burst coupling, paragraph 2; Figure 5d)

=== [121] code ec=64
WANT = {"LMFG phase, RMTG bursts": (40, 0), "RMTG phase, LMFG bursts": (-20, 80)}
[... 357 more lines not kept]
```

```
E D: all -0.1889±0.28 -2.968±1.5 -4.53±1.5; P1 (n=12) -0.126 -16.76 -20.55; P6 (n=54) -0.2029 +0.09613 -0.9692
   correct less incorrect, x1000, mean over F E D: all -2.026±0.55 -6.348±2.9 -7.156±2.6; P1 (n=12) -5.296 -23.78 -19.65; P6 (n=54) -1.299 -2.474 -4.38
   outcome by variant: main (N-a, q 0.95): reproduced; N-a, q 0.975: reproduced; N-a, windows to 6498 ms: reproduced; N-b, q 0.95: reproduced; N-b, q 0.975: reproduced; seed +1000: reproduced; seed +2000: reproduced; seed +3000: reproduced; seed +4000: reproduced
   OUTCOME reproduced; the five seeds agree


=== [135] markdown ec=None
### figs13-plv-rmtg

**Claim.** Beta phase locking (PLV) between channels within RMTG rises above fixation during encoding and delay in correct trials.

> there was a significant increase in beta PLV within RMTG during both encoding and delay period for correct trials

(Results, Phase-phase locking (PPL); Figure S13a, right)

=== [136] code ec=72
ordered = [(a, b) for a, b in pairs(chans, "RMTG", "RMTG") if a is not b]
distinct = [(a, b) for a, b in ordered if a["number"] < b["number"]]
for name, prs in (("(a) ordered pairs", ordered), ("(b) distinct pairs", distinct)):
    x = less_base(np.stack([owm.ppl(a, b) for a, b in prs]), 100, 900)
[... 180 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 30000 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +30001 paper/*.txt | head -c 26000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/docx && cd $TMPDIR/docx && unzip -qo paper/*.docx && python3 -I -c "
import re
x=open('word/document.xml',encoding='utf8').read()
x=re.sub(r'</w:p>','\n',x);x=re.sub(r'<[^>]+>','',x);x=re.sub(r'\n+','\n',x)
print(len(x));open('$TMPDIR/s/supp.txt','w').write(x);print(x[:28500])"; ls -la word/media | head -40
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/s/api.py <<'E'
import sys,re
sys.path.insert(0,'
import owm
for tag in ("1.0.0","1.0.1"):
    f=owm.list_files(tag)
    print(tag,len(f)); 
    if tag=="1.0.1":
        for k,v in f.items():
            if not k.startswith('sub-'): print(k,v['size'])
        print([k for k in f if 'P1' in k])
        print(owm.fetch(f['README']['url']).decode()); print(owm.fetch(f['CHANGES']['url']).decode())
        print(owm.fetch(f['participants.tsv']['url']).decode() if 'participants.tsv' in f else '')
        print(owm.tsv(f,'sourcedata/sub-P1_task-OWM_performance.tsv').head())
E
python3 $TMPDIR/s/api.py; curl -s https://openneuro.org/crn/graphql -H 'Content-Type: application/json' -d '{"query":"{dataset(id:\"ds006136\"){snapshots{tag created}}}"}'
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd  grep -n -i -A6 "availability\|openneuro\|github" paper/*.txt | cut -c1-900 | tail -40; python3 --version; python3 -m venv $TMPDIR/v && $TMPDIR/v/bin/pip -q install numpy scipy pandas statsmodels astropy 2>&1 | tail -3; $TMPDIR/v/bin/python $TMPDIR/s/api.py
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/docx/word/media/image11.png"
}
```

Result: not kept, because it reads the paper's text.

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/s/t1.py <<'E'
import sys; sys.path.insert(0,'
import owm, numpy as np, pandas as pd, warnings; warnings.filterwarnings('ignore')
from scipy import stats, signal
r=np.random.default_rng(0)
# spearman, tukey
x,y=r.normal(size=(3,200)),r.normal(size=(3,200)); a=owm.spearman_rows(x,y); b=[stats.spearmanr(i,j) for i,j in zip(x,y)]
print('spearman',np.abs(a[0]-[q[0] for q in b]).max(),np.abs(a[1]-[q[1] for q in b]).max())
g=[r.normal(i*.4,1,20) for i in range(4)]; print('tukey',np.abs(owm.tukey(g)-stats.tukey_hsd(*g).pvalue)[~np.eye(4,dtype=bool)].max())
# t, clusters
d=r.normal(.2,1,(12,40)); print('t',np.abs(owm.t_flipped(d,np.ones((1,12)))[0]-stats.ttest_1samp(d,0).statistic).max())
tt=owm.t_flipped(d,owm.flips(12,500,r)); print('largest',np.abs(owm.largest_1d(tt)-[owm.largest(q) for q in tt]).max())
# glme
import statsmodels.formula.api as smf
cells=r.normal(size=(12,3,2))+np.arange(3)[None,:,None]*.3; s=np.repeat([0,1,2],4); cells+=np.array([0,1,-1])[s][:,None,None]
ch,pe,pf=(v.ravel() for v in np.indices(cells.shape)); df=pd.DataFrame(dict(y=cells.ravel(),p=pe,q=pf,s=s[ch]))
for ref in ((0,1),None):
    f=f"y~C(p,Treatment({ref[0]}))*C(q,Treatment({ref[1]}))" if ref else "y~C(p,Sum)*C(q,Sum)"
    m=smf.mixedlm(f,df,groups=df.s).fit(reml=False); o=owm.glme(cells,s,ref)
    n=[k for k in m.params.index if k.startswith('C(') or 'C(' in k]
    def F(ns):
        b=m.fe_params[ns].values; C=m.cov_params().loc[ns,ns].values; return b@np.linalg.solve(C,b)/len(ns)
    P=[k for k in n if ':' not in k and 'C(p' in k];Q=[k for k in n if ':' not in k and 'C(q' in k];I=[k for k in n if ':' in k]
    print('glme',ref,[(round(F(k),3)) for k in (P,Q,I)],{k:round(v[0],3) for k,v in o.items()})
# bursts
t=np.arange(owm.T)/1000; X=r.normal(size=(12,owm.T))
X[5,3000:3400]+=8*np.sin(2*np.pi*21*t[3000:3400]); X[5,4000:4060]+=12*np.sin(2*np.pi*105*t[4000:4060])
for b in (owm.BETA,owm.GAMMA): print('bursts',b,[(int(i),int(j)) for i,j in zip(*owm.runs(owm.detect_bursts(owm.power_of(X,b),b)[5]))])
print('bands',[round(float(owm.power_of(np.sin(2*np.pi*f*t)[None],owm.BETA)[0,2000:4000].mean()),3) for f in (8,12,21,30,40)])
m=np.zeros((1,100),bool); m[0,5:15]=m[0,30:40]=m[0,85:95]=1; print('rate out/in (1,2 of 3)',owm.bursts_per_s(m,10,90,'out')*.08,owm.bursts_per_s(m,10,90,'in')*.08)
# pbc, ppl, dpli
A=dict(phase=np.angle(np.exp(1j*(2*np.pi*21*t+r.uniform(0,6.28,(60,1))))),nc=np.full(60,3),trial=np.arange(60))
lock=(A['phase']>0.7)&(A['phase']<1.0); B=dict(A,bursts=dict(gamma=lock)); U=dict(A,bursts=dict(gamma=r.random((60,owm.T))<.05))
print('pbc locked/random',np.nanmean(owm.pbc(A,B)[0]),np.nanmean(owm.pbc(A,U)[0]))
for n in (10,30,60,200):
    print('  random pbc, bursts/ms',n/20, round(float(np.nanmean(owm.pbc_from_counts(r.multinomial(1,np.ones(18)/18,(owm.T,))*0+r.poisson(n/20/18,(owm.T,18))))),4))
ph=r.uniform(0,6.28,(60,1)); L=dict(A,lfp=np.sin(2*np.pi*21*t+ph+.8)+.2*r.normal(size=(60,owm.T)));R=dict(A,lfp=np.sin(2*np.pi*21*t+ph)+.2*r.normal(size=(60,owm.T)))
for w in (True,False):
    f,tt,v=owm.dpli(L,R,'correct',w); i=np.argmin(abs(f-21)); print('dpli lead wrap',w,v[i].mean().round(3))
print('mi',owm.mi_bits([[50,0],[0,50]]),owm.mi_bits([[25,25],[25,25]]))
z=np.cumsum(r.normal(size=(1,3000)),1); kw=dict(fs=1000)
S=signal.spectrogram(z,mode='angle',**kw)[2]; Pm=signal.spectrogram(z,mode='phase',**kw)[2]
print('phase==unwrap over freq',np.allclose(Pm,np.unwrap(S,axis=-2)),'over time',np.allclose(Pm,np.unwrap(S,axis=-1)))
E
cat > $TMPDIR/s/t2.py <<'E'
import sys; sys.path.insert(0,'
import owm
f=owm.list_files()
for r in ("P1","MU1"):
    p=owm.paths(r); print(r, owm.tsv(f,p['channels']).head(3).to_string()); print(owm.tsv(f,p['ids']).head(3)); print({k:len(owm.tsv(f,p[k])) for k in('perf','ids')})
k=[x for x in f if x.endswith('channels.json')][0]; print(owm.fetch(f[k]['url']).decode()[:1500])
E
cd $TMPDIR/s; (timeout 100 $TMPDIR/v/bin/python t1.py > o1 2>&1 &  timeout 100 $TMPDIR/v/bin/python t2.py > o2 2>&1 & wait); cat o1 o2
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/docx/word/media/image9.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/docx/word/media/image5.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/docx/word/media/image12.png"
}
```

```
spearman 1.3877787807814457e-17 1.1102230246251565e-16
tukey 0.0
t 1.7763568394002505e-15
largest 0.0
glme (0, 1) [np.float64(1.763), np.float64(0.425), np.float64(0.531)] {'period': 1.763, 'performance': 0.425, 'interaction': 0.531}
glme None [np.float64(2.508), np.float64(0.038), np.float64(0.531)] {'period': 2.508, 'performance': 0.038, 'interaction': 0.531}
bursts (12, 30) [(2966, 3433)]
bursts (70, 140) [(3984, 4069)]
bands [0.0, 0.25, 1.0, 0.25, 0.0]
rate out/in (1,2 of 3) [1.] [3.]
pbc locked/random 1.0 0.006958195836106486
  random pbc, bursts/ms 0.5 0.0463
  random pbc, bursts/ms 1.5 0.0137
  random pbc, bursts/ms 3.0 0.007
  random pbc, bursts/ms 10.0 0.0022
dpli lead wrap True 0.5
dpli lead wrap False 0.215
mi 1.0 0.0
phase==unwrap over freq True over time False
P1       name type units  low_cutoff  high_cutoff  sampling_frequency  modulated  n_trials  padding
[... 23 more lines not kept]
```

Result: no output.

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/code; cd $TMPDIR/code; B=https://raw.githubusercontent.com/V-Marco; T=bc43e00dd1ff2d9b3929a2f345e4bbc93bd62054
for p in "" src/ burst_toolbox/ src/burst_toolbox/; do for f in bursts stats coupling; do curl -sf -m 20 $B/burst_toolbox/$T/$p$f.py -o $f.txt & done; done; wait; ls -la
curl -s -m 20 "https://api.github.com/repos/V-Marco/burst_toolbox/git/trees/$T?recursive=1" | grep '"path"' | head -30
curl -s -m 20 "https://api.github.com/repos/V-Marco/FT-bursting-WM/git/trees/ba9ab099e8bd19a64af156172f8b90e64e312b1d?recursive=1" | grep '"path"'; cat bursts.txt stats.txt coupling.txt 2>/dev/null | head -420
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/code; grep -n "def \|spectrogram\|phase\|unwrap\|butter\|> 0" coupling.txt | head -60
G=https://raw.githubusercontent.com/V-Marco/FT-bursting-WM/ba9ab099e8bd19a64af156172f8b90e64e312b1d
curl -s -m 25 $G/matlab_scripts/glme_anova_2d.m & curl -s -m 25 $G/utils.py -o u.txt & curl -s -m 25 $G/figure_4.ipynb -o f4.json & curl -s -m 25 $G/figure_5.ipynb -o f5.json & wait
python3 -I - <<'E'
import json,re
for f in ("f4.json","f5.json"):
    for i,c in enumerate(json.load(open(f))['cells']):
        s=''.join(c['source'])
        if re.search(r'glme|dpli|dPLI|baseline|perf|6100|6400|0\.95|top|rayleigh',s): print(f'== {f} {i} {c["cell_type"]}\n{s[:1500]}')
E
```

```
5:def compute_phase_burst_counts(
9:    phase_freq_band: np.ndarray = np.array([1, 100]), 
13:    Count bursts in a specified phase-frequency band.
24:        Whether to filter the data in the phase_freq_band.
26:    phase_freq_band: np.ndarray of shape = (2,), default = array([1, 100])
27:        Frequency band to extract phase from. Ignored if filter == False.
30:        Number of phase bins.
37:    phase_burst_counts: np.ndarray of shape (num_trials, time, num_bins)
41:    phase_burst_counts = np.zeros((LFP.shape[0], LFP.shape[1], num_bins)) # (num_trials, time, num_bins)
48:        # Compute phase of the trial
50:            sos = signal.butter(6, phase_freq_band * 2 / fs, "bandpass", output = 'sos')
54:        phase = np.angle(signal.hilbert(trace), deg = True)
56:        # Bin the phase angles
57:        for timepoint in range(len(phase)):
62:                if (phase[timepoint] >= edge[0]) & (phase[timepoint] <= edge[1]):
66:            phase_burst_counts[trial_idx, timepoint, final_bin_id] = phase_burst_counts[trial_idx, timepoint, final_bin_id] + bursts[trial_idx, timepoint]
68:    return phase_burst_counts
70:def phase_burst_coupling(phase_burst_counts: np.ndarray, win_len: int = 150, skip_allzero: bool = True) -> np.ndarray:
72:    Compute the phase-burst coupling index (PBC), i.e., the modulation index for bursts.
76:    phase_burst_counts: np.ndarray of shape (num_trials, time, num_bins)
[... 392 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep '^- id:' omelyusik-2026.yaml | sed 's/- id: //' | sort > $TMPDIR/s/a; grep -E '^\| [a-z0-9-]+ \| (tested|blocked)' $TMPDIR/s/nb.txt | cut -d' ' -f2 | sort > $TMPDIR/s/b; wc -l $TMPDIR/s/a $TMPDIR/s/b; diff $TMPDIR/s/a $TMPDIR/s/b && echo same; grep -E '^\| .*blocked' $TMPDIR/s/nb.txt; sed -n '244,290p' $TMPDIR/code/coupling.txt
```

```
56 /tmp/claude-1001/s/a
  56 /tmp/claude-1001/s/b
 112 total
same
| behaviour-no-position-effect | blocked:  data missing |
| figs17b-mu7-rmtg-beta | blocked:  data missing |
| figs17c-mu7-pbc | blocked:  data missing |
| mu7-performance | blocked:  data missing |
    phase_diffs = []
    for trial_idx in range(LFP.shape[1]):

        # Compute phase time series
        f, t, Sxx_1 = signal.spectrogram(LFP[0, trial_idx, :], fs = fs, mode = 'phase') # phase = without unwrapping
        _, _, Sxx_2 = signal.spectrogram(LFP[1, trial_idx, :], fs = fs, mode = 'phase')

        # Compute the phase difference
        if directed == True: # dPLI
            phase_diffs.append(np.heaviside(Sxx_1 - Sxx_2, 0))
            agg_func = lambda x, axis: np.nanmean(x, axis = axis).squeeze()

[... 14 more lines not kept]
```

**Agent**

# Verifier report, round 1: omelyusik-2026

**Basis**
- The claims file has 56 claims. The notebook tests 52 and blocks 4, and its ids match the claims file.
- My outcomes are 26 reproduced, 16 partially reproduced, 10 not reproduced and 4 blocked.
- Main test means order 5 filter, null N-a, quantile 0.95.
- Where the five seeds disagree, I take the majority and say so.
- `docs/protocol.md` and `docs/archives/` were not among my materials, so I worked from the instructions given to me.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| fig1b-performance | reproduced | 61.3, 28.2, 8.5 and 2.0% are all within tolerance. This is reading (b), kept trials. |
| behaviour-no-learning | reproduced | F(1, 4243) = 1.42, p = 0.23; logit p = 0.235. It uses 1415 trials, against the paper's 1469. |
| behaviour-no-position-effect | blocked (data_missing) | The archive has no item position or identity (section 4). |
| figs1-broadband-modulated | not_reproduced | At 2 SD, readings (a) and (c) give 0%. Reading (b) gives 90.3 and 94.4%, and MTG is outside 83 ± 8.3. The deposited flags match the paper, but they are not a test. |
| fig2a-lmfg-power | partially_reproduced | Beta falls in 2100-3400 ms. High gamma has no cluster (47.8 against a threshold of 76.2). |
| fig2b-single-trial-bursts | reproduced | The lowest mean rate in any cell is 0.03 bursts/s. Median durations are about 35 and 175 ms. |
| figs3-lmfg-delay-rate | reproduced | 1.74 and 0.038 bursts/s; all readings are within tolerance. |
| fig2c-lmfg-burst-rate | partially_reproduced | Beta falls in the delay only (4500-5400 ms). High gamma has no cluster. |
| figs4a-rmfg-power | partially_reproduced | Beta falls in encoding, but the cluster runs to 2700 ms. Its only window wholly in the delay is 2500-2700 ms. |
| figs4c-rmfg-burst-rate | reproduced | No cluster under any variant. |
| fig2d-lmfg-anticorrelation | partially_reproduced | r = -0.047 (T-a) and -0.057 (T-b), with 9 of 12 channels negative. The paper's own burst code matches (B2). |
| figs4d-rmfg-anticorrelation | partially_reproduced | r = -0.016, with 8 of 14 channels negative. The paper's own burst code matches (B2). |
| figs5-short-window-correlations | reproduced | 88% of windows have both a positive and a negative channel. |
| fig3a-rmtg-power | partially_reproduced | High gamma falls in 1500-2700 ms, which spills 200 ms into the delay. Beta has none. |
| fig3c-rmtg-beta-burst-rate | reproduced, borderline | The delay cluster is robust. The encoding cluster (17.1 against 17.4) passes in 3 of 5 seeds; the main seed alone gives partial. |
| figs3-rmtg-delay-rate | reproduced | 0.72 and 0.19 bursts/s. |
| figs6c-lmtg-beta-late-delay | not_reproduced | The 5600-6300 ms cluster (13.8) is below threshold (17.7) in all seeds. It appears only under N-b. |
| figs6a-lmtg-power | reproduced | No cluster under any variant. |
| fig3d-rmtg-anticorrelation | reproduced | T-a gives -0.040 with 24 of 30 channels. Time shifts reach this r in 0 to 2% of cases. |
| figs6d-lmtg-anticorrelation | reproduced (values only) | r = -0.008 with 12 of 15 channels. Only 7 are negative, and 30 to 43% of time shifts do as well. |
| fig4a-lmfg-gamma-performance | not_reproduced | Largest cluster 13.4 against 32.6; none in any seed. |
| fig4a-lmfg-beta-performance | not_reproduced | Largest cluster 9.0 against 28.9. |
| fig4a-rmtg-beta-performance | not_reproduced | Largest cluster 16.1 against 22.8. |
| fig4b-lmfg-period-averages | not_reproduced | Every coding gives at least one p < 0.05 (adopted coding: beta period p = 0.036). |
| fig4b-rmtg-beta-period | partially_reproduced | The period effect holds. G-a (F, incorrect) gives reproduced and G-b adds a performance effect (p = 0.038). The criterion asks for the outcome both give (B1). |
| figs7a-raw-rate-performance | partially_reproduced | Both RMTG performance effects hold with the right signs. LMFG is not quiet under any coding. |
| figs7a-rmfg-lmtg-raw-rate | partially_reproduced | RMFG beta performance and LMTG gamma period hold. LMTG beta period does not (p = 0.09). |
| figs7bc-lmtg-gamma-incorrect | partially_reproduced | One cluster, 750-1400 ms, in 4 of 5 seeds. None in the delay. |
| figs3-trial-by-trial-glme | partially_reproduced | A main effect and an RMTG post-hoc test hold. The LMFG gamma F to D test has p ≥ 0.06 in all four readings. |
| figs16-scales-with-number-correct | reproduced (weak) | Both differences are positive and shrink. The shrinkage has p = 0.21 and 0.08. |
| figs8b-parallel-dynamics | reproduced | r = +0.63 and +0.23, and no time shift reaches either. It rests on the claims file's assumed measure. |
| fig5a-dpli-correct | not_reproduced | No cluster with the wrapped phase difference. The raw difference gives one (B3). |
| fig5a-dpli-incorrect | not_reproduced | As above. |
| fig5b-pbc-delay-raw | reproduced | 0.0109 rises to 0.0235, Tukey p = 9e-5 (see B4). |
| fig5c-pbc-top-down | reproduced | Positive clusters in encoding and delay in all variants (see B4). |
| fig5c-pbc-bottom-up | not_reproduced | A negative cluster, 4600-5400 ms, in all seeds. It is absent only with order 6 and toolbox edges. |
| figs18-pbc-by-patient | partially_reproduced | P6 holds. MU7 is absent, so partial is the ceiling. |
| fig5d-nonuniform-pairs | reproduced | 12.88% under reading (b). The plain Bonferroni reading (a) gives 40%. |
| fig5d-preferred-phase | reproduced (weak) | Under (b) the modes are 40/20 and -20/80. Under (a) neither direction matches. The first-mode excess (0.0045) is about one SEM (0.0044, 7 pairs). |
| figs9-pbc-performance | reproduced | Delay clusters under both baselines, in all seeds, and with one value per pair. |
| figs9-pbc-bottom-up-performance | reproduced, fragile | It holds in 4 of 5 seeds under (a) and 3 of 5 under (b), but not with the main seed. It never holds with one value per pair. |
| figs10-pbc-other-rois | partially_reproduced | LMFG-LMTG holds. Within LMTG passes with the main seed only (9.0 against 8.1) and fails in the other four. |
| figs11-top-pbc-performance | partially_reproduced | Three of the four ranking and baseline combinations are partial. Only (a) with 200-800 ms gives all three (see B5). |
| figs12-mutual-information | reproduced (weak) | Both estimators show no effect under the adopted coding. Under G-b, performance has p = 0.0009 and 0.0001 (B6). |
| figs13-ppl-frontotemporal | reproduced | Both parts hold in all variants. The effect against fixation comes mainly from P1. |
| figs13-plv-rmtg | reproduced | Holds for 166 ordered and 83 distinct pairs. |
| figs14a-missouri-performance | reproduced | 76.5, 20.1, 3.2 and 0.2%; chi-squared p = 8e-15. |
| figs14c-missouri-burst-rates | reproduced | No cluster under any variant. |
| figs14c-rmtg-beta-rate-cohorts | reproduced | 0.043 and 0.039 in the delay. |
| figs15c-missouri-lmfg-anticorrelation | not_reproduced | r = -0.013, and only 4 of 11 channels are negative. Toolbox edges give 6 of 11, which would be partial (B2). |
| figs15c-missouri-mtg-anticorrelation | partially_reproduced | Both averages are negative, but the LMTG value does not match (-0.013 and -0.018 against -0.03). |
| figs15c-missouri-rmfg-positive | partially_reproduced | r = +0.046, with 4 of 6 channels positive. |
| figs14e-missouri-pbc | reproduced | No cluster in either direction. |
| figs17b-mu7-rmtg-beta | blocked (data_missing) | MU7 is not in the archive. |
| figs17c-mu7-pbc | blocked (data_missing) | Same. |
| mu7-performance | blocked (data_missing) | Same. |

**Blocked claims, checked in the archive (part 4)**
- I listed snapshots 1.0.0 (103 files) and 1.0.1 (117 files) through the API. These are the only two snapshots.
- Neither has an MU7 file, and the README says 13 subjects. No part of the three MU7 claims can be tested.
- The performance tables hold only `channel, perf1, perf2, perf3`. The README says these mark whether each presented stimulus was selected, and it gives neither position nor identity. There are no events files.
- The position claim therefore cannot be tested. An effect of column number would test something else, because no file says what the column order means.

## B. Problems

1. **[affects a conclusion]** Cell 93, `by_coding`. The fig4b-rmtg-beta-period criterion says "Run under G-a and G-b; the outcome is the one both give". The notebook prints the outcome of one adopted coding ("reproduced") although G-b gives "partially reproduced".

2. **[affects a conclusion]** `detect_bursts(edge=False)`, cells 57 to 71.
   - The paper's toolbox never applies the duration test to runs cut by the trial's edge. I confirmed this in `bursts.py` at bc43e00. The notebook tests those runs, following the Methods, and discloses it.
   - The notebook prints the toolbox variants but does not count them in the outcome. This detail decides three claims.
   - With the paper's own order 6 code, reading T-a K-a V-b matches all four Utah ROIs: -0.080 (9), -0.025 (11), -0.041 (24) and -0.009 (13).
   - fig2d and figs4d would then be reproduced, and figs15c-missouri-lmfg partial. The conclusion should say these depend on edge handling.

3. **[affects a conclusion]** Cells 102 to 107. The dPLI outcome depends entirely on the wrapping assumption.
   - I find the assumption reasonable. It is the definition the paper cites, and the paper's code carries the comment "phase = without unwrapping", so the unwrapping looks unintended.
   - The conclusion must say that the paper's code does reproduce both claims.
   - The notebook handles the GLMEs the opposite way, choosing the coding that best fits the paper's printed values. That difference should be explained.

4. **[affects a conclusion]** Cell 112. PBC against fixation is confounded with burst count.
   - Phases paired with bursts from *other* trials give the same rise (0.0107 to 0.0241, observed 0.0109 to 0.0235). Observed less mismatched has no cluster in any seed.
   - Burst samples per ms fall from 3.28 to 2.26. In my synthetic test, PBC of random phases rises as counts fall.
   - The numerical claims fig5b and fig5c-top-down reproduce, but they are not evidence of trial-specific coupling.
   - The same control was not run for figs18, figs10 or the correct-against-incorrect PBC claims.

5. **[affects a conclusion]** Cell 130, figs11.
   - Channels are chosen by their correct-trial PBC and then tested for correct above incorrect, which is circular. No selection control was run.
   - The rows are pseudo-replicated. Within LMTG, 30 rows come from 3 channels, and 3 channels allow only 8 sign flips. The one-value-per-pair variant is switched off here.
   - The selected sets differ from Figure S11: RMTG has 3 subjects (figure: 2) and LMTG has 2 (figure: 1). The notebook prints its counts but does not compare them.
   - The cell prints four combinations and no single outcome.

6. **[affects a conclusion]** Cell 132, figs12. "Reproduced" holds only for some codings: 6 of 9 under estimator (a) and 2 of 9 under (b). Mean values are about 0.004 and 0.2 bits, against about 0.3 to 0.5 in Figure S12, so neither estimator is the paper's.

7. **[affects a conclusion]** `cluster_runs` and `judge`. Outcomes are taken from one seed with 1000 permutations.
   - Seeds differ for fig3c, figs7bc, figs10 and figs9-pbc-bottom-up-performance.
   - For figs10 and figs9-bottom-up the main seed is in a 1 of 5 minority; for fig3c it is in a 2 of 5 minority.
   - For n = 12 to 15, all 4096 to 32768 sign flips could be enumerated, which would remove the question for the fixation tests.

8. **[does not affect a conclusion]** Cell 19. The GLME coding is chosen by fit to 16 printed F values, some of which are claims under test. The notebook admits this. The gap from the correct-reference codings is large (0.23 against at least 1.12), and the runner-up (E, incorrect) gives the same outcomes.

9. **[does not affect a conclusion]** Cell 103 says scipy's mode "phase" unwraps "over time". It unwraps over frequency, which I confirmed numerically. The notebook calls scipy directly, so its results stand.

10. **[does not affect a conclusion]** Cells 57 to 71. The count of channels with p < 0.05 carries little information, since 73 to 84% of time-shifted channels also pass. Only RMTG (fig3d) has a mean r beyond its shift reference. This should accompany every correlation outcome.

11. **[does not affect a conclusion]** Cell 124. Trial counts (80.3 and 29.3) match the supplement (80.35 and 29.3), but the notebook gets 2.36 partitions per pair and the supplement says "~5". Neither the notebook nor the claims file notes this.

12. **[does not affect a conclusion]** Cell 9. Seven channels have coordinates in the hemisphere opposite to their label. The exclusion check was run only for fig5c-top-down, not for the RMTG or Missouri claims.

13. **[does not affect a conclusion]** Cells 23 and 27. Reading (a), all trials performed, cannot be run from this deposit, and the cells do not say so. Cell 27 also lacks the criterion's "partially reproduced" branch.

**Claims file against the paper.** I found no misreading that changes an outcome. Two gaps: it does not address bursts cut by the trial's edge (B2), and it gives no rule for when G-a and G-b disagree (B1).

**Helper checks on synthetic data**
- These agree with scipy or statsmodels: `spearman_rows`, `tukey`, `t_flipped` and `glme` (both codings).
- `largest_1d` equals `largest`.
- `detect_bursts`, `bursts_per_s`, `pbc`, `dpli` (wrapped) and `mi_bits` recover known inputs.
- No units error found.

## C. What I could not check

- **Loading and numerical results on the real data.** I did not download the recordings or re-run the notebook. Cells 3 to 5 support the loading.
- **Borderline cluster tests (B7).** Exact enumeration, or at least 10,000 permutations with p-values per cluster, for fig3c, figs7bc, figs10 and figs9-bottom-up would settle them.
- **Whether the other PBC claims exceed the count bias.** The mismatched-trial reference for figs18, figs10, figs9 and figs11 would show it.
- **Whether figs11 survives its selection.** This needs selection on half of the correct trials with testing on the other half, plus one value per channel.
- **Why figs1 fails.** The per-channel ratio of stimulus change to SD, with the first and last 50 ms of fixation excluded, would show whether filter edge transients inflate the SD.
- **Main Figures 1 to 5.** Their images are not in `paper/`, so I could not compare cluster positions there.

## End of run

28 turns, 4 minutes, $2.54 at API prices, result: success.
