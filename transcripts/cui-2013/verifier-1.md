# cui-2013 · verifier-1 · run 51128247921

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -not -path './.claude/*' | head -100 | xargs ls -la; wc -c paper/* 2>/dev/null
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat cui-2013.yaml
```

```
<persisted-output>
Output too large (57.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/397e4314-7922-4751-b592-1db62fce0bff/tool-results/b0m4omvvx.txt

Preview (first 2KB):
# Claims for Cui, Liu, Khawaja, Pack & Butts (2013), J Neurosci 33(42):16715-16728, on CRCNS mt-1.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
# protocol pilot-20 as stated in docs/protocol.md. The writer did not look at the dataset's data or
# files; only its description on crcns.org (paper/mt-1.data-description.txt) was read.
#
# Text read: the version of record, as a text extraction of the publisher's PDF (PyMuPDF), with
# the PDF. The paper refers to no supplement. The extraction garbles symbols ("=", "<", ">", "+/-",
# minus and Greek letters print as one replacement glyph); they were read from the rendered PDF
# pages, and quotes are cut around them. Values said to be read from a figure are approximate.
# Code read: none. The paper links no code and gives no data location. The dataset's description
# lists Matlab demonstration functions; they are files of the dataset and were not opened.
#
# Data the paper used (Methods, Electrophysiology; Visual stimuli; Data analyses).
# - Two adult rhesus macaques, M1 and M2 (one female, one male), fixating within 2 degrees of a
#   point. 102 well-isolated single units in area MT, 63 (M1) and 18 (M2) on single electrodes and
#   21 (M1) on a multisite linear array. 94 units kept.
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cat paper/mt-1.data-description.txt; cat paper/*2013.txt | head -c 60000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat mtflow.py
```

**Agent calls Bash**

```bash
cat mtclaims.py mtsim.py
```

```
"""Loading CRCNS mt-1 and fitting the MT models of Cui et al. (2013).

Where each choice comes from ("claims" is claims/cui-2013.yaml, whose header, THE FIT and O1 to O13,
cites the paper; "paper" is J Neurosci 33:16715):

- 25-ms bins, 10-s segments, 80/20 split, reserved 20%, fixation rule, Eqs. 1 to 12: claims, THE FIT.
- Velocity field on a 15 x 15 grid at 2 degrees centred on RFloc, the aperture centre being relative
  to it: claims O5 (a), and the data set's own DemoScript.m and GetVelField.m.
- Speed on a log(1 + speed) scale: the data set's LogSpeedTune.m; the ticks of the paper's Figure 3B
  (0, 1, 2, 4, 8, 16) are spaced this way. Ten tents equally spaced on it up to the 99th percentile of
  the unit's stimulus speed, and zero output at zero speed: standard choice (claims O5, O6).
- The kernel is taken as zero outside its range, before lag 0 and after the last lag, in its curvature
  penalty; without this the penalty leaves a linear trend free: standard choice.
- Penalties: kernel and speed curvature and sparseness common to all units (claims O3 a), values are
  assumptions, stated in PEN below; smoothness from SMOOTH, per unit and component, on the reserved 20%.
- Alternation: at most MAXIT rounds, stopped when a round gains under TOL nats: standard choice.
"""
import io
import os
import zipfile
[... 710 more lines not kept]
```

```
<persisted-output>
Output too large (31.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/397e4314-7922-4751-b592-1db62fce0bff/tool-results/bqwcz4xd3.txt

Preview (first 2KB):
"""The criteria of claims/cui-2013.yaml applied to a set of fits (mtsim.Pop).

Each function returns the outcome the criterion gives and prints, when asked, every reading it names.
`k` is the number added to the claim's seed (0, 1000 to 4000), which also numbers the split of the fits."""
import numpy as np
from scipy.stats import mannwhitneyu, ranksums, spearmanr, ttest_1samp, ttest_ind, ttest_rel, wilcoxon

import mtsim as S
from mtflow import seed_of

REP, PART, NOT = "reproduced", "partially_reproduced", "not_reproduced"
f2 = lambda x: np.array2string(np.atleast_1d(np.asarray(x, float)), precision=2, suppress_small=True)


def within(x, v, t):
    return bool(np.all(np.abs(np.asarray(x) - np.asarray(v)) <= np.asarray(t) + 1e-12))
[... 39 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/d.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
for i,c in enumerate(nb['cells']):
    print(f"\n=== [{i}] {c['cell_type']}"); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain') or o.get('traceback') or ''
        print('--- OUT', o['output_type'], list(o.get('data',{}).keys())); print(''.join(t))
E
python3 -I $TMPDIR/d.py reproduce_cui_2013.ipynb > $TMPDIR/nb.txt; python3 -I $TMPDIR/d.py fit_readings.ipynb > $TMPDIR/fr.txt; wc $TMPDIR/*.txt; cat $TMPDIR/nb.txt
```

```
<persisted-output>
Output too large (83.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/397e4314-7922-4751-b592-1db62fce0bff/tool-results/b02431j3x.txt

Preview (first 2KB):
  201  1371 10479 /tmp/claude-1001/fr.txt
 1147 12191 85827 /tmp/claude-1001/nb.txt
 1348 13562 96306 total

=== [0] markdown
# Cui et al. (2013) from CRCNS mt-1: suppression in area MT

Paper. Cui Y, Liu LD, Khawaja FA, Pack CC, Butts DA (2013). Diverse suppressive influences in area MT and
selectivity to complex motion features. *J Neurosci* 33(42):16715-16728.
[doi:10.1523/jneurosci.0203-13.2013](https://doi.org/10.1523/jneurosci.0203-13.2013). The claims file was written from the
version of record.

Dataset. CRCNS mt-1, [doi:10.6080/K0X63JTX](https://crcns.org/data-sets/vc/mt-1), version `unversioned`: CRCNS does not
version its data sets, so there is one version to read. The files are streamed from the public bucket. MD5 in the data
set's `checksums.md5`: `crcns-mt1-data.zip` 8afb25da824863c24377fb0cc197b1f2, `crcns-mt1-MatLab-scripts.zip`
ba0b4390f71d87e0b87bdff166917a75.
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/fr.txt
```

```
=== [0] markdown
# The fit of Cui et al. (2013) under other readings

Paper. Cui Y, Liu LD, Khawaja FA, Pack CC, Butts DA (2013). Diverse suppressive influences in area MT and
selectivity to complex motion features. *J Neurosci* 33(42):16715-16728.
[doi:10.1523/jneurosci.0203-13.2013](https://doi.org/10.1523/jneurosci.0203-13.2013). The claims file was written from the
version of record.

Dataset. CRCNS mt-1, [doi:10.6080/K0X63JTX](https://crcns.org/data-sets/vc/mt-1), version `unversioned`: CRCNS does not
version its data sets, so there is one version to read. The files are streamed from the public bucket. MD5 in the data
set's `checksums.md5`: `crcns-mt1-data.zip` 8afb25da824863c24377fb0cc197b1f2, `crcns-mt1-MatLab-scripts.zip`
ba0b4390f71d87e0b87bdff166917a75.

The claims are tested in `reproduce_cui_2013.ipynb`. This notebook repeats the fit, on the split of the claim's own seed, under the other readings of details the paper leaves open, and applies the same criteria. The outcomes in the
record are those of the main notebook; this one shows how far they depend on the choice.

- `main`: the fit of the main notebook.
- `lags to 600 ms`: O4 b, 24 lags.
- `sparseness per unit`: O3 b, sparseness chosen with smoothness on the reserved 20%.
- `no fixation rule`: all data kept. The paper does exclude fixation breaks, so this is a variant, not a reading. It is shown because the rule removes most of the data in Cell1 to Cell12.
[... 179 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 20,330p cui-2013.yaml
```

```
#   8 to 20 degrees moving slowly around the receptive field; for 18 units (M2), full screen or a
#   static 30-degree aperture. Refresh 60 Hz (73 units, M1) or 75 Hz (11 M1, 18 M2). Blocks of 6 or
#   8 min, all different, median about 18 min per unit.
# - For 20 units, a repeated 5-s segment with the aperture centered on the receptive field.
# - Before the optic flow, direction, speed and size tuning with random-dot motion.
# - Eye position at 500 Hz; 53 recordings had eye signals good enough for the eye movement analysis.
#
# THE FIT (Methods, Data analyses and Modeling of MT neurons). Criteria that say "the fit" mean this.
# - Spikes in 25-ms bins. Data from 100 ms before a fixation break (gaze more than 1.5 degrees from
#   the fixation point) to 500 ms after recovery left out; only fixations longer than 1 s used.
# - The recording is cut into 10-s segments, split at random, 80% to fit and 20% to cross-validate.
# - Poisson log-likelihood (Eq. 1), rate r = F[g - b] with F = log(1 + exp(.)) (Eq. 2).
# - Velocity field sampled on a 15 x 15 grid at 2 degrees. Subunit output is a speed-tuning function
#   times a direction-tuning function (Eq. 3). Speed tuning is a sum of 10 tent functions with
#   centers equally spaced on a log scale; direction tuning is exp[b cos(theta - theta_p)] (Eq. 6).
# - MO model, one component with spatial weights and a temporal kernel of 40 parameters at 25 ms
#   (Eq. 5). ES model, an excitatory component (weights >= 0) plus direction-selective suppression
#   (DS-Sup, Eq. 7) and/or non-direction-selective suppression (NS-Sup, Eq. 8, no direction
#   tuning), with weights <= 0, each with its own speed tuning, weights and kernel.
# - Parameter sets optimized in alternation. Excitation is fitted first, from a kernel of 1 over 50
[... 291 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 330,800p cui-2013.yaml
```

```
improvement in explained variance (r = 0.55).
  source: Figure 4C and legend; Results, Extension of the hierarchical modeling framework with
    suppression, paragraph 4
  quote: A comparison between the two metrics shows the correlation between them
  statistics:
  - test: correlation (test not named)
    statistic: r = 0.55
    p: 0.05
    p_relation: "<"
    n: 20 recordings with repeats (Methods)
  expected:
  - quantity: correlation of LLx improvement and R2 improvement
    value: 0.55
    tolerance: 0.055
  depends_on:
  - fig4a-explained-variance
  - fig4b-likelihood-improvement
  criterion: Correlation over cells of the two percentage improvements, which are the axes of Figure
    4C. The line drawn in the panel and the symbol R point to Pearson's coefficient, the main
    reading; Spearman's is the other. Reproduced when r is within tolerance and p < 0.05; partially
[... 451 more lines not kept]
```

**Agent calls Bash**

```bash
cat mtclaims.py
```

**Agent calls Bash**

```bash
cat mtsim.py; sed -n 45,100p paper/mt-1.data-description.txt
```

```
"""The criteria of claims/cui-2013.yaml applied to a set of fits (mtsim.Pop).

Each function returns the outcome the criterion gives and prints, when asked, every reading it names.
`k` is the number added to the claim's seed (0, 1000 to 4000), which also numbers the split of the fits."""
import numpy as np
from scipy.stats import mannwhitneyu, ranksums, spearmanr, ttest_1samp, ttest_ind, ttest_rel, wilcoxon

import mtsim as S
from mtflow import seed_of

REP, PART, NOT = "reproduced", "partially_reproduced", "not_reproduced"
f2 = lambda x: np.array2string(np.atleast_1d(np.asarray(x, float)), precision=2, suppress_small=True)


def within(x, v, t):
    return bool(np.all(np.abs(np.asarray(x) - np.asarray(v)) <= np.asarray(t) + 1e-12))


def wil(a, b):
    ok = np.isfinite(a) & np.isfinite(b)
[... 399 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 30,420p $TMPDIR/nb.txt | cut -c1-1500
```

```
<persisted-output>
Output too large (32.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/397e4314-7922-4751-b592-1db62fce0bff/tool-results/bmb1v4huu.txt

Preview (first 2KB):
| `fig4a-explained-variance` | blocked |
| `fig4b-likelihood-improvement` | blocked |
| `fig4c-metrics-correlate` | blocked |
| `suppression-improves-most` | tested |
| `best-model-likelihood-gain` | tested |
| `fig5a-both-components-add` | tested |
| `fig5b-circular-variance` | tested |
| `fig5c-suppression-delayed` | tested |
| `fig5d-nssup-farther` | tested |
| `fig5e-nssup-more-dispersed` | tested |
| `fig5f-group-counts` | tested |
| `fig5f-opponent-overlaps` | tested |
| `fig6a-antagonistic-with-nssup` | tested |
| `size-tuning-nssup-strength` | blocked |
| `opponent-below-baseline` | blocked |
| `fig7a-flow-correlations` | tested |
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 420,800p $TMPDIR/nb.txt | cut -c1-1500
```

```
pref=np.degrees(r["models"]["E"]["comps"][0].tp), dDS=S.ddiff(c[0].tp, c[1].tp), lat_E=S.latency(c[0].k), lat_DS=S.latency(c[1].k), lat_NS=S.latency(c[2].k)))
units = pd.DataFrame(rows)
print("Split of the claim's seed. LLx in bits per spike over the null model; E excitation (MO), ES with DS-Sup, EN with NS-Sup, ESN both.")
display(units.round(3))
--- OUT stream []
Split of the claim's seed. LLx in bits per spike over the null model; E excitation (MO), ES with DS-Sup, EN with NS-Sup, ESN both.

--- OUT display_data ['text/html', 'text/plain']
    unit      array  kept_min  test_spikes  LLx E  LLx ES  LLx EN  LLx ESN  best     pref      dDS   lat_E  lat_DS  lat_NS
0      1     single     2.191          749  0.007   0.012   0.003    0.017   ESN  242.536  110.371  147.25  760.50  946.75
1      2     single     3.287          125  0.015   0.045   0.053    0.040    EN  258.506  109.072  424.25  180.00  806.75
2      3     single     3.287          517  0.012   0.018   0.019    0.025   ESN   25.975  148.377   89.25  136.25  103.50
3      4     single     3.778         1614 -0.003  -0.010  -0.005   -0.012  null  325.916  179.367   38.25   69.75  311.25
4      5     single     2.990          139  0.008   0.001   0.000   -0.001     E  182.047  134.188  942.75  667.50  408.00
5      6     single     5.798          748  0.111   0.118   0.119    0.118    EN  248.257  172.383   56.00   49.25  133.25
6      7     single     3.741          662  0.075   0.066   0.076    0.066    EN  135.683   39.394   79.75   70.00  197.75
7      8     single     3.660          187  0.116   0.092   0.114    0.088     E  102.791   65.033  236.50   80.00  645.75
8      9     single     3.660          230  0.046   0.047   0.030    0.021    ES  331.785   91.348   67.50   30.25  209.25
9     10     single     2.655          452  0.563   0.668   0.618    0.676   ESN  161.564   57.886  127.75  339.00   90.50
10    11     single     3.107          497  0.010   0.008   0.014    0.016   ESN  318.776   85.165
[... 361 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 800,1150p $TMPDIR/nb.txt | cut -c1-1500
```

```
amplitude/sum/aperture/signal DS-Sup only rho = -0.353; NS-Sup only above full ES at 10 (unpaired 10), above DS-Sup only at 10 (unpaired 10) of 10 levels; mean |DS only - full| 0.011
amplitude/peak/grid/rate     DS-Sup only rho = -0.456; NS-Sup only above full ES at 10 (unpaired 10), above DS-Sup only at 5 (unpaired 8) of 10 levels; mean |DS only - full| 0.030

--- OUT stream []
amplitude/peak/grid/signal   DS-Sup only rho = -0.382; NS-Sup only above full ES at 10 (unpaired 10), above DS-Sup only at 10 (unpaired 10) of 10 levels; mean |DS only - full| 0.018

--- OUT stream []
amplitude/peak/aperture/rate DS-Sup only rho = -0.369; NS-Sup only above full ES at 10 (unpaired 10), above DS-Sup only at 10 (unpaired 9) of 10 levels; mean |DS only - full| 0.035
amplitude/peak/aperture/signal DS-Sup only rho = -0.321; NS-Sup only above full ES at 10 (unpaired 10), above DS-Sup only at 10 (unpaired 9) of 10 levels; mean |DS only - full| 0.036
adopted reading: power/sum/aperture/rate
seed +0    reproduced             [-0.38 10.  ]
seed +1000 not_reproduced         [-0.5  0. ]
seed +2000 partially_reproduced   [-0.4 10. ]
seed +3000 not_reproduced         [-0.39  0.  ]
seed +4000 not_reproduced         [-0.4  1. ]


=== [34] code
x = C.follows_translation(sim, True)
seeds("fig7c-mo-follows-translation", x)
[... 327 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 88,300p $TMPDIR/nb.txt | cut -c1-900
```

**Agent calls Bash**

```bash
sed -n 300,425p $TMPDIR/nb.txt | cut -c1-1500
```

```
T = n * dt / 1000
    h = lambda x: hashlib.md5(np.ascontiguousarray(x).tobytes()).hexdigest()[:6]
    sp = o["spkt"] - F.OFFSET_FRAMES.get(i, 0) * dt / 1000
    b = np.histogram(sp * 1000, np.arange(n + 1) * dt)[0]
    of, eye = o["opticflows"], o["eyeloc"]
    r = np.hypot(eye[:, 0], eye[:, 1])
    keep = F.fixation_mask(eye, dt)
    v = np.hypot(*((eye[4:] + eye[3:-1] - eye[1:-3] - eye[:-4]) / (6 * dt / 1000)).T)[keep[2:-2]]
    v1 = np.hypot(*np.diff(eye, axis=0).T)[keep[1:] & keep[:-1]] / (dt / 1000)
    return dict(file=i, cellid=str(o["cellid"]), channels=len(o["channels"] or [0]), dt=dt, minutes=T / 60, spikes=int(o["spkbinned"].sum()),
                spkt=len(o["spkt"]), spkt_after=int((sp > T).sum()), r_binned=np.corrcoef(b, o["spkbinned"])[0, 1],
                aperture=float(np.max(o["aperturediameter"])), rf_x=float(o["RFloc"][0]), rf_y=float(o["RFloc"][1]),
                ap_sd=o["aperturecenter"].std(0).max(), sd_trans=of[:, 0].std(), sd_grad=of[:, 2].std(), distinct_frames=len(np.unique(of[:, :2], axis=0)) / n,
                eye_median=np.median(r), kept=keep.mean(), drift_raw=np.median(v1), drift_smooth=np.median(v), drift_mean=v.mean(),
                stim=h(of), resp=h(o["spkbinned"]), array="multisite" if o["channels"] else "single")


with ProcessPoolExecutor(4) as ex:
    info = pd.DataFrame(ex.map(survey, range(1, 85)))
display(info.drop(columns=["stim", "resp", "drift_raw", "drift_smooth", "drift_mean"]).round(2))
[... 193 more lines not kept]
```

```
print(f"Cell{i}: {n} frames; the stimulus from frame {l} on equals its start in", round(np.isclose(of[l:], of[:n - l]).all(1).mean(), 3), "of the frames;",
          "aperture path too:", bool(np.allclose(o["aperturecenter"][l:l + 500], o["aperturecenter"][:500])))
--- OUT stream []
Cell6: 57500 frames; the stimulus from frame 28750 on equals its start in 1.0 of the frames; aperture path too: True

--- OUT stream []
Cell11: 43130 frames; the stimulus from frame 21565 on equals its start in 1.0 of the frames; aperture path too: True

--- OUT stream []
Cell13: 43128 frames; the stimulus from frame 21564 on equals its start in 1.0 of the frames; aperture path too: True

--- OUT stream []
Cell14: 72190 frames; the stimulus from frame 36095 on equals its start in 1.0 of the frames; aperture path too: True

--- OUT stream []
Cell15: 72192 frames; the stimulus from frame 36096 on equals its start in 1.0 of the frames; aperture path too: True


=== [9] code
# The description says spkbinned and eyeloc are at 25 ms.
[... 106 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 795,1000p cui-2013.yaml
```

```
of the MO models
  statistics:
  - about: MO against ES model at 10 to 60% nontranslational flow (two asterisks in Figure 7C)
    test: t test
    p: 0.001
    p_relation: "<"
    n: 33 neurons
  - about: MO against ES model at 70 and 80% nontranslational flow (one asterisk in Figure 7C)
    test: t test
    p: 0.05
    p_relation: "<"
    n: 33 neurons
  depends_on:
  - fig7b-mo-es-diverge
  criterion: The simulation of fig7b-mo-es-diverge, correlating each model's output with the
    translational component of the stimulus. Reproduced when the MO model is higher than the ES
    model and than the DS-Sup-only model by t test at p < 0.05 at 10, 20, 30 and 40%, and the
    MO and NS-Sup-only models do not differ at p < 0.05 at those levels; partially reproduced when only
    the comparison with the ES model holds. The paper gives no test that the difference is largest at
    10 to 40%; the difference at each level is reported and does not decide. Open details and readings. There are two translational
[... 119 more lines not kept]
```

**Agent calls Bash**

```bash
ls docs 2>&1; python3 - <<'E'
t=open('paper/10.1523-jneurosci.0203-13.2013.txt').read()
i=t.find('Data analyses'); print(t[i-7000:i+24000])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E' > $TMPDIR/p.txt
t=open('paper/10.1523-jneurosci.0203-13.2013.txt').read()
print(t)
E
grep -n -i "Data analyses\|Population decoding\|Measurement of the\|Results$\|Discussion$" $TMPDIR/p.txt; F=/home/runner/.claude/projects/-home-runner-work--temp-work/397e4314-7922-4751-b592-1db62fce0bff/tool-results; ls $F
awk 'NR>=130 && NR<=330' $TMPDIR/p.txt
```

**Agent calls Bash**

```bash
awk 'NR>=330 && NR<=560' $TMPDIR/p.txt
```

Result: not kept, because it reads the paper's text.

```
temporal kernel and the speed-tuning function, e.g., ���t�2kT/�2�2.
For the two-dimensional spatial weighting function, we used both
“smoothness” and “sparseness” penalties. The smoothness penalty was
proportional to the sum of the squared slope relative to four nearest
neighbors (up, down, left, and right), and the sparseness penalty was
proportional to the sum of absolute value of the weighting function. The
use of regularization techniques imposes certain prior distributions on
model parameters and reduces the “effective” number of free parameters.
For example, although we used 225 parameters to describe each spatial
weighting function to make it flexible enough, the usage of smoothness
and sparseness regularization ensure that only a small fraction of the
Cui et al. • Diversity of Suppression in MT
J. Neurosci., October 16, 2013 • 33(42):16715–16728 • 16717

=== page 4 ===
parameters will be nonzero, and these nonzero weights usually vary
smoothly across space.
Because the temporal kernels and the speed-tuning functions usually
had a stereotyped shape, we used the same regularization parameters for
these functions across all cells. In contrast, the smoothness regularization
[... 211 more lines not kept]
```

**Agent calls Bash**

```bash
awk 'NR>=560 && NR<=1000' $TMPDIR/p.txt | head -c 29000
```

```
over time with their own spatial weighting functions and temporal kernels. The excitatory weights are constrained to be positive
and the suppressive weights (both DS and NS) to be negative. As
a result, the contribution of each is distinct, and simultaneous
optimization of these components is tractable, resulting in a single optimal description of the excitatory and suppressive substructure of the MT receptive field of this form.
Across the population of MT neurons, we find that excitation,
DS-Sup, and NS-Sup typically have different spatial profiles and
direction preferences and, in some cases, different temporal dynamics. For example, the previously considered neuron (Fig. 2)
has a DS-Sup component with similar direction preference as
excitation (Fig. 3C) but forms an asymmetric surround structure
that is essentially non-overlapping with the excitatory region
(Fig. 3F). Furthermore, there is also a distinct NS-Sup component that has spatial weights in two areas: (1) a central area that is
essentially overlapping with the excitatory component; and (2) a
surround component that is farther away from the receptive field
center than the DS-Sup. The temporal kernels of both suppressive components are slightly delayed relative to excitation (Fig.
3D). Although the ES model does not predict a different excitatory tuning of the neuron, it has a much better cross-validated
performance than the MO model (Fig. 3E).
To gain additional insight into the degree of model performance
improvement, for a subset of the recorded neurons, we also presented repeats of a short segment of the stimulus (Fig. 1B), allowing
us to evaluate model performance using both cross-validated loglikelihood(LLx)andmoretraditionalperistimulushistogram-based
methods, such as explained variance (R2). This analysis reveals that
[... 372 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/dl && cd $TMPDIR/dl && for u in "https://crcnsarchive.s3-us-west-2.amazonaws.com/?list-type=2&prefix=mt-1/" "https://crcnsarchive.s3-us-west-2.amazonaws.com/mt-1/checksums.md5" "https://crcns.org/data-sets/vc/mt-1/about-mt-1"; do echo "== $u"; curl -sS -m 60 -L "$u" | head -c 5000; echo; done; curl -sSI -m 60 https://crcnsarchive.s3-us-west-2.amazonaws.com/mt-1/crcns-mt1-data.zip; python3 -c "import numba,fsspec,scipy;print('ok')"
```

Result: the fetched text is not kept.

**Agent**

The archive listing works. Next I'll look at the zip's file list, read the stimulus section of the paper, and set up synthetic tests of the helpers.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -sS https://crcnsarchive.s3-us-west-2.amazonaws.com/mt-1/filelist.txt; echo; 
# zip central directory only (file list), via range request
curl -sS -r 440575535-440615534 -o $TMPDIR/dl/tail.bin https://crcnsarchive.s3-us-west-2.amazonaws.com/mt-1/crcns-mt1-data.zip
python3 -I - $TMPDIR/dl/tail.bin <<'E'
import sys,struct
b=open(sys.argv[1],'rb').read(); i=0;n=[]
while True:
    i=b.find(b'PK\x01\x02',i)
    if i<0: break
    l=struct.unpack('<H',b[i+28:i+30])[0]; n.append(b[i+46:i+46+l].decode('latin1')); i+=46
print(len(n), [x for x in n if not (x.split('/')[-1].startswith('Cell'))], n[:3], n[-3:])
E
curl -sS -L https://crcns.org/data-sets/vc/mt-1/about-mt-1 | python3 -I -c "
import sys,re
t=sys.stdin.read(); t=re.sub(r'<script.*?</script>|<style.*?</style>','',t,flags=re.S); t=re.sub('<[^>]+>','',t); t=re.sub(r'\n\s*\n+','\n',t); i=t.find('Summary'); print(t[max(0,i-300):i+4000])"
awk 'NR>=85 && NR<=135' $TMPDIR/p.txt
python3 -m venv $TMPDIR/v && $TMPDIR/v/bin/pip -q install numba fsspec aiohttp scipy numpy 2>&1 | tail -3; $TMPDIR/v/bin/python -c "import numba,scipy;print(numba.__version__)"
```

Result: the fetched text is not kept.

**Agent**

The archive has only Cell1–84 plus a README. Numba is now in a throwaway venv, so I can run synthetic recovery tests of the fitter with several scenarios in parallel.

**Agent calls Bash**

```bash
cat > $TMPDIR/syn.py <<'E'
import sys,time; sys.path.insert(0,'
import mtflow as F, mtsim as S, numpy as np
from scipy.ndimage import gaussian_filter1d as gf
sc=sys.argv[1]; seed=int(sys.argv[2]); t0=time.time()
r=np.random.default_rng(seed); T=28800
O=np.stack([gf(r.standard_normal(T),4) for _ in range(6)],1); O/=O.std(0); O*=np.r_[5,5,1,1,1,1]
A=np.stack([gf(r.standard_normal(T),160) for _ in range(2)],1); A*=6/A.std(0)
ptr,idx,spd,th=F.field(O,A,14.); ls=np.log1p(spd); top=np.percentile(ls,99)
d=dict(cell=1,y=np.zeros(T,np.float32),keep=np.ones(T,bool),ptr=ptr,idx=idx,ls=(ls/top).astype(np.float32),th=th,top=float(top),flow=O,T=T,diam=14.)
lag=np.arange(40)*25.
def comp(kind,tp,cx,cy,sg,amp,pk):
    c=F.Comp(kind,tp,40); c.w=(1 if kind=='E' else -1)*amp*np.exp(-((F.GX-cx)**2+(F.GY-cy)**2)/2/sg**2)
    c.w[abs(c.w)<.05*amp]=0
    c.k=np.exp(-(lag-pk)**2/2/30**2).astype(np.float32); c.b=1.5 if kind!='N' else 0.; return c
cs=[comp('E',1.,0,0,3.,.12,90)]
if sc in('opp','anta'):
    cs.append(comp('S',1+np.pi if sc=='opp' else 1.2,*((0,0) if sc=='opp' else (6,0)),3.,.09,103))
    cs.append(comp('N',0,-6,4,4.,.05,115))
m=dict(comps=cs,b0=-3.)
f=F.Fitter(d,d['keep'],res=np.zeros(T,bool)); g=f.gen(m); m['b0']=-3.-np.median(g)+0
f.y=r.poisson(F.softplus(f.gen(m))*1.0).astype(float); d['y']=f.y.astype(np.float32)
o=F.fit_unit(d,7); L=o['llx']; best=max(L,key=L.get)
print(sc,seed,'rate',f.y.mean()*40,'llx',{k:round(v,4) for k,v in L.items()},'best',best)
for c in o['models']['ESN']['comps']:
    print('  ',c.kind,'tp',round(np.degrees(c.tp)),'b',round(c.b,2),'lat',S.latency(c.k),'k min/max',c.k.min().round(2),c.k.max().round(2),'speed min/max',c.c.min().round(2),c.c.max().round(2),'centre',S.centre(c.w).round(1) if c.w.any() else None,'spread',round(S.distance(c.w,S.centre(c.w)),1) if c.w.any() else None)
print('  true centres',[S.centre(c.w).round(1).tolist() for c in cs],'spread',[round(S.distance(c.w,S.centre(c.w)),1) for c in cs],'t',round(time.time()-t0))
E
cd $TMPDIR; nproc
for a in "none 1" "none 2" "opp 1" "anta 1"; do timeout 300 v/bin/python syn.py $a > out_${a// /_}.txt 2>&1 & done; wait; cat out_*.txt
v/bin/python - <<'E'
import sys; sys.path.insert(0,'
import mtflow as F, mtsim as S, numpy as np
k=np.zeros(40); k[3:6]=[-.5,-1,-.5]; k[20]=.3
print('negative-peak kernel latency', S.latency(k), '(dominant lobe at 100 ms)')
eye=np.zeros((1000,2)); eye[500:510]=3
m=F.fixation_mask(eye,16.7); print('mask dropped', np.flatnonzero(~m)[[0,-1]], 'expect 494..539')
print('ddiff',S.ddiff(.1,2*np.pi-.1),'overlap self',S.overlap(np.ones(225),-np.ones(225)))
# field vs analytic
p,i,s,t=F.field(np.array([[0,0,1.,0,0,0]]),np.array([[2.,0]]),8.); print('expansion speed=distance from aperture centre',np.allclose(s,np.hypot(F.GX[i]-2,F.GY[i])))
g=np.random.default_rng(0).normal(0,3,(5,200)); print('mean Hz',(40*F.softplus(g+S.set_rate(g)[:,None])).mean(1))
E
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import json,base64,os
nb=json.load(open('reproduce_cui_2013.ipynb'))
for i,c in enumerate(nb['cells']):
    for j,o in enumerate(c.get('outputs',[])):
        d=o.get('data',{}).get('image/png')
        if d: p=os.environ['TMPDIR']+f'/fig{i}_{j}.png'; open(p,'wb').write(base64.b64decode(d)); print(p)
E
grep -n -i "negative\|sign of\|all data\|p < 0.05 is reported\|nontranslational component\|200 Hz\|multiunit" $TMPDIR/nb.txt | cut -c1-200 | head -30
```

```
4
anta 1 rate 26.85 llx {'E': np.float64(0.0247), 'ES': np.float64(0.0569), 'EN': np.float64(0.0585), 'ESN': np.float64(0.0578)} best EN
   E tp 53 b 1.41 lat 89.75 k min/max -0.14 1.0 speed min/max 0.19 1.0 centre [-1.6 -0.6] spread 5.0
   S tp 52 b 0.21 lat 247.5 k min/max -0.89 1.0 speed min/max -0.03 1.0 centre [-3.8  3.5] spread 5.9
   N tp 0 b 0.0 lat 443.75 k min/max -0.59 1.0 speed min/max 0.0 1.0 centre [-2.8  1.6] spread 7.5
  true centres [[0.0, 0.0], [6.0, -0.0], [-6.0, 4.0]] spread [np.float64(3.5), np.float64(3.5), np.float64(4.6)] t 14
none 1 rate 33.48472222222222 llx {'E': np.float64(0.1245), 'ES': np.float64(0.1236), 'EN': np.float64(0.1238), 'ESN': np.float64(0.1237)} best E
   E tp 56 b 1.41 lat 93.0 k min/max -0.13 1.0 speed min/max 0.05 1.0 centre [0.2 0. ] spread 4.0
   S tp 29 b 0.18 lat 614.25 k min/max -1.0 0.85 speed min/max -0.11 1.0 centre [-0.3 -1.3] spread 10.3
   N tp 0 b 0.0 lat 126.75 k min/max -0.91 1.0 speed min/max 0.05 1.0 centre [-1.7 -1.1] spread 10.5
  true centres [[0.0, 0.0]] spread [np.float64(3.5)] t 14
none 2 rate 33.91111111111111 llx {'E': np.float64(0.1084), 'ES': np.float64(0.1072), 'EN': np.float64(0.1079), 'ESN': np.float64(0.107)} best E
   E tp 58 b 1.65 lat 101.0 k min/max -0.21 1.0 speed min/max 0.1 1.0 centre [-0.  -0.4] spread 3.8
   S tp 108 b 3.66 lat 702.75 k min/max -1.0 0.94 speed min/max -0.58 1.0 centre [-2.5  0.6] spread 9.3
   N tp 0 b 0.0 lat 368.5 k min/max -0.84 1.0 speed min/max -0.05 1.0 centre [-3.1 -1. ] spread 10.1
  true centres [[0.0, 0.0]] spread [np.float64(3.5)] t 13
opp 1 rate 27.663888888888888 llx {'E': np.float64(0.1274), 'ES': np.float64(0.203), 'EN': np.float64(0.2005), 'ESN': np.float64(0.2023)} best ES
   E tp 59 b 1.17 lat 94.0 k min/max -0.17 1.0 speed min/max 0.15 1.0 centre [ 0.9 -0.5] spread 3.9
   S tp 239 b 0.69 lat 103.0 k min/max -0.21 1.0 speed min/max 0.09 1.0 centre [-2.8  1.7] spread 5.1
   N tp 0 b 0.0 lat 111.75000000000001 k min/max -0.46 1.0 speed min/max 0.04 1.
[... 7 more lines not kept]
```

```
/tmp/claude-1001/fig16_0.png
/tmp/claude-1001/fig28_1.png
/tmp/claude-1001/fig32_1.png
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -e "s/if sc in('opp','anta'):/if sc!='none':/" -e "s/if sc=='opp' else/if sc.startswith('opp') else/g" -e "s/    cs.append(comp('N'/    if not sc.endswith('0'): cs.append(comp('N'/" syn.py > syn2.py
(for s in 2 3; do for c in anta anta0 opp opp0; do echo "$c $s"; done; done; echo "anta0 4"; echo "anta 4") | xargs -P 4 -L 1 sh -c 'timeout 200 v/bin/python syn2.py $0 $1 > o2_$0_$1.txt 2>&1'
grep -h -v "true" o2_*.txt | sed 's/np.float64(\([-0-9.]*\))/\1/g'
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig16_0.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig32_1.png"
}
```

```
anta0 2 rate 31.244444444444444 llx {'E': 0.0888, 'ES': 0.1141, 'EN': 0.0967, 'ESN': 0.1113} best ES
   E tp 57 b 1.46 lat 94.25 k min/max -0.34 1.0 speed min/max 0.12 1.0 centre [-0.9 -0.1] spread 3.8
   S tp 72 b 0.88 lat 99.5 k min/max -0.87 1.0 speed min/max -0.12 1.0 centre [5.1 0.9] spread 5.9
   N tp 0 b 0.0 lat 361.25 k min/max -1.0 0.76 speed min/max 0.23 1.0 centre [-1.8 -0.9] spread 10.9
anta0 3 rate 31.740277777777777 llx {'E': 0.0983, 'ES': 0.1079, 'EN': 0.0988, 'ESN': 0.1045} best ES
   E tp 54 b 1.3 lat 87.5 k min/max -0.24 1.0 speed min/max 0.11 1.0 centre [-1.4 -0.8] spread 4.1
   S tp 74 b 1.48 lat 130.0 k min/max -0.52 1.0 speed min/max -0.28 1.0 centre [ 6.6 -0.4] spread 4.6
   N tp 0 b 0.0 lat 371.0 k min/max -1.0 0.78 speed min/max 0.44 1.0 centre [ 1.3 -0.9] spread 8.7
anta0 4 rate 31.37777777777778 llx {'E': 0.0769, 'ES': 0.0859, 'EN': 0.081, 'ESN': 0.0852} best ES
   E tp 57 b 1.61 lat 87.75 k min/max -0.27 1.0 speed min/max -0.1 1.0 centre [-2.1 -0.2] spread 4.6
   S tp 73 b 1.64 lat 79.75 k min/max -0.61 1.0 speed min/max 0.25 1.0 centre [3.3 0.1] spread 7.7
   N tp 0 b 0.0 lat 861.9999999999999 k min/max -0.79 1.0 speed min/max -0.94 1.0 centre [3.5 1.1] spread 8.5
anta 2 rate 27.275 llx {'E': 0.0047, 'ES': 0.0576, 'EN': 0.0607, 'ESN': 0.0582} best EN
   E tp 54 b 1.26 lat 85.75 k min/max -0.26 1.0 speed min/max 0.25 1.0 centre [-1.4 -0.7] spread 4.3
   S tp 263 b 0.05 lat 138.0 k min/max -0.64 1.0 speed min/max 0.07 1.0 centre [-3.3  3.4] spread 6.6
   N tp 0 b 0.0 lat 722.5 k min/max -1.0 0.74 speed min/max 0.1 1.0 centre [-2.7  1.2] spread 8.0
anta 3 rate 27.945833333333333 llx {'E': 0.0716, 'ES': 0.1081, 'EN': 0.1084, 'ESN': 0.1091} best ESN
   E tp 56 b 1.76 lat 91.75 k min/max -0.21 1.0 speed min/max 0.2 1.0 centre [-1.6  0.8] spread 4.4
   S tp 64 b 0.17 lat 635.5 k min/max -0.93 1.0 speed min/max 0.04 1.0 centre [-4.   3.6] spread 6.5
   N tp 0 b 0.0 lat 490.75 k min/max -1.0 0.75 speed min/max -0.19 1.0 centre [-1.8  2.3] spread 
[... 21 more lines not kept]
```

Result: no output.

Result: no output.

**Agent**

# Verification report, round 1: Cui et al. 2013 on CRCNS mt-1

**Independence problem.** The author's outcome table and summary were still in the notebook I was given (`reproduce_cui_2013.ipynb`, cell 40). I had printed the whole notebook before noticing, so I have seen the author's outcomes. The outcomes below come from the printed numbers and the criteria, but this was not a blind review.

`docs/protocol.md`, `docs/archives/` and the attempt record were not in my directory. I followed the task text instead. The claims file has 29 claims: the notebook tests 20 and blocks 9.

## A. Outcomes

"Split 0" is the claim's own seed. "n/5" counts the five random splits.

| Claim | My outcome | Reason |
|---|---|---|
| methods-recordings | partially_reproduced | Cell 11: 84 moving-aperture units, 73 at 60 Hz and a median of 18.02 min all match. The total (84 vs 102), the static/full-screen units (0 vs 18) and the repeats (0 vs 20) do not, because those data are not deposited. Only 68 responses are distinct. |
| methods-exclusions | blocked (data_missing) | There are no M2 units, and 16 M1 responses are lost to duplicate files. The M1 half can be run on 68 responses: the null model wins in 1 at split 0, and in 0 to 4 across splits (paper: 2). |
| methods-fixational-eye-movements | blocked (data_missing) | Eye data are at 60 or 75 Hz, so microsaccades cannot be tested. The drift half can be approximated (see B9). |
| subunit-formulation-equivalent | reproduced | Cell 20: rank-sum p = 0.95 (signed f) and 0.51 (rectified f). The rectified variant is worse in the paired test (p = 9e-6), but that test does not decide. |
| fig2h-preferred-direction | blocked (data_missing) | No random-dot direction tuning. |
| fig3-example-neuron | blocked (metadata_insufficient) | The unit is not named, and cell 39 finds no unique match. |
| fig4a-explained-variance | blocked (data_missing) | No repeated-segment data. |
| fig4b-likelihood-improvement | blocked (data_missing) | The 20 recordings with repeats cannot be identified. |
| fig4c-metrics-correlate | blocked (data_missing) | Needs fig4a. |
| suppression-improves-most | partially_reproduced | Cell 21: 0.88 improved is within tolerance. The splits by type (0.40, 0.24, 0.24) are not. Same outcome in 5/5 splits, but not_reproduced with per-unit sparseness (0.77). |
| best-model-likelihood-gain | reproduced, weakly | Cell 22: only one of eight readings passes (O1b, O2b, median: 15.2, 8.7, 7.4%). The plain reading gives 23.2, 10.1, 14.1%. |
| fig5a-both-components-add | partially_reproduced | Cell 23: both tests give p = 1.5e-8, which the selection builds in. No reading matches all three means. |
| fig5b-circular-variance | partially_reproduced | Cell 24: with the other parts held fixed, medians are 0.55, 0.56, 0.96. NS-Sup exceeds DS-Sup (p = 1e-7). The alternated refit (0.65, 0.66, 0.94) would be reproduced. |
| fig5c-suppression-delayed | not_reproduced (main reading) | Cell 25: E against DS-Sup p = 0.16, and the NS-Sup lag is 48.8 ms. Reading O4b reverses this, and the latency measure is unsafe (B1, B2). |
| fig5d-nssup-farther | reproduced, fragile | Cell 26: 1.18 vs 1.75, p = 0.002. Holds in 2/5 splits and in none of the three variant fits. Raw weights, as Eq. 10 is printed, give the opposite sign (p = 0.006). |
| fig5e-nssup-more-dispersed | not_reproduced | Cell 27: p = 0.095 (0.052 unscaled). 0/5 splits. |
| fig5f-group-counts | not_reproduced | Cell 28: 8, 20 and 15 of 43. The 0–30° bin (5) is not above the inner bins. Partial in 2/5 splits. |
| fig5f-opponent-overlaps | reproduced | Cell 29: 0.44 against 0.25 and 0.30. 5/5 splits and all variants. |
| fig6a-antagonistic-with-nssup | not_reproduced | Cell 30: 2/8 and 2/4, neither above half. Only 8 units; 1/5 splits passes. |
| size-tuning-nssup-strength | blocked (data_missing) | No size tuning data. |
| opponent-below-baseline | blocked (data_missing) | No random-dot tuning or baseline. |
| fig7a-flow-correlations | not_reproduced | Cell 31: 1 of 6 components at every lag reading. One listed reading was not run (B4). |
| fig7b-mo-es-diverge | partially_reproduced | Cell 32: rho = -0.38 and r = 0.93 pass. r = 0.607 just misses the 0.61 lower limit. No reading passes at split 0. |
| fig7b-dssup-drives-divergence | reproduced, very fragile | Cell 33: rho = -0.375, 10/10 levels. Three of the other four splits give 0 or 1 level. |
| fig7c-mo-follows-translation | partially_reproduced, fragile | Cell 34: MO above ES at 4/4 levels (paired) but above DS-Sup only at 0/4. Unpaired gives 0/4. Not reproduced in the other four splits. |
| fig8c-es-decodes-better | reproduced under reading (b) only | Cell 35: errors are lower on all three axes with Poisson noise. Held-out motions (a) and noise-free training (c) show no gain. 4/5 splits. |
| fig8c-nssup-no-further-gain | not_reproduced (main reading) | Cell 36: the full model is better by 5 to 7%, p < 0.05 on all axes. Reverses under the "peak" gain (B5). |
| fig8d-gain-depends-on-type | not_reproduced | Cell 37: antagonistic is worse (-22, -24% for vx, vy) and opponent gains most. Only 4 antagonistic units. |
| decoding-degrades-off-center | reproduced | Cell 38: worse in 6/6 comparisons at both displacements with a centre-trained decoder. That result is close to built in. |

## B. Problems

1. **[affects a conclusion] `mtsim.latency`, `Fitter.normalise`, cell 25.** Latency is the argmax of a kernel whose sign is unconstrained.
   - `normalise` flips the sign only when the kernel and the speed tuning are both negative at their peaks. A kernel whose largest lobe is negative is therefore timed on a smaller positive lobe.
   - In a synthetic check, a kernel with its dominant lobe at 100 ms returned 500 ms.
   - This happens in the real fits. In cell 16, the NS-Sup kernels of units 15 and 23 have their largest lobe negative, at about 900 and 580 ms. Their reported latencies are 333 and 352 ms.
   - Many NS-Sup latencies in cell 15 exceed 500 ms, which is implausible. The 0–300 ms variant does not fix the sign problem.
   - The fig5c failure may therefore be an artefact.

2. **[affects a conclusion] Kernel range, O4b (`fit_readings.ipynb` cell 7).** With 24 lags, a reading the claims file allows, fig5c is reproduced (11.9 and 32.4 ms; p = 0.04 and 0.01) and fig5d is not. O4b was run on one split only. The main notebook never says these outcomes flip.

3. **[affects a conclusion] Sign and identifiability of suppression are never checked (`Fitter._linear`, `Pop.groups`).**
   - Weights are constrained to be ≤ 0, but kernels and speed tunings are free in sign. A "suppressive" component can therefore facilitate at some lags.
   - `groups` uses theta_p without looking at the tuning width b. When b is near 0, theta_p means nothing.
   - I ran `fit_unit` on synthetic units. Opponent suppression, and antagonistic suppression alone, were recovered.
   - With antagonistic DS-Sup plus NS-Sup, all 4 seeds gave b of 0.05 to 0.21 and a DS-Sup centre on the wrong side. Two of the 4 selected the NS-Sup-only model.
   - This was one parameter setting, so it shows a risk and not a rate. It bears on the low antagonistic count and on fig5f-group-counts, fig6a and fig8d.

4. **[affects a conclusion] `flow_correlations`, cell 31.** The fig7a criterion also lists "all data" as a reading. Only the test segments were run, and this is not stated. The required count of neurons with a significant nontranslational correlation is also missing.

5. **[affects a conclusion] Decoder gain, `clones`/`respond`, cell 36.** "Sum" versus "peak" gain is the author's own choice and is not in the claims file.
   - Under "peak" with the same noise reading, the full model is not better (-6.9, -4.5, +1.5%), so fig8c-nssup-no-further-gain would be reproduced.
   - The 1-s count window and 10 repeats per motion are also the author's choices. They appear only in a docstring.

6. **[affects a conclusion] Held-out decoding is uninformative (`decode`, cell 35).** It fits 201 parameters to 200 motions without regularisation, giving errors up to 568%. The reproduced outcome rests on in-sample error with noise. The 1000-motion held-out variant shows no significant ES gain.

7. **[affects a conclusion] Penalty strengths, `PEN`, `fit_readings.ipynb` cell 4.** They are declared as assumptions. Only their effect on likelihood was varied, on eight units. Their effect on latency, distance, dispersion and overlap was not tested. The oscillating kernels in cell 16 suggest it matters.

8. **[affects a conclusion] Dependence on the split.** Outcomes change with the split for best-model-likelihood-gain, fig5d, fig5f-group-counts, fig6a, both fig7b claims, fig7c, fig8c-es-decodes-better and fig8d. For fig7b-dssup-drives-divergence and fig7c, split 0 is the most favourable of the five. These should not be reported as firm.

9. **[does not affect a conclusion] fixational-eye-movements, cells 12–13.** The criterion blocks only the microsaccade part, but the notebook blocks the whole claim. Of the six drift values, 1.55 deg/s (53 most-kept recordings, smoothed) falls within 1.515 ± 0.09. The choice of 53 is the author's, and microsaccades are not removed.

10. **[does not affect a conclusion] Flow amplitudes, cell 3.** Translation SD ranges from 0.70 to 14.25 deg/s across files, while gradients are mostly near 1 or 2 per s. The notebook prints this range without comment and does not check that units agree across files. If they do not, the fits and Figure 7 simulations of those units would be wrong.

11. **[does not affect a conclusion] Cell77.** It has 215,916 spikes in 18 min, about 200 Hz, which is doubtful for a single unit. The notebook does not flag it. It is not among the units with both components at split 0.

12. **[does not affect a conclusion] Repeated stimulus blocks, cells 8 and 10.** In Cells 6, 11, 13, 14 and 15, a test segment can have its stimulus twin in the training data. This is disclosed, but no run without these units is shown.

13. **[does not affect a conclusion] Convergence, cell 14.** 9 to 21% of split-0 fits stopped at the 8-round limit. No check of the effect is given.

**What checked out**
- The fixation mask, overlap, direction difference, 20-Hz threshold setting and expansion field behave correctly on synthetic inputs.
- The null-model rate comes from training data, and smoothness is chosen inside the training set.
- Handling of the duplicated multisite files and the Cell6 offset is supported by the outputs.
- I found no misreading of the paper in the claims file. Two criteria are incomplete: methods-recordings has no partial rule, and fig5b does not say which refit decides.

**Archive check for blocked claims.** The bucket holds one data zip, one scripts zip, the description, a file list and checksums. The zip's directory lists only Cell1 to Cell84 and a README. The description's field list, as far as I read it, names no M2 data, repeats, random-dot tuning or 500-Hz eye traces. Only the M1 null-model rule and an approximate drift speed can be tested.

## C. What I could not check

- **Velocity field.** I did not open `GetVelField.m`, `DemoScript.m` or `LogSpeedTune.m`, because they are dataset files. I could not confirm that the flow is centred on the moving aperture, or the sign and units of each component. Printing the script text next to a numerical comparison with `field` would settle it.
- **The README inside the data zip.** The notebook never shows it. Its text should be printed, as it may explain the multisite files or the spikes after the stimulus.
- **Sign of suppression (B1, B3).** Needed per unit: b for each component, kernel minimum and maximum, net kernel sum, and latency at the largest absolute lobe.
- **fig5c and fig5d under 24 lags.** Needed: all five splits.
- **fig7a on all data.** Needed: the error table and the count of significant nontranslational correlations.
- **Alternated refit for fig5b.** It is computed for every split but printed only for split 0.
- **Values read from figures.** I did not re-measure those in the claims file against the PDF.

## End of run

29 turns, 4 minutes, $1.84 at API prices, result: success.
