# brands-2024 · verifier-1 · run 52630329612

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -size +0 | grep -v '^./\.' | xargs ls -la; f=$(find . -name '*.ipynb'|head -1); python3 - "$f" <<'E'
import json,sys
n=json.load(open(sys.argv[1]))
print(len(n['cells']),sum(len(json.dumps(c)) for c in n['cells']))
E
```

**Agent calls Bash**

```bash
cat $(find . -name '*claims*' -type f)
```

```
-rw-r--r-- 1 runner runner   51536 Dec 29 23:44 ./brands-2024.yaml
-rw-r--r-- 1 runner runner   28713 Dec 29 23:44 ./cross_validation.ipynb
-rw-r--r-- 1 runner runner   17782 Dec 29 23:44 ./dn_models.py
-rw-r--r-- 1 runner runner   26348 Dec 29 23:44 ./ecog_adaptation.py
-rw-r--r-- 1 runner runner 1342848 Dec 30 00:04 ./paper/10.1371-journal.pcbi.1012161.supp-pcbi.1012161.s001.pdf
-rw-r--r-- 1 runner runner 2522080 Dec 30 00:04 ./paper/10.1371-journal.pcbi.1012161.supp-pcbi.1012161.s002.pdf
-rw-r--r-- 1 runner runner  576772 Dec 30 00:04 ./paper/10.1371-journal.pcbi.1012161.supp-pcbi.1012161.s003.pdf
-rw-r--r-- 1 runner runner  191926 Dec 30 00:04 ./paper/10.1371-journal.pcbi.1012161.supp-pcbi.1012161.s004.pdf
-rw-r--r-- 1 runner runner  192264 Dec 30 00:04 ./paper/10.1371-journal.pcbi.1012161.supp-pcbi.1012161.s005.pdf
-rw-r--r-- 1 runner runner  689887 Dec 30 00:04 ./paper/10.1371-journal.pcbi.1012161.supp-pcbi.1012161.s006.pdf
-rw-r--r-- 1 runner runner 1620055 Dec 30 00:04 ./paper/10.1371-journal.pcbi.1012161.supp-pcbi.1012161.s007.pdf
-rw-r--r-- 1 runner runner 1700119 Dec 30 00:04 ./paper/10.1371-journal.pcbi.1012161.supp-pcbi.1012161.s008.pdf
-rw-r--r-- 1 runner runner 3189033 Dec 30 00:04 ./paper/10.1371-journal.pcbi.1012161.supp-pcbi.1012161.s009.pdf
-rw-r--r-- 1 runner runner 1380859 Dec 30 00:04 ./paper/10.1371-journal.pcbi.1012161.supp-pcbi.1012161.s010.pdf
-rw-r--r-- 1 runner runner  136265 Dec 30 00:04 ./paper/10.1371-journal.pcbi.1012161.supp-pcbi.1012161.s011.pdf
-rw-r--r-- 1 runner runner   25495 Dec 30 00:04 ./paper/10.1371-journal.pcbi.1012161.supp-pcbi.1012161.s012.pdf
-rw-r--r-- 1 runner runner   30082 Dec 30 00:04 ./paper/10.1371-journal.pcbi.1012161.supp-pcbi.1012161.s013.pdf
-rw-r--r-- 1 runner runner   30839 Dec 30 00:04 ./paper/10.1371-journal.pcbi.1012161.supp-pcbi.1012161.s014.pdf
-rw-r--r-- 1 runner runner   34456 Dec 30 00:04 ./paper/10.1371-journal.pcbi.1012161.supp-pcbi.1012161.s015.pdf
-rw-r--r-- 1 runner runner 1267507 Dec 30 00:04 
[... 5 more lines not kept]
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
cat brands-2024.yaml | head -c 30000
```

```
# Claims for Brands et al. (2024), "Temporal dynamics of short-term neural adaptation across human
# visual cortex", PLOS Computational Biology, doi:10.1371/journal.pcbi.1012161, tested on
# OPENNEURO:ds004194.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
# protocol as stated in docs/protocol.md (version pilot-20, Reader).
#
# Text read. The version of record, paper/10.1371-journal.pcbi.1012161.txt (PubMed Central
# PMC11166327, JATS flattened), with main text, Methods and all supplement legends. Of the supplement
# PDFs, S1, S2, S4, S5, S7 and S8 Figs and S1 to S4 Tables were opened; S3, S6, S9, S10 and S11 Figs
# were read from their legends only, and
# the three files after S4 Table (s016 to s018) are the published review correspondence. The authors' replies in
# it (cited as "review reply") are used only where they explain a method; no claim comes from them.
# Figures 3 to 9 were opened at the publisher. Equation 1 and the Data
# Availability statement were read in the JATS XML (Europe PMC). The text prints no value of any
# summary metric and no exact p-value. Values quoted below "from the figure" were read by eye and are
# context for the reader, not targets, except where a claim lists them under expected.
#
# Seen of the dataset: its title and its archive description (README, first part), which says that sub-p11 to
# sub-p14 saw the color images and that processed data and model fits of this paper are among its
# derivatives. No file listing, file or data was opened.
[... 423 more lines not kept]
```

**Agent calls Bash**

```bash
cat brands-2024.yaml | tail -c +30001
```

```
recovery across ISIs ( Fig 6B , circle markers) and long-term recovery ( Fig
    6C , circle markers) confirm that there is less RS and faster recovery in V1-V3 compared to VOTC and LOTC
  statistics:
  - about: average recovery, V1-V3 against VOTC, neural data
    test: bootstrap test, two-tailed
    p: 0.05
    p_relation: "<"
    corrected: Bonferroni
    n: 17 V1-V3 and 15 VOTC electrodes
  - about: average recovery, V1-V3 against LOTC, neural data
    test: bootstrap test, two-tailed
    p: 0.05
    p_relation: "<"
    corrected: Bonferroni
    n: 17 V1-V3 and 47 LOTC electrodes
  depends_on:
  - electrodes-visually-responsive
  criterion: Average recovery (S), bootstrap and test (T). Reproduced when it is significantly higher in V1-V3
    than in VOTC and than in LOTC; partially when for one of them. From the figure, about 63, 52 and 49%
    in V1-V3, VOTC and LOTC.
[... 277 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29000 ecog_adaptation.py
```

**Agent calls Bash**

```bash
cat dn_models.py
```

```
"""Load OPENNEURO:ds004194 snapshot 3.0.0 and compute the measures of Brands et al. (2024).

Where each method comes from. "Methods" and "Results" are those of doi:10.1371/journal.pcbi.1012161,
"claims" is claims/brands-2024.yaml, whose header letters (B), (E), (V), (C), (P), (S), (T), (M), (R) are
used here, and "code" is github.com/ABra1993/tAdaptation_ECoG at commit
09cd778fac545d406cba39ba408f0f00fbe39975, the repository the paper links.

(B) The broadband is the authors' own output of their step, derivatives/ECoGBroadband.
(E) Epochs of 819 samples with the onset at index 102, second onsets as in `TWO` (code, timepoints_*.txt).
    Exclusion above mean + 2 SD of the trial maxima (Methods, Trial selection; code for "mean plus").
    Percent signal change per run against 100 to 0 ms before onset (Methods), 200 to 0 ms as a variant (code).
(V), (C), (P), (S), (T) See the functions.
(M), (R) are in dn_models.py.

Standard choices that cannot change a result: files are fetched in parallel; ties in argmax take the first.
"""
import io
import json
import re
import zlib
[... 505 more lines not kept]
```

```
"""The models of Brands et al. (2024) and their fits: (M) and (R) of claims/brands-2024.yaml.

DN: Methods, Equations 2 to 7, with the category factors on the stimulus. L+Q (TTC17) and A+S (TTC19): the paper's
code, models/Models_TTC17.py and Models_TTC19.py at commit 09cd778f. Start values and bounds:
modelling_utils_paramInit.py. scipy.optimize.least_squares, at most 500 evaluations (code).

Residual, two readings of the claims file:
  "vector"  the errors at all samples of all time courses, the usual least squares. The shift is continuous
            (linear interpolation between samples).
  "sum"     the code's: the summed squared error as one residual, and the shift truncated to whole samples, so its
            gradient is zero and it keeps its start value.
least_squares only uses the residual r and Jacobian J through r'r, J'r and J'J. For "vector" these are summed in
compiled code and handed over as an equivalent small system (`compress`), which gives the same steps as the
59,000-element residual (checked in the notebook) in a fraction of the time. Derivatives are analytic, and by
finite difference of the filters for the shift and the time constants.

A stimulus is a sum of boxes, so its convolution with a kernel is a difference of cumulative sums of the kernel.
"""
import math

[... 405 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
for f in ['reproduce_brands_2024.ipynb','cross_validation.ipynb']:
    n=json.load(open(f)); o=open('/tmp/claude/'+f+'.txt','w') if __import__('os').path.isdir('/tmp/claude') else open(__import__('os').environ['TMPDIR']+'/'+f+'.txt','w')
    print(o.name)
    for i,c in enumerate(n['cells']):
        o.write(f"\n=== [{i}] {c['cell_type']}\n"+''.join(c['source'])+'\n')
        for t in c.get('outputs',[]):
            x=''.join(t.get('text',[])) or ''.join(t.get('data',{}).get('text/plain',[])) or '\n'.join(t.get('traceback',[]))
            o.write('--- out\n'+x+'\n')
    o.close(); print(__import__('os').path.getsize(o.name))
E
```

```
/tmp/claude-1001/reproduce_brands_2024.ipynb.txt
178045
/tmp/claude-1001/cross_validation.ipynb.txt
22855
```

**Agent calls Bash**

```bash
head -c 29500 $TMPDIR/reproduce_brands_2024.ipynb.txt
```

```
=== [0] markdown
# Reproducing Brands et al. (2024) from OPENNEURO:ds004194

Paper: Brands et al. (2024), "Temporal dynamics of short-term neural adaptation across human visual cortex", PLOS Computational Biology, [doi:10.1371/journal.pcbi.1012161](https://doi.org/10.1371/journal.pcbi.1012161).

Dataset: [OPENNEURO:ds004194](https://openneuro.org/datasets/ds004194/versions/3.0.0), snapshot 3.0.0, doi:10.18112/openneuro.ds004194.v3.0.0. The paper cites no version. The Brands et al. derivatives first appear in snapshot 2.0.0 (2024-05-03), and 3.0.0 (2025-04-01) is the most recent published one, so it is pinned. Every file is read through the address of this snapshot, and its `id` is printed at the end.

The claims file (`claims/brands-2024.yaml`) was written from the version of record with its Methods, supplement legends and tables, and the paper's code. Letters in parentheses, such as (V) or (T), are the shared methods of its header. Main results use the Methods; choices that only the code makes are variants, and are labelled so.

Two claims need cross-validated fits, which take most of the computing time. They are in `cross_validation.ipynb`; all others are here. None is blocked.

| Claim | Where in the paper | |
|---|---|---|
| `electrodes-visually-responsive` | Methods, Data summary | tested here |
| `electrodes-category-selective` | Methods, Data summary | tested here |
| `fig3c-category-scaling` | Figure 3C | tested in the other notebook |
| `s1a-dn-against-two-channel` | S1A Fig | tested in the other notebook |
| `fig4a-transient-sustained` | Figure 4A | tested here |
| `fig4b-time-to-peak` | Figure 4B, circle markers | tested here |
| `fig4c-fwhm` | Figure 4C, circle markers | tested here |
[... 341 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29501 $TMPDIR/reproduce_brands_2024.ipynb.txt | head -c 29500
```

```
ar(e, f) in files()])
    FIT[m, "stored", False] = {e: table(raw[par(e, f)], sep=" ").iloc[0, 4:].to_numpy(float) for e in ELS if par(e, f) in raw}
PRED = {k: {e: evaluate(k[0], x, variant=k[2])[1] for e, x in d.items()} for k, d in FIT.items() if k[0] in MODELS}
PRED["DN P", "stored", False] = {e: evaluate("DN", x[:6])[1] * x[6:, None, None] for e, x in FIT["DN P", "stored", False].items()}   # factors on the prediction
print("seconds:", round(time.time() - t0), "| electrodes fitted:", len(ELS), "| fits that failed:", sum(not np.isfinite(x).all() for d in FIT.values() for x in d.values()))
for k in NFEV:
    u = np.array([UNEX[k][e] for e in ELS]); q = np.array(list(NFEV[k].values()))
    print(f"{str(k):28s} stopped at 500 evaluations: {(q >= 500).sum():2d} of {len(q)}; variance explained over all samples, median {1 - np.median(u):.3f} (min {1 - u.max():.3f})")
for m in ("DN", "A+S"):
    e2 = [e for e in ELS if e in FIT[m, "stored", False]]
    sse = lambda k, e: ((PRED[k][e] - D72[e]) ** 2).sum()
    print(f"{m}: summed error on the data here, 'sum' over the authors' stored fit, median ratio {np.median([sse((m, 'sum', False), e) / sse((m, 'stored', False), e) for e in e2]):.4f}; 'vector' over stored {np.median([sse((m, 'vector', False), e) / sse((m, 'stored', False), e) for e in e2]):.4f}")
from scipy.optimize import least_squares                       # the condensed system against the plain residual vector
e = LIST79["V1-V3"][0]; sp = MODELS["DN"]
full = least_squares(lambda x: (evaluate("DN", x, D72[e])[1] - D72[e]).ravel(), sp["x0"] + [1] * 6, bounds=(sp["lb"] + [SFL] * 6, sp["ub"] + [SFU] * 6), max_nfev=500)
print(f"check of the condensed least squares, {e}: summed error {2 * full.cost:.6g} with the plain residual vector, {((PRED['DN', 'vector', False][e] - D72[e]) ** 2).sum():.6g} here")
print("authors' stored shift, all electrodes:", sorted({float(x[0]) for x in FIT["DN", "stored", False].values()}))
--- out
seconds: 96 | electrodes fitted: 81 | fits tha
[... 417 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +59001 $TMPDIR/reproduce_brands_2024.ipynb.txt | head -c 29500
```

```
d ( S2(D)–S2(F) Fig ) stimuli were shown

(S2 Fig; Results, Higher visual areas exhibit slower and prolonged responses to single stimuli, paragraph 4)

Preferred category: the largest maximum of the mean response (Results, "eliciting the maximum response"), with the largest mean and the largest d' (code) beside it.

=== [29] code
HOW = {"peak": "largest maximum", "mean": "largest mean", "dprime": "largest d' (code)"}
two_kinds = lambda s1, s2: (lambda sd: (Boot(s1, sd), Boot(s2, sd)))
def js2(X):
    ok, v = 0, {}
    for t, B in zip(("pref", "non"), X):
        m, w = B.med("ttp"), {a: x[5] for a, x in B.med("fwhm").items()}
        p = B.p("ttp", "V1-V3", "LOTC")
        ok += min(m["VOTC"], m["LOTC"]) > m["V1-V3"] and min(w["VOTC"], w["LOTC"]) > w["V1-V3"] and p < A3
        v |= {f"{t} ttp {a}": m[a] for a in AREAS} | {f"{t} p V/V": B.p("ttp", "V1-V3", "VOTC"), f"{t} p V/L": p} | {f"{t} fwhm {a}": w[a] for a in AREAS}
    return "NPR"[ok], v
bd = {f"authors' 79, {t}": two_kinds(neural(LIST79, key=(h, 1)), neural(LIST79, key=(h, 2))) for h, t in HOW.items()}
bd["atlas-labelled only, largest maximum"] = two_kinds(neural(RULE, key=("peak", 1)), neural(RULE, key=("peak", 2)))
RS2 = judged("s2-single-stimulus-independent-of-preference", bd, {"": js2})
[... 432 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +88501 $TMPDIR/reproduce_brands_2024.ipynb.txt | head -c 29500
```

```
ut
first response (b), residual vector                        RRRRR  V1-V3 1.966  VOTC 5.309  LOTC 9.116

--- out
first response (b), residual sum                           RRRRR  V1-V3 5.006  VOTC 8.754  LOTC 9.581

--- out
check: authors' stored fits                                RRRRR  V1-V3 4.526  VOTC 8.648  LOTC 8.757
range over the five seeds, first row: V1-V3 1.748 to 1.878  VOTC 4.894 to 5.401  LOTC 8.126 to 8.148

--- out
residual vector: model minus data (points) by ISI {'V1-V3': [8.2, 2.8, -12.5, -0.7, 4.2, 9.4], 'VOTC': [4.9, 10.3, -1.8, 8.5, 0.9, 8.9], 'LOTC': [11.2, 13.4, 4.1, 10.9, 8.0, 1.4]}
   average, 68% interval over resamples {'V1-V3': [0.1, 3.6], 'VOTC': [2.7, 8.2], 'LOTC': [6.5, 9.8]}

--- out
residual sum: model minus data (points) by ISI {'V1-V3': [11.2, 6.2, -8.4, 3.8, 7.3, 9.6], 'VOTC': [9.4, 14.3, 1.5, 10.9, 3.4, 12.6], 'LOTC': [13.6, 14.9, 3.8, 8.8, 5.7, 4.6]}
   average, 68% interval over resamples {'V1-V3': [3.0, 7.4], 'VOTC': [6.4, 11.1], 'LOTC': [7.1, 10.0]}


=== [45] markdown
[... 322 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +118001 $TMPDIR/reproduce_brands_2024.ipynb.txt | head -c 29900
```

```
code
R8 = judged("fig8-preferred-long-term-recovery", N8, {"": j8})
B = N8["authors' list, first response (a)"](seed("fig8-preferred-long-term-recovery")); show(B, "long", 100); show(B, "avg", 100); show(B, "rec", 100, MS)
cat_patients("authors' list", lambda e, h, i: neural(e, key=(h, i)))
--- out
authors' list, first response (a)                          RRRRR  long pref 59.69  long non 77.4  p 0  avg pref 40.62  avg non 49.79  p avg 0

--- out
authors' list, first response (b)                          RRRRR  long pref 59.5  long non 76.08  p 0  avg pref 40.68  avg non 48.68  p avg 0.004

--- out
own selection, first response (a)                          RRRRR  long pref 47.76  long non 76.53  p 0  avg pref 33.66  avg non 49.07  p avg 0

--- out
own selection, first response (b)                          RRRRR  long pref 47.77  long non 75.11  p 0  avg pref 33.33  avg non 47.29  p avg 0.001

--- out
variant: 200 ms baseline                                   RRRRR  long pref 60.02  long non 77.46  p 0  avg pref 40.55  avg non 49.84  p avg 0

--- out
[... 360 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +147901 $TMPDIR/reproduce_brands_2024.ipynb.txt | head -c 29900; ls $TMPDIR
```

```
<persisted-output>
Output too large (29.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/6882045f-19a0-4c5c-8955-88cc50366dcf/tool-results/bo5btln50.txt

Preview (first 2KB):
             PPPPP  data V1-V3 60.38  data VOTC 51.45  data LOTC 47.39  model V1-V3 83.35  model VOTC 79.41  model LOTC 78.55  range 17 ms 3.294  range 533 ms 4.589

--- out
atlas-labelled only, residual sum                          RRRRR  data V1-V3 60.38  data VOTC 51.45  data LOTC 47.39  model V1-V3 94.61  model VOTC 87.88  model LOTC 81.69  range 17 ms 22.26  range 533 ms 0.9872

--- out
variant: decay restarts at own ISI                         RRRRR  data V1-V3 60.03  data VOTC 50.98  data LOTC 47.48  model V1-V3 88.36  model VOTC 82.73  model LOTC 83.64  range 17 ms 6.835  range 533 ms 0.9999

--- out
check: authors' stored fits                                RRRRR  data V1-V3 60.03  data VOTC 50.98  data LOTC 47.48  model V1-V3 91.8  model VOTC 82.64  model LOTC 77.92  range 17 ms 22.35  range 533 ms 0.14
range over the five seeds, first row: data V1-V3 59.98 to 60.19  data VOTC 50.98 to 51.17  data LOTC 47.48 to 47.59  model V1-V3 83.3 to 83.41  model VOTC 78.03 to 78.31  model LOTC 78.58 to 78.64  range 17 ms 4.639 to 5.168  range 533 ms 3.763 to 4.492
residual vector

--- out
  rec   V1-V3  17 56.9 [52.8, 61.7]  33 74.7 [72.9, 76.6]  67 86.7 [85.8, 87.6]  134 95.4 [94.5, 96.4]  267 94.8 [93.1, 96.7]  533 91.5 [88.6, 94.9]
  rec   VOTC   17 52.2 [49.3, 55.1]  33 71.4 [68.4, 74]  67 80.5 [77.3, 82.9]  134 88.4 [85, 91]  267 89.6 [86.9, 92.4]  533 87.8 [84.2, 91.2]
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +177801 $TMPDIR/reproduce_brands_2024.ipynb.txt; cat $TMPDIR/cross_validation.ipynb.txt
```

```
ationECoG/data_subjects/sub-p13/epochs_b/*.txt': 1, 'derivatives/Brandsetal2024TemporalAdaptationECoG/data_subjects/sub-p14/epochs_b/*.txt': 1}
sha1 of the sorted list of all names and ids: 96abffcb0c39f3bdecfd0111b47bf39c766d74b2
minutes: 7.8


=== [0] markdown
# Brands et al. (2024): cross-validated model comparison

Paper: Brands et al. (2024), "Temporal dynamics of short-term neural adaptation across human visual cortex", PLOS Computational Biology, [doi:10.1371/journal.pcbi.1012161](https://doi.org/10.1371/journal.pcbi.1012161).

Dataset: [OPENNEURO:ds004194](https://openneuro.org/datasets/ds004194/versions/3.0.0), snapshot 3.0.0, doi:10.18112/openneuro.ds004194.v3.0.0. The paper cites no version. The Brands et al. derivatives first appear in snapshot 2.0.0 (2024-05-03), and 3.0.0 (2025-04-01) is the most recent published one, so it is pinned. Every file is read through the address of this snapshot, and its `id` is printed at the end.

The claims file (`claims/brands-2024.yaml`) was written from the version of record with its Methods, supplement legends and tables, and the paper's code. Letters in parentheses, such as (V) or (T), are the shared methods of its header. Main results use the Methods; choices that only the code makes are variants, and are labelled so.

This notebook holds the two claims that need cross-validated fits; the others, the data check and the findings are in `reproduce_brands_2024.ipynb`.

| Claim | Where in the paper | |
|---|---|---|
| `electrodes-visually-responsive` | Methods, Data summary | tested in the other notebook |
| `electrodes-category-selective` | Methods, Data summary | tested in the other notebook |
[... 250 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os
s=open(os.environ['TMPDIR']+'/reproduce_brands_2024.ipynb.txt').read()
i=s.index('=== [73]');print(len(s)-i);print(s[i:i+28000])
E
```

```
28149
=== [73] markdown
## Check against the values the authors stored

`data_figures/` holds the numbers behind the paper's figures. They are compared with this notebook's result under the code's choices (200 ms baseline, running average, different-image pairs in the first response, code's half maximum).

=== [74] code
g = lambda p: np.load(io.BytesIO(fetch(BRANDS + f"data_figures/{p}.npy")))
C = Boot(neural(LIST79, base=102, how="b", mix=True), 0); D = DNM["authors' 79, residual sum (code)"](0)
for q, p in (("ttp", "Fig4/ttp"), ("avg", "Fig6/adaptation"), ("long", "Fig6/intercept")):
    for b, x in ((C, "_avg"), (D, "_avg_model")):
        print(f"{p + x:28s} stored {np.round(g(p + x).ravel(), 3).tolist()}  here {[round(float(b.med(q)[a]), 3) for a in AREAS]}")
for b, x in ((C, "_avg"), (D, "_avg_model")):
    s = g("Fig4/fwhm" + x); h = np.array([b.med("fwhm_code")[a] for a in AREAS]); h2 = np.array([b.med("fwhm")[a] for a in AREAS])
    print(f"Fig4/fwhm{x}: largest difference {np.abs(s - h).max():.3f} s with the code's half, {np.abs(s - h2).max():.3f} s with half of the maximum")
c = N8["variant: all of the code's choices"](0)
print("Fig8/intercept_avg stored", g("Fig8/intercept_avg").round(3).tolist(), "here", [round(float(c.med("long")[k]), 3) for k in ("pref", "non")])
--- out
Fig4/ttp_avg                 stored [0.105, 0.131, 0.168]  here [0.105, 0.131, 0.168]

[... 337 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; grep -n -i -E "bootstrap|sign test|bonferroni|least.squares|cross-valid|z-score|full-width|recovery|d ?′|excluding scrambled|preferred|maximum response|baseline" 10.1371-journal.pcbi.1012161.txt | cut -c1-900 | head -c 29000
```

```
9:Neural responses in visual cortex adapt to prolonged and repeated stimuli. While adaptation occurs across the visual cortex, it is unclear how adaptation patterns and computational mechanisms differ across the visual hierarchy. Here we characterize two signatures of short-term neural adaptation in time-varying intracranial electroencephalography (iEEG) data collected while participants viewed naturalistic image categories varying in duration and repetition interval. Ventral- and lateral-occipitotemporal cortex exhibit slower and prolonged adaptation to single stimuli and slower recovery from adaptation to repeated stimuli compared to V1-V3. For category-selective electrodes, recovery from adaptation is slower for preferred than non-preferred stimuli. To model neural adaptation we augment our delayed divisive normalization (DN) model by scaling the input strength as a function of stimul
23:Together, these findings suggest that adaptation signatures differ across the visual hierarchy and that this may reflect differences in history-dependent normalization. However, in most studies, the stimuli were noise patches or simple contrast patterns, which primarily drive responses in lower-level areas. Thus, the observed differences across areas may reflect suboptimal stimuli for higher visual areas, rather than systematic differences in temporal adaptation. Further, neural adaptation also may vary within an area, depending on stimulus type. Monkey and human fMRI studies find that in visual areas with increased sensitivity to stimulus categories such as faces or bodies, preferred stimuli elicit stronger RS than non-preferred stimuli [ 3 , 29 , 30 ]. Thus, to compare and model adaptation across the visual hierarchy, stimulus effectiveness must be considered.
27:Our results yield three insights. First, we demonstrate systematic differences in neural adaptation between lower and higher human visual areas: lower areas show faster transient-sustained dynamics and faster recovery 
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; sed -n '75p;77p;121,125p;167p;175p;183p;199p' *.txt | cut -c1-2500; sed -n '193p;215,235p' *.txt | cut -c1-2600; python3 -c "import numba,scipy,threadpoolctl,requests,savgol" ; mkdir -p $TMPDIR/gh $TMPDIR/xml; cd $TMPDIR; curl -s -m 60 "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11166327/fullTextXML" -o xml/p.xml; ls -la xml; for f in mkFigure7.py models/Models_TTC19.py models/Models_TTC17.py modelling_utils_paramInit.py mkFigure4.py utils.py; do curl -s -m 60 "https://raw.githubusercontent.com/ABra1993/tAdaptation_ECoG/09cd778fac545d406cba39ba408f0f00fbe39975/$f" -o gh/$(basename $f); done; wc gh/*
```

Result: the fetched text is not kept.

**Agent**

The network works, so I'm checking the helper functions against the paper's equation, the authors' linked code and the archive's file list.

**Agent calls Bash**

```bash
cd $TMPDIR; python3 - <<'E'
import re
s=open('xml/p.xml').read()
i=s.find('Category-selectivity of an electrode was measured'); print(re.sub(r'\s+',' ',s[i:i+2200]))
E
grep -n -i -E "param|names|bounds|median|load|\[:, *[0-9]|n_iter|ylabel|title" gh/mkFigure7.py | head -90
```

```
Category-selectivity of an electrode was measured as <italic toggle="yes">d</italic>′: <disp-formula id="pcbi.1012161.e002"><alternatives><graphic xmlns:xlink="http://www.w3.org/1999/xlink" id="pcbi.1012161.e002g" position="anchor" orientation="portrait" xlink:href="pcbi.1012161.e002.jpg"><?image-name pcbi.1012161.e002.jpg?><?image-size 25327?><?image-md5 a8c71a161a3d271435503bdf969a6f33?><?image-image-server-status NEVER_LOAD?><?image-original-height 69?><?image-original-width 123?><?image-scaled-height 69?><?image-scaled-width 123?><?image-cloudpmc-urn urn:cdn:blobs/60b0/11166327/a8c71a161a3d/pcbi.1012161.e002.jpg?></graphic><mml:math xmlns:mml="http://www.w3.org/1998/Math/MathML" id="M2" display="block" overflow="scroll"><mml:mtable displaystyle="true"><mml:mtr><mml:mtd columnalign="right"><mml:mrow><mml:msup><mml:mi>d</mml:mi><mml:mo>′</mml:mo></mml:msup><mml:mo>=</mml:mo><mml:mfrac><mml:mrow><mml:msub><mml:mover accent="true"><mml:mi>X</mml:mi><mml:mo>¯</mml:mo></mml:mover><mml:mrow><mml:mi>c</mml:mi><mml:mi>a</mml:mi><mml:mi>t</mml:mi></mml:mrow></mml:msub><mml:mo>-</mml:mo><mml:msub><mml:mover accent="true"><mml:mi>X</mml:mi><mml:mo>¯</mml:mo></mml:mover><mml:mrow><mml:mi>o</mml:mi><mml:mi>t</mml:mi><mml:mi>h</mml:mi><mml:mi>e</mml:mi><mml:mi>r</mml:mi></mml:mrow></mml:msub></mml:mrow><mml:mfrac><mml:msqrt><mml:mrow><mml:msubsup><mml:mi>σ</mml:mi><mml:mrow><mml:mi>c</mml:mi><mml:mi>a</mml:mi><mml:mi>t</mml:mi></mml:mrow><mml:mn>2</mml:mn></mml:msubsup><mml:mo>+</mml:mo><mml:msubsup><mml:mi>σ</mml:mi><mml:mrow><mml:mi>o</mml:mi><mml:mi>t</mml:mi><mml:mi>h</mml:mi><mml:mi>e</mml:mi><mml:mi>r</mml:mi></mml:mrow><mml:mn>2</mml:mn></mml:msubsup></mml:mrow></mml:msqrt><mml:mn>2</mml:mn></mml:mfrac></mml:mfrac></mml:mrow></mml:mtd></mml:mtr></mml:mtable></mml:math></alternatives> <label>(1)</label></disp-formula> where <italic toggle="yes">X</italic><sub><italic toggle="yes">cat</italic></sub> and <italic toggle="yes">σ</italic><sub><italic toggle="yes">cat</italic>
[... 53 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n 1,486p gh/Models_TTC19.py | grep -v '^\s*#' | head -c 13000; cat gh/modelling_utils_paramInit.py | head -120; python3 -c "import scipy,pandas,requests,numpy;print(numpy.__version__)"; pip download numba 2>&1 | tail -1
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > q.py <<'E'
import json,urllib.request
q='{ snapshot(datasetId: "ds004194", tag: "3.0.0") { files(recursive: true) { filename size directory id urls } } }'
r=urllib.request.Request("https://openneuro.org/crn/graphql",data=json.dumps({"query":q}).encode(),headers={"Content-Type":"application/json","User-Agent":"generic-client"})
f=json.load(urllib.request.urlopen(r,timeout=300))["data"]["snapshot"]["files"]
json.dump(f,open('files.json','w'))
print(len(f))
for x in f:
    if 'data_figures' in x['filename'] and not x['directory']: print(x['size'],x['filename'])
E
python3 q.py | cut -c1-200 | head -150
```

```
import numpy as np
import math
import matplotlib.pyplot as plt
import pandas as pd

def generate_stimulus_timecourse(trial, cond, dir):
    """ Generates stimulus timecourse

    params
    -----------------------
    trial : string
        indicates type of trial (e.g. 'onepulse')
    cond : int
        ISI condition
    dir : str
        root directory

    returns
    -----------------------
    T_input : array dim(1, T)
[... 545 more lines not kept]
```

```
14501
160 derivatives/Brandsetal2024TemporalAdaptationECoG/data_figures/SFig8/adaptation_CI.npy
160 derivatives/Brandsetal2024TemporalAdaptationECoG/data_figures/SFig8/adaptation_CI_model.npy
144 derivatives/Brandsetal2024TemporalAdaptationECoG/data_figures/SFig8/adaptation_avg.npy
144 derivatives/Brandsetal2024TemporalAdaptationECoG/data_figures/SFig8/adaptation_avg_model.npy
160 derivatives/Brandsetal2024TemporalAdaptationECoG/data_figures/SFig8/intercept_CI.npy
160 derivatives/Brandsetal2024TemporalAdaptationECoG/data_figures/SFig8/intercept_CI_model.npy
144 derivatives/Brandsetal2024TemporalAdaptationECoG/data_figures/SFig8/intercept_avg.npy
144 derivatives/Brandsetal2024TemporalAdaptationECoG/data_figures/SFig8/intercept_avg_model.npy
160 derivatives/Brandsetal2024TemporalAdaptationECoG/data_figures/SFig7/adaptation_CI.npy
160 derivatives/Brandsetal2024TemporalAdaptationECoG/data_figures/SFig7/adaptation_CI_model.npy
144 derivatives/Brandsetal2024TemporalAdaptationECoG/data_figures/SFig7/adaptation_avg.npy
144 derivatives/Brandsetal2024TemporalAdaptationECoG/data_figures/SFig7/adaptation_avg_model.npy
160 derivatives/Brandsetal2024TemporalAdaptationECoG/data_figures/SFig7/intercept_CI.npy
160 derivatives/Brandsetal2024TemporalAdaptationECoG/data_figures/SFig7/intercept_CI_model.npy
144 derivatives/Brandsetal2024TemporalAdaptationECoG/data_figures/SFig7/intercept_avg.npy
144 derivatives/Brandsetal2024TemporalAdaptationECoG/data_figures/SFig7/intercept_avg_model.npy
176 derivatives/Brandsetal2024TemporalAdaptationECoG/data_figures/SFig5/adaptation_CI.npy
176 derivatives/Brandsetal2024TemporalAdaptationECoG/data_figures/SFig5/adaptation_CI_model.npy
152 derivatives/Brandsetal2024TemporalAdaptationECoG/data_figures/SFig5/adaptation_avg.npy
[... 82 more lines not kept]
```

**Agent**

Equation 1 matches the claims file's reading. Next I'll install the numeric packages in a temporary environment and compare the notebook's model code with the authors' classes on synthetic input.

**Agent calls Bash**

```bash
cd $TMPDIR; python3 -m venv v && v/bin/pip -q install numba scipy pandas requests threadpoolctl matplotlib 2>&1 | tail -2
curl -s -m 60 https://raw.githubusercontent.com/ABra1993/tAdaptation_ECoG/09cd778fac545d406cba39ba408f0f00fbe39975/models/Models_csDN.py -o gh/Models_csDN.py; curl -s -m 60 "https://api.github.com/repos/ABra1993/tAdaptation_ECoG/git/trees/09cd778fac545d406cba39ba408f0f00fbe39975?recursive=1" | grep '"path"' ; grep -n "def \|return\|sustained\|transient\|weighted" gh/Models_TTC17.py | head -60; grep -n -A60 "def estimate_first_pulse\|def r_squared\|def objective\|def OF" gh/utils.py | head -150
```

**Agent calls Bash**

```bash
cd $TMPDIR; mkdir -p t; cp ~/work/_temp/work/*.py t/; cat > t/test1.py <<'E'
import numpy as np, sys, math
sys.path.insert(0,'.')
from ecog_adaptation import *
from dn_models import *
import dn_models as dm
rng=np.random.default_rng(0)
# DN brute force
def dnb(p,sf,j):
    sh,sc,t1,n,sg,t2=p; s=np.zeros(NT)
    for b in range(0,4,2):
        if BOX[j,b+1]: s[BOX[j,b]:BOX[j,b+1]]=1
    s=np.r_[np.zeros(int(sh)),s*sf][:NT]
    t=np.arange(NT)/FS; h=t/t1*np.exp(-t/t1); h/=h.sum(); g=np.exp(-t/t2); g/=g.sum()
    L=np.convolve(s,h)[:NT]; P=np.convolve(L,g)[:NT]
    return sc*L**n/(sg**n+P**n)
p=[30,1.3,.03,1.2,.3,.2]; sf=[.5,1,2,.7,1.5,.3]
y=evaluate('DN',np.r_[p,sf])[1]
print('DN maxdiff',max(abs(dnb(p,sf[c],j)-y[c,j]).max() for c in range(6) for j in range(12)))
# A+S and L+Q brute
def g(tau,n):
    t=np.arange(NT)/FS*1000; return (t/tau)**(n-1)*np.exp(-t/tau)/(tau*math.factorial(n-1))
def stim(j,sf,sh):
    s=np.zeros(NT)
    for b in range(0,4,2):
        if BOX[j,b+1]: s[BOX[j,b]:BOX[j,b+1]]=sf
    return np.r_[np.zeros(int(sh)),s][:NT]
def asb(p,sf,j,own=False):
    sh,sc,w,tau,k1,k2,al,la=p; s=stim(j,sf,sh); S=np.convolve(s,g(tau,9))[:NT]; C=np.convolve(s,1.44*(g(tau,9)-g(1.33*tau,10)))[:NT]
    a=np.zeros(NT); st=np.argwhere(T>0)[0][0]; a[st:]=np.exp(-np.arange(NT-st)/al)
    if j>5:
        isi=np.array([17,33,67,133,267,533])/1000; c=j-6
        st=np.argwhere(T>.133+isi[c if own else c-1])[0][0]; a[st:]=np.exp(-np.arange(NT-st)/al)
    cp=np.clip(C,0,None); cn=np.clip(-C,0,None)
    tr=1-np.exp(-(cp/la)**k1)+1-np.exp(-(cn/la)**k2)
    return sc*(w*tr+(1-w)*S*a)
p=[30,2,.5,4.93,.4,.3,500,.1]
for v in (False,True):
    y=evaluate('A+S',np.r_[p,sf],variant=v)[1]
    print('A+S',v,max(abs(asb(p,sf[c],j,v)-y[c,j]).max() for c in range(6) for j in range(12)))
# gradient check
for m,x in (('DN',np.r_[[30.4,1.3,.03,1.2,.3,.2],sf]),('A+S',np.r_[[30.4,2,.5,4.93,.4,.3,500,.1],sf]),('L+Q',np.r_[[30.4,1.2,.4],sf])):
    d=rng.normal(size=(6,12,NT))+.5; M=evaluate(m,x,d,grad=2)[0]; k=len(x); J=M[:k,-1]; f=[]
    for i in range(k):
        h=1e-5*max(abs(x[i]),1e-3); a=x.copy();a[i]+=h;b=x.copy();b[i]-=h
        f.append((evaluate(m,a,d)[0][-1,-1]-evaluate(m,b,d)[0][-1,-1])/2/h/2)
    print(m,'grad rel err',np.abs(np.array(f)/J-1).max())
# fwhm on gaussian
w=np.exp(-.5*((T-.2)/.05)**2); print('fwhm',fwhm(w[None])[0],2.3548*.05, 'ttp',time_to_peak(w[None])[0])
# recovery: linear system
k=np.exp(-np.maximum(T,0)/.1)*(T>=0); one=np.zeros((1,6,NT)); two=np.zeros((1,6,NT))
one[0,3]=k
for i in range(6):
    d=TWO[i][2]-ON; two[0,i]=k; two[0,i,TWO[i][2]:]+= .6*k[ON:NT-d]
f=first_response(one,two); print('recovery',recovery(f,two)[0].round(3))
print('logfit',log_fit(np.array([.9+.1*np.log(np.array([17,33,67,133,267,533])/1000)])))
print('onset',onset(np.where((T>.05)&(T<.4),1.,0)))
E
cd t && ../v/bin/python test1.py
```

Result: the fetched text is not kept.

```
DN maxdiff 6.217248937900877e-15
A+S False 2.7762863341607158e-08
A+S True 2.7762863341607158e-08
DN grad rel err 7.818822077565457e-06
A+S grad rel err 0.0010588741011525737
L+Q grad rel err 3.393501054604897e-07
fwhm 0.1171875 0.11774000000000001 ttp 0.19921875
recovery [0.6 0.6 0.6 0.6 0.6 0.6]
logfit (array([0.9]), array([0.1]))
onset 26
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/gh; B=https://raw.githubusercontent.com/ABra1993/tAdaptation_ECoG/09cd778fac545d406cba39ba408f0f00fbe39975; for f in mkFigure/Fig7.png mkFigure/SuppFig1.png mkSuppFigure1.py modelling_utils_fitObjective.py mkFigure9.py analysis_selectElectrodes.py; do curl -s -m 50 $B/$f -o $(basename $f) & done; wait; ls -la; grep -n -i "p_value\|sign\|alpha\|0.05\|boot" mkSuppFigure1.py | head -50; grep -v '^\s*$' modelling_utils_fitObjective.py | tail -45; grep -n "d_prime\|dprime\|std\|mean(" analysis_selectElectrodes.py | head -40; ../v/bin/pip -q install pillow; ../v/bin/python - <<'E'
from PIL import Image
for f in('Fig7.png','SuppFig1.png'):
    i=Image.open(f);print(i.size);i.thumbnail((1800,1800));i.convert('RGB').save(f[:-4]+'_s.png')
E
```

```
total 792
drwxr-xr-x  2 runner runner   4096 Dec 30 00:06 .
drwx------ 10 runner runner   4096 Dec 30 00:06 ..
-rw-r--r--  1 runner runner 562990 Dec 30 00:06 Fig7.png
-rw-r--r--  1 runner runner   8734 Dec 30 00:05 Models_TTC17.py
-rw-r--r--  1 runner runner  13835 Dec 30 00:05 Models_TTC19.py
-rw-r--r--  1 runner runner     14 Dec 30 00:06 Models_csDN.py
-rw-r--r--  1 runner runner  49797 Dec 30 00:06 SuppFig1.png
-rw-r--r--  1 runner runner  15586 Dec 30 00:06 analysis_selectElectrodes.py
-rw-r--r--  1 runner runner  31282 Dec 30 00:05 mkFigure4.py
-rw-r--r--  1 runner runner  24372 Dec 30 00:05 mkFigure7.py
-rw-r--r--  1 runner runner  12825 Dec 30 00:06 mkFigure9.py
-rw-r--r--  1 runner runner  11476 Dec 30 00:06 mkSuppFigure1.py
-rw-r--r--  1 runner runner   7915 Dec 30 00:06 modelling_utils_fitObjective.py
-rw-r--r--  1 runner runner   6718 Dec 30 00:05 modelling_utils_paramInit.py
-rw-r--r--  1 runner runner  28704 Dec 30 00:05 utils.py
48:electrodes_visuallyResponsive = pd.read_csv(dir+'data_subjects/electrodes_visuallyResponsive_manuallyAssigned.txt', header=0, index_col=0, delimiter=' ')
110:            # bootstrapping procedure
116:                boot = resample(idx_temp, replace=True, n_samples=n_samples)
119:                data_boot = np.zeros(n_samples)
[... 90 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/gh/Fig7_s.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/gh; ../v/bin/python - <<'E'
from PIL import Image
i=Image.open('Fig7.png').convert('RGB');w,h=i.size;i.crop((int(w*.6),0,w,h)).resize((1300,1900)).save('c.png')
E
sed -n 225,340p mkSuppFigure1.py; grep -n "nonpref\|argmin\|boot\|denom" mkFigure9.py | head -50
```

```
# save figure
plt.tight_layout()
plt.savefig(dir+'/mkFigure/SuppFig1.svg', format='svg')
plt.savefig(dir+'/mkFigure/SuppFig1') 
# plt.show()

# ############################################################### STATISTICS avg
# ##############################################################################

# statistical testing
alpha   = 0.05
mc      = len(model)
# mc = 1


# # TTC17 vs. TTC19
# sample1 = medians_avg[:, 0]
# sample2 = medians_avg[:, 1]
# param_diffs = sample1 - sample2

[... 123 more lines not kept]
```

**Agent**

## A. Outcomes

No claim is treated as blocked, and I agree. That makes 30 claims: 25 reproduced, 4 partially reproduced, 1 not reproduced. Five letters such as RRPRR are the notebook's outcomes over its five seeds.

| Claim | My outcome | Reason |
|---|---|---|
| electrodes-visually-responsive | reproduced | With the z-score over trials (the code's reading), 74 atlas-labelled electrodes pass against 73. With the six hand-assigned ones the total is 80 = 17/15/48. The Methods' literal "across time samples" gives 97 to 121 and fails. The criterion needs only one reading. |
| electrodes-category-selective | partially_reproduced | The best Methods reading gives 26/8/1 against 26/12/6, so one count is in tolerance. Only the code's rule, a variant, gives 26/12/6. |
| fig3c-category-scaling | reproduced | Median R2 is higher with scaling in all three areas, under both residuals and all seeds (0.363→0.516, 0.111→0.314, 0.303→0.428). |
| s1a-dn-against-two-channel | partially_reproduced | DN beats L+Q in V1-V3 and LOTC (p ≤ 0.005). DN does not beat A+S in V1-V3 (p 0.41 vector, 0.11 sum). "On par" in VOTC and LOTC holds. |
| fig4a-transient-sustained | reproduced | The level at 267 to 533 ms is 0.29/0.58/0.59 of peak. Both readings give RRRRR. |
| fig4b-time-to-peak | reproduced | 0.106/0.131/0.168 s, with both starred pairs at p ≤ 0.002. |
| fig4c-fwhm | reproduced | Wider at 6 of 6 durations in both areas, with 6 significant in LOTC and 2 to 4 in VOTC. Atlas-only gives PPPRR. |
| fig4c-fwhm-grows-with-duration | reproduced (criterion only) | Growth is positive in both areas and LOTC's mean difference is larger. "To a lesser degree for VOTC" is not supported; see B3. |
| fig4c-lotc-more-sustained-than-votc | reproduced | RPRRR. At 67 ms p is 0.003 to 0.011, around the 0.008 threshold; at 267 ms p = 0. |
| fig4-dn-predicts-response-shape | reproduced | Time-to-peak and all six widths are in order, and LOTC is significant at 6 of 6, under both residuals. |
| s2-single-stimulus-independent-of-preference | reproduced | Holds for preferred and non-preferred stimuli, in data and model, under every definition of preference. |
| fig5a-repetition-suppression | reproduced | Maximum recovery is 85/70/72%, and slopes are positive with intervals above zero. |
| fig5b-second-response-shape | partially_reproduced | The peak is higher in V1-V3 (0.83/0.77/0.75). Reading (b) of the decay fails for LOTC (1.12 against 1.09), and reading (a) is confounded; see B1. |
| fig6a-recovery-at-longest-isi | reproduced | 84.8/69.8/71.9% against 88/71/73%, all in tolerance. |
| fig6b-average-recovery | reproduced, fragile | 60.0/51.2/47.5%. V1-V3 against VOTC has p 0.003 to 0.008 (RRPRR); atlas-only gives PPPPP (p 0.016). |
| fig6c-long-term-recovery | reproduced | 91.4/74.9/74.5%, both p = 0. |
| fig6-dn-predicts-recovery | reproduced | All three starred comparisons are significant under both residuals. Atlas-only slips to P on some seeds. |
| fig6b-dn-underestimates-suppression | reproduced | Model minus data is +5.3 (VOTC) and +8.1 (LOTC) points. V1-V3 is also overpredicted (+1.8 vector, +4.8 sum). |
| s4-s5-area-differences-by-preference | reproduced | All four differences are larger for preferred stimuli, in data and model. |
| fig7ab-slower-normalization | reproduced | Rises are later in VOTC and LOTC. The lingering pool is 0.07/0.56/0.58 (vector) and 0.03/0.34/0.45 (sum). |
| fig7c-tau1 | reproduced | 0.026/0.038/0.047 (vector) and 0.016/0.048/0.080 (sum); 68% intervals do not overlap V1-V3. |
| fig7c-exponent | not_reproduced | The vector residual gives 1.06/0.77/0.70, lower in both areas. The sum residual gives 1.03/1.05/0.96, P only through a 0.014 VOTC excess with overlapping intervals. No reading supports the claim for LOTC. |
| fig8-preferred-long-term-recovery | reproduced | 59.7 against 77.4%, p = 0; also holds in the own selection. |
| fig8c-difference-at-long-isi | reproduced | 15.4 against 5.8 points in reading (a), 11.3 against 6.8 in (b). |
| fig8-dn-predicts-preference-effect | reproduced | 68.4 against 81.5% (vector), p = 0. The variant scaling the prediction gives only P. |
| fig8c-dn-overestimates-nonpreferred-recovery | reproduced | +12.0 and +10.1 points in the two readings; both residuals agree. |
| s7-s8-preference-effect-by-threshold | reproduced | Data differences are 17.4/16.9/24.0 points and model 13.1/15.2/21.0, all p = 0. The data meet reading (a) only. |
| fig9-lingering-normalization-preferred | reproduced | The ratio is 2.71 against 0.79 (vector) and 2.36 against 0.70 (sum), with the difference interval above zero. |
| s1bc-two-channel-response-shape | partially_reproduced | The width part holds. After 533 ms, the main reading, the offset test fails because the data also show tiny local maxima; see B4. |
| s1d-two-channel-recovery | reproduced | A+S recovery is 83/78/79% against 60/51/47%. The range narrows from 17 to 533 ms: 4.8→3.8 (vector), 22.4→1.1 (sum). Atlas-only vector gives P. |

## B. Problems

1. **[affects a conclusion] Cell 34, `shape`, fig5b reading (a).** The area after the peak is not divided by peak height, so a lower peak alone lowers this "decay" measure.
   - Dividing the printed medians by the peak ratios gives about 1.04 (V1-V3), 0.88 (VOTC) and 1.06 (LOTC).
   - LOTC then shows no faster decay, which agrees with reading (b). The RRRRR rows should not count as independent evidence of decay. The claims file defines this reading, so the weakness starts there.

2. **[affects a conclusion] Cell 54, fig7c-exponent.** The table is re-sorted to put "residual sum" first ("the reading adopted here first").
   - Every other model claim leads with "vector", and claims file (M) lists that first as the usual least squares. No reason is given in what I was shown.
   - The switch turns NNNNN into PPPPP, although "vector" fits 76 of 79 electrodes better. "Sum" is the authors' actual objective, but adopting it for one claim needs a stated reason.
   - According to the claims file, the published panel shows n at about 1.5/0.7/0.5. That is close to the stored *scale* medians (1.66/0.76/0.54), not the stored n (1.00/1.03/0.97). `mkFigure/Fig7.png` in the authors' repository plots n at about 1.00/1.03/0.97.
   - The published panel may therefore be mislabelled, so "agrees with the figure" would be weak support.

3. **[affects a conclusion] Cell 23 and the claims file, fig4c-fwhm-grows.** The paper says the *growth* is smaller in VOTC. The criterion tests the *mean difference* instead.
   - Measured growth is larger in VOTC (0.201 against 0.150 s), and LOTC grows more in only 17.7% of resamples. Rank correlation does favour LOTC (0.94 against 0.70).
   - The outcome should carry this caveat.

4. **[affects a conclusion] Cell 70, `offset_peak`, s1bc.** Any local maximum above the offset value counts, at any time up to the end of the epoch, with no noise margin.
   - At 533 ms the data "have" offset responses of 0.029/0.009/0.016 of peak, while the model has 0.217 in LOTC. A real contrast is scored as absent.
   - At 267 ms the vector R rests on a model bump of 0.012. The authors' stored fits give P under both readings.

5. **[affects a conclusion] Cell 11, category-selective counts.**
   - The electrode pool (79, all atlas-labelled, every electrode) is an extra choice not in claims file (C). P depends on it; the other pools give N.
   - The match at 26 is partly coincidental, since only 14 electrodes are shared with the authors' 26.
   - The claims file says d' has no stated time range, but only the whole epoch was run. A post-onset window could change the counts.

6. **[does not affect a conclusion] Area and patient are confounded.** 14 of 17 V1-V3 electrodes are from p14, and 34 of 47 LOTC electrodes are from p11.
   - Within p14, V1-V3 and LOTC barely differ: time-to-peak 0.100 and 0.100 s, FWHM at 533 ms 0.111 and 0.104 s, average recovery 59 and 58%. Long-term recovery is higher in LOTC (102 against 93%).
   - p13 does show the time-to-peak, width and recovery differences, with three electrodes per area.
   - The bootstrap follows the paper but treats electrodes as independent. This limits every area claim.

7. **[does not affect a conclusion] Borderline p-values.** fig6b-average-recovery and fig4c-lotc-more-sustained sit on the 0.008 threshold and change with the seed. They should be reported as fragile.

8. **[does not affect a conclusion] Cell 13, convergence.** 78 of 81 DN "sum" fits and 28 of 81 A+S "sum" fits stop at the 500-evaluation cap, so their parameters depend on the stopping point. The A+S "sum" fits have about 9% lower error than the authors' stored fits, which may help explain the smaller DN advantage in S1A.

9. **[does not affect a conclusion] `cross_validation.ipynb`, cells 6 and 8.** The "sum" residual uses one draw of the folds. Its five letters vary only the bootstrap.

10. **[does not affect a conclusion] Cell 9.** The six hand-assigned electrodes are added from the authors' list, which the notebook discloses. The atlas-only count passes without them.

**What I checked and found correct**
- DN predictions match an independent brute-force version to 1e-14, and A+S to 3e-8 in both decay variants. I wrote the A+S check from the authors' `Models_TTC19.py`.
- Analytic gradients agree with finite differences for all three models (within 0.1%).
- `fwhm`, `time_to_peak`, `first_response` with `recovery`, `log_fit` and `onset` return the expected values on synthetic input.
- Equation 1 in the article XML has the 2 outside the square root, as implemented.
- Held-out conditions are excluded from each fit, so I found no train/test leakage.
- Epochs, exclusions and trial counts match the authors' files in the notebook's data check.

## C. What I could not check

- **Protocol and archive page.** `docs/protocol.md` and `docs/archives/` were not among my files. Where readings differ, I used the claims file's main reading and the authors' 79 electrodes.
- **Raw-data steps.** I did not download data or re-run the notebook. The broadband recipe was checked on one run and three electrodes of p14. The same correlation for one run per patient would settle it.
- **Decay in fig5b.** A bootstrap of area after the peak divided by peak height would settle B1.
- **d' time window.** Counts with d' computed from stimulus onset, or from 0 to 533 ms, would settle B5.
- **Offset response.** Offset size with a 68% interval, limited to a short window after offset, would settle B4.
- **Figure 7C.** The archive listing shows stored values in `data_figures/Fig7/` (`*_n_avg.npy`, `*_tau_avg.npy` and others). The notebook does not compare them. Printing them beside the fitted n and scale would test the mislabelling.
- **S1A fits.** The cross-validation notebook prints no evaluation counts or bound hits per fold, so I could not judge convergence there.
- **Published figures.** I relied on the claims file for values read by eye. I viewed only the repository's Figure 7, which differs from its description of the published one.

## End of run

26 turns, 3 minutes, $2.24 at API prices, result: success.
