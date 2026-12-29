# berg-2018 · author-revise-1 · run 51837243231

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls entries/berg-2018 transcripts/berg-2018 paper questions; wc docs/protocol.md; cat transcripts/berg-2018/verifier-1-report.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2801c988-0cc4-49a5-9858-fa7add954998/tool-results/be214njc1.txt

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
Fri Dec 25 19:47:14 UTC 2026
entries/berg-2018:
README.md
entry.yaml
reproduce_berg_2018.ipynb
requirements.in
requirements.lock.txt
resource_rational.py

paper:
10.7554-elife.34963.txt

questions:
README.md
adams-2017.yaml
aimon-2019.yaml
allen-2026.yaml
alvarez-estevez-2022.yaml
amjad-2025.yaml
arsenault-2019.yaml
[... 394 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 45,
 "limit": 400
}
```

```
45	### 1. Get the paper
46	
47	The workflow puts the paper's full text, and its PDF where there is one, under
48	`paper/`: the main text, the Methods, and the supplement. Read the text; open
49	the PDF only to read a figure or a table the text garbles. If the full text is
50	not there, or lacks the Methods or a supplement the results rest on, stop:
51	write no claims, and end with a report that names what is missing, so that it
52	can be supplied. Never write claims from the abstract. Do not copy figures.
53	Do not look at the dataset's data: its title and description on the archive
54	are enough to know which paper and which experiments it is meant to hold. A
55	data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
56	documentation) is a longer description, to be read for that alone; it is not
57	the paper, and no claim comes from it.
58	
59	### 2. Read the paper's code
60	
61	Read the code the paper links to before writing criteria. Say what it holds,
62	and record the repository and commit read. Where the Methods leave a choice
63	open and the code settles it, follow the code and say so. Where they disagree,
64	follow the Methods for the main result and name the code's choice as a
[... 380 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 445,
 "limit": 375
}
```

```
445	- **Develop on a subset.** Build and debug each analysis on one or two
446	  sessions, or a few units, and run it on the whole dataset once, when it
447	  works; do not re-run whole notebooks to test a change. Time the subset and
448	  measure its peak memory (`resource.getrusage(resource.RUSAGE_SELF).ru_maxrss`,
449	  in kilobytes on Linux), and estimate the whole. If the estimate is over the
450	  notebook limit, over the time left (see "Time" above), or over 12 GB of
451	  memory, record the claim as blocked, `too_large`, with the estimate, and do
452	  not run it. To survey the dataset, read each file's
453	  metadata and array shapes, not its data.
454	
455	The notebook has these parts, in this order:
456	
457	1. **Header.** The paper, the dataset and version, the text the claims file
458	   was written from, and a table of the claims saying which are tested and which blocked.
459	2. **Data check.** A cell tagged `sanity` that prints what was loaded: counts
460	   by subject, session and condition, and the ranges and units of every
461	   variable used. State each check of the metadata against the data.
462	3. **One section per tested claim.** Quote the claim. The cells that show the
463	   result carry the tag `claim:<id>`.
464	   - Print the numbers the conclusion rests on; a figure alone is not enough.
[... 355 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/berg-2018/entry.yaml; ls attempts records registry data 2>/dev/null | head; grep -rl "berg-2018" --include=* . 2>/dev/null | grep -v '^./.git/' | head -20
```

```
schema_version: 1
name: berg-2018
type: reproduction
title: Resource-rational model of set size effects in visual working memory (van den Berg & Ma 2018)
description: Tests the findings of van den Berg and Ma (2018) on Dryad dataset nf5dr6c, which holds the
  trials of seven delayed-estimation experiments and Matlab code for the main model. It fits the
  resource-rational model and its alternatives to 74 subjects, compares them by AIC and
  cross-validation, estimates total resource against set size, and repeats the paper's simulations.
  Experiments E8 and E9 are not in the dataset.
license: Apache-2.0
python: "3.13"
notebooks:
- path: reproduce_berg_2018.ipynb
  title: Reproducing van den Berg & Ma (2018) from Dryad nf5dr6c
  runtime_minutes: 6
helpers:
- resource_rational.py
related:
- id: dryad:nf5dr6c/3987
  relation: uses_data
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/berg-2018-01.yaml; ls executed/berg-2018; cat entries/berg-2018/README.md questions/README.md
```

```
<persisted-output>
Output too large (39.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2801c988-0cc4-49a5-9858-fa7add954998/tool-results/bwqlru4e3.txt

Preview (first 2KB):
schema_version: 3
id: berg-2018-01
datasets:
- archive: dryad
  id: nf5dr6c
  version: '3987'
  doi: 10.5061/dryad.nf5dr6c
  relation: primary
paper: doi:10.7554/elife.34963
date: '2026-12-25'
entry: berg-2018
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/berg-2018/resource_rational.py; ls claims/berg-2018*
```

```
"""Loading and model fitting for van den Berg & Ma (2018), eLife 7:e34963, on DRYAD:nf5dr6c.

Where each choice comes from. "Code" is the Matlab code in the deposit (fit_model.m,
create_fig_*.m). "Methods" is the paper's Materials and methods. [M], [F], [A], [N], [B] are the
method notes at the top of claims/berg-2018.yaml.

- Model (Equations 10 to 13): Von Mises errors, J = kappa*I1(kappa)/I0(kappa), J gamma distributed
  with mean Jbar and scale tau (code, discretize_gamma: gaminv(X, Jbar/tau, tau)).
- Gamma discretised at the probability midpoints of 50 equal bins (Methods; code, discretize_gamma).
- Expected cost in Equation 11: the claims file leaves open whether the integral is taken finely or
  with the same 50 bins. The code uses the 50 bins (cost_function), so that is the main reading,
  arm "code"; arm "fine" evaluates the integral by quadrature.
- Cost integral over the error: 359 bins on the circle, as the code (n_VM_bins = 360).
- Jbar_optimal: a port of Matlab's fminsearch from Jbar = 1 (Methods; code, LLH_function). Arm
  "fine" takes the minimum of a convex function by golden section, and 0 when p <= p0.
- Trial likelihoods are floored at 1e-3 in the code (LLH_function), which the Methods do not say.
  Main results use the floor and every AIC claim is repeated without it.
- Bounds of tau, lambda and beta: the code's lb and ub (get_initpars), beta from 1e-4 as a log scale
  is searched.
- Optimiser: a coarse grid, then Nelder-Mead from the best grid points (Methods: starting points from
[... 732 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/show.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
a,b=int(sys.argv[2]),int(sys.argv[3])
for i,c in enumerate(nb['cells'][a:b],a):
    print(f"\n#### [{i}] {c['cell_type']} id={c.get('id')} tags={c['metadata'].get('tags')}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain',''); print('--out--\n'+''.join(t))
E
python3 $TMPDIR/show.py executed/berg-2018/reproduce_berg_2018.ipynb 0 30
```

```
<persisted-output>
Output too large (31.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2801c988-0cc4-49a5-9858-fa7add954998/tool-results/bdu2119sb.txt

Preview (first 2KB):
#### [0] markdown id=c000 tags=None
# Reproducing van den Berg & Ma (2018) from Dryad nf5dr6c

**Paper.** van den Berg R, Ma WJ (2018). A resource-rational theory of set size effects in human visual working
memory. *eLife* 7:e34963. [doi:10.7554/eLife.34963](https://doi.org/10.7554/eLife.34963). The claims file was written
from the full text served by Europe PMC (PMC6110611).

**Dataset.** [doi:10.5061/dryad.nf5dr6c](https://doi.org/10.5061/dryad.nf5dr6c), version id 3987, which the paper cites
by its DOI. It is the only version Dryad lists. One file, `VandenBerg_Ma_2018_data_and_code.zip`, MD5
5c2502e4becd1a4a3d08566b8d94737f (Dryad lists no SHA-256). It holds the trials of experiments E1 to E7 and Matlab code:
`fit_model.m` for the main model, and scripts for Figures 2D, 2E, 3A and 6.

**Outside data.** The four benchmark data sets of `fig2s1-excluded-data-sets`, read from GitHub
`WeiJiMaLab/delayed_estimation_benchmark` at commit 2f73322. The same source is compared with E1 to E6. E8 and E9
(Emrich et al. 2017) are not in the deposit, and no public copy was found.

[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/show.py executed/berg-2018/reproduce_berg_2018.ipynb 30 53
```

```
#### [30] markdown id=c030 tags=None
**Result: reproduced.** Neither quantity is constant over set size. The number of encoded items rises from 1 to 6 up to
N = 6 and falls to 3 at N = 8, under all five seeds. The resource per encoded item falls from about 10 at N = 1 to between
2.2 and 2.5 at N = 8. The likeness to human data is not judged.

#### [31] markdown id=c031 tags=None
### fig6-binary-feedback

> In a simulated task with binary feedback and five items, the estimation error depends on the feedback threshold in a U shape between two regimes of guessing, and is very similar at the "high precision" and "low precision" thresholds of Nassar et al. (2018).

*Figure 6 legend; Discussion, Experimental predictions of incentive manipulations, paragraph 2*

#### [32] code id=c032 tags=['claim:fig6-binary-feedback']
th = np.r_[np.linspace(0, np.pi, 50), np.pi / 8, np.pi / 3]
jj = np.r_[0, np.geomspace(1e-4, 800, 500)]
cabs = rr.power_cost(1, bins=rr.vm_bins(1441))
def feedback(lam, arm):
    J = []
    for t in th:
        C = rr.power_cost(1, 3, t, rr.vm_bins(1441 if arm == "fine" else 720))
[... 372 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/show.py executed/berg-2018/reproduce_berg_2018.ipynb 53 100
```

```
<persisted-output>
Output too large (36KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2801c988-0cc4-49a5-9858-fa7add954998/tool-results/b1biyhllb.txt

Preview (first 2KB):
#### [53] markdown id=c053 tags=None
**Result: reproduced.** The rational model is favored over the power law by 5.57 ± 0.71 AIC points (paper 5.27 ± 0.70), and
in 58 of 67 subjects. All arms are within tolerance.

#### [54] code id=c054 tags=['claim:aic-fixed-resource']
compare([("fixed resource", "rational")], [(13.9, 1.4)])
x = aic("main", "fixed resource") - aic("main", "rational")
o = np.argsort(-x)[:6]
print("largest differences:", [(tag(eq[i]), round(float(x[i]), 1)) for i in o])
--out--
           AIC difference      paper             main            floor             fine  median subjects > 0   E1   E2  E3   E4  E5   E6
fixed resource - rational 13.9 ± 1.4 16.85 ± 2.04 OUT 16.17 ± 1.96 OUT 16.74 ± 2.03 OUT   10.73        61/67 22.1 10.2 1.6 42.3 8.1 26.0
main: Methods likelihood, 50-bin cost; floor: trial likelihood >= 0.001 (code); fine: finely integrated cost
largest differences: [('S5 of E4', 66.6), ('S1 of E6', 58.3), ('S12 of E1', 54.5), ('S13 of E6', 53.3), ('S6 of E4', 48.9), ('S3 of E4', 46.9)]


[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/show.py executed/berg-2018/reproduce_berg_2018.ipynb 0 14
```

```
#### [0] markdown id=c000 tags=None
# Reproducing van den Berg & Ma (2018) from Dryad nf5dr6c

**Paper.** van den Berg R, Ma WJ (2018). A resource-rational theory of set size effects in human visual working
memory. *eLife* 7:e34963. [doi:10.7554/eLife.34963](https://doi.org/10.7554/eLife.34963). The claims file was written
from the full text served by Europe PMC (PMC6110611).

**Dataset.** [doi:10.5061/dryad.nf5dr6c](https://doi.org/10.5061/dryad.nf5dr6c), version id 3987, which the paper cites
by its DOI. It is the only version Dryad lists. One file, `VandenBerg_Ma_2018_data_and_code.zip`, MD5
5c2502e4becd1a4a3d08566b8d94737f (Dryad lists no SHA-256). It holds the trials of experiments E1 to E7 and Matlab code:
`fit_model.m` for the main model, and scripts for Figures 2D, 2E, 3A and 6.

**Outside data.** The four benchmark data sets of `fig2s1-excluded-data-sets`, read from GitHub
`WeiJiMaLab/delayed_estimation_benchmark` at commit 2f73322. The same source is compared with E1 to E6. E8 and E9
(Emrich et al. 2017) are not in the deposit, and no public copy was found.

**Two choices that run through the notebook.**
1. The likelihood of a trial is not floored, as in the Methods and the claims file. The deposited code floors it at
   0.001. This changes the outcome of the two equal-precision claims, which are marked as resting on an assumption.
   Both readings had been run before the main one was settled.
[... 302 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/show.py executed/berg-2018/reproduce_berg_2018.ipynb 14 30
```

```
#### [14] code id=c014 tags=['claim:theory-resource-falls-with-set-size']
js = np.r_[0, np.geomspace(1e-7, 1000, 1500)]
rows = []
for e, (b, l, t) in TABLE2.items():
    C = rr.power_cost(b)
    cj = rr.total_cost_curve(t, C, js)
    p0 = rr.p0_formula(l, t, b)
    ps = np.unique(np.r_[np.linspace(0, 1, 201), p0 * np.array([.9, .99, .999, 1.001, 1.01, 1.1])])
    ps = ps[ps <= 1]
    J = np.array([rr.brute_optimum(p, l, t, C, js, cj) for p in ps])     # does not use the p0 formula
    up = ps > p0
    rows.append(dict(set=f"E{e}", p0=p0, n_below=int((~up).sum()), max_J_below_p0=J[~up].max(), n_above=int(up.sum()),
                     J_at_1_001_p0=J[up][0], strictly_increasing=bool((np.diff(J[up]) > 0).all()), J_at_p1=J[-1],
                     J_at_N_1_2_4_8=np.round([rr.brute_optimum(1 / n, l, t, C, js, cj) for n in (1, 2, 4, 8)], 2).tolist()))
print(pd.DataFrame(rows).round(4).to_string(index=False))
--out--
set     p0  n_below  max_J_below_p0  n_above  J_at_1_001_p0  strictly_increasing  J_at_p1             J_at_N_1_2_4_8
 E1 0.0808       20             0.0      187         0.0039                 True  13.0434    [13.04, 8.86, 5.1, 1.8]
 E2 0.0630       16             0.0      191         0.0049                 True  88.8769 [88.88, 31.69, 12.87, 4.5]
 E3 0.0745       18             0.0      189         0.0053                 True  29.2490 [29.25, 16.82, 8.78, 3.12]
[... 225 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/show.py executed/berg-2018/reproduce_berg_2018.ipynb 57 78
```

```
#### [57] code id=c057 tags=['claim:aic-equal-precision-variants']
compare([("EP fixed resource", "EP rational"), ("EP rational", "EP power law")], [(43.0, 6.8), (2.0, 1.7)])
--out--
                 AIC difference      paper             main            floor             fine  median subjects > 0   E1   E2   E3    E4   E5   E6
EP fixed resource - EP rational 43.0 ± 6.8  46.05 ± 8.12 in 54.20 ± 8.89 OUT  46.04 ± 8.12 in   20.67        67/67  8.4 68.0 42.7 184.3 40.0 21.2
     EP rational - EP power law  2.0 ± 1.7 -4.09 ± 0.52 OUT -4.12 ± 0.51 OUT -4.08 ± 0.52 OUT   -3.93        12/67 -6.7 -2.2  0.7  -9.1 -2.8 -5.7
main: Methods likelihood, 50-bin cost; floor: trial likelihood >= 0.001 (code); fine: finely integrated cost


#### [58] markdown id=c058 tags=None
**Result: partially reproduced, resting on an assumption.** With the Methods' likelihood the advantage over the
fixed-resource model is 46.05 ± 8.12 (paper 43.0 ± 6.8), within tolerance. The comparison with the power law is not: the
rational model is favored by 4.09 ± 0.52, where the paper has the power law favored by 2.0 ± 1.7. With the code's floor on
the trial likelihood the first value is 54.20, also outside, and the claim would not be reproduced.

#### [59] markdown id=c059 tags=None
### aic-variable-precision-needed

> Each of the three equal-precision models (fixed resource, power law, rational) is outperformed by its variable-precision equivalent by over 100 AIC points (110 ± 10 for the rational model).

[... 213 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/show.py executed/berg-2018/reproduce_berg_2018.ipynb 78 120
```

**Agent calls Bash**

```bash
sed -n 45,330p attempts/berg-2018-01.yaml
```

```
#### [78] markdown id=c078 tags=None
## Total resource and set size

#### [79] markdown id=c079 tags=None
### fig3d-resource-per-item-decreases

> The estimated resource per item decreases with set size in E1-E6.

*Results, Predicted effects of probing probability; Figure 3D (red)*

#### [80] code id=c080 tags=['claim:fig3d-resource-per-item-decreases']
for w, k in (("(a) rational", "Jr"), ("(b) non-parametric", "Jn")):
    for e in range(1, 7):
        m = tab[e][k].mean(0)
        print(f"{w:20s} E{e} N {np.round(1 / tab[e]['ps']).astype(int).tolist()} mean resource {m.round(2)} falls at every step: {bool((np.diff(m) < 0).all())}")
--out--
(a) rational         E1 N [1, 2, 4, 8] mean resource [16.35 11.47  7.28  3.66] falls at every step: True
(a) rational         E2 N [1, 2, 3, 6] mean resource [26.48 12.25  7.62  2.49] falls at every step: True
(a) rational         E3 N [1, 2, 4, 6] mean resource [30.   16.58  8.52  5.07] falls at every step: True
(a) rational         E4 N [1, 2, 3, 4, 5, 6, 7, 8] mean resource [20.19 10.29  6.91  5.08  3.9   3.06  2.43  1.93] falls at every step: True
[... 369 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 330,900p attempts/berg-2018-01.yaml; cat entries/berg-2018/README.md
```

```
outcome: reproduced
  notebook: reproduce_berg_2018.ipynb
  output: claim:fig2bc-e5-errors-widen
  notes: Mean circular variance 0.048 at set size 1 and 0.553 at 8; mean resource per item 22.99 and 3.51.
    Both hold in 13 of 13 subjects. Variance rises at 6 of 7 steps (0.557 to 0.553 from 7 to 8) and resource
    falls at all 7.
  deviations:
  - The trial likelihood has no floor, as the Methods and the claims file's [F] write it. The deposited
    code floors it at 0.001 (fit_model.m, LLH_function); that reading is run as a variant.
  - Fits use a coarse grid and Nelder-Mead in Python in place of Bayesian optimisation in Matlab; the
    two best starts agree to within 0.08 log likelihood units in every subject and model, apart from the
    stand-in saturating cost (up to 4.0).
- claim: fig3b-model-accounts-for-set-size
  outcome: reproduced
  notebook: reproduce_berg_2018.ipynb
  output: claim:fig3b-model-accounts-for-set-size
  notes: Reading (b) holds in all six experiments. r between fitted and observed means is 0.975 to 0.998
    for circular variance, 0.962 to 1.000 for the mean of cos(2 error), and 0.253 (E6) to 0.994 for the
    normalised kurtosis. Reading (a), overlap of the s.e.m. ranges at every set size, holds for variance
    and the unnormalised kurtosis in E3 and E4 only (1 of 4 set sizes for variance in E1, 5 of 8 in E6).
[... 266 more lines not kept]
```

```
- Fits use a coarse grid and Nelder-Mead in Python in place of Bayesian optimisation in Matlab; the
    two best starts agree to within 0.08 log likelihood units in every subject and model, apart from the
    stand-in saturating cost (up to 4.0).
- claim: fig3d-total-resource-non-monotonic
  outcome: reproduced
  notebook: reproduce_berg_2018.ipynb
  output: claim:fig3d-total-resource-non-monotonic
  notes: Mean total resource at set sizes 1, 3 and 6 is 18.99, 29.17 and 20.60 (40 subjects). BF+0 is
    7.38e+03 for 3 above 1 (t = 5.28, paper 1.05e7) and 701 for 3 above 6 (t = 4.46, paper 402). 34 of
    40 subjects have a higher total at 3 in each comparison. The first Bayes factor is about 1400 times
    smaller than the paper's. With the floor 3.35e+03 and 830.
  deviations:
  - Bayes factors by numerical integration of the default prior (Cauchy scale 0.707), not JASP; a second
    formula for the same prior agrees.
  - The trial likelihood has no floor, as the Methods and the claims file's [F] write it. The deposited
    code floors it at 0.001 (fit_model.m, LLH_function); that reading is run as a variant.
  - Fits use a coarse grid and Nelder-Mead in Python in place of Bayesian optimisation in Matlab; the
    two best starts agree to within 0.08 log likelihood units in every subject and model, apart from the
    stand-in saturating cost (up to 4.0).
- claim: fig3d-model-total-resource-non-monotonic
[... 306 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import re
t=open('claims/berg-2018.yaml').read()
print(t[:9000])
for c in ['fig3b-model-accounts','table2-parameters-e8','fig2s1-','fig4a-e7-model','fig6-binary','aic-fixed-resource','aic-sims-cost','table3-','fig3d-model','n-peak','fig4a-e8','aic-equal','aic-variable','fig3a']:
    i=t.find('- id: '+c); j=t.find('\n- id:',i+5); print(t[i:j]); print('-----')
E
date -u
```

```
# Claims for van den Berg & Ma (2018), "A resource-rational theory of set size effects in human
# visual working memory", eLife 7:e34963, doi:10.7554/eLife.34963, on DRYAD:nf5dr6c.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
# protocol as stated in docs/protocol.md.
#
# Text read: the full text as served by Europe PMC (PMC6110611, open access JATS flattened to text,
# paper/10.7554-elife.34963.txt), with main text, figure legends, Tables 1 to 4, Materials and
# methods, Appendix 1 and the legend of Figure 2-figure supplement 1. No PDF was supplied, so the
# figures themselves were not seen, and any number printed only inside a figure is not used.
#
# Code: NOT read. The paper links one source, "Matlab code for model fitting and simulations", in
# the same Dryad deposit as the data (one zip file). Opening it would have shown the reader the
# dataset's files, so it was left closed. The details marked OPEN below are open in the text; where
# the deposited code settles one, the author follows the code and cites it (protocol, Reader, step 2).
#
# The data the paper used (Table 1). Nine published delayed-estimation experiments. A subject sees
# N items, and after a delay reports the feature of one probed item; the measured variable is the
# estimation error on each trial, with the set size N and the probing probability p_i of the probed
# item.
#   E1 Wilken & Ma 2004, color, N 1, 2, 4, 8, equal probing, 15 subjects
[... 341 more lines not kept]
```

**Agent calls Bash**

```bash
cat questions/berg-2018.yaml 2>/dev/null; sed -n 1,80p questions/README.md; python3 - <<'E'
import yaml,glob
n=0
for f in sorted(glob.glob('attempts/*.yaml')):
    d=yaml.safe_load(open(f))
    if d.get('verifications') and str(d['provenance']['agent']['protocol'])=='pilot-20':
        t=open(f).read(); i=t.find('\nverifications:'); print(f, t[i:i+3500]); n+=1
        if n==2: break
E
grep -n "verifications" -A60 tools/entry.py | head -150; ls tools schema* docs
```

```
# Questions

`<dandiset>.yaml` holds an attempt's questions to a reader: places where the author or a verifier
believes the claims file misreads the paper (docs/protocol.md, "Author", step 1.6, and "Hand over for
verification"), and the reader's answers ("Reader", step 6), which say whether the claims file was
amended and why. Each question has `claim`, `question`, `passage`, `why` (how the misreading could
change the outcome), and, once answered, `answer` and `answered` (a date). Method details the claims
file lacks are not asked here: the author takes them from the paper, and a detail the paper does not
settle is a question for the paper's authors, recorded in the claim's notes and as a
`methods_unavailable` finding in the attempt. Files from before protocol `pilot-11` also hold
questions about method details, asked under the earlier rule.
attempts/adams-2017-01.yaml 
verifications:
- date: '2026-12-03'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: Round 1. The first executed notebook with the conclusion cells and the summary removed, the
    helper module tappy.py and the claims file, with the paper's full text. The verifier re-ran parts of
    the analysis (evaluate and welch_anova on pure-noise features, a hand-written Welch ANOVA, synthetic
    separable data) and checked the nqmitcsxpd file list. It had no attempt record. Its report is
[... 247 more lines not kept]
```

**Agent calls Bash**

```bash
unzip -l /tmp/dryad/nf5dr6c/3987/*.zip; mkdir -p $TMPDIR/z; cd $TMPDIR/z; unzip -qo /tmp/dryad/nf5dr6c/3987/*.zip; cat fit_model.m; cat create_fig_6.m; cd - >/dev/null; nproc; ls executed/berg-2018 -la
```

```
Archive:  /tmp/dryad/nf5dr6c/3987/VandenBerg_Ma_2018_data_and_code.zip
  Length      Date    Time    Name
---------  ---------- -----   ----
     7933  2018-07-31 16:00   fit_model.m
    71225  2018-07-31 14:32   data/data_E1.mat
    52396  2018-07-31 14:32   data/data_E2.mat
    73340  2018-07-31 14:32   data/data_E3.mat
   186014  2018-07-31 14:32   data/data_E4.mat
    64064  2018-07-31 14:32   data/data_E5.mat
    62571  2018-07-31 14:32   data/data_E6.mat
    61953  2018-07-31 13:12   data/data_E7.mat
     3492  2018-07-31 15:35   create_fig_2D.m
     3625  2018-07-31 15:45   create_fig_2E.m
      609  2018-07-31 15:45   create_fig_3A_bottom.m
      602  2018-07-31 15:45   create_fig_3A_top.m
     4546  2018-07-31 15:45   create_fig_6.m
---------                     -------
   592370                     13 files
% function fit_model(expid, subjidx)
%
[... 280 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "def .*handover" -A45 tools/entry.py | head -90; grep -n "Result" tools/entry.py | head; python3 -c "
import json;s=json.load(open('schemas/attempt.schema.json'));print(json.dumps(s['properties']['verifications'],indent=1))"; grep -n -i "sims" paper/*.txt | cut -c1-400 | head -20; grep -n "0\.08\|pi/8\|π/8\|Nassar" paper/*.txt | cut -c1-900 | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat .github/workflows/attempt.yml | grep -n "revise" | head; git log --oneline | head -3; python3 -c "import numba" 2>&1; ls executed/berg-2018/.venv/bin | head -30; python3 $TMPDIR/show.py entries/berg-2018/reproduce_berg_2018.ipynb 0 1 | head -3; grep -rn "elsewhere" docs/agents/*.md | head
```

```
28:        options: [author, author-answers, verifier-1, author-revise-1, verifier-2, author-revise-2, verifier-3, author-revise-3, reconcile, recorder]
f1259c0c Agent run on berg-2018: verifier-1 (success)
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import numba
ModuleNotFoundError: No module named 'numba'
activate
activate.bat
activate.csh
activate.fish
activate.nu
activate.ps1
activate.xsh
activate_this.py
deactivate.bat
debugpy
debugpy-adapter
f2py
fonttools
ipython
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/berg-2018/resource_rational.py'
s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r('''- Trial likelihoods are floored at 1e-3 in the code (LLH_function), which the Methods do not say.
  Main results use the floor and every AIC claim is repeated without it.
''','''- Trial likelihoods are floored at 1e-3 in the code (LLH_function), which the Methods do not say.
  Main results have no floor, as the Methods (assumption), and every AIC claim is repeated with it.
''')
r('''- Standard numerical choices without''','''- The saturating cost (a stand-in for that of Sims 2015, not claimed to be it) is divided by its value
  at pi, so that it tends to (|e|/pi)^beta as s grows and holds the power cost as a limit. One of its
  starts is the power-cost fit at that limit (nested_start).
- Standard numerical choices without''')
r('''2 saturating 1-exp(-(|e|/s)^beta);''','''2 saturating 1-exp(-(|e|/s)^beta), over its value at pi;''')
r('''c[i] = 1 - math.exp(-(e / s) ** beta)''','''c[i] = math.expm1(-(e / s) ** beta) / math.expm1(-(math.pi / s) ** beta)''')
r('1e-3 <= s <= 1e3)','1e-3 <= s <= 1e290)')
r('''_grids = {}

''','''_grids = {}


def nested_start(res):
    """A start for the saturating cost at a rational fit: s so large that the cost is the power cost."""
    ls = min(math.log(math.pi) + 12 / res["beta"], 660.0)      # (pi/s)^beta = exp(-12)
    return np.array([res["x"][0], ls, res["x"][1], res["x"][2]])

''')
open(p,'w').write(s)
E
cat > $TMPDIR/t.py <<'E'
import sys,time; sys.path.insert(0,'entries/berg-2018')
import numpy as np, resource_rational as rr
subs=[d for e in range(1,7) for d in rr.load_experiment(e)]
pk=[rr.pack(d['p'],d['err']) for d in subs]
for i in [0,15,23,35,41,54]: rr.start_grid('rational',pk[i][0]); rr.start_grid('cost saturating',pk[i][0])
t=time.time()
R=rr.run_parallel(lambda i: rr.fit('rational',pk[i],1e-300),[(i,) for i in range(67)]);print(time.time()-t)
S0=rr.run_parallel(lambda i: rr.fit('cost saturating',pk[i],1e-300),[(i,) for i in range(67)]);print(time.time()-t)
S=rr.run_parallel(lambda i: rr.fit('cost saturating',pk[i],1e-300,0,8,[rr.nested_start(R[i])]),[(i,) for i in range(67)]);print(time.time()-t)
n=lambda X:np.array([r['nll'] for r in X])
for X in (S0,S):
    d=2*(n(X)-n(R))+2; print(d.mean(),d.std(ddof=1)/67**.5,d.max(),np.sort(d)[-4:])
g=n(S0)-n(S); print('gain',g.max(),g.min(),(g>.05).sum())
f=np.array([np.ptp(np.sort(r['starts'])[:2]) for r in S]);print('gap',f.max(),np.median(f)); print([r['s'] for r in S][:10], [round(r['beta'],3) for r in R if r['beta']<.02])
N=rr.run_parallel(lambda i: rr.fit_np(pk[i],1e-300),[(i,) for i in range(67)])
print('np nested',(n(R)-n(N)).min())
E
executed/berg-2018/.venv/bin/python $TMPDIR/t.py; git status --short
```

```
10.141159296035767
15.952242136001587
27.533833265304565
-0.7353949436369748 0.4548887741976153 2.1000067883396696 [2.06092976 2.09504664 2.09964166 2.10000679]
-0.7769140494399092 0.4536993925202613 2.0 [1.99971825 1.99994299 1.99994972 2.        ]
gain 0.1728665214046714 -0.016779267904666995 10
gap 1.3746280866943152 0.02279837626247172
[0.9744098003412137, 1.3657977342869212, 1.1761111586029802, 36.45229879241625, 0.6773957701533097, 0.5782102281542507, 0.6590104314169266, 1.3060280543424507, 2.199287628073627, 1.0186165424117484] [0.018, 0.009, 0.016]
np nested 0.009688303082782568
 M entries/berg-2018/resource_rational.py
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
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit.py <<'E'
import nbformat
P='entries/berg-2018/reproduce_berg_2018.ipynb'
nb=nbformat.read(P,4)
C={c['id']:c for c in nb.cells}
def rep(i,a,b):
    s=C[i]['source']; assert s.count(a)==1,(i,s.count(a),a); C[i]['source']=s.replace(a,b)
def after(i,cell):
    k=next(n for n,c in enumerate(nb.cells) if c['id']==i); nb.cells.insert(k+1,cell); C[cell['id']]=cell
def code(id,src,tags=()):
    c=nbformat.v4.new_code_cell(src); c['id']=id; c['metadata']['tags']=list(tags); return c

rep('c000','''   0.001. This changes the outcome of the two equal-precision claims, which are marked as resting on an assumption.
   Both readings had been run before the main one was settled.''','''   0.001, and that reading is run beside it. Both had been run before the main one was settled, so the choice was not
   made blind. The outcomes that depend on it are marked as resting on an assumption.''')
rep('c000','''expected cost of Equation 11 uses the same 50 gamma bins as the likelihood, as the deposited code does. The
   finely integrated cost is a variant and changes no outcome.''','''expected cost of Equation 11 uses the same 50 gamma bins as the likelihood, as the deposited code does. The
   finely integrated cost is a variant.''')
after('c006',code('c006a','''# Every file of the zip, and the parts of fit_model.m that the helper follows
import zipfile
with zipfile.ZipFile(rr.ZIP) as z:
    print("\\n".join(f"{i.file_size:7d}  {i.filename}" for i in z.infolist()))
    m_files = {n: z.read(n).decode("latin1") for n in z.namelist() if n.endswith(".m")}
print("Matlab files that name Sims, a power law or a fixed resource:",
      [n for n, t in m_files.items() if re.search(r"sims\\b|power.?law|fixed.?resource", t, re.I)])
fm = m_files["fit_model.m"].replace("\\r", "")
for f in ("LLH_function", "cost_function", "get_initpars", "discretize_gamma"):
    body = re.search(rf"^function [^\\n]*{f}\\(.*?(?=^% This function|^function|\\Z)", fm, re.M | re.S).group(0)
    print("\\n" + body.strip())
print("\\n" + "\\n".join(l for l in fm.splitlines() if l.startswith("gvar.")))''',['deposited-code']))
# fits
rep('c009','''    for (n, i), r in zip(jobs, rr.run_parallel(lambda n, i: rr.fit(n, packed[i], floor), jobs)):
        fits[label, n, i] = r
''','''    start = lambda n, i: (dict(n_start=8, extra=[rr.nested_start(fits[label, "rational", i])]) if n == "cost saturating" else {})
    for part in (jobs[:len(subjects)], jobs[len(subjects):]):      # the rational model first: the saturating cost starts there
        for (n, i), r in zip(part, rr.run_parallel(lambda n, i: rr.fit(n, packed[i], floor, **start(n, i)), part)):
            fits[label, n, i] = r
''')
rep('c009','''for n in names:
    if n not in fine:
        for i in range(len(subjects)):
''','''for n in ("power law", "fixed resource", "non-parametric", "EP power law", "EP fixed resource"):
        for i in range(len(subjects)):             # no cost integral, so nothing to integrate finely
''')
C['c009']['source']=C['c009']['source'].replace('''        for i in range(len(subjects)):             # no cost integral, so nothing to integrate finely
            fits["fine", n, i]''','''    for i in range(len(subjects)):                 # no cost integral, so nothing to integrate finely
        fits["fine", n, i]''')
C['c009']['source']+='''
# nesting: the non-parametric model can reproduce any resource the rational model gives, so its likelihood is at least as good
for label in ("main", "floor"):
    d = np.array([fits[label, "rational", i]["nll"] - fits[label, "non-parametric", i]["nll"] for i in range(len(subjects))])
    print(f"Log likelihood, non-parametric minus rational, {label}: smallest of 74 subjects {d.min():.4f}, median {np.median(d):.2f}, largest {d.max():.2f}")'''
# fig6
rep('c032','for lam, what in','''# the largest lambda at which any threshold gets any resource: max over threshold and J of p (cost(0) - cost(J)) / J
lim = []
for t in np.linspace(0, np.pi, 200):
    c = rr.total_cost_curve(30., rr.power_cost(1, 3, t, rr.vm_bins(1441)), jj)
    lim.append((.2 * (c[0] - c[1:]) / jj[1:]).max())
print(f"largest lambda that gives any threshold a resource above 0: {max(lim):.4f}, at threshold {np.linspace(0, np.pi, 200)[int(np.argmax(lim))]:.2f}")
for lam, what in''')
rep('c033','''t = rr.read''','''print([l.strip() for l in t6.splitlines() if "[pi/8 pi/3]," in l], "(the two black circles of Figure 6, typed in as numbers)")
t = rr.read''')
rep('c034','''lambda = 0.0082. With that value''','''lambda = 0.0082. No threshold gets any resource once lambda exceeds LIMIT, so 0.08 cannot give the figure. With 0.0082''')
rep('c034','''The likely cause is a misprint in the legend, not a wrong finding.''','''The same
script types in the figure's two black circles as 1.025 and 0.96, near these values and far from pi/2. The likely cause is a
misprint in the legend, not a failed model, and the outcome should be read together with this variant.''')
# well
C['c040']['source']+='''
print("\\nHow much does reading (b) ask? The same test for other models (main), over E1 to E6:")
for name in ("rational", "power law", "fixed resource", "EP rational", "EP fixed resource"):
    out = []
    for e in range(1, 7):
        M = np.array([np.array(rr.model_stats(fits["main", name, i])).T for i in np.flatnonzero(EXP == e)])
        out.append([well(tab[e]["data"][:, :, q], M[:, :, q])[2:] for q in range(2)])
    print(f"{name:18s} smallest r: variance {min(o[0][1] for o in out):.3f}, E[cos 2e] {min(o[1][1] for o in out):.3f}; "
          f"set sizes overlapping, of 36: {sum(int(o[0][0].sum()) for o in out)} and {sum(int(o[1][0].sum()) for o in out)}")'''
# table2
rep('c047','''# lambda under a cost''','''for e, k in ((1, "lam"), (7, "lam")):
    v = np.array([fits["main", "rational", i][k] for i in np.flatnonzero(EXP == e)])
    m = ms(v[v < .9])
    print(f"lambda E{e} without the subject at the bound: {m[0]:.4g} ± {m[1]:.2g}; paper {TABLE2[e][1]} ± {SEM2[e][1]}; within: {abs(m[0] - TABLE2[e][1]) <= SEM2[e][1]}")
# lambda under a cost''')
# per subject
persub='''def per_subject(a, b, target, tol):
    """AIC difference a - b of every subject (main), and how the mean moves when the largest values are left out."""
    x = aic("main", a) - aic("main", b)
    for e in range(1, 7):
        print(f"  E{e}", x[EXP[eq] == e].round(1).tolist())
    y = np.sort(x)[::-1]
    print("  mean without the k largest:", {k: round(float(y[k:].mean()), 2) for k in (0, 1, 2, 3, 5, 10)}, f"(paper {target} ± {tol})")
    print("  mean without the k smallest:", {k: round(float(y[:y.size - k].mean()), 2) for k in (0, 1, 2, 3, 5, 10)})
'''
rep('c054','''o = np.argsort(-x)[:6]''','''o = np.argsort(-x)[:6]
'''+persub+'''print("AIC difference of each subject, fixed resource - rational:")
per_subject("fixed resource", "rational", 13.9, 1.4)''')
C['c057']['source']+='''
print("\\nAIC difference of each subject, EP rational - EP power law:")
per_subject("EP rational", "EP power law", 2.0, 1.7)
print("EP fixed resource - EP rational:")
per_subject("EP fixed resource", "EP rational", 43.0, 6.8)'''
# cv
rep('c072','''        v = rr.run_parallel(lambda n, i, k: rr.heldout_ll(rr.fit(n, folds[i][k][0], floor, 0, 3), folds[i][k][1], floor), jobs)
''','''        def one(n, i, k):
            extra = [rr.nested_start(trained[i, k])] if n == "cost saturating" else []
            r = rr.fit(n, folds[i][k][0], floor, 0, 3, extra)
            if n == "rational":
                trained[i, k] = r
            return rr.heldout_ll(r, folds[i][k][1], floor)
        v = rr.run_parallel(one, jobs)
''')
rep('c072','''for label, floor in (("main", NOFLOOR), ("floor", FLOOR)):
''','''for label, floor in (("main", NOFLOOR), ("floor", FLOOR)):
    trained = {}
''')
nbformat.write(nb,P)
E
python3 -c "import nbformat" 2>&1 && python3 $TMPDIR/edit.py
cat > $TMPDIR/part.py <<'E'
import sys,nbformat; sys.path.insert(0,'entries/berg-2018')
import matplotlib; matplotlib.use('Agg')
nb=nbformat.read('entries/berg-2018/reproduce_berg_2018.ipynb',4)
want=sys.argv[1].split(',')
g={}
for c in nb.cells:
    if c['id'] in want:
        print('\n####',c['id']); exec(c['source'],g)
E
PY=executed/berg-2018/.venv/bin/python
time $PY $TMPDIR/part.py c001,c003,c006a,c009,c010,c013,c032,c033,c037,c040,c047,c054,c057,c073 2>&1 | tee $TMPDIR/part.out
```

```
#### c001

#### c003
MD5 of the zip: 5c2502e4becd1a4a3d08566b8d94737f  (Dryad lists 5c2502e4becd1a4a3d08566b8d94737f)
 exp  entries  subjects_table1    trials                set_sizes  err_min  err_max  nan  p_is_1_over_N                                           source
   1       15               15   512-512             [1, 2, 4, 8]   -3.139    3.138    0           True Wilken, P., & Ma, W. J. (2004). A detection theo
   2       15                8   500-500             [1, 2, 3, 6]   -3.142    3.142    0           True Zhang, W., & Luck, S. J. (2008). Discrete fixed-
   3       15               12   600-650             [1, 2, 4, 6]   -3.141    3.139    0           True Bays, P. M., Catalao, R. F., & Husain, M. (2009)
   4       15                6 2560-2560 [1, 2, 3, 4, 5, 6, 7, 8]   -3.141    3.141    0           True Van den Berg, R., Shin, H., Chou, W. C., George,
   5       15               13   864-864 [1, 2, 3, 4, 5, 6, 7, 8]   -3.142    3.142    0           True Van den Berg, R., Shin, H., Chou, W. C., George,
   6       15               13   864-864 [1, 2, 3, 4, 5, 6, 7, 8]   -3.142    3.142    0           True Van den Berg, R., Shin, H., Chou, W. C., George,
   7        7                7   960-960                [2, 4, 8]   -3.134    3.140    0          False Bays, P. M. (2014). Noise in neural populations 

Trials per set size, fewest and most over subjects:
  E1: [128, 128, 128, 128] to [128, 128, 128, 128]
  E2: [125, 125, 125, 125] to [125, 125, 125, 125]
  E3: [150, 150, 150, 150] to [200, 150, 150, 150]
  E4: [320, 320, 320, 320, 320, 320, 320, 320] to [320, 320, 320, 320, 320, 320, 320, 320]
  E5: [108, 108, 108, 108, 108, 108, 108, 108] to [108, 108, 108, 108, 108, 108, 108, 108]
  E6: [108, 108, 108, 108, 108, 108, 108, 108] to [108, 108, 108, 108, 108, 108, 108, 108]
[... 195 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/part2.py <<'E'
import sys,nbformat,time; sys.path.insert(0,'entries/berg-2018')
import matplotlib; matplotlib.use('Agg')
nb=nbformat.read('entries/berg-2018/reproduce_berg_2018.ipynb',4)
S={c['id']:c['source'] for c in nb.cells}
g={}
exec(S['c001'],g); exec(S['c003'].split('rows = []')[0],g)
src=S['c009'].split('fits = {}')[0]+'''
fits = {}
keep = ["rational","power law","fixed resource","EP rational","EP power law","EP fixed resource","cost saturating"]
for n in keep:
    st = lambda i: dict(n_start=8, extra=[rr.nested_start(fits["main","rational",i])]) if n=="cost saturating" else {}
    for i,r in enumerate(rr.run_parallel(lambda i: rr.fit(n,packed[i],NOFLOOR,**st(i)),[(i,) for i in range(74)])):
        for l in ("main","floor","fine"): fits[l,n,i]=r
gap = {n: np.array([np.ptp(np.sort(fits["main", n, i]["starts"])[:2]) for i in eq]) for n in keep}
tag = lambda i: f"S{subjects[i]['sub']} of E{subjects[i]['exp']}"
'''
exec(src,g)
for i in ('c010','c013','c054','c057','c073'): print('\n###',i); exec(S[i],g)
exec(S['c047'].split('x = [(fits')[1].join(['x = [(fits','']).split('print("\\nLog likelihood per')[0],{**g,'SEM2':g['SEM2']})
t=time.time()
c=S['c072'].split('rows = []')[0].replace('range(67)','range(6)').replace('reshape(67, 5)','reshape(6, 5)').replace(', ("floor", FLOOR)','' ).replace('(("main", NOFLOOR))','(("main", NOFLOOR),)').replace('["rational"] + cvn + ["cost saturating"]','["rational", "cost saturating"]')
exec(c,g); print('CV smoke',(g['cv']['main','rational']-g['cv']['main','cost saturating']).sum(1), time.time()-t)
E
time executed/berg-2018/.venv/bin/python $TMPDIR/part2.py
```

```
MD5 of the zip: 5c2502e4becd1a4a3d08566b8d94737f  (Dryad lists 5c2502e4becd1a4a3d08566b8d94737f)

### c010

### c013

### c054
           AIC difference      paper             main            floor             fine  median subjects > 0   E1   E2  E3   E4  E5   E6
fixed resource - rational 13.9 ± 1.4 16.85 ± 2.04 OUT 16.85 ± 2.04 OUT 16.85 ± 2.04 OUT   10.73        61/67 22.1 10.2 1.6 42.3 8.1 26.0
main: Methods likelihood, 50-bin cost; floor: trial likelihood >= 0.001 (code); fine: finely integrated cost
AIC difference of each subject, fixed resource - rational:
  E1 [21.2, 24.4, 17.9, 24.0, 14.5, 10.7, 11.9, 16.7, 44.5, 42.6, 15.5, 54.5, 18.8, 6.4, 8.3]
  E2 [9.3, 9.6, 8.1, 9.1, 11.3, 5.4, 20.8, 7.7]
  E3 [1.6, -0.3, 1.6, 6.7, 3.0, 2.7, -1.5, -3.6, -2.3, 6.4, -1.2, 5.6]
  E4 [16.2, 30.3, 46.9, 44.8, 66.6, 48.9]
  E5 [10.1, 6.3, 7.8, 5.7, 5.0, 10.1, 4.2, 2.9, 5.8, 15.8, 6.7, -0.4, 24.8]
  E6 [58.3, 23.3, 23.6, 4.3, 8.6, 15.5, 21.7, 15.8, 10.8, 17.5, 40.1, 45.7, 53.3]
  mean without the k largest: {0: 16.85, 1: 16.1, 2: 15.45, 3: 14.84, 5: 13.67, 10: 10.93} (paper 13.9 ± 1.4)
  mean without the k smallest: {0: 16.85, 1: 17.16, 2: 17.46, 3: 17.76, 5: 18.36, 10: 19.82}
largest differences: [('S5 of E4', 66.6), ('S1 of E6', 58.3), ('S12 of E1', 54.5), ('S13 of E6', 53.3), ('S6 of E4', 48.9), ('S3 of E4', 46.9)]
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit2.py <<'E'
import nbformat
P='entries/berg-2018/reproduce_berg_2018.ipynb'
nb=nbformat.read(P,4); C={c['id']:c for c in nb.cells}
def rep(i,a,b):
    s=C[i]['source']; assert s.count(a)==1,(i,s.count(a),a); C[i]['source']=s.replace(a,b)
def res(i,t):
    assert C[i]['source'].startswith('**Result'); C[i]['source']=t.strip()
rep('c034','exceeds LIMIT','exceeds about 0.017')
rep('c030','under all five seeds. The resource','under all five seeds; at N = 7 it is 5 under four seeds and 4 under one. The resource')
res('c042','''
**Result: reproduced, on the lenient reading (b) only.** The fitted means follow the data in all six experiments: r is at
least 0.975 for circular variance and at least 0.962 for kurtosis as the mean of cos(2 error). The normalised kurtosis also
correlates positively everywhere, but weakly in E6 (0.253) and E1 (0.586).

Reading (a), overlap of the s.e.m. ranges at every set size, fails. Variance and unnormalised kurtosis pass it in E3 and E4
only, two experiments where the criterion asks for four even for a partial reproduction. In E1 the variance overlaps at one
of four set sizes, and the model's variance is too high at intermediate set sizes in E1 and E6. The two other arms give the
same verdicts.

Reading (b) is easy to meet. The fixed-resource model and the equal-precision models, which AIC rejects, meet it too: their
smallest r is 0.936 to 0.968 for variance and 0.889 to 0.920 for the mean of cos(2 error). So the outcome says that the
model follows the trends, and not that it fits better than others. By overlap the rational model does better, with 28 of 36
set sizes for each statistic against 22 and 18 for the fixed-resource model.''')
res('c049','''
**Result: partially reproduced.** 16 of the 21 means are within the paper's s.e.m., under each of the three arms. All of E3,
E4, E5 and E6 are. The misses are lambda in E1 and E7 and the three parameters of E2.

In E1 and E7 one subject each (S12 and S6) has a fit at the code's upper bound of lambda, which raises the mean far above
the median. Without that subject lambda is 0.031 in E7, within tolerance, and 0.099 in E1, still outside.

The difference in E2 is unexplained. Beta is near 0 there, where beta and lambda trade off, but holding beta at the paper's
0.0133 costs 0.13 to 2.88 log likelihood units in seven subjects and 8.64 in one, so the paper's mean is clearly worse for at
least that subject.

Taking the cost on the undoubled orientation error keeps lambda within tolerance in E4 and not in E7, so the count stays at
16. Averaging over all 15 entries of the files, copies included, gives E2 a beta of 1.21 against the paper's 0.0133, so the
paper's averages did not include the copies.''')
res('c055','''
**Result: partially reproduced.** The rational model is favored by 16.85 ± 2.04 points, outside the paper's 13.9 ± 1.4 but
more than its own s.e.m. from 0, and in 61 of 67 subjects. The other arms give 16.17 and 16.74. The fixed-resource model has
only two parameters and its starts agree to better than 0.001, so a poor fit here is an unlikely cause. No single subject
drives the difference: the three largest values must be left out before the mean is within tolerance (14.84). The cause of
the larger value was not found.''')
res('c058','''
**Result: partially reproduced, resting on an assumption.** With the Methods' likelihood the advantage over the
fixed-resource model is 46.05 ± 8.12 (paper 43.0 ± 6.8), within tolerance. The comparison with the power law is not: the
rational model is favored by 4.09 ± 0.52, where the paper has the power law favored by 2.0 ± 1.7. This opposite sign holds
in 55 of 67 subjects and does not come from a few: without the ten that favor the rational model most, the mean is -2.87.

The outcome depends on the likelihood floor. With the deposited code's floor the first value is 54.20, also outside, and the
claim would be not reproduced. Both readings had been run before the main one was chosen. The reasons for it are the
Methods' formula, which has no floor, and the paper's cross-validation value for equal precision, which is matched only
without it.''')
res('c061','''
**Result: reproduced, resting on an assumption.** With the Methods' likelihood, variable precision is favored by
108.50 ± 9.36 (rational, paper 110 ± 10), 107.02 (power law) and 137.70 (fixed resource) points, and in all 67 subjects.

The outcome depends on the likelihood floor. With the deposited code's floor of 0.001 the values are 93.28, 92.00 and 131.31,
and the claim would be partially reproduced. The equal-precision models give very low likelihoods to large errors, so the
floor matters for them. Both readings had been run before the main one was chosen.''')
rep('c074','-0.74 ± 0.45. A cost','-0.78 ± 0.45. A cost')
rep('c074','the deposited code does not hold it,','the deposited code does not hold it (see the file list and code in the data check),')
res('c077','''
**Result: reproduced, on the lenient reading (b) for three of the four data sets.** The fitted means follow the data in all
four, with r of at least 0.992 for variance and 0.980 for either kurtosis. As in E1 to E6, this shows that the trends are
followed, which models that fit worse can also do. Reading (a), overlap at every set size, fails in the three data sets of
Anderson and colleagues, where variance overlaps at 4 or 5 of 6 set sizes. It holds in the Rademaker et al. data, which have
two set sizes, where a correlation can only be 1 or -1.''')
res('c085','''
**Result: reproduced.** Mean total resource rises and falls over set size in four experiments in the rational fits (E3 to
E6) and in all six in the non-parametric estimates. Some of the turns are small: the rational curve rises by only 0.5 before
its peak in E4 and falls by only 0.3 after it in E6.''')
rep('c092','**Result (n-peak): reproduced.**','**Result: reproduced (n-peak).**')
rep('c093','**Result (p-peak-predicted): reproduced.**','**Result: reproduced (p-peak-predicted).**')
res('c100','''
**Result: reproduced, on the lenient reading (b).** The fitted means follow the data, with r = 0.951 for circular variance
and 0.930 for kurtosis. Reading (a), overlap at every probability, fails: the s.e.m. ranges overlap at five of six for each.
The exception for variance is p = 1/4, where the data have 0.19 and the model 0.33.''')
s=C['c104']['source']
for a,b in (('| fig3b-model-accounts-for-set-size | reproduced |','| fig3b-model-accounts-for-set-size | reproduced (lenient reading only) |'),
 ('| fig2s1-excluded-data-sets | reproduced |','| fig2s1-excluded-data-sets | reproduced (lenient reading only) |'),
 ('| fig4a-e7-model-fit | reproduced |','| fig4a-e7-model-fit | reproduced (lenient reading only) |'),
 ('| fig6-binary-feedback | not reproduced |','| fig6-binary-feedback | not reproduced (holds with the code\'s lambda) |')):
    assert s.count(a)==1; s=s.replace(a,b)
a='Bayes factors are computed by numerical integration, not in JASP.'; assert a in s.replace('\n',' ')
i=s.index('**What was found'); s=s[:i]+'''**What to keep in mind.** The two equal-precision outcomes depend on leaving out the floor: with it they would be not
reproduced and partially reproduced. The three claims that the model "accounts well" for a statistic hold under a positive
correlation of the means, which worse-fitting models also meet, and not under overlap of the s.e.m. ranges at every point.
Figure 6 fails at the legend's lambda and holds at the value in the script that draws it.

'''+s[i:]
C['c104']['source']=s
nbformat.write(nb,P)
import re
for f in ('entries/berg-2018/README.md',):
    t=open(f).read()
    for a,b in (('| fig3b-model-accounts-for-set-size | Reproduced |','| fig3b-model-accounts-for-set-size | Reproduced (lenient reading only) |'),
     ('| fig2s1-excluded-data-sets | Reproduced |','| fig2s1-excluded-data-sets | Reproduced (lenient reading only) |'),
     ('| fig4a-e7-model-fit | Reproduced |','| fig4a-e7-model-fit | Reproduced (lenient reading only) |'),
     ('| fig6-binary-feedback | Not reproduced |',"| fig6-binary-feedback | Not reproduced (holds with the code's lambda) |")):
        assert t.count(a)==1; t=t.replace(a,b)
    a='A failure to reproduce here may'
    t=t.replace(a,'''The equal-precision outcomes rest on an assumption: the likelihood of a trial has no floor, as in the paper's
Methods. With the floor of 0.001 in the deposited code they would be not reproduced and partially reproduced.
"Lenient reading only" means that fitted and observed means correlate positively, which worse-fitting models
also achieve, and that their s.e.m. ranges do not overlap at every point.

'''+a)
    open(f,'w').write(t)
E
python3 $TMPDIR/edit2.py && date -u && time python tools/entry.py all entries/berg-2018 2>&1 | tail -30; date -u
```

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml
t=open('attempts/berg-2018-01.yaml').read(); d=yaml.safe_load(t)
o=yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=105)
print(o==t, d.keys())
for w in range(90,120):
    if yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=w)==t: print('w',w)
import re
r=open('transcripts/berg-2018/verifier-1-report.md').read()
rows=re.findall(r'^\| ([a-z0-9-]+) \| ([^|]+) \| (.+?) \|$',r,re.M); print(len(rows), [(a,b) for a,b,_ in rows if a!='Claim'][:3])
print(set(o['claim'] for o in d['outcomes'])==set(a for a,_,_ in rows))
print('—' in r)
E
```

```
Fri Dec 25 19:53:39 UTC 2026
Installed kernelspec registry-berg-2018 in executed/berg-2018/.venv/share/jupyter/kernels/registry-berg-2018
0 error(s)
pass  reproduce_berg_2018.ipynb  (401 s)

real	6m58.379s
user	21m58.437s
sys	0m9.140s
Fri Dec 25 20:00:37 UTC 2026
```

```
False dict_keys(['schema_version', 'id', 'datasets', 'paper', 'date', 'entry', 'provenance', 'inputs', 'outcomes', 'findings'])
w 100
37 [('theory-resource-falls-with-set-size', 'reproduced'), ('fig2de-example-set-size-effect', 'reproduced'), ('fig2bc-e5-errors-widen', 'reproduced')]
True
False
```

**Agent**

Entry passes (401 s). Now I'll check every number in the conclusions against the new outputs before touching the record.

**Agent calls Bash**

```bash
cat > $TMPDIR/chk.py <<'E'
import json,re
nb=json.load(open('executed/berg-2018/reproduce_berg_2018.ipynb'))
out=''
def txt(c): return ''.join(''.join(o.get('text') or o.get('data',{}).get('text/plain','')) for o in c.get('outputs',[]))
allout='\n'.join(txt(c) for c in nb['cells'])
nums=[float(x) for x in re.findall(r'-?\d+\.?\d*(?:e[+-]?\d+)?',allout)]
for c in nb['cells']:
    s=''.join(c['source'])
    if c['cell_type']=='markdown' and s.startswith('**Result'):
        for x in re.findall(r'-?\d+\.\d+(?:e[+-]?\d+)?',s):
            v=float(x); d=len(x.split('.')[1].split('e')[0])
            if not any(abs(abs(v)-abs(n))<=0.5001*10**-d or (n and abs(abs(v)/abs(n)-1)<1e-3) for n in nums): print(c['id'],x)
for i in ('c009','c054','c057','c072','c073'):
    print('##',i); print(txt(next(c for c in nb['cells'] if c['id']==i)))
errs=[c['id'] for c in nb['cells'] for o in c.get('outputs',[]) if o['output_type']=='error' or o.get('name')=='stderr']; print('err/stderr',errs)
E
python3 $TMPDIR/chk.py; cat executed/berg-2018/result.json; grep -n "def .*stamp\|def .*fingerprint\|def .*hash" -A22 tools/entry.py | head -70
```

```
## c009
main: 821 fits, 55 s since the start
floor: 821 fits, 89 s since the start
fine integral: 370 fits, 121 s since the start

Log likelihood gap between the two best starts, median and largest over 67 subjects:
{'rational': (0.0061, 0.029), 'power law': (0.0001, 0.001), 'fixed resource': (0.0001, 0.0), 'EP rational': (0.0008, 0.01), 'EP power law': (0.0001, 0.001), 'EP fixed resource': (0.0001, 0.0), 'cost |e|': (0.0043, 0.048), 'cost e^2': (0.0058, 0.078), 'cost -cos': (0.005, 0.076), 'cost saturating': (0.0228, 1.375)}
Tabulated against directly evaluated log likelihood, largest difference: 0.0008
Log likelihood, non-parametric minus rational, main: smallest of 74 subjects 0.0097, median 4.83, largest 20.61
Log likelihood, non-parametric minus rational, floor: smallest of 74 subjects 0.0097, median 4.77, largest 20.61

## c054
           AIC difference      paper             main            floor             fine  median subjects > 0   E1   E2  E3   E4  E5   E6
fixed resource - rational 13.9 ± 1.4 16.85 ± 2.04 OUT 16.17 ± 1.96 OUT 16.74 ± 2.03 OUT   10.73        61/67 22.1 10.2 1.6 42.3 8.1 26.0
main: Methods likelihood, 50-bin cost; floor: trial likelihood >= 0.001 (code); fine: finely integrated cost
AIC difference of each subject, fixed resource - rational:
  E1 [21.2, 24.4, 17.9, 24.0, 14.5, 10.7, 11.9, 16.7, 44.5, 42.6, 15.5, 54.5, 18.8, 6.4, 8.3]
  E2 [9.3, 9.6, 8.1, 9.1, 11.3, 5.4, 20.8, 7.7]
  E3 [1.6, -0.3, 1.6, 6.7, 3.0, 2.7, -1.5, -3.6, -2.3, 6.4, -1.2, 5.6]
  E4 [16.2, 30.3, 46.9, 44.8, 66.6, 48.9]
[... 89 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/rec.py <<'E'
import yaml,re
P='attempts/berg-2018-01.yaml'
d=yaml.safe_load(open(P)); O={o['claim']:o for o in d['outcomes']}
assert 'verifications' not in d
def rep(c,a,b):
    n=O[c]['notes']; assert n.count(a)==1,(c,a,n.count(a)); O[c]['notes']=n.replace(a,b)
def add(c,s): O[c]['notes']=O[c]['notes'].rstrip()+' '+s
for o in d['outcomes']:
    o['deviations']=[x.replace('stand-in saturating cost (up to 4.0)','stand-in saturating cost (up to 1.4)') for x in o.get('deviations',[])] or None
    if o['deviations'] is None: del o['deviations']
add('fig3b-model-accounts-for-set-size','So the outcome rests on the lenient reading; reading (a) alone would give less than partially reproduced, as only two experiments meet it. Reading (b) is also met by the fixed-resource and the equal-precision models (smallest r 0.936 to 0.968 for variance, 0.889 to 0.920 for the mean of cos(2 error)), so it does not tell the models apart. The rational model overlaps at 28 of 36 set sizes for each statistic, the fixed-resource model at 22 and 18.')
add('table2-parameters-e1-e7','Without the subject at the bound lambda is 0.0311 in E7, within tolerance, and 0.0986 in E1, still outside. The difference in E2 is unexplained.')
rep('aic-fixed-resource','The cause of the larger value was not found.','No single subject drives it: the three largest values must be left out before the mean is within tolerance (14.84). The cause of the larger value was not found.')
add('aic-equal-precision-variants','The opposite sign holds in 55 of 67 subjects, and without the ten that favor the rational model most the mean is -2.87.')
rep('aic-sims-cost','-0.74 ± 0.45','-0.78 ± 0.45')
rep('aic-sims-cost','the deposited code covers the main model only','none of the five Matlab files in the deposit names Sims or holds the function')
add('fig2s1-excluded-data-sets','The outcome therefore rests on the lenient reading for three of the four, a reading that worse-fitting models also met in E1 to E6.')
add('fig4a-e7-model-fit','Reading (a) is not met for variance, so the outcome rests on the lenient reading (b).')
rep('fig3d-model-total-resource-non-monotonic','In E6 the rational curve falls','Some turns are small. In E4 the rational curve rises only from 20.2 to 20.7 before its peak, and in E6 it falls')
rep('fig6-binary-feedback','so there is no U shape.','so there is no U shape. No threshold gets any resource once lambda exceeds 0.0168.')
rep('fig6-binary-feedback','so the claim would be reproduced.','so the claim would be reproduced. The script types in the figure\'s two black circles as 1.025 and 0.96, near these values, which supports a misprint in the legend.')
F=d['findings']
f=next(x for x in F if x['statement'].startswith('The legend of Figure 6')); f['statement']+=' The script types in the two points of the figure as 1.025 and 0.96, and the model gives 1.015 and 0.949 at 0.0082, so the legend is the likely misprint.'
f=next(x for x in F if 'were the equal-precision models fitted' in x['statement'])
f['statement']="Question for the paper's authors: were the equal-precision models fitted with the floor of 0.001 on the trial likelihood? Without it this attempt matches the paper's AIC advantage of variable precision (108.50) and its cross-validation value (55.84), and with it neither (93.28 and 47.86). The paper's small advantage of the equal-precision power law over the rational model (2.0) is matched under neither."

r=open('transcripts/berg-2018/verifier-1-report.md').read()
rows=[x for x in re.findall(r'^\| ([a-z0-9-]+) \| ([^|]+) \| (.+?) \|$',r,re.M)]
floor=' (Problem 1) The outcomes of both equal-precision claims depend on dropping the 0.001 floor that the deposited code applies. Both readings were run before the main one was chosen, so the choice could have been informed by the outcome. I find it reasonable. Both claims should still carry the caveat.'
lenient=' (Problem 3) Three "reproduced" outcomes rest on a positive correlation of means, which almost any model with a monotonic set-size effect would pass. The conclusions should say that reading (a) fails.'
extra={
'aic-equal-precision-variants':floor+' (C) Per-subject AIC differences would show whether a few subjects drive the miss.',
'aic-variable-precision-needed':floor,
'fig3b-model-accounts-for-set-size':lenient+' Cell 32 shows visible misfit, for example E1 variance overlapping at only 1 of 4 set sizes.',
'fig2s1-excluded-data-sets':lenient,'fig4a-e7-model-fit':lenient,
'fig6-binary-feedback':' (Problem 2) The failure probably reflects a misprint in the legend, not a failed model. My independent calculation finds that no threshold justifies any resource once lambda exceeds about 0.017, so the result at 0.08 is not a numerical artefact. "Not reproduced" should be reported together with the variant.',
'table2-parameters-e1-e7':' (Problem 4) S12 of E1 and S6 of E7 sit at the upper bound of 1 and dominate those means. Dropping S6 brings lambda E7 to about 0.031, inside tolerance; dropping S12 leaves lambda E1 at about 0.098, still outside. (Problem 5) Fixing beta at 0.0133 in E2 costs 0.1 to 8.6 log-likelihood units per subject, so the paper\'s mean is clearly worse for at least one subject. This is unexplained.',
'aic-sims-cost':' (Problem 6) The two best starts differ by up to 4.0 log units. One subject loses 2.10 AIC where the nested limit allows at most 2, so some fits are slightly unconverged. (C) A full file listing of the zip would confirm that no Sims cost is there.',
'aic-fixed-resource':' (C) Per-subject AIC differences would show whether a few subjects drive them.',
'aic-nonparametric':' (C) Whether the non-parametric fit is always at least as good as the rational fit is not printed. The smallest per-subject likelihood difference would settle it.',
'n-peak':" (Problem 8) The author's results for n-peak and p-peak-predicted were not removed. I judged these from cells 67 and 68, but was not fully blind to them.",
'p-peak-predicted':" (Problem 8) The author's results for n-peak and p-peak-predicted were not removed. I judged these from cells 67 and 68, but was not fully blind to them.",
'fig5d-change-detection-set-size':' (Problem 9) The optimum at N = 7 varies between 4 and 5 items across seeds. The outcome holds for every seed.'}
floorR='The conclusion now says that the outcome depends on the floor, what it would be with the floor, that both readings had been run before one was chosen, and why. The summary and README carry the same caveat. Outcome unchanged, still marked as assumed.'
lenR='The conclusion, summary table and README now say that the outcome holds on the lenient reading (b) only and that reading (a) fails. '
emr='No change. blocked_by stays `other`, as the claims file marks the claim `elsewhere` and the entry check refuses data_missing for such claims. The notes give the reason, that the data are not public.'
resp={
'aic-equal-precision-variants':floorR+' Per-subject differences are printed; the opposite sign holds in 55 of 67 subjects and does not come from a few.',
'aic-variable-precision-needed':floorR,
'fig3b-model-accounts-for-set-size':lenR+'The notebook now runs the same test on four other models. The fixed-resource and equal-precision models also meet reading (b), which confirms the point. Outcome unchanged.',
'fig2s1-excluded-data-sets':lenR+'The Rademaker et al. data meet both. Outcome unchanged.',
'fig4a-e7-model-fit':lenR+'Outcome unchanged.',
'fig6-binary-feedback':'The notebook now prints the largest lambda that gives any threshold a resource (0.0168) and the two points that create_fig_6.m types into the figure, 1.025 and 0.96, close to the 1.015 and 0.949 found at 0.0082. The conclusion, summary and README report the variant beside the outcome. Outcome unchanged.',
'table2-parameters-e1-e7':'The means without the subject at the bound are now printed (0.0311 in E7, 0.0986 in E1). The conclusion says that the difference in E2 is unexplained and that the paper\'s mean beta is clearly worse for one subject. Outcome unchanged.',
'aic-sims-cost':'The stand-in is now fitted from eight grid starts and one at the power-cost limit, with s free to reach that limit. The largest loss of any subject is 2.00, and the mean is -0.78 in place of -0.74. The two best starts still differ by up to 1.4, and the best is kept. The file list and a search of the Matlab files are printed; no Sims cost is there. Still blocked.',
'aic-fixed-resource':'Per-subject differences are printed. The three largest must be left out before the mean is within tolerance, so no single subject drives the miss, and its cause is still not known. Outcome unchanged.',
'aic-nonparametric':'The check is printed. The non-parametric log likelihood is higher in all 74 subjects, by at least 0.0097. No change of outcome.',
'n-peak':'The conclusion cell now has the form that the handover removes. No change of outcome.',
'p-peak-predicted':'The conclusion cell now has the form that the handover removes. No change of outcome.',
'fig5d-change-detection-set-size':'The conclusion now gives the result at N = 7 under each seed count (5 under four seeds, 4 under one). No change of outcome.',
'fig3d-total-resource-non-monotonic':'No change; the conclusion and the notes already state that the first Bayes factor is about 1400 times smaller than the paper\'s.',
'fig3d-model-total-resource-non-monotonic':'The conclusion and the notes now give both small turns. No change of outcome.',
'table3-cross-validation':'Re-run with the better fitted stand-in, which is not one of the seven tested comparisons; their values are unchanged. Still blocked.',
'table2-parameters-e8-e9':emr,'fig4a-e8-e9-precision-and-fit':emr,'fig4c-example-guessing-subject':emr}
res=[]
for c,o,why in rows:
    m=re.match(r'\w+',o).group(0); assert m==O[c]['outcome'],(c,o)
    why=why.replace('−','-').strip()
    if o!=m and 'blocked' in o: why='('+re.search(r'\((.+)\)',o).group(1)+') '+why
    elif ',' in o: why='('+o.split(',',1)[1].strip()+') '+why
    res.append(dict(claim=c,agrees=True,outcome=m,reason=why+extra.get(c,''),response=resp.get(c,'No change.')))
d['verifications']=[dict(date='2026-12-25',kind='agent',
 by='Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
 reviewed="Round 1. The executed notebook with the conclusion cells and the summary removed (two conclusions were left in), the helper module and the claims file, with the paper's full text. The verifier ran resource_rational.py on synthetic inputs, checked the file list of the Dryad deposit, and searched OSF titles and DataCite for the Emrich et al. (2017) data. It did not download the data or re-run the notebook. Its report is transcripts/berg-2018/verifier-1-report.md, and the cell numbers in its reasons are those of the notebook it was given. It found no misreading in the claims file that changes an outcome. Points of the report not tied to a claim and what was done: the \"fine\" column copied the main fits for the saturating cost (problem 7), which is now left out of that column; the header hinted at outcomes of the equal-precision claims (problem 8), and was reworded; the deposited functions discretize_gamma, cost_function, LLH_function and get_initpars and the file list of the zip are now printed (section C). The figures of the paper could not be compared, as no PDF was supplied.",
 results=res)]
t=yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=100)
assert '\u2014' not in t and not re.search(r'\brather\b',t)
open(P,'w').write(t); print(len(res))
E
python3 $TMPDIR/rec.py
sed -i 's/runtime_minutes: 6/runtime_minutes: 7/' entries/berg-2018/entry.yaml; sed -i 's/about six minutes/about seven minutes/' entries/berg-2018/README.md
grep -rnw "rather" entries/berg-2018/*.md entries/berg-2018/*.py entries/berg-2018/*.ipynb; grep -c "—" entries/berg-2018/reproduce_berg_2018.ipynb
python tools/entry.py check entries/berg-2018 && python tools/entry.py all entries/berg-2018 2>&1 | tail -4; date -u
```

**Agent calls Bash**

```bash
git diff attempts/berg-2018-01.yaml | grep '^[-+]' | head -170; git status --short --ignored | grep berg
```

```
37
0
0 error(s)
Installed kernelspec registry-berg-2018 in executed/berg-2018/.venv/share/jupyter/kernels/registry-berg-2018
0 error(s)
pass  reproduce_berg_2018.ipynb  (399 s)
Fri Dec 25 20:08:41 UTC 2026
[This command modified 2 files you've previously read: attempts/berg-2018-01.yaml, entries/berg-2018/README.md. Call Read before editing.]
```

```
--- a/attempts/berg-2018-01.yaml
+++ b/attempts/berg-2018-01.yaml
-    stand-in saturating cost (up to 4.0).
+    stand-in saturating cost (up to 1.4).
-    The floor and the fine integral change no verdict.
+    The floor and the fine integral change no verdict. So the outcome rests on the lenient reading; reading
+    (a) alone would give less than partially reproduced, as only two experiments meet it. Reading (b)
+    is also met by the fixed-resource and the equal-precision models (smallest r 0.936 to 0.968 for variance,
+    0.889 to 0.920 for the mean of cos(2 error)), so it does not tell the models apart. The rational model
+    overlaps at 28 of 36 set sizes for each statistic, the fixed-resource model at 22 and 18.
-    stand-in saturating cost (up to 4.0).
+    stand-in saturating cost (up to 1.4).
-    stand-in saturating cost (up to 4.0).
+    stand-in saturating cost (up to 1.4).
+    Without the subject at the bound lambda is 0.0311 in E7, within tolerance, and 0.0986 in E1, still
+    outside. The difference in E2 is unexplained.
-    stand-in saturating cost (up to 4.0).
+    stand-in saturating cost (up to 1.4).
-    stand-in saturating cost (up to 4.0).
+    stand-in saturating cost (up to 1.4).
[... 156 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/chk.py | grep -v "^ \|^$" | head -12; python3 - <<'E'
import json
nb=json.load(open('executed/berg-2018/reproduce_berg_2018.ipynb'))
for c in nb['cells']:
    if c['id'] in('c032','c047','c072'):
        t=''.join(''.join(o.get('text','')) for o in c['outputs']); print('\n'.join(l for l in t.splitlines() if 'largest lambda' in l or 'at the bound' in l or 'EP rational' in l or 'cost sat' in l))
E
python tools/entry.py check entries/berg-2018; git diff --stat
```

```
## c009
main: 821 fits, 54 s since the start
floor: 821 fits, 88 s since the start
fine integral: 370 fits, 121 s since the start
Log likelihood gap between the two best starts, median and largest over 67 subjects:
{'rational': (0.0061, 0.029), 'power law': (0.0001, 0.001), 'fixed resource': (0.0001, 0.0), 'EP rational': (0.0008, 0.01), 'EP power law': (0.0001, 0.001), 'EP fixed resource': (0.0001, 0.0), 'cost |e|': (0.0043, 0.048), 'cost e^2': (0.0058, 0.078), 'cost -cos': (0.005, 0.076), 'cost saturating': (0.0228, 1.375)}
Tabulated against directly evaluated log likelihood, largest difference: 0.0008
Log likelihood, non-parametric minus rational, main: smallest of 74 subjects 0.0097, median 4.83, largest 20.61
Log likelihood, non-parametric minus rational, floor: smallest of 74 subjects 0.0097, median 4.77, largest 20.61
## c054
fixed resource - rational 13.9 ± 1.4 16.85 ± 2.04 OUT 16.17 ± 1.96 OUT 16.74 ± 2.03 OUT   10.73        61/67 22.1 10.2 1.6 42.3 8.1 26.0
main: Methods likelihood, 50-bin cost; floor: trial likelihood >= 0.001 (code); fine: finely integrated cost
largest lambda that gives any threshold a resource above 0: 0.0168, at threshold 0.99
lambda E1 without the subject at the bound: 0.09857 ± 0.058; paper 0.048 ± 0.012; within: False
lambda E7 without the subject at the bound: 0.03114 ± 0.018; paper 0.095 ± 0.066; within: True
    EP rational          56 ± 4.7 55.84 ± 4.75 in      11.17 47.86 ± 4.06 OUT        9.57           -108.50 ± 9.36
cost saturating 4.7 ± 0.74 (Sims)    -1.17 ± 0.24      -0.23     -1.15 ± 0.25       -0.23              0.78 ± 0.45
0 error(s)
 attempts/berg-2018-01.yaml                  | 379 +++++++++++++++++++++++++---
 entries/berg-2018/README.md                 |  15 +-
[... 4 more lines not kept]
```

**Agent**

Round 1 of the revision is done. The entry re-runs cleanly in about 7 minutes, the check gives 0 errors, and the conclusions match the new outputs. Nothing is committed.

## Outcomes
No outcome changed, and the verifier agreed with all 37: 20 reproduced, 5 partially reproduced, 1 not reproduced and 11 blocked. For the three claims that need only E8 or E9, the verifier gave the block reason as `data_missing`. I kept `other`, because the entry check refuses `data_missing` when the claims file marks a claim `elsewhere`. The responses in the record say so.

## Corrected
- **Equal-precision claims:** the conclusions, summary and README now say that both outcomes depend on leaving out the code's 0.001 likelihood floor. They also give the outcome with the floor, and the notebook says that both readings were run before one was chosen.
- **"Accounts well" claims (Figure 3B, Figure 2 supplement, Figure 4A for E7):** these are now marked as holding on the lenient reading only. A new comparison shows that worse-fitting models also pass that reading in E1 to E6.
- **Saturating stand-in for the Sims cost:** it is now fitted from better starting points and respects its nested limit of 2 AIC points. Its mean AIC difference moved from -0.74 to -0.78, and the claim stays blocked.
- **Smaller fixes:**
  - The helper's description had the main likelihood reading backwards.
  - The finely integrated column no longer copies the stand-in's main fits.
  - The two peak conclusions are now removed at handover.
  - The finding on the likelihood floor no longer overstates the match.

## Added
- **Deposit:** the zip's file list and the four code functions the verifier asked for. None of the Matlab files names Sims.
- **AIC misses:** differences for each subject show that neither miss comes from a few subjects. For the fixed-resource model, the three largest values must be left out before the mean is within tolerance.
- **Nesting check:** the non-parametric fit is better than the rational fit in all 74 subjects.
- **Table 2:** without the subject at the upper bound, lambda in E7 comes within tolerance, while E1 stays outside.
- **Figure 6:** no threshold gets any resource once lambda exceeds 0.0168. The script types the figure's two points in as 1.025 and 0.96, close to the 1.015 and 0.949 found with its lambda of 0.0082. This supports a misprint of 0.08 in the legend.

## Not done
- The E2 parameter mismatch, the larger fixed-resource difference and the opposite sign against the equal-precision power law are still unexplained.
- I could not compare the figures with the published panels, as no PDF was supplied.
- I added no question for a reader, because the verifier found no misreading that changes an outcome.

## End of run

31 turns, 22 minutes, $2.50 at API prices, result: success.
