# yang-2025-differential · verifier-1 · run 53274341542

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -size +0 | grep -v '^./\.' | head -100; wc -c paper/*; cat *.yaml *.yml *claims* 2>/dev/null | head -400
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 400,1100p yang-2025-differential.yaml
```

```
<persisted-output>
Output too large (31.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/e406f9bd-a3c5-4d9d-a503-3da64cc706d3/tool-results/b7ah8836a.txt

Preview (first 2KB):
    n: 198 younger and 227 older adults, pre and post
  - about: task, occipital
    test: GLMM fixed effect (beta family, logit link), Wald z
    statistic: z = 4.028
    p: 0.001
    p_relation: <
    n: 198 younger and 227 older adults, pre and post
  data: dataset
  criterion: Measures as M1 to M4, model as M5. Reproduced when the task coefficient (post minus pre)
    is positive with Pr < 0.05 in all three regions; partially reproduced in one or two; not reproduced
    in none. The increase within each age group is judged in fig3d-exponent-task.
- id: table1-exponent-interaction
  statement: Age and task interact in the aperiodic exponent in all three regions.
  source: Results 3.1, paragraph 2; Table 1
  quote: The aperiodic exponent was significantly lower in the older group ... with a significant interaction
    effect between age and task (all Pr values < 0.05)
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
cat alpha_fatigue.py
```

```
<persisted-output>
Output too large (30.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/e406f9bd-a3c5-4d9d-a503-3da64cc706d3/tool-results/bdwd308le.txt

Preview (first 2KB):
"""Loading and measures for Yang et al. (2025) on OPENNEURO:ds005385, snapshot 1.0.3.

Where each parameter comes from is said beside it. "M1" to "M8" are the shared methods of
claims/yang-2025-differential.yaml, which cite the paper's Methods 2.2 to 2.6. "ASSUMED" marks a
choice the paper leaves open; "standard" marks a choice that cannot change a result.

Nothing is written to disk. Each EDF file is read into memory from its versioned address, reduced
to per-channel spectral measures, wPLI matrices and network efficiencies, and dropped.
"""
import os

# One linear-algebra thread per process; the recordings are processed in parallel.
for _k in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_k, "1")

import io
[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('reproduce_yang_2025_differential.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"\n##### [{i}] {c['cell_type']}"); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain') or o.get('traceback') or ''
        print('--- OUT', [k for k in o.get('data',{})]); print(''.join(t)[:15000])
E
```

```
<persisted-output>
Output too large (254.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/e406f9bd-a3c5-4d9d-a503-3da64cc706d3/tool-results/bswvfdfcq.txt

Preview (first 2KB):
##### [0] markdown
# Reproducing Yang et al. (2025) from OpenNeuro ds005385

Paper. Yang et al. (2025). The Differential and Interactive Effects of Aging and Mental Fatigue on
Alpha Oscillations: A Resting-State Electroencephalography Study. *Brain Sciences* 15(6), 546.
[doi:10.3390/brainsci15060546](https://doi.org/10.3390/brainsci15060546). The claims file was written from the version of
record (full text from PubMed Central, PMC12191227, and the publisher's PDF for the figures).

Dataset. [OPENNEURO:ds005385](https://openneuro.org/datasets/ds005385/versions/1.0.3), snapshot 1.0.3
([doi:10.18112/openneuro.ds005385.v1.0.3](https://doi.org/10.18112/openneuro.ds005385.v1.0.3)), the resting EEG of the
Dortmund Vital Study. The paper names no version; it accessed the dataset on 14 December 2024, when 1.0.2 was the newest.
Snapshot 1.0.3, the newest published one, is used because it holds the same data. Compared by identifier while preparing, all four
snapshots have the same 17,543 files and differ only in `README.md`, `CHANGES` and `dataset_description.json`. The next
cell prints the identifier of each recording read.

What is used. Eyes-closed recordings of session 1, before (`acq-pre`) and after (`acq-post`) the 2 h task block, of
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
R=/home/runner/.claude/projects/-home-runner-work--temp-work/e406f9bd-a3c5-4d9d-a503-3da64cc706d3/tool-results; head -c 29000 $R/b7ah8836a.txt
```

```
n: 198 younger and 227 older adults, pre and post
  - about: task, occipital
    test: GLMM fixed effect (beta family, logit link), Wald z
    statistic: z = 4.028
    p: 0.001
    p_relation: <
    n: 198 younger and 227 older adults, pre and post
  data: dataset
  criterion: Measures as M1 to M4, model as M5. Reproduced when the task coefficient (post minus pre)
    is positive with Pr < 0.05 in all three regions; partially reproduced in one or two; not reproduced
    in none. The increase within each age group is judged in fig3d-exponent-task.
- id: table1-exponent-interaction
  statement: Age and task interact in the aperiodic exponent in all three regions.
  source: Results 3.1, paragraph 2; Table 1
  quote: The aperiodic exponent was significantly lower in the older group ... with a significant interaction
    effect between age and task (all Pr values < 0.05)
  statistics:
  - about: age by task interaction, frontal
    test: GLMM fixed effect (beta family, logit link), Wald z
    statistic: z = 2.310
[... 508 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "alpha_fatigue.py"
}
```

```
1	"""Loading and measures for Yang et al. (2025) on OPENNEURO:ds005385, snapshot 1.0.3.
2	
3	Where each parameter comes from is said beside it. "M1" to "M8" are the shared methods of
4	claims/yang-2025-differential.yaml, which cite the paper's Methods 2.2 to 2.6. "ASSUMED" marks a
5	choice the paper leaves open; "standard" marks a choice that cannot change a result.
6	
7	Nothing is written to disk. Each EDF file is read into memory from its versioned address, reduced
8	to per-channel spectral measures, wPLI matrices and network efficiencies, and dropped.
9	"""
10	import os
11	
12	# One linear-algebra thread per process; the recordings are processed in parallel.
13	for _k in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
14	    os.environ.setdefault(_k, "1")
15	
16	import io
17	import json
18	import time
19	import urllib.request
20	import warnings
[... 656 more lines not kept]
```

**Agent calls Bash**

```bash
R=/home/runner/.claude/projects/-home-runner-work--temp-work/e406f9bd-a3c5-4d9d-a503-3da64cc706d3/tool-results; wc $R/bswvfdfcq.txt; head -c 28000 $R/bswvfdfcq.txt
```

```
2937  27168 260972 /home/runner/.claude/projects/-home-runner-work--temp-work/e406f9bd-a3c5-4d9d-a503-3da64cc706d3/tool-results/bswvfdfcq.txt

##### [0] markdown
# Reproducing Yang et al. (2025) from OpenNeuro ds005385

Paper. Yang et al. (2025). The Differential and Interactive Effects of Aging and Mental Fatigue on
Alpha Oscillations: A Resting-State Electroencephalography Study. *Brain Sciences* 15(6), 546.
[doi:10.3390/brainsci15060546](https://doi.org/10.3390/brainsci15060546). The claims file was written from the version of
record (full text from PubMed Central, PMC12191227, and the publisher's PDF for the figures).

Dataset. [OPENNEURO:ds005385](https://openneuro.org/datasets/ds005385/versions/1.0.3), snapshot 1.0.3
([doi:10.18112/openneuro.ds005385.v1.0.3](https://doi.org/10.18112/openneuro.ds005385.v1.0.3)), the resting EEG of the
Dortmund Vital Study. The paper names no version; it accessed the dataset on 14 December 2024, when 1.0.2 was the newest.
Snapshot 1.0.3, the newest published one, is used because it holds the same data. Compared by identifier while preparing, all four
snapshots have the same 17,543 files and differ only in `README.md`, `CHANGES` and `dataset_description.json`. The next
cell prints the identifier of each recording read.

What is used. Eyes-closed recordings of session 1, before (`acq-pre`) and after (`acq-post`) the 2 h task block, of
participants aged 20 to 34 and 51 to 70 (claims file, M1). Nothing comes from outside the dataset.

[... 287 more lines not kept]
```

**Agent calls Bash**

```bash
R=/home/runner/.claude/projects/-home-runner-work--temp-work/e406f9bd-a3c5-4d9d-a503-3da64cc706d3/tool-results; tail -c +28000 $R/bswvfdfcq.txt | head -c 29000
```

```
s")
--- OUT []
Dropped for too little clean data (s of clean 6 s windows):
              post    pre    group  age
participant                            
sub-079      186.0    0.0  younger   33
sub-104      174.0    6.0    older   63
sub-115       78.0   36.0    older   59
sub-178       48.0  156.0  younger   30
sub-185      168.0   18.0  younger   31
sub-205      180.0   54.0    older   65
sub-206        0.0  126.0  younger   33
sub-211       48.0  156.0    older   58
sub-230      222.0   30.0  younger   26
sub-283       54.0  138.0    older   64
sub-284       90.0   36.0  younger   34
sub-306      174.0   48.0    older   54
sub-344      168.0   54.0    older   51
sub-353       30.0   30.0  younger   24
sub-561      150.0   12.0    older   51
[... 421 more lines not kept]
```

**Agent calls Bash**

```bash
R=/home/runner/.claude/projects/-home-runner-work--temp-work/e406f9bd-a3c5-4d9d-a503-3da64cc706d3/tool-results; tail -c +57000 $R/bswvfdfcq.txt | head -c 29000
```

```
written", "paired": "signed-rank (paired), a variant"}[test] if what.startswith("post") else "rank-sum")
            print(f"Plotted ({test}): difference {diff.min():.3f} to {diff.max():.3f}, -log10 p {-np.log10(p.max()):.2f} to {-np.log10(p.min()):.1f}")
        axes[0].set_ylabel("-log10 p, uncorrected"); fig.legend(*axes[0].get_legend_handles_labels(), loc="outside right center", fontsize=8)
        fig.suptitle(f"{band}-alpha wPLI, {what}: one point per electrode pair"); plt.show()
        return
    places = list(NET) if metric.startswith("net") else REGIONS
    fig, axes = plt.subplots(1, len(places) + 1, figsize=(2.3 * len(places) + 3.4, 3.1), width_ratios=[1] * len(places) + [1.4])
    ranges = [boxes(ax, metric, q) for ax, q in zip(axes, places)]
    lo, hi = min(a.get_ylim()[0] for a in axes[:-1]), max(a.get_ylim()[1] for a in axes[:-1])
    for a in axes[:-1]:
        a.set_ylim(lo, hi)
    axes[0].set_ylabel(LABEL[metric]); ax = axes[-1]
    if isinstance(what, str):
        rows = [(q, t) for q in places for t in (af.TERMS if what == "all" else (what,))]
        for i, (q, t) in enumerate(rows):
            z = [model(R, metric, q)[t][1] for _, R in readings(dims)]
            ax.plot([min(z), max(z)], [i, i], color=BLUE, lw=5, alpha=0.3, solid_capstyle="round")
            ax.plot(model(BASE, metric, q)[t][1], i, "o", color=BLUE, ms=7)
            ax.plot(PAPER_Z[metric, q][af.TERMS.index(t)], i, "D", color="white", mec=INK, ms=6)
        ax.plot([], [], "o", color=BLUE, label="here (band: all readings)"); ax.plot([], [], "D", color="white", mec=INK, label="paper")
[... 402 more lines not kept]
```

**Agent calls Bash**

```bash
R=/home/runner/.claude/projects/-home-runner-work--temp-work/e406f9bd-a3c5-4d9d-a503-3da64cc706d3/tool-results; tail -c +86000 $R/bswvfdfcq.txt | head -c 29000
```

```
cient (post minus pre) is positive (the sign in Table 1) with Pr < 0.05 in the frontal region and has Pr >= 0.05 in the middle and occipital regions; partially reproduced when it is significant and positive in the frontal region and also significant in another; not reproduced otherwise.

##### [33] code
show("table1-offset-task-frontal")
--- OUT []
Adopted readings: {'discard': 'windows', 'scaling': 'a', 'coding': 'treatment'}
  z frontal: -3.365
  z middle: -1.528
  z occipital: -1.416
  p frontal: 0.0007643
  p middle: 0.1265
  p occipital: 0.1567

Every reading of the open details (8):
discard scaling    coding  z frontal  z middle  z occipital  p frontal  p middle  p occipital        outcome
windows       a treatment      -3.37     -1.53        -1.42    0.00076      0.13         0.16 not_reproduced
windows       a       sum      -5.97     -3.95        -2.99    2.4e-09   7.9e-05       0.0028 not_reproduced
windows       b treatment      -3.38     -1.52        -1.43    0.00071      0.13         0.15 not_reproduced
windows       b       sum      -5.98     -3.95        -3.01    2.2e-09   7.7e-05       0.0026 not_reproduced
samples       a treatment      -2.83     -1.43        -1.47     0.0047      0.15         0.14 not_reproduced
[... 346 more lines not kept]
```

**Agent calls Bash**

```bash
R=/home/runner/.claude/projects/-home-runner-work--temp-work/e406f9bd-a3c5-4d9d-a503-3da64cc706d3/tool-results; grep -n '^##### ' $R/bswvfdfcq.txt; tail -c 2200 $R/b7ah8836a.txt
```

```
2:##### [0] markdown
64:##### [1] code
150:##### [2] code
213:##### [3] markdown
218:##### [4] code
275:##### [5] markdown
282:##### [6] code
338:##### [7] markdown
343:##### [8] code
373:##### [9] markdown
380:##### [10] code
403:##### [11] code
413:##### [12] code
436:##### [13] code
448:##### [14] markdown
476:##### [15] code
558:##### [16] code
806:##### [17] markdown
809:##### [18] markdown
816:##### [19] code
[... 112 more lines not kept]
```

**Agent calls Bash**

```bash
R=/home/runner/.claude/projects/-home-runner-work--temp-work/e406f9bd-a3c5-4d9d-a503-3da64cc706d3/tool-results; sed -n 1530,1800p $R/bswvfdfcq.txt | cut -c1-420
```

```
windows peaks  panel ranksum                      0.96                      0.23                     0.87                     0.19                        1.49                        0.53 not_reproduced
windows peaks  panel  paired                      0.96                   4.3e-07                     0.87                  4.6e-09                        1.49                     1.7e-06 not_reproduced
windows peaks    all ranksum                      0.96                      0.70                     0.87                     0.58                        1.49                        1.00 not_reproduced
windows peaks    all  paired                      0.96                   1.3e-06                     0.87                  1.4e-08                        1.49                     5.2e-06 not_reproduced
samples   log  panel ranksum                     0.078                      0.15                    0.072                     0.17                       0.085                        0.26 not_reproduced
samples   log  panel  paired                     0.078                   1.2e-10                    0.072                    6e-13                       0.085                     2.7e-12 not_reproduced
samples   log    all ranksum                     0.078                      0.46                    0.072                     0.52                       0.085                        0.77 not_reproduced
samples   log    all  paired                     0.078                   3.5e-10                    0.072                  1.8e-12                       0.085                     8.1e-12 not_reproduced
samples ratio  panel ranksum                      0.91                      0.31                     0.80                     0.32                        1.44                        0.67 not_reproduced
samples ratio  panel  paired                      0.91                   7.1e-06                     0.80                  6.6e-08                        1.44                     1.5
[... 261 more lines not kept]
```

**Agent calls Bash**

```bash
R=/home/runner/.claude/projects/-home-runner-work--temp-work/e406f9bd-a3c5-4d9d-a503-3da64cc706d3/tool-results; sed -n 1800,2200p $R/bswvfdfcq.txt | cut -c1-420
```

```
Adopted readings: {'discard': 'windows', 'family': 'panel', 'test': 'ranksum'}
  d frontal post-pre older: -0.07232
  p frontal post-pre older: 0.007576
  d middle post-pre older: -0.05034
  p middle post-pre older: 0.08361
  d occipital post-pre older: -0.02741
  p occipital post-pre older: 0.7794

Every reading of the open details (8):
discard family    test  d frontal post-pre older  p frontal post-pre older  d middle post-pre older  p middle post-pre older  d occipital post-pre older  p occipital post-pre older              outcome
windows  panel ranksum                    -0.072                    0.0076                    -0.05                    0.084                      -0.027                        0.78 partially_reproduced
windows  panel  paired                    -0.072                   9.9e-07                    -0.05                  1.4e-05                      -0.027                      0.0022 partially_reproduced
windows    all ranksum                    -0.072                     0.023                    -0.05                     0.25                      -0.027                        1.00 partially_reproduced
windows    all  paired                    -0.072                     3e-06                    -0.05                  4.1e-05                      -0.027                      0.0066 partially_reproduced
samples  panel ranksum                    -0.069                     0.012                   -0.049                    0.093                      -0.022                        1.00 partially_reproduced
samples  panel  paired                    -0.069                   2.8e-05                   -0.049                  4.1e-05                      -0.022                       0.032 partially_reproduced
samples    all ranksum                    -0.069                     0.035                   -0.049                     0.28                      -0.022                        1.00 partially_reproduced
samples    all  paired                    -0
[... 383 more lines not kept]
```

**Agent calls Bash**

```bash
R=/home/runner/.claude/projects/-home-runner-work--temp-work/e406f9bd-a3c5-4d9d-a503-3da64cc706d3/tool-results; sed -n 2200,2420p $R/bswvfdfcq.txt | cut -c1-500
```

```
##### [80] markdown
## Network efficiency (Table 2, Figure 5)

##### [81] markdown
### table2-low-alpha-efficiency

> Low-alpha global and local network efficiency are lower after the task and in older adults, with an interaction of age and task (a smaller decrease in older adults).

Source: Results 3.3, paragraph 1; Table 2. Criterion: Measures as M1, M2, M7 and M8, model as M5. Six terms are judged, task, age and interaction for Eglob and Eloc. Reproduced when all six have Pr < 0.05 with the signs of Table 2 (task negative, age negative, interaction positive); partially reproduced when three to five do; not reproduced below three.

##### [82] code
show("table2-low-alpha-efficiency")
--- OUT []
Adopted readings: {'discard': 'windows', 'segments': '6s', 'threshold': 'proportional', 'eloc': 'eq8', 'coding': 'treatment'}
  z Eglob task: 1.595
  z Eglob age: -0.1179
  z Eglob interaction: 1.37
  z Eloc task: 2.549
  z Eloc age: -0.1523
  z Eloc interaction: 0.8993
[... 200 more lines not kept]
```

**Agent calls Bash**

```bash
R=/home/runner/.claude/projects/-home-runner-work--temp-work/e406f9bd-a3c5-4d9d-a503-3da64cc706d3/tool-results; sed -n 2420,2720p $R/bswvfdfcq.txt | cut -c1-330
```

```
<persisted-output>
Output too large (36.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/e406f9bd-a3c5-4d9d-a503-3da64cc706d3/tool-results/b4copgnbp.txt

Preview (first 2KB):
Every reading of the open details (64):
discard segments    threshold    eloc family    test  d Eglob post-pre younger  p Eglob post-pre younger  d Eloc post-pre younger  p Eloc post-pre younger        outcome
windows       6s proportional     eq8  panel ranksum                    0.0041                      1.00                   0.0087                     0.64 not_reproduced
windows       6s proportional     eq8  panel  paired                    0.0041                      0.18                   0.0087                    0.015 not_reproduced
windows       6s proportional     eq8    all ranksum                    0.0041                      1.00                   0.0087                     1.00 not_reproduced
windows       6s proportional     eq8    all  paired                    0.0041                      0.37                   0.0087                     0.03 not_reproduced
windows       6s proportional toolbox  panel ranksum                    0.0041                      1.00                   0.0085                     0.52 not_reproduced
windows       6s proportional toolbox  panel  paired                    0.0041                      0.18                   0.0085                     0.01 not_reproduced
windows       6s proportional toolbox    all ranksum                    0.0041                      1.00                   0.0085                     1.00 not_reproduced
windows       6s proportional toolbox    all  paired                    0.0041                      0.37                   0.0085                     0.02 not_reproduced
windows       6s     absolute     eq8  panel ranksum                     0.016                      0.49                    0.018                     0.50 not_reproduced
windows       6s     absolute     eq8  panel  p
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
R=/home/runner/.claude/projects/-home-runner-work--temp-work/e406f9bd-a3c5-4d9d-a503-3da64cc706d3/tool-results; sed -n 2720,2937p $R/bswvfdfcq.txt | cut -c1-900
```

```
for c_ in ("post-pre older",):
    print("Uncorrected rank-sum p:", {q: round(panel(BASE, "net-high", q)[c_][1] / 4, 4) if panel(BASE, "net-high", q)[c_][1] < 1 else "0.25 or more" for q in NET})
--- OUT []
Adopted readings: {'discard': 'windows', 'segments': '6s', 'threshold': 'proportional', 'eloc': 'eq8', 'family': 'panel', 'test': 'ranksum'}
  d Eglob post-pre older: -0.003339
  p Eglob post-pre older: 1
  d Eloc post-pre older: -0.001479
  p Eloc post-pre older: 1

Every reading of the open details (64):
discard segments    threshold    eloc family    test  d Eglob post-pre older  p Eglob post-pre older  d Eloc post-pre older  p Eloc post-pre older        outcome
windows       6s proportional     eq8  panel ranksum                 -0.0033                    1.00                -0.0015                   1.00 not_reproduced
windows       6s proportional     eq8  panel  paired                 -0.0033                    1.00                -0.0015                   1.00 not_reproduced
windows       6s proportional     eq8    all ranksum                 -0.0033                    1.00                -0.0015                   1.00 not_reproduced
windows       6s proportional     eq8    all  paired                 -0.0033                    1.00                -0.0015                   1.00 not_reproduced
windows       6s proportional toolbox  panel ranksum                 -0.0033                    1.00                -0.0006                   1.00 not_reproduced
windows       6s proportional toolbox  panel  paired                 -0.0033                    1.00                -0.0006                   1.00 not_reproduced
windows       6s proportional toolbox    all ranksum                 -0.0033                    1.00                -0.0006                   1.00 not_reproduced
windows       6s proportional toolbox    all  paired                 -0.0033                    1.00                -0.0006                   1.00 not_reproduced
windows       6s     absolu
[... 197 more lines not kept]
```

**Agent calls Bash**

```bash
grep -v '^$' paper/*.txt | sed -n 1,400p | head -c 29500 | tail -c +5000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
R=/home/runner/.claude/projects/-home-runner-work--temp-work/e406f9bd-a3c5-4d9d-a503-3da64cc706d3/tool-results; sed -n 2499,2720p $R/bswvfdfcq.txt | grep -v 'family *all\|  all ' | cut -c1-260 | head -c 27000
```

```
##### [89] markdown
### fig5a-low-alpha-efficiency-older-no-change

> In older adults low-alpha global and local efficiency do not change significantly after the task.

Source: Results 3.3, paragraph 2; Figure 5a. Criterion: A claim of absence. Measures as M1, M2, M7 and M8, tests as M6. Judged on the rank-sum test as written, Bonferroni-corrected over the 4 comparisons of a panel (M6 (a)), at p < 0.05. The sentence says "pow

##### [90] code
show("fig5a-low-alpha-efficiency-older-no-change")
--- OUT []
Adopted readings: {'discard': 'windows', 'segments': '6s', 'threshold': 'proportional', 'eloc': 'eq8', 'family': 'panel', 'test': 'ranksum'}
  d Eglob post-pre older: 0.008943
  p Eglob post-pre older: 0.1296
  d Eloc post-pre older: 0.013
  p Eloc post-pre older: 0.1652

Every reading of the open details (16):
discard segments    threshold    eloc  d Eglob post-pre older  p Eglob post-pre older  d Eloc post-pre older  p Eloc post-pre older        outcome
windows       6s proportional     eq8                  0.0089                    0.13                  0.013                   0.17     reproduced
windows       6s proportional toolbox                  0.0089                    0.13                  0.013                   0.11     reproduced
[... 152 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "import numba,scipy,numpy,pandas;print(scipy.__version__)"; python3 -c "import statsmodels,fooof,bct" ; which Rscript; 
curl -s -m 60 -H 'Content-Type: application/json' https://openneuro.org/crn/graphql -d '{"query":"{ dataset(id:\"ds005385\"){ snapshots{tag created} } snapshot(datasetId:\"ds005385\",tag:\"1.0.3\"){ readme description{Name} files(recursive:true){filename size urls} } }"}' -o $TMPDIR/s.json; python3 - <<'E'
import json,os,re
d=json.load(open(os.environ['TMPDIR']+'/s.json'))['data'];print(d['dataset']);s=d['snapshot'];print(s['readme'][:7000]);f=s['files'];print(len(f))
n=[x['filename'] for x in f]
print([x for x in n if x.startswith('sub-001/')]);print([x for x in n if '/' not in x],[x for x in n if 'deriv' in x][:3], sum('scans' in x for x in n))
E
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
python3 -m venv $TMPDIR/v && $TMPDIR/v/bin/pip -q install numba scipy pandas bctpy statsmodels fooof 2>&1 | tail -3
mkdir -p $TMPDIR/t; cat > $TMPDIR/t/t.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import alpha_fatigue as af, numpy as np, time
from scipy import signal, stats, special
rng=np.random.default_rng(0)
# filters
for n,t in (('band',af._BAND),('low',af._ALPHA['low']),('high',af._ALPHA['high'])):
    w,h=signal.freqz(t,worN=[7,7.5,8,8.5,9,9.5,10,10.5,11,12,13,13.5,14],fs=250); print(n,np.round(abs(h),2))
w,h=signal.freqz(af._BAND,worN=[0.1,0.25,0.5,1,45,50],fs=250);print('band',np.round(abs(h),2))
# efficiencies vs bct
import bct
n=20
w=rng.random((n,n))*.6;w=np.triu(w,1);w=w+w.T
g=np.where(w>.3,w,0)
e=af._efficiencies(g)
print('ours',e,'bct',bct.efficiency_wei(g),np.mean(bct.efficiency_wei(g,True)))
def plain(g):
    o=[]
    for u in range(n):
        v=np.flatnonzero(g[u]>0); o.append(bct.efficiency_wei(g[np.ix_(v,v)]) if len(v)>1 else 0)
    return np.mean(o)
print('plain',plain(g))
# full measures on synthetic signals
fs=250;T=180*fs
src=np.cumsum(rng.normal(size=(65,T)),1); src=signal.sosfiltfilt(signal.butter(2,1,'high',fs=fs,output='sos'),src)
src=src/src.std(1,keepdims=True)*8
al=signal.sosfiltfilt(signal.butter(2,[9,10.5],'band',fs=fs,output='sos'),rng.normal(size=(2,T)));al/=al.std(1,keepdims=True)
x=src+10*al[0]*rng.random((65,1))+6*np.roll(al[0],6)*rng.random((65,1)); x=x.astype(np.float32)
x[3,50000:50020]=300
keep=np.ones(T,bool)
m=af.measures(x,[0,20000],keep)
print({k:(np.round(v[:3],3) if np.size(v)>1 else v) for k,v in m.items()})
# independent wPLI
y=x.astype(float);re,im=af.analytic(x,'low');a=re+1j*im
segs=[s for s in range(0,T-1500+1,1500) if (np.abs(x[:,s:s+1500]).max()<=100) and not (s<20000<s+1500)]
i,j=0,1
v=np.mean([abs(np.imag(a[i,s:s+1500]*a[j,s:s+1500].conj()).mean())/abs(np.imag(a[i,s:s+1500]*a[j,s:s+1500].conj())).mean() for s in segs])
print('wpli01',v,m['windows|6s|low|wpli'][0],len(segs))
# welch
f,p=signal.welch(np.asarray(x[:,0:45000],float)[5,:40000],fs,'hamming',1500)
o,raw,c=af.spectral(x[:,:40000],range(0,40000-1500+1,750)); use=(f>=1)&(f<=30);print('welch diff',abs(np.log10(p[use])-raw[5]).max())
# glmm
n=420;old=np.arange(n)<220
def sim(bt,ba,bi,sd=.8,phi=40):
    u=rng.normal(size=n)*sd;X=af.design(old);eta=X@np.r_[-.4,bt,ba,bi]+u[:,None];mu=special.expit(eta);return rng.beta(mu*phi,(1-mu)*phi)
zs=[]
for k in range(60):
    Y=sim(0.15,-.3,0);Y=np.clip(Y,1e-4,1-1e-4);r=af.glmm(Y[:,0],Y[:,1],old);zs.append([r[t][0] for t in af.TERMS]+[r[t][1] for t in af.TERMS])
zs=np.array(zs);print('est mean',zs[:,:3].mean(0),'sd',zs[:,:3].std(0),'z int sd',zs[:,5].std(),'reject int',(abs(zs[:,5])>1.96).mean())
f=af.beta_glmm(Y,af.design(old));g=af.beta_glmm(Y,af.design(old),15);print(f['z'],g['z'],f['sd'],f['phi'])
E
$TMPDIR/v/bin/python $TMPDIR/t/t.py $PWD 2>&1 | grep -v Warn | tail -60
```

```
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/v/bin/python3 -m pip install --upgrade pip
The `fooof` package is being deprecated and replaced by the `specparam` (spectral parameterization) package.
This version of `fooof` (1.1) is fully functional, but will not be further updated.
New projects are recommended to update to using `specparam` (see Changelog for details).
  import fooof
band [1. 1. 1. 1. 1. 1. 1. 1. 1. 1. 1. 1. 1.]
low [0.  0.  0.5 1.  1.  1.  0.5 0.  0.  0.  0.  0.  0. ]
high [0.   0.   0.   0.   0.   0.   0.5  0.99 1.   1.   0.5  0.   0.  ]
band [0.08 0.5  1.   1.   1.   0.  ]
ours (0.38558061196668847, 0.37524327835323723, 0.3640367858128271) bct 0.3855806116315653 0.3640367867804588
plain 0.3752432784662238
{'good_s': np.float64(180.0), 'window_s': 174.0, 'samples|offset': array([1.716, 1.689, 1.67 ]), 'samples|exponent': array([1.872, 1.839, 1.821]), 'samples|r2': array([0.99 , 0.989, 0.991]), 'samples|low_ratio': array([17.814, 12.417, 51.757]), 'samples|low_peaks': array([18.939, 12.983, 55.132]), 'samples|low_log': array([0.901, 0.779, 1.225]), 'samples|high_ratio': array([ 6.7  ,  4.861, 18.083]), 'samples|high_peaks': array([ 6.158,  4.775, 17.705]), 'samples|high_log': array([0.377, 0.353, 0.596]), 'windows|offset': array([1.744, 1.674, 1.667]), 'windows|exponent': array([1.887, 1.831, 1.818]), 'windows|r2': array([0.989, 0.989, 0.99 ]), 'windows|low_ratio': array([17.242, 12.659, 51.8  ]), 'windows|low_peaks': array([18.822, 13.168, 55.007]), 'windows|low_log': array([0.887, 0.79 , 1.225]), 'windows|high_ratio': array([ 6.537,  4.938, 18.11 ]), 'windows|high_peaks': array([ 6.179,  4.834, 17.745]), 'windows|high_log': array([0.367, 0.358, 0.6  ]), 'n_pieces': 2, 'samples|pieces|low|wpli': array([0.989, 0.575, 0.985], dtype=float32), 'samples|pieces|low|proportional': array([0.592, 0.339, 0.338]), 'samples|pieces|low|absolute': array([0.83 , 0.83 , 0.804]), 'samples|6s|low|wpli': array(
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; for t in 1.0.0 1.0.1 1.0.2 1.0.3; do curl -s -m 50 -H 'Content-Type: application/json' https://openneuro.org/crn/graphql -d "{\"query\":\"{ snapshot(datasetId:\\\"ds005385\\\",tag:\\\"$t\\\"){ files(recursive:true){filename id size urls} } }\"}" -o s$t.json & done; wait
python3 -I - $TMPDIR <<'E'
import json,sys,urllib.request,csv,io
F={}
for t in ('1.0.0','1.0.1','1.0.2','1.0.3'):
    F[t]={x['filename']:x for x in json.load(open(f'{sys.argv[1]}/s{t}.json'))['data']['snapshot']['files']}
b=F['1.0.3']
for t in F: print(t,len(F[t]),[k for k in set(b)|set(F[t]) if k not in b or k not in F[t] or b[k]['id']!=F[t][k]['id']][:6])
r=list(csv.DictReader(io.StringIO(urllib.request.urlopen(b['participants.tsv']['urls'][0],timeout=30).read().decode()),delimiter='\t'))
a=[int(x['age']) for x in r];print(r[0],sum(20<=x<=34 for x in a),sum(51<=x<=70 for x in a),min(a),max(a),sum(x in(35,50) for x in a))
for n in ('sub-001/ses-1/eeg/sub-001_ses-1_task-EyesClosed_acq-pre_eeg.json','sub-001/sub-001_sessions.tsv'):print(urllib.request.urlopen(b[n]['urls'][0],timeout=30).read().decode()[:900])
E
R=/home/runner/.claude/projects/-home-runner-work--temp-work/e406f9bd-a3c5-4d9d-a503-3da64cc706d3/tool-results
grep -n 'r2\|has_model\|gradient\|isnan' $R/bswvfdfcq.txt | head
sed -n 2412,2480p $R/bswvfdfcq.txt | grep -c not_reproduced; cd - >/dev/null; grep -n "def iclabel_label_components" -A60 $(find / -path '*mne_icalabel/iclabel/label_components.py' 2>/dev/null | head -1) 2>/dev/null | head -5
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
python3 -I - $TMPDIR <<'E'
import json,sys,urllib.request,csv,io
b={x['filename']:x for x in json.load(open(f'{sys.argv[1]}/s1.0.3.json'))['data']['snapshot']['files']}
g=lambda n:urllib.request.urlopen(b[n]['urls'][0],timeout=30).read().decode()
print(g('participants.json'));print(g('CHANGES')[:800])
r=list(csv.DictReader(io.StringIO(g('participants.tsv')),delimiter='\t'))
print(sum(x['late_ses1']!='0' for x in r if not 34<int(x['age'])<51))
t=g('README.md');i=t.find('In what order');print(t[i:i+4500])
E
```

```
{
  "participant_id": {
    "Description": "IDs"
  },
  "age": {
    "Description": "Age of the participant",
    "Units": "years"
  },
  "sex": {
    "Description": "Sex of the participant",
    "Levels": {
      "M": "male",
      "F": "female"
    }
  },
  "handedness": {
    "Description": "handedness of the participant as obtained from the Edinburgh Handedness Inventory ",
    "Levels": {
      "left": "Left handed (LQ <= 0)",
      "right": "Right handed (LQ > 0)"
[... 52 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t/p.py <<'E'
import sys;sys.path.insert(0,sys.argv[1])
import alpha_fatigue as af,numpy as np
from scipy import stats
rng=np.random.default_rng(1);a=rng.normal(size=(196,5));b=a+.3
p,s=af.edge_tests(a,b);print(p[0]==stats.mannwhitneyu(b[:,0],a[:,0],method='asymptotic').pvalue,s);p,s=af.edge_tests(a,b,True);print(p,s)
r=af.post_hoc(a[:,0],b[:,0],np.arange(196)<90);print({k:(round(v['diff'],3),round(v['p'],4)) for k,v in r.items()})
d=af.design([0,1]);print(d.tolist())
print({k:len(v) for k,v in af.REGIONS.items()})
E
$TMPDIR/v/bin/python $TMPDIR/t/p.py $PWD
```

```
True [1. 1. 1. 1. 1.]
[4.39981356e-35 3.94598137e-35 4.33147174e-35 4.25537021e-35
 6.76527621e-35] [1. 1. 1. 1. 1.]
{'older-younger pre': (np.float64(0.048), np.float64(0.674)), 'older-younger post': (np.float64(0.048), np.float64(0.674)), 'post-pre younger': (np.float64(0.3), np.float64(0.0462)), 'post-pre older': (np.float64(0.3), np.float64(0.0364))}
[[[1.0, 0.0, 0.0, 0.0], [1.0, 1.0, 0.0, 0.0]], [[1.0, 0.0, 1.0, 0.0], [1.0, 1.0, 1.0, 1.0]]]
{'frontal': 17, 'middle': 27, 'occipital': 20}
```

**Agent calls Bash**

```bash
grep -c "late_ses\|late trigger" reproduce_yang_2025_differential.ipynb alpha_fatigue.py; python3 -I - $TMPDIR <<'E'
import json,sys,urllib.request,csv,io,collections
b={x['filename']:x for x in json.load(open(f'{sys.argv[1]}/s1.0.3.json'))['data']['snapshot']['files']}
r=list(csv.DictReader(io.StringIO(urllib.request.urlopen(b['participants.tsv']['urls'][0],timeout=30).read().decode()),delimiter='\t'))
s=[x for x in r if not 34<int(x['age'])<51]
print(collections.Counter(x['late_ses1'] for x in s), collections.Counter(('y' if int(x['age'])<35 else 'o') for x in s if x['late_ses1']!='0'))
brk={'sub-%s'%i for i in '114 206 245 254 314 393 471 486 493 526 554 569 571'.split()}
fl={x['participant_id'] for x in s if x['late_ses1']!='0'};print(len(brk),len(brk&fl),sorted(fl-brk)[:8])
E
```

```
reproduce_yang_2025_differential.ipynb:0
alpha_fatigue.py:0
Counter({'0': 364, '1': 19, '34': 2, '9': 2, '16': 2, '20': 2, '2': 2, '15': 1, '445': 1, '99': 1, '14': 1, '50': 1, '22': 1, '42': 1, '1884': 1, '29': 1, '916': 1, '89': 1, '1947': 1, '440': 1, '1915': 1, '6': 1, '195': 1, '125': 1, '2208': 1, '23': 1, '25': 1, '876': 1, '2370': 1, '43': 1, '1617': 1, '211': 1, '1888': 1, '5': 1, '1869': 1, '66': 1, '2049': 1, '1950': 1, '1929': 1, '1918': 1, '2100': 1, '1867': 1, '13': 1, '376': 1, '111': 1, '1870': 1, '1188': 1}) Counter({'o': 38, 'y': 31})
13 13 ['sub-027', 'sub-037', 'sub-049', 'sub-052', 'sub-075', 'sub-085', 'sub-093', 'sub-097']
```

**Agent**

# Verification report, round 1: yang-2025-differential (ds005385 v1.0.3)

## A. Outcomes

My outcomes are 15 reproduced, 3 partially reproduced, 20 not reproduced and 0 blocked, over 38 claims. "All readings" means every reading of the open details run in the notebook. z and p values are under the adopted readings unless stated, and post hoc p values are Bonferroni-corrected.

| Claim | Outcome | Reason |
|---|---|---|
| table1-low-alpha-task | not_reproduced | Task z = +8.50, +10.49, +8.14 (cell 19). Power rises after the task in all 24 readings, the opposite of the claim. |
| table1-low-alpha-age | partially_reproduced | Only the middle region is significant (z = -2.49, p = 0.013). Frontal p = 0.063 and occipital p = 0.091. Partial in all 24 readings (cell 21). |
| table1-low-alpha-interaction | not_reproduced | z = -0.75, -1.93, -0.52 (cell 23). No positive interaction in any reading. |
| table1-high-alpha-age | reproduced | z = -6.93, -6.36, -7.04, and in all 24 readings (cell 25). |
| table1-high-alpha-no-task-effect | reproduced | p = 0.50, 0.88, 0.19 under the deciding treatment coding, in all 6 readings (cell 27). Under sum coding, a non-deciding variant, the occipital task effect is significant (p = 0.0087). |
| table1-high-alpha-interaction-occipital | not_reproduced | Occipital z = -0.71. Where a reading gives significance, the sign is negative (cell 29). |
| table1-offset-age | reproduced | z = -11.5, -10.9, -12.6, all readings (cell 31). |
| table1-offset-task-frontal | not_reproduced | Frontal is significant but negative (z = -3.37), all readings (cell 33). |
| table1-offset-no-interaction | reproduced | p = 0.30, 0.089, 0.32, and under both discard readings (cell 35). |
| table1-exponent-age | reproduced | z near -10 in every region, all readings (cell 37). |
| table1-exponent-task | not_reproduced | z = -4.16, -2.32, -1.89. The exponent falls after the task (cell 39). |
| table1-exponent-interaction | not_reproduced | Significant in all regions but negative (z = -2.49, -3.48, -3.18) (cell 41). |
| discussion-exponent-older-steepen-less | reproduced, by the letter of the criterion | The interaction is significant and the older group's mean change is the smaller signed value in all regions (e.g. frontal -0.101 against -0.050, cell 43). Neither group steepens, so the substance is not supported. See B1. |
| fig3a-low-alpha-no-age-difference | not_reproduced | Middle region, post-task, p = 0.014. At least one difference is significant in all 6 readings (cell 45). |
| fig3a-low-alpha-younger-decrease | not_reproduced | All three changes are increases (+0.10 to +0.11), all 24 readings (cell 47). |
| fig3a-low-alpha-older-occipital-decrease | not_reproduced | The occipital change is an increase (+0.092, p = 0.19) (cell 49). |
| fig3b-high-alpha-age | reproduced | All six comparisons are lower in older adults, largest p about 1e-7 (cell 51). |
| fig3b-high-alpha-younger-no-change | reproduced | Corrected p = 1 in all regions, all 6 readings (cell 53). |
| fig3b-high-alpha-older-middle-change | not_reproduced | Middle difference about 0, p = 1, all 24 readings (cell 55). |
| fig3c-offset-age | reproduced | Six of six, all readings (cell 57). |
| fig3c-offset-younger-no-change | reproduced | Smallest p = 0.11 under the deciding test, both readings (cell 59). The paired variant finds a frontal decrease (p = 0.0015). |
| fig3c-offset-older-change | partially_reproduced | Frontal decrease p = 0.0076, middle p = 0.084, occipital not significant (cell 61). The direction is a decrease, as in the text and against Figure 3c. Partial in 7 of 8 readings, reproduced in 1. |
| fig3d-exponent-age | reproduced | Six of six, all readings (cell 63). |
| fig3d-exponent-task | not_reproduced | All six changes are decreases, four of them significant (cell 65). |
| fig4b-low-alpha-wpli-younger-decrease | not_reproduced | 0 pairs lower, 1 higher. No pair is lower in any reading (cell 69). |
| fig4c-low-alpha-wpli-older-mixed | partially_reproduced (rests on assumptions) | 0 pairs lower, 3 higher (cell 71). Not reproduced in 4 of 16 readings (rank-sum with "pieces") and without ICA removal. |
| fig4e-high-alpha-wpli-younger-decrease | not_reproduced | 0 significant pairs under the adopted readings, and none lower in any (cell 73). |
| fig4f-high-alpha-wpli-older-decrease | not_reproduced | 0 significant pairs under the adopted readings. The paired readings are mostly increases (cell 75). |
| fig4g-high-alpha-wpli-age-pre | reproduced | 965 pairs lower in older adults, 0 higher, all readings (cell 77). |
| fig4-high-alpha-wpli-no-age-post | not_reproduced | 1571 pairs lower. At least 236 in every reading (cell 79). |
| table2-low-alpha-efficiency | not_reproduced | 0 of 6 terms have the right sign and significance. Task is positive (cell 82). |
| table2-high-alpha-efficiency | not_reproduced | 2 of 6 terms (the two age terms), below the three needed for partial, all 32 readings (cell 84). |
| fig5a-low-alpha-efficiency-no-age-difference | reproduced | Corrected p = 1 for all four comparisons, all 16 readings (cell 86). |
| fig5a-low-alpha-efficiency-younger-decline | not_reproduced | Both changes are small increases, all 64 readings (cell 88). |
| fig5a-low-alpha-efficiency-older-no-change | reproduced (rests on an assumption) | p = 0.13 and 0.17 with the proportional threshold (cell 90). 6 of 8 absolute-threshold readings show a significant increase. |
| fig5b-high-alpha-efficiency-age-baseline | reproduced | Older lower for Eglob and Eloc, p about 1e-10, all 32 readings (cell 92). |
| fig5b-high-alpha-efficiency-younger-decline | not_reproduced | Changes of +0.001 and +0.004, p = 1 (cell 94). |
| fig5b-high-alpha-efficiency-older-change | not_reproduced | p = 1 for both, all 64 readings (cell 96). |

**Blocked claims:** the notebook treats none as blocked. I queried the archive. Snapshot 1.0.3 has 17,543 files, and 203 and 230 participants in the two age groups. By file identifier, the four snapshots differ only in `README.md`, `CHANGES` and `dataset_description.json`, as cell 0 says.

## B. Problems

1. **[affects a conclusion]** `less_steepening` (cells 16, 43) and the claims file. The criterion asks only for a smaller mean post-minus-pre change in older adults. It is met here because their exponent *falls* more, while the claim is about a smaller *increase*. "Reproduced" therefore needs this caveat beside it. The gap is in the claims file, which did not foresee a negative task effect.

2. **[affects a conclusion]** Cells 14, 71. fig4c is partial only under assumed choices: 6 s segments (when the rank-sum test is used) and automatic ICA removal. It rests on 3 of 2016 pairs, all increases, so "mixed" directions are not seen in any reading. It should be marked as assumed.

3. **[affects a conclusion]** Cells 14, 90. fig5a-older-no-change depends on reading the threshold as a proportion of edges. That choice is defensible. However, the claims file's check notes say the cited thresholding paper supports it less than implied, because it is cited for the metrics. Cell 14 still uses that citation as support. The outcome should be marked as assumed.

4. **[does not affect a conclusion, as far as the outputs show]** Cells 4, 12. `participants.tsv` has a column `late_ses1`, described as "there are late trigger in datasets; datasets are probable not continuous".
   - It is non-zero for 69 of the 433 participants (31 younger, 38 older).
   - The notebook and helper never mention it. They handle only the 14 recordings, from 13 participants, with a `boundary` event.
   - All 13 of those participants are flagged, which leaves 56 flagged participants unexamined.
   - Undetected breaks would affect filtering, Welch windows and wPLI. The large age and low-alpha task effects are unlikely to turn on this. The near-threshold ones could (fig3a middle post p = 0.014, fig4c).

5. **[does not affect a conclusion, as far as the outputs show]** Cell 6. The 60 s clean-data limit is an assumption. It drops 15 participants, leaving 196 and 222 against the paper's 198 and 227. Other limits are shown only as participant counts, never as outcomes. Claims near threshold could move: low-alpha age in the middle region, fig3a middle post, and fig3c older middle (p = 0.084).

6. **[does not affect a conclusion]** `remove_components`. ICLabel is applied to FCz-referenced data filtered at 0.5 to 45 Hz. It was developed for average-referenced data with a wider band (1 to 100 Hz), and the library's warnings are suppressed. The notebook does not state this departure. The ICA is also fitted on every third sample, about 15,000 samples for 64 channels, which is few. Cell 4 shows a median of 0 muscle components removed, so muscle activity may remain. Running without ICA changes only fig4c (problem 2).

7. **[does not affect a conclusion]** `spectral`, cell 15. The helper computes the FOOOF fit quality (`r2`) and silently leaves failed fits as NaN, which `nanmean` then skips. The notebook reports neither the fit quality nor the number of failures.

8. **[does not affect a conclusion]** `beta_glmm`. The final gradient is returned but never printed or checked, so convergence of the models is not shown.

9. **[does not affect a conclusion]** Cell 13, `measures`. Five of the paper's electrodes are not in the files (AFz, Fpz, Iz, P9, P10), which is stated. The wPLI network uses the 64 recorded electrodes and leaves out FCz, although FCz is in the paper's montage and is restored for the spectra. This is said only in code comments, not as an assumption.

10. **[does not affect a conclusion]** Cells 8, 9, 98. The pre/post exchange is useful and properly labelled as not deciding.
    - Exchanging the labels moves the task-term correlation with Table 1 from -0.96 to +0.96, and the same-sign count from 3 to 9 of 12.
    - This suggests a label reversal somewhere, but does not show whose. The electrode-offset drift supports the files' labels and is not proof, as cell 9 says.
    - Exchange does not rescue the connectivity and efficiency claims as a group: only fig4b changes, and on a single pair.

**Claims file against the paper:** I found no misreading in the text I could check. The problem-1 criterion is a gap, not a misreading.

**Checks that passed on synthetic data:**
- Global efficiency and both local versions match bctpy.
- wPLI matches an independent calculation.
- The spectrum matches scipy's Welch to 0.0003 log units.
- The beta GLMM recovers known effects. Its interaction test rejects 3% of 60 null simulations, and Laplace agrees with 15-point quadrature to about 0.02 in z.
- Filter edges, design coding, region sizes and the rank-sum and edge-test signs are correct.

There is no train/test split, so leakage does not apply. The claims state no chance level.

## C. What I could not check

- **The real-data run.** I did not download recordings or re-run the notebook, so the EDF reader, ICA and ICLabel results are checked by reading and by cell 4's ranges only. A before/after trace and component maps for a few recordings would help.
- **Recording continuity.** A table of `late_ses1` against detected breaks, and the outcomes without the 69 flagged participants, would settle problem 4.
- **Sensitivity to the exclusion limit.** The outcome table repeated at 30, 90 and 120 s would settle problem 5.
- **Fit quality and convergence.** R² per region, group and time, the count of failed fits, and the largest GLMM gradient would settle problems 7 and 8.
- **glmmTMB itself.** R was not available to me. One model of each kind fitted in glmmTMB on exported values would confirm the custom fit directly.
- **The paper's figures.** Only the text is supplied, so I could not check the claims file's readings of Figures 1 to 5, including the wPLI range of 0.26 to 0.43 used to support 6 s segments. In cell 67, 6 s low-alpha wPLI is 0.41 to 0.44, at or just above the top of that range. "Pieces" gives 0.21 to 0.33 across both bands, partly below it.
- **The true order of pre and post.** The archive holds only recording years. Acquisition times from the original BrainVision headers would be needed.

## End of run

25 turns, 5 minutes, $1.91 at API prices, result: success.
