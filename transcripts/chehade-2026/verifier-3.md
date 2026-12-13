# chehade-2026 · verifier-3 · run 49075173290

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls -la; ls paper; ls docs 2>/dev/null
```

```
Exit code 2
total 464
drwxr-xr-x 6 runner runner    4096 Dec 13 06:42 .
drwxr-xr-x 8 runner runner    4096 Dec 13 06:42 ..
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 13 06:06 .bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 13 06:06 .bashrc
drwxr-xr-x 5 runner runner    4096 Dec 13 06:42 .claude
-rw-r--r-- 1 runner runner       0 Dec 13 06:42 .env
-rw-r--r-- 1 runner runner       0 Dec 13 06:42 .env.development
-rw-r--r-- 1 runner runner       0 Dec 13 06:42 .env.development.local
-rw-r--r-- 1 runner runner       0 Dec 13 06:42 .env.local
-rw-r--r-- 1 runner runner       0 Dec 13 06:42 .env.production
-rw-r--r-- 1 runner runner       0 Dec 13 06:42 .env.production.local
-rw-r--r-- 1 runner runner       0 Dec 13 06:42 .env.test
-rw-r--r-- 1 runner runner       0 Dec 13 06:42 .env.test.local
drwx------ 2 runner runner    4096 Dec 13 06:42 .git
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 13 06:06 .gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 13 06:06 .github
-rw-r--r-- 1 runner runner       0 Dec 13 06:42 .gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 13 06:06 .idea
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
cd  head -40 chehade-2026.yaml; echo ----; head -60 chehade-2026-01.yaml; grep -n "proposed" chehade-2026-01.yaml
```

```
# Claims for Chehade, Berezhnoi, Somavarapu, Wang, Jiang, Chen, Risk, Wichmann & Chu (2026),
# "Emergence of Task-Related Motor Cortical Dysfunction in Mice with Progressive Parkinsonism",
# bioRxiv preprint, doi:10.64898/2026.05.29.728524, tested on DANDI:002042.
#
# Provenance: written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
# 2026-12-12, protocol pilot-20 (docs/protocol.md, Reader).
#
# Text read: the bioRxiv preprint, version 1, as served by PubMed Central (PMC13252005, flattened
# JATS, paper/10.64898-2026.05.29.728524.txt): main text, Material and Methods, figure legends.
# Supplement 1 (Key Resource Table, xlsx) and Supplement 2 (Supplementary Figure legends 1 to 7,
# docx) are in the same text file. No PDF was supplied; the figures themselves were not seen, so
# what a panel shows is taken from the text, the legends and the Source Data Table.
#
# The legends point to a "Source Data Table" for "Detailed numbers and statistics". It and the
# code are in the paper's Zenodo deposit. The Key Resource Table cites doi:10.5281/zenodo.20213678
# (published 2026); the Data and code availability statement cites doi:10.5281/zenodo.18295485,
# which now resolves to a later version (doi:10.5281/zenodo.24798336, 2026-12-03) made for a
# revised manuscript with another title. Version 20213678, the one contemporary with this text,
# was read. From it were read Readme.docx, "MATLAB codes.zip" (rusboost.m,
# cohen_kappa_within_group.mlx, spectral_clustering_allages.mlx,
[... 91 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 60,560p chehade-2026-01.yaml
```

```
<persisted-output>
Output too large (32.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/08803d98-3fac-4e69-a94c-0519a2bc0549/tool-results/bvbin6h8q.txt

Preview (first 2KB):
- claim: fig2jk-rusboost-decodes-reaches
  outcome: reproduced
  notebook: reproduce_chehade_2026.ipynb
  output: claim:fig2jk-rusboost-decodes-reaches
  notes: 94 of 103 sessions had enough reach frames for a fit. Real F1 exceeds the per-cell shuffled F1
    at all 8 group and age contrasts (BH p < 0.0001 each); mean real F1 0.35 to 0.41 (control) and 0.20
    to 0.31 (MitoPark), shuffled 0.02 to 0.09; real above shuffled in all 94 sessions. The codes row shuffle
    and the CSp cohort alone give 8 of 8 as well. MitoPark F1 is below the papers 0.38 to 0.45. The random
    frame-level holdout of rusboost.m lets autocorrelated neighbouring frames fall on both sides of the
    split, which the criterion keeps.
  deviations:
  - RUSBoost reimplemented in Python (undersampling, trees of 21 leaves, 100 cycles, learning rate 0.1);
    a cycle with weighted error of 0.5 or more ends training. MATLAB's fitcensemble is not available.
  - Run under the claim's seed only; the four further seeds the protocol asks for did not fit the time
    limit of the run.
  - IT cohort labels come from the subset of reaches in Zenodo record 24798336 (reaches more than about
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 860,1100p chehade-2026-01.yaml; cat round-2-report.md
```

```
reviewed: Round 2. The full executed notebook of the round-1 revision (re-run on the verifier's runner,
    16.3 min), the helper module chehade.py, the claims file, the attempt record with its conclusions,
    and the paper. Its report is transcripts/chehade-2026/verifier-2-report.md.
  results:
  - claim: fig1-14wk-similar
    agrees: true
    outcome: blocked
    reason: 'Blocked outcomes, fig1 (two claims): agree.'
    response: No change. Finding 4 now gives the Source Data totals of the sessions without a usable reach
      file, printed in the notebook.
  - claim: fig1-reaching-declines
    agrees: true
    outcome: blocked
    reason: As fig1-14wk-similar.
    response: No change.
  - claim: fig2jk-rusboost-decodes-reaches
    agrees: true
    outcome: reproduced
    reason: One of the 30 outcomes the report agrees with; its Result cell matches the printed numbers
      (report, sections 1 and 2).
[... 321 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "claim: " chehade-2026-01.yaml | head -40; sed -n 95,140p chehade-2026-01.yaml; sed -n 395,520p chehade-2026-01.yaml
```

```
37:- claim: fig1-14wk-similar
49:- claim: fig1-reaching-declines
60:- claim: fig2jk-rusboost-decodes-reaches
79:- claim: fig2m-reach-epoch-duration
92:- claim: fig2n-nonreach-event-frequency
136:- claim: fig2o-reach-event-frequency
157:- claim: supp2bc-event-auc-unchanged
173:- claim: fig3cg-nonreach-subtypes-unchanged
184:- claim: fig3d-csp-reach-frequency-declines
200:- claim: fig3h-it-reach-frequency-unchanged
209:- claim: supp2dg-subtype-auc-unchanged
219:- claim: supp3-pairwise-correlation-unchanged
241:- claim: fig4d-fewer-modulated-pyramidal
267:- claim: fig4e-up-modulation-magnitude
280:- claim: fig4f-down-modulation-magnitude
292:- claim: fig4g-up-variability
303:- claim: fig4h-down-variability
313:- claim: fig4l-csp-fewer-modulated
325:- claim: supp4-csp-modulation-magnitude-ns
337:- claim: supp4-csp-variability-not-robust
[... 192 more lines not kept]
```

**Agent**

Now the claims file entries for these three.

**Agent calls Bash**

```bash
cd  for c in fig2n-nonreach-event-frequency fig7a-reach-decoding-accurate supp6a-weight-variability-no-difference; do n=$(grep -n "id: $c" chehade-2026.yaml | cut -d: -f1); sed -n "${n},$((n+45))p" chehade-2026.yaml; echo =====; done; grep -c "^- id:\|^  - id:" chehade-2026.yaml; grep -c "^- claim:" chehade-2026-01.yaml
```

```
- id: fig2n-nonreach-event-frequency
  statement: During non-reach epochs the frequency of Ca2+ events of M1 pyramidal neurons was
    lower in MitoPark mice than in controls (significant group effect), by 12%, 11%, 10% and 20%
    at 14, 16, 18 and 20 weeks.
  source: Figure 2N; Results, Decreased cortical neuronal activity during progressive
    Parkinsonism, paragraph 5
  quote: We found a significant group effect in the frequency of Ca 2+ events (p = 0.0003).
    Specifically, the frequency of spontaneous Ca 2+ events decreased by 12% at 14 weeks, 11% at
    16 weeks, 10% at 18 weeks, and 20% at 20 weeks in MitoPark mice compared with age-matched
    littermate controls
  statistics:
  - about: group effect, model without interaction (the group by age interaction was not
      significant)
    test: linear mixed-effects model, fixed effects for group and age, random intercepts for mouse
      and for age nested within mouse
    p: 0.0003
  expected:
  - quantity: reduction at 14 weeks
    value: 12
    tolerance: 1.2
[... 123 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -i "percentage\|model-estimated\|reduction" chehade-2026.yaml | head -30
```

```
130:#   - Percent reductions are read as 100 x (1 - MitoPark mean / control mean) of the per-cell values
131:#     at an age; the Source Data Table's group means reproduce the printed percentages this way
132:#     (for example 2.22 and 1.96 events/min at 14 weeks, non-reach, give 12%). The model-estimated
244:  - quantity: reduction at 14 weeks
248:  - quantity: reduction at 16 weeks
252:  - quantity: reduction at 18 weeks
256:  - quantity: reduction at 20 weeks
265:    MitoPark lower and the four reductions are within tolerance under one reading of the
266:    percentage (opening comment); partially reproduced when the group effect holds and at least
267:    two reductions are within tolerance. The Source Data Table also gives BH-adjusted age
272:    18 and 20 weeks, a larger reduction than in non-reach epochs.
276:    which was associated with a 15% reduction in Ca 2+ events at 14 weeks, 16% at 16 weeks, 20% at
284:  - quantity: reduction at 14 weeks
288:  - quantity: reduction at 16 weeks
292:  - quantity: reduction at 18 weeks
296:  - quantity: reduction at 20 weeks
301:    effect has p < 0.05 with MitoPark lower and the four reductions are within tolerance under one
303:    with non-reach epochs ("more pronounced") is reported as the difference of the reductions at
341:    the frequency of Ca 2+ events, with reductions of 22%, 45%, and 88% at 16-, 18, and 20-weeks
352:  - quantity: reduction at 16 weeks
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 100,140p chehade-2026.yaml
```

```
# labels is the author's to find. The paper also deposited raw cell traces, cell properties (green
# and red channel status), timestamped reaches and TH images on Zenodo
# (doi:10.5281/zenodo.20213678); these are the paper's own data. Claims that need only the TH images
# are data elsewhere.
#
# Method details used by many claims, from the Methods unless said:
#   - Reach and non-reach epochs. Non-reach epochs are periods of at least 30 s with no reach; the
#     rest of the session is reach epochs.
#   - Ca2+ events (IDEAS). Denoise each CNMF-E trace with the IDEAS deconvolution workflow (pixel
#     noise by the median method, noise frequency range 0.25 to 0.5); remove the baseline by
#     subtracting a 200-bin sliding median with a 5-frame sliding average; an event is a local
#     maximum more than 2 SD above baseline, at least 10 frames wide above 2 SD, at least 10 frames
#     after the previous event. Frequency (events per min) and AUC per cell per epoch type. Outliers
#     are removed by the median absolute deviation before the statistics; the cut-off is not given
#     (open; readings 3 scaled MADs, as in MATLAB isoutlier, and 2.5 and 3.5 as variants).
#   - Peri-event classification (IDEAS peri-event workflow). Isolated reaches are reaches not
#     preceded by another reach within 2 s; the first reach of a bout is the event, at the
#     annotated grasp onset. Denoised traces; statistical window -1 to +1 s; null distribution from
#     1000 random shuffles of the event times; significance 0.05; categories up, down and
#     non-modulated. The quantity the workflow tests against the shuffles is not stated (open;
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'EOF'
import json
nb=json.load(open('reproduce_chehade_2026.ipynb'))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    print(i,c['cell_type'],repr(s[:110]))
EOF
```

```
0 markdown "# Reproducing Chehade et al. (2026) on DANDI:002042 and the paper's Zenodo deposit\n\nPaper: Chehade, Berezhnoi,"
1 code 'import os\nfor v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):\n    os.environ[v] = "1"  # '
2 markdown '## Sources: the files read and their checksums'
3 code 'import requests\nfor rec in (C.ZENODO_RECORD, 23734033, C.ZENODO_LATEST):  # 23734033: the version the dandiset'
4 markdown "## The dataset on DANDI\n\nEvery asset's metadata and the shape of its one acquisition, read by streaming."
5 code 'assets = C.dandi_assets()\nwith ThreadPoolExecutor(12) as ex:\n    dandi = pd.DataFrame(list(ex.map(C.dandi_sess'
6 code '# What one file holds: every group and dataset (the first asset).\nimport h5py, remfile\ns3 = requests.head(f"ht'
7 markdown "## The paper's Zenodo deposit\n\nThe traces, cell labels and reach times are on Zenodo. Mouse table, cell lists "
8 code 'mice = C.load_mice().set_index("mouse")\nmice["grp"] = mice["group"].map({"control": "ctl", "MitoPark": "mp"})\n'
9 code '# Record 20213678: reach files that hold the same 10 times.\nfirst = {k: (len(v), round(v[0], 4) if len(v) else'
10 code "# The newest version's reach files hold a subset: reaches more than about 1 s after the previous one.\nrows = ["
11 markdown '### Linking the deposit to the DANDI files\n\nThe Zenodo files are named `<age>w_<mouse>`; the DANDI files by su'
12 markdown '## Main pass over the sessions\n\nEach trace file is streamed from Zenodo once (about 2.3 GB in all), reduced to'
13 code 'def reach_source(k):\n    if k in reach_v1 and k not in same:\n        return np.sort(reach_v1[k]), "all (202136'
14 code 'S = pd.DataFrame({f"{k[0]}w_{k[1]}": {kk: v for kk, v in d.items() if kk not in ("red", "nan_where")}\n        '
15 code '# DANDI session labels against the subject metadata\nlab = dandi[["subject", "age", "session_id", "path"]].copy'
16 code '# Clock check: the share of modulated cells at the true reach times against reaches mo
[... 74 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'EOF'
import json
nb=json.load(open('reproduce_chehade_2026.ipynb'))
def out(c):
    r=[]
    for o in c.get('outputs',[]):
        if 'text' in o: r.append(''.join(o['text']))
        elif 'data' in o and 'text/plain' in o['data']: r.append(''.join(o['data']['text/plain']))
    return '\n'.join(r)
for i in (30,31,32,33):
    c=nb['cells'][i]
    print(f"===== CELL {i}\n"+''.join(c['source']))
    if c['cell_type']=='code': print("----- OUTPUT\n"+out(c))
EOF
```

```
===== CELL 30
## Ca2+ event frequency and AUC (fig2n, fig2o, supp2bc, fig3cg, fig3d, fig3h, supp2dg)

Events by the IDEAS rule on the raw CNMF-E traces (helper `detect_events`), with the 2-SD threshold
under both readings: the noise SD of the trace (CaImAn GetSn, as the IDEAS deconvolution) and the SD
of the baseline-subtracted trace, which is adopted where the two disagree. Outliers removed by 3
scaled MADs within each group and age (2.5 and 3.5 as variants). Percent reduction = 100 x (1 -
MitoPark mean / control mean), from per-cell means and from the model's estimated means (claims
file, opening comment). Mixed models by REML with Satterthwaite df (helper `LMM`).
===== CELL 31
def clean(df, col, k=3.0, by=("group", "age")):
    keep = df.groupby(list(by))[col].transform(lambda v: pd.Series(C.mad_keep(v.to_numpy(), k), index=v.index))
    return df[keep.astype(bool) & df[col].notna()]

def reductions(df, col):
    """Reading 1 of a percentage: per-cell means (claims, opening comment)."""
    m = df.groupby(["age", "group"])[col].mean().unstack()
    return (100 * (1 - m.mp / m.ctl)).round(1)

def model_reductions(res):
[... 148 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'EOF'
import json
nb=json.load(open('reproduce_chehade_2026.ipynb'))
def out(c):
    r=[]
    for o in c.get('outputs',[]):
        if 'text' in o: r.append(''.join(o['text']))
        elif 'data' in o and 'text/plain' in o['data']: r.append(''.join(o['data']['text/plain']))
    return '\n'.join(r)
for i in (76,77,78,79):
    c=nb['cells'][i]
    print(f"===== CELL {i}\n"+''.join(c['source']))
    if c['cell_type']=='code': print("----- OUTPUT\n"+out(c))
EOF
```

```
===== CELL 76
## Logistic regression (fig7a, fig7b, supp6a, fig7c)

Per session: isolated-reach segments against the same number of random non-overlapping 2-s
segments without reaching, drawn (a) in non-reach epochs, (b) anywhere else. In both, a
non-reach segment may not overlap the 2-s window of any reach, isolated or not ("periods
without reaching"). Sessions with fewer than 5 isolated reaches are left out; the mouse
exclusion variant also leaves out every session of a mouse that has such a session.

The Firth fit (helper `chehade.firth_logit`) halves each Newton step until the penalised
log-likelihood does not decrease, as R logistf. The routine the round-2 notebook used had no
step halving and did not converge; the next cell compares the two on three sessions.
===== CELL 77
# The Firth fits on three sessions: the routine of the round-2 notebook (Newton steps capped at 10,
# no step halving, linear predictor clipped at +-30, 1000 iterations) against chehade.firth_logit,
# which halves steps until the penalised log-likelihood does not decrease, as R logistf. Each is run
# on the session's segments (non-reach reading b, the claim's seed) and on the same segments moved
# by 1e-9, about the size of a difference in floating-point rounding between machines.
def firth_previous(X, y, max_iter=1000, tol=1e-6):
    Xc = np.column_stack([np.ones(len(X)), X])
[... 155 more lines not kept]
```

**Agent**

Checking the helper's Firth fit and the per-session pipeline behind fig7a.

**Agent calls Bash**

```bash
cd  grep -n "^def \|^class " chehade.py | head -80
```

```
41:def zenodo_record():
46:def _open(key):
51:def _zip(key):
55:def _session_key(name):
60:def load_mice():
68:def load_reaches():
79:def load_cell_lists():
95:def _range(url, a, b):
106:def _member_bytes(url, info, pool):
120:def iter_traces(only=None):
151:def dandi_assets():
161:def dandi_session(asset):
189:def epochs(reach_times, t_end):
206:def isolated(reach_times, gap=2.0):
217:def noise_sd(x, lo=0.25, hi=0.5):
231:def baselines(tr):
238:def detect_events(trace, sd_mode="noise", base=None):
280:def epoch_mask(t, spans):
287:def mad_keep(v, k=3.0):
304:def peri_ideas(x, events, rng, n_shuffle=1000, alpha=0.05):
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 483,592p chehade.py; grep -n "logit\|stab\|weight" chehade.py | sed -n 1,60p
```

```
def firth_logit(X, y, max_iter=5000, tol=1e-6):
    """Logistic regression with the Jeffreys-prior (Firth) penalty, as fitglm with
    'LikelihoodPenalty','jeffreys-prior' (binomial_logistic_regression.mlx). X without intercept.
    Newton steps on the penalised score, capped at 5 and halved until the penalised
    log-likelihood does not decrease (as R logistf), until the largest step is below tol and
    the penalised log-likelihood changes by less than tol / 100. Returns the coefficients and
    whether the fit converged."""
    from scipy.special import expit
    Xc = np.column_stack([np.ones(len(X)), X])

    def pen(b):
        eta = Xc @ b
        p = expit(eta)
        W = p * (1 - p)
        I = Xc.T @ (Xc * W[:, None])
        return np.sum(y * eta - np.logaddexp(0, eta)) + 0.5 * np.linalg.slogdet(I)[1], p, W, I

    b = np.zeros(Xc.shape[1])
    f, p, W, I = pen(b)
    for _ in range(max_iter):
[... 101 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'EOF'
import json
nb=json.load(open('reproduce_chehade_2026.ipynb'))
def out(c):
    r=[]
    for o in c.get('outputs',[]):
        if 'text' in o: r.append(''.join(o['text']))
        elif 'data' in o and 'text/plain' in o['data']: r.append(''.join(o['data']['text/plain']))
    return '\n'.join(r)
for i in (84,85):
    c=nb['cells'][i]
    print(f"===== CELL {i}\n"+''.join(c['source']))
    if c['cell_type']=='code': print("----- OUTPUT\n"+out(c))
EOF
sed -n 690,725p chehade.py
```

```
===== CELL 84
lab_of = {(a, m, c): l for a, m, c, l in zip(cl.age, cl.mouse, cl.cell, cl.cluster)}
for reading in ("b", "a"):
    sw = []
    for k, r in results.items():
        v = r.get("logit", {}).get((reading, 0))
        if not v:
            continue
        W = v["weights"]  # folds x cells x 40
        labs = np.array([lab_of.get((k[0], k[1], j), 0) for j in range(W.shape[1])])
        per = [W[:, labs == c, :].mean(1).std(0, ddof=1).mean() for c in range(1, 8) if (labs == c).any()]
        sw.append(dict(mouse=k[1], age=k[0], group=mice.loc[k[1], "grp"], sd=np.mean(per)))
    sw = pd.DataFrame(sw)
    sw["y"] = np.log(sw.sd)
    res = C.lmm(sw, "y", "C(group) * C(age)", nested=False)
    ac = C.age_contrasts(res, "group", "mp")
    print("non-reach reading", reading)
    print(sw.groupby(["age", "group"]).sd.agg(["mean", "count"]).unstack().round(5))
    print(ac.round(4).to_string())
----- OUTPUT
[... 66 more lines not kept]
```

**Agent**

# Round-3 verification report: chehade-2026-01

The claims file has 32 claims and the attempt record has 32 outcomes. Three outcomes carry a `proposed` change: fig2n-nonreach-event-frequency, fig7a-reach-decoding-accurate and supp6a-weight-variability-no-difference. I agree with all three. Cell indices are 0-based positions in the re-executed notebook.

| Claim | Proposed outcome | Agree | My outcome if different | Reason |
|---|---|---|---|---|
| fig2n-nonreach-event-frequency | partially_reproduced (assumed) | Yes | | **Cell 32, adopted trace SD, 3 MADs.** The interaction is not significant (p = 0.13), so the criterion takes the group effect from the additive model. That effect is -0.150 events/min, p = 0.0024, MitoPark lower, so the effect holds. The additive model's means give reductions of 9.7, 10.0, 10.2 and 10.0%. Two of these are within tolerance: 16 weeks (11 ± 1.1) and 18 weeks (10 ± 1.0). The cell prints "2 of 4", and I checked the tolerance test in cell 31 (`abs(r - e) <= 0.1 * e`).<br><br>**Was the reading chosen to get the result?** I raised this reading in round 2. The claims file's opening comment allows "model-estimated means" as a second reading without naming the model. The criterion accepts "one reading of the percentage", so the rule is applied as written.<br><br>**Independent support.** The trace SD at 2.5 MADs meets the partial rule from per-cell means too (11.3 and 10.4% at 14 and 16 weeks, cell 32). So the outcome does not depend on the additive-model reading alone.<br><br>**Caveat.** The additive model has no interaction, so its reductions are almost the same at every age (about 10%). Its two matches come from that structure and say nothing about the age pattern. The paper's 20% at 20 weeks is matched under no reading of the trace SD (15.9, 16.4, 10.0).<br><br>Under the noise SD the group effect fails (p = 0.080). The outcome therefore rests on the trace SD and on this reading, and `assumed` is correct. |
| fig7a-reach-decoding-accurate | reproduced | Yes | | **Fit convergence, cell 77.** The round-2 Firth routine converged in 0 of 5 folds on three sessions. Moving the segments by 1e-9 changed its balanced accuracy, from 0.510 to 0.492 and from 0.300 to 0.350. The corrected fit (`chehade.firth_logit`, step halving on the penalised log-likelihood) converges in 5 of 5 folds there and gives the same value after the perturbation.<br><br>**Main pass, cell 78.** 799 of 800 folds converge. I checked `logistic_session` in the helper: PCA is fitted on the training fold only, and balanced accuracy is scored on the held-out fold, so the test folds do not leak into the fit.<br><br>**Criterion.** It needs a group mean of at least 0.675 at every age in both groups. Cell 78 prints "every group mean at least 0.675: True" under all four combinations of non-reach reading and exclusion, with means from 0.820 to 0.903.<br><br>**Was a choice made to get the result?** No. The readings agree, so the outcome does not depend on one.<br><br>**What remains.** The means are above the Source Data's 0.75 to 0.83. The criterion sets only a floor, so this does not affect the outcome. The run used only the claim's seed, which the deviations already record. |
| supp6a-weight-variability-no-difference | not_reproduced (assumed) | Yes | | **Cell 84, non-reach reading (b).** Log SD of the cluster weights across folds is lower in MitoPark mice at 16 and 18 weeks, BH p 0.0312 at both (14 weeks 0.68, 20 weeks 0.097).<br><br>**Criterion.** "Not reproduced when any [contrast] does" have adjusted p < 0.05. Applied as written, this gives not reproduced. The per-mouse SD in cell 84 follows the criterion's steps in order:<br>1. Weight of each cluster per fold and time point.<br>2. SD across the 5 folds.<br>3. Mean over time.<br>4. Mean over clusters.<br><br>**Was the reading chosen to get the result?** Reading (b) was adopted in round 2 for an unrelated reason: under (a), 19 sessions cannot supply enough segments (cell 78). At that time it gave reproduced for this claim, so it was not chosen to reach not reproduced.<br><br>**Under reading (a)** no contrast is significant (18 weeks BH p = 0.0504). So the outcome rests on reading (b), and `assumed` is correct. The paper's Source Data also gives adjusted p = 0.002 at 18 weeks, which supports this outcome.<br><br>**Caveats.**<br>- The 0.031 values use Satterthwaite df in place of Kenward-Roger, and only the claim's seed was run.<br>- The weights are not normalised. MitoPark SDs are about five times smaller (0.00028 to 0.00070 against 0.00175 to 0.00303). Part of that gap may come from the size of the weights, for example cell count and number of PCs, and not from stability as such. The claims file's measure does not normalise either, so this is a property of the measure as written and does not change the outcome. |

I found no place where the claims file misreads the paper for these three claims.

## End of run

15 turns, 1 minutes, $0.72 at API prices, result: success.
