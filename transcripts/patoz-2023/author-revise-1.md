# patoz-2023 · author-revise-1 · run 52162316679

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/patoz-2023/verifier-1-report.md; ls -R entries/patoz-2023 | head -60; ls transcripts/patoz-2023 questions paper | head -60; wc entries/patoz-2023/* docs/protocol.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3dd66a59-dbfc-4efa-afa1-479a296cfc75/tool-results/byhfifsv1.txt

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
Sun Dec 27 20:03:11 UTC 2026
**A. Outcomes**

My count from the claims file is 23 claims: 22 reproduced, 1 partially reproduced, none blocked. `docs/` was not among my materials. I therefore applied "Reader, step 3" only as the claims file paraphrases it: first readings decide claims of absence, and other claims may be met under an allowed reading, one change at a time.

| Claim | My outcome | Reason |
|---|---|---|
| speed-matched-selection | reproduced | Cell 16: mean 1.125 ± 0.214 m/s, with 54 PD and 41 controls (walk 01 speed, bounds excluded). All are within tolerance. There are two controls too many (24 M/17 F against 23/16); the PD sexes match exactly. |
| table1-groups-matched | reproduced | Cell 22: p = 0.13, 0.39, 0.36 and 0.62, with all means in tolerance. |
| table1-timed-up-and-go | reproduced | Cell 24: 10.77 against 9.99, p = 0.031. Six controls have no value. |
| table1-pd-severity | reproduced | Cell 26: Hoehn-Yahr 2.19, UPDRS total 29.9 (n = 53). The motor score of 18.8 is outside tolerance, so the paper means the total. |
| updrs-speed-correlation | reproduced | Cell 28: r = 0.356, p = 0.0089, n = 53 with the total score. The motor score gives 0.279, significant but outside tolerance. |
| strides-per-subject | reproduced, rests on the turn assumption | Cell 34: 79.0 ± 15.9 per foot under O1a and 71.9 ± 15.3 under O1b, against 73 ± 14. |
| table2-shorter-stride-time | reproduced | Cell 38: 1071 against 1108 ms, p = 0.031. It is significant under every pooled variant. |
| higher-cadence | reproduced | Cell 40: 1.834 under (a) and 1.888 under (c). The match is in strides/min; in steps/min it is about 3.7, so the paper's printed unit is wrong. |
| table2-shorter-single-support | reproduced | Cell 42: 379.5 against 395.7 ms, p = 0.025, both in tolerance. It is significant in every pooled variant. |
| table2-relative-times-similar | reproduced | Cell 44: p = 0.36, 0.34 and 0.28, means in tolerance. It is fragile: with the reconstructed 39 controls, stan
[... 141 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 40,420p docs/protocol.md
```

```
on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
pipeline is described in [pipeline.md](pipeline.md).

## Reader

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
[... 361 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 420,819p docs/protocol.md
```

```
the notes. The outcome is the one under the claim's own seed: the criterion
  is applied as it is written. When the five do not all give that outcome,
  set `seed_sensitive: true` on the outcome (step 5).
- **Put loading and reusable measures in a helper module**, so later notebooks
  on the dataset can import it. Say in its docstring where a parameter comes
  from: the claim's criterion (which cites the paper or its code), the
  passage of the paper it was taken from (author, step 1.6), an assumption
  (say what and why), or a standard choice for a detail that cannot change a
  result (say so).
- **Keep it fast.** Reduce the data to what the analysis needs as it loads.
  Aim for under ten minutes, and keep every notebook under sixty in your own
  run. The verifier's re-run and the pull request's checks allow eighty, as a
  download from the archive can be slower there; that margin is not for
  using. If the analysis
  runs many small model fits, limit linear-algebra threads to one.
- **Keep it within memory.** The runner has 16 GB of memory and 4 CPUs, shared
  with the agent itself. Read a large file as a stream (decompress and iterate
  over it, or read the slices needed), not whole into memory; hold one large
  file's contents at a time; and run in parallel only as many as fit. A run
  that exhausts the memory ends the whole job, with nothing saved: on
[... 380 more lines not kept]
```

**Agent calls Bash**

```bash
ls questions/patoz* registry 2>/dev/null; git ls-files | grep -i patoz; cat entries/patoz-2023/README.md entries/patoz-2023/entry.yaml entries/patoz-2023/requirements.in entries/patoz-2023/gait.py; ls data ~/.cache 2>/dev/null; which jupyter python; nproc
```

```
attempts/patoz-2023-01.yaml
claims/patoz-2023.yaml
entries/patoz-2023/README.md
entries/patoz-2023/entry.yaml
entries/patoz-2023/gait.py
entries/patoz-2023/reproduce_patoz_2023.ipynb
entries/patoz-2023/requirements.in
entries/patoz-2023/requirements.lock.txt
papers/datasets/patoz-2023.yaml
transcripts/patoz-2023/author-report.md
transcripts/patoz-2023/author.md
transcripts/patoz-2023/claims-check-report.md
transcripts/patoz-2023/claims-check.md
transcripts/patoz-2023/claims-report.md
transcripts/patoz-2023/claims.md
transcripts/patoz-2023/verifier-1-report.md
transcripts/patoz-2023/verifier-1.md
# Patoz et al. (2023) from PhysioNet gaitpdb

Tests the findings of [Patoz et al. (2023)](https://doi.org/10.3389/fnins.2023.1119390) on
[... 379 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/patoz-2023.yaml
```

```
<persisted-output>
Output too large (40.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3dd66a59-dbfc-4efa-afa1-479a296cfc75/tool-results/bl1qdoh4e.txt

Preview (first 2KB):
# Claims for Patoz et al. (2023), "Isolating the speed factor is crucial in gait analysis for
# Parkinson's disease", Frontiers in Neuroscience, doi:10.3389/fnins.2023.1119390.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read: the full text as served by PubMed Central (PMC10160620, open access JATS, flattened),
# with main text, Methods, Tables 1 to 5 and figure legends. The flattened text lost Equation 1
# (the symmetry index); it was read from the JATS of the same article at Europe PMC. That JATS lists
# no supplementary material. The figures' images were not read. The paper links to no analysis
# code; it names only general software (spm1D v0.4.6, Python v3.7.4, Jamovi v1.6.23).
# The reader has not seen the dataset's data or files.
#
# Data the paper used: PhysioNet gaitpdb 1.0.0 (the version it cites), 93 people with Parkinson's
# disease (PD) and 73 controls, from three earlier studies (Yogev 2005, Hausdorff 2007,
# Frenkel-Toledo 2005b). Free walking for 2 min or 100 m along a 25 m level corridor, eight pressure
# sensors under each shoe, vertical ground reaction force at 100 Hz. Participant variables used are
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/patoz-2023-01.yaml
```

```
<persisted-output>
Output too large (41.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3dd66a59-dbfc-4efa-afa1-479a296cfc75/tool-results/bi10gt4lj.txt

Preview (first 2KB):
schema_version: 3
id: patoz-2023-01
datasets:
  - archive: physionet
    id: gaitpdb
    version: 1.0.0
    doi: 10.13026/c24h3n
    relation: primary
paper: doi:10.3389/fnins.2023.1119390
date: '2026-12-27'
entry: patoz-2023
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
ls -R executed 2>/dev/null | head; cat > $TMPDIR/dump.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
a,b=int(sys.argv[2]),int(sys.argv[3])
for i,c in enumerate(nb['cells'][a:b],a):
    print(f"=== [{i}] {c['cell_type']} id={c.get('id')} tags={c['metadata'].get('tags')}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        print('--- out'); 
        if 'text' in o: print(''.join(o['text']))
        elif 'data' in o: print(''.join(o['data'].get('text/plain',''))[:3000])
E
f=executed/patoz-2023/reproduce_patoz_2023.ipynb; [ -f $f ] || f=entries/patoz-2023/reproduce_patoz_2023.ipynb; echo $f; python $TMPDIR/dump.py $f 0 30
```

```
<persisted-output>
Output too large (32.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3dd66a59-dbfc-4efa-afa1-479a296cfc75/tool-results/bpfpnd9qo.txt

Preview (first 2KB):
executed:
patoz-2023

executed/patoz-2023:
reproduce_patoz_2023.ipynb
result.json
executed/patoz-2023/reproduce_patoz_2023.ipynb
=== [0] markdown id=cell-0 tags=None
# Reproducing Patoz et al. (2023) from PhysioNet gaitpdb

**Paper.** Patoz et al. (2023). Isolating the speed factor is crucial in gait analysis for Parkinson's disease.
*Frontiers in Neuroscience*. [doi:10.3389/fnins.2023.1119390](https://doi.org/10.3389/fnins.2023.1119390). The claims
file was written from the full text in PubMed Central (PMC10160620). The paper links no analysis code.

**Dataset.** [Gait in Parkinson's Disease](https://physionet.org/content/gaitpdb/1.0.0/), PhysioNet `gaitpdb`, version
1.0.0, doi:10.13026/C24H3N. This is the version the paper cites and the only one published. Every file is read from
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 45,330p attempts/patoz-2023-01.yaml
```

```
output: claim:table1-groups-matched
    measured:
      - 1.146
      - 1.172
      - 63.19
      - 64.8
      - 167.4
      - 168.9
      - 72.52
      - 73.75
    notes: p = 0.13 for speed, 0.39 age, 0.36 height, 0.62 mass; with the paper's 39 controls 0.18, 0.31,
      0.38 and 0.66, as printed. PD are 0.026 m/s slower (95% interval -0.059 to 0.007). Two PD have no
      height and one control no mass.
    deviations:
      - 41 controls, not 39; the paper's sample is shown as a variant.
  - claim: table1-timed-up-and-go
    outcome: reproduced
    notebook: reproduce_patoz_2023.ipynb
    output: claim:table1-timed-up-and-go
    measured:
[... 266 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 330,900p attempts/patoz-2023-01.yaml
```

```
notebook: reproduce_patoz_2023.ipynb
    output: claim:table3-stride-symmetry-similar
    measured:
      - 1.41
      - 1.21
    notes: With pairs of consecutive strides (O4 a) the index is 1.41% in PD and 1.21% in controls (p
      = 0.084), within tolerance. This is fragile. When false contacts, which the paper does not mention,
      are removed, p is 0.049 and the test finds a difference. The first reading, the paper's threshold
      as written, decides. One person (JuPt25, 5.3%) has much the largest value; without that person p
      is 0.11, or 0.076 with false contacts removed. Reading O4 (b) gives 0.3 and 0.2%, far from Table
      3, so the paper did not use it. Question for the authors, how contacts registered in swing were
      handled.
    deviations:
      - Assumption. The turns are found by a rule from the stride pattern (peaks of disturbed stride,
        stance and swing times at least 0.6 corridor lengths apart). The paper says only that they were
        "manually identified and removed for each participant" (Data processing, paragraph 2). The turns
        found recur at a steady distance in nearly all walks. Both readings of O1 are shown.
      - 41 controls, not 39 (40 for forces, as SiCo17 has no body mass). The paper left out three controls
        it does not mention; the sample recovered from Table 1 is shown as a variant.
      - Zero-lag filtering (O2 a), and toe-off taken as the first sample under 20 N; the paper states
[... 329 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 20,130p claims/patoz-2023.yaml
```

```
# PROCESSING shared by the claims on gait variables (Materials and methods, sections named):
#  P1 Data processing. Fz of a foot is the sum of its eight sensors; values below 20 N are set to
#     zero; then a fourth-order Butterworth low-pass at 15 Hz. Fz,tot is the sum of the two feet.
#  P2 Data processing. The first 5 s are discarded and the turns at both ends of the corridor,
#     identified by hand, are removed, leaving 73 +/- 14 strides per subject.
#  P3 Temporal variables. Foot-strike and toe-off are crossings of 20 N by Fz, per foot. Stride is
#     foot-strike to next foot-strike of the same foot; stance is foot-strike to toe-off of the
#     same foot; single support is toe-off to foot-strike of the contralateral foot; double support
#     is foot-strike of one foot to toe-off of the contralateral foot. Each but stride time is also
#     given as a percentage of stride time.
#  P4 Force related variables. First and second peak of Fz (Fz,peak1, Fz,peak2), the peak of Fz,tot
#     (Fz,tot,peak), their times after the previous foot-strike; the first local maximum of Fz after
#     foot-strike of the front foot (Fz,peak front), the last local maximum of Fz before toe-off of
#     the back foot (Fz,peak back), their difference (delta Fz) and the time between them (gait
#     weight transfer). Forces are divided by body weight.
#  P5 Symmetry index, Eq. 1. SI = |XR - XL| / (0.5 (|XR| + |XL|)), given in percent (Tables 3, 5).
#  P6 Symmetry index, last paragraph. Values are averaged per participant, and left and right are
#     averaged except in the SI. The coefficient of variation (CV) is standard deviation over mean.
#  P7 Statistical analysis. Unpaired two-sided Student's t-tests, PD against control, one value per
#     participant, significance at p <= 0.05, no correction for multiple comparisons mentioned.
[... 91 more lines not kept]
```

**Agent calls Bash**

```bash
f=executed/patoz-2023/reproduce_patoz_2023.ipynb; python $TMPDIR/dump.py $f 0 17 | tail -n +30
```

```
No claim is blocked.
=== [1] code id=cell-1 tags=None
import hashlib
import logging
import time
import warnings
from concurrent.futures import ProcessPoolExecutor
from itertools import combinations

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import spm1d
from scipy import stats

import gait

warnings.filterwarnings("ignore", category=RuntimeWarning)
pd.set_option("display.width", 200, "display.max_columns", 40, "display.max_rows", 200)
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "font.size": 9})
[... 358 more lines not kept]
```

**Agent calls Bash**

```bash
f=executed/patoz-2023/reproduce_patoz_2023.ipynb; python $TMPDIR/dump.py $f 17 36
```

```
=== [17] markdown id=cell-17 tags=None
**Result: reproduced.** Under every combination the three values are within tolerance. The speed of walk 01
with the bounds excluded comes closest, with 54 PD and 41 controls (mean speed 1.125 m/s, 36 men and 18 women
with PD as in Table 1, 24 men and 17 women in the control group against 23 and 16). It is used below. With the bounds
included one more control (SiCo26, 1.000 m/s) enters.
=== [18] markdown id=cell-18 tags=None
### Which controls the paper left out

The PD group matches the paper exactly and the control group has two or three people too many. The cell below
asks whether Table 1 tells who they are. It tries every way of removing three of the 42 controls of the inclusive
range that leaves 23 men and 16 women, and counts for how many of five variables the mean, the standard
deviation and the p-value all round to those of Table 1. This is not used to decide any outcome; the sample it
finds is a variant below.
=== [19] code id=cell-19 tags=['finding-paper-controls']
table1 = {"Age": (65, 9, 0.31, 0), "height_cm": (169, 9, 0.38, 0), "Weight": (74, 13, 0.66, 0),
          "speed": (1.17, 0.09, 0.18, 2), "TUAG": (10.0, 1.4, 0.03, 1)}  # control mean, SD, p, decimals (Table 1)
inc = people.loc[INCLUSIVE]
pd_group, co_group = inc[inc.group == "PD"], inc[inc.group == "CO"]
found = []
for out in combinations(co_group.index, 3):
[... 227 more lines not kept]
```

**Agent calls Bash**

```bash
f=executed/patoz-2023/reproduce_patoz_2023.ipynb; python $TMPDIR/dump.py $f 36 54
```

```
=== [36] code id=cell-36 tags=None
fig, axes = plt.subplots(3, 1, figsize=(9, 5.2), sharex=True, sharey=True)
for ax, i in zip(axes, ("GaPt12", "JuCo13", "SiPt13")):
    for f, name, c in zip(FIRST[i], ("left foot", "right foot"), ("#257de0", "#00b894")):
        on, off = gait.contacts(gait.lowpass(f), True)
        ax.plot(on[:-1] / 100, np.diff(on) / 100, color=c, lw=1.5, label=name)
    for lo, hi in INFO[i]["windows"]:
        ax.axvspan(lo, hi, color="0.88", lw=0)
    ax.set_ylim(0.8, 1.6); ax.set_title(i, loc="left"); ax.set_ylabel("stride time (s)")
    print(i, "strides plotted outside the axes:", sum(int(((np.diff(gait.contacts(gait.lowpass(f), True)[0]) / 100 > 1.6) |
          (np.diff(gait.contacts(gait.lowpass(f), True)[0]) / 100 < 0.8)).sum()) for f in FIRST[i]))
axes[0].legend(frameon=False, ncol=2, loc="upper right"); axes[-1].set_xlabel("time (s); grey, removed as a turn")
plt.tight_layout(); plt.show()
--- out
GaPt12 strides plotted outside the axes: 2
JuCo13 strides plotted outside the axes: 2
SiPt13 strides plotted outside the axes: 0

--- out
<Figure size 900x520 with 3 Axes>
[... 212 more lines not kept]
```

**Agent calls Bash**

```bash
f=executed/patoz-2023/reproduce_patoz_2023.ipynb; python $TMPDIR/dump.py $f 54 90
```

```
<persisted-output>
Output too large (45.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3dd66a59-dbfc-4efa-afa1-479a296cfc75/tool-results/bbgsxbia5.txt

Preview (first 2KB):
=== [54] markdown id=cell-54 tags=None
**Result: reproduced.** None of the three percentages differs (p = 0.36, 0.34 and 0.28; differences of 0.33 to 0.40 points) and
the means are within tolerance. This is close: with the paper's 39 controls the p-values are 0.065, 0.053 and 0.039
(paper 0.07 for each), so stance time would pass the threshold in this processing. In Ga alone all three differ
(p below 0.01).
=== [55] markdown id=cell-55 tags=None
### table2-double-support-stance-ms-similar

> Double support time and stance time in ms do not differ between PD and controls.
=== [56] code id=cell-56 tags=['claim:table2-double-support-stance-ms-similar']
cols = [("mean", "double"), ("mean", "stance")]
print(compare(cols, M, expected=EXP).to_string())
variants(cols)
--- out
                   PD    PD_sd        CO    CO_sd     diff   ci_low  ci_high       t       p  nPD  nCO  exp_PD  exp_CO  in_tol
mean double  156.7216  21.1113  158.4824  24.8248  -1.7608 -11.1325   7.6109 -0.3731  0.7099   54   41     146     145    True
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
f=executed/patoz-2023/reproduce_patoz_2023.ipynb; python $TMPDIR/dump.py $f 57 68
```

```
=== [57] markdown id=cell-57 tags=None
**Result: reproduced.** Double support differs by -1.8 ms (p = 0.71) and stance by -19 ms (-42 to 3 ms, p = 0.096), and the means are
within tolerance. No variant makes either significant. In Ju alone stance is 55 ms shorter in PD (p = 0.006).
=== [58] markdown id=cell-58 tags=None
### Which reading of the coefficient of variation the paper supports (O3)

The paper says only that the CV is the standard deviation over the mean, and that apart from the symmetry index "no
distinction was made between left and right values". Reading (a) takes a CV per foot and averages, (b) pools the
strides of both feet, so that a difference between the feet adds to the CV. The cell compares both with the CVs the
paper prints for seven force variables that no claim of this attempt rests on.
=== [59] code id=cell-59 tags=['sanity']
printed = {"peak2": (5.4, 4.5), "t_peak1": (12.9, 11.3), "t_peak2": (7.1, 7.6), "tot_b": (5.1, 4.8), "back": (6.4, 5.4), "gwt": (24.6, 21.0),
           "t_tot_b": (26.4, 23.8)}  # Table 4, coefficient of variation, PD and control
rows = {}
for k, want in printed.items():
    got = {r: [M.loc[MAIN, ("cv_" + r, k)][people.group[MAIN] == g].mean() for g in ("PD", "CO")] for r in "ab"}
    rows[k] = {"paper PD": want[0], "(a) PD": got["a"][0], "(b) PD": got["b"][0], "paper CO": want[1], "(a) CO": got["a"][1], "(b) CO": got["b"][1],
               "off by (a), %": 100 * np.mean([abs(x / w - 1) for x, w in zip(got["a"], want)]),
               "off by (b), %": 100 * np.mean([abs(x / w - 1) for x, w in zip(got["b"], want)])}
print(pd.DataFrame(rows).T.round(1).to_string())
[... 166 more lines not kept]
```

**Agent calls Bash**

```bash
f=executed/patoz-2023/reproduce_patoz_2023.ipynb; python $TMPDIR/dump.py $f 68 80
```

```
=== [68] code id=cell-68 tags=['claim:table3-temporal-asymmetry']
for r, label in (("a", "O4 (a), SI of each consecutive right and left pair"), ("b", "O4 (b), SI of the two feet's means")):
    cols = [("si_" + r, c) for c in ("single", "double", "stance")]
    print("\n" + label)
    print(compare(cols, M, expected=EXP).to_string())
    variants(cols)
dots([("si_a", c) for c in ("stride", "single", "double", "stance")], ["SI stride (%)", "SI single support (%)", "SI double support (%)", "SI stance (%)"])
--- out

O4 (a), SI of each consecutive right and left pair
                  PD   PD_sd      CO   CO_sd    diff  ci_low  ci_high       t       p  nPD  nCO  exp_PD  exp_CO  in_tol
si_a single   6.8953  4.5132  4.6462  3.2438  2.2491  0.5969   3.9014  2.7031  0.0082   54   41     6.5     4.1    True
si_a double  11.9879  6.6766  8.5727  4.5267  3.4153  1.0091   5.8215  2.8186  0.0059   54   41    12.6     8.6    True
si_a stance   3.7163  2.3658  2.6854  1.4429  1.0309  0.1994   1.8623  2.4622  0.0157   54   41     3.7     2.5    True

Difference PD minus control, with p:
                                      si_a single        si_a double        si_a stance
main                             +2.25 (p 0.0082)   +3.42 (p 0.0059)   +1.03 (p 0.0157)
turns +/-1 stride (O1b)          +2.19 (p 0.0101)   +3.44 (p 0.0058)   +1.02 (p 0.0178)
one filter pass (O2b)            +2.22 (p 0.0117)   +3.17 (p 0.0091)   +1.02 (p 0.0178)
[... 194 more lines not kept]
```

**Agent calls Bash**

```bash
f=executed/patoz-2023/reproduce_patoz_2023.ipynb; python $TMPDIR/dump.py $f 80 100; date -u; cat executed/patoz-2023/result.json | head -40; ls executed/patoz-2023 tools
```

```
=== [80] markdown id=cell-80 tags=None
**Result: reproduced.** With the largest maximum in each half of stance (O5 a, which decides) none of the six tests is significant (p = 0.25 to
0.80) and all means are within tolerance. With the first and last local maximum (O5 b) the first peak comes 16 ms earlier in
PD (p = 0.022), but those means are further from Table 4 (141 ms in PD against 163).
=== [81] markdown id=cell-81 tags=None
### table4-time-to-total-peak-similar

> The time to Fz,tot,peak does not differ between PD and controls, in ms or as a percentage
> of stride time.
=== [82] code id=cell-82 tags=['claim:table4-time-to-total-peak-similar']
cols = [("mean", "t_tot"), ("mean", "t_tot_pct")]
print("O6 (a)(i), over stance, from the latest foot-strike (decides)")
print(compare(cols, M, expected=EXP).to_string())
variants(cols)
print("\nOther readings: _ii from the foot-strike that begins the stance; _b over the first double support")
print(compare([("mean", c) for c in ("t_tot_ii", "t_tot_ii_pct", "t_tot_b", "t_tot_b_pct")], M, expected=EXP).to_string())
--- out
O6 (a)(i), over stance, from the latest foot-strike (decides)
                     PD    PD_sd       CO    CO_sd    diff  ci_low  ci_high       t       p  nPD  nCO  exp_PD  exp_CO  in_tol
mean t_tot      56.2087  13.5928  59.2380  16.4202 -3.0293 -9.1480   3.0895 -0.9831  0.3281   54   41    63.0    61.0    True
[... 355 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -A12 "id: table2-temporal-variability\|id: table4-force-variability" claims/patoz-2023.yaml; grep -n -A14 "criterion:" claims/patoz-2023.yaml | grep -n -i "O3\|partial" ; f=$(git grep -l "verifications:" -- attempts | head -3); echo $f; for x in $(echo $f | head -1); do grep -n -A45 "^verifications:" $x; done; ls schemas* docs | head -40; grep -n -i "coefficient of variation\|manually\|no distinction\|distinction\|sensor\|noise\|swing" paper/*.txt | cut -c1-900
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
f=executed/patoz-2023/reproduce_patoz_2023.ipynb; python $TMPDIR/dump.py $f 100 120; sed -n 28,40p <(python $TMPDIR/dump.py $f 0 1); sed -n 498,506p claims/patoz-2023.yaml; sed -n 845,852p claims/patoz-2023.yaml; sed -n 575,640p claims/patoz-2023.yaml | grep -n -A10 criterion; python - <<'E'
import json
a=json.load(open('entries/patoz-2023/reproduce_patoz_2023.ipynb'));b=json.load(open('executed/patoz-2023/reproduce_patoz_2023.ipynb'))
print(len(a['cells']),len(b['cells']), all(x['source']==y['source'] for x,y in zip(a['cells'],b['cells'])))
E
grep -n -A60 '"verifications"' schemas/attempt.schema.json | head -110; grep -n "verification\|handover" tools/entry.py | head -40
```

```
=== [100] markdown id=cell-100 tags=None
**Result: reproduced.** The largest |t| is 1.95 against a critical 2.94, and the largest difference is 0.09 BW, at 83% of stance. No variant
exceeds the threshold.
=== [101] markdown id=cell-101 tags=None
## Summary

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method.

| Claim | Outcome |
|---|---|
| speed-matched-selection | reproduced |
| table1-groups-matched | reproduced |
| table1-timed-up-and-go | reproduced |
| table1-pd-severity | reproduced |
| updrs-speed-correlation | reproduced |
| strides-per-subject | reproduced |
| table2-shorter-stride-time | reproduced |
| higher-cadence | reproduced |
| table2-shorter-single-support | reproduced |
[... 157 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
p='entries/patoz-2023/gait.py'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
r('''Z_TURN, Z_EDGE = 5.0, 3.0  # assumption, see find_turns
''','''Z_TURN, Z_EDGE, APART = 5.0, 3.0, 0.6  # assumption, see find_turns; the notebook varies all three
''')
r('''def find_turns(feet_events, speed):''','''def find_turns(feet_events, speed, z_turn=Z_TURN, z_edge=Z_EDGE, apart=APART, half=None, first=0.0):''')
r('''    A turn is a peak of z of at least Z_TURN, and turns are at least 0.6 of a corridor length apart at the
''','''    A turn is a peak of z of at least z_turn, and turns are at least `apart` corridor lengths apart at the
''')
r('''either foot, that follow each other with z of at least Z_EDGE. So''','''either foot, that follow each other with z of at least z_edge. So''')
r('''stay''','''stay''',s.count('stay'))
r('''(stopping) are removed too.
''','''(stopping) are removed too.

    The defaults are this attempt's own choice. Two variants test the rule itself. half: a turn covers a fixed
    time, this many seconds on each side of its peak, however regular the strides there are, so that what is
    removed does not depend on how irregular it is. first: strides that begin before this time (s) are not
    used to find turns, so that the start of the walk cannot be taken for one.
''')
r('''    s = np.array(sorted(rows))
    windows''','''    s = np.array(sorted(r for r in rows if r[0] >= first))
    windows''')
r('''    apart = 0.6 * CORRIDOR / speed
    disturbed = s[:, 2] >= Z_EDGE
''','''    apart_s = apart * CORRIDOR / speed
    disturbed = s[:, 2] >= z_edge
''')
r('''        if s[i, 2] < Z_TURN:''','''        if s[i, 2] < z_turn:''')
r('''abs(c - q) >= apart for''','''abs(c - q) >= apart_s for''')
r('''            windows.append(grow(i))
    if''','''            windows.append(grow(i) if half is None else (c - half, c + half))
    if''')
r('''last=False, curves=False):
    """One''','''last=False, curves=False,
                 detector=None):
    """One''')
r('''    after it, "keep" removes none. A''','''    after it, "keep" removes none. detector: options of find_turns other than its defaults. A''')
r('''for x in f], speed)
    bw''','''for x in f], speed, **(detector or {}))
    bw''')
r('''    total = removed_events = 0
''','''    total = removed_events = in_turns = 0
''')
r('''        total += int(after.sum())
''','''        total += int(after.sum())
        in_turns += int((after & hit).sum())
''')
r('''    info = dict(turns=len(centres), centres=centres, windows=windows, strides_after_5s=total,
''','''    end = len(left) / FS
    info = dict(turns=len(centres), centres=centres, windows=windows, strides_after_5s=total, in_turns=in_turns,
                analysed_s=end - SKIP, window_s=sum(max(0.0, min(hi, end) - max(lo, SKIP)) for lo, hi in windows),
''')
r('''    out |= {("si_a", c)''','''    # share of the pooled variance that comes from the difference between the feet's means, not from stride to stride
    n = {k: x[v].count() for k, x in (("L", left), ("R", right))}
    within = ((n["L"] - 1) * sl**2 + (n["R"] - 1) * sr**2) / (n["L"] + n["R"] - 1)
    out |= {("between", c): 100 * (1 - within[c] / t[c].var()) for c in v}
    out |= {("si_a", c)''')
open(p,'w').write(s)
E
git diff entries/patoz-2023/gait.py | head -120
python -c "import spm1d,scipy,requests,pandas;print(pandas.__version__)"; nproc; ls -a | head -30
```

```
diff --git a/entries/patoz-2023/gait.py b/entries/patoz-2023/gait.py
index bbdb66ea..879dc398 100644
--- a/entries/patoz-2023/gait.py
+++ b/entries/patoz-2023/gait.py
@@ -36,7 +36,7 @@ SKIP = 5.0  # s (Paper, Data processing)
 CORRIDOR = 25.0  # m (Paper, Experimental procedure)
 G = 9.81
 MIN_CONTACT, MIN_GAP = 0.30, 0.10  # s, variant, see above
-Z_TURN, Z_EDGE = 5.0, 3.0  # assumption, see find_turns
+Z_TURN, Z_EDGE, APART = 5.0, 3.0, 0.6  # assumption, see find_turns; the notebook varies all three
 
 _session = requests.Session()
 _sums = {}
@@ -125,15 +125,20 @@ def contacts(f, clean=False):
     return on, off
 
 
-def find_turns(feet_events, speed):
+def find_turns(feet_events, speed, z_turn=Z_TURN, z_edge=Z_EDGE, apart=APART, half=None, first=0.0):
     """Time windows (s) of the turns, from the stride pattern (O1, ASSUMPTION).
[... 136 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
p='entries/patoz-2023/gait.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r('''window_s=sum(max(0.0, min(hi, end) - max(lo, SKIP)) for lo, hi in windows),
''','''window_s=covered(windows, SKIP, end),
''')
r('''def local_max(f):''','''def covered(windows, start, end):
    """Seconds between start and end that lie in any of the windows, overlaps counted once."""
    total, reached = 0.0, start
    for lo, hi in sorted(windows):
        lo, hi = max(lo, reached), min(hi, end)
        if hi > lo:
            total, reached = total + hi - lo, hi
    return total


def local_max(f):''')
r('''    after it, "keep" removes none. detector: options of find_turns other than its defaults. A stride is kept only if both feet's events around it are complete.
''','''    after it, "keep" removes none. detector: options of find_turns other than its defaults. A stride is kept
    only if both feet's events around it are complete.
''')
open(p,'w').write(s)
E
cat > $TMPDIR/proto.py <<'E'
import sys,time,warnings; sys.path.insert(0,'entries/patoz-2023'); warnings.simplefilter('ignore')
import numpy as np,pandas as pd,gait
from concurrent.futures import ProcessPoolExecutor
from itertools import product
people=gait.demographics(); people['speed']=people.Speed_01
MAIN=people.index[(people.speed>1)&(people.speed<1.3)]
F=gait.read_many([i+'_01' for i in MAIN]); FIRST={i:F[i+'_01'] for i in MAIN}
g=people.group[MAIN]
D={f"z_turn {a}, z_edge {b}, apart {c}":dict(z_turn=a,z_edge=b,apart=c) for a,b,c in product((4,5,7),(2,3,4),(.4,.6,.8))}
D|={"fixed 2 s":dict(half=2.),"fixed 3 s":dict(half=3.),"fixed 4 s":dict(half=4.),"no start":dict(first=5.)}
def run(k):
    warnings.simplefilter('ignore'); return gait.analyse(FIRST,people,detector=D[k])
if __name__=='__main__':
    t=time.time()
    with ProcessPoolExecutor(4) as p: R=dict(zip(D,p.map(run,D)))
    print(time.time()-t)
    six=["single","single_pct","double","double_pct","stance","stance_pct"]
    rows={}
    for k,(m,info) in R.items():
        T=lambda c:gait.ttest(m[c],g)
        def cnt(r):
            x=[T((r,c)) for c in six]; return sum(y['p']<=.05 and y['diff']>0 for y in x)
        rows[k]=dict(strides=m[('n','strides_foot')].mean(),turns=np.mean([i['turns'] for i in info.values()]),b=cnt('cv_b'),a=cnt('cv_a'),
          **{q:T(c)['p'] for q,c in dict(cvst=('cv_a','stride'),si=('si_a','stride'),st=('mean','stride'),sg=('mean','single'),pk1b=('cv_b','peak1'),pk1a=('cv_a','peak1'),fr_a=('cv_a','front'),fr_b=('cv_b','front'),sis=('si_a','stance'),sisg=('si_a','single'),sid=('si_a','double'),tot=('mean','tot'),totb=('mean','tot_b')).items()})
    pd.set_option('display.width',250,'display.max_columns',40)
    print(pd.DataFrame(rows).T.round(4).to_string())
    m,info=R["z_turn 5, z_edge 3, apart 0.6"]
    I=pd.DataFrame(info).T[['turns','strides_after_5s','in_turns','bad_events','kept','analysed_s','window_s']].astype(float)
    I['pct']=100*I.in_turns/I.strides_after_5s; I['pct_s']=100*I.window_s/I.analysed_s
    I['wl']=[np.median([b-a for a,b in v['windows']]) for v in info.values()]
    print(I.groupby(g).agg(['mean','std']).T.unstack().round(2)); print(I.groupby([people.Study[MAIN],g]).mean().round(2).to_string())
    for c in ('turns','pct','pct_s'): print(c,gait.ttest(I[c],g)['p'])
    print(m['between'][six+['peak1','front','stride']].groupby(g).median().round(1).to_string())
E
python $TMPDIR/proto.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/proto.py", line 2, in <module>
    import numpy as np,pandas as pd,gait
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
ls executed/patoz-2023/ -a; sed -n 520,690p tools/entry.py; which uv; ls -d ~/.cache/uv .venv* 2>/dev/null; echo $TMPDIR
```

```
.
..
.clean-run.json
.venv
reproduce_patoz_2023.ipynb
result.json

def set_python(entry_dir: Path, version: str) -> None:
    """Write `python: "<version>"` into entry.yaml, replacing the field or adding it after `license`."""
    path = entry_dir / "entry.yaml"
    text = path.read_text()
    line = f'python: "{version}"'
    if re.search(r"^python:.*$", text, re.M):
        text = re.sub(r"^python:.*$", line, text, count=1, flags=re.M)
    elif re.search(r"^license:.*$", text, re.M):
        text = re.sub(r"^(license:.*)$", rf"\1\n{line}", text, count=1, flags=re.M)
    else:
        text = text.rstrip("\n") + f"\n{line}\n"
    path.write_text(text)

[... 160 more lines not kept]
```

**Agent**

The entry's own environment exists.

**Agent calls Bash**

```bash
executed/patoz-2023/.venv/bin/python -c 1 && P=executed/patoz-2023/.venv/bin/python; time $P $TMPDIR/proto.py
```

```
26.515207767486572
                               strides   turns    b    a    cvst      si      st      sg    pk1b    pk1a    fr_a    fr_b     sis    sisg     sid     tot    totb
z_turn 4, z_edge 2, apart 0.4  74.9526  4.5263  3.0  0.0  0.3135  0.0407  0.0332  0.0269  0.0010  0.6445  0.0026  0.0001  0.0172  0.0112  0.0057  0.0308  0.0453
z_turn 4, z_edge 2, apart 0.6  75.1737  4.4316  3.0  0.0  0.3230  0.0556  0.0331  0.0265  0.0008  0.4400  0.0020  0.0001  0.0170  0.0106  0.0058  0.0306  0.0451
z_turn 4, z_edge 2, apart 0.8  75.8053  4.2421  1.0  0.0  0.6530  0.2695  0.0275  0.0277  0.0035  0.7729  0.0038  0.0002  0.0307  0.0165  0.0098  0.0293  0.0426
z_turn 4, z_edge 3, apart 0.4  78.7158  4.5263  3.0  0.0  0.3312  0.0640  0.0310  0.0253  0.0009  0.4244  0.0018  0.0001  0.0165  0.0098  0.0055  0.0312  0.0461
z_turn 4, z_edge 3, apart 0.6  78.8684  4.4316  3.0  0.0  0.3122  0.0802  0.0311  0.0246  0.0009  0.4085  0.0013  0.0001  0.0155  0.0081  0.0056  0.0311  0.0460
z_turn 4, z_edge 3, apart 0.8  79.3421  4.2421  1.0  0.0  0.7894  0.2623  0.0266  0.0258  0.0032  0.6764  0.0024  0.0001  0.0271  0.0121  0.0092  0.0300  0.0439
z_turn 4, z_edge 4, apart 0.4  80.2316  4.5263  2.0  0.0  0.3998  0.0605  0.0289  0.0243  0.0011  0.4569  0.0027  0.0001  0.0160  0.0101  0.0053  0.0305  0.0454
z_turn 4, z_edge 4, apart 0.6  80.3684  4.4316  3.0  0.0  0.3830  0.0753  0.0290  0.0237  0.0011  0.4427  0.0020  0.0001  0.0151  0.0085  0.0053  0.0305  0.0453
z_turn 4, z_edge 4, apart 0.8  80.7579  4.2421  1.0  0.0  0.8718  0.2284  0.0254  0.0250  0.0035  0.6891  0.0034  0.0002  0.0255  0.0123  0.0084  0.0299  0.0443
z_turn 5, z_edge 2, apart 0.4  75.2368  4.1474  3.0  0.0  0.3697  0.0423  0.0322  0.0259  0.0010  0.6329  0.0025  0.0001  0.0173  0.0111  0.0061  0.0298  0.0439
z_turn 5, z_edge 2, apart 0.6  75.3000  4.1053  3.0  0.0  0.3950  0.0565  0.0324  0.0263  0.0008  0.4443  0.0021  0.0001  0.0164  0.0105  0.0061  0.0299  0.0439
z_turn 5, z_edge 2, apart 0.8  75.8579  3.9684  0
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/build1.py <<'E'
import json
p='entries/patoz-2023/reproduce_patoz_2023.ipynb'
raw=open(p).read(); nb=json.loads(raw); C=nb['cells']
assert raw==json.dumps(nb,indent=1,ensure_ascii=False)+"\n" or print("format differs")
by={c['id']:c for c in C}
def src(i): return ''.join(by[i]['source'])
def put(i,s): by[i]['source']=s.splitlines(True)
def rep(i,a,b):
    s=src(i); assert s.count(a)==1,(i,s.count(a),a); put(i,s.replace(a,b))
def new(after,kind,cid,s,tags=None):
    c=dict(cell_type=kind,id=cid,metadata={'tags':tags} if tags else {},source=s.splitlines(True))
    if kind=='code': c|=dict(execution_count=None,outputs=[])
    k=[x['id'] for x in C].index(after); C.insert(k+1,c); by[cid]=c
for c in C:
    s=''.join(c['source'])
    c['source']=s.replace("the paper's 39 controls","the probable 39 controls").splitlines(True)

# turns: leave the start of the walk out of the counts and spacings
rep('cell-35','''gaps = pd.DataFrame([''','''# A disturbance in the first 5 s is the start of the walk, not a turn, so it is left out of the counts and distances here
TURNS = {i: [c for c in INFO[i]["centres"] if c >= gait.SKIP] for i in MAIN}
print("Detected 'turns' in the first 5 s, left out below:", sum(INFO[i]["turns"] - len(TURNS[i]) for i in MAIN), "in", sum(INFO[i]["turns"] > len(TURNS[i]) for i in MAIN),
      "people; of all", sum(INFO[i]["turns"] for i in MAIN))
gaps = pd.DataFrame([''')
s=src('cell-35'); s=s.replace('INFO[i]["centres"])','TURNS[i])').replace('turns=INFO[i]["turns"]','turns=len(TURNS[i])')
s=s.replace('for i in MAIN])\nprint("Distance','for i in MAIN if len(TURNS[i]) > 1])\nprint("People with fewer than two turns:", [i for i in MAIN if len(TURNS[i]) < 2])\nprint("Distance')
s=s.replace('''print("\\nPeople whose turns''','''between = pd.DataFrame([dict(study=i[:2], strides_between_turns=np.median(np.diff(TURNS[i])) * 1000 / M.loc[i, ("mean", "stride")], speed=people.speed[i],
                             stride_s=M.loc[i, ("mean", "stride")] / 1000) for i in gaps.who])
print("\\nMedian strides between turns, listed speed (m/s) and stride time (s):"); print(between.groupby("study").median().round(2).to_string())
print("\\nPeople whose turns''')
put('cell-35',s)
new('cell-37','code','cell-37a','''rows = pd.DataFrame({i: dict(turns=len(TURNS[i]), strides=INFO[i]["strides_after_5s"], in_turns=INFO[i]["in_turns"], other_foot=INFO[i]["bad_events"],
                              pct_strides=100 * INFO[i]["in_turns"] / INFO[i]["strides_after_5s"], turn_s=INFO[i]["window_s"],
                              pct_time=100 * INFO[i]["window_s"] / INFO[i]["analysed_s"]) for i in MAIN}).T
print("Per person, after the first 5 s: turns found, strides of both feet, strides removed with the turns, strides dropped because the other")
print("foot's events do not fit, percent of strides removed with the turns, time removed (s), percent of the time removed")
print(rows.groupby(people.group[MAIN]).mean().round(2).to_string())
print(rows.groupby([people.Study[MAIN], people.group[MAIN]]).mean().round(2).to_string())
print("\\nPD against control:"); print(compare(list(rows), rows)[["diff", "ci_low", "ci_high", "p"]].to_string())
print("Most strides dropped for the other foot's events:", rows.other_foot.nlargest(4).astype(int).to_dict())''',['sanity','turns-by-group'])
new('cell-37a','markdown','cell-37b','TODO')
new('cell-37b','code','cell-37c','''SIX = ["single", "single_pct", "double", "double_pct", "stance", "stance_pct"]
DETECTORS = {f"peak {a}, edge {b}, spacing {c}": dict(z_turn=a, z_edge=b, apart=c) for a in (4, 5, 7) for b in (2, 3, 4) for c in (0.4, 0.6, 0.8)}
DETECTORS |= {f"fixed, {h} s each side": dict(half=float(h)) for h in (2, 3, 4)} | {"start of walk not searched": dict(first=gait.SKIP)}


def detect(name):
    warnings.simplefilter("ignore")
    return gait.analyse({i: FIRST[i] for i in MAIN}, people, detector=DETECTORS[name])


with ProcessPoolExecutor(4) as pool:
    SWEEP = dict(zip(DETECTORS, pool.map(detect, DETECTORS)))


def larger(table, r):
    """How many of the six temporal CVs are significantly larger in PD, under reading r of O3."""
    t = [gait.ttest(table.loc[MAIN, ("cv_" + r, c)], people.group[MAIN]) for c in SIX]
    return sum(x["diff"] > 0 and x["p"] <= 0.05 for x in t)


rows = {}
for k, (table, info) in SWEEP.items():
    q = lambda *c: gait.ttest(table.loc[MAIN, c], people.group[MAIN])["p"]
    rows[k] = {"strides": table.loc[MAIN, ("n", "strides_foot")].mean(), "turns": np.mean([info[i]["turns"] for i in MAIN]), "CVs up, pooled": larger(table, "b"),
               "CVs up, per foot": larger(table, "a"), "p SI stride": q("si_a", "stride"), "p CV peak1, pooled": q("cv_b", "peak1"), "p CV peak1, per foot": q("cv_a", "peak1")}
print("Setting used: peak 5, edge 3, spacing 0.6. Strides per foot (paper 73), turns found per person, temporal CVs significantly larger in PD (of 6), p-values")
print(pd.DataFrame(rows).T.round(4).to_string())
tests = {"mean": ["stride", "single", "double", "stance", "single_pct", "double_pct", "stance_pct", "tot", "tot_b", "peak1", "t_peak1", "t_peak1_pct", "peak2", "t_peak2",
                  "t_peak2_pct", "t_tot", "t_tot_pct", "front", "back", "delta", "gwt"], "cv_a": ["stride", "peak1", "front"], "cv_b": SIX + ["stride", "peak1", "front"],
         "si_a": ["stride", "single", "double", "stance", "peak1", "front"]}
rows = {}
for kind, names in tests.items():
    for c in names:
        t = [gait.ttest(table.loc[MAIN, (kind, c)], people.group[MAIN]) for table, _ in SWEEP.values()]
        ps, main_p = np.array([x["p"] for x in t]), gait.ttest(M.loc[MAIN, (kind, c)], people.group[MAIN])["p"]
        rows[f"{kind} {c}"] = {"p, main": main_p, "lowest p": ps.min(), "highest p": ps.max(), "settings with p <= 0.05": int((ps <= 0.05).sum()), "smallest diff": min(x["diff"] for x in t),
                               "largest diff": max(x["diff"] for x in t)}
print(f"\\nEvery test over the {len(SWEEP)} settings (difference PD minus control):"); print(pd.DataFrame(rows).T.round(4).to_string())''',['sanity','turn-detector'])
new('cell-37c','markdown','cell-37d','TODO')
# compare() must exist: it does (cell-21)

# study
new('cell-51','code','cell-51a','''def by_study(column, table=M):
    """Group difference with study means removed, and the F-test of whether it differs between the studies."""
    y = table.loc[MAIN, column].dropna()
    group = (people.group[y.index] == "PD").astype(float).values
    s = pd.get_dummies(people.Study[y.index]).astype(float).values
    fit = lambda x: (lambda b: (b, ((y.values - x @ b) ** 2).sum()))(np.linalg.lstsq(x, y.values, rcond=None)[0])
    x1, x2 = np.column_stack([s, group]), np.column_stack([s, s * group[:, None]])
    (b, r1), (_, r2) = fit(x1), fit(x2)
    df1, df2 = len(y) - 4, len(y) - 6
    se = np.sqrt(r1 / df1 * np.linalg.inv(x1.T @ x1)[-1, -1])
    return {"pooled diff": gait.ttest(y, people.group[y.index])["diff"], "pooled p": gait.ttest(y, people.group[y.index])["p"], "diff within study": b[-1],
            "p within study": 2 * stats.t.sf(abs(b[-1] / se), df1), "p, differs between studies": stats.f.sf((r1 - r2) / 2 / (r2 / df2), 2, df2)}


cols = [("mean", "stride"), ("mean", "single"), ("mean", "tot"), ("mean", "tot_b"), ("si_a", "single"), ("si_a", "double"), ("si_a", "stance"), ("cv_b", "single"), ("cv_b", "single_pct"),
        ("cv_b", "double_pct"), ("cv_b", "peak1"), ("cv_b", "front"), ("cv_a", "front"), ("si_a", "peak1"), ("si_a", "front")]
print("The differences that are significant in the pooled test, with the study taken into account (not the paper's test):")
print(pd.DataFrame({" ".join(c): by_study(c) for c in cols}).T.round(4).to_string())''',['sanity','by-study'])
new('cell-51a','markdown','cell-51b','TODO')

# CV reading
s=src('cell-59')
a=s.index('rows = {}'); b=s.index('print("Window of')
put('cell-59',s[:a]+'''own = {k: tuple(m for m, _ in v) for k, v in EXP_CV.items()}  # the nine CVs that the claims below rest on
distance = {}
for title, want_all in (("Seven force variables no claim rests on", printed), ("The nine CVs the claims rest on", own)):
    rows = {}
    for k, want in want_all.items():
        got = {r: [M.loc[MAIN, ("cv_" + r, k)][people.group[MAIN] == g].mean() for g in ("PD", "CO")] for r in "ab"}
        rows[k] = {"paper PD": want[0], "(a) PD": got["a"][0], "(b) PD": got["b"][0], "paper CO": want[1], "(a) CO": got["a"][1], "(b) CO": got["b"][1],
                   "off by (a), %": 100 * np.mean([abs(x / w - 1) for x, w in zip(got["a"], want)]),
                   "off by (b), %": 100 * np.mean([abs(x / w - 1) for x, w in zip(got["b"], want)])}
    rows = pd.DataFrame(rows).T
    off = distance[title] = rows[["off by (a), %", "off by (b), %"]]
    print(title); print(rows.round(1).to_string())
    print("mean distance from the paper: (a) %.1f%%, (b) %.1f%%; (b) is nearer for %d of %d\\n" % (*off.mean(), (off.iloc[:, 1] < off.iloc[:, 0]).sum(), len(off)))
off = pd.concat(distance.values())
print("All sixteen: (a) %.1f%%, (b) %.1f%%; (b) is nearer for %d\\n" % (*off.mean(), (off.iloc[:, 1] < off.iloc[:, 0]).sum()))
share = M.loc[MAIN, [("between", k) for k in own]].droplevel(0, axis=1)
print("Share of the variance of the pooled strides that is the constant difference between the feet, %, mean over people:")
print(share.groupby(people.group[MAIN]).mean().round(1).to_string())
'''+s[b:])

# temporal variability: full tables under other turn handling
rep('cell-62','''def count(table''','''print("\\nMeans and tolerances of the pooled CVs (O3 b) under other handling of the turns")
for name, table in {"O1 (b), one more stride each side": RESULTS["turns +/-1 stride (O1b)"][0], **{k: SWEEP[k][0] for k in SWEEP if k.startswith("fixed")}}.items():
    print(name); print(compare([("cv_b", c) for c in names], table, expected=EXP)[["PD", "CO", "diff", "p", "exp_PD", "exp_CO", "in_tol"]].to_string())


def count(table''')
# second peak losses
new('cell-79','code','cell-79a','''lost = peaks.assign(first=peaks.peak1.isna(), second=peaks.peak2.isna()).groupby("who")[["first", "second"]].agg(["sum", "mean"])
g = people.group[lost.index]
none = lost["second"]["mean"]
print("Strides without a local maximum in the second half of stance, among the people with a body mass:")
print(pd.DataFrame({"people": none.groupby(g).size(), "strides": peaks.groupby(people.group[peaks.who].values).size(), "strides without": lost["second"]["sum"].groupby(g).sum(),
                    "mean share per person, %": 100 * none.groupby(g).mean(), "people with any": (none > 0).groupby(g).sum(), "over 10%": (none > 0.1).groupby(g).sum(),
                    "over half": (none > 0.5).groupby(g).sum(), "all": (none == 1).groupby(g).sum()}).round(1).to_string())
print("p of the share, PD against control: %.3f" % gait.ttest(100 * none, g)["p"])
print("People who lose over a tenth, %:", (100 * none[none > 0.1]).round(0).astype(int).sort_values(ascending=False).to_dict())
print("Strides without one in the first half:", lost["first"]["sum"][lost["first"]["sum"] > 0].to_dict())
keep = MAIN[MAIN.isin(none.index[none <= 0.1])]
print("\\nSecond peak among people who lose at most a tenth:"); print(compare([("mean", c) for c in names[3:]], M, keep, EXP).to_string())''',['sanity','second-peak-losses'])
new('cell-79a','markdown','cell-79b','TODO')
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write("\n")
E
cp entries/patoz-2023/reproduce_patoz_2023.ipynb $TMPDIR/orig.ipynb
python $TMPDIR/build1.py && python - <<'E'
import json
nb=json.load(open('entries/patoz-2023/reproduce_patoz_2023.ipynb'))
b=[''.join(c['source']) for c in nb['cells'] if c['cell_type']=='code']
print(len(b)); 
import ast
for x in b: ast.parse(x)
E
git diff --stat; grep -n "^compare\|def compare\|EXP_CV = " <(python $TMPDIR/dump.py entries/patoz-2023/reproduce_patoz_2023.ipynb 0 200) | head
time python tools/entry.py run entries/patoz-2023 --fresh
```

```
42
 entries/patoz-2023/gait.py                    |  54 +++++--
 entries/patoz-2023/reproduce_patoz_2023.ipynb | 220 ++++++++++++++++++++++++--
 2 files changed, 243 insertions(+), 31 deletions(-)
270:def compare(columns, table, ids=None, expected=None):
520:EXP_CV = {"stride": ((2.2, .8), (2.1, .6)), "single": ((5.0, 2.1), (3.6, 1.1)), "single_pct": ((4.7, 2.2), (3.2, 1.2)),
Installed kernelspec registry-patoz-2023 in executed/patoz-2023/.venv/share/jupyter/kernels/registry-patoz-2023
pass  reproduce_patoz_2023.ipynb  (95 s)

real	1m44.134s
user	3m5.498s
sys	0m6.010s
```

**Agent calls Bash**

```bash
cat > $TMPDIR/b2.py <<'E'
import json
p='entries/patoz-2023/gait.py'; s=open(p).read()
a='''def ttest(m, group):'''
assert s.count(a)==1
s=s.replace(a,'''def sweep(walk, person, detectors):
    """summarise() and the number of turns of one recording under each set of find_turns options.

    The turns only decide which strides are kept, so the strides are measured once and then selected.
    """
    left, right = walk
    t, _ = stride_table(left, right, person["Weight"], person["speed"], turns="keep")
    events = [contacts(lowpass(x), True) for x in (left, right)]
    a = np.round(t.start.values * FS)
    b = a + np.round(t.stride.values * FS / 1000)
    out = {}
    for name, options in detectors.items():
        windows, centres = find_turns(events, person["speed"], **options)
        hit = np.zeros(len(t), bool)
        for lo, hi in windows:
            hit |= (a / FS < hi) & (b / FS > lo)
        out[name] = summarise(t[~hit].reset_index(drop=True)) | {("n", "turns"): len(centres)}
    return out


'''+a)
open(p,'w').write(s)
p='entries/patoz-2023/reproduce_patoz_2023.ipynb'; nb=json.load(open(p))
for c in nb['cells']:
    s=''.join(c['source'])
    if c['id']=='cell-37c':
        i=s.index('def detect('); j=s.index('def larger(')
        s=s[:i]+'''def detect(who):
    warnings.simplefilter("ignore")
    return gait.sweep(FIRST[who], people.loc[who], DETECTORS)


with ProcessPoolExecutor(4) as pool:
    found = dict(zip(MAIN, pool.map(detect, MAIN, chunksize=8)))
SWEEP = {k: pd.DataFrame({i: found[i][k] for i in MAIN}).T.astype(float) for k in DETECTORS}
same = SWEEP["peak 5, edge 3, spacing 0.6"]
assert np.allclose(same[M.columns], M.loc[MAIN], equal_nan=True)  # the setting used gives the main table


'''+s[j:]
        for x,y in ((' for k, (table, info) in SWEEP.items():',None),('for k, (table, info) in SWEEP','for k, table in SWEEP'),('np.mean([info[i]["turns"] for i in MAIN])','table["n", "turns"].mean()'),('for table, _ in SWEEP.values()','for table in SWEEP.values()')):
            if y: assert s.count(x)==1,x; s=s.replace(x,y)
    if c['id']=='cell-62': assert 'SWEEP[k][0]' in s; s=s.replace('SWEEP[k][0]','SWEEP[k]')
    c['source']=s.splitlines(True)
open(p,'w').write(json.dumps(nb,indent=1,ensure_ascii=False)+"\n")
E
cp executed/patoz-2023/reproduce_patoz_2023.ipynb $TMPDIR/exec1.ipynb
python $TMPDIR/b2.py; time python tools/entry.py run entries/patoz-2023
cat > $TMPDIR/show.py <<'E'
import json,sys
for f,ids in ((sys.argv[1],sys.argv[2].split(',')),):
    for c in json.load(open(f))['cells']:
        if c['id'] in ids:
            print('==',c['id'])
            for o in c.get('outputs',[]): print(''.join(o.get('text',[])), end='')
E
python $TMPDIR/show.py executed/patoz-2023/reproduce_patoz_2023.ipynb cell-35,cell-37a,cell-37c,cell-51a,cell-59,cell-79a
python - <<'E'
import json,os
t=os.environ.get('TMPDIR')
def o(f): return {c['id']:''.join(''.join(x.get('text',[])) for x in c.get('outputs',[])) for c in json.load(open(f))['cells']}
a,b=o(t+'/exec1.ipynb'),o('executed/patoz-2023/reproduce_patoz_2023.ipynb')
print('differ:',[k for k in b if a.get(k)!=b[k]])
E
```

**Agent calls Bash**

```bash
python $TMPDIR/show.py executed/patoz-2023/reproduce_patoz_2023.ipynb cell-62 | sed -n '/Means and tol/,$p'; date -u
```

```
Installed kernelspec registry-patoz-2023 in executed/patoz-2023/.venv/share/jupyter/kernels/registry-patoz-2023
pass  reproduce_patoz_2023.ipynb  (83 s)

real	1m29.244s
user	2m22.508s
sys	0m5.409s
== cell-35
Detected 'turns' in the first 5 s, left out below: 52 in 52 people; of all 390
People with fewer than two turns: ['JuPt05', 'JuPt07', 'JuCo01']
Distance between detected turns (m, listed speed x median time), number of turns, and range over median of the times between them:
study     Ga                                      Ju                                      Si                                  
       count   mean   std    min    50%    max count   mean   std    min    50%    max count   mean   std    min    50%    max
metres  21.0  24.99  3.68  18.36  26.45  31.27  30.0  26.63  1.98  20.13  26.93  29.04  41.0  36.77  3.24  18.98  37.09  42.99
turns   21.0   5.14  1.31   4.00   5.00   8.00  30.0   3.10  0.40   2.00   3.00   4.00  41.0   3.27  0.50   2.00   3.00   4.00
uneven  21.0   0.12  0.24   0.01   0.07   1.14  30.0   0.06  0.06   0.00   0.03   0.28  41.0   0.09  0.16   0.00   0.05   0.91

Median strides between turns, listed speed (m/s) and stride time (s):
       strides_between_turns  speed  stride_s
study                                        
Ga                     22.19   1.16      1.06
[... 180 more lines not kept]
```

```
Means and tolerances of the pooled CVs (O3 b) under other handling of the turns
O1 (b), one more stride each side
                     PD      CO    diff       p  exp_PD  exp_CO  in_tol
cv_b single      5.2516  3.9689  1.2827  0.0056     5.0     3.6    True
cv_b single_pct  5.0178  3.8266  1.1913  0.0202     4.7     3.2    True
cv_b double      9.8289  7.7503  2.0787  0.0086    10.3     8.2    True
cv_b double_pct  9.2567  7.2167  2.0400  0.0073     9.6     7.4    True
cv_b stance      3.3838  2.8313  0.5525  0.0311     3.4     2.9    True
cv_b stance_pct  2.7479  2.1428  0.6051  0.0515     2.5     1.8    True
fixed, 2 s each side
                      PD      CO    diff       p  exp_PD  exp_CO  in_tol
cv_b single       5.6305  4.0516  1.5790  0.0029     5.0     3.6    True
cv_b single_pct   5.3621  3.9136  1.4485  0.0125     4.7     3.2    True
cv_b double      10.8749  8.3111  2.5638  0.0212    10.3     8.2    True
cv_b double_pct  10.1204  7.5559  2.5645  0.0126     9.6     7.4    True
cv_b stance       3.6863  2.9818  0.7045  0.0144     3.4     2.9    True
cv_b stance_pct   2.9133  2.1816  0.7317  0.0406     2.5     1.8    True
fixed, 3 s each side
                      PD      CO    diff       p  exp_PD  exp_CO  in_tol
cv_b single       5.4893  3.9824  1.5069  0.0035     5.0     3.6    True
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/b3.py <<'E'
import json,re
p='entries/patoz-2023/reproduce_patoz_2023.ipynb'; nb=json.load(open(p)); by={c['id']:c for c in nb['cells']}
def src(i): return ''.join(by[i]['source'])
def put(i,s): by[i]['source']=s.strip('\n').splitlines(True)
def rep(i,a,b):
    s=src(i); assert s.count(a)==1,(i,s.count(a),a); put(i,s.replace(a,b))
rep('cell-20','''One of the 5100 ways matches all five variables, and no other matches more than three: the paper left out SiCo14,
SiCo16 and SiCo17.''','''One of the 5100 ways matches all five variables, and no other matches more than three, so the paper probably left out
SiCo14, SiCo16 and SiCo17. This is inferred from the paper's own table, not known.''')
rep('cell-20','''The paper's range then includes
both bounds, as''','''If this is the paper's
sample, its range includes both bounds, as''')
rep('cell-34','''The settings do not use the group. The check is''','''The settings are this
attempt's own and do not use the group; they are varied below. A first check is''')
put('cell-37','''Detected turns recur at a steady distance, a median of 26.5 m in Ga, 26.9 m in Ju and 37.1 m in Si, and in most walks
the times between them vary by under a tenth, as expected of turns. That supports the rule without proving every turn. In
three walks they are uneven by more than a third, so some turns there were missed or misplaced. In 52 people the rule also
marks the start of the walk. This is not a turn; it is left out of the counts above and changes no stride that is
analysed, as the first 5 s are discarded anyway (see "start of walk not searched" below).

The paper's corridor of 25 m fits Ga and Ju. In Si people take 28 strides between turns against 22 in the other two
studies, at the same listed speed. Either the straight path was longer in Si or the speeds listed for Si are too high; the files
do not settle which, and the paper gives 25 m for everyone.

Contacts are either under 0.3 s (148) or over 0.4 s (nearly all others), so the short ones are not steps. In the main
analysis 176 of 15182 strides are dropped because the other foot's events do not fit. Of 14821 strides with forces, 10
have no local maximum in the first half of stance and 1160 have none in the second half; those strides are left out of
that peak only.''')
put('cell-37b','''### Are the groups treated alike, and does the turn rule matter?

The rule removes 13.7% of the strides in PD and 15.2% in controls (p = 0.08), and 13.5 and 14.2% of the time (p = 0.48). The
largest gap is in Ga (15.5 against 19.4% of strides). No difference is significant, though slightly fewer strides are removed in PD.
Strides dropped for the other foot's events are few and come mostly from two people with PD (JuPt25 with 80, SiPt08 with 37).

The rule finds turns by their irregular strides, so it could also remove part of the variability that is tested. The next
cell varies its three settings (27 combinations). It also removes a fixed time around each turn, whatever the strides there look like,
and leaves the start of the walk out of the search. It was added after the first verification round, when the main results were
known, and decides no outcome.''')
put('cell-37d','''Among all the tests, only the CVs of the support and stance times and the symmetry of stride time cross p = 0.05 as the rule changes. The
others keep their result in all 31 settings.

- **Temporal CVs, feet pooled.** Zero to three of the six are larger in PD over the 27 combinations, and all six when a
  fixed 2, 3 or 4 s on each side of the turn is removed. A spacing of 0.8 or a peak of 7 finds fewer turns and gives at most one.
- **Temporal CVs, per foot.** None of the six in 30 settings, and one in the other.
- **Symmetry of stride time.** p goes from 0.02 to 0.39 and is at most 0.05 in 4 of the 31.
- **Fz,peak1.** The pooled CV is larger in PD in all 31, and the per-foot CV in none.''')
rep('cell-40','''assumption about how turns are found.''','''assumption about how turns are found; over the 31 settings above the mean is 64 to 81.''')
rep('cell-45','''studies: the difference is -90 ms in Ga and -89 ms in Ju, and +24 ms (p = 0.23) in Si, the largest study.''','''studies: the difference is -90 ms in Ga and -89 ms in Ju, and +24 ms (p = 0.23) in Si, the largest study. The paper's test
ignores the study (see the table after the next claim but one).''')
put('cell-51b','''With the study taken into account every one of these differences stays significant. But for stride time and single support
time the difference is not the same in the three studies (p = 0.0015 and 0.0001). The shorter times in PD come from Ga
and Ju, and the largest study, Si, has the opposite sign. The pooled result should not be read as holding in each study. The
symmetry index of double support also differs between studies (p = 0.042), being small in Si.''')
put('cell-58',src('cell-58').replace('''The cell compares both with the CVs the
paper prints for seven force variables that no claim of this attempt rests on.''','''The cell compares both with the CVs the
paper prints, first for seven force variables that no claim of this attempt rests on, then for the nine that the claims rest on.
It also gives the share of the pooled variance that is a constant difference between the feet.'''))
assert 'first for seven' in src('cell-58')
s=src('cell-60'); 
put('cell-60','''Over the seven variables no claim rests on, the pooled CV (b) is on average 11% from the paper's values and the per-foot
CV (a) 21%. Over the nine the claims rest on, the two are nearly as close, 10% and 12%, and (b) is nearer for five of
nine, (a) for stride time, single support in %, stance in % and Fz,peak front. So the support for (b) is clear only outside the
claims' own CVs. The strongest single case is Fz,tot,peak: the per-foot CV is 3.0% in both groups, far from the printed 5.1 and
4.8%, which pooling gives (5.3 and 4.8%). Over all sixteen it is 10% against 16%. Reading (b) is therefore adopted for the claims on
variability, as an assumption. The choice was made after seeing the results of both readings, and it favours the paper's findings; both are
shown. The wide tolerances of the claims cannot separate the two readings of the temporal CVs.

**What the pooled CV measures.** It is not only variation from stride to stride. A walk in which every stride of a foot is the same, but the
feet differ, has a pooled CV above zero. The constant difference between the feet makes up 22 to 33% of the pooled variance of
the support and stance times in PD and 10 to 21% in controls, and 42 against 22% for Fz,peak1. As PD walks are less symmetric (below), a
larger pooled CV in PD does not by itself show that their strides vary more.

The symmetry index of Fz,tot,peak also shows that the paper took it over double support, reading O6 (b), as the legend of Table 4 says.''')
put('cell-63','''**Result: partially reproduced.** With the strides of both feet pooled (O3 b, assumed) all six CVs are larger in PD and within tolerance, and three
are significant: single support in ms (p = 0.006) and in % (p = 0.027), and double support in % (p = 0.035). Double support in
ms (p = 0.074), stance in ms (p = 0.082) and stance in % (p = 0.11) are not. Rounding p does not change this.

The outcome rests on two assumptions, and the count moves with both.

- **The CV.** With a CV per foot (O3 a) none of the six is significant, which would not reproduce the claim. The pooled reading was chosen after both
  were seen.
- **The turns.** Under O3 (b) the count is five with one more stride removed around each turn (six with p rounded, all within tolerance), zero to three
  over the other settings of the rule, and six when a fixed time around each turn is removed.

It is two with a single filter pass, and all six with the probable 39 controls (p at most 0.033), so part of the shortfall may come from the three extra controls.

The statement says "from stride to stride". That part is not shown: the pooled CV includes the constant difference between the
feet, which is larger in PD, and within each foot the CVs do not differ.''')
rep('cell-69','''under both readings of O4 and every
variant.''','''under both readings of O4, every
variant and all 31 settings of the turn rule.''')
rep('cell-72','''This is fragile. When''','''This is fragile. With other settings of the turn rule p is 0.02 to 0.39, and at most 0.05 in 4 of 31. When''')
rep('cell-72','''p is 0.049 and the
test finds a difference.''','''p is 0.049 and the
test finds a difference; with one more stride removed around each turn it is 0.056.''')
put('cell-79b','''Losses are alike in the groups: a mean of 7.8% of a person's strides in PD and 7.6% in controls (p = 0.96). No one loses every
stride. The 39 controls for the second peak's height, against 40 for the first, are explained in the next cell.''')
rep('cell-93','''SiCo17''','''SiCo17''') if 'SiCo17' in src('cell-93') else None
put('cell-93',src('cell-93')+'''

The paper used spm1d 0.4.6, which is not on PyPI; this is version 0.5.1. The test is the same two-sided two-sample t-test with equal variances.''')
s=src('cell-101')
s=s.replace('''The control group has 41 people, not 39. The claims file fixes the closest range. The paper's group can be
  recovered from Table 1 and is a variant throughout.''','''The control group has 41 people, not 39. The claims file fixes the closest range. The paper's group can probably be
  recovered from Table 1 and is a variant throughout.''')
a=s.index('- The CV pools the strides'); b=s.index('- spm1d is')
s=s[:a]+'''- The CV pools the strides of both feet. The paper does not say. Pooling is 11% from the printed CVs no claim rests on, against 21% for a CV per
  foot, but only 10 against 12% on the claims' own CVs, and it was chosen after both results were seen. With a CV per foot no temporal CV
  differs, and of the two force CVs only that of Fz,peak front does, so the first of these claims would not be reproduced and the
  second only in part.
'''+s[b:]
s=s.replace('''rests on this assumption.
''','''rests on this assumption. Over 31 settings of the rule only the temporal CVs (0 to 6 of 6 larger in PD, feet pooled) and the
  symmetry of stride time (p = 0.02 to 0.39) change their result.
''')
s=s.replace('''**What to keep in mind.** The shorter''','''**What to keep in mind.** The pooled CV includes the constant difference between the feet, which is larger in PD, so it does not by itself show
more variation from stride to stride. Within each foot only the CV of Fz,peak front is larger in PD. The shorter''')
s=s.replace('''are absent in the third and largest (Si).''','''are absent in the third and largest (Si), where the sign is reversed.''')
s=s.replace('''In the Si study turns are about 37 m apart, not 25 m.''','''In the Si study turns are about 37 m apart at the listed speeds, not 25 m. Either the path was longer or the speeds are too high.''')
put('cell-101',s)
rep('cell-80','''but those means are further from Table 4 (141 ms in PD against 163).''','''but those means are further from Table 4 (141 ms in PD against 163).
Strides with no maximum in the second half are left out, equally often in both groups. Among the 43 PD and 33 controls who lose at most a tenth of their
strides this way, the second peak comes later in PD as a percentage of stride time (44.2 against 43.0%, p = 0.041), but not in ms (p = 0.96).''')
rep('cell-89','''within tolerance and under every variant.''','''within tolerance, under every variant and all 31 settings of the turn rule.''')
rep('cell-89','''which would be a partial reproduction.''','''which would be a partial reproduction, so the outcome rests on the
assumed reading, chosen after both were seen. The pooled CV includes the constant difference between the feet (42% of the variance of Fz,peak1 in PD, 22% in
controls). So for Fz,peak1 more variation from step to step is not shown; for Fz,peak front it holds within each foot too.''')
rep('cell-92','''under both readings of O4 and every variant.''','''under both readings of O4, every variant and all 31 settings of the turn rule.''')
open(p,'w').write(json.dumps(nb,indent=1,ensure_ascii=False)+"\n")
E
cp entries/patoz-2023/reproduce_patoz_2023.ipynb $TMPDIR/pre3.ipynb; python $TMPDIR/b3.py
P=executed/patoz-2023/.venv/bin/python
cat > $TMPDIR/q.py <<'E'
import sys; sys.path.insert(0,'entries/patoz-2023')
import gait,warnings; warnings.simplefilter('ignore')
p=gait.demographics(); p['speed']=p.Speed_01
ids=p.index[(p.speed>1)&(p.speed<1.3)&(p.group=='CO')&(p.Weight>0)]
F=gait.read_many([i+'_01' for i in ids])
m,_=gait.analyse({i:F[i+'_01'] for i in ids},p)
c=m[[('mean','peak2'),('mean','t_peak2'),('mean','peak1')]]
print(c[c.isna().any(axis=1)])
for i in c.index[c.isna().any(axis=1)]:
    t,_=gait.stride_table(*F[i+'_01'],p.Weight[i],p.speed[i]); print(t.groupby('foot')[['stride','peak1','peak2']].count())
E
$P $TMPDIR/q.py
```

```
mean                  
       peak2 t_peak2     peak1
JuCo09   NaN     NaN  1.385676
      stride  peak1  peak2
foot                      
L         64     64     62
R         64     64      0
```

**Agent**

The control missing from the second-peak test is JuCo09: its right foot never has a second maximum. I'll print that in the notebook, then write the record and README before the final run.

**Agent calls Bash**

```bash
cat > $TMPDIR/b4.py <<'E'
import json,re,yaml
p='entries/patoz-2023/reproduce_patoz_2023.ipynb'; nb=json.load(open(p)); by={c['id']:c for c in nb['cells']}
def src(i): return ''.join(by[i]['source'])
def rep(i,a,b):
    s=src(i); assert s.count(a)==1,(i,s.count(a),a); by[i]['source']=s.replace(a,b).splitlines(True)
rep('cell-79a','''print("Strides without one in the first half:"''','''foot = peaks.groupby(["who", "foot"]).peak2.agg(["size", "count"])
print("Feet with no second maximum in any stride (the person then has no value):", {f"{i} {f}": f"0 of {n}" for (i, f), n in foot["size"][foot["count"] == 0].items()})
print("Strides without one in the first half:"''')
rep('cell-79b','''No one loses every
stride. The 39 controls for the second peak's height, against 40 for the first, are explained in the next cell.''','''One control,
JuCo09, has no second maximum in any stride of the right foot, so has no value for the second peak. That leaves 39 controls for its height, against 40 for the first peak.''')
rep('cell-45','''ignores the study (see the table after the next claim but one).''','''ignores the study (see the table by study after the claim on single support).''')
open(p,'w').write(json.dumps(nb,indent=1,ensure_ascii=False)+"\n")

# README
p='entries/patoz-2023/README.md'; s=open(p).read()
a='''The two claims on the variability of support times and force peaks also rest on how the coefficient of variation is
taken over the two feet, which the paper does not say.
'''
assert a in s
s=s.replace(a,a+'''They were tested with the strides of both feet pooled, a choice made after both readings were seen. With a coefficient
per foot the first would not be reproduced and the second only in part. The pooled value also contains the constant
difference between the feet, which is larger in PD, so it does not by itself show more variation from stride to stride.
The number of support time coefficients that differ also changes with the rule for turns (0 to 6 of 6).
The shorter stride and single support times in PD come from two of the three studies and are reversed in the largest.
''')
s=s.replace("about one minute","about a minute and a half"); open(p,'w').write(s)
E
python3 $TMPDIR/b4.py 2>&1 || python $TMPDIR/b4.py
python - <<'E'
import yaml
s=open('attempts/patoz-2023-01.yaml').read(); d=yaml.safe_load(s)
class D(yaml.SafeDumper):
    def increase_indent(self,flow=False,indentless=False): return super().increase_indent(flow,False)
o=yaml.dump(d,Dumper=D,sort_keys=False,width=100,allow_unicode=True)
print(o==s); import difflib; print(len([l for l in difflib.unified_diff(s.splitlines(),o.splitlines()) if l[0] in '+-']))
E
sed -n 150,175p entries/patoz-2023/gait.py >/dev/null; grep -n "probable 39\|39 controls" entries/patoz-2023/reproduce_patoz_2023.ipynb | cut -c1-160
```

```
True
0
339:    "> 1.13 m/s, leaves 54 people with PD and 39 controls.\n",
494:    "for name, ids in {\"bounds included\": INCLUSIVE, \"the probable 39 controls\": RECOVERED}.items():\n",
531:    "for name, ids in {\"bounds included\": INCLUSIVE, \"the probable 39 controls\": RECOVERED,\n",
674:    "SAMPLES = {\"bounds included\": INCLUSIVE, \"the probable 39 controls\": RECOVERED, \"without JuPt01 (JuCo26's file)\": MAIN.drop(\"JuPt01\"),\n",
1155:    "the means are within tolerance. This is close: with the probable 39 controls the p-values are 0.065, 0.053 and 0.039\n",
1327:    "It is two with a single filter pass, and all six with the probable 39 controls (p at most 0.033), so part of the shortfall may come from the three ext
1515:    "double support (p = 0.045; paper 1.78 and 1.69). It stays near the threshold: over double support, the probable 39 controls\n",
1584:    "JuCo09, has no second maximum in any stride of the right foot, so has no value for the second peak. That leaves 39 controls for its height, against 40
```

**Agent calls Bash**

```bash
cat > $TMPDIR/rec.py <<'E'
import yaml,re
p='attempts/patoz-2023-01.yaml'; d=yaml.safe_load(open(p).read())
class D(yaml.SafeDumper):
    def increase_indent(self,flow=False,indentless=False): return super().increase_indent(flow,False)
O={o['claim']:o for o in d['outcomes']}
for o in O.values():
    dv=[]
    for x in o.get('deviations',[]):
        if x.startswith('Assumption. The turns are found by a rule'):
            assert 'Both readings of O1 are shown.' in x
            x=x.replace('The turns found recur at a steady distance in nearly all walks. Both readings of O1 are shown.',
              "The rule's settings are this attempt's own. The turns found recur at a steady distance in nearly all walks. Both readings of O1, 27 combinations of the settings and a fixed time around each turn are shown.")
        x=x.replace('The paper left out three controls it does not mention; the sample recovered from Table 1 is shown as a variant.',
              'The paper probably left out three controls it does not mention; the sample inferred from Table 1 is shown as a variant.')
        x=x.replace("41 controls, not 39; the paper's sample is shown as a variant.","41 controls, not 39; the paper's probable sample is shown as a variant.")
        if x.startswith('Assumption. The CV pools'):
            x=x.replace('(11% off on average, against 21%). The choice was made after both results were seen.',
              "(11% off on average, against 21%). On the nine CVs the claims rest on the two are nearly as close (10% against 12%). The choice was made after both results were seen, and it favours the paper.")
            assert '10% against 12%' in x
        dv.append(x)
    if dv: o['deviations']=dv
    o['notes']=o['notes'].replace("the paper's 39 controls","the probable 39 controls")
def add(c,t): O[c]['notes']+=' '+t
def sub(c,a,b):
    n=O[c]['notes']; assert n.count(a)==1,(c,a); O[c]['notes']=n.replace(a,b)
sub('speed-matched-selection','The control group matches it','This suggests, without proving, that the paper left out three controls. The control group matches it')
add('strides-per-subject','Over 31 settings of the turn rule the mean is 64 to 81. The rule removes 13.7% of strides in PD and 15.2% in controls (p = 0.08).')
add('table2-shorter-stride-time','The difference is not the same across studies (p = 0.0015), so the pooled result does not hold in each. With study taken into account it stays significant (-43 ms, p = 0.008), and it is significant in all 31 settings of the turn rule.')
add('table2-shorter-single-support','The difference is not the same across studies (p = 0.0001). With study taken into account it stays significant (-18 ms, p = 0.014), and it is significant in all 31 settings of the turn rule.')
sub('table2-temporal-variability','With a CV per foot (O3 a) none of the six is significant.','Over 27 combinations of the settings of the turn rule it is zero to three, and six when a fixed 2, 3 or 4 s on each side of a turn is removed. With a CV per foot (O3 a) none of the six is significant, which would not reproduce the claim, so the outcome rests on the assumed reading. The pooled CV includes the constant difference between the feet (22 to 33% of its variance in PD, 10 to 21% in controls), so the part of the statement that says the times vary more from stride to stride is not shown. The tolerances are too wide to tell the two readings apart.')
sub('table2-temporal-variability','five with one more stride removed around each turn','five with one more stride removed around each turn (six with p rounded, all within tolerance)')
add('table2-stride-variability-similar','Nor does any of the 31 settings of the turn rule (p at least 0.09).')
sub('table3-temporal-asymmetry','under both readings of O4 and every variant.','under both readings of O4, every variant and all 31 settings of the turn rule.')
sub('table3-stride-symmetry-similar','This is fragile. When','This is fragile. Over 31 settings of the turn rule p is 0.02 to 0.39, and at most 0.05 in 4. When')
add('table4-larger-total-peak','It is significant under both windows in all 31 settings of the turn rule.')
add('table4-single-foot-peaks-similar','Strides with no second peak are equally common in both groups (7.8% per person in PD, 7.6% in controls). JuCo09 has none on the right foot and so has no value. Among the 43 PD and 33 controls who lose at most a tenth of their strides, the second peak comes later in PD as a percentage of stride time (44.2 against 43.0%, p = 0.041) and not in ms (p = 0.96).')
sub('table4-force-variability','which would be a partial reproduction.','which would be a partial reproduction, so the outcome rests on the assumed reading. The pooled CV of Fz,peak1 includes the constant difference between the feet (42% of its variance in PD, 22% in controls), so more variation from step to step is shown within each foot only for Fz,peak front. The pooled result holds in all 31 settings of the turn rule.')
sub('table5-force-asymmetry','under both readings of O4 and every variant.','under both readings of O4, every variant and all 31 settings of the turn rule.')
F=d['findings']
F[7]['statement']='The turns in the Si walks are a median of 37 m apart at the listed speeds, against 26 to 27 m in Ga and Ju, and people take 28 strides between them against 22. Either the straight path was longer than the 25 m corridor the paper describes for all participants, or the speeds listed for Si are too high. The dataset does not give the path length.'
F[8]['statement']="The paper's 39 controls are probably those walking at 1.0 to 1.3 m/s, bounds included, without SiCo14, SiCo16 and SiCo17. This is inferred from Table 1. It is the one of 5100 possible exclusions that gives the means, SDs and p-values of five variables. The paper mentions no exclusion. SiCo17 has no body mass, and the other two have short unloaded phases in swing. Were these three left out, and for what reason?"
s=F[9]['statement']; i=s.index('The number of temporal CVs')
F[9]['statement']=s[:i]+'The number of temporal CVs that differ between the groups is three of six here, five when one more stride is removed on each side, zero to three with other settings of the rule, and six when a fixed time around each turn is removed. The symmetry index of stride time also differs under some settings.'
R=[
('speed-matched-selection','reproduced','Cell 16: mean 1.125 +/- 0.214 m/s, with 54 PD and 41 controls (walk 01 speed, bounds excluded). All are within tolerance. There are two controls too many (24 M/17 F against 23/16); the PD sexes match exactly. (Problem 5) The paper\'s 39 controls are inferred, not known; "the paper left out SiCo14, SiCo16 and SiCo17" should read "probably".','The notebook, the notes and the finding now say probably, and that the three are inferred from Table 1. Outcome unchanged.'),
('table1-groups-matched','reproduced','Cell 22: p = 0.13, 0.39, 0.36 and 0.62, with all means in tolerance.','No change.'),
('table1-timed-up-and-go','reproduced','Cell 24: 10.77 against 9.99, p = 0.031. Six controls have no value.','No change.'),
('table1-pd-severity','reproduced','Cell 26: Hoehn-Yahr 2.19, UPDRS total 29.9 (n = 53). The motor score of 18.8 is outside tolerance, so the paper means the total.','No change.'),
('updrs-speed-correlation','reproduced','Cell 28: r = 0.356, p = 0.0089, n = 53 with the total score. The motor score gives 0.279, significant but outside tolerance.','No change.'),
('strides-per-subject','reproduced','Reproduced, rests on the turn assumption. Cell 34: 79.0 +/- 15.9 per foot under O1a and 71.9 +/- 15.3 under O1b, against 73 +/- 14. (Problem 3) Only one detector was tested; its thresholds are the author\'s own and never varied. (Problem 4) "so they are turns" is too strong; the start-up disturbance at 0 to 3 s is marked as a turn and enters the turn counts and spacings; the Si spacing of about 37 m is not explained. (C) A table by group of turns found, strides removed and share of recording removed would show whether turn removal treats the groups equally.','Added a sweep of 31 settings (mean 64 to 81 strides) and the table by group (13.7% of strides removed in PD, 15.2% in controls, p = 0.08). The start of the walk is left out of the counts and distances, the sentence is weakened, and the Si spacing is given with strides between turns (28 against 22) and its two possible causes, which the files do not settle. Outcome unchanged.'),
('table2-shorter-stride-time','reproduced','Cell 38: 1071 against 1108 ms, p = 0.031. It is significant under every pooled variant. (Problem 7) The shorter times come from Ga and Ju; in Si, the largest PD subgroup, the sign reverses (+23.5 ms, p = 0.23). The pooled tests ignore study.','Added a table with study taken into account. The difference stays significant (p = 0.008) but is not the same across studies (p = 0.0015). The conclusion, summary and README say so.'),
('higher-cadence','reproduced','Cell 40: 1.834 under (a) and 1.888 under (c). The match is in strides/min; in steps/min it is about 3.7, so the paper\'s printed unit is wrong.','No change; the unit was already a finding.'),
('table2-shorter-single-support','reproduced','Cell 42: 379.5 against 395.7 ms, p = 0.025, both in tolerance. It is significant in every pooled variant. (Problem 7) In Si the sign reverses (+16.5 ms, p = 0.057).','The same table by study was added (p = 0.014 with study taken into account, p = 0.0001 for a difference between studies), and the conclusion says so.'),
('table2-relative-times-similar','reproduced','Cell 44: p = 0.36, 0.34 and 0.28, means in tolerance. It is fragile: with the reconstructed 39 controls, stance % gives p = 0.039.','The conclusion already said this. No setting of the turn rule makes any of the three significant.'),
('table2-double-support-stance-ms-similar','reproduced','Cell 46: p = 0.71 and 0.096, means in tolerance.','No change.'),
('table2-temporal-variability','partially_reproduced','Cell 51: 3 of 6 CVs are significant with pooled feet (O3b) and 0 of 6 with the first reading (O3a). Under O3b, O1b gives 5 of 6 (6 with p rounded) and O2b gives 2 of 6. The direction is always PD > control. (Problem 1) The CV reading was chosen after seeing results, and the notebook does not show that the evidence is weaker on the claims\' own CVs, roughly 10% off for (b) and 12% for (a). The conclusion must say that the count moves from 0 to 3 of 6 on this choice. (Problem 2) Pooling both feet turns a constant left-right difference into variability, so the pooled result does not by itself support "more variable from stride to stride". (Problem 3) The count depends on turn handling, and removing strides because they are irregular could reduce the variability being tested. (Problem 9) Both O3 readings pass the wide tolerances. (C) Means and tolerances under O1b with O3b were not shown.','Added the comparison on the nine CVs of the claims (10.0% and 12.3%), the share of the pooled variance that is a difference between the feet (22 to 33% in PD, 10 to 21% in controls), the sweep of the turn rule (0 to 3 of 6 over 27 settings, 6 of 6 with a fixed time around each turn), and the full table under O1b with O3b (all within tolerance, 6 of 6 with p rounded). The conclusion now says the outcome rests on both assumptions, that O3a would not reproduce the claim, that variation from stride to stride is not shown, and that the tolerances do not separate the readings. Outcome unchanged.'),
('table2-stride-variability-similar','reproduced','Cell 53: p = 0.37 (O3a) and 0.41 (O3b), means in tolerance.','Not significant in any setting of the added sweep. No change.'),
('table3-temporal-asymmetry','reproduced','Cell 55: p = 0.008, 0.006 and 0.016 under O4a. All three are also significant under O4b and every processing variant.','Significant in all 31 settings of the added sweep, which the conclusion now says.'),
('table3-stride-symmetry-similar','reproduced','Reproduced, fragile. Cell 57: p = 0.084 under the deciding reading, means in tolerance. The "false contacts removed" variant gives p = 0.049 and O1b gives 0.056. (C) The stride-symmetry test under a few other values of Z_TURN, Z_EDGE and the spacing would show its sensitivity to the turn detector.','Added. p is 0.02 to 0.39 over the 31 settings and at most 0.05 in 4. The conclusion and notes give this. The first readings decide a claim of absence, so the outcome is unchanged.'),
('table4-larger-total-peak','reproduced','Cell 61: p = 0.031 over stance and 0.045 over double support, means in tolerance.','No change.'),
('table4-single-foot-peaks-similar','reproduced','Cell 63: under O5a all six p >= 0.25, means in tolerance. Under O5b, which does not decide, time to peak 1 differs (p = 0.022). (Problem 8) Missing second peaks are under-reported: the notebook does not say that a control is lost entirely (n = 39 for peak 2 against 40 for peak 1) or how the losses split by group.','Added the losses by person and group (7.8% of strides per person in PD, 7.6% in controls) and named the control, JuCo09. Among people who lose at most a tenth of their strides the time of the second peak in % differs (p = 0.041), which the conclusion reports. The deciding test is unchanged.'),
('table4-time-to-total-peak-similar','reproduced','Cell 65: p = 0.33 and 0.76, means in tolerance.','No change.'),
('table4-weight-transfer-similar','reproduced','Cell 67: p = 0.85, 0.79, 0.72 and 0.14, means in tolerance.','No change.'),
('table4-force-variability','reproduced','Reproduced under O3b only. Cell 69: p = 0.0009 and 0.0001 with pooled feet. Under O3a, Fz,peak1 is not significant (p = 0.41), which would be partial. (Problem 1) The claim moves from partial to reproduced on a choice made after seeing results, and the conclusion must say so. (Problem 2) Pooling turns a constant left-right difference into variability.','The conclusion, summary and notes now say that the outcome rests on the assumed reading and would be partial under O3a, and that more variation from step to step is shown within each foot only for Fz,peak front. The difference between the feet is 42% of the pooled variance of Fz,peak1 in PD and 22% in controls. Pooling is kept because over all sixteen printed CVs it is nearer (10% against 16%). Outcome unchanged.'),
('table5-force-asymmetry','reproduced','Cell 71: both p <= 0.0001 under O4a and O4b, means in tolerance under O5a.','Significant in all 31 settings of the added sweep, which the conclusion now says.'),
('fig1-fz-spm-no-difference','reproduced','Cell 75: largest |t| 1.41 against a critical 2.93. No variant exceeds the threshold. (Problem 10) The notebook uses spm1d 0.5.1 and the paper used 0.4.6; dirn=0 is two-sided and the t curve equals the equal-variance Student\'s t.','The section on force along the stance phase now states the version.'),
('fig2-fztot-spm-no-difference','reproduced','Cell 77: largest |t| 1.95 against 2.94. The largest in any variant is 2.25.','No change.')]
assert [r[0] for r in R]==list(O)
for c,o,_,_ in R: assert O[c]['outcome']==o
d['verifications']=[dict(date='2026-12-27',kind='agent',by='Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
 reviewed="Round 1. The first executed notebook with the conclusion cells and the summary removed, the helper module gait.py and the claims file, with the paper's full text. The verifier tested gait.py on synthetic gait and spm1d on synthetic curves, and checked the archive's file list and hashes. It downloaded no recordings and did not re-run the notebook, and had neither the protocol nor the attempt record. The cell numbers it gives are those of the notebook it was handed. It found no misreading of the paper in the claims file that changes an outcome. Its problem 6 (JuPt01's file is a control's recording, and one person may appear three times in PD) asks for no change, as both are kept and tested as variants. Its report is transcripts/patoz-2023/verifier-1-report.md.",
 results=[dict(claim=c,agrees=True,outcome=o,reason=a,response=b) for c,o,a,b in R])]
t=yaml.dump(d,Dumper=D,sort_keys=False,width=100,allow_unicode=True)
assert '—' not in t and not re.search(r'\brather\b',t)
open(p,'w').write(t)
E
P=executed/patoz-2023/.venv/bin/python; (python $TMPDIR/rec.py || $P $TMPDIR/rec.py) && grep -n "the paper's 39\|This suggests" attempts/patoz-2023-01.yaml
time python tools/entry.py all entries/patoz-2023
```

```
35:      is closest, so it is used for the other claims. The PD group matches Table 1 exactly. This suggests,
Installed kernelspec registry-patoz-2023 in executed/patoz-2023/.venv/share/jupyter/kernels/registry-patoz-2023
0 error(s)
pass  reproduce_patoz_2023.ipynb  (82 s)

real	1m38.461s
user	2m30.788s
sys	0m5.604s
```

**Agent**

The run passes. Two wording fixes remain: one sentence is out of order, and one claim about per-foot CVs is broader than what I tested. I'll fix both, then rerun and check in parallel.

**Agent calls Bash**

```bash
python - <<'E'
import json
p='attempts/patoz-2023-01.yaml'; s=open(p).read()
E
cat > $TMPDIR/b5.py <<'E'
import json,yaml
p='entries/patoz-2023/reproduce_patoz_2023.ipynb'; nb=json.load(open(p)); by={c['id']:c for c in nb['cells']}
def rep(i,a,b):
    s=''.join(by[i]['source']); assert s.count(a)==1,(i,a); by[i]['source']=s.replace(a,b).splitlines(True)
rep('cell-101','Within each foot only the CV of Fz,peak front is larger in PD.','Of the CVs the claims rest on, only that of Fz,peak front is larger in PD within each foot.')
rep('cell-37d','Among all the tests, only','Among the tests in the table, only')
open(p,'w').write(json.dumps(nb,indent=1,ensure_ascii=False)+"\n")
class D(yaml.SafeDumper):
    def increase_indent(self,flow=False,indentless=False): return super().increase_indent(flow,False)
p='attempts/patoz-2023-01.yaml'; d=yaml.safe_load(open(p)); o=d['outcomes'][0]
a='This suggests, without proving, that the paper left out three controls. '; assert a in o['notes']
o['notes']=o['notes'].replace(a,'').replace('Question for the authors, whether','This suggests, without proving, that the paper left those three out. Question for the authors, whether')
open(p,'w').write(yaml.dump(d,Dumper=D,sort_keys=False,width=100,allow_unicode=True)); print(o['notes'])
E
P=executed/patoz-2023/.venv/bin/python; cp -r executed/patoz-2023/reproduce_patoz_2023.ipynb $TMPDIR/last.ipynb
python $TMPDIR/b5.py || $P $TMPDIR/b5.py
python tools/entry.py all entries/patoz-2023 & 
( python $TMPDIR/show.py $TMPDIR/last.ipynb cell-79a | tail -14
python - <<'E'
import json,os
def o(f): return {c['id']:''.join(''.join(x.get('text',[])) for x in c.get('outputs',[])) for c in json.load(open(f))['cells']}
t=os.environ['TMPDIR']
a,b=o(t+'/exec1.ipynb'),o(t+'/last.ipynb'); print('outputs that differ from the earlier run:',[k for k in b if a.get(k)!=b[k]])
nb=json.load(open('entries/patoz-2023/reproduce_patoz_2023.ipynb')); print('TODO left:',[c['id'] for c in nb['cells'] if 'TODO' in ''.join(c['source'])], 'outputs committed:',any(c.get('outputs') for c in nb['cells']))
E
grep -nw "rather" entries/patoz-2023/{README.md,gait.py,reproduce_patoz_2023.ipynb} attempts/patoz-2023-01.yaml; grep -n "—" entries/patoz-2023/{README.md,gait.py,reproduce_patoz_2023.ipynb} attempts/patoz-2023-01.yaml ) 
wait; ls tests 2>/dev/null; python tools/entry.py check entries/patoz-2023; git status --short; date -u
```

```
With the speed of walk 01 and the bounds excluded, 54 PD (36 men, 18 women) and 41 controls (24 men, 17 women); mean speed 1.125, SD 0.214 m/s. With the bounds included 54 and 42; with the speed averaged over walks 01 to 07, 56 and 41 or 40. All four are within tolerance, and the first is closest, so it is used for the other claims. The PD group matches Table 1 exactly. The control group matches it (means, SDs and p-values of five variables) only when SiCo14, SiCo16 and SiCo17 are left out of the inclusive range, one of 5100 ways of removing three people that leave 23 men and 16 women. This suggests, without proving, that the paper left those three out. Question for the authors, whether these three were left out and why.
Strides without a local maximum in the second half of stance, among the people with a body mass:
    people  strides  strides without  mean share per person, %  people with any  over 10%  over half  all
CO      40     6128              450                       7.6               20         7          2    0
PD      54     8693              710                       7.8               24        11          2    0
p of the share, PD against control: 0.956
People who lose over a tenth, %: {'JuCo20': 76, 'SiPt22': 63, 'JuPt12': 55, 'JuCo09': 52, 'JuCo13': 47, 'GaPt19': 44, 'SiCo05': 38, 'JuPt27': 35, 'GaPt25': 34, 'SiPt20': 30, 'SiPt27': 29, 'GaPt30': 28, 'JuPt15': 27, 'JuPt17': 20, 'JuCo05': 14, 'JuPt10': 13, 'SiCo16': 13, 'GaCo01': 12}
Feet with no second maximum in any stride (the person then has no value): {'JuCo09 R': '0 of 64'}
Strides without one in the first half: {'GaCo06': 1, 'GaCo09': 1, 'GaPt12': 1, 'GaPt29': 2, 'JuPt29': 1, 'SiCo13': 1, 'SiCo27': 2, 'SiPt22': 1}

Second peak among people who lose at most a tenth:
                        PD    PD_sd        CO    CO_sd    diff   ci_low  ci_high       t       p  nPD  nCO  exp_PD  exp_CO  in_tol
mean peak2          1.2439   0.1784    1.2447   0.1654 -0.0008  -0.0806   0.0789 -0.0202  0.9839   43
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la scripts | head -5; python $TMPDIR/show.py executed/patoz-2023/reproduce_patoz_2023.ipynb cell-37c | sed -n '1,4p;30,34p'
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 27 19:55 scripts
== cell-37c
Setting used: peak 5, edge 3, spacing 0.6. Strides per foot (paper 73), turns found per person, temporal CVs significantly larger in PD (of 6), p-values
                             strides   turns  CVs up, pooled  CVs up, per foot  p SI stride  p CV peak1, pooled  p CV peak1, per foot
peak 4, edge 2, spacing 0.4  74.9526  4.5263             3.0               0.0       0.0407              0.0010                0.6445
peak 7, edge 4, spacing 0.8  81.1474  3.6105             0.0               0.0       0.3225              0.0039                0.7223
fixed, 2 s each side         76.9684  4.1053             6.0               0.0       0.0414              0.0007                0.3132
fixed, 3 s each side         70.7158  4.1053             6.0               0.0       0.0508              0.0006                0.3762
fixed, 4 s each side         64.2474  4.1053             6.0               1.0       0.0215              0.0005                0.3376
start of walk not searched   78.9789  3.5579             3.0               0.0       0.0836              0.0009                0.4051
```

**Agent**

Round 1 of verification is answered and recorded. The entry re-ran cleanly in 84 s, and its checks report 0 errors. Nothing is committed.

**Outcomes:** none changed. The verifier gave the same outcome as the record on all 23 claims: 22 reproduced and `table2-temporal-variability` partially reproduced. All 23 are recorded under `verifications` with the verifier's reason and my response.

**Added to the notebook**
- **Turn rule:** I ran 31 settings of the rule that finds turns, including removing a fixed time around each turn.
    - With both feet pooled, the number of temporal coefficients of variation (CVs) that are larger in Parkinson's disease (PD) ranges from 0 to 6 of 6.
    - The stride-time symmetry test gives p from 0.02 to 0.39, and p ≤ 0.05 in 4 of the 31 settings. That claim of no difference is fragile.
    - Every other gait test in the sweep keeps its result, except the CVs above.
- **Turn removal by group:** 13.7% of strides are removed in PD and 15.2% in controls (p = 0.08).
- **CV reading:** pooling the feet is only slightly closer to the paper on the claims' own nine CVs (10% off, against 12%). It is clearly closer on the seven no claim rests on (11% against 21%).
- **Difference between the feet:** I added how much of the pooled variance is a constant left-right difference.
- **Studies:** the shorter stride and single support times in PD differ between the three studies, and the sign reverses in the largest, Si.
- **Missing second peaks:** losses are equal between groups. The control who drops out is JuCo09. Among people who lose few strides, the second peak's time as a percentage of stride time does differ (p = 0.041).

**Corrected**
- Both variability conclusions now say they rest on pooling the feet, a choice made after seeing the results. With a CV per foot, the temporal claim would not be reproduced and the force claim would be only partial.
- They also say the pooled CV does not by itself show more variation from stride to stride.
- The paper's 39 controls are now described as probable, not known.
- The start of the walk no longer counts as a turn.
- The 37 m between turns in Si is now given two possible causes: a longer path, or listed speeds that are too high.

**Not done**
- **Turn and pooling assumptions:** I kept the original turn rule and the pooled CV. Switching to the turn handling that gives 6 of 6 would have meant choosing it after seeing that it favours the paper. Both remain questions for the paper's authors.
- **Questions for a reader:** none, because the verifier found no misreading of the claims file that changes an outcome.
- **spm1d version:** the paper's 0.4.6 is not on PyPI, so 0.5.1 stays and the notebook now says so.

## End of run

33 turns, 13 minutes, $2.67 at API prices, result: success.
