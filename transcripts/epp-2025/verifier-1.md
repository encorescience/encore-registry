# epp-2025 · verifier-1 · run 53231534606

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  find . -type f -size +0 | grep -v '^./.claude' | head -50 | xargs ls -la; cat *.y*ml claims* 2>/dev/null | head -400
```

```
-rw-r--r-- 1 runner runner    91121 Jan  2 02:05 ./epp-2025.yaml
-rw-r--r-- 1 runner runner    54292 Jan  2 02:05 ./epp.py
-rw-r--r-- 1 runner runner 20774816 Jan  2 02:19 ./paper/10.1038-s41593-025-02132-9.supp-41593_2025_2132_MOESM1_ESM.pdf
-rw-r--r-- 1 runner runner   105698 Jan  2 02:19 ./paper/10.1038-s41593-025-02132-9.txt
-rw-r--r-- 1 runner runner  4757027 Jan  2 02:05 ./reproduce_epp_2025.ipynb
-rw-r--r-- 1 runner runner   235594 Jan  2 02:05 ./reproduce_epp_2025_control_study.ipynb
# Claims for Epp et al. (2025), BOLD signal changes can oppose oxygen metabolism across the
# human cortex, Nature Neuroscience, on OpenNeuro ds004873.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2027-01-01, protocol as stated in docs/protocol.md (pilot-21).
#
# TEXT READ. The version of record, open access, full text as served by PubMed Central
# (PMC13156032, JATS, stored 2026-12-28), with its Results, legends, Discussion and Methods, and
# the Supplementary Information PDF (15 pages: supplementary methods, Table S1, Figures S1 to
# S8). The writer did not view the figures. The checker
# viewed those of the supplement (S1 to S4 and S6 to S8); the main figures were not at hand, and
# what is said of them comes from the text, the legends and the code. The Reporting Summary was not supplied and no claim rests on it.
# The supplement's own methods paragraphs are headed "Fig. S2" and "Fig. S8" but describe
# Figures S3 and S7.
[... 386 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 401,800p epp-2025.yaml
```

```
partially reproduced when the near-zero result against CTRL holds and values against REST or of
    BOLD are outside tolerance.
- id: figs2c-calc-rest-positive
  statement: Against REST (30 subjects), native CALC-positive masks show significant rises of CBF
    (10.0%) and CMRO2 (6.4%), with BOLD at 1.01%. Changes of BOLD, T2*, CBF and CMRO2 are larger than against
    CTRL in positive and negative masks.
  source: Results, Control analyses, paragraph 1; Fig. S2c; Table S1, row CALC-pos vs REST
  quote: CALC-positive and CALC-negative masks showed higher overall ∆BOLD, ∆T2*, ∆CBF and ∆CMRO2
    compared to CTRL
  statistics:
  - about: CBF, CALC against REST
    test: paired two-sided t-test, df = 29
    p: 0.001
    p_relation: "<"
    n: 30 subjects
  - about: CMRO2, CALC against REST
    test: paired two-sided t-test, df = 29
    p: 0.001
    p_relation: "<"
    n: 30 subjects
[... 380 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 801,1400p epp-2025.yaml
```

```
<persisted-output>
Output too large (30.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/dd3f80ec-31f1-4017-88df-b3b57cb42e98/tool-results/bsxegb0vo.txt

Preview (first 2KB):
  depends_on:
  - fig3c-discordant-shares-calc
  criterion: >-
    The paper shows slices and reports no measure or test. Described by the discordant share among
    significant voxels in each of the seven Yeo networks, as the paper uses those networks for its
    other localisation. Reproduced when discordant voxels occur in every network that holds
    significant voxels and in both hemispheres. The network shares are to be shown, as the legend's
    stronger wording, "neither spatial nor amplitude preference", would need them to be alike, and
    the paper gives no limit for that.
- id: figs4-discordant-shares-other-contrasts
  statement: Discordant voxels make up 36% of positive and 52% of negative BOLD voxels for CALC
    against REST, and 12% and 54% for MEM against CTRL.
  source: Results, High prevalence of discordant voxels among positive and negative BOLD responses,
    paragraph 3; Fig. S4a,b
  quote: amounting to 36%/52% of significant positive/negative ∆BOLD voxels in CALC versus REST and
    12%/54% in MEM versus CTRL
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 1,420p epp.py
```

**Agent calls Bash**

```bash
cd  sed -n 421,1100p epp.py
```

```
<persisted-output>
Output too large (31.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/dd3f80ec-31f1-4017-88df-b3b57cb42e98/tool-results/bx85h36s9.txt

Preview (first 2KB):
def smooth_mask(vol, sig, mask):
    return ndimage.gaussian_filter(np.nan_to_num(vol), sig, truncate=3)[mask]


def contrasts_for(names, extra):
    c = {}
    def v(**k):
        w = np.zeros(len(names) + extra)
        for a, b in k.items():
            w[names.index(a)] = b
        return w
    c["calccontrol"] = v(calc=1)          # CTRL blocks are not modelled: the implicit baseline
    if "mem" in names:
        c["memcontrol"] = v(mem=1)
        c["calcrest"] = v(calc=1, rest=-1)
    return c
[... 43 more lines not kept]
```

```
"""Loading and measures for Epp et al. (2025) on OpenNeuro ds004873, snapshot 2.0.7.

Everything is read into memory from the pinned S3 object versions that OpenNeuro's API lists
for the snapshot. Nothing is written to disk.

Where the parameters come from
------------------------------
Letters A to I are the shared methods in the opening comment of claims/epp-2025.yaml. "code" is
https://github.com/NeuroenergeticsLab/two_modes_of_hemodynamics at commit 1b22c2c, which the
paper links.

- Volumes of each condition: 20 volumes per block after the first 5 or 6 (Methods, PLS analysis;
  the index lists are those of the preprocessing notebook, cells 15 and 19).
- CBF / 0.75, CMRO2 and OEF formulas, R2' from BOLD (equation 4): methods D and E, preprocessing
  notebook cell 23.
- T2 space to MNI: FLIRT matrix (T2 to T1w, trilinear onto the 1 mm T1w grid), then the fMRIPrep
  transform (linear), as in preprocessing notebook cell 27. `Warp` repeats these two steps at the
  voxels of the group mask only.
- Mean-centred PLS: the arithmetic of the pyls package (github.com/rmarkello/pyls) for one group and
  two conditions, where it reduces to the mean paired difference (see `PLS`).
[... 398 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/d.py <<'E'
import json,sys
for f in ['reproduce_epp_2025.ipynb','reproduce_epp_2025_control_study.ipynb']:
    nb=json.load(open(f)); out=open(f'{sys.argv[1]}/{f[:-6]}.txt','w')
    for i,c in enumerate(nb['cells']):
        out.write(f"\n=== [{i}] {c['cell_type']}\n"+''.join(c['source'])+'\n')
        for o in c.get('outputs',[]):
            t=o.get('text') or o.get('data',{}).get('text/plain') or o.get('traceback') or ''
            out.write('--- out '+o['output_type']+' '+','.join(o.get('data',{}).keys())+'\n'+''.join(t)+'\n')
E
python3 $TMPDIR/d.py $TMPDIR; wc $TMPDIR/*.txt; head -c 45000 $TMPDIR/reproduce_epp_2025.txt
```

```
<persisted-output>
Output too large (44.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/dd3f80ec-31f1-4017-88df-b3b57cb42e98/tool-results/bxhjmpfbj.txt

Preview (first 2KB):
  5279  39529 335494 /tmp/claude-1001/reproduce_epp_2025.txt
   208   1591  13971 /tmp/claude-1001/reproduce_epp_2025_control_study.txt
  5487  41120 349465 total

=== [0] markdown
# Reproducing Epp et al. (2025) from OpenNeuro ds004873

**Paper.** Epp SM, Castrillón G, Yuan B, Andrews-Hanna J, Preibisch C, Riedl V (2025). BOLD signal changes can oppose oxygen
metabolism across the human cortex. *Nature Neuroscience*.
[doi:10.1038/s41593-025-02132-9](https://doi.org/10.1038/s41593-025-02132-9).

**Dataset.** [OpenNeuro ds004873](https://openneuro.org/datasets/ds004873/versions/2.0.7), snapshot 2.0.7
(doi:10.18112/openneuro.ds004873.v2.0.7). The paper names the dataset without a version. 2.0.7 is the latest snapshot and the only
one made after the paper was published, and its title is the paper's. Every file is read into memory at the object version that the
snapshot lists; nothing is written to disk.

[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cd  echo $TMPDIR; sed -n 801,1400p epp-2025.yaml > $TMPDIR/c3.txt; head -c 29500 $TMPDIR/c3.txt | tail -c +2000
```

```
/tmp/claude-1001
hat approximately 40% of brain voxels with significant ∆BOLD exhibited opposing
    changes in oxygen metabolism
  depends_on:
  - fig3c-discordant-shares-calc
  - figs4-discordant-shares-other-contrasts
  expected:
  - quantity: discordant share of significant BOLD voxels
    value: 40
    tolerance: 4
    unit: percent
  criterion: >-
    The paper does not say what forms the 40%. Readings, each from method H. (a) all positive and
    negative voxels of CALC against CTRL pooled, 40 subjects; (b) voxels of CALC against CTRL and
    MEM against CTRL together, as in Fig. 5a, where 22% discordant and 32% concordant of grey matter
    give 41%; (c) the mean over the three contrasts of each one's pooled share. Reproduced when one
    reading is within tolerance; say which.
- id: fig3d-concordant-n-ratios
  statement: Concordant voxels show a canonical response, with n-ratios of 2.0 for positive and 1.6
    for negative BOLD changes.
[... 504 more lines not kept]
```

**Agent calls Bash**

```bash
cd  tail -c +29501 $TMPDIR/c3.txt; sed -n 1401,2000p epp-2025.yaml
```

```
y 10%, in each model OEF must be above 61.2%, CBF above 25.2% and CBV above 0.9%.
    Reproduced when all hold under one reading of the voxels and outliers; partially reproduced when
    the order OEF, CBF, CBV holds in both models.
- id: fig5-discordant-lower-baseline-cmro2
  statement: Discordant voxels have a lower baseline CMRO2 than concordant voxels.
  source: Results, Baseline OEF predicts different hemodynamic response types, paragraph 1; also
    Discussion, paragraph 1
  quote: According to the CMRO2 model parameter, discordant voxels have a lower baseline metabolism
  depends_on:
  - fig5-baseline-regression-concordant
  - fig5-baseline-regression-discordant
  criterion: >-
    With mean-centred predictors the intercept of each model is the mean CMRO2 of its voxels (139.9
    and 128.1 in the paper, 8.4% lower). The paper reports no test of the difference. Reproduced
    when the discordant intercept is lower under every reading of
    fig5-baseline-regression-concordant; not reproduced when it is not lower under any.
- id: fig5b-baseline-differences
  statement: At baseline discordant voxels have lower CBF (-3.4%), lower OEF (-5.7%) and higher CBV
    (2.1%) than concordant voxels, across 40 subjects.
  source: Fig. 5b and legend; Results, Baseline OEF predicts different hemodynamic response types,
[... 328 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 480,800p epp.py
```

```
return out, med


# ---------------------------------------------------------------- rigid motion
class Realign:
    """Rigid head motion of a BOLD series against one reference volume: Gauss-Newton on 15,000
    voxels with strong gradients (inverse compositional, so the Jacobian is computed once). The
    dataset has no motion parameters, which the paper's first-level GLM includes."""

    def __init__(self, ref, zooms, sig=1.0, npts=15000):
        self.z, self.sig = np.asarray(zooms, float), sig
        r = ndimage.gaussian_filter(np.asarray(ref, np.float32), sig)
        g = np.stack(np.gradient(r), -1) / self.z
        self.brain = r > 0.4 * np.percentile(r, 95)
        m = ndimage.binary_dilation(self.brain)
        e = np.zeros_like(m)
        e[2:-2, 2:-2, 2:-2] = True
        idx = np.argwhere(m & e)
        w = np.linalg.norm(g[tuple(idx.T)], axis=1)
        idx = idx[np.argsort(-w)[:npts]]
[... 301 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 801,1100p epp.py
```

```
M["davis", round(al, 3)] = warp(np.nan_to_num(T["control", "cmro2"] * r * br,
                                                          posinf=0, neginf=0))
    for p in ["cbf", "R2prime", "oef", "cbv", "T2Smap"]:
        M["stored", p] = grid.load(qmri(sub, f"task-control_space-MNI152_{p}"))
        out["check"]["warp_" + p] = float(np.corrcoef(M["stored", p], M["control", p])[0, 1])
        del M["stored", p]

    # ---- native space summaries
    out["native"] = native(sub, T, B, Z, Y, br, gm & br, excl, conds)
    out["zcheck"], Zs = {}, {}
    for c in Z:
        z0 = nii(f"derivatives/sub-{sub}/func/sub-{sub}_1stlevel_{c}_space-T2.nii.gz")[0]
        a_, b_ = z0 > 2.5, Z[c] > 2.5
        Zs[c] = z0
        out["zcheck"][c] = (float(np.corrcoef(z0[br & (z0 > 0)], Z[c][br & (z0 > 0)])[0, 1]),
                            float(2 * (a_ & b_).sum() / max(1, a_.sum() + b_.sum())),
                            float(z0.min()), int(a_.sum()), int(b_.sum()))
    out["native"] += native(sub, T, B, Zs, Y, br, gm & br, excl, conds, signs=[(1, "storedpos")])
    for lab, thr in [("neg3.1", 3.1), ("neg4", 4.0)]:          # stricter negative masks
        out["native"] += native(sub, T, B, Z, Y, br, gm & br, excl, conds, signs=[(-1, lab)],
[... 280 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; f=reproduce_epp_2025.txt; python3 - <<'E'
import re,os
t=open(os.environ['TMPDIR']+'/reproduce_epp_2025.txt').read()
t='\n'.join(l[:1500] for l in t.split('\n'))
print(len(t))
open(os.environ['TMPDIR']+'/nb.txt','w').write(t)
E
head -c 29000 nb.txt
```

**Agent calls Bash**

```bash
cd $TMPDIR; head -c 58000 nb.txt|tail -c 29000
```

```
335390

=== [0] markdown
# Reproducing Epp et al. (2025) from OpenNeuro ds004873

**Paper.** Epp SM, Castrillón G, Yuan B, Andrews-Hanna J, Preibisch C, Riedl V (2025). BOLD signal changes can oppose oxygen
metabolism across the human cortex. *Nature Neuroscience*.
[doi:10.1038/s41593-025-02132-9](https://doi.org/10.1038/s41593-025-02132-9).

**Dataset.** [OpenNeuro ds004873](https://openneuro.org/datasets/ds004873/versions/2.0.7), snapshot 2.0.7
(doi:10.18112/openneuro.ds004873.v2.0.7). The paper names the dataset without a version. 2.0.7 is the latest snapshot and the only
one made after the paper was published, and its title is the paper's. Every file is read into memory at the object version that the
snapshot lists; nothing is written to disk.

**Text.** The claims were written from the version of record (open access, PubMed Central PMC13156032), its Supplementary
Information and the paper's code at [NeuroenergeticsLab/two_modes_of_hemodynamics](https://github.com/NeuroenergeticsLab/two_modes_of_hemodynamics),
commit 1b22c2c. "The code" below means that repository.

**Outside inputs.** The Glasser atlas of 360 regions in MNI space (github.com/brainspaces/glasser360, commit f6ebdcb), the VENAT vein
atlas (figshare, doi:10.6084/m9.figshare.7205960.v4), the PET decrease peaks of Shulman et al. (1997) as reprinted in Raichle et al. (2001,
[... 480 more lines not kept]
```

```
r076      calc               0.125            0.511           0.425            4.461
r077   control               0.566            0.467           0.458            4.530
r077      calc               0.571            0.464           0.456            4.524
r078   control               0.757            0.464           0.459            3.946
r078      calc               0.748            0.482           0.478            3.902
r079   control               0.680            0.494           0.478            4.351
r079      calc               0.695            0.476           0.453            4.395

Identical files that carry different subjects' names:
   ['sub-r075_task-calc_space-lowres_cbv.nii.gz', 'sub-r074_task-control_space-lowres_oef.nii.gz']
   ['sub-r074_task-calc_space-lowres_oef.nii.gz', 'sub-r073_task-calc_space-lowres_oef.nii.gz']

--- out display_data image/png,text/plain
<Figure size 1000x320 with 3 Axes>

=== [12] markdown
For sub-r074 in CTRL the OEF file is the CBV map of sub-r075 in CALC, with a median of 3.9 where the
OEF implied by the same subject's CMRO2 and CBF is 0.57. For sub-r073 in CALC the OEF file is that
of sub-r074, which correlates at 0.48 with the implied OEF, against 1.00 for sub-r074. The CMRO2
files, which the claims use, are not affected.
[... 513 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; head -c 87000 nb.txt|tail -c 29000
```

```
the positive amplitude.

Source: Results, Negative BOLD signal response does not indicate reduced oxygen metabolism, paragraph 1; Fig. 2b.

Expected values: median BOLD change, CALC-negative mask -0.26 ± 0.026 percent; negative BOLD amplitude over positive BOLD amplitude 70 ± 7 percent.

=== [37] code
t = pd.DataFrame([dict(baseline=r, seed=k, **canon(MASKS["CC", r, k], CC, -1),
                       amplitude_pct=-100 * canon(MASKS["CC", r, k], CC, -1)["bold"]
                       / canon(MASKS["CC", r, k], CC, 1)["bold"]) for r in READ for k in range(5)])
print(t.drop(columns=["n_medians", "n_voxels"]).round(3).to_string(index=False))
for r in READ:
    v = t[(t.baseline == r) & (t.seed == 0)].iloc[0]
    compare([("BOLD", v.bold, -0.26, 0.026), ("negative over positive, %", v.amplitude_pct, 70, 7),
             ("CBF near zero", v.cbf, 0, 1), ("CMRO2 near zero", v.cmro2, 0, 1)], f"\n{r} baseline")
print("Fig. S1a prints -0.83% for CBF and +0.43% for CMRO2 in this mask")
d = by_subject(MASKS["CC", "single", 0], CC, -1)
fig, ax = plt.subplots(1, 2, figsize=(9, 3.2))
k = MASKS["CC", "single", 0] == -1
for c_, v, col in [("CBF", CC.cbf[k], BLUE), ("CMRO2", CC.full[k], ORANGE)]:
[... 540 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; head -c 116000 nb.txt|tail -c 29000
```

**Agent calls Bash**

```bash
cd $TMPDIR; head -c 145000 nb.txt|tail -c 29000
```

**Agent calls Bash**

```bash
cd $TMPDIR; head -c 174000 nb.txt|tail -c 29000
```

```
median  abs_mean  pct_median  pct_mean       t       p
measure                                                                 
cbf       30     -0.9701    -1.455      -2.455    -2.699  -2.195 0.03635
cmro2     30     -0.2602    -1.389     -0.2906   -0.7204 -0.9032  0.3739
oef       30    0.003161  0.002067      0.8845    0.7962  0.7448  0.4624
T2Smap    30     -0.1886   -0.1544     -0.3461   -0.2646  -1.291   0.207
bold_roi  30         NaN       NaN     -0.5332    -0.555     NaN     NaN
bold_vox  30         NaN       NaN     -0.4942   -0.4914     NaN     NaN

calcrest, my GLM, z < -4; voxels per subject 487 to 8417, median 1989
           n  abs_median  abs_mean  pct_median  pct_mean      t       p
measure                                                                
cbf       30      -1.175    -1.756      -2.965    -3.259 -2.685 0.01187
cmro2     30     -0.2572    -1.744     -0.3002    -1.063 -1.141  0.2634
oef       30     0.00317   0.00217      0.8127    0.8699 0.7554  0.4561
T2Smap    30     -0.2467   -0.1937     -0.4355   -0.3309 -1.528  0.1372
bold_roi  30         NaN       NaN     -0.6566    -0.655    NaN     NaN
bold_vox  30         NaN       NaN     -0.5863   -0.5972    NaN     NaN

Table S1: BOLD -0.38%, CBF -2.6%, CMRO2 -0.9% (n.s.)
[... 440 more lines not kept]
```

```
REST", b_["CMRO2 %"], -0.59, 0.059),
             ("CBF vs CTRL, near zero", a_["CBF %"], 0, 1), ("CMRO2 vs CTRL, near zero", a_["CMRO2 %"], 0, 1)], "\n" + name)
print("Panel of Fig. S1, against CTRL: CBF -0.71%, CMRO2 -0.02%")
fig, ax = plt.subplots(2, 5, figsize=(11, 4.6))
for row, m, l in [(ax[0], GLMN["calccontrol", "one-sided, Bonferroni", 0], "GLM"), (ax[1], MASKS["CC", "single", 0], "PLS")]:
    slices(row, np.where(m == 0, np.nan, m), "RdBu_r", -1.5, 1.5)
fig.suptitle("Masks for CALC against CTRL: second-level GLM, FWE 0.05 (top), PLS (bottom); red positive, blue negative")
fig.tight_layout()
plt.show()
--- out stream 
Medians in the negative mask of the second-level GLM:
   contrast  n               FWE 0.05  seed  t limit  positive  negative  BOLD %  CBF %  CMRO2 %
calccontrol 39  one-sided, Bonferroni     0    5.671      7390      7292  -0.253 -1.381   -0.040
calccontrol 39  two-sided, Bonferroni     0    5.891      6784      6549  -0.259 -1.464   -0.091
calccontrol 39 one-sided, permutation     0    4.791      9863     10616  -0.231 -1.125    0.085
calccontrol 39 one-sided, permutation     1    4.742     10055     10817  -0.230 -1.109    0.080
calccontrol 39 one-sided, permutation     2    4.847      9693     10390  -0.232 -1.137    0.083
calccontrol 39 one-sided, permutation     3    4.750     10018     10787  -0.230 -1.113    0.079
calccontrol 39 one-sided, permutation     4    4.841      9701     10407  -0.232 -1.136    0.083
   calcrest 30  one-sided, Bonferroni     0    5.996     10654      3410  -0.379 -3.066   -2.704
[... 413 more lines not kept]
```

```
0000        1.59        1.74          1.54          1.24       1.34       0.78
    4     5.0     CBF %    9    7      -10.15    29.850000        1.69        1.74          1.70          1.24       1.34       0.78
    4     2.5       BSR    9    7      -10.93    31.070000        1.57        1.36          1.48          1.02       1.21       0.77
    4     2.5     CBF %    9    7      -10.93    31.070000        1.57        1.36          1.48          1.02       1.21       0.77

       quantity   measured  paper  tolerance verdict
   lowest, text -10.146700   -9.0       0.90     OUT
  highest, text  28.503901   27.0       2.70      in
 lowest, legend -10.146700  -10.5       1.05      in
highest, legend  28.503901   29.5       2.95      in

--- out display_data image/png,text/plain
<Figure size 600x300 with 1 Axes>

=== [74] markdown
### figs3b-negative-cbf-pattern-pet

> The spatial pattern of CBF decreases during CALC matches the one found with PET in an earlier
> study.

[... 466 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; head -c 203000 nb.txt|tail -c 29000
```

```
TRL 12 ± 1.2 percent; discordant share of negative voxels, MEM against CTRL 54 ± 5.4 percent.

=== [93] code
rows = []
for o in ["semi", "full"]:
    for r in READ:
        for k in range(5):
            a_, b_ = shares(MASKS["CR", r, k], CR, o), shares(MASKS["MC", r, k], MC, o)
            v = [a_[0], a_[1], b_[0], b_[1]]
            rows.append([o, r, k, *v, sum(within(x, e, 0.1 * e) == "in" for x, e in zip(v, (36, 52, 12, 54)))])
t = pd.DataFrame(rows, columns=["CMRO2", "baseline", "seed", "CALC-REST pos", "CALC-REST neg", "MEM pos", "MEM neg", "of 4 in tolerance"])
print("paper: 36, 52, 12, 54")
print(t.round(2).to_string(index=False))
fig, ax = plt.subplots(figsize=(6, 3))
i = np.arange(4)
ax.bar(i, t.iloc[0, 3:7].astype(float), color=[ORANGE, BLUE] * 2, label="here")
ax.errorbar(i + 0.15, [36, 52, 12, 54], [3.6, 5.2, 1.2, 5.4], fmt="kD", mfc="none", label="paper and tolerance")
ax.set_xticks(i, t.columns[3:7])
ax.set(ylabel="% discordant", ylim=(0, 75), title="Discordant shares in the other contrasts")
ax.legend()
[... 469 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; head -c 232000 nb.txt|tail -c 29000
```

```
1


RP, RP60 = Rep(), Rep(60)
RM = {}
for r, x in [("single", 100 * (rb1 - rb0) / lev), ("voxelwise", np.where(lowr, 0, rbp))]:
    for k in range(5):
        P = epp.PLS(x, np.random.default_rng(seed("figs6-replication-discordant", 1000 * k)))
        RM[r, k] = np.where(RP.any, clusters(G, P.bsr, 2, 30), 0)
        if k == 0:
            print(f"BOLD PLS, {r} baseline: p = {P.p:.4f}; positive {(RM[r, k] > 0).sum()}, negative {(RM[r, k] < 0).sum()} voxels")
--- out stream 
voxels covered by the CBF slab: in all 10 subjects 77%, in at least 5 90%

--- out stream 
BOLD PLS, single baseline: p = 0.0033; positive 13617, negative 3894 voxels

--- out stream 
BOLD PLS, voxelwise baseline: p = 0.0050; positive 12923, negative 3428 voxels

[... 448 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; head -c 261000 nb.txt|tail -c 29000
```

```
n
<Figure size 1100x460 with 10 Axes>

=== [123] markdown
### fig4b-concordant-only-canonical

> Voxels concordant in both tasks have an n-ratio of about 2 whatever the BOLD sign or the task.

Source: Results, Mixed voxels switch between concordant and discordant BOLD responses across tasks; Fig. 4b(ii).

Expected values: n-ratio, positive BOLD 2 ± 0.5 ratio; n-ratio, negative BOLD 2 ± 0.5 ratio.

=== [124] code
def n_pair(cls, pos, neg, c_):
    k = cls == c_
    o = {}
    for l, x in [("pos", pos), ("neg", neg)]:
        f, m_ = x["cbf"][k], x["semi"][k]
        o.update({f"CBF {l}": np.median(f), f"CMRO2 {l}": np.median(m_), f"n {l}, voxels": np.median(f / m_), f"n {l}, medians": np.median(f) / np.median(m_)})
    return o
[... 301 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; head -c 290000 nb.txt|tail -c 29000
```

```
439 2.76e-162 4.05e-117
voxelwise     3            40            False                   4.43           3.17          0.716 2.19e-222 1.36e-132
voxelwise     4            30             True                   2.89           1.22          0.423  1.04e-95  9.26e-81
voxelwise     4            30            False                   4.57           3.77          0.826 7.31e-174 3.45e-107
voxelwise     4            40             True                   3.22           1.42          0.441 5.07e-158 5.95e-116
voxelwise     4            40            False                   4.41           3.13           0.71 3.62e-220 1.29e-130

first reading, the two kinds of mixed voxels apart (medians, %):
  discordant when BOLD falls: 1094 voxels; {'BOLD+': 0.35, 'CBF+': 6.5, 'CMRO2+': 4.3, 'BOLD-': -0.31, 'CBF-': 0.55, 'CMRO2-': 2.45}
  discordant when BOLD rises: 431 voxels; {'BOLD+': 0.36, 'CBF+': 0.9, 'CMRO2+': -2.25, 'BOLD-': -0.28, 'CBF-': -2.92, 'CMRO2-': -1.44}

--- out display_data image/png,text/plain
<Figure size 600x300 with 1 Axes>

=== [131] markdown
### fig4c-baseline-oef-order

> Baseline OEF is highest in voxels concordant in both tasks, intermediate in mixed voxels and
> lowest in voxels discordant in both.

[... 367 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; head -c 318000 nb.txt|tail -c 28000
```

```
5161  4.568e-05                  3
voxelwise     0     (a) joined lists code's limits  1/0.75        11301 3.722e+04 0.9081      125.8 309.3 3.211  1.374  2.601e-35                  5
voxelwise     0     (a) joined lists code's limits    1.25        11301 3.722e+04 0.9081        118   290 3.211  1.288  2.601e-35                  5
voxelwise     0 (b) discordant first           all  1/0.75        10768 2.982e+04 0.8926      129.1 279.7 3.189 0.5207  0.0001406                  4
voxelwise     0 (b) discordant first           all    1.25        10768 2.982e+04 0.8926        121 262.2 3.189 0.4882  0.0001406                  3
voxelwise     0 (b) discordant first code's limits  1/0.75        10640  3.51e+04 0.9082      126.8 309.5 3.213  1.324  1.724e-31                  5
voxelwise     0 (b) discordant first code's limits    1.25        10640  3.51e+04 0.9082      118.9 290.2 3.213  1.241  1.724e-31                  5
voxelwise     0 (c) concordant first           all  1/0.75         8421 2.373e+04 0.8942      130.8 275.8 3.264 0.3694    0.01762                  3
voxelwise     0 (c) concordant first           all    1.25         8421 2.373e+04 0.8942      122.6 258.6 3.264 0.3463    0.01762                  3
voxelwise     0 (c) concordant first code's limits  1/0.75         8298 2.825e+04 0.9108        128 307.3 3.269  1.239   1.83e-22                  5
voxelwise     0 (c) concordant first code's limits    1.25         8298 2.825e+04 0.9108        120 288.1 3.269  1.162   1.83e-22                  4

range over the five seeds, first reading:
        R2  intercept      OEF    CBF    CBV  of 5 in tolerance
min  0.893    130.325  274.172  3.189  0.626                  3
max  0.895    130.520  275.210  3.197  0.738                  3
paper's residual degrees of freedom: 14,544

--- out display_data image/png,text/plain
<Figure size 1100x260 with 5 Axes>
[... 402 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; tail -c +318001 nb.txt; echo; echo =======CONTROL; cat reproduce_epp_2025_control_study.txt
```

```
<persisted-output>
Output too large (30.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/dd3f80ec-31f1-4017-88df-b3b57cb42e98/tool-results/batqir18n.txt

Preview (first 2KB):
t  r discordant  largest p  of 2 in tolerance
   single     0            40     none   24507   11921         0.898         0.491        0.0                  2
   single     0            40     both   24183   11685         0.900         0.535        0.0                  1
   single     0            40 MEM only   24473   11880         0.898         0.491        0.0                  2
   single     0            30     none   24462   11966         0.912         0.571        0.0                  1
   single     0            30     both   24091   11777         0.915         0.601        0.0                  1
   single     0            30 MEM only   24428   11925         0.912         0.571        0.0                  1
voxelwise     0            40     none   23504   11439         0.898         0.493        0.0                  2
voxelwise     0            40     both   23261   11262         0.900         0.529        0.0                  1
voxelwise     0            40 MEM only   23487   11409         0.898         0.493        0.0                  2
voxelwise     0            30     none   23472   11471         0.912         0.571        0.0                  1
voxelwise     0            30     both   23190   11333         0.914         0.594        0.0                  1
voxelwise     0            30 MEM only   23455   11441         0.912         0.572        0.0                  1
range over the five seeds, first reading: {'r concordant': {'min': 0.898, 'max': 0.898}, 'r discordant': {'min': 0.49, 'max': 0.493}}
concordant voxels outside the axes: 0 of 24507
discordant voxels outside the axes: 0 of 11921
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 1095,1400p epp.py
```

```
def _main(sub):
    return load_subject(sub, *_shared["main"])


def _repl(sub):
    return load_replication(sub, _shared["grid"])


def load_all(grid, subs=P40, procs=4):
    """load_subject for every main-study subject, `procs` at a time (about 1.5 GB each)."""
    from multiprocessing import get_context
    listing()
    _shared["main"] = (grid, *tissue(grid), participants())
    with get_context("fork").Pool(procs, maxtasksperchild=4) as p:
        return {r["sub"]: r for r in p.imap_unordered(_main, subs, chunksize=1)}


def load_replications(grid, subs=REPL, procs=4):
    from multiprocessing import get_context
    listing()
[... 120 more lines not kept]
```

**Agent**

I've read the notebook up to Fig. 5d. Next are its last section, the control-study notebook and the paper's own wording.

**Agent calls Bash**

```bash
cd $TMPDIR; tail -c +319800 nb.txt
```

```
d OEF during tasks correlate positively in discordant (r =
> 0.60) and negatively in concordant voxels (r = -0.41).

Source: Fig. 5d, centre, and legend.

Expected values: r, discordant voxels 0.6 ± 0.06 r; r, concordant voxels -0.41 ± 0.041 r.

=== [158] code
corr_table(2, (-0.41, 0.041), (0.60, 0.06))
corr_plot(2, "OEF")
--- out stream 
paper: concordant -0.41 discordant 0.6
 baseline  seed CALC subjects   filter  n conc  n disc  r concordant  r discordant  largest p  of 2 in tolerance
   single     0            40     none   24507   11921        -0.358         0.590        0.0                  1
   single     0            40     both   24183   11685        -0.372         0.605        0.0                  2
   single     0            40 MEM only   24473   11880        -0.358         0.590        0.0                  1
   single     0            30     none   24462   11966        -0.395         0.604        0.0                  2
   single     0            30     both   24091   11777        -0.409         0.621        0.0                  2
   single     0            30 MEM only   24428   11925        -0.395         0.606        0.0                  2
voxelwise     0            40     none   23504   11439        -0.368         0.600        0.0                  1
[... 202 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/reproduce_epp_2025_control_study.txt
```

```
=== [0] markdown
# Reproducing Epp et al. (2025) from OpenNeuro ds004873: the control study

**Paper.** Epp SM, Castrillón G, Yuan B, Andrews-Hanna J, Preibisch C, Riedl V (2025). BOLD signal changes can oppose oxygen
metabolism across the human cortex. *Nature Neuroscience*.
[doi:10.1038/s41593-025-02132-9](https://doi.org/10.1038/s41593-025-02132-9).

**Dataset.** [OpenNeuro ds004873](https://openneuro.org/datasets/ds004873/versions/2.0.7), snapshot 2.0.7
(doi:10.18112/openneuro.ds004873.v2.0.7). The paper names the dataset without a version. 2.0.7 is the latest snapshot and the only
one made after the paper was published, and its title is the paper's. Every file is read into memory at the object version that the
snapshot lists; nothing is written to disk.

**Text.** The claims were written from the version of record (open access, PubMed Central PMC13156032), its Supplementary
Information and the paper's code at [NeuroenergeticsLab/two_modes_of_hemodynamics](https://github.com/NeuroenergeticsLab/two_modes_of_hemodynamics),
commit 1b22c2c. "The code" below means that repository.

**Control study.** 18 other adults did CALC and MEM against CTRL in 30-s blocks and in 3-min blocks, with BOLD only. The dataset holds the
raw runs and no processed file of it. No random numbers are drawn in this notebook.

| Claim | Status |
[... 186 more lines not kept]
```

**Agent calls Bash**

```bash
cd  fold -s -w 400 paper/*.txt | grep -n -i -E "replication|Davis|n-ratio|n -ratio|discordant|upscaled|percentile|clusters|z > 2|motion|confound|T2 ?\*? ?> ?90|venous density|30 subjects|N = 30|n = 30|scrub|6 mm|median" | cut -c1-420 | head -150
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  ls docs 2>/dev/null; cat > $TMPDIR/q.py <<'E'
import requests,re,collections
q='{snapshot(datasetId:"ds004873",tag:"2.0.7"){files(recursive:true){filename size directory}}}'
fs=[f for f in requests.post("https://openneuro.org/crn/graphql",json={"query":q},timeout=300).json()["data"]["snapshot"]["files"] if not f["directory"]]
n=[f["filename"] for f in fs]
print(len(n))
for p in ["confound","1stlevel","2ndlevel","SNR","group","GM","probseg","localizer","longblock","sub-dp007/","sub-r071/","sub-p067/","sub-p058.*cbv","desc-orig_cbv","task-calc.*cbv"]:
    m=[x for x in n if re.search(p,x)]
    print(p,len(m),m[:12])
print(sorted({x.split('/')[1] for x in n if x.startswith('derivatives/') and not x.split('/')[1].startswith('sub-')}))
E
python3 -I $TMPDIR/q.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/q.py", line 1, in <module>
    import requests,re,collections
ModuleNotFoundError: No module named 'requests'
```

**Agent**

No claim is blocked in either notebook. Next I'll check the archive listing with curl, test the helpers on synthetic data, and compare key passages of the paper with the claims file.

**Agent calls Bash**

```bash
cd  curl -s -m 300 https://openneuro.org/crn/graphql -H 'Content-Type: application/json' -d '{"query":"{snapshot(datasetId:\"ds004873\",tag:\"2.0.7\"){files(recursive:true){filename size directory}}}"}' -o $TMPDIR/l.json; cat > $TMPDIR/q.py <<'E'
import json,re,os
fs=json.load(open(os.environ['TMPDIR']+'/l.json'))["data"]["snapshot"]["files"]
n=[f["filename"] for f in fs if not f["directory"]]
print(len(n))
for p in ["confound","1stlevel","2ndlevel|second","group_mask","T2_GM","localizer","longblock_bold","derivatives/sub-dp","sub-p067/func","sub-p067.*(bold|semi)","QSM|VENAT","mem_space-MNI152_cbf","mem_space-T2_cbf","sub-r07.*xfm","motion|desc-confounds|rp_"]:
    m=[x for x in n if re.search(p,x)]
    print(p,len(m),m[:6])
print([x for x in n if x.startswith('derivatives/') and not x.split('/')[1].startswith('sub-')][:60])
E
python3 -I $TMPDIR/q.py; python3 -c "
import importlib
for m in ['numpy','scipy','pandas','nibabel','h5py','nilearn','statsmodels']:
    try: importlib.import_module(m);print(m,'ok')
    except Exception as e: print(m,e)"; which uv pip
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import re
t=open('paper/10.1038-s41593-025-02132-9.txt').read()
print(len(t))
i=[m.start() for m in re.finditer(r'\bMethods\b',t)]
j=t.find('Artifact correction'); print(i[:5],j)
for k in ['Artifact correction','PLS analysis','General linear model','BOLD clusters','Other statistical','Semiquantitative','Surrogate','surrogate','Replication study','Fig. 4','Fig. 5']:
    for m in list(re.finditer(re.escape(k),t))[-1:]:
        print('#####',k,m.start()); print(t[m.start():m.start()+2600]); print()
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import re,yaml
t=open('paper/10.1038-s41593-025-02132-9.txt').read()
n=lambda s:re.sub(r'[\s\u2009\u200a\xa0]+','',s)
T=n(t)
d=yaml.safe_load(open('epp-2025.yaml'))
print(len(d['claims']))
for c in d['claims']:
    q=c.get('quote')
    if q:
        bad=[p for p in re.split(r'\.\.\.',q) if n(p) not in T]
        if bad: print(c['id'],bad)
E
pdftotext -layout paper/*.pdf $TMPDIR/supp.txt 2>&1; wc $TMPDIR/supp.txt; python3 -c "import pypdf" 2>&1
```

Result: not kept, because it reads the paper's text.

**Agent**

All quotes in the claims file match the paper's text. Now I'll test the helper functions on synthetic inputs.

**Agent calls Bash**

```bash
cd  python3 -m venv $TMPDIR/v && $TMPDIR/v/bin/pip -q install numpy scipy pandas nibabel h5py requests nilearn pingouin pypdf 2>&1 | tail -3
cat > $TMPDIR/t.py <<'E'
import sys; sys.path.insert(0,'
import numpy as np, epp, warnings; warnings.filterwarnings('ignore')
rng=np.random.default_rng(0)
# PLS null calibration & bsr
ps=[epp.PLS(rng.normal(size=(20,200)),rng,300,50).p for _ in range(300)]
print('PLS null P<.05',np.mean(np.array(ps)<.05))
D=rng.normal(size=(40,500)); D[:,:100]+=1
P=epp.PLS(D,rng); print('p',P.p,'bsr signal/null',P.bsr[:100].mean(),P.bsr[100:].std())
t=D.mean(0)/D.std(0,ddof=1)*40**.5; print('bsr vs t',np.corrcoef(t,P.bsr)[0,1])
# regress
import pingouin as pg, pandas as pd
X=rng.normal(size=(500,3)); X[:,1]+=.5*X[:,0]; y=3+X@[2,1,.3]+rng.normal(size=500)
q=epp.regress(y,X,['a','b','c']); r=pg.linear_regression(pd.DataFrame(X-X.mean(0),columns=list('abc')),y,relimp=True)
print(q['share'],q['b0'],q['b']); print(r[['names','coef','r2','relimp_perc']])
# semi: eq 2-4 round trip
h,o=42.,98.; cbv=np.full(5,4.8); r2=np.full(5,5.3); cbf=np.full(5,33.)
oe,cm=epp.semi(r2,np.zeros(5),cbv,cbf,np.ones(5,bool),h,o); print('oef,cmro2',oe[0],cm[0]); print(epp.semi(r2,np.full(5,.5),cbv,cbf,np.ones(5,bool),h,o)[0][0]/oe[0],1-.005/.03/5.3)
# perm
print('perm null',np.mean([epp.perm_median(rng.normal(size=100),rng.normal(size=80),rng,200)[1]<.05 for _ in range(200)]))
# glm null / signal
on={'calc':[(66,30),(186,30),(306,30),(366,30)],'rest':[(6,30),(156,30)]}
Xd,nm,N=epp.design(on,400); XX=np.column_stack([Xd,N]); e=rng.normal(size=(401,2000)); Y=e[1:]+.4*e[:-1]
c=np.zeros(XX.shape[1]); c[0]=1
b,z=epp.glm(Y+100,XX,{'c':c})['c']; print('glm null z sd',z.std(),(z>2.5).mean())
Y[:, :500]+=2*Xd[:,[0]]; b,z=epp.glm(Y+100,XX,{'c':c})['c']; print('beta',b[:500].mean(),z[:500].mean())
from nilearn.glm.first_level import glover_hrf
try:
    g=glover_hrf(1.2,16) ; h_=epp.glover(1.2); m=min(len(g),len(h_)); print('hrf r',np.corrcoef(g[:m],h_[:m])[0,1])
except Exception as x: print(x)
E
$TMPDIR/v/bin/python $TMPDIR/t.py
cat > $TMPDIR/p.py <<'E'
import pypdf,glob
r=pypdf.PdfReader(glob.glob('paper/*.pdf')[0])
for i,p in enumerate(r.pages): print('=== p',i+1); print(p.extract_text())
E
$TMPDIR/v/bin/python $TMPDIR/p.py > $TMPDIR/supp.txt; head -c 28000 $TMPDIR/supp.txt
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import re
t=open('paper/10.1038-s41593-025-02132-9.txt').read()
for a,b in [(17500,23500),(33500,50500)]:
    pass
i=t.find('Negative BOLD signal response does not'); print(t[i:i+6500]); 
i=t.find('High prevalence of discordant voxels among'); print('-----'); print(t[i:i+7000])
E
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
t=open('paper/10.1038-s41593-025-02132-9.txt').read()
i=t.find('Mixed voxels switch between'); print(t[i:i+14000])
E
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  $TMPDIR/v/bin/pip -q install pyyaml 2>&1 | grep -v notice; $TMPDIR/v/bin/python - <<'E'
import yaml,re,os
ids={c['id'] for c in yaml.safe_load(open('epp-2025.yaml'))['claims']}
T=os.environ['TMPDIR']; s=set()
for f in ['reproduce_epp_2025.txt','reproduce_epp_2025_control_study.txt']:
    s|=set(re.findall(r'^\| (\S+) \| tested \|',open(f'{T}/{f}').read(),re.M))
print(len(ids),len(s),ids-s,s-ids)
t=open(T+'/reproduce_epp_2025.txt').read()
for k in ['segment','0.7 ','AR(1)','realign','p067','nearest','Assumption','assum']:
    print(k,[t[m.start()-80:m.start()+80].replace('\n',' ') for m in re.finditer(re.escape(k),t)][:4])
E
cat > $TMPDIR/u.py <<'E'
import sys; sys.path.insert(0,'
import numpy as np, epp
# Davis inversion round trip used in load_subject
M,al,b=11.4,.38,1.3; f,m=1.08,1.03
B=M*(1-f**(al-b)*m**b); print('davis',((M-B)/(M*f**(al-1.3)))**(1/1.3))
# realign recovers a known rigid shift
from scipy import ndimage
rng=np.random.default_rng(1); v=ndimage.gaussian_filter(rng.normal(size=(48,48,30)),3); v=(v-v.min())/np.ptp(v)*500
g=np.stack(np.meshgrid(*[np.arange(s) for s in v.shape],indexing='ij'),-1)-np.array([23.5,23.5,14.5]); w=(np.linalg.norm(g/[20,20,12],axis=-1)<1); v=ndimage.gaussian_filter((v+500)*w,1)
R=epp.Realign(v,(3,3,3)); s=ndimage.shift(v,(.5,-.3,.2),order=3); print('shift mm (expect 1.5,-.9,.6)',R.params(R.fit(s)).round(3))
class G: pass
g=G(); g.mask=np.ones((20,20,20),bool); g.n=8000; g.vol=lambda x:np.asarray(x,np.float32).reshape(20,20,20)
a=np.zeros((20,20,20)); a[:3,:3,:3]=3; a[10:14,10:12,10:14]=-3; a[16:19,16:19,16:20]=3; c=epp.clusters(g,a.ravel(),2,30); print('clusters + - (expect 36,-32)',(c>0).sum(),(c<0).sum())
E
$TMPDIR/v/bin/python $TMPDIR/u.py
```

```
63 63 set() set()
segment ['in  low_signal_voxels p019           4 40.2   98.0    400.0       0.212  78.667 segmented  9.879         1.0             1013.0 p020           4 44.5  100.0    ', '.0             1013.0 p020           4 44.5  100.0    400.0       0.210  65.779 segmented 11.029         1.0              574.0 p021           4 40.5   98.0    ', '.0              574.0 p021           4 40.5   98.0    400.0       0.152  80.081 segmented 11.552         1.0              394.0 p023           4 37.5  100.0    ', '.0              394.0 p023           4 37.5  100.0    400.0       0.193  90.846 segmented 11.702         1.0             1078.0 p026           4 45.3   96.0    ']
0.7  ['12/openneuro.ds004873.v2.0.7). The paper names the dataset without a version. 2.0.7 is the latest snapshot and the only one made after the paper was published, ', 'sb[k], w[\'bold\', \'deposited\'][k])[0]:.2f}") --- out stream  snapshot ds004873 2.0.7 files: 38692  sub  conditions  Hct  O2sat  volumes  mean_fd_mm    tsnr    GM', '0.136  81.774 segmented 11.617         1.0             1864.0 p038           4 40.7   97.0    400.0       0.196  91.247 segmented 10.334         1.0            ', '0.142  93.630    stored 11.603         1.0              731.0 p063           2 40.7   98.0    200.0       0.130  99.007    stored 10.625         1.0            ']
AR(1) []
realign []
p067 ['.0    200.0       0.243  76.236    stored 11.941         1.0              601.0 p067           2 47.9   98.0      NaN         NaN     NaN    stored 11.838      ', "tight_layout() plt.show() --- out stream  MNI BOLD                 missing in ['p067'] T2-space BOLD            missing in ['p067'] 1st-level CALC map       mis", " BOLD                 missing in ['p067'] T2-space BOLD            missing in ['p067'] 1st-level CALC map       missing in ['p067'] events file              mis", "space BOLD            missing in ['p067'] 1st-level CALC map       missing in ['p067'] events file              missing in ['p028'] 
[... 6 more lines not kept]
```

**Agent**

## A. Outcomes

No claim is treated as blocked. The claims file has 63 ids: 62 are tested in the main notebook and figs3d in the control-study notebook. My outcomes are 37 reproduced, 20 partially_reproduced, 6 not_reproduced and 0 blocked. Numbers in brackets are cell indices of the main notebook. "Single" and "voxelwise" are the two BOLD baselines.

| Claim | Outcome | Reason |
|---|---|---|
| table1-gm-baseline-values | reproduced | All five means are within tolerance under all four readings [30]. |
| fig2a-pls-first-latent-variable | partially_reproduced | BOLD, CBF, T2* and CMRO2 have P ≤ 0.0007. CBV has P = 0.049 (exact 0.0488), not < 0.001 [32]. |
| fig2b-calc-positive-canonical | reproduced | 0.36 / 6.50 / 3.07 and n = 2.12 as the ratio of medians. The voxelwise n-ratio (1.11) fails [35]. |
| fig2b-calc-negative-near-zero | reproduced | BOLD −0.262, 73% of the positive amplitude, CBF −0.86, CMRO2 +0.49 [37]. |
| fig2c-native-calc-positive | reproduced | P = 5e-8 and 2e-5. All values are in with stored masks, median, ROI-first BOLD and 1/0.75 scaling. With the author's own GLM masks the absolute CMRO2 change is out [40]. |
| fig2c-native-calc-negative-none | partially_reproduced | CBF P = 0.17 and CMRO2 P = 0.74, but OEF rises with P = 0.019 (n = 39) [42]. |
| fig2c-no-negative-cbv-t2star | not_reproduced | T2* falls with P = 0.0007. CBV P = 0.11 (n = 9) [44]. |
| tables1-oef-falls-calc-positive | reproduced | −0.0119 and −3.23%, P = 8e-10 (stored masks) [46]. |
| fig2d-cluster-counts | not_reproduced | No reading gives 8 and 9. Fused counts are 11 and 6–9 with the code's sizes, and 2–3 and 0 at 1,000 voxels [56]. |
| fig2d-cmro2-in-clusters | partially_reproduced | About half the positive clusters rise (5 of 11), but one negative cluster falls in every single-baseline run with the code's sizes. Both parts hold only in some voxelwise runs [58]. |
| fig2d-auditory-clusters-opposed | reproduced | Both clusters rise in 9 of 10 baseline and seed runs. In the main run (single, seed 0) the right one has a CI of −0.44 to 10.45 [60]. |
| figs1-glm-masks-confirm | not_reproduced | CBF against CTRL is −1.12 to −1.46, outside ±1. All four printed values are out under every correction. Only CMRO2 is near zero [62]. |
| figs2c-calc-rest-positive | partially_reproduced | Tests hold and values are in (1.04 / 10.1 / 6.4). The size comparison fails in negative masks: CMRO2 −0.15 against +0.79, T2* −0.32 against −0.41 [48]. The criterion has no exact category for this. |
| figs2c-calc-rest-negative-none | reproduced | CBF P = 0.076, CMRO2 P = 0.41. At z < −3.1, CBF P = 0.036 [50]. |
| figs2-pls-other-contrasts | reproduced | Every P = 0.00033 [64]. |
| figs2g-mem-positive | reproduced | 0.525 / 6.00 / 5.32, P ≤ 0.00016 (stored masks, median). Own masks are out [52]. |
| figs2g-mem-negative-none | reproduced | CBF P = 0.25, CMRO2 P = 0.81. BOLD is −0.354 (voxelwise) [54]. |
| figs5-semiquantitative-calc-negative | partially_reproduced | Both semi changes are positive (1.20, 0.75), but 1.7 and −0.6 are missed [66]. |
| figs2h-conjunction-voxels | partially_reproduced | At most 4 of 6 values are in. The pattern holds with semi CMRO2, not with full [68]. |
| figs2f-mem-positive-in-dmn | reproduced | DMN share 54.7% / 53.7%. CALC BOLD in the DMN is −0.19% [70]. |
| figs3a-cbf-peak-range | reproduced | Legend range with a 5 mm diameter: −10.9 and +30.9, mean n 1.47 against 1.34, in every seed. The text's −9 is missed. With a 5 mm radius and BSR ranking the mean n order reverses [73]. |
| figs3b-negative-cbf-pattern-pet | reproduced | 8 of 13 peaks are below zero, which meets the criterion's assumed measure. This is weak: chance P = 0.051 [75]. |
| figs3b-cbf-decreases-more-localized | reproduced | 4,024 against 7,825 voxels; in the DMN 2,538 against 5,204 [77]. |
| figs3c-oef-homogeneity-pet | partially_reproduced | The mean agrees (0.411 against 0.40). Homogeneity does not: VIS is +15%, VAN −10%, and 23% of regions are within 5% [79]. This is my judgement, as the criterion sets no limit. |
| figs3d-bold-stable-3min | partially_reproduced | Stability holds (last/middle ≥ 0.93). CALC-positive is 0.31–0.41 against 0.60 in every reading (control notebook [10]). |
| figs3e-cbf-stable-6min | reproduced | Half-to-half differences are at most 3.4% [81]. |
| fig3c-discordant-shares-calc | partially_reproduced | Negative 61.6% is in; positive 23.9% is out [85]. |
| fig3c-discordant-share-dmn | reproduced | 59.9% against 61.6%, a −2.8% difference [87]. |
| fig3c-no-amplitude-preference | partially_reproduced | The top quartile holds 21.6–22.0%, below 22.5%. The largest count ratio is 1.30 [89]. |
| fig3c-no-spatial-preference | reproduced | Every network and hemisphere has at least 437 discordant voxels. Shares differ widely, 19–63% [91]. |
| figs4-discordant-shares-other-contrasts | partially_reproduced | CALC-REST 32.8 / 55.8 is in; MEM 7.4 / 43.5 is out [93]. |
| abstract-forty-percent-discordant | reproduced | 37.4% under reading (a) only. Readings (b) and (c) give 33% [95]. |
| fig3d-concordant-n-ratios | partially_reproduced | By medians 1.72 (out) and 1.51 (in). Both exceed 1 [97]. |
| fig3d-discordant-small-cbf | reproduced | CBF 1.6 against 7.8 and −1.2 against 3.5. BOLD ratios are 0.93 and 0.94 [99]. |
| figs6-replication-discordant | not_reproduced | 35.3% and 53.2%, both out in the main reading. The code's 60% limit brings only the positive share in [110]. |
| figs6-replication-n-ratios | partially_reproduced | Positive 1.77 is in; negative 1.43 is out. Both exceed 1 [112]. |
| figs6-replication-small-cbf | reproduced | 0.80 against 9.64 and −3.29 against 5.77 [114]. |
| figs6-replication-pls | reproduced | CBF P = 0.031, CMRO2 P = 0.067, stable over seeds [116]. |
| figs7-davis-parameters | reproduced | Alpha 0.374 / 0.381, M 11.4 [105]. |
| figs7-davis-discordant | reproduced | 38.6% and 69.3% [107]. |
| fig3b-positive-voxels-above-unity | reproduced | 81% of positive voxels are above the line, 39% of negative [101]. |
| figs8-control-masks | partially_reproduced | (c) with full CMRO2 and (d) pass. (b) fails at 6.9% positive, and (c) with semi fails [103]. |
| fig4a-voxel-classes | partially_reproduced | One direction: mixed 64%, concordant 35%, discordant 2%, so the order holds. In both directions (code and legend) concordant is largest [120]. |
| fig4b-voxel-class-location | partially_reproduced | Two of three classes hold in the one-direction reading, one in the other. Discordant-only voxels are never mainly in the VAN [122]. |
| fig4b-concordant-only-canonical | reproduced | By medians 1.73 and 1.53, just inside the 1.5 bound [124]. |
| fig4b-discordant-only-not-canonical | reproduced | CBF is smaller for both signs and n < 1 in every reading [126]. |
| fig4b-mixed-voxels-cbf | reproduced | Both directions: n 1.83, CBF when BOLD falls P = 0.26. One direction: CBF is +1.9% with P = 6e-38 [128]. |
| fig4b-mixed-voxels-cmro2-rises | partially_reproduced | Both rises are significant, but the ratio is 0.44 (at most 0.86) [130]. |
| fig4c-baseline-oef-order | reproduced | 0.406 > 0.357 > 0.289, both at the P floor, in the both-direction reading only [132]. |
| fig5a-task-involved-shares | not_reproduced | At most 2 of 3 shares are in. Discordant is 13.5–18.1% against 22%. The criterion has no partial outcome [136]. |
| fig5a-baseline-correlations | reproduced | All bounds hold with the code's limits. Without them r for CBF is 0.11 in uninvolved voxels [138]. |
| fig5-baseline-regression-concordant | reproduced | 5 of 5 with joined lists and the code's limits [141]. |
| fig5-baseline-regression-discordant | reproduced | 5 of 5 with voxelwise joined lists and the code's limits, a reading that also passes for concordant voxels [143]. |
| fig5-baseline-oef-dominates | reproduced | Bounds hold in both models with the code's limits, never without them [145]. |
| fig5-discordant-lower-baseline-cmro2 | reproduced | Lower in 120 of 120 readings and seeds, −5.8 to −9.8% [147]. |
| fig5b-baseline-differences | partially_reproduced | All three tests have P < 0.001 in the stated direction. CBV is 1.73% (out), and no reading has all three in [149]. |
| fig5c-external-qsm | not_reproduced | Lower by 0.0001, P = 0.22–0.78 [151]. |
| fig5c-external-venous-density | reproduced | 0.399 against 0.372, P = 0.0005 after smoothing. Not robust to sampling (B4) [153]. |
| fig5d-cmro2-cbf-correlation | reproduced | 0.898 and 0.491 (40 subjects, no filter) [156]. |
| fig5d-cmro2-oef-correlation | reproduced | −0.372 and 0.605 (40 subjects, both filtered) [158]. |
| fig5d-cmro2-cbv-correlation | reproduced | −0.030 and −0.445 (own voxelwise CBV, single baseline, no filter). Other readings miss [160]. |
| fig5-task-regression-concordant | partially_reproduced | 4 of 6 values are in. CBF has 88% of explained variance; the OEF share and intercept are out [163]. |
| fig5-task-regression-discordant | partially_reproduced | 5 of 6 values are in. OEF has 57%; the intercept 1.53 is out [165]. |

## B. Problems

1. **[affects a conclusion]** Cell 48, figs2c-calc-rest-positive. The "larger vs REST" column tests `x < y` in negative masks, which is a signed comparison. The criterion asks for larger in size. CMRO2 (−0.15 against +0.79, and against +0.35 in the same 30 subjects) is printed True and should be False.
2. **[affects a conclusion]** `native`, `load_subject`. Positive masks come from the deposited z maps and negative masks from the author's own GLM, because the stored maps have no negative values.
   - The two GLMs agree poorly: median Dice is 0.41 for CALC and 0.30 for MEM [20].
   - Own-GLM BOLD falls are larger than the paper's with ROI-first BOLD (−0.41 against −0.34).
   - The OEF and T2* results in negative areas rest on this substitute GLM. It uses home-made motion estimates and tissue signals, and AR(1) rounded to 0.05.
3. **[affects a conclusion]** Cell 44. The follow-up T2* test in 23 subjects (P = 0.064) should not soften the T2* result.
   - It drops 16 of 39 subjects with a cut of r ≥ 0.35 that is the author's own.
   - That cut uses the unsmoothed r over stored z > 0, not the smoothed r that flagged four subjects in cell 20.
   - The higher P may simply reflect the smaller sample.
4. **[affects a conclusion]** Cell 153, venous density. Smoothing before sampling is the author's choice, with no source given in the notebook. With nearest-voxel sampling the joined-list reading gives P = 0.038 (single) and 0.85 (voxelwise), which would not be "reproduced". The paper says only "downsampled to 2-mm". The claims file says FSL flirt, and blurring when downsampling is, as far as I know, its default.
5. **[affects a conclusion]** `load_control`, figs3d. The 480 s high-pass cutoff replaces the paper's 100 s. That is reasonable for 3-min blocks and is stated in the code. There is also no grey-matter mask, no distortion correction and no CSF or WM regressors. The low CALC-positive amplitude may come from this pipeline and not from the data.
6. **[affects a conclusion]** `load_subject`, `semi`. Semi CMRO2 for CALC-REST is always computed by the author, while the CTRL contrasts use stored maps. The author's maps correlate with the stored ones at 0.73–1.00 (medians 0.88–0.93) [4]. CALC-REST positive (32.8%) passes its lower bound of 32.4% narrowly.
7. **[affects a conclusion]** `fuse`, cells 56 and 58. The 6 mm same-network rule implements the claims file's second fusion reading. The code's fusion list was not applied, and the notebook does not say so. Region counts (13–14 and 7–10) do not match the code's 12 and 11, so the list could not apply directly.
8. **[does not affect a conclusion]** sub-p067 is left out of the native-space tests and the single-baseline PLS (n = 39, CBV n = 9). The notebook says its preprocessed BOLD is missing, but not that its raw BOLD and events file are in the archive, which I confirmed. The author realigned raw data for the control study and could have tried it here.
9. **[does not affect a conclusion]** `segment_gm`. Grey matter for 17 subjects is a home-made three-class segmentation at a 0.7 threshold. It is described only in the helper's docstring, which says 16 subjects and gives a Dice of 0.80–0.86 that no output shows.
10. **[does not affect a conclusion]** Cell 81. The criterion names group masks as a second reading, and only native masks were run. The pCASL series also align poorly with the stored CBF in some cases (r from 0.10). Differences are far below 10%.
11. **[does not affect a conclusion]** Cell 2. Voxels with baseline signal below 10% of the median are dropped (394–2,818 per subject). This is stated in a comment but has no source and no run without it.
12. **[does not affect a conclusion]** Cell 107. Davis maps use alpha 0.38, the nearest grid value to the fitted 0.374. Shares at 0.34 and 0.38 both pass.
13. **[does not affect a conclusion]** Cells 128 and 130. Tests over voxels treat neighbours as independent. This follows the criterion, but the tiny P values carry little weight.
14. **Claims file.** All quotes match the paper's text, and I found no misreading that changes a test. Two criteria leave gaps: figs2c-calc-rest-positive has no outcome for "tests and values hold, comparison fails", and fig5a-task-involved-shares has no partial outcome.

**Checks that passed**
- On synthetic data, `PLS` was not anti-conservative under the null, and its bootstrap ratio tracked t (r > 0.999).
- `regress` matched pingouin's coefficients and relative importance.
- `semi` matched equations 2–4, and the Davis inversion returned the input value.
- `clusters`, `glm`, `perm_median` and `Realign` behaved as expected.
- There is no train/test split, so leakage does not arise. The paper states no chance level for a selection.

**Archive**
- The API lists 38,692 files for 2.0.7, matching the notebook.
- It has no confounds files and no second-level maps.
- It has 99 first-level maps and no derivatives for the control study.

## C. What I could not check

1. **Segmented grey-matter masks.** I could not judge their quality or effect. A per-subject Dice table, and the native tests in the subjects with stored maps only, would show it.
2. **Own GLM against the paper's.** Native negative-mask results with a standard tool (nilearn), and a count of voxels shared with the stored positive masks by subject, would show whether the OEF and T2* changes depend on the GLM.
3. **Semi CMRO2.** Discordant shares for CALC-CTRL and MEM-CTRL using the author's own semi maps throughout would show how far cell 93's CALC-REST shares depend on them.
4. **Control study.** Amplitudes restricted to grey matter, and with the 100 s filter, would show whether the low CALC-positive value is a pipeline effect.
5. **Replication registration.** The helper says it does not repeat exactly. Shares from two or three repeated registrations would give the spread.
6. **Outside inputs.** I did not check the Shulman coordinates, the Hyder values, the VENAT and Glasser files, or the paper's code repository against their sources.
7. **Figures.** I worked from the notebook's text outputs and did not view its plots or the supplement's figure panels. Panel-only values, such as 54% in Fig. S2f and the shares in Fig. S8, are taken from the claims file.

## End of run

35 turns, 4 minutes, $2.90 at API prices, result: success.
