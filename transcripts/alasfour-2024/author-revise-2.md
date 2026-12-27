# alasfour-2024 · author-revise-2 · run 48011951689

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/alasfour-2024/verifier-2-report.md; ls entries/alasfour-2024; ls entries/alasfour-2024/*
```

```
Tue Dec  8 07:44:26 UTC 2026
**Round 2 verification: Alasfour & Gilja (2024) on DANDI:000055**

The claims file has 31 claims, and the attempt record gives an outcome for each of them: 20 reproduced, 10 partially reproduced, 1 not reproduced. 28 of the outcomes carry `assumed: true`. I found nothing where the claims file misreads the paper. I also checked the Figure 3 legend wording, "more than 70% for all frequency bands", and the claims file has it right.

### 1. Outcomes

I agree with all 31 outcomes. Each one follows its criterion from the printed counts. Three outcomes changed since round 1, and all three changes follow from the new main channel set:

- **fig4-missing-rois: partially reproduced → reproduced.** Under O5 a-i on the main channel set, exactly 02 and 04 lack an ROI. This is 1 of the 4 judged ROI readings (cell 59).
- **fig5-parietal-temporal-no-gamma: partially reproduced → reproduced.** The criterion holds in 2 of 256 judged readings (a-i, O5 a-i, O7 b) (cell 76).
- **all-rois-but-inferior-parietal: reproduced → partially reproduced.** The full criterion holds in 0 of 256 readings, and the partial condition (six of seven) in 6 (cell 85).

The two "(provisional)" outcomes from round 1 now have the breakdown I asked for. posthoc-band-averages holds in 29 of 512 judged readings and posthoc-roi-averages in 44 of 256. All of these use O5 (a) or (b), and none uses (c) (cells 47 and 50).

The assumptions are stated, once per outcome, in the shared deviations. All of them are reasonable:

- **Main channel set.** These are the electrodes good on the participant's day with the fewest good electrodes. This count matches Table 1 for 4 of 5 participants, which is a better basis than the round-1 choice.
- **Main reading.** O4 a-ii, O5 a-ii, O6 a, O7 a, and a chance level from all test samples. All of these are now readings the claims file names.
- **Other choices.** Single-label epochs only, NaN bins dropped, and the epoch offset. The offset is stated together w
[... 61 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md | head -80; ls attempts* 2>/dev/null | head; git ls-files | grep -i alasfour | head -30
```

```
1:# Protocol for an attempt
43:## Reader
45:### 1. Get the paper
59:### 2. Read the paper's code
69:### 3. Write the claims file
165:### 4. Data from outside the paper's own recordings
173:### 5. Check
186:### 6. Answer questions
199:## Author
215:### 1. Establish what can be tested
345:### 2. Check the data against its description
360:### 3. Write the entry
428:### 4. Lock, check and run
440:### 5. Record the attempt
502:### 6. Hand over for verification
540:## Repeat attempts
582:## Local and remote datasets
605:## Verifier
609:### Round 1: without the author's conclusions
634:### Round 2: with the author's conclusions
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,42p docs/protocol.md; sed -n 199,215p docs/protocol.md; sed -n 428,540p docs/protocol.md; sed -n 634,700p docs/protocol.md
```

```
# Protocol for an attempt

Version: `pilot-14`. Record this version in the attempt's provenance.

This is what agents, or people, do to attempt a target and deposit the
result. A target is a dataset in a public archive and a paper it names. How
each archive's datasets are named, versioned and read is in
[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
([pilot notes](pilot-notes.md)); the reasons for the rules are there.

An attempt has three roles, each a separate run with a separate context:

- The **reader** reads the paper and writes the claims file: every finding,
  and how each is to be tested, taken from the paper. A second reader checks
  it against the paper. Readers never see the dataset's data.
- The **author** tests the claims on the dataset. It reads the paper to
  understand the claims, but the claims file binds it: it cannot change a
  claim's statement, expected values or criterion. A method detail the file
  lacks it takes from the paper, citing the passage, and it asks a reader
  only when it believes the file misreads the paper.
[... 173 more lines not kept]
```

**Agent calls Bash**

```bash
wc -l attempts/alasfour-2024-01.yaml; cat attempts/alasfour-2024-01.yaml | head -150
```

```
1798 attempts/alasfour-2024-01.yaml
schema_version: 3
id: alasfour-2024-01
datasets:
- archive: dandi
  id: '000055'
  version: 0.220127.0436
  doi: 10.48324/dandi.000055/0.220127.0436
  relation: reuses
paper: doi:10.3389/fnhum.2024.1388267
date: '2026-11-10'
entry: alasfour-2024
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-5
    protocol: pilot-14
[... 131 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/alasfour-2024/README.md; ls executed/alasfour-2024 2>/dev/null
```

```
# Alasfour & Gilja (2024) from dandiset 000055 (AJILE12)

Tests the findings of [Alasfour and Gilja (2024)](https://doi.org/10.3389/fnhum.2024.1388267) on
[DANDI:000055](https://dandiarchive.org/dandiset/000055/0.220127.0436), which holds the ECoG, electrode
positions and annotated behaviour blocks of the paper's five participants (AJILE12 participants 01,
02, 04, 05 and 08). The electrode-to-ROI projection matrices come from
[Figshare](https://doi.org/10.6084/m9.figshare.12114408.v1).

| Claim | Outcome |
|---|---|
| The projection matrices belong to the dataset's electrodes (link) | Partially reproduced |
| Five of twelve participants have at least 1 h of each behaviour | Reproduced |
| Table 1: good electrodes and minutes per behaviour | Not reproduced |
| Figure 2: highest accuracy, significant bands per ROI (five claims) | Reproduced, resting on the readings |
| Two-way ANOVA: ROI and band effects, no interaction | Reproduced, resting on the main reading |
| Band and ROI averages | Reproduced, resting on the readings |
| Three-class decoding | Partially reproduced |
| Figure 4: every participant above chance | Reproduced, resting on the reading |
| Figure 4: participants 2 and 3 lack ROIs | Reproduced, resting on the reading |
| Figure 4: participant 2 highest | Partially reproduced |
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/alasfour-2024; python -c "
import json
nb=json.load(open('reproduce_alasfour_2024.ipynb'))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    print(f'--- [{i}] {c[\"cell_type\"]} {len(s)}: ', s[:150].replace('\n',' | '))
"
```

```
--- [0] markdown 2977:  # Alasfour and Gilja (2024) on AJILE12 (DANDI:000055) |  | Paper: A. Alasfour and V. Gilja, "Consistent spectro-spatial features of human ECoG successfull
--- [1] code 603:  import os | import time |  | os.environ.setdefault("OMP_NUM_THREADS", "1") | os.environ.setdefault("OPENBLAS_NUM_THREADS", "1") | import itertools | import resour
--- [2] markdown 162:  ## Survey of the dataset |  | Every asset of the pinned version, and the metadata (epochs, electrodes, series attributes) of every | file; no signal data ar
--- [3] code 600:  assets = A.list_assets() | print(len(assets), "assets,", assets.subject.nunique(), "subjects,", round(assets["size"].sum() / 1e9, 1), "GB") | print(assets
--- [4] markdown 526:  ## Feature extraction |  | For the five participants of Table 1, every block labelled with exactly one of Talk, TV or | Computer/phone is streamed (only the
--- [5] code 1114:  CH, JOBS, KEYS = {}, [], [] | for p in P: |     days = sorted(s for (q, s) in META if q == p) |     good = np.zeros(len(META[(p, days[0])][1]), bool) |     fo
--- [6] code 312:  DAYS = {p: [] for p in P} | for (p, d), job, r in sorted(zip(KEYS, JOBS, RES), key=lambda z: z[0]): |     m, el, ep = META[(p, d)] |     t0 = pd.Timestamp(m
--- [7] markdown 13:  ## Data check
--- [8] code 2975:  print("Per file: duration of the ECoG, epochs' last stop, offset applied, class blocks, blocks outside the ECoG") | rows = [] | for p in P: |     for d, t0,
--- [9] markdown 593:  ### Readings and samples |  | The main channel set is the electrodes good on the participant's day with the fewest good electrodes | (an assumption: the pap
--- [10] code 5749:  FILES_FIG = A.figshare_files()[0] | CEN = A.load_centroids(FILES_FIG) | PROJ = {p: A.load_projection(p, FILES_FIG) for p in P} | ART = {"a-ii": ("a", 0), "b
--- [11] markdown 366:  ### Clock check |  | Decoding Talk against TV with the true labels and with the labels shifted in time (the pooled | samples rolled by half their number), 
[... 109 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python -c "
import json
nb=json.load(open('executed/alasfour-2024/reproduce_alasfour_2024.ipynb'))
for i in [1,5,9,10,12,13,113,114,115,116,117,118,120]:
    c=nb['cells'][i]
    print(f'=== [{i}]'); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain','')
        print('>>>', ''.join(t)[:3000])
"
```

```
=== [1]
import os
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import itertools
import resource

import numpy as np
import pandas as pd
from scipy import stats
import statsmodels.formula.api as smf
from statsmodels.stats.anova import anova_lm
from statsmodels.stats.multicomp import pairwise_tukeyhsd
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis

import ajile as A

pd.set_option("display.width", 220)
[... 340 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/alasfour-2024; python -c "
import json
nb=json.load(open('reproduce_alasfour_2024.ipynb'))
for i in [41,44,47,50,56,59,62]:
    print(f'=== [{i}]'); print(''.join(nb['cells'][i]['source']))
"; grep -n "PRED\[" reproduce_alasfour_2024.ipynb | head -30
```

```
=== [41]
def anova(F, typ=2, level="fold"):
    d = F if level == "fold" else F.groupby(["participant", "roi", "band"], as_index=False).acc.mean()
    # type III needs sum-to-zero coding for its main effects to be meaningful
    f = "acc ~ C(roi, Sum) * C(band, Sum)" if typ == 3 else "acc ~ C(roi) * C(band)"
    m = smf.ols(f, data=d).fit()
    a = anova_lm(m, typ=typ)
    a.index = [k.replace(", Sum)", ")") for k in a.index]
    return a


for lvl in ["fold", "participant"]:
    for typ in [2, 1, 3]:
        a = anova(FM, typ, lvl)
        print("main, %s level, type %d:" % (lvl, typ), {k: "F=%.2f p=%.2g" % (a.loc[k, "F"], a.loc[k, "PR(>F)"]) for k in a.index if k != "Residual" and k != "Intercept"})
rows = []
for g in GRID:
    for lvl in ["fold", "participant"]:
        a = anova(FOLDS[g], 2, lvl)
        rows.append(dict(reading=g, level=lvl, p_roi=a.loc["C(roi)", "PR(>F)"], p_band=a.loc["C(band)", "PR(>F)"],
[... 179 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/alasfour-2024; python -c "
import json
nb=json.load(open('reproduce_alasfour_2024.ipynb'))
for i in [53,57,67,70,73,76,79,82,85,88,91,94,96,99,102,105,108,111]:
    print(f'=== [{i}]'); print(''.join(nb['cells'][i]['source']))
"
```

```
/bin/bash: line 1: cd: entries/alasfour-2024: No such file or directory
=== [53]
rng3 = np.random.default_rng(303)
rows = []
for cs, an in itertools.product(CHSETS, ["a-ii", "b-ii"]):
    for o5, dr in [("a", "ii"), ("b", "i"), ("c", "ii")]:
        for o7 in "ab":
            for p in ["01", "02", "04", "05"]:
                S = SAMPLES[(cs, an, p)]
                pos = sorted({i for v in roi_sets(p, o5, dr, S["channels"]).values() for i in v})
                sp = A.make_splits(S["cls"], ["Talk", "TV", "Electronics"], o7, rng3)
                for bi, band in enumerate(A.BAND_NAMES):
                    F = S["X"][:, pos, bi].astype(float)
                    accs, nts = [], []
                    for tr, te in sp:
                        clf = LinearDiscriminantAnalysis().fit(A.zscore(F[tr]), S["cls"][tr])
                        accs.append((clf.predict(A.zscore(F[te])) == S["cls"][te]).mean())
                        nts.append(len(te))
                    rows.append(dict(channel_set=cs, artifact=an, O5=o5 + "-" + dr, O7=o7, participant=p, band=band, acc=np.mean(accs),
                                     chance_fold05=np.mean([A.finite_chance(n, 3, 0.05) for n in nts]),
[... 350 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python -c "
import json
nb=json.load(open('executed/alasfour-2024/reproduce_alasfour_2024.ipynb'))
for i in [27,47,50,53,56,59,62,63,94,96,97,99,102,105,108,111]:
    c=nb['cells'][i]
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain','')
        print(f'>>>[{i}]', ''.join(t)[-1500:])
" | grep -v "^ *[0-9]* *0[0-9] " | head -150
```

```
>>>[27] Main reading, significant features (1) and finite chance level 0.52
            precentral  middle frontal  postcentral  inferior parietal  supramarginal  superior temporal  middle temporal  inferior temporal
band                                                                                                                                        
theta                0               1            0                  0              1                  0                1                  1
alpha                0               0            0                  0              0                  0                1                  1
beta                 0               0            0                  0              1                  0                1                  1
low_gamma            0               0            1                  1              1                  1                1                  1
high_gamma           1               1            0                  1              1                  1                1                  1
main pipeline, chance (0.05, 'total') significant features: 22 chance level 0.520
main pipeline, chance (0.01, 'total') significant features: 16 chance level 0.528
main pipeline, chance (0.05, 'fold') significant features: 5 chance level 0.565
main pipeline, chance (0.01, 'fold') significant features: 3 chance level 0.591

>>>[47] main (O11 a): {'alpha': 0.565, 'beta': 0.566, 'high_gamma': 0.625, 'low_gamma': 0.608, 'theta': 0.57} chance 0.520
main (O11 b): {'alpha': 0.565, 'beta': 0.567, 'high_gamma': 0.626, 'low_gamma': 0.608, 'theta': 0.569}
criterion met: {'judged': '29 of 512', 'electrodes good on all days, O5 a/b': '12 of 512', 'O5 (c), main channel set': '0 of 256', 'O5 (c), electrodes good on all days': '0 of 256'} | order (HG top, beta bottom): {'judged': '144 of 512', 'electrodes good on all days, O5 a/b': '116 of 512', 'O5 (c), main channel set': '24 of 256', 'O5 (c), electrodes good on all days': '16 of 256'}
ju
[... 133 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python -c "
import yaml
r=yaml.safe_load(open('attempts/alasfour-2024-01.yaml'))
print(r.keys())
for o in r['outcomes']:
    print('##',o['claim'],o['outcome'],o.get('assumed'))
    print('  ',o.get('notes'))
print(yaml.safe_dump(r.get('findings'),width=200)[:6000])
"
```

```
dict_keys(['schema_version', 'id', 'datasets', 'paper', 'date', 'entry', 'provenance', 'inputs', 'outcomes', 'findings', 'verifications'])
## roi-projection-link partially_reproduced None
   Four of five matrices have one row per electrode (86, 84, 106, 92); participant 01's has 98 rows for 94 electrodes, and an index match agrees best with no row shift (ROI agreement 0.628, against 0.394 or less when shifted); its four extra rows are all zero. The matrix's own ROI (largest Gaussian value over the left AAL regions) and the ROI nearest to the dataset's mirrored position agree for 0.628, 0.512, 0.560, 0.557 and 0.641 of electrodes (0.641 to 0.774 among electrodes the matrix assigns to the eight ROIs); log weights correlate with minus the squared distance at 0.955 to 0.959. The matrices fit these positions only roughly, so ROIs from the matrices (O5 a) and from the positions (O5 b) are both run. The link criterion was written by the author after the survey of the matrices.
## cohort-selection reproduced None
   Under O2 (a), at least 60 min of each of Talk and TV over the files (days 3 to 7), exactly subjects 01, 02, 04, 05 and 08 qualify with single-label epochs (TV minutes of the others 0 to 177.6; subject 03 has 838.3 min of talking and 41.9 of TV). Counting any epoch whose label includes the class adds 03 and 06; under O2 (b) all twelve qualify. Counted before artifact rejection only, since the other participants' signals were not read. Sex is not in the dataset, so the 2 male and 3 female split cannot be checked.
## table1-participants not_reproduced None
   Good electrodes per day are 01 [85, 91, 91, 91], 02 [85, 85, 81, 80], 04 [67, 80, 81, 82, 77], 05 [104, 104, 100], 08 [83, 82, 87, 82, 85]; Table 1 (85, 80, 67, 104, 82) matches the minimum over days (the analysed channel set) for 4 of 5, the first day for 3, the electrodes good on all days for 1. Minutes before rejection exceed Table 1 (01 talking 763.5 against 493, TV 1162.6 against 605); after rejection by 
[... 85 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/alasfour-2024; grep -n "def run_two_class\|def add_chance\|def group_tests\|def build_samples\|def restrict" ajile.py; sed -n "$(grep -n 'def restrict' ajile.py | cut -d: -f1),+15p" ajile.py
```

```
567:def build_samples(days, artifact=("a", 0)):
737:def run_two_class(S, rois, feature="a", buffer="a", seed=0, classes=("Talk", "TV")):
763:def add_chance(df, c=2):
770:def group_tests(df, alpha_chance=0.05, chance_n="fold", fdr=0.01):
801:def restrict(S, mask):
def restrict(S, mask):
    """Keep the channels in mask and drop samples with a missing value in any of them."""
    X = S["X"][:, mask, :]
    ok = ~np.isnan(X).any(axis=(1, 2))
    out = {k: (v[ok] if isinstance(v, np.ndarray) and len(v) == len(ok) else v) for k, v in S.items()}
    out["X"] = X[ok]
    out["n_nan_dropped"] = int((~ok).sum())
    return out
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR; cat > $TMPDIR/edit.py <<'EOF'
import json
path = "reproduce_alasfour_2024.ipynb"
nb = json.load(open(path))
C = nb["cells"]
def src(i): return "".join(C[i]["source"])
def setsrc(i, s): C[i]["source"] = s.splitlines(keepends=True)
def rep(i, old, new):
    s = src(i); assert s.count(old) == 1, (i, old[:60]); setsrc(i, s.replace(old, new))

# cell 41: ANOVA table as a function
rep(41, '''rows = []
for g in GRID:
    for lvl in ["fold", "participant"]:
        a = anova(FOLDS[g], 2, lvl)
        rows.append(dict(reading=g, level=lvl, p_roi=a.loc["C(roi)", "PR(>F)"], p_band=a.loc["C(band)", "PR(>F)"],
                         p_int=a.loc["C(roi):C(band)", "PR(>F)"], F_int=a.loc["C(roi):C(band)", "F"]))
AN = pd.DataFrame(rows)
AN["both_lt_001"] = (AN.p_roi < 0.001) & (AN.p_band < 0.001)
''', '''def anova_table(FO, grid):
    rows = []
    for g in grid:
        for lvl in ["fold", "participant"]:
            a = anova(FO[g], 2, lvl)
            rows.append(dict(reading=g, level=lvl, p_roi=a.loc["C(roi)", "PR(>F)"], p_band=a.loc["C(band)", "PR(>F)"],
                             p_int=a.loc["C(roi):C(band)", "PR(>F)"], F_int=a.loc["C(roi):C(band)", "F"]))
    AN = pd.DataFrame(rows)
    AN["both_lt_001"] = (AN.p_roi < 0.001) & (AN.p_band < 0.001)
    AN["int_ns"] = AN.p_int >= 0.05
    return AN


AN = anova_table(FOLDS, GRID)
''')
rep(44, 'AN["int_ns"] = AN.p_int >= 0.05\n', '')

# cell 47: band averages
rep(47, '''rows = []
for g in GRID:
    for ch in CHANCES:
        G, F = GROUP[(g, ch)], FOLDS[g]
        chance = G.chance.mean()
        for how in "ab":
            b = band_avgs(G, F, how)
            ok = (abs(b["high_gamma"] - 0.63) <= 0.063 and abs(b["beta"] - 0.56) <= 0.056 and b.idxmax() == "high_gamma"
                  and b.idxmin() == "beta" and b["beta"] > chance and (b["beta"] - chance) < (b["high_gamma"] - chance))
            order_ok = b.idxmax() == "high_gamma" and b.idxmin() == "beta"
            rows.append(dict(reading=g, chance=ch, O11=how, hg=b["high_gamma"], beta=b["beta"], top=b.idxmax(), bottom=b.idxmin(), chance_level=chance, ok=ok, order_ok=order_ok))
BA = pd.DataFrame(rows)
''', '''def band_table(FO, GR, grid):
    rows = []
    for g in grid:
        for ch in CHANCES:
            G, F = GR[(g, ch)], FO[g]
            chance = G.chance.mean()
            for how in "ab":
                b = band_avgs(G, F, how)
                ok = (abs(b["high_gamma"] - 0.63) <= 0.063 and abs(b["beta"] - 0.56) <= 0.056 and b.idxmax() == "high_gamma"
                      and b.idxmin() == "beta" and b["beta"] > chance and (b["beta"] - chance) < (b["high_gamma"] - chance))
                order_ok = b.idxmax() == "high_gamma" and b.idxmin() == "beta"
                rows.append(dict(reading=g, chance=ch, O11=how, hg=b["high_gamma"], beta=b["beta"], top=b.idxmax(), bottom=b.idxmin(), chance_level=chance, ok=ok, order_ok=order_ok))
    return pd.DataFrame(rows)


BA = band_table(FOLDS, GROUP, GRID)
''')

# cell 50: ROI averages
rep(50, '''rows = []
for g in GRID:
    F = FOLDS[g]
    G = GROUP[(g, CHANCES[0])]
    for o11 in "ab":
        r = F.groupby("roi").acc.mean() if o11 == "a" else G.groupby("roi").acc.mean()
        for o12 in "ab":
            sig, n = roi_posthoc(F, o12)
            rows.append(dict(reading=g, O11=o11, O12=o12, it=r.get("Temporal_Inf", np.nan), mf=r.get("Frontal_Mid", np.nan), top=r.idxmax(), bottom=r.idxmin(),
                             n_sig=sum(sig), n_others=n))
RA = pd.DataFrame(rows)
RA["order_ok"] = (RA.top == "Temporal_Inf") & (RA.bottom == "Frontal_Mid")
RA["ok"] = RA.order_ok & ((RA.it - 0.66).abs() <= 0.066) & ((RA.mf - 0.54).abs() <= 0.054) & (RA.n_sig == 7)
''', '''def roi_table(FO, GR, grid):
    rows = []
    for g in grid:
        F = FO[g]
        G = GR[(g, CHANCES[0])]
        for o11 in "ab":
            r = F.groupby("roi").acc.mean() if o11 == "a" else G.groupby("roi").acc.mean()
            for o12 in "ab":
                sig, n = roi_posthoc(F, o12)
                rows.append(dict(reading=g, O11=o11, O12=o12, it=r.get("Temporal_Inf", np.nan), mf=r.get("Frontal_Mid", np.nan), top=r.idxmax(), bottom=r.idxmin(),
                                 n_sig=sum(sig), n_others=n))
    RA = pd.DataFrame(rows)
    RA["order_ok"] = (RA.top == "Temporal_Inf") & (RA.bottom == "Frontal_Mid")
    RA["ok"] = RA.order_ok & ((RA.it - 0.66).abs() <= 0.066) & ((RA.mf - 0.54).abs() <= 0.054) & (RA.n_sig == 7)
    return RA


RA = roi_table(FOLDS, GROUP, GRID)
''')

# cell 53: three-class
rep(53, '''rng3 = np.random.default_rng(303)
rows = []
for cs, an in itertools.product(CHSETS, ["a-ii", "b-ii"]):
    for o5, dr in [("a", "ii"), ("b", "i"), ("c", "ii")]:
        for o7 in "ab":
            for p in ["01", "02", "04", "05"]:
                S = SAMPLES[(cs, an, p)]
                pos = sorted({i for v in roi_sets(p, o5, dr, S["channels"]).values() for i in v})
                sp = A.make_splits(S["cls"], ["Talk", "TV", "Electronics"], o7, rng3)
                for bi, band in enumerate(A.BAND_NAMES):
                    F = S["X"][:, pos, bi].astype(float)
                    accs, nts = [], []
                    for tr, te in sp:
                        clf = LinearDiscriminantAnalysis().fit(A.zscore(F[tr]), S["cls"][tr])
                        accs.append((clf.predict(A.zscore(F[te])) == S["cls"][te]).mean())
                        nts.append(len(te))
                    rows.append(dict(channel_set=cs, artifact=an, O5=o5 + "-" + dr, O7=o7, participant=p, band=band, acc=np.mean(accs),
                                     chance_fold05=np.mean([A.finite_chance(n, 3, 0.05) for n in nts]),
                                     chance_total05=A.finite_chance(sum(nts), 3, 0.05), chance_total01=A.finite_chance(sum(nts), 3, 0.01),
                                     n_test=sum(nts), electrodes=len(pos)))
TC = pd.DataFrame(rows)
''', '''rng3 = np.random.default_rng(303)


def three_class(S, p, cs, an, o5, dr, o7):
    rows = []
    pos = sorted({i for v in roi_sets(p, o5, dr, S["channels"]).values() for i in v})
    sp = A.make_splits(S["cls"], ["Talk", "TV", "Electronics"], o7, rng3)
    for bi, band in enumerate(A.BAND_NAMES):
        F = S["X"][:, pos, bi].astype(float)
        accs, nts = [], []
        for tr, te in sp:
            clf = LinearDiscriminantAnalysis().fit(A.zscore(F[tr]), S["cls"][tr])
            accs.append((clf.predict(A.zscore(F[te])) == S["cls"][te]).mean())
            nts.append(len(te))
        rows.append(dict(channel_set=cs, artifact=an, O5=o5 + "-" + dr, O7=o7, participant=p, band=band, acc=np.mean(accs),
                         chance_fold05=np.mean([A.finite_chance(n, 3, 0.05) for n in nts]),
                         chance_total05=A.finite_chance(sum(nts), 3, 0.05), chance_total01=A.finite_chance(sum(nts), 3, 0.01),
                         n_test=sum(nts), electrodes=len(pos)))
    return rows


rows = []
for cs, an in itertools.product(CHSETS, ["a-ii", "b-ii"]):
    for o5, dr in [("a", "ii"), ("b", "i"), ("c", "ii")]:
        for o7 in "ab":
            for p in ["01", "02", "04", "05"]:
                rows += three_class(SAMPLES[(cs, an, p)], p, cs, an, o5, dr, o7)
TC = pd.DataFrame(rows)
''')
rep(53, '''res3 = []
for k, g in TC.groupby(["channel_set", "artifact", "O5", "O7"], sort=False):
    m = g.pivot(index="participant", columns="band", values="acc")
    above = all((g.acc > g[c]).all() for c in ["chance_fold05"])
    above01 = (g.acc > g.chance_total01).all()
    p2_70 = (m.loc["02"] > 0.70).all()
    p2_top = (m.mean(1).idxmax() == "02")
    p2_gt4 = (m.loc["02"] > m.loc["04"]).all()
    p2_gt4_b = (m.loc["02"] > m.loc["05"]).all()
    res3.append(dict(reading=k, above_all=above, above_all_001=above01, p2_above70=p2_70, p2_highest=p2_top, p2_gt_p4=p2_gt4, p2_gt_t1_5=p2_gt4_b,
                     p2_min=m.loc["02"].min(), best=m.mean(1).idxmax()))
R3 = pd.DataFrame(res3)
R3["ok"] = R3.above_all & R3.p2_above70 & R3.p2_highest & R3.p2_gt_p4
R3["judged"] = R3.reading.map(lambda k: k[0] == MAIN[0] and k[2][0] in "ab")
''', '''def fig3_table(TC):
    res3 = []
    for k, g in TC.groupby(["channel_set", "artifact", "O5", "O7"], sort=False):
        m = g.pivot(index="participant", columns="band", values="acc")
        above = all((g.acc > g[c]).all() for c in ["chance_fold05"])
        above01 = (g.acc > g.chance_total01).all()
        p2_70 = (m.loc["02"] > 0.70).all()
        p2_top = (m.mean(axis=1).idxmax() == "02")
        p2_gt4 = (m.loc["02"] > m.loc["04"]).all()
        p2_gt4_b = (m.loc["02"] > m.loc["05"]).all()
        res3.append(dict(reading=k, above_all=above, above_all_001=above01, p2_above70=p2_70, p2_highest=p2_top, p2_gt_p4=p2_gt4, p2_gt_t1_5=p2_gt4_b,
                         p2_min=m.loc["02"].min(), best=m.mean(axis=1).idxmax()))
    R3 = pd.DataFrame(res3)
    R3["ok"] = R3.above_all & R3.p2_above70 & R3.p2_highest & R3.p2_gt_p4
    R3["judged"] = R3.reading.map(lambda k: k[0] == MAIN[0] and k[2][0] in "ab")
    return R3


R3 = fig3_table(TC)
''')

# cell 56
rep(56, '''rows = []
for g in GRID:
    for alpha in (0.05, 0.01):
        for how in ["a", "a2", "b"]:
            pp = per_participant(FOLDS[g], alpha, how)
            rows.append(dict(reading=g, alpha=alpha, O13=how, **{p: int(pp[p].sig.sum()) if p in pp else 0 for p in P}))
R4 = pd.DataFrame(rows)
R4["n_ge2"] = (R4[P] >= 2).sum(axis=1)
R4["all5"] = R4.n_ge2 == 5
R4["ge4"] = R4.n_ge2 >= 4
''', '''def pp_table(FO, grid, hows=("a", "a2", "b")):
    rows = []
    for g in grid:
        for alpha in (0.05, 0.01):
            for how in hows:
                pp = per_participant(FO[g], alpha, how)
                rows.append(dict(reading=g, alpha=alpha, O13=how, **{p: int(pp[p].sig.sum()) if p in pp else 0 for p in P}))
    R4 = pd.DataFrame(rows)
    R4["n_ge2"] = (R4[P] >= 2).sum(axis=1)
    R4["all5"] = R4.n_ge2 == 5
    R4["ge4"] = R4.n_ge2 >= 4
    return R4


R4 = pp_table(FOLDS, GRID)
''')

# cell 62
rep(62, '''rows = []
for g in GRID:
    pm = FOLDS[g].groupby(["participant", "roi", "band"]).acc.mean().reset_index()
    mean_p = pm.groupby("participant").acc.mean()
    p2 = pm[pm.participant == "02"]
    it = p2[p2.roi == "Temporal_Inf"].set_index("band").acc
    rows.append(dict(reading=g, best=mean_p.idxmax(), p2_mean=mean_p["02"], n75=int((p2.acc > 0.75).sum()),
                     it_lg=it.get("low_gamma", np.nan), it_hg=it.get("high_gamma", np.nan), p2_max=p2.acc.max()))
R4h = pd.DataFrame(rows)
R4h["ok"] = (R4h.best == "02") & (R4h.n75 >= 2) & (R4h.it_lg > 0.8) & (R4h.it_hg > 0.8)
R4h["partial"] = (R4h.best == "02") & (R4h.n75 >= 2) & (R4h.it_lg > 0.75) & (R4h.it_hg > 0.75)
''', '''def p2_table(FO, grid):
    rows = []
    for g in grid:
        pm = FO[g].groupby(["participant", "roi", "band"]).acc.mean().reset_index()
        mean_p = pm.groupby("participant").acc.mean()
        p2 = pm[pm.participant == "02"]
        it = p2[p2.roi == "Temporal_Inf"].set_index("band").acc
        rows.append(dict(reading=g, best=mean_p.idxmax(), p2_mean=mean_p["02"], n75=int((p2.acc > 0.75).sum()),
                         it_lg=it.get("low_gamma", np.nan), it_hg=it.get("high_gamma", np.nan), p2_max=p2.acc.max()))
    R4h = pd.DataFrame(rows)
    R4h["ok"] = (R4h.best == "02") & (R4h.n75 >= 2) & (R4h.it_lg > 0.8) & (R4h.it_hg > 0.8)
    R4h["partial"] = (R4h.best == "02") & (R4h.n75 >= 2) & (R4h.it_lg > 0.75) & (R4h.it_hg > 0.75)
    R4h["p2_best"] = R4h.best == "02"
    return R4h


R4h = p2_table(FOLDS, GRID)
''')
rep(62, 'R4h["p2_best"] = R4h.best == "02"\n', '')
rep(62, '"all readings: IT LG max %.3f, IT HG max %.3f"', '"all readings: IT LG max %.5f, IT HG max %.5f"')

# cell 88
rep(88, '''rows = []
for g in GRID:
    for how in "ab":
        rows.append(dict(reading=g, O14=how, n=len(same_sign(FOLDS[g], how))))
R6 = pd.DataFrame(rows)
R6["ok"] = R6.n.between(8, 10)
R6["near"] = R6.n.isin([7, 11])
''', '''def sign_table(FO, grid):
    R6 = pd.DataFrame([dict(reading=g, O14=how, n=len(same_sign(FO[g], how))) for g in grid for how in "ab"])
    R6["ok"] = R6.n.between(8, 10)
    R6["near"] = R6.n.isin([7, 11])
    return R6


R6 = sign_table(FOLDS, GRID)
''')

# cell 94: curve_table takes the curves dict
rep(94, '''def curve_table(g, o15):
    rows = []
    for p in P:
        for band, accs in CURVES[(g, o15, p)].items():''', '''def curve_table(g, o15, CV=None):
    CV = CURVES if CV is None else CV
    rows = []
    for p in P:
        for band, accs in CV[(g, o15, p)].items():''')

# cells 96, 99, 102, 105, 108, 111: tables as functions of CT (and FOLDS, GROUP)
rep(96, '''rows = []
for (g, o15), c in CT.items():
    na = int((c["all"] > c.top1).sum())
    nb = int((c.best - c.top1 > c.ci_top1).sum())
    rows.append(dict(reading=g, O15=o15, additive_a=na, additive_b=nb))
R7 = pd.DataFrame(rows)
''', '''def additive_table(CTx):
    rows = []
    for (g, o15), c in CTx.items():
        na = int((c["all"] > c.top1).sum())
        nb = int((c.best - c.top1 > c.ci_top1).sum())
        rows.append(dict(reading=g, O15=o15, additive_a=na, additive_b=nb))
    R7 = pd.DataFrame(rows)
    R7["le5_a"], R7["le5_b"] = R7.additive_a <= 5, R7.additive_b <= 5
    return R7


R7 = additive_table(CT)
''')
rep(96, 'R7["le5_a"], R7["le5_b"] = R7.additive_a <= 5, R7.additive_b <= 5\n', '')
rep(99, '''rows = []
for (g, o15), c in CT.items():
    c = c.assign(gain=c.best - c.top1).sort_values("gain", ascending=False).reset_index(drop=True)
    for o1, p4 in [("a", "05"), ("b", "04")]:
        pos = c.index[(c.participant == p4) & (c.band == "low_gamma")][0] + 1
        rows.append(dict(reading=g, O15=o15, O1=o1, rank=pos, gain=c.gain[pos - 1], top=(c.participant[0], c.band[0], round(c.gain[0], 3))))
R7b = pd.DataFrame(rows)
''', '''def gain_table(CTx):
    rows = []
    for (g, o15), c in CTx.items():
        c = c.assign(gain=c.best - c.top1).sort_values("gain", ascending=False).reset_index(drop=True)
        for o1, p4 in [("a", "05"), ("b", "04")]:
            pos = c.index[(c.participant == p4) & (c.band == "low_gamma")][0] + 1
            rows.append(dict(reading=g, O15=o15, O1=o1, rank=pos, gain=c.gain[pos - 1], top=(c.participant[0], c.band[0], round(c.gain[0], 3))))
    R7b = pd.DataFrame(rows)
    R7b["first"], R7b["top3"] = R7b["rank"] == 1, R7b["rank"] <= 3
    return R7b


R7b = gain_table(CT)
''')
rep(99, 'R7b["first"], R7b["top3"] = R7b["rank"] == 1, R7b["rank"] <= 3\n', '')
rep(102, '''rows = []
for (g, o15), c in CT.items():
    best = c.groupby("participant").best.max()
    for o1, p4 in [("a", "05"), ("b", "04")]:
        lg = c[(c.participant == p4) & (c.band == "low_gamma")].best.iloc[0]
        hg = c[(c.participant == p4) & (c.band == "high_gamma")].best.iloc[0]
        rows.append(dict(reading=g, O15=o15, O1=o1, n_above70=int((best > 0.7).sum()), p4_lg=lg, p4_hg=hg,
                         p4_highest=best.idxmax() == p4, **{"best_" + p: best[p] for p in P}))
R7c = pd.DataFrame(rows)
R7c["ok"] = (R7c.n_above70 == 5) & ((R7c.p4_lg - 0.8).abs() <= 0.08) & ((R7c.p4_hg - 0.8).abs() <= 0.08) & R7c.p4_highest
R7c["all5"], R7c["ge4"] = R7c.n_above70 == 5, R7c.n_above70 >= 4
''', '''def above70_table(CTx):
    rows = []
    for (g, o15), c in CTx.items():
        best = c.groupby("participant").best.max()
        for o1, p4 in [("a", "05"), ("b", "04")]:
            lg = c[(c.participant == p4) & (c.band == "low_gamma")].best.iloc[0]
            hg = c[(c.participant == p4) & (c.band == "high_gamma")].best.iloc[0]
            rows.append(dict(reading=g, O15=o15, O1=o1, n_above70=int((best > 0.7).sum()), p4_lg=lg, p4_hg=hg,
                             p4_highest=best.idxmax() == p4, **{"best_" + p: best[p] for p in P}))
    R7c = pd.DataFrame(rows)
    R7c["ok"] = (R7c.n_above70 == 5) & ((R7c.p4_lg - 0.8).abs() <= 0.08) & ((R7c.p4_hg - 0.8).abs() <= 0.08) & R7c.p4_highest
    R7c["all5"], R7c["ge4"] = R7c.n_above70 == 5, R7c.n_above70 >= 4
    return R7c


R7c = above70_table(CT)
''')
rep(105, '''rows = []
for (g, o15), c in CT.items():
    f4 = FOLDS[g].groupby(["participant", "roi", "band"]).acc.mean().groupby("participant").max()
    f7 = c.groupby("participant").best.max()
    top = pd.concat([f4, f7], axis=1).max(axis=1)
    rows.append(dict(reading=g, O15=o15, n_above80=int((top > 0.8).sum()), max_any=top.max(), **{p: round(top[p], 3) for p in P}))
R8 = pd.DataFrame(rows)
''', '''def above80_table(CTx, FO):
    rows = []
    for (g, o15), c in CTx.items():
        f4 = FO[g].groupby(["participant", "roi", "band"]).acc.mean().groupby("participant").max()
        f7 = c.groupby("participant").best.max()
        top = pd.concat([f4, f7], axis=1).max(axis=1)
        rows.append(dict(reading=g, O15=o15, n_above80=int((top > 0.8).sum()), max_any=top.max(), **{p: round(top[p], 3) for p in P}))
    R8 = pd.DataFrame(rows)
    R8["ge3"] = R8.n_above80 >= 3
    R8["ge1"] = R8.n_above80 >= 1
    return R8


R8 = above80_table(CT, FOLDS)
''')
rep(105, 'R8["ge3"] = R8.n_above80 >= 3\nR8["ge1"] = R8.n_above80 >= 1\n', '')
rep(108, '''rows = []
for (g, o15), c in CT.items():
    G = GROUP[(g, CHANCES[0])]
    best_p = c.groupby("participant").best.max()
    na = int((best_p > G.acc.max()).sum())
    single = FOLDS[g].groupby(["participant", "roi", "band"]).acc.mean()
    nb = 0
    for r in c.itertuples():
        sub = single.loc[r.participant].xs(r.band, level="band")
        top_roi = sub.idxmax()
        ga = G[(G.roi == top_roi) & (G.band == r.band)].acc.iloc[0]
        nb += int(r.best > ga)
    rows.append(dict(reading=g, O15=o15, group_max=G.acc.max(), n_part_a=na, n_curves_b=nb))
R9 = pd.DataFrame(rows)
''', '''def group_table(CTx, FO, GR):
    rows = []
    for (g, o15), c in CTx.items():
        G = GR[(g, CHANCES[0])]
        best_p = c.groupby("participant").best.max()
        na = int((best_p > G.acc.max()).sum())
        single = FO[g].groupby(["participant", "roi", "band"]).acc.mean()
        nb = 0
        for r in c.itertuples():
            sub = single.loc[r.participant].xs(r.band, level="band")
            top_roi = sub.idxmax()
            ga = G[(G.roi == top_roi) & (G.band == r.band)].acc.iloc[0]
            nb += int(r.best > ga)
        rows.append(dict(reading=g, O15=o15, group_max=G.acc.max(), n_part_a=na, n_curves_b=nb))
    R9 = pd.DataFrame(rows)
    R9["ok_a"], R9["ok_b"] = R9.n_part_a >= 4, R9.n_curves_b > 12
    return R9


R9 = group_table(CT, FOLDS, GROUP)
''')
rep(108, 'R9["ok_a"], R9["ok_b"] = R9.n_part_a >= 4, R9.n_curves_b > 12\n', '')
rep(111, '''rows = []
for (g, o15), c in CT.items():
    bb = c.loc[c.groupby("participant").best.idxmax()].set_index("participant").band
    rows.append(dict(reading=g, O15=o15, **bb.to_dict()))
R10 = pd.DataFrame(rows)
R10["ok"] = (R10["08"] == "theta") & (R10["04"] == "alpha")
R10["one"] = (R10["08"] == "theta") | (R10["04"] == "alpha")
R10["nbands"] = R10[P].nunique(axis=1)
''', '''def bestband_table(CTx):
    rows = []
    for (g, o15), c in CTx.items():
        bb = c.loc[c.groupby("participant").best.idxmax()].set_index("participant").band
        rows.append(dict(reading=g, O15=o15, **bb.to_dict()))
    R10 = pd.DataFrame(rows)
    R10["ok"] = (R10["08"] == "theta") & (R10["04"] == "alpha")
    R10["one"] = (R10["08"] == "theta") | (R10["04"] == "alpha")
    R10["nbands"] = R10[P].nunique(axis=1)
    return R10


R10 = bestband_table(CT)
''')
json.dump(nb, open(path, "w"), indent=1, ensure_ascii=False)
open(path, "a").write("\n")
EOF
cp reproduce_alasfour_2024.ipynb $TMPDIR/nb_backup.ipynb; head -c 300 reproduce_alasfour_2024.ipynb; tail -c 100 reproduce_alasfour_2024.ipynb | od -c | tail -3; python $TMPDIR/edit.py && git diff --stat
```

```
Exit code 1
{
 "cells": [
  {
   "cell_type": "markdown",
   "id": "becfde36",
   "metadata": {},
   "source": [
    "# Alasfour and Gilja (2024) on AJILE12 (DANDI:000055)\n",
    "\n",
    "Paper: A. Alasfour and V. Gilja, \"Consistent spectro-spatial features of human ECoG successfully\n",
    "decode natural0000120   b   f   o   r   m   a   t   _   m   i   n   o   r   "   :    
0000140   5  \n   }  \n
0000144
Traceback (most recent call last):
  File "/tmp/claude-1001/edit.py", line 245, in <module>
    rep(62, 'R4h["p2_best"] = R4h.best == "02"\n', '')
    ~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/edit.py", line 8, in rep
    s = src(i); assert s.count(old) == 1, (i, old[:60]); setsrc(i, s.replace(old, new))
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/alasfour-2024; python - <<'EOF'
import os,re
p=os.environ["TMPDIR"]+"/edit.py"
s=open(p).read()
for a in ['R4h["p2_best"] = R4h.best == "02"\\n', 'R7["le5_a"], R7["le5_b"] = R7.additive_a <= 5, R7.additive_b <= 5\\n', 'R7b["first"], R7b["top3"] = R7b["rank"] == 1, R7b["rank"] <= 3\\n', 'R8["ge3"] = R8.n_above80 >= 3\\nR8["ge1"] = R8.n_above80 >= 1\\n', 'R9["ok_a"], R9["ok_b"] = R9.n_part_a >= 4, R9.n_curves_b > 12\\n']:
    old="'"+a+"', '')"
    assert s.count(old)==1, a
    s=s.replace(old, "'\\n"+a+"', '\\n')")
open(p,"w").write(s)
EOF
grep -n "rep(44" $TMPDIR/edit.py; python $TMPDIR/edit.py && git diff --stat .
```

```
34:rep(44, 'AN["int_ns"] = AN.p_int >= 0.05\n', '')
 .../alasfour-2024/reproduce_alasfour_2024.ipynb    | 372 ++++++++++++---------
 1 file changed, 220 insertions(+), 152 deletions(-)
```

**Agent calls Bash**

```bash
cd entries/alasfour-2024; git diff . | head -60; git diff . | tail -5
```

```
diff --git a/entries/alasfour-2024/reproduce_alasfour_2024.ipynb b/entries/alasfour-2024/reproduce_alasfour_2024.ipynb
index bd46e8b..fde9082 100644
--- a/entries/alasfour-2024/reproduce_alasfour_2024.ipynb
+++ b/entries/alasfour-2024/reproduce_alasfour_2024.ipynb
@@ -1028,14 +1028,20 @@
     "    for typ in [2, 1, 3]:\n",
     "        a = anova(FM, typ, lvl)\n",
     "        print(\"main, %s level, type %d:\" % (lvl, typ), {k: \"F=%.2f p=%.2g\" % (a.loc[k, \"F\"], a.loc[k, \"PR(>F)\"]) for k in a.index if k != \"Residual\" and k != \"Intercept\"})\n",
-    "rows = []\n",
-    "for g in GRID:\n",
-    "    for lvl in [\"fold\", \"participant\"]:\n",
-    "        a = anova(FOLDS[g], 2, lvl)\n",
-    "        rows.append(dict(reading=g, level=lvl, p_roi=a.loc[\"C(roi)\", \"PR(>F)\"], p_band=a.loc[\"C(band)\", \"PR(>F)\"],\n",
-    "                         p_int=a.loc[\"C(roi):C(band)\", \"PR(>F)\"], F_int=a.loc[\"C(roi):C(band)\", \"F\"]))\n",
-    "AN = pd.DataFrame(rows)\n",
-    "AN[\"both_lt_001\"] = (AN.p_roi < 0.001) & (AN.p_band < 0.001)\n",
+    "def anova_table(FO, grid):\n",
+    "    rows = []\n",
+    "    for g in grid:\n",
+    "        for lvl in [\"fold\", \"participant\"]:\n",
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/alasfour-2024; python -c "
import json
nb=json.load(open('reproduce_alasfour_2024.ipynb'))
print(''.join(nb['cells'][24]['source']))"
```

```
print("Main reading, mean fold accuracy (ROI columns, band rows):")
print(mat(GM, "acc").round(3).to_string())
print("folds per feature:", GM.n.min(), "to", GM.n.max())
print("range of accuracies %.3f to %.3f" % (GM.acc.min(), GM.acc.max()))
top = GM.sort_values("acc", ascending=False).head(3)
print("top features:", [(SHORT[r], b, round(a, 3)) for r, b, a in zip(top.roi, top.band, top.acc)])


def it_hg_top(G, F=None):
    best = G.loc[G.acc.idxmax()]
    it = G[(G.roi == "Temporal_Inf") & (G.band == "high_gamma")]
    return best.roi == "Temporal_Inf" and best.band == "high_gamma" and len(it) and abs(float(it.acc.iloc[0]) - 0.69) <= 0.069


PRED["fig2-highest-accuracy"] = it_hg_top
rows = []
for g in GRID:
    G = GROUP[(g, CHANCES[0])]
    best = G.loc[G.acc.idxmax()]
    it = G[(G.roi == "Temporal_Inf") & (G.band == "high_gamma")]
[... 13 more lines not kept]
```

**Agent**

Now the new cell for participant 04 without day 3. It re-runs every judged pipeline and counts every claim's criterion again.

**Agent calls Bash**

```bash
cd entries/alasfour-2024; cat > $TMPDIR/cell117.py <<'EOF'
# Every judged pipeline run again with participant 04's day 3 (the file whose clock is not established)
# left out of its samples; its channel set stays the main one (the electrodes good on day 3), so the ROIs
# and fig4-missing-rois do not change. Every claim judged on the decoding is then counted again.
def drop_day(S, d):
    keep = S["day"] != d
    return {k: (v[keep] if isinstance(v, np.ndarray) and len(v) == len(keep) else v) for k, v in S.items()}


t = time.time()
FOLDS3, CURVES3 = {}, {}
for g in JUDGED:
    cs, an, o5, dr, o6, o7 = g
    S3 = drop_day(SAMPLES[(cs, an, "04")], 3)
    rois = roi_sets("04", o5, dr, S3["channels"])
    df = A.run_two_class(S3, rois, o6, o7, seed=1004)
    df["participant"] = "04"
    F = FOLDS[g]
    FOLDS3[g] = A.add_chance(pd.concat([F[F.participant != "04"].drop(columns=[c for c in F.columns if c.startswith("chance")]), df], ignore_index=True))
    if an == "a-ii":
        single = FOLDS3[g].groupby(["participant", "roi", "band"]).acc.mean()
        for o15 in "ab":
            CURVES3.update({(g, o15, p): CURVES[(g, o15, p)] for p in P if p != "04"})
            CURVES3[(g, o15, "04")] = curves(S3, rois, o6, o7, o15, single.loc["04"])
GROUP3 = {(g, ch): A.group_tests(FOLDS3[g], *ch) for g in JUDGED for ch in CHANCES}
CT3 = {(g, o15): curve_table(g, o15, CURVES3) for g in JUDGED if g[1] == "a-ii" for o15 in "ab"}
rows = []
for an in ["a-ii", "b-ii"]:
    S3 = drop_day(SAMPLES[(MAIN[0], an, "04")], 3)
    for o5, dr in [("a", "ii"), ("b", "i")]:
        for o7 in "ab":
            rows += three_class(S3, "04", MAIN[0], an, o5, dr, o7)
TCJ = TC[(TC.channel_set == MAIN[0]) & TC.O5.isin(["a-ii", "b-i"])]
R33 = fig3_table(pd.concat([TCJ[TCJ.participant != "04"], pd.DataFrame(rows)], ignore_index=True))
print("rerun in %d s" % (time.time() - t))

S = SAMPLES[(MAIN[0], MAIN[1], "04")]
F3, G3 = FOLDS3[MAIN], GROUP3[(MAIN, CHANCES[0])]
print("participant 04 bins (main reading): %d with day 3, %d without" % (len(S["cls"]), (S["day"] != 3).sum()))
print("participant 04 mean accuracy over its 40 features: %.3f with day 3, %.3f without"
      % (FM[FM.participant == "04"].acc.mean(), F3[F3.participant == "04"].acc.mean()))
print("main reading, significant features: %d with day 3, %d without; top feature %s (%.3f) without"
      % (GM.sig_acc.sum(), G3.sig_acc.sum(), (SHORT[G3.loc[G3.acc.idxmax()].roi], G3.loc[G3.acc.idxmax()].band), G3.acc.max()))
print("Figure 2 and 5 claims holding under the main reading, with day 3:", [c for c in FIG2 + FIG5 if PRED[c](GM, FM)])
print("Figure 2 and 5 claims holding under the main reading, without day 3:", [c for c in FIG2 + FIG5 if PRED[c](G3, F3)])

# Partial rules of the Figure 5 claims whose outcome is partially reproduced.
PARTS = [("fig5-middle-temporal-tv", "three bands", lambda G, F: mt_neg(G) == 3),
         ("fig5-parietal-temporal-no-gamma", "gamma part, theta or alpha in 2 of 3", lambda G, F: ptg(G)[0] and sum(ptg(G)[1].values()) >= 2),
         ("all-rois-but-inferior-parietal", "six of seven, none in IP",
          lambda G, F: sum(roi_cons(G)[r] >= 1 for r in SEVEN) >= 6 and roi_cons(G)["Parietal_Inf"] == 0)]


def day3_counts(FO, GR, CTx, R3x):
    """Judged readings meeting each claim's criterion (and the partial rules the outcomes use)."""
    out = []

    def add(claim, what, v):
        v = np.asarray(v, bool)
        out.append(dict(claim=claim, measure=what, met=int(v.sum()), of=len(v)))
    keys = [(g, ch) for g in JUDGED for ch in CHANCES]
    for c in FIG2 + FIG5:
        ks = [(g, CHANCES[0]) for g in JUDGED] if c == "fig2-highest-accuracy" else keys
        add(c, "criterion", [PRED[c](GR[k], FO[k[0]]) for k in ks])
    for c, what, f in PARTS:
        add(c, what, [f(GR[k], FO[k[0]]) for k in keys])
    AF = anova_table(FO, JUDGED).query("level == 'fold'")
    add("anova-roi-band-effects", "both p < 0.001, fold level", AF.both_lt_001)
    add("anova-no-interaction", "interaction p >= 0.05, fold level", AF.int_ns)
    add("posthoc-band-averages", "criterion", band_table(FO, GR, JUDGED).ok)
    add("posthoc-roi-averages", "criterion", roi_table(FO, GR, JUDGED).ok)
    J3 = R3x[R3x.judged]
    add("fig3-three-class", "criterion", J3.ok)
    add("fig3-three-class", "all above per-fold chance", J3.above_all)
    add("fig3-three-class", "02 highest", J3.p2_highest)
    add("fig4-not-single-participant", "O13 (b), all five", pp_table(FO, JUDGED, ["b"]).all5)
    Rp = p2_table(FO, JUDGED)
    add("fig4-participant2-high", "criterion", Rp.ok)
    add("fig4-participant2-high", "partial", Rp.partial)
    add("fig6-sign-consistency", "8 to 10", sign_table(FO, JUDGED).ok)
    six = np.array([six_count(FO[g], how) for g in JUDGED for how in "ab"])
    add("fig6-examples", "all six", six == 6)
    add("fig6-examples", "4 or 5", np.isin(six, [4, 5]))
    add("fig7-non-additive", "at most 5 additive, reading (b)", additive_table(CTx).le5_b)
    Rg = gain_table(CTx)
    add("fig7-participant4-low-gamma", "largest gain", Rg["first"])
    add("fig7-participant4-low-gamma", "among the top three", Rg.top3)
    Ra = above70_table(CTx)
    add("fig7-above-70", "criterion", Ra.ok)
    add("fig7-above-70", "four or more above 70%", Ra.ge4)
    R8x = above80_table(CTx, FO)
    add("discussion-above-80", "three or more above 80%", R8x.ge3)
    add("discussion-above-80", "one or more", R8x.ge1)
    R9x = group_table(CTx, FO, GR)
    add("fig7-exceeds-group", "reading (a)", R9x.ok_a)
    add("fig7-exceeds-group", "reading (b)", R9x.ok_b)
    R10x = bestband_table(CTx)
    add("fig7-best-band-varies", "criterion", R10x.ok)
    add("fig7-best-band-varies", "one of the two", R10x.one)
    return pd.DataFrame(out)


CTJ = {k: v for k, v in CT.items() if k[0] in set(JUDGED)}
D3 = day3_counts(FOLDS, GROUP, CTJ, R3).merge(day3_counts(FOLDS3, GROUP3, CT3, R33)[["claim", "measure", "met"]],
                                              on=["claim", "measure"], suffixes=("_with", "_without"))
print("Judged readings meeting each criterion, with and without participant 04's day 3:")
print(D3[["claim", "measure", "met_with", "met_without", "of"]].to_string(index=False))
print("criteria met in at least one judged reading with day 3 but in none without:",
      D3[(D3.met_with > 0) & (D3.met_without == 0)][["claim", "measure"]].values.tolist())
print("criteria met in no judged reading with day 3 but in some without:",
      D3[(D3.met_with == 0) & (D3.met_without > 0)][["claim", "measure"]].values.tolist())
EOF
python - <<'EOF'
import json,os
path="reproduce_alasfour_2024.ipynb"
nb=json.load(open(path))
C=nb["cells"]
assert "".join(C[117]["source"]).startswith("# The main pipeline with participant 04")
C[117]["source"]=open(os.environ["TMPDIR"]+"/cell117.py").read().rstrip("\n").splitlines(keepends=True)
s="".join(C[116]["source"])
C[116]["source"]="""## Participant 04 without day 3

The clock of sub-04 ses-3 is not established (data check). Every judged pipeline is run again with that
day left out of participant 04's samples, and every claim judged on the decoding is counted again, with
the partial rules the outcomes use.""".splitlines(keepends=True)
s="".join(C[41]["source"])
s=s.replace('\ndef anova_table','\n\n\ndef anova_table',1)
C[41]["source"]=s.splitlines(keepends=True)
json.dump(nb,open(path,"w"),indent=1,ensure_ascii=False); open(path,"a").write("\n")
EOF
git diff --stat .
```

```
.../alasfour-2024/reproduce_alasfour_2024.ipynb    | 496 ++++++++++++++-------
 1 file changed, 331 insertions(+), 165 deletions(-)
```

**Agent calls Bash**

```bash
cd entries/alasfour-2024; python -c "
import json,ast
nb=json.load(open('reproduce_alasfour_2024.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']=='code': ast.parse(''.join(c['source']))
print('ok')"; date -u; sed -n 1,80p ../../tools/entry.py | grep -n "def \|cache\|all" | head -30
```

```
ok
Tue Dec  8 07:48:09 UTC 2026
7:    python tools/entry.py all   entries/<name>   # check, then run
26:notebook through a Jupyter kernel installed in that environment, in the entry
33:so, without executing anything; --fresh executes all the same.
77:    def __init__(self):
80:    def error(self, where, message: str) -> None:
```

**Agent calls Bash**

```bash
cd  sed -n 20,40p tools/entry.py
```

```
- each notebook, or a helper it imports, names the dataset the entry uses (its identifier and version);
- each notebook has a cell tagged `sanity` that prints what was loaded;
- no notebook or helper embeds a large literal array or an encoded image, or
  reads a figure from somewhere else.

`run` builds a fresh virtual environment from the lock file and executes each
notebook through a Jupyter kernel installed in that environment, in the entry
directory. The executed copies
go to --output-dir (default: executed/<name>/, which git ignores). A notebook
that takes longer than --max-minutes fails, even if it ran without error.
A run that passes leaves a stamp beside the executed copies (.clean-run.json):
a hash of everything the run read (`hash` prints it) and of each executed
copy. `run` asked again with nothing changed since reuses those copies and says
so, without executing anything; --fresh executes all the same.

`handover` builds what a verifier is given in its first round
(docs/protocol.md): the executed notebooks with the conclusions removed (every
markdown cell that begins "**Result:" and everything from the "## Summary"
heading on), the helper modules and the claims files, in
executed/<name>/handover/. Run the entry first.
```

**Agent calls Bash**

```bash
cd  time python tools/entry.py run entries/alasfour-2024 --output-dir $TMPDIR/exec1 2>&1 | tail -20
```

```
Installed kernelspec registry-alasfour-2024 in /tmp/claude-1001/exec1/.venv/share/jupyter/kernels/registry-alasfour-2024
pass  reproduce_alasfour_2024.ipynb  (1722 s)

real	28m48.415s
user	65m5.863s
sys	7m16.652s
```

**Agent calls Bash**

```bash
cd  date -u; python -c "
import json
nb=json.load(open('$TMPDIR/exec1/reproduce_alasfour_2024.ipynb'))
for i in [5,10,62,117,120]:
    c=nb['cells'][i]
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain','')
        print(f'>>>[{i}]', ''.join(t)[-6000:])
" | grep -v "^ *min  *[ab]-i"
```

```
Tue Dec  8 08:17:07 UTC 2026
>>>[5] extracted 3465 blocks from 21 files, 89.1 GB read, in 15.4 min

>>>[10] channel_set artifact participant  day_of_set  channels  blocks_kept  blocks_artifact  blocks_outside  bins_nan_dropped  Talk   TV  Electronics
        all      a-i          01         NaN        85          341              839               0               312  1005 1789          777
        all      a-i          02         NaN        79          301              182               0               182  1109 1726          413
        all      a-i          04         NaN        58          716              272               0               871  3978 1926         1001
        all      a-i          05         NaN        99          334              228               0                11   987 1729         1124
        all      a-i          08         NaN        68          235               17               0                73  1445 1051          199
        all     a-ii          01         NaN        85          303              877               0               312   795 1771          567
        all     a-ii          02         NaN        79          307              176               0               182  1550 1365          402
        all     a-ii          04         NaN        58          677              311               0               871  3765 1614         1046
        all     a-ii          05         NaN        99          341              221               0                11  1545 1699          637
        all     a-ii          08         NaN        68          236               16               0                73  1445 1062          199
        all      b-i          01         NaN        85         1180                0               0               312  4192 6598         2513
        all      b-i          02         NaN        79          483                0               0               182  2447 2436          447
        all      b-i          04 
[... 75 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/alasfour-2024; python -c "
import json
nb=json.load(open('reproduce_alasfour_2024.ipynb'))
for i in [0,16,63,115,118,119]:
    print(f'=== [{i}]'); print(''.join(nb['cells'][i]['source']))
"
```

```
=== [0]
# Alasfour and Gilja (2024) on AJILE12 (DANDI:000055)

Paper: A. Alasfour and V. Gilja, "Consistent spectro-spatial features of human ECoG successfully
decode naturalistic behavioral states", Front. Hum. Neurosci. 18:1388267 (2024),
doi:10.3389/fnhum.2024.1388267. The claims file (`claims/alasfour-2024.yaml`) was written from the
version of record (PMC11169785); the paper has no supplement and links no code.

Dataset: DANDI:000055 (AJILE12), version 0.220127.0436, streamed from the archive. The paper
cites no version; this is the only published version (the draft has the same 55 assets and size),
so it is pinned.

Outside input: the electrode-to-ROI projection matrices of Peterson et al. (2021a), Figshare item
doi:10.6084/m9.figshare.12114408.v1, which the claims file names for every claim on regions
(`data: with_inputs`).

| Claim | Tested here |
|---|---|
| roi-projection-link (link claim added by the author) | tested |
| cohort-selection | tested |
[... 109 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/alasfour-2024; cat > $TMPDIR/edit2.py <<'EOF'
import json
path = "reproduce_alasfour_2024.ipynb"
nb = json.load(open(path))
C = nb["cells"]
def src(i): return "".join(C[i]["source"])
def setsrc(i, s): C[i]["source"] = s.splitlines(keepends=True)
def rep(i, old, new):
    s = src(i); assert s.count(old) == 1, (i, old[:60]); setsrc(i, s.replace(old, new))

rep(0, """Every
analysis is run under a grid of them: artifact rule O4 (a, b) by SD (i, ii); ROI assignment O5
(a, b) by density rule (i, ii); ROI feature O6 (a, b); buffer O7 (a, b); chance level O9, alpha
(0.05, 0.01) by n (per fold, per participant).""", """The
two-class analyses (Figures 2, 4, 5 and 6, the ANOVA and the post-hoc tests) are run under a grid of
them: artifact rule O4 (a, b) by SD (i, ii); ROI assignment O5 (a, b) by density rule (i, ii); ROI
feature O6 (a, b); buffer O7 (a, b); chance level O9, alpha (0.05, 0.01) by n (per fold, per
participant). Figure 3 is run under O4 (a)(ii) and (b)(ii), O5 (a)(ii) and (b)(i) and both buffers,
and Figure 7 under O4 (a)(ii) only.""")
rep(16, "(69 to 77% among electrodes the matrix puts in one of the\neight ROIs)", "(64 to 77% among electrodes the matrix puts in one of the\neight ROIs)")
rep(63, "but both inferior temporal gamma values exceed 80% in none (at most 0.800 in any reading).",
    "but both inferior temporal gamma values exceed 80% in none. Each exceeds 80% only just and only alone\n(low gamma at most 0.80046, under the main reading; high gamma at most 0.80031; main reading 0.80046\nand 0.784).")
setsrc(118, """**Result.** Leaving out participant 04's day 3 raises its mean accuracy from 0.557 to 0.593 and the
number of significant features under the main reading from 22 to 25, with inferior temporal high gamma
still the top feature (0.704); the same 4 of the 12 Figure 2 and 5 claims hold under the main reading
with and without that day. Over all judged readings, every criterion met in some reading with that day
is still met in some reading without it, except fig2-single-band-rois (4 of 256 readings with it, none
without); fig7-best-band-varies, met in none with it, is met in 3 of 32 without it. Several counts move:
fig2-beta-temporal-only 17 to 4, posthoc-roi-averages 44 to 12, posthoc-band-averages 29 to 25,
fig7-above-70 four or more participants 16 to 22, fig7-best-band-varies one of the two 12 to 26. The
analysed channels stay those good on day 3 (67), which is Table 1's count for this participant and so
points to the paper having used that day; the outcomes are kept with it.""")
rep(119, """so its clock is not established; leaving it out
does not change which claims hold under the main reading.""", """so its clock is not established. Leaving it out
does not change which of the Figure 2 and 5 claims hold under the main reading; over all judged
readings it removes the 4 readings that meet fig2-single-band-rois and gives 3 that meet
fig7-best-band-varies, and leaves every other criterion met in some reading where it was.""")
json.dump(nb, open(path, "w"), indent=1, ensure_ascii=False)
open(path, "a").write("\n")
EOF
python $TMPDIR/edit2.py && echo done
```

```
done
```

**Agent calls Bash**

```bash
cd entries/alasfour-2024; python - <<'EOF'
import json
path = "reproduce_alasfour_2024.ipynb"
nb = json.load(open(path)); C = nb["cells"]
s = "".join(C[63]["source"])
old = "but both inferior temporal gamma values exceed 80% in none. Each exceeds 80% only just and only alone\n(low gamma at most 0.80046, under the main reading; high gamma at most 0.80031; main reading 0.80046\nand 0.784)."
assert old in s
s = s.replace(old, "but in no reading do both inferior temporal gamma values exceed 80%: over all readings low gamma\nreaches 0.80046 (the main reading) and high gamma 0.80031, in different readings, and the main reading\nhas 0.80046 and 0.784.")
C[63]["source"] = s.splitlines(keepends=True)
json.dump(nb, open(path, "w"), indent=1, ensure_ascii=False); open(path, "a").write("\n")
EOF
echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cd  grep -n "^verifications" -A 60 attempts/alasfour-2024-01.yaml | head -90; grep -n "Leaving it out\|does not change which" attempts/alasfour-2024-01.yaml | head -50
```

```
1392:verifications:
1393-- date: '2026-12-08'
1394-  kind: agent
1395-  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
1396-  reviewed: 'The first executed notebook with the conclusion cells and the summary removed, the helper
1397-    module ajile.py and the claims file, with the paper''s full text (PMC11169785). The verifier queried
1398-    the archive''s asset metadata and tested the helpers on synthetic inputs (bh_fdr against statsmodels,
1399-    finite_chance, lda2 against scikit-learn, folds_and_buffers, _runs, artifact_drop, a sine through
1400-    the envelope, roi_assignment). It had no attempt record and took the claims from the claims file.
1401-    Its remaining points: day 3 of participant 04 decodes below chance (the notebook now gives per-day
1402-    accuracy for every participant and the main pipeline without that day, which changes no claim under
1403-    the main reading; no shifted offset was tried, since the offset that ends the ECoG at 24 h is the
1404-    one that aligns sub-01 ses-7 and any other would need the file streamed again); signal-level features
1405-    were not re-derived (not changed); the effect of the channel set is now shown for every claim.'
1406-  results:
1407-  - claim: roi-projection-link
1408-    agrees: true
1409-    outcome: partially_reproduced
1410-    reason: 'Row counts match for 4 of 5 participants (01: 98 rows, 94 electrodes). ROI agreement is 0.51
1411-      to 0.64, which meets "at least half" but not 90% (cell 14). The log-weight vs distance correlation
[... 69 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python -c "
import yaml
s=open('attempts/alasfour-2024-01.yaml').read()
r=yaml.safe_load(s)
for w in [100,105,110,120]:
    o=yaml.safe_dump(r,sort_keys=False,width=w,allow_unicode=True)
    print(w,o==s)
"
```

```
100 True
105 False
110 False
120 False
```

**Agent calls Bash**

```bash
cd  awk 'NR>=1392' attempts/alasfour-2024-01.yaml | grep -n -i "day 3\|ses-3\|without that day\|main reading;" | head; tail -30 attempts/alasfour-2024-01.yaml
```

```
10:    Its remaining points: day 3 of participant 04 decodes below chance (the notebook now gives per-day
11:    accuracy for every participant and the main pipeline without that day, which changes no claim under
12:    the main reading; no shifted offset was tried, since the offset that ends the ECoG at 24 h is the
      and the electrodes good on every day are a variant shown in every section. Problem 2 (ROI reading):
      the main reading now uses the claims file''s O5 (a)(ii); outcomes are judged only on the claims
      file''s readings (O5 a and b) on the main channel set, and O5 (c) is a variant whose count is printed
      separately; each section prints the O5 breakdown of the judged readings that meet the criterion.
      Problem 6 (ranking leak in O15 b): kept, since the claims file names O15 (b); the notes now say
      it inflates the curves and that one participant also exceeds 80% under O15 (a) (11 judged readings).
      Outcome unchanged.'
  - claim: fig7-exceeds-group
    agrees: true
    outcome: reproduced
    reason: 'Reading (a): 4 or more of 5 participants in 39 of 48; reading (b): more than 12 of 25 curves
      in 48 of 48 (cell 78).'
    response: 'Problem 1 (analysed channels): the main channel set is now the electrodes good on the participant''s
      day with the fewest good electrodes (85, 80, 67, 100, 82; Table 1''s count for four of five participants),
      and the electrodes good on every day are a variant shown in every section. Problem 2 (ROI reading):
      the main reading now uses the claims file''s O5 (a)(ii); outcomes are judged only on the claims
      file''s readings (O5 a and b) on the main channel set, and O5 (c) is a variant whose count is printed
[... 13 more lines not kept]
```

**Agent**

Now the attempt record: correct the shared deviation, the notes and the findings, and add the round-2 verification.

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/rec.py <<'EOF'
import yaml
path = "attempts/alasfour-2024-01.yaml"
r = yaml.safe_load(open(path))
O = {o["claim"]: o for o in r["outcomes"]}

OLD = "Leaving it out does not change which claims hold under the main reading."
NEW = ("Leaving it out (notebook section Participant 04 without day 3, every judged pipeline run again) does not "
       "change which of the Figure 2 and 5 claims hold under the main reading. Over all judged readings every "
       "criterion met in some reading is still met in some reading, except fig2-single-band-rois (4 of 256 readings "
       "with it, none without); fig7-best-band-varies, met in none, is met in 3 of 32 without it. The day is kept: "
       "participant 04's analysed electrodes are those good on that day, and their count, 67, is Table 1's.")
n = 0
for o in r["outcomes"]:
    for i, d in enumerate(o.get("deviations", [])):
        if OLD in d:
            o["deviations"][i] = d.replace(OLD, NEW); n += 1
print("deviations replaced", n)

# counts without participant 04's day 3 (with -> without, of judged readings)
WO = {
 "fig2-highest-accuracy": "32 of 64 judged pipelines (32 with it)",
 "fig2-rois-three-bands": "18 of 256 judged readings (16 with it)",
 "fig2-inferior-temporal-all-bands": "116 of 256 judged readings (116 with it)",
 "fig2-beta-temporal-only": "4 of 256 judged readings (17 with it)",
 "fig2-single-band-rois": "0 of 256 judged readings (4 with it), so this outcome rests on that day being kept",
 "anova-roi-band-effects": "both main effects below 0.001 in 32 of 64 judged fold-level readings (34 with it)",
 "anova-no-interaction": "interaction not significant in 60 of 64 judged fold-level readings (56 with it)",
 "posthoc-band-averages": "25 of 512 judged readings (29 with it)",
 "posthoc-roi-averages": "12 of 256 judged readings (44 with it)",
 "fig3-three-class": "criterion in 0 of 8 judged readings, every participant above chance in every band in 8, participant 02 highest in 6 (8 with it)",
 "fig4-not-single-participant": "all five under O13 (b) in 128 of 128 judged readings (128 with it)",
 "fig4-missing-rois": "unchanged, since the channel set and the ROIs do not depend on the samples",
 "fig4-participant2-high": "criterion in 0 of 64 judged pipelines, the partial rule in 44 (44 with it)",
 "fig5-gamma-higher-talking": "42 of 256 judged readings (41 with it)",
 "fig5-theta-alpha-lower-talking": "22 of 256 judged readings (22 with it)",
 "fig5-pre-postcentral": "2 of 256 judged readings (2 with it)",
 "fig5-parietal-temporal-no-gamma": "2 of 256 judged readings (2 with it); the gamma part with theta or alpha in two of three ROIs in 17 (15 with it)",
 "fig5-middle-temporal-tv": "four bands in 0 of 256 judged readings, three in 12 (12 with it)",
 "inferior-temporal-high-gamma-inconsistent": "128 of 256 judged readings (128 with it)",
 "all-rois-but-inferior-parietal": "full criterion in 0 of 256 judged readings, six of seven with none in the inferior parietal lobe in 6 (6 with it)",
 "fig6-sign-consistency": "36 of 128 judged readings (38 with it)",
 "fig6-examples": "all six in 0 of 128 judged readings, 4 or 5 in 30 (30 with it)",
 "fig7-non-additive": "at most 5 additive under reading (b) in 27 of 32 judged readings (27 with it)",
 "fig7-participant4-low-gamma": "largest gain in 0 of 64 judged readings, among the three largest in 2 (1 with it)",
 "fig7-above-70": "criterion in 0 of 64 judged readings, four or more participants above 70% in 22 (16 with it)",
 "discussion-above-80": "three or more above 80% in 0 of 32 judged readings, one or more in 24 (24 with it)",
 "fig7-exceeds-group": "reading (b) in 32 of 32 judged readings, reading (a) in 25 (24 with it)",
 "fig7-best-band-varies": "both parts in 3 of 32 judged readings (none with it), one of the two in 26 (12 with it)",
}
for c, t in WO.items():
    O[c]["notes"] = O[c]["notes"].rstrip() + " Without participant 04's day 3: " + t + "."

o = O["fig4-participant2-high"]
old = "(at most 0.800 in any reading; main reading 0.800 and 0.784)"
assert old in o["notes"]
o["notes"] = o["notes"].replace(old, "(over all readings low gamma reaches 0.80046, under the main reading, and high gamma 0.80031, in different readings; main reading 0.80046 and 0.784)")

# findings
done = 0
for f in r["findings"]:
    s = f["statement"]
    if "Every other day with enough bins of each class decodes above chance (0.620 to 0.908)." in s:
        f["statement"] = s.replace("Every other day with enough bins of each class decodes above chance (0.620 to 0.908).",
            "Every other day with at least 5 bins of each class decodes above chance (0.620 to 0.908) except participant 04's day 7, "
            "which has 22 balanced bins and decodes at 0.500 against a chance level of 0.682."); done += 1
    if "With n per fold and alpha 0.05 no feature is significant here." in s:
        f["statement"] = s.replace("With n per fold and alpha 0.05 no feature is significant here.",
            "Under the main pipeline 22 of the 40 features are significant with n all test samples of the participant and alpha 0.05, and 5 with n per fold."); done += 1
print("findings fixed", done)

v1 = r["verifications"][0]
old = "which changes no claim under the main reading;"
assert old in v1["reviewed"]
v1["reviewed"] = v1["reviewed"].replace(old, "which changes none of the Figure 2 and 5 claims under the main reading (corrected in round 2; the round-1 check covered only those 12 claims);")
yaml.safe_dump(r, open(path, "w"), sort_keys=False, width=100, allow_unicode=True)
EOF
python $TMPDIR/rec.py
```

```
deviations replaced 28
findings fixed 2
```

**Agent calls Bash**

```bash
cd  grep -n "verifications" -A 40 schemas/record.schema.json | grep -n "\"[a-z_]*\":" | head -30
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
cd  grep -rn "agrees" schemas/ tools/entry.py | head; ls schemas
```

```
schemas/attempt.schema.json:304:            "description": "A change of outcome found after the last verification round, held until a further round agrees with it.",
schemas/attempt.schema.json:419:                "agrees"
schemas/attempt.schema.json:425:                "agrees": {
tools/entry.py:424:                agreed[r["claim"]] = r.get("outcome") if r.get("agrees") else None
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
```

**Agent calls Bash**

```bash
cd  sed -n 370,460p schemas/attempt.schema.json
```

```
],
              "properties": {
                "deviations": {
                  "minItems": 1
                },
                "outcome": {
                  "not": {
                    "const": "blocked"
                  }
                }
              }
            }
          }
        ]
      }
    },
    "verifications": {
      "type": "array",
      "items": {
        "type": "object",
[... 71 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/ver.py <<'EOF'
import yaml
path = "attempts/alasfour-2024-01.yaml"
r = yaml.safe_load(open(path))
O = {o["claim"]: o for o in r["outcomes"]}
GEN = "Agrees; the outcome follows its criterion from the printed counts."
WEAK = (" Under the claims file's \"under one reading\" rule this outcome is valid, but weak; the main reading meets 4 of the "
        "12 Figure 2 and 5 claims, and no single reading meets more than 3 of the 5 Figure 2 claims or more than 4 of the 7 Figure 5 claims.")
REASON = {
 "roi-projection-link": GEN + " Cell 16 says the ROIs agree \"(69 to 77% among electrodes the matrix puts in one of the eight ROIs)\"; the printed eight_roi_label_agreement values are 0.731, 0.774, 0.690, 0.641 and 0.685, so the range is 64 to 77%. The attempt record has this right.",
 "fig2-highest-accuracy": GEN + " It holds in 30 or 32 of 64 pipelines whichever channel set is used.",
 "fig2-rois-three-bands": GEN + " It rests on 16 of 256 judged readings." + WEAK,
 "fig2-beta-temporal-only": GEN + " It rests on 17 of 256 judged readings." + WEAK,
 "fig2-single-band-rois": GEN + " It rests on 4 of 256 judged readings." + WEAK,
 "posthoc-band-averages": "Agrees. The provisional outcome of round 1 now has the breakdown asked for; it holds in 29 of 512 judged readings, all with O5 (a) or (b), none with (c) (cell 47).",
 "posthoc-roi-averages": "Agrees. The provisional outcome of round 1 now has the breakdown asked for; it holds in 44 of 256 judged readings, all with O5 (a) or (b), none with (c) (cell 50).",
 "fig4-missing-rois": "Agrees with the change from partially reproduced; it follows from the new main channel set. Under O5 a-i on the main channel set exactly 02 and 04 lack an ROI, 1 of the 4 judged ROI readings (cell 59). The channel set decides this outcome, and neither channel set matches Table 1 for participant 05 (100 or 99 against 104), so it rests on an assumption that is better supported than before but still not confirmed.",
 "fig4-participant2-high": GEN + " Wording only: \"at most 0.800 in any reading\"; the main-reading inferior temporal low gamma is 0.80046, which is above 80%. The outcome is still right, because high gamma is 0.784 and the criterion needs both to exceed 80%.",
 "fig5-theta-alpha-lower-talking": GEN + " It rests on 22 of 256 judged readings." + WEAK,
 "fig5-pre-postcentral": GEN + " It rests on 2 of 256 judged readings (O7 a)." + WEAK,
 "fig5-parietal-temporal-no-gamma": "Agrees with the change from partially reproduced; it follows from the new main channel set. The criterion holds in 2 of 256 judged readings (a-i, O5 a-i, O7 b) (cell 76). The channel set decides this outcome." + WEAK,
 "all-rois-but-inferior-parietal": "Agrees with the change from reproduced; it follows from the new main channel set. The full criterion holds in 0 of 256 readings, and the partial condition (six of seven) in 6 (cell 85). The channel set decides this outcome.",
}
D3 = ("Participant 04's day 3: every judged pipeline is now run without that day and every claim decoded is counted again "
      "(notebook section Participant 04 without day 3); the notes give the count. ")
RESP = {
 "roi-projection-link": "No change of outcome. Cell 16 corrected to 64 to 77%.",
 "cohort-selection": "No change.",
 "table1-participants": "No change.",
 "fig2-single-band-rois": "No change of outcome. " + D3 + "Without that day no judged reading meets this criterion (0 of 256, against 4), so the outcome rests on keeping the day; the day is kept because participant 04's analysed electrodes are those good on it, whose count, 67, is Table 1's. The notes say so.",
 "fig4-missing-rois": "No change. The channel set and the ROIs do not depend on participant 04's day 3 being in the samples, so the day-3 check leaves this outcome as it is.",
 "fig4-participant2-high": "No change of outcome. The wording in cell 63 and the notes now gives the values to five decimals (low gamma reaches 0.80046 and high gamma 0.80031, in different readings; main reading 0.80046 and 0.784). " + D3,
 "fig7-best-band-varies": "No change of outcome. " + D3 + "Without that day both parts hold in 3 of 32 judged readings (none with it), which would meet the criterion. The day is kept, since participant 04's analysed electrodes are those good on it and their count, 67, is Table 1's, so no change of outcome is proposed; the notes say so.",
}
for c in O:
    if c not in RESP:
        RESP[c] = "No change of outcome. " + D3 + ("The count is unchanged or still at least one reading." if c not in ("fig5-parietal-temporal-no-gamma", "fig5-pre-postcentral") else "The count without the day is unchanged.")
res = []
for c, o in O.items():
    res.append(dict(claim=c, agrees=True, outcome=o["outcome"], reason=REASON.get(c, GEN), response=RESP[c]))
v = dict(date="2026-12-08", kind="agent",
         by=r["verifications"][0]["by"],
         reviewed=("The full executed notebook of the round-1 revision, the attempt record, the README, the helper module ajile.py "
                   "and the claims file, with the paper's full text. It found nothing where the claims file misreads the paper, so "
                   "no question was added. Its sentences the numbers do not support were corrected: cell 16 (64 to 77%), the "
                   "methods_unavailable finding (under the main pipeline 5 features are significant with n per fold, 22 with n all "
                   "test samples), the second other finding (participant 04's day 7, 0.500 against 0.682), the README (the grid "
                   "covers the two-class analyses; Figure 3 and Figure 7 run fewer readings; the run time is taken from this run) "
                   "and the fig4-participant2-high wording. Its remaining points: (1) outcomes resting on few readings that do not "
                   "overlap, disclosed and not changed, since the claims file's criterion accepts a match under one reading; (2) the "
                   "channel set deciding three outcomes, kept, since the verifier found the assumption reasonable; (3) participant 04's "
                   "day 3, now tested for every claim judged on the decoding under every judged reading, which removes the 4 readings "
                   "meeting fig2-single-band-rois and gives 3 meeting fig7-best-band-varies, the outcomes kept with the day included; "
                   "the shared deviation, the Summary and the round-1 record now say what the check covers; (4) signal-level features, "
                   "not changed, since they cannot be checked without the data."),
         results=res)
r["verifications"].append(v)
yaml.safe_dump(r, open(path, "w"), sort_keys=False, width=100, allow_unicode=True)
EOF
python $TMPDIR/ver.py && python tools/entry.py check entries/alasfour-2024 2>&1 | tail -15
```

```
0 error(s)
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
p = "entries/alasfour-2024/README.md"
s = open(p).read()
old = "feature, buffer). Every analysis runs under the grid of readings the claims file names; its criteria\naccept a match under one reading,"
assert old in s
s = s.replace(old, "feature, buffer). The two-class analyses (Figures 2, 4, 5 and 6, the ANOVA and the post-hoc tests) run\nunder the grid of readings the claims file names; Figure 3 runs under O4 (a)(ii) and (b)(ii) with O5\n(a)(ii) and (b)(i), and Figure 7 under O4 (a)(ii) only. The criteria accept a match under one reading,")
old = "alignment could not be confirmed."
assert old in s
s = s.replace(old, "alignment could not be confirmed; leaving that day out removes the readings that meet\nfig2-single-band-rois and gives three that meet fig7-best-band-varies, and changes no other claim's\nmatch under some reading.")
open(p, "w").write(s)
EOF
grep -n "rather\|—" entries/alasfour-2024/README.md; git diff -U0 attempts/alasfour-2024-01.yaml | grep "^+" | grep -c "rather\|—"
```

```
0
```

**Agent calls Bash**

```bash
cd  sed -n 30,45p entries/alasfour-2024/README.md; date -u
```

```
A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The paper links no code, and many details are open (chance level, artifact rule, ROI assignment, ROI
feature, buffer). The two-class analyses (Figures 2, 4, 5 and 6, the ANOVA and the post-hoc tests) run
under the grid of readings the claims file names; Figure 3 runs under O4 (a)(ii) and (b)(ii) with O5
(a)(ii) and (b)(i), and Figure 7 under O4 (a)(ii) only. The criteria accept a match under one reading, and many matches hold in a small share of them, and no single
reading reproduces the Figure 2 or the Figure 5 claims together. The analysed electrodes are those
good on the participant's day with the fewest good electrodes (Table 1's count for four of five
participants); the electrodes good on every day, and an ROI assignment of this attempt's own, are
variants shown beside the judged readings. The notebook gives, for each claim, the result under the
main reading, how many judged readings meet the criterion, and the count under each variant. The epochs
of two files are on a clock 8.5 h ahead of their ECoG; the offset is applied, and for sub-04 ses-3 the
alignment could not be confirmed; leaving that day out removes the readings that meet
fig2-single-band-rois and gives three that meet fig7-best-band-varies, and changes no other claim's
match under some reading. The attempt record is
Tue Dec  8 08:19:17 UTC 2026
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
p = "entries/alasfour-2024/README.md"
s = open(p).read()
old = "The criteria accept a match under one reading, and many matches hold in a small share of them, and no single\nreading reproduces"
assert old in s
s = s.replace(old, "The criteria accept a match under one reading.\nMany matches hold in a small share of the readings, and no single reading reproduces")
open(p, "w").write(s)
EOF
time python tools/entry.py all entries/alasfour-2024 2>&1 | tail -8
```

```
Installed kernelspec registry-alasfour-2024 in executed/alasfour-2024/.venv/share/jupyter/kernels/registry-alasfour-2024
0 error(s)
pass  reproduce_alasfour_2024.ipynb  (1728 s)

real	28m58.984s
user	65m14.889s
sys	7m8.577s
```

**Agent**

Full run passed. Next I'm checking that the new outputs match the test run and the text.

**Agent calls Bash**

```bash
cd  date -u; python - <<'EOF'
import json, os
a = json.load(open("executed/alasfour-2024/reproduce_alasfour_2024.ipynb"))
b = json.load(open(os.environ["TMPDIR"] + "/exec1/reproduce_alasfour_2024.ipynb"))
def outs(nb, i):
    return "".join("".join(o.get("text") or o.get("data", {}).get("text/plain", "")) for o in nb["cells"][i].get("outputs", []) if o.get("name") != "stderr")
diff = [i for i, c in enumerate(a["cells"]) if c["cell_type"] == "code" and outs(a, i) != outs(b, i)]
print("cells whose output differs from the test run:", diff)
for i in diff: print(i, outs(a, i)[-400:])
old = json.load(open("/dev/stdin")) if False else None
EOF
```

```
Tue Dec  8 08:48:23 UTC 2026
cells whose output differs from the test run: [10, 94, 117, 120]
10 or temporal': 9, 'middle temporal': 5, 'inferior temporal': 19}
  05 {'precentral': 7, 'middle frontal': 14, 'postcentral': 6, 'inferior parietal': 11, 'supramarginal': 7, 'superior temporal': 10, 'middle temporal': 14, 'inferior temporal': 31}
  08 {'precentral': 9, 'middle frontal': 19, 'postcentral': 5, 'supramarginal': 6, 'superior temporal': 9, 'middle temporal': 12, 'inferior temporal': 18}

94 .647       3    0.100
curves (mean test accuracy for k = 1, 2, ... ROIs), participant 01:
   theta [0.647 0.642 0.635 0.628 0.633 0.629 0.619]
   alpha [0.579 0.602 0.617 0.6   0.609 0.597 0.58 ]
   beta [0.646 0.62  0.658 0.64  0.639 0.617 0.623]
   low_gamma [0.663 0.634 0.635 0.652 0.644 0.634 0.647]
   high_gamma [0.64  0.649 0.681 0.676 0.677 0.686 0.694]
range of curve values 0.466 to 0.869

117 aries                            criterion         0            3  32
                    fig7-best-band-varies                       one of the two        12           26  32
criteria met in at least one judged reading with day 3 but in none without: [['fig2-single-band-rois', 'criterion']]
criteria met in no judged reading with day 3 but in some without: [['fig7-best-band-varies', 'criterion']]

[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json, os, difflib
a = json.load(open("executed/alasfour-2024/reproduce_alasfour_2024.ipynb"))
b = json.load(open(os.environ["TMPDIR"] + "/exec1/reproduce_alasfour_2024.ipynb"))
def outs(nb, i):
    return "".join("".join(o.get("text") or o.get("data", {}).get("text/plain", "")) for o in nb["cells"][i].get("outputs", []) if o.get("name") != "stderr")
for i in [5, 10, 94, 117, 120]:
    for l in difflib.unified_diff(outs(b, i).splitlines(), outs(a, i).splitlines(), lineterm="", n=0):
        if l.startswith(("+", "-")) and not l.startswith(("+++", "---")): print(i, l[:200])
EOF
```

```
10 -192 pipelines, 768 readings with the chance levels; 64 pipelines and 256 readings judged; 170 s
10 +192 pipelines, 768 readings with the chance levels; 64 pipelines and 256 readings judged; 173 s
94 -480 curve sets in 96 s
94 +480 curve sets in 97 s
117 -rerun in 43 s
117 +rerun in 44 s
120 -runtime 28.5 min, peak memory 0.89 GB (this process), children 2.12 GB
120 +runtime 28.7 min, peak memory 0.90 GB (this process), children 2.15 GB
```

**Agent**

Outputs are identical to the test run apart from timings. Updating the README run time and running the checks.

**Agent calls Bash**

```bash
cd  python - <<'EOF'
p = "entries/alasfour-2024/README.md"
s = open(p).read()
old = "It takes about 21 minutes, 13 of them streaming"
assert old in s
s = s.replace(old, "It took 28.7 minutes in the last run, 15.4 of them streaming")
open(p, "w").write(s)
EOF
grep -n "28.7" -A1 entries/alasfour-2024/README.md; python tools/entry.py check entries/alasfour-2024 2>&1 | tail -3; python tools/entry.py run entries/alasfour-2024 2>&1 | tail -3
```

```
48:- `reproduce_alasfour_2024.ipynb`: the analysis. It took 28.7 minutes in the last run, 15.4 of them streaming
49-  89 GB of the ECoG (only the labelled blocks and the good electrodes) in four processes.
0 error(s)
Installed kernelspec registry-alasfour-2024 in executed/alasfour-2024/.venv/share/jupyter/kernels/registry-alasfour-2024
pass  reproduce_alasfour_2024.ipynb  (1729 s)
```

**Agent calls Bash**

```bash
cd  date -u; python - <<'EOF'
import json
a = json.load(open("executed/alasfour-2024/reproduce_alasfour_2024.ipynb"))
for i in [5, 117, 120]:
    print(i, "".join("".join(o.get("text", "")) for o in a["cells"][i]["outputs"])[:300])
EOF
```

```
Tue Dec  8 09:17:36 UTC 2026
5 extracted 3465 blocks from 21 files, 89.1 GB read, in 15.4 min

117 rerun in 44 s
participant 04 bins (main reading): 6425 with day 3, 5935 without
participant 04 mean accuracy over its 40 features: 0.557 with day 3, 0.593 without
main reading, significant features: 22 with day 3, 25 without; top feature ('inferior temporal', 'high_gamma') (0.704) without
Figure 2 a
120 runtime 28.7 min, peak memory 0.93 GB (this process), children 2.09 GB
```

**Agent calls Bash**

```bash
cd  git diff | grep "^+" | grep -c "—\|rather"; python tools/entry.py check entries/alasfour-2024 2>&1 | tail -1; git status --short | grep -i alasfour
```

```
1
0 error(s)
 M attempts/alasfour-2024-01.yaml
 M entries/alasfour-2024/README.md
 M entries/alasfour-2024/reproduce_alasfour_2024.ipynb
```

**Agent calls Bash**

```bash
cd  git diff | grep "^+" | grep "—\|rather" | cut -c1-300
```

```
+    return text[:limit + 1].rsplit(" ", 1)[0].rstrip(",;:(–—-") + "…"
```

**Agent**

I agreed with the verifier on every point. No outcome changed and none is proposed: all 31 outcomes stay as verified (20 reproduced, 10 partially reproduced, 1 not reproduced). The entry ran clean with `python tools/entry.py all` (28.7 min), and `tools/entry.py check` reports 0 errors.

**New analysis: participant 04 without day 3.** In round 1 this check covered only the 12 Figure 2 and 5 claims under the main reading. Every judged pipeline is now re-run without that day, with the Figure 3 and Figure 7 analyses, and every claim's criterion is counted again with and without it, including the partial rules. Every count with the day matches the earlier outputs. Without it:
- **fig2-single-band-rois** is met in no reading (4 of 256 with the day). Its "reproduced" outcome therefore depends on keeping the day.
- **fig7-best-band-varies** would be met in 3 of 32 readings (none with the day).
- Every other criterion met somewhere is still met somewhere, though some counts drop: fig2-beta-temporal-only goes from 17 to 4 readings and posthoc-roi-averages from 44 to 12.

I kept both verified outcomes and proposed no change, so there is no third verification round. The reason: participant 04's analysed electrodes are those good on day 3, and their count (67) is Table 1's, which points to the paper having used that day. The notes and the shared deviation say so, and each claim's notes now give its count without the day.

**Corrections the verifier asked for:**
- **Cell 16:** the ROI agreement range is now 64 to 77% (it said 69 to 77%).
- **`methods_unavailable` finding, question (1):** it said no feature is significant with n per fold. It now says 5 of the 40 are significant that way under the main pipeline, and 22 with n set to all of the participant's test samples.
- **Second `other` finding:** it now includes participant 04's day 7, which decodes at 0.500 against a chance level of 0.682.
- **Day-3 sentence:** corrected in the shared deviation on all 28 assumed outcomes, in the Summary, and in the round-1 `reviewed` text, which now says what the check actually covered.
- **README and notebook introduction:** the full grid of readings covers the two-class analyses only. Figure 3 and Figure 7 run fewer readings, and both now say so. The README run time now comes from this run.
- **fig4-participant2-high:** the wording now gives the values to five decimals. Low gamma reaches 0.80046 and high gamma 0.80031, but never in the same reading. The outcome stands.

**Other changes:**
- I turned the per-claim criterion code into functions so the day-3 check reuses exactly the same criteria. The outputs did not change.
- Round 2 is recorded under `verifications`, with the verifier's reasons in its own words and my response for each claim.

**Not done:**
- No question was added to `questions/alasfour-2024.yaml`, because the verifier found nothing where the claims file misreads the paper.
- Outcomes that rest on few readings are disclosed but not changed, since the claims file's criterion accepts a match under one reading.
- The channel-set assumption is kept, because the verifier found it reasonable.
- Signal-level features still cannot be checked without the data.

Nothing is committed, as instructed.

## End of run

42 turns, 94 minutes, $2.88 at API prices, result: success.
