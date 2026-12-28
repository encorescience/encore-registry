# laquitaine-2024-optimal · author-revise-1 · run 51930594805

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/laquitaine-2024-optimal/verifier-1-report.md; ls -R entries/laquitaine-2024-optimal paper transcripts/laquitaine-2024-optimal | head -80; ls . tools questions records* 2>/dev/null | head -80; nproc; free -g
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8f7dfb8c-41ae-4d9a-ada8-1cfee58786e2/tool-results/brg9jojbi.txt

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
Sat Dec 26 10:04:29 UTC 2026
# Verifier report, round 1: Laquitaine et al. 2024, FIGSHARE:26363740 v1

**Counts:** the claims file has 53 claims. The notebook tests 31 and blocks 22. I make the 31 tested claims 23 reproduced, 6 partially reproduced and 2 not reproduced. There is no attempt record in my materials, so I could not compare counts with one.

## A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| fig1b-interaction-rt | reproduced | Cell 15: F(1,24) = 15.13, p = 7.0e-4 (paper 15.12). Repeated measures also passes, p = 0.002. |
| fig1b-switch-cost-rt | reproduced | Cell 17: 98.7 ms, t(6) = 9.14, p = 9.7e-5. |
| fig1b-error-rt | reproduced | Cell 17: -85.6 ms, t(6) = -3.07, p = 0.022. |
| fig1b-switch-cost-errors | reproduced | Cell 17: 26.2 points, t = 8.09. p is 1.9e-4, not the printed 1.09e-4, as the claims file notes. |
| fig1b-healthy-controls | reproduced | Cell 19: 84.5 ms, -26.1 points and -59.6 ms, all within tolerance. All p < 0.05 and equal to the printed values. |
| tables3-each-patient | reproduced | Cell 21: all three tests pass in 7 of 7 patients, and all 14 costs are within tolerance. |
| fig2a-dmpfc-theta-rule | not_reproduced | Cell 28: no positive cluster passes under any of four readings and five seeds (p 0.11 to 0.27). The null differs from the paper's (B1). |
| fig3a-stn-theta-rule | reproduced | Cell 30: p ≤ 0.015 in all readings, overlapping 4 to 1088 ms. Only 18 of 24 contact-pairs (3 of 4 patients) are deposited. |
| fig2a-dmpfc-highgamma-rule | reproduced | Cell 32: p ≤ 0.005 in all readings, about 0.1 to 0.64 s or longer. |
| fig3a-stn-highgamma-rule | reproduced | Cell 34: a separate pre-rule cluster, -0.54 to -0.11 s (band) or -0.64 to 0.15 s (map), p ≤ 0.025. Only 18 of 24 pairs. |
| fig2a-3a-response-locked | partially_reproduced | Cell 36, map domain: dmPFC gamma, STN theta and STN gamma pass, and dmPFC theta has no positive cluster. In the band domain only STN gamma passes, which would be not_reproduced (B3). |
[... 231 more lines not kept]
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
sed -n 330,800p docs/protocol.md; ls attempts | grep laq; ls questions | grep laq; ls docs docs/archives; git status --short | head
```

**Agent calls Bash**

```bash
cat attempts/*laquitaine*/* 2>/dev/null || cat attempts/*laquitaine*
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
[... 494 more lines not kept]
```

```
<persisted-output>
Output too large (112.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8f7dfb8c-41ae-4d9a-ada8-1cfee58786e2/tool-results/bisf3frk2.txt

Preview (first 2KB):
schema_version: 3
id: laquitaine-2024-01
datasets:
- archive: dandi
  id: "001250"
  version: 0.251012.1648
  doi: 10.48324/dandi.001250/0.251012.1648
  relation: primary
paper: doi:10.1101/2024.12.04.626805
date: 2026-11-05
entry: laquitaine-2024
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
wc attempts/laquitaine-2024-optimal-01.yaml; head -c 45000 attempts/laquitaine-2024-optimal-01.yaml | cut -c1-400 | head -420
```

```
749  6572 44576 attempts/laquitaine-2024-optimal-01.yaml
schema_version: 3
id: laquitaine-2024-optimal-01
datasets:
- archive: figshare
  id: '26363740'
  version: '1'
  doi: 10.6084/m9.figshare.26363740.v1
  relation: primary
paper: doi:10.1038/s41467-024-52290-w
date: 2026-12-26
entry: laquitaine-2024-optimal
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
[... 401 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 420,1100p attempts/laquitaine-2024-optimal-01.yaml
```

```
measured:
  - -34.1
  - -37.2
  - -20.3
  - -8.9
  notes: Reading a, -34.1, -37.2, -20.3 and -8.9 points after 2, 3, 5 and 6 non-switch trials. Reading
    b, -43.1, -36.6, -26.1 and -3.0, close to the printed -43, -37, -17 and 3.4. All are within tolerance.
    With 3 patients the paired tests are significant only after 3 under reading b (p = 0.029; after 2,
    p = 0.087).
  deviations:
  - The number of preceding non-switch trials is counted from the order of the rows. Excluded trials are
    absent and sessions are not marked, so some counts are off (19 of 275 switch trials have a count below
    2 or above 6, which the task does not allow).
  - Both readings of the comparison trials are run and agree.
- claim: figs9-s10-lme-switch
  outcome: blocked
  blocked_by: data_missing
  notebook: reproduce_laquitaine_2024_optimal.ipynb
  output: blocked-proxies
  notes: It needs single-trial power by contact-pair, which is not in the deposit. The per-trial file
[... 310 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/laquitaine-2024-optimal; cat entry.yaml requirements.in README.md; cat switching.py
```

```
schema_version: 1
name: laquitaine-2024-optimal
type: reproduction
title: Theta activity and behavioral switching in the human STN and dmPFC (Laquitaine et al. 2024)
description: Tests the findings of Laquitaine et al. (2024) on figshare item 26363740, which holds the behavior of
  7 patients and 10 healthy controls, T maps of the switch contrast by contact-pair, mean time courses of the
  selected contact-pairs, and the per-trial inputs of the neural drift diffusion models. It tests the switch
  costs, the theta and high-gamma changes and their timing, and refits the drift diffusion models. Single-trial
  power by contact-pair, the side of the response and the insula recordings are not in the deposit.
license: Apache-2.0
python: "3.13"
notebooks:
- path: reproduce_laquitaine_2024_optimal.ipynb
  title: Reproducing Laquitaine et al. (2024) from figshare 26363740
  runtime_minutes: 10
helpers:
- switching.py
- ddm.py
related:
- id: figshare:26363740/1
[... 316 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/laquitaine-2024-optimal/ddm.py; ls executed/laquitaine-2024-optimal executed/laquitaine-2024-optimal/* | head -40; cat questions/laquitaine-2024-optimal.yaml; cat questions/README.md | head -60
```

```
cat: entries/laquitaine-2024-optimal/ddm.py: No such file or directory
ls: cannot access 'executed/laquitaine-2024-optimal': No such file or directory
ls: cannot access 'executed/laquitaine-2024-optimal/*': No such file or directory
cat: questions/laquitaine-2024-optimal.yaml: No such file or directory
cat: questions/README.md: No such file or directory
```

**Agent calls Bash**

```bash
cd  cat entries/laquitaine-2024-optimal/ddm.py; ls -R executed | grep -A20 laquitaine-2024-opt; ls questions | grep laq; sed -n 1,60p questions/README.md; ls transcripts/laquitaine-2024-optimal; tail -60 transcripts/laquitaine-2024-optimal/author-report.md
```

```
"""Hierarchical drift diffusion models, for the claims of Laquitaine et al. (2024) on starting points.

The paper fits its models with Python 2.7 and the HDDM module (Methods, "HDDM with behavioral data"). That
module needs PyMC 2, which has no build for a current Python, so its model is written out here: the same
likelihood, priors and outlier mixture, sampled with an adaptive Metropolis sampler in place of HDDM's.

Where each part comes from:
- upper boundary for hits, lower for errors; the models a, t, v or z ~ 1 + C(condition); the neural models
  z ~ 1 + power:C(condition); models compared by DIC (Methods, both HDDM sections; claims file, M7);
- priors, the 5% outlier mixture with density 0.1, and group_only_regressors: the defaults of the HDDM module
  (github.com/hddm-devs/hddm, commit 19feaa98, hddm/models/hddm_info.py, base.py and hddm_regression.py).
  The paper does not state them; the claims file (M7) takes the module's defaults as a standard choice;
- first-passage density: Navarro and Fuss (2009), as in HDDM, truncation error 1e-4;
- chain length: shorter than the paper's 150000 samples, because each sweep here updates a subject's
  parameters jointly. Convergence is shown by comparing chains from five seeds.
"""
import math

import numpy as np
from numba import njit
[... 366 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import json
nb=json.load(open('entries/laquitaine-2024-optimal/reproduce_laquitaine_2024_optimal.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"##### [{i}] {c['cell_type']} {c.get('id')} {c['metadata'].get('tags')}")
    print(''.join(c['source']))
E
```

```
<persisted-output>
Output too large (60.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8f7dfb8c-41ae-4d9a-ada8-1cfee58786e2/tool-results/bnmb7y5kn.txt

Preview (first 2KB):
##### [0] markdown cell-000 None
# Reproducing Laquitaine et al. (2024) from figshare 26363740

Paper. Laquitaine M, Polosan M, Kahane P, Chabardes S, Yelnik J, Fernandez-Vidal S, Domenech P, Bastin J (2024). Optimal level of human intracranial theta activity for behavioral switching in the subthalamo-medio-prefrontal circuit. Nature Communications. [doi:10.1038/s41467-024-52290-w](https://doi.org/10.1038/s41467-024-52290-w). The claims file was written from the version of record in PubMed Central (PMC11380695) and its supplement. This attempt read the main text; the supplement could not be fetched in the time available, so what is taken from it is as the claims file cites it.

Dataset. [FIGSHARE:26363740](https://doi.org/10.6084/m9.figshare.26363740.v1), version 1. The paper cites the item without a version, and version 1 is the only one published. The MD5 of each file is in the list printed by the first cell.

What is in it. Behavior by trial (7 patients, 10 controls), T maps of the switch contrast by contact-pair, mean time courses of the selected contact-pairs, and one theta and one high-gamma value per trial and patient, the inputs of the neural drift diffusion models. Single-trial power by contact-pair is not in it, which blocks 22 claims.

| Claim | Source | Status |
|---|---|---|
| fig1b-interaction-rt | Figure 1b, right panels | tested |
| fig1b-switch-cost-rt | Figure 1b, central and right panels | tested |
| fig1b-error-rt | Figure 1b, right panels | tested |
| fig1b-switch-cost-errors | Figure 1b, left panels | tested |
| fig1b-healthy-controls | Table S3, last row | tested |
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat claims/laquitaine-2024-optimal.yaml | head -c 100000 > $TMPDIR/c.txt; sed -n 1,200p $TMPDIR/c.txt; grep -n -A25 "id: figs8a-dmp\|id: fig3c-stn-theta-peak\|id: fig4e-dm" $TMPDIR/c.txt
```

```
# Claims for Laquitaine et al. (2024), Nat Commun, "Optimal level of human intracranial theta
# activity for behavioral switching in the subthalamo-medio-prefrontal circuit", whose data are
# in figshare 26363740.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-26, protocol as stated in docs/protocol.md.
#
# Text read. The version of record from PubMed Central (PMC11380695), in
# paper/10.1038-s41467-024-52290-w.txt, with its Methods and figure legends. That file has no
# supplement. The Supplementary Information (MOESM1, Figs. S1 to S17 and Tables S1 to S3), the
# Peer Review File (MOESM2) and the images of Figures 1 to 4 were fetched during this run from
# Europe PMC (PMC11380695, supplementaryFiles) and read; they are not under paper/. Every quote
# is from the main text. Where a claim or a method uses the supplement or the review file, it
# says so. Values "read by eye" come from the figure images. The Reporting Summary (MOESM3) gave
# no extractable text and was not read.
#
# Code read. None. "The custom codes used to generate the figures and statistics are available
# from the lead contact (JB) upon request" (Code availability).
#
# Dataset. Its title and archive entry only. The names of the first three files, two time-
# frequency tables for the STN and one for the dmPFC, were seen by accident in
[... 260 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import json,os
nb=json.load(open('executed/laquitaine-2024-optimal/reproduce_laquitaine_2024_optimal.ipynb'))
src=json.load(open('entries/laquitaine-2024-optimal/reproduce_laquitaine_2024_optimal.ipynb'))
print([''.join(a['source'])==''.join(b['source']) for a,b in zip(nb['cells'],src['cells'])].count(False), len(nb['cells']),len(src['cells']))
f=open(os.environ['TMPDIR']+'/nb.txt','w')
for i,c in enumerate(nb['cells']):
    print(f"##### [{i}] {c['cell_type']} {c.get('id')} {c['metadata'].get('tags')}",file=f)
    print(''.join(c['source']),file=f)
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[]))
        print('  >>> '+t.replace('\n','\n  >>> '),file=f)
E
wc $TMPDIR/nb.txt; sed -n 70,330p $TMPDIR/nb.txt
```

```
0 95 95
  1418  15485 109333 /tmp/claude-1001/nb.txt
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats
from statsmodels.formula.api import ols

import ddm
import switching as sw

warnings.filterwarnings("ignore")
pd.set_option("display.width", 200, "display.max_columns", 40, "display.max_rows", 200)
np.set_printoptions(linewidth=180, suppress=True, legacy="1.25")
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": "#c2c2c2",
                     "xtick.color": "#666666", "ytick.color": "#666666", "axes.labelcolor": "#666666", "lines.linewidth": 2})
BLUE, ORANGE, AQUA = "#257de0", "#f47230", "#00b894"

started = time.time()
[... 243 more lines not kept]
```

**Agent**

I've read the report, the record and the first part of the notebook. Next I'm reading the remaining cells, then running the checks the verifier asked for.

**Agent calls Bash**

```bash
sed -n 405,860p $TMPDIR/nb.txt | cut -c1-900
```

**Agent calls Bash**

```bash
sed -n 860,1130p $TMPDIR/nb.txt | cut -c1-1200
```

```
<persisted-output>
Output too large (30.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8f7dfb8c-41ae-4d9a-ada8-1cfee58786e2/tool-results/b2px7nz7n.txt

Preview (first 2KB):
    q = stats.ttest_ind(d.rt[(d.switch == 1) & (d.hit == 1)], d.rt[(d.switch == 0) & (d.hit == 1)])
    e = stats.ttest_ind(d.rt[(d.switch == 1) & (d.hit == 0)], d.rt[(d.switch == 0) & (d.hit == 0)])
    c = stats.chi2_contingency(pd.crosstab(d.switch, d.hit), correction=False)
    rows.append(dict(patient=NAMES[s], F=f.F, p_F=f["PR(>F)"], T_hit=q.statistic, p_T=q.pvalue, chi2=c[0], p_chi2=c[1],
                     RT_cost=kp["RT hit"][s], paper_RT=expect[s][0], hit_cost=kp["hit rate"][s], paper_hit=expect[s][1],
                     RT_error=kp["RT error"][s], p_error=e.pvalue))
each = pd.DataFrame(rows)
each["RT_ok"] = (each.RT_cost - each.paper_RT).abs() <= 0.1 * each.paper_RT.abs()
each["hit_ok"] = (each.hit_cost - each.paper_hit).abs() <= 0.1 * each.paper_hit.abs()
print(each.to_string(index=False, float_format=lambda v: f"{v:.3g}"))
print("patients with all three tests at p < 0.05:", int(((each.p_F < .05) & (each.p_T < .05) & (each.p_chi2 < .05)).sum()), "; costs within tolerance:", int(each.RT_ok.sum()), "RT and", int(each.hit_ok.sum()), "hit rate")
  >>> patient    F      p_F  T_hit      p_T  chi2   p_chi2  RT_cost  paper_RT  hit_cost  paper_hit  RT_error  p_error  RT_ok  hit_ok
  >>>   ocd-1 29.8  6.1e-08   6.37 3.16e-10  84.1 4.63e-20     85.8        86     -25.3        -25     -58.8 2.08e-05   True    True
  >>>   ocd-2 35.2 4.59e-09   7.08 3.62e-12  81.9 1.43e-19      131       131     -21.8        -22      -204  0.00179   True    True
  >>>   ocd-3 31.7 2.37e-08   6.92 8.34e-12  60.8 6.45e-15     71.8        72     -14.8        -15      -118 0.000183   True    True
  >>>   ocd-4 68.2  4.9e-16   10.8 1.05e-25   103 3.96e-24      143       143     -27.7        -28     -86.4  0.00141   True    True
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1130,1420p $TMPDIR/nb.txt | cut -c1-1500
```

```
q = stats.ttest_rel(h, e)
        print(f"{region} {b} {name}: hit {ptext(h)}, error {ptext(e)}, hit - error {ptext(h - e)} ms, t({len(h) - 1}) = {q.statistic:.2f}, p = {q.pvalue:.3g}")
        print("     hit", h.round(0), "\n     error", e.round(0))
for r in ("(a)", "(b)"):
    a, g = K["dmPFC", "theta", r], K["dmPFC", "gamma", r]
    q = stats.ttest_ind(a, g)
    print(f"dmPFC hits {r}: theta minus high-gamma peak {a.mean() - g.mean():.0f} ms, t({len(a) + len(g) - 2}) = {q.statistic:.2f}, p = {q.pvalue:.3g}; the paper has -149 ± 44, t(21) = -2.5")
print("Variant, start of reading (b) moved (dmPFC theta, dmPFC gamma, STN theta: hit - error, p)")
for start in (-1.0, -0.8, -0.6, -0.5):
    line = []
    for (region, b), end in END.items():
        t, x = TC[region, b, "response"]
        h, e = sw.peaks(t, x["swh"], (start, end)), sw.peaks(t, x["swe"], (start, end))
        line.append(f"{h.mean():.0f} vs {e.mean():.0f} ({(h - e).mean():.0f}, p = {stats.ttest_rel(h, e).pvalue:.2g})")
    print("  ", start, "|", " | ".join(line))
print("Variant, end of reading (b) moved, the same for all")
for end in (0.3, 0.6, 0.8, 1.0):
    line = []
    for region, b in END:
        t, x = TC[region, b, "response"]
[... 251 more lines not kept]
```

```
print("switch minus non-switch, simulated and observed (ms and points):"); print(p.round(1).to_string(index=False))
    print(f"seed +{o}: patients with all three patterns: {int(((p.RT_hit > 0) & (p.hit_rate < 0) & (p.RT_error < 0)).sum())} of 7")
  >>> switch minus non-switch, simulated and observed (ms and points):
  >>> patient  RT_hit  RT_error  hit_rate  seen_RT_hit  seen_RT_error  seen_hit_rate
  >>>   ocd-1    61.8     -97.1     -19.1         85.8          -58.8          -25.3
  >>>   ocd-2   113.6    -147.1     -13.7        130.6         -203.5          -21.8
  >>>   ocd-3    69.5     -84.1     -10.4         71.8         -118.1          -14.8
  >>>   ocd-4    76.7    -105.4     -21.2        142.6          -86.4          -27.7
  >>>   epi-1    38.6     -65.5     -18.8         70.1            2.5          -39.1
  >>>   epi-2    51.5     -79.2     -18.8         84.5           -1.8          -35.0
  >>>   epi-3   105.1    -142.5     -17.5        105.7         -133.2          -19.6
  >>> seed +0: patients with all three patterns: 7 of 7
  >>> 
  >>> seed +1000: patients with all three patterns: 7 of 7
  >>> 
  >>> seed +2000: patients with all three patterns: 7 of 7
  >>> 
  >>> seed +3000: patients with all three patterns: 7 of 7
  >>> 
  >>> seed +4000: patients with all three patterns: 7 of 7
[... 269 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 330,404p $TMPDIR/nb.txt | cut -c1-700; echo; echo =======; sed -n 418,640p $TMPDIR/nb.txt | cut -c1-800
```

```
>>> 
##### [16] markdown cell-016 None
**Result: The interaction is significant under both readings, and F(1,24) = 15.13 against the paper's 15.12.**
##### [17] markdown cell-017 None
### fig1b-switch-cost-rt, fig1b-error-rt, fig1b-switch-cost-errors

> Patients respond later on correct switch trials than on correct non-switch trials, by 99 ms on average.

> Patients respond faster on incorrect switch trials than on incorrect non-switch trials, by 86 ms on average.

> Patients make more errors on switch than on non-switch trials, by 26 percentage points on average.
##### [18] code cell-018 ['claim:fig1b-switch-cost-rt', 'claim:fig1b-error-rt', 'claim:fig1b-switch-cost-errors']
def costs(d, scale=1000):
    m = d.groupby(["subj", "switch", "hit"]).rt.mean().mul(scale).unstack(["switch", "hit"])
    h = d.groupby(["subj", "switch"]).hit.mean().mul(100).unstack()
    return pd.DataFrame({"RT hit": m[1, 1] - m[0, 1], "RT error": m[1, 0] - m[0, 0], "hit rate": h[1] - h[0]})
def paired(x):
    q = stats.ttest_1samp(x, 0)
    return f"{x.mean():.1f} ± {sw.sem(x):.1f}, t({len(x) - 1}) = {q.statistic:.2f}, p = {q.pvalue:.3g}"
kp = costs(patients)
[... 280 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 640,860p $TMPDIR/nb.txt | cut -c1-900
```

**Agent calls Bash**

```bash
ls -la paper; grep -n -i "permut\|T-value\|broad\|noise\|BBG\|normali\|time pressure\|group only\|for the group\|label" paper/*.txt | cut -c1-900; date -u
```

```
##### [44] markdown cell-044 None
### fig2a-3a-response-locked

> The theta and high-gamma increases on correct switch trials are also found when power is locked to the response, in both the dmPFC and the STN.
##### [45] code cell-045 ['claim:fig2a-3a-response-locked']
for key, region in (("dm_resp", "dmPFC"), ("stn_resp", "STN")):
    for b in ("theta", "gamma"):
        print(f"== {region} {b}")
        report("fig2a-3a-response-locked", (round(RULE95[region][0], 3), 0.5), ("fig2a-3a-response-locked", key, b))
  >>> == dmPFC theta
  >>> statistic domain  sign   start     end       sum      p
  >>>      mean    map    -1 -1.5698 -1.4525 -367.6484 0.0005
  >>> smallest corrected p of a positive cluster that overlaps (-0.629, 0.5) s, by reading (rows) and seed offset (columns)
  >>> seed              0     1000  2000  3000  4000
  >>> statistic domain                              
  >>> mean      band     1.0   1.0   1.0   1.0   1.0
  >>>           map      1.0   1.0   1.0   1.0   1.0
  >>> t         band     1.0   1.0   1.0   1.0   1.0
  >>>           map      1.0   1.0   1.0   1.0   1.0
  >>> == dmPFC gamma
[... 201 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 163,175p paper/*.txt | fold -w 2500 | tail -c 5500; grep -o "In addition, a time pressure.\{0,900\}" paper/*.txt; grep -o ".\{200\}optimized for each\|limit was adjusted.\{700\}" paper/*.txt; which python uv; python -V; python -c "import numba,statsmodels,fsspec,aiohttp,pandas;print('ok')"; ls -a ~ .venv* 2>/dev/null | head -30; sed -n 1,60p tools/entry.py | head -80; grep -n "venv\|uv " tools/entry.py | head
```

**Agent calls Bash**

```bash
grep -n "verifications" -r attempts/*.yaml -l | tail -3; f=$(grep -l "verifications" attempts/*.yaml | tail -1); awk '/^verifications/{p=1} p' $f | head -80; grep -n "verifications" -A80 schemas/*attempt* | head -160
```

Result: not kept, because it reads the paper's text.

```
attempts/zhu-2023-02.yaml
attempts/zhuang-2025-01.yaml
attempts/zynudheen-2026-01.yaml
verifications:
- date: '2026-12-12'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: The first executed notebook with the conclusion cells and the summary removed, the helper
    module and the claims file, with the paper's full text. The verifier tested the Friedman, Tukey-Kramer
    on ranks, contrast, categorise and band_counts helpers on synthetic data and the kernel's actual
    standard deviation. It had no attempt record and took the claims from the claims file. Its report is
    transcripts/zynudheen-2026/verifier-1-report.md.
  results:
  - claim: methods-units-bees
    agrees: true
    outcome: reproduced
    reason: Cell 16 gives 140 units flagged included_in_analysis in the 43 Table S2 bees. Over all 45
      bees it is 146 units, also within 140 +- 14 and 43 +- 4.3.
    response: No change.
  - claim: supp-table-s2-depth
[... 144 more lines not kept]
```

**Agent calls Bash**

```bash
export UV_CACHE_DIR=$TMPDIR/uvc; uv venv -q --python 3.13 $TMPDIR/v && uv pip install -q --python $TMPDIR/v/bin/python -r entries/laquitaine-2024-optimal/requirements.lock.txt 2>&1 | tail -3
mkdir -p $TMPDIR/dev; cat > $TMPDIR/dev/a.py <<'E'
import sys; sys.path.insert(0,'entries/laquitaine-2024-optimal')
import switching as sw, numpy as np, pandas as pd, pickle, os
from scipy import stats
pd.set_option("display.width",220,"display.max_columns",40)
files,D=sw.load_all()
pickle.dump(D,open(os.environ['TMPDIR']+'/dev/D.pkl','wb'))
for r,n,k in (("dmPFC","HDDM_EPI_dmPFC_power_per_trial",4),("STN","HDDM_OCD_STN_power_per_trial",0)):
    d=sw.trials(D[n],k); print(r); print(d.head(12)); print(d.presstemporL.value_counts().head(12), d.presstemporL.nunique(), d.BBG.nunique())
    c=["presstemporL","BBG","pow_meanT","pow_meanGrpr","rt","hit","switch"]
    print(d.groupby("subj")[c].agg(["mean","std"]).round(2).T.unstack())
    print(d[c].corr().round(3))
    print("BBG kurt/skew", stats.kurtosis(d.BBG), stats.skew(d.BBG), stats.kstest(d.BBG,'norm'), [d.BBG.autocorr(k) for k in (1,2,3)], [d.pow_meanGrpr.autocorr(k) for k in (1,2)],[d.pow_meanT.autocorr(k) for k in (1,2)])
    for s,g in d.groupby("subj"):
        sws=g.presstemporL.diff().fillna(0); prev=g.switch.shift(1); ph=g.hit.shift(1)
        print(s, "changes", sws[sws!=0].round(3).value_counts().head(6).to_dict(), "change|prev switch", (sws!=0)[prev==1].mean().round(2), "|prev ns",(sws!=0)[prev==0].mean().round(3), "mean change prev sw hit", sws[(prev==1)&(ph==1)].median(), "err", sws[(prev==1)&(ph==0)].median())
    print(D[f"DIC_values_neural_{r}"].to_string())
E
time $TMPDIR/v/bin/python $TMPDIR/dev/a.py
```

```
dmPFC
    subj_idx type  accuracy        rt  presstemporL       BBG  pow_meanT  pow_meanGrpr  subj  hit  switch  previous
0          1  nsw         1  0.359375          0.50  0.827853  -0.620659      0.245093     5    1       0         0
1          1  nsw         1  0.398438          0.50 -0.791517  -1.141620     -1.010671     5    1       0         1
2          1  nsw         1  0.335938          0.50 -0.192415   0.127397     -0.949097     5    1       0         2
3          1   sw         1  0.224609          0.50  1.067833  -0.763793      1.406687     5    1       1         3
4          1  nsw         1  0.234375          0.46  1.118099   0.944444      0.080824     5    1       0         0
5          1  nsw         1  0.314453          0.46  0.519996   0.926152     -0.262468     5    1       0         1
6          1  nsw         1  0.193359          0.46 -0.906774  -0.406334     -1.325477     5    1       0         2
7          1  nsw         1  0.019531          0.46 -0.679720  -0.518916      0.257274     5    1       0         3
8          1   sw         0  0.285156          0.46 -0.115550   0.890053     -0.464167     5    0       1         4
9          1  nsw         1  0.347656          0.50  1.385004  -0.732711      0.279337     5    1       0         0
10         1  nsw         1  0.328125          0.50 -1.316914   0.650086      0.976902     5    1       0         1
11         1  nsw         1  0.285156          0.50 -0.374250  -1.230107     -1.847640     5    1       0         2
presstemporL
0.40    316
0.44    233
0.48    197
0.52    123
0.56     70
[... 95 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; mkdir -p supp
cat > h.py <<'E'
import sys,os,pickle; sys.path.insert(0,'entries/laquitaine-2024-optimal')
import switching as sw, numpy as np, pandas as pd
from scipy import stats
D=pickle.load(open(os.environ['TMPDIR']+'/dev/D.pkl','rb'))
M={k:sw.tf_map(D[n]) for k,n in dict(dm_rule="Neural_TF_EPI_dmPFC_rule_onset",dm_resp="Neural_TF_EPI_dmPFC_response_onset",stn_rule="Neural_TF_OCD_STN_rule_onset",stn_resp="Neural_TF_OCD_STN_response_onset").items()}
TC={(r,b,l):sw.courses(D[f"{r}_{b}_power_{l}_onset"]) for r in ("dmPFC","STN") for b in ("theta","gamma") for l in ("rule","response")}
E
cat > m.py <<'E'
from h import *
def match(region,b,lock,pairs=(("swh","nswh"),)):
    m=M[("dm" if region=="dmPFC" else "stn")+("_rule" if lock=="rule" else "_resp")]; t,x=TC[region,b,lock]
    ok=(m["t"]>t[0])&(m["t"]<t[-1]); T=sw.band(m,b)[:,ok]; rows=[]
    for j in range(len(x["swh"])):
        y=np.interp(m["t"][ok],t,x["swh"][j]-x["nswh"][j]); r=np.array([np.corrcoef(y,q)[0,1] for q in T]); o=r.argsort()[::-1]
        rows.append((j+1,m["contacts"][o[0]],round(r[o[0]],3),m["contacts"][o[1]],round(r[o[1]],3)))
    return rows
for region in ("STN","dmPFC"):
    for b in ("theta","gamma"):
        for l in ("rule","response"):
            print(region,b,l,sum(r[2]>.98 for r in match(region,b,l)),"  ".join(f"{j}:{tuple(map(int,c))} {r:.2f}/{r2:.2f}" for j,c,r,c2,r2 in match(region,b,l)))
# are courses distinct across bands/ other contrasts; best match using swe-nswh, swe-swh, sw mean
for region in ("dmPFC",):
  for b in ("theta","gamma"):
    m=M["dm_rule"]; t,x=TC[region,b,"rule"]; ok=(m["t"]>t[0])&(m["t"]<t[-1])
    for nm,Y in (("swe-nswh",x["swe"]-x["nswh"]),("swh",x["swh"]),("avg sw",.5*(x["swe"]+x["swh"])-x["nswh"]),("detrended",x["swh"]-x["nswh"])):
      for bb in ("theta","beta","gamma"):
        T=sw.band(m,bb)[:,ok]; print(b,nm,bb,[round(max(np.corrcoef(np.interp(m["t"][ok],t,y),q)[0,1] for q in T),2) for y in Y])
E
cat > beh.py <<'E'
from h import *; import ddm,time
ocd,epi,hc=sw.trials(D["Behaviour_OCD"]),sw.trials(D["Behvaviour_EPI"],4),sw.trials(D["Behaviour_HC"],7); pat=pd.concat([ocd,epi])
jobs=[]
for who,d,c in (("pat",pat,"fig4b-starting-point-best"),("hc",hc,"figs13-healthy-starting-point")):
    for p in "zvta":
        jobs.append(((who,p,"reg"),d,[(p,d.switch.values)],sw.seed(c),dict(shared="regressor",n=6000,burn=2000)))
c=time.time(); F=ddm.fit_many(jobs,3); print(time.time()-c)
for k,f in F.items(): print(k,round(f["dic"],1),f["group"].mean(0).round(3))
E
(timeout 300 curl -sS -L -o supp/s.zip "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11380695/supplementaryFiles" ; ls -la supp) > supp.log 2>&1 &
$TMPDIR/v/bin/python m.py > m.log 2>&1 & 
$TMPDIR/v/bin/python beh.py > beh.log 2>&1 &
wait; cat supp.log m.log beh.log; date -u
```

**Agent calls Bash**

```bash
cd  grep -o "[^.]*stimuli onset[^.]*\.[^.]*\.\|[^.]*500 ms before[^.]*\." paper/*.txt; sed -n 670,700p claims/laquitaine-2024-optimal.yaml; sed -n 944,1010p claims/laquitaine-2024-optimal.yaml; cat questions/laquitaine-2024.yaml | head -30
```

Result: the fetched text is not kept.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cat supp/s.zip | head -c 300; echo
cat > null.py <<'E'
from h import *; import time
from scipy import ndimage
from concurrent.futures import ProcessPoolExecutor
def surrogate(m, rng, by_patient):
    X=m["x"]; R=X-X.mean(-1,keepdims=True); R/=R.std(-1,keepdims=True); n,_,T=X.shape
    who=np.unique([c[0] for c in m["contacts"]],return_inverse=True)[1] if by_patient else np.arange(n)
    ph=np.exp(2j*np.pi*rng.random((who.max()+1,T//2+1)))[who][:,None]; 
    S=np.fft.irfft(np.fft.rfft(R,axis=-1)*ph,n=T,axis=-1); return S/S.std(-1,keepdims=True)
def maxmap(s,crit):
    b=0
    for g in (1,-1):
        lab,k=ndimage.label(g*s>crit)
        if k: b=max(b,np.bincount(lab.ravel(),g*s.ravel())[1:].max())
    return b
def stat(X,kind):
    m=X.mean(0); return m if kind=="mean" else m/(X.std(0,ddof=1)/np.sqrt(len(X)))
def job(a):
    key,bp,seed,count=a; m=M[key]; rng=np.random.default_rng(seed); n=len(m["x"]); tc=stats.t.ppf(.975,n-1)
    bands=("theta","beta","gamma"); keep={b:[] for b in bands}; mp={"t":[],"mean":[]}
    for i in range(count):
        s=surrogate(m,rng,bp)
        for b in bands:
            f=(m["f"]>=sw.BANDS[b][0])&(m["f"]<=sw.BANDS[b][1]); y=s[:,f].mean(1); keep[b].append((stat(y,"t"),stat(y,"mean")))
        for k in mp: mp[k].append(stat(s,k))
        if i==0: pass
    MM=np.array(mp["mean"]); cm=1.96*MM.std()
    null={("map","t"):np.array([maxmap(s,tc) for s in mp["t"]]),("map","mean"):np.array([maxmap(s,cm) for s in mp["mean"]])}
    crit={("map","t"):tc,("map","mean"):cm}
    for b in bands:
        A=np.array(keep[b]); cb=1.96*A[:,1].std(); 
        null[b,"t"]=sw._largest_1d(A[:,0],tc); null[b,"mean"]=sw._largest_1d(A[:,1],cb); crit[b,"t"]=tc; crit[b,"mean"]=cb
    return key,bp,null,crit
if __name__=="__main__":
    c=time.time()
    N=int(sys.argv[1])
    with ProcessPoolExecutor(4) as p: R=list(p.map(job,[(k,bp,1,N) for k in M for bp in (False,True)]))
    print(time.time()-c)
    W=(("dm_rule","theta",(-.156,.664)),("stn_rule","theta",(.004,1.088)),("dm_rule","gamma",(.098,.625)),("stn_rule","gamma",(-.523,.189)),("dm_resp","beta",(-.631,.229)),("dm_resp","theta",(-.629,.5)),("dm_resp","gamma",(-.629,.5)),("stn_resp","theta",(-.791,.5)),("stn_resp","gamma",(-.791,.5)))
    for key,b,w in W:
        m=M[key]; f=(m["f"]>=sw.BANDS[b][0])&(m["f"]<=sw.BANDS[b][1]); tw=(m["t"]>=w[0])&(m["t"]<=w[1])
        for k,bp,null,crit in R:
            if k!=key: continue
            out={}
            for kind in ("t","mean"):
                s=stat(m["x"],kind); lab,_=ndimage.label(s>crit["map",kind]); ids=np.setdiff1d(np.unique(lab[np.ix_(f,tw)]),0)
                S=max([s[lab==i].sum() for i in ids],default=0); out["map",kind]=(null["map",kind]>=S).mean() if S else 1
                y=stat(sw.band(m,b),kind); lab,_=ndimage.label(y>crit[b,kind]); ids=np.setdiff1d(np.unique(lab[tw]),0)
                S=max([y[lab==i].sum() for i in ids],default=0); out["band",kind]=(null[b,kind]>=S).mean() if S else 1
            print(key,b,"by patient" if bp else "independent",{("/".join(k)):round(float(v),4) for k,v in out.items()}, "crit mean map/band",round(crit["map","mean"],3),round(crit[b,"mean"],3), "1.96/sqrt n",round(1.96/len(m["x"])**.5,3))
    for k,m in M.items():
        base=(m["t"]<-.5) if "rule" in k else (m["t"]<-1.0)
        x=m["x"][:,:,base]; who=np.array([c[0] for c in m["contacts"]]); 
        for b in ("theta","gamma"):
            y=sw.band(m,b)[:,base]; r=np.corrcoef(y); iu=np.triu_indices(len(y),1); same=who[iu[0]]==who[iu[1]]
            print(k,b,"SD across pairs at baseline",round(x[:,(m['f']>=sw.BANDS[b][0])&(m['f']<=sw.BANDS[b][1])].std(0,ddof=1).mean(),2),"band",y.std(0,ddof=1).mean().round(2),"r within",r[iu][same].mean().round(2),"between",r[iu][~same].mean().round(2))
E
time $TMPDIR/v/bin/python null.py 100; date -u
```

```
<?xml version="1.0" encoding="UTF-8" standalone="yes"?><ns4:errorBean xmlns:slx="http://www.scholix.org" xmlns:epmc="https://www.europepmc.org/data" xmlns:ns4="http://webservice.cdb.ebi.ac.uk/"><errCode>0</errCode><errMsg>java.net.ConnectException: Connection refused</errMsg></ns4:errorBean>
7.668688774108887
dm_rule theta independent {'map/t': 0.03, 'band/t': 0.09, 'map/mean': 0.0, 'band/mean': 0.04} crit mean map/band 0.343 0.259 1.96/sqrt n 0.341
dm_rule theta by patient {'map/t': 0.72, 'band/t': 0.72, 'map/mean': 0.23, 'band/mean': 0.59} crit mean map/band 0.469 0.401 1.96/sqrt n 0.341
stn_rule theta independent {'map/t': 0.0, 'band/t': 0.0, 'map/mean': 0.0, 'band/mean': 0.0} crit mean map/band 0.464 0.394 1.96/sqrt n 0.462
stn_rule theta by patient {'map/t': 0.0, 'band/t': 0.18, 'map/mean': 0.0, 'band/mean': 0.18} crit mean map/band 0.638 0.655 1.96/sqrt n 0.462
dm_rule gamma independent {'map/t': 0.0, 'band/t': 0.0, 'map/mean': 0.0, 'band/mean': 0.0} crit mean map/band 0.343 0.246 1.96/sqrt n 0.341
dm_rule gamma by patient {'map/t': 0.05, 'band/t': 0.08, 'map/mean': 0.0, 'band/mean': 0.0} crit mean map/band 0.469 0.424 1.96/sqrt n 0.341
stn_rule gamma independent {'map/t': 0.0, 'band/t': 0.0, 'map/mean': 0.0, 'band/mean': 0.0} crit mean map/band 0.464 0.337 1.96/sqrt n 0.462
stn_rule gamma by patient {'map/t': 0.01, 'band/t': 0.0, 'map/mean': 0.57, 'band/mean': 0.05} crit mean map/band 0.638 0.486 1.96/sqrt n 0.462
dm_resp beta independent {'map/t': 0.0, 'band/t': 0.0, 'map/mean': 0.0, 'band/mean': 0.0} crit mean map/band 0.341 0.283 1.96/sqrt n 0.341
dm_resp beta by patient {'map/t': 0.22, 'band/t': 0.67, 'map/mean': 0.0, 'band/mean': 0.0} crit mean map/band 0.48 0.587 1.96/sqrt n 0.341
dm_resp theta independent {'map/t': 1.0, 'band/t': 1.0, 'map/mean': 1.0, 'band/mean': 1.0} crit mean map/band 0.341 0.243 1.96/sqrt n 0.341
dm_resp theta by patient {'map/t': 1.0, 'band/t': 1.0, 'map/mean': 1.0, 'band/mean': 1.0} crit mean map/band 0.48 0.238 1.96/sqrt n 0.341
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cat > null2.py <<'E'
from h import *; import time, null as N
from scipy import ndimage
from concurrent.futures import ProcessPoolExecutor
def surr(m,rng,dc):
    X=m["x"]; R=X if dc else X-X.mean(-1,keepdims=True)
    R=R/np.sqrt((R**2).mean(-1,keepdims=True)); n,_,T=X.shape
    ph=np.exp(2j*np.pi*rng.random((n,T//2+1))); ph[:,0]=rng.choice([-1,1],n)
    return np.fft.irfft(np.fft.rfft(R,axis=-1)*ph[:,None],n=T,axis=-1)
def job(a):
    dc,seed,count=a; m=M["dm_rule"]; rng=np.random.default_rng(seed); tc=stats.t.ppf(.975,32); f=(m["f"]>=5)&(m["f"]<=10)
    out=[]
    for i in range(count):
        s=surr(m,rng,dc); y=s[:,f].mean(1); out.append((y,N.maxmap(N.stat(s,"t"),tc),N.maxmap(s.mean(0),1.96/33**.5)))
    return out
if __name__=="__main__":
    m=M["dm_rule"]; f=(m["f"]>=5)&(m["f"]<=10)
    # observed sums
    def big(s,c,rows=None):
        lab,k=ndimage.label(s>c); tw=(m["t"]>=-.156)&(m["t"]<=.664)
        ids=np.setdiff1d(np.unique(lab[np.ix_(rows,tw)] if s.ndim>1 else lab[tw]),0); return max(s[lab==i].sum() for i in ids)
    tc=stats.t.ppf(.975,32); y=m["x"][:,f].mean(1)
    for dc in (False,True):
        with ProcessPoolExecutor(4) as p: R=sum(p.map(job,[(dc,s,250) for s in range(4)]),[])
        Y=np.array([r[0] for r in R]); mt=np.array([r[1] for r in R]); mm=np.array([r[2] for r in R])
        me=Y.mean(1); c=1.96*me.std(); tt=me/(Y.std(1,ddof=1)/33**.5)
        print("dc",dc,"map t",(mt>=big(N.stat(m["x"],"t"),tc,f)).mean(),"map mean",(mm>=big(m["x"].mean(0),1.96/33**.5,f)).mean(),"band t",(sw._largest_1d(tt,tc)>=big(N.stat(y,"t"),tc)).mean(),"band mean cal",(sw._largest_1d(me,c)>=big(y.mean(0),c)).mean(),"band mean uncal",(sw._largest_1d(me,1.96/33**.5)>=big(y.mean(0),1.96/33**.5)).mean(),"crit",c)
        ac=lambda z:np.mean([np.corrcoef(q[:-k],q[k:])[0,1] for q in z for k in (10,)]); print("autocorr 0.2s obs",ac(y),"surr",ac(Y[:20].reshape(-1,Y.shape[-1])))
    # spectral-window null: white noise, multitaper, T of 164 vs 1005 trials collapsed into per-pair counts
E
time $TMPDIR/v/bin/python null2.py
cat > synth.py <<'E'
# exact null T from noise trials through the paper's low-frequency multitaper (6 cycles, 3 tapers, 20 ms steps)
from h import *; from scipy.signal.windows import dpss
rng=np.random.default_rng(0); fs=128; m=M["dm_rule"]; fr=[f for f in m["f"] if f<=12]; t=np.arange(-3,3,1/fs); out=np.arange(-1.48,2,.02)
def power(tr,f):
    L=int(round(6/f*fs)); w=dpss(L,2,3); e=np.exp(-2j*np.pi*f*np.arange(L)/fs); 
    idx=np.array([np.arange(L)+int(round((o+3)*fs))-L//2 for o in out]); idx=np.clip(idx,0,tr.shape[1]-1)
    return np.log((np.abs(np.einsum('ktl,wl->kwt',tr[:,idx],w*e))**2).mean(1))
acs=[]
for rep in range(12):
    for beta in (0,1):
        n=413; F=np.fft.rfft(rng.standard_normal((n,len(t)*2))); fq=np.fft.rfftfreq(len(t)*2,1/fs); fq[0]=fq[1]; tr=np.fft.irfft(F/fq**(beta))[:,:len(t)]
        T=np.array([stats.ttest_ind(p[:51],p[51:]).statistic for p in (power(tr,f) for f in fr)]); b=T[[i for i,f in enumerate(fr) if 5<=f<=10]].mean(0)
        acs.append((beta,T.std(),b.std(),*[np.corrcoef(b[:-k],b[k:])[0,1] for k in (5,10,20)]))
print(pd.DataFrame(acs,columns=["beta","sdT","sdband","r.1","r.2","r.4"]).groupby("beta").mean().round(2))
f=(m["f"]>=5)&(m["f"]<=10); y=m["x"][:,f].mean(1); print("observed", y.std(1).mean().round(2),[round(np.mean([np.corrcoef(q[:-k],q[k:])[0,1] for q in y]),2) for k in (5,10,20)])
E
time $TMPDIR/v/bin/python synth.py
```

```
dc False map t 0.032 map mean 0.013 band t 0.16 band mean cal 0.087 band mean uncal 0.05 crit 0.26595721991577576
autocorr 0.2s obs 0.6891634499438568 surr 0.6399995782425688
dc True map t 0.074 map mean 0.026 band t 0.19 band mean cal 0.113 band mean uncal 0.059 crit 0.26931559491773366
autocorr 0.2s obs 0.6891634499438568 surr 0.6406470951925042

real	0m27.266s
user	1m39.266s
sys	0m1.018s
       sdT  sdband   r.1   r.2  r.4
beta                               
0     0.91    0.59  0.83  0.61  0.2
1     0.95    0.62  0.70  0.53  0.1
observed 0.76 [np.float64(0.87), np.float64(0.69), np.float64(0.28)]

real	1m2.589s
user	1m1.248s
sys	0m1.984s
Shell cwd was reset to
```

**Agent calls Bash**

```bash
grep -n -A32 "id: fig2a-dmpfc-theta-rule\|id: fig2a-3a-resp\|id: fig2a-dmpfc-beta\|id: figs7-theta-peak\|id: figs7-theta-onset" claims/laquitaine-2024-optimal.yaml | grep -A14 "criterion"; grep -n '"findings"' -A70 schemas/attempt*.json | grep -n "output\|enum\|kind" ; (cd  grep -n "notebook.*output\|about" tools/entry.py | head -20); date -u
```

```
283-  criterion: >-
284-    All 33 dmPFC contact-pairs, M1 to M3, rule-locked, correct switch against correct non-switch.
285-    Reproduced when a positive cluster in 5-10 Hz with corrected p < 0.05 overlaps the printed
286-    window -156 to 664 ms.
287-- id: fig3a-stn-theta-rule
288-  statement: In the STN, theta power after rule onset is higher on correct switch than on correct
289-    non-switch trials (cluster from 4 to 1088 ms).
290-  source: Results, Neural activity in the dmPFC-STN network, paragraph 1; Figure 3a, left
291-  quote: There was a significant increase in theta activity at rule onset when switching ... and in
292-    the STN ([4 ms; +1088 ms]
293-  statistics:
294-  - test: cluster-corrected permutation test on t across contact-pairs
295-    statistic: sum(t(23)) = 653.5
296-    p: 1.0e-4
297-    corrected: family-wise error at the cluster level
--
299-  criterion: >-
300-    All 24 STN contact-pairs, M1 to M3, rule-locked, correct switch against correct non-switch.
301-    Reproduced when a positive cluster in 5-10 Hz with corrected p < 0.05 overlaps the printed
302-    window 4 to 1088 ms.
[... 125 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/edit.py <<'E'
import json,re
E='entries/laquitaine-2024-optimal/'
def sub(p,pairs):
    s=open(p).read()
    for a,b in pairs:
        assert s.count(a)==1,(p,s.count(a),a[:70]); s=s.replace(a,b)
    open(p,'w').write(s)
sub(E+'switching.py',[
("""- time step of the STN maps""","""  This holds for one point of a map. A band average of T-values has a null SD below 1, so for the band the threshold
  is too strict and the test conservative; `label_null` measures the threshold instead. M3 (ii) asks for the T of
  band-averaged power, which needs single trials, so T-values are averaged over the band in its place;
- simulated label-shuffle null (`label_null`), a check on the sign flips and not the paper's test: under shuffled
  labels a contact's T has mean 0 and SD 1 at each point, and is smooth in time and frequency. Each surrogate keeps a
  contact's own smoothness by randomizing the phases of its T map over time, the same phases at every frequency, with
  a random sign for its mean and each frequency scaled to a root mean square of 1. Contact-pairs get independent
  phases, as labels shuffled within each contact-pair (Methods) give, or one set per patient (`shared`), the extreme
  of correlated contact-pairs. That labels are shuffled independently is an assumption, as is the Gaussian shape;
- time step of the STN maps"""),
("""    \"\"\"Trials with subj, hit, switch, and the number of non-switch trials in a row before each trial.\"\"\"""",
"""    \"\"\"Trials with subj, hit, switch, and the number of non-switch trials in a row before each trial.

    The count follows the order of the rows. It runs across excluded trials and session boundaries, which the behavior
    files do not mark (an assumption; the notebook shows a variant without the runs where a gap can be seen).\"\"\""""),
("""    \"\"\"The part of each cluster inside a band: its extent in time.\"\"\"""",
"""    \"\"\"The part of each cluster inside a band: its extent in time. f_low and f_high are the frequency range of the
    whole cluster and share the fraction of its points that lie in the band.\"\"\""""),
("""            times.append(dict(sign=c["sign"], start=t[0], end=t[-1], sum=c["sum"], p=c["p"], points=t))""",
"""            f = m["f"][c["mask"].any(1)]
            times.append(dict(sign=c["sign"], start=t[0], end=t[-1], sum=c["sum"], p=c["p"], points=t, f_low=f[0],
                              f_high=f[-1], share=c["mask"][rows].sum() / c["mask"].sum()))"""),
("""def judge(table""",'''def _surrogate(m, rng, shared):
    X = m["x"]
    R = X / np.sqrt((X**2).mean(-1, keepdims=True))
    n, T = len(X), X.shape[-1]
    who = np.unique([c[0] for c in m["contacts"]], return_inverse=True)[1] if shared else np.arange(n)
    phase = np.exp(2j * np.pi * rng.random((who.max() + 1, T // 2 + 1)))
    phase[:, 0] = rng.choice([-1, 1], len(phase))
    return np.fft.irfft(np.fft.rfft(R, axis=-1) * phase[who][:, None], n=T, axis=-1)


def _group(X, kind):
    m = X.mean(0)
    return m if kind == "mean" else m / (X.std(0, ddof=1) / np.sqrt(len(X)))


def _largest_map(s, crit):
    best = 0.0
    for sign in (1, -1):
        lab, k = ndimage.label(sign * s > crit)
        if k:
            best = max(best, np.bincount(lab.ravel(), sign * s.ravel())[1:].max())
    return best


def label_null(job):
    """Simulated label-shuffle null of one map (module docstring). job: map, seed, shared, number of surrogates.
    Returns, for the map and each band and for each group statistic, the point threshold and the largest clusters."""
    m, rng_seed, shared, count = job
    rng, tcrit = np.random.default_rng(rng_seed), stats.t.ppf(0.975, len(m["x"]) - 1)
    crit = {("map", "t"): tcrit, ("map", "mean"): 1.96 / np.sqrt(len(m["x"]))}
    if shared:  # the SD of the mean of correlated contact-pairs, from the first surrogates
        probe = np.random.default_rng(rng_seed + 1)
        crit["map", "mean"] = 1.96 * np.std([_surrogate(m, probe, True).mean(0) for _ in range(100)])
    null = {k: np.zeros(count) for k in crit}
    course = {(b, k): [] for b in BANDS for k in ("t", "mean")}
    for i in range(count):
        s = _surrogate(m, rng, shared)
        for kind in ("t", "mean"):
            null["map", kind][i] = _largest_map(_group(s, kind), crit["map", kind])
            for b in BANDS:
                course[b, kind].append(_group(band(dict(m, x=s), b), kind))
    for (b, kind), y in course.items():
        y = np.array(y)
        crit[b, kind] = tcrit if kind == "t" else 1.96 * y.std()
        null[b, kind] = _largest_1d(y, crit[b, kind])
    return crit, null


def label_p(m, name, window, result):
    """p under `label_null` of the largest positive cluster in a band that overlaps a window, for the four readings."""
    crit, null = result
    rows, w = (m["f"] >= BANDS[name][0]) & (m["f"] <= BANDS[name][1]), (m["t"] >= window[0]) & (m["t"] <= window[1])
    out = {}
    for kind in ("t", "mean"):
        for domain in ("map", "band"):
            key = (domain if domain == "map" else name, kind)
            s = _group(m["x"] if domain == "map" else band(m, name), kind)
            lab = ndimage.label(s > crit[key])[0]
            ids = np.setdiff1d(lab[rows][:, w] if domain == "map" else lab[w], 0)
            total = max((s[lab == i].sum() for i in ids), default=0.0)
            out[f"{kind}, {domain}"] = (null[key] >= total).mean() if total > 0 else 1.0
    return out


def judge(table'''),
])
sub(E+'ddm.py',[
("""- priors, the 5% outlier mixture with density 0.1, and group_only_regressors: the defaults of the HDDM module
  (github.com/hddm-devs/hddm, commit 19feaa98, hddm/models/hddm_info.py, base.py and hddm_regression.py).
  The paper does not state them; the claims file (M7) takes the module's defaults as a standard choice;
""","""- priors and the 5% outlier mixture with density 0.1: the defaults of the HDDM module
  (github.com/hddm-devs/hddm, commit 19feaa98, hddm/models/hddm_info.py, base.py and hddm_regression.py).
  The paper does not state them; the claims file (M7) takes the module's defaults as a standard choice;
- what has a subject level. The behavioral fits give every parameter one, the coefficient of trial type included
  (shared="none"), since the Methods compute their posteriors "for each subject and for the group". This is not the
  module's default, group_only_regressors=True, which gives the regressed parameter a group level only
  (shared="regressor"); the notebook runs that as a variant. For the neural models the Methods have "the posterior of
  all parameters for the group only" (shared="all"), with shared="regressor" as the second reading;
"""),
("""parameters jointly. Convergence is shown by comparing chains from five seeds.
""","""parameters jointly. Convergence is shown by comparing chains from five seeds. A seed fixes a chain on one
  machine. On another processor rounding can differ in the last digit and the chain then takes another path, so
  results move between machines by about as much as between seeds.
"""),
])
P=E+'reproduce_laquitaine_2024_optimal.ipynb'
nb=json.load(open(P)); C={c['id']:c for c in nb['cells']}
def lines(s): return s.splitlines(keepends=True)
def rep(i,*pairs):
    c=C[f'cell-{i:03d}']; s=''.join(c['source'])
    for a,b in pairs:
        assert s.count(a)==1,(i,s.count(a),a[:60]); s=s.replace(a,b)
    c['source']=lines(s)
def setc(i,s): C[f'cell-{i:03d}']['source']=lines(s)
def add(after,id,typ,s,tags=()):
    c=dict(cell_type=typ,id=id,metadata={"tags":list(tags)} if tags else {},source=lines(s))
    if typ=='code': c.update(execution_count=None,outputs=[])
    k=[x['id'] for x in nb['cells']].index(after); nb['cells'].insert(k+1,c); C[id]=c
rep(4,("Four problems follow, each with its own cell.","The columns of the per-trial files that have no description are looked at next. Four problems follow, each with its own cell."))
add('cell-004','cell-004b','code','''for r, d in P.items():
    print(f"== {r}, first rows, then distinct values, mean and SD by patient")
    print(D["HDDM_EPI_dmPFC_power_per_trial" if r == "dmPFC" else "HDDM_OCD_STN_power_per_trial"].head(6).round(3).to_string(index=False))
    print("distinct values: BBG", d.BBG.nunique(), "of", len(d), "; presstemporL", sorted(d.presstemporL.unique().round(2)))
    print(d.groupby("subj")[["BBG", "presstemporL"]].agg(["mean", "std"]).round(2).rename(index=NAMES).to_string())
    print("BBG: r with theta, high-gamma, RT, accuracy, trial type:", [round(d.BBG.corr(d[c]), 3) for c in ("pow_meanT", "pow_meanGrpr", "rt", "hit", "switch")],
          "; r with the next trial", round(d.BBG.autocorr(), 3), f"; against a standard normal, KS p = {stats.kstest(d.BBG, 'norm').pvalue:.2f}")
    print("presstemporL: r with theta, high-gamma, RT, accuracy, trial type:", [round(d.presstemporL.corr(d[c]), 3) for c in ("pow_meanT", "pow_meanGrpr", "rt", "hit", "switch")])
    step, before = d.groupby("subj").presstemporL.diff().round(3), d.groupby("subj")[["switch", "hit"]].shift()
    for name, w in (("a correct switch", (before.switch == 1) & (before.hit == 1)), ("an incorrect switch", (before.switch == 1) & (before.hit == 0)), ("a non-switch trial", before.switch == 0)):
        print(f"   change of presstemporL after {name}: ", step[w].value_counts(normalize=True).head(3).round(2).to_dict())
    print("   models in the deposited DIC table:", D[f"DIC_values_neural_{r}"][["Varying_parameters", "Power"]].agg(" = ".join, axis=1).tolist())''',['sanity'])
add('cell-004b','cell-004c','markdown','''`BBG` is the noise reference. The deposited DIC tables name the model that uses it "Noise", and its values are those of independent standard normal draws, unrelated to the power columns.

`presstemporL` is the time limit for responses, in seconds. It stays the same after non-switch trials, falls by 0.04 after correct switches and rises by 0.04 after incorrect ones, as the Methods describe ("adaptively adjusted by 40 ms steps according to patients' responses: it was shortened after successful switches, increased after failed switches"). It is not a side of the response or a measure of power.

The same tables name the power of the two bands `Theta_rule` and `Gamma_resp`, which suggests theta locked to the rule and high-gamma locked to the response. The windows are not given.''')
rep(6,("No file has","No file has"),)
setc(6,"No file has single-trial power by contact-pair, the side of the response, or anything from the insula. The columns whose names say nothing, `BBG` and `presstemporL`, are identified above and are neither.")
rep(7,('def match(region, b):\n    m = M[("dm" if region == "dmPFC" else "stn") + "_rule"]\n    t, x = TC[region, b, "rule"]','def match(region, b, lock):\n    m = M[("dm" if region == "dmPFC" else "stn") + ("_rule" if lock == "rule" else "_resp")]\n    t, x = TC[region, b, lock]'),
("        rows.append((j + 1, m[\"contacts\"][r.argmax()], round(r.max(), 3)))","        top = r.argsort()[::-1]\n        rows.append((j + 1, m[\"contacts\"][top[0]], r[top[1]], r[top[0]]))"),
("""        rows = match(region, b)
        print(f"{region} {b}: best matching contact-pair of the T map for each time course, with r;", sum(r > 0.98 for *_, r in rows), "of", len(rows), "above 0.98")
        print("  ", "  ".join(f"{j}:{tuple(int(i) for i in c)} {r:.2f}" for j, c, r in rows))""",
"""        for lock in ("rule", "response"):
            rows = match(region, b, lock)
            print(f"{region} {b}, {lock}-locked: best matching contact-pair (patient, pair) of the T map for each time course, with its r and the second-best r;", sum(r > 0.98 for *_, r in rows), "of", len(rows), "above 0.98")
            print("  ", "  ".join(f"{j}:{tuple(int(i) for i in c)} {r:.2f}/{r2:.2f}" for j, c, r2, r in rows))"""))
setc(8,'''The STN maps hold 3 of the 4 patients. Six STN high-gamma courses match one contact-pair of the maps almost exactly and two match none, as expected if those two are from the missing patient. Of the STN theta courses only four match, where six would be expected, so two courses of a patient who is in the maps do not match either.

In the dmPFC only 1 of 14 theta courses and 1 of 9 high-gamma courses match a contact-pair of the maps. The response-locked files give the same counts. Where there is no match the best r is often close to the second best, so those courses cannot be assigned to a patient. The files do not explain this. The dmPFC maps may not be the data behind Figures 2c and 2e, which limits what the claims tested on the maps say about the paper, the dmPFC theta claim most of all. The claims on maps and those on time courses are tested apart, each on its own files.''')
rep(27,('''for value, label in''','''gap = (P["dmPFC"].groupby("subj").presstemporL.diff().fillna(0).abs() > 0.001) & (P["dmPFC"].groupby("subj").switch.shift(fill_value=0) == 0)
assert np.allclose(P["dmPFC"].rt, epi.rt)
bad = pd.MultiIndex.from_arrays([epi.subj, epi.run]).isin(list(zip(epi.subj[gap.values], epi.run[gap.values])))
whole = epi
for value, label in'''))
C['cell-027']['source']=lines(''.join(C['cell-027']['source'])+'''
print(f"switch trials with a count below 2 or above 6: {int(((whole.switch == 1) & ~whole.previous.between(2, 6)).sum())} of {int(whole.switch.sum())}")
epi = whole[~bad]
r = by_count("hit")
print(f"Variant, without the {int(whole.switch[bad].sum())} runs in which the time limit changes after a non-switch trial, where a switch trial or a session boundary is missing:")
for i, name in enumerate(("(a)", "(b)")):
    print(f"   {name}", {n: round(float(np.nanmean(r[n][i])), 1) for n in r}, "; switch trials by count", epi[epi.switch == 1].previous.value_counts().reindex(range(2, 7)).to_dict() if i == 0 else "")
epi = whole''')
add('cell-030','cell-030b','code','''# A check on the null. p of the same clusters under a simulated label shuffle (switching.label_null)
clock = time.time()
WINDOWS = [("fig2a-dmpfc-theta-rule", "dm_rule", "theta", (-0.156, 0.664)), ("fig3a-stn-theta-rule", "stn_rule", "theta", (0.004, 1.088)),
           ("fig2a-dmpfc-highgamma-rule", "dm_rule", "gamma", (0.098, 0.625)), ("fig3a-stn-highgamma-rule", "stn_rule", "gamma", (-0.523, 0.189)),
           ("fig2a-dmpfc-beta-response", "dm_resp", "beta", (-0.631, 0.229))]
WINDOWS += [("fig2a-3a-response-locked", k, b, (RULE95[r][0], 0.5)) for k, r in (("dm_resp", "dmPFC"), ("stn_resp", "STN")) for b in ("theta", "gamma")]
OWN = {"dm_rule": sw.seed("fig2a-dmpfc-theta-rule", 1), "stn_rule": sw.seed("fig3a-stn-theta-rule", 1), "dm_resp": sw.seed("fig2a-3a-response-locked", 1), "stn_resp": sw.seed("fig2a-3a-response-locked", 2)}
keys = [(k, o, False) for k in M for o in sw.OFFSETS] + [(k, 0, True) for k in M]
with ProcessPoolExecutor(4) as pool:
    NULL = dict(zip(keys, pool.map(sw.label_null, [(M[k], OWN[k] + o, shared, 500) for k, o, shared in keys])))
print("SD of T across contact-pairs in the baseline (1 is expected of T-values with no effect), and mean correlation of the band's T between contact-pairs:")
for k, m in M.items():
    who = np.array([c[0] for c in m["contacts"]])
    base = m["t"] < (-0.5 if "rule" in k else -1.0)
    i, j = np.triu_indices(len(who), 1)
    for b in ("theta", "gamma"):
        rows = (m["f"] >= sw.BANDS[b][0]) & (m["f"] <= sw.BANDS[b][1])
        r = np.corrcoef(sw.band(m, b)[:, base])[i, j]
        print(f"   {k} {b}: SD at one frequency {m['x'][:, rows][:, :, base].std(0, ddof=1).mean():.2f}, of the band average {sw.band(m, b)[:, base].std(0, ddof=1).mean():.2f}; r within patients {r[who[i] == who[j]].mean():.2f}, between {r[who[i] != who[j]].mean():.2f}")
print("Threshold on the mean T of a band: 1.96/sqrt(n) as used, and measured from the simulated null:", {f"{k} {b}": (round(1.96 / np.sqrt(len(M[k]["x"])), 2), round(NULL[k, 0, False][0][b, "mean"], 2)) for k in M for b in ("theta", "gamma")})
print("p of the largest positive cluster in the window. Independent contact-pairs, first seed (range over five seeds); then with contact-pairs of a patient fully shared")
for claim, k, b, w in WINDOWS:
    p = pd.DataFrame({o: sw.label_p(M[k], b, w, NULL[k, o, False]) for o in sw.OFFSETS})
    q = sw.label_p(M[k], b, w, NULL[k, 0, True])
    print(f"   {claim}, {k} {b}: " + "; ".join(f"{i} {p[0][i]:.3f} ({p.loc[i].min():.3f} to {p.loc[i].max():.3f})" for i in p.index) + "  | shared: " + ", ".join(f"{v:.3f}" for v in q.values()))
print(f"simulated nulls took {time.time() - clock:.0f} s")''')
add('cell-030b','cell-030c','markdown','PLACEHOLDER-NULL')
rep(29,("each under five seeds.","each under five seeds. The band average is of T-values, since the T of band-averaged power (M3, ii) needs single trials.\n\nSign flips ask whether the effect is consistent across contact-pairs, and are stricter than a label shuffle when contact-pairs differ. The second cell below therefore simulates a label-shuffle null from the smoothness of the T maps. It decides no outcome."))
rep(64,("All eight combinations are run.","The window of the per-trial power is open too (M7), but the deposit has one value per trial and band and does not give its window, so the readings of the window cannot be run. The names in the deposited DIC tables, `Theta_rule` and `Gamma_resp`, are the only hint. All eight combinations of the three are run."))
rep(65,('additive(patients, p), sw.seed("fig4b-starting-point-best", o), {}) for p in SINGLE]','additive(patients, p), sw.seed("fig4b-starting-point-best", o), LONG) for p in SINGLE]'),
('additive(hc, p), sw.seed("figs13-healthy-starting-point", o), {}) for p in SINGLE]','additive(hc, p), sw.seed("figs13-healthy-starting-point", o), LONG) for p in SINGLE]'),
('jobs = []\n','LONG = dict(n=30000, burn=10000, thin=10)\njobs = []\n'),
('MAIN = (','for who, d, claim in (("patients", patients, "fig4b-starting-point-best"), ("controls", hc, "figs13-healthy-starting-point")):\n    jobs += [((who + ", group-only z", p, 0), d, additive(d, p), sw.seed(claim), dict(shared="regressor")) for p in SINGLE]\nMAIN = ('))
setc(66,'PLACEHOLDER-RHAT')
C['cell-068']['source']=lines(''.join(C['cell-068']['source'])+'''
print("variant, the varied parameter group-level only (HDDM's default):", dic("patients, group-only z", SINGLE).round(1).to_dict(), "; z non-switch and switch", (lambda v: (round(v[3], 3), round(v[3] + v[4], 3)))(F["patients, group-only z", "z", 0]["group"].mean(0)))''')
C['cell-074']['source']=lines(''.join(C['cell-074']['source'])+'''
print("variant, the varied parameter group-level only (HDDM's default):", dic("controls, group-only z", SINGLE).round(1).to_dict(), "; z non-switch and switch", (lambda v: (round(v[3], 3), round(v[3] + v[4], 3)))(F["controls, group-only z", "z", 0]["group"].mean(0)))''')
rep(82,('neural_table("dmPFC")','''def verdicts(region):
    rows = {}
    for norm in ("type", "deposited"):
        for link in ("logit", "identity"):
            for shared in ("all", "regressor"):
                v = {m: F[region, m, norm, link, shared, 0]["dic"] for m in NEURAL}
                first = v["theta"] < min(v["noise"], v["gamma"])
                both = min(v["theta + gamma"], v["theta x gamma"]) - v["theta"]
                second = both >= -16.5 if region == "dmPFC" else both > 0
                rows[norm, link, shared] = {"theta minus gamma": v["theta"] - v["gamma"], "best combined minus theta": both, "criterion": "reproduced" if first and second else "partially" if first else "not reproduced"}
    print("the criterion applied to each reading:"); print(pd.DataFrame(rows).T.to_string(float_format=lambda x: f"{x:.1f}"))
neural_table("dmPFC")
verdicts("dmPFC")'''))
rep(85,('neural_table("STN")','neural_table("STN")\nverdicts("STN")'))
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
E
cp -r entries/laquitaine-2024-optimal $TMPDIR/dev/orig; git diff --stat; python $TMPDIR/dev/edit.py && git diff --stat -- entries; head -c 300 $TMPDIR/dev/orig/*.ipynb | cat -A | head -5; tail -c 100 $TMPDIR/dev/orig/*.ipynb | cat -A
```

```
entries/laquitaine-2024-optimal/ddm.py             |  11 +-
 .../reproduce_laquitaine_2024_optimal.ipynb        | 155 ++++++++++++++++++---
 entries/laquitaine-2024-optimal/switching.py       |  85 ++++++++++-
 3 files changed, 225 insertions(+), 26 deletions(-)
{$
 "cells": [$
  {$
   "cell_type": "markdown",$
   "id": "cell-000",$
on 3",$
   "language": "python",$
   "name": "python3"$
  }$
 },$
 "nbformat": 4,$
 "nbformat_minor": 5$
}$
```

**Agent calls Bash**

```bash
date -u; time python tools/entry.py run entries/laquitaine-2024-optimal 2>&1 | tail -15; python - <<'E'
import json,os
nb=json.load(open('executed/laquitaine-2024-optimal/reproduce_laquitaine_2024_optimal.ipynb'))
f=open(os.environ['TMPDIR']+'/nb2.txt','w')
for c in nb['cells']:
    if c['cell_type']!='code': continue
    print('#####',c['id'],c['metadata'].get('tags'),file=f)
    for o in c.get('outputs',[]):
        print(''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[])) or o.get('evalue'),file=f)
E
cd $TMPDIR; for i in 004b 007 027 030b 045 065 068 071 074; do awk -v k="cell-$i" '/^#####/{p=($2==k)} p' nb2.txt | cut -c1-900; done; date -u
```

```
Sat Dec 26 10:11:36 UTC 2026
Installed kernelspec registry-laquitaine-2024-optimal in executed/laquitaine-2024-optimal/.venv/share/jupyter/kernels/registry-laquitaine-2024-optimal
pass  reproduce_laquitaine_2024_optimal.ipynb  (755 s)

real	12m41.697s
user	44m31.217s
sys	0m9.930s
##### cell-004b ['sanity']
== dmPFC, first rows, then distinct values, mean and SD by patient
 subj_idx type  accuracy    rt  presstemporL    BBG  pow_meanT  pow_meanGrpr
        1  nsw         1 0.359          0.50  0.828     -0.621         0.245
        1  nsw         1 0.398          0.50 -0.792     -1.142        -1.011
        1  nsw         1 0.336          0.50 -0.192      0.127        -0.949
        1   sw         1 0.225          0.50  1.068     -0.764         1.407
        1  nsw         1 0.234          0.46  1.118      0.944         0.081
        1  nsw         1 0.314          0.46  0.520      0.926        -0.262
distinct values: BBG 1373 of 1373 ; presstemporL [0.4, 0.42, 0.44, 0.46, 0.48, 0.5, 0.52, 0.54, 0.56, 0.58, 0.6, 0.62, 0.64, 0.68, 0.72, 0.76, 0.8]
        BBG       presstemporL      
       mean   std         mean   std
subj                                
[... 207 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; for i in 062 077 079 082 085 088 090 093; do [ $i = 062 ] && continue; awk -v k="cell-$i" '/^#####/{p=($2==k)} p' nb2.txt | cut -c1-400; done; cd dev; cat > lim.py <<'E'
from h import *
for r,n in (("dmPFC","HDDM_EPI_dmPFC_power_per_trial"),("STN","HDDM_OCD_STN_power_per_trial")):
    d=sw.trials(D[n]); g=d.groupby("subj"); b=g[["switch","hit","presstemporL"]].shift(); s=g.presstemporL.diff().round(3)
    w=(b.switch==1)&(b.hit==1); print(r,"after correct switch, no change: limits before",b.presstemporL[w&(s==0)].round(2).value_counts().to_dict(),"changed from",b.presstemporL[w&(s<0)].min())
E
$TMPDIR/v/bin/python lim.py
```

```
##### cell-077 ['claim:figs14-s15-posterior-predictive']
switch minus non-switch, simulated and observed (ms and points):
patient  RT_hit  RT_error  hit_rate  seen_RT_hit  seen_RT_error  seen_hit_rate
  ocd-1    61.9     -96.2     -18.9         85.8          -58.8          -25.3
  ocd-2   113.1    -145.7     -13.5        130.6         -203.5          -21.8
  ocd-3    69.1     -83.9     -10.5         71.8         -118.1          -14.8
  ocd-4    76.8    -106.3     -21.4        142.6          -86.4          -27.7
  epi-1    39.2     -65.0     -18.6         70.1            2.5          -39.1
  epi-2    51.7     -79.0     -18.6         84.5           -1.8          -35.0
  epi-3   100.6    -140.1     -17.5        105.7         -133.2          -19.6
seed +0: patients with all three patterns: 7 of 7

seed +1000: patients with all three patterns: 7 of 7

seed +2000: patients with all three patterns: 7 of 7

seed +3000: patients with all three patterns: 7 of 7

seed +4000: patients with all three patterns: 7 of 7

[... 141 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/edit2.py <<'E'
import json
P='entries/laquitaine-2024-optimal/reproduce_laquitaine_2024_optimal.ipynb'
nb=json.load(open(P)); C={c['id']:c for c in nb['cells']}
L=lambda s:s.splitlines(keepends=True)
def setc(i,s): C['cell-'+i]['source']=L(s)
def rep(i,*prs):
    s=''.join(C['cell-'+i]['source'])
    for a,b in prs:
        assert s.count(a)==1,(i,s.count(a),a[:60]); s=s.replace(a,b)
    C['cell-'+i]['source']=L(s)
rep('004b',('    print("   models in the deposited','    stay = (before.switch == 1) & (before.hit == 1) & (step == 0)\n    print("   limits that stay the same after a correct switch:", sorted(d.presstemporL[stay].unique().round(2)))\n    print("   models in the deposited'))
rep('004c',("It stays the same after non-switch trials, falls by 0.04 after correct switches and rises by 0.04 after incorrect ones, as the Methods describe","It stays the same after 98% of non-switch trials, rises by 0.04 after incorrect switches, and falls by 0.04 or 0.02 after correct ones unless it is already at 0.40, its lowest value. This is what the Methods describe, with a floor of 300 ms there"))
rep('027',("(a)\", \"(b)\")):\n    print(f\"   {name}\"","(a)\", \"(b)\")):\n    print(f\"   {name}\""))
setc('028','''**Result: Reproduced. The four costs are within tolerance under both readings. The mean cost after 2 and 3 non-switch trials is -35.7 or -39.8 points, and after 5 and 6 it is -14.6.**

The count of non-switch trials is an assumption where trials are missing. It follows the order of the rows, across excluded trials and session boundaries, so it reaches 15 in a task that switches every 2 to 6 trials. Without the 16 runs in which a gap can be seen from the time limit, the costs are -33.2, -32.4 and -13.9 points after 2, 3 and 5 under reading a, and -43.1, -32.8, -23.6 and -2.3 after 2, 3, 5 and 6 under reading b, all within tolerance. Reading a then has no comparison trials left at a count of 6, so its value there rests on miscounted runs and reading b is the safer one.''')
setc('030c','''In the dmPFC the baseline agrees with independent T-values. Their SD across contact-pairs is 0.88 to 1.03 at one frequency, and the correlation between contact-pairs is between -0.04 and 0.07. Independent contact-pairs are then the relevant simulation there. STN theta is correlated within patients (0.21 to 0.28), so its p-values are too small under independence. The fully shared case is an extreme that no region comes near.

Under the simulated shuffle with independent contact-pairs, dmPFC theta around rule onset is close to the threshold. The mean T on the map, the statistic the Methods describe, gives p = 0.032 (0.018 to 0.032 over five seeds), t on the map 0.064, and the band averages 0.128 and 0.200. The null thus matters for that claim. The rule-locked claims that pass with sign flips also pass here, and so does dmPFC beta. Locked to the response, dmPFC theta has no positive cluster in the window at all, whatever the null.

The threshold of 1.96/√n on the mean T is too strict for a band average. The simulation puts it at 0.25 to 0.27 in place of 0.34 in the dmPFC, and at 0.37 to 0.40 in place of 0.46 in the STN, so the band tests on mean T are conservative. With the measured threshold dmPFC theta still has p = 0.128.''')
setc('034','''**Result: Not reproduced. No positive cluster in the window is significant under any reading with sign flips, the smallest p being 0.118. The largest one lies between 0.18 and 0.65 s and has the sign of the claim. The result is not firm. Under the simulated label shuffle above, one reading of four has p < 0.05 (mean T on the map, 0.032), so the paper's own null, which needs single trials, might find this cluster significant. The dmPFC maps may also not be the data behind the paper's time courses.**''')
setc('046','''**Result: Partially reproduced, on an assumption. On the maps three of the four pairs have a significant cluster and dmPFC theta has none. On band averages only STN high-gamma has one, which would be not reproduced. The maps decide, since Figures 2a and 3a are maps.**

Two of the three passes come from broadband clusters. The dmPFC high-gamma cluster is the same one as the beta cluster below (sum 1144). It spans 11 to 91 Hz, and 10% of its points are in the high-gamma band. The STN theta cluster is the STN high-gamma cluster (sum 10389), from 7.5 to 194 Hz, with 3% of its points in the theta band. They show an increase that reaches into the band, not one confined to it.''')
setc('060','''**Result: All four are reproduced on an assumption, that the search ends with the error against hit cluster (reading b). It gives -271 ms for dmPFC theta, -129 and 90 ms for dmPFC high-gamma, -76 and 169 ms for STN theta, and -143 ms between theta and high-gamma. Over -1.5 to 1 s (reading a) none of the four tests is significant.**

The paper states no interval. Reading b was built by the claims file from the end of the paper's own cluster. All four outcomes depend on it. With the end moved to 0.8 s the tests on dmPFC high-gamma (p = 0.15) and STN theta (p = 0.41) fail, and at 1.0 s all three tests of hits against errors fail. Reading b is adopted because reading a puts some peaks at the edges of the range, and because b gives the paper's printed numbers almost exactly, which suggests that the paper used a similar interval.''')
setc('063','''**Result: The onset is not reproduced. No reading gives an earlier dmPFC onset with p < 0.05. The peak is partially reproduced on an assumption, that it is searched in the windows the Methods print. It is at 0.209 s in the dmPFC and 0.653 s in the STN, p = 0.0004, and the STN value is outside its tolerance. Over -0.5 to 1.5 s the difference is absent (p = 0.67).**

The two windows differ, -0.15 to 0.56 s for the dmPFC and 0 to 1.1 s for the STN, and this builds in part of the lag. With one window for both regions the lag is smaller. It is significant with the three wider windows (p = 0.005 to 0.020) and not with the dmPFC's own (0.209 against 0.417 s, p = 0.062).''')
setc('066','''The chains of the five seeds agree. The largest R-hat is about 1.02, for the a model of the controls. The behavioral models use 30000 sweeps, since with 12000 the v model of the controls reached 1.08 in one run. Rounding differs between processors, so a run elsewhere gives other chains, and values that differ by about as much as between seeds.

The behavioral models give every parameter a subject level, the coefficient of trial type included. This follows the Methods, which compute their posteriors "for each subject and for the group", and not the default of the HDDM module, which is run as a variant below.''')
setc('069','''**Result: Reproduced. The z model has the lowest DIC of the four under every seed, about 70 below the v model, and z is lower on switch trials. The order is the same at the top when the varied parameter is group-level only. Some models of two parameters fit better still.**

The deposited DIC values, which match Figure 4b, fit all 17 subjects and not the 7 patients the paper names (`finding-behavior-dic` below). The z model is the best of the four in both groups.''')
setc('072','''**Result: Reproduced under both readings, at 0.223 on switch and 0.442 on non-switch trials, with no sample of 2000 the other way.**''')
setc('075','''**Result: Reproduced. The z model has the lowest DIC under every seed, and z is lower on switch trials in every sample. The same holds with the varied parameter group-level only.**''')
setc('078','''**Result: Reproduced. The three patterns are in the simulated data of all 7 patients. The simulated costs on hit rate are smaller than the observed ones. epi-1 and epi-2 do not themselves show faster errors on switch trials (2.5 and -1.8 ms), while their simulations do (-65 and -79 ms).**''')
setc('083','''**Result: Not reproduced, on an assumption. In the main reading, which takes the normalization per trial type and "all parameters for the group only" from the Methods, theta improves on noise by 25.2 but high-gamma by 35.7, under every seed.**

The outcome depends on the reading, and the eight split. Two are not reproduced (power normalized per trial type, all parameters group-level). Two are partially reproduced (power as deposited, all parameters group-level), where theta is ahead of high-gamma but the combined models are more than 16.5 below it. Four are reproduced, all those in which only the regression is group-level, the option of the HDDM module. The main reading was chosen after exploratory fits with the power as deposited. No reading comes near the paper's deposited fits, whose drift has the other sign (`finding-neural-model-signs` below), so the published values may come from a different model or coding.''')
rep('086',("under every reading.**","under every reading. The deposited fits, which have theta lowest, come from a model with a drift of the other sign (`finding-neural-model-signs` below) and are not matched by any refit.**"))
rep('089',("rises to between 97.2% and 100%.**","rises to between 97.2% and 100%, and with an identity link and all parameters group-level both claims hold in full. The deposited fits have a drift of the other sign than these (next cell), so the published coefficients may come from a different model or coding.**"))
rep('094',("The cluster tests flip signs of contact-pairs in place of shuffling trials.","The cluster tests flip signs of contact-pairs in place of shuffling trials, and a simulated label shuffle shows that this matters for dmPFC theta at rule onset."),
("The dmPFC time courses do not match the dmPFC maps.","The dmPFC time courses do not match the dmPFC maps, nor do two STN theta courses that should. `BBG` is a noise regressor and `presstemporL` the time limit for responses; neither is described."),
("shorter chains. The peak search interval","shorter chains. The window of the per-trial power is unknown. The peak search interval"))
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
import re
p='entries/laquitaine-2024-optimal/entry.yaml'; s=open(p).read(); s=s.replace("runtime_minutes: 10","runtime_minutes: 13"); open(p,'w').write(s)
p='entries/laquitaine-2024-optimal/README.md'; s=open(p).read()
a="The drift diffusion density was checked against the exact error rate, and chains from five seeds agree."
assert a in s
s=s.replace(a,a+" The undescribed columns `BBG` and `presstemporL` were identified from the deposited DIC tables and from their values, as a noise regressor and the time limit for responses. The null of the cluster tests was checked against a simulated shuffle of trial labels: dmPFC theta at rule onset is close to the threshold there, so its failure is not firm.").replace("about 9 minutes","about 13 minutes")
open(p,'w').write(s)
E
python $TMPDIR/dev/edit2.py && python tools/entry.py check entries/laquitaine-2024-optimal 2>&1 | tail -15
grep -rn "PLACEHOLDER\|—\|rather" entries/laquitaine-2024-optimal | cut -c1-200
(time python tools/entry.py run entries/laquitaine-2024-optimal 2>&1 | tail -4); date -u
```

```
0 error(s)
Installed kernelspec registry-laquitaine-2024-optimal in executed/laquitaine-2024-optimal/.venv/share/jupyter/kernels/registry-laquitaine-2024-optimal
pass  reproduce_laquitaine_2024_optimal.ipynb  (749 s)

real	12m33.790s
user	44m11.465s
sys	0m8.330s
Sat Dec 26 10:37:56 UTC 2026
```

**Agent calls Bash**

```bash
cp $TMPDIR/nb2.txt $TMPDIR/nb2_prev.txt; python - <<'E'
import json,os
nb=json.load(open('executed/laquitaine-2024-optimal/reproduce_laquitaine_2024_optimal.ipynb'))
f=open(os.environ['TMPDIR']+'/nb2.txt','w')
for c in nb['cells']:
    if c['cell_type']!='code': continue
    print('#####',c['id'],c['metadata'].get('tags'),file=f)
    for o in c.get('outputs',[]):
        print(''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[])) or o.get('evalue'),file=f)
E
diff $TMPDIR/nb2_prev.txt $TMPDIR/nb2.txt; grep -n "findings\"\|\"notebook\"\|\"output\"" schemas/attempt*.json | head; python -c "import ruamel.yaml" ; grep -n "Problem [0-9]" -c attempts/zynudheen-2026-01.yaml
```

```
91a92
>    limits that stay the same after a correct switch: [0.4]
113a115
>    limits that stay the same after a correct switch: [0.4]
215d216
< 
290c291
< cluster tests took 55 s
---
> cluster tests took 54 s
313c314
< simulated nulls took 99 s
---
> simulated nulls took 100 s
316a318
> 
497a500
> 
588c591
< 202 model fits in 534 s
[... 21 more lines not kept]
```

**Agent**

The re-run reproduces the previous run's numbers exactly, and the new text matches them. Next is the attempt record and the question for a reader.

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/rec.py <<'E'
import yaml
P='attempts/laquitaine-2024-optimal-01.yaml'
src=open(P).read(); R=yaml.safe_load(src)
dump=lambda d:yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=105)
import difflib
print("roundtrip diff lines", sum(1 for l in difflib.unified_diff(src.splitlines(),dump(R).splitlines()) if l[:1] in '+-'))
O={o['claim']:o for o in R['outcomes']}
def note(c,*prs):
    for a,b in prs:
        n=O[c]['notes']; assert n.count(a)==1,(c,a,n); O[c]['notes']=n.replace(a,b)
def more(c,t): O[c]['notes']=O[c]['notes'].rstrip()+' '+t
def dev(c,t): O[c].setdefault('deviations',[]).append(t)
def devrep(c,a,b):
    k=[i for i,d in enumerate(O[c]['deviations']) if a in d]; assert len(k)==1,(c,a); O[c]['deviations'][k[0]]=O[c]['deviations'][k[0]].replace(a,b)
MAPS=['fig2a-dmpfc-theta-rule','fig3a-stn-theta-rule','fig2a-dmpfc-highgamma-rule','fig3a-stn-highgamma-rule','fig2a-3a-response-locked','fig2a-dmpfc-beta-response']
for c in MAPS:
    dev(c,"The band readings average T-values over the band, where M3 (ii) asks for the T of band-averaged power, which needs single trials. The threshold on their mean T, 1.96/√n, is too strict for an average over frequencies, so that reading is conservative (a simulation puts it at 0.25 to 0.27 in place of 0.34 in the dmPFC and at 0.37 to 0.40 in place of 0.46 in the STN).")
note('fig2a-dmpfc-theta-rule',("Part of the difference may come from the null, since the paper's own cannot be built from T-values. The deposited dmPFC T maps also do not match 13 of the 14 deposited theta time courses.",
"The result is not firm. Under a simulated label-shuffle null with independent contact-pairs, which decides nothing, p is 0.032 for mean T on the map (0.018 to 0.032 over five seeds), 0.064 for t on the map (0.048 to 0.072), and 0.128 and 0.200 for the band averages. The paper's own null needs single trials and might find the cluster significant. The deposited dmPFC T maps also do not match 13 of the 14 deposited theta time courses, so they may not be the data behind the paper's figures."))
for c,t in (('fig3a-stn-theta-rule',"Under a simulated label-shuffle null with independent contact-pairs, p is 0.016 or below in all readings and seeds. STN theta is correlated within patients (r about 0.2 to 0.3), which makes that p too small."),
 ('fig2a-dmpfc-highgamma-rule',"Under a simulated label-shuffle null, p is 0.002 or below in all readings and seeds."),
 ('fig3a-stn-highgamma-rule',"Under a simulated label-shuffle null, p is 0.024 or below in all readings and seeds."),
 ('fig2a-dmpfc-beta-response',"Under a simulated label-shuffle null, p is 0.004 or below in all readings and seeds.")): more(c,t)
note('fig2a-3a-response-locked',("The STN theta part, 0.23 to 0.66 s after the response, belongs to a cluster that spans up to high-gamma.",
"Two of the three come from broadband clusters. The dmPFC high-gamma cluster is the beta cluster of fig2a-dmpfc-beta-response, 11 to 91 Hz with 10% of its points in the high-gamma band. The STN theta part, 0.23 to 0.66 s after the response, belongs to the STN high-gamma cluster, 7.5 to 194 Hz with 3% of its points in the theta band. dmPFC theta has no positive cluster in the window, so the null does not matter for it."))
for c in ('fig2c-dmpfc-theta-peak-timing','fig2e-dmpfc-highgamma-peak-timing','fig2ce-gamma-follows-theta','fig3c-stn-theta-peak-timing'):
    devrep(c,"The paper states no interval.","The paper states no interval, and the claims file built this one from the end of the paper's own significant cluster, so the outcome depends on it.")
note('figs7-theta-peak-dmpfc-before-stn',("One window for both regions gives","The two windows differ, which builds in part of the lag. One window for both regions gives"),("and 0.062 (-0.15 to 0.56 s)","and 0.062 (-0.15 to 0.56 s, the dmPFC's own, 0.209 and 0.417 s)"))
devrep('figs7-theta-peak-dmpfc-before-stn',"Windows that differ by region could make the difference, but it remains with 0 to 1.1 s for both.","Windows that differ by region build in part of the difference. It remains with three wider windows used for both regions and not with the dmPFC's.")
more('figs8bc-switch-cost-anticipation',"Without the 16 runs in which a missing trial or session boundary can be seen from the response time limit in the per-trial file, reading b gives -43.1, -32.8, -23.6 and -2.3 and reading a -33.2, -32.4 and -13.9 after 2, 3 and 5, all within tolerance. Reading a then has no comparison trials at a count of 6, so its -8.9 rests on miscounted runs.")
devrep('figs8bc-switch-cost-anticipation',"The number of preceding non-switch trials is counted from the order of the rows.","The number of preceding non-switch trials is counted from the order of the rows, across excluded trials and session boundaries (an assumption that a variant without the visible gaps supports).")
O['fig4b-starting-point-best']['notes']="DIC is lowest for z under all five seeds (-1813.3 for z, -1740.7 for v, -1570.5 for t, -1339.6 for a; z ranges from -1816.0 to -1812.7), and switch lowers z (coefficient -0.220, 95% interval -0.265 to -0.177). With the varied parameter group-level only, z is again lowest (-1733.2, v -1638.4, a -1217.9, t -1213.5). As a variant, models of two parameters fit better than z alone (z and t -1989.7, z and v -1905.0), which the review file cited in the claims file says they did not. The deposited DIC values, which match Figure 4b, fit all 17 subjects (z against a -767 deposited, -758 refit) and not the 7 patients (-474). The order is the same."
O['fig4c-starting-point-lower']['measured']=[0.223,0.442]
O['fig4c-starting-point-lower']['notes']="Group z is 0.223 on switch and 0.442 on non-switch trials, and the means over patients are the same. No sample of 2000 has switch at or above non-switch, under any of five seeds (switch 0.223 and non-switch 0.442 to 0.443 in each). z is lower on switch trials in all 7 patients. With z group-level only, 0.225 and 0.441."
O['figs13-healthy-starting-point']['notes']="DIC is lowest for z under all five seeds (-2285.8 for z, -2228.5 for v, -2158.1 for t, -2001.0 for a; z ranges from -2285.9 to -2282.4). z is 0.249 on switch and 0.494 on non-switch trials, lower on switch in every sample. With the varied parameter group-level only, z is again lowest (-2282.4, v -2184.8)."
O['figs14-s15-posterior-predictive']['notes']="The mean simulated values show slower switch hits (39.2 to 113.1 ms), lower hit rates (-10.5 to -21.4 points) and faster switch errors (-65.0 to -145.7 ms) in all 7 patients, under the claim's seed, and the same three patterns in all 7 under the other four. The simulated costs on hit rate are smaller than the observed ones in every patient. epi-1 and epi-2 do not themselves show faster switch errors (2.5 and -1.8 ms observed, -65.0 and -79.0 simulated)."
HDDM=['fig4b-starting-point-best','fig4c-starting-point-lower','figs13-healthy-starting-point','figs14-s15-posterior-predictive']
for c in HDDM:
    devrep(c,"12000 sweeps with the first 4000 discarded","30000 sweeps with the first 10000 discarded")
    dev(c,"Every parameter has a subject level, the coefficient of trial type included, since the Methods compute posteriors 'for each subject and for the group'. The module's default gives the regressed parameter a group level only; it is run as a variant for the DIC comparisons and agrees.")
SIGN="No refit matches the deposited fits, whose drift has the other sign (-4.07 in the dmPFC and -7.72 in the STN, against about 2.4 and 2.7), so the published values may come from a different model or coding."
WIN="The readings of the power window (M7) cannot be run. The file has one value per trial and band, its window is not given, and the deposited DIC tables only name the bands Theta_rule and Gamma_resp."
O['fig4e-dmpfc-theta-model']['notes']="Relative to noise, high-gamma -35.7, theta -25.2, sum -54.7, product -53.3. Theta beats noise but not high-gamma, and the sum is 29.5 below theta. All five seeds agree (theta -25.2 to -26.6, high-gamma -35.7 to -37.2). The outcome depends on the choice, and the eight readings split. The two with the power normalized per trial type and all parameters group-level are not reproduced. The two with the power as deposited and all parameters group-level are partially reproduced (logistic link, theta -56.5, high-gamma -33.8, product -84.8). The four with only the regression group-level, the module's option, are reproduced (normalized per trial type, logistic link, theta -19.9, high-gamma -13.6, sum -31.6). The deposited DIC table has -23.6, -72.6, -83.5 and -88.8 for high-gamma, theta, sum and product. "+SIGN+" Question for the authors, how the power was normalized and which parameters had a subject level."
more('fig4g-stn-theta-model',SIGN)
note('fig4f-dmpfc-theta-z-negative',("Over the eight readings the first share is 99.4% or more and the second 55.7 to 99.9%.","Over the eight readings the first share is 99.4% or more and the second 55.7 to 99.9%. "+SIGN))
more('fig4h-stn-theta-z-negative',SIGN)
for c in ('fig4e-dmpfc-theta-model','fig4g-stn-theta-model','fig4f-dmpfc-theta-z-negative','fig4h-stn-theta-z-negative'): dev(c,WIN)
for c in ('fig4e-dmpfc-theta-model','fig4g-stn-theta-model'): dev(c,"The noise reference is the deposited column BBG, which is not described. The deposited DIC tables name the model that uses it Noise, and its values are those of independent standard normal draws.")
for c in ('figs5b-stn-highgamma-laterality','figs6-stn-theta-ipsilateral'): O[c]['notes']="The side of the response is in no file. The undescribed column presstemporL is the time limit for responses, not a side."
more('figs16-pre-rule-theta',"The column presstemporL is the time limit for responses, not a measure of power.")
note('figs8a-dmpfc-beta-anticipation',("only T maps of the switch contrast.","only T maps of the switch contrast. A question to a reader asks whether the window is relative to the rule and not to the response; the claim is blocked either way."))
F=R['findings']
def fr(n,a,b): s=F[n-1]['statement']; assert s.count(a)==1,(n,a); F[n-1]['statement']=s.replace(a,b)
fr(4,"The courses carry no contact-pair identifier.","The response-locked files give the same counts. The STN theta count is also low, as six courses should match with one patient missing. The courses carry no contact-pair identifier.")
fr(7,"are not defined, nor are","are not defined (BBG proves to be a noise regressor, by its name in the DIC tables and its values, and presstemporL the time limit for responses, by its 0.04 s steps after switches), nor are")
fr(8,"A refit gives -4093, -3967, -3733 and -3336 with the 10 controls included and -1825, -1741, -1568 and -1339 without.","A refit gives -4093, -3967, -3733 and -3336 with the 10 controls included and -1813, -1741, -1571 and -1340 without.")
for n,t in ((8,'finding-behavior-dic'),(9,'finding-neural-model-signs')): F[n-1].update(notebook='reproduce_laquitaine_2024_optimal.ipynb',output=t)
fr(12,"which domain were used.","which domain were used. For theta in the dmPFC at rule onset, the null matters too, and the paper's needs single trials.")

BLK={c:o for c,o in O.items() if o['outcome']=='blocked'}
V={}
def v(c,reason,resp,agrees=True,outcome=None): V[c]=dict(claim=c,agrees=agrees,outcome=outcome or O[c]['outcome'],reason=reason,response=resp)
NC="No change."
v('fig1b-interaction-rt',"Cell 15. F(1,24) = 15.13, p = 7.0e-4 (paper 15.12). Repeated measures also passes, p = 0.002.",NC)
v('fig1b-switch-cost-rt',"Cell 17. 98.7 ms, t(6) = 9.14, p = 9.7e-5.",NC)
v('fig1b-error-rt',"Cell 17. -85.6 ms, t(6) = -3.07, p = 0.022.",NC)
v('fig1b-switch-cost-errors',"Cell 17. 26.2 points, t = 8.09. p is 1.9e-4, not the printed 1.09e-4, as the claims file notes.",NC)
v('fig1b-healthy-controls',"Cell 19. 84.5 ms, -26.1 points and -59.6 ms, all within tolerance. All p < 0.05 and equal to the printed values.",NC)
v('tables3-each-patient',"Cell 21. All three tests pass in 7 of 7 patients, and all 14 costs are within tolerance.",NC)
B13="(Problem 13, no effect on a conclusion) The mean-T band test is conservative. It applies 1.96/√n to T-values averaged over frequencies, whose null SD is below 1, which is not stated, and it averages T-values where M3 (ii) asks for the T of band-averaged power."
R13="A deviation and the helper's docstring now state both, and the threshold is measured from the simulated null."
v('fig2a-dmpfc-theta-rule',"Cell 28. No positive cluster passes under any of four readings and five seeds (p 0.11 to 0.27). The null differs from the paper's. (Problem 1) The notebook flips the sign of whole contact-pairs, which tests consistency across pairs and is stricter when pairs differ; this is disclosed and forced by the data. A simulated label-shuffle null for the observed mean-T band cluster gave p of 0.04 to 0.30 with independent pairs and above 0.8 with weakly correlated pairs, so the failure probably does not come from the null alone, but the notebook cannot exclude that. (Problem 6) Only 1 of 14 theta and 1 of 9 gamma courses match a map contact-pair at r > 0.98, so the dmPFC maps may not be the data behind Fig. 2c and 2e, which limits this failure in particular. "+B13+" It asked for the SD of T across pairs, the correlation between pairs in the baseline and a simulated label-shuffle null.",
"All three outputs are added, in a cell after the cluster tests. In the dmPFC baseline the SD is about 1 and the correlation between contact-pairs about 0, so independent pairs are the relevant case. p is then 0.032 for mean T on the map, 0.064 for t on the map, and 0.128 and 0.200 for the band averages. One reading of four passes, so the null does matter, and the conclusion and notes now say that the result is not firm. The simulation is not the paper's test and does not decide. The matching is repeated on the response-locked files, with the second-best r, and gives the same counts; the conclusion states the limit. "+R13+" Outcome unchanged.")
v('fig3a-stn-theta-rule',"Cell 30. p ≤ 0.015 in all readings, overlapping 4 to 1088 ms. Only 18 of 24 contact-pairs (3 of 4 patients) are deposited. "+B13,"The simulated label-shuffle null is added and agrees. "+R13+" Outcome unchanged.")
v('fig2a-dmpfc-highgamma-rule',"Cell 32. p ≤ 0.005 in all readings, about 0.1 to 0.64 s or longer.","The simulated label-shuffle null is added and agrees. Outcome unchanged.")
v('fig3a-stn-highgamma-rule',"Cell 34. A separate pre-rule cluster, -0.54 to -0.11 s (band) or -0.64 to 0.15 s (map), p ≤ 0.025. Only 18 of 24 pairs.","The simulated label-shuffle null is added and agrees. Outcome unchanged.")
v('fig2a-3a-response-locked',"Cell 36, map domain. dmPFC gamma, STN theta and STN gamma pass, and dmPFC theta has no positive cluster. In the band domain only STN gamma passes, which would be not_reproduced. (Problem 3) Some map-domain passes come from broadband clusters. The dmPFC gamma cluster has the same sum (1143.98) as the beta cluster, so they are one cluster, and the STN theta cluster has the same sum (10389.06) as the STN gamma cluster. The band-average tests of dmPFC gamma (p 0.11 to 0.29) and STN theta (p 0.08 to 0.09) fail, so \"partially\" rests on the map reading. (Problem 1) The dmPFC theta failure is safer here, since no positive cluster overlaps the window at all.",
"The cell now prints the frequency range of each cluster and the share of its points in the band. The conclusion and notes say that two of the three passes are broadband clusters, with 10% of the points in high-gamma (dmPFC) and 3% in theta (STN), and that the outcome rests on the map reading. Outcome unchanged.")
v('fig2a-dmpfc-beta-response',"Cell 38. Positive cluster from -0.10 or -0.16 to about 0.3 s, p ≤ 0.014. A stronger negative cluster ends near -0.35 s, inside the printed window.","The simulated label-shuffle null is added and agrees. Outcome unchanged.")
B4="(Problem 4) The four peak-timing claims hold only under M5 reading (b). The paper does not state this interval; the claims file built it from the end of the paper's own significant cluster. Moving the end to 0.8 s makes the dmPFC gamma and STN tests fail, and moving it to 1.0 s makes all three hit-against-error tests fail. The near-exact match to the printed values suggests the paper used a similar interval, but the dependence must be stated."
R4="The conclusion now states the dependence, with the p-values at 0.8 and 1.0 s, and the deviation says where the interval comes from. The outcome stays marked as resting on an assumption. Outcome unchanged."
v('fig2c-dmpfc-theta-peak-timing',"Cell 46, reading (b). -271 ± 55 ms, p = 2.9e-4. Reading (a) fails (-60 ms, p = 0.58), so this depends on the reading. "+B4,R4)
v('fig2e-dmpfc-highgamma-peak-timing',"Reading (b). -129, +90 and -219 ms, t(8) = -5.23, the printed values. Reading (a) fails (p = 0.40). "+B4,R4)
v('fig2ce-gamma-follows-theta',"Reading (b). -143 ms, t(21) = -2.59, p = 0.017. Reading (a) fails (p = 0.55). "+B4,R4)
v('fig2c-dmpfc-theta-error-higher',"Cell 42. -0.28 to 0.52 s, p = 0.0002.",NC)
v('fig2e-dmpfc-highgamma-error-higher',"Cell 42. -0.03 to 0.39 s, p = 0.004.",NC)
v('fig3c-stn-theta-error-higher',"Cell 42. -0.05 to 0.39 s, p = 0.039 with all 256 sign flips.",NC)
v('fig3c-stn-theta-peak-timing',"Reading (b). -76 and +169 ms, t(7) = -5.41, p = 0.001. Reading (a) fails (p = 0.41). "+B4+" (Problem 16) The paper prints the same \"-219 ± 39 ms\" for the STN theta difference and again for the dmPFC gamma difference, which it gives elsewhere as ± 42. This suggests a copying error; the claims file notes only the arithmetic mismatch.",
R4+" On the printed difference, finding 14 of the record already says that -219 ms is the dmPFC high-gamma value. No question is added for it, since the claims file does not misread the paper there and the difference does not decide.")
v('fig3e-stn-highgamma-no-accuracy-effect',"Cell 44. No significant cluster at or before the response. The nearest starts at +0.087 s, p = 0.0625. With n = 8 this is weak evidence of absence.","The notes now say that with 8 contact-pairs this is weak evidence of absence. Outcome unchanged.")
more('fig3e-stn-highgamma-no-accuracy-effect',"With 8 contact-pairs this is weak evidence of absence.")
v('figs7-theta-onset-dmpfc-before-stn',"Cell 48. No reading gives p < 0.05 (0.145 to 0.488). The dmPFC onset is -0.03 to -0.26 s, against -0.419 s.",NC)
v('figs7-theta-peak-dmpfc-before-stn',"Reading (b). 0.209 against 0.653 s, p = 3.6e-4, but the STN value is outside 0.575 ± 0.052. Reading (a) fails (p = 0.67). (Problem 5) Reading (b) uses different search windows for the two regions, -0.15 to 0.56 s for the dmPFC and 0 to 1.1 s for the STN, which builds in part of the lag. With the dmPFC window used for both, p = 0.062. With the three wider common windows, p is 0.005 to 0.020.",
"The conclusion, notes and deviation now say that the windows build in part of the lag, and give the results with one window, the p = 0.062 included. Outcome unchanged.")
v('figs8bc-switch-cost-anticipation',"Cell 23. All four costs are within tolerance under both readings. (Problem 14, no effect on a conclusion) The count of preceding non-switch trials ignores gaps. It runs across session boundaries and excluded trials, and counts reach 15 in a task that switches every 2 to 6 trials. This is not stated as an assumption.",
"The assumption is now stated in the helper, the notebook and the deviation. A variant leaves out the 16 runs with a gap visible in the response time limit; the costs stay within tolerance, and it shows that reading a after 6 rests on miscounted runs. Outcome unchanged.")
B11="(Problem 11, no effect on a conclusion) The docstring lists group_only_regressors as a default taken from HDDM, but the behavioral fits give the coefficient a subject level. This fits the paper's \"for each subject and for the group\", but it is not stated and the alternative was not run. It asked for the fits with the regression group-level only."
R11="The docstring, the notebook and a deviation now state the choice, and the alternative is run for patients and controls; z has the lowest DIC in both."
v('fig4b-starting-point-best',"Cell 53. z has the lowest DIC of the four in all five seeds, about 70 below v. The switch coefficient is -0.22. "+B11+" (Problem 12, no effect on a conclusion) The deposited DICs fit all 17 subjects (z against a, -767 deposited, -751 refit) and not the 7 patients (-477), with the same order. Several two-parameter models beat z (zt -1992 against -1815), which contradicts the review-file remark quoted in the claims file, but is only a variant there.",
R11+" The notes and conclusion now give the fit to all 17 subjects and the two-parameter models. The behavioral models now use 30000 sweeps, so the numbers moved slightly. Outcome unchanged.")
v('fig4c-starting-point-lower',"Cell 55. 0.222 and 0.442, with 0 of 2000 samples reversed.","The conclusion printed 0.226 and 0.445, from an earlier run; it now gives 0.223 and 0.442. "+R11+" Outcome unchanged.")
v('figs13-healthy-starting-point',"Cell 57. z has the lowest DIC in all seeds, and 100% of samples have z lower on switch trials. (Problem 10, no effect on a conclusion) The convergence statement is wrong. It says R-hat is 1.031 or less, but cell 50 prints 1.082 for the controls' v model. The DIC gap there is about 55 and stable over seeds.",
"The behavioral models now use 30000 sweeps, and the largest R-hat of the controls is 1.022 (1.011 for v). The statement is corrected and says that chains differ between processors, which is why the text and the run disagreed. "+R11+" Outcome unchanged.")
v('figs14-s15-posterior-predictive',"Cell 59. All three patterns in 7 of 7 patients. epi-1 and epi-2 do not themselves show the error-RT pattern (+2.5 and -1.8 ms observed, -66 and -79 simulated).","The conclusion and notes now say so. Outcome unchanged.")
B7="(Problem 7) The deposited neural model disagrees with every refit. The deposited drift is -4.07 and -7.72, with DIC 851 and 3361, where the refits give a drift near +2.4 and +2.7, with DIC about -56 and -1143. The published Fig. 4e to 4h values may therefore come from a different model or coding, and this should accompany the outcomes of fig4e to fig4h."
B8="(Problem 8, no effect on a conclusion) Column BBG is used as the noise reference with no explanation or check. It could be read as \"broadband gamma\", or as French for white Gaussian noise (\"bruit blanc gaussien\"), which the verifier thought likelier. If it is not noise, the references are wrong. It asked for first rows, unique values, mean, SD, correlations and the Power column of the deposited DIC tables."
B15="(Problem 15, no effect on a conclusion) The M7 power-window readings could not be run. Only one per-trial value per band is deposited, its window is unknown, and the notebook does not say so."
R78="The disagreement with the deposited fits is now in the conclusion and the notes."
R8="The outputs asked for are added to the data check. The deposited DIC tables name the BBG model Noise, and the values are independent standard normal draws, so the reference stands."
R15="The notebook and a deviation now say that the window readings cannot be run."
v('fig4e-dmpfc-theta-model',"Cell 63. The eight readings split four reproduced, two partial, two not reproduced. The notebook's main reading alone gives not_reproduced, with theta -25, gamma -36, sum -55. (Problem 2) The outcome depends on an open choice of what is group-level only. With power normalized per trial type, as the criterion says, \"all parameters group-level\" puts gamma ahead of theta, and \"regression only\", the HDDM option, puts theta ahead with the combined models within 16.5, which meets the full criterion. The write-up must report this split and not only the main reading. The main reading was chosen after exploratory fits with the power as deposited, which is disclosed. "+B7+" "+B8+" "+B15,
"The outcome is kept and the disagreement recorded. When readings give different outcomes, the protocol takes the reading the paper best supports and does not average over them. The Methods say \"we calculated the posterior of all parameters for the group only\" and normalize the power \"per subject and per trial type\", which is the main reading. It fails the first part of the criterion, that theta has a lower DIC than high-gamma, under all five seeds, and the criterion gives a partial outcome only when that part holds. The split is now printed as a table with the criterion applied to each reading, and stated in the conclusion and the notes. "+R78+" "+R8+" "+R15,
agrees=False,outcome='partially_reproduced')
v('fig4g-stn-theta-model',"Cell 65. Theta beats noise and high-gamma in all eight readings, but the sum and product models are lower in all eight. "+B7+" "+B8+" "+B15+" The STN file also lacks 129 trials of ocd-3, which is disclosed.",R78+" "+R8+" "+R15+" Outcome unchanged.")
v('fig4f-dmpfc-theta-z-negative',"Cell 67, main reading. At least 99.9% of samples have the switch coefficient below 0, but only 85 to 87% have it below non-switch. "+B7+" "+B15,R78+" "+R15+" Outcome unchanged.")
v('fig4h-stn-theta-z-negative',"Main reading. 99.4 to 99.7% below 0, but only 66 to 71% below non-switch. With power as deposited and an identity link, both parts pass. "+B7+" "+B15,R78+" "+R15+" Outcome unchanged.")
S="Needs single-trial theta and gamma per contact-pair, 0 to 500 ms."
v('fig2b-dmpfc-responsive-counts',"Needs single-trial power per contact-pair. The deposited 14 and 9 courses are the paper's own selection.",NC)
for c in ('figs4a-coupling-hit','figs4a-coupling-error-absent','figs4a-coupling-hit-above-error'): v(c,S,NC)
v('figs4b-stn-coupling-absent',S[:-1]+", for the STN.",NC)
B9="(Problem 9, no effect on a conclusion) Column presstemporL is never described, and the word search in cell 5 would not catch the name. It may mean time pressure. If it were a response side or a pre-rule measure, it would bear on this claim."
R9="The column's values are now printed. It stays the same after non-switch trials and moves in steps of 0.04 s after switches, as the Methods describe for the response time limit. It is neither a side nor a power, so the block stands."
for c in ('figs5b-stn-highgamma-laterality','figs6-stn-theta-ipsilateral'): v(c,"No response side or hemisphere is identified in the notebook's column listing. "+B9,R9)
v('figs8a-dmpfc-beta-anticipation',"Needs single-trial time-frequency power. (Problem 16) The claims file reads the window as response-locked. The main text says \"at stimuli onset\" and \"500 ms before the onset of the cue\", which suggests rule-locked. The claim is blocked, so nothing changes.","A question for a reader is added to questions/laquitaine-2024-optimal.yaml. The claim is not changed.")
v('figs9-s10-lme-switch',"Needs single trials per contact-pair.",NC); v('figs9-s10-lme-error',"Needs single trials per contact-pair.",NC)
v('figs11-baseline-no-effect',"Needs single-trial time courses.",NC)
T="Needs trials by contact-pair. "
for c,t in (('fig2d-dmpfc-theta-hit-switch',"The patient-level proxy in cell 71 has the paper's sign (-0.5, n = 3)."),('fig3d-stn-theta-hit-switch',"The proxy is negative in 4 of 4 patients, p = 0.13."),('fig2d-dmpfc-theta-hit-nonswitch',"The proxy is negative in 3 of 3."),('fig3d-stn-theta-hit-nonswitch-absent',"The proxy is near 0."),('fig2f-dmpfc-highgamma-hit-switch',"The proxy is positive in 3 of 3."),('fig2f-dmpfc-highgamma-hit-nonswitch',"The proxy is negative in 3 of 3.")): v(c,T+t,NC)
v('figs12a-dmpfc-beta-hit',"No per-trial beta column is described.",NC)
v('figs16-pre-rule-theta',"No -250 to 0 ms per-trial power is identified. "+B9,R9)
for c in ('figs17-insula-gamma-beta','figs17-insula-no-theta','figs17-insula-error-after-response'): v(c,"No insula file in the archive.",NC)
assert set(V)==set(O),set(O)^set(V)
R['verifications']=[dict(date='2026-12-26',kind='agent',by='Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
 reviewed="The first executed notebook with the conclusion cells and the summary removed, the helper modules and the claims file, with the paper's main text. The verifier tested the drift diffusion code, the cluster test and the onset measure on synthetic data, and checked the file list on the archive. It did not download the data and had no attempt record, supplement or protocol. Its cell numbers are those of the notebook it was given. Its report is transcripts/laquitaine-2024-optimal/verifier-1-report.md.",
 results=[V[o['claim']] for o in R['outcomes']])]
open(P,'w').write(dump(R))
Q=dict(yaml.safe_load(open('questions/laquitaine-2024.yaml'))); print({k:type(x).__name__ for k,x in Q.items()})
open('questions/laquitaine-2024-optimal.yaml','w').write(dump(dict(figshare="26363740",paper="doi:10.1038/s41467-024-52290-w",questions=[dict(claim="figs8a-dmpfc-beta-anticipation",asked="ASKED",
 question="Is the printed window of the dmPFC beta cluster, -846 to -534 ms, relative to rule onset and not to the response? The criterion reads it as relative to the response, as in Figure S8a, and asks for response-locked power. The main text places the effect at stimulus onset, 500 ms before the rule cue. The author has not read the supplement, so how Figure S8a is locked is for the reader to check.",
 passage="dmPFC's beta activity at stimuli onset increased in proportion with the probability of rule changes (dmPFC, [-846 ms; -534 ms]) ... 500 ms before the onset of the cue indicating that the rule had changed (Results, Neural activity in the dmPFC-STN network, paragraph 4). Each trial started with two colored squares shown for 500 ms before the rule was revealed (Methods).",
 why="The test would be run on rule-locked power, and the cluster would have to overlap a window relative to the rule. The claim is blocked in this attempt, since the deposit has no single-trial beta power, so no outcome changes now. The verifier of round 1 raised the point.")]))
.replace("asked: ASKED","asked: 2026-12-26"))
E
cp attempts/laquitaine-2024-optimal-01.yaml $TMPDIR/dev/orig.yaml
grep -rl "^figshare:\|archive:" questions/*.yaml | head -4; head -3 questions/belal-2026.yaml
python $TMPDIR/dev/rec.py && python tools/entry.py check entries/laquitaine-2024-optimal | tail; cat questions/laquitaine-2024-optimal.yaml; ls schemas; python tools/claims_check.py --help 2>&1 | head -5
```

```
# Questions from attempt belal-2026-01 (author revision after verifier round 1, 2026-12-13) about the
# claims file claims/belal-2026.yaml. The verifier reported these places where the claims file may
# misread the paper or its code (transcripts/belal-2026/verifier-1-report.md, problem B6, and
roundtrip diff lines 721
{'dandiset': 'str', 'paper': 'str', 'questions': 'list'}
0 error(s)
figshare: '26363740'
paper: doi:10.1038/s41467-024-52290-w
questions:
- claim: figs8a-dmpfc-beta-anticipation
  asked: 2026-12-26
  question: Is the printed window of the dmPFC beta cluster, -846 to -534 ms, relative to rule onset and not
    to the response? The criterion reads it as relative to the response, as in Figure S8a, and asks for response-locked
    power. The main text places the effect at stimulus onset, 500 ms before the rule cue. The author has not
    read the supplement, so how Figure S8a is locked is for the reader to check.
  passage: dmPFC's beta activity at stimuli onset increased in proportion with the probability of rule changes
    (dmPFC, [-846 ms; -534 ms]) ... 500 ms before the onset of the cue indicating that the rule had changed
    (Results, Neural activity in the dmPFC-STN network, paragraph 4). Each trial started with two colored squares
    shown for 500 ms before the rule was revealed (Methods).
  why: The test would be run on rule-locked power, and the cluster would have to overlap a window relative
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import yaml,os,difflib
s=open(os.environ['TMPDIR']+'/dev/orig.yaml').read(); R=yaml.safe_load(s)
best=[]
for w in range(88,130):
    d=yaml.safe_dump(R,sort_keys=False,allow_unicode=True,width=w)
    best.append((sum(l[:1] in '+-' for l in difflib.unified_diff(s.splitlines(),d.splitlines())),w))
print(sorted(best)[:4])
E
for q in questions/*.yaml; do grep -m1 -E "^[a-z_]+:" $q; done | cut -d: -f1 | sort | uniq -c; grep -lE "^(archive|figshare|zenodo|osf|dataset)" questions/*.yaml | head -3; grep -n "—\|–\|[Rr]ather" attempts/laquitaine-2024-optimal-01.yaml questions/laquitaine-2024-optimal.yaml entries/laquitaine-2024-optimal/*.{py,md,ipynb} | cut -c1-160; grep -rn "questions" tools/*.py | head
```

```
[(0, 100), (175, 99), (295, 101), (401, 98)]
    108 dandiset
    100 dataset
      1 figshare
     25 paper
     66 questions
questions/adams-2017.yaml
questions/allen-2026.yaml
questions/alvarez-estevez-2022.yaml
tools/agent_run.py:205:               "questions": paper_records.questions_file(key).relative_to(ROOT).as_posix(),
tools/build_site.py:286:    """A kind of record (claims, questions) with the datasets each is about: a paper's own file,
tools/build_site.py:579:    (papers/manifest.yaml), each claims file's last check, and each attempt's open questions."""
tools/build_site.py:582:    checks, questions, items, paper_checks, paper_questions = {}, {}, {}, {}, {}
tools/build_site.py:584:    paper_key = lambda path: path.stem if path.parent.name in ("claims", "questions") else path.parent.name
tools/build_site.py:596:    for path, keys in record_files("questions"):
tools/build_site.py:598:        q = q.get("questions", []) if isinstance(q, dict) else q
tools/build_site.py:601:            questions[key] = n_open
tools/build_site.py:603:        paper_questions[paper_key(path)] = paper_questions.get(paper_key(path), 0) + n_open
tools/build_site.py:604:    return {"papers": {key_of_dir(str(k)): v for k, v in papers.items()}, "checks": checks, "questions": questions,
```

**Agent calls Bash**

```bash
head -4 $(grep -lE "^dataset" questions/*.yaml | head -2) ; grep -h "^dataset" questions/*.yaml | grep -i figsh | head -3
sed -i 's/width=105/width=100/; s/dict(figshare="26363740",paper/dict(dataset="figshare:26363740",paper/; s/It stays the same after non-switch trials and moves/It stays the same after 98% of non-switch trials and moves/' $TMPDIR/dev/rec.py
cp $TMPDIR/dev/orig.yaml attempts/laquitaine-2024-optimal-01.yaml; python $TMPDIR/dev/rec.py; git diff --stat; git status --short | grep -v "^?? \.\w*" 
(time python tools/entry.py all entries/laquitaine-2024-optimal | tail -8); python -m pytest -q tests 2>&1 | tail -4 & wait
git diff attempts | grep "^[-+]" | sed -n 1,330p | cut -c1-240 | head -150; date -u
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -o ".\{80\}for each subject and for the group.\{60\}" paper/*.txt; grep -o "adaptively adjusted by 40 ms steps[^.;]*" paper/*.txt; grep -c "limit for responses" entries/laquitaine-2024-optimal/*.ipynb; python - <<'E'
import yaml,collections
R=yaml.safe_load(open('attempts/laquitaine-2024-optimal-01.yaml'))
print(collections.Counter(o['outcome'] for o in R['outcomes']), len(R['verifications'][0]['results']), [r['claim'] for r in R['verifications'][0]['results'] if not r['agrees']], len(R['findings']))
E
git status --short attempts entries questions claims papers; date -u
```

Result: not kept, because it reads the paper's text.

**Agent**

# Round 1 revision of `laquitaine-2024-optimal-01`

No outcome changed. Of 53 claims, 23 are reproduced, 5 partially reproduced, 3 not reproduced and 22 blocked. The verifier agreed with 52. The entry re-ran cleanly in about 12.5 minutes with 0 check errors, and nothing is committed.

## The one disagreement
**`fig4e-dmpfc-theta-model`:** I keep "not reproduced"; the verifier would give "partially reproduced".
- **Why I keep it:** under the reading closest to the Methods, high-gamma improves the model more than theta does, for all five seeds. The criterion allows "partial" only when theta is ahead.
- **What is now stated:** the eight readings split into 4 reproduced, 2 partial and 2 not reproduced. The notebook, notes and response all say so.

## What I added
- **Simulated label-shuffle null:** `fig2a-dmpfc-theta-rule` stays "not reproduced", but the result is not firm. One reading of four falls below 0.05 (p = 0.032) and the others give 0.064 to 0.200. The paper's own null needs single trials, which are not in the deposit.
- **Undescribed columns:** `BBG` is the noise regressor, which the deposited DIC tables name "Noise". `presstemporL` is the response time limit, so the blocked laterality and pre-rule claims stay blocked.
- **Course matching:** repeating it on the response-locked files gives the same low dmPFC counts. Two STN theta courses that should match a map also do not.
- **Behavioral models:** I ran a variant with the varied parameter at group level only, and the starting-point model still fits best.
- **Preceding-trial count:** a variant without the runs that have visible gaps keeps the switch costs within tolerance.

## What I corrected
- **Convergence:** the statement was wrong. The behavioral chains are now longer, and the largest R-hat is about 1.02.
- **`fig4c-starting-point-lower`:** the values are now 0.223 and 0.442. The old text came from an earlier run.
- **Conclusions that needed caveats:**
  - The peak-timing claims depend on the search interval.
  - The Figure S7 windows build in part of the lag.
  - Two of the response-locked passes come from broadband clusters.
  - The deposited neural fits match none of my refits.

## Question for a reader
I asked whether the beta window in `figs8a-dmpfc-beta-anticipation` is relative to the rule and not to the response. The claim is blocked either way.

## Not done
- **Supplement:** I could not read it because the Europe PMC download failed again, so those criteria still rest on the claims file.
- **Power windows:** the alternative windows for the neural models cannot be run, because the deposit has one value per trial and band.
- **Repeated "-219 ± 39 ms":** I added no reader question, since the claims file does not misread the paper there and the record already lists it as a finding.

## End of run

37 turns, 36 minutes, $3.66 at API prices, result: success.
