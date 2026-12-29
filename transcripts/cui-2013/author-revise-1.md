# cui-2013 · author-revise-1 · run 51142274248

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; git log --oneline | head -3; ls; ls -la entries/cui-2013 transcripts/cui-2013 questions paper | head -80; cat transcripts/cui-2013/verifier-1-report.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f336695d-b167-4848-83ba-9f4b1f83cd5d/tool-results/bcen23cte.txt

Preview (first 2KB):
# Protocol for an attempt

Version: `pilot-20`. Record this version in the attempt's provenance.

This is what agents, or people, do to attempt a target and deposit the
result. A target is a dataset in a public archive and a paper it names. How
each archive's datasets are named, versioned and read is in
[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.

An attempt has three roles, each a separate run with a separate context:

- The **reader** reads the paper and writes the claims file: every finding,
  and how each is to be tested, taken from the paper. A second reader checks
  it against the paper. Readers never see the dataset's data.
- The **author** tests the claims on the dataset. It reads the paper to
[... 19 more lines not kept]
```

```
Tue Dec 22 19:03:17 UTC 2026
0a63dae1 Agent run on cui-2013: verifier-1 (success)
LICENSE
LICENSE-data
README.md
attempts
bunfig.toml
claims
docs
entries
executed
n-desk.png
n-phone.png
n-phone2.png
node_modules
ov-papers-rows.png
package-lock.json
package.json
paper
papers
[... 191 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 45,330p docs/protocol.md
```

```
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
open and the code settles it, follow the code and say so. Where they disagree,
follow the Methods for the main result and name the code's choice as a
[... 266 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 330,900p docs/protocol.md
```

```
- When the readings give different outcomes, or the paper does not settle
     the detail, you may adopt the choice best supported by the paper, the
     methods it cites, the code it links and the field's standard practice.
     Record it as an assumption: a deviation that says what was assumed and
     why, and `assumed: true` on the outcome. The notebook still shows the
     result under every plausible reading, so that the outcome's dependence
     on the choice can be seen. The outcome stands, marked as resting on the
     assumption.
   - Only when there is no defensible basis for a choice, so that any choice
     would be arbitrary, is the claim blocked as `methods_underspecified`,
     with the result of every reading that was run.
   - In either case the question is for the paper's authors, not a reader,
     so that they can confirm or correct the choice: state it in the claim's
     notes (what is open, the passages that bear on it, how the readings
     differ, and what was assumed), and add a `methods_unavailable` finding
     to the attempt that asks it. A detail that cannot change the outcome (a
     plotting bin, a random seed) takes a standard choice, said to be one.
   - When you believe the claims file misreads the paper (a wrong expected
     value, the wrong panel, a claim that does not say what the paper says),
     do not change the claim. Add a question to `questions/<paper>.yaml`
[... 470 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la executed executed/cui-2013 executed/cui-2013/handover 2>&1 | head -40; cat entries/cui-2013/{README.md,entry.yaml}; ls attempts | grep cui; cat attempts/cui-2013-01.yaml; ls questions/cui-2013.yaml
```

```
Exit code 2
ls: cannot access 'executed/cui-2013/handover': No such file or directory
executed:
total 12
drwxr-xr-x  3 runner runner 4096 Dec 22 19:03 .
drwxr-xr-x 21 runner runner 4096 Dec 22 19:03 ..
drwxr-xr-x  3 runner runner 4096 Dec 22 18:45 cui-2013

executed/cui-2013:
total 632
drwxr-xr-x 3 runner runner   4096 Dec 22 18:45 .
drwxr-xr-x 3 runner runner   4096 Dec 22 19:03 ..
-rw-r--r-- 1 runner runner    472 Dec 22 18:45 .clean-run.json
drwxr-xr-x 5 runner runner   4096 Dec 22 17:52 .venv
-rw-r--r-- 1 runner runner  15752 Dec 22 18:45 fit_readings.ipynb
-rw-r--r-- 1 runner runner 608860 Dec 22 18:27 reproduce_cui_2013.ipynb
-rw-r--r-- 1 runner runner    263 Dec 22 18:45 result.json
# Cui, Liu, Khawaja, Pack & Butts (2013) from CRCNS mt-1

Tests the findings of [Cui et al. (2013)](https://doi.org/10.1523/jneurosci.0203-13.2013) on
[... 130 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/cui-2013.yaml
```

```
<persisted-output>
Output too large (57.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f336695d-b167-4848-83ba-9f4b1f83cd5d/tool-results/b6vgg3c1s.txt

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
cat entries/cui-2013/mtflow.py
```

**Agent calls Bash**

```bash
cat entries/cui-2013/mtclaims.py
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

**Agent calls Bash**

```bash
cat entries/cui-2013/mtsim.py
```

```
"""Measures on fitted models and simulations for the claims of Cui et al. (2013).

Eq. numbers are the paper's. Choices the paper leaves open are named in the docstrings; the claims
file (claims/cui-2013.yaml) lists the readings."""
import numba as nb
import numpy as np
from scipy.interpolate import CubicSpline

from mtflow import GX, GY, NX, NSP, softplus

KEYS = ("E", "ES", "EN", "ESN")


def latency(k):
    """Peak of a cubic spline through five points around the kernel's peak, ms (paper, Measurement of the
    properties of suppressive components, last paragraph). Lag 0 is the bin of the response itself."""
    i = int(np.clip(np.argmax(k), 2, len(k) - 3))
    x = np.arange(i - 2, i + 3)
    f = np.linspace(i - 2, i + 2, 401)
    return float(f[np.argmax(CubicSpline(x, k[i - 2:i + 3])(f))] * 25)
[... 257 more lines not kept]
```

**Agent calls Bash**

```bash
cd /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f336695d-b167-4848-83ba-9f4b1f83cd5d/tool-results/; sed -n 30,330p b6vgg3c1s.txt
```

```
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
#   to 150 ms and 0 elsewhere, b = 1, speed tuning linear on the log scale, and the best of 8
#   directions; DS-Sup is added from the direction that most improves the model, NS-Sup is
#   optimized together with the rest.
# - Penalties. Second derivative or Laplacian on the kernel and speed tuning, the same strength for
#   all cells; squared slope to the four neighbors ("smoothness") and absolute value ("sparseness")
#   on the spatial weights; smoothness set per cell and component on a reserved 20% of the fitting
#   data.
# - Four models per cell (excitation only; with DS-Sup; with NS-Sup; with both). The best
#   cross-validated one is the cell's model. No margin or test is asked of the difference.
#
[... 282 more lines not kept]
```

**Agent calls Bash**

```bash
cd /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f336695d-b167-4848-83ba-9f4b1f83cd5d/tool-results/; sed -n 330,900p b6vgg3c1s.txt
```

```
<persisted-output>
Output too large (32.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f336695d-b167-4848-83ba-9f4b1f83cd5d/tool-results/b0xol042w.txt

Preview (first 2KB):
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
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nb.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1])); out=len(sys.argv)>2
for i,c in enumerate(nb['cells']):
    print(f"\n##### {i} {c['cell_type']} {c['metadata'].get('tags','')}"); print(''.join(c['source']))
    if out:
        for o in c.get('outputs',[]):
            t=o.get('text') or o.get('data',{}).get('text/plain','')
            print('--->',''.join(t))
E
python3 $TMPDIR/nb.py entries/cui-2013/fit_readings.ipynb; python3 $TMPDIR/nb.py executed/cui-2013/reproduce_cui_2013.ipynb o > $TMPDIR/main.txt; python3 $TMPDIR/nb.py executed/cui-2013/fit_readings.ipynb o > $TMPDIR/fr.txt; wc $TMPDIR/*.txt
```

```
##### 0 markdown 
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
[... 91 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,330p $TMPDIR/main.txt
```

```
##### 0 markdown 
# Cui et al. (2013) from CRCNS mt-1: suppression in area MT

Paper. Cui Y, Liu LD, Khawaja FA, Pack CC, Butts DA (2013). Diverse suppressive influences in area MT and
selectivity to complex motion features. *J Neurosci* 33(42):16715-16728.
[doi:10.1523/jneurosci.0203-13.2013](https://doi.org/10.1523/jneurosci.0203-13.2013). The claims file was written from the
version of record.

Dataset. CRCNS mt-1, [doi:10.6080/K0X63JTX](https://crcns.org/data-sets/vc/mt-1), version `unversioned`: CRCNS does not
version its data sets, so there is one version to read. The files are streamed from the public bucket. MD5 in the data
set's `checksums.md5`: `crcns-mt1-data.zip` 8afb25da824863c24377fb0cc197b1f2, `crcns-mt1-MatLab-scripts.zip`
ba0b4390f71d87e0b87bdff166917a75.

What is here. 84 files of units of monkey M1 with the moving-aperture optic flow. The 18 units of monkey M2, the repeats of
a 5-s segment, the random-dot tuning (direction, speed, size) and the 500-Hz eye traces are not in the data set. The 21
multisite files hold five distinct responses, so 68 responses are analysed.

The two notebooks. This one fits the paper's four models to every unit on five random splits and tests the claims.
`fit_readings.ipynb` repeats the fit under the other readings of its open details (O3 b, O4 b, the fixation rule, the penalties).

[... 310 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 330,660p $TMPDIR/main.txt
```

```
print("on single electrodes, M1: 63 in the paper,", (info.array == "single").sum(), "; multisite, M1: 21,", (info.array == "multisite").sum())
print("moving aperture: 84,", (info.ap_sd > 1).sum(), "; without: 18,", (info.ap_sd <= 1).sum())
print("60 Hz: 73,", (info.dt > 15).sum(), "; 75 Hz in M1: 11,", (info.dt < 15).sum())
print("units with a repeated 5-s segment: 20, 0 found (no field holds one)")
print(f"median duration: 18 min; all files {info.minutes.median():.2f} (68 responses {u.minutes.median():.2f}); after the fixation rule {(info.minutes * info.kept).median():.2f} ({(u.minutes * u.kept).median():.2f})")
---> single units: 102 in the paper, 84 files, 68 distinct responses
on single electrodes, M1: 63 in the paper, 63 ; multisite, M1: 21, 21
moving aperture: 84, 84 ; without: 18, 0
60 Hz: 73, 73 ; 75 Hz in M1: 11, 11
units with a repeated 5-s segment: 20, 0 found (no field holds one)
median duration: 18 min; all files 18.02 (68 responses 18.00); after the fixation rule 11.90 (10.76)


##### 12 markdown 
**Result: partially reproduced.** The part of the sample that is deposited agrees with the paper: 84 files with a moving aperture, 63 single-electrode and
21 multisite, 73 at 60 Hz, and a median of 18.0 min of stimulus (10.8 to 11.9 min after the fixation rule). The 18 units without a moving aperture and the 20 sets of repeats are not in
the data set, so the totals of 102, 18 and 20 are not met.

> `methods-fixational-eye-movements` (blocked). During fixation the median drift speed was 1.515 degrees/s, and microsaccades occurred at 1.77 Hz.

[... 312 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 660,960p $TMPDIR/main.txt
```

```
##### 33 code ['claim:fig5d-nssup-farther']
x = C.spatial(P, 0, True)
seeds("fig5d-nssup-farther", x)
---> weights normalised, in receptive field sizes: median DS 1.18, NS 1.75; NS farther in 21 of 27; p = 0.0022 (t test 0.0019)
weights normalised, unscaled: median DS 8.59, NS 12.02; NS farther in 21 of 27; p = 0.0022 (t test 0.00083)
weights raw       , in receptive field sizes: median DS 2.16, NS 1.93; NS farther in 8 of 27; p = 0.0059 (t test 0.0054)
weights raw       , unscaled: median DS 17.54, NS 9.41; NS farther in 8 of 27; p = 0.005 (t test 0.0034)
seed +0    reproduced             [1.18 1.75 0.  ]
seed +1000 reproduced             [1.15 1.67 0.02]
seed +2000 not_reproduced         [1.32 1.67 0.19]
seed +3000 not_reproduced         [1.56 1.79 0.07]
seed +4000 not_reproduced         [1.35 1.78 0.45]


##### 34 markdown 
**Result: reproduced.** NS-Sup lies farther out in 21 of 27 units (median 1.75 against 1.18 receptive field sizes, p = 0.002). The direction is the same on all five splits, but p is below 0.05 on two of them only. The weights are normalised, as the text calls the
measure a weighted distance and the axis an average distance. With raw weights, as Eq. 10 is printed, DS-Sup has the larger value (p = 0.006), because its weights are larger.
Under the other readings of the fit (`fit_readings.ipynb`) the difference is not significant.

> `fig5e-nssup-more-dispersed`. The spatial weights of NS-Sup are more dispersed around their own center than those of DS-Sup.
[... 280 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 960,1200p $TMPDIR/main.txt
```

**Agent calls Bash**

```bash
sed -n 100,194p $TMPDIR/fr.txt
```

```
##### 52 markdown 
**Result: reproduced.** With Poisson noise in the responses (reading b) the full ES model has the lower error for vx, vy and vz (1.88, 1.83 and 11.7% against 2.15, 2.11 and 13.2% of the range, all p < 0.01). This holds on four of five splits; on the other it holds for vz only. Reading (b) is
adopted because it is the only one with errors of the size the paper plots (about 4 to 6%): the noiseless training error is zero, and 200 cells fitted to 200 motions give errors of 23 to 568% on held-out motions, with no difference between models. A decoder fitted to 1000 motions without noise shows no advantage of
the ES model either. The noise is that of counts in 1 s, an assumption.

> `fig8c-nssup-no-further-gain`. Adding NS-Sup to a model that has DS-Sup does not improve the decoding further.

##### 53 code ['claim:fig8c-nssup-no-further-gain']
x = C.nssup_gain(D, True)
seeds("fig8c-nssup-no-further-gain", x)
---> (b) training motions with Poisson noise, gain sum: full ES error lower than DS only by [6.72 7.28 4.86] % (vx, vy, vz), p [0.04 0.02 0.  ]

---> (a) held-out motions, gain sum: full ES error lower than DS only by [ -82.57 -135.15  -54.27] % (vx, vy, vz), p [0.2  0.14 0.53]

---> (c) training motions, no noise, gain sum: full ES error lower than DS only by [-35.65 -49.11 -11.6 ] % (vx, vy, vz), p [0.45 0.36 0.85]

---> (b) training motions with Poisson noise, gain peak: full ES error lower than DS only by [-6.89 -4.47  1.52] % (vx, vy, vz), p [0.   0.04 0.12]

---> (a) held-out motions, gain peak: full ES error lower than DS only by [ -48.17  -49.11 -155.52] % (vx, vy, vz), p [0.43 0.23 0.23]

[... 212 more lines not kept]
```

```
"fig5d-nssup-farther": lambda P: C.spatial(P, 0), "fig5e-nssup-more-dispersed": lambda P: C.spatial(P, 1), "fig5f-group-counts": C.group_counts,
         "fig5f-opponent-overlaps": C.opponent_overlaps, "fig6a-antagonistic-with-nssup": C.antagonistic_nssup, "fig7a-flow-correlations": C.flow_errors}
POP = {n: S.Pop(r) for n, r in FITS.items()}
for n, P in POP.items():
    print(f"{n}: null model best in {P.cells[P.null].tolist()}, units with both components {P.both.sum()}")
for c, f in TESTS.items():
    print("\n" + c)
    for n, P in POP.items():
        o, v = f(P)
        print(f"   {n:21}{o:22}", C.f2(v))
---> main: null model best in [4], units with both components 27
lags to 600 ms: null model best in [], units with both components 30
sparseness per unit: null model best in [2, 4, 11], units with both components 24
no fixation rule: null model best in [2, 3, 82], units with both components 29

suppression-improves-most
   main                 partially_reproduced   [0.88 0.4  0.24 0.24]
   lags to 600 ms       partially_reproduced   [0.87 0.44 0.16 0.26]
   sparseness per unit  not_reproduced         [0.77 0.37 0.2  0.2 ]
   no fixation rule     partially_reproduced   [0.8  0.45 0.14 0.22]
[... 74 more lines not kept]
```

**Agent calls Bash**

```bash
cd /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f336695d-b167-4848-83ba-9f4b1f83cd5d/tool-results/; sed -n 40,250p b0xol042w.txt
```

```
value: 0.309
    tolerance: 0.0309
  - quantity: fraction with only NS-Sup (19 of 94)
    value: 0.202
    tolerance: 0.0202
  depends_on:
  - methods-exclusions
  criterion: The fit of the four models of Methods, Modeling of MT neurons, on the units kept, each
    unit given the model with the best cross-validated likelihood. "Improves" means the best model
    has a suppressive component. Values are fractions of the units kept, so that they compare if
    the number of units differs from 94. Reproduced when all four are within tolerance; partially
    reproduced when the first is. O2 to O7 apply; the reading of O2 matters only if the
    reference is not the excitation-only model. The spread over random splits is reported.

- id: best-model-likelihood-gain
  statement: The best model improves cross-validated likelihood by 14.6% in neurons with both
    suppressive components, 11.9% in those with only DS-Sup and 15.8% in those with only NS-Sup.
  source: Results, Properties of suppressions in MT, paragraph 1
  quote: the best model has both DS-Sup and NS-Sup (33 of 94, LLx improvement ... 14.6 ... 3.2%) ...
    LLx improvement ... 11.9 ... 5.3%) or only has NS-Sup (19 of 94, LLx improvement ... 15.8 ... 9.1%)
[... 192 more lines not kept]
```

**Agent calls Bash**

```bash
cd /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f336695d-b167-4848-83ba-9f4b1f83cd5d/tool-results/; sed -n 250,520p b0xol042w.txt
```

```
criterion: Neurons whose best model has DS-Sup, one neuron kept per multisite electrode experiment
    (Methods, Data analyses, paragraph 3), direction difference between the theta_p of DS-Sup and of
    excitation folded to 0 to 180 degrees. Reproduced when the three fractions are within
    tolerance under one reading; partially reproduced when matching and opposite tuning are the two
    most common (each of the two outer 30-degree bins of the marginal histogram in Figure 5F holds more
    neurons than any of the four inner bins, as drawn there) and a fraction is outside. The group boundaries are not
    given. The readings are (a) 45 and 135 degrees, which the colors in Figure 5F follow; (b) the same with
    opponent cells also asked to overlap ("overlapping opponent suppression", legend), with the
    Overlap of Eq. 12 at or above the lowest drawn for that group, about 0.34. The Methods keep 5 of the
    21 multisite neurons, one per experiment. Which one is kept, and whether it is picked before or
    after selecting neurons with DS-Sup, is not said; at least 1000 random choices are run and the median fractions
    used, with their range.

- id: fig5f-opponent-overlaps
  statement: Opponent DS-Sup typically coincides in space with excitation, unlike antagonistic and
    orthogonal DS-Sup, which tend to be offset from it.
  source: Figure 5F and 6C; Results, Diversity of MT selectivity reflected in DS-Sup, paragraph 4;
    Results, Selectivity and coding of complex optic flow, last paragraph
  quote: DS-Sup is typically colocalized with excitation for these cells ... opponent suppression
    tends to have high degree of overlap with excitation and thus little spatial offset
[... 252 more lines not kept]
```

**Agent calls Bash**

```bash
cd /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f336695d-b167-4848-83ba-9f4b1f83cd5d/tool-results/; sed -n 520,640p b0xol042w.txt; tail -40 b6vgg3c1s.txt | head -5
```

**Agent calls Bash**

```bash
sed -n 1,330p attempts/cui-2013-01.yaml
```

```
source: Figure 8C; Results, Selectivity and coding of complex optic flow, last paragraph
  quote: decoding performance using the ES model responses is significantly greater (i.e., less
    decoding error; Fig. 8C) compared with that using the MO model, whereas additional incorporation
    of NS-Sup does not further improve the performance
  depends_on:
  - fig8c-es-decodes-better
  criterion: A claim of absence. The simulation of fig8c-es-decodes-better, with the ES model with
    only DS-Sup against the ES model with both. The paper reports no test for this pair; the test
    is the one of the panel, a t test at p < 0.05 over the 20 repeats. Reproduced when the full
    model's error is not significantly lower for any of vx, vy and vz; not reproduced when it is
    for any. The size of the difference is given either way. The medians drawn in Figure 8C for vz
    are clearly lower for the full model (about 4.4 against 4.9), which the text does not discuss;
    the notes say so. The reading of the error is the one adopted in fig8c-es-decodes-better.

- id: fig8d-gain-depends-on-type
  statement: The decoding gain of the ES model is significant when only cells with antagonistic or
    only cells with orthogonal suppression are used, and absent for cells with opponent suppression.
  source: Figure 8D and legend; Results, Selectivity and coding of complex optic flow, last paragraph
  quote: Significant improvements of reconstruction are observed for cells with antagonistic
    suppression and orthogonal suppression but not for cells with opponent suppression
[... 38 more lines not kept]
```

```
schema_version: 3
id: cui-2013-01
datasets:
- archive: crcns
  id: mt-1
  version: unversioned
  doi: 10.6080/K0X63JTX
  relation: primary
paper: doi:10.1523/jneurosci.0203-13.2013
date: 2026-12-22
entry: cui-2013
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 310 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 330,900p attempts/cui-2013-01.yaml | grep -v "^  - The penalty strengths"
```

```
output: claim:fig5f-opponent-overlaps
  notes: Median overlap 0.44 for opponent, 0.25 for antagonistic and 0.30 for orthogonal units; Mann-Whitney
    p = 0.026 against the other two pooled. The order holds on the other four splits and under the other
    readings of the fit.
  deviations:
  - Group boundaries at 45 and 135 degrees. Assumed from the colours of Figure 5F.
    common to all units (300, 300, 30), and smoothness is chosen from 10, 100 and 1000 on a reserved 20%
    of the fitting data (Methods, Modeling of MT neurons, gives the form of the penalties). Assumed, as
    the paper says only that the first two are the same for all cells; fit_readings.ipynb shows other
    strengths and sparseness chosen per unit. The strengths were raised during development, and the zero
    ends of the kernel added, because many kernels first peaked at the first or last lag; the earlier
    settings are not run in the notebooks.
  - The kernel has 40 lags of 25 ms from 0 ms, as the Methods state (Modeling of MT neurons, Eq. 5), with
    its curvature penalty taking it as zero outside this range. Ten speed tents are equally spaced in
    log(1 + speed), the scale of LogSpeedTune.m in the data set. Both are assumptions.
  - 68 distinct responses of monkey M1, less those for which the null model wins, in place of 94 units
    of two monkeys.
  assumed: true
- claim: fig6a-antagonistic-with-nssup
  outcome: not_reproduced
[... 346 more lines not kept]
```

**Agent calls Bash**

```bash
cat paper/mt-1.data-description.txt; mkdir -p $TMPDIR/scr; cat > $TMPDIR/rd.py <<'E'
import fsspec,zipfile,io
B="https://crcnsarchive.s3-us-west-2.amazonaws.com/mt-1/"
for n in ("crcns-mt1-data.zip","crcns-mt1-MatLab-scripts.zip"):
    z=zipfile.ZipFile(fsspec.open(B+n,block_size=2**20).open())
    for i in z.infolist():
        if not i.filename.endswith('.mat') : print(n,i.filename,i.file_size)
    for i in z.infolist():
        if i.filename.endswith(('.m','.txt','README','.md')) or 'eadme' in i.filename.lower():
            if i.file_size<20000: print("=====",i.filename); print(z.read(i).decode('latin1'))
E
ls executed/cui-2013/.venv; executed/cui-2013/.venv/bin/python -I $TMPDIR/rd.py; ls questions | grep -c cui; nproc; free -g|head -2
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
date -u; grep -n -i -E "constrain|positive|negative|penalt|latency|spline|40 param|temporal kernel|amplitude|standard deviation|deg/s|°/s|refit|latenc|normaliz|tent|nonnegative|Poisson noise|threshold" paper/10.1523-jneurosci.0203-13.2013.txt | cut -c1-260 | head -120
```

**Agent calls Bash**

```bash
grep -n -E "Visual stimuli|Data analyses|Modeling of MT neurons|Measurement of the|Population decoding" paper/*2013.txt; awk '/Visual stimuli/{f=1} f' paper/10.1523-jneurosci.0203-13.2013.txt | head -330
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd entries/cui-2013; V=../../executed/cui-2013/.venv/bin/python; mkdir -p $TMPDIR/dev; cat > $TMPDIR/dev/dev1.py <<'E'
import sys,os,time,pickle; sys.path.insert(0,os.path.abspath('.'))
import mtflow as F, numpy as np
from concurrent.futures import ProcessPoolExecutor
T=os.environ['TMPDIR']
def sc(i):
    o=F.load_raw(i)
    if i in F.OFFSET_FRAMES: o["offset_ms"]=F.OFFSET_FRAMES[i]*o["dt"]
    base=o["opticflows"].copy(); r=[]
    for s in (0.3,1,3,10):
        o["opticflows"]=base.copy(); o["opticflows"][:,:2]*=s
        d=F.prepare(o); tr,te,res=F.split(d,F.seed_of(F.FIT_CLAIM)); f=F.Fitter(d,tr,res=res); m=f.excitation()
        r.append(F.llx(f,m,np.flatnonzero(te),max(f.y[tr].mean(),1e-6)))
    return i,base[:,0].std(),r
if __name__=="__main__":
    t=time.time()
    with ProcessPoolExecutor(4) as ex:
        R=list(ex.map(sc,F.UNITS))
    for i,s,r in R: print(i,round(s,2),np.round(r,3),(0.3,1,3,10)[int(np.argmax(r))])
    print(time.time()-t); pickle.dump(R,open(T+"/dev/scale.pkl","wb"))
    t=time.time()
    X=F.run_units({0:dict(k=0,free=True,eq4=("signed","rect"),tents="all")})
    pickle.dump(X,open(T+"/dev/fit0.pkl","wb")); print(time.time()-t)
E
$V $TMPDIR/dev/dev1.py; date -u
```

```
1 14.05 [0.008 0.007 0.01  0.015] 10
2 13.91 [0.054 0.015 0.029 0.028] 0.3
3 13.91 [0.012 0.012 0.012 0.017] 10
4 13.99 [-0.    -0.003 -0.002 -0.002] 0.3
5 13.61 [ 0.018  0.008 -0.007 -0.009] 0.3
6 14.2 [0.092 0.111 0.093 0.078] 1
7 14.25 [0.07  0.075 0.063 0.064] 1
8 14.21 [0.115 0.116 0.116 0.122] 10
9 14.21 [0.054 0.046 0.042 0.036] 0.3
10 14.17 [0.489 0.563 0.511 0.436] 1
11 3.5 [-0.004  0.01   0.004 -0.003] 1
12 3.45 [0.34  0.332 0.319 0.35 ] 10
13 3.48 [0.105 0.097 0.094 0.093] 0.3
14 3.49 [0.304 0.297 0.279 0.274] 0.3
15 3.46 [1.033 1.036 0.955 0.894] 1
16 0.7 [0.156 0.15  0.118 0.081] 0.3
17 0.7 [0.081 0.079 0.075 0.069] 0.3
18 0.7 [0.339 0.322 0.264 0.221] 0.3
19 0.71 [0.534 0.473 0.301 0.074] 0.3
20 0.71 [0.647 0.634 0.559 0.35 ] 0.3
[... 51 more lines not kept]
```

**Agent calls Bash**

```bash
V=../../executed/cui-2013/.venv/bin/python; cat > $TMPDIR/dev/dev2.py <<'E'
import sys,os,time; sys.path.insert(0,os.path.abspath('.'))
import mtflow as F, numpy as np
from concurrent.futures import ProcessPoolExecutor
VAR={"base":{}, "t0":dict(t=(0,0)), "-tx":dict(t=(-1,1)), "-ty":dict(t=(1,-1)), "-t":dict(t=(-1,-1)), "-ax":dict(a=(-1,1)), "-ay":dict(a=(1,-1)), "-a":dict(a=(-1,-1))}
U=[6,10,12,14,15,18,19,20,21,23,26,31,32,34,35,38,40,46,49,56]
def job(i):
    o=F.load_raw(i)
    if i in F.OFFSET_FRAMES: o["offset_ms"]=F.OFFSET_FRAMES[i]*o["dt"]
    b,ac=o["opticflows"].copy(),o["aperturecenter"].copy(); r=[]
    for v in VAR.values():
        o["opticflows"]=b.copy(); o["opticflows"][:,:2]*=np.array(v.get("t",(1,1)),float); o["aperturecenter"]=ac*np.array(v.get("a",(1,1)))
        d=F.prepare(o); tr,te,res=F.split(d,F.seed_of(F.FIT_CLAIM)); f=F.Fitter(d,tr,res=res,maxit=3); m=f.excitation()
        r.append(F.llx(f,m,np.flatnonzero(te),max(f.y[tr].mean(),1e-6)))
    return i,b[:,0].std(),r
if __name__=="__main__":
    t=time.time()
    print("unit sd",list(VAR))
    with ProcessPoolExecutor(4) as ex:
        for i,s,r in ex.map(job,U): print(i,round(s,1),np.round(r,3),list(VAR)[int(np.argmax(r))],flush=True)
    print(time.time()-t)
E
$V $TMPDIR/dev/dev2.py; date -u
```

**Agent calls Bash**

```bash
V=../../executed/cui-2013/.venv/bin/python; cat > $TMPDIR/dev/d3.py <<'E'
import sys,os,pickle; sys.path.insert(0,os.path.abspath('.'))
import mtflow as F, mtsim as S, mtclaims as C, numpy as np
X=pickle.load(open(os.environ['TMPDIR']+"/dev/fit0.pkl","rb"))
P=S.Pop(X[0])
print(P.both.sum(), C.delayed(P,True))
def lat_abs(k):
    i0=int(np.argmax(np.abs(k))); return S.latency(k*np.sign(k[i0])), np.sign(k[i0])
L=[]
for i in np.flatnonzero(P.both):
    c=P.comps(i); row=[P.cells[i]]
    for x in c:
        l,s=lat_abs(x.k); sp=np.sign(x.c[np.argmax(np.abs(x.c))]); row+= [round(S.latency(x.k)),round(l),int(s*sp),round(float(x.k.min()),2),round(float(x.k.sum()*x.c.mean()),1),round(x.b,2)]
    print(row); L.append(row)
A=np.array(L)
for n,o in (("pos",1),("abs",2)):
    e,d,s=A[:,o],A[:,o+6],A[:,o+12]
    print(n,np.median(d-e),np.median(s-e),(d-e).mean(),(s-e).mean(),C.wil(e,d),C.wil(d,s))
ok=(A[:,3]>0)&(A[:,9]>0)&(A[:,15]>0)
e,d,s=A[ok,2],A[ok,8],A[ok,14]; print("suppr main lobes",ok.sum(),np.median(d-e),np.median(s-e),C.wil(e,d),C.wil(d,s))
G=P.groups(); b=np.array([P.comps(int(i),True)[1].b for i in G[:,0]]); print(np.c_[P.cells[G[:,0].astype(int)],G[:,1].round(),b.round(2)].tolist())
E
$V $TMPDIR/dev/d3.py
```

```
unit sd ['base', 't0', '-tx', '-ty', '-t', '-ax', '-ay', '-a']
6 14.2 [0.111 0.014 0.099 0.08  0.099 0.113 0.095 0.099] -ax
10 14.2 [0.563 0.029 0.408 0.494 0.413 0.471 0.545 0.413] base
12 3.5 [0.332 0.344 0.32  0.361 0.318 0.323 0.316 0.318] -ty
14 3.5 [0.296 0.29  0.298 0.271 0.273 0.275 0.273 0.273] -tx
15 3.5 [1.035 1.    0.996 0.902 0.89  0.895 0.912 0.89 ] base
18 0.7 [0.321 0.334 0.309 0.306 0.301 0.234 0.221 0.301] t0
19 0.7 [0.474 0.543 0.48  0.464 0.467 0.266 0.272 0.467] t0
20 0.7 [0.638 0.648 0.616 0.628 0.614 0.495 0.514 0.614] t0
21 0.7 [0.475 0.486 0.458 0.473 0.459 0.379 0.365 0.459] t0
23 0.7 [0.636 0.673 0.647 0.6   0.609 0.508 0.516 0.609] t0
26 7.0 [0.759 0.638 0.509 0.644 0.514 0.614 0.569 0.514] base
31 5.0 [0.101 0.094 0.062 0.103 0.051 0.064 0.064 0.051] -ty
32 5.0 [0.297 0.21  0.144 0.301 0.151 0.201 0.217 0.151] -ty
34 5.0 [0.475 0.277 0.465 0.468 0.429 0.49  0.41  0.429] -ax
35 5.0 [0.247 0.235 0.09  0.253 0.09  0.099 0.184 0.09 ] -ty
38 5.0 [0.621 0.506 0.59  0.615 0.594 0.596 0.611 0.594] base
40 5.0 [0.465 0.291 0.069 0.455 0.079 0.106 0.088 0.079] base
46 5.0 [0.422 0.021 0.397 0.407 0.395 0.406 0.39  0.395] base
49 8.0 [0.262 0.045 0.233 0.244 0.252 0.239 0.273 0.252] -ay
[... 3 more lines not kept]
```

```
whole kernel: median latency E, DS, NS = [ 98.   104.   174.75] ms; relative to E, median [11.25 48.75], mean [ 31.28 160.23] ms;
   E against DS p = 0.16 (t 0.45), DS against NS p = 0.0088 (t 0.0097); not_reproduced; n = 27
peak within 0 to 300 ms: median latency E, DS, NS = [ 94.5 103.5 114. ] ms; relative to E, median [11.25 11.75], mean [ 9.81 16.79] ms;
   E against DS p = 0.14 (t 0.43), DS against NS p = 0.87 (t 0.72); not_reproduced; n = 27
27 ('not_reproduced', array([1.12500000e+01, 4.87500000e+01, 1.62352890e-01, 8.82346555e-03]))
[np.int64(1), 147, 147, 1, -0.88, 1.3, 0.71, 760, 760, 1, -0.71, 1.0, 0.95, 947, 836, -1, -1.0, 0.7, 0.0]
[np.int64(3), 89, 89, 1, -0.55, 2.3, 0.25, 136, 136, 1, -0.63, 0.7, 0.65, 104, 104, 1, -0.86, 1.1, 0.0]
[np.int64(10), 128, 128, 1, -0.17, 3.2, 4.12, 339, 339, 1, -0.33, 3.6, 0.77, 90, 834, -1, -1.0, 0.2, 0.0]
[np.int64(11), 736, 736, 1, -0.95, 2.5, 1.65, 136, 136, 1, -1.0, 2.5, 8.0, 156, 156, 1, -0.67, 0.9, 0.0]
[np.int64(15), 83, 83, 1, -0.27, 3.6, 0.72, 119, 119, 1, -0.65, 2.7, 0.17, 333, 895, -1, -1.0, -0.3, 0.0]
[np.int64(18), 90, 90, 1, -0.29, 1.5, 1.15, 101, 101, 1, -0.44, 1.4, 0.07, 203, 203, 1, -0.96, 0.2, 0.0]
[np.int64(19), 110, 110, 1, -0.2, 0.9, 1.86, 122, 122, 1, -0.26, 1.0, 1.39, 120, 120, 1, -0.39, -0.1, 0.0]
[np.int64(20), 100, 100, 1, -0.13, 2.3, 1.29, 94, 94, 1, -0.22, 3.1, 0.27, 68, 68, 1, -0.58, 0.2, 0.0]
[np.int64(21), 77, 77, 1, -0.25, 1.8, 0.92, 92, 92, 1, -0.28, 2.6, 0.11, 918, 228, -1, -1.0, 1.1, 0.0]
[np.int64(23), 94, 94, 1, -0.25, 1.2, 1.2, 104, 104, 1, -0.34, -0.0, 0.78, 352, 581, -1, -1.0, 3.0, 0.0]
[np.int64(24), 93, 93, 1, -0.19, 1.5, 1.13, 104, 104, 1, -0.28, 1.0, 1.33, 73, 73, 1, -0.4, -0.2, 0.0]
[np.int64(29), 88, 88, 1, -0.36, 2.7, 0.1, 97, 97, 1, -0.29, 1.5, 0.48, 826, 826, 1, -0.46, 1.9, 0.0]
[np.int64(32), 98, 98, 1, -0.47, 2.5, 0.44, 104, 104, 1, -0.33, 1.8, 1.19, 138, 138, 1, -0.56, 1.9, 0.0]
[np.int64(34), 59, 59, 1, -0.3, 2.1, 1.02, 88, 88, 1, -0.49, 3.7, 1.48, 114, 114, 1, -0.46, 1
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
V=../../executed/cui-2013/.venv/bin/python; cat > $TMPDIR/dev/d4.py <<'E'
import sys,os,time; sys.path.insert(0,os.path.abspath('.'))
import mtflow as F, numpy as np
from concurrent.futures import ProcessPoolExecutor
# flow centre c*aperture centre: c=1 as GetVelField, 0 the receptive field centre
VAR=[("ap",1,1),("ap t0",1,0),("rf",0,1),("rf t0",0,0),("half",.5,1)]
def job(i):
    o=F.load_raw(i)
    if i in F.OFFSET_FRAMES: o["offset_ms"]=F.OFFSET_FRAMES[i]*o["dt"]
    b=o["opticflows"].copy(); ac=o["aperturecenter"]; r=[]
    for n,c,s in VAR:
        of=b.copy(); e=1-c
        # v = t + G(x - c a) = (t + (1-c) G a) + G(x-a)
        x,y=ac[:,0]*e,ac[:,1]*e
        of[:,0]=s*b[:,0]+b[:,2]*x-b[:,3]*y+b[:,4]*x+b[:,5]*y
        of[:,1]=s*b[:,1]+b[:,2]*y+b[:,3]*x-b[:,4]*y+b[:,5]*x
        o["opticflows"]=of
        d=F.prepare(o); tr,te,res=F.split(d,F.seed_of(F.FIT_CLAIM)); f=F.Fitter(d,tr,res=res,maxit=2); m=f.excitation()
        r.append(F.llx(f,m,np.flatnonzero(te),max(f.y[tr].mean(),1e-6)))
    return i,b[:,0].std(),r
if __name__=="__main__":
    t=time.time(); print([v[0] for v in VAR])
    with ProcessPoolExecutor(4) as ex:
        for i,s,r in ex.map(job,[10,14,15,16,18,19,20,21,23,24,26,32,40,46,49,56]): print(i,round(s,1),np.round(r,3),VAR[int(np.argmax(r))][0],flush=True)
    print(time.time()-t)
E
$V $TMPDIR/dev/d4.py; date -u
```

```
['ap', 'ap t0', 'rf', 'rf t0', 'half']
10 14.2 [0.567 0.028 0.45  0.156 0.525] ap
14 3.5 [0.291 0.291 0.253 0.3   0.253] rf t0
15 3.5 [1.032 0.995 0.978 1.04  0.934] rf t0
16 0.7 [0.15  0.154 0.15  0.155 0.146] rf t0
18 0.7 [0.32  0.331 0.348 0.357 0.331] rf t0
19 0.7 [0.474 0.537 0.358 0.403 0.404] ap t0
20 0.7 [0.642 0.652 0.715 0.726 0.718] rf t0
21 0.7 [0.473 0.482 0.35  0.351 0.433] ap t0
23 0.7 [0.634 0.667 0.776 0.787 0.803] half
24 0.7 [0.137 0.136 0.129 0.138 0.124] rf t0
26 7.0 [0.758 0.632 0.465 0.555 0.624] ap
32 5.0 [0.297 0.212 0.181 0.185 0.266] ap
40 5.0 [0.465 0.27  0.074 0.226 0.4  ] ap
46 5.0 [0.42  0.022 0.29  0.045 0.349] ap
49 8.0 [0.262 0.045 0.153 0.056 0.205] ap
56 8.0 [0.216 0.166 0.108 0.152 0.16 ] ap
47.69888925552368
Tue Dec 22 19:15:37 UTC 2026
```

**Agent calls Bash**

```bash
V=../../executed/cui-2013/.venv/bin/python; cat > $TMPDIR/dev/d5.py <<'E'
import sys,os,time; sys.path.insert(0,os.path.abspath('.'))
import mtflow as F, numpy as np
from concurrent.futures import ProcessPoolExecutor
def job(i):
    d=F.unit_data(i,False); O=d["flow"]; y=d["y"].astype(float); n=len(y); m=2**int(np.ceil(np.log2(n)))*2
    Z=(O-O.mean(0))/O.std(0); q=(y-y.mean())/y.std()
    Fy=np.fft.rfft(q,m)
    C=np.stack([np.fft.irfft(Fy*np.conj(np.fft.rfft(Z[:,k],m)),m)/n for k in range(6)],1) # lag>=0: response after stimulus
    noise=np.r_[C[2000:12000],C[-12000:-2000]].std(0)
    near=C[0:13]; far=np.r_[C[-2000:],C[:2000]]
    j=np.abs(far).argmax(0); lag=np.where(j<2000,j-2000,j-2000)*25
    A=np.corrcoef(O.T).round(2)
    return i,O.std(0).round(2),(np.abs(near).max(0)/noise).round(1),(np.abs(far).max(0)/noise).round(1),lag
if __name__=="__main__":
    t=time.time(); print("unit | sd of 6 components | peak |r| / noise at 0-300 ms | same in +-50 s | lag of that (ms)")
    with ProcessPoolExecutor(4) as ex:
        for r in ex.map(job,F.UNITS): print(r[0],r[1],r[2],r[3],r[4],flush=True)
    print(time.time()-t)
E
$V $TMPDIR/dev/d5.py; date -u
```

```
unit | sd of 6 components | peak |r| / noise at 0-300 ms | same in +-50 s | lag of that (ms)
1 [14.03 14.18  1.    1.    1.    1.  ] [16.7 16.8  4.9  3.1  1.2  1.9] [16.7 16.8  4.9  4.8  4.6  5.8] [   100     75    150 -22900  35700  24500]
2 [13.9  14.33  1.    1.    1.    1.  ] [3.7 5.  8.5 2.  5.5 4.2] [3.7 5.2 8.5 4.4 5.5 4.2] [   175    350    150 -19875    150    200]
3 [13.9  14.33  1.    1.    1.    1.  ] [11.6  4.1  0.6  0.7  0.9  0.7] [11.6  4.1  3.4  3.5  3.4  3.7] [   150    150 -25025  38175  47425  35950]
4 [13.98 14.25  1.    1.    1.    1.  ] [10.   5.1  0.6  2.1  0.5  1.9] [10.   5.1  4.   3.8  3.6  3.7] [    25     25  36775  32300 -31075 -49650]
5 [13.59 14.61  1.    1.    1.    1.  ] [2.2 2.7 1.4 1.5 2.8 2. ] [4.2 4.1 4.4 3.8 3.6 4.4] [ -7125 -16625  11700    450  28600 -11225]
6 [14.18 14.03  1.    1.    1.    1.  ] [ 7.6 19.9  0.7  1.6  1.2  2. ] [ 7.6 19.9  3.6  4.3  4.2  3.3] [   100     50  18975 -13075 -20425 -45600]
7 [14.23 13.98  1.    1.    1.    1.  ] [3.9 2.6 2.8 2.1 1.5 2.1] [4.  3.2 3.9 2.7 3.7 3. ] [ 40300 -41550  12400 -33625  33125 -49400]
8 [14.19 14.02  1.    1.    1.    1.  ] [2.1 2.6 2.2 1.4 1.2 1.6] [3.8 3.4 3.2 3.4 3.7 3.9] [ 31500 -39450  42300   -250   4775  36775]
9 [14.19 14.02  1.    1.    1.    1.  ] [5.3 1.1 3.1 1.3 2.8 0.4] [5.3 3.6 3.9 4.1 3.  3.8] [    75  13275   8000  -3025 -25175  36100]
10 [14.16 14.05  0.99  0.99  0.98  0.98] [23.8  8.3  4.4  4.7  2.   2.4] [23.8  8.3  4.4  4.7  4.5  4. ] [   125     50    150    150 -37750  -9500]
11 [3.49 3.57 1.   1.   1.   1.  ] [2.1 4.2 1.5 1.6 5.7 3. ] [3.5 4.2 4.2 4.1 5.7 3.9] [ 26275    125    725   2225     75 -13725]
12 [3.45 3.61 1.   1.   1.   1.  ] [2.9 1.4 2.3 0.7 3.2 1.1] [4.6 3.1 3.7 3.6 3.3 3.1] [ 28850  -1050 -42300  19975  49475 -46600]
13 [3.48 3.58 1.   1.   1.   1.  ] [4.9 5.8 1.  2.1 1.  0.3] [4.9 5.8 3.1 3.6 3.7 3.4] [    75      0  33075 -22650   3275   7075]
14 [3.49 3.57 1.   1.   1.   1.  ] [1.8 2.6 1.  1.4 1.4 0.9] [3.9 4.7 3.1 3.6 4.7 3.2] [-4770
[... 56 more lines not kept]
```

**Agent calls Bash**

```bash
cd ../..; grep -n "def \|stamp\|timeout\|fresh" tools/entry.py | head -90; cat executed/cui-2013/.clean-run.json executed/cui-2013/result.json; cat entries/cui-2013/entry.yaml; sed -n 745,768p paper/*2013.txt; sed -n 830,850p paper/*2013.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
f=$(grep -l "verifications:" attempts/*.yaml | tail -1); echo $f; grep -n -A45 "^verifications:" $f | head -90; ls schemas; grep -n -A60 '"verifications"' schemas/attempt*.json | head -150; cat questions/README.md
```

```
attempts/zynudheen-2026-01.yaml
375:verifications:
376-- date: '2026-12-12'
377-  kind: agent
378-  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
379-  reviewed: The first executed notebook with the conclusion cells and the summary removed, the helper
380-    module and the claims file, with the paper's full text. The verifier tested the Friedman, Tukey-Kramer
381-    on ranks, contrast, categorise and band_counts helpers on synthetic data and the kernel's actual
382-    standard deviation. It had no attempt record and took the claims from the claims file. Its report is
383-    transcripts/zynudheen-2026/verifier-1-report.md.
384-  results:
385-  - claim: methods-units-bees
386-    agrees: true
387-    outcome: reproduced
388-    reason: Cell 16 gives 140 units flagged included_in_analysis in the 43 Table S2 bees. Over all 45
389-      bees it is 146 units, also within 140 +- 14 and 43 +- 4.3.
390-    response: No change.
391-  - claim: supp-table-s2-depth
392-    agrees: true
393-    outcome: reproduced
[... 104 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/cui-2013; python3 - <<'E'
import re
p='mtflow.py'; s=open(p).read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
R('''- Alternation: at most MAXIT rounds, stopped when a round gains under TOL nats: standard choice.
''','''- Alternation: at most MAXIT rounds, stopped when a round gains under TOL nats: standard choice;
  fit_checks.ipynb repeats the fit with 30 rounds.
- Signs: only the spatial weights are constrained (paper, Modeling of MT neurons, "rectified spatial
  weighting functions"). Kernels and speed tunings are free in sign, so a component with weights <= 0 can
  raise the rate at some lags; mtsim.main_sign says which do. pos_speed=True bounds the speed tunings at
  zero, a variant.
''')
R('''smooth_grid=SMOOTH, res=None, maxit=MAXIT):
        self.d, self.L, self.pen, self.maxit = d, L, pen, maxit''','''smooth_grid=SMOOTH, res=None, maxit=MAXIT, pos_speed=False):
        self.d, self.L, self.pen, self.maxit, self.pos_speed = d, L, pen, maxit, pos_speed''')
R('def _linear(self, m, Xs, get, CP, lam):','def _linear(self, m, Xs, get, CP, lam, sign=0):')
R('w, m["b0"], _ = fit_glm(X, self.y[self.tr], w0, m["b0"], P)','w, m["b0"], _ = fit_glm(X, self.y[self.tr], w0, m["b0"], P, sign=np.full(len(w0), sign))')
R('lambda c: c.c, CURV_SPEED, self.pen["speed"]) or []:','lambda c: c.c, CURV_SPEED, self.pen["speed"], int(self.pos_speed)) or []:')
a=s.index('def flow_correlations'); b=s.index('def fit_unit')
s=s[:a]+'''def flow_correlations(F, m, test, nshift=200):
    """Correlation of the six flow components with the measured response and the MO, ES, EN prediction, for
    three lags (claims, fig7a-flow-correlations), on the cross-validation bins ('test') and on all bins that
    pass the fixation rule ('all'). For the measured response on all bins, also two p-values per component:
    'pearson' takes the bins as independent, 'shift' compares |r| with that of the response shifted in a
    circle by nshift equally spaced times of at least 20 s, which keeps the slow structure of both."""
    O = F.d["flow"]
    kE = m["ESN"]["comps"][0].k
    lag = int(np.argmax(np.abs(kE)))
    sig = dict(peak=np.concatenate([np.zeros((lag, 6)), O[:len(O) - lag]]),
               kernel=tfilt(O.astype(np.float32), kE), zero=O)
    R = [F.y] + [F.rate(m[k]) for k in ("E", "ESN", "ES", "EN")]
    out = {}
    unit = lambda v: (v - v.mean(0)) / (np.linalg.norm(v - v.mean(0), axis=0) + 1e-12)
    for data, rows in (("test", test), ("all", np.flatnonzero(F.d["keep"]))):
        r = np.stack([unit(x[rows]) for x in R])
        for nme, S in sig.items():
            Z = unit(S[rows])
            out[data, nme] = r @ Z
            if data == "all":
                c = out[data, nme][0]
                t = c * np.sqrt((len(rows) - 2) / (1 - c**2))
                sh = np.linspace(800, len(O) - 800, nshift).astype(int)
                n0 = np.abs(np.stack([unit(np.roll(F.y, h)[rows]) @ Z for h in sh]))
                out["p", nme] = dict(pearson=2 * norm.sf(np.abs(t)), shift=(1 + (n0 >= np.abs(c)).sum(0)) / (1 + nshift))
    return out


'''+s[b:]
R('import scipy.io as sio\n','import scipy.io as sio\nfrom scipy.stats import norm\n')
R('def fit_unit(d, seed, L=NLAG, sparse_grid=None, free=False, eq4=(), tents=False, pen=PEN):','def fit_unit(d, seed, L=NLAG, sparse_grid=None, free=False, eq4=(), tents=False, pen=PEN, maxit=MAXIT, pos_speed=False):')
R('F = Fitter(d, tr, L, pen, sparse_grid, res=res)','F = Fitter(d, tr, L, pen, sparse_grid, res=res, maxit=maxit, pos_speed=pos_speed)')
open(p,'w').write(s)

p='mtsim.py'; s=open(p).read()
a=s.index('def latency(k):'); b=s.index('def centre(w)')
s=s[:a]+'''def latency(k, lobe="largest"):
    """Peak of a cubic spline through five points around the kernel's peak, ms (paper, Measurement of the
    properties of suppressive components, last paragraph). Lag 0 is the bin of the response itself. The sign of a
    kernel is not constrained in the fit: the peak is that of the lobe with the largest absolute value, or, with
    lobe='positive', the largest positive value, which is a smaller lobe when the main one is negative."""
    k = k * np.sign(k[np.abs(k).argmax()]) if lobe == "largest" else k
    i = int(np.clip(np.argmax(k), 2, len(k) - 3))
    x = np.arange(i - 2, i + 3)
    f = np.linspace(i - 2, i + 2, 401)
    return float(f[np.argmax(CubicSpline(x, k[i - 2:i + 3])(f))] * 25)


def main_sign(c):
    """1 when the main lobe of the component's kernel, times its speed tuning at its largest value, has the sign
    the component is named for (excitation raises the rate, suppression lowers it), -1 when it is reversed."""
    return int(np.sign(c.k[np.abs(c.k).argmax()]) * np.sign(c.c[np.abs(c.c).argmax()]))


'''+s[b:]
R('keys=("E", "ES", "ESN")):\n    """Generating signals of the 100','keys=("E", "ES", "ESN"), flip=False):\n    """Generating signals of the 100')
R('''    (vx, vy)/5 rad/s, and motion in depth scales it by -vz/5 per s about its centre."""''','''    (vx, vy)/5 rad/s, and motion in depth scales it by -vz/5 per s about its centre. flip: the grid is read with
    its vertical axis reversed, as GetVelField.m does after building the field, where an expansion of the image is
    the first shear of the flow components."""''')
R('ge = gradients(e, 0 * e, 0 * e, 0 * e)','ge = gradients(0 * e, 0 * e, e, 0 * e) if flip else gradients(e, 0 * e, 0 * e, 0 * e)')
R('gain="sum", keys=("E", "ES", "ESN")):\n    """Generating signals of all copies','gain="sum", keys=("E", "ES", "ESN"), flip=False):\n    """Generating signals of all copies')
R('offset, gain, keys) for i in','offset, gain, keys, flip) for i in')
R('G2=None, V2=None, nrep=10):','G2=None, V2=None, nrep=10, win=1.0):')
R("tests on the training motions with Poisson counts in 1 s, nrep per motion;","tests on the training motions with Poisson counts in `win` s, nrep per motion (or, with G2, tests on other\n    motions with noise);")
R('rng.poisson(np.tile(X, (nrep, 1)))','rng.poisson(win * np.tile(X, (nrep, 1)))')
R('rng.poisson(np.tile(X2, (nrep, 1)))','rng.poisson(win * np.tile(X2, (nrep, 1)))')
R('''                      distance(c[2].w, e) if self.best[i] == 3 else np.nan])''','''                      distance(c[2].w, e) if self.best[i] == 3 else np.nan, min(c[0].b, c[1].b)])''')
R('has NS-Sup, distances."""','has NS-Sup, distances of\n        DS-Sup and NS-Sup, and the smaller tuning parameter b of excitation and DS-Sup (near 0, theta_p says little)."""')
R('''    def latencies(self):
        return np.array([[latency(c.k) for c in self.comps(i)] for i in np.flatnonzero(self.both)])
''','''    def latencies(self, lobe="largest", last=None):
        """Latency of E, DS-Sup and NS-Sup, units with both; `last` cuts the kernel after that lag."""
        return np.array([[latency(c.k[:last], lobe) for c in self.comps(i)] for i in np.flatnonzero(self.both)])

    def signs(self):
        return np.array([[main_sign(c) for c in self.comps(i)] for i in np.flatnonzero(self.both)])
''')
open(p,'w').write(s)

p='mtclaims.py'; s=open(p).read()
a=s.index('def delayed('); b=s.index('def spatial(P, which')
s=s[:a]+'''def delayed(P, show=False, all_readings=False):
    """Main reading: the lobe of largest absolute value of each kernel, whatever its sign. The others: the largest
    positive value; the same within 300 ms; and the main reading in the units whose three main lobes have the sign
    of their component."""
    v, t = np.array([12.6, 25.5]), np.array([4.0, 6.9])
    ok = (P.signs() > 0).all(1)
    T = {"largest lobe": P.latencies(), "largest positive value": P.latencies("positive"), "positive, within 300 ms": P.latencies("positive", 13),
         "largest lobe, signs as named": P.latencies()[ok]}
    out = {}
    for nme, L in T.items():
        d = L[:, 1:] - L[:, :1]
        pw = [wil(L[:, 0], L[:, 1]), wil(L[:, 1], L[:, 2])]
        pt = [tpair(L[:, 0], L[:, 1]), tpair(L[:, 1], L[:, 2])]
        order = np.median(d[:, 0]) > 0 and np.median(L[:, 2] - L[:, 1]) > 0
        val = within(d.mean(0), v, t) or within(np.median(d, 0), v, t)
        test = order and max(pw) < 0.05
        o = REP if test and val else PART if test else NOT
        out[nme] = (o, np.r_[np.median(d, 0), pw])  # the two lags, then the two p values
        if show:
            print(f"{nme}: n = {len(L)}; median latency E, DS, NS = {f2(np.median(L, 0))} ms; after E, median {f2(np.median(d, 0))}, mean {f2(d.mean(0))} ms;")
            print(f"   E against DS p = {pw[0]:.2g} (t {pt[0]:.2g}), DS against NS p = {pw[1]:.2g} (t {pt[1]:.2g}); {o}")
    return out if all_readings else out["largest lobe"]


def component_table(P):
    """Per unit with both components: b, kernel range, net effect and main-lobe sign of each component, and latencies."""
    import pandas as pd
    rows = []
    for i in np.flatnonzero(P.both):
        q = dict(unit=P.cells[i])
        for n, c in zip(("E", "DS", "NS"), P.comps(i)):
            q.update({f"{n} b": c.b, f"{n} kmin": c.k.min(), f"{n} kmax": c.k.max(), f"{n} ksum": c.k.sum(), f"{n} sign": S.main_sign(c),
                      f"{n} lat": S.latency(c.k), f"{n} lat+": S.latency(c.k, "positive")})
        q.pop("NS b")
        rows.append(q)
    return pd.DataFrame(rows)


'''+s[b:]
# group counts with b
R('''        print("direction difference in 30-degree bins:", h, "; both outer bins above every inner bin:", bool(outer))
''','''        print("direction difference in 30-degree bins:", h, "; both outer bins above every inner bin:", bool(outer))
        for lim in (0.1, 0.3, 0.5):
            u = G[:, 6] >= lim
            print(f"   units whose two tunings both have b >= {lim}: {u.sum()}, groups {np.bincount(g[u], minlength=3)}, fractions {f2(np.bincount(g[u], minlength=3) / u.sum())}, bins {np.histogram(G[u, 1], np.arange(0, 181, 30))[0]}")
''')
a=s.index('def flow_errors('); b=s.index('def simulate(P')
s=s[:a]+'''def flow_errors(P, show=False):
    out, I = None, np.flatnonzero(P.both)
    for data in ("test", "all"):
        for lag in ("peak", "kernel", "zero"):
            F = np.stack([P.R[i]["flow"][data, lag] for i in I])
            e = np.abs(F[:, 1:3] - F[:, :1])
            p = np.array([wil(e[:, 0, c], e[:, 1, c]) for c in range(6)])
            w = (p < 0.05) & (np.median(e[:, 0] - e[:, 1], 0) > 0)
            n = int(w.sum())
            o = REP if n == 6 else PART if n >= 3 else NOT
            out = (o, np.array([n])) if out is None else (out[0], np.r_[out[1], n])
            if show:
                print(f"{'held-out segments' if data == 'test' else 'all data'}, lag '{lag}': median error MO {f2(np.median(e[:, 0], 0))}, ES {f2(np.median(e[:, 1], 0))}, p {f2(p)}; ES better at p < 0.05 in {n} of 6; {o}")
    if show:
        for lag in ("peak", "kernel", "zero"):
            for k in ("pearson", "shift"):
                p = np.stack([P.R[i]["flow"]["p", lag][k] for i in I])
                print(f"measured correlation at p < 0.05 on all data, lag '{lag}', p from {'independent bins' if k == 'pearson' else 'circular shifts  '}: units per component {(p < 0.05).sum(0)}; with any of the four nontranslational ones {(p[:, 2:] < 0.05).any(1).sum()} of {len(I)}, with Bonferroni over the four {(p[:, 2:] < 0.0125).any(1).sum()}")
    return out


'''+s[b:]
R('''    D = dict(V=V, V2=V2, G={}, k=k)
''','''    D = dict(V=V, V2=V2, G={}, k=k)
    if many:
        D["G"]["sum", "flip"] = S.population_clones(P, V, 0.0, "sum", flip=True)
''')
R('''    kw = dict(G2=D["G"][gain, "test"], V2=D["V2"]) if reading == "heldout" else {}
    return''','''    kw = dict(G2=D["G"][gain, "test"], V2=D["V2"]) if reading in ("heldout", "noiseheld") else {}
    if reading == "flip":
        return S.decode(D["G"]["sum", "flip"], D["V"], rng, "noise", units, share=share)
    if reading in ("noiseheld", "win0.25", "win4", "nrep3", "nrep30"):
        kw.update({"win0.25": dict(win=0.25), "win4": dict(win=4.0), "nrep3": dict(nrep=3), "nrep30": dict(nrep=30)}.get(reading, {}))
        reading = "noise"
    return''')
R('''("peak", "heldout"), ("sum", "many"))''','''("peak", "heldout"), ("sum", "many"),
        ("sum", "noiseheld"), ("peak", "noiseheld"), ("sum", "win0.25"), ("sum", "win4"), ("sum", "nrep3"), ("sum", "nrep30"), ("sum", "flip"))''')
R('''         "many": "variant: fitted on 1000 motions, held-out test"}''','''         "many": "variant: fitted on 1000 motions, held-out test", "noiseheld": "variant: Poisson noise, tested on held-out motions with noise",
         "win0.25": "variant of (b): counts in 0.25 s", "win4": "variant of (b): counts in 4 s", "nrep3": "variant of (b): 3 repeats per motion",
         "nrep30": "variant of (b): 30 repeats per motion", "flip": "variant of (b): vertical axis reversed as in GetVelField.m"}''')
R('if r == "many" and "Vm" not in D or','if r in ("many", "flip") and "Vm" not in D or')
R('if r == "many" and "Vm" not in D:','if r in ("many", "flip") and "Vm" not in D:',2)
R('''    out["null"] = P.cells[P.null].tolist()''','''    out["cv alternated"] = circular_variance(P, read=("alternated", 12))
    out["latency"] = delayed(P, all_readings=True)
    out["null"] = P.cells[P.null].tolist()''')
R('''"""Outcomes and values of all claims for one split: a = (fits, k). Used for the four extra seeds."""''','''"""Outcomes and values of all claims for one split: a = (fits, k). Used for the four extra seeds, and for
    the claim's own seed with some responses left out."""''')
open(p,'w').write(s)
E
cat > mtchecks.py <<'E'
"""Checks of the fit for fit_checks.ipynb: the velocity field against the data set's own script, the scale of the
translation, and the recovery of known components. Nothing here decides an outcome."""
import mtflow as F  # before numpy: it limits each worker to one thread

import numpy as np

import mtsim as S


def script_field(flow, ap, diam, flip=True):
    """GetVelField.m of the data set, line for line, on the grid of DemoScript.m (30 x 30 deg at 2 deg): vx, vy, each
    T x 15 (rows, y) x 15 (columns, x). Its last block flips the rows of both maps and leaves vy as it is."""
    ax = np.arange(-7, 8) * 2.0
    xi0, yi0 = np.meshgrid(ax, ax)
    o = [flow[:, k, None, None] for k in range(6)]
    xi, yi = xi0[None] - ap[:, 0, None, None], yi0[None] - ap[:, 1, None, None]
    mask = xi**2 + yi**2 <= (diam / 2)**2
    vx = (o[0] + xi * o[2] - yi * o[3] + xi * o[4] + yi * o[5]) * mask
    vy = (o[1] + yi * o[2] + xi * o[3] - yi * o[4] + xi * o[5]) * mask
    return (vx[:, ::-1], vy[:, ::-1]) if flip else (vx, vy)


SCALES = (0.0, 0.3, 1.0, 3.0, 10.0)


def scale_job(i):
    """Held-out LLx of the excitation-only model with the recorded translation multiplied by each of SCALES."""
    o = F.load_raw(i)
    if i in F.OFFSET_FRAMES:
        o["offset_ms"] = F.OFFSET_FRAMES[i] * o["dt"]
    base, r = o["opticflows"].copy(), []
    for s in SCALES:
        o["opticflows"] = base * np.r_[s, s, 1, 1, 1, 1]
        d = F.prepare(o)
        tr, te, res = F.split(d, F.seed_of(F.FIT_CLAIM))
        f = F.Fitter(d, tr, res=res, maxit=3)
        r.append(F.llx(f, f.excitation(), np.flatnonzero(te), max(f.y[tr].mean(), 1e-6)))
    return i, float(base[:, 0].std()), float(base[:, 2].std()), r


# ---------------------------------------------------------------- known components
SCEN = {"opponent": (180, False), "antagonistic": (15, False), "antagonistic + NS-Sup": (15, True), "orthogonal + NS-Sup": (90, True)}
LAT = (90.0, 105.0, 120.0)  # ms, peak latencies given to E, DS-Sup and NS-Sup


def _kernel(peak, L=F.NLAG):
    t = np.arange(L) * 25.0
    g = lambda p, s: np.exp(-0.5 * ((t - p) / s)**2)
    return (g(peak, 30) - 0.25 * g(peak + 90, 45)).astype(np.float32)


def synthetic(d, scen, rng):
    """A response to a recorded stimulus from known components: excitation in the centre (SD 3 deg), opponent DS-Sup in
    the same place, other DS-Sup 7 deg to one side, NS-Sup on a ring of 8 deg radius. Each suppressive drive has 0.6
    times the SD of the excitatory one, and the mean rate is about 15 spikes/s."""
    dd, ns = SCEN[scen]
    tp = rng.uniform(0, 2 * np.pi)
    f = F.Fitter(d, d["keep"])
    r, a = np.hypot(F.GX, F.GY), rng.uniform(0, 2 * np.pi)
    we = np.exp(-r**2 / 18)
    ws = we if dd == 180 else np.exp(-((F.GX - 7 * np.cos(a))**2 + (F.GY - 7 * np.sin(a))**2) / 18)
    comps = []
    for kind, w, lat in (("E", we, LAT[0]), ("S", ws, LAT[1]), ("N", np.exp(-(r - 8)**2 / 8), LAT[2]))[:3 if ns else 2]:
        c = F.Comp(kind, tp if kind == "E" else (tp + np.radians(dd)) % (2 * np.pi), F.NLAG)
        c.b = 0.0 if kind == "N" else 1.2
        c.k, c.w = _kernel(lat), w
        c.w = c.sign * w * (1.5 if kind == "E" else 0.9) / f.sig(c)[d["keep"]].std()
        comps.append(c)
    g = sum(f.sig(c) for c in comps)
    lo, hi = -40.0, 40.0
    for _ in range(50):
        m = (lo + hi) / 2
        lo, hi = (lo, m) if F.softplus(g + m)[d["keep"]].mean() > 0.375 else (m, hi)
    return dict(d, y=rng.poisson(F.softplus(g + lo)).astype(np.float32)), comps


def recover_job(a):
    """Fit the four models to one synthetic response; what was put in against what comes out."""
    i, scen, seed, kw = a
    d = F.unit_data(i)
    d2, true = synthetic(d, scen, np.random.default_rng([seed, i, list(SCEN).index(scen)]))
    r = F.fit_unit(d2, seed, **kw)
    best = S.KEYS[int(np.argmax([r["llx"][k] for k in S.KEYS]))]
    want = "ESN" if SCEN[scen][1] else "ES"
    c = r["models"][want]["comps"]
    o = dict(stimulus=i, given=scen, best=best, wanted=want, dir_diff=S.ddiff(c[0].tp, c[1].tp), given_diff=float(SCEN[scen][0]), b_E=c[0].b, b_DS=c[1].b,
             w_corr_DS=float(np.corrcoef(c[1].w, true[1].w)[0, 1]), signs="".join("+" if S.main_sign(x) > 0 else "-" for x in c))
    o.update({f"lat_{n}": S.latency(x.k) for n, x in zip(("E", "DS", "NS"), c)})
    return o
E
cat > $TMPDIR/dev/d6.py <<'E'
import sys,os,time,pickle; sys.path.insert(0,os.path.abspath('.'))
import mtchecks as K, mtflow as F, numpy as np, pandas as pd
from concurrent.futures import ProcessPoolExecutor
if __name__=="__main__":
    t=time.time(); sd=F.seed_of(F.FIT_CLAIM)
    with ProcessPoolExecutor(4) as ex: R=list(ex.map(K.recover_job,[(i,s,sd,{}) for s in K.SCEN for i in (26,43)]))
    print(pd.DataFrame(R).round(2).to_string()); print(time.time()-t)
E
$OLDPWD/executed/cui-2013/.venv/bin/python $TMPDIR/dev/d6.py; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/d7.py <<'E'
import sys,os; sys.path.insert(0,os.path.abspath('.'))
import mtflow as F, numpy as np
from concurrent.futures import ProcessPoolExecutor
def j(i):
    o=F.load_raw(i); T=len(o["spkbinned"])*o["dt"]/1000; s=np.sort(o["spkt"]); s=s[s<=T] if i!=6 else s
    q=np.round(np.diff(s)*1000,2); ch=[len(c) for c in o["channels"]] if o["channels"] else None
    return i,len(s)/T,(q<=1).mean(),(q<=2).mean(),q.min(),ch
if __name__=="__main__":
    with ProcessPoolExecutor(4) as ex:
        for r in sorted(ex.map(j,F.UNITS),key=lambda r:-r[2])[:12]+[]: print(r[0],np.round(r[1:5],4),r[5])
E
../../executed/cui-2013/.venv/bin/python $TMPDIR/dev/d7.py
```

```
stimulus                  given best wanted  dir_diff  given_diff   b_E  b_DS  w_corr_DS signs  lat_E  lat_DS  lat_NS
0        26               opponent   ES     ES    179.58       180.0  1.41  1.89       0.97    ++  89.50  101.50     NaN
1        43               opponent   ES     ES    178.35       180.0  1.55  2.18       0.97    ++  88.00  100.00     NaN
2        26           antagonistic   ES     ES     22.34        15.0  1.24  1.34       0.76    ++  85.75  108.50     NaN
3        43           antagonistic   ES     ES     17.57        15.0  1.25  1.43       0.92    ++  81.75  103.00     NaN
4        26  antagonistic + NS-Sup   ES    ESN     17.99        15.0  1.36  0.21       0.68   +++  84.75  110.25  130.50
5        43  antagonistic + NS-Sup   ES    ESN     25.83        15.0  1.42  0.12       0.48   ++-  80.00  105.50  478.50
6        26    orthogonal + NS-Sup  ESN    ESN    103.70        90.0  1.42  1.26       0.96   +++  85.50  102.75  116.50
7        43    orthogonal + NS-Sup  ESN    ESN    105.57        90.0  1.60  0.60       0.95   +++  78.25  100.50  120.25
30.894996166229248
Tue Dec 22 19:18:50 UTC 2026
```

```
77 [1.997451e+02 1.693000e-01 3.943000e-01 0.000000e+00] [215916, 198903, 113447, 118569, 105310, 119276, 110755, 72544, 28080, 14730, 12364, 11284, 10578, 2826, 1275, 890]
14 [36.2067  0.1004  0.2479  1.    ] None
23 [10.6844  0.0898  0.1922  1.    ] None
28 [13.0909  0.0566  0.1291  1.    ] None
50 [13.1351  0.0557  0.2141  1.    ] None
13 [53.3435  0.0541  0.163   1.    ] None
26 [9.4608 0.0487 0.1476 1.    ] None
63 [18.4429  0.0457  0.111   0.    ] None
30 [5.7542 0.041  0.1312 1.    ] None
56 [12.5528  0.0366  0.087   0.    ] None
16 [17.3769  0.0347  0.0978  1.    ] None
32 [11.8218  0.0344  0.1157  1.    ] None
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/prof.py <<'E'
import sys,os,time,cProfile,pstats; sys.path.insert(0,os.path.abspath('.'))
import mtflow as F, numpy as np
d=F.unit_data(26); F.fit_unit(F.unit_data(44),1)
t=time.time(); p=cProfile.Profile(); p.enable(); r=F.fit_unit(d,F.seed_of(F.FIT_CLAIM)); p.disable(); print(time.time()-t, d["T"], len(d["idx"])/d["T"], r["llx"], {k:v["rounds"] for k,v in r["models"].items()})
pstats.Stats(p).sort_stats("tottime").print_stats(14)
E
../../executed/cui-2013/.venv/bin/python $TMPDIR/dev/prof.py | cut -c1-120
```

```
9.019972324371338 57619 34.86202467935924 {'E': np.float64(0.7594999612298571), 'ES': np.float64(0.7294730651174482), 'E
         118843 function calls (118239 primitive calls) in 9.020 seconds

   Ordered by: internal time
   List reduced from 354 to 14 due to restriction <14>

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
       86    3.122    0.036    3.376    0.039 entries/cui-2013/mtflow.
       61    1.888    0.031    1.896    0.031 entries/cui-2013/mtflow.
      157    0.929    0.006    0.949    0.006 entries/cui-2013/mtflow.
      183    0.725    0.004    0.800    0.004 entries/cui-2013/mtflow.
     1353    0.333    0.000    0.333    0.000 entries/cui-2013/mtflow.
       51    0.281    0.006    5.347    0.105 entries/cui-2013/mtflow.
      140    0.209    0.001    0.393    0.003 executed/cui-2013/.venv/
     5077    0.209    0.000    0.209    0.000 {method 'reduce' of 'numpy.ufunc' objects}
       35    0.200    0.006    0.204    0.006 entries/cui-2013/mtflow.
       26    0.193    0.007    0.196    0.008 entries/cui-2013/mtflow.
      355    0.131    0.000    0.378    0.001 entries/cui-2013/mtflow.
       35    0.095    0.003    0.753    0.022 entries/cui-2013/mtflow.
      613    0.092    0.000    0.242    0.000 entries/cui-2013/mtflow.
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/cache.py <<'E'
import sys,os,time,pickle; sys.path.insert(0,os.path.abspath('.'))
import mtflow as F
D=os.environ['TMPDIR']+"/dev/cache/"; os.makedirs(D,exist_ok=True)
B=dict(F.PEN); one=dict(free=True,eq4=("signed",),tents=True)
CF={"m0":dict(k=0,free=True,eq4=("signed","rect"),tents="all"),**{f"m{k}":dict(k=k,**one) for k in (1000,2000,3000,4000)},
 **{f"L{k}":dict(k=k,L=24) for k in (0,1000,2000,3000,4000)},"sparse":dict(k=0,sparse_grid=F.SPARSE),"nofix":dict(k=0,use_fix=False),
 **{f"{n}{v:g}":dict(k=0,pen=dict(B,**{n:v})) for n,v in (("kernel",30.),("kernel",3000.),("speed",30.),("speed",3000.),("sparse",10.),("sparse",100.))},
 "maxit":dict(k=0,maxit=30),"pos":dict(k=0,pos_speed=True)}
if __name__=="__main__":
    for n in sys.argv[1:]:
        t=time.time(); X=F.run_units({n:CF[n]}); pickle.dump(X[n],open(D+n+".pkl","wb")); print(n,round(time.time()-t),flush=True)
E
../../executed/cui-2013/.venv/bin/python $TMPDIR/dev/cache.py pos kernel30 kernel3000 maxit L0; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/mk_checks.py <<'E'
import json,uuid
C=[]
def md(s): C.append(dict(cell_type="markdown",id=f"c{len(C):02d}",metadata={},source=s.strip("\n").splitlines(True)))
def code(s,tag=None): C.append(dict(cell_type="code",id=f"c{len(C):02d}",metadata={"tags":[tag]} if tag else {},execution_count=None,outputs=[],source=s.strip("\n").splitlines(True)))
exec(open(__file__.replace("mk_checks","checks_cells")).read())
json.dump(dict(cells=C,metadata=dict(kernelspec=dict(display_name="Python 3",language="python",name="python3"),language_info=dict(name="python")),nbformat=4,nbformat_minor=5),open("fit_checks.ipynb","w"),indent=1,ensure_ascii=False)
E
cat > $TMPDIR/dev/checks_cells.py <<'E'
md(r'''
# Checks of the fit for Cui et al. (2013)

Paper. Cui Y, Liu LD, Khawaja FA, Pack CC, Butts DA (2013). Diverse suppressive influences in area MT and
selectivity to complex motion features. *J Neurosci* 33(42):16715-16728.
[doi:10.1523/jneurosci.0203-13.2013](https://doi.org/10.1523/jneurosci.0203-13.2013). The claims file was written from the
version of record.

Dataset. CRCNS mt-1, [doi:10.6080/K0X63JTX](https://crcns.org/data-sets/vc/mt-1), version `unversioned`: CRCNS does not
version its data sets, so there is one version to read. The files are streamed from the public bucket.

The claims are tested in `reproduce_cui_2013.ipynb`. No outcome is decided here. This notebook answers questions of the first verification round:

1. Is the velocity field the one of the data set's own script, and what do the README files say?
2. Does the scale of the translation agree across files?
3. Does the fit recover components that are known?
4. How far do the claims depend on the penalty strengths, on the limit of the alternation, and on the free sign of the speed tuning?
''')
code('''
import time
from concurrent.futures import ProcessPoolExecutor

import mtflow as F  # before numpy: it limits each worker to one thread

import fsspec
import io
import zipfile
import numpy as np
import pandas as pd

import mtchecks as K
import mtclaims as C
import mtsim as S

T0 = time.time()
pd.set_option("display.width", 220, "display.max_rows", 200, "display.max_columns", 40)
print("dataset crcns:mt-1/unversioned,", F.DATA_ZIP)
''')
code('''
d = {i: F.unit_data(i) for i in (13, 26, 43)}
for i, x in d.items():
    print(f"Cell{i}: {x['T']} bins of 25 ms, {x['keep'].mean():.2f} kept, {x['y'].sum():.0f} spikes, stimulus speed 5, 50, 95%: {x['spd_q'].round(1)} deg/s, {len(x['idx']) / x['T']:.0f} grid points in the aperture")
''',"sanity")
md('''
## The velocity field and the data set's own script

The README of the data zip, then the parts of `DemoScript.m` and `GetVelField.m` that define the field.
''')
code('''
with fsspec.open(F.DATA_ZIP, block_size=2**20).open() as f:
    z = zipfile.ZipFile(f)
    for n in z.namelist():
        if not n.endswith(".mat") and not n.endswith("/"):
            print("=====", n); print(z.read(n).decode("latin1"))
with fsspec.open(F.BASE + "crcns-mt1-MatLab-scripts.zip", block_size=2**20).open() as f:
    z = zipfile.ZipFile(f)
    print("scripts:", [n.split("/")[-1] for n in z.namelist()])
    print("===== DemoScript.m, lines 6 to 22")
    print("\\n".join(z.read("crcns-mt1-MatLab-scripts/DemoScript.m").decode("latin1").splitlines()[5:22]))
    print("===== GetVelField.m, after its header")
    print("\\n".join(l for l in z.read("crcns-mt1-MatLab-scripts/GetVelField.m").decode("latin1").splitlines()[15:] if l.strip()))
''')
code('''
# K.script_field is GetVelField.m in Python, with and without its last block, which flips the rows.
for i in (1, 15, 26, 62):
    o = F.load_raw(i)
    fr = np.linspace(0, len(o["opticflows"]) - 1, 500).astype(int)
    O, A, diam = o["opticflows"][fr], o["aperturecenter"][fr], float(np.max(o["aperturediameter"]))
    ptr, idx, spd, th = F.field(O, A, diam)
    t = np.repeat(np.arange(len(fr)), np.diff(ptr))
    mine = np.zeros((2, len(fr), F.NX))
    mine[0, t, idx], mine[1, t, idx] = spd * np.cos(th), spd * np.sin(th)
    for flip in (False, True):
        s = np.stack([v.reshape(len(fr), -1) for v in K.script_field(O, A, diam, flip)])
        g = mine if not flip else mine.reshape(2, len(fr), F.NG, F.NG)[:, :, ::-1].reshape(2, len(fr), -1)
        print(f"Cell{i}, script {'with' if flip else 'without'} the flip{', rows of field() flipped' if flip else ''}: largest difference {np.abs(s - g).max():.1e} deg/s over {s.size} values; largest speed {np.abs(s).max():.0f}")
O = np.array([[0, 0, 1.0, 0, 0, 0]])
vx, vy = K.script_field(O, np.zeros((1, 2)), 30.0)
print("pure expansion, script output with the flip: at 4 deg above the centre (row y = +4, as PlotSpatialk.m draws it) vy =", vy[0, 9, 7], "deg/s; at 4 deg to the right vx =", vx[0, 7, 9])
''',"finding-script-flip")
md('''@FIELD@''')
md('''
## The scale of the translation

The SD of the translation takes six values over the files, from 0.7 to 14 deg/s, and the gradients have SDs near 1, 2 or 5 per s. The description gives no unit for `opticflows`. If the unit of the translation differed between files, multiplying it by the right
factor would improve the prediction of held-out spikes. The excitation-only model is fitted (three rounds) with the recorded translation times 0, 0.3, 1, 3 and 10, to the files of each group.
''')
code('''
with ProcessPoolExecutor(4) as ex:
    R = list(ex.map(K.scale_job, F.UNITS))
L = np.array([r[3] for r in R])
sd = np.array([r[1] for r in R])
grp = np.array([0.7, 3.5, 5, 7, 8, 14])[np.abs(sd[:, None] - [0.7, 3.5, 5, 7, 8, 14]).argmin(1)]
base = L[:, K.SCALES.index(1.0)]
rows = []
for g in np.unique(grp):
    u = (grp == g) & (base > 0.02)
    rows.append({"translation SD": g, "files": int((grp == g).sum()), "with LLx > 0.02": int(u.sum()), **{f"x{s:g} better than x1": int((L[u, j] > base[u]).sum()) for j, s in enumerate(K.SCALES) if s != 1},
                 **{f"median change x{s:g}": np.median(L[u, j] - base[u]) for j, s in enumerate(K.SCALES) if s != 1}})
print("held-out LLx (bits/spike) of the excitation-only model, translation multiplied")
print(pd.DataFrame(rows).round(3).to_string(index=False))
print("\\nCell16 to Cell25, LLx at x0, x0.3, x1, x3, x10:")
for r in R:
    if 16 <= r[0] <= 25:
        print(f"   Cell{r[0]}: {np.round(r[3], 3)}")
''',"finding-translation-scale")
md('''@SCALE@''')
md('''
## Known components

Responses are simulated from known components on recorded stimuli and fitted like the real ones: excitation at the centre, with opponent DS-Sup in the same place, or antagonistic (15 degrees from excitation) or orthogonal DS-Sup 7 degrees to one side, with or without NS-Sup on a ring of 8 degrees.
Each suppressive drive has 0.6 times the SD of the excitatory one. The latencies put in are 90, 105 and 120 ms. The table reads the parameters from the model that has the components put in, whichever model is selected.
''')
code('''
STIM = (15, 19, 26, 32, 43, 50, 56, 62)
with ProcessPoolExecutor(4) as ex:
    rec = pd.DataFrame(ex.map(K.recover_job, [(i, s, F.seed_of(F.FIT_CLAIM), {}) for s in K.SCEN for i in STIM]))
display = rec.round(2)
print(display.to_string(index=False))
rec["right model"] = rec.best == rec.wanted
rec["right group"] = np.digitize(rec.dir_diff, [45, 135]) == np.digitize(rec.given_diff, [45, 135])
rec["low b_DS"] = rec.b_DS < 0.3
rec["signs right"] = ~rec.signs.str.contains("-")
rec["DS after E"] = rec.lat_DS - rec.lat_E
rec["NS after E"] = rec.lat_NS - rec.lat_E
print()
print(rec.groupby("given", sort=False).agg(fits=("best", "size"), right_model=("right model", "sum"), right_group=("right group", "sum"), low_b_DS=("low b_DS", "sum"), signs_right=("signs right", "sum"),
      corr_DS_weights=("w_corr_DS", "median"), DS_after_E=("DS after E", "median"), NS_after_E=("NS after E", "median"), NS_after_E_max=("NS after E", "max")).round(2).to_string())
''',"known-components")
md('''@KNOWN@''')
md('''
## The claims under other settings of the fit

On the split of the claim's own seed, one setting is changed at a time: the three common penalty strengths by the factors of `fit_readings.ipynb`, the limit of the alternation (30 rounds in place of 8), and the speed tunings bounded at zero.
''')
code('''
B = dict(F.PEN)
SETS = {"main": {}, "kernel penalty / 10": dict(pen=dict(B, kernel=30.0)), "kernel penalty x 10": dict(pen=dict(B, kernel=3000.0)), "speed penalty / 10": dict(pen=dict(B, speed=30.0)),
        "speed penalty x 10": dict(pen=dict(B, speed=3000.0)), "sparseness / 3": dict(pen=dict(B, sparse=10.0)), "sparseness x 3": dict(pen=dict(B, sparse=100.0)),
        "30 rounds": dict(maxit=30), "speed tuning >= 0": dict(pos_speed=True)}
FITS = F.run_units({n: dict(k=0, **kw) for n, kw in SETS.items()})
print(f"{(time.time() - T0) / 60:.0f} min")
''')
code('''
import warnings
warnings.simplefilter("ignore", RuntimeWarning)
SHORT = {C.REP: "reproduced", C.PART: "partial", C.NOT: "not"}
POP = {n: S.Pop(r) for n, r in FITS.items()}
rows = []
for n, P in POP.items():
    conv = np.mean([r["models"][m]["converged"] for r in P.R for m in S.KEYS])
    rows.append(dict(setting=n, **{"median LLx both": np.median(P.L[P.ok, 3]), "stopped by the limit": f"{1 - conv:.2f}", "units with both": P.both.sum(), "E, DS, NS main lobe reversed": tuple(int(v) for v in (P.signs() < 0).sum(0)), "b < 0.3 in groups": f"{(P.groups()[:, 6] < 0.3).sum()} of {len(P.groups())}"}))
print(pd.DataFrame(rows).round(4).to_string(index=False))
TESTS = {"suppression-improves-most": C.improves_most, "best-model-likelihood-gain": C.best_gain, "fig5a-both-components-add": C.both_add, "fig5c-suppression-delayed": C.delayed,
         "fig5d-nssup-farther": lambda P: C.spatial(P, 0), "fig5e-nssup-more-dispersed": lambda P: C.spatial(P, 1), "fig5f-group-counts": C.group_counts,
         "fig5f-opponent-overlaps": C.opponent_overlaps, "fig6a-antagonistic-with-nssup": C.antagonistic_nssup, "fig7a-flow-correlations": C.flow_errors}
for c, f in TESTS.items():
    print("\\n" + c)
    for n, P in POP.items():
        o, v = f(P)
        print(f"   {n:21}{o:22}", C.f2(v))
print("\\nfig5c-suppression-delayed, every way to take the peak")
for n, P in POP.items():
    print(f"   {n:21}", "; ".join(f"{k}: {SHORT[o]} {C.f2(v)}" for k, (o, v) in C.delayed(P, all_readings=True).items()))
''',"fit-settings")
code('''
with ProcessPoolExecutor(4) as ex:
    EV = dict(zip(FITS, ex.map(C.evaluate, [(FITS[n], 0) for n in FITS])))
print("the claims on simulated flow and on decoding, same settings")
for c in ("fig7b-mo-es-diverge", "fig7b-dssup-drives-divergence", "fig7c-mo-follows-translation", "fig8c-es-decodes-better", "fig8c-nssup-no-further-gain", "fig8d-gain-depends-on-type", "decoding-degrades-off-center"):
    print("\\n" + c)
    for n, (_, e) in EV.items():
        o, v = e[c]
        print(f"   {n:21}{o:22}", v if isinstance(v, dict) else C.f2(np.asarray(v)[:4] if c.startswith("fig7c") else np.ravel(v)))
''',"fit-settings-simulations")
md('''@SETTINGS@''')
code('''
print(f"{(time.time() - T0) / 60:.0f} minutes")
''')
E
echo ok
```

```
pos 188
kernel30 201
kernel3000 182
maxit 204
L0 177
Tue Dec 22 19:35:42 UTC 2026
```

```
ok
```

**Agent**

Next batch of fits, and meanwhile the code changes to the main and readings notebooks.

**Agent calls Bash**

```bash
../../executed/cui-2013/.venv/bin/python $TMPDIR/dev/cache.py speed30 speed3000 sparse10 sparse100 nofix sparse; date -u
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='mtclaims.py'; s=open(p).read()
a='''    out = {"subunit-formulation-equivalent": equivalent(P), "suppression-improves-most": improves_most(P),'''
assert a in s
s=s.replace(a,'''    out = {"suppression-improves-most": improves_most(P),''')
a='''           "fig5b-circular-variance": circular_variance(P), "fig5c'''
assert a in s
s=s.replace(a,'''           "fig5c''')
a='''    out["cv alternated"] = circular_variance(P, read=("alternated", 12))
'''
assert a in s
s=s.replace(a,'''    if "cv" in R[0]:  # these two need fits made with tents and eq4
        out["subunit-formulation-equivalent"] = equivalent(P)
        out["fig5b-circular-variance"] = circular_variance(P)
        out["cv alternated"] = circular_variance(P, read=("alternated", 12))
''')
open(p,'w').write(s)
E
cat > $TMPDIR/dev/mk_main.py <<'E'
import json,subprocess,os
NB="reproduce_cui_2013.ipynb"
nb=json.loads(subprocess.check_output(["git","show",f"HEAD:entries/cui-2013/{NB}"]))
c=nb["cells"]
src=lambda i:"".join(c[i]["source"])
def put(i,s): c[i]["source"]=s.strip("\n").splitlines(True)
def rep(i,a,b):
    s=src(i); assert s.count(a)==1,(i,a,s.count(a)); put(i,s.replace(a,b))
NEW={}
def after(i,kind,s,tag=None):
    d=dict(cell_type=kind,id=f"r1-{len(NEW):02d}-{i}",metadata={"tags":[tag]} if tag else {},source=s.strip("\n").splitlines(True))
    if kind=="code": d.update(execution_count=None,outputs=[])
    NEW.setdefault(i,[]).append(d)
exec(open(os.path.dirname(os.path.abspath(__file__))+"/main_cells.py").read())
T=os.path.dirname(os.path.abspath(__file__))+"/main_text.py"
if os.path.exists(T): exec(open(T).read())
out=[]
for i,x in enumerate(c): out+= [x]+NEW.get(i,[])
nb["cells"]=out
json.dump(nb,open(NB,"w"),indent=1,ensure_ascii=False); open(NB,"a").write("\n")
E
cat > $TMPDIR/dev/main_cells.py <<'E'
after(9,"code",'''
# Cell77 (the same in Cell78 to Cell81): the spike train of one unit cannot fire within its refractory period.
import numpy as np, mtflow as F
rows = []
for i in F.UNITS:
    o = F.load_raw(i); s = np.sort(o["spkt"]); q = np.round(np.diff(s) * 1000, 1)
    rows.append((i, len(s) / np.ptp(s), (q <= 1).mean(), (q == 0).mean()))
r = np.array(rows)
top = r[np.argsort(-r[:, 1])][:4]
for i, rate, f1, f0 in top:
    print(f"Cell{i:.0f}: {rate:.0f} spikes/s; intervals of 1 ms or less {f1:.3f}, of 0 ms {f0:.4f}")
print(f"other {len(r) - 1} responses: rate up to {np.sort(r[:, 1])[-2]:.0f} spikes/s, intervals of 1 ms or less {np.median(r[r[:, 0] != 77, 2]):.3f} in the median, up to {r[r[:, 0] != 77, 2].max():.3f}")
print("spikes on the 16 channels of Cell77:", [len(x) for x in F.load_raw(77)["channels"]])
''',"finding-cell77-multiunit")
put(13,'''
q = info.drop_duplicates("resp")
print("eye sampling (Hz):", sorted({round(1000 / x) for x in info.dt}), "; the paper's: 500")
print("drift speed (deg/s), median over recordings; paper 1.515 +- 0.09, over 53 recordings that it does not name")
rows = []
for nme, d in (("all 68", q), *((f"the {n} with most data kept", q.nlargest(n, "kept")) for n in (60, 53, 45)), *((f"the {n} with the steadiest gaze", q.nsmallest(n, "eye_median")) for n in (53,))):
    rows.append({"recordings": nme, "median, frame to frame": d.drift_raw.median(), "median, over five samples": d.drift_smooth.median(), "median, below 10 deg/s": d.drift_slow.median(), "mean, over five samples": d.drift_mean.median(), "mean, below 10 deg/s": d.drift_slow_mean.median()})
drift = pd.DataFrame(rows).set_index("recordings")
print(drift.round(2).to_string())
print(f"values within 1.515 +- 0.09: {int((np.abs(drift - 1.515) <= 0.09).sum().sum())} of {drift.size}")
''')
rep(3,'drift_mean=v.mean(),','drift_mean=v.mean(), drift_slow=np.median(v[v < 10]), drift_slow_mean=v[v < 10].mean(),')
rep(3,'"drift_smooth", "drift_mean"]','"drift_smooth", "drift_mean", "drift_slow", "drift_slow_mean"]')
rep(3,'print(f"spkbinned against','''g = info.groupby(info.sd_trans.round(1))
print("translation SD (deg/s): files, gradient SDs (per s):", {k: (f"Cell{v.file.min()} to Cell{v.file.max()}", sorted(set(v.sd_grad.round(1)))) for k, v in g})
print(f"spkbinned against''')
after(17,"code",'''
tab = C.component_table(P)
print("Units with both components, split of the claim's seed. b: tuning parameter of Eq. 6. Kernels have their largest absolute value at 1: kmin, kmax, ksum are their minimum, maximum and sum.")
print("sign: -1 when the main lobe of the component acts against its name (a suppression that raises the rate). lat: latency of the main lobe; lat+: latency of the largest positive value (ms).")
display(tab.round(2))
print("main lobe reversed: E, DS-Sup, NS-Sup in", (P.signs() < 0).sum(0), "of", P.both.sum(), "units; by split", {k: (S.Pop(FITS[k]).signs() < 0).sum(0).tolist() for k in FITS})
print("kernel sum negative (net effect against its name for a stimulus held constant): E, DS-Sup, NS-Sup in", [int((tab[f"{n} ksum"] < 0).sum()) for n in ("E", "DS", "NS")])
print("latency of NS-Sup above 300 ms:", int((tab["NS lat"] > 300).sum()), "units; of DS-Sup", int((tab["DS lat"] > 300).sum()), "; of E", int((tab["E lat"] > 300).sum()))
G = P.groups()
print(f"b below 0.3 in E or DS-Sup, where theta_p says little: {int((tab[['E b', 'DS b']].min(axis=1) < 0.3).sum())} of the {len(tab)} units with both, {int((G[:, 6] < 0.3).sum())} of the {len(G)} units with DS-Sup in their best model")
''',"component-signs")
put(29,src(29)+'''
print("refined in alternation:")
for k, (o, v) in {0: C.circular_variance(P, read=("alternated", 12)), **{k: SEEDS[k]["cv alternated"] for k in SEEDS}}.items():
    print(f"seed +{k:<5}{o:22}", C.f2(v))
''')
put(31,src(31)+'''
print("\\nevery way to take the peak, by split")
for n in SEEDS[1000]["latency"]:
    print(n)
    for k, e in {0: C.delayed(P, all_readings=True), **{k: SEEDS[k]["latency"] for k in SEEDS}}.items():
        print(f"   seed +{k:<5}{e[n][0]:22}", C.f2(e[n][1]))
''')
after(59,"code",'''
# The claims with some responses left out, on the split of the claim's seed (no refit).
OUT = {"none": [], "Cell77, not a single unit": [77], "repeated stimulus block": [6, 11, 13, 14, 15], "translation SD of 3.5 or less": list(range(11, 26))}
with ProcessPoolExecutor(4) as ex:
    E = dict(zip(OUT, ex.map(C.evaluate, [([r for r in FITS[0] if r["cell"] not in v], 0) for v in OUT.values()])))
short = {C.REP: "reproduced", C.PART: "partial", C.NOT: "not"}
tab = pd.DataFrame({n: {c: short[e[c][0]] for c in e if c not in ("null", "latency", "cv alternated")} for n, (_, e) in E.items()})
print("units with both components:", {n: int(S.Pop([r for r in FITS[0] if r["cell"] not in v]).both.sum()) for n, v in OUT.items()})
print("outcome of each claim with these responses left out:")
print(tab.to_string())
print("claims whose outcome changes:", {n: tab.index[tab[n] != tab["none"]].tolist() for n in list(OUT)[1:]})
''',"left-out")
after(59,"code",'''
# The outcome of every claim on each of the five splits. The first column decides.
tab = pd.DataFrame({f"+{k}": {c: short[e[c][0]] for c in E["none"][1] if c not in ("null", "latency", "cv alternated")} for k, e in {0: E["none"][1], **SEEDS}.items()})
tab["splits with the first outcome"] = [(r == r.iloc[0]).sum() for _, r in tab.iterrows()]
print(tab.to_string())
''',"by-split")
E
cat > $TMPDIR/dev/mk_fr.py <<'E'
import json,subprocess,os
NB="fit_readings.ipynb"
nb=json.loads(subprocess.check_output(["git","show",f"HEAD:entries/cui-2013/{NB}"])); c=nb["cells"]
def put(i,s): c[i]["source"]=s.strip("\n").splitlines(True)
def rep(i,a,b):
    s="".join(c[i]["source"]); assert s.count(a)==1,(i,a); put(i,s.replace(a,b))
rep(6,'"no fixation rule": dict(k=0, use_fix=False)})','"no fixation rule": dict(k=0, use_fix=False)})\nLONG = F.run_units({k: dict(k=k, L=24) for k in (1000, 2000, 3000, 4000)})')
rep(7,"for c, f in TESTS.items():",'''print("main lobe reversed, E, DS-Sup, NS-Sup:", {n: (P.signs() < 0).sum(0).tolist() for n, P in POP.items()})
for c, f in TESTS.items():''')
new=dict(cell_type="code",id="r1-lags",metadata={"tags":["fit-readings-lags"]},execution_count=None,outputs=[],source='''
print("kernel of 24 lags (0 to 600 ms, O4 b) on the five random splits")
P24 = {0: POP["lags to 600 ms"], **{k: S.Pop(r) for k, r in LONG.items()}}
print("units with both components:", {k: int(P.both.sum()) for k, P in P24.items()}, "; median LLx of the full model", {k: round(float(np.median(P.L[P.ok, 3])), 4) for k, P in P24.items()}, "; 40 lags, first split", round(float(np.median(POP["main"].L[POP["main"].ok, 3])), 4))
for c, f in TESTS.items():
    print("\\n" + c)
    for k, P in P24.items():
        o, v = f(P)
        print(f"   seed +{k:<5}{o:22}", C.f2(v))
print("\\nfig5c-suppression-delayed, every way to take the peak: median lag of DS-Sup and NS-Sup after excitation (ms), then the two p values")
for n in ("largest lobe", "largest positive value", "positive, within 300 ms", "largest lobe, signs as named"):
    print(n)
    for k, P in P24.items():
        o, v = C.delayed(P, all_readings=True)[n]
        print(f"   seed +{k:<5}{o:22}", C.f2(v))
'''.strip("\n").splitlines(True))
T=os.path.dirname(os.path.abspath(__file__))+"/fr_text.py"
if os.path.exists(T): exec(open(T).read())
c.insert(8,new)
json.dump(nb,open(NB,"w"),indent=1,ensure_ascii=False); open(NB,"a").write("\n")
E
V=../../executed/cui-2013/.venv/bin/python
for f in main fr checks; do $V $TMPDIR/dev/mk_$f.py; done; ls -la
```

```
speed30 193
speed3000 188
sparse10 228
sparse100 143
nofix 323
sparse 200
Tue Dec 22 19:57:08 UTC 2026
```

```
total 356
drwxr-xr-x   4 runner runner   4096 Dec 22 19:57 .
drwxr-xr-x 515 runner runner  20480 Dec 22 18:56 ..
drwxr-xr-x   3 runner runner   4096 Dec 22 19:13 .claude
-rw-r--r--   1 runner runner   4665 Dec 22 18:56 README.md
drwxr-xr-x   2 runner runner   4096 Dec 22 19:18 __pycache__
-rw-r--r--   1 runner runner   1099 Dec 22 18:56 entry.yaml
-rw-r--r--   1 runner runner  14129 Dec 22 19:57 fit_checks.ipynb
-rw-r--r--   1 runner runner   9847 Dec 22 19:57 fit_readings.ipynb
-rw-r--r--   1 runner runner   4327 Dec 22 19:18 mtchecks.py
-rw-r--r--   1 runner runner  23563 Dec 22 19:57 mtclaims.py
-rw-r--r--   1 runner runner  31013 Dec 22 19:18 mtflow.py
-rw-r--r--   1 runner runner  13794 Dec 22 19:18 mtsim.py
-rw-r--r--   1 runner runner  58456 Dec 22 19:57 reproduce_cui_2013.ipynb
-rw-r--r--   1 runner runner     68 Dec 22 18:56 requirements.in
-rw-r--r--   1 runner runner 143183 Dec 22 18:56 requirements.lock.txt
```

**Agent**

All the settings variants are cached. The five main splits and the remaining 24-lag splits run next. In parallel I'll dry-run the checks notebook against the cache.

**Agent calls Bash**

```bash
../../executed/cui-2013/.venv/bin/python $TMPDIR/dev/cache.py m0 m1000 m2000 m3000 m4000 L1000 L2000 L3000 L4000; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/dry.py <<'E'
"""Execute a notebook's code cells with run_units served from the development cache."""
import sys,os,json,pickle,time
sys.path.insert(0,os.path.abspath('.')); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import mtflow as F, cache
import matplotlib; matplotlib.use("Agg")
import warnings; warnings.filterwarnings("ignore",message=".*non-interactive.*")
def fake(configs,units=F.UNITS,procs=4):
    o={}
    for n,kw in configs.items():
        hit=[k for k,v in cache.CF.items() if v==kw] or (["m0"] if kw==dict(k=0) else [])
        o[n]=pickle.load(open(cache.D+hit[0]+".pkl","rb"))
    return o
F.run_units=fake
g={"__name__":"__main__"}
import IPython.display as ID; ID.display=lambda x:print(x.to_string() if hasattr(x,"to_string") else x)
if __name__=="__main__":
    skip=set(sys.argv[2:]); t0=time.time()
    for i,c in enumerate(json.load(open(sys.argv[1]))["cells"]):
        if c["cell_type"]!="code" or str(i) in skip: continue
        t=time.time(); print(f"\n##### {i} {c['metadata'].get('tags','')}",flush=True); exec(compile("".join(c["source"]),f"cell{i}","exec"),g); print(f"[{time.time()-t:.0f}s]",flush=True)
E
cp $TMPDIR/dev/cache/pos.pkl $TMPDIR/dev/cache/x.pkl; (until [ -f $TMPDIR/dev/cache/m0.pkl ]; do sleep 5; done); ../../executed/cui-2013/.venv/bin/python $TMPDIR/dev/dry.py fit_checks.ipynb > $TMPDIR/checks_dry.txt 2>&1; tail -c 1500 $TMPDIR/checks_dry.txt; date -u
```

```
m0 336
m1000 301
m2000 301
m3000 302
m4000 297
L1000 179
L2000 174
L3000 178
L4000 181
Tue Dec 22 20:34:46 UTC 2026
```

```
ly_reproduced   [ 8.12  6.08  6.4   3.2   4.81  5.94 18.01 14.68 18.72]
   speed penalty / 10   partially_reproduced   [53.52 48.9   8.6   5.46  3.38 10.61 31.89 25.03 22.23]
   speed penalty x 10   not_reproduced         [-5.62 -6.05  5.12  4.18  9.22  9.73 38.08 36.77 26.  ]
   sparseness / 3       not_reproduced         [ 10.5    9.1   -1.03 -29.38 -28.61   0.69  37.6   35.78  20.78]
   sparseness x 3       not_reproduced         [-9.87 -8.63 20.62  7.56  8.59  3.3   5.64  4.74 13.7 ]
   30 rounds            not_reproduced         [-21.19 -24.26   4.91   9.1   13.84   6.98  46.95  47.75  20.66]
   speed tuning >= 0    not_reproduced         [-21.88 -25.29   4.08   8.89  11.93   5.12  28.3   29.12  15.42]

decoding-degrades-off-center
   main                 reproduced             {'centre': True, 'moved': False}
   kernel penalty / 10  reproduced             {'centre': True, 'moved': False}
   kernel penalty x 10  reproduced             {'centre': True, 'moved': False}
   speed penalty / 10   reproduced             {'centre': True, 'moved': False}
   speed penalty x 10   reproduced             {'centre': True, 'moved': False}
   sparseness / 3       reproduced             {'centre': True, 'moved': False}
   sparseness x 3       reproduced             {'centre': True, 'moved': False}
   30 rounds            reproduced             {'centre': True, 'moved': False}
   speed tuning >= 0    reproduced             {'centre': True, 'moved': False}
[236s]

[... 5 more lines not kept]
```

**Agent**

The dry run passes. I'll dry-run the other two notebooks and read the checks results at the same time.

**Agent calls Bash**

```bash
(../../executed/cui-2013/.venv/bin/python $TMPDIR/dev/dry.py reproduce_cui_2013.ipynb > $TMPDIR/main_dry.txt 2>&1 &  ../../executed/cui-2013/.venv/bin/python $TMPDIR/dev/dry.py fit_readings.ipynb 4 > $TMPDIR/fr_dry.txt 2>&1; wait); tail -4 $TMPDIR/main_dry.txt $TMPDIR/fr_dry.txt; date -u
```

**Agent calls Bash**

```bash
sed -n '/GetVelField.m, after/,/##### 5/p' $TMPDIR/checks_dry.txt | tail -30; sed -n '/##### 5/,$p' $TMPDIR/checks_dry.txt | cut -c1-260
```

```
error: unexpected argument '-4' found

  tip: to pass '-4' as a value, use '-- -4'

Usage: tail [OPTION]... [FILE]...

For more information, try '--help'.
Tue Dec 22 20:44:00 UTC 2026
```

```
rawbasismat(:,:,1,3) = xi.*mask;
    rawbasismat(:,:,2,3) = yi.*mask;
    % rotation
    rawbasismat(:,:,1,4) = -yi.*mask;
    rawbasismat(:,:,2,4) = xi.*mask;
    % shear 1
    rawbasismat(:,:,1,5) = xi.*mask;
    rawbasismat(:,:,2,5) = -yi.*mask;
    % shear 2
    rawbasismat(:,:,1,6) = yi.*mask;
    rawbasismat(:,:,2,6) = xi.*mask;
    %                                     keyboard
    % reconstruct stimuli
    stimfull(ii,:) = reshape(rawbasismat,[],6)*opticflow(ii,1:6)';
end
stimfull(isnan(stimfull))=0;
% flip stimulus
stimflip = zeros(size(stimfull));
Nx = sqrt(size(stimflip,2)/2); Ny = Nx;
for i=1:size(stimflip,1)
[... 310 more lines not kept]
```

**Agent calls Bash**

```bash
tail -n 6 $TMPDIR/main_dry.txt | cut -c1-600; echo; tail -n 6 $TMPDIR/fr_dry.txt | cut -c1-400
```

```
File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/multiprocessing/queues.py", line 262, in _feed
    obj = _ForkingPickler.dumps(obj)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/multiprocessing/reduction.py", line 51, in dumps
    cls(buf, protocol).dump(obj)
    ~~~~~~~~~~~~~~~~~~~~~~~^^^^^
_pickle.PicklingError: Can't pickle <function survey at 0x7f17261d1440>: attribute lookup survey on __main__ failed

   seed +4000 not_reproduced         [18.75 34.    0.01  0.14]
[2s]

##### 10 
0 minutes
[0s]
```

**Agent**

The readings notebook is fine. The main one hit a pickling limit in my dry-run harness, not a fault in the notebook, so I'll fix that and rerun it while reading the 24-lag results.

**Agent calls Bash**

```bash
sed -i 's/^g={"__name__":"__main__"}/g=sys.modules["__main__"].__dict__/; s/for i,c in enumerate(json/for _i,c in enumerate(json/; s/str(i) in skip/str(_i) in skip/; s/#### {i} /#### {_i} /; s/f"cell{i}"/f"cell{_i}"/; s/        t=time.time(); print(f"\\n#/        _t=time.time(); print(f"\\n#/; s/time.time()-t:.0f/time.time()-_t:.0f/' $TMPDIR/dev/dry.py
python3 - <<'E'
p='mtclaims.py'; s=open(p).read()
a='m = np.array([np.median(G[g == j, 2]) for j in range(3)])'; assert a in s
s=s.replace(a,'m = np.array([np.nanmedian(G[g == j, 2]) for j in range(3)])  # NaN: DS-Sup weights all zero'); open(p,'w').write(s)
E
../../executed/cui-2013/.venv/bin/python $TMPDIR/dev/dry.py reproduce_cui_2013.ipynb > $TMPDIR/main_dry.txt 2>&1; tail -n 3 $TMPDIR/main_dry.txt; date -u
```

**Agent calls Bash**

```bash
sed -n '/##### 7/,$p' $TMPDIR/fr_dry.txt | cut -c1-200
```

```
_t=time.time(); print(f"\n##### {_i} {c['metadata'].get('tags','')}",flush=True); exec(compile("".join(c["source"]),f"cell{_i}","exec"),g); print(f"[{time.time()-_t:.0f}s]",flush=True)
                                                                                      ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
TypeError: exec() globals must be a dict, not DataFrameGroupBy
Tue Dec 22 20:44:43 UTC 2026
[This command modified 1 file you've previously read: mtclaims.py. Call Read before editing.]
```

```
##### 7 ['fit-readings']
main: null model best in [4], units with both components 27
lags to 600 ms: null model best in [], units with both components 30
sparseness per unit: null model best in [2, 4, 11], units with both components 24
no fixation rule: null model best in [2, 3, 82], units with both components 29
main lobe reversed, E, DS-Sup, NS-Sup: {'main': [1, 0, 9], 'lags to 600 ms': [0, 0, 10], 'sparseness per unit': [0, 0, 5], 'no fixation rule': [0, 4, 4]}

suppression-improves-most
   main                 partially_reproduced   [0.88 0.4  0.24 0.24]
   lags to 600 ms       partially_reproduced   [0.87 0.44 0.16 0.26]
   sparseness per unit  not_reproduced         [0.77 0.37 0.2  0.2 ]
   no fixation rule     partially_reproduced   [0.8  0.45 0.14 0.22]

best-model-likelihood-gain
   main                 reproduced             [15.24  8.73  7.41]
   lags to 600 ms       reproduced             [16.46 11.17 18.01]
   sparseness per unit  reproduced             [16.98  8.45  7.07]
   no fixation rule     reproduced             [15.89  7.48  8.62]

fig5a-both-components-add
[... 152 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/^g=sys.modules/_G=sys.modules/; s/,"exec"),g);/,"exec"),_G);/; s/for _i,c in/for _i,_c in/; s/if c\["cell_type"\]/if _c["cell_type"]/; s/{c\[/{_c[/; s/"".join(c\["source"\])/"".join(_c["source"])/; s/str(_i) in skip/str(_i) in _skip/; s/skip=set/_skip=set/' $TMPDIR/dev/dry.py
../../executed/cui-2013/.venv/bin/python $TMPDIR/dev/dry.py reproduce_cui_2013.ipynb > $TMPDIR/main_dry.txt 2>&1; tail -n 3 $TMPDIR/main_dry.txt; date -u
```

**Agent calls Bash**

```bash
cat ../../tools/entry.py | sed -n 182,470p
```

```
##### 65 
10 minutes
[0s]
Tue Dec 22 20:54:31 UTC 2026
```

```
def check(entry_dir: Path) -> Report:
    report = Report()
    rel = entry_dir.relative_to(ROOT)
    entry = validate(report, entry_dir / "entry.yaml", "entry")
    if entry is None:
        return report
    if entry.get("name") != entry_dir.name:
        report.error(rel / "entry.yaml", f"name {entry.get('name')!r} must match the directory name")

    listed = [n["path"] for n in entry.get("notebooks", [])]
    present = sorted(p.name for p in entry_dir.glob("*.ipynb"))
    for name in sorted(set(present) - set(listed)):
        report.error(rel / name, "notebook is not listed in entry.yaml")
    for name in sorted(set(listed) - set(present)):
        report.error(rel / "entry.yaml", f"listed notebook {name!r} does not exist")
    helpers = entry.get("helpers", [])
    for name in helpers:
        if not (entry_dir / name).is_file():
            report.error(rel / "entry.yaml", f"listed helper {name!r} does not exist")

[... 270 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os,re
t=open(os.environ['TMPDIR']+'/main_dry.txt').read()
P=re.split(r'\n##### ',t)
want={}
for p in P[1:]:
    n=int(p.split()[0]); want[n]=p
print([ (n,want[n].split('\n')[0]) for n in want])
for n in want:
    if n in (3,10,14,19,31,33,35,39,45,53,55,57,62,63):
        b=want[n]
        if n==3: b='\n'.join(b.split('\n')[-10:])
        print('#####',b[:9000])
E
```

```
<persisted-output>
Output too large (36.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f336695d-b167-4848-83ba-9f4b1f83cd5d/tool-results/btjoesi3q.txt

Preview (first 2KB):
[(1, '1 '), (3, "3 ['sanity']"), (5, "5 ['finding-multisite-duplicates']"), (6, "6 ['finding-spikes-after-stimulus']"), (7, "7 ['finding-cell6-offset']"), (8, "8 ['finding-repeated-stimulus']"), (9, "9 ['finding-bin-width']"), (10, "10 ['finding-cell77-multiunit']"), (12, "12 ['claim:methods-recordings']"), (14, '14 '), (16, '16 '), (17, '17 '), (18, '18 '), (19, "19 ['component-signs']"), (21, '21 '), (23, "23 ['claim:subunit-formulation-equivalent']"), (25, "25 ['claim:suppression-improves-most']"), (27, "27 ['claim:best-model-likelihood-gain']"), (29, "29 ['claim:fig5a-both-components-add']"), (31, "31 ['claim:fig5b-circular-variance']"), (33, "33 ['claim:fig5c-suppression-delayed']"), (35, "35 ['claim:fig5d-nssup-farther']"), (37, "37 ['claim:fig5e-nssup-more-dispersed']"), (39, "39 ['claim:fig5f-group-counts']"), (41, "41 ['claim:fig5f-opponent-overlaps']"), (43, "43 ['claim:fig6a-antagonistic-with-nssup']"), (45, "45 ['claim:fig7a-flow-correlations']"), (47, "47 ['claim:fig7b-mo-es-diverge']"), (49, "49 ['claim:fig7b-dssup-drives-divergence']"), (51, "51 ['claim:fig7c-mo-follows-translation']"), (53, "53 ['claim:fig8c-es-decodes-better']"), (55, "55 ['claim:fig8c-nssup-no-further-gain']"), (57, "57 ['claim:fig8d-gain-depends-on-type']"), (59, "59 ['claim:decoding-degrades-off-center']"), (61, '61 '), (62, "62 ['left-out']"), (63, "63 ['by-split']"), (65, '65 ')]
##### 83    84    clu229        16  16.7    18.02    3012    3012           0      1.00      14.0   3.0  -3.0   5.00      8.00     2.00              1.0        0.18  0.71  multisite
files: 84 {'single': 63, 'multisite': 21} ; subjects: none named in the files
distinct responses: 68 ; distinct stimuli: 43
frame interval (ms): {16.7: 73, 13.3: 11}
flow SD: translation 0.70 t
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f336695d-b167-4848-83ba-9f4b1f83cd5d/tool-results/; sed -n 6,150p btjoesi3q.txt | cut -c1-330
```

```
flow SD: translation 0.70 to 14.25 deg/s, gradients 0.99 to 5.00 per s
translation SD (deg/s): files, gradient SDs (per s): {0.7: ('Cell16 to Cell25', [1.0]), 3.5: ('Cell11 to Cell15', [1.0, 5.0]), 5.0: ('Cell30 to Cell46', [1.0]), 7.0: ('Cell26 to Cell29', [1.0]), 8.0: ('Cell47 to Cell84', [2.0]), 13.6: ('Cell5 to Cell5', [1.0]), 13.9: ('Cell2 to Cell3', [1.0]), 14.0: ('Cell1 to Cell4', [1.0]), 14
spkbinned against spkt binned at dt: correlation 0.994 to 1.000
median distance of the gaze from the fixation point, over files: 0.13 to 1.97 deg; frames kept 0.15 to 0.90
[20s]

##### 10 ['finding-cell77-multiunit']
Cell77: 200 spikes/s; intervals of 1 ms or less 0.169, of 0 ms 0.0075
Cell13: 53 spikes/s; intervals of 1 ms or less 0.054, of 0 ms 0.0000
Cell29: 47 spikes/s; intervals of 1 ms or less 0.000, of 0 ms 0.0000
Cell55: 38 spikes/s; intervals of 1 ms or less 0.000, of 0 ms 0.0000
other 67 responses: rate up to 53 spikes/s, intervals of 1 ms or less 0.010 in the median, up to 0.100
spikes on the 16 channels of Cell77: [215916, 198903, 113447, 118569, 105310, 119276, 110755, 72544, 28080, 14730, 12364, 11284, 10578, 2826, 1275, 890]
[54s]

##### 14 
eye sampling (Hz): [60, 75] ; the paper's: 500
drift speed (deg/s), median over recordings; paper 1.515 +- 0.09, over 53 recordings that it does not name
                                median, frame to frame  median, over five samples  median, below 10 deg/s  mean, over five samples  mean, below 10 deg/s
recordings                                                                                                                                              
[... 126 more lines not kept]
```

**Agent calls Bash**

```bash
cd /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f336695d-b167-4848-83ba-9f4b1f83cd5d/tool-results/; sed -n 151,420p btjoesi3q.txt | cut -c1-330
```

```
seed +1000 partially_reproduced   [0.24 0.34 0.42]
seed +2000 not_reproduced         [0.21 0.34 0.45]
seed +3000 not_reproduced         [0.16 0.48 0.36]
seed +4000 partially_reproduced   [0.18 0.41 0.41]
direction difference 2 to 180 deg, overlap 0.00 to 0.83; all points inside the axes
[0s]

##### 45 ['claim:fig7a-flow-correlations']
held-out segments, lag 'peak': median error MO [0.15 0.12 0.03 0.03 0.04 0.03], ES [0.13 0.09 0.03 0.02 0.04 0.03], p [0.92 0.02 0.56 0.29 0.23 0.7 ]; ES better at p < 0.05 in 1 of 6; not_reproduced
held-out segments, lag 'kernel': median error MO [0.18 0.14 0.03 0.03 0.04 0.03], ES [0.16 0.11 0.03 0.03 0.03 0.03], p [0.68 0.01 0.84 0.35 0.08 0.99]; ES better at p < 0.05 in 1 of 6; not_reproduced
held-out segments, lag 'zero': median error MO [0.14 0.07 0.02 0.02 0.04 0.02], ES [0.12 0.05 0.02 0.02 0.03 0.02], p [0.82 0.01 0.3  0.51 0.18 0.36]; ES better at p < 0.05 in 1 of 6; not_reproduced
all data, lag 'peak': median error MO [0.15 0.11 0.02 0.02 0.03 0.02], ES [0.14 0.09 0.01 0.01 0.03 0.02], p [0.59 0.01 0.36 0.11 0.4  0.79]; ES better at p < 0.05 in 1 of 6; not_reproduced
all data, lag 'kernel': median error MO [0.18 0.12 0.02 0.03 0.02 0.02], ES [0.18 0.08 0.02 0.01 0.03 0.02], p [0.64 0.   0.53 0.35 0.34 0.84]; ES better at p < 0.05 in 1 of 6; not_reproduced
all data, lag 'zero': median error MO [0.16 0.05 0.01 0.01 0.01 0.01], ES [0.13 0.04 0.02 0.01 0.01 0.02], p [0.9  0.   0.41 0.71 0.5  0.5 ]; ES better at p < 0.05 in 1 of 6; not_reproduced
measured correlation at p < 0.05 on all data, lag 'peak', p from independent bins: units per component [24 23 22 18 14 16]; with any of the four nontranslational ones 25 of 27, with Bonferroni over the four 24
measured correlation at p < 0.05 on all data, lag 'peak', p from circular shifts  : units per component [22 22 18 14 12 13]; with any of the four nontranslational ones 22 of 27, with Bonferroni over the four 17
measured correlation at p < 0.05 on all data, lag 'kernel', p from inde
[... 174 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os,re
f=lambda p:{re.sub(r"\d+ ","",x.split('\n')[0],count=1):x for x in re.split(r'\n##### ',open(os.environ['TMPDIR']+p).read())[1:]}
a,b=f('/main.txt'),f('/main_dry.txt')
import difflib
for k in b:
    kk=[x for x in a if "'claim:" in k and k.split("'")[1] in x]
    if not kk: continue
    A=a[kk[0]].split('---> ',1)[-1].replace('---> ','').split('\n'); B=b[k].split('\n')[1:]
    A=[x for x in A if x.strip() and 'Warning' not in x and 'np.nanmean(c' not in x]; B=[x for x in B if x.strip()]
    d=[l[:230] for l in difflib.unified_diff(A,B,lineterm='',n=0) if not l.startswith(('---','+++','@@'))]
    if k.split("'")[1].split(':')[1] in ('fig5c-suppression-delayed','fig7a-flow-correlations','fig5b-circular-variance','fig5f-group-counts','fig8c-es-decodes-better','fig8c-nssup-no-further-gain','fig8d-gain-depends-on-type'): continue
    print('##',k); print('\n'.join(d))
E
```

```
## ['claim:methods-recordings']
+[0s]
## ['claim:subunit-formulation-equivalent']
-eq4rect: rank-sum p = 0.51; median LLx Eq. 3 0.1367, Eq. 4 0.1133 bits/spike; median paired difference 0.0105, signed-rank p = 9.2e-06; n = 67
+eq4rect: rank-sum p = 0.51; median LLx Eq. 3 0.1367, Eq. 4 0.1133 bits/spike; median paired difference 0.0105, signed-rank p = 8.7e-06; n = 67
-seed +4000 reproduced             [0.95]
+seed +4000 reproduced             [0.94]
+[0s]
## ['claim:suppression-improves-most']
+[0s]
## ['claim:best-model-likelihood-gain']
-zero O1 b, reference O2 a, mean  : both, DS, NS = [20.08 16.52 22.21] %, within tolerance 2 of 3
+zero O1 b, reference O2 a, mean  : both, DS, NS = [20.08 16.52 22.2 ] %, within tolerance 2 of 3
-zero O1 a, reference O2 b, mean  : both, DS, NS = [77.47 40.61 32.88] %, within tolerance 0 of 3
+zero O1 a, reference O2 b, mean  : both, DS, NS = [77.48 40.61 32.88] %, within tolerance 0 of 3
+[0s]
## ['claim:fig5a-both-components-add']
-zero O1 a, reference O2 a: mean DS, NS, both = [15.53 10.72 30.7 ] %, median [12.08  9.7  23.16] %
-zero O1 b, reference O2 a: mean DS, NS, both = [10.51  8.25 20.08] %, median [10.33  7.47 18.81] %
-zero O1 a, reference O2 b: mean DS, NS, both = [47.37 46.7  77.47] %, median [ 9.22  6.87 17.98] %
[... 57 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/cui-2013; cat > $TMPDIR/dev/main_text.py <<'E'
rep(0,'''The two notebooks. This one fits the paper's four models to every unit on five random splits and tests the claims.
`fit_readings.ipynb` repeats the fit under the other readings of its open details (O3 b, O4 b, the fixation rule, the penalties).''','''The three notebooks. This one fits the paper's four models to every unit on five random splits and tests the claims.
`fit_readings.ipynb` repeats the fit under the other readings of its open details (O3 b, O4 b, the fixation rule).
`fit_checks.ipynb` checks the fit itself: the velocity field against the data set's script, the scale of the translation, the recovery of known
components, and the claims under other penalties.''')
put(4,src(4)+'''
- Flow amplitudes. The SD of the translation takes about six values, from 0.7 deg/s (Cell16 to Cell25) to 14 deg/s (Cell1 to Cell10), and the gradients are near 1, 2 or 5 per s. The description gives no unit or
  amplitude for `opticflows`. `fit_checks.ipynb` tests the scale on held-out spikes, and the section on responses left out, below, repeats the claims without the files of low translation.
''')
rep(10,'The spikes after the stimulus have','''Cell77 has about 200 spikes/s and 17% of its intervals are 1 ms or less (at most 10% in the other responses), so its spikes are not those of one well isolated unit. It is kept in the population, as the file is given as a unit, and the claims are repeated without it below.
The spikes after the stimulus have''')
rep(10,"for all models alike.","for all models alike. The claims are repeated without them below.")
put(14,'''
**Blocked, with part of it approximated.** The criterion blocks the microsaccade part when the eye position is coarser than 500 Hz, and the files have 60 or 75 Hz. The drift part asks for the speed outside microsaccades, which cannot be found here, and on 53 recordings that the paper does not name, so
what follows is an approximation and does not decide. The median speed over fixation is 1.55 degrees/s when the 53 recordings with most data kept are used and the trace is smoothed over five samples, within the paper's 1.515 +- 0.09. It is 1.48 to 1.79 for the medians under the other choices, and 1.80 to 2.05 for the means. Taking out
speeds above 10 degrees/s, a crude stand-in for saccades, changes the medians by 0.01 at most. The claim stays blocked for missing data.
'''+src(14)[src(14).index("\n## The fit"):])
rep(14,"and `fit_readings.ipynb` shows the reserved-data likelihood around them.","`fit_readings.ipynb` shows the reserved-data likelihood around them, and `fit_checks.ipynb` the claims.")
after(17,"markdown",'''
Only the spatial weights are bounded in sign, as in the paper; kernels and speed tunings are free. In 9 of the 27 units with both components the main lobe of the NS-Sup kernel raises the rate, although its weights are negative (6 to 11 units on each split), and this happens in 0 to 3 units for DS-Sup. Such an NS-Sup component is not a
suppression at its main lag. NS-Sup peaks later than 300 ms in 11 units. In 20 of the 43 units with DS-Sup in their best model, the tuning parameter b of excitation or DS-Sup is below 0.3, so that component is almost untuned and its preferred direction is poorly determined. These points bear on the latencies and on the groups below.
''')
rep(26,"so the outcome depends on the split.","so the outcome depends on the split, and it rests on one of eight ways to compute the percentage.")
rep(30,"0.94, and all are within tolerance.","0.94, and all are within tolerance: the claim would be reproduced on this split and on two of the other four. The outcome therefore rests on the choice to hold the rest fixed.")
put(32,'''
**Result: not reproduced.** Latency is that of the lobe of a kernel with the largest absolute value, as the sign of the kernels is free. The median lags have the paper's order (DS-Sup 11 ms and NS-Sup 74 ms after excitation), and the first is close to the paper's 12.6 ms. The lag of DS-Sup is not significant on this split (p = 0.18). On the other four splits it is (p < 0.05),
but on three of them the lag between DS-Sup and NS-Sup is not; on the fourth both are, which would be a partial reproduction, with NS-Sup 130 ms late.
The way the peak is taken does not rescue the claim. With the largest positive value, which times a smaller lobe when the main one is negative, or with peaks sought within 300 ms, it is not reproduced on any split. In the 18 units whose three main lobes have the sign of their component the median lags are 11.5 and 27.6 ms, both within tolerance of the paper's 12.6 and
25.5, but p = 0.054 and 0.2, and the other splits fail as well.
With a kernel of 24 lags (0 to 600 ms, the range the paper plots; reading O4 b, in `fit_readings.ipynb`) the claim is partially reproduced on this split, or reproduced if the largest positive value is used, and it is not reproduced on the other four splits with the main reading. The 40 lags are kept because the Methods state 40 parameters at 25 ms.

'''+src(32)[src(32).index("> `fig5d-nssup-farther`"):])
rep(34,'''Under the other readings of the fit (`fit_readings.ipynb`) the difference is not significant.''','''This result is fragile. Under the other readings of the fit on the same split (24 lags, sparseness per unit, no fixation rule; `fit_readings.ipynb`) the difference is not significant, so with 24 lags the claim would not be reproduced; there it holds on two of the five splits, as here. It holds under other penalty strengths (`fit_checks.ipynb`).''')
rep(38,"On two splits the two outer bins","Leaving out the units whose DS-Sup or excitation is almost untuned (b below 0.1, 0.3 or 0.5) leaves 5, 3 and 1 antagonistic units, so poorly determined directions do not hide an antagonistic group. On two splits the two outer bins")
rep(42,"The groups are small.","The groups are small, and the fit is poor at finding NS-Sup beside antagonistic DS-Sup: with both put into simulated responses, the model with both is selected in 1 of 8 (`fit_checks.ipynb`). A low count here is weak evidence against the paper.")
put(44,'''
**Result: not reproduced.** On the held-out segments the full model predicts the correlation better for vertical translation only (p = 0.01 to 0.02), under all three lags between flow and response; none to two of six components on the other splits, under any reading. On all the data, the other reading of the criterion, it is again one of six at every lag. The median errors of the two models
for the four nontranslational components are within about 0.01 of each other.
This is not for want of selectivity in the measured responses. At the lag of the excitatory kernel's peak, 25 of the 27 units have a correlation with a nontranslational component at p < 0.05 on all the data when bins are taken as independent, and 22 when the null comes from circular shifts of the response.

'''+src(44)[src(44).index("> `fig7b-mo-es-diverge`"):])
rep(48,"**Result: reproduced.**","**Result: reproduced, on this split only.**")
rep(48,"This is fragile.","This is not a firm result.")
rep(50,"**Result: partially reproduced.**","**Result: partially reproduced, on this split only.**")
s=src(52); k=s.index("> `fig8c-nssup-no-further-gain`")
put(52,'''
**Result: reproduced.** With Poisson noise in the responses (reading b) the full ES model has the lower error for vx, vy and vz (1.83, 1.80 and 11.6% against 2.05, 2.00 and 13.3% of the range, all p < 0.01). This holds on four of five splits; on the other it holds for vz only. Reading (b) is
adopted because it is the only one of the three with errors near the size the paper plots (about 4 to 6%): the noiseless training error is zero, and 200 cells fitted without noise to 200 motions, 201 parameters to 200 points, give errors of 23 to 399% on held-out motions, which say nothing about the models. A decoder fitted to 1000 motions without noise
shows no advantage of the ES model.
The error of reading (b) is measured on the motions the decoder was fitted to. Tested on other motions, with noise in both, the full model is still better in all three dimensions (2.22, 2.14 and 13.5% against 2.55, 2.43 and 14.8%), so the result does not come from testing on the training motions; it does need the noise. The count window of 1 s and the 10 repeats of each motion are
choices of this attempt, not of the paper: windows of 0.25 and 4 s and 3 or 30 repeats give the same outcome, and so does the grid read upside down, as `GetVelField.m` returns it.

'''+s[k:])
s=src(54); k=s.index("> `fig8d-gain-depends-on-type`")
put(54,'''
**Result: not reproduced.** In the adopted reading the full model has 6 to 7% less error than the model with DS-Sup only. The difference is significant for vz (p < 0.01) and has p = 0.06 and 0.05 for vx and vy; the criterion asks for no significant gain in any dimension. It has less error for at least one dimension on every split. The paper's Figure 8C also draws a lower median for vz with the full model (about 4.4 against 4.9), which its
text does not discuss.
The outcome rests on how a constant motion drives the kernels, which the paper does not say. Here the motion lasts as long as the kernel, so the gain is the kernel's sum, in keeping with the constant samples of Figure 7. If the response is read at the kernel's peak, the full model has more error for vx and vy and no significant gain for vz, and the claim would be reproduced. Other count windows, numbers of repeats and a test on other motions with noise leave the outcome as it is; without noise the full model has no lower error.

'''+s[k:])
rep(56,"smaller for orthogonal ones (10, 13 and 7%)","smaller for orthogonal ones (9, 12 and 6%)")
rep(56,"Only 4 antagonistic units","No other reading of the decoding changes the outcome. Only 4 antagonistic units")
rep(58,"on every split. A decoder","on every split. This is close to built in, as the thresholds and the decoder are set for the object at the centre. A decoder")
NEW[59].insert(0,dict(cell_type="markdown",id="r1-md-59",metadata={},source='''No unit fits the description in all of its parts, so the example neuron is not identified.

## How far the outcomes depend on the responses used and on the split

The first cell repeats the claims, on the first split, without the responses that the data check puts in doubt: Cell77, whose spikes are not those of a single unit; the five files with a stimulus block shown twice, where a test segment can have its twin in the fitted data; and the 15 files with a translation SD of 3.5 deg/s or less. The second lists the outcomes on the five splits.
'''.splitlines(True)))
after(59,"markdown",'''
Leaving out Cell77 changes no outcome. Without the files with a repeated block, `fig7b-dssup-drives-divergence` is partially reproduced. Without the files of low translation, `fig8c-nssup-no-further-gain` is reproduced (19 units with both components in place of 27).

Eight tested claims have the same outcome on all five splits, besides `methods-recordings`, which uses none. The others should not be taken as firm. For `fig7b-dssup-drives-divergence` and `fig7c-mo-follows-translation` the first split is the most favourable of the five, and `fig5d-nssup-farther` holds on two.
''')
s=src(60)
s=s.replace("No unit fits the description in all of its parts, so the example neuron is not identified.\n\n","")
for a,b in (("| `fig5c-suppression-delayed` | Not reproduced |","| `fig5c-suppression-delayed` | Not reproduced (depends on the random split) |"),
 ("| `fig7b-dssup-drives-divergence` | Reproduced (depends on the random split) |","| `fig7b-dssup-drives-divergence` | Reproduced (on the first split only) |"),
 ("| `fig7c-mo-follows-translation` | Partially reproduced (depends on the random split) |","| `fig7c-mo-follows-translation` | Partially reproduced (on the first split only) |"),
 ("| `fig5d-nssup-farther` | Reproduced (depends on the random split) |","| `fig5d-nssup-farther` | Reproduced (on two of five splits) |"),
 ("NS-Sup is not tuned for direction and lies farther out. Opponent DS-Sup overlaps excitation most. The MO and ES models diverge as nontranslational flow is added.","NS-Sup is not tuned for direction. Opponent DS-Sup overlaps excitation most. The MO and ES models diverge as nontranslational flow is added. These hold on all five splits. That NS-Sup lies farther out holds on two."),
 ("the latencies do not separate, and","DS-Sup lags excitation on four of five splits but NS-Sup is not reliably later than DS-Sup, and"),
 ("The code is new; the paper links none.","The code is new; the paper links none. Kernels are free in sign, and a third of the NS-Sup components raise the rate at their main lag, so what is called NS-Sup here is not always a suppression."),
 ("two of these the same ones, and five have one stimulus block twice.","two of these the same ones, five have one stimulus block twice, and the spikes of Cell77 are not those of a single unit.")):
    assert s.count(a)==1,a; s=s.replace(a,b)
put(60,s)
E
python3 $TMPDIR/dev/mk_main.py && python3 $TMPDIR/nb.py reproduce_cui_2013.ipynb | sed -n '/How far the outcomes/,$p' | head -120; date -u
```

```
## How far the outcomes depend on the responses used and on the split

The first cell repeats the claims, on the first split, without the responses that the data check puts in doubt: Cell77, whose spikes are not those of a single unit; the five files with a stimulus block shown twice, where a test segment can have its twin in the fitted data; and the 15 files with a translation SD of 3.5 deg/s or less. The second lists the outcomes on the five splits.


##### 64 code ['left-out']
# The claims with some responses left out, on the split of the claim's seed (no refit).
OUT = {"none": [], "Cell77, not a single unit": [77], "repeated stimulus block": [6, 11, 13, 14, 15], "translation SD of 3.5 or less": list(range(11, 26))}
with ProcessPoolExecutor(4) as ex:
    E = dict(zip(OUT, ex.map(C.evaluate, [([r for r in FITS[0] if r["cell"] not in v], 0) for v in OUT.values()])))
short = {C.REP: "reproduced", C.PART: "partial", C.NOT: "not"}
tab = pd.DataFrame({n: {c: short[e[c][0]] for c in e if c not in ("null", "latency", "cv alternated")} for n, (_, e) in E.items()})
print("units with both components:", {n: int(S.Pop([r for r in FITS[0] if r["cell"] not in v]).both.sum()) for n, v in OUT.items()})
print("outcome of each claim with these responses left out:")
print(tab.to_string())
print("claims whose outcome changes:", {n: tab.index[tab[n] != tab["none"]].tolist() for n in list(OUT)[1:]})

##### 65 code ['by-split']
# The outcome of every claim on each of the five splits. The first column decides.
tab = pd.DataFrame({f"+{k}": {c: short[e[c][0]] for c in E["none"][1] if c not in ("null", "latency", "cv alternated")} for k, e in {0: E["none"][1], **SEEDS}.items()})
[... 56 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/dev/main_text.py'; s=open(p).read()
for a,b in (("Eight tested claims have","Nine tested claims have"),("without noise the full model has no lower error.\n","without noise the full model has no significantly lower error.\n"),("No other reading of the decoding changes","No other reading of the decoding printed above changes")):
    assert s.count(a)==1,a; s=s.replace(a,b)
open(p,'w').write(s)
p=os.environ['TMPDIR']+'/dev/checks_cells.py'; s=open(p).read()
T={"@FIELD@":'''
`field` in `mtflow.py`, which every fit uses, equals the output of `GetVelField.m` before its last block, to rounding (1e-5 deg/s), and equals the final output when its rows are flipped too. So the flow is centred on the moving aperture, the aperture centre is relative to the centre of the grid, and components 3 to 6 are velocity gradients per degree, in the order
expansion, rotation, shear 1, shear 2.

The last block of the script flips the grid from top to bottom but leaves the vertical velocity as it is. In the output, as `PlotSpatialk.m` draws it, a pure expansion then moves down above the centre and out to the sides, which is a shear. The files do not say which orientation is the one on the screen. The fits here do not depend on it, because each grid point has its own weight and a flip only renames the
points. The decoding of Figure 8 does, as it simulates an expansion; the main notebook shows it both ways.

The README of the data adds nothing: it does not mention the multisite files, the spikes after the stimulus or the units of the fields.
''',"@SCALE@":'''
No factor of 3 or more improves the prediction in any group: the median change is negative at x3 and x10 in all six. For the four groups with a translation SD of 5 deg/s or more, removing the translation makes the prediction worse in the median, so the recorded translation is informative at about its recorded scale. This is not a sharp test in every file: in the group of 5 deg/s, x10 is better in 7 of 17.

Cell16 to Cell25 differ. Their translation SD is 0.7 deg/s, ten times below that of Cell26 to Cell29. Multiplying it by ten makes the prediction worse in all ten, so a missed factor of ten is not the reason. But multiplying it by 0.3 makes it better in all ten, and removing it does so in nine. The recorded translation adds nothing to the prediction there, and the data do not say why. The main notebook repeats the claims
without Cell11 to Cell25.
''',"@KNOWN@":'''
The fit recovers opponent DS-Sup, antagonistic DS-Sup alone, and orthogonal DS-Sup with NS-Sup: the right model is selected in all 24 responses, and the direction group is right in all 24.

It does not recover antagonistic DS-Sup together with NS-Sup. The model with both is selected in 1 of 8 responses and the one with DS-Sup only in the other 7. When the model with both is fitted all the same, DS-Sup loses its tuning (b below 0.3 in 7 of 8), the correlation of its weights with the true ones falls to 0.52 in the median, and the lag of NS-Sup is 144 ms in the median and up to 458 ms, where 30 ms was put in. The
direction group is still right in 7 of 8. The two suppressions trade against each other, since a wide antagonistic component does much of the work of an untuned one.

So the low share of antagonistic units with NS-Sup (`fig6a-antagonistic-with-nssup`), and long NS-Sup latencies in such units (`fig5c-suppression-delayed`), can come from the fit. The low count of antagonistic units (`fig5f-group-counts`) is less easily explained this way, as the group was recovered in 15 of 16. This is one set of sizes, places and strengths, on eight stimuli: it shows a risk, not a rate. Whether the
paper's own fit has it cannot be told.
''',"@SETTINGS@":'''
Same outcome under all eight changes: `suppression-improves-most`, `fig5c-suppression-delayed`, `fig5d-nssup-farther`, `fig5e-nssup-more-dispersed`, `fig5f-group-counts`, `fig5f-opponent-overlaps`, `fig7a-flow-correlations` and `decoding-degrades-off-center`. No way to take the peak of the kernels reproduces `fig5c-suppression-delayed` under any of them.

The outcome changes under at least one: `best-model-likelihood-gain` (partial in four), `fig5a-both-components-add` (reproduced in one), `fig6a-antagonistic-with-nssup` (reproduced in two), `fig7b-mo-es-diverge` (reproduced in five), `fig7b-dssup-drives-divergence` (reproduced in two only), `fig7c-mo-follows-translation` (not reproduced in three), `fig8c-es-decodes-better` (partial in two),
`fig8c-nssup-no-further-gain` (reproduced in one) and `fig8d-gain-depends-on-type` (partial in three). These rest on the penalty strengths, which the paper does not give, as well as on the split.

With 30 rounds every fit converges, where 13% of the fits stop at the limit of 8. Two outcomes differ from the main fit, `fig7b-mo-es-diverge` (reproduced) and `fig7b-dssup-drives-divergence` (not reproduced). Bounding the speed tunings at zero leaves 8 NS-Sup components with a main lobe that raises the rate, against 9, so the free sign of the kernel is what allows it.
'''}
for k,v in T.items():
    assert s.count("md('''"+k+"''')")==1; s=s.replace("md('''"+k+"''')","md(r'''"+v+"''')")
open(p,'w').write(s)
open(os.environ['TMPDIR']+'/dev/fr_text.py','w').write(r"""
S=lambda i:"".join(c[i]["source"])
rep(0,"- `lags to 600 ms`: O4 b, 24 lags.","- `lags to 600 ms`: O4 b, 24 lags. This reading is run on all five splits.")
rep(0,"this one shows how far they depend on the choice.","this one shows how far they depend on the choice. `fit_checks.ipynb` shows the claims under other penalty strengths.")
rep(5,"so the predictions do not single out a value.","so the predictions do not single out a value. What the strengths do to the claims is in `fit_checks.ipynb`.")
s=S(8)
s=s.replace("- `fig5c-suppression-delayed` is reproduced with 24 lags: median lags of 12 and 32 ms, both comparisons at p < 0.05. The Methods give the kernel 40 parameters at 25 ms, which is 1 s, so the main notebook keeps 40 lags; Figures 2E and 3D plot 600 ms.",
"- `fig5c-suppression-delayed` is partially reproduced with 24 lags on the first split: both comparisons have p < 0.05, but NS-Sup lags by 86 ms. If each kernel is timed at its largest positive value, even where its main lobe is negative, the lags are 12 and 32 ms and the claim is reproduced. Neither holds on the other splits: with the main reading all four give no reproduction, because NS-Sup is not significantly later than DS-Sup (p = 0.06 to 0.73), and with the largest positive value three do and one is partial. DS-Sup lags excitation at p < 0.05 on all five. The Methods give the kernel 40 parameters at 25 ms, which is 1 s, so the main notebook keeps 40 lags; Figures 2E and 3D plot 600 ms.")
s=s.replace("- `fig5d-nssup-farther` holds with the main fit only.","- `fig5d-nssup-farther` holds with the main fit only on this split. With 24 lags it holds on two of the five splits, as many as with 40 lags.")
s=s.replace("- `best-model-likelihood-gain`, against the excitation-only model, is reproduced under the three variants and partially with the main fit.","- `best-model-likelihood-gain`, against the excitation-only model, is reproduced under the three variants, and with 24 lags on all five splits; with the main fit it is partial on this split against that reference, and reproduced against the sign-free one.")
assert "partially reproduced with 24 lags on the first" in s and "as many as with 40" in s and "on all five splits; with" in s
put(8,s)
""")
E
sed -i 's/^c.insert(8,new)/c.insert(8,new)/' $TMPDIR/dev/mk_fr.py
sed -n '/^best-model/,/^$/p' $TMPDIR/fr_dry.txt | head; grep -n "sign-free reference" fit_readings.ipynb | head -3
for f in main fr checks; do python3 $TMPDIR/dev/mk_$f.py || echo FAIL $f; done
cat > $TMPDIR/dev/ov.py <<'E'
import sys,os; sys.path.insert(0,os.path.abspath('.')); sys.path.insert(0,os.environ['TMPDIR']+'/dev')
import cache,pickle,mtsim as S,mtclaims as C
for n in ("m0","sparse100","sparse10","kernel30","kernel3000","speed30","speed3000","maxit","pos","sparse"):
    P=S.Pop(pickle.load(open(cache.D+n+".pkl","rb"))); print(n,C.opponent_overlaps(P), C.best_gain(P)[0])
E
../../executed/cui-2013/.venv/bin/python $TMPDIR/dev/ov.py; grep -n "_ov\|—" *.ipynb *.py README.md | head; date -u
```

```
best-model-likelihood-gain
   main                 reproduced             [15.24  8.73  7.41]
   lags to 600 ms       reproduced             [16.46 11.17 18.01]
   sparseness per unit  reproduced             [16.98  8.45  7.07]
   no fixation rule     reproduced             [15.89  7.48  8.62]

best-model-likelihood-gain
   seed +0    reproduced             [16.46 11.17 18.01]
   seed +1000 reproduced             [14.04 11.77  8.63]
   seed +2000 reproduced             [16.07  8.68 11.  ]
187:    "The sign-free reference (O2 b) is fitted in the main notebook only, so `best-model-likelihood-gain` and `fig5a-both-components-add` are judged here against the excitation-only model alone.\n",
entries/cui-2013/mtsim.py:41: RuntimeWarning: invalid value encountered in scalar divide
  return d / a.sum() if norm else d
entries/cui-2013/mtsim.py:46: RuntimeWarning: invalid value encountered in scalar divide
  return float(np.abs(we * ws).sum() / (np.linalg.norm(we) * np.linalg.norm(ws)))
entries/cui-2013/mtsim.py:257: RuntimeWarning: divide by zero encountered in divide
  return 100 * (self.L[:, 1:] - r[:, None]) / (r if zero == "mo" else self.L[:, 3])[:, None]
m0 ('reproduced', array([0.24752525, 0.30336093, 0.43767361])) reproduced
sparse100 ('reproduced', array([0.05869309, 0.0020151 , 0.32649106])) reproduced
sparse10 ('reproduced', array([0.39538868, 0.3552888 , 0.57919222])) partially_reproduced
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/dev/checks_cells.py'; s=open(p).read()
a="The outcome changes under at least one: `best-model-likelihood-gain` (partial in four), "; assert s.count(a)==1
s=s.replace(a,"The outcome changes under at least one: `best-model-likelihood-gain` (partial with the main fit and four of the changes and reproduced with the other four, judged here against the excitation-only model alone, as the sign-free reference of the main notebook is not refitted), ")
open(p,'w').write(s)
p='README.md'; s=open(p).read()
def R(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
R("lags excitation | Not reproduced |","lags excitation | Not reproduced (depends on the random split) |")
R("lies farther out | Reproduced (depends on the random split) |","lies farther out | Reproduced (on two of five random splits) |")
R("drives the divergence | Reproduced (depends on the random split) |","drives the divergence | Reproduced (on the first of five random splits only) |")
R("follows translation more | Partially reproduced (depends on the random split) |","follows translation more | Partially reproduced (on the first of five random splits only) |")
i=s.index("Checks made:"); print(s[i:])
s=s[:i]+'''Outcomes marked as depending on the random split are not firm: the claim's own seed decides, and other splits of the
data give another outcome. Kernels are free in sign, as in the paper, and in 9 of 27 units the main lobe of the NS-Sup
kernel raises the rate. In simulated responses the fit misses NS-Sup when it comes with antagonistic DS-Sup (7 of 8),
which weakens the test of `fig6a-antagonistic-with-nssup`.

Checks made: the counts of files, refresh rates and durations against the Methods; `spkbinned` against
`spkt` in every file; duplicated responses, stimuli and spikes; intervals between spikes; the spikes outside the stimulus
for a 5-s period; the velocity field against `GetVelField.m`; the scale of the translation; the recovery of known
components; every fitted claim on five random splits and without doubtful files; and the fit under other readings (kernel
to 600 ms, sparseness per unit, no fixation rule), penalty strengths and limits of the alternation.

- `reproduce_cui_2013.ipynb`: the claims, and the problems found in the files. About 45 minutes on four cores.
- `fit_readings.ipynb`: the fit under the other readings of the paper. About 35 minutes.
- `fit_checks.ipynb`: checks of the fit, made in reply to the first verification round. About 40 minutes.
- `mtflow.py`, `mtsim.py`, `mtclaims.py`, `mtchecks.py`: loading and fitting, measures and simulations, the criteria, and
  the checks.

The fits repeat to about four digits between machines. The decoding errors of Figure 8 move by up to about 0.1 points for
vx and vy, because tiny differences in the rates change the Poisson draws.
'''
open(p,'w').write(s)
p='entry.yaml'; s=open(p).read()
R("  runtime_minutes: 40\n","  runtime_minutes: 45\n"); R("  runtime_minutes: 22\n","  runtime_minutes: 35\n- path: fit_checks.ipynb\n  title: Checks of the fit for Cui et al. (2013)\n  runtime_minutes: 42\n")
R("- mtclaims.py\n","- mtclaims.py\n- mtchecks.py\n")
open(p,'w').write(s)
E
python3 $TMPDIR/dev/mk_checks.py; cd ../..; which python; python tools/entry.py check entries/cui-2013; git status --short | head; date -u
```

```
Checks made: the counts of files, refresh rates and durations against the Methods; `spkbinned` against
`spkt` in every file; duplicated responses, stimuli and spikes; the spikes outside the stimulus for a 5-s
period; every fitted claim on five random splits; and the fit under other readings (kernel to 600 ms,
sparseness per unit, no fixation rule).

- `reproduce_cui_2013.ipynb`: the claims, and the problems found in the files. About 40 minutes on four cores.
- `fit_readings.ipynb`: the fit under the other readings of its open details. About 20 minutes.
- `mtflow.py`: loading the files, the fixation rule, the velocity field and the fit. Other notebooks on this
  data set can import it. Import it before numpy, as it limits each process to one thread.
- `mtsim.py`: the measures of the components, the simulated flow and the decoder.
- `mtclaims.py`: the criterion of each claim.

/opt/hostedtoolcache/Python/3.13.18/x64/bin/python
/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/nbformat/validator.py:434: DuplicateCellId: Non-unique cell id 'r1-03-59' detected. Corrected to '3f155173'.
  _validate(nbdict, ref, version, version_minor, relax_add_props)
/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/nbformat/validator.py:434: DuplicateCellId: Non-unique cell id 'r1-03-59' detected. Corrected to 'a49bab49'.
  _validate(nbdict, ref, version, version_minor, relax_add_props)
/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/nbformat/validator.py:434: DuplicateCellId: Non-unique cell id 'r1-03-59' detected. Corrected to 'f5a0dd0f'.
  _validate(nbdict, ref, version, version_minor, relax_add_props)
/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/nbformat/validator.py:434: DuplicateCellId: Non-unique cell id 'r1-03-59' detected. Corrected to 'b0810037'.
[... 63 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/cui-2013 && sed -i 's/id=f"r1-{len(NEW):02d}-{i}"/id=f"r1-{sum(map(len,NEW.values())):02d}-{i}"/' $TMPDIR/dev/mk_main.py && python3 $TMPDIR/dev/mk_main.py && python3 - <<'E'
import json
for n in ("reproduce_cui_2013","fit_checks","fit_readings"):
    ids=[c.get("id") for c in json.load(open(n+".ipynb"))["cells"]]; assert len(ids)==len(set(ids)),n
p='README.md'; s=open(p).read()
a="- `mtflow.py`, `mtsim.py`, `mtclaims.py`, `mtchecks.py`: loading and fitting, measures and simulations, the criteria, and\n  the checks.\n"; assert a in s
s=s.replace(a,'''- `mtflow.py`: loading the files, the fixation rule, the velocity field and the fit. Other notebooks on this
  data set can import it. Import it before numpy, as it limits each process to one thread.
- `mtsim.py`: the measures of the components, the simulated flow and the decoder.
- `mtclaims.py`: the criterion of each claim.
- `mtchecks.py`: the script's velocity field, the scale test and the simulated responses of `fit_checks.ipynb`.
''').replace("The fits repeat to about four digits between machines.","The fits repeat to about three digits between machines.")
open(p,'w').write(s)
E
cd ../.. && python tools/entry.py all entries/cui-2013 2>&1 | tail -15; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/rec.py <<'E'
import yaml
p="attempts/cui-2013-01.yaml"
import subprocess
d=yaml.safe_load(subprocess.check_output(["git","show","HEAD:"+p]))
O={o["claim"]:o for o in d["outcomes"]}
def note(c,a,b=None):
    n=O[c]["notes"]
    if b is None: O[c]["notes"]=n.rstrip()+" "+a
    else:
        assert n.count(a)==1,(c,a); O[c]["notes"]=n.replace(a,b)
# shared deviation
for o in d["outcomes"]:
    for i,x in enumerate(o.get("deviations",[])):
        if x.startswith("The penalty strengths"):
            a="fit_readings.ipynb shows other strengths and sparseness chosen per unit."
            assert a in x
            o["deviations"][i]=x.replace(a,"fit_readings.ipynb shows the predictions under other strengths and the claims with sparseness chosen per unit, and fit_checks.ipynb the claims with each strength changed up and down.")
SIGN="Kernels and speed tunings are free in sign, as the Methods bound only the spatial weights (Modeling of MT neurons). In 9 of 27 units the main lobe of the NS-Sup kernel raises the rate. Assumed; fit_checks.ipynb shows the fit with speed tunings bounded at zero."
for c in ("fig5c-suppression-delayed","fig5f-group-counts","fig6a-antagonistic-with-nssup"):
    O[c]["deviations"].insert(1,SIGN)
O["fig5c-suppression-delayed"]["deviations"].insert(0,"Latency is taken at the lobe of a kernel with the largest absolute value. The Methods (Measurement of the properties of suppressive components, last paragraph) say the peak and do not say what is done when the main lobe is negative. Assumed; the largest positive value, peaks within 300 ms, and units whose main lobes all have the sign of their component are shown.")
note("methods-exclusions","The M1 half was run on the 68 responses and does not decide.")
O["methods-fixational-eye-movements"]["notes"]="Eye position is at 60 or 75 Hz, not at the 500 Hz of the Methods, so the criterion blocks the microsaccade part. The drift part asks for speed outside microsaccades, on 53 recordings the paper does not name, and can only be approximated. For the 53 recordings with most data kept, smoothed over five samples, the median speed is 1.55 degrees/s, within 1.515 +- 0.09. Other choices of recordings and smoothing give medians of 1.48 to 1.79 and means of 1.80 to 2.05."
note("subunit-formulation-equivalent","0.87 and 0.95 on the other splits","0.87 and 0.94 on the other splits")
note("suppression-improves-most","The outcome is the same under other penalty strengths and with 24 lags.")
note("best-model-likelihood-gain","The claim holds under one of eight ways to compute the percentage. Against the excitation-only model it is partially reproduced on this split, and it is reproduced on all five splits with 24 lags.")
note("fig5a-both-components-add","15.5, 10.7 and 30.7% in the first reading","15.5, 10.7 and 30.7% in the first reading"); O["fig5a-both-components-add"]["measured"]=[15.51,10.72,30.7]
note("fig5b-circular-variance","The outcome is the same on the other splits.","The outcome is the same on the other splits. With the refinement in turn the claim would be reproduced on this split and on two of the other four, so the outcome rests on the choice to hold the rest fixed.")
o=O["fig5c-suppression-delayed"]; o["measured"]=[11.25,73.75]; o["seed_sensitive"]=True
o["notes"]="DS-Sup lags excitation by a median of 11.3 ms (mean 22.7) and NS-Sup by 73.8 ms (mean 199.6). Excitation against DS-Sup has p = 0.18, DS-Sup against NS-Sup p = 0.004. On the other splits the medians are 12.1 and 72.4, 18.5 and 50.4, 14.5 and 129.9, and 24.0 and 49.8 ms; excitation against DS-Sup has p < 0.05 on all four, and DS-Sup against NS-Sup only on the third, which is partially reproduced. With the largest positive value of each kernel (11.3 and 48.8 ms) or peaks within 300 ms the claim is not reproduced on any split. In the 18 units whose main lobes all have the sign of their component the medians are 11.5 and 27.6 ms, within tolerance, with p = 0.054 and 0.2. With a kernel of 24 lags, to the 600 ms the figures plot (O4 b), it is partially reproduced on this split (11.9 and 85.8 ms), or reproduced with the largest positive value (11.9 and 32.4 ms), and not reproduced on the other four with the main reading (fit_readings.ipynb). No change of the penalties reproduces it (fit_checks.ipynb)."
note("fig5d-nssup-farther","Under the other readings of the fit the difference is not significant.","Under the other readings of the fit on this split (24 lags, sparseness per unit, no fixation rule) the difference is not significant; with 24 lags it is reproduced on two of the five splits. It holds under every penalty strength tried on this split.")
note("fig5e-nssup-more-dispersed","It is not reproduced under any reading, penalty strength or split.")
note("fig5f-group-counts","In 20 of the 43 units the tuning parameter b of excitation or DS-Sup is below 0.3, so the preferred direction is poorly determined; without units below 0.1, 0.3 or 0.5 the antagonistic share is 0.14, 0.13 and 0.06.")
note("fig6a-antagonistic-with-nssup","The test is weak. In simulated responses with both antagonistic DS-Sup and NS-Sup the model with both is selected in 1 of 8 (fit_checks.ipynb), so the fit can miss the NS-Sup the claim is about.")
note("fig7a-flow-correlations","It is 1 or 2 of 6 on the other splits.","It is 0 to 2 of 6 on the other splits, over all readings. On all the data, the other reading of the criterion, it is again 1 of 6 at every lag. At the lag of the kernel's peak, 25 of the 27 units have a measured correlation with a nontranslational component at p < 0.05 taking bins as independent, and 22 against circular shifts.")
note("fig7b-mo-es-diverge","The outcome also changes with the penalty strengths, and it is reproduced when the alternation runs to convergence (fit_checks.ipynb).")
note("fig7b-dssup-drives-divergence","This is fragile.","This is not a firm result, as this split is the most favourable of the five.")
note("fig7b-dssup-drives-divergence","It is not reproduced when the alternation runs to convergence, and it is partially reproduced without the five files with a repeated stimulus block.")
note("fig7c-mo-follows-translation","This split is the most favourable of the five.")
O["fig8c-es-decodes-better"]["notes"]="Errors for vx, vy and vz of 1.83, 1.80 and 11.64% of the range with the full models against 2.05, 2.00 and 13.25% with the MO models, all p < 0.01. On the other splits, 1.68, 1.80, 10.87 against 1.70, 1.79, 12.42 (partially reproduced, vz only); 1.98, 2.04, 10.10 against 2.22, 2.20, 12.53; 1.72, 1.76, 11.42 against 2.09, 2.15, 13.42; and 1.63, 1.57, 10.86 against 1.92, 1.81, 12.27 (reproduced). It holds under reading (b) only. Without noise there is no advantage on held-out motions, whether 200 or 1000 motions are fitted. With noise in both, it also holds on held-out motions (2.22, 2.14, 13.49 against 2.55, 2.43, 14.77). Count windows of 0.25 and 4 s and 3 or 30 repeats give the same outcome."
O["fig8c-nssup-no-further-gain"]["notes"]="The full models have 7.1, 7.1 and 5.6% less error for vx, vy and vz than the models with only DS-Sup (p = 0.06, 0.05 and below 0.01). On the other splits the full model is better for at least one dimension too. The outcome rests on the gain. If the response is read at the kernel's peak in place of its sum, the full model is not better (-4.3, -6.5, 1.0%), and the claim would be reproduced. It would also be reproduced without the 15 files of low translation, and with a stronger sparseness penalty. Without noise the full model is not significantly better. The medians in the paper's Figure 8C for vz are also lower for the full model (about 4.4 against 4.9)."
n=O["fig8d-gain-depends-on-type"]["notes"]
O["fig8d-gain-depends-on-type"]["notes"]="The reduction of the error for vx, vy and vz is -22, -25 and 4% for antagonistic (4 units), 9, 12 and 6% for orthogonal (13) and 45, 47 and 20% for opponent units (10). On the other splits, in the same order, 5, 6, 18; -42, -42, 0; 23, 19, 15 (not reproduced); -14, -11, 18; 38, 40, 19; 3, 8, 19 (not reproduced); 30, 33, 14; 31, 31, 15; -2, -1, 13 (partially reproduced); and -36, -33, 1; 19, 19, 10; 21, 24, 14 (not reproduced). The antagonistic group is too small for a firm result. Three of the changes of the penalties make it partially reproduced."
o=O["decoding-degrades-off-center"]
o["notes"]="With the decoder fitted at the centre and the object 5 degrees away, the errors for vx rise from 2.1 to 8.0% (MO) and from 1.9 to 10.0% (full), and those for vz from below 14% to about 115%. All six comparisons have p < 0.05 at 5 and at 10 degrees, on every split. This is close to built in, as the decoder and the thresholds are set at the centre. A decoder fitted at the new position is worse in 2 of 6 comparisons at 5 degrees and in 6 of 6 at 10."
GAIN="A constant motion drives each kernel by its sum, as for a stimulus that lasts as long as the kernel. The paper does not say. Assumed, in keeping with the constant samples of the Figure 7 simulation; the gain at the kernel's peak is shown."
for c in ("fig8c-es-decodes-better","fig8c-nssup-no-further-gain","fig8d-gain-depends-on-type","decoding-degrades-off-center"):
    L=O[c]["deviations"]; k=[i for i,x in enumerate(L) if x.startswith("Poisson noise of the count in 1 s")]; assert len(k)==1
    L[k[0]]=L[k[0]].replace("23 to 568%","23 to 399%")+" The 1-s window and 10 repeats of each motion are also choices of this attempt; other values give the same outcomes."
    assert "399" in L[k[0]]
    L.insert(k[0]+1,GAIN)
F=d["findings"]
i=[k for k,f in enumerate(F) if f["statement"].startswith("Temporal kernel.")][0]
a="while Figures 2E and 3D plot 600 ms, and fig5c-suppression-delayed is reproduced with the shorter range only."
assert a in F[i]["statement"]
F[i]["statement"]=F[i]["statement"].replace(a,"while Figures 2E and 3D plot 600 ms. Here fig5c-suppression-delayed is partially reproduced or reproduced with the shorter range on one split of five, and not reproduced with 40 lags on that split.")
NB="reproduce_cui_2013.ipynb"
F+= [dict(kind="other",about="data",statement="Cell77, and its copies Cell78 to Cell81, do not hold the spikes of one well isolated unit. The train has 215,916 spikes in 18 minutes, about 200 per second, with 17% of the intervals at 1 ms or less, where the other 67 responses have at most 10% and a median of 1%. The files give it as a unit like the others.",severity="major",notebook=NB,output="finding-cell77-multiunit"),
 dict(kind="other",about="data",statement="GetVelField.m, the data set's script that rebuilds the stimulus, flips the grid from top to bottom in its last step and leaves the vertical velocity as it is. In its output a pure expansion moves inwards along the vertical and outwards along the horizontal, which is a shear. Nothing says which orientation was on the screen, so the position and the vertical direction of a receptive field cannot both be read from its output.",severity="major",notebook="fit_checks.ipynb",output="finding-script-flip"),
 dict(kind="metadata_insufficient",statement="The description gives no unit or amplitude for opticflows. The SD of the translation is about 14, 8, 7, 5, 3.5 or 0.7 deg/s depending on the file. In Cell16 to Cell25, where it is 0.7, the recorded translation adds nothing to the prediction of held-out spikes, and scaling it down improves the prediction in all ten. Scaling it up by 3 or 10 makes it worse in all ten, so a factor of ten in the unit is not the reason.",severity="minor",notebook="fit_checks.ipynb",output="finding-translation-scale"),
 dict(kind="methods_unavailable",statement="Signs. Only the spatial weights are said to be bounded, so a component with negative weights can raise the rate where its kernel or speed tuning is negative. Here this happens at the main lobe of the NS-Sup kernel in 9 of 27 units, and it changes the latencies. Question for the authors, were kernels or speed tunings bounded in sign, and how was the latency of a kernel with a negative main lobe taken?")]
S={"r":"reproduced","p":"partially_reproduced","n":"not_reproduced","b":"blocked"}
V=[
("methods-recordings","p","Cell 11: 84 moving-aperture units, 73 at 60 Hz and a median of 18.02 min all match. The total (84 vs 102), the static/full-screen units (0 vs 18) and the repeats (0 vs 20) do not, because those data are not deposited. Only 68 responses are distinct.","No change of outcome. The README file of the data zip, which the report asked for, is printed in fit_checks.ipynb; it says nothing about the multisite files. The claims file gives this claim no rule for a partial outcome, as the report notes."),
("methods-exclusions","b","There are no M2 units, and 16 M1 responses are lost to duplicate files. The M1 half can be run on 68 responses, where the null model wins in 1 at split 0, and in 0 to 4 across splits (paper 2).","No change. The notes say that the M1 half was run and does not decide."),
("methods-fixational-eye-movements","b","Eye data are at 60 or 75 Hz, so microsaccades cannot be tested. The drift half can be approximated. (B9) The criterion blocks only the microsaccade part, but the notebook blocks the whole claim. Of the six drift values, 1.55 deg/s (53 most-kept recordings, smoothed) falls within 1.515 +- 0.09. The choice of 53 is the author's, and microsaccades are not removed.","The outcome stays blocked, as the drift speed is defined outside microsaccades, which cannot be found at this sampling. The notebook now separates the two parts, shows the drift speed for five choices of recordings, and with speeds above 10 deg/s taken out, and says which value falls within the paper's range."),
("subunit-formulation-equivalent","r","Cell 20: rank-sum p = 0.95 (signed f) and 0.51 (rectified f). The rectified variant is worse in the paired test (p = 9e-6), but that test does not decide.","No change."),
("fig2h-preferred-direction","b","No random-dot direction tuning.","No change."),
("fig3-example-neuron","b","The unit is not named, and cell 39 finds no unique match.","No change."),
("fig4a-explained-variance","b","No repeated-segment data.","No change."),
("fig4b-likelihood-improvement","b","The 20 recordings with repeats cannot be identified.","No change."),
("fig4c-metrics-correlate","b","Needs fig4a.","No change."),
("suppression-improves-most","p","Cell 21: 0.88 improved is within tolerance. The splits by type (0.40, 0.24, 0.24) are not. Same outcome in 5/5 splits, but not_reproduced with per-unit sparseness (0.77).","No change of outcome. fit_checks.ipynb adds other penalty strengths and an alternation run to convergence, all with the same outcome (B7, B13)."),
("best-model-likelihood-gain","r","Reproduced, weakly. Cell 22: only one of eight readings passes (O1b, O2b, median, with 15.2, 8.7, 7.4%). The plain reading gives 23.2, 10.1, 14.1%.","No change of outcome. The conclusion now says that it rests on one of eight ways to compute the percentage and on the split."),
("fig5a-both-components-add","p","Cell 23: both tests give p = 1.5e-8, which the selection builds in. No reading matches all three means.","No change."),
("fig5b-circular-variance","p","Cell 24: with the other parts held fixed, medians are 0.55, 0.56, 0.96. NS-Sup exceeds DS-Sup (p = 1e-7). The alternated refit (0.65, 0.66, 0.94) would be reproduced.","The alternated refit is now printed for all five splits. It would be reproduced on three. The outcome stays with the refit that holds the rest fixed, and the conclusion says that it rests on that choice."),
("fig5c-suppression-delayed","n","Not reproduced (main reading). Cell 25: E against DS-Sup p = 0.16, and the NS-Sup lag is 48.8 ms. Reading O4b reverses this, and the latency measure is unsafe (B1, B2). (B1) Latency is the argmax of a kernel whose sign is unconstrained, and a kernel whose largest lobe is negative is timed on a smaller positive lobe. The fig5c failure may therefore be an artefact.","The latency is now that of the lobe with the largest absolute value, and three other ways to take the peak are shown on every split, one of them in units whose main lobes all have the sign of their component. A table gives b, kernel minimum, maximum and sum, main-lobe sign and both latencies for each unit. The failure is not an artefact of the measure, as no way to take the peak reproduces the claim on any split with 40 lags. The 24-lag fit was run on all five splits. With it the claim is partially reproduced on the first (reproduced with the earlier measure) and not on the other four. The outcome stays, now marked seed_sensitive, as one other split is partially reproduced."),
("fig5d-nssup-farther","r","Reproduced, fragile. Cell 26: 1.18 vs 1.75, p = 0.002. Holds in 2/5 splits and in none of the three variant fits. Raw weights, as Eq. 10 is printed, give the opposite sign (p = 0.006).","No change of outcome. With 24 lags on all five splits it holds in two (B2), and it holds on the first split under six other penalty strengths. The main notebook now says that it does not hold on the first split with 24 lags, and the summary says two of five splits."),
("fig5e-nssup-more-dispersed","n","Cell 27: p = 0.095 (0.052 unscaled). 0/5 splits.","No change. The outcome is the same under every penalty strength tried and with 24 lags on five splits."),
("fig5f-group-counts","n","Cell 28: 8, 20 and 15 of 43. The 0-30 deg bin (5) is not above the inner bins. Partial in 2/5 splits. (B3) The groups use theta_p without looking at the tuning width b. When b is near 0, theta_p means nothing.","No change of outcome. The groups are now also given without units whose b is below 0.1, 0.3 or 0.5, which lowers the antagonistic share. Simulated responses give the right group in 31 of 32, and in 15 of 16 with antagonistic DS-Sup."),
("fig5f-opponent-overlaps","r","Cell 29: 0.44 against 0.25 and 0.30. 5/5 splits and all variants.","No change."),
("fig6a-antagonistic-with-nssup","n","Cell 30: 2/8 and 2/4, neither above half. Only 8 units; 1/5 splits passes. (B3) With antagonistic DS-Sup plus NS-Sup, all 4 seeds gave b of 0.05 to 0.21 and a DS-Sup centre on the wrong side. This was one parameter setting, so it shows a risk and not a rate.","The risk is confirmed in fit_checks.ipynb. With both components put into simulated responses on eight stimuli, the model with both is selected in one. The outcome stays, as the criterion gives it, and the conclusion now calls it weak evidence against the paper."),
("size-tuning-nssup-strength","b","No size tuning data.","No change."),
("opponent-below-baseline","b","No random-dot tuning or baseline.","No change."),
("fig7a-flow-correlations","n","Cell 31: 1 of 6 components at every lag reading. One listed reading was not run (B4). The required count of neurons with a significant nontranslational correlation is also missing.","Both are added. On all the data it is again 1 of 6 at every lag. 25 of 27 units have a nontranslational correlation at p < 0.05 with independent bins and 22 against circular shifts, at the lag of the kernel's peak."),
("fig7b-mo-es-diverge","p","Cell 32: rho = -0.38 and r = 0.93 pass. r = 0.607 just misses the 0.61 lower limit. No reading passes at split 0.","No change of outcome. The notes add that it also changes with the penalties and with the limit of the alternation."),
("fig7b-dssup-drives-divergence","r","Reproduced, very fragile. Cell 33: rho = -0.375, 10/10 levels. Three of the other four splits give 0 or 1 level. (B8) Split 0 is the most favourable of the five. These should not be reported as firm.","The outcome stays, as the claim's own seed decides. The conclusion, the summary and the README now say that it holds on the first split only. Without the files with a repeated stimulus it is partial, and with the alternation run to convergence it is not reproduced; both are now shown."),
("fig7c-mo-follows-translation","p","Partially reproduced, fragile. Cell 34: MO above ES at 4/4 levels (paired) but above DS-Sup only at 0/4. Unpaired gives 0/4. Not reproduced in the other four splits.","The outcome stays, as the claim's own seed decides. The conclusion, the summary and the README now say that it holds on the first split only."),
("fig8c-es-decodes-better","r","Reproduced under reading (b) only. Cell 35: errors are lower on all three axes with Poisson noise. Held-out motions (a) and noise-free training (c) show no gain. 4/5 splits. (B6) The reproduced outcome rests on in-sample error with noise.","A test on held-out motions with noise in both sets is added, and the full model is better on all three axes there too, so the result does not rest on in-sample error. It does need the noise, which the conclusion says. Count windows of 0.25 and 4 s and 3 or 30 repeats are added (B5) and give the same outcome."),
("fig8c-nssup-no-further-gain","n","Not reproduced (main reading). Cell 36: the full model is better by 5 to 7%, p < 0.05 on all axes. Reverses under the peak gain (B5).","The outcome stays with the sum, which is the gain of a motion that lasts as long as the kernel. The choice is now a recorded assumption, and the conclusion says that the claim would be reproduced with the gain at the peak. In this run, on another machine, p is 0.06 and 0.05 for vx and vy and below 0.01 for vz, which gives the same outcome."),
("fig8d-gain-depends-on-type","n","Cell 37: antagonistic is worse (-22, -24% for vx, vy) and opponent gains most. Only 4 antagonistic units.","No change of outcome. The new decoding variants give the same one, and three changes of the penalties give a partial reproduction, which the notes say."),
("decoding-degrades-off-center","r","Cell 38: worse in 6/6 comparisons at both displacements with a centre-trained decoder. That result is close to built in.","No change of outcome. The conclusion now says that it is close to built in."),
]
assert [v[0] for v in V]==[o["claim"] for o in d["outcomes"]] or sorted(v[0] for v in V)==sorted(O)
for c,o,_,_ in V: assert O[c]["outcome"]==S[o],c
d["verifications"]=[dict(date="2026-12-22",kind="agent",by="Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)",
 reviewed="The first executed notebooks, the helper modules and the claims file, with the paper. The round was not blind. The report says that the author's outcome table and summary were still in the main notebook and that the verifier had printed them before noticing; its outcomes come from the printed numbers and the criteria. It had no protocol and no attempt record. It tested helper functions and the fit on synthetic inputs and read the archive's file lists. Its report is transcripts/cui-2013/verifier-1-report.md. Points that belong to no single claim were answered as follows. The velocity field equals the data set's script to rounding (part C). The scale of the translation was tested on held-out spikes and the claims repeated without the 15 files where it is low (B10). Cell77 is recorded as a finding and the claims repeated without it, with no change (B11). The claims were repeated without the files with a repeated stimulus block, with one change (B12), and with the alternation run to convergence, with two (B13). The verifier found no misreading of the paper in the claims file, so no question was added.",
 results=[dict(claim=c,agrees=True,outcome=S[o],reason=r,response=q) for c,o,r,q in V])]
class D(yaml.SafeDumper): pass
D.ignore_aliases=lambda *a:True
open(p,"w").write(yaml.dump(d,Dumper=D,sort_keys=False,width=100,allow_unicode=True))
E
python $TMPDIR/dev/rec.py && git diff --stat attempts; git diff attempts | head -60; grep -n "—" attempts/cui-2013-01.yaml | head; grep -n -i "rather" attempts/cui-2013-01.yaml entries/cui-2013/*.ipynb entries/cui-2013/*.py entries/cui-2013/README.md | head
```

```
Installed kernelspec registry-cui-2013 in executed/cui-2013/.venv/share/jupyter/kernels/registry-cui-2013
0 error(s)
pass  reproduce_cui_2013.ipynb  (2036 s)
pass  fit_readings.ipynb  (1554 s)
pass  fit_checks.ipynb  (2051 s)
Tue Dec 22 22:31:25 UTC 2026
```

```
attempts/cui-2013-01.yaml | 520 ++++++++++++++++++++++++++++++++++++++--------
 1 file changed, 433 insertions(+), 87 deletions(-)
diff --git a/attempts/cui-2013-01.yaml b/attempts/cui-2013-01.yaml
index 58b72ab8..a88969c7 100644
--- a/attempts/cui-2013-01.yaml
+++ b/attempts/cui-2013-01.yaml
@@ -45,21 +45,22 @@ outcomes:
   notes: The six units of monkey M2 are not in the data set, and 16 of the 84 M1 responses are missing
     because files of a multisite recording are identical. In the 68 distinct responses the null model
     beats all four models for 1 response (Cell4), and for 2, 0, 4 and 1 on the other four splits; the
-    paper has 2.
+    paper has 2. The M1 half was run on the 68 responses and does not decide.
 - claim: methods-fixational-eye-movements
   outcome: blocked
   blocked_by: data_missing
   notebook: reproduce_cui_2013.ipynb
-  notes: Eye position is at 60 or 75 Hz, not at the 500 Hz of the Methods, so the microsaccade algorithm
-    cannot be used. The drift speed depends on sampling and smoothing, and which 53 recordings were used
-    is not stated. For the 53 with most data kept the median speed is 1.55 to 1.89 degrees/s depending
-    on the measure, and for all 68 it is 1.69 to 2.05; the paper has 1.515.
[... 42 more lines not kept]
```

**Agent**

All three notebooks pass. Now I'll compare the executed outputs with the numbers I wrote the text from, and check the two places where they could differ.

**Agent calls Bash**

```bash
python tools/entry.py check entries/cui-2013; cat > $TMPDIR/dev/cmp.py <<'E'
import json,re,os,difflib
T=os.environ['TMPDIR']
for nb,dry in (("reproduce_cui_2013","main_dry"),("fit_readings","fr_dry"),("fit_checks","checks_dry")):
    D={int(x.split()[0]):x for x in re.split(r'\n##### ',open(f"{T}/{dry}.txt").read())[1:]}
    cells=json.load(open(f"executed/cui-2013/{nb}.ipynb"))["cells"]
    for i,c in enumerate(cells):
        if c["cell_type"]!="code": continue
        out=[]
        for o in c["outputs"]:
            if o["output_type"]=="error": print("ERROR",nb,i)
            if o["output_type"]=="stream": out+= "".join(o["text"]).split("\n")
        key=c["metadata"].get("tags") or i
        d=[x for x in D.values() if c["metadata"].get("tags") and c["metadata"]["tags"][0] in x.split("\n")[0]]
        if not d: continue
        n=lambda L:[l.rstrip() for l in L if l.strip() and not re.match(r"\[\d+s\]|.*Warning|  d = |.*Figure",l)]
        df=[l[:210] for l in difflib.unified_diff(n(d[0].split("\n")[1:]),n(out),lineterm="",n=0) if not l.startswith(("---","+++","@@"))]
        if df: print("==",nb,key,len(df)); print("\n".join(df[:30]))
E
python $TMPDIR/dev/cmp.py
```

```
0 error(s)
== reproduce_cui_2013 ['sanity'] 85
-    file    cellid  channels    dt  minutes  spikes    spkt  spkt_after  r_binned  aperture  rf_x  rf_y  ap_sd  sd_trans  sd_grad  distinct_frames  eye_median  kept      array
-0      1    clu004         1  16.7     6.00    9028   21669       12641      1.00       8.0 -25.0  -5.0   5.00     14.05     1.00              1.0        0.96  0.37     single
-1      2  clu014_1         1  13.3    16.01    2772    2772           0      0.99      12.0  -2.0 -15.0   5.00     13.91     1.00              1.0        1.78  0.21     single
-2      3  clu014_3         1  13.3    16.01   12673   12673           0      1.00      12.0  -2.0 -15.0   5.00     13.91     1.00              1.0        1.78  0.21     single
-3      4    clu015         1  13.3    16.01   23781   23781           0      1.00       8.0 -18.0  -2.0   7.00     13.99     1.00              1.0        1.94  0.24     single
-4      5    clu018         1  13.3    12.19    3183    3183           0      1.00       8.0  -3.0  10.0   4.00     13.61     1.00              1.0        1.27  0.25     single
-5      6    clu023         1  16.7    16.00   11979   17445           0      1.00      14.0  -7.0  -2.0   4.00     14.20     1.00              0.5        1.01  0.37     single
-6      7    clu024         1  16.7    24.01   15737   15737           0      1.00      14.0  -5.0   0.0   7.01     14.25     1.00              1.0        1.66  0.16     single
-7      8  clu025_1         1  16.7    24.01    6111    6111           0      1.00      14.0  -5.0   0.0   7.01     14.21     1.00              1.0        1.61  0.15     single
-8      9  clu025_2         1  16.7    24.01    8015    8015           0      1.00      14.0  -5.0   0.0   7.01     14.21     1.00              1.0        1.61  0.15     single
-9     10    clu026         1  16.7    12.00    7218   11288        4070      1.00      14.0  -2.0  -6.0   7.00     14.17     0.99              1.0        1.54  0.22     single
-10   
[... 55 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 691,730p tools/entry.py; git status --short; ls -laR entries/cui-2013/.claude | head; git check-ignore entries/cui-2013/__pycache__ executed; python - <<'E'
import yaml
d=yaml.safe_load(open("attempts/cui-2013-01.yaml")); print(len(d["outcomes"]),len(d["findings"]),len(d["verifications"][0]["results"]))
from collections import Counter; print(Counter(o["outcome"] for o in d["outcomes"])); print([ (i+1,f.get("severity")) for i,f in enumerate(d["findings"])])
import re
for l in open("attempts/cui-2013-01.yaml"):
    if "—" in l: print(l)
E
grep -c "" transcripts/cui-2013/verifier-1-report.md; date -u
```

```
def strip_conclusions(nb):
    """The notebook without the author's conclusions, for a verifier's first round."""
    kept = []
    for cell in nb.cells:
        text = cell.source.lstrip()
        if cell.cell_type == "markdown" and text.startswith("## Summary"):
            break
        if cell.cell_type == "markdown" and text.startswith("**Result:"):
            continue
        kept.append(cell)
    nb.cells = kept
    return nb


def handover(entry_dir: Path, output_dir: Path) -> int:
    entry = yaml.safe_load((entry_dir / "entry.yaml").read_text())
    target = output_dir / "handover"
    target.mkdir(parents=True, exist_ok=True)
    for notebook in entry["notebooks"]:
        executed = output_dir / notebook["path"]
[... 58 more lines not kept]
```

**Agent**

The summary leaked because it shared a markdown cell with other text, so the handover tool didn't recognise it. It now has its own cell. I'll note that in the record and run the check once more.

**Agent calls Bash**

```bash
python - <<'E'
import os
p=os.environ['TMPDIR']+'/dev/rec.py'; s=open(p).read()
a="its outcomes come from the printed numbers and the criteria. "; assert s.count(a)==1
s=s.replace(a,a+"The summary had shared a cell with other text, so the handover did not remove it; it now has its own cell. ")
open(p,'w').write(s)
E
python $TMPDIR/dev/rec.py; rm -r entries/cui-2013/__pycache__; python tools/entry.py check entries/cui-2013; python tools/entry.py run entries/cui-2013 2>&1 | tail -4; ls -la scripts | head -5; git status --short scripts; git diff --stat; sed -n '/^verifications/,/fig2h/p' attempts/cui-2013-01.yaml | head -50
```

```
0 error(s)
pass  reproduce_cui_2013.ipynb  (2036 s, reused)
pass  fit_readings.ipynb  (1554 s, reused)
pass  fit_checks.ipynb  (2051 s, reused)
reused the executed copies of 2026-12-22 22:31 UTC: nothing the run reads has changed since (hash 63d5df964ca6). Nothing was executed and no environment was built; --fresh runs it again.
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 22 18:56 scripts
?? scripts
 attempts/cui-2013-01.yaml                 | 521 +++++++++++++++++++++++++-----
 entries/cui-2013/README.md                |  29 +-
 entries/cui-2013/entry.yaml               |   8 +-
 entries/cui-2013/fit_readings.ipynb       |  41 ++-
 entries/cui-2013/mtclaims.py              | 102 ++++--
 entries/cui-2013/mtflow.py                |  52 +--
 entries/cui-2013/mtsim.py                 |  47 ++-
 entries/cui-2013/reproduce_cui_2013.ipynb | 226 ++++++++++---
 8 files changed, 818 insertions(+), 208 deletions(-)
verifications:
- date: '2026-12-22'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
[... 46 more lines not kept]
```

**Agent**

# Round 1 revision: `cui-2013-01`

I answered every point in the verifier's report. No outcome changed, and none was in dispute: 7 claims reproduced, 6 partially reproduced, 7 not reproduced and 9 blocked. All three notebooks ran cleanly (34, 26 and 34 min), the entry check gives 0 errors, and nothing is committed.

## What changed in how outcomes are reported
- **`fig5c-suppression-delayed`** stays not reproduced, now marked `seed_sensitive`. Latency is timed at each kernel's largest lobe, whatever its sign.
    - With the paper's 40 lags, no way of taking the peak reproduces the claim on any split.
    - With 24 lags it is partial on the first split and fails on the other four.
- **`fig7b-dssup-drives-divergence`** and **`fig7c-mo-follows-translation`** are now stated to hold on the first split only, and **`fig5d-nssup-farther`** on two of five.
- **`fig8c-nssup-no-further-gain`** now states its assumption: it would be reproduced if responses were read at the kernel's peak.

## What I added
- **`fit_checks.ipynb`** is a new notebook of checks on the fit:
    - The velocity field matches the dataset's own script.
    - In simulated responses, the fit misses NS-Sup in 7 of 8 cases when antagonistic DS-Sup is also present. This makes `fig6a-antagonistic-with-nssup` weak evidence against the paper.
    - The claims are repeated under other penalty strengths and with the fit run to convergence. Nine claims change outcome under at least one setting.
- **Main notebook:**
    - a table of component signs and latencies for each unit
    - Figure 7A on all the data
    - decoding tested on held-out motions with noise
    - the claims without doubtful files
    - an outcome table for the five splits
- **Four new findings:**
    - Cell77 is not a single unit (major).
    - `GetVelField.m` flips the grid but not the vertical velocity (major).
    - The flow amplitudes have no stated unit (minor).
    - A question for the authors on the sign of the kernels.

## Not done, and why
- **Drift speed** stays blocked with the rest of its claim, because it is defined outside microsaccades, which can't be found at 60 or 75 Hz. The approximation is shown.
- **Values read from the paper's figures** were not re-measured against the PDF.
- **No reader question** was added, as the verifier found no misreading of the paper.

## For round 2
- **Round 1 was not blind.** The summary shared a cell with other text, so the handover tool left it in. It now has its own cell.
- **Decoding errors** shift by up to about 0.1 points between machines.
- **Untracked files** at the repository root (such as `.bashrc` and `scripts`) and `entries/cui-2013/.claude` are not part of this work. Those I looked at are sandbox placeholders. The commit should add files by name.

## End of run

61 turns, 209 minutes, $7.95 at API prices, result: success.
