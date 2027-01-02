# fajardo-valdez-2024 · author-revise-1 · run 53221570489

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/fajardo-valdez-2024/verifier-1-report.md; ls -la entries/fajardo-valdez-2024 transcripts/fajardo-valdez-2024 questions paper paper/*; wc docs/protocol.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (52.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/af5e78a6-62d4-49c7-a195-ade2aef16f60/tool-results/bzrtuh2nl.txt

Preview (first 2KB):
# Protocol for an attempt

Version: `pilot-21`. Record this version in the attempt's provenance.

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

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 1,90p transcripts/fajardo-valdez-2024/verifier-1-report.md
```

**Agent calls Bash**

```bash
sed -n 91,600p transcripts/fajardo-valdez-2024/verifier-1-report.md
```

```
13. **[does not affect a conclusion] A dangling reference (Task [0]).** It cites `finding-task-events` in the first notebook, and no such label exists in the version I was given.

**Checks that passed**
- The participant flags match the claims file's exclusion lists for all four samples.
- The `hasMTS` recoding is justified by the volumes and the count of 17.
- On synthetic data, TFCE matches brute force to 0.07%, and its null family-wise error is 0.03.
- NBS null rejection is 0.02 by extent and 0.07 by intensity (60 simulations).
- FLAME with GRF gives a family-wise error of 0.05 (60 simulations).
- Realignment recovers motion to under 0.02 mm, and slice timing is correct.
- I found no hard-coded result. The constants taken from the paper are used as references, and the authors' repository map sets the T2 coordinates.

**Claims file against the paper:** I found no misreading in the passages I checked. The restriction to active regions in fig6a and fig6b matches the Figure 6 legend.

## C. What I could not check

- **Claims under the "joint" pipelines.** Add them to `READ` in Cog [24].
- **D1 results with correct weights.** Rerun with regressors left unscaled, or with the weights rescaled.
- **The ROI-level BOLD by group interaction, and the BOLD-first voxelwise GLM.** Add a table to Task [17] and [19].
- **Seed maps under Power FD, and the r scale at 5000 permutations.** Add them to Cog [54].
- **Registration of EPI to T1 and the right-TLE flip, per subject.** Only T1-to-template r is printed (minimum 0.77). An EPI-to-T1 similarity value or overlay per subject would settle it. The match to the authors' matrices is good indirect evidence for the resting runs only.
[... 2 more lines not kept]
```

```
# Verifier report, round 1: doi:10.1371/journal.pone.0295142 on ds004469 v1.2.0

"Cog" is `cognition_and_resting_state.ipynb` and "Task" is `task_fmri.ipynb`. Numbers in brackets are cell indices.

Where a criterion leaves a detail open, I took the best outcome under any reading it allows, and I say where the outcome depends on that reading.

## A. Outcomes

The claims file has 37 claims. My outcomes are 8 reproduced, 5 partially reproduced, 16 not reproduced and 8 blocked.

| Claim | Outcome | Reason |
|---|---|---|
| fig2-scores-lower-in-tle | partially_reproduced | All 9 means are lower in TLE and all 9 have uncorrected p < 0.05. After Bonferroni, 6/8 survive with t and Welch (PS and VCI fail) and 7/8 with U (VMI fails). VWMI fails, as stated. Cog [12] |
| fig2-controls-at-norm | reproduced | 18 of 18 means are within tolerance; the largest difference is 1.08 points. Cog [14] |
| fig2-memory-indexes-lowest | reproduced | The four lowest TLE means are IMI, DMI, AMI and VMI. Cog [16] |
| s2-subsamples-same-differences | partially_reproduced | At n = 46, 8/8 survive under every test. At n = 49, 5/8 survive with t and Welch and 6/8 with U. Cog [18] |
| fig3-nbs-dmn-decrease | reproduced (depends on reading) | The DMN block run gives 6/6 nodes, p 0.004 by extent and 0.002 by intensity. On the whole matrix, intensity passes (p = 0.034) but the component also joins I.POS, which is only partial. With Power FD it has 5 of the 6 nodes, DMN only, p = 0.034. Whole-matrix extent never passes. Cog [27] |
| fig3-nbs-tpn-decrease | not_reproduced | The PCG/I.INS/C.INS component has p ≥ 0.55 on the whole matrix and ≥ 0.27 in the TPN block. Cog [28] |
| fig3-nbs-dmn-tpn-anticorrelation-lost | not_reproduced | Only single-edge components appear, with p ≥ 0.27. Group means go the stated way (−0.084 and −0.009), but no component is significant. Cog [29] |
| fig3-edges-fdr | not_reproduced | Both edges are lower in TLE (p = 0.0009 and 0.028), but FDR p is 0.09 and 0.54. Only C.MTG-I.M
[... 69 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 27000 docs/protocol.md | tail -c +1900
```

```
question on the claims
file, `verifier-1`, `author-revise-1`, `verifier-2`, `author-revise-2`, and,
when the last of these proposes changes of outcome, `verifier-3` and `author-revise-3`. Each run's
transcript and final report are kept in
[`transcripts/<paper>/`](https://github.com/encorescience/encore-registry/tree/main/transcripts). Records are filed under the paper's
key, its first author's surname and year (`tingley-2021`; papers/keys.yaml),
and the datasets it is tested on are listed in `papers/datasets/<paper>.yaml`
([paper-first.md](paper-first.md)). A dataset's folder name is its identifier
on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
pipeline is described in [pipeline.md](pipeline.md).

## Reader

### 1. Get the paper

The workflow puts the paper's full text, and its PDF where there is one, under
`paper/`: the main text, the Methods, and the supplement. Read the text; open
the PDF only to read a figure or a table the text garbles. If the full text is
not there, or lacks the Methods or a supplement the results rest on, stop:
write no claims, and end with a report that names what is missing, so that it
[... 381 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +27000 docs/protocol.md
```

```
well, before numpy is imported, and
  leave the processor type as it is. The L2 size has no effect on other
  processors. The bug is OpenMathLib/OpenBLAS#6021.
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
[... 428 more lines not kept]
```

**Agent calls Bash**

```bash
ls -laR entries/fajardo-valdez-2024 transcripts/fajardo-valdez-2024 questions paper | grep -v '^total' | head -100; ls; ls claims records attempts 2>/dev/null | head -50
```

```
entries/fajardo-valdez-2024:
drwxr-xr-x   2 runner runner   4096 Jan  2 00:16 .
drwxr-xr-x 795 runner runner  32768 Jan  2 00:16 ..
-rw-r--r--   1 runner runner   4327 Jan  2 00:16 README.md
-rw-r--r--   1 runner runner  76993 Jan  2 00:16 cognition_and_resting_state.ipynb
-rw-r--r--   1 runner runner   1032 Jan  2 00:16 entry.yaml
-rw-r--r--   1 runner runner     61 Jan  2 00:16 requirements.in
-rw-r--r--   1 runner runner 100236 Jan  2 00:16 requirements.lock.txt
-rw-r--r--   1 runner runner  34270 Jan  2 00:16 task_fmri.ipynb
-rw-r--r--   1 runner runner  20593 Jan  2 00:16 tle_fmri.py
-rw-r--r--   1 runner runner   9025 Jan  2 00:16 tle_rest.py
-rw-r--r--   1 runner runner  12182 Jan  2 00:16 tle_stats.py
-rw-r--r--   1 runner runner   7816 Jan  2 00:16 tle_task.py

paper:
drwxr-xr-x  2 runner runner   4096 Jan  2 00:24 .
drwxr-xr-x 21 runner runner   4096 Jan  2 00:24 ..
-rw-r--r--  1 runner runner 165055 Jan  2 00:24 10.1371-journal.pone.0295142.supp-pone.0295142.s006.pdf
-rw-r--r--  1 runner runner  10443 Jan  2 00:24 10.1371-journal.pone.0295142.supp-pone.0295142.s007.docx
-rw-r--r--  1 runner runner  52292 Jan  2 00:24 10.1371-journal.pone.0295142.txt
[... 160 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/fajardo-valdez-2024-01.yaml | head -c 29000
```

```
schema_version: 3
id: fajardo-valdez-2024-01
datasets:
- archive: openneuro
  id: ds004469
  version: 1.2.0
  doi: 10.18112/openneuro.ds004469.v1.2.0
  relation: primary
paper: doi:10.1371/journal.pone.0295142
date: 2027-01-01
entry: fajardo-valdez-2024
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-21
  runner:
[... 482 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/fajardo-valdez-2024-01.yaml | tail -c +29001 | head -c 29000; ls questions/faj*; ls -la executed executed/fajardo-valdez-2024 2>/dev/null| tail -20; cat entries/fajardo-valdez-2024/{entry.yaml,README.md,requirements.in}
```

**Agent calls Bash**

```bash
cat entries/fajardo-valdez-2024/tle_fmri.py
```

```
ls: cannot access 'questions/faj*': No such file or directory
executed:
total 12
drwxr-xr-x  3 runner runner 4096 Jan  2 00:24 .
drwxr-xr-x 21 runner runner 4096 Jan  2 00:24 ..
drwxr-xr-x  3 runner runner 4096 Jan  1 23:51 fajardo-valdez-2024

executed/fajardo-valdez-2024:
total 3232
drwxr-xr-x 3 runner runner    4096 Jan  1 23:51 .
drwxr-xr-x 3 runner runner    4096 Jan  2 00:24 ..
-rw-r--r-- 1 runner runner     489 Jan  1 23:51 .clean-run.json
drwxr-xr-x 5 runner runner    4096 Jan  1 21:49 .venv
-rw-r--r-- 1 runner runner 2468632 Jan  1 22:58 cognition_and_resting_state.ipynb
-rw-r--r-- 1 runner runner     280 Jan  1 23:51 result.json
-rw-r--r-- 1 runner runner  818327 Jan  1 23:51 task_fmri.ipynb
schema_version: 1
name: fajardo-valdez-2024
type: reproduction
title: Cognition, resting-state connectivity and working-memory fMRI in temporal lobe epilepsy (Fajardo-Valdez et al. 2024)
[... 91 more lines not kept]
```

```
"""Loading and preprocessing of OPENNEURO:ds004469 (snapshot 1.2.0) for Fajardo-Valdez et al. (2024).

Everything is read into memory from the URLs that OpenNeuro pins to the snapshot; nothing is written
except the small transform files that ANTs keeps in a temporary directory.

Where each choice comes from ("criterion" is the claims file, which cites the paper):

- slice timing, motion correction, alignment to T1, warp to MNI152 at 2 mm, 6 mm smoothing, 12 motion
  terms, mean WM and CSF, 6 aCompCor components, linear and quadratic trends, FD > 0.25 spikes, 0.01 to
  0.08 Hz: criterion, "shared RS method" (Methods, Resting-state fMRI preprocessing).
- right-TLE images flipped on x, 4 mm spheres at the Table 1 coordinates: criterion, same place.
- three stage regressors with FSL's gamma response, high-pass, 6 motion terms, top 10 aCompCor:
  criterion, "shared task method" (Methods, General linear model of fMRI during Sternberg's task).
- ASSUMPTIONS, for software that cannot be pip-installed (C-PAC, fMRIPrep, FSL): rigid motion correction
  is a Gauss-Newton least-squares fit written here; registration is ANTs (rigid EPI to T1, SyN T1 to
  MNI152NLin6Asym); the tissue masks are Harvard-Oxford white matter and lateral ventricles cut by the
  subject's T1 intensity; the first-level noise model is AR(1), not FILM's.
- standard choices that the paper leaves open: linear interpolation, mask erosion, points used for
  motion estimation.
"""
[... 408 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/fajardo-valdez-2024/tle_rest.py entries/fajardo-valdez-2024/tle_task.py
```

```
"""Resting-state and score analyses of the fajardo-valdez-2024 entry. Every model, threshold and reading is the
one of the claims file's criteria ("shared score models", open details 1 to 4), which cite the paper."""
import numpy as np
from scipy import stats
from scipy.optimize import linear_sum_assignment

import tle_fmri as T
import tle_stats as S

N = len(T.NODES)
PAIRS = np.column_stack(np.triu_indices(N, 1))
EDGES = [f"{T.NODES[a]}-{T.NODES[b]}" for a, b in PAIRS]
IX = {e: i for i, e in enumerate(EDGES)}
DMN = PAIRS < 8
KIND = np.where(DMN.all(1), "DMN", np.where(~DMN.any(1), "TPN", "DMN-TPN"))

FIG3 = {"DMN": "C.HIPP-I.HIPP C.HIPP-I.MTG C.HIPP-PCC I.HIPP-C.MTG I.HIPP-VmPFC C.MTG-I.MTG".split(),
        "TPN": "PCG-I.INS PCG-C.INS PCG-C.SMG I.INS-C.INS I.INS-C.SMG".split()}
# the 53 pairs of S4C Fig and the 8 of S4D Fig, as the claims file's opening comment lists them
GLM53 = """AMI: C.HIPP-I.HIPP 0.46, C.INS-C.FP 0.41, C.MTG-I.MTG 0.41, I.HIPP-C.INS -0.37, I.HIPP-C.SMG -0.41, I.HIPP-I.MTG 0.38, I.HIPP-I.PrG -0.39, I.HIPP-I.SMG -0.48, I.INS-C.FP 0.37, I.INS-I.SMG 0.39, I.MTG-TO-C.PrC 0.39, I.MTG-TO-I.SMG 0.47, PCC-I.INS -0.39, PCG-C.INS 0.47, PCG-I.INS 0.47
[... 325 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/fajardo-valdez-2024/tle_stats.py; wc claims/fajardo-valdez-2024.yaml; nproc; free -g
```

```
"""Statistics for the fajardo-valdez-2024 entry: the parts of NBS, FSL FEAT, FLAME 1, cluster and randomise
that the paper used, written in numpy and numba because that software cannot be pip-installed.

- nbs: Zalesky et al. (2010), the toolbox the paper names; one-sided, t > 2.1, 5000 permutations, component
  size by extent or intensity (criterion, open detail 4).
- first_level: stage regressors with FSL's gamma response (mean lag 6 s, sd 3 s), AR(1) prewhitening in
  place of FILM (assumption, see tle_fmri.py).
- flame1: mixed effects with known first-level variances, between-subject variance at the maximum of its
  marginal posterior (Woolrich et al. 2004), t with N - p degrees of freedom turned into z.
- grf_clusters: cluster p-values by Gaussian random field theory as FSL's `cluster` computes them
  (Friston et al. 1994), z > 3.1, smoothness from the standardised residuals.
- tfce / randomise: threshold-free cluster enhancement (E = 0.5, H = 2, 6-connectivity, randomise's
  defaults) with family-wise error from the maximum over voxels.
"""
import numba as nb
import numpy as np
from scipy import ndimage, special, stats


def fdr(p):
[... 280 more lines not kept]
```

**Agent calls Bash**

```bash
cd executed/fajardo-valdez-2024; cat .clean-run.json result.json; cat > $TMPDIR/show.py <<'E'
import json,sys
n=json.load(open(sys.argv[1]))
a,b=int(sys.argv[2]),int(sys.argv[3]); src=len(sys.argv)<5 or 's' in sys.argv[4]; outp=len(sys.argv)<5 or 'o' in sys.argv[4]
for i,c in enumerate(n['cells']):
    if not a<=i<=b: continue
    print(f"=== [{i}] {c['cell_type']} {c['metadata'].get('tags','')} id={c.get('id')}")
    if src or c['cell_type']=='markdown': print(''.join(c['source']))
    if outp:
        for o in c.get('outputs',[]):
            print('--- out')
            if 'text' in o: print(''.join(o['text']))
            elif 'data' in o: print(''.join(o['data'].get('text/plain','')), list(o['data']))
            else: print(o.get('ename'),o.get('evalue'))
E
python3 $TMPDIR/show.py cognition_and_resting_state.ipynb 0 24 > $TMPDIR/c1.txt; python3 $TMPDIR/show.py cognition_and_resting_state.ipynb 25 99 > $TMPDIR/c2.txt; python3 $TMPDIR/show.py task_fmri.ipynb 0 99 > $TMPDIR/t.txt; wc -c $TMPDIR/*.txt; head -c 29000 $TMPDIR/c1.txt
```

```
{
 "entry": "fajardo-valdez-2024",
 "hash": "bb5b33749f55cf1d0b117b94f06da5b90773c3f6166a03ce526b7943b8a972f3",
 "finished": 1798847495,
 "results": [
  {
   "notebook": "cognition_and_resting_state.ipynb",
   "ok": true,
   "seconds": 4121,
   "sha256": "96b2b92b2d5a551fadf1b81296b9df3949ce825e3b2733543cc2a04f02ad5ace"
  },
  {
   "notebook": "task_fmri.ipynb",
   "ok": true,
   "seconds": 3194,
   "sha256": "05de6881af69e24788e9a6d8fd537a9c5300f713e57d541c1faf8e139d2a4ee8"
  }
 ]
}
{
[... 497 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 $TMPDIR/c1.txt | head -c 29500
```

```
2

--- out
<Figure size 900x300 with 2 Axes> ['image/png', 'text/plain']
=== [22] markdown  id=c022
**Result: partially reproduced.** In the resting-state sample (n = 46) the pattern of S2 Fig comes back in full under each of the three tests. In the
task sample (n = 49) all nine means are lower, but only five (t, Welch) or six (U) of the eight indexes survive the Bonferroni correction.
=== [23] markdown  id=c023
## Resting-state connectivity

Each run is corrected for slice timing and motion, aligned to the subject's T1, warped once to MNI152 at 2 mm (right TLE
flipped on x), smoothed by 6 mm, and cleaned with the nuisance model of the Methods. The Methods leave two things open
that change the matrices: which framewise displacement is compared with 0.25 mm, and whether the band-pass follows the
regression or is part of it. All four combinations are computed.
=== [24] code  id=c024
with_rest = [s for s in P.index[P.cognition_group_comparisons == 1]]
R = T.run_all(T.rest_subject, [(s, files, P.TLEside[s] == "Right-TLE") for s in with_rest])
print(f"{len(R)} resting runs processed; {(time.time() - started) / 60:.0f} min since the start")
--- out
53 resting runs processed; 41 min since the start
```

**Agent calls Bash**

```bash
head -c 29500 $TMPDIR/c2.txt
```

```
=== [25] code  id=c025
L = [s for s in with_rest if P.rs_analysis_fc_conition[s] == 1]
D = P.loc[L]
g = (D.Group == "Patient").astype(int).values
Y = D[T.SCORES].astype(float).values
mo = pd.DataFrame({s: {"in sample": s in L, "volumes": R[s]["m"]["n_vol"], "FD Power": R[s]["m"]["power"].mean(), "FD Jenkinson": R[s]["m"]["jen"].mean(),
                       "kept, Power": (R[s]["m"]["power"] <= .25).sum(), "kept, Jenkinson": (R[s]["m"]["jen"] <= .25).sum(),
                       "T1 fit r": R[s]["r"]} for s in with_rest}).T
print("The paper left out 2 of these 53 for signal dropout and 5 for under 120 volumes at FD <= 0.25:")
print(mo[~mo["in sample"].astype(bool)].to_string())
for k in ("kept, Power", "kept, Jenkinson"):
    print(f"under 120 {k}: {list(mo.index[mo[k] < 120])}; of these in the sample: {[s for s in mo.index[mo[k] < 120] if s in L]}")
print("sample:", len(L), "| median mean FD (Power), controls and TLE:", *[round(float(np.median(mo.loc[[s for s, q in zip(L, g) if q == k], 'FD Power'].astype(float))), 3) for k in (0, 1)],
      "| T1 to template r, min and median:", round(mo["T1 fit r"].astype(float).min(), 2), round(mo["T1 fit r"].astype(float).median(), 2))
--- out
The paper left out 2 of these 53 for signal dropout and 5 for under 120 volumes at FD <= 0.25:
      in sample volumes  FD Power FD Jenkinson kept, Power kept, Jenkinson  T1 fit r
27872     False     130  0.520995     0.314264          29              68  0.822839
27934     False     130  0.248482     0.128342         111             122  0.842101
27974     False     130  0.281605     0.165912          57             108  0.857765
[... 372 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29501 $TMPDIR/c2.txt | head -c 29500
```

```
pend({"matrices": k[0], "onset as": onset, "controls": control, "in all 7": on.all(0).sum(),
                         "n": min(v[2].sum() for v in ps.values()), **{f"FDR {a}": (S.fdr(v[0]) < .05).sum() for a, v in ps.items()},
                         "min FDR p, 6 models": min(S.fdr(ps[a][0]).min() for a in list(ps)[1:])})
print("edges at p < 0.05 in all seven models, and edges passing FDR in each:")
print(pd.DataFrame(rows).round(3).to_string(index=False))
on = passes[T.MAIN, "onset", "zero"]
print("edges in all seven (onset zero in controls):", [Q.EDGES[i] for i in np.flatnonzero(on.all(0))])
print("the same with the authors' matrices:", [Q.EDGES[i] for i in np.flatnonzero(passes["authors", "onset", "zero"].all(0))])


def nbs_cov(x, onset, control, k):
    rng = np.random.default_rng(seed(claim, k))
    out = {}
    for a, c in list(Q.covariate_models(D, onset, control).items())[1:]:
        best = [min(((pe, pi, len(e)) for e, pe, pi in Q.nbs_group(x, g, rng, s_, cov=c)), key=lambda q: q[1], default=(1, 1, 0)) for s_ in (1, -1)]
        out[a] = (min(b[0] for b in best), min(b[1] for b in best))
    return out


print("\nsmallest NBS p (extent, intensity) in the six models with covariates, both directions:")
[... 392 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29500 $TMPDIR/t.txt
```

```
=== [0] markdown  id=c000
# Sternberg task fMRI: Fajardo-Valdez et al. (2024) from ds004469

Paper: Fajardo-Valdez A, Camacho-Téllez V, Rodríguez-Cruces R, García-Gomar ML, Pasaye EH, Concha L (2024).
Functional correlates of cognitive performance and working memory in temporal lobe epilepsy: Insights from
task-based and resting-state fMRI. *PLOS ONE*.
[doi:10.1371/journal.pone.0295142](https://doi.org/10.1371/journal.pone.0295142). The claims file was written from
the version of record in PubMed Central (PMC10936866), its figures and supporting figures, and the paper's repository.

Dataset: [OPENNEURO:ds004469](https://openneuro.org/datasets/ds004469/versions/1.2.0), snapshot 1.2.0,
doi:10.18112/openneuro.ds004469.v1.2.0, for the reasons given in `cognition_and_resting_state.ipynb`. The events files and
task images are the same in 1.1.3, the snapshot the paper cites.

Outside inputs: The FSL MNI152 template and Harvard-Oxford atlas (TemplateFlow, fixed object versions). From the paper's
repository at commit `d853302`, the retention map, whose local maxima are one reading of where the regions lie, and the
maps of S5 Fig, shown for reference.

| Claims | Status |
|---|---|
| Retention activity (Figure 5B), group differences in regions (Figure 5C, 3 claims) | tested here |
[... 372 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29501 $TMPDIR/t.txt | head -c 29500
```

```
)
        for term in ("glm", "int"):
            for j, s in enumerate(T.SCORES):
                SM[(*k, w, term, s)] = K.score_map(MAPS[k]["c"][cog][:, ms[M]], Yc[:, j], gc, ms, term)


def cluster_table(term, scores=T.SCORES):
    rows = []
    for (a, b, w, tm, s), (z, lab, cl) in SM.items():
        if tm == term and s in scores:
            for i, n, p, pk in cl:
                v = lab == i
                rows.append((a, b, w, s, n, p, T.nib.affines.apply_affine(AF, pk).astype(int).tolist(), z[pk], int((v & np.isin(AT, K.I_PARIETAL)).sum()), int((v & np.isin(AT, K.C_PARIETAL)).sum())))
    return pd.DataFrame(rows, columns=["smoothing", "load", "searched", "score", "voxels", "p", "peak", "z", "in I. parietal", "in C. parietal"])


def at_point(xyz, score, k):
    q, n = K.roi_mean(MAPS[k]["c"][cog], xyz, M, AF)
    y = Yc[:, T.SCORES.index(score)]
    return q, y, [stats.pearsonr(q[u], y[u]) for u in (np.ones(len(y), bool), gc == 0, gc == 1)]
[... 232 more lines not kept]
```

**Agent calls Bash**

```bash
cd  tail -c +59001 $TMPDIR/c2.txt
```

```
=== [62] markdown  id=c062
**Result: not reproduced.** Six pairs pass where the paper has eight, and two of them are among its eight. About ten are expected by chance. The authors' matrices return the eight pairs exactly.
=== [63] markdown  id=c063
> At the edges with a group interaction, connectivity correlates with cognitive scores in TLE patients and not in healthy
> subjects.
=== [64] code ['claim:fig4b-correlated-in-tle-only'] id=c064
for k in READ:
    a = anc_table(k)
    print(f"{k}: significant in TLE {(a['p TLE'] < .05).sum()} of 8, in controls {(a['p controls'] < .05).sum()}; C.HIPP-I.FP with VWMI, TLE r = {a['r TLE'][1]:.2f}; PCC-C.POS with VWMI, TLE r = {a['r TLE'][6]:.2f}")
f = Q.pairs_found(mm, "int")
v = [(e, s, stats.pearsonr(main[g == 1, Q.IX[e]], Y[g == 1, T.SCORES.index(s)])[1] < .05, stats.pearsonr(main[g == 0, Q.IX[e]], Y[g == 0, T.SCORES.index(s)])[1] < .05) for e, s in f]
print(f"variant, over the {len(v)} pairs found here: significant in TLE {sum(q[2] for q in v)}, in controls {sum(q[3] for q in v)}")
fig, ax = plt.subplots(figsize=(7, 3))
yy = np.arange(8)[::-1]
ax.axvspan(-.433, .433, color="#f0f0f0", zorder=0)
for col, c, m_ in (("controls", CTL, "o"), ("TLE", TLE, "o")):
    ax.scatter(anc[f"r {col}"], yy, color=c, s=40, label=f"{col}, here")
    ax.scatter(anc[f"paper r, {col}"], yy, facecolors="none", edgecolors=c, s=60, label=f"{col}, paper")
ax.axvline(0, color=REF, lw=.8)
ax.set_yticks(yy, anc["edge"] + ", " + anc["score"], fontsize=8)
[... 335 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "open detail\|OPEN\|shared" -i claims/fajardo-valdez-2024.yaml | head -80; sed -n 1,210p claims/fajardo-valdez-2024.yaml
```

```
3:# resting-state fMRI", PLOS ONE, doi:10.1371/journal.pone.0295142, on OPENNEURO:ds004469.
45:# SHARED RESTING-STATE METHOD, cited as "the shared RS method" (Methods, Resting-state fMRI
58:# SHARED SCORE MODELS, cited as "the shared score models" (Methods, Association between
63:# SHARED TASK METHOD, cited as "the shared task method" (Methods, General linear model of fMRI
71:# DETAILS THE PAPER LEAVES OPEN, with the readings its text allows.
265:    The shared RS method, then NBS for controls > patients over the 21 nodes, initial threshold t >
267:    analysis). Open details 1 (FC scale) and 4 (component size) give the readings. Whether NBS was
334:    The shared RS method, then a two-tailed Student's t-test per edge with FDR at p < 0.05 over the 210
335:    edges (Methods, Functional connectivity and network analysis; open details 1 and 3). Reproduced
355:    The shared RS method, then per edge the group term at uncorrected p < 0.05 in the seven linear
358:    sclerosis; and with onset years and both volumes. Three details are open. (1) The onset value given to controls.
367:    Fig's labels cannot be used to name them (see the opening comment).
389:    The shared RS method and the GLM of the shared score models for 210 edges and nine indexes, FC
390:    term at p < 0.0055. Open details 1 (F1, F2) and 2 (G1, G2; G3 a variant) give the readings.
392:    opening comment are among those found with the same sign. Partially reproduced when at least half
429:    The shared RS method, then Pearson's correlation over the 46 participants (Figure 4 legend, which
430:    gives Pearson coefficients and FC as Fisher's z; r is the second reading, open detail 1).
443:    The shared RS method and the GLM of the shared score models for C.HIPP-I.HIPP and DMI, FC term at
444:    p < 0.0055, with the readings of open details 1 and 2, and Pearson's r over the 46 participants
483:    "Most" is more than half. What is counted is open. Readings are (a) distinct edges that belong to
[... 227 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import yaml
c=yaml.safe_load(open('claims/fajardo-valdez-2024.yaml'))
for x in c['claims']:
    if x['id'].startswith(('fig3','s3','fig5','fig6','contra','pcc','fig4a-sign','inter')):
        print('##',x['id'],'\n  ',x['criterion'],'\n   EXP',x.get('expected'))
E
date -u
```

```
## fig3-nbs-dmn-decrease 
   The shared RS method, then NBS for controls > patients over the 21 nodes, initial threshold t > 2.1, 5000 permutations, component p < 0.05 (Methods, Functional connectivity and network analysis). Open details 1 (FC scale) and 4 (component size) give the readings. Whether NBS was run on the whole matrix or within each network is not said; the whole matrix is the plain reading, and the three blocks run apart is a second. Reproduced when a significant component made of DMN nodes contains at least five of the six nodes named. Partially reproduced when a significant component contains three or four of them, or when it also joins TPN nodes. The edges found are shown beside the six of Figure 3A: C.HIPP-I.HIPP, C.HIPP-I.MTG, C.HIPP-PCC, I.HIPP-C.MTG, I.HIPP-VmPFC and C.MTG-I.MTG. 
   EXP None
## fig3-nbs-tpn-decrease 
   As fig3-nbs-dmn-decrease, with the same readings, for the component made of TPN nodes. Reproduced when a significant component of TPN nodes contains at least three of the four nodes named (I.INS, C.INS, PCG, C.SMG). Partially reproduced when it contains two, or when these nodes fall in a significant component that also joins DMN nodes. The edges found are shown beside the five of Figure 3A: PCG-I.INS, PCG-C.INS, PCG-C.SMG, I.INS-C.INS and I.INS-C.SMG. 
   EXP None
## fig3-nbs-dmn-tpn-anticorrelation-lost 
   As fig3-nbs-dmn-decrease, with the same readings, for controls < patients (Methods test both directions). Reproduced when a significant component of DMN-TPN edges includes I.HIPP and I.MTG, and over its edges the mean FC of controls is below zero and that of TLE patients is closer to zero or above it (Discussion, paragraph 1, "a less marked decoupling"; Figure 3E, where most TLE medians are still below zero). Partially reproduced when the component is significant with that pattern but lacks one of the two nodes. The edges found are shown beside the 14 of Figure 3A and the 15 of Figure 3E. 
   EXP None
## fig3-edges-fdr 
   T
[... 44 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -i "framewise\|C-PAC\|CPAC\|band-pass\|bandpass\|spike\|high-pass\|high pass" paper/*.txt | cut -c1-1800
nproc; cat /proc/cpuinfo | grep "model name" | head -1
cd $TMPDIR; git ls-remote --tags https://github.com/FCP-INDI/C-PAC 2>&1 | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n 1,80p tools/entry.py; ls -la executed/fajardo-valdez-2024/.venv/bin | head -20; git status --short | head; git check-ignore executed
```

```
"""Lock, check and run one entry. This is the whole local workflow for a deposit.

    python tools/entry.py lock  entries/<name>   # pin the environment
    python tools/entry.py check entries/<name>   # validate metadata and conventions
    python tools/entry.py check entries/*/       # the same for every entry, in one process
    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
    python tools/entry.py all   entries/<name>   # check, then run
    python tools/entry.py handover entries/<name> # the verifier's package, from the executed copies

`lock` compiles the entry's requirements.in (direct dependencies only) into
requirements.lock.txt with every version pinned.

`check` validates entry.yaml, and the claims and attempt files that mention
the entry, against the schemas, and applies the conventions that keep a result
tied to the data:

- every notebook in the directory is listed in entry.yaml, and exists;
- notebooks are committed without outputs;
- the lock file is present and newer requirements are not left unlocked;
- each notebook, or a helper it imports, names the dataset the entry uses (its identifier and version);
[... 91 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/cpac; cd $TMPDIR/cpac; B=https://raw.githubusercontent.com/FCP-INDI/C-PAC
for v in v1.1.0 v1.2.0 v1.8.1 v1.8.0 v1.5.0; do for p in CPAC/resources/configs/pipeline_config_default.yml configs/default_pipeline.yml configs/pipeline_config_template.yml CPAC/resources/configs/pipeline_config_template.yml CPAC/nuisance/nuisance.py; do curl -sf $B/$v/$p -o $v-$(basename $p) && echo $v $p; done; done
for f in *yml; do echo "#### $f"; grep -n -i -A3 "FD_J\|FD_P\|fdCalc\|Jenkinson\|bandpass\|runFrequencyFiltering\|spikeThreshold\|fd_calc\|Censor" $f | cut -c1-200| head -70; done
```

**Agent calls Bash**

```bash
cd $TMPDIR/cpac; for f in *nuisance.py; do echo "#### $f"; grep -n -i "bandpass\|passband\|3dTproject\|ideal" $f | head -60; done
```

```
v1.1.0 CPAC/resources/configs/pipeline_config_template.yml
v1.1.0 CPAC/nuisance/nuisance.py
v1.2.0 CPAC/resources/configs/pipeline_config_template.yml
v1.2.0 CPAC/nuisance/nuisance.py
v1.8.1 CPAC/nuisance/nuisance.py
v1.8.0 CPAC/nuisance/nuisance.py
v1.5.0 CPAC/resources/configs/pipeline_config_template.yml
v1.5.0 CPAC/nuisance/nuisance.py
#### v1.1.0-pipeline_config_template.yml
335:# Options: ['Jenkinson'] or ['Power']
336:fdCalc :  ['Jenkinson']
337-
338-
339-# (Motion Spike De-Noising only) Specify the maximum acceptable Framewise Displacement (FD) in millimeters.
--
341:spikeThreshold : [0.5]
342-
343-
344-# (Motion Spike De-Noising only) Number of volumes to de-spike or scrub preceding a volume with excessive FD.
--
[... 38 more lines not kept]
```

```
#### v1.1.0-nuisance.py
10:def bandpass_voxels(realigned_file, bandpass_freqs, sample_period=None):
12:    Performs ideal bandpass filtering on each voxel time-series.
18:    bandpass_freqs : tuple
19:        Tuple containing the bandpass frequencies. (LowCutoff_HighPass HighCutoff_LowPass)
26:    bandpassed_file : string
31:    def ideal_bandpass(data, sample_period, bandpass_freqs):
39:        LowCutoff, HighCutoff = bandpass_freqs
84:        Y_bp[:, j] = ideal_bandpass(Yc[:, j], sample_period, bandpass_freqs)
89:    bandpassed_file = os.path.join(os.getcwd(),
90:                                   'bandpassed_demeaned_filtered.nii.gz')
91:    img.to_filename(bandpassed_file)
93:    return bandpassed_file
#### v1.2.0-nuisance.py
11:def bandpass_voxels(realigned_file, bandpass_freqs, sample_period=None):
13:    Performs ideal bandpass filtering on each voxel time-series.
19:    bandpass_freqs : tuple
20:        Tuple containing the bandpass frequencies. (LowCutoff_HighPass HighCutoff_LowPass)
27:    bandpassed_file : string
32:    def ideal_bandpass(data, sample_period, bandpass_freqs):
[... 94 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/cpac; B=https://raw.githubusercontent.com/FCP-INDI/C-PAC
curl -sf $B/v1.1.0/CPAC/pipeline/cpac_pipeline.py -o p110.py; grep -n -i "nuisanceBandpass\|bandpass_voxels\|runFrequencyFiltering\|frequency_filter\|runNuisance" p110.py | head -40
for v in v1.8.1 v1.8.0; do for p in CPAC/resources/configs/default_pipeline.yml CPAC/resources/configs/pipeline_config_default.yml CPAC/resources/configs/pipeline_config_blank.yml CPAC/resources/configs/pipeline_config_regtest-1.yml; do curl -sf $B/$v/$p -o $v-$(basename $p) && echo got $v $p; done; done
grep -n -i -B1 -A4 "FD_J\|FD_P\|bandpass_filtering_order\|fd_calc\|Framewise\|Censor:" v1.8.1-*.yml | head -90
sed -n 330,366p v1.1.0-pipeline_config_template.yml
curl -s "https://api.github.com/repos/FCP-INDI/C-PAC/git/trees/v1.8.1?recursive=1" | grep -o '"path": "[^"]*configs[^"]*default[^"]*"'
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd entries/fajardo-valdez-2024; cat > $TMPDIR/prof.py <<'E'
import sys,time,os
sys.path.insert(0,os.getcwd())
import tle_fmri as T, tle_task as K, cProfile, pstats
files=T.list_files(); P=T.participants(files)
s='04002' if '04002' in P.index else P.index[P.task_fmri_vw==1][0]
s=[x for x in P.index[(P.task_fmri_vw==1)&(P.rs_analysis_fc_conition==1)]][0]
print(s)
for f in (T.rest_subject,K.task_subject):
    pr=cProfile.Profile(); t=time.time(); pr.enable(); f((s,files,False)); pr.disable(); print(f.__name__,time.time()-t)
    st=pstats.Stats(pr); st.sort_stats('tottime').print_stats(12); st.sort_stats('cumtime').print_stats('tle_')
E
cd entries/fajardo-valdez-2024; OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 ../../executed/fajardo-valdez-2024/.venv/bin/python $TMPDIR/prof.py 2>&1 | cut -c1-130; date -u
```

```
04013
rest_subject 77.0537371635437
         3213860 function calls (3138276 primitive calls) in 76.984 seconds

   Ordered by: internal time
   List reduced from 6144 to 12 due to restriction <12>

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
        3   36.460   12.153   36.502   12.167 executed/fajardo-valdez-2024/.venv
     1210   13.996    0.012   13.996    0.012 {built-in method scipy.ndimage._nd_image.geometric_transform}
        1    9.051    9.051    9.061    9.061 executed/fajardo-valdez-2024/.venv
     1203    3.195    0.003    3.195    0.003 {built-in method scipy.ndimage._nd_image.correlate1d}
        1    2.256    2.256   13.996   13.996 entries/fajardo-valdez-2024/tle_fm
        1    1.986    1.986   22.801   22.801 entries/fajardo-valdez-2024/tle_fm
     8124    1.253    0.000    1.253    0.000 {method 'read' of '_ssl._SSLSocket' objects}
        1    0.898    0.898    2.939    2.939 entries/fajardo-valdez-2024/tle_fm
        4    0.809    0.202    0.964    0.241 executed/fajardo-valdez-2024/.venv
        6    0.642    0.107    0.642    0.107 {method 'decompress' of 'zlib.Decompress' objects}
     7145    0.576    0.000    1.397    0.000 {method 'read' of '_io.BufferedReader' objects}
        1    0.510    0.510    0.574    0.574 executed/fajardo-valdez-2024/.venv
[... 86 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/fajardo-valdez-2024; cat > $TMPDIR/par.py <<'E'
import sys,time,os
sys.path.insert(0,os.getcwd())
if __name__=='__main__':
    import tle_fmri as T
    files=T.list_files(); P=T.participants(files)
    L=list(P.index[P.rs_analysis_fc_conition==1])[:4]
    t=time.time(); T.run_all(T.rest_subject,[(s,files,False) for s in L]); print('4 subjects, 4 procs',time.time()-t, os.environ.get('OPENBLAS_NUM_THREADS'))
E
PY=../../executed/fajardo-valdez-2024/.venv/bin/python
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 $PY $TMPDIR/par.py
lscpu | grep -i "thread\|core\|L2\|L3"
```

```
4 subjects, 4 procs 114.02360844612122 1
Model name:                              AMD EPYC 9V74 80-Core Processor
Thread(s) per core:                      2
Core(s) per socket:                      2
L2 cache:                                2 MiB (2 instances)
L3 cache:                                32 MiB (1 instance)
```

**Agent calls Bash**

```bash
cd entries/fajardo-valdez-2024; cat > $TMPDIR/patch1.py <<'E'
p='tle_stats.py'; s=open(p).read()
new='''@nb.njit(cache=False, nogil=True)
def tfce_max(t, nei, order, n_pos):
    """Largest value of `tfce` over the voxels, without the map. All members of a set gain the same from the
    time they are joined, so each set needs to carry only the largest sum among its members."""
    v = len(t)
    par = np.full(v, -1, np.int32)
    size = np.zeros(v, np.int32)
    last = np.zeros(v)
    best = np.zeros(v)
    for k in range(n_pos):
        i = order[k]
        h = t[i]
        h3 = h * h * h
        par[i], size[i], last[i] = i, 1, h3
        b = i
        for m in range(6):
            j = nei[i, m]
            if j < 0 or par[j] < 0:
                continue
            a = j
            while par[a] != a:
                par[a] = par[par[a]]
                a = par[a]
            if a == b:
                continue
            best[a] += np.sqrt(size[a]) * (last[a] - h3) / 3
            best[b] += np.sqrt(size[b]) * (last[b] - h3) / 3
            last[a] = last[b] = h3
            if size[a] < size[b]:
                a, b = b, a
            par[b] = a
            size[a] += size[b]
            best[a] = max(best[a], best[b])
            b = a
    top = 0.
    for k in range(n_pos):
        i = order[k]
        if par[i] == i:
            top = max(top, best[i] + np.sqrt(size[i]) * last[i] / 3)
    return top


def _order(t):
    """Voxels with t > 0 from high to low, in 65535 steps of the maximum: an integer radix sort, several times
    faster than a float sort."""
    pos = np.flatnonzero(t > 0)
    q = (65535 - np.ceil(t[pos] * (65535 / t[pos].max()))).astype(np.uint16) if len(pos) else pos
    return pos[np.argsort(q, kind="stable")]


def tfce_map(t, nei):
    o = _order(t)
    return tfce(t.astype(np.float64), nei, o, len(o)) if len(o) else np.zeros(len(t))


'''
a=s.index('def tfce_map(t, nei):'); b=s.index('def randomise(')
s=s[:a]+new+s[b:]
s=s.replace('''        mx[i] = tfce_map(tp, nei).max(), tfce_map(-tp, nei).max()
''','''        for j, u in enumerate((tp, -tp)):
            o = _order(u)
            mx[i, j] = tfce_max(u.astype(np.float64), nei, o, len(o))
''')
open(p,'w').write(s)
E
python3 $TMPDIR/patch1.py
cat > $TMPDIR/tf.py <<'E'
import os,sys,time; sys.path.insert(0,os.getcwd())
import numpy as np, tle_stats as S
from scipy import ndimage
rng=np.random.default_rng(0)
g3=np.stack(np.meshgrid(*[np.linspace(-1,1,n) for n in (91,109,91)],indexing='ij'),-1); mask=((g3)**2).sum(-1)<.55
print(mask.sum()); nei=S.neighbours(mask)
t=np.stack([ndimage.gaussian_filter(rng.normal(size=mask.shape),2)[mask] for _ in range(6)]); t/=t.std()
S.tfce_map(t[0],nei); o=S._order(t[0]); S.tfce_max(t[0],nei,o,len(o))
a=time.time(); A=[S.tfce_map(x,nei).max() for x in t]; b=time.time()
B=[]
for x in t: o=S._order(x); B.append(S.tfce_max(x,nei,o,len(o)))
c=time.time(); print('map ms',(b-a)/6*1e3,'max ms',(c-b)/6*1e3); print('largest relative difference',np.abs(np.array(A)/np.array(B)-1).max())
for tp in t[:1]:
    q=time.time(); [S._order(tp) for _ in range(10)]; print('order ms',(time.time()-q)*100)
# tiny brute force
m=np.ones((7,7,7),bool); n2=S.neighbours(m); x=ndimage.gaussian_filter(rng.normal(size=m.shape),1)[m]; x/=x.std()
hs=np.linspace(0,x.max(),20001)[1:]; dh=hs[0]; out=np.zeros(len(x)); st=ndimage.generate_binary_structure(3,1)
for h in hs-dh/2:
    l,k=ndimage.label(x.reshape(m.shape)>h,st); sz=np.bincount(l.ravel()); sz[0]=0; out+=np.sqrt(sz[l.ravel()])*h*h*dh
o=S._order(x); print('brute',out.max(),'fast',S.tfce_max(x,n2,o,len(o)))
E
OPENBLAS_NUM_THREADS=1 ../../executed/fajardo-valdez-2024/.venv/bin/python $TMPDIR/tf.py; date -u
```

```
186769
map ms 9.975075721740723 max ms 6.136894226074219
largest relative difference 3.0309088572266774e-14
order ms 0.7894754409790039
brute 7.515412111339127 fast 7.515576940216501
Sat Jan  2 00:31:57 UTC 2027
```

**Agent calls Bash**

```bash
cd entries/fajardo-valdez-2024; cat > $TMPDIR/rd.py <<'E'
import os,sys,time; sys.path.insert(0,os.getcwd())
import numpy as np, tle_stats as S, tle_rest as Q, tle_fmri as T
from scipy import ndimage
rng=np.random.default_rng(0)
g3=np.stack(np.meshgrid(*[np.linspace(-1,1,n) for n in (91,109,91)],indexing='ij'),-1); mask=((g3)**2).sum(-1)<.62
y=np.stack([ndimage.gaussian_filter(rng.normal(size=mask.shape).astype(np.float32),2)[mask] for _ in range(46)])
g=np.r_[np.zeros(25,int),np.ones(21,int)]
jobs=[('a','r',1,400),('a','r',2,400),('a','r',3,400),('a','r',4,400)]
t=time.time(); o=Q.seed_tests({'a':y},g,mask,jobs); print(mask.sum(), '1600 perms, 4 procs', time.time()-t, 's', [v[2] for v in o.values()])
E
OPENBLAS_NUM_THREADS=1 ../../executed/fajardo-valdez-2024/.venv/bin/python $TMPDIR/rd.py; date -u
```

```
223661 1600 perms, 4 procs 16.657198905944824 s [[0.2475, 0.205], [0.29, 0.1975], [0.2875, 0.2275], [0.2875, 0.205]]
Sat Jan  2 00:32:23 UTC 2027
```

**Agent calls Bash**

```bash
cd entries/fajardo-valdez-2024; cat > $TMPDIR/patch2.py <<'E'
def sub(p, pairs):
    s=open(p).read()
    for a,b in pairs:
        assert s.count(a)==1,(p,s.count(a),a[:70]); s=s.replace(a,b)
    open(p,'w').write(s)

sub('tle_fmri.py',[
('''os.environ.setdefault("ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS", "1")
''','''# one thread for each of the four processes; import this module before numpy, or its library keeps four
for _v in ("ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS", "OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
'''),
('''# The Methods do not say which FD definition flags a volume, nor whether the band-pass is a step after the
# regression or part of it. All four combinations are run. "jenkinson" (regression, then filter; Jenkinson's FD,
# C-PAC's own measure) is the main one: of the four it comes closest to the authors' published matrices,
# a comparison that uses no score and no group label.
''','''# The Methods do not say which FD definition flags a volume, nor whether the band-pass is a step after the
# regression or part of it (they list it in the nuisance matrix). All four combinations are run, and every claim
# is shown under each. ASSUMPTION: "jenkinson" (Jenkinson's FD; regression, then filter) is the main one, because
# the Methods say C-PAC was "set with the default parameters with minimal adjustments", and these are C-PAC's
# defaults: `fdCalc : ['Jenkinson']` in CPAC/resources/configs/pipeline_config_template.yml of v1.1.0 and v1.2.0,
# and the band-pass node that takes the residuals of the regression in CPAC/pipeline/cpac_pipeline.py of v1.1.0
# (`frequency_filter`; `bandpass_filtering_order: 'After'` in v1.8.1). The paper names version 1.1.8, which is not
# among the tags of github.com/FCP-INDI/C-PAC. The authors' matrices do not decide between the two FD definitions.
'''),
('''    """ROI correlation matrices under each pipeline reading and the seed maps of the main one."""
''','''    """ROI correlation matrices and seed maps (seeds x brain voxels) under each pipeline reading."""
'''),
('''    x = rest_confounds(vox, grid, wm, csf, motion, PIPES[MAIN][1])
    res = clean(sm[inb], x.astype(np.float32), PIPES[MAIN][0])
    seeds = corr_rows(clean(rt, x, PIPES[MAIN][0])[[NODES.index(s) for s in SEEDS]].astype(np.float32), res)
    signal = np.array([vox[r].mean() for r in roi]) / vox[inb].mean()
    return dict(fc=fc, seeds=seeds.astype(np.float32), signal=signal)
''','''    seeds = {}
    for k, (o, fd) in PIPES.items():
        x = rest_confounds(vox, grid, wm, csf, motion, fd)
        res = clean(sm[inb], x.astype(np.float32), o)
        seeds[k] = corr_rows(clean(rt, x, o)[[NODES.index(s) for s in SEEDS]].astype(np.float32), res).astype(np.float32)
    return dict(fc=fc, seeds=seeds)
'''),
('''def smooth(vox, grid, fwhm):
''','''def native_hippocampi(pts, tpl):
    """Volume (mm^3) in the subject's own T1 of the template's left and right hippocampus (Harvard-Oxford 9 and
    19), from the Jacobian of the MNI to T1 coordinates. Left and right are those of the image before any flip."""
    j = np.stack(np.gradient(pts, 2.0, axis=(0, 1, 2)), -1)
    d = np.abs(np.linalg.det(j)) * 8
    return float(d[tpl["sub"] == 9].sum()), float(d[tpl["sub"] == 19].sum())


def epi_check(vox, grid, anat, tpl, flip):
    """How well the mean EPI sits on the subject's T1, both on the MNI grid: the share of the EPI's variance that
    30 levels of T1 intensity explain (the correlation ratio), with the EPI in place and moved by 1 to 3 voxels
    along each axis, and one axial and one sagittal slice of both images to look at."""
    w = anat["warped"][::-1] if flip else anat["warped"]
    v = np.zeros(grid.shape, np.float32)
    v[grid] = vox.mean(1)
    m = ndimage.binary_erosion(tpl["mask"], iterations=2)
    b = np.digitize(w[m], np.percentile(w[m], np.linspace(0, 100, 31)[1:-1]))
    n = np.bincount(b, minlength=30)

    def ratio(y):
        y = np.minimum(y, np.percentile(y, 99)).astype(float)
        mu = np.bincount(b, y, minlength=30) / n
        return float((n * (mu - y.mean()) ** 2).sum() / ((y - y.mean()) ** 2).sum())
    out = {(a, s): ratio(np.roll(v, s, a)[m]) for a in range(3) for s in (-3, -2, -1, 1, 2, 3)}
    return dict(here=ratio(v[m]), moved=out, epi=(v[:, :, 40].copy(), v[40].copy()), t1=(w[:, :, 40].copy(), w[40].copy()))


def smooth(vox, grid, fwhm):
'''),
('''    return dict(t1=t1, brain=brain, pts=pts, warped=warped, r_t1=float((x[m] * y[m]).mean()))
''','''    return dict(t1=t1, brain=brain, pts=pts, warped=warped, r_t1=float((x[m] * y[m]).mean()), hipp=native_hippocampi(pts, tpl))
'''),
('''    return sub, dict(rest_measures(vox, grid, wm, csf, motion, tpl), m=motion, r=anat["r_t1"])
''','''    return sub, dict(rest_measures(vox, grid, wm, csf, motion, tpl), m=motion, r=anat["r_t1"], hipp=anat["hipp"],
                     fit=epi_check(vox, grid, anat, tpl, flip))
'''),
])

sub('tle_task.py',[
('''  three stages minus the three loads. With no difference between loads the minimum-norm solution takes one
  sixth of the sum of the stage effects from each of them, so retention becomes 5/6 retention - 1/6 encoding
  - 1/6 retrieval. Computed as that contrast; the differences between loads are the part that is missing.
''','''  three stages minus the three loads. With no difference between loads the minimum-norm solution takes one
  sixth of the sum of the stage effects from each of them, so retention becomes 5/6 retention - 1/6 encoding
  - 1/6 retrieval. That holds for FEAT's regressors, which are boxcars of height 1 convolved with the response.
  `design` scales each to a largest value of 1, so `contrasts` carries the weights over to that scale, and
  `d1_check` compares them with the pseudo-inverse of the six-regressor model. The differences between loads
  are the part that is missing.
'''),
('''CONS = {"D2": (0, 1, 0), "D1": (-1 / 6, 5 / 6, -1 / 6)}
''','''CONS = ("D2", "D1")
STAGES = ("Coding", "Retention", "Test")
'''),
('''def design(events, n, motion, pcs, cutoff):
    """Design matrix; the three stage regressors first, each scaled so that its largest value is 1, which
    makes a coefficient the height of the response."""
    cols = []
    for k in ("Coding", "Retention", "Test"):
        e = events[events.trial_type == k]
        r = S.gamma_regressor(e.onset.values, e.duration.values, n)
        cols.append(r / r.max())
    x = np.column_stack(cols + [motion["par"], pcs, S.cosines(n, cutoff)])
    c = x[:, 3:] - x[:, 3:].mean(0)
    return np.column_stack([x[:, :3], c / c.std(0), np.ones(n)])
''','''def stage_regressors(events, n, shift=0.0):
    """Encoding, retention and retrieval as unit boxcars convolved with the gamma response; the events can be
    moved by `shift` seconds."""
    cols = []
    for k in STAGES:
        e = events[events.trial_type == k]
        cols.append(S.gamma_regressor(np.maximum(e.onset.values + shift, 0), e.duration.values, n))
    return np.column_stack(cols)


def contrasts(height):
    """Weights on the three height-scaled stage regressors: D2, D1, and encoding and retrieval alone. A
    coefficient of a regressor divided by its height h is h times that of the unscaled one, so the D1 weights w of
    the unscaled regressors become w / h, times the height of retention to give percent at the peak as D2 does."""
    d1 = np.array([-1, 5, -1]) / 6 / height * height[1]
    return np.array([(0, 1, 0), d1, (1, 0, 0), (0, 0, 1)], float)


def d1_check(events, n, rng):
    """Retention coefficient of a noise-free signal without load differences, from the pseudo-inverse of the six
    unscaled regressors (loads over the whole trial, drawn at random, four trials each) and from `contrasts`."""
    r = stage_regressors(events, n)
    on = events[events.trial_type == "Coding"].onset.values
    load = rng.permutation(np.repeat([0, 1, 2], len(on) // 3))
    end = events[events.trial_type == "Test"]
    dur = (end.onset + end.duration).values - on
    ld = np.column_stack([S.gamma_regressor(on[load == k], dur[load == k], n) for k in range(3)])
    y = r @ rng.normal(size=3) + 1
    six = np.linalg.pinv(np.column_stack([r, ld, np.ones(n)]), rcond=1e-3) @ y
    h = r.max(0)
    three = np.linalg.pinv(np.column_stack([r / h, np.ones(n)])) @ y
    return float(six[1] * h[1]), float(contrasts(h)[1] @ three[:3]), float(np.dot([-1 / 6, 5 / 6, -1 / 6], three[:3]))


def nuisance(n, motion, pcs, cutoff):
    c = np.column_stack([motion["par"], pcs, S.cosines(n, cutoff)])
    c = c - c.mean(0)
    return np.column_stack([c / c.std(0), np.ones(n)])


def design(events, n, motion, pcs, cutoff):
    """Design matrix and the heights of the stage regressors. They come first, each scaled so that its largest
    value is 1, which makes a coefficient the height of the response."""
    r = stage_regressors(events, n)
    h = r.max(0)
    return np.column_stack([r / h, nuisance(n, motion, pcs, cutoff)]), h


SHIFTS = np.arange(-10, 11)
CLOCK = {"visual (intracalcarine)": (47, 48), "sensorimotor (pre- and postcentral)": (13, 14, 33, 34)}


def clock_check(vox, grid, tpl, events, motion, pcs):
    """Share of the variance left by the nuisance terms that the stage regressors explain in the mean signal of
    two regions, with the events moved by each of SHIFTS seconds (regions x shifts)."""
    n = vox.shape[1]
    c = nuisance(n, motion, pcs, 100)
    y = np.column_stack([vox[(np.isin(tpl["cort"], lb) & tpl["mask"])[grid]].mean(0) for lb in CLOCK.values()])
    rss = lambda x: ((y - x @ (np.linalg.pinv(x) @ y)) ** 2).sum(0)
    r0 = rss(c)
    return np.column_stack([1 - rss(np.column_stack([stage_regressors(events, n, s), c])) / r0 for s in SHIFTS])
'''),
('''    """Percent signal change and its variance (contrasts x brain voxels) for each model."""
''','''    """Percent signal change and its variance (contrasts x brain voxels) for each model; encoding and retrieval
    alone are kept for the first model only."""
'''),
('''        x = design(events, n, motion, pcs, cutoff)
        con = np.zeros((len(CONS), x.shape[1]))
        con[:, :3] = list(CONS.values())
''','''        x, h = design(events, n, motion, pcs, cutoff)
        w = contrasts(h)[:4 if name == "S1" else 2]
        con = np.column_stack([w, np.zeros((len(w), x.shape[1] - 3))])
'''),
('''    out["cover"] = mean > 0.2 * np.percentile(mean, 75)
''','''    out["cover"] = mean > 0.2 * np.percentile(mean, 75)
    out["edge"] = mean == 0  # outside the slices, as opposed to a weak signal
    out["clock"], out["heights"] = clock_check(vox, grid, tpl, events, motion, pcs), h
'''),
('''    return sub, dict(task_measures(vox, grid, wm, csf, motion, tpl, events), m=motion, r=anat["r_t1"])
''','''    return sub, dict(task_measures(vox, grid, wm, csf, motion, tpl, events), m=motion, r=anat["r_t1"], hipp=anat["hipp"],
                     fit=T.epi_check(vox, grid, anat, tpl, flip))
'''),
('''    """Voxelwise z of a score model on BOLD c: `glm` is the BOLD slope adjusted for group, `int` the slope in
    TLE minus the slope in controls. Smoothness from the residuals of BOLD on the same terms."""
''','''    """Voxelwise z of a score model on BOLD c: `glm` is the BOLD slope adjusted for group (reading G2), `glm1` BOLD
    entered before group (G1, sequential F with the sign of the slope), `int` the slope in TLE minus the slope in
    controls. Smoothness from the residuals of BOLD on the same terms."""
'''),
('''        t, df = S.ols_t(c, x, 0)  # the partial t of BOLD on the score equals that of the score on BOLD
''','''        t, df = S.ols_t(c, x, 0)  # the partial t of BOLD on the score equals that of the score on BOLD
    elif term == "glm1":
        x = np.column_stack([y - y.mean(), g, np.ones(n)])
        b, s, df = c - c.mean(0), y - y.mean(), n - 3
        share = (s @ b) ** 2 / (b ** 2).sum(0)           # sum of squares that BOLD takes when entered first
        tg, _ = S.ols_t(c, x, 0)
        q = np.column_stack([g, np.ones(n)])
        r0 = ((s - q @ (np.linalg.pinv(q) @ s)) ** 2).sum()
        t = np.sign(s @ b) * np.sqrt(share / (r0 / (1 + tg ** 2 / df) / df))  # residual of the full model
'''),
])
E
python3 $TMPDIR/patch2.py
cat > $TMPDIR/prep.py <<'E'
"""dev cache: python prep.py rest|task [n]"""
import sys,time,os,pickle
sys.path.insert(0,os.getcwd())
import tle_fmri as T, tle_task as K
C=os.environ['TMPDIR']+'/cache'; os.makedirs(C,exist_ok=True)
if __name__=='__main__':
    import multiprocessing as mp
    kind=sys.argv[1]; files=T.list_files(); P=T.participants(files)
    L=list(P.index[P.cognition_group_comparisons==1]) if kind=='rest' else list(P.index[P.task_fmri_vw==1])
    if len(sys.argv)>2: L=L[:int(sys.argv[2])]
    jobs=[(s,files,P.TLEside[s]=='Right-TLE') for s in L if not os.path.exists(f'{C}/{kind}-{s}.pkl')]
    t=time.time()
    with mp.get_context('spawn').Pool(4,maxtasksperchild=4) as pool:
        for s,r in pool.imap_unordered(T.rest_subject if kind=='rest' else K.task_subject,jobs):
            pickle.dump(r,open(f'{C}/{kind}-{s}.pkl','wb'))
    print(kind,len(jobs),'done in',round(time.time()-t),'s')
E
PY=../../executed/fajardo-valdez-2024/.venv/bin/python
$PY $TMPDIR/prep.py task 2 && $PY $TMPDIR/prep.py rest 2 && $PY - <<'E'
import pickle,glob,os,numpy as np
import sys; sys.path.insert(0,'.')
import tle_fmri as T, tle_task as K, tle_stats as S
for f in sorted(glob.glob(os.environ['TMPDIR']+'/cache/*.pkl')):
    r=pickle.load(open(f,'rb')); print(os.path.basename(f),os.path.getsize(f)/1e6,'MB',r['hipp'],round(r['fit']['here'],3),{k:round(v,3) for k,v in r['fit']['moved'].items()})
    if 'clock' in r: print(r['clock'].round(3),r['heights'],r['edge'].mean(),r['cover'].mean())
import io,pandas as pd
files=T.list_files(); ev=pd.read_csv(files['sub-04013/func/sub-04013_task-sternberg_events.tsv']['urls'][0],sep='\t')
print(K.contrasts(K.stage_regressors(ev,190).max(0)))
for i in range(3): print(K.d1_check(ev,190,np.random.default_rng(i)))
# glm1 check vs direct
rng=np.random.default_rng(0); n=49; g=(rng.random(n)>.5).astype(int); m=np.ones((6,6,6),bool); c=rng.normal(size=(n,216)); y=c[:,0]+rng.normal(size=n)+g
z,_,_=K.score_map(c,y,g,m,'glm1'); import tle_rest as Q
mm=Q.score_models(c[:,:3],y[:,None],g); from scipy import stats
print('glm1 p',2*stats.norm.sf(np.abs(z[m][:3])), 'G1',mm['G1'][:,0])
E
date -u
```

```
task 2 done in 86 s
rest 2 done in 80 s
rest-04013.pkl 22.121332 MB (2901.227730537001, 2834.973358171317) 0.015 {(0, -3): 0.005, (0, -2): 0.005, (0, -1): 0.011, (0, 1): 0.012, (0, 2): 0.007, (0, 3): 0.007, (1, -3): 0.003, (1, -2): 0.003, (1, -1): 0.008, (1, 1): 0.014, (1, 2): 0.007, (1, 3): 0.006, (2, -3): 0.006, (2, -2): 0.004, (2, -1): 0.009, (2, 1): 0.018, (2, 2): 0.015, (2, 3): 0.01}
rest-04164.pkl 22.121332 MB (3216.819146939052, 3289.596875694745) 0.004 {(0, -3): 0.017, (0, -2): 0.007, (0, -1): 0.004, (0, 1): 0.004, (0, 2): 0.008, (0, 3): 0.019, (1, -3): 0.011, (1, -2): 0.005, (1, -1): 0.003, (1, 1): 0.004, (1, 2): 0.007, (1, 3): 0.014, (2, -3): 0.019, (2, -2): 0.007, (2, -1): 0.004, (2, 1): 0.004, (2, 2): 0.006, (2, 3): 0.014}
task-00373.pkl 15.252585 MB (2915.2234677735196, 2732.744394000426) 0.022 {(0, -3): 0.006, (0, -2): 0.009, (0, -1): 0.017, (0, 1): 0.016, (0, 2): 0.008, (0, 3): 0.007, (1, -3): 0.004, (1, -2): 0.006, (1, -1): 0.013, (1, 1): 0.019, (1, 2): 0.009, (1, 3): 0.006, (2, -3): 0.004, (2, -2): 0.007, (2, -1): 0.015, (2, 1): 0.023, (2, 2): 0.018, (2, 3): 0.013}
[[0.18  0.218 0.243 0.233 0.19  0.139 0.13  0.183 0.272 0.343 0.334 0.224
  0.115 0.109 0.187 0.254 0.25  0.187 0.119 0.091 0.109]
 [0.099 0.095 0.096 0.101 0.108 0.119 0.142 0.177 0.206 0.206 0.168 0.141
  0.173 0.233 0.253 0.217 0.152 0.095 0.08  0.121 0.192]] [0.54364316 0.92888074 0.54364316] 0.06695027638817767 0.9187423134325092
task-04001.pkl 15.252585 MB (3451.0249654777754, 3481.6917985309974) 0.042 {(0, -3): 0.017, (0, -2): 0.018, (0, -1): 0.031, (0, 1): 0.033, (0, 2): 0.02, (0, 3): 0.017, (1, -3): 0.013, (1, -2): 0.016, (1, -1): 0.028, (1, 1): 0.034, (1, 2): 0.021, (1, 3): 0.019, (2, -3): 0.013, (2, -2): 0.022, (2, -1): 0.033, (2, 1): 0.038, (2, 2): 0.03, (2, 3): 0.028}
[[0.041 0.065 0.076 0.065 0.041 0.021 0.021 0.043 0.079 0.113 0.111 0.06
  0.01  0.011 0.051 0.093 0.105 0.081 0.044 0.027 0.039]
 [0.141 0.132 0.097 0.055 0.039 0.07  0.142 0.217 0.262 0.25  0.181 0.115
  0.112
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/fajardo-valdez-2024; cat > $TMPDIR/look.py <<'E'
import pickle,os,sys,numpy as np; sys.path.insert(0,'.')
import tle_fmri as T, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from scipy import ndimage
C=os.environ['TMPDIR']+'/cache/'; tpl=T.template(); m=tpl['mask']
fig,ax=plt.subplots(4,4,figsize=(12,13))
for a,f in zip(ax,['rest-04013','rest-04164','task-00373','task-04001']):
    F=pickle.load(open(C+f+'.pkl','rb'))['fit']
    for i in (0,1):
        mk=[m[:,:,40],m[45]][i]; e=F['epi'][i]; t=F['t1'][i]
        hp=lambda x,s=4:(x/np.maximum(ndimage.gaussian_filter(x*mk,s)/np.maximum(ndimage.gaussian_filter(mk*1.,s),1e-3),1e-3))
        E_,T_=hp(e),hp(t); mm=ndimage.binary_erosion(mk,iterations=2)
        def eta(y):
            b=np.digitize(T_[mm],np.percentile(T_[mm],np.linspace(0,100,16)[1:-1])); n=np.bincount(b,minlength=15); y=np.clip(y[mm],*np.percentile(y[mm],[1,99])); mu=np.bincount(b,y,minlength=15)/n
            return (n*(mu-y.mean())**2).sum()/((y-y.mean())**2).sum()
        print(f,i,'here',round(eta(E_),3),{(x,s):round(eta(np.roll(E_,s,x)),3) for x in (0,1) for s in (-3,-2,-1,1,2,3)})
        a[2*i].imshow(t.T,origin='lower',cmap='gray'); a[2*i+1].imshow(e.T,origin='lower',cmap='gray')
        lv=np.percentile(T_[mm],[30]); 
        a[2*i+1].contour(ndimage.gaussian_filter(t,1).T,[np.percentile(t[mm],20)],colors='orange',linewidths=.6)
        a[2*i].set_title(f)
for x in ax.ravel(): x.axis('off')
plt.tight_layout(); plt.savefig(os.environ['TMPDIR']+'/look.png',dpi=60)
E
../../executed/fajardo-valdez-2024/.venv/bin/python $TMPDIR/look.py
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/look.png"
}
```

```
rest-04013 0 here 0.153 {(0, -3): np.float64(0.008), (0, -2): np.float64(0.045), (0, -1): np.float64(0.119), (0, 1): np.float64(0.104), (0, 2): np.float64(0.044), (0, 3): np.float64(0.007), (1, -3): np.float64(0.006), (1, -2): np.float64(0.023), (1, -1): np.float64(0.067), (1, 1): np.float64(0.182), (1, 2): np.float64(0.092), (1, 3): np.float64(0.021)}
rest-04013 1 here 0.018 {(0, -3): np.float64(0.014), (0, -2): np.float64(0.013), (0, -1): np.float64(0.013), (0, 1): np.float64(0.018), (0, 2): np.float64(0.012), (0, 3): np.float64(0.011), (1, -3): np.float64(0.026), (1, -2): np.float64(0.017), (1, -1): np.float64(0.012), (1, 1): np.float64(0.028), (1, 2): np.float64(0.033), (1, 3): np.float64(0.028)}
rest-04164 0 here 0.171 {(0, -3): np.float64(0.003), (0, -2): np.float64(0.023), (0, -1): np.float64(0.121), (0, 1): np.float64(0.114), (0, 2): np.float64(0.022), (0, 3): np.float64(0.004), (1, -3): np.float64(0.012), (1, -2): np.float64(0.037), (1, -1): np.float64(0.101), (1, 1): np.float64(0.156), (1, 2): np.float64(0.053), (1, 3): np.float64(0.009)}
rest-04164 1 here 0.037 {(0, -3): np.float64(0.023), (0, -2): np.float64(0.025), (0, -1): np.float64(0.031), (0, 1): np.float64(0.033), (0, 2): np.float64(0.028), (0, 3): np.float64(0.025), (1, -3): np.float64(0.034), (1, -2): np.float64(0.029), (1, -1): np.float64(0.027), (1, 1): np.float64(0.04), (1, 2): np.float64(0.03), (1, 3): np.float64(0.019)}
task-00373 0 here 0.212 {(0, -3): np.float64(0.01), (0, -2): np.float64(0.083), (0, -1): np.float64(0.185), (0, 1): np.float64(0.125), (0, 2): np.float64(0.039), (0, 3): np.float64(0.007), (1, -3): np.float64(0.007), (1, -2): np.float64(0.03), (1, -1): np.float64(0.106), (1, 1): np.float64(0.21), (1, 2): np.float64(0.097), (1, 3): np.float64(0.02)}
task-00373 1 here 0.021 {(0, -3): np.float64(0.021), (0, -2): np.float64(0.016), (0, -1): np.float64(0.015), (0, 1): np.float64(0.023), (0, 2): np.float64(0.02), (0, 3): np.float64(0.019), (1, -3): np.float64(0.045), (1, -2): np.fl
[... 2 more lines not kept]
```

Result: no output.

**Agent calls Bash**

```bash
cd entries/fajardo-valdez-2024; cat > $TMPDIR/patch3.py <<'E'
exec(open(__import__('os').environ['TMPDIR']+'/patch2.py').read().split("sub('tle_fmri.py'")[0])
sub('tle_fmri.py',[
('''    """How well the mean EPI sits on the subject's T1, both on the MNI grid: the share of the EPI's variance that
    30 levels of T1 intensity explain (the correlation ratio), with the EPI in place and moved by 1 to 3 voxels
    along each axis, and one axial and one sagittal slice of both images to look at."""
''','''    """How well the mean EPI sits on the subject's T1, both on the MNI grid: the share of the EPI's variance that
    30 levels of T1 intensity explain (the correlation ratio), with the EPI in place and moved by 1 to 3 voxels
    along each axis, and one axial and one sagittal slice of both images to look at. Both images are divided by
    their own average over about 20 mm first, since the EPI's shading is stronger than its tissue contrast."""
'''),
('''    m = ndimage.binary_erosion(tpl["mask"], iterations=2)
    b = np.digitize(''','''    m = ndimage.binary_erosion(tpl["mask"] & (v > 0.3 * np.median(v[tpl["mask"]])), iterations=3)
    level = lambda y: y / np.maximum(ndimage.gaussian_filter(y * tpl["mask"], 4) / np.maximum(ndimage.gaussian_filter(
        tpl["mask"].astype(np.float32), 4), 1e-3), 1e-3)
    raw = w, v
    w, v = level(w), level(v)
    b = np.digitize('''),
('''        y = np.minimum(y, np.percentile(y, 99)).astype(float)
''','''        y = np.clip(y, *np.percentile(y, [1, 99])).astype(float)
'''),
('''    return dict(here=ratio(v[m]), moved=out, epi=(v[:, :, 40].copy(), v[40].copy()), t1=(w[:, :, 40].copy(), w[40].copy()))
''','''    w, v = raw
    return dict(here=ratio_here, moved=out, epi=(v[:, :, 40].copy(), v[40].copy()), t1=(w[:, :, 40].copy(), w[40].copy()))
'''),
('''    out = {(a, s): ratio(''','''    ratio_here = ratio(v[m])
    out = {(a, s): ratio('''),
])
s=open('tle_task.py').read()
a=s.index('SHIFTS = np.arange'); b=s.index('def task_measures')
s=s[:a]+'''SHIFTS = np.arange(-12, 13)
CLOCK = {"visual (intracalcarine) with encoding + retrieval": ((47, 48), (0, 2)),
         "sensorimotor (pre- and postcentral) with retrieval": ((13, 14, 33, 34), (2,))}


def clock_check(vox, grid, tpl, events, motion, pcs):
    """Partial correlation of the mean signal of two regions with the stages that should drive them (digits are on
    the screen in encoding and retrieval, the button is pressed in retrieval), with the events moved by each of
    SHIFTS seconds (regions x shifts). If images and events share a clock it peaks near zero."""
    n = vox.shape[1]
    c = nuisance(n, motion, pcs, 100)
    clean = lambda y: y - c @ (np.linalg.pinv(c) @ y)
    out = np.zeros((len(CLOCK), len(SHIFTS)))
    for j, s in enumerate(SHIFTS):
        r = stage_regressors(events, n, s)
        for i, (lb, st) in enumerate(CLOCK.values()):
            y = vox[(np.isin(tpl["cort"], lb) & tpl["mask"])[grid]].mean(0)
            out[i, j] = np.corrcoef(clean(y), clean(r[:, list(st)].sum(1)))[0, 1]
    return out


'''+s[b:]
open('tle_task.py','w').write(s)
E
python3 $TMPDIR/patch3.py; rm $TMPDIR/cache/*.pkl
PY=../../executed/fajardo-valdez-2024/.venv/bin/python
$PY $TMPDIR/prep.py task 4 && $PY - <<'E'
import pickle,glob,os
for f in sorted(glob.glob(os.environ['TMPDIR']+'/cache/*.pkl')):
    r=pickle.load(open(f,'rb')); print(os.path.basename(f),round(r['fit']['here'],3),{k:round(v,3) for k,v in r['fit']['moved'].items()})
    print(r['clock'].round(2))
E
date -u
```

```
task 4 done in 125 s
task-00373.pkl 0.257 {(0, -3): 0.028, (0, -2): 0.101, (0, -1): 0.208, (0, 1): 0.18, (0, 2): 0.078, (0, 3): 0.021, (1, -3): 0.018, (1, -2): 0.048, (1, -1): 0.137, (1, 1): 0.246, (1, 2): 0.136, (1, 3): 0.054, (2, -3): 0.015, (2, -2): 0.051, (2, -1): 0.132, (2, 1): 0.33, (2, 2): 0.26, (2, 3): 0.133}
[[ 0.04 -0.09 -0.21 -0.29 -0.32 -0.28 -0.19 -0.04  0.14  0.3   0.42  0.5
   0.49  0.36  0.13 -0.11 -0.31 -0.42 -0.43 -0.35 -0.22 -0.04  0.11  0.21
   0.25]
 [ 0.23  0.19  0.15  0.12  0.1   0.11  0.13  0.16  0.19  0.2   0.16  0.08
  -0.06 -0.23 -0.37 -0.47 -0.5  -0.45 -0.36 -0.24 -0.11 -0.01  0.08  0.13
   0.15]]
task-04001.pkl 0.356 {(0, -3): 0.022, (0, -2): 0.097, (0, -1): 0.244, (0, 1): 0.272, (0, 2): 0.117, (0, 3): 0.03, (1, -3): 0.025, (1, -2): 0.085, (1, -1): 0.226, (1, 1): 0.281, (1, 2): 0.129, (1, 3): 0.046, (2, -3): 0.03, (2, -2): 0.098, (2, -1): 0.227, (2, 1): 0.351, (2, 2): 0.214, (2, 3): 0.089}
[[ 0.   -0.05 -0.11 -0.15 -0.18 -0.17 -0.13 -0.05  0.05  0.15  0.25  0.32
   0.32  0.24  0.09 -0.08 -0.21 -0.29 -0.31 -0.26 -0.16 -0.01  0.12  0.22
   0.27]
 [-0.1  -0.09 -0.08 -0.05 -0.01  0.06  0.15  0.25  0.36  0.44  0.48  0.44
   0.32  0.14 -0.04 -0.19 -0.28 -0.3  -0.28 -0.22 -0.15 -0.09 -0.06 -0.05
  -0.06]]
task-04004.pkl 0.26 {(0, -3): 0.027, (0, -2): 0.103, (0, -1): 0.212, (0, 1): 0.176, (0, 2): 0.076, (0, 3): 0.02, (1, -3): 0.027, (1, -2): 0.076, (1, -1): 0.177, (1, 1): 0.208, (1, 2): 0.101, (1, 3): 0.038, (2, -3): 0.015, (2, -2): 0.062, (2, -1): 0.153, (2, 1): 0.266, (2, 2): 0.159, (2, 3): 0.064}
[[ 0.2   0.16  0.1   0.03 -0.03 -0.08 -0.11 -0.11 -0.08 -0.02  0.06  0.16
   0.25  0.3   0.3   0.23  0.12  0.   -0.09 -0.15 -0.18 -0.17 -0.15 -0.1
  -0.04]
 [ 0.1   0.1   0.09  0.1   0.13  0.17  0.22  0.26  0.28  0.28  0.25  0.19
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import yaml
c=yaml.safe_load(open('claims/fajardo-valdez-2024.yaml'))
for x in c['claims']:
    if x['id'] in ('fig4a-glm-associations','fig4a-example-correlations','ihipp-iprg-fc-negative','fig4a-edges-also-differ-between-groups','fig4b-ancova-interactions','fig4b-correlated-in-tle-only','ps-negative-fc-pairs-in-tle','s2-subsamples-same-differences'):
        print('##',x['id'],'\n  ',x['criterion'],'\n   EXP',x.get('expected'))
E
python3 - <<'E'
import json,yaml,glob
s=json.load(open('schemas/attempt.schema.json')) if glob.glob('schemas/attempt.schema.json') else None
print(glob.glob('schemas/*'))
if s:
    print(json.dumps(s['properties'].get('verifications'),indent=1)[:5000]); print(json.dumps(s.get('$defs',{}).get('outcome',s['properties']['outcomes']),indent=1)[:200])
E
cat questions/README.md
```

```
## s2-subsamples-same-differences 
   The test of fig2-scores-lower-in-tle, with the same readings, in the resting-state sample (n = 46) and in the task sample with scores (n = 49), as in S2 Fig. Reproduced when in both samples all nine TLE means are lower, the eight indexes other than VWMI have Bonferroni-corrected p < 0.05 and VWMI does not, as S2 Fig marks them. Partially reproduced when all nine are lower in both and at least five of the eight survive correction in each. S2 Fig prints, for n = 46, AMI 0.0027, WMI 0.0005, VWMI 0.0793, VMI 0.0355, VCI 0.0014, PS 0.0189, PR 0.0110, IMI 0.0062, DMI 0.0022; for n = 49, AMI 0.0148, WMI 0.00751, VWMI 0.0626, VMI 0.0152, VCI 0.0162, PS 0.0449, PR 0.0312, IMI 0.0152, DMI 0.0075. 
   EXP None
## fig4a-glm-associations 
   The shared RS method and the GLM of the shared score models for 210 edges and nine indexes, FC term at p < 0.0055. Open details 1 (F1, F2) and 2 (G1, G2; G3 a variant) give the readings. Reproduced when the count is within tolerance and at least half of the 53 pairs listed in the opening comment are among those found with the same sign. Partially reproduced when at least half are found but the count is not within tolerance. The number expected by chance, 210 x 9 x 0.0055 or about 10, is given beside the count. 
   EXP [{'quantity': 'significant edge and score pairs (counted in S4C Fig and Figure 4A)', 'value': 53, 'tolerance': 5.3, 'unit': 'pairs'}]
## fig4a-example-correlations 
   The shared RS method, then Pearson's correlation over the 46 participants (Figure 4 legend, which gives Pearson coefficients and FC as Fisher's z; r is the second reading, open detail 1). Reproduced when both coefficients are within tolerance. Partially reproduced when both have the stated sign with p < 0.05 but one or both are out of tolerance. 
   EXP [{'quantity': 'Pearson r, PCG-C.INS connectivity and DMI, all participants', 'value': 0.54, 'tolerance': 0.054}, {'quantity': 'Pearson r, I.HIPP-I.PrG connectivity and WMI, al
[... 148 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/fajardo-valdez-2024; PY=../../executed/fajardo-valdez-2024/.venv/bin/python; $PY $TMPDIR/prep.py rest; date -u
```

```
rest 53 done in 1542 s
Sat Jan  2 01:05:24 UTC 2027
```

**Agent calls Bash**

```bash
cd entries/fajardo-valdez-2024; cat >> tle_fmri.py <<'E'


def registration_report(R, P, ctl="#257de0", tle="#f47230"):
    """Printed and drawn checks, subject by subject, of left and right, of the flip and of the fit of EPI to T1."""
    import matplotlib.pyplot as plt
    subs = list(R)
    here = np.array([R[s]["hipp"] for s in subs])
    table = P.loc[subs, ["L.hipp Volume", "R.hipp Volume"]].astype(float).values
    a, b = [200 * (v[:, 1] - v[:, 0]) / v.sum(1) for v in (here, table)]
    k = np.isfinite(b)
    side = P.TLEside[subs].values
    print(f"hippocampal asymmetry 200 (R - L) / (R + L), from the T1 warp here against participants.tsv: r = "
          f"{np.corrcoef(a[k], b[k])[0, 1]:.2f} over {k.sum()} subjects (a left-right exchange would change its sign)")
    for n in ("Healthy", "Left-TLE", "Right-TLE"):
        print(f"  {n}: {(side == n).sum()} subjects, median asymmetry here {np.median(a[side == n]):.1f}%; right side smaller in {(a[side == n] < 0).sum()}")
    steps = (-3, -2, -1, 1, 2, 3)
    f0 = np.array([R[s]["fit"]["here"] for s in subs])
    mv = np.array([[[R[s]["fit"]["moved"][ax, q] for q in steps] for ax in range(3)] for s in subs])
    best = mv.reshape(len(subs), -1)
    far = np.abs(np.tile(steps, 3))
    at = np.where(f0 >= best.max(1), 0, far[best.argmax(1)])
    print(f"EPI on T1, correlation ratio: in place min {f0.min():.3f}, median {np.median(f0):.3f}; moved by 6 mm median {np.median(best[:, far == 3]):.3f}. "
          f"Best of all positions: in place in {(at == 0).sum()}, one voxel (2 mm) away in {(at == 1).sum()}, further in {(at > 1).sum()} {[s for s, q in zip(subs, at) if q > 1]}")
    low = np.argsort(f0)[:4]
    print("lowest four:", {subs[i]: round(float(f0[i]), 3) for i in low})
    fig = plt.figure(figsize=(11, 6))
    ax = fig.add_subplot(2, 2, 1)
    for n, c in (("Healthy", ctl), ("Left-TLE", tle), ("Right-TLE", "#00b894")):
        ax.scatter(b[k & (side == n)], a[k & (side == n)], color=c, s=16, label=n)
    ax.axhline(0, color="#333333", lw=.8)
    ax.axvline(0, color="#333333", lw=.8)
    ax.set(xlabel="asymmetry in participants.tsv (%)", ylabel="asymmetry from the images (%)", title="Left and right agree with the table")
    ax.legend(fontsize=7)
    ax = fig.add_subplot(2, 2, 2)
    y = np.insert(mv, 3, f0[:, None], axis=2)
    for i, n in enumerate(("left-right", "front-back", "up-down")):
        ax.plot(np.arange(-3, 4) * 2, np.median(y[:, i], 0), marker="o", ms=4, label=n, color=[ctl, tle, "#00b894"][i])
    ax.axvline(0, color="#333333", lw=.8)
    ax.set(xlabel="EPI moved by (mm)", ylabel="correlation ratio with T1, median", ylim=(0, None), title="Fit of EPI to T1 against displacement")
    ax.legend(fontsize=7)
    for j, i in enumerate(low):
        for q, pos in ((0, 9 + 2 * j), (1, 10 + 2 * j)):
            ax = fig.add_subplot(2, 8, pos)
            e, t = R[subs[i]]["fit"]["epi"][q], R[subs[i]]["fit"]["t1"][q]
            ax.imshow(e.T, origin="lower", cmap="gray", vmax=np.percentile(e, 99))
            ax.contour(ndimage.gaussian_filter(t, 1).T, [np.percentile(t[e > 0], 25)], colors="orange", linewidths=.6)
            ax.set_title(f"sub-{subs[i]}" if q == 0 else "", fontsize=8)
            ax.axis("off")
    fig.suptitle("Below: mean EPI of the four lowest fits, with the contour of low T1 intensity (orange)", y=.5, fontsize=9)
    plt.subplots_adjust(hspace=.55, wspace=.25)
    plt.show()
E
cat > $TMPDIR/nbed.py <<'E'
import json
class NB:
    def __init__(s,p): s.p=p; s.n=json.load(open(p)); s.c={c.get('id'):c for c in s.n['cells']}
    def src(s,i): return ''.join(s.c[i]['source'])
    def set(s,i,t): s.c[i]['source']=t.splitlines(True)
    def sub(s,i,*prs):
        t=s.src(i)
        for a,b in prs:
            assert t.count(a)==1,(i,t.count(a),a[:80]); t=t.replace(a,b)
        s.set(i,t)
    def after(s,i,new,kind,t,tags=None):
        if new in s.c: s.set(new,t); return
        c={'cell_type':kind,'id':new,'metadata':{'tags':tags} if tags else {},'source':t.splitlines(True)}
        if kind=='code': c.update(execution_count=None,outputs=[])
        s.n['cells'].insert([x.get('id') for x in s.n['cells']].index(i)+1,c); s.c[new]=c
    def save(s): json.dump(s.n,open(s.p,'w'),indent=1,ensure_ascii=False); open(s.p,'a').write('\n')
E
python3 - <<'E'
import json
for p in ('cognition_and_resting_state.ipynb','task_fmri.ipynb'):
    n=json.load(open(p)); print(p,[c.get('id') for c in n['cells']][:5],len(n['cells']),n['metadata'],n['nbformat_minor'],open(p).read()[-20:].__repr__())
E
cat > $TMPDIR/ed1.py <<'E'
import sys,os; sys.path.insert(0,os.environ['TMPDIR'])
from nbed import NB
b=NB('cognition_and_resting_state.ipynb')
b.sub('c001',('''import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

import tle_fmri as T
''','''import tle_fmri as T  # first, because it limits the threads of numpy's linear algebra
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

'''))
b.sub('c023',('''that change the matrices: which framewise displacement is compared with 0.25 mm, and whether the band-pass follows the
regression or is part of it. All four combinations are computed.''','''that change the matrices: which framewise displacement is compared with 0.25 mm, and whether the band-pass follows the
regression or is part of it. All four combinations are computed, and every claim below is shown under each:

| Name | Framewise displacement | Band-pass |
|---|---|---|
| `jenkinson` (main) | Jenkinson | after the regression |
| `power` | Power | after the regression |
| `joint` | Power | data and regressors both filtered, as one model |
| `joint-jenkinson` | Jenkinson | as one model |

The main one is an assumption. The Methods say C-PAC was "set with the default parameters with minimal adjustments", and the default
configuration of C-PAC 1.1.0 and 1.2.0 takes Jenkinson's measure, and 1.1.0 filters the residuals of the regression. The Methods' list, which has
the filter among the nuisance regressors, can also be read as one model, which the two `joint` pipelines are.'''))
b.after('c025','c025a','markdown','''### Left, right and alignment

The analyses need left and right to be what the files say, the right-TLE images to be flipped, and the functional images to lie on the
T1. Hippocampal volumes measured here in the unflipped T1 images are compared with those of `participants.tsv`, and the fit of each mean
functional image to its T1 is compared with the fit after moving it.''')
b.after('c025a','c025b','code','T.registration_report(R, P)',['registration-check'])
b.sub('c026',('''the matrices computed from the dataset, using connectivity alone. They serve to choose among the processing readings,
and as a reference beside each result.''','''the matrices computed from the dataset, using connectivity alone. They are a reference beside each result. They do not choose the
main pipeline: of the two that filter after the regression, one is closer in the group mean and the other subject by subject.'''))
b.sub('c027',('''fig, ax = plt.subplots(1, 2, figsize=(9, 3.4))
''','''# Was the flip right? Exchange the sides of the paired nodes in each matrix, and see which version is closer to the authors'
pair = [(a, b) for a, b in (("C.HIPP", "I.HIPP"), ("C.MTG", "I.MTG"), ("C.PPL", "I.PPL"), ("I.MTG-TO", "C.MTG-TO"), ("I.POS", "C.POS"), ("I.INS", "C.INS"), ("I.FP", "C.FP"), ("I.SMG", "C.SMG"))]
swap = np.arange(21)
for a, b in pair:
    i, j = T.NODES.index(a), T.NODES.index(b)
    swap[i], swap[j] = j, i
both_ = np.array([swap[i] != i and swap[j] != j for i, j in Q.PAIRS])
e_ = lambda m: m[:, Q.PAIRS[:, 0], Q.PAIRS[:, 1]][:, both_]
au, me, sw = e_(FC["authors"]), e_(FC[T.MAIN]), e_(FC[T.MAIN][:, swap][:, :, swap])
rr = np.array([[np.corrcoef(au[i] - au.mean(0), v[i] - me.mean(0))[0, 1] for v in (me, sw)] for i in range(len(L))])
for n in ("Right-TLE", "Left-TLE", "Healthy"):
    k = (D.TLEside == n).values
    print(f"{n}: median r with the authors' matrix as processed {np.median(rr[k, 0]):.2f}, with the sides exchanged {np.median(rr[k, 1]):.2f}; higher as processed in {(rr[k, 0] > rr[k, 1]).sum()} of {k.sum()}")
fig, ax = plt.subplots(1, 2, figsize=(9, 3.4))
'''))
b.sub('c028',('READ = [(T.MAIN, "z"), (T.MAIN, "r"), ("power", "z"), ("power", "r"), ("authors", "z")]','PIPE = list(dict.fromkeys([T.MAIN, *T.PIPES]))  # the main pipeline first\nREAD = [(k, sc) for k in PIPE for sc in "zr"] + [("authors", "z")]'))
b.sub('c030',('for k in ((T.MAIN, "z"), ("power", "z"), ("authors", "z")):','for k in [(k, "z") for k in [*PIPE, "authors"]]:'))
b.sub('c041',('for k in ((T.MAIN, "z"), ("power", "z"), ("authors", "z")):\n    for onset','for k in [(k, "z") for k in [*PIPE, "authors"]]:\n    for onset'),
('''for k in range(1, 5):
    print(f"  onset, zero, seed + {1000 * k}:", nbs_cov(main, "onset", "zero", k))
''','''for k in range(1, 5):
    print(f"  onset, zero, seed + {1000 * k}:", nbs_cov(main, "onset", "zero", k))
NC = {k: nbs_cov(X[k, "z"], "onset", "zero", 0) for k in PIPE}
for k in PIPE[1:]:
    print(f"  {k}, onset, zero:", NC[k])
'''))
b.sub('c072',('''p corrected over voxels by the maximum: 5000 permutations under the claim's seed, 200 for the second scale and for each of
four more seeds, to limit the run time.''','''p corrected over voxels by the maximum. The main pipeline on both scales and the one with Power's framewise displacement have 5000 permutations under
the claim's seed. To limit the run time, the scale r of the latter, the two `joint` pipelines and the four more seeds have 1000.'''))
b.sub('c073',('''sm = np.stack([R[s]["seeds"] for s in L])
ok = (sm != 0).all((0, 1))
''','''ok = np.all([R[s]["seeds"][T.MAIN] != 0 for s in L], (0, 1))
'''),('''maps = {k: sm[:, i, ok] for i, k in enumerate(T.SEEDS)}
''','''maps = {(w, k): np.stack([R[s]["seeds"][w][i, ok] for s in L]) for w in PIPE for i, k in enumerate(T.SEEDS)}
for s in with_rest:
    R[s].pop("seeds")
'''),('''jobs = [(k, "z", seed(OF[k]), 5000) for k in maps] + [(k, "r", seed(OF[k]), 200) for k in maps]
jobs += [(k, "z", seed(OF[k], i), 200) for k in maps for i in range(1, 5)]
''','''jobs = [((w, k), sc, seed(OF[k]), 5000) for w, sc in ((T.MAIN, "z"), (T.MAIN, "r"), ("power", "z")) for k in T.SEEDS]
jobs += [((T.MAIN, k), "z", seed(OF[k], i), 1000) for k in T.SEEDS for i in range(1, 5)]
jobs += [((w, k), sc, seed(OF[k]), 1000) for w, sc in (("power", "r"), ("joint", "z"), ("joint-jenkinson", "z")) for k in T.SEEDS]
'''),('''    for job in [j for j in jobs if j[0] in names]:
        t, p, low = SCA[job]
        line = f"{job[0]:7s} {job[1]} seed {job[2]} permutations {job[3]}: "
''','''    for job in [j for k in names for j in jobs if j[0][1] == k]:
        t, p, low = SCA[job]
        line = f"{job[0][1]:7s} {job[0][0]}, {job[1]}, seed {job[2]}, {job[3]} permutations: "
'''),('T.sphere(T.ROIS[job[0]],','T.sphere(T.ROIS[job[0][1]],'),
('''            t[BM] = SCA[(k, "z", seed(OF[k]), 5000)][0]
            oth''','''            t[BM] = SCA[((T.MAIN, k), "z", seed(OF[k]), 5000)][0]
            oth'''),
('''        t[BM] = SCA[(k, "z", seed(OF[k]), 5000)][0]
        rp''','''        t[BM] = SCA[((T.MAIN, k), "z", seed(OF[k]), 5000)][0]
        rp'''))
# one more look at the weak spot: where the lowest p lies
b.after('c082','c082a','markdown','''## Every resting-state claim under each pipeline

The criteria applied by code to each pipeline, taking for each the best outcome over the readings that the criterion itself names (the scale of connectivity, the
order of terms, the size and the extent of a component). R reproduced, P partially reproduced, N not reproduced.''')
b.after('c082a','c082b','code','''def near(r, paper):
    return abs(r - paper) <= .1 * abs(paper)


def best(levels):
    return next((v for v in "RPN" if v in levels), "N")


def nbs_level(d, k, kind):
    out = []
    for _, q in d[(d["matrices"] == k) & (d[["p extent", "p intensity"]].min(axis=1) < .05)].iterrows():
        n = set(q["nodes"].split())
        dm = n & set(T.NODES[:8])
        if kind == "DMN":
            h = len(n & set(six))
            out.append("R" if h >= 5 and n == dm else "P" if h >= 3 else "N")
        elif kind == "TPN":
            h = len(n & set(four))
            out.append("R" if h >= 3 and not dm else "P" if h >= 2 else "N")
        else:
            h = len(n & {"I.HIPP", "I.MTG"}) if q["controls"] < min(0, q["TLE"]) else 0
            out.append("NPR"[h])
    return best(out)


def levels(k):
    o = {"fig3-nbs-dmn-decrease": nbs_level(dmn, k, "DMN"), "fig3-nbs-tpn-decrease": nbs_level(tpn, k, "TPN"),
         "fig3-nbs-dmn-tpn-anticorrelation-lost": nbs_level(btw, k, "DMN-TPN")}
    fd, glm, sign, ex2, inter, four4, most, anc8, only, pcc, ps2 = [[] for _ in range(11)]
    for sc in "zr":
        m = MODELS[k, sc]
        at = lambda e, s: (Q.IX[e], T.SCORES.index(s))
        r_ = lambda e, s: m["r"][at(e, s)]
        q = Q.edge_tests(X[k, sc], g)
        fd.append("NPR"[sum(q[2][Q.IX[e]] < .05 and q[0][Q.IX[e]] > 0 for e in two)])
        p2 = lambda r: 2 * stats.t.sf(abs(r) * np.sqrt(44 / (1 - r * r)), 44)
        a, b = r_("PCG-C.INS", "DMI"), r_("I.HIPP-I.PrG", "WMI")
        ex2.append("R" if near(a, .54) and near(b, -.53) else "P" if a > 0 > b and max(p2(a), p2(b)) < .05 else "N")
        for G, slope in (("G1", "b1"), ("G2", "b1adj")):
            f = Q.pairs_found(m, G)
            hit = sum(f.get(a) == b for a, b in P53.items())
            glm.append(("R" if 47.7 <= len(f) <= 58.3 else "P") if hit >= 27 else "N")
            w = [v > 0 for (e, _), v in f.items() if Q.KIND[Q.IX[e]] != "DMN-TPN"]
            b_ = [v < 0 for (e, _), v in f.items() if Q.KIND[Q.IX[e]] == "DMN-TPN"]
            lo = min(np.mean(w), np.mean(b_)) if w and b_ else 0
            sign.append("R" if lo >= .9 else "P" if lo > .5 else "N")
            i = at("C.HIPP-I.HIPP", "DMI")
            inter.append(("R" if near(m["r"][i], .45) else "P") if m[G][i] < .0055 and m[slope][i] > 0 else "N")
            ok4 = [m[G][at("I.HIPP-I.PrG", s)] < .0055 and m[slope][at("I.HIPP-I.PrG", s)] < 0 for s in ("AMI", "WMI", "IMI", "VCI")]
            tol = all(near(r_("I.HIPP-I.PrG", s), v) for s, v in (("AMI", -.39), ("WMI", -.53), ("IMI", -.4), ("VCI", -.46)))
            four4.append("R" if all(ok4) and tol else "P" if sum(ok4) >= 2 else "N")
            most.append("R" if max(res_.loc[(k, sc, G, z_), ["(a) edges", "(b) pairs", "(c) both nodes"]].max() for z_ in ("intensity", "extent")) > .5 else "N")
        f = Q.pairs_found(m, "int")
        anc8.append(("R" if 7.2 <= len(f) <= 8.8 else "P") if sum(f.get(a) == b for a, b in A8.items()) >= 4 else "N")
        t8 = anc_table((k, sc)).set_index(["edge", "score"])
        cnt = (t8["p TLE"] < .05).sum() >= 5 and (t8["p controls"] < .05).sum() <= 2
        only.append(("R" if t8.loc[("C.HIPP-I.FP", "VWMI"), "TLE within"] and t8.loc[("PCC-C.POS", "VWMI"), "TLE within"] else "P") if cnt else "N")
        for lst, prs in ((pcc, [("PCC-C.POS", "VWMI"), ("PCC-C.POS", "PS")]), (ps2, [("I.PPL-I.SMG", "PS"), ("I.PrG-I.FP", "PS")])):
            v = t8.loc[prs]
            lst.append("R" if (v["p interaction"] < .0055).all() and v["TLE within"].all() else "P" if (v["r TLE"] < 0).all() and (v["p TLE"] < .05).all() else "N")
    o.update({"fig3-edges-fdr": best(fd), "fig4a-glm-associations": best(glm), "fig4a-sign-within-between": best(sign), "fig4a-example-correlations": best(ex2),
              "inter-hippocampal-fc-delayed-memory": best(inter), "ihipp-iprg-fc-negative": best(four4), "fig4a-edges-also-differ-between-groups": best(most),
              "fig4b-ancova-interactions": best(anc8), "fig4b-correlated-in-tle-only": best(only), "pcc-cpos-fc-negative-in-tle": best(pcc), "ps-negative-fc-pairs-in-tle": best(ps2)})
    s3 = []
    for (kk, on_, ct), v in passes.items():
        if kk == k:
            cm = Q.covariate_models(D, on_, ct)
            nofdr = all(S.fdr(Q.covariate_tests(X[k, "z"], g, c)[0]).min() >= .05 for a, c in cm.items() if a != "group")
            nonbs = nofdr and all(q >= .05 for pq in nbs_cov(X[k, "z"], on_, ct, 0).values() for q in pq)
            s3.append("NPR"[int(8.1 <= v.all(0).sum() <= 9.9) + int(nofdr and nonbs)])
    o["s3-covariates"] = best(s3)
    for c_, ks in (("fig6c-insula-seeds", ["I.INS", "C.INS"]), ("fig6c-ismg-ifp-seeds", ["I.SMG", "I.FP"])):
        o[c_] = best(["NPR"[sum(SCA[j][2][0] < .05 for j in jobs if j[0][0] == k and j[1] == sc and j[2] == seed(c_) and j[0][1] in ks)] for sc in "zr"])
    return o


LEVEL = pd.DataFrame({k: levels(k) for k in [*PIPE]})
print(LEVEL.to_string())
print("\\nfig6c-hippocampal-seeds, smallest p under each pipeline (controls > TLE, TLE > controls):")
for k in PIPE:
    print(f"  {k}:", {j[0][1] + " " + j[1]: tuple(round(v, 3) for v in SCA[j][2]) for j in jobs if j[0][0] == k and "HIPP" in j[0][1] and j[2] == seed("fig6c-hippocampal-seeds")})
print("\\nclaims that the choice of pipeline decides:", list(LEVEL.index[LEVEL.nunique(axis=1) > 1]))
fig, ax = plt.subplots(figsize=(6, 5))
num = LEVEL.replace({"N": 0, "P": 1, "R": 2}).astype(int)
for i, c_ in enumerate(LEVEL.index[::-1]):
    for j, k in enumerate(PIPE):
        v = num.loc[c_, k]
        ax.scatter(j, i, s=90, marker="sos"[v] if v != 1 else "D", color=["#bbbbbb", TLE, CTL][v])
        ax.text(j + .12, i, LEVEL.loc[c_, k], fontsize=8, va="center")
ax.set_xticks(range(len(PIPE)), PIPE, fontsize=8)
ax.set_yticks(range(len(LEVEL)), LEVEL.index[::-1], fontsize=8)
ax.set(xlim=(-.4, 3.5), title="Outcome by pipeline (blue R, orange P, grey N)")
plt.show()
''',['outcomes-by-pipeline'])
b.save()
E
python3 $TMPDIR/ed1.py
cat > $TMPDIR/dev.py <<'E'
"""dev.py notebook start end : run code cells against the cache, outputs to stdout, figures to TMPDIR/figs"""
import json,os,sys,pickle,time
sys.path.insert(0,os.getcwd())
import matplotlib; matplotlib.use('Agg')
import tle_fmri as T, matplotlib.pyplot as plt
C=os.environ['TMPDIR']; kind='rest' if sys.argv[1].startswith('cog') else 'task'
def cached(func,jobs,procs=4):
    return {j[0]:pickle.load(open(f'{C}/cache/{kind}-{j[0]}.pkl','rb')) for j in jobs}
T.run_all=cached
os.makedirs(C+'/figs',exist_ok=True); cur=[None,0]
def show(*a,**k):
    for f in plt.get_fignums(): plt.figure(f).savefig(f'{C}/figs/{kind}-{cur[0]}-{cur[1]}.png',dpi=70,bbox_inches='tight'); cur[1]+=1
    plt.close('all')
plt.show=show
if __name__=='__main__':
    skip=set(sys.argv[2].split(',')) if len(sys.argv)>2 else set()
    G={'__name__':'nb'}; t0=time.time()
    for c in json.load(open(sys.argv[1]))['cells']:
        if c['cell_type']!='code' or c['id'] in skip: continue
        cur[:]=[c['id'],0]; t=time.time(); print('\n=== ',c['id'],c['metadata'].get('tags'),flush=True)
        exec(compile(''.join(c['source']),c['id'],'exec'),G); print(f'--- {time.time()-t:.0f} s',flush=True)
    print('total',time.time()-t0)
E
PY=../../executed/fajardo-valdez-2024/.venv/bin/python
($PY $TMPDIR/dev.py cognition_and_resting_state.ipynb c073,c075,c078,c081,c082b > $TMPDIR/cog_a.txt 2>&1; tail -3 $TMPDIR/cog_a.txt; grep -- '^---\|^===' $TMPDIR/cog_a.txt | paste - - | awk '{print $2,$(NF-1)}' | tr '\n' ';'); date -u
```

```
cognition_and_resting_state.ipynb ['c000', 'c001', 'c002', 'c003', 'c004'] 85 {'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}} 5 'bformat_minor": 5\n}\n'
task_fmri.ipynb ['c000', 'c001', 'c002', 'c003', 'c004'] 31 {'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}} 5 'bformat_minor": 5\n}\n'
ran in 3 min
--- 0 s
total 178.44169306755066
c001 1;c003 0;c005 1;c006 3;c007 2;c008 0;c010 0;c012 0;c015 0;c018 0;c021 0;c024 0;c025 0;c025b 0;c027 0;c028 2;c030 0;c031 11;c033 12;c035 13;c038 0;c041 89;c044 0;c047 0;c050 0;c051 0;c053 0;c055 0;c058 41;c061 1;c064 0;c067 0;c070 0;c084 0;Sat Jan  2 01:09:33 UTC 2027
```

**Agent calls Bash**

```bash
sed -n '/c025 /,/=== *c041/p' $TMPDIR/cog_a.txt | grep -v "^ *authors\|^  authors" | cut -c1-260 | head -c 29000
```

```
===  c025 None
The paper left out 2 of these 53 for signal dropout and 5 for under 120 volumes at FD <= 0.25:
      in sample volumes  FD Power FD Jenkinson kept, Power kept, Jenkinson  T1 fit r
27872     False     130  0.520995     0.314264          29              68  0.822839
27934     False     130  0.248482     0.128342         111             122  0.842101
27974     False     130  0.281605     0.165912          57             108  0.857765
28620     False     200  0.176404     0.104701         168             195  0.818899
35272     False     200  0.087172     0.047372         195             200  0.822652
35538     False     200  0.342848     0.194225         100             154  0.844451
36737     False     200  0.227902     0.125466         143             189  0.809673
under 120 kept, Power: ['27872', '27934', '27960', '27974', '35538', '37149']; of these in the sample: ['27960', '37149']
under 120 kept, Jenkinson: ['27872', '27974']; of these in the sample: []
sample: 46 | median mean FD (Power), controls and TLE: 0.127 0.139 | T1 to template r, min and median: 0.77 0.83
--- 0 s

===  c025b ['registration-check']
hippocampal asymmetry 200 (R - L) / (R + L), from the T1 warp here against participants.tsv: r = 0.78 over 51 subjects (a left-right exchange would change its sign)
  Healthy: 25 subjects, median asymmetry here -2.2%; right side smaller in 16
  Left-TLE: 17 subjects, median asymmetry here 4.2%; right side smaller in 6
  Right-TLE: 11 subjects, median asymmetry here -3.9%; right side smaller in 9
[... 192 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/=== *c041/,$p' $TMPDIR/cog_a.txt | cut -c1-330 | head -c 29500
```

```
===  c041 ['claim:s3-covariates']
edges at p < 0.05 in all seven models, and edges passing FDR in each:
       matrices onset as controls  in all 7  n  FDR group  FDR onset  FDR age+sex  FDR MTS  FDR volumes  FDR onset+MTS  FDR onset+volumes  min FDR p, 6 models
      jenkinson    onset     zero         2 46          1          0            0        1            0              0                  0                0.048
      jenkinson    onset      age         6 46          1          0            0        1            0              0                  0                0.048
      jenkinson duration     zero         1 46          1          2            0        1            0              0                  0                0.030
      jenkinson duration      age         5 46          1          0            0        1            0              0                  0                0.048
          power    onset     zero         2 46          1          0            1        1            0              0                  0                0.022
          power    onset      age         5 46          1          0            1        1            0              0                  0                0.022
          power duration     zero         1 46          1          2            1        1            0              0                  0                0.022
          power duration      age         4 46          1          0            1        1            0              1                  0                0.022
          joint    onset     zero         2 46          0          0            0        0            0              0                  0                0.172
          joint    onset      age         2 46          0          0            0        0            0              0                  0                0.172
          joint duration     zero         0 46          0          0            0        0            0              0                  0          
[... 295 more lines not kept]
```

**Agent calls Bash**

```bash
ls $TMPDIR/figs
```

```
rest-c005-0.png
rest-c007-0.png
rest-c012-0.png
rest-c015-0.png
rest-c018-0.png
rest-c021-0.png
rest-c025b-0.png
rest-c027-0.png
rest-c031-0.png
rest-c033-0.png
rest-c035-0.png
rest-c038-0.png
rest-c041-0.png
rest-c044-0.png
rest-c047-0.png
rest-c051-0.png
rest-c053-0.png
rest-c055-0.png
rest-c058-0.png
rest-c061-0.png
[... 3 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/rest-c025b-0.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd entries/fajardo-valdez-2024; cat > $TMPDIR/regtest.py <<'E'
import sys,os,pickle,time; sys.path.insert(0,os.getcwd())
import tle_fmri as T, numpy as np, nibabel as nib
from scipy import ndimage
import tempfile
def reg(ref,affine,t1,brain,kind):
    import ants
    epi=T.to_ants(ref,affine)
    with tempfile.TemporaryDirectory() as tmp:
        fixed=t1*brain; m=ants.iMath(brain,"MD",2); kw={}
        if kind in('head','headbias'): fixed=t1
        if kind in('bias','headbias'): epi=ants.n4_bias_field_correction(epi,shrink_factor=2,convergence={"iters":[30,20,10],"tol":1e-6})
        if kind=='tight': m=ants.iMath(brain,"ME",1)
        if kind=='stripped':  # both stripped with the same mask after the first pass
            e0=reg(ref,affine,t1,brain,'old'); L=T.LPS
            g=np.stack(np.meshgrid(*[np.arange(n) for n in ref.shape],indexing='ij'),-1).reshape(-1,3)
            p=nib.affines.apply_affine(np.linalg.inv(L@e0@L),nib.affines.apply_affine(L@affine,g))
            a=np.eye(4); a[:3,:3]=np.array(t1.direction)*np.array(t1.spacing); a[:3,3]=t1.origin
            q=nib.affines.apply_affine(np.linalg.inv(a),p)
            bm=ndimage.map_coordinates(ndimage.binary_dilation(brain.numpy()>0).astype(np.float32),q.T,order=1).reshape(ref.shape)>.5
            epi=ants.n4_bias_field_correction(T.to_ants(ref*bm,affine),T.to_ants(bm.astype(np.float32),affine),shrink_factor=2,convergence={"iters":[30,20,10],"tol":1e-6})
        r=ants.registration(fixed,epi,"Rigid",outprefix=f"{tmp}/e",mask=m,initial_transform="Identity",aff_metric="mattes",random_seed=1)
        tx=ants.read_transform(r["fwdtransforms"][0]); o=np.array(tx.apply_to_point((0.,0.,0.))); M=np.eye(4)
        M[:3,:3]=np.stack([np.array(tx.apply_to_point(tuple(e)))-o for e in np.eye(3)],1); M[:3,3]=o
    return T.LPS@M@T.LPS
def one(job):
    sub,files,flip=job; tpl=T._tpl(); anat=T.anatomy(files[f"sub-{sub}/anat/sub-{sub}_T1w.nii.gz"]["urls"][0],tpl)
    im=T.nifti(T.get(files[f"sub-{sub}/func/sub-{sub}_task-resting_bold.nii.gz"]["urls"][0])); ref=np.asarray(im.dataobj[...,:20],np.float32).mean(3)
    grid=ndimage.binary_dilation(tpl["mask"],iterations=3); out={}
    for k in ('old','head','bias','headbias','tight','stripped'):
        t=time.time(); e=reg(ref,im.affine,anat["t1"],anat["brain"],k); t=time.time()-t
        p=nib.affines.apply_affine(np.linalg.inv(im.affine)@e,anat["pts"][grid])
        v=ndimage.map_coordinates(ref,p.T,order=1)[:,None]
        f=T.epi_check(v,grid,anat,tpl,False); out[k]=(f['here'],{a:[round(f['moved'][a,s],3) for s in(-1,1)] for a in range(3)},max(f['moved'],key=f['moved'].get),round(t,1),e[:3,3].round(1).tolist())
    return sub,out
if __name__=='__main__':
    files=T.list_files(); P=T.participants(files); L=['04013','32159','29096','04164']
    t=time.time(); R=T.run_all(one,[(s,files,False) for s in L]); print(time.time()-t)
    for s,o in R.items():
        print(s); [print('  ',k,round(v[0],3),*v[1:]) for k,v in o.items()]
E
../../executed/fajardo-valdez-2024/.venv/bin/python $TMPDIR/regtest.py; date -u
```

```
114.9317626953125
04013
   old 0.239 {0: [0.188, 0.178], 1: [0.134, 0.239], 2: [0.121, 0.32]} (2, 1) 1.5 [0.8, 1.8, 2.8]
   head 0.241 {0: [0.174, 0.194], 1: [0.134, 0.248], 2: [0.129, 0.305]} (2, 1) 1.5 [0.7, 1.6, 2.4]
   bias 0.263 {0: [0.208, 0.193], 1: [0.153, 0.252], 2: [0.139, 0.334]} (2, 1) 15.7 [0.9, 1.7, 2.6]
   headbias 0.286 {0: [0.217, 0.217], 1: [0.169, 0.271], 2: [0.164, 0.33]} (2, 1) 15.6 [0.6, 1.7, 2.2]
   tight 0.016 {0: [0.015, 0.015], 1: [0.014, 0.016], 2: [0.015, 0.016]} (2, 1) 1.3 [-10.2, -23.4, -15.0]
   stripped 0.253 {0: [0.197, 0.188], 1: [0.139, 0.259], 2: [0.131, 0.328]} (2, 1) 6.6 [0.8, 1.7, 2.6]
32159
   old 0.109 {0: [0.09, 0.079], 1: [0.057, 0.129], 2: [0.048, 0.174]} (2, 1) 1.3 [0.3, 1.8, -2.9]
   head 0.109 {0: [0.088, 0.08], 1: [0.061, 0.117], 2: [0.049, 0.169]} (2, 1) 1.7 [0.2, 1.7, -2.7]
   bias 0.12 {0: [0.096, 0.088], 1: [0.063, 0.142], 2: [0.054, 0.184]} (2, 1) 15.5 [0.4, 1.7, -3.2]
   headbias 0.126 {0: [0.105, 0.089], 1: [0.068, 0.141], 2: [0.057, 0.191]} (2, 1) 15.3 [0.3, 1.5, -3.2]
   tight 0.007 {0: [0.008, 0.007], 1: [0.008, 0.008], 2: [0.008, 0.008]} (2, 3) 1.5 [2.5, 8.3, 12.7]
   stripped 0.09 {0: [0.076, 0.065], 1: [0.043, 0.129], 2: [0.036, 0.155]} (2, 2) 6.8 [0.4, 1.8, -3.1]
29096
   old 0.123 {0: [0.106, 0.083], 1: [0.076, 0.104], 2: [0.059, 0.165]} (2, 1) 2.1 [1.1, 1.1, 2.8]
   head 0.123 {0: [0.103, 0.085], 1: [0.082, 0.099], 2: [0.064, 0.153]} (2, 1) 1.7 [0.9, 1.1, 2.7]
   bias 0.126 {0: [0.109, 0.085], 1: [0.08, 0.107], 2: [0.063, 0.161]} (2, 1) 15.4 [0.9, 1.1, 2.6]
   headbias 0.134 {0: [0.112, 0.093], 1: [0.087, 0.11], 2: [0.071, 0.162]} (2, 1) 15.8 [1.0, 1.2, 2.5]
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/fajardo-valdez-2024; cat > $TMPDIR/maptest.py <<'E'
import sys,os; sys.path.insert(0,os.getcwd())
import tle_fmri as T, numpy as np, nibabel as nib, ants, tempfile
from scipy import ndimage
def one(sub):
    files=T.list_files(); tpl=T.template(); anat=T.anatomy(files[f"sub-{sub}/anat/sub-{sub}_T1w.nii.gz"]["urls"][0],tpl)
    t1=anat['t1']; a=np.eye(4); a[:3,:3]=np.array(t1.direction)*np.array(t1.spacing); a[:3,3]=t1.origin
    inv=np.linalg.inv(a)@T.LPS; q=nib.affines.apply_affine(inv,anat['pts'].reshape(-1,3))
    s=ndimage.map_coordinates(t1.numpy(),q.T,order=1).reshape(tpl['mask'].shape); w=anat['warped']; m=tpl['mask']
    print(sub,'T1 at pts vs ANTs warp: r',np.corrcoef(s[m],w[m])[0,1],{(ax,k):round(np.corrcoef(np.roll(s,k,ax)[m],w[m])[0,1],3) for ax in range(3) for k in(-1,1)})
    im=T.nifti(T.get(files[f"sub-{sub}/func/sub-{sub}_task-resting_bold.nii.gz"]["urls"][0])); ref=np.asarray(im.dataobj[...,:20],np.float32).mean(3)
    e=T.register_epi(ref,im.affine,t1,anat['brain'])
    epi=T.to_ants(ref,im.affine)
    # same rigid map through ITK
    M=T.LPS@e@T.LPS; tx=ants.create_ants_transform(transform_type='AffineTransform',dimension=3,matrix=M[:3,:3],translation=M[:3,3])
    it=ants.apply_ants_transform_to_image(tx,epi,t1).numpy()
    g=np.stack(np.meshgrid(*[np.arange(n) for n in t1.shape],indexing='ij'),-1).reshape(-1,3)
    mine=ndimage.map_coordinates(ref,nib.affines.apply_affine(np.linalg.inv(im.affine)@e@T.LPS@a,g).T,order=1).reshape(t1.shape)
    b=anat['brain'].numpy()>0; print('EPI by my mapping vs ITK: r',np.corrcoef(it[b],mine[b])[0,1])
    # boundary of EPI against T1 tissue in native T1 space, no MNI grid: where does a z shift put the best fit
    def eta(v):
        k=b&(mine>100); y=v[k]; t=t1.numpy()[k]; lv=lambda x:x
        bb=np.digitize(t,np.percentile(t,np.linspace(0,100,31)[1:-1])); n=np.bincount(bb,minlength=30); mu=np.bincount(bb,y,minlength=30)/n; return (n*(mu-y.mean())**2).sum()/((y-y.mean())**2).sum()
    lev=lambda y:y/np.maximum(ndimage.gaussian_filter(y*b,4)/np.maximum(ndimage.gaussian_filter(b*1.,4),1e-3),1e-3)
    L=lev(mine); print('native-space ratio, z shifts -3..3 voxels:',[round(eta(np.roll(L,k,2)),3) for k in range(-3,4)])
    print('affine z col',im.affine[:3,2].round(2),'T1 sform',nib.as_closest_canonical(T.nifti(T.get(files[f"sub-{sub}/anat/sub-{sub}_T1w.nii.gz"]["urls"][0]))).affine.round(2).tolist())
if __name__=='__main__': one(sys.argv[1])
E
PY=../../executed/fajardo-valdez-2024/.venv/bin/python; ($PY $TMPDIR/maptest.py 04013 & $PY $TMPDIR/maptest.py 32159 & $PY $TMPDIR/maptest.py 04164 & wait) 2>&1 | grep -v Warn; date -u
```

```
04164 T1 at pts vs ANTs warp: r 0.9999999999980259 {(0, -1): np.float64(0.885), (0, 1): np.float64(0.886), (1, -1): np.float64(0.896), (1, 1): np.float64(0.891), (2, -1): np.float64(0.893), (2, 1): np.float64(0.887)}
EPI by my mapping vs ITK: r 0.9631316437745995
native-space ratio, z shifts -3..3 voxels: [np.float64(0.061), np.float64(0.037), np.float64(0.036), np.float64(0.107), np.float64(0.053), np.float64(0.011), np.float64(0.005)]
affine z col [0.21 0.27 2.98] T1 sform [[1.0, 0.0, 0.06, -89.66], [0.0, 1.0, 0.0, -117.26], [-0.06, 0.0, 1.0, -121.64], [0.0, 0.0, 0.0, 1.0]]
32159 T1 at pts vs ANTs warp: r 0.9999999999980791 {(0, -1): np.float64(0.884), (0, 1): np.float64(0.885), (1, -1): np.float64(0.902), (1, 1): np.float64(0.896), (2, -1): np.float64(0.898), (2, 1): np.float64(0.894)}
EPI by my mapping vs ITK: r 0.9674404725160652
native-space ratio, z shifts -3..3 voxels: [np.float64(0.062), np.float64(0.038), np.float64(0.023), np.float64(0.047), np.float64(0.034), np.float64(0.012), np.float64(0.003)]
affine z col [0.07 0.82 2.88] T1 sform [[1.0, -0.04, 0.03, -79.24], [0.04, 1.0, 0.0, -115.77], [-0.03, 0.0, 1.0, -119.47], [0.0, 0.0, 0.0, 1.0]]
04013 T1 at pts vs ANTs warp: r 0.9999999999977524 {(0, -1): np.float64(0.883), (0, 1): np.float64(0.884), (1, -1): np.float64(0.901), (1, 1): np.float64(0.898), (2, -1): np.float64(0.9), (2, 1): np.float64(0.896)}
EPI by my mapping vs ITK: r 0.9672582817687064
native-space ratio, z shifts -3..3 voxels: [np.float64(0.054), np.float64(0.024), np.float64(0.017), np.float64(0.084), np.float64(0.077), np.float64(0.025), np.float64(0.005)]
affine z col [ 0.16 -0.    3.  ] T1 sform [[1.0, 0.0, 0.0, -85.58], [0.0, 1.0, 0.0, -126.37], [0.0, 0.0, 1.0, -142.77], [0.0, 0.0, 0.0, 1.0]]
Sat Jan  2 01:13:27 UTC 2027
```

**Agent**

The T1 mapping is exact, but my EPI mapping agrees with ITK's own resampling at only r = 0.97 where it should be about 1. That could be a real bug, so I'll track it down.

**Agent calls Bash**

```bash
cd entries/fajardo-valdez-2024; cat > $TMPDIR/m2.py <<'E'
import sys,os; sys.path.insert(0,os.getcwd())
import tle_fmri as T, numpy as np, nibabel as nib, ants
from scipy import ndimage
files=T.list_files(); sub='32159'
im=T.nifti(T.get(files[f"sub-{sub}/func/sub-{sub}_task-resting_bold.nii.gz"]["urls"][0])); ref=np.asarray(im.dataobj[...,:20],np.float32).mean(3)
A=im.affine; epi=T.to_ants(ref,A); print(A.round(3)); print('zooms',im.header.get_zooms(), 'col norms',np.sqrt((A[:3,:3]**2).sum(0)), 'orthogonality',np.round((A[:3,:3]/np.sqrt((A[:3,:3]**2).sum(0))).T@(A[:3,:3]/np.sqrt((A[:3,:3]**2).sum(0))),4).tolist())
print('direction',epi.direction.round(4).tolist())
for idx in ([0,0,0],[100,20,5],[10,100,30]):
    print(idx,'ITK',np.round(ants.transform_index_to_physical_point(epi,[i for i in idx]),3),'affine',(T.LPS@A@np.r_[idx,1])[:3].round(3))
# random rigid, resample on a copy of the epi grid both ways
e=T._rigid([1,2,3,.02,.05,-.03]); M=T.LPS@e@T.LPS
tx=ants.create_ants_transform(transform_type='AffineTransform',dimension=3,matrix=M[:3,:3],translation=M[:3,3])
print('apply_to_point',tx.apply_to_point((10.,20.,30.)),(M@[10,20,30,1])[:3])
it=ants.apply_ants_transform_to_image(tx,epi,epi).numpy()
g=np.stack(np.meshgrid(*[np.arange(n) for n in ref.shape],indexing='ij'),-1).reshape(-1,3)
p=nib.affines.apply_affine(np.linalg.inv(A)@e@A,g); mine=ndimage.map_coordinates(ref,p.T,order=1).reshape(ref.shape)
ins=((p>1)&(p<np.array(ref.shape)-2)).all(1).reshape(ref.shape)
print('inside slices only r',np.corrcoef(it[ins],mine[ins])[0,1],'max abs diff',np.abs(it-mine)[ins].max(),'all r',np.corrcoef(it.ravel(),mine.ravel())[0,1])
E
../../executed/fajardo-valdez-2024/.venv/bin/python $TMPDIR/m2.py
```

```
[[-1.86500e+00 -6.80000e-02  6.60000e-02  1.27430e+02]
 [-5.40000e-02  1.79400e+00  8.24000e-01 -1.18932e+02]
 [ 5.80000e-02 -5.11000e-01  2.88400e+00  9.10700e+00]
 [ 0.00000e+00  0.00000e+00  0.00000e+00  1.00000e+00]]
zooms (np.float32(1.867), np.float32(1.867), np.float32(3.0), np.float32(2.0)) col norms [1.86699666 1.86699697 2.99999729] orthogonality [[1.0, 0.0, 0.0], [0.0, 1.0, 0.0], [0.0, 0.0, 1.0]]
direction [[0.9991, 0.0364, -0.0219], [0.029, -0.9611, -0.2747], [0.0311, -0.2738, 0.9613]]
[0, 0, 0] ITK [-127.43   118.932    9.107] affine [-127.43   118.932    9.107]
[100, 20, 5] ITK [60.132 84.338 19.102] affine [60.132 84.338 19.102]
[10, 100, 30] ITK [-103.952  -84.687   45.074] affine [-103.952  -84.687   45.074]
apply_to_point (8.122374534606934, 18.331478118896484, 33.05683517456055) [ 8.12237535 18.3314784  33.05683373]
inside slices only r 0.9999999999997085 max abs diff 0.0016593933 all r 0.9994014341645996
```

**Agent calls Bash**

```bash
cd entries/fajardo-valdez-2024; cat > $TMPDIR/ed2.py <<'E'
import sys,os; sys.path.insert(0,os.environ['TMPDIR'])
from nbed import NB
b=NB('task_fmri.ipynb')
b.sub('c000',('''blocked, `data_missing`: see `finding-task-events` in the first notebook''','''blocked, `data_missing`: see the list of the events files' columns under "Problems in the files" in the first notebook'''),
('''the retention estimate of a three-stage model, and D1 (load spans the trial) turns into the contrast 5/6 retention - 1/6 encoding
- 1/6 retrieval when loads do not differ.''','''the retention estimate of a three-stage model, and D1 (load spans the trial) turns into the contrast 5/6 retention - 1/6 encoding
- 1/6 retrieval of the unscaled regressors when loads do not differ. A cell below checks this against the pseudo-inverse of the six-regressor model.
So the maps are those of a three-stage approximation of the paper's model, under either reading.'''))
b.sub('c001',('''import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

import tle_fmri as T
import tle_stats as S''','''import tle_fmri as T  # first, because it limits the threads of numpy's linear algebra
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

import tle_rest as Q
import tle_stats as S'''))
s=b.src('c003')
s=s[:s.index('# Does the image clock agree')]
b.set('c003',s)
b.after('c003','c003a','markdown','''### Left, right and alignment

The same checks as in the first notebook, for the task runs.''')
b.after('c003a','c003b','code','T.registration_report(R, P)',['registration-check'])
b.after('c003b','c003c','markdown','''### Do the events and the images share a clock?

Visual cortex should follow the two stages with digits on the screen, and sensorimotor cortex the stage with the button press. Moving the events in time
shows where the agreement is best.''')
b.after('c003c','c003d','code','''ck = np.stack([R[s]["clock"] for s in L])
for i, n in enumerate(K.CLOCK):
    m_ = ck[:, i].mean(0)
    bst = K.SHIFTS[ck[:, i].argmax(1)]
    print(f"{n}: mean partial r {m_[K.SHIFTS == 0][0]:.2f} as stored, largest {m_.max():.2f} with the events moved by {K.SHIFTS[m_.argmax()]} s; "
          f"r > 0 as stored in {(ck[:, i][:, K.SHIFTS == 0] > 0).sum()} of {len(L)} runs; best shift per run, median {np.median(bst):.0f} s, within 3 s of zero in {(np.abs(bst) <= 3).sum()}")
stage = {n: np.stack([R[s]["S1"][0][j] for s in L])[:, use] for j, n in ((2, "encoding"), (0, "retention"), (3, "retrieval"))}
areas = {"primary visual": (47, 48), "pre- and postcentral": (13, 14, 33, 34), **K.TEN}
print("\\nmean response (percent, height of the response) by stage and atlas region, 6 mm smoothing:")
print(pd.DataFrame({n: {a: v[:, np.isin(AT, lb)[M]].mean() for a, lb in areas.items()} for n, v in stage.items()}).round(3).to_string())
fig, ax = plt.subplots(figsize=(6, 3))
for i, n in enumerate(K.CLOCK):
    se = ck[:, i].std(0) / np.sqrt(len(L))
    ax.plot(K.SHIFTS, ck[:, i].mean(0), color=[CTL, TLE][i], label=n)
    ax.fill_between(K.SHIFTS, ck[:, i].mean(0) - se, ck[:, i].mean(0) + se, color=[CTL, TLE][i], alpha=.2, linewidth=0)
ax.axvline(0, color=REF, lw=1, ls="--")
ax.axhline(0, color=REF, lw=.8)
ax.set(xlabel="events moved by (s; dashed: as stored)", ylabel="partial correlation", title="Agreement of events and images, mean and SE of 62 runs")
ax.legend(fontsize=7, loc="upper center", bbox_to_anchor=(.5, -.2))
plt.show()''',['clock-check'])
b.after('c003d','c003e','markdown','''### Which voxels are tested

A voxel enters the group maps when every run covers it: inside the slices and with a mean signal above a fifth of the brain's upper quartile.''')
b.after('c003e','c003f','code','''cov = np.stack([R[s]["cover"] for s in L])
edge = np.stack([R[s]["edge"] for s in L])
lost = ~use
print(f"brain voxels {len(use)}, tested {use.sum()} ({use.mean():.0%}); lost because outside the slices in some run {(lost & edge.any(0)).sum()}, because of weak signal only {(lost & ~edge.any(0)).sum()}")
print(f"voxels missing in one run only {((~cov).sum(0) == 1).sum()}, in 2 to 5 {(((~cov).sum(0) > 1) & ((~cov).sum(0) <= 5)).sum()}, in more {((~cov).sum(0) > 5).sum()}; "
      f"share covered per run, min {cov.mean(1).min():.2f} ({L[int(cov.mean(1).argmin())]}), median {np.median(cov.mean(1)):.2f}")
bm = tpl["mask"]
parts = {**K.TEN, "C. frontal operculum": K.C_FO, "I. parietal": K.I_PARIETAL, "C. parietal": K.C_PARIETAL, "orbitofrontal (65, 66)": (65, 66), "temporal pole (15, 16)": (15, 16),
         "inferior temporal (27 to 32)": tuple(range(27, 33)), "occipital pole (95, 96)": (95, 96)}
print("share of each region's voxels that is tested:", {n: round(float(M[np.isin(AT, lb) & bm].mean()), 2) for n, lb in parts.items()})
zz = np.broadcast_to(np.arange(91) * 2 - 72, bm.shape)
print("share tested by height:", {f"z {a} to {a_ - 1}": round(float(M[bm & (zz >= a) & (zz < a_)].mean()), 2) for a, a_ in ((-72, -40), (-40, -20), (-20, 0), (0, 40), (40, 60), (60, 90))})
print("voxels tested in each 4 mm sphere at the Table 1 coordinates:", {n: f"{(T.sphere(x, AF, M.shape) & M).sum()}/{T.sphere(x, AF, M.shape).sum()}" for n, x in T.ROIS.items() if n in (*K.FIG5C, "I.HIPP", "C.HIPP")})
cnt = np.full(bm.shape, np.nan)
cnt[bm] = (~cov).sum(0)
fig, axes = plt.subplots(1, 4, figsize=(11, 3))
for a, (im_, t_) in zip(axes, ((cnt[45].T, "x = 0 mm"), (cnt[:, 60].T, "y = -6 mm"), (cnt[:, :, 28].T, "z = -16 mm"), (cnt[:, :, 66].T, "z = 60 mm"))):
    h = a.imshow(np.where(im_ > 0, im_, np.nan), origin="lower", cmap="Oranges", vmin=0, vmax=31)
    a.contour(np.isfinite(im_), [.5], colors="#333333", linewidths=.8)
    a.set_title(t_, fontsize=9)
    a.axis("off")
fig.colorbar(h, ax=axes, shrink=.8, label="runs of 62 without signal")
fig.suptitle("Where voxels are lost (colour) inside the brain mask (line)", fontsize=10)
plt.show()''',['coverage'])
b.after('c003f','c003g','markdown','''### The two readings of the load regressors

If each load regressor spans the whole trial, the six regressors are linearly dependent and FEAT takes the pseudo-inverse. Here a signal with known stage
effects and no difference between loads is fitted with that model, with loads drawn at random, and compared with the contrast used for D1. The last column is
the contrast without the correction for the heights of the regressors, which an earlier version of this notebook used.''')
b.after('c003g','c003h','code','''e0 = ev[L[0]]
ht = K.stage_regressors(e0, 190).max(0)
print("heights of the unscaled encoding, retention and retrieval regressors:", ht.round(3))
print("weights on the height-scaled regressors:", dict(zip(("D2", "D1"), K.contrasts(ht)[:2].round(3).tolist())))
sim = pd.DataFrame([K.d1_check(e0, 190, np.random.default_rng(i)) for i in range(6)], columns=["six regressors, pseudo-inverse", "contrast used for D1", "without the heights"])
print(sim.round(3).to_string(index=False))''',['d1-check'])
b.sub('c011',('''for k in KEYS:
    m = MAPS[k]["controls > TLE"]''','''# Patients move more: the same test with each subject's mean framewise displacement in the model, and in those who moved little
low = fd < .2
print(f"\\nmotion, group difference in the two regions (S1, controls minus TLE); low-motion subset: mean FD < 0.2 mm, {(low & (g == 0)).sum()} controls and {(low & (g == 1)).sum()} TLE, "
      f"median FD {np.median(fd[low & (g == 0)]):.3f} and {np.median(fd[low & (g == 1)]):.3f}, Mann-Whitney p = {stats.mannwhitneyu(fd[low & (g == 0)], fd[low & (g == 1)]).pvalue:.2f}")
rows = []
for k in (("S1", "D2"), ("S1", "D1")):
    for rd in ("T2", "T3"):
        v = np.column_stack(list(ROI[(*k, rd)][1].values()))
        nm = list(ROI[(*k, rd)][1])
        tf, df = S.ols_t(v, np.column_stack([1 - g, fd - fd.mean(), np.ones(len(g))]), 0)
        pf = 2 * stats.t.sf(np.abs(tf), df)
        tm, _ = S.ols_t(v, np.column_stack([1 - g, fd - fd.mean(), np.ones(len(g))]), 1)
        tl = stats.ttest_ind(v[low & (g == 0)], v[low & (g == 1)])
        for r in ("I.PrG", "I.INS"):
            i = nm.index(r)
            rows.append((*k, rd, r, tf[i], pf[i], S.fdr(pf)[i], tm[i], tl.statistic[i], tl.pvalue[i], S.fdr(tl.pvalue)[i]))
print(pd.DataFrame(rows, columns=["smoothing", "load", "ROI", "region", "t with FD", "p with FD", "FDR with FD", "t of FD", "t low motion", "p low motion", "FDR low motion"]).round(4).to_string(index=False))
for k in KEYS:
    m = MAPS[k]["controls > TLE"]'''))
b.sub('c017',('''fig, ax = plt.subplots(figsize=(7, 3))''','''t = ROI[MAINR][2]
d = ROI[MAINR][1]["C.MFG"]
se = np.sqrt(d[g == 0].var(ddof=1) / (g == 0).sum() + d[g == 1].var(ddof=1) / (g == 1).sum())
print(f"smallest difference under {MAINR}:", (t["controls"] - t["TLE"])[list(K.FIG5C)].sort_values().head(3).round(4).to_dict(), f"percent; standard error of the C.MFG difference {se:.4f}")
judged = [k for k in ROI if k[0] in ("S1", "S2")]
print("of the", len(judged), "readings the criterion names, all nine higher in", [k for k in judged if all((ROI[k][2]["controls"] - ROI[k][2]["TLE"])[h] > 0 for h in K.FIG5C)])
fig, ax = plt.subplots(figsize=(7, 3))'''))
b.sub('c020',('''W = {"active here": lambda k: MAPS[k]["all"]["lab"] > 0, "active in the authors' map": lambda k: (REPO > 3.1) & M, "whole brain": lambda k: M}''',
'''# The criterion searches the regions active during retention. The whole brain is a variant outside it, and decides nothing
W = {"active here": lambda k: MAPS[k]["all"]["lab"] > 0, "active in the authors' map": lambda k: (REPO > 3.1) & M, "variant: whole brain": lambda k: M}'''),
('''        for term in ("glm", "int"):''','''        for term in ("glm1", "glm", "int"):'''),
('''def at_point(''','''def roi_table(term):
    """Scores on ROI means (11 regions, FDR over them for each score): what passes, for each reading of the coordinates."""
    for k in KEYS:
        for rd in ("T1", "T2", "T3"):
            nm = list(ROI[(*k, rd)][1])
            m = Q.score_models(np.column_stack(list(ROI[(*k, rd)][1].values()))[cog], Yc, gc)
            b = m[{"G1": "b1", "G2": "b1adj", "int": "b_int"}[term]]
            q = np.column_stack([S.fdr(m[term][:, j]) for j in range(9)])
            hit = {}
            for j, s in enumerate(T.SCORES):
                h = [nm[i] for i in np.flatnonzero((q[:, j] < .05) & (b[:, j] > 0))]
                if h:
                    hit[s] = h
            line = f"  {k} {rd}: {len(set(hit) - {'AMI'})} of the eight indexes; {hit}"
            if term == "int":
                line = f"  {k} {rd}: smallest FDR p, AMI {q[:, 0].min():.2f}, DMI {q[:, 1].min():.2f}; in the supramarginal gyri " + ", ".join(
                    f"{s} {r} slope difference {b[nm.index(r), j]:.1f}, p {m[term][nm.index(r), j]:.3f}, FDR {q[nm.index(r), j]:.2f}" for j, s in ((0, "AMI"), (1, "DMI")) for r in ("I.SMG", "C.SMG")) + f"; passing, any score: {hit}"
            print(line)


def at_point('''))
s=b.src('c021')
a=s.index('ct = cluster_table("glm")'); z=s.index('print("\\nVWMI and BOLD in a 4 mm sphere')
s=s[:a]+'''CT = {}
for term, n in (("glm1", "BOLD entered before group (G1)"), ("glm", "BOLD adjusted for group (G2)")):
    ct = CT[term] = cluster_table(term)
    print(f"clusters with a positive association, {n} (z > 3.1, cluster p < 0.05):")
    print(ct.round(4).to_string(index=False))
    for w in W:
        print(f"  {n}, {w}, indexes with a cluster:", {k: sorted(set(ct[(ct.smoothing == k[0]) & (ct.load == k[1]) & (ct.searched == w)].score)) for k in KEYS})
    v_ = ct[(ct.score == "VWMI") & (ct.searched != "variant: whole brain")]
    print(f"  largest number of ipsilateral parietal voxels in a VWMI cluster of the searched regions: {v_['in I. parietal'].max() if len(v_) else 0}\\n")
for G in ("G1", "G2"):
    print(f"second reading, score on ROI mean and group, {G}, FDR over the 11 regions of each score (positive slopes):")
    roi_table(G)
'''+s[z:]
b.set('c021',s)
b.sub('c021',('''for k in KEYS:
    z, lab, cl = SM[(*k, "active here", "glm", "VWMI")]
    for i, n, p, pk in cl:
        q = MAPS[k]["c"][cog][:, (lab == i)[M]].mean(1)
        print(f"  {k} cluster of''','''for k, term in [(k, term) for k in KEYS for term in ("glm1", "glm")]:
    z, lab, cl = SM[(*k, "active here", term, "VWMI")]
    for i, n, p, pk in cl:
        q = MAPS[k]["c"][cog][:, (lab == i)[M]].mean(1)
        print(f"  {k} {term} cluster of'''),
('''[SM[(*MAINK, "active here", "glm", s)][0].max() for s in T.SCORES], color=CTL, s=36)''','''[SM[(*MAINK, "active here", "glm1", s)][0].max() for s in T.SCORES], color=CTL, s=36, label="BOLD entered first")
ax[1].scatter(range(9), [SM[(*MAINK, "active here", "glm", s)][0].max() for s in T.SCORES], color=TLE, s=36, marker="D", label="adjusted for group")
ax[1].legend(fontsize=7)'''))
b.sub('c024',('''RA, RD = T.repo_map''','''print("\\nsecond reading, interaction on ROI means, FDR over the 11 regions of each score:")
roi_table("int")
RA, RD = T.repo_map'''),
('SM[(*MAINK, "whole brain", "int", s)][0][(m_ > 3.1) & M]','SM[(*MAINK, "variant: whole brain", "int", s)][0][(m_ > 3.1) & M]'),
('np.where(M, SM[(*MAINK, "whole brain", "int", s)][0], np.nan)','np.where(M, SM[(*MAINK, "variant: whole brain", "int", s)][0], np.nan)'))
b.sub('c027',('SM[(*k, "whole brain", "int", "DMI")]','SM[(*k, "variant: whole brain", "int", "DMI")]'),
('print("variant, mean of the whole-brain DMI cluster found here (chosen for the interaction):")','print("variant, mean of the whole-brain DMI cluster found here. It was chosen for this same interaction, so its r is circular and decides nothing:")'))
b.save()
E
python3 $TMPDIR/ed2.py
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/dev.py'; s=open(p).read()
s=s.replace("        exec(compile(''.join(c['source'])","        src=''.join(c['source'])\n        if os.environ.get('FAST') and c['id'] in ('c073','c082b','c041'): src=src.replace('5000','40').replace(', 1000)',', 20)')\n        if os.environ.get('FAST') and c['id']!='c073': src=src.replace('5000)]','40)]')\n        exec(compile(src")
open(p,'w').write(s)
E
PY=../../executed/fajardo-valdez-2024/.venv/bin/python
FAST=1 $PY $TMPDIR/dev.py cognition_and_resting_state.ipynb c005,c006,c007 > $TMPDIR/cog_f.txt 2>&1; tail -5 $TMPDIR/cog_f.txt; sed -n '/c082b/,$p' $TMPDIR/cog_f.txt; grep -A12 "=== *c073" $TMPDIR/cog_f.txt; date -u
```

```
File "/tmp/claude-1001/dev.py", line 24, in <module>
    exec(compile(src,c['id'],'exec'),G); print(f'--- {time.time()-t:.0f} s',flush=True)
    ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "c008", line 3, in <module>
NameError: name 'json' is not defined. Did you forget to import 'json'?
Sat Jan  2 01:14:56 UTC 2027
```

**Agent calls Bash**

```bash
cd entries/fajardo-valdez-2024; PY=../../executed/fajardo-valdez-2024/.venv/bin/python
FAST=1 $PY $TMPDIR/dev.py cognition_and_resting_state.ipynb > $TMPDIR/cog_f.txt 2>&1; tail -5 $TMPDIR/cog_f.txt; sed -n '/c082b/,$p' $TMPDIR/cog_f.txt; grep -A8 "=== *c073" $TMPDIR/cog_f.txt; date -u
```

**Agent calls Bash**

```bash
cd entries/fajardo-valdez-2024; PY=../../executed/fajardo-valdez-2024/.venv/bin/python
$PY $TMPDIR/prep.py task; date -u
```

```
===  c084 None
ran in 5 min
--- 0 s
total 270.2050428390503
===  c082b ['outcomes-by-pipeline']
                                       jenkinson power joint joint-jenkinson
fig3-nbs-dmn-decrease                          R     R     N               P
fig3-nbs-tpn-decrease                          N     N     N               N
fig3-nbs-dmn-tpn-anticorrelation-lost          N     N     N               N
fig3-edges-fdr                                 N     N     N               N
fig4a-glm-associations                         N     N     N               N
fig4a-sign-within-between                      R     P     N               P
fig4a-example-correlations                     P     P     N               N
inter-hippocampal-fc-delayed-memory            R     P     N               R
ihipp-iprg-fc-negative                         P     P     N               N
fig4a-edges-also-differ-between-groups         N     N     N               N
fig4b-ancova-interactions                      N     N     N               N
fig4b-correlated-in-tle-only                   N     N     N               N
pcc-cpos-fc-negative-in-tle                    N     P     N               N
ps-negative-fc-pairs-in-tle                    N     N     N               N
[... 27 more lines not kept]
```

```
task 58 done in 1809 s
Sat Jan  2 01:49:42 UTC 2027
```

**Agent**

Task preprocessing is cached. Running the revised task notebook against it.

**Agent calls Bash**

```bash
cd entries/fajardo-valdez-2024; PY=../../executed/fajardo-valdez-2024/.venv/bin/python
$PY $TMPDIR/dev.py task_fmri.ipynb > $TMPDIR/task_a.txt 2>&1; tail -4 $TMPDIR/task_a.txt; grep -- '^---' $TMPDIR/task_a.txt | tr '\n' ' '; date -u; cut -c1-330 $TMPDIR/task_a.txt | head -c 27000
```

**Agent calls Bash**

```bash
cut -c1-900 $TMPDIR/task_a.txt | sed -n '/contralateral-frontal/,$p' | head -c 29500
```

```
===  c030 None
ran in 4 min
--- 0 s
total 222.18022274971008
--- 1 s --- 4 s --- 0 s --- 0 s --- 1 s --- 0 s --- 94 s --- 1 s --- 8 s --- 0 s --- 0 s --- 0 s --- 110 s --- 1 s --- 1 s --- 1 s --- 0 s Sat Jan  2 01:53:33 UTC 2027

===  c001 None
62 task runs processed; 0 min
--- 1 s

===  c003 ['sanity']
files in the snapshot: 460 | participants.tsv 4c1e30089147171c860a2455fc88e844785d0473
task sample: {'controls': np.int64(33), 'TLE': np.int64(29)} (paper 33 and 29); with scores: {'controls': np.int64(23), 'TLE': np.int64(26)}
volumes: {190} (paper 190)
mean FD (Power), median: controls 0.150, TLE 0.193 mm; largest 0.92 (35538); Mann-Whitney p = 0.037
T1 to template r: min 0.77, median 0.83
voxels inside every subject's field of view: 161101 of 228483
retention onsets: trials per subject {np.int64(12)} | largest difference between subjects 0.27 s | durations [(4, 10, 4)] | last event ends 364.926 s of 380
--- 4 s

[... 270 more lines not kept]
```

```
===  c014 ['claim:contralateral-frontal-operculum-greater']
smoothing load  (a) clusters TLE > controls  voxels in C.FO  max z in C.FO (b) sphere at  controls     TLE  t TLE - controls    p t    p U
       S1   D2                            0               0         0.8883   (34, 18, 8)    0.2938  0.1687           -2.6471 0.0104 0.0136
       S1   D1                            0               0         0.8367  (34, 26, 10)    0.0548 -0.0409           -3.2501 0.0019 0.0021
       S2   D2                            0               0         1.2017   (34, 18, 8)    0.3217  0.1873           -2.5750 0.0125 0.0192
       S2   D1                            0               0         1.2991  (34, 26, 10)    0.0609 -0.0404           -3.1497 0.0025 0.0023
  S1hp128   D2                            0               0         0.6249   (34, 18, 8)    0.2956  0.1616           -2.7335 0.0082 0.0130
  S1hp128   D1                            0               0         0.7509  (34, 26, 10)    0.0551 -0.0387           -3.1265 0.0027 0.0024
--- 0 s

===  c017 ['claim:fig5c-controls-greater-everywhere']
smoothing load ROI  controls higher, of 9         not in  I.HIPP diff  C.HIPP diff
       S1   D2  T1                      8        [C.SMG]       -0.029       -0.006
       S1   D2  T2                      7 [C.SMG, C.MFG]       -0.029       -0.006
       S1   D2  T3                      9             []       -0.029       -0.006
       S1   D1  T1                      7 [C.SMG, C.MFG]       -0.002       -0.013
       S1   D1  T2                      7 [C.SMG, C.MFG]       -0.002       -0.013
       S1   D1  T3                      7 [C.SMG, C.MFG]       -0.002       -0.013
       S2   D2  T1                      8        [C.SMG]       -0.034       -0.009
       S2   D2  T2                      7 [C.SMG, C.MFG]       -0.034       -0.009
[... 245 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/^VWMI and BOLD in a 4 mm/,$p' $TMPDIR/task_a.txt | cut -c1-1500
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/task-c003f-0.png"
}
```

```
VWMI and BOLD in a 4 mm sphere at (-50.5, -48.5, 43.5); all, controls, TLE (paper: 0.43, p = 0.0018, all):
  ('S1', 'D2'): r = 0.12 (p = 0.408), r = 0.02 (p = 0.927), r = 0.07 (p = 0.732)
  ('S2', 'D2'): r = 0.12 (p = 0.428), r = 0.02 (p = 0.939), r = 0.07 (p = 0.726)
  ('S1', 'D1'): r = 0.18 (p = 0.207), r = -0.07 (p = 0.758), r = 0.35 (p = 0.083)
  ('S2', 'D1'): r = 0.18 (p = 0.213), r = -0.07 (p = 0.764), r = 0.35 (p = 0.078)
  ('S1', 'D2') glm1 cluster of 145 voxels at [-36, 36, 32]: r = 0.60 (chosen for its association)
  ('S1', 'D2') glm cluster of 104 voxels at [-36, 36, 32]: r = 0.60 (chosen for its association)
  ('S2', 'D2') glm1 cluster of 101 voxels at [-36, 36, 32]: r = 0.60 (chosen for its association)
  ('S2', 'D2') glm1 cluster of 47 voxels at [-52, 4, 40]: r = 0.54 (chosen for its association)
  ('S2', 'D2') glm cluster of 72 voxels at [-36, 36, 32]: r = 0.60 (chosen for its association)
--- 1 s

===  c024 ['claim:fig6b-bold-score-group-interaction']
clusters where the slope is steeper in TLE (z > 3.1, cluster p < 0.05), all nine scores:
smoothing load             searched score  voxels      p          peak      z  in I. parietal  in C. parietal
       S1   D2 variant: whole brain   DMI     142 0.0159 [56, -42, 40] 4.3422               0             136
       S2   D2 variant: whole brain   DMI     117 0.0058 [56, -42, 40] 4.4024               0             112
       S1   D1 variant: whole brain    PR     107 0.0435 [64, -28, 38] 3.9282               0             105
       S1   D1 variant: whole brain   VMI     110 0.0394  [52, -2, 34] 4.0770               0               0
       S2   D1 variant: whole brain   VMI      78 0.0346  [52, -2, 34] 4.1293               0               0
[... 43 more lines not kept]
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/task-c003d-0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/task-c003b-0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/task-c021-0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/rest-c082b-0.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd entries/fajardo-valdez-2024; cat > $TMPDIR/look2.py <<'E'
import pickle,os,sys,numpy as np; sys.path.insert(0,'.')
import tle_fmri as T, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from scipy import ndimage
C=os.environ['TMPDIR']+'/cache/'
S=['04027','28620','04169','32159','04001']
fig,ax=plt.subplots(len(S),4,figsize=(12,15))
for a,s in zip(ax,S):
    R=pickle.load(open(C+f'task-{s}.pkl','rb')); F=R['fit']; print(s,round(F['here'],3),{k:round(v,3) for k,v in F['moved'].items() if v==max(F['moved'].values())},'FD',R['m']['power'].mean().round(2),'max_t',round(R['m']['max_t'],1),'T1 r',round(R['r'],2), 'zooms',R['m']['zooms'])
    p=C+f'rest-{s}.pkl'
    if os.path.exists(p): print('   rest fit',round(pickle.load(open(p,'rb'))['fit']['here'],3))
    for i in (0,1):
        e,t=F['epi'][i],F['t1'][i]
        a[2*i].imshow(t.T,origin='lower',cmap='gray'); a[2*i+1].imshow(e.T,origin='lower',cmap='gray',vmax=np.percentile(e,99))
        for x in (a[2*i],a[2*i+1]): x.contour(ndimage.gaussian_filter(t,1).T,[np.percentile(t[e>0],25)],colors='orange',linewidths=.8); x.axis('off')
        a[2*i].set_title(s)
plt.tight_layout(); plt.savefig(os.environ['TMPDIR']+'/look2.png',dpi=65)
E
../../executed/fajardo-valdez-2024/.venv/bin/python $TMPDIR/look2.py; date -u
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/look2.png"
}
```

```
04027 0.02 {(1, 3): 0.074} FD 0.23 max_t 2.3 T1 r 0.87 zooms (np.float32(1.867), np.float32(1.867), np.float32(3.0))
28620 0.023 {(2, 3): 0.052} FD 0.18 max_t 0.6 T1 r 0.82 zooms (np.float32(1.8666667), np.float32(1.8666667), np.float32(2.999999))
   rest fit 0.186
04169 0.055 {(2, 2): 0.123} FD 0.1 max_t 0.9 T1 r 0.8 zooms (np.float32(1.867), np.float32(1.867), np.float32(3.0))
32159 0.095 {(2, 2): 0.162} FD 0.31 max_t 3.4 T1 r 0.77 zooms (np.float32(1.867), np.float32(1.867), np.float32(3.0))
   rest fit 0.088
04001 0.356 {(2, 1): 0.351} FD 0.28 max_t 2.9 T1 r 0.85 zooms (np.float32(1.867), np.float32(1.867), np.float32(3.0))
Sat Jan  2 01:54:04 UTC 2027
```

Result: no output.

**Agent calls Bash**

```bash
cd entries/fajardo-valdez-2024; cat > $TMPDIR/patch4.py <<'E'
exec(open(__import__('os').environ['TMPDIR']+'/patch2.py').read().split("sub('tle_fmri.py'")[0])
s=open('tle_fmri.py').read()
# 1. refinement function before the one-subject section
new='''def refine_epi(ref, affine, e, anat, tpl):
    """Second pass for a run that the first left out of place: moves the rigid transform `e` so as to maximise the
    share of the EPI's variance explained by 30 levels of T1 intensity (the measure of `epi_check`), over the
    brain's voxels inside the slices, first on images smoothed by 6 mm and then as they are."""
    from scipy import optimize
    m = ndimage.binary_erosion(tpl["mask"], iterations=2)
    w = anat["warped"]
    low = lambda y, k, s: ndimage.gaussian_filter(y * k, s) / np.maximum(ndimage.gaussian_filter(k.astype(np.float32), s), 1e-3)
    zooms = np.sqrt((affine[:3, :3] ** 2).sum(0))
    head = ref > 0.3 * np.percentile(ref, 90)
    flat = np.where(head, ref / np.maximum(low(ref, head, 8 / zooms), 1e-3), 1).astype(np.float32)
    t = w / np.maximum(low(w, tpl["mask"], 4), 1e-3)
    pts = anat["pts"][m][::3]
    c = pts.mean(0)
    inv = np.linalg.inv(affine)

    def move(q):
        d = _rigid(np.r_[q[:3], np.asarray(q[3:]) / 50])  # rotations in mm at 50 mm from the centre
        a = np.eye(4)
        a[:3, 3] = c
        b = np.eye(4)
        b[:3, 3] = -c
        return e @ a @ d @ b
    q = np.zeros(6)
    for s in (6 / 2.3548, 0):
        ts = ndimage.gaussian_filter(t, s / 2)[m][::3] if s else t[m][::3]
        f = ndimage.gaussian_filter(flat, s / zooms) if s else flat
        b = np.digitize(ts, np.percentile(ts, np.linspace(0, 100, 31)[1:-1]))

        def cost(q):
            p = nib.affines.apply_affine(inv @ move(q), pts)
            k = ((p >= 0) & (p <= np.array(ref.shape) - 1)).all(1)
            y = ndimage.map_coordinates(f, p[k].T, order=1)
            y = np.clip(y, *np.percentile(y, [1, 99])).astype(float)
            n = np.bincount(b[k], minlength=30)
            mu = np.bincount(b[k], y, minlength=30) / np.maximum(n, 1)
            return -float((n * (mu - y.mean()) ** 2).sum() / ((y - y.mean()) ** 2).sum())
        start = np.vstack([np.zeros(6), np.eye(6) * 3]) + q
        q = optimize.minimize(cost, q, method="Nelder-Mead", options=dict(initial_simplex=start, xatol=.05, fatol=1e-5, maxiter=600)).x
    return move(q), q


'''
i=s.index('# ---------------------------------------------------------------- one subject'); s=s[:i]+new+s[i:]
# 2. use it
a='''    e = register_epi(ref, affine, anat["t1"], anat["brain"])
    grid = ndimage.binary_dilation(tpl["mask"], iterations=3)
'''
assert s.count(a)==1
s=s.replace(a,'''    e = register_epi(ref, affine, anat["t1"], anat["brain"])
    grid = ndimage.binary_dilation(tpl["mask"], iterations=3)
    at = lambda e: ndimage.map_coordinates(ref, nib.affines.apply_affine(np.linalg.inv(affine) @ e, anat["pts"][grid]).T, order=1)
    first, moved = epi_check(at(e)[:, None], grid, anat, tpl, False), None
    top = max(first["moved"], key=first["moved"].get)
    if abs(top[1]) > 1 and first["moved"][top] > first["here"]:  # the best position is more than a voxel away
        e, moved = refine_epi(ref, affine, e, anat, tpl)
''')
a='''                           max_t=float(np.abs(par[:, :3]).max()))
'''
assert s.count(a)==1
s=s.replace(a,'''                           max_t=float(np.abs(par[:, :3]).max()), fit1=first["here"], moved=moved)
''')
a='''    low = np.argsort(f0)[:4]
'''
assert s.count(a)==1
s=s.replace(a,'''    for s in subs:
        if R[s]["m"]["moved"] is not None:
            print(f"  second pass, sub-{s}: correlation ratio {R[s]['m']['fit1']:.3f} to {R[s]['fit']['here']:.3f}, moved by {np.round(R[s]['m']['moved'][:3], 1)} mm and {np.round(np.degrees(R[s]['m']['moved'][3:] / 50), 1)} degrees")
    low = np.argsort(f0)[:4]
''')
open('tle_fmri.py','w').write(s)
E
python3 $TMPDIR/patch4.py
cat > $TMPDIR/rt.py <<'E'
import sys,os,time; sys.path.insert(0,os.getcwd())
import tle_fmri as T, numpy as np, nibabel as nib
from scipy import ndimage
def one(job):
    sub,task,files=job; tpl=T._tpl(); anat=T.anatomy(files[f"sub-{sub}/anat/sub-{sub}_T1w.nii.gz"]["urls"][0],tpl)
    im=T.nifti(T.get(files[f"sub-{sub}/func/sub-{sub}_task-{task}_bold.nii.gz"]["urls"][0])); ref=np.asarray(im.dataobj[...,90:100],np.float32).mean(3); A=im.affine
    grid=ndimage.binary_dilation(tpl["mask"],iterations=3); out=[]
    e=T.register_epi(ref,A,anat["t1"],anat["brain"])
    def chk(e):
        v=ndimage.map_coordinates(ref,nib.affines.apply_affine(np.linalg.inv(A)@e,anat["pts"][grid]).T,order=1)
        f=T.epi_check(v[:,None],grid,anat,tpl,False); k=max(f['moved'],key=f['moved'].get); return round(f['here'],3),k,round(f['moved'][k],3)
    t=time.time(); e2,q=T.refine_epi(ref,A,e,anat,tpl)
    return sub+task,(chk(e),chk(e2),q.round(2).tolist(),round(time.time()-t,1))
if __name__=='__main__':
    files=T.list_files()
    jobs=[('04027','sternberg',files),('28620','sternberg',files),('04169','sternberg',files),('32159','sternberg',files),('32159','resting',files),('04001','sternberg',files),('04013','resting',files),('28620','resting',files)]
    import multiprocessing as mp
    with mp.get_context('spawn').Pool(4) as p:
        for s,o in p.imap_unordered(one,jobs): print(s,*o)
E
../../executed/fajardo-valdez-2024/.venv/bin/python $TMPDIR/rt.py; date -u
```

```
32159sternberg (0.137, (2, 1), 0.202) (0.269, (2, -1), 0.231) [0.03, -1.12, -2.34, -0.28, 0.01, 0.03] 4.4
04027sternberg (0.373, (2, 1), 0.368) (0.44, (2, -1), 0.396) [0.13, -0.04, -1.36, -0.23, -0.1, 0.2] 4.4
28620sternberg (0.083, (1, 2), 0.15) (0.349, (2, -1), 0.315) [-0.21, -1.35, -3.07, 1.36, 0.32, 0.0] 4.7
04169sternberg (0.064, (2, 2), 0.143) (0.347, (2, -1), 0.3) [-0.4, -1.05, -4.42, -2.83, 0.28, 0.37] 5.1
32159resting (0.092, (2, 2), 0.154) (0.251, (2, -1), 0.223) [-0.01, -1.36, -2.95, -0.9, -0.07, -0.06] 4.5
04013resting (0.2, (2, 1), 0.289) (0.378, (2, -1), 0.308) [0.12, -0.33, -2.37, -0.85, -0.06, 0.05] 4.6
28620resting (0.19, (2, 1), 0.249) (0.299, (2, -1), 0.256) [-0.18, -0.53, -1.96, -0.38, 0.24, 0.05] 2.7
04001sternberg (0.35, (2, 1), 0.352) (0.398, (2, -1), 0.339) [0.24, 0.05, -1.21, -0.33, -0.56, -0.17] 3.8
Sat Jan  2 01:57:03 UTC 2027
```

**Agent calls Bash**

```bash
cd entries/fajardo-valdez-2024; mkdir -p $TMPDIR/planB; cp *.py *.ipynb $TMPDIR/planB/; mv $TMPDIR/cache $TMPDIR/cacheB; mkdir $TMPDIR/cache
cat > $TMPDIR/patch5.py <<'E'
exec(open(__import__('os').environ['TMPDIR']+'/patch2.py').read().split("sub('tle_fmri.py'")[0])
sub('tle_fmri.py',[
('''    first, moved = epi_check(at(e)[:, None], grid, anat, tpl, False), None
    top = max(first["moved"], key=first["moved"].get)
    if abs(top[1]) > 1 and first["moved"][top] > first["here"]:  # the best position is more than a voxel away
        e, moved = refine_epi(ref, affine, e, anat, tpl)
''','''    first = epi_check(at(e)[:, None], grid, anat, tpl, False)["here"]
    e, moved = refine_epi(ref, affine, e, anat, tpl)
'''),
('fit1=first["here"]','fit1=first'),
('''    """Second pass for a run that the first left out of place: moves the rigid transform `e` so as to maximise the
    share of the EPI's variance explained by 30 levels of T1 intensity (the measure of `epi_check`), over the
    brain's voxels inside the slices, first on images smoothed by 6 mm and then as they are."""
''','''    """Second pass of the alignment to T1: moves the rigid transform `e` so as to maximise the share of the EPI's
    variance explained by 30 levels of T1 intensity (the measure of `epi_check`), over the brain's voxels inside
    the slices, first on images smoothed by 6 mm and then as they are. The first pass alone, mutual information
    with a T1 cut to the brain, left the EPI 1 to 3 mm too low in most runs."""
'''),
('''    for s in subs:
        if R[s]["m"]["moved"] is not None:
            print(f"  second pass, sub-{s}: correlation ratio {R[s]['m']['fit1']:.3f} to {R[s]['fit']['here']:.3f}, moved by {np.round(R[s]['m']['moved'][:3], 1)} mm and {np.round(np.degrees(R[s]['m']['moved'][3:] / 50), 1)} degrees")
''','''    f1 = np.array([R[s]["m"]["fit1"] for s in subs])
    q = np.array([R[s]["m"]["moved"] for s in subs])
    print(f"the second pass of the alignment raised the ratio in {(f0 > f1).sum()} of {len(subs)} runs (median {np.median(f1):.3f} before, {np.median(f0):.3f} after); it moved the sampling point by "
          f"median {np.round(np.median(q[:, :3], 0), 1)} mm (left-right, front-back, up-down), at most {np.abs(q[:, :3]).max():.1f} mm, and turned it by at most {np.degrees(np.abs(q[:, 3:]).max() / 50):.1f} degrees")
'''),
('''is a Gauss-Newton least-squares fit written here; registration is ANTs (rigid EPI to T1, SyN T1 to
  MNI152NLin6Asym);''','''is a Gauss-Newton least-squares fit written here; registration is ANTs (rigid EPI to T1, SyN T1 to
  MNI152NLin6Asym), with a second pass for EPI to T1 written here (`refine_epi`);'''),
])
E
python3 $TMPDIR/patch5.py; cp $TMPDIR/rt.py /dev/null
cat > $TMPDIR/prep2.py <<'E'
import sys,time,os,pickle,functools
sys.path.insert(0,os.getcwd())
import tle_fmri as T, tle_task as K
C=os.environ['TMPDIR']+'/cache'
_a=T.anatomy; _m={}
def anat(url,tpl):
    if url not in _m: _m.clear(); _m[url]=_a(url,tpl)
    return _m[url]
T.anatomy=anat
def both(job):
    s,files,flip,do=job
    for k,f in (('rest',T.rest_subject),('task',K.task_subject)):
        if k in do and not os.path.exists(f'{C}/{k}-{s}.pkl'): pickle.dump(f((s,files,flip))[1],open(f'{C}/{k}-{s}.pkl','wb'))
    return s
if __name__=='__main__':
    import multiprocessing as mp
    files=T.list_files(); P=T.participants(files); rs=P.cognition_group_comparisons==1; tk=P.task_fmri_vw==1
    sub=[s for s in P.index if P.rs_analysis_fc_conition[s]==1]+[s for s in P.index if (rs[s] or tk[s]) and P.rs_analysis_fc_conition[s]!=1]
    lim=int(sys.argv[1]) if len(sys.argv)>1 else None
    jobs=[(s,files,P.TLEside[s]=='Right-TLE',[k for k,v in (('rest',rs[s]),('task',tk[s])) if v]) for s in sub[:lim]]
    t=time.time()
    with mp.get_context('spawn').Pool(4,maxtasksperchild=6) as p: n=len(list(p.imap_unordered(both,jobs)))
    print(n,'subjects',round(time.time()-t),'s')
E
PY=../../executed/fajardo-valdez-2024/.venv/bin/python; $PY $TMPDIR/prep2.py 8
cat > $TMPDIR/cmp.py <<'E'
import pickle,os,sys,glob,numpy as np; sys.path.insert(0,'.')
import tle_fmri as T, tle_rest as Q
C=os.environ['TMPDIR']; files=T.list_files(); P=T.participants(files); L=list(P.index[P.rs_analysis_fc_conition==1])
B={s:pickle.load(open(f'{C}/cacheB/rest-{s}.pkl','rb'))['fc'] for s in L}
m=Q.match_authors(Q.authors_matrices(),[B[s]['jenkinson'] for s in L]); iu=tuple(Q.PAIRS.T)
au=m['matched'][:,iu[0],iu[1]]; am=au.mean(0)
rows=[]
for i,s in enumerate(L):
    f=f'{C}/cache/rest-{s}.pkl'
    if not os.path.exists(f): continue
    N=pickle.load(open(f,'rb')); row=[s]
    for k in ('jenkinson','power'):
        mb=np.mean([B[x][k][iu] for x in L],0)
        row+= [round(np.corrcoef(au[i]-am,v[iu]-mb)[0,1],3) for v in (B[s][k],N['fc'][k])]
    rows.append(row); print(*row,'fit',round(N['m']['fit1'],3),round(N['fit']['here'],3),N['m']['moved'].round(1))
r=np.array([x[1:] for x in rows],float); print('mean (jenk before, after, power before, after)',r.mean(0).round(3))
E
$PY $TMPDIR/cmp.py; date -u
```

```
8 subjects 348 s
04013 0.375 0.532 0.369 0.523 fit 0.2 0.374 [ 0.1 -0.4 -2.3 -0.6 -0.6  0. ]
04164 0.754 0.724 0.753 0.723 fit 0.256 0.299 [-0.1 -0.2 -1.  -0.4  0.1  0. ]
04165 0.719 0.738 0.718 0.737 fit 0.228 0.308 [-0.1 -0.3 -1.7 -0.7 -0.2 -0.1]
04166 0.704 0.732 0.681 0.72 fit 0.165 0.237 [ 0.1 -0.1 -1.9 -0.4  0.   0.4]
04170 0.412 0.472 0.416 0.474 fit 0.216 0.358 [ 0.1 -0.5 -2.2 -0.7  0.1 -0.1]
04171 0.624 0.645 0.626 0.64 fit 0.311 0.378 [-0.3 -0.2 -1.2 -0.4  0.1  0.1]
04173 0.855 0.858 0.858 0.851 fit 0.307 0.39 [ 0.2 -0.3 -1.5 -0.7 -0.2  0.1]
04178 0.796 0.802 0.809 0.806 fit 0.249 0.354 [-0.   0.3 -2.  -0.  -0.1 -0.2]
mean (jenk before, after, power before, after) [0.655 0.688 0.654 0.684]
Sat Jan  2 02:03:33 UTC 2027
```

**Agent calls Bash**

```bash
cd entries/fajardo-valdez-2024
python3 - <<'E'
import sys,os; sys.path.insert(0,os.environ['TMPDIR'])
from nbed import NB
b=NB('cognition_and_resting_state.ipynb')
b.sub('c072',('the two `joint` pipelines and the four more seeds have 1000.','the two `joint` pipelines and the four more seeds have 500.'))
b.sub('c073',('seed(OF[k], i), 1000)','seed(OF[k], i), 500)'),('seed(OF[k]), 1000)','seed(OF[k]), 500)'))
b.save()
E
PY=../../executed/fajardo-valdez-2024/.venv/bin/python
$PY $TMPDIR/prep2.py; date -u; rm -f $TMPDIR/figs/*
($PY $TMPDIR/dev.py task_fmri.ipynb > $TMPDIR/task_b.txt 2>&1 &
$PY $TMPDIR/dev.py cognition_and_resting_state.ipynb > $TMPDIR/cog_b.txt 2>&1 & wait); tail -3 $TMPDIR/task_b.txt $TMPDIR/cog_b.txt; $PY $TMPDIR/cmp.py | tail -1; date -u
```

```
Exit code 143
Command timed out after 1h 30m 0s
66 subjects 2374 s
Sat Jan  2 02:43:21 UTC 2027
```

**Agent calls Bash**

```bash
date -u; ps aux | grep -c "dev.py"; ps aux --sort=-%cpu | head -8 | cut -c1-150; free -g | head -2; tail -5 $TMPDIR/task_b.txt; echo ----; tail -12 $TMPDIR/cog_b.txt | cut -c1-300; grep -- '^---\|^===' $TMPDIR/cog_b.txt | paste - - | awk '{print $2,$(NF-1)}' | tr '\n' ';'
```

```
Sat Jan  2 03:33:51 UTC 2027
2
USER         PID %CPU %MEM    VSZ   RSS TTY      STAT START   TIME COMMAND
runner         2 25.0  0.0  10624  6312 ?        S    03:33   0:00 /bin/bash -c exec 3<&- || exit 126; source /home/runner/.claude/shell-snapshots/sna
runner         7  0.0  0.0   9964  4104 ?        R    03:33   0:00 ps aux --sort=-%cpu
runner         8  0.0  0.0  17604  7516 ?        S    03:33   0:00 head -8
runner         9  0.0  0.0  17544  7600 ?        S    03:33   0:00 cut -c1-150
               total        used        free      shared  buff/cache   available
Mem:              15           1           7           0           6          14

===  c030 None
ran in 6 min
--- 0 s
total 376.4623131752014
----
 I.PrG-I.FP    PS               0.37      0.3603      0.0769         -0.46 -0.0852 0.7135       False         0.2394
('joint-jenkinson', 'r')
       edge score  paper r, controls  r controls  p controls  paper r, TLE   r TLE  p TLE  TLE within  p interaction
I.PPL-I.SMG    PS               0.16      0.1545      0.4609         -0.57 -0.6612 0.0011       False         0.0004
 I.PrG-I.FP    PS               0.37      0.4019      0.0464         -0.46 -0.0862 0.7104       False         0.2179
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/fajardo-valdez-2024; cat > $TMPDIR/sca.py <<'E'
import pickle,os,sys,time,numpy as np; sys.path.insert(0,'.')
import tle_fmri as T, tle_rest as Q, tle_stats as S, zlib
if __name__=='__main__':
    C=os.environ['TMPDIR']; t0=time.time()
    if not os.path.exists(C+'/sm.npz'):
        files=T.list_files(); P=T.participants(files); L=list(P.index[P.rs_analysis_fc_conition==1]); g=(P.loc[L].Group=='Patient').astype(int).values
        R=[pickle.load(open(f'{C}/cache/rest-{s}.pkl','rb'))['seeds'] for s in L]; tpl=T.template()
        ok=np.all([r['jenkinson']!=0 for r in R],(0,1)); BM=np.zeros_like(tpl['mask']); BM[tpl['mask']]=ok
        np.savez(C+'/sm.npz',g=g,BM=BM,**{k:np.stack([r[k][:,ok] for r in R]) for k in ('jenkinson','power')})
    d=np.load(C+'/sm.npz'); g,BM=d['g'],d['BM']; y=d['jenkinson'][:,0]; print('load',time.time()-t0, y.shape)
    nei=S.neighbours(BM); z=np.arctanh(y); t=S.two_sample_t(z,g)
    S.tfce_map(t,nei); o=S._order(t); S.tfce_max(t.astype(float),nei,o,len(o))
    def tm(f,n=10):
        a=time.time(); [f() for _ in range(n)]; return round((time.time()-a)/n*1e3,1)
    print('order',tm(lambda:S._order(t)),'max',tm(lambda:S.tfce_max(t.astype(np.float64),nei,o,len(o))))
    a=time.time(); S.randomise(z,g,nei,0,50); print('50 perms, 1 proc',time.time()-a)
    m={'a':y}; a=time.time(); Q.seed_tests(m,g,BM,[('a','z',i,100) for i in range(4)]); print('4x100, 4 procs',time.time()-a)
    a=time.time(); Q.seed_tests(m,g,BM,[('a','z',i,300) for i in range(4)]); print('4x300, 4 procs',time.time()-a)
E
timeout 150 ../../executed/fajardo-valdez-2024/.venv/bin/python $TMPDIR/sca.py; date -u
```

```
load 2.030648946762085 (46, 208676)
order 1.1 max 8.4
50 perms, 1 proc 1.4750819206237793
4x100, 4 procs 13.37893795967102
4x300, 4 procs 38.13864350318909
Sat Jan  2 03:35:12 UTC 2027
```

**Agent calls Bash**

```bash
cd entries/fajardo-valdez-2024; cat > $TMPDIR/patch6.py <<'E'
import re
s=open('tle_stats.py').read()
a=s.index('@nb.njit(cache=False, nogil=True)\ndef tfce_max'); b=s.index('def _order(t):')
s=s[:a]+'''@nb.njit(cache=False)
def tfce_max(t, order, cell, step, par, size, last, best):
    """Largest value of `tfce` over the voxels, without the map. All members of a set gain the same from the
    time they are joined, so each set needs to carry only the largest sum among its members. Works on a padded
    grid (`cell` is the place of each voxel in it, `step` its three strides), which needs no table of neighbours;
    the last four arguments are work space of the size of that grid."""
    par[:] = -1
    for i in order:
        h = np.float64(t[i])
        h3 = h * h * h
        b = cell[i]
        par[b], size[b], last[b], best[b] = b, 1, h3, 0.
        here = b
        for d in step:
            for j in (here + d, here - d):
                if par[j] < 0:
                    continue
                a = j
                while par[a] != a:
                    par[a] = par[par[a]]
                    a = par[a]
                if a == b:
                    continue
                best[a] += np.sqrt(size[a]) * (last[a] - h3) / 3
                best[b] += np.sqrt(size[b]) * (last[b] - h3) / 3
                last[a] = last[b] = h3
                if size[a] < size[b]:
                    a, b = b, a
                par[b] = a
                size[a] += size[b]
                best[a] = max(best[a], best[b])
                b = a
    top = 0.
    for i in order:
        c = cell[i]
        if par[c] == c:
            top = max(top, best[c] + np.sqrt(size[c]) * last[c] / 3)
    return top


'''+s[b:]
a=s.index('def randomise(')
s=s[:a]+'''def group_t(yc, ss, labels):
    """Student's t of group 0 minus group 1 for each row of `labels` (relabellings x subjects), from centred data."""
    n1 = labels.shape[1]
    nb1 = labels[0].sum()
    na = n1 - nb1
    m0 = (labels == 0).astype(np.float32) @ yc / np.float32(na)  # the mean of group 1 is -m0 na / nb1
    for m in m0:
        d = m * np.float32(1 + na / nb1)
        sw = np.maximum(ss - d ** 2 * np.float32(na * nb1 / n1), 1e-12)
        yield d / np.sqrt(sw * np.float32((1 / na + 1 / nb1) / (n1 - 2)))


def padded(mask):
    """Place of each voxel of the mask in a grid with a border of one, its strides and its size."""
    w = np.argwhere(mask)
    w = w - w.min(0) + 1
    sh = w.max(0) + 2
    step = np.array([sh[1] * sh[2], sh[2], 1])
    return (w @ step).astype(np.int64), step.astype(np.int64), int(sh.prod())


def null_maxima(y, g, grid, perms, batch=16):
    """Largest TFCE over voxels for g0 > g1 and g1 > g0 under each relabelling (rows of `perms`)."""
    cell, step, size = grid
    work = np.empty(size, np.int32), np.empty(size, np.int32), np.empty(size), np.empty(size)
    yc = (y - y.mean(0)).astype(np.float32)
    ss = (yc ** 2).sum(0)
    out = []
    for i in range(0, len(perms), batch):
        for t in group_t(yc, ss, g[perms[i:i + batch]]):
            out.append([tfce_max(u, _order(u), cell, step, *work) for u in (t, -t)])
    return np.array(out).reshape(-1, 2)
'''
open('tle_stats.py','w').write(s)
s=open('tle_rest.py').read()
a=s.index('_SCA = {}')
s=s[:a]+'''_SCA = {}


def _sca_chunk(job):
    i, perms = job
    k, scale = _SCA["jobs"][i][:2]
    y = _SCA["data"][k]
    return i, S.null_maxima(np.arctanh(np.clip(y, -.9999, .9999)) if scale == "z" else y, _SCA["g"], _SCA["grid"], perms)


def seed_tests(maps, g, mask, jobs, procs=4, chunk=125):
    """The two-group test of randomise (TFCE, maximum over voxels) for each job (seed map, scale, random seed,
    permutations); maps is seed map -> subjects x voxels of `mask`. The first relabelling is the true one. Returns
    {job: (t, (p controls > TLE, p TLE > controls) per voxel, smallest p)}."""
    import multiprocessing as mp
    nei = S.neighbours(mask)
    n = len(g)
    todo = []
    for i, (_, _, sd, m) in enumerate(jobs):
        rng = np.random.default_rng(sd)
        perms = np.array([rng.permutation(n) for _ in range(m - 1)])
        todo += [(i, perms[a:a + chunk]) for a in range(0, m - 1, chunk)]
    _SCA.update(data=maps, g=g, grid=S.padded(mask), jobs=jobs)
    got = {i: [] for i in range(len(jobs))}
    with mp.get_context("fork").Pool(procs) as pool:
        for i, mx in pool.imap_unordered(_sca_chunk, todo):
            got[i].append(mx)
    out = {}
    for i, job in enumerate(jobs):
        y = maps[job[0]]
        y = np.arctanh(np.clip(y, -.9999, .9999)) if job[1] == "z" else y
        yc = (y - y.mean(0)).astype(np.float32)
        t = next(S.group_t(yc, (yc ** 2).sum(0), g[None]))
        p = []
        for j, u in enumerate((t, -t)):
            obs = S.tfce_map(u, nei)
            s = np.sort(np.r_[obs.max(), np.concatenate(got[i])[:, j]])
            p.append((len(s) - np.searchsorted(s, obs - 1e-9 * s[-1], side="left")) / len(s))
        out[job] = (t, p, [float(a.min()) for a in p])
    return out
'''
open('tle_rest.py','w').write(s)
E
cp tle_stats.py $TMPDIR/old_stats.py; cp tle_rest.py $TMPDIR/old_rest.py
python3 $TMPDIR/patch6.py
cat > $TMPDIR/sca2.py <<'E'
import os,sys,time,numpy as np; sys.path.insert(0,'.')
import tle_rest as Q, tle_stats as S
if __name__=='__main__':
    d=np.load(os.environ['TMPDIR']+'/sm.npz'); g,BM=d['g'],d['BM']; y=d['jenkinson'][:,0]
    a=time.time(); new=Q.seed_tests({'a':y},g,BM,[('a','z',i,500) for i in range(4)]); print('2000 perms, 4 procs',round(time.time()-a,1))
    sys.path.insert(0,os.environ['TMPDIR']); import old_stats as O
    nei=O.neighbours(BM); z=np.arctanh(y); t,obs,mx=O.randomise(z,g,nei,0,60)
    a=time.time(); rng=np.random.default_rng(0); pm=np.array([rng.permutation(len(g)) for _ in range(59)]); m2=S.null_maxima(z,g,S.padded(BM),pm); print('one proc 59 perms',round(time.time()-a,1))
    print('largest relative difference from the earlier code',np.abs(m2/mx[1:]-1).max(), 't',np.abs(new[('a','z',0,500)][0]-t).max())
    print([v[2] for v in new.values()])
E
timeout 200 ../../executed/fajardo-valdez-2024/.venv/bin/python $TMPDIR/sca2.py; date -u
```

```
2000 perms, 4 procs 24.2
one proc 59 perms 1.6
largest relative difference from the earlier code 33.05534133737339 t 8.094791592583306e-07
[[0.36, 0.514], [0.35, 0.518], [0.362, 0.538], [0.376, 0.552]]
Sat Jan  2 03:36:36 UTC 2027
```

**Agent**

Faster, at 12 ms per permutation, but it does not agree with the earlier code, so I can't use it yet. Finding the discrepancy first.

**Agent calls Bash**

```bash
cd entries/fajardo-valdez-2024; cat > $TMPDIR/dbg.py <<'E'
import os,sys,numpy as np; sys.path[:0]=['.',os.environ['TMPDIR']]
import tle_stats as S, old_stats as O
d=np.load(os.environ['TMPDIR']+'/sm.npz'); g,BM=d['g'],d['BM']; z=np.arctanh(d['jenkinson'][:,0]); nei=S.neighbours(BM)
rng=np.random.default_rng(0); pm=np.array([rng.permutation(len(g)) for _ in range(6)])
yc=(z-z.mean(0)).astype(np.float32); ss=(yc**2).sum(0); cell,step,size=S.padded(BM); w=(np.empty(size,np.int32),np.empty(size,np.int32),np.empty(size),np.empty(size))
t,obs,mx=O.randomise(z,g,nei,0,7)
for i,u in enumerate(S.group_t(yc,ss,g[pm])):
    ref=O.two_sample_t(z,g[pm[i]])
    for v,r,q in ((u,ref,0),(-u,-ref,1)):
        print(i,q,'t diff',np.abs(v-r).max().round(5),'exact map',O.tfce_map(r.astype(np.float32),nei).max().round(1),'new',round(S.tfce_max(v,S._order(v),cell,step,*w),1),'old randomise',mx[i+1,q].round(1))
E
../../executed/fajardo-valdez-2024/.venv/bin/python $TMPDIR/dbg.py
```

```
0 0 t diff 2e-05 exact map 276.4 new 276.4 old randomise 276.4
0 1 t diff 2e-05 exact map 251.3 new 251.3 old randomise 251.3
1 0 t diff 2e-05 exact map 192.1 new 192.1 old randomise 192.1
1 1 t diff 2e-05 exact map 505.0 new 505.0 old randomise 505.0
2 0 t diff 1e-05 exact map 343.4 new 343.4 old randomise 343.4
2 1 t diff 1e-05 exact map 329.7 new 329.7 old randomise 329.7
3 0 t diff 2e-05 exact map 318.0 new 318.0 old randomise 318.0
3 1 t diff 2e-05 exact map 235.3 new 235.3 old randomise 235.3
4 0 t diff 2e-05 exact map 160.6 new 160.6 old randomise 4223.7
4 1 t diff 2e-05 exact map 422.5 new 422.5 old randomise 422.5
5 0 t diff 2e-05 exact map 12779.6 new 568.2 old randomise 568.2
5 1 t diff 2e-05 exact map 148.8 new 148.8 old randomise 148.8
```

**Agent calls Bash**

```bash
cd entries/fajardo-valdez-2024; python3 - <<'E'
s=open('tle_stats.py').read()
a='''    """Voxels with t > 0 from high to low, in 65535 steps of the maximum: an integer radix sort, several times
    faster than a float sort."""
'''
assert a in s
s=s.replace(a,'''    """Voxels with t > 0 from high to low, in 65535 steps of the maximum: an integer radix sort, several times
    faster than a float sort. Rounding can put the maximum itself a step too high, which would wrap around and
    sort it last, hence the limit."""
''')
b='(65535 - np.ceil(t[pos] * (65535 / t[pos].max()))).astype(np.uint16)'
assert s.count(b)==1
s=s.replace(b,'(65535 - np.minimum(np.ceil(t[pos] * (65535 / t[pos].max())), 65535)).astype(np.uint16)')
open('tle_stats.py','w').write(s)
import os
o=os.environ['TMPDIR']+'/old_stats.py'; q=open(o).read(); open(o.replace('old_stats','buggy'),'w').write(q); open(o,'w').write(q.replace(b,'(65535 - np.minimum(np.ceil(t[pos] * (65535 / t[pos].max())), 65535)).astype(np.uint16)'))
E
cat > $TMPDIR/dbg2.py <<'E'
import os,sys,time,numpy as np; sys.path[:0]=['.',os.environ['TMPDIR']]
import tle_stats as S, old_stats as O, tle_rest as Q, buggy as G
from scipy import ndimage
if __name__=='__main__':
    d=np.load(os.environ['TMPDIR']+'/sm.npz'); g,BM=d['g'],d['BM']; z=np.arctanh(d['jenkinson'][:,0]); nei=S.neighbours(BM); gr=S.padded(BM)
    rng=np.random.default_rng(0); pm=np.array([rng.permutation(len(g)) for _ in range(150)]); m2=S.null_maxima(z,g,gr,pm)
    ex=np.array([[S.tfce_map(u.astype(np.float32),nei).max() for u in (t,-t)] for t in (O.two_sample_t(z,g[p]) for p in pm)])
    bg=np.array([[G.tfce_map(u.astype(np.float32),nei).max() for u in (t,-t)] for t in (O.two_sample_t(z,g[p]) for p in pm)])
    print('fixed: largest rel diff, fast vs exact map over 300 maxima',np.abs(m2/ex-1).max()); print('old ordering: maxima wrong by >1% in',(np.abs(bg/ex-1)>.01).sum(),'of 300')
    # brute force on a 12-cube
    m=np.ones((12,12,12),bool); w=S.padded(m); wk=(np.empty(w[2],np.int32),np.empty(w[2],np.int32),np.empty(w[2]),np.empty(w[2])); st=ndimage.generate_binary_structure(3,1); e=[]
    for i in range(12):
        x=ndimage.gaussian_filter(np.random.default_rng(i).normal(size=m.shape),1).astype(np.float32)[m]; x/=x.std(); hs,dh=np.linspace(0,x.max(),4001,retstep=True); o=np.zeros(len(x))
        for h in hs[:-1]+dh/2:
            l,_=ndimage.label(x.reshape(m.shape)>h,st); q=np.bincount(l.ravel()).astype(float); q[0]=0; o+=np.sqrt(q[l.ravel()])*h*h*dh
        e.append(max(abs(S.tfce_max(x,S._order(x),w[0],w[1],*wk)/o.max()-1), np.abs(S.tfce_map(x,S.neighbours(m))-o).max()/o.max()))
    print('against brute force, 12 fields, largest rel diff',max(e))
E
timeout 170 ../../executed/fajardo-valdez-2024/.venv/bin/python $TMPDIR/dbg2.py; date -u
```

```
fixed: largest rel diff, fast vs exact map over 300 maxima 7.235234146252267e-07
old ordering: maxima wrong by >1% in 29 of 300
against brute force, 12 fields, largest rel diff 0.0002522397090370671
Sat Jan  2 03:37:31 UTC 2027
```

**Agent calls Bash**

```bash
cd  grep -n "add_argument\|max_minutes\|max-minutes" tools/entry.py | head -40; grep -rn "author-revise\|entry.py\|executed" .github/workflows/attempt.yml | cut -c1-220 | head -50
```

```
29:that takes longer than --max-minutes fails, even if it ran without error.
562:                   max_minutes: float) -> int:
568:    if lock(entry_dir, version) or run(entry_dir, output_dir, timeout, max_minutes, fresh=True):
615:def reusable(entry_dir: Path, output_dir: Path, max_minutes: float) -> dict | None:
626:            if not r["ok"] or r["seconds"] > max_minutes * 60 or file_hash(output_dir / r["notebook"]) != r["sha256"]:
633:def run(entry_dir: Path, output_dir: Path, timeout: int, max_minutes: float, fresh: bool = False) -> int:
635:    stamp = None if fresh else reusable(entry_dir, output_dir, max_minutes)
671:        if ok and seconds > max_minutes * 60:
673:            error = f"took {seconds / 60:.0f} minutes; the limit is {max_minutes:.0f}"
735:    parser.add_argument("command", choices=["lock", "check", "run", "all", "handover", "upgrade-python", "hash"])
736:    parser.add_argument("entry", type=Path, nargs="+",
738:    parser.add_argument("--output-dir", type=Path, help="where executed notebooks go")
739:    parser.add_argument("--timeout", type=int, default=3600, help="seconds allowed per cell")
740:    parser.add_argument("--max-minutes", type=float, default=60,
742:    parser.add_argument("--fresh", action="store_true",
744:    parser.add_argument("--python", help="lock: the Python version to lock for (default: the entry's); "
746:    parser.add_argument("--before", type=Path, help="upgrade-python: the executed notebooks to compare with "
781:                              args.timeout, args.max_minutes)
791:    return run(entry_dir, output_dir, args.timeout, args.max_minutes, args.fresh)
28:        options: [author, author-answers, verifier-1, author-revise-1, verifier-2, author-revise-2, verifier-3, author-revise-3, reconcile, recorder]
```

**Agent calls Bash**

```bash
cd entries/fajardo-valdez-2024; cat > $TMPDIR/sca3.py <<'E'
import os,sys,time,pickle,numpy as np,zlib; sys.path.insert(0,'.')
import tle_rest as Q, tle_fmri as T
if __name__=='__main__':
    C=os.environ['TMPDIR']; d=np.load(C+'/sm.npz'); g,BM=d['g'],d['BM']; maps={(w,k):d[w][:,i] for w in ('jenkinson','power') for i,k in enumerate(T.SEEDS)}
    OF={"I.INS":"fig6c-insula-seeds","C.INS":"fig6c-insula-seeds","I.SMG":"fig6c-ismg-ifp-seeds","I.FP":"fig6c-ismg-ifp-seeds","C.HIPP":"fig6c-hippocampal-seeds","I.HIPP":"fig6c-hippocampal-seeds"}
    sd=lambda k,i=0: zlib.crc32(f"fajardo-valdez-2024/{OF[k]}".encode())+1000*i
    W={'a':[((w,k),sc,sd(k),5000) for w,sc in (('jenkinson','z'),) for k in T.SEEDS]+[((w,k),sc,sd(k),5000) for w,sc in (('jenkinson','r'),('power','z')) for k in ('I.INS','C.INS')]}
    a=time.time(); o=Q.seed_tests(maps,g,BM,W['a']); print('s',round(time.time()-a))
    for j,(t,p,low) in o.items():
        print(j,[round(v,4) for v in low],[int((q<.05).sum()) for q in p])
    pickle.dump(o,open(C+'/sca_a.pkl','wb'))
E
../../executed/fajardo-valdez-2024/.venv/bin/python $TMPDIR/sca3.py; date -u
```

**Agent calls Bash**

```bash
cd entries/fajardo-valdez-2024; sed -n '/c025b /,/=== *c041/p' $TMPDIR/cog_b.txt | cut -c1-260 | head -c 29000
```

**Agent calls Bash**

```bash
sed -n '/=== *c041/,$p' $TMPDIR/cog_b.txt | cut -c1-420 | head -c 29500
```

```
s 550
(('jenkinson', 'I.INS'), 'z', 94072840, 5000) [0.3026, 0.4812] [0, 0]
(('jenkinson', 'C.INS'), 'z', 94072840, 5000) [0.3402, 0.098] [0, 0]
(('jenkinson', 'I.SMG'), 'z', 3523460893, 5000) [0.617, 0.0214] [0, 1994]
(('jenkinson', 'I.FP'), 'z', 3523460893, 5000) [0.258, 0.005] [0, 7960]
(('jenkinson', 'C.HIPP'), 'z', 426013936, 5000) [0.2086, 0.5448] [0, 0]
(('jenkinson', 'I.HIPP'), 'z', 426013936, 5000) [0.033, 0.2032] [44, 0]
(('jenkinson', 'I.INS'), 'r', 94072840, 5000) [0.2644, 0.4812] [0, 0]
(('jenkinson', 'C.INS'), 'r', 94072840, 5000) [0.296, 0.1018] [0, 0]
(('power', 'I.INS'), 'z', 94072840, 5000) [0.3644, 0.417] [0, 0]
(('power', 'C.INS'), 'z', 94072840, 5000) [0.291, 0.1204] [0, 0]
Sat Jan  2 03:47:03 UTC 2027
```

```
===  c025b ['registration-check']
hippocampal asymmetry 200 (R - L) / (R + L), from the T1 warp here against participants.tsv: r = 0.78 over 51 subjects (a left-right exchange would change its sign)
  Healthy: 25 subjects, median asymmetry here -2.2%; right side smaller in 16
  Left-TLE: 17 subjects, median asymmetry here 4.2%; right side smaller in 6
  Right-TLE: 11 subjects, median asymmetry here -3.9%; right side smaller in 9
EPI on T1, correlation ratio: in place min 0.199, median 0.345; moved by 6 mm median 0.037. Best of all positions: in place in 53, one voxel (2 mm) away in 0, further in 0 []
the second pass of the alignment raised the ratio in 53 of 53 runs (median 0.249 before, 0.345 after); it moved the sampling point by median [ 0.1 -0.1 -1.6] mm (left-right, front-back, up-down), at most 3.0 mm, and turned it by at most 1.7 degrees
lowest four: {'04245': 0.199, '29096': 0.201, '32310': 0.204, '32436': 0.212}
--- 0 s

===  c027 ['authors-matrices']
                 group mean r, Table 1  group mean r, Table 1 reversed  subjects whose best match is their assigned one  median r, assigned  median r, second best
power                            0.642                           0.977                                             45.0               0.668                  0.318
jenkinson                        0.638                           0.978                                             45.0               0.669                  0.321
joint                            0.608                           0.974                                             33.0               0.528                  0.310
joint-jenkinson                  0.638                           0.975                                             46.0               0.619                  0.319
order of the authors' subjects, by this match: [('Right', 9), ('Left', 12), ('Healthy', 25)] | blocks: 3
Right-TLE: median r with the authors' matrix as processed 0.73, with the sides exchanged 0.05; higher as 
[... 210 more lines not kept]
```

```
===  c041 ['claim:s3-covariates']
edges at p < 0.05 in all seven models, and edges passing FDR in each:
       matrices onset as controls  in all 7  n  FDR group  FDR onset  FDR age+sex  FDR MTS  FDR volumes  FDR onset+MTS  FDR onset+volumes  min FDR p, 6 models
      jenkinson    onset     zero         2 46          3          0            4        0            0              0                  0                0.033
      jenkinson    onset      age         4 46          3          2            4        0            0              0                  1                0.033
      jenkinson duration     zero         1 46          3          1            4        0            0              0                  0                0.004
      jenkinson duration      age         3 46          3          1            4        0            0              0                  0                0.017
          power    onset     zero         1 46          1          0            2        0            0              0                  0                0.021
          power    onset      age         4 46          1          3            2        0            0              0                  0                0.021
          power duration     zero         1 46          1          1            2        0            0              0                  0                0.005
          power duration      age         4 46          1          1            2        0            0              0                  0                0.020
          joint    onset     zero         7 46          0          0            0        1            3              0                  0                0.036
          joint    onset      age         7 46          0          0            0        1            3              1                  0                0.014
          joint duration     zero         2 46          0          2            0        1            3              8                  0          
[... 282 more lines not kept]
```

## Prompt

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent
User (single real message): I am the **author** of reproduction attempt `fajardo-valdez-2024-01` (entry `entries/fajardo-valdez-2024`) in the repo ` An independent verifier's round-1 report is `transcripts/fajardo-valdez-2024/verifier-1-report.md`. Follow `docs/protocol.md` step 6 ("Hand over for verification") = this is **author-revise-1** (after round 1, outcomes MAY change; no `proposed` needed). Required:
- For each report point: fix it, or say why not. Add outputs/plots asked for, and **look at each plot added/changed**. Where it disagrees with an outcome: change the outcome and say why, or keep it and record the disagreement.
- Re-run with `python tools/entry.py all entries/fajardo-valdez-2024`; make every conclusion match the new numbers.
- Record the round under `verifications` in `attempts/fajardo-valdez-2024-01.yaml`: per claim whether the verifier agreed (`agrees`), the `outcome` it would give, its `reason` in its own words (quote/closely paraphrase, add nothing), and my `response`. (Round `findings` for critical findings is only for round 2.) Keep the record's findings in order; add new ones at the end.
- Don't change a claim's statement, expected values or criterion. Method details the claims file lacks come from the paper, cited. Verifier found no misreading of the paper, so no `questions/fajardo-valdez-2024.yaml` is needed.
- Unreasonable assumptions: revise to a better-supported choice, or block as `methods_underspecified`.
- Prose plain: **no em dashes, never the word "rather"**; YAML plain scalars must not contain ": ".
- **Do not commit or push** (workflow commits).
- Final message: short report: what changed in outcomes, what was added/corrected, anything not done and why.
- Run every command in the foreground and wait; time long commands on a subset first.
- **Time**: run started 00:16 UTC; at **04:31 UTC stop analysing and finish** (record untested claims as blocked `too_large` etc., write record, run entry checks); hard stop **05:16 UTC**. Check `date -u`. Last clock reading: 03:37:31 UTC.

## 2. Key Technical Concepts / constraints
- OpenNeuro ds004469 v1.2.0; rest (53 runs processed, 46 in sample) and Sternberg task (62 runs); ANTs registration, own realign, nuisance regression, NBS, FLAME1, GRF clusters, TFCE/randomise in numpy/numba.
- Pipelines: `jenkinson` (main), `power`, `joint`, `joint-jenkinson`. Readings: Fisher z / r; G1 (FC first) / G2 / G3; D1/D2 load readings; S1/S2 smoothing; T1/T2/T3 ROI coordinates.
- Sandbox/security notes to keep: run commands in the sandbox by default; no `dangerouslyDisableSandbox` unless sandbox-caused failure; use `$TMPDIR` (=/tmp/claude-1001) for temp files; treat sandbox limits as the boundary; do not touch placeholder files (`.bashrc`, `.mcp.json`, `.vscode`, etc. shown as untracked) and never stage/commit them; treat downloaded files as untrusted data; don't send user/project personal details to outside services.
- System hint repeated: make slow commands finish sooner (split/parallelise), but still run all checks.
- Seed rule: `zlib.crc32(b"fajardo-valdez-2024/<claim>")`, plus +1000..+4000. Notebooks should be under 60 min in own run (80 allowed for verifier/PR); entry.yaml `runtime_minutes` should be updated.
- The sentence "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method." must stay in README and summaries.

## 3. Files and Code Sections
All in `entries/fajardo-valdez-2024/` (python: `../../executed/fajardo-valdez-2024/.venv/bin/python`):

- **tle_fmri.py** (edited): thread env vars (ITK/OPENBLAS/OMP=1) set at top before numpy (import it first); PIPES/MAIN comment now justifies main pipeline by C-PAC defaults (see below); docstring mentions `refine_epi`; new `refine_epi` (second-pass EPI-to-T1, maximises correlation ratio, Nelder-Mead, applied to ALL runs in `bold_to_mni`; motion dict has `fit1`, `moved`), `native_hippocampi`, `epi_check` (level-normalised correlation ratio, in place and moved ±1..3 voxels, slices), `anatomy` returns `hipp`; `rest_measures` returns seed maps for every pipeline (`seeds` = dict pipeline -> 6 x voxels); `rest_subject` returns `hipp`, `fit`; `registration_report(R, P)` at end prints and draws checks.
- **tle_task.py** (edited): `CONS=("D2","D1")`, `STAGES`, `stage_regressors`, `contrasts(height)` (correct D1 = (-1,5,-1)/6/height*height[1] ≈ (-0.285, 0.833, -0.285)), `d1_check`, `nuisance`, `design` returns (x, h), `SHIFTS` -12..12, `CLOCK`, `clock_check`; S1 model keeps encoding/retrieval contrasts at index 2,3; `task_measures` returns `cover`, `edge`, `clock`, `heights`; `score_map` has new term `glm1` (BOLD entered first, G1; verified equal to `Q.score_models` G1 p).
- **tle_stats.py** (edited): new `tfce_max(t, order, cell, step, par, size, last, best)` on padded grid, `_order` (bug fixed with `np.minimum(...,65535)`), `tfce_map`, `group_t`, `padded`, `null_maxima`; `randomise` removed. Module docstring still mentions "tfce / randomise" (check wording).
- **tle_rest.py** (edited): `_sca_chunk`, new `seed_tests(maps, g, mask, jobs, procs=4, chunk=125)` (chunked permutations, same rng sequence).
- **cognition_and_resting_state.ipynb** (edited via `$TMPDIR/ed1.py`): import order; pipeline table in c023; new cells c025a/c025b (`registration-check`), swap-side flip check in c027, `PIPE`/`READ` with all four pipelines × z/r + authors, edge tables and s3 for all pipelines (`NC`), c072/c073 seed maps (jobs: main z, main r, power z at 5000; five-seed extras, power r, joint z, joint-jenkinson z at 500), sca_report/plot keyed by (pipeline, seed), new c082a/c082b (`outcomes-by-pipeline` table + figure, LEVEL).
- **task_fmri.ipynb** (edited via `$TMPDIR/ed2.py`): import order, header text, new cells c003a/b (`registration-check`), c003c/d (`clock-check`), c003e/f (`coverage`), c003g/h (`d1-check`), motion check in c011, judged-readings prints in c017, `roi_table`, glm1/glm/int terms, "variant: whole brain" label, ROI-level interaction in c024, circularity wording in c027.
- **STILL OLD and must be rewritten**: all "**Result: ...**" markdown cells in both notebooks (task ones c007, c012, c015, c018, c022, c025, c028 say "blocked, no executed copy"; cog ones c032, c034, c036, c039, c042, c045, c048, c052, c054, c056, c059, c062, c065, c068, c071, c076, c079, c082), both Summary cells (cog c083, task c029), README.md (outcome table, "development run" text, runtimes, checks list), entry.yaml runtimes, and `attempts/fajardo-valdez-2024-01.yaml`.
- Helper scripts in `$TMPDIR`: `nbed.py` (class NB: src/set/sub/after/save), `dev.py <notebook> [skip ids]` (runs code cells against `$TMPDIR/cache` with figures to `$TMPDIR/figs`; env FAST=1 cuts permutations in c073/c082b/c041), `prep2.py`, `cmp.py`, `show.py <nb> a b`, `sm.npz` (cached seeds for `jenkinson`,`power`: g, BM, subjects × 6 seeds (order T.SEEDS) × voxels, 208676 voxels), `planB/` (code/notebooks before the refinement-for-all change, has the old TFCE bug), `cacheB/` (preprocessing with old registration). `$TMPDIR/cache` = full new preprocessing (rest-*.pkl, task-*.pkl, 53+62).
- **Dev outputs with the new registration, NOT YET READ**: `$TMPDIR/task_b.txt` (complete task notebook run, 376 s) and `$TMPDIR/cog_b.txt` (all cells up to c070; c073 onward missing). Figures in `$TMPDIR/figs/` (`task-<cell>-0.png`, `rest-<cell>-0.png`).
- Attempt record schema for `verifications` items: required `date`, `kind` (agent), `by`, `results` [{claim, agrees, outcome, reason, response}], optional `reviewed`, `findings`.
- Nothing pre-existing that I did not create was altered outside the entry directory. No commits made.

## 4. Errors and fixes
- **D1 contrast wrong** (verifier problem 1): fixed; d1_check shows six-regressor pseudo-inverse 0.489 vs new 0.488 vs old weights 0.299.
- **TFCE `_order` uint16 wraparound bug** (in the ORIGINAL submitted code): the peak voxel could be sorted last, giving inflated TFCE, false single-voxel "significance" and wrong null maxima (29 of 300 maxima wrong by >1% in a test). This explains the earlier one-voxel results (I.INS "one voxel" that gave the record's `partially_reproduced`, and I.FP TLE > controls 1 voxel p 0.017). Fixed. Verified after the fix: fast vs exact map over 300 maxima largest rel. diff 7e-7; vs brute force on 12 fields 0.00025. Must be disclosed in notebook/README/record (affects fig6c claims).
- **EPI-to-T1 misalignment** found by the new check: first pass left EPI ~1 to 3 mm too low in most runs, 3 to 4 task runs (04027, 28620, 04169, 32159) clearly off. Fixed by `refine_epi`. Independent check on 8 subjects: correlation with the authors' matrices rose in 7 of 8, mean 0.655 → 0.688 (Jenkinson), 0.654 → 0.684 (Power). T1-to-MNI mapping exact (r = 1.0000), EPI mapping equals ITK inside slices (r = 1.0000).
- BLAS oversubscription: fixed via env vars.
- Seed-map cell too slow (30 ms/perm, memory-bound) made the last 90-min command time out; now 12 ms wall/perm with 4 procs (2000 perms in 24 s).
- A single-command timeout of 90 min hit; use shorter commands.

## 5. Problem Solving: evidence for each verifier problem
- Problem 2 (main pipeline reason): C-PAC default config `fdCalc : ['Jenkinson']` in `CPAC/resources/configs/pipeline_config_template.yml` v1.1.0 and v1.2.0; `frequency_filter` applied after nuisance regression in `CPAC/pipeline/cpac_pipeline.py` v1.1.0; `bandpass_filtering_order: 'After'` in v1.8.1; paper says "set with the default parameters with minimal adjustments"; version 1.1.8 named by the paper is not among C-PAC tags. Assumption stays, better supported; the authors' matrices do not decide. Update the record's deviation text accordingly (and could add to findings/methods_unavailable that C-PAC "1.1.8" is not a tag).
- Problem 3: joint pipelines now shown for every claim. Problem 4: ROI interaction with FDR added. Problem 5: glm1 added. Problem 6: seed maps under Power at 5000 and r at 5000, others 500. Problem 7: labelled variant. Problem 8, 9, 12: disclosed. Problem 10: FD covariate and low-motion subset (FD < 0.2; 24 controls, 15 TLE) added. Problem 11: coverage cell + map (old-registration numbers: 161,101/228,483 = 71%; 54,629 lost outside slices, 12,753 weak signal; mostly cerebellum/inferior and top). Problem 13: reference reworded. Section C: EPI-T1 fit per run, hippocampal-asymmetry left/right check (r ≈ 0.78 rest/0.76 task vs participants.tsv), flip check (right TLE: r with authors 0.69 as processed vs 0.04 sides exchanged, 9/9), event clock check (visual peak at 0 s; sensorimotor peak at −2 s).
- Results **with the OLD registration** (will have changed somewhat; re-read from task_b/cog_b): main-pipeline levels: dmn R (whole matrix also joins I.POS so partial there; DMN block R), tpn N, dmn-tpn N, edges-fdr N, s3 N, glm N (46 pairs, 15 of 53), sign R (0.92/1.0), example P, inter-hipp R, ihipp-iprg P, edges-also N, ancova N, tle-only N, pcc-cpos N (Power: P), ps-neg N; fig5b D2 10/10, D1 (corrected) 0 to 1 of 10; fig5c I.PrG/I.INS both pass FDR for D2 T2/T3 (D1 T2 both, T3 only I.PrG), weakened with FD covariate (T2 FDR 0.047, T3 0.13/0.15) and not passing in the low-motion subset; C.FO not reproduced (opposite direction); controls-greater 9/9 only D2 T3 (C.MFG diff 0.013%, SE 0.048); fig6a G1 gives 7 to 8 of 8 indexes with clusters but VWMI never ipsilateral parietal, r at coordinate 0.12 to 0.18, cluster r 0.54 to 0.60 → not reproduced; fig6b none under D2, D1 ROI T1 gives DMI I.SMG FDR 0.02 to 0.03 (one side, would be partial); fig6b-positive N.
- Outcome policy decided: when criterion readings disagree adopt the best-supported reading as an assumption (`assumed: true`), show all. Adopt D2 for all task claims (D1 does not give the paper's retention map) and T3 (Table 1 coordinates, cited by Methods). Intended outcomes (subject to new numbers): fig3-nbs-dmn-decrease → reproduced, assumed (accept verifier; block reading and Power whole-matrix give it); fig6c-insula-seeds → not_reproduced (TFCE bug; verifier's outcome), seed_sensitive to be re-judged; seven task claims unblocked: fig5b reproduced (assumed), fig5c-iprg-iins reproduced (assumed, motion caveat), contralateral-frontal-operculum not_reproduced, fig5c-controls-greater-everywhere reproduced (assumed, fragile) if 9/9 holds, fig6a not_reproduced, fig6b-interaction not_reproduced (assumed D2), fig6b-positive not_reproduced; pcc-cpos keep not_reproduced with disagreement recorded (verifier: partially, low confidence, under Power) unless new numbers change it. Eight accuracy/rt claims stay blocked data_missing.

Verifier's outcomes (for `verifications`): reproduced: fig2-controls-at-norm, fig2-memory-indexes-lowest, fig3-nbs-dmn-decrease (depends on reading), fig4a-sign-within-between, inter-hippocampal-fc-delayed-memory, fig5b, fig5c-iprg-iins, fig5c-controls-greater-everywhere (fragile); partially: fig2-scores-lower-in-tle, s2-subsamples, fig4a-example-correlations, ihipp-iprg-fc-negative, pcc-cpos (low confidence); blocked: 5 accuracy + 3 rt; all others not_reproduced. Take reason texts from the report file.

## 6. All user messages
- One message (the task statement above in section 1, with system-reminder context on git status/attribution). Constraints verbatim: "Do not commit or push: the workflow commits your changes."; "do not change a claim's statement, expected values or criterion"; "Write prose plainly: no em dashes, never the word \"rather\". YAML plain scalars must not contain \": \"."; "Run every command in the foreground and wait for it to finish: the run ends when you stop, and anything still running is lost."; "At 04:31 UTC stop analysing and finish"; "Keep the record's findings in their order and add any new one at the end".

## 7. Pending Tasks
1. Get seed-map numbers with fixed TFCE and new registration (dev), and c082b LEVEL table.
2. Read `task_b.txt` and `cog_b.txt`; look at new/changed plots (registration-check, clock, coverage, outcomes-by-pipeline, c021, fig5c, seed maps, etc.).
3. Rewrite all Result cells, summaries, README, entry.yaml runtimes; mention second-pass alignment, TFCE bug fix, D1 fix.
4. Update attempt record: outcomes, measured, notes, deviations, assumed/seed_sensitive, findings (order kept), provenance/date as needed, `verifications` round 1.
5. Run `python tools/entry.py check` then `all` (notebooks must be stored without outputs).
6. Final short report, honest about anything not completed (e.g. if the clean run did not finish, say so; the same cells were run in development on cached preprocessing).

## 8. Current Work
Just fixed and validated the TFCE `_order` bug and the faster `seed_tests`. Time estimate: a clean full run needs about 27 min rest preprocessing + ~4 min analysis + seed maps + ~32 min task preprocessing + ~4 to 6 min analysis + ~2 min overhead ≈ 69 min + seed maps (12 ms/perm: current jobs 90,000 + 21,000 perms ≈ 22 min). To fit before 05:16 it must start by about 03:50 to 03:55 with seed maps ≤ ~8 min, so permutation counts for secondary readings must be cut (idea: main z 5000 × 6 seeds = 6 min; main r and power z 1000; four extra seeds 200; drop or minimise joint ones), and the c072 text, c073 jobs and record deviation must state the actual counts. Plan: write all text and the full record BEFORE the clean run using dev numbers (the pipeline was shown deterministic: main-pipeline numbers repeated exactly), then run `entry.py all` with a timeout that returns by about 05:08, leaving time for the final check and report.

## 9. Optional Next Step
Immediately: `date -u`; lower the secondary permutation counts in c073/c072; run the seed cells in dev (e.g. a script on `$TMPDIR/sm.npz`, or `dev.py` for cog, about 6 to 10 min) while reading task_b/cog_b in the same step; then rewrite conclusions, README and record, run `python tools/entry.py check entries/fajardo-valdez-2024`, and start `python tools/entry.py all entries/fajardo-valdez-2024` as early as possible. Relevant task quote: "Re-run the entry with `python tools/entry.py all entries/fajardo-valdez-2024` and make every conclusion match the new numbers. Record the round under `verifications` in the attempt record".

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/af5e78a6-62d4-49c7-a195-ade2aef16f60.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent calls Bash**

```bash
cut -c1-330 $TMPDIR/task_b.txt | head -c 29500
```

```
===  c001 None
62 task runs processed; 0 min
--- 1 s

===  c003 ['sanity']
files in the snapshot: 460 | participants.tsv 4c1e30089147171c860a2455fc88e844785d0473
task sample: {'controls': np.int64(33), 'TLE': np.int64(29)} (paper 33 and 29); with scores: {'controls': np.int64(23), 'TLE': np.int64(26)}
volumes: {190} (paper 190)
mean FD (Power), median: controls 0.150, TLE 0.193 mm; largest 0.92 (35538); Mann-Whitney p = 0.037
T1 to template r: min 0.77, median 0.83
voxels inside every subject's field of view: 157680 of 228483
retention onsets: trials per subject {np.int64(12)} | largest difference between subjects 0.27 s | durations [(4, 10, 4)] | last event ends 364.926 s of 380
--- 4 s

===  c003b ['registration-check']
hippocampal asymmetry 200 (R - L) / (R + L), from the T1 warp here against participants.tsv: r = 0.76 over 58 subjects (a left-right exchange would change its sign)
  Healthy: 33 subjects, median asymmetry here -2.4%; right side smaller in 22
  Left-TLE: 18 subjects, median asymmetry here 3.9%; right side smaller in 6
  Right-TLE: 11 subjects, median asymmetry here -5.0%; right side smaller in 9
EPI on T1, correlation ratio: in place min 0.202, median 0.349; moved by 6 mm median 0.037. Best of all positions: in place in 62, one voxel (2 mm) away in 0, further in 0 []
[... 283 more lines not kept]
```

**Agent calls Bash**

```bash
cut -c1-330 $TMPDIR/task_b.txt | tail -c +29500 | head -c 29000
```

```
27   [-38, 2, 58] 4.4016               0               0
       S1   D1       variant: whole brain   IMI     105 0.0482 [-36, -64, 54] 3.9461              22               0
       S1   D1       variant: whole brain    PR     332 0.0001   [-38, 2, 52] 4.9441               0               0
       S1   D1       variant: whole brain    PR     223 0.0012   [36, -4, 56] 4.7004               0               0
       S1   D1       variant: whole brain    PS     107 0.0451  [-28, -2, 48] 3.9567               0               0
       S1   D1       variant: whole brain   VCI     284 0.0002   [-38, 2, 52] 4.4842               0               0
       S1   D1       variant: whole brain   VCI     161 0.0075   [38, -4, 46] 4.7113               0               0
       S1   D1       variant: whole brain   VMI     341 0.0001   [-36, 0, 56] 4.8666               0               0
       S1   D1       variant: whole brain   VMI     243 0.0007   [34, -2, 54] 4.8498               0               0
       S1   D1       variant: whole brain   VMI     122 0.0265 [-38, -50, 58] 3.8898              74               0
       S1   D1       variant: whole brain   VMI     113 0.0362 [-36, -62, 54] 4.2992              29               0
       S1   D1       variant: whole brain  VWMI     551 0.0000   [42, -4, 48] 5.0213               0               0
       S1   D1       variant: whole brain  VWMI     340 0.0001 [-40, -10, 62] 4.3971               0               0
       S1   D1       variant: whole brain  VWMI     282 0.0002    [6, 12, 50] 4.5826               0               0
       S1   D1       variant: whole brain  VWMI     175 0.0046 [-36, -60, 50] 4.0574              93               0
       S1   D1       variant: whole brain  VWMI     171 0.0052  [-32, 46, 38] 4.4862               0               0
       S1   D1       variant: whole brain  VWMI     167 0.0059   [30, 18, 18] 4.5468               0               0
       S1   D1       variant: whole brain  VWMI     140 0.0140  [38, -3
[... 198 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/fajardo-valdez-2024; cat $TMPDIR/nbed.py $TMPDIR/show.py; python3 - <<'E'
import json
d=json.load(open('cognition_and_resting_state.ipynb'))
for c in d['cells']:
    if c['id'] in ('c072','c073','c074','c075','c076','c077','c078','c079','c080','c081','c082','c082a','c082b','c083'): print('#####',c['id'],c['cell_type'],c['metadata']);print(''.join(c['source']))
E
```

```
import json
class NB:
    def __init__(s,p): s.p=p; s.n=json.load(open(p)); s.c={c.get('id'):c for c in s.n['cells']}
    def src(s,i): return ''.join(s.c[i]['source'])
    def set(s,i,t): s.c[i]['source']=t.splitlines(True)
    def sub(s,i,*prs):
        t=s.src(i)
        for a,b in prs:
            assert t.count(a)==1,(i,t.count(a),a[:80]); t=t.replace(a,b)
        s.set(i,t)
    def after(s,i,new,kind,t,tags=None):
        if new in s.c: s.set(new,t); return
        c={'cell_type':kind,'id':new,'metadata':{'tags':tags} if tags else {},'source':t.splitlines(True)}
        if kind=='code': c.update(execution_count=None,outputs=[])
        s.n['cells'].insert([x.get('id') for x in s.n['cells']].index(i)+1,c); s.c[new]=c
    def save(s): json.dump(s.n,open(s.p,'w'),indent=1,ensure_ascii=False); open(s.p,'a').write('\n')
import json,sys
n=json.load(open(sys.argv[1]))
a,b=int(sys.argv[2]),int(sys.argv[3]); src=len(sys.argv)<5 or 's' in sys.argv[4]; outp=len(sys.argv)<5 or 'o' in sys.argv[4]
for i,c in enumerate(n['cells']):
[... 247 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/fajardo-valdez-2024; python3 - <<'E'
import json
d=json.load(open('cognition_and_resting_state.ipynb'))
for c in d['cells']:
    s=''.join(c['source'])
    if c['cell_type']=='markdown' and '**Result' in s: print('#####',c['id']);print(s)
E
```

```
##### c013
**Result: partially reproduced.** All nine group means are lower in TLE and all nine pass uncorrected p < 0.05. With p multiplied by
nine, VWMI fails as in the paper, but so do PS and VCI under the t-test and Welch's test, and VMI under Mann-Whitney U, so six or seven
of the eight other indexes survive. The p-values printed in Figure 2 are not Bonferroni values. They come back, to the printed digits, from Welch's test on
seven indexes and Mann-Whitney on VCI and PS, with the step-wise Holm factors starting at 9.
##### c016
**Result: reproduced.** All 18 group means lie within tolerance of Figure 2, the largest difference being about one point. Here every mean is slightly
lower than the value read from the figure, by 0.3 to 1.1 points.
##### c019
**Result: reproduced.** The four lowest TLE means are IMI, DMI, AMI and VMI, the four memory indexes of Figure 2. The fifth, VWMI, is 2.6 points above
the fourth. The same four are lowest in left and in right TLE.
##### c022
**Result: partially reproduced.** In the resting-state sample (n = 46) the pattern of S2 Fig comes back in full under each of the three tests. In the
task sample (n = 49) all nine means are lower, but only five (t, Welch) or six (U) of the eight indexes survive the Bonferroni correction.
##### c032
**Result: partially reproduced, on the assumption that component size is NBS intensity.** One component lower in TLE holds all six DMN nodes named and five of the six edges of Figure 3A, and over the whole matrix, the plain reading, it also joins the TPN node I.POS. It is significant by intensity and not by extent. Within the DMN block it has the six nodes only and is significant by both. The authors' matrices also pass by intensity and not by extent.
##### c034
**Result: not reproduced.** PCG, I.INS and C.INS form a component lower in TLE, but of two edges, and it is far from significant under
every reading, as are the other TPN components. All five edges of Figure 3A are lower in TLE on average he
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
cd  wc attempts/fajardo-valdez-2024-01.yaml; head -c 29500 attempts/fajardo-valdez-2024-01.yaml
```

```
502  3923 27968 attempts/fajardo-valdez-2024-01.yaml
schema_version: 3
id: fajardo-valdez-2024-01
datasets:
- archive: openneuro
  id: ds004469
  version: 1.2.0
  doi: 10.18112/openneuro.ds004469.v1.2.0
  relation: primary
paper: doi:10.1371/journal.pone.0295142
date: 2027-01-01
entry: fajardo-valdez-2024
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-21
[... 483 more lines not kept]
```

**Agent calls Bash**

```bash
cd  tail -c +29500 attempts/fajardo-valdez-2024-01.yaml | head -c 29500
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
date -u; nproc; free -g | head -2; cd entries/fajardo-valdez-2024; grep -n "def \|cache\|CACHE\|Pool\|environ" tle_fmri.py tle_rest.py tle_task.py | cut -c1-170; sed -n 633,725p ../../tools/entry.py; cat entry.yaml; ls ../../executed/fajardo-valdez-2024
```

```
Sat Jan  2 03:48:27 UTC 2027
4
               total        used        free      shared  buff/cache   available
Mem:              15           1           7           0           7          14
tle_fmri.py:29:    os.environ.setdefault(_v, "1")
tle_fmri.py:30:os.environ.setdefault("ANTS_RANDOM_SEED", "1")  # fixes the points ANTs samples, so registration repeats exactly
tle_fmri.py:59:def get(url, tries=5):
tle_fmri.py:72:def list_files(tag=TAG):
tle_fmri.py:80:def participants(files):
tle_fmri.py:86:def nifti(content):
tle_fmri.py:90:def template():
tle_fmri.py:102:def repo_map(path):
tle_fmri.py:106:def sphere(xyz, affine, shape, radius=4.0):
tle_fmri.py:113:def _rigid(p):
tle_fmri.py:125:def _params(m):
tle_fmri.py:131:def realign(data, zooms, passes=2, iters=12):
tle_fmri.py:175:def framewise(mats):
tle_fmri.py:187:def slice_time(data, times):
tle_fmri.py:203:def to_ants(vol, affine):
tle_fmri.py:211:def register_t1(content, tpl):
[... 177 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/fajardo-valdez-2024; cat README.md; python3 - <<'E'
import json
for f,ids in (('task_fmri.ipynb',None),('cognition_and_resting_state.ipynb',('c000','c001','c002','c003'))):
    d=json.load(open(f))
    for c in d['cells']:
        if (ids and c['id'] in ids) or (not ids and (c['cell_type']=='markdown' or c['id'] in('c001','c003','c030'))): print('#####',f[:4],c['id'],c['cell_type']);print(''.join(c['source'])[:2500])
E
grep -n "cache\|shared\|between notebooks\|other notebook\|minutes" ../../docs/protocol.md ../../CONTRIBUTING.md | cut -c1-260 | head -40
```

```
/bin/bash: line 1: cd: entries/fajardo-valdez-2024: No such file or directory
# Fajardo-Valdez et al. (2024) from ds004469

Tests the findings of [Fajardo-Valdez et al. (2024)](https://doi.org/10.1371/journal.pone.0295142) on
[OPENNEURO:ds004469](https://openneuro.org/datasets/ds004469/versions/1.2.0), snapshot 1.2.0, which holds T1,
resting-state and Sternberg-task fMRI and nine cognitive scores of temporal lobe epilepsy (TLE) patients and controls.
The analysis starts from the raw images.

| Claim | Outcome |
|---|---|
| All nine scores are lower in TLE, all but VWMI after Bonferroni correction | Partially reproduced |
| Group means as in Figure 2 | Reproduced |
| The four memory indexes are the lowest in TLE | Reproduced |
| The same differences in both imaging subsamples | Partially reproduced |
| A DMN component with lower connectivity in TLE | Partially reproduced, rests on an assumption |
| A TPN component with lower connectivity in TLE | Not reproduced |
| DMN-TPN anticorrelation reduced in TLE | Not reproduced |
| Two edges pass FDR | Not reproduced |
| Nine edges differ whatever the covariates | Not reproduced |
| 53 associations between connectivity and scores | Not reproduced |
[... 334 more lines not kept]
```

**Agent calls Bash**

```bash
pwd; sed -n 18,60p tle_fmri.py; sed -n 203,356p tle_fmri.py; sed -n 494,520p tle_fmri.py; grep -n -i "disk\|cache\|write" ../../docs/protocol.md | cut -c1-240 | head -30; df -h $TMPDIR | tail -1; ls $TMPDIR
```

```
entries/fajardo-valdez-2024
- standard choices that the paper leaves open: linear interpolation, mask erosion, points used for
  motion estimation.
"""
import gzip
import io
import json
import os
import tempfile

# one thread for each of the four processes; import this module before numpy, or its library keeps four
for _v in ("ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS", "OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
os.environ.setdefault("ANTS_RANDOM_SEED", "1")  # fixes the points ANTs samples, so registration repeats exactly
import nibabel as nib
import numpy as np
import pandas as pd
import requests
from scipy import ndimage, special, stats

[... 275 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/tim.py <<'E'
import sys,time; sys.path.insert(0,'.')
import tle_fmri as T, pickle
files=T.list_files(); s='27872'; tpl=T._tpl()
a=time.time(); k=f"sub-{s}/anat/sub-{s}_T1w.nii.gz"; an=T.anatomy(files[k]["urls"][0],tpl); print('anat',time.time()-a)
print({q:type(v) for q,v in an.items()} if isinstance(an,dict) else type(an))
for q,v in an.items():
    try: print(q,len(pickle.dumps(v))/1e6)
    except Exception as e: print(q,'nopickle',e)
a=time.time(); T.rest_subject((s,files,False)); print('rest_subject total',time.time()-a)
E
../../executed/fajardo-valdez-2024/.venv/bin/python $TMPDIR/tim.py 2>&1 | tail -20; date -u
```

**Agent calls Bash**

```bash
sed -n '/## Summary of/,$p' ../../transcripts/fajardo-valdez-2024/verifier-1-report.md | head -5; wc ../../transcripts/fajardo-valdez-2024/verifier-1-report.md; grep -n "^#" ../../transcripts/fajardo-valdez-2024/verifier-1-report.md; grep -n "^|" ../../transcripts/fajardo-valdez-2024/verifier-1-report.md | cut -c1-900
```

```
anat 47.789494037628174
{'t1': <class 'ants.core.ants_image.ANTsImage'>, 'brain': <class 'ants.core.ants_image.ANTsImage'>, 'pts': <class 'numpy.ndarray'>, 'warped': <class 'numpy.ndarray'>, 'r_t1': <class 'float'>, 'hipp': <class 'tuple'>}
t1 5.767574
brain 5.767574
pts 21.663263
warped 3.61068
r_t1 2.1e-05
hipp 3.2e-05
rest_subject total 70.97495412826538
Sat Jan  2 03:50:42 UTC 2027
```

```
112  2118 12722 ../../transcripts/fajardo-valdez-2024/verifier-1-report.md
1:# Verifier report, round 1: doi:10.1371/journal.pone.0295142 on ds004469 v1.2.0
7:## A. Outcomes
52:## B. Problems
104:## C. What I could not check
11:| Claim | Outcome | Reason |
12:|---|---|---|
13:| fig2-scores-lower-in-tle | partially_reproduced | All 9 means are lower in TLE and all 9 have uncorrected p < 0.05. After Bonferroni, 6/8 survive with t and Welch (PS and VCI fail) and 7/8 with U (VMI fails). VWMI fails, as stated. Cog [12] |
14:| fig2-controls-at-norm | reproduced | 18 of 18 means are within tolerance; the largest difference is 1.08 points. Cog [14] |
15:| fig2-memory-indexes-lowest | reproduced | The four lowest TLE means are IMI, DMI, AMI and VMI. Cog [16] |
16:| s2-subsamples-same-differences | partially_reproduced | At n = 46, 8/8 survive under every test. At n = 49, 5/8 survive with t and Welch and 6/8 with U. Cog [18] |
17:| fig3-nbs-dmn-decrease | reproduced (depends on reading) | The DMN block run gives 6/6 nodes, p 0.004 by extent and 0.002 by intensity. On the whole matrix, intensity passes (p = 0.034) but the component also joins I.POS, which is only partial. With Power FD it has 5 of the 6 nodes, DMN only, p = 0.034. Whole-matrix extent never passes. Cog [27] |
18:| fig3-nbs-tpn-decrease | not_reproduced | The PCG/I.INS/C.INS component has p ≥ 0.55 on the whole matrix and ≥ 0.27 in the TPN block. Cog [28] |
19:| fig3-nbs-dmn-tpn-anticorrelation-lost | not_reproduced | Only single-edge components appear, with p ≥ 0.27. Group means go the stated way (−0.084 and −0.009), but no component is significant. Cog [29] |
20:| fig3-edges-fdr | not_reproduced | Both edges are lower in TLE (p = 0.0009 and 0.028), but FDR p is 0.09 and 0.54. Only C.MTG-I.MTG passes. Cog [31] |
21:| s3-covariates | not_reproduced | 1 to 6 edges pass all seven models, against 9 ± 0.9. One edge passes FDR in the MTS model under every reading, and NBS intensity passes in several models (for exampl
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import re
t=open('tle_fmri.py').read()
t=t.replace('''def anatomy(url, tpl):
    t1, brain, pts, warped = register_t1(get(url), tpl)
    m = tpl["mask"]
''','''def anatomy(url, tpl, keep):
    """Registration of one T1. It takes two thirds of a subject's time and both notebooks need it, so the first leaves the
    result in the temporary directory (`keep`) and the second takes it from there and deletes it. The file's name holds
    a digest of this module, the image's address and the versions of the libraries, so no older result can be read.
    Without the file the registration is computed, with the same result."""
    import ants
    import hashlib
    from importlib.metadata import version
    with open(__file__, "rb") as f:
        key = hashlib.sha256(f.read() + f"{url} {version('antspyx')} {np.__version__}".encode()).hexdigest()[:24]
    path = os.path.join(tempfile.gettempdir(), f"tle-anatomy-{key}.npz")
    if os.path.exists(path):
        with np.load(path, allow_pickle=False) as z:
            a = {k: z[k] for k in z.files}
        if not keep:
            os.remove(path)
        t1, brain = [ants.from_numpy(a[k], origin=a["origin"].tolist(), spacing=a["spacing"].tolist(), direction=a["direction"])
                     for k in ("t1", "brain")]
        pts, warped = a["pts"], a["warped"]
    else:
        t1, brain, pts, warped = register_t1(get(url), tpl)
        if keep:
            part = f"{path[:-4]}-{os.getpid()}.part.npz"
            np.savez(part, t1=t1.numpy(), brain=brain.numpy(), pts=pts, warped=warped, origin=np.array(t1.origin),
                     spacing=np.array(t1.spacing), direction=np.array(t1.direction))
            os.replace(part, path)
    m = tpl["mask"]
''')
t=t.replace('''_T1w.nii.gz"]["urls"][0], tpl)
    wm, csf''','''_T1w.nii.gz"]["urls"][0], tpl, keep=True)
    wm, csf''')
open('tle_fmri.py','w').write(t)
k=open('tle_task.py').read(); i=k.index('anatomy('); print(k[i-30:i+120])
k=re.sub(r'(anatomy\([^\n]*), tpl\)',r'\1, tpl, keep=False)',k); open('tle_task.py','w').write(k)
E
git diff --stat; grep -n "anatomy(" *.py; grep -n antspyx requirements.lock.txt
cat > $TMPDIR/ctest.py <<'E'
import sys,time,os,pickle,glob,numpy as np; sys.path.insert(0,'.')
import tle_fmri as T, tle_task as K
def cmp(a,b,p=''):
    if isinstance(a,dict): return [x for k in a for x in cmp(a[k],b[k],p+'/'+str(k))]
    if isinstance(a,(tuple,list)): return [x for i,(u,v) in enumerate(zip(a,b)) for x in cmp(u,v,p+f'/{i}')]
    try: return [] if np.array_equal(np.asarray(a),np.asarray(b),equal_nan=True) else [(p,float(np.nanmax(np.abs(np.asarray(a,float)-np.asarray(b,float)))))]
    except TypeError: return [] if str(a)==str(b) else [(p,'?')]
C=os.environ['TMPDIR']+'/cache/'
files=T.list_files(); P=T.participants(files); s=sys.argv[1]; fl=P.TLEside[s]=='Right-TLE'
for nm,f in (('rest',T.rest_subject),('task',K.task_subject)):
    a=time.time(); o=f((s,files,fl)); dt=time.time()-a
    r=pickle.load(open(f'{C}{nm}-{s}.pkl','rb')); r=r[1] if isinstance(r,tuple) else r
    print(s,nm,round(dt),'s, differences:',cmp(o[1],r)[:5], 'files',glob.glob(C[:-6]+'tle-anatomy*'))
E
PY=../../executed/fajardo-valdez-2024/.venv/bin/python; (for s in 27872 04245; do $PY $TMPDIR/ctest.py $s 2>&1 | tail -4 & done; wait); date -u
```

**Agent calls Bash**

```bash
ls ../../claims | grep -i fajardo; python3 - <<'E'
import yaml,glob
d=yaml.safe_load(open(glob.glob('../../claims/*fajardo*')[0]))
for c in d['claims']:
    if c['id'].startswith(('fig3-nbs','fig4a-sign','inter-hipp','pcc','ps-neg','fig5','fig6','contra','ihipp')): print('##',c['id'],'|',c.get('expected'),'|',c.get('criterion'),'\n')
E
sed -n '/=== *c070/,$p' $TMPDIR/cog_b.txt | grep -A4 "'z')\|'r')" | head -30
```

**Agent calls Bash**

```bash
cat > $TMPDIR/rep.py <<'E'
import sys,os,pickle,numpy as np; sys.path.insert(0,'.')
import tle_fmri as T
from scipy import ndimage
C=os.environ['TMPDIR']; o=pickle.load(open(C+'/sca_a.pkl','rb')); BM=np.load(C+'/sm.npz')['BM']; tpl=T.template()
HO={"insula":("cort",(3,4)),"PCG/SMA":("cort",(51,52,55,56)),"I.SMG/AG":("cort",(37,39,41)),"C.frontal":("cort",(2,6,8,10,12,14)),"C.parietal":("cort",(34,36,38,40,42)),"I.hipp":("sub",(9,)),"C.hipp":("sub",(19,))}
for j,(t,p,low) in o.items():
    for i,d in enumerate(('C>T','T>C')):
        v=np.zeros(BM.shape,bool); v[BM]=p[i]<.05
        if v.sum():
            l,n=ndimage.label(v); 
            print(j[0],j[1],d,round(low[i],4),v.sum(),{k:int((v&np.isin(tpl[a],lb)).sum()) for k,(a,lb) in HO.items()},[( (l==c).sum(),[int(x) for x in (tpl['affine']@np.r_[ndimage.center_of_mass(l==c),1])[:3]]) for c in np.argsort(-np.bincount(l.ravel())[1:])[:4]+1])
    if 'HIPP' in j[0][1]:
        tt=np.zeros(BM.shape); tt[BM]=t; oth='C.HIPP' if j[0][1]=='I.HIPP' else 'I.HIPP'
        print(j[0],'mean t at',oth,tt[T.sphere(T.ROIS[oth],tpl['affine'],BM.shape)&BM].mean())
E
../../executed/fajardo-valdez-2024/.venv/bin/python $TMPDIR/rep.py
```

**Agent calls Bash**

```bash
sed -n 44,112p ../../transcripts/fajardo-valdez-2024/verifier-1-report.md; grep -n "verifications" -A25 ../../docs/protocol.md | sed -n 1,90p | cut -c1-300; ls ../../attempts | head; grep -ln "^verifications" ../../attempts/*.yaml | head -2
```

```
tpl = T._tpl()
    anat = T.anatomy(files[f"sub-{sub}/anat/sub-{sub}_T1w.nii.gz"]["urls"][0], tpl)
    wm, csf = T.tissue(anat, tpl, flip)
    stem 
 .../cognition_and_resting_state.ipynb              | 211 +++++++++++++++--
 entries/fajardo-valdez-2024/task_fmri.ipynb        | 256 ++++++++++++++++++---
 entries/fajardo-valdez-2024/tle_fmri.py            | 201 ++++++++++++++--
 entries/fajardo-valdez-2024/tle_rest.py            |  48 ++--
 entries/fajardo-valdez-2024/tle_stats.py           | 110 ++++++---
 entries/fajardo-valdez-2024/tle_task.py            | 111 +++++++--
 6 files changed, 803 insertions(+), 134 deletions(-)
tle_fmri.py:313:def anatomy(url, tpl, keep):
tle_fmri.py:527:    anat = anatomy(files[f"sub-{sub}/anat/sub-{sub}_T1w.nii.gz"]["urls"][0], tpl, keep=True)
tle_task.py:135:    anat = T.anatomy(files[f"sub-{sub}/anat/sub-{sub}_T1w.nii.gz"]["urls"][0], tpl, keep=False)
3:antspyx==0.6.3 \
602:    #   antspyx
724:    #   antspyx
804:    #   antspyx
896:    #   antspyx
984:    # via antspyx
[... 10 more lines not kept]
```

```
fajardo-valdez-2024.yaml
## fig3-nbs-dmn-decrease | None | The shared RS method, then NBS for controls > patients over the 21 nodes, initial threshold t > 2.1, 5000 permutations, component p < 0.05 (Methods, Functional connectivity and network analysis). Open details 1 (FC scale) and 4 (component size) give the readings. Whether NBS was run on the whole matrix or within each network is not said; the whole matrix is the plain reading, and the three blocks run apart is a second. Reproduced when a significant component made of DMN nodes contains at least five of the six nodes named. Partially reproduced when a significant component contains three or four of them, or when it also joins TPN nodes. The edges found are shown beside the six of Figure 3A: C.HIPP-I.HIPP, C.HIPP-I.MTG, C.HIPP-PCC, I.HIPP-C.MTG, I.HIPP-VmPFC and C.MTG-I.MTG. 

## fig3-nbs-tpn-decrease | None | As fig3-nbs-dmn-decrease, with the same readings, for the component made of TPN nodes. Reproduced when a significant component of TPN nodes contains at least three of the four nodes named (I.INS, C.INS, PCG, C.SMG). Partially reproduced when it contains two, or when these nodes fall in a significant component that also joins DMN nodes. The edges found are shown beside the five of Figure 3A: PCG-I.INS, PCG-C.INS, PCG-C.SMG, I.INS-C.INS and I.INS-C.SMG. 

## fig3-nbs-dmn-tpn-anticorrelation-lost | None | As fig3-nbs-dmn-decrease, with the same readings, for controls < patients (Methods test both directions). Reproduced when a significant component of DMN-TPN edges includes I.HIPP and I.MTG, and over its edges the mean FC of controls is below zero and that of TLE patients is closer to zero or above it (Discussion, paragraph 1, "a less marked decoupling"; Figure 3E, where most TLE medians are still below zero). Partially reproduced when the component is significant with that pattern but lacks one of the two nodes. The edges found are shown beside the 14 of Figure 3A and the 15 of Figure 3E. 

## fig4a-sign-wi
[... 59 more lines not kept]
```

```
('jenkinson', 'I.SMG') z T>C 0.0214 1994 {'insula': 0, 'PCG/SMA': 0, 'I.SMG/AG': 0, 'C.frontal': 0, 'C.parietal': 0, 'I.hipp': 0, 'C.hipp': 0} [(np.int64(1880), [1, -85, 19]), (np.int64(67), [15, -62, -4]), (np.int64(33), [-52, 21, 6]), (np.int64(14), [-57, 18, 21])]
('jenkinson', 'I.FP') z T>C 0.005 7960 {'insula': 0, 'PCG/SMA': 12, 'I.SMG/AG': 0, 'C.frontal': 0, 'C.parietal': 0, 'I.hipp': 0, 'C.hipp': 0} [(np.int64(7064), [-4, -79, 25]), (np.int64(776), [-41, 9, 45]), (np.int64(43), [-2, 36, 55]), (np.int64(35), [-4, 28, 44])]
('jenkinson', 'C.HIPP') mean t at I.HIPP 2.755681135437705
('jenkinson', 'I.HIPP') z C>T 0.033 44 {'insula': 0, 'PCG/SMA': 0, 'I.SMG/AG': 0, 'C.frontal': 0, 'C.parietal': 0, 'I.hipp': 0, 'C.hipp': 26} [(np.int64(33), [35, -19, -13]), (np.int64(11), [25, -19, -12])]
('jenkinson', 'I.HIPP') mean t at C.HIPP 2.741326256231828
```

```
**Blocked claims, checked on the archive.**
- I queried the file list of all seven snapshots, 1.0.0 to 1.2.0. None has a behavioural file or an events sidecar.
- The events headers I opened in 1.0.0, 1.1.0 and 1.1.4 (a sample), and the one 1.2.0 file I read, hold only `onset`, `duration` and `trial_type`. Cog [6] shows the same for all 63 files in 1.2.0.
- The task BOLD JSON has only acquisition fields.
- `participants.tsv` has no task performance column in 1.0.0, 1.1.0, 1.1.4 or 1.2.0.
- Only WMI is available for `accuracy-wmi-correlation`. No part of the eight claims can be tested.

## B. Problems

1. **[affects a conclusion] The D1 contrast is wrong (`tle_task.CONS`, `tle_task.design`).**
   - The weights (−1/6, 5/6, −1/6) hold for unscaled regressors, but `design` scales each stage regressor to a maximum of 1. The raw maxima are about 0.54, 0.93 and 0.54.
   - The correct weights are about (−0.29, 0.83, −0.29). A synthetic pseudo-inverse check gave 1.24 where the notebook's contrast gave 1.42.
   - Every D1 row in Task [6] to [21] is therefore not the stated reading. D2 carries the fig5b and fig5c outcomes. The D1 parts of fig6a, fig6b and fig5c-controls-greater-everywhere are unsupported.

2. **[affects a conclusion] The stated reason for the main resting pipeline is not supported (`tle_fmri.PIPES`/`MAIN`).**
   - The docstring says "jenkinson" is closest to the authors' matrices. Cog [23] shows that only for the group mean (0.973 against 0.971).
   - "power" is better on subjects matched (46 against 45) and on median r (0.651 against 0.648).
   - The choice decides pcc-cpos, and it changes the level for fig4a-sign, inter-hippocampal and the whole-matrix DMN component.

3. **[affects a conclusion] Two of the four pipelines never reach the claims (Cog [24], `READ`).**
[... 86 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "readings\|assumed\|plain reading" ../../docs/protocol.md | cut -c1-330 | head -40; cat $TMPDIR/dev.py | head -60; ls $TMPDIR/figs; grep -n "^def \|README\|suffix" ../../tools/entry.py | grep -A12 entry_hash
```

```
116:     readings the paper's text plausibly allows, before the analysis. The
130:     is chosen), the criterion names the readings the paper's text allows,
141:     several readings does not apply: absence is judged on the paper's test
328:     change the outcome, run every reading, as for the readings a criterion
330:   - When the readings give different outcomes, or the paper does not settle
333:     Record it as an assumption: a deviation that says what was assumed and
334:     why, and `assumed: true` on the outcome. The notebook still shows the
343:     notes (what is open, the passages that bear on it, how the readings
344:     differ, and what was assumed), and add a `methods_unavailable` finding
590:- **`assumed`**: `true` on an outcome that rests on an assumption about a
591:  method the paper leaves open (step 1.6); a deviation says what was assumed
595:  order. When several readings match, record the first reading the criterion
842:   claims file; units; leakage between training and test data; the statistics; anything assumed and never
854:   assumption an outcome rests on (`assumed`) is stated and reasonable.
"""dev.py notebook start end : run code cells against the cache, outputs to stdout, figures to TMPDIR/figs"""
import json,os,sys,pickle,time
sys.path.insert(0,os.getcwd())
import matplotlib; matplotlib.use('Agg')
import tle_fmri as T, matplotlib.pyplot as plt
C=os.environ['TMPDIR']; kind='rest' if sys.argv[1].startswith('cog') else 'task'
[... 58 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import sys,os; sys.path.insert(0,os.environ['TMPDIR'])
from nbed import NB
n=NB('cognition_and_resting_state.ipynb')
n.sub('c073',('''jobs = [((w, k), sc, seed(OF[k]), 5000) for w, sc in ((T.MAIN, "z"), (T.MAIN, "r"), ("power", "z")) for k in T.SEEDS]
jobs += [((T.MAIN, k), "z", seed(OF[k], i), 500) for k in T.SEEDS for i in range(1, 5)]
jobs += [((w, k), sc, seed(OF[k]), 500) for w, sc in (("power", "r"), ("joint", "z"), ("joint-jenkinson", "z")) for k in T.SEEDS]
''','''jobs = [((T.MAIN, k), "z", seed(OF[k]), 5000) for k in T.SEEDS]
jobs += [((w, k), sc, seed(OF[k]), 500) for w, sc in ((T.MAIN, "r"), ("power", "z")) for k in T.SEEDS]
jobs += [((T.MAIN, k), "z", seed(OF[k], i), 500 if k == "I.HIPP" else 200) for k in T.SEEDS for i in range(1, 5)]
jobs += [((w, k), sc, seed(OF[k]), 200) for w, sc in (("power", "r"), ("joint", "z"), ("joint-jenkinson", "z")) for k in T.SEEDS]
'''))
n.save()
E
mkdir -p $TMPDIR/figs_old; cp $TMPDIR/figs/rest-c07* $TMPDIR/figs_old 2>/dev/null
FAST=1 timeout 420 ../../executed/fajardo-valdez-2024/.venv/bin/python $TMPDIR/dev.py cognition_and_resting_state.ipynb > $TMPDIR/cog_c.txt 2>&1; tail -5 $TMPDIR/cog_c.txt | cut -c1-300; sed -n '/=== *c073/,$p' $TMPDIR/cog_c.txt | cut -c1-500 | head -120; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/figs; ../../..executed/fajardo-valdez-2024/.venv/bin/python -c 1 2>/dev/null; P=executed/fajardo-valdez-2024/.venv/bin/python; $P - <<'E'
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, glob
fs=['task-c003b-0.png','task-c003d-0.png','task-c003f-0.png','task-c009-0.png','task-c011-0.png','task-c021-0.png','task-c024-0.png','task-c027-0.png','task-c006-0.png']
import os; fs=[f for f in fs if os.path.exists(f)]; print(fs)
fig,ax=plt.subplots(3,3,figsize=(24,20))
for a in ax.ravel(): a.axis('off')
for a,f in zip(ax.ravel(),fs): a.imshow(plt.imread(f)); a.set_title(f)
plt.tight_layout(); plt.savefig('../m1.png',dpi=75)
E
```

```
===  c084 None
ran in 7 min
--- 0 s
total 394.0650887489319
===  c073 None
208676 voxels tested of 228483 in the brain mask; 6 min since the start
--- 192 s

===  c075 ['claim:fig6c-insula-seeds']
I.INS   jenkinson, z, seed 94072840, 40 permutations: controls > TLE smallest p 0.300, voxels 0 (within 10 mm of the seed 0) ; TLE > controls smallest p 0.525, voxels 0 (within 10 mm of the seed 0) ; 
I.INS   jenkinson, r, seed 94072840, 500 permutations: controls > TLE smallest p 0.290, voxels 0 (within 10 mm of the seed 0) ; TLE > controls smallest p 0.454, voxels 0 (within 10 mm of the seed 0) ; 
I.INS   power, z, seed 94072840, 500 permutations: controls > TLE smallest p 0.378, voxels 0 (within 10 mm of the seed 0) ; TLE > controls smallest p 0.420, voxels 0 (within 10 mm of the seed 0) ; 
I.INS   jenkinson, z, seed 94073840, 200 permutations: controls > TLE smallest p 0.275, voxels 0 (within 10 mm of the seed 0) ; TLE > controls smallest p 0.455, voxels 0 (within 10 mm of the seed 0) ; 
I.INS   jenkinson, z, seed 94074840, 200 permutations: controls > TLE smallest p 0.310, voxels 0 (within 10 mm of the seed 0) ; TLE > controls smallest p 0.490, voxels 0 (within 10 mm of the seed 0) ; 
I.INS   jenkinson, z, seed 94075840, 200 permutations: controls > TLE smallest p 0.320, voxels 0 (within 10 mm of the seed 0) ; TLE > controls smallest p 0.525, voxels 0 (within 10 mm of the seed 0) ; 
I.INS   jenkinson, z, seed 94076840, 200 permutations: controls > TLE smallest p 0.290, voxels 0 (within 10 mm of the seed 0) ; TLE > controls smallest p 0.485, voxels 0 (within 10 mm of the seed 0) ; 
I.INS   power, r, seed 94072840, 200 permutations: controls > TLE smallest p 0.365, voxels 0 (within 10 mm of the seed 0) ; TLE > controls smallest p 0.470, voxels 0 (within 10 mm of the seed 0) ; 
I.INS   joint, z, seed 94072840, 200 permutations: controls > TLE smallest p 0.375, voxels 0 (within 10 mm of the seed 0) ; TLE > controls smallest p 0.940, voxels 0 (within 10 mm of the seed 0) ;
[... 95 more lines not kept]
```

```
['task-c003b-0.png', 'task-c003d-0.png', 'task-c003f-0.png', 'task-c011-0.png', 'task-c021-0.png', 'task-c024-0.png', 'task-c027-0.png', 'task-c006-0.png']
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/fajardo-valdez-2024; cat > $TMPDIR/text.py <<'E'
import sys,os,re; sys.path.insert(0,os.environ['TMPDIR'])
from nbed import NB
n=NB('cognition_and_resting_state.ipynb')
n.sub('c072',("""The main pipeline on both scales and the one with Power's framewise displacement have 5000 permutations under
the claim's seed. To limit the run time, the scale r of the latter, the two `joint` pipelines and the four more seeds have 500. Voxels""",
"""The main pipeline on Fisher z has 5000 permutations under the claim's seed. To limit the run time, the scale r and the
pipeline with Power's framewise displacement have 500, and the other pipelines and four more seeds 200 (500 for the ipsilateral hippocampus). Voxels"""),
("are left out.","""are left out.

An earlier version of the TFCE code ordered the voxels wrongly when a map's peak was at the top of its range. That gave too many
single voxels below p = 0.05, one of which decided the insula claim. The code is corrected in `tle_stats.py` and checked against a direct computation."""))
R=dict(
c032="""**Result: not reproduced, on the assumption that NBS ran over the whole matrix.** One component lower in TLE holds five of the six DMN nodes (PCC is missing) and no TPN node,
but over the whole matrix, the plain reading, its p is 0.068 by intensity and 0.24 by extent, and no seed of the generator brings it below 0.05. Run within the DMN block alone
the same component is significant by both measures, which would count as reproduced. So the decrease is there, and whether it passes depends on the number of edges searched, which the paper does not give.""",
c034="""**Result: not reproduced.** PCG and I.INS form a component of one edge lower in TLE, far from significant under every reading. All five edges of Figure 3A are lower in
TLE on average here, with smaller differences than in the authors' matrices, where the component passes by intensity.""",
c036="""**Result: not reproduced.** No component of DMN-TPN edges higher in TLE is significant under any reading. Over the 15 edges that the authors'
matrices give, the direction is the paper's: the mean is negative in controls and about zero in TLE. The difference is about half of
theirs, and few single edges pass the initial threshold.""",
c039="""**Result: not reproduced.** Both edges are lower in TLE at uncorrected p < 0.05, and neither passes FDR over 210 edges under any reading. Three other edges do in the main
pipeline. With the authors' matrices both named edges pass. Their FDR p is 0.003, not the printed bound of 5e-6, which is near their uncorrected p.""",
c042="""**Result: not reproduced.** Fewer than nine edges keep a group difference in all seven models under every coding of onset. The second
part fails too: edges pass FDR in the models with age and sex, and that model has an NBS component with intensity p < 0.05. The authors' matrices give exactly nine
edges when controls have an onset of zero, and there too some models with covariates have edges that pass FDR.""",
c045="""**Result: not reproduced.** With connectivity entered first more pairs pass than the paper's 53, and only about a quarter of its pairs are among them. About ten are
expected by chance. The other readings find fewer pairs. All of the paper's 53 pairs have the same sign here, with a smaller median size of r. The
authors' matrices with the dataset's scores return all 53 pairs, so the scores and the model are right and the difference lies in the preprocessing.""",
c048="""**Result: partially reproduced, on the assumption that connectivity enters the model first.** All significant DMN-TPN pairs are negative. Of the within-network pairs 78% are positive, more than
half and less than the 90% that the criterion asks for. The share is below 90% in every pipeline. Before the second pass of the alignment was added it was just above, so the earlier outcome, reproduced, did not hold.""",
c054="""**Result: partially reproduced, on the assumption that connectivity enters the model first.** The connectivity term passes 0.0055 with a positive slope, and r = 0.54 is stronger than the paper's 0.45 and outside
its tolerance. Adjusted for group the term just fails (p = 0.0065), and it fails with the authors' matrices too, so the association is partly the difference between
the groups in both variables.""",
c059="""**Result: not reproduced.** No component is significant over the whole matrix here, so no edge or pair belongs to one, under all three ways of counting.
With the authors' matrices the share passes one half only when both nodes of an edge need to lie in some component.""",
c062="""**Result: not reproduced.** Fifteen pairs pass where the paper has eight, and none of them is among its eight. About ten are expected by chance. The authors' matrices return the eight pairs exactly.""",
c068="""**Result: partially reproduced.** Both correlations are negative in TLE with p < 0.05, on both scales and with either definition of framewise displacement. VWMI is within tolerance, PS is weaker than the paper's, and neither interaction
passes 0.0055. PS passes narrowly (p = 0.047), and with filtering and regression in one step it does not.""",
c071="""**Result: not reproduced.** I.PPL-I.SMG has the paper's coefficient, and its interaction misses 0.0055 in the main pipeline. I.PrG-I.FP has no clear correlation with PS in TLE.""",
c076="""**Result: not reproduced.** Neither seed has a voxel with lower connectivity in TLE at corrected p < 0.05, under any pipeline, scale or seed of the random generator. The single voxel
of the earlier version came from the error in the TFCE code described above.""",
c079="""**Result: not reproduced.** Neither seed has a voxel with lower connectivity in TLE at corrected p < 0.05, under any pipeline, scale or seed of the random
generator. Both have large areas in the other direction, higher in TLE, mostly in medial occipital cortex. The paper does not report these.""",
c082="""**Result: partially reproduced.** With the ipsilateral seed, connectivity with the contralateral hippocampus is lower in TLE at corrected p < 0.05, as in Figure 6C, in the main pipeline on both scales, with Power's framewise
displacement, and under all five seeds of the generator. The other half fails: no voxel has higher connectivity in TLE. The contralateral seed has no significant voxel in either direction,
and the two pipelines that filter and regress in one step have none for either seed.""")
for k,v in R.items(): n.set(k,v)
s=n.src('c083')
def o(c,new):
    global s
    s,k=re.subn(r'\| '+re.escape(c)+r' \| [^|]*\|',f'| {c} | {new} |',s); assert k==1,c
o('fig3-nbs-dmn-decrease','not reproduced, rests on an assumption'); o('fig4a-sign-within-between','partially reproduced, rests on an assumption')
o('inter-hippocampal-fc-delayed-memory','partially reproduced, rests on an assumption'); o('pcc-cpos-fc-negative-in-tle','partially reproduced')
o('fig6c-insula-seeds','not reproduced'); o('fig6c-ismg-ifp-seeds, fig6c-hippocampal-seeds','not reproduced')
s=s.replace('| fig6c-ismg-ifp-seeds, fig6c-hippocampal-seeds | not reproduced |','| fig6c-ismg-ifp-seeds | not reproduced |\n| fig6c-hippocampal-seeds | partially reproduced |')
a="framewise displacement is Jenkinson's, one of the definitions tried,\nand filtering follows the regression;"; assert a in s
s=s.replace(a,"framewise displacement is Jenkinson's and\nfiltering follows the regression, the defaults of C-PAC, and the table above shows every claim under the three other combinations;")
n.set('c083',s)
n.save()
t=NB('task_fmri.ipynb')
R=dict(
c007="""**Result: reproduced, on the assumption that load acts in the retrieval stage (D2).** All ten regions hold voxels of a significant cluster, in the mean over 62 participants
and in each group apart, with either smoothing. If load spans the whole trial (D1) none or one does. D1 is set aside because it does not give the paper's own map: retention minus
the other stages is a contrast that hardly activates these regions here. The map overlaps the authors' in part (Dice 0.36) and is about twice as large.""",
c012="""**Result: partially reproduced, on the assumptions D2 and that the spheres lie at the Table 1 coordinates.** The ipsilateral insula is lower in TLE at FDR p < 0.05 by both tests. The ipsilateral precentral gyrus is lower at uncorrected
p = 0.02 by the t-test and narrowly misses FDR (0.057). At the local maxima of the authors' map both regions pass, which would count as reproduced; at the maxima of the map computed here only the precentral gyrus does.
The patients moved more. With framewise displacement as a covariate the insula keeps FDR p < 0.05 at the authors' maxima only, and in the 39 participants who moved little neither region passes, with differences in the same direction.""",
c015="""**Result: not reproduced.** No cluster with TLE above controls reaches the contralateral frontal operculum, and in the sphere there activity is lower in TLE under every
model, significantly so under most versions of D2. This fits the paper's next sentence, which says that controls are higher in all cases.""",
c018="""**Result: reproduced, on the assumptions D2 and Table 1 coordinates.** Controls are higher in all nine regions, with either smoothing. This is fragile: in the contralateral middle frontal gyrus, whose coordinate is not in Table 1 and comes from the map computed
here, the difference is 0.02% with a standard error of 0.05%. The ten other readings give seven or eight regions, which would be partial.""",
c022="""**Result: partially reproduced, on the assumptions D2 and BOLD entered before group.** VWMI has a significant positive association in the ipsilateral parietal cortex, within 1 cm of the place in Figure 6A, and all eight indexes have a cluster somewhere in the active regions. The coefficient fails:
r is 0.20 at the paper's coordinate and 0.57 over the cluster, which was chosen for its association. With BOLD adjusted for group the parietal cluster is absent, and the claim would not be reproduced. The order of terms is the one
that returns the paper's connectivity results from its own matrices, and the Methods give the same models for both.""",
c025="""**Result: not reproduced, on the assumption of the voxelwise test, the one Figure 6 shows.** Within the regions active during retention, neither AMI nor DMI has a cluster where the slope is steeper in TLE. The second reading, on region means, finds it for
DMI on one side: the contralateral supramarginal gyrus at the Table 1 coordinates and the ipsilateral one at the maxima found here. That would be a partial reproduction. The whole-brain search, outside the criterion, also finds
a contralateral DMI cluster in the region of Figure 6B.""",
c028="""**Result: not reproduced.** At the coordinate of Figure 6B, DMI correlates positively in TLE and negatively in controls, as in the paper, but the TLE correlation (r = 0.38) is weaker and narrowly misses
p < 0.05. The whole-brain cluster found here shows a stronger contrast. It was chosen for it, so that test is circular and does not count.""")
for k,v in R.items(): t.set(k,v)
s=t.src('c029')
for c,v in {'fig5b-retention-activation':'reproduced, rests on an assumption','fig5c-iprg-iins-lower-in-tle':'partially reproduced, rests on assumptions','contralateral-frontal-operculum-greater':'not reproduced','fig5c-controls-greater-everywhere':'reproduced, fragile, rests on assumptions','fig6a-bold-score-correlation':'partially reproduced, rests on assumptions','fig6b-bold-score-group-interaction':'not reproduced, rests on an assumption','fig6b-positive-in-tle-only':'not reproduced'}.items(): o(c,v)
t.set('c029',s); t.save()
r=open('README.md').read()
def q(a,b):
    global r
    assert r.count(a)==1,a; r=r.replace(a,b)
q('| A DMN component with lower connectivity in TLE | Partially reproduced, rests','| A DMN component with lower connectivity in TLE | Not reproduced (p 0.07 over the whole matrix, significant within the DMN), rests')
q('between them | Reproduced, rests','between them | Partially reproduced, rests')
q('delayed memory | Reproduced, rests','delayed memory | Partially reproduced, rests')
q('two scores in TLE | Not reproduced','two scores in TLE | Partially reproduced')
q('| Seed maps of the insula | Partially reproduced (one voxel), rests on an assumption and on the random seed |\n| Seed maps of the supramarginal gyrus and frontal pole, and of the hippocampi (two claims) | Not reproduced |\n| Retention activity in the Sternberg task (seven claims) | Blocked: the notebook was not executed in the time of the attempt |',
'''| Seed maps of the insula | Not reproduced |
| Seed maps of the supramarginal gyrus and frontal pole | Not reproduced |
| Seed maps of the hippocampi | Partially reproduced |
| Ten regions active during retention | Reproduced, rests on an assumption |
| Ipsilateral precentral gyrus and insula less active in TLE | Partially reproduced (insula), rests on assumptions |
| Contralateral frontal operculum more active in TLE | Not reproduced |
| Controls higher in all nine regions | Reproduced, fragile, rests on assumptions |
| Retention activity and scores | Partially reproduced, rests on assumptions |
| This association differs between groups | Not reproduced, rests on an assumption |
| Positive in TLE only | Not reproduced |''')
q('About 75 minutes on four cores.','About 45 minutes on four cores.')
q('About 45 minutes on four cores.\n  Its result cells describe a development run, and no outcome is recorded from them.','About 25 minutes on four cores after the first\n  notebook, and about 12 more when it runs alone.')
q('TFCE and randomise in numpy and numba','TFCE and its permutation test in numpy and numba')
q('The images are read into memory one subject at a time, and none is written to disk.','''The images are read into memory one subject at a time, and no downloaded file is written to disk. The first notebook leaves the computed
registration of each T1 in the temporary directory (about 2 GB in all), and the second takes it from there and deletes what it used.

After the first round of verification the alignment of EPI to T1 got a second pass, because a new check showed the images 1 to 3 mm too low in most
runs. The same round corrected the contrast of the second load reading and an error in the TFCE code that had produced single "significant" voxels.''')
q('- registration overlays looked at for three subjects; the notebooks print the fit of every subject to the template;','- registration overlays looked at for three subjects; the notebooks print and draw the fit of every subject to the template and of every run to its T1;')
q('- TFCE against a direct computation: largest relative difference 0.0004;','- TFCE against a direct computation: largest relative difference 0.0003 over 12 maps, and 7e-7 between its fast and exact forms over 300 maxima;')
open('README.md','w').write(r)
y=open('entry.yaml').read(); y=y.replace('runtime_minutes: 45','runtime_minutes: 25').replace('runtime_minutes: 75','runtime_minutes: 45'); open('entry.yaml','w').write(y)
E
python3 $TMPDIR/text.py && grep -n -i "randomise" tle_stats.py; grep -n -i "rather\|—" *.md *.py *.ipynb | cut -c1-160; python3 -c "
import json
for f in ('task_fmri.ipynb','cognition_and_resting_state.ipynb'): print(sum(len(c.get('outputs',[])) for c in json.load(open(f))['cells']))"; cd ../..; python tools/entry.py check entries/fajardo-valdez-2024 2>&1 | tail -15; date -u
```

```
1:"""Statistics for the fajardo-valdez-2024 entry: the parts of NBS, FSL FEAT, FLAME 1, cluster and randomise
12:- tfce / randomise: threshold-free cluster enhancement (E = 0.5, H = 2, 6-connectivity, randomise's
0
0
0 error(s)
Sat Jan  2 04:02:54 UTC 2027
```

**Agent**

Conclusions are updated for the new numbers. I'm starting the clean run now, and writing the record and checking the figures while it runs.

**Agent calls Bash**

```bash
cd  rm -f $TMPDIR/tle-anatomy-*.npz
python3 - <<'E'
p='entries/fajardo-valdez-2024/task_fmri.ipynb'; t=open(p).read()
a="within 1 cm of the place in Figure 6A"; assert t.count(a)==1; open(p,'w').write(t.replace(a,"about 17 mm from the place in Figure 6A"))
p='entries/fajardo-valdez-2024/tle_stats.py'; t=open(p).read()
t=t.replace("- tfce / randomise: threshold-free","- tfce_map / null_maxima: threshold-free"); open(p,'w').write(t)
E
date -u; timeout 4020 python tools/entry.py all entries/fajardo-valdez-2024 > $TMPDIR/all.txt 2>&1; echo exit $?; tail -c 2500 $TMPDIR/all.txt; ls -la executed/fajardo-valdez-2024; date -u
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/rec.py <<'E'
import re,csv
p='attempts/fajardo-valdez-2024-01.yaml'; t=open(p).read()
head,rest=t.split('\noutcomes:\n',1); outs,finds=rest.split('\nfindings:\n',1)
def wrap(k,v,ind):
    import textwrap
    assert ': ' not in v and ' #' not in v,(k,v[:60]); assert '\u2014' not in v and 'rather' not in v
    return '\n'.join(textwrap.wrap(f'{k}{v}',105,initial_indent=ind,subsequent_indent=ind+'  ',break_on_hyphens=False,break_long_words=False))
BASE=["C-PAC, FSL and fMRIPrep are replaced by ANTs and code written for this attempt, because they cannot be installed with pip. Images go to the 2 mm MNI152NLin6Asym template."]
PIPE="Framewise displacement is taken as Jenkinson's and the band-pass filter follows the regression. The paper settles neither and says C-PAC was set with its default parameters with minimal adjustments (Methods, Resting-state fMRI preprocessing). Both are C-PAC's defaults in versions 1.1.0 and 1.2.0. The authors' matrices do not decide between this and Power's definition. The notebook shows every claim under three other combinations."
RS=BASE+[PIPE]
ORD="Connectivity is entered before group, so its term is not adjusted for group. The paper does not give the order of terms. This order is assumed because it returns all 53 pairs of S4C Fig from the authors' matrices."
PERM="Permutations are 5000 for the main test, 500 for the scale r, for Power's framewise displacement and for four more seeds of the ipsilateral hippocampus, and 200 for the other seeds and pipelines, to limit the run time."
TASK=BASE+["The first level has an AR(1) noise model in place of FILM's.",
 "The regressors of load and of incorrect trials cannot be built from the files. The model is a three-stage approximation, and load is assumed to act in the retrieval stage (D2), because the other reading (D1, load over the whole trial) does not give the paper's retention map."]
T3="The spheres are assumed to lie at the Table 1 coordinates, which the Methods cite. Table 1 lacks the juxtapositional lobule and the contralateral middle frontal gyrus, and these two come from the map computed here."
E={
'fig3-nbs-dmn-decrease':('not_reproduced',None,True,0,"Over the whole matrix one component of five edges holds five of the six DMN nodes (PCC is missing) and no TPN node, with p 0.068 by intensity (0.056 to 0.074 over five seeds) and 0.24 by extent. Within the DMN block it has p 0.003 and 0.023, which would count as reproduced. The criterion calls the whole matrix the plain reading, and it decides, as it did in the first version of this record, where the component passed by intensity and joined the TPN node I.POS. Three of the six edges of Figure 3A are in it. Power's framewise displacement gives the same levels (0.067 whole, 0.003 block). With the authors' matrices the whole matrix passes by intensity (0.046).",
   RS+["NBS is assumed to run over the whole matrix, the plain reading of the Methods (Functional connectivity and network analysis). The paper does not say whether it ran within each network.","Component size is shown as NBS intensity and as extent. The paper does not say which it used, and both give this outcome over the whole matrix."]),
'fig3-nbs-tpn-decrease':('not_reproduced',None,0,0,"The largest component with the named nodes is the single edge PCG-I.INS, p 0.60 (intensity) and 0.85 (extent) over the whole matrix, 0.31 and 0.55 within the TPN block. Intensity p is 0.602 to 0.618 over five seeds.",RS),
'fig3-nbs-dmn-tpn-anticorrelation-lost':('not_reproduced',None,0,0,"No DMN-TPN component is significant (smallest p 0.26, by intensity within the block). Over the 15 edges the authors' matrices give, mean Fisher z is -0.089 in controls and 0.003 in TLE, and all 15 are higher in TLE. In the authors' matrices these are -0.286 and -0.119.",RS),
'fig3-edges-fdr':('not_reproduced',None,0,0,"C.HIPP-I.HIPP t = 3.26, p = 0.0022, FDR p = 0.114. PCG-I.INS t = 2.54, p = 0.015, FDR p = 0.513. C.HIPP-I.MTG, C.MTG-I.MTG and I.POS-I.FP pass FDR here. With the authors' matrices both named edges have FDR p = 0.0032.",RS),
's3-covariates':('not_reproduced','2',0,0,"Two edges pass in all seven models with onset set to zero in controls, and one to four over the codings of onset. Four edges pass FDR in the model with age and sex, which also has a component with intensity p of 0.037 (0.031 to 0.037 over five seeds), so both parts of the criterion fail. The authors' matrices give nine edges with onset zero, and there too edges pass FDR.",RS+["Onset in controls is set to zero or to age, and onset is age at onset or years since. All four codings give this outcome."]),
'fig4a-glm-associations':('not_reproduced','66',0,0,"66 pairs pass with connectivity entered first, and 14 of them are among the paper's 53. About 10 are expected by chance. Adjusted for group 27 pass, 4 among the 53. All 53 pairs have the paper's sign here, with a median absolute r of 0.30 against 0.40.",RS+[ORD]),
'fig4a-sign-within-between':('partially_reproduced',None,True,0,"14 of 18 within-network pairs are positive (78%) and 48 of 48 DMN-TPN pairs negative. The within-network share is 80% on the scale r and at most 88% in any pipeline. Adjusted for group it is 4 of 8, which would not reproduce it. The first version gave 22 of 23, before the second pass of the alignment.",RS+[ORD]),
'fig4a-example-correlations':('partially_reproduced',['0.319','-0.411'],0,0,"PCG-C.INS with DMI r = 0.32 (p = 0.031) and I.HIPP-I.PrG with WMI r = -0.41 (p = 0.005), both outside tolerance. The authors' matrices give 0.54 and -0.53.",RS),
'inter-hippocampal-fc-delayed-memory':('partially_reproduced','0.536',True,0,"r = 0.54 (p = 0.0001), connectivity term p = 0.0001 with a positive slope. The coefficient is stronger than the paper's 0.45 and outside its tolerance. On the scale r it is 0.52. Adjusted for group p = 0.0065, which would not reproduce it, and with the authors' matrices it is 0.18. The first version had r = 0.44, before the second pass of the alignment.",RS+[ORD]),
'ihipp-iprg-fc-negative':('partially_reproduced',['-0.256','-0.411','-0.254','-0.380'],True,0,"All four are negative. The term passes 0.0055 for WMI (0.0011) and VCI (0.0051), not for AMI (0.054) and IMI (0.062). VCI does not pass on the scale r (0.0057). Adjusted for group none passes. Either would not reproduce it.",RS+[ORD,"Correlations are taken as Fisher z, because the paper's connectivity values are Fisher z (Figure 4 legend)."]),
'fig4a-edges-also-differ-between-groups':('not_reproduced',None,0,0,"No component is significant over the whole matrix, so the share is zero under readings (a), (b) and (c). With the authors' matrices the shares are 0.37, 0.47 and 0.81.",RS+[ORD]),
'fig4b-ancova-interactions':('not_reproduced','15',0,0,"15 pairs pass, none of them among the paper's eight. About 10 are expected by chance. The authors' matrices give the eight pairs.",RS),
'fig4b-correlated-in-tle-only':('not_reproduced',['0.278','-0.554'],0,0,"Three of the eight pairs are significant in TLE and one in controls. C.HIPP-I.FP with VWMI has r = 0.28 and PCC-C.POS with VWMI r = -0.55.",RS),
'pcc-cpos-fc-negative-in-tle':('partially_reproduced',['-0.554','-0.439'],0,0,"In TLE, VWMI r = -0.55 (p = 0.009, interaction p = 0.018) and PS r = -0.44 (p = 0.047, interaction p = 0.10). Both are also below 0.05 on the scale r and with Power's framewise displacement. In the two pipelines that filter and regress in one step PS is not.",RS),
'ps-negative-fc-pairs-in-tle':('not_reproduced',['-0.519','-0.209'],0,0,"I.PPL-I.SMG r = -0.52 (p = 0.016, interaction p = 0.014). I.PrG-I.FP r = -0.21 (p = 0.36, interaction p = 0.13).",RS),
'fig6c-insula-seeds':('not_reproduced',None,0,0,"Smallest corrected p for controls > TLE is 0.30 (I.INS) and 0.34 (C.INS), and no voxel passes under any seed, scale or pipeline. The first version recorded one voxel and partially reproduced. That voxel came from an error in the TFCE code, which put the peak of some maps last in the order of voxels. In development the scale r and Power's framewise displacement were also run with 5000 permutations for these seeds, and the smallest p was 0.26.",RS+[PERM]),
'fig6c-ismg-ifp-seeds':('not_reproduced',None,0,0,"Smallest corrected p for controls > TLE is 0.62 (I.SMG) and 0.26 (I.FP). Both seeds have large areas with TLE > controls (smallest p 0.021 and 0.005, 1994 and 7960 voxels), mostly in medial occipital cortex, which the paper does not report.",RS+[PERM]),
'fig6c-hippocampal-seeds':('partially_reproduced',None,0,0,"With the ipsilateral seed 44 voxels have controls > TLE, 26 of them in the contralateral hippocampus (smallest p 0.033). They are there under all five seeds of the generator, on the scale r and with Power's framewise displacement. The other direction fails (smallest p 0.20). The contralateral seed has no voxel in either direction (0.21 and 0.54). The two pipelines that filter and regress in one step have no controls > TLE voxel (0.145 and 0.105).",RS+[PERM]),
'fig5b-retention-activation':('reproduced',None,True,0,"All ten regions hold voxels of a significant cluster over the 62 participants and in each group apart, with 6 mm and 5 mm smoothing. Under D1 none does. The map has 23212 voxels against 10565 in the authors' map, Dice 0.36.",TASK),
'fig5c-iprg-iins-lower-in-tle':('partially_reproduced',None,True,0,"At the Table 1 coordinates I.INS is 0.38% in controls and 0.14% in TLE (FDR p 0.004 by t and by U), and I.PrG 0.24% and 0.09% (p = 0.022, FDR p 0.057 by t and 0.15 by U). At the maxima of the authors' map both pass (0.012 and 0.002), which would be reproduced. At the maxima of the map computed here only I.PrG passes by both smoothings. TLE patients moved more (p = 0.037). With framewise displacement as a covariate I.INS has FDR p 0.067 and I.PrG 0.31, and among the 39 participants under 0.2 mm neither passes.",TASK+[T3]),
'contralateral-frontal-operculum-greater':('not_reproduced',None,0,0,"No cluster with TLE > controls lies there. In the sphere at the map's maximum controls are higher, 0.32% against 0.21% (p = 0.044), and controls are higher under every model.",TASK),
'fig5c-controls-greater-everywhere':('reproduced',None,True,0,"Controls are higher in all nine regions with both smoothings. This is fragile. The C.MFG difference is 0.019% with a standard error of 0.045%, and its coordinate comes from the map computed here. The other ten readings give seven or eight regions, which would be partial.",TASK+[T3]),
'fig6a-bold-score-correlation':('partially_reproduced','0.20',True,0,"VWMI has a cluster of 123 voxels (p = 0.009, peak -40, -54, 56), 72 of them in ipsilateral parietal cortex, and all eight indexes have a positive cluster in the active regions. r is 0.20 (p = 0.18) at the coordinate of Figure 6A and 0.57 over the cluster, which was chosen for its association, so the coefficient fails under both readings. Adjusted for group only VWMI has clusters, none of them ipsilateral parietal, which would not reproduce it.",TASK+["BOLD is entered before group. The Methods give the same models as for connectivity, where this order returns the paper's 53 pairs from its own matrices."]),
'fig6b-bold-score-group-interaction':('not_reproduced',None,True,0,"In the active regions neither AMI nor DMI has a cluster with a steeper slope in TLE. On region means with FDR, DMI has one in C.SMG at the Table 1 coordinates (FDR p 0.02) and in I.SMG at the maxima found here (0.04), each on one side, which would be partial. The whole-brain search, outside the criterion, finds a DMI cluster of 201 voxels at 56, -42, 42.",TASK+["The voxelwise test within active regions is taken as the paper's, because Figure 6 and S5 Fig show voxel maps. The Methods also describe region means, and this second reading is shown."]),
'fig6b-positive-in-tle-only':('not_reproduced','0.38',0,0,"At the coordinate of Figure 6B DMI has r = 0.38 in TLE (p = 0.055) and -0.34 in controls (p = 0.11). Over the whole-brain cluster found here r is 0.56 in TLE, but the cluster was chosen for this interaction and decides nothing.",TASK),
}
TN={k for k in E if k.startswith(('fig5','fig6a','fig6b','contra'))}
blocks=re.split(r'(?m)^(?=- claim: )',outs+'\n'); res=[]
for b in blocks:
    if not b.strip(): continue
    c=re.match(r'- claim: (\S+)',b)[1]
    if c in E:
        o,m,a,sd,nt,dv=E[c]
        L=[f'- claim: {c}',f'  outcome: {o}',f"  notebook: {'task_fmri' if c in TN else 'cognition_and_resting_state'}.ipynb",f'  output: claim:{c}']
        if isinstance(m,list): L+=['  measured:']+[f'  - {x}' for x in m]
        elif m: L.append(f'  measured: {m}')
        L.append(wrap('notes: ',nt,'  ')); L.append('  deviations:')
        L+=[wrap('- ',d,'  ') for d in dv]
        if a: L.append('  assumed: true')
        b='\n'.join(L)+'\n'
    res.append(b)
assert sum(re.match(r'- claim: (\S+)',b)[1] in E for b in res)==len(E)
finds=finds.rstrip('\n')+'\n'+wrap('statement: ',"The paper names C-PAC version 1.1.8 (Methods, Resting-state fMRI preprocessing), and the C-PAC repository has no release tag with that number. So the defaults it was run with cannot be looked up for the exact version.",'  ').replace('  statement','- kind: methods_unavailable\n  statement',1)+'\n'
finds=finds.replace("Which definition of framewise displacement was used, and did filtering come before or after the regression?","Which definition of framewise displacement was used, and did filtering come before or after the regression?")
# ---- verification round
rep=open('transcripts/fajardo-valdez-2024/verifier-1-report.md').read(); V={}
for l in rep.splitlines():
    m=re.match(r'\| (.+?) \| (.+?) \| (.+) \|$',l)
    if not m or m[1] in('Claim','---'): continue
    for c in re.findall(r'[a-z0-9]+(?:-[a-z0-9]+)+',m[1]): V[c]=(re.match(r'[a-z_]+',m[2])[0],m[2],m[3].replace('`',''))
now={re.match(r'- claim: (\S+)',b)[1]:re.search(r'outcome: (\S+)',b)[1] for b in res}
first={re.match(r'- claim: (\S+)',b)[1]:re.search(r'outcome: (\S+)',b)[1] for b in blocks if b.strip()}
ALN="The outcome changed because a check the verifier asked for showed the EPI 1 to 3 mm too low against the T1 in most runs. "
RESP={
'fig3-nbs-dmn-decrease':ALN+"The component now has p 0.068 over the whole matrix, the criterion's plain reading, and passes within the DMN block. The disagreement is over which reading decides, and both are shown.",
'fig4a-sign-within-between':ALN+"The within-network share is now 78%, which is partial. The verifier saw the earlier numbers.",
'inter-hippocampal-fc-delayed-memory':ALN+"The term still passes, and r is now 0.54, outside the tolerance.",
'pcc-cpos-fc-negative-in-tle':"Changed to partially reproduced. After the second pass of the alignment both correlations pass in the main pipeline too, not only with Power's framewise displacement.",
'fig6c-insula-seeds':"Changed to not reproduced. The single voxel came from an error in the TFCE code, now corrected. Power's framewise displacement and the scale r were added and give no voxel.",
'fig6c-ismg-ifp-seeds':"Kept. Other pipelines added.",
'fig6c-hippocampal-seeds':ALN+"With the corrected alignment and TFCE code the ipsilateral seed has voxels in the contralateral hippocampus at p 0.033, which meets one of the two directions. The verifier saw the earlier numbers.",
'fig5b-retention-activation':"Unblocked with the executed notebook, as the verifier judged. The D1 contrast is corrected, and none of the ten regions then counts under it.",
'fig5c-iprg-iins-lower-in-tle':ALN+"At the Table 1 coordinates the precentral gyrus now has FDR p 0.057, so only the insula passes. At the authors' maxima both still pass. A motion covariate and a low-motion subset were added.",
'contralateral-frontal-operculum-greater':"Unblocked with the executed notebook, as the verifier judged.",
'fig5c-controls-greater-everywhere':"Unblocked with the executed notebook, as the verifier judged, and called fragile for the reason given.",
'fig6a-bold-score-correlation':"The reading with BOLD entered first, which the verifier asked for in problem 5, was added voxelwise. It gives VWMI a cluster with 72 voxels in ipsilateral parietal cortex, and the criterion calls this partial. The verifier judged the reading adjusted for group, where the outcome would stay not reproduced.",
'fig6b-bold-score-group-interaction':"Unblocked as the verifier judged. The reading on region means was added (problem 4) and would give a partial reproduction on one side.",
'fig6b-positive-in-tle-only':"Unblocked as the verifier judged. The whole-brain cluster is now called circular.",
'fig4b-ancova-interactions':"Kept. After the second pass of the alignment 15 pairs pass and none is among the eight."}
q=lambda s:"'"+s.replace("'","''")+"'"
L=['verifications:','- date: 2027-01-02','  kind: agent','  by: verifier-1, Claude Code, claude-opus-5-6','  reviewed: '+q('The entry without its conclusions, in its state before this revision, with its own run of both notebooks. Report in transcripts/fajardo-valdez-2024/verifier-1-report.md.'),'  results:']
for c in now:
    vo,full,why=V[c]
    L+=[f'  - claim: {c}',f"    agrees: {'true' if vo==now[c] else 'false'}",f'    outcome: {vo}','    reason: '+q((full.split(' ',1)[1].strip('()').capitalize()+'. ' if '(' in full else '')+why),'    response: '+q(RESP.get(c,'Kept, same outcome.'if vo==first[c] else '?'))]
assert not any("'?'" in x for x in L),[x for x in L if "'?'" in x]
open(p,'w').write(head+'\noutcomes:\n'+''.join(res)+'findings:\n'+finds+'\n'.join(L)+'\n')
print({c:(first[c],now[c],V[c][0]) for c in now if not(first[c]==now[c]==V[c][0])})
E
cp attempts/fajardo-valdez-2024-01.yaml $TMPDIR/rec_orig.yaml; python3 $TMPDIR/rec.py; python3 - <<'E'
import yaml,sys,json
d=yaml.safe_load(open('attempts/fajardo-valdez-2024-01.yaml')); print(d.keys(),len(d['outcomes']),len(d['findings']))
E
ls tools; grep -n "verifications" -A60 schemas/attempt*.json 2>/dev/null | head -90; f=$(grep -ln "^verifications" attempts/*.yaml | head -1); sed -n '/^verifications/,$p' $f | head -25; git status --short attempts
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/m1.png"
}
```

```
Sat Jan  2 04:03:05 UTC 2027
exit 0
Installed kernelspec registry-fajardo-valdez-2024 in executed/fajardo-valdez-2024/.venv/share/jupyter/kernels/registry-fajardo-valdez-2024
0 error(s)
pass  cognition_and_resting_state.ipynb  (2271 s)
pass  task_fmri.ipynb  (1432 s)
total 3948
drwxr-xr-x 4 runner runner    4096 Jan  2 05:05 .
drwxr-xr-x 3 runner runner    4096 Jan  2 00:24 ..
drwxr-xr-x 3 runner runner    4096 Jan  2 00:25 .claude
-rw-r--r-- 1 runner runner     489 Jan  2 05:05 .clean-run.json
drwxr-xr-x 5 runner runner    4096 Jan  2 04:03 .venv
-rw-r--r-- 1 runner runner 2798478 Jan  2 04:41 cognition_and_resting_state.ipynb
-rw-r--r-- 1 runner runner     280 Jan  2 05:05 result.json
-rw-r--r-- 1 runner runner 1213901 Jan  2 05:05 task_fmri.ipynb
Sat Jan  2 05:05:13 UTC 2027
```

```
{'fig3-nbs-dmn-decrease': ('partially_reproduced', 'not_reproduced', 'reproduced'), 'fig4a-sign-within-between': ('reproduced', 'partially_reproduced', 'reproduced'), 'inter-hippocampal-fc-delayed-memory': ('reproduced', 'partially_reproduced', 'reproduced'), 'pcc-cpos-fc-negative-in-tle': ('not_reproduced', 'partially_reproduced', 'partially_reproduced'), 'fig6c-insula-seeds': ('partially_reproduced', 'not_reproduced', 'not_reproduced'), 'fig6c-hippocampal-seeds': ('not_reproduced', 'partially_reproduced', 'not_reproduced'), 'fig5b-retention-activation': ('blocked', 'reproduced', 'reproduced'), 'fig5c-iprg-iins-lower-in-tle': ('blocked', 'partially_reproduced', 'reproduced'), 'contralateral-frontal-operculum-greater': ('blocked', 'not_reproduced', 'not_reproduced'), 'fig5c-controls-greater-everywhere': ('blocked', 'reproduced', 'reproduced'), 'fig6a-bold-score-correlation': ('blocked', 'partially_reproduced', 'not_reproduced'), 'fig6b-bold-score-group-interaction': ('blocked', 'not_reproduced', 'not_reproduced'), 'fig6b-positive-in-tle-only': ('blocked', 'not_reproduced', 'not_reproduced')}
dict_keys(['schema_version', 'id', 'datasets', 'paper', 'date', 'entry', 'provenance', 'inputs', 'outcomes', 'findings', 'verifications']) 37 10
__pycache__
agent_run.py
api_schemas
archive_transcripts.sh
archives
author_notes.py
authors.py
backfill_summaries.py
blind.sh
build_dryad_targets.py
build_ebrains_targets.py
build_figshare_targets.py
build_openneuro_targets.py
build_osf_targets.py
build_physionet_targets.py
build_reuse_targets.py
build_site.py
build_sparc_targets.py
[... 124 more lines not kept]
```

Result: no output.

**Agent**

The clean run passed (38 and 24 minutes). Now comparing its numbers with what I wrote.

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/vs.py <<'E'
import json,re,os,base64,difflib
T=os.environ['TMPDIR']
def dev(p):
    o={}
    for b in re.split(r'\n===  ',open(p).read()):
        m=re.match(r'(?:===  )?(c\w+) .*\n',b)
        if m: o[m[1]]=re.sub(r'\n--- \d+ s\n*(total.*)?\s*$','',b[m.end():]).strip()
    return o
for f,d in (('task_fmri',dev(T+'/task_b.txt')),('cognition_and_resting_state',{**dev(T+'/cog_b.txt')})):
    for c in json.load(open(f'executed/fajardo-valdez-2024/{f}.ipynb'))['cells']:
        if c['cell_type']!='code': continue
        t=''.join(''.join(o.get('text','')) for o in c['outputs'] if o['output_type']=='stream').strip()
        if c['id'] in d and d[c['id']]!=t:
            df=[l for l in difflib.unified_diff(d[c['id']].splitlines(),t.splitlines(),n=0,lineterm='') if not l.startswith(('---','+++','@@'))]
            print('##',f[:4],c['id'],len(df)); print('\n'.join(x[:230] for x in df[:8]))
        if c['id'] in('c075','c078','c081','c082b') and f[0]=='c':
            print('\n'.join(l[:330] for l in t.splitlines() if '5000 perm' in l or c['id']!='c078'and'I.HIPP' in l or c['id']=='c082b' or 'controls > TLE smallest p 0.0' in l))
        for i,o in enumerate(c['outputs']):
            if 'image/png' in o.get('data',{}): open(f"{T}/figs/x-{f[:4]}-{c['id']}.png",'wb').write(base64.b64decode(o['data']['image/png']))
E
python3 $TMPDIR/vs.py | head -c 24000; python tools/entry.py check entries/fajardo-valdez-2024 | tail -5; sed -n 1,10p transcripts/fajardo-valdez-2024/verifier-1-report.md; grep -n "S2\b\|fwhm" entries/fajardo-valdez-2024/tle_task.py | head; date -u
```

**Agent calls Bash**

```bash
cd  sleep 6; executed/fajardo-valdez-2024/.venv/bin/python - <<'E'
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, os
T=os.environ['TMPDIR']+'/figs/'
fs=['x-cogn-'+c+'.png' for c in('c025b','c027','c031','c075','c078','c081','c082b','c047','c067')]
fs=[f for f in fs if os.path.exists(T+f)]; print(fs)
fig,ax=plt.subplots(3,3,figsize=(24,22))
for a in ax.ravel(): a.axis('off')
for a,f in zip(ax.ravel(),fs): a.imshow(plt.imread(T+f)); a.set_title(f)
plt.tight_layout(); plt.savefig(T+'../m2.png',dpi=75)
E
```

```
## task c001 2
-62 task runs processed; 0 min
+62 task runs processed; 20 min
## task c004 2
-6 models at the group level; 2 min since the start
+6 models at the group level; 22 min since the start
## task c009 0

## task c020 0

## task c030 2
-ran in 6 min
+ran in 24 min
## cogn c006 2
-events files: 63 | sets of columns: {('onset', 'duration', 'trial_type')} | rows: {36} | values of trial_type: {'Test', 'Coding', 'Retention'}
+events files: 63 | sets of columns: {('onset', 'duration', 'trial_type')} | rows: {36} | values of trial_type: {'Coding', 'Test', 'Retention'}
## cogn c010 0

## cogn c024 2
-53 resting runs processed; 0 min since the start
[... 68 more lines not kept]
```

```
['x-cogn-c025b.png', 'x-cogn-c027.png', 'x-cogn-c031.png', 'x-cogn-c075.png', 'x-cogn-c078.png', 'x-cogn-c081.png', 'x-cogn-c082b.png', 'x-cogn-c047.png', 'x-cogn-c067.png']
```

**Agent**

Every printed result in the clean run matches the development numbers the text uses. Last: one wording fix in the record, and a look at the resting-state figures.

**Agent calls Bash**

```bash
cd  python3 - <<'E'
p='attempts/fajardo-valdez-2024-01.yaml'; t=open(p).read()
def q(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
q("The entry without its conclusions, in its state before this revision, with its own run of both notebooks. Report","Round 1, of the entry as it was before this revision, without its conclusions. Where a criterion leaves a detail open the verifier took the best outcome under any reading it allows. Its numbers are those of the earlier alignment of EPI to T1. Report")
q("The disagreement is over which reading decides, and both are shown.","The verifier takes the best outcome of any reading, and this record the plain reading. The disagreement stays, and both are shown.")
open(p,'w').write(t)
E
python tools/entry.py check entries/fajardo-valdez-2024 | tail -4; grep -n -i "rather\|—" attempts/fajardo-valdez-2024-01.yaml; git diff attempts | grep "^-  statement\|^-- kind" ; sed -n '/^- claim: fig6c-hippo/,/^- claim: acc/p;/^verifications/,/claim: fig2-mem/p' attempts/fajardo-valdez-2024-01.yaml | head -70; ls $TMPDIR/tle-anatomy* 2>/dev/null | wc -l; rm -f $TMPDIR/tle-anatomy-*; git status --short; date -u
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/m2.png"
}
```

```
0 error(s)
- claim: fig6c-hippocampal-seeds
  outcome: partially_reproduced
  notebook: cognition_and_resting_state.ipynb
  output: claim:fig6c-hippocampal-seeds
  notes: With the ipsilateral seed 44 voxels have controls > TLE, 26 of them in the contralateral
    hippocampus (smallest p 0.033). They are there under all five seeds of the generator, on the scale r
    and with Power's framewise displacement. The other direction fails (smallest p 0.20). The
    contralateral seed has no voxel in either direction (0.21 and 0.54). The two pipelines that filter
    and regress in one step have no controls > TLE voxel (0.145 and 0.105).
  deviations:
  - C-PAC, FSL and fMRIPrep are replaced by ANTs and code written for this attempt, because they cannot
    be installed with pip. Images go to the 2 mm MNI152NLin6Asym template.
  - Framewise displacement is taken as Jenkinson's and the band-pass filter follows the regression. The
    paper settles neither and says C-PAC was set with its default parameters with minimal adjustments
    (Methods, Resting-state fMRI preprocessing). Both are C-PAC's defaults in versions 1.1.0 and 1.2.0.
    The authors' matrices do not decide between this and Power's definition. The notebook shows every
    claim under three other combinations.
  - Permutations are 5000 for the main test, 500 for the scale r, for Power's framewise displacement and
    for four more seeds of the ipsilateral hippocampus, and 200 for the other seeds and pipelines, to
[... 41 more lines not kept]
```

Result: no output.

**Agent**

The revision for round 1 is finished. The clean run with `tools/entry.py all` passed: 38 and 24 minutes, 0 errors in the checks, and its results match every conclusion. Nothing is committed.

The 37 claims now stand at 4 reproduced, 10 partially reproduced, 15 not reproduced and 8 blocked because data are missing.

## Errors found and fixed
- **Alignment:** a per-run check the verifier asked for showed the functional images 1 to 3 mm too low against the T1 in most runs. A second alignment pass fixed this and shifted many resting and task numbers.
- **Seed maps:** my submitted cluster-enhancement (TFCE) code had a sorting error that produced single "significant" voxels. One of them had decided the insula claim.
- **D1 contrast:** corrected as the verifier described.

## Outcomes that changed

| Claim | Before | Now | Verifier |
|---|---|---|---|
| `fig3-nbs-dmn-decrease` | partial | not reproduced | reproduced |
| `fig4a-sign-within-between` | reproduced | partial | reproduced |
| `inter-hippocampal-fc-delayed-memory` | reproduced | partial | reproduced |
| `pcc-cpos-fc-negative-in-tle` | not reproduced | partial | partial |
| `fig6c-insula-seeds` | partial | not reproduced | not reproduced |
| `fig6c-hippocampal-seeds` | not reproduced | partial | not reproduced |
| `fig5b-retention-activation` | blocked | reproduced | reproduced |
| `fig5c-iprg-iins-lower-in-tle` | blocked | partial | reproduced |
| `contralateral-frontal-operculum-greater` | blocked | not reproduced | not reproduced |
| `fig5c-controls-greater-everywhere` | blocked | reproduced, fragile | reproduced, fragile |
| `fig6a-bold-score-correlation` | blocked | partial | not reproduced |
| `fig6b-bold-score-group-interaction` | blocked | not reproduced | not reproduced |
| `fig6b-positive-in-tle-only` | blocked | not reproduced | not reproduced |

Six outcomes differ from the verifier's, and the record gives the reason for each:
- **Four follow from the corrected images or code:** the two Figure 4 claims, the hippocampal seeds and `fig5c-iprg-iins`.
- **`fig6a`:** this follows from the reading the verifier asked me to add.
- **`fig3-nbs-dmn-decrease`:** this is the one to look at in round 2. The component has p = 0.068 over the whole matrix, which the criterion calls the plain reading, but passes within the DMN alone. I kept the plain reading.

## Added
- **Alignment and data checks:** left/right and alignment checks, event timing, and a map of the voxels tested.
- **Motion:** sensitivity checks for the Figure 5C group differences.
- **Extra readings:** every resting-state claim under all four pipelines, the region-level interaction, and the BOLD-first model.
- **Reasons and findings:** C-PAC's defaults as the reason for the main pipeline, and a finding that the C-PAC version the paper names has no release tag.

## Not done in full
- **Seed-map permutations:** the main maps have the 5000 the criterion asks for. To stay within the time, the `r` scale and Power's framewise displacement have 500, and the other variants 200 to 500. For the insula seeds I also ran those two at 5000 in development, with the same outcome.
- **Load and error regressors:** these cannot be built from the files, so the task results remain an approximation of the paper's model.

## End of run

97 turns, 282 minutes, $12.71 at API prices, result: success.
