# oosterwijk-2017 · verifier-1 · run 53066560692

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f | grep -v '^./.claude' | xargs ls -la; cat *.yaml *.yml *claims* 2>/dev/null | head -400
```

```
<persisted-output>
Output too large (29.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/bd21d8ef-121a-48a9-8a83-0e3dca027386/tool-results/b2h3z02px.txt

Preview (first 2KB):
crw-rw-rw- 1 nobody nogroup   1, 3 Jan  1 01:04 ./.bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Jan  1 01:04 ./.bashrc
-rw-r--r-- 1 runner runner       0 Jan  1 02:19 ./.env
-rw-r--r-- 1 runner runner       0 Jan  1 02:19 ./.env.development
-rw-r--r-- 1 runner runner       0 Jan  1 02:19 ./.env.development.local
-rw-r--r-- 1 runner runner       0 Jan  1 02:19 ./.env.local
-rw-r--r-- 1 runner runner       0 Jan  1 02:19 ./.env.production
-rw-r--r-- 1 runner runner       0 Jan  1 02:19 ./.env.production.local
-rw-r--r-- 1 runner runner       0 Jan  1 02:19 ./.env.test
-rw-r--r-- 1 runner runner       0 Jan  1 02:19 ./.env.test.local
crw-rw-rw- 1 nobody nogroup   1, 3 Jan  1 01:04 ./.gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Jan  1 01:04 ./.github
-rw-r--r-- 1 runner runner       0 Jan  1 02:19 ./.gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Jan  1 01:04 ./.idea
crw-rw-rw- 1 nobody nogroup   1, 3 Jan  1 01:04 ./.mcp.json
-rw-r--r-- 1 runner runner       0 Jan  1 02:19 ./.npmrc
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper docs . | grep -v '^c' | grep -v ' 0 Jan'; head -c 24000 oosterwijk-2017.yaml
```

```
ls: cannot access 'docs': No such file or directory
.:
total 1188
drwxr-xr-x 6 runner runner    4096 Jan  1 02:19 .
drwxr-xr-x 8 runner runner    4096 Jan  1 02:19 ..
drwxr-xr-x 5 runner runner    4096 Jan  1 02:19 .claude
drwx------ 2 runner runner    4096 Jan  1 02:19 .git
drwxr-xr-x 3 runner runner    4096 Jan  1 02:19 node_modules
-rw-r--r-- 1 runner runner   62876 Jan  1 02:00 oosterwijk-2017.yaml
-rw-r--r-- 1 runner runner   67602 Jan  1 02:00 optimization_set.ipynb
drwxr-xr-x 2 runner runner    4096 Jan  1 02:19 paper
-rw-r--r-- 1 runner runner   43283 Jan  1 02:00 sharedstates.py
-rw-r--r-- 1 runner runner  746698 Jan  1 02:00 standard_space_maps.ipynb
-rw-r--r-- 1 runner runner  260910 Jan  1 02:00 within_subject_decoding.ipynb

paper:
total 632
drwxr-xr-x 2 runner runner   4096 Jan  1 02:19 .
drwxr-xr-x 6 runner runner   4096 Jan  1 02:19 ..
-rw-r--r-- 1 runner runner 589487 Jan  1 02:19 10.1093-scan-nsx037.supp-nsx037_supp.docx
[... 332 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 24500 paper/*.txt
```

**Agent calls Bash**

```bash
tail -c +24500 paper/*.txt
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E' > $TMPDIR/nb.txt
import json
n=json.load(open('optimization_set.ipynb'))
for i,c in enumerate(n['cells']):
    print(f"\n##### [{i}] {c['cell_type']}"); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        print('--- out'); print(''.join(o.get('text',[])) if 'text' in o else str({k:(''.join(v) if k.startswith('text') else '<img>') for k,v in o.get('data',{}).items()}) + str(o.get('evalue','')))
E
wc -c $TMPDIR/nb.txt; head -c 28000 $TMPDIR/nb.txt
```

```
57351 /tmp/claude-1001/nb.txt

##### [0] markdown
# Shared states (Oosterwijk et al. 2017): the optimization set

This notebook tests the claims on the 13 optimization sessions (Supplementary Figures 2 and 3).

Paper: Oosterwijk, Snoek, Rotteveel, Barrett and Scholte (2017), Shared states: using MVPA to test neural overlap between self-focused emotion imagery and other-focused emotion
understanding, Social Cognitive and Affective Neuroscience, doi:10.1093/scan/nsx037.

Dataset: `openneuro:ds002547/1.1.0`, doi:10.18112/openneuro.ds002547.v1.1.0. The paper cites no version. 1.1.0 is the most recent published snapshot, and it holds the fMRIPrep output this
analysis starts from. Files are read anonymously into memory at the address of their version. The `id` of each file read is printed in the second code cell.

The claims file (`claims/oosterwijk-2017.yaml`) was written from the article text of PubMed Central (PMC5490677), its supplement, and the authors' code: lukassnoek/SharedStates at 8be60c7c
and lukassnoek/skbold at 8f791d72. Labels such as O1 and V1 (open details and variants) are those of its opening comment.

| Claim | Status | Where |
|---|---|---|
| `fig3-self-above-chance` | tested | `within_subject_decoding.ipynb` |
| `fig3-self-precision-values` | tested | `within_subject_decoding.ipynb` |
[... 221 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +23990 oosterwijk-2017.yaml | head -c 20000
```

```
chance)
  criterion: The shared method, self-analysis, mean of the three class precisions per subject. "Well above"
    is not defined and no per-subject test is reported. Reproduced when every subject scores above 0.374,
    the lowest printed score (0.415) less 10%; partially reproduced when every subject is above 0.333. Each
    subject's own permutation p is reported.
- id: tables3-no-session-effect
  statement: Cross-analysis scores do not differ between subjects whose validation session was their first
    and those for whom it was their second.
  source: Supplementary Table 3, note
  quote: there is no significant difference between the OF classification scores for subjects who participated
    in the experiment for the first or second time (“Session” column in table; t(18) = 1.73, p = 0.10)
  statistics:
  - test: independent t-test
    statistic: t(18) = 1.73
    p: 0.1
    n: 13 subjects in session 1, 7 in session 2
  criterion: A claim of absence. Per-subject mean precision in the cross-analysis by the shared method;
    two-sided independent t-test with equal variances (ttest_ind in check_session_confound.ipynb, df 18),
    session 1 (13 subjects in Supplementary Table 3) against session 2 (7 subjects), at 0.05. Reproduced when
    p is 0.05 or more, not reproduced when it is below. The difference in means and its 95% interval are given
[... 302 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +43990 oosterwijk-2017.yaml
```

```
.5%) and situation trials (90.0%).
  source: Supplementary Figure 1, right panel and legend; Discussion, paragraph 2
  quote: In the OF-task (right panel) however, a one-way ANOVA indicated that success-rates differed significantly
    between classes, F(2, 17) = 17.74, p < 0.001. Follow-up pairwise comparisons (Bonferroni corrected, two
    tailed) revealed that interoception-trials (M = 74.00, SE = 2.10) were significantly less successful (p
    < 0.001) than both action-trials (M = 85.50, SE = 1.85) and situation trials (M = 90.00, SE = 1.92)
  expected:
  - quantity: mean success rate in the OF-task, action
    value: 85.5
    tolerance: 1.85
    unit: '%'
  - quantity: mean success rate in the OF-task, interoception
    value: 74.0
    tolerance: 2.1
    unit: '%'
  - quantity: mean success rate in the OF-task, situation
    value: 90.0
    tolerance: 1.92
    unit: '%'
  statistics:
[... 221 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/d.py <<'E'
import json,sys,re
n=json.load(open(sys.argv[1]))
for i,c in enumerate(n['cells']):
    print(f"\n##### [{i}] {c['cell_type']}"); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[])) if 'text' in o else str({k:(''.join(v) if k=='text/plain' else '<x>') for k,v in o.get('data',{}).items()})+str(o.get('evalue',''))
        t='\n'.join(l for l in t.split('\n') if not re.match(r'^(MD5E|SHA256E|[0-9a-f]{40} )',l))
        print('--- out'); print(t)
E
for f in optimization_set within_subject_decoding standard_space_maps; do python3 $TMPDIR/d.py $f.ipynb > $TMPDIR/$f.txt; done; wc -c $TMPDIR/*.txt; tail -n +75 $TMPDIR/optimization_set.txt
```

```
57351 /tmp/claude-1001/nb.txt
 20348 /tmp/claude-1001/optimization_set.txt
 61643 /tmp/claude-1001/standard_space_maps.txt
 66668 /tmp/claude-1001/within_subject_decoding.txt
206010 total
def files_read(sub, ses):
    keep = re.compile(rf"({sub}/{ses}/func/.*(_bold\.nii\.gz|_bold\.json|_events\.tsv)|derivatives/fmriprep/{sub}/{ses}/func/.*(space-T1w_desc-preproc_bold\.nii\.gz|"
                      rf"space-T1w_desc-brain_mask\.nii\.gz|space-T1w_boldref\.nii\.gz|desc-confounds_regressors\.tsv)|derivatives/fmriprep/{sub}/anat/{sub}_from-T1w_to-MNI152NLin2009cAsym_mode-image_xfm\.h5)$")
    return [n for n in files if keep.match(n)]

used = ["participants.tsv"] + sorted({n for s, ses in optimization.items() for n in files_read(s, ses)})
print(len(used), "files")
for n in used:
    print(files[n]["id"], n)
--- out
287 files


##### [3] code
# Every analysis of this notebook, one subject a job. Settings: iterations.
[... 175 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 22000 sharedstates.py
```

```
"""Loading, single-trial and condition GLMs, spatial normalization, MVPA and group statistics for
OpenNeuro ds002547 (SharedStates), snapshot 1.1.0, as used by Oosterwijk et al. (2017),
doi:10.1093/scan/nsx037.

Where the parameters come from. "Header" is the opening comment of claims/oosterwijk-2017.yaml, which cites the
paper and its code.

- Motion correction: already applied in the deposited fMRIPrep 1.5.8 output (FSL MCFLIRT, the paper's tool),
  derivatives/fmriprep, space-T1w, on the functional grid of 3 x 3 x 3.3 mm. The paper used native functional
  space. fMRIPrep also applied a fieldmap-less distortion correction, which the paper does not mention.
- Slice timing correction: Methods, Preprocessing and single-trial modeling. fMRIPrep was run without it
  (code/run_fmriprep.sh, --ignore slicetiming), so it is done here, after motion correction as in FSL, to the middle
  of the TR. The slice a voxel was acquired in is found by a rigid registration of the run's
  T1w-space reference to the first volume of the raw run, whose sidecar gives SliceTiming.
- Smoothing: Gaussian, 5 mm FWHM (Methods), normalized inside the brain mask.
- Response: FSL's canonical double gamma (Methods, "double gamma"; lags 6 and 16 s, SDs 2.449 and 4 s, ratio 6).
- High-pass filter: FSL's Gaussian-weighted running line, sigma = cutoff / (2 TR). Reading O1 (Header).
- Prewhitening: FILM's scheme (Woolrich et al. 2001), a Tukey-tapered autocorrelation of the residuals with
  M = sqrt(T). Standard choice for speed: voxels are grouped in 30 bins of lag-1 autocorrelation, and each
  bin uses its mean autocorrelation.
[... 450 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +22000 sharedstates.py
```

```
re(cv > 1e-8, cv, 1))
        out = np.zeros(len(self.s), "f4")
        for i, j in ((0, 1), (0, 2), (1, 2)):
            d = m[i] - m[j]
            out += np.abs((d - d.mean(dtype="f8")) / d.std(dtype="f8")).astype("f4")
        return out / 3

    def scaled(self, sel, V=None):
        V = self.V if V is None else V
        return (V[sel] - self.mean[sel, None]) / self.sd[sel, None]


def svc(K, y, rs, tol=1e-3):
    """scikit-learn's SVC: linear (kernel given), C = 1, one-vs-one, probability output, otherwise default (Methods)."""
    return SVC(kernel="precomputed", C=1.0, probability=True, tol=tol, random_state=rs).fit(K, y)


def confusion(P, y):
    """Raw confusion matrix (true x predicted) by soft voting. P: trials x 3 summed probabilities. A trial never drawn for
    testing is left out (mvp_results.py, compute_score)."""
[... 364 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 24000 $TMPDIR/within_subject_decoding.txt
```

```
##### [0] markdown
# Shared states (Oosterwijk et al. 2017): decoding within subjects, validation set

This notebook tests the self-analysis, the cross-analysis and the other-to-self analysis (Figure 3, Supplementary Figures 5 to 7, Supplementary Table 3), and holds the checks of the dataset's description.

Paper: Oosterwijk, Snoek, Rotteveel, Barrett and Scholte (2017), Shared states: using MVPA to test neural overlap between self-focused emotion imagery and other-focused emotion
understanding, Social Cognitive and Affective Neuroscience, doi:10.1093/scan/nsx037.

Dataset: `openneuro:ds002547/1.1.0`, doi:10.18112/openneuro.ds002547.v1.1.0. The paper cites no version. 1.1.0 is the most recent published snapshot, and it holds the fMRIPrep output this
analysis starts from. Files are read anonymously into memory at the address of their version. The `id` of each file read is printed in the second code cell.

The claims file (`claims/oosterwijk-2017.yaml`) was written from the article text of PubMed Central (PMC5490677), its supplement, and the authors' code: lukassnoek/SharedStates at 8be60c7c
and lukassnoek/skbold at 8f791d72. Labels such as O1 and V1 (open details and variants) are those of its opening comment.

| Claim | Status | Where |
|---|---|---|
| `fig3-self-above-chance` | tested | this notebook |
| `fig3-self-precision-values` | tested | this notebook |
| `fig3-cross-above-chance` | tested | this notebook |
| `fig3-cross-precision-values` | tested | this notebook |
[... 328 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +24000 $TMPDIR/within_subject_decoding.txt | head -c 22000
```

```
e code"] = p_value(v1[w], null[S.MAIN][w], f)
    if f is prec:
        rows["V2, undefined left undefined"] = p_value(main[w][0], null[S.MAIN][w], f, np.nan)
    rows[f"V3, labels shuffled once ({v3[w].shape[1]} permutations)"] = p_value(main[w][0], v3[w], f)
    for k, p in rows.items():
        s = [int((p[list(claim)] < .05 / m).sum()) for m in (3, 6)]
        print(f"{k:58s} p {fmt(p, 4)}   classes below 0.05/3: {s[0]}, below 0.05/6: {s[1]}")
    return rows
q = above("self")
q0 = prec(null[S.MAIN]["self"]).mean(0)
print("observed", fmt(prec(main["self"][0]).mean(0)), " largest of the permuted means", fmt(q0.max(0)), " distance from the permuted mean in SDs", fmt((prec(main["self"][0]).mean(0) - q0.mean(0)) / q0.std(0), 1))
print("subjects with precision above 1/3, by class:", (prec(main["self"][0]) > 1 / 3).sum(0), "of 20")
--- out
reading a: 100 s, no confounds (500 permutations)          p 0.0000 0.0000 0.0000   classes below 0.05/3: 3, below 0.05/6: 3
reading O1 b: no high-pass (60 permutations)               p 0.0000 0.0000 0.0000   classes below 0.05/3: 3, below 0.05/6: 3
reading O2 b: motion (60 permutations)                     p 0.0000 0.0000 0.0000   classes below 0.05/3: 3, below 0.05/6: 3
reading O2 c: derivatives (60 permutations)                p 0.0000 0.0000 0.0000   classes below 0.05/3: 3, below 0.05/6: 3
main, seed +0 (500 permutations)                           p 0.0000 0.0000 0.0000   classes below 0.05/3: 3, below 0.05/6: 3
main, seed +1000 (500 permutations)                        p 0.0000 0.0000 0.0000   classes below 0.05/3: 3, below 0.05/6: 3
main, seed +2000 (500 permutations)                        p 0.0000 0.0000 0.0000   classes below 0.05/3: 3, below 0.05/6: 3
[... 249 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +46000 $TMPDIR/within_subject_decoding.txt
```

```
nds   r = 0.41, 95% interval -0.04 to 0.72, p = 0.071  -> reproduced
reading O1 b: no high-pass       r = 0.34, 95% interval -0.12 to 0.68, p = 0.138  -> reproduced
reading O2 b: motion             r = 0.65, 95% interval 0.29 to 0.85, p = 0.002  -> not reproduced
reading O2 c: derivatives        r = 0.53, 95% interval 0.11 to 0.79, p = 0.017  -> not reproduced
V1, order of the code            r = 0.48, 95% interval 0.04 to 0.76, p = 0.033  -> not reproduced
Spearman, main: SignificanceResult(statistic=np.float64(0.40451127819548865), pvalue=np.float64(0.07688442544807972))
Self histogram, six bins: [1 3 4 5 4 3] edges [0.309 0.397 0.484 0.572 0.659 0.746 0.834]
Cross histogram, six bins: [2 4 1 7 4 2] edges [0.3   0.381 0.463 0.544 0.626 0.707 0.789]

--- out
{'image/png': '<x>', 'text/plain': '<Figure size 1100x300 with 3 Axes>'}

##### [34] markdown
## figs6-cross-scores-two-groups

> The distribution of precision-scores in the cross-analysis, on the other hand, appears to be bimodal, with one group of subjects having scores around chance level
> (0.333) while another group of subjects clearly scores above chance level

##### [35] code
def dip(x):
[... 232 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 24000 $TMPDIR/standard_space_maps.txt
```

```
##### [0] markdown
# Shared states (Oosterwijk et al. 2017): maps in standard space and decoding between subjects

This notebook tests the univariate contrasts (Figure 5), the classifier weights (Figure 4) and the condition-average decoding (Supplementary Figure 8).

Paper: Oosterwijk, Snoek, Rotteveel, Barrett and Scholte (2017), Shared states: using MVPA to test neural overlap between self-focused emotion imagery and other-focused emotion
understanding, Social Cognitive and Affective Neuroscience, doi:10.1093/scan/nsx037.

Dataset: `openneuro:ds002547/1.1.0`, doi:10.18112/openneuro.ds002547.v1.1.0. The paper cites no version. 1.1.0 is the most recent published snapshot, and it holds the fMRIPrep output this
analysis starts from. Files are read anonymously into memory at the address of their version. The `id` of each file read is printed in the second code cell.

The claims file (`claims/oosterwijk-2017.yaml`) was written from the article text of PubMed Central (PMC5490677), its supplement, and the authors' code: lukassnoek/SharedStates at 8be60c7c
and lukassnoek/skbold at 8f791d72. Labels such as O1 and V1 (open details and variants) are those of its opening comment.

| Claim | Status | Where |
|---|---|---|
| `fig3-self-above-chance` | tested | `within_subject_decoding.ipynb` |
| `fig3-self-precision-values` | tested | `within_subject_decoding.ipynb` |
| `fig3-cross-above-chance` | tested | `within_subject_decoding.ipynb` |
| `fig3-cross-precision-values` | tested | `within_subject_decoding.ipynb` |
[... 351 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +24000 $TMPDIR/standard_space_maps.txt | head -c 19000
```

```
"self", "situation", x)[0] for x in ("action", "interoception"))
print(f"overlap of the two maps (Dice), first reading: {2 * (a & b).sum() / (a.sum() + b.sum()):.2f}")
--- out
a: 100 s, no confounds   nonlinear z > 2.7   present 12/13  missing ['hippocampus']  other labels present 6/33  voxels [14592, 10674]  smallest cluster [254, 252]  -> partially reproduced
    voxels by region: {'temporal pole': 859, 'STG/MTG': 619, 'IFG': 172, 'SFG': 583, 'frontal pole': 977, 'mPFC': 24, 'OFC': 235, 'precuneus': 535, 'PCC': 190, 'lOC': 451, 'fusiform': 165, 'hippocampus': 0, 'lingual': 385}

--- out
a: 100 s, no confounds   nonlinear z > 2.58  present 12/13  missing ['hippocampus']  other labels present 7/33  voxels [16713, 13320]  smallest cluster [308, 305]  -> partially reproduced

--- out
O1 b: no high-pass       nonlinear z > 2.7   present 12/13  missing ['hippocampus']  other labels present 7/33  voxels [14768, 11458]  smallest cluster [253, 243]  -> partially reproduced

--- out
O1 b: no high-pass       nonlinear z > 2.58  present 12/13  missing ['hippocampus']  other labels present 7/33  voxels [17107, 14379]  smallest cluster [307, 294]  -> partially reproduced

--- out
O2 b: motion             nonlinear z > 2.7   present 12/13  missing ['hippocampus']  other labels present 6/33  voxels [15245, 11022]  smallest cluster [248, 251]  -> partially reproduced

--- out
O2 b: motion             nonlinear z > 2.58  present 12/13  missing ['hippocampus']  other labels present 8/33  voxels [17568, 14240]  smallest cluster [300, 303]  -> partially reproduced
[... 294 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +43000 $TMPDIR/standard_space_maps.txt
```

```
.vstack([np.vstack(r["cond"][k][:2]) for r in R])
    return X, np.tile(np.arange(3), 40), np.vstack([r["cond"][k][2] for r in R]).T.copy(), np.tile(np.arange(3), 20)
X, y, Xo, yo = samples(S.MAIN)
folds = np.repeat(np.arange(20) // 2, 6)
print("samples:", X.shape, Xo.T.shape, " per fold and class:", np.bincount(folds * 3 + y).min(), "to", np.bincount(folds * 3 + y).max())
obs = dict(zip(("self", "cross"), S.condition_decoding(X, y, Xo, yo, folds)))
PER = [250, 40, 40, 40, 40]                                    # permutations in each of four pieces: 1000 under the first seed, 160 under the others
start = time.time()
Q = {}
for w in CID:                                                  # each claim has its own generator
    Q[w] = []
    for o, n in zip(S.OFFSETS, PER):
        P = Parallel(4)(delayed(S.condition_permutations)(X, y, Xo, yo, CID[w], o, c, n) for c in range(4))
        Q[w].append(np.concatenate([p[0 if w == "self" else 1] for p in P]))
print("permutations:", {w: [len(q) for q in v] for w, v in Q.items()}, round((time.time() - start) / 60, 1), "min")
fmt = lambda x, n=3: " ".join(f"{v:.{n}f}" for v in np.atleast_1d(x))
SC = {"mean over folds": lambda C, f: f(C).mean(-2), "summed counts": lambda C, f: f(C.sum(-3))}
g = np.random.default_rng(S.seed(CID["self"], 1))
shuffled = [dict(zip(("self", "cross"), S.condition_decoding(X, y, Xo, yo, S.shuffled_folds(y, g)))) for _ in range(20)]
others = {k: dict(zip(("self", "cross"), S.condition_decoding(*samples(k), folds))) for k in S.READINGS}
[... 203 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/dl; cd $TMPDIR/dl; cat > ../q.py <<'E'
import requests,json,collections,re
q='{snapshot(datasetId:"ds002547",tag:"1.1.0"){readme files(recursive:true){filename size annexed directory id urls}}}'
r=requests.post("https://openneuro.org/crn/graphql",json={"query":q},timeout=300).json()
s=r["data"]["snapshot"]; f=[x for x in s["files"] if not x["directory"]]
json.dump(f,open("files.json","w")); print(s["readme"]); print(len(f))
print(sorted({re.sub(r'\d+','#',x["filename"]) for x in f if not x["filename"].startswith("derivatives")})[:60])
c=collections.Counter("/".join(x["filename"].split("/")[:2]) for x in f if x["filename"].startswith("derivatives")); print(c)
d={x["filename"]:x for x in f}
for n in d:
    if n in("participants.tsv","participants.json","dataset_description.json","CHANGES") or (n.startswith("code/") and d[n]["size"]<2e4) or n=="sub-01/ses-1/func/sub-01_ses-1_task-self_run-1_bold.json":
        print("=====",n); print(requests.get(d[n]["urls"][0]).text[:5000])
E
python3 -I ../q.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/dl/../q.py", line 1, in <module>
    import requests,json,collections,re
ModuleNotFoundError: No module named 'requests'
```

**Agent calls Bash**

```bash
cd $TMPDIR; mkdir -p docx; cd docx; unzip -qo ~/work/_temp/work/paper/*.docx; cat > ../x.py <<'E'
import re
x=open("word/document.xml",encoding="utf8").read()
x=re.sub(r'</w:tc>',' | ',x); x=re.sub(r'</w:tr>','\n',x); x=re.sub(r'</w:p>','\n',x)
t=re.sub(r'<[^>]+>','',x); t=re.sub(r'\n \| ',' | ',t); open("../supp.txt","w").write(t)
E
python3 -I ../x.py; cd ..; wc supp.txt; grep -n -i -E "high-?pass|motion|derivative|filter|Table 3|Table S3|MNI|weights|permut|ICA|prewhit" supp.txt | cut -c1-900; grep -n -A45 -i "table 3" supp.txt | cut -c1-600 | tail -120
```

Result: not kept, because it reads the paper's text.

**Agent**

The claims, helper and notebook outputs are read. Next I'm checking the archive's README and file list, because they may settle details the notebook leaves open.

**Agent calls Bash**

```bash
cd $TMPDIR/dl; cat > ../q.py <<'E'
import urllib.request as u,json,collections,re
def g(x): return u.urlopen(x,timeout=120).read().decode("utf8","replace")
q='{snapshot(datasetId:"ds002547",tag:"1.1.0"){readme files(recursive:true){filename size annexed directory id urls}}}'
r=json.loads(u.urlopen(u.Request("https://openneuro.org/crn/graphql",json.dumps({"query":q}).encode(),{"content-type":"application/json"}),timeout=300).read())
s=r["data"]["snapshot"]; f=[x for x in s["files"] if not x["directory"]]
json.dump(f,open("files.json","w")); print(s["readme"]); print(len(f))
print(sorted({re.sub(r'\d+','#',x["filename"]) for x in f if not x["filename"].startswith("derivatives")})[:60])
c=collections.Counter("/".join(x["filename"].split("/")[:2]) for x in f if x["filename"].startswith("derivatives")); print(c)
d={x["filename"]:x for x in f}
for n in d:
    if n in("participants.tsv","participants.json","dataset_description.json","CHANGES") or (n.startswith("code/") and d[n]["size"]<2e4) or n=="sub-01/ses-1/func/sub-01_ses-1_task-self_run-1_bold.json":
        print("=====",n); print(g(d[n]["urls"][0])[:5000])
E
python3 -I ../q.py
```

```
This 3T fMRI dataset belongs to the article "Shared states: using MVPA to test neural overlap between self-focused emotion imagery and other-focused emotion understanding" (https://academic.oup.com/scan/article/12/7/1025/3798709).

## Contents
Each subject contains one or two sessions. In case a subject contains two sessions, one session was used to explore preprocessing and analysis hyperparameters (optimization session), and the other session was used to apply these hyperparameters (validation session). Only the results from the validation set were reported in the corresponding article. The `participants.tsv` file contains a column ("validation_session") indicating which session was used for validation.

Each subject contains a single T1-weighted anatomical scan, which was usually obtained in the first session, and several BOLD-fMRI scans. Each session contained two runs of the "self" task and one run of the "other" task. Both the self- and other-task contained trials of one of three conditions: "action", "interoception", and "situation". The onset, duration, and trial-type of these trials are logged in the corresponding `*_events.tsv` files. Note that the other-task additionally contains an event, "cue", which represents the 4-second cue ("HOW", "WHAT", or "WHY") which was meant to instruct the participant to focus on the action-/interoception-/situation-related expression of emotion (we included a single regressor modelling these cue-events in our original analyses).

In addition, most fMRI runs in addition contain an associated physiology file (`*physio.tsv.gz`) with respiratory and cardiac traces as well as volume onset markers (converted using the "scanphyslog2bids" package; https://github.com/lukassnoek/scanphyslog2bids). This data was not used in the original analyses, but are included for completeness.

## Anonymity
In accordance with regulations from the University of Amsterdam, several precautions for participant anonymity were taken.
1. The informed con
[... 357 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; python3 -c "
for m in 'numpy scipy sklearn nibabel pandas h5py isal requests'.split():
    try: __import__(m); print(m,'ok')
    except Exception as e: print(m,'no')"
python3 --version
mkdir -p repo; cd repo; curl -sL https://codeload.github.com/lukassnoek/SharedStates/tar.gz/8be60c7cfe271ec3bbbcaa73b5a1da704feab1b7 -o r.tgz && tar tzf r.tgz | grep -v -E "nii|png" | head -80
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; for u in https://git.fmrib.ox.ac.uk/fsl/cluster/-/raw/master/smoothest.cc https://raw.githubusercontent.com/freesurfer/freesurfer/dev/fsl_rigid_register/x; do curl -s -m 40 -o sm.cc -w "%{http_code} $u\n" $u; done; grep -n -i -E "interpolate|dof|lut\[" sm.cc | head -60
```

```
200 https://git.fmrib.ox.ac.uk/fsl/cluster/-/raw/master/smoothest.cc
404 https://raw.githubusercontent.com/freesurfer/freesurfer/dev/fsl_rigid_register/x
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; head -c 300 sm.cc; curl -sL -m 60 -o sm.cc -w "%{http_code}\n" https://git.fmrib.ox.ac.uk/fsl/cluster/-/raw/master/smoothest.cc; grep -c "" sm.cc; 
R=repo/r.tgz; cd repo; tar xzf r.tgz --wildcards '*ORIGINAL_ANALYSES/main*' '*EXTRA*' '*README.md'; cd S*; cat README.md | head -60; M=ANALYSES/ORIGINAL_ANALYSES/main; cat $M/main.py $M/permute_main_analysis.py $M/transform_glm2mvpa.py; python3 - <<'E'
import json
n=json.load(open('ANALYSES/ORIGINAL_ANALYSES/main/statistics_main_analysis.ipynb'))
for i,c in enumerate(n['cells']):
    s=''.join(c['source'])
    if any(k in s.lower() for k in('weight','bias')): print('##',i,c['cell_type'],s[:3500])
E
```

**Agent calls Bash**

```bash
cd $TMPDIR; python3 -m venv v && v/bin/pip -q install numpy scipy scikit-learn nibabel pandas h5py isal requests 2>&1 | tail -3; v/bin/python -c "import sklearn,numpy;print(sklearn.__version__,numpy.__version__)"
```

Result: the fetched text is not kept.

```
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/v/bin/python3 -m pip install --upgrade pip
1.10.0 2.6.0
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; grep -n -i -E "interpolate|dof|lut\[1[5-9]|lut\[2|dLh" sm.cc | head -40
cat > t1.py <<'E'
import sys; sys.path.insert(0,'
import numpy as np, itertools
from scipy import stats
import sharedstates as S
# 13th 'y' subject sensitivity, seed+0 scores of cell 37
t="""01 1 1 .559;02 1 1 .640;03 1 0 .632;04 1 0 .663;05 1 0 .789;06 2 1 .384;07 2 1 .560;08 2 1 .300;09 1 0 .577;12 1 0 .422;13 1 1 .605;15 1 1 .613;16 1 0 .595;17 1 1 .441;19 2 1 .591;20 2 1 .541;22 1 0 .640;23 2 1 .436;24 1 0 .715;26 2 1 .340"""
a=[x.split() for x in t.split(";")]; c=np.array([float(x[3]) for x in a]); o=np.array([x[2]=='1' for x in a])
print("12/8",stats.ttest_ind(c[~o],c[o]).pvalue)
for i in np.nonzero(~o)[0]:
    q=o.copy(); q[i]=True; print(a[i][0],round(stats.ttest_ind(c[~q],c[q]).pvalue,4))
# slice timing
n=300;rng=np.random.default_rng(0); tt=np.arange(n)
f=lambda x: np.sin(2*np.pi*x/23)+.5*np.cos(2*np.pi*x/9+1)+.01*x
sh=np.array([-.45,0,.3],'f4'); Y=np.stack([f(tt)]*3).astype('f4'); O=S.shift_time(Y,sh)
print("shift err",[float(np.abs(O[i]-f(tt+sh[i]))[10:-10].max()) for i in range(3)])
# glm null: t sd with AR1 noise; contrasts
ev=[(8*i+4,6) for i in range(70)]; rng.shuffle(ev); X=S.regressors([( [e[0] for e in ev[k::3]],[6]*len(ev[k::3])) for k in range(3)],n)
E=rng.normal(size=(6000,n+50)); 
for k in range(1,n+50): E[:,k]+=.4*E[:,k-1]
b=np.array([2,0,-1.]); Y=(E[:,50:]+X@b*1.0).astype('f4')
cc,v=S.glm(Y,X,S.highpass(n,100),S.CON); z=cc/np.sqrt(v)
print("glm cope",cc.mean(1).round(3)," null t sd",z[1].std().round(3))
# flame null and REML check
y=rng.normal(size=(20,20000))*np.sqrt(1+.5); vv=np.full_like(y,.5)*rng.uniform(.5,1.5,size=y.shape)
y=rng.normal(size=y.shape)*np.sqrt(1+vv); z,_=S.flame1(y,vv); print("flame null P(z>2.7)",(z>2.7).mean(),"expect",stats.norm.sf(2.7),"sd",z.std())
E
cat > t2.py <<'E'
import sys; sys.path.insert(0,'
import numpy as np
import sharedstates as S
from sklearn.svm import SVC
rng=np.random.default_rng(1)
# weights vs sklearn coef_
X=rng.normal(size=(108,50)); y=np.repeat([0,1,2],36); X[y==1,:5]+=.7
m=SVC(kernel="precomputed",C=1.).fit(X@X.T,y); l=SVC(kernel="linear",C=1.).fit(X,y)
print("ovo weights diff",np.abs(S.ovo_weights(m,X.T)-l.coef_).max())
# leakage: null data, self & cross accuracy
r=[]
ys=np.repeat([0,1,2],40); yo=np.repeat([0,1,2],30)
for k in range(25):
    A=S.mvpa(rng.normal(size=(120,2000)),ys,rng.normal(size=(90,2000)),yo,60,rng)
    r.append([S.recall(A['self'][0]).mean(),S.recall(A['cross'][0]).mean(),S.precision(A['cross'][0]).mean()])
print("null self/cross recall, cross prec",np.mean(r,0),np.std(r,0)/5)
E
cat > t3.py <<'E'
import sys; sys.path.insert(0,'
import numpy as np
from scipy import ndimage
import sharedstates as S
rng=np.random.default_rng(2); mask=np.zeros((60,60,50),bool); mask[3:57,3:57,3:47]=1
fw=5.; n=20; fp=0; N=40; D=[]
for k in range(N):
    R=np.stack([ndimage.gaussian_filter(rng.normal(size=mask.shape),fw/2.3548) for _ in range(n)])[:,mask]; R/=R.std()
    z,e=S.flame1(R,np.full_like(R,1e-4)); d,f=S.smoothness(e,mask); M,c=S.clusters(z,mask,2.7,d); fp+=M.any(); D.append((*f,c))
print("FWHM est (true 5), min cluster",np.mean(D,0),"one-sided FWE",fp/N)
E
for t in t1 t2 t3; do OMP_NUM_THREADS=1 timeout 300 v/bin/python $t.py > $t.out 2>&1 & done; wait; tail -n 30 t1.out t2.out t3.out
```

**Agent calls Bash**

```bash
cd $TMPDIR/repo/S*/ANALYSES; cat EXTRA_ANALYSES/conditionaverage_decoding/conditionwise_mvpa.py EXTRA_ANALYSES/conditionaverage_decoding/make_conditionaverage_mvpa.py | head -150; cat EXTRA_ANALYSES/convert_fl_to_mni.py; python3 - <<'E'
import json
n=json.load(open('EXTRA_ANALYSES/session_confound/check_session_confound.ipynb'))
for c in n['cells']:
    print('##',''.join(c['source'])[:1500])
    for o in c.get('outputs',[]): print('->',(''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[])))[:2000])
E
```

**Agent calls Bash**

```bash
cd ~/work/_temp/work; grep -n -i -E "2009c|NLin6|FSL's MNI|template|fieldmap|assum|deviation|iterations" $TMPDIR/*_*.txt | grep -v -E "xfm|seed \+" | cut -c1-500; grep -n -i "2009c" sharedstates.py; python3 -I - <<'E'
import json,os,re
f=json.load(open(os.environ.get('TMPDIR','/tmp')+'/dl/files.json')); n=[x['filename'] for x in f]
print([x for x in n if re.search(r'beh|pheno|rating|success|questionn|\.log$|\.xlsx|\.csv$',x,re.I) and 'freesurfer' not in x][:20])
s=sorted({re.sub(r'sub-\d+|ses-\d|run-\d','#',x) for x in n if 'fmriprep/' in x and '/func/' in x}); print(s)
E
```

```
31:Option<float> dof(string("-d,--dof"), 100.0,
46:class Interpolate {
48:  Interpolate() {
52:    lut[14]  = 1.1000651; lut[15]  = 1.0913060; lut[16]  = 1.0839261;
53:    lut[17]  = 1.0776276; lut[18]  = 1.0721920; lut[19]  = 1.0674553;
54:    lut[20]  = 1.0632924; lut[25]  = 1.0483053; lut[30]  = 1.0390117;
57:    lut[100] = 1.0104851; lut[150] = 1.0068808; lut[200] = 1.0051200;
89:Interpolate interpolate;
157:  options.add(dof);
172:      (zstatname.set() && (residname.set() || dof.set())) ||
173:      (residname.set() && dof.unset()) ||
190:    cout << "dof = " << dof.value() << endl;
271:  double v = dof.value();	// v - degrees of freedom (nu)
318:  //   i.e. dLh = | Lambda |^(1/2)
322:  double dLh;
323:  if (usez) { dLh=pow(sigmasq[X]*sigmasq[Y]*sigmasq[Z], -0.5)*pow(8, -0.5); }
324:  else { dLh = pow(sigmasq[X]*sigmasq[Y], -0.5)*pow(4, -0.5); }
327:    cout << "DLH " << dLh << " voxels^-3 before correcting for temporal DOF" << endl;
329:  if(R.tsize() > 1) dLh *= SMOOTHEST::interpolate(v);
354:    cout << "DLH " << dLh << " voxels^-3" << endl;
[... 50 more lines not kept]
```

```
import os.path as op
import joblib
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.cross_validation import StratifiedKFold
from skbold.utils import MvpResultsClassification
from skbold.transformers import MeanEuclidean
from sklearn.svm import SVC

base_dir = '/media/lukas/data/SharedStates/RESULTS/MVPA/Validation/Condition_average_mvpa'
### ARGUMENTS ###

n_folds = 10
out_path = op.join(base_dir, 'self') # change 'self' to e.g. 'other' to do within other-decoding
clf = SVC(kernel='linear', C=1, class_weight='balanced')

mvp = joblib.load(op.join(base_dir, 'mvp_self.jl'))

pipe = Pipeline([('scaler', StandardScaler()),
                 ('ufs', MeanEuclidean(cutoff=2.3)),
[... 140 more lines not kept]
```

```
/tmp/claude-1001/optimization_set.txt:89:# Every analysis of this notebook, one subject a job. Settings: iterations.
/tmp/claude-1001/standard_space_maps.txt:92:# Every subject's maps, one subject a job. Settings: iterations behind the SVM weights.
/tmp/claude-1001/standard_space_maps.txt:135:nonlinear, (b) linear (the affine part of the same transform). O5, a fixed-effects average over the two SF runs, is an assumption. A region is present when one of its Harvard-Oxford masks
/tmp/claude-1001/standard_space_maps.txt:801:The t-value compares each voxel's absolute weight, averaged over iterations with its sign, with the same quantity from runs with permuted labels. The signed average of a permuted weight tends to zero as iterations are
/tmp/claude-1001/standard_space_maps.txt:802:added (its expected size falls with the square root of the number of iterations that selected the voxel), so this map depends on the number of iterations and not only through noise. The paper ran 100 000. Three versions are
/tmp/claude-1001/standard_space_maps.txt:803:shown: the permuted average as computed here; the same average scaled to 100 000 iterations, from the size of single permuted weights and the fraction of iterations that selected the voxel; and the scaling
/tmp/claude-1001/standard_space_maps.txt:804:formula at the iterations run here, which checks the formula. The second reading takes absolute values before averaging over iterations, where the number of iterations has no such effect.
/tmp/claude-1001/standard_space_maps.txt:825:for name, a, b, js in [("signed average, permuted average scaled to 100 000 iterations", "signed", "perm_100k", range(5)), ("signed average, permuted average as computed", "signed", "perm_signed", range(5)),
/tmp/claude-1001/standard_space_maps.txt:826:                       ("check: permuted average from the formula at the iterations run", "signed", "perm_formula", range(5)), ("second reading, absolute before averaging", "absolute", "perm_absolute", ra
[... 14 more lines not kept]
```

**Agent**

**Basis.** I read all three notebooks with their outputs, `sharedstates.py`, the claims file (33 claims), the paper and its supplement. I queried the OpenNeuro API for the file list, README and small metadata files. I also read the authors' linked code and FSL's `smoothest.cc`.

I ran these helper functions on synthetic data, and all behaved as intended:
- `shift_time`, `glm`, `flame1`, `smoothness`/`clusters` and `ovo_weights`.
- `mvpa` on pure noise: recall was about 0.35 (SE 0.01), so there is no sign of leakage.

Chance is 1/3 in both the paper and the notebook; the permuted means are 0.329–0.337.

"Reading (a)" means a 100 s high-pass filter with no confounds. Where the readings disagree I adopt (a), as the notebook does. The paper does not settle this choice.

Cell prefixes: W = `within_subject_decoding`, M = `standard_space_maps`, O = `optimization_set`.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| fig3-self-above-chance | reproduced | W19: no permuted mean reaches the observed one in any class, reading or variant. The observed values are 16–23 SD above the null. |
| fig3-self-precision-values | reproduced | W21: 0.576/0.567/0.660. All three are within tolerance under every seed and reading. |
| fig3-cross-above-chance | reproduced | W23: observed 0.559/0.549/0.548 against permuted maxima of 0.400/0.374/0.389. This holds under every reading. No subject has a class that is never predicted. |
| fig3-cross-precision-values | not_reproduced | W25: all three values are about 0.11 too high and outside tolerance under every seed and reading. |
| figs5-self-recall | reproduced | W27: all classes are significant and within tolerance under (a), motion and derivatives. Without a high-pass filter, action is 0.601 (limit 0.594), which gives partial. |
| figs5-cross-recall-action-situation | partially_reproduced | W29: both classes are significant. Situation matches, but action is 0.54–0.60 against 0.40 under every reading. |
| figs5-cross-interoception-rarely-predicted | partially_reproduced | W31: the order of predicted counts and recall below 1/3 hold. Recall (0.20–0.24 against 0.14) and the share called situation (0.41–0.48 against 0.59) miss. |
| figs6-self-cross-uncorrelated | not_reproduced | W33: under (a), r is 0.47–0.61 with p 0.004–0.038 in five seeds, but p = 0.071 in the 300-iteration run. Without a high-pass filter p = 0.138. Fragile. |
| figs6-cross-scores-two-groups | partially_reproduced | W35: 14–17 subjects are above 0.45, but only 1–2 are at or below 0.333 (at least 3 needed). With motion regressors there are none, which gives not reproduced. |
| tables3-all-subjects-above-chance-self | not_reproduced | W37: sub-08 scores 0.286–0.335 under (a), at or below 1/3 in four of six runs. Without a high-pass filter the lowest score is 0.425, which would reproduce it. |
| tables3-no-session-effect | not_reproduced | W39: difference +0.15 to +0.18, p 0.002–0.007 under (a). It is not significant without a high-pass filter (0.116) or with motion regressors (0.365). |
| tables3-no-optimization-set-effect | not_reproduced, low confidence | W41: p 0.019–0.035 under (a), but on the 12/8 split, which is not the criterion's (B1). The other three readings give p above 0.08. |
| figs7-other-to-self-precision | partially_reproduced | W43: all classes are significant. Situation (0.55–0.58 against 0.49) is always out of tolerance. |
| figs7-other-to-self-recall | partially_reproduced | W45: interoception is significant. Action is below chance (0.28, p = 0.9975), situation is significant when it should not be, and no value is within tolerance. |
| figs8-condition-average-self | reproduced | M34: with 1000 permutations all six scores are below 0.05/3 under both scorings, and 6 of 6 values match. One 160-permutation seed gives p = 0.0187 for action recall. |
| figs8-condition-average-cross | partially_reproduced | M36: action and situation are significant in both metrics. Interoception precision is also significant, and only 1 of 6 values matches. |
| figs3-optimization-self | reproduced | O9: 0.560/0.542/0.656, all p < 0.0001 and within tolerance. Only reading (a) was run (B4). |
| figs3-optimization-cross | partially_reproduced | O11: action and situation are significant and interoception is not. Action (0.505) and interoception (0.444) are outside tolerance. |
| figs2-optimal-parameters | not_reproduced, low confidence | O13: the run with most iterations matches 0 of 3 steps, so it fails whatever the untested ICA step gives. Margins are within Monte Carlo noise (B5). |
| figs1-self-success-no-difference | blocked (data_missing) | There are no success ratings in the snapshot. |
| figs1-other-success-interoception-lower | blocked (data_missing) | Same reason. |
| fig4-weight-regions | partially_reproduced, low confidence | M38: 11–14 of 16 regions, but only with a null extrapolated to 100 000 iterations. As computed it is 1/16, and the second reading gives 0/16 (B2). |
| fig5-self-action-vs-interoception | partially_reproduced | M9: 4/6; MFG and SFG are missing. Without a high-pass filter it is 0/6. |
| fig5-self-action-vs-situation | partially_reproduced | M11: 11/12. MFG has 11 voxels where 20 are needed. With motion regressors it is 12/12. |
| fig5-self-interoception-vs-action | partially_reproduced | M13: 3/4; the insula is missing under every reading. |
| fig5-self-interoception-vs-situation | reproduced | M15: 12/12 in 9 of 10 readings. ACC is missing once. |
| fig5-self-situation-vs-others | partially_reproduced | M17: 12/13; the hippocampus is missing under every reading. |
| fig5-other-action-vs-interoception | reproduced | M19: 10/10 in 9 of 10 readings. |
| fig5-other-action-vs-situation | reproduced | M21: 10/10 in 8 of 10 readings. The frontal pole is missing without a high-pass filter. |
| fig5-other-interoception-vs-action | reproduced | M23: left frontal pole has 934 voxels, and is present under every reading. There is an extra PCC/precuneus cluster that the paper does not list. |
| fig5-other-interoception-vs-situation | reproduced | M25: 7/7 under every reading. |
| fig5-other-situation-vs-others | partially_reproduced | M27: 10/11 under (a); mPFC is missing under every reading. |
| fig5-other-interoception-no-insula | reproduced, fragile | M29: no significant insula voxels at z > 2.7. At z > 2.58 the left insula has 82 (see B6). |

**Blocked claims, checked in the archive.** The snapshot has 13,343 files.
- `participants.tsv` has only sex, age and validation session.
- The events files have only onset, duration and trial type.
- There are no behavioural, phenotype, log or spreadsheet files, including under `derivatives/`, which holds fMRIPrep, FreeSurfer, MRIQC and physiology output.
- No part of either claim can be tested.

## B. Problems

1. **[affects a conclusion] W41, `tables3-no-optimization-set-effect`.** The criterion asks for 13 against 7, with 12 against 8 as a variant.
   - Only the variant is run. The text notes the mismatch but does not say that the criterion's test was skipped.
   - I used the rounded seed +0 scores in W37 and moved each of the eight possible subjects into the set in turn. p ranges from 0.003 to 0.17, and is below 0.05 for five of the eight.
   - The outcome therefore depends on which subject is the thirteenth.
   - The authors' repository prints age and sex per subject, which might settle it. I did not pursue that link, because the dataset README says identifiers were shuffled for anonymity.

2. **[affects a conclusion] M38 and `job_group`, `fig4-weight-regions`.** The partial outcome rests only on `perm_100k`, a formula that extrapolates the null to 100 000 iterations. The true weights stay at 400–1000 iterations.
   - Finite-iteration noise therefore remains in the true map but is removed from the null, which favours positive t-values.
   - The control "one permuted run in place of the true one, scaled null" compares `perm_100k` with itself. It gives t = 0.00 by construction and checks nothing.
   - The useful control is `perm2_signed` against `perm_100k`.
   - The occipital pole, the paper's second-largest region (1714 voxels), has 0 voxels.

3. **[affects a conclusion] `Warp`, `to_mni`, `atlas`; fig5 and fig4.** Maps are moved to MNI152NLin2009cAsym, fMRIPrep's template. They are then read with Harvard-Oxford, gray-matter and brain masks in FSL's MNI152 space.
   - These templates differ locally by up to a few millimetres.
   - The notebooks call both "MNI" and never state the mismatch.
   - Several outcomes turn on one region, for example MFG at 11 of 20 voxels (M11), the hippocampus (M17) and mPFC (M27).

4. **[affects a conclusion] O6, `job_optimization`, W43/W45, M34/M36.** The claims file says each reading of O1 and O2 is run.
   - For figs3, figs2 and figs7 only reading (a) is run. For figs8 the other readings have scores but no p-values.
   - O6 says the criteria do not ask for them, but the file's opening comment does.
   - It could matter for `figs3-optimization-self`. Dropping the high-pass filter raised situation precision by about 0.05 in the validation set (W15). Here situation is 0.656 with an upper limit of 0.671.

5. **[affects a conclusion] O3/O13, `figs2-optimal-parameters`.** The grid uses 120 iterations, and 25 for the other seeds, where the paper used 1000 or 5000.
   - The winning margins are 0.0001–0.010, and the best option changes with every seed.
   - Seeds give both "not" and "partially" reproduced, so the optimum is not resolved.
   - The ICA step was not run. This is disclosed.

6. **[affects a conclusion] `smoothness`, used by `clusters`.** The docstring says it follows FSL's `smoothest`, but it omits the degrees-of-freedom correction there, `dLh *= interpolate(dof)`, a factor of 1.067 at 19 df.
   - Critical cluster sizes are therefore about 5–6% too large.
   - This could flip `fig5-other-interoception-no-insula`. At z > 2.7 the left insula has 114 voxels before correction, the critical size is 213, and the cluster survives at 2.58.
   - It could also affect the 0/6 result in M9.

7. **[affects a conclusion] W15, W33, W37.** With 300–400 iterations instead of 100 000, runs of the same reading fall on both sides of the cut-off. This happens for `figs6-self-cross-uncorrelated` (p 0.004–0.071) and `tables3-all-subjects-above-chance-self` (sub-08, 0.286–0.335). The reduction is disclosed, but no run settles either claim.

8. **[does not affect a conclusion] W19, W23, W43.** p-values are printed as 0.0000 with 500, 400, 60 or 40 permutations. They should read as below 1/N. The printed "P < 0.001" cannot be checked with 500 or fewer. The distances from the null are large enough for the significance calls.

9. **[does not affect a conclusion] W19, V1.** The V1 scores are tested against the null of the main pipeline, not a V1 null.

10. **[does not affect a conclusion] `to_mni` with the gray-matter mask.** The mask (269,412 voxels) is larger than the MNI brain (228,453), so many features are constant zeros.
    - They enter the z-scoring across voxels and increase the number selected.
    - The authors' condition-average code also keeps zeros. In figs3 the T1w variant gives the same outcomes.
    - The notebooks do not mention it.

11. **[does not affect a conclusion] M32.** Folds follow file order to match the authors' code, but the README says subject identifiers were shuffled. These are not the authors' folds. The 20 random foldings do not change the picture.

12. **[does not affect a conclusion, as far as the outputs show] `load_run`.** fMRIPrep's fieldmap-less distortion correction is an addition to the paper's pipeline. It is stated only in the helper's docstring, not in the notebooks. Its effect on the high cross-analysis precision is unknown.

13. **[does not affect a conclusion] Claims file, opening comment.** It infers that both excluded subjects were tested once. In the dataset, the subject with an incomplete protocol (sub-21) has two sessions, and only 12 validation subjects have a second one. This is a conflict between Supplementary Table 3 and the archive. I found no misreading of the paper that changes a criterion.

## C. What I could not check

- **Thirteenth optimization-set subject.** Needed: the t-test for all eight possible 13/7 splits, under each seed and reading.
- **Whether the Figure 4 map reflects iteration mismatch.** Needed: the map of `perm2_signed` against `perm_100k`, or true and permuted weights both run at several larger iteration counts.
- **Effect of the template mismatch.** Needed: region counts after a 2009cAsym-to-FSL MNI152 transform, or with an atlas in 2009cAsym space.
- **Effect of the smoothness correction.** Needed: the size and p of the largest non-significant clusters, especially the one reaching the left insula in M29.
- **Convergence of the borderline claims.** Needed: runs with several thousand iterations for sub-08 and for the self/cross correlation, under each reading.
- **O1/O2 for figs3 and figs7.** Needed: the same tables under the other three readings, and permutation p-values for them in figs8.
- **Slice timing and normalization quality by subject.** I saw only summary correlations (0.934–0.973) and coverage counts. Overlays or per-subject values would allow a check.
- **Real data.** As instructed, I did not download the images or re-run the notebooks. The numbers above are the notebooks' own, except for the 13/7 sweep and the synthetic tests.

## End of run

27 turns, 5 minutes, $2.33 at API prices, result: success.
