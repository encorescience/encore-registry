# rockhill-2023 · verifier-1 · run 53206721153

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -size +0 | grep -v '/\.' | head -100 | xargs ls -la; find . -name "*claims*" | head -3 | xargs cat
```

```
-rw-r--r-- 1 runner runner   46373 Jan  1 23:46 ./bipolar_reference.ipynb
-rw-r--r-- 1 runner runner   64035 Jan  2 00:04 ./paper/10.1088-1741-2552-acae0a.txt
-rw-r--r-- 1 runner runner 2237474 Jan  1 23:46 ./reproduce_rockhill_2023.ipynb
-rw-r--r-- 1 runner runner   57984 Jan  1 23:46 ./rockhill-2023.yaml
-rw-r--r-- 1 runner runner   37463 Jan  1 23:46 ./seeg.py
```

**Agent calls Bash**

```bash
cat rockhill-2023.yaml
```

```
<persisted-output>
Output too large (56.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/7bedea40-040c-4e84-a70b-b4f7c8146ce1/tool-results/btok6jtk3.txt

Preview (first 2KB):
# Claims for Rockhill et al. (2023), J. Neural Eng., doi:10.1088/1741-2552/acae0a, "Stereo-EEG
# recordings extend known distributions of canonical movement-related oscillations", tested on
# OpenNeuro ds004473.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2027-01-01, protocol as stated in docs/protocol.md.
#
# Text read. The full text served by PubMed Central (PMC9976588, JATS, flattened), in
# paper/10.1088-1741-2552-acae0a.txt: abstract, Introduction, Methods, Results, Discussion,
# legends of Figures 1 to 11, Table 1, data and code statement. The text cites no supplement. No
# PDF was supplied, so the figures could not be looked at; values shown only in them (the mean
# accuracies in Figure 3, the accuracies in the titles of Figure 7, the contact counts in Figure
# 4d, the CSP values in Figure 6, the label table in Figure 10) are not known here.
#
# Code read. github.com/alexrockhill/EMU_analysis, the repository the paper links, at commit
# 588177d184948ffc2b6d454b3c2ce6986b6f64f1 (2023-05-23). It holds the BIDS conversion and the
# behavioral summary (-1_convert_to_bids.py), electrode localization and epoch rejection
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cat seeg.py
```

```
<persisted-output>
Output too large (36.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/7bedea40-040c-4e84-a70b-b4f7c8146ce1/tool-results/bp1xdwv1f.txt

Preview (first 2KB):
"""Loading and measures for the sEEG keypress data of OpenNeuro ds004473, snapshot 1.0.2.

Rockhill et al. (2023), J. Neural Eng., doi:10.1088/1741-2552/acae0a.

Files are read over HTTP at the addresses the snapshot lists, into memory; nothing is written to
disk. M1 to M13 and O1 to O7 are the numbered methods and open details in the opening comment of
claims/rockhill-2023.yaml, which cites the paper and its code for each.
Code: github.com/alexrockhill/EMU_analysis at commit 588177d184948ffc2b6d454b3c2ce6986b6f64f1.

Where the parameters come from:

- Channels, reference, epochs, frequencies, boxes, excluded contacts: M1, M3, M4, M10, O1, which
  take them from utils.load_raw, params.py and 4_plotting.py.
- Trials: M2. Trials with the wrong key or no key are dropped, as the Methods (Task) say. The
  published code keeps them, and the legend of Figure 1 also asks for a press "within the cue period";
  accuracies are computed for both of these as variants.
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/d.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
for i,c in enumerate(nb['cells']):
    print(f"\n=== [{i}] {c['cell_type']}"); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[])) or str(o.get('evalue',''))
        print('--- OUT', 'IMG' if 'image/png' in o.get('data',{}) else ''); print(t[:9000])
E
python3 $TMPDIR/d.py reproduce_rockhill_2023.ipynb > $TMPDIR/main.txt; python3 $TMPDIR/d.py bipolar_reference.ipynb > $TMPDIR/bip.txt; wc $TMPDIR/*.txt paper/*
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 29000 rockhill-2023.yaml
```

```
# Claims for Rockhill et al. (2023), J. Neural Eng., doi:10.1088/1741-2552/acae0a, "Stereo-EEG
# recordings extend known distributions of canonical movement-related oscillations", tested on
# OpenNeuro ds004473.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2027-01-01, protocol as stated in docs/protocol.md.
#
# Text read. The full text served by PubMed Central (PMC9976588, JATS, flattened), in
# paper/10.1088-1741-2552-acae0a.txt: abstract, Introduction, Methods, Results, Discussion,
# legends of Figures 1 to 11, Table 1, data and code statement. The text cites no supplement. No
# PDF was supplied, so the figures could not be looked at; values shown only in them (the mean
# accuracies in Figure 3, the accuracies in the titles of Figure 7, the contact counts in Figure
# 4d, the CSP values in Figure 6, the label table in Figure 10) are not known here.
#
# Code read. github.com/alexrockhill/EMU_analysis, the repository the paper links, at commit
# 588177d184948ffc2b6d454b3c2ce6986b6f64f1 (2023-05-23). It holds the BIDS conversion and the
# behavioral summary (-1_convert_to_bids.py), electrode localization and epoch rejection
# (1_preprocess.py), the CSP decoding (2_decoding.py), the SVM and cluster permutation analysis
# (3_PCA_SVM_classifier.py), all figures (4_plotting.py), shared functions (utils.py),
# parameters (params.py), power spectra (psds.py) and leftovers (scratch.py). Since the commit of
# 2022-11-29 (6d87f48), the last before 2023, the SVM and CSP scripts and params.py differ only
[... 378 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 rockhill-2023.yaml
```

```
quote: four patients were classified by alpha power, with one patient’s classification depending
    exclusively on alpha power (Subject 10)
  expected:
    quantity: patients classified by alpha power
    value: 4
    tolerance: 0.5
    unit: patients
  criterion: As fig6-csp-beta-five-patients, for cells from 8 to 15 Hz (the abstract's range; the CSP
    starts at 8 Hz). Exclusively is read as no cell above 15 Hz passing in Subject 10. Cells from
    13 to 15 Hz fall in both bands of the abstract; they are counted for both, and 8 to 13 Hz is a
    variant. Reproduced when, under one reading of O7, four patients pass and Subject 10 passes in
    alpha only. Partially reproduced when one of the two holds.
- id: fig6-csp-subjects-11-12-not-classified
  statement: Subjects 11 and 12 could not be classified effectively with CSP.
  source: Results, Support Vector Machine Classification Validation with Common Spatial Pattern
    Analysis, paragraph 1; Figure 6
  quote: Two patients (Subjects 11 and 12) were not able to be classified effectively using this
    method at all
  criterion: M13. The paper gives no test for this absence. It is judged under O7, (a) the number of
    cells above chance in the patient is not above the 1% expected by chance (one-sided binomial test
[... 375 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 20000 seeg.py
```

```
"""Loading and measures for the sEEG keypress data of OpenNeuro ds004473, snapshot 1.0.2.

Rockhill et al. (2023), J. Neural Eng., doi:10.1088/1741-2552/acae0a.

Files are read over HTTP at the addresses the snapshot lists, into memory; nothing is written to
disk. M1 to M13 and O1 to O7 are the numbered methods and open details in the opening comment of
claims/rockhill-2023.yaml, which cites the paper and its code for each.
Code: github.com/alexrockhill/EMU_analysis at commit 588177d184948ffc2b6d454b3c2ce6986b6f64f1.

Where the parameters come from:

- Channels, reference, epochs, frequencies, boxes, excluded contacts: M1, M3, M4, M10, O1, which
  take them from utils.load_raw, params.py and 4_plotting.py.
- Trials: M2. Trials with the wrong key or no key are dropped, as the Methods (Task) say. The
  published code keeps them, and the legend of Figure 1 also asks for a press "within the cue period";
  accuracies are computed for both of these as variants.
- Spectrogram: M4, with the wavelets of mne.time_frequency.morlet (what tfr_array_morlet uses).
  Each trial is convolved within a segment that holds the whole wavelet on either side, which
  gives the values of a transform of the continuous signal without transforming the gaps.
- SVM: M5. The principal components are computed exactly, from the matrix of inner products
[... 421 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +20001 seeg.py
```

```
pend(m.reshape(len(ROWS), N_TIMES).astype(np.float16))
        res[kind], res[kind + "_var"], res[kind + "_maps"] = score, var[0], maps
        # accuracies on other trials: those the code uses (wrong and missing keys kept), with 50 and
        # with 46 components, and those of the Figure 1 legend (right key before the arrow had gone)
        if kind != "go":
            Ke = K[np.ix_(every, every)]
            t = np.where(hit & ~late)[0]
            t2 = np.r_[t, t + j * n]
            res[kind + "_variants"] = [svm(Ke, n)[0], svm(Ke, n, n_comp=46)[0], svm(K[np.ix_(t2, t2)], len(t))[0]]
        if kind != "null":
            diff = sp[kind][h] - sp["baseline"][h]
            res[kind + "_clusters"] = clusters(diff, [[s, _REC.sub, i] for s in perm_seeds])
    return res


def run_contacts(rec, trials, hit, late, perm_seeds, kinds=("null", "event", "go"), pick=None, procs=4):
    """Every channel of a recording, in parallel processes that share it."""
    global _REC
    _REC = rec
    jobs = [(i, trials, hit, late, perm_seeds, kinds) for i in (range(len(rec.names)) if pick is None else pick)]
[... 367 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/bip.txt
```

```
=== [0] markdown
# Rockhill et al. (2023), the SVM analysis with a bipolar reference

Paper. Rockhill AP, et al. (2023). Stereo-EEG recordings extend known distributions of canonical movement-related oscillations. Journal of Neural Engineering. [doi:10.1088/1741-2552/acae0a](https://doi.org/10.1088/1741-2552/acae0a). The claims file, [`claims/rockhill-2023.yaml`](../../claims/rockhill-2023.yaml), was written from the full text in PubMed Central (PMC9976588) and the code the paper links, [alexrockhill/EMU_analysis](https://github.com/alexrockhill/EMU_analysis) at commit 588177d184948ffc2b6d454b3c2ce6986b6f64f1.

Dataset. [OpenNeuro ds004473](https://openneuro.org/datasets/ds004473/versions/1.0.2), snapshot 1.0.2, [doi:10.18112/openneuro.ds004473.v1.0.2](https://doi.org/10.18112/openneuro.ds004473.v1.0.2). The paper names ds004085, which OpenNeuro redirects to ds004473, and cites no version. Snapshot 1.0.2 is the most recent of three (1.0.0, 1.0.1 and 1.0.2), so it is the one pinned. Files are read over HTTP into memory at the addresses the snapshot lists, which name an object version.

Numbers such as M5 and O1 are the methods and open details listed in the opening comment of the claims file. The SVM analysis of the main notebook is run here with the average reference and with a bipolar one. The splits of trials are the same as there, the paper's own first. Trials with a voltage range above 5 mV are found with the average reference in both cases, as in the stored rejection masks.

| Claim | Tested |
|---|---|
| bipolar-reference-similar-count | yes |

The other claims are in `reproduce_rockhill_2023.ipynb`, which also checks the data against its description and has the summary of the whole attempt.

=== [1] code
from itertools import product
import matplotlib.pyplot as plt
from seeg import *            # sets one linear-algebra thread per process before numpy loads

[... 131 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29500 $TMPDIR/main.txt
```

```
=== [0] markdown
# Reproducing Rockhill et al. (2023) from OpenNeuro ds004473

Paper. Rockhill AP, et al. (2023). Stereo-EEG recordings extend known distributions of canonical movement-related oscillations. Journal of Neural Engineering. [doi:10.1088/1741-2552/acae0a](https://doi.org/10.1088/1741-2552/acae0a). The claims file, [`claims/rockhill-2023.yaml`](../../claims/rockhill-2023.yaml), was written from the full text in PubMed Central (PMC9976588) and the code the paper links, [alexrockhill/EMU_analysis](https://github.com/alexrockhill/EMU_analysis) at commit 588177d184948ffc2b6d454b3c2ce6986b6f64f1.

Dataset. [OpenNeuro ds004473](https://openneuro.org/datasets/ds004473/versions/1.0.2), snapshot 1.0.2, [doi:10.18112/openneuro.ds004473.v1.0.2](https://doi.org/10.18112/openneuro.ds004473.v1.0.2). The paper names ds004085, which OpenNeuro redirects to ds004473, and cites no version. Snapshot 1.0.2 is the most recent of three (1.0.0, 1.0.1 and 1.0.2), so it is the one pinned. Files are read over HTTP into memory at the addresses the snapshot lists, which name an object version.

What the dataset holds. Stereo-EEG of eight patients with epilepsy who pressed the left or right arrow key shown on a screen, one recording each at 999.4 Hz, with the trial tables, electrode positions, Freesurfer reconstructions and the authors' own results under `derivatives/analysis_data`. Those results are read for comparison only and decide nothing.

Numbers such as M5 and O1 are the methods and open details listed in the opening comment of the claims file. The analysis is in `seeg.py`. For each contact, the spectrogram around the keypress is classified against the one before the fixation cross with a linear support vector machine (SVM), and the same is done with a second period before the cross as the null. The common spatial pattern analysis (CSP) uses all contacts of a patient together.

Trials. The Methods (Task) exclude trials with the wrong key or no key, and M2 follows them. The pu
[... 361 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29501 $TMPDIR/main.txt | head -c 29500
```

```
d(-1.5 * rec.sf)))
    lo, hi = csp_band(b)
    f = mne.filter.filter_data(rec.x.astype(float), rec.sf, lo, hi, fir_design="firwin", n_jobs=4)
    a, z = csp_window(b, w, rec.sf, 0)
    E_ = np.stack([signal.detrend(f[:, q + o:q + o + seeg._CSP[1]], axis=1)[:, a:z] for e, o in zip(("Fixation", "Response"), first) for q in rec.ev[e].to_numpy()[good] - rec.start])
    folds = list(StratifiedKFold(5, shuffle=True, random_state=1).split(y, y))
    lib = []
    for q, v in folds:
        m = make_pipeline(CSP(rank={"mag": len(rec.x) - 1}), LinearDiscriminantAnalysis()).fit(E_[q], y[q])
        lib.append(seeg._auc(y[v], m.decision_function(E_[v])))
    print(f"CSP {CSP_FREQS[b]:.0f} Hz, window {CSP_WINDOWS[w] - 1:+.1f} s, AUC per fold here", np.round(csp_scores(C_[w], y, folds)[0], 3), "mne.decoding.CSP", np.round(lib, 3))
    del f, E_, C_
seeg._CSP = None
del rec, sp, tf, X, flat, d
--- OUT 
Stored analysis: 978 contacts, 46 components; epochs (train, test) per subject {1: [323, 81], 2: [430, 108], 5: [451, 113], 6: [475, 119], 9: [452, 114], 10: [462, 116], 11: [196, 50], 12: [446, 112]}
Epochs of the stored analysis over 2, against trials within 5 mV: {1: (202, 202), 2: (269, 269), 5: (282, 282), 6: (297, 297), 9: (283, 283), 10: (289, 289), 11: (123, 123), 12: (279, 279)}
event: accuracy on the code's trials with 46 components, here against stored: r = 0.959, mean 0.6144 and 0.6162, mean absolute difference 0.0219
null: accuracy on the code's trials with 46 components, here against stored: r = 0.783, mean 0.5022 and 0.5019, mean absolute difference 0.0260
Subject 1: CSP map here against stored, r = 0.964, mean 0.638 and 0.631
[... 434 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +59001 $TMPDIR/main.txt | head -c 29500
```

```
paragraph 1; Figure 3; Discussion, Interpretation, paragraph 1. 

=== [29] code
def share(e, n):
    t = np.quantile(n, 1 - ALPHA); h = int((e > t).sum()); return 100 * h / len(e), h, t, 100 * (n > t).mean(), stats.binomtest(h, len(e), ALPHA, alternative="greater").pvalue
def test(k):
    v = [share(ACC["event"][SETS[st], k], ACC["null"][SETS[st], k]) for st in "ab"]
    return outcome(any(abs(x[0] - 41.5) <= 4.15 for x in v), any(x[4] < .01 for x in v)), v
fmt = lambda v: "; ".join(f"({s}) {x[1]} contacts, {x[0]:.1f}%, threshold {x[2]:.3f}, null above it {x[3]:.2f}%" for s, x in zip("ab", v))
print("paper: 384 of 925, 41.5%, tolerance 37.35 to 45.65"); res = seeds_line(test, fmt)
for j, k in enumerate(("code's trials, 50 components", "code's trials, 46 components", "right key before the arrow went")):
    print(f"  variant {k}:", fmt([share(VAR["event"][SETS[st], j], VAR["null"][SETS[st], j]) for st in "ab"]))
print("  authors' stored accuracies:", fmt([share(OLD["event"][SETS[st]], OLD["null"][SETS[st]]) for st in "ab"]))
m = SETS["a"]; s0 = sig()
own = {s: int((ACC["event"][m & (subj == s), 0] > np.quantile(ACC["null"][m & (subj == s), 0], .99)).sum()) for s in SUBJECTS}
print("per patient, set (a), pooled null:", {s: f"{int(s0[subj == s].sum())} of {int((m & (subj == s)).sum())}" for s in SUBJECTS})
print("per-patient null:", own, "total", sum(own.values()), f"{100 * sum(own.values()) / m.sum():.1f}%")
fig, a = plt.subplots(figsize=(8, 3.2)); lab_, val = [], []
for st in "ab":
    for k in range(5): lab_.append(f"split {k} ({st})"); val.append(res[k][1]["ab".index(st)][0])
[... 335 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +88501 $TMPDIR/main.txt | head -c 29500
```

```
Subject 10 in alpha only: False; (b) 4 patients [1, 2, 5, 10], Subject 10 in alpha only: True
  seed 2: partially_reproduced   (a) 8 patients [1, 2, 5, 6, 9, 10, 11, 12], Subject 10 in alpha only: False; (b) 5 patients [1, 2, 5, 9, 10], Subject 10 in alpha only: True
  seed 3: reproduced             (a) 8 patients [1, 2, 5, 6, 9, 10, 11, 12], Subject 10 in alpha only: False; (b) 4 patients [1, 2, 5, 10], Subject 10 in alpha only: True
  seed 4: partially_reproduced   (a) 8 patients [1, 2, 5, 6, 9, 10, 11, 12], Subject 10 in alpha only: False; (b) 5 patients [1, 2, 5, 9, 10], Subject 10 in alpha only: True
variant 8 to 13 Hz:

--- OUT 
  seed 0: partially_reproduced   (a) [1, 2, 5, 6, 9, 10, 11, 12], False; (b) [1, 2, 5, 9, 10], True
  seed 1: reproduced             (a) [1, 2, 5, 6, 9, 10, 11, 12], False; (b) [1, 2, 5, 10], True
  seed 2: partially_reproduced   (a) [1, 2, 5, 6, 9, 10, 11, 12], False; (b) [1, 2, 5, 9, 10], True
  seed 3: reproduced             (a) [1, 2, 5, 6, 9, 10, 11, 12], False; (b) [1, 2, 5, 10], True
  seed 4: partially_reproduced   (a) [1, 2, 5, 6, 9, 10, 11, 12], False; (b) [1, 2, 5, 9, 10], True
patients with an alpha cell at or above a threshold: {0.55: 8, 0.6: 8, 0.65: 5, 0.7: 5, 0.75: 5, 0.8: 3, 0.85: 3, 0.9: 0}
Subject 10, cells at 0.75 or more: [(8.6, -0.3, 0.762), (9.2, -0.5, 0.75), (9.2, -0.3, 0.774), (9.2, -0.1, 0.769), (9.9, -0.3, 0.756)]
authors' stored scores, 0.75, alpha: [1, 2, 5, 10] ; Subject 10 above 15 Hz: False

--- OUT IMG
<Figure size 432x216 with 1 Axes>

=== [43] markdown
[... 329 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +118001 $TMPDIR/main.txt | head -c 29500
```

```
an 0.63/0.61/0.41/0.10; b peak 0.86/1.00/0.75/0.53
  (delta/alpha/beta/above 30 Hz)
pooled null quantile: reproduced {('a', 'mean'): {'delta': 0.69, 'alpha': 0.5, 'beta': 0.38, 'above 30': 0.15}, ('a', 'peak'): {'delta': 1.0, 'alpha': 0.82, 'beta': 0.73, 'above 30': 0.64}, ('b', 'mean'): {'delta': 0.65, 'alpha': 0.62, 'beta': 0.39, 'above 30': 0.09}, ('b', 'peak'): {'delta': 0.85, 'alpha': 1.0, 'beta': 0.72, 'above 30': 0.52}}
map a: {'pre-movement alpha box': '0.61, rank 7 of 102 row halves', 'delta after 0 s': '0.58, rank 8 of 102 row halves', 'voltage after 0 s': '0.77, rank 2 of 102 row halves'}
map b: {'pre-movement alpha box': '0.85, rank 1 of 102 row halves', 'delta after 0 s': '0.60, rank 17 of 102 row halves', 'voltage after 0 s': '0.31, rank 45 of 102 row halves'}

--- OUT IMG
<Figure size 720x259.2 with 2 Axes>

=== [63] markdown
### fig8ab-alpha-most-contacts

> Alpha modulations were observed in the greatest number of contacts.

Source: Results, Time-Frequency Dependencies of the Support Vector Machine Classifier, paragraph 3; Figure 8a and 8b. 

=== [64] code
OTHER = ["pre beta", "post low beta", "post high beta", "post gamma"]
def table(k, how_null="point"): return {(m, n, h): {b: over(maps(k, how=how_null)[m], box(bx[b]), h) for b in ["pre alpha"] + OTHER + ["delta", "ERP"]} for m in "ab" for n, bx in (("O3a", BOXES), ("O3b", BOXES_B)) for h in ("mean", "peak")}
def top(x): return x["pre alpha"] > max(x[b] for b in OTHER)
[... 308 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +147501 $TMPDIR/main.txt
```

```
otor and mid-temporal regions and also in subcortical and parietal areas.

Source: Discussion, Interpretation of Movement-Related Oscillatory Patterns, paragraph 1; Figures 9 and 10. 

=== [80] code
def groups(w, mid): return {"prefrontal": LOBES[w]["frontal"], "sensorimotor": LOBES[w]["sensorimotor"], "mid-temporal": ["middletemporal"] + (["bankssts"] if mid == "b" else []), "subcortical": SUBCORTICAL, "parietal": LOBES[w]["parietal"]}
def test(k):
    v = {(r, w, mid): {g_: int(((who(k, "pre alpha", 1, r) | who(k, "pre alpha", -1, r)) & in_(a)).sum()) for g_, a in groups(w, mid).items()} for r in "ab" for w, mid in (("a", "a"), ("b", "b"))}; o = {q: outcome(all(x.values()), sum(z > 0 for z in x.values()) >= 3) for q, x in v.items()}
    return (o["a", "a", "a"] if len(set(o.values())) == 1 else f"differ {list(o.values())}"), v
res = seeds_line(test, lambda v: "; ".join(f"O6 {r}, lists {w}: " + "/".join(map(str, x.values())) for (r, w, mid), x in v.items())); print("  (", "/".join(groups("a", "a")), ")")
up, dn = who(0, "pre alpha", 1, "a"), who(0, "pre alpha", -1, "a"); n_ = lambda a: int((SETS["a"] & in_(a)).sum()); bars({g_: {"increase": (int((up & in_(a)).sum()), n_(a)), "decrease": (int((dn & in_(a)).sum()), n_(a))} for g_, a in groups("a", "a").items()}, "Significant contacts with a pre-movement alpha change")
for g_, a in groups("b", "b").items(): print(g_, "labels:", T.area[(up | dn) & in_(a)].value_counts().to_dict(), "patients:", sorted(set(T["sub"][(up | dn) & in_(a)])))
print("all 925 contacts:", {g_: (int((who(0, "pre alpha", 1, "b") & in_(a)).sum()), int((who(0, "pre alpha", -1, "b") & in_(a)).sum())) for g_, a in groups("a", "a").items()})
--- OUT 
  seed 0: reproduced             O6 a, lists a: 45/8/9/20/7; O6 a, lists b: 40/8/9/20/7; O6 b, lists a: 71/8/25/35/14; O6 b, lists b: 66/8/26/35/14
  seed 1: reproduced             O6 a, lists a: 50/8/7/16/9; O6 a, lists b: 45/8/7/16/9; O6 b, lists a: 72/8/25/35/14; O6 b, lists b: 67/8/26/35/14
  seed 2: r
[... 160 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -c "^- id:" rockhill-2023.yaml; grep -n -i -E "exclu|missed|within the cue|pad|unlabel|closest|randomly|components|bipolar|support vector|977|924|925|median" paper/*.txt | cut -c1-1800; python3 -c "import mne,sklearn,nibabel;print(mne.__version__,sklearn.__version__)"; nproc
mkdir -p $TMPDIR/code; for f in utils.py params.py 4_plotting.py 3_PCA_SVM_classifier.py -1_convert_to_bids.py 1_preprocess.py 2_decoding.py; do curl -sS -m 40 -o "$TMPDIR/code/x_$f" -w "$f %{http_code}\n" "https://raw.githubusercontent.com/alexrockhill/EMU_analysis/588177d184948ffc2b6d454b3c2ce6986b6f64f1/$f"; done; ls -la $TMPDIR/code
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > $TMPDIR/q.py <<'E'
import json,urllib.request
q='{dataset(id:"ds004473"){snapshots{tag}} snapshot(datasetId:"ds004473",tag:"1.0.2"){size files(recursive:true){filename size directory}}}'
r=urllib.request.Request("https://openneuro.org/crn/graphql",json.dumps({"query":q}).encode(),{"Content-Type":"application/json"})
d=json.load(urllib.request.urlopen(r,timeout=120))["data"];print(d["dataset"],d["snapshot"]["size"])
for f in d["snapshot"]["files"]:
    if "analysis_data" in f["filename"] or f["filename"].endswith("_ieeg.edf"): print(f["size"],f["filename"])
E
python3 -I $TMPDIR/q.py
```

```
{'snapshots': [{'tag': '1.0.0'}, {'tag': '1.0.1'}, {'tag': '1.0.2'}]} 6767566336
911575660 sub-9/ieeg/sub-9_task-SlowFast_ieeg.edf
846794440 sub-6/ieeg/sub-6_task-SlowFast_ieeg.edf
905128240 sub-5/ieeg/sub-5_task-SlowFast_ieeg.edf
711644236 sub-2/ieeg/sub-2_task-SlowFast_ieeg.edf
814311724 sub-12/ieeg/sub-12_task-SlowFast_ieeg.edf
627766372 sub-11/ieeg/sub-11_task-SlowFast_ieeg.edf
727118044 sub-10/ieeg/sub-10_task-SlowFast_ieeg.edf
940189924 sub-1/ieeg/sub-1_task-SlowFast_ieeg.edf
208596 derivatives/analysis_data/n_components_dist.npz
3949 derivatives/analysis_data/sub-10_csp_tf_scores.npz
918096314 derivatives/analysis_data/sub-10_pca_svm_data.npz
3797 derivatives/analysis_data/sub-11_csp_tf_scores.npz
1066108421 derivatives/analysis_data/sub-11_pca_svm_data.npz
3846 derivatives/analysis_data/sub-12_csp_tf_scores.npz
1206468672 derivatives/analysis_data/sub-12_pca_svm_data.npz
3728 derivatives/analysis_data/sub-1_csp_tf_scores.npz
158200041 derivatives/analysis_data/sub-1_pca_svm_data.npz
3965 derivatives/analysis_data/sub-2_csp_tf_scores.npz
314618683 derivatives/analysis_data/sub-2_pca_svm_data.npz
[... 6 more lines not kept]
```

**Agent**

The paper's linked code is publicly readable, so I'm checking the notebook's method citations against it, starting with labelling and the component search.

**Agent calls Bash**

```bash
cd $TMPDIR/code; cat x_params.py; grep -n -i -B6 -A22 "unlabel" x_4_plotting.py | head -230
```

```
import numpy as np

RAW_DATA_DIR = '../EMU_data'
BIDS_ROOT = '~/mne_data/ds004473'
PLOT_DIR = '.'
EXTENSIONS = ['tiff', 'png']
SUBJECTS = [1, 2, 5, 6, 9, 10, 11, 12]
TASK = 'SlowFast'
TEMPLATE = 'cvs_avg35_inMNI152'
EVENTS = dict(baseline=('Fixation', -1.5, -0.5),
              null=('Fixation', -2.499, -1.5),
              event=('Response', -0.5, 0.499),
              go_event=('Go Cue', 0, 1))
ATLASES = ['aparc.a2009s+aseg',  # Destrieux
           'aparc+aseg']  # Desikan-Killiany
ALPHA = 0.01
LEFT_HANDED_SUBJECTS = [2, 11]
FREQUENCIES = np.concatenate(
    [np.linspace(1, 10, 10),
     np.logspace(np.log(11), np.log(250), 40, base=np.e)])
[... 51 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; cat x_3_PCA_SVM_classifier.py; sed -n 1,420p x_utils.py
```

```
import sys
import os
import os.path as op
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from scipy import stats
from scipy.ndimage import gaussian_filter1d
from sklearn.model_selection import KFold, train_test_split
from sklearn.svm import SVC
from sklearn.decomposition import PCA

import mne

from utils import get_subjects, load_raw, compute_tfr, plot_confusion_matrix

from params import PLOT_DIR as plot_dir
from params import BIDS_ROOT as bids_root
from params import SUBJECTS as subjects
[... 644 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; cat ./x_-1_convert_to_bids.py | sed -n 1,140p; cat x_2_decoding.py; grep -n -E "prop_thresh|ignore_keywords|areas = |def feature_maps|sig_thresh|linregress|ttest_rel|fontsize=0" x_4_plotting.py | head -60
```

```
# This script shares the code that was run to generate the BIDS formatted
# data. It is not be executable for a reproduction of the analysis as the
# data without events found is not shared but may be helpful for converting
# other data.
#
# You will need to run ``pip install pd-parser`` for this to work.

'''

Procedure for importing data/converting to BIDS
1. Convert the .mat data file to a tsv using slowfast_mat2csv.m or
   another task-specific conversion
2. Use ``pd-parser`` to find the events and save to BIDS.
3. Convert MRI and CT from DICOM to nii.gz
    Install from https://people.cas.sc.edu/rorden/mricron/install.html
    and add to path.

    example bash commands:
    cd EMU_data/sub-1_raw
    mkdir MRI_nii
[... 219 more lines not kept]
```

**Agent calls Bash**

```bash
pip --version; python3 --version; python3 -m venv $TMPDIR/v && $TMPDIR/v/bin/pip install -q mne scikit-learn nibabel pandas requests diptest 2>&1 | tail -3
```

```
pip 26.3.1 from /opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/pip (python 3.13)
Python 3.13.18

[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/v/bin/python3 -m pip install --upgrade pip
```

**Agent**

Environment is built. Next I'm reading the code's labelling section and, in parallel, running synthetic tests of the helpers and a timing test of the component search that was declared "too large".

**Agent calls Bash**

```bash
cd $TMPDIR/code; sed -n 60,175p x_4_plotting.py; echo -------; sed -n 196,262p x_4_plotting.py; echo ------; sed -n 1000,1062p x_4_plotting.py; echo; sed -n 1085,1140p x_4_plotting.py
```

```
subjects_dir=subjects_dir, units='m')
template_brain_kwargs = dict(
    brain_kwargs, subjects_dir=os.environ['SUBJECTS_DIR'])
lut, colors = mne._freesurfer.read_freesurfer_lut()
cmap = plt.get_cmap('viridis')
template_subjects_dir = op.join(
    os.environ['FREESURFER_HOME'], 'subjects')
template_trans = mne.coreg.estimate_head_mri_t(
    template, template_subjects_dir)

# get svm information
scores, clusters, images, pca_vars, svm_coef = \
    ({event: dict() for event in ('event', 'go_event', 'null')}
     for _ in range(5))
for sub in subjects:
    print(f'Loading subject {sub} data')
    with np.load(op.join(data_dir, f'sub-{sub}_pca_svm_data.npz'),
                 allow_pickle=True) as data:
        for event in ('event', 'go_event', 'null'):
            scores[event].update(data['scores'].item()[event])
[... 286 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/t; cat > $TMPDIR/t/a.py <<'E'
import sys; sys.path.insert(0,'
import seeg, numpy as np
from seeg import *
from sklearn.decomposition import PCA
rng=np.random.default_rng(0)
# svm vs sklearn exact PCA
n=100;p=3000
B=rng.normal(size=(20,p)); X0=rng.normal(size=(n,20))@B+rng.normal(size=(n,p)); X1=rng.normal(size=(n,20))@B+rng.normal(size=(n,p))+.15*B[0]
X0=X0.astype('f4');X1=X1.astype('f4');F=np.r_[X0,X1]
s,v,m=svm(F@F.T,n,X=(X0,X1)); tr,te,y=seeg._split(n,99)
P=PCA(50,svd_solver='full',whiten=True).fit(F[tr]); c=SVC(kernel='linear').fit(P.transform(F[tr]),y[tr])
print('svm',s,c.score(P.transform(F[te]),y[te]),v,P.explained_variance_ratio_.sum(),np.corrcoef(c.coef_[0]@P.components_,m)[0,1])
# clusters vs mne, with negative effect
d=rng.normal(size=(60,51,1000)).astype('f4'); d=ndimage.gaussian_filter(d,(0,1,15)); d/=d.std(); d[:,10:20,200:500]-=.7; d[:,30:35,600:700]+=.8
a=clusters(d,[1])[0]; T,cl,pv,_=mne.stats.permutation_cluster_1samp_test(d,n_permutations=1024,threshold=T_THRESH,out_type='mask',seed=1)
b=np.zeros_like(a)
for c_,q in zip(cl,pv):
    if q<=.01:b[c_]=np.sign(T[c_][0])
print('clusters agree',(a==b).mean(),(a>0).sum(),(a<0).sum())
# features / maps
S=np.zeros((2,51,1000),np.int8); S[0][box(BOXES['pre beta'])]=-1; S[1,0,:]=1
print(features(S).round(2)); print({k:(ROWS[box(b)[0]][[0,-1]].round(1),TIMES['event'][box(b)[1]][[0,-1]].round(3)) for k,b in BOXES.items()})
# csp auc
from sklearn.metrics import roc_auc_score
yy=rng.integers(0,2,50);ss=rng.normal(size=50);print('auc',seeg._auc(yy,ss),roc_auc_score(yy,ss))
E
cat > $TMPDIR/t/b.py <<'E'
import sys,time; sys.path.insert(0,'
import seeg, numpy as np
from seeg import *
# time the component search for one contact, 280 trials, synthetic spectrogram-size data, step 1
rng=np.random.default_rng(0); n=280
def fake(rec,i,trials,which):
    o={}
    for k in which:
        x=ndimage.gaussian_filter(rng.normal(size=(n,51,1000)).astype('f4'),(0,1,20)); x/=x.std()
        if k=='event': x[:,10:20,200:500]-=.3
        o[k]=x
    return o
seeg.spectrograms=fake
class R: names=['x']
seeg._REC=R
t=time.time(); r=seeg._components((0,np.arange(n),10)); print('step 10: s',time.time()-t,len(r[1]),flush=True)
t=time.time(); r=seeg._components((0,np.arange(n),4)); print('step 4: s',time.time()-t,len(r[1]),r[1][-1])
E
cd $TMPDIR/t; (timeout 300 $TMPDIR/v/bin/python a.py 2>&1 | tail -30) & (timeout 300 $TMPDIR/v/bin/python b.py 2>&1|tail) & wait
```

```
svm 0.475 0.475 0.969135562551096 0.9691356 0.9999999580608692
clusters agree 1.0 509 3034
   pre beta  delta  ERP  post high beta  post low beta  post gamma  pre alpha
0      -1.0    0.0  0.0             0.0            0.0         0.0        0.0
1       0.0    0.0  1.0             0.0            0.0         0.0        0.0
{'pre beta': (array([22.6, 36.6]), array([-0.35, -0.05])), 'delta': (array([1., 4.]), array([-0.5 ,  0.25])), 'ERP': (array([0., 0.]), array([-0.5,  0.5])), 'post high beta': (array([26.5, 36.6]), array([0.05, 0.2 ])), 'post low beta': (array([14. , 22.6]), array([0.1 , 0.25])), 'post gamma': (array([ 42.9, 142.7]), array([0.1 , 0.23])), 'pre alpha': (array([ 7. , 12.9]), array([-0.25 , -0.001]))}
auc 0.4935897435897436 0.49358974358974356
step 10: s 8.555537700653076 36
step 4: s 18.195698022842407 89 353
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t/q.py <<'E'
import yaml,re
d=yaml.safe_load(open('rockhill-2023.yaml'));t=open('paper/10.1088-1741-2552-acae0a.txt').read()
n=lambda s:re.sub(r'\W+','',s).lower()
T=n(t)
for c in d['claims']:
    for p in c.get('quote','').split('...'):
        if n(p) and n(p) not in T: print(c['id'],'QUOTE MISSING:',p[:100])
print(len(d['claims']))
E
$TMPDIR/v/bin/pip install -q pyyaml 2>&1 | grep -v notice; cd $TMPDIR/t; $TMPDIR/v/bin/python q.py
sed -n '69,87p;133,160p;165,240p' paper/*.txt | cut -c1-3500
grep -n -i "template\|randomi\|too large\|assum" $TMPDIR/main.txt seeg.py | cut -c1-260
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/t; cat > s.py <<'E'
import inspect, mne
from mne import surface,_freesurfer
import mne.transforms
s=inspect.getsource(mne.get_montage_volume_labels); print(s[s.find('_validate_type'):])
from mne.surface import _voxel_neighbors
s=inspect.getsource(_voxel_neighbors); print(s)
E
$TMPDIR/v/bin/python s.py
```

```
_validate_type(montage, DigMontage, "montage")
    _validate_type(dist, (int, float), "dist")

    if dist < 0 or dist > 10:
        raise ValueError("`dist` must be between 0 and 10")

    aseg, aseg_data = _get_aseg(aseg, subject, subjects_dir)

    # read freesurfer lookup table
    lut, fs_colors = read_freesurfer_lut()
    label_lut = {v: k for k, v in lut.items()}

    # assert that all the values in the aseg are in the labels
    assert all([idx in label_lut for idx in np.unique(aseg_data)])

    # get transform to surface RAS for distance units instead of voxels
    vox2ras_tkr = aseg.header.get_vox2ras_tkr()

    ch_dict = montage.get_positions()
    if ch_dict["coord_frame"] != "mri":
[... 113 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; grep -n "freqs = \|freqs=\|csp_freqs" x_4_plotting.py | head; sed -n 1290,1335p x_4_plotting.py; sed -n 860,1000p x_4_plotting.py | grep -n "label\|sig" | head -40; grep -n "bipolar\|EXCLUDE\|exclude" x_*.py | head -20
```

```
36:freqs = np.array([0] + list(freqs))  # add evoked
995:csp_freqs = np.logspace(np.log(8), np.log(250), 50, base=np.e)
1030:        windows, csp_freqs, 1)
1039:    ax2.set_yticks(csp_freqs[::6].round())
1040:    ax2.set_yticklabels(csp_freqs[::6].round().astype(int))
1307:name_freqs = dict()
    fig.savefig(op.join(fig_dir, f'feature_anatomy.{ext}'), dpi=300,
                pil_kwargs={'compression': 'tiff_lzw'})

# %%
# Figure 10: Anatomical Locations of Spectral Features

# plot the anatomical locations of each of the time-frequency modulations
# of interest
ignore_keywords = ('unknown', '-vent', 'choroid-plexus', 'vessel',
                   'hypointensities', 'cc_', 'cerebellum')

aseg_img = nib.load(op.join(subjects_dir, template, 'mri', aseg + '.mgz'))
aseg_data = np.array(aseg_img.dataobj)

[... 86 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/t; cat > n.py <<'E'
import inspect, numpy as np
from mne import surface
from mne.surface import _voxel_neighbors,_get_neighbors,_VOXELS_MAX
print(inspect.getsource(_get_neighbors),_VOXELS_MAX)
A=np.array([[-1,0,0,128],[0,0,1,-128],[0,-1,0,128],[0,0,0,1.]])
rng=np.random.default_rng(0)
grid=np.stack(np.meshgrid(*[np.arange(-3,4)]*3,indexing='ij'),-1).reshape(-1,3)
im=np.zeros((60,60,60))
for _ in range(3):
    s=rng.uniform(20,40,3); v=_voxel_neighbors(s,im,dist=2,vox2ras_tkr=A,voxels_max=_VOXELS_MAX)
    c=np.rint(s).astype(int); m={tuple(x) for x in c+grid if np.linalg.norm(x-c)<=2}
    print(len(v),len(m),set(map(tuple,v))==m)
E
$TMPDIR/v/bin/python n.py
/usr/bin/env python3 - <<'E'
import os,json
nb=json.load(open('reproduce_rockhill_2023.ipynb'))
import base64
for i in (60,88,31):
    k=0
    for o in nb['cells'][i]['outputs']:
        if 'image/png' in o.get('data',{}):
            open(f"{os.environ['TMPDIR']}/c{i}.png",'wb').write(base64.b64decode(o['data']['image/png']))
E
```

```
def _get_neighbors(loc, image, voxels, thresh, dist_params):
    """Find all the neighbors above a threshold near a voxel."""
    neighbors = set()
    for axis in range(len(loc)):
        for i in (-1, 1):
            next_loc = np.array(loc)
            next_loc[axis] += i
            if thresh is not None:
                assert dist_params is None
                # must be above thresh, monotonically decreasing from
                # the peak and not already found
                next_loc = tuple(next_loc)
                if (
                    image[next_loc] > thresh
                    and image[next_loc] <= image[loc]
                    and next_loc not in voxels
                ):
                    neighbors.add(next_loc)
            else:
                assert thresh is None
[... 10 more lines not kept]
```

**Agent**

**A. Outcomes**

These are my own decisions from the printed outputs. They use seed 0, which is the paper's `random_state=99` split for the SVM. The claims file has 35 claims. I count 24 reproduced, 8 partially reproduced, 2 not reproduced and 1 blocked.

| Claim | Outcome | Reason |
|---|---|---|
| contacts-analyzed | reproduced | 978 contacts against 979 (tolerance 9.79), mean 122.25, SD 2.31. Without the excluded contacts there are exactly 925 (cell 17). |
| table1-response-times | partially_reproduced | Readings (a), (b) and (c) each give 7 of 8. Subject 11 is 0.875 s against 0.595 s. Only the all-rows variant, which does not decide, gives 8 of 8 (cell 19). |
| table1-task-accuracy | reproduced | Reading (a) gives 8 of 8 within 1 point, and the missed-trial counts match (cell 21). |
| table1-events-used | reproduced | 8 of 8 are within 10% under both readings (cell 23). |
| pca-optimal-components | blocked (other: not run) | No output exists. "Too large" is not supported (see B1). |
| pca-variance-explained | reproduced | 60.6 ± 11.7% for 925 contacts and 61.2 ± 12.0% for 978, against 60.2 ± 11.8% (cell 25). |
| fig3-accuracy-above-null | reproduced | 0.615 against 0.508, t(924) = 30.0. For 978 contacts t(977) = 30.3. Both p < 0.001 (cell 27). Subject 12 alone shows no effect (0.524 against 0.526). |
| fig3-significant-contacts | partially_reproduced | 337 of 925 (36.4%) and 348 of 978 (35.6%), just below the 37.35% limit and far above 1%. The null rate is 1.08% (cell 29). Fragile, see B2 and B3. |
| fig3-accuracy-distribution-unimodal-skewed | reproduced | Skewness is 0.60 and 0.63, dip test p is 0.96 and 0.99 (cell 31). |
| fig4-accuracy-by-lobe | reproduced | Sensorimotor 0.821 > frontal 0.643 > temporal 0.590, with the same order in all four readings (cell 33). Sensorimotor is only 12 contacts from 3 patients. |
| fig4-temporal-coverage-and-significance | reproduced | 302 temporal contacts against 118 frontal and 12 sensorimotor, with the lowest mean. 73 of 285 are significant, p = 1.8e-78 (cell 35). |
| fig5-unlabelled-contacts | not_reproduced | 41, 41 and 39 contacts, or 43, 43 and 41 with the code's voxel-centred distance. The lower limit is 43.2 (cell 37). |
| fig6-csp-beta-five-patients | partially_reproduced | O7 (a) gives 8 patients and (b) gives 4 (cell 40). |
| fig6-csp-alpha-four-patients | partially_reproduced | O7 (b) gives 5 patients, not 4. Subject 10 is alpha-only, as claimed (cell 42). |
| fig6-csp-subjects-11-12-not-classified | reproduced | Under O7 (b) exactly Subjects 11 and 12 have no cell at 0.75. Under (a) both exceed chance, with 30 and 36 of 500 cells (cell 44). |
| fig6-csp-svm-correlation | reproduced | r = 0.932, p = 7.5e-4 for set (a). r = 0.938, p = 5.6e-4 for set (b) (cell 46). |
| fig6-csp-features-match-svm | partially_reproduced | r = 0.832 with map a and 0.910 with map b. Both would need 0.9 (cell 50). |
| fig7-sub1-lpm1 | reproduced | All five parts hold. The accuracy rank is 7 and the label is white matter (cell 54). |
| fig7-sub5-rpls4 | reproduced | Negative beta clusters cover 0.70 before and 0.81 after. Gamma is positive in all four windows. Labels are precentral and pars opercularis (cell 56). |
| fig7-sub10-lacing6 | reproduced | Alpha is positive in 0.74 and 0.55 of the two boxes, delta in 0.95 before and 0.53 after (cell 58). The label is rostral middle frontal, not cingulate. |
| fig8-svm-clusters-agree | not_reproduced | r = 0.814, 0.714 and 0.498, and the last is below 0.5. All five seeds agree (cell 60). Two alternative readings give partial, see B4. |
| fig8ab-delta-alpha-beta-prominent | reproduced | Delta, alpha and beta exceed the range above 30 Hz in both maps and both summaries (cell 62). |
| fig8ab-alpha-most-contacts | reproduced | Alpha is highest among the deciding boxes in every reading at seed 0 (cell 64). In map a, delta and the evoked potential have higher peaks. |
| fig8ab-gamma-fewer-locations | reproduced | Gamma is below beta in all eight comparisons (cell 66). |
| fig8cd-consistent-directions | reproduced | All five directions hold in both maps and both box sets (cell 68). |
| fig8cd-alpha-mixed-direction | reproduced | The positive share is 0.468 to 0.554 and is always the closest to 0.5 (cell 70). |
| fig8ef-beta-gamma-highest-accuracy | reproduced | Beta and gamma are above alpha in all readings. The smallest margin is 0.744 against 0.741 (cell 72). |
| fig9-beta-desynchronization-frontal | reproduced | Significant contacts: 7 sensorimotor, 8 inferior frontal, 1 superior frontal, or 5 with the wider list (cell 76). |
| fig9-gamma-more-frontal-less-temporal | partially_reproduced | Frontal share is 0.40 against 0.33, as claimed. Temporal is 0.25 against 0.20, the wrong way (cell 78). |
| fig9-alpha-distribution | reproduced | All five groups have contacts in every reading, at least 7 each (cell 80). |
| fig9-erp-distribution | partially_reproduced | Four of six combinations occur. Parietal positive and superior temporal negative are empty (cell 82). |
| fig9-delta-almost-all-areas | reproduced | 28 of 31 labels (90.3%) under one reading. The other three give 78 to 89% (cell 84). |
| fig10-distinct-anatomy-per-feature | reproduced | 9 distinct columns of 9 under both readings (cell 86). A weak test, as the claims file says. |
| fig11-cue-locked-more-smeared | reproduced | Cue against movement is 465 to 445 and 766 to 758 samples (cell 88). The differences are very small. |
| bipolar-reference-similar-count | reproduced | The percentage differs by +4.6% (set a) and +2.6% (set b). The counts differ by −13.1% and −13.8% (bipolar notebook, cell 6). |

**B. Problems**

1. **[affects a conclusion] Blocking of pca-optimal-components (main notebook, cell 0).**
   - The stated reason is that the notebook "did not finish in the time left", which is a scheduling limit and not a size limit.
   - The archive holds all eight recordings that the search needs. The helpers `_components`, `run_components` and `component_draws` are already written.
   - I timed `_components` on synthetic data for one contact with 280 trials. 89 component numbers took 18 s, which implies roughly 70 s for all 353. Forty contacts on four processes would take roughly a quarter of an hour per draw, plus spectrogram time. The code's own draw could therefore have been run.
   - The archive also holds the authors' own search, `derivatives/analysis_data/n_components_dist.npz` (208,596 bytes). Cell 5 lists it, but it is never opened.
   - The stored analysis used 46 components (cell 12). That is within the tolerance of 5 but is not an independent test.

2. **[affects a conclusion] Exact PCA replaces the randomized solver (`seeg._pca`, `seeg.svm`).**
   - M5 specifies the randomized solver, with the protocol's seeds applied to the PCA. The helper states the change, but its effect is checked on one contact only (cell 8). There, accuracy moved between 0.900 and 0.925.
   - fig3-significant-contacts misses its tolerance by about 9 contacts of 925, so solver noise could change the outcome. No all-contact run with the randomized solver is shown.

3. **[affects a conclusion] The trial set decides fig3-significant-contacts (cell 29).**
   - Excluding wrong-key and no-key trials follows the Methods and M2, so the choice is legitimate.
   - Table 1's "Events Used" equals the count of all photodiode-timed trials in all eight patients (cell 23). The linked code does not exclude wrong or missing keys either.
   - On the code's trials the result is 378 of 925 (40.9%), which is within tolerance. Four of the five splits also fall within tolerance. The partial outcome should be reported with this.
   - The claims file's list of inconsistencies does not mention that Table 1 contradicts the stated exclusions.

4. **[affects a conclusion] fig8-svm-clusters-agree sits on a threshold (cell 60).**
   - The third correlation is 0.498 against a limit of 0.5.
   - The pooled null quantile, which the code uses and the Figure 8 legend permits, gives 0.540. The 978 contacts give 0.505. Both are partial.
   - M7 makes the per-point quantile the main one, so I keep not_reproduced. "Almost exact" fails in every reading.

5. **[affects a conclusion] Several outcomes change with the random split (seeds_line outputs).**
   - Bipolar: split 2 gives partial and split 3 gives not reproduced.
   - fig11: seed 2 gives not reproduced and seed 3 gives partial.
   - fig6-csp-alpha: seeds 1 and 3 give reproduced. fig6-csp-beta: seed 2 gives reproduced.
   - fig8ef: seed 3 gives partial. fig9-erp: seed 2 gives not reproduced.
   - These outcomes need that caveat.

6. **[affects a conclusion] The criterion for table1-response-times conflicts with Table 1 (claims file, cell 19).**
   - It calls reading (a) "all trials with a response time, as the code has it". The code averages every row, including no-key rows stored as RT 0.
   - The published 0.595 ± 0.485 s for Subject 11 is reproduced exactly by all 225 rows, 72 of which are zeros. The code's cut to 153 trials gives 0.875 s.
   - The published mean therefore comes from rows with no response. This is worth reporting to the authors.

7. **[does not affect a conclusion] A variant named in M12 was not run and this is not stated (`seeg.labels`, cells 3 and 33).** The code breaks ties between labels by distance on the template brain. Cell 33 instead counts contacts in every lobe within 2 mm, and the lobe order holds. Claims that rest on single contacts, such as superior frontal beta (n = 1), were not checked this way.

8. **[does not affect a conclusion] The two measures for fig9-gamma are the same test (`compare`, cell 78; also the criterion).** Measure (b) is measure (a) divided by a constant per lobe, so the gamma and beta order can never differ between them. Also, 24 of the 31 significant gamma contacts come from Subject 2.

9. **[does not affect a conclusion] O1 in the claims file explains 925 as 979 − 54.** One excluded contact, `sub-12_LSTGPH6`, is already a bad channel, and `sub-10_LAH10` is bad and has no position. The actual arithmetic is 978 − 53 = 925 (cell 17). This also explains df = 977.

10. **[does not affect a conclusion] The clock check does not verify Subject 12 (cells 6 and 7).** The stored and exchanged response times give 4.3 and 4.2. The notebook says so. Subject 12 adds 1 significant contact of 104.

11. **[does not affect a conclusion] Electrode positions are assumed to match the segmentation (`seeg.channels`, `seeg.labels`).** They come from the ACPC electrode table, while the code uses the positions in `info.fif` with a head-to-MRI transform. No comparison is shown. The labels of LPM 1 and RPLS 4 match the paper, which supports the assumption.

**What I checked and found correct**
- On synthetic data, `svm` matches scikit-learn with a full PCA, `clusters` matches MNE at 100% of points, and `_auc` matches scikit-learn. `box` selects the expected rows and samples.
- The 2 mm voxel neighbourhood used for `code_all` equals MNE's.
- The excluded contacts, epochs, frequencies, boxes and CSP bands match the linked code at the cited commit.
- Every quote in the claims file is in the paper.
- I found no leakage. PCA, SVM and CSP are fitted on training trials only.
- The EDF units are microvolts and the 5 mV limit is applied in microvolts.

**C. What I could not check**

1. **The optimal number of components.** The smoothed validation curve and its maximum for the code's draw, plus the maximum recomputed from `n_components_dist.npz`, would have allowed it.
2. **Whether solver noise moves the 36.4%.** The significant count for all contacts with the randomized PCA under the five seeds would show this.
3. **The effect of the template tie-break.** The number of contacts with more than one gray matter label, and the Figure 9 counts under the code's choice, would show this.
4. **Agreement of electrode positions.** The largest distance between `electrodes.tsv` and the transformed `info.fif` positions, per patient, would settle it.
5. **Figure values.** No figures were supplied, so the means in Figure 3 and the label table in Figure 10 could not be compared.
6. **Real-data numbers.** I did not download the dataset or re-run the notebook, so its printed values are taken as given.

## End of run

28 turns, 4 minutes, $2.15 at API prices, result: success.
