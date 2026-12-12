# ibl-2021 · author-revise-2 · run 48948184199

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls entries/ibl-2021 transcripts/ibl-2021 questions 2>/dev/null; wc -l docs/protocol.md transcripts/ibl-2021/verifier-2-report.md
```

```
Sat Dec 12 07:49:38 UTC 2026
LICENSE
LICENSE-data
README.md
attempts
bunfig.toml
claims
docs
entries
executed
n-desk.png
n-phone.png
n-phone2.png
node_modules
ov-papers-rows.png
package-lock.json
package.json
paper
papers
pnpm-lock.yaml
[... 268 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "transcripts/ibl-2021/verifier-2-report.md"
}
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md"
}
```

```
1	**Round 2 verifier report: ibl-2021-02 (DANDI:000045, version 0.211209.1413)**
2	
3	The claims file has 39 claims, and the attempt record has 39 outcomes: 21 reproduced, 10 partially reproduced, 7 not reproduced and 1 blocked. Cell numbers below are those of the re-executed notebook.
4	
5	### 1. Outcomes
6	
7	I agree with 37 of the 39 outcomes.
8	
9	**fig2s2-variability-decreases (record: partially_reproduced).** I disagree.
10	- The criterion names days 14 and 39 as part of each reading, "if the text counts from 1".
11	- The notebook counts that way for fig2bc: days 1–10 are code days 0–9 (cell 37).
12	- Cell 43 prints reading 2 at day 14: mean 80.83, s.d. 17.30. At day 39: mean 85.41, s.d. 10.74. All four are within tolerance, the mean rises and the s.d. falls. The reading-2 rolling-median variant also passes (81.03/17.41, then 86.55/9.86).
13	- I would give reproduced, and fragile: only 12 mice remain at day 39, and the s.d. at day 14 clears its lower bound (17.19) by 0.11.
14	
15	**fig3s1bc-choice-consistency-full (record: partially_reproduced).** I said not reproduced in round 1. I now accept partially reproduced.
16	- The claim has two separate tests. One holds: (c) p = 0.1406. One fails: (b) p = 0.0338 (cell 88).
17	- I agreed to the same kind of rating for fig3s4 and fig3s2b.
18	- The record's line "the verifier would give not reproduced" should be dropped or updated.
19	
20	**Changes since round 1 that I accept:**
[... 57 more lines not kept]
```

```
1	# Protocol for an attempt
2	
3	Version: `pilot-20`. Record this version in the attempt's provenance.
4	
5	This is what agents, or people, do to attempt a target and deposit the
6	result. A target is a dataset in a public archive and a paper it names. How
7	each archive's datasets are named, versioned and read is in
8	[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
9	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
10	
11	An attempt has three roles, each a separate run with a separate context:
12	
13	- The **reader** reads the paper and writes the claims file: every finding,
14	  and how each is to be tested, taken from the paper. A second reader checks
15	  it against the paper. Readers never see the dataset's data.
16	- The **author** tests the claims on the dataset. It reads the paper to
17	  understand the claims, but the claims file binds it: it cannot change a
18	  claim's statement, expected values or criterion. A method detail the file
19	  lacks it takes from the paper, citing the passage, and it asks a reader
20	  only when it believes the file misreads the paper.
[... 800 more lines not kept]
```

**Agent calls Bash**

```bash
ls attempts | grep ibl; wc -l attempts/ibl-2021-02.yaml entries/ibl-2021/*; ls executed/ibl-2021/; cat entries/ibl-2021/entry.yaml
```

```
ibl-2021-02.yaml
ibl-2025-01.yaml
weible-2022-01.yaml
yang-2026-flexible-01.yaml
   960 attempts/ibl-2021-02.yaml
    88 entries/ibl-2021/README.md
    23 entries/ibl-2021/entry.yaml
  2782 entries/ibl-2021/ibl_2021.ipynb
   496 entries/ibl-2021/ibl_behavior.py
     9 entries/ibl-2021/requirements.in
  1162 entries/ibl-2021/requirements.lock.txt
  5520 total
ibl_2021.ipynb
result.json
schema_version: 1
name: ibl-2021
type: reproduction
title: Standardized and reproducible measurement of decision-making in mice (The International Brain Laboratory 2021)
description: Tests the findings of The International Brain Laboratory (2021) on dandiset 000045, which
  holds the behavioural sessions of 178 mice from seven laboratories, from 2019-06-11 to 2020-03-23.
[... 17 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/ibl-2021-02.yaml"
}
```

```
1	schema_version: 3
2	id: ibl-2021-02
3	datasets:
4	- archive: dandi
5	  id: '000045'
6	  version: 0.211209.1413
7	  doi: 10.48324/dandi.000045/0.211209.1413
8	  relation: primary
9	paper: doi:10.7554/elife.63711
10	date: '2026-12-12'
11	entry: ibl-2021
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-5
19	    protocol: pilot-20
20	  runner:
[... 941 more lines not kept]
```

**Agent calls Bash**

```bash
ls schemas; grep -n "proposed\|findings\|severity\|agrees" schemas/attempt*.json | head -60
```

```
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
317:          "proposed": {
318:            "description": "A change of outcome found after the last verification round, held until a further round agrees with it.",
433:                "agrees"
439:                "agrees": {
466:          "findings": {
474:                "agrees"
478:                  "description": "The finding's number in this record's `findings`, from 1.",
482:                "agrees": {
486:                "severity": {
487:                  "description": "The severity the verifier would give, where it differs.",
509:    "findings": {
551:          "severity": {
597:      "description": "A repeat attempt's comparison with the attempt before it, written by the reconcile step once this attempt, made blind, has been verified (docs/protocol.md, \"Repeat attempts\"). A finding of this attempt that no item of `findings` points at is new.",
604:        "findings"
623:        "findings": {
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 300,510p schemas/attempt.schema.json
```

```
},
          "deviations": {
            "description": "How the test differed from the paper's method or data, e.g. one session of four, or a substituted model.",
            "type": "array",
            "items": {
              "type": "string",
              "minLength": 1
            }
          },
          "assumed": {
            "description": "True when the outcome rests on an assumption about a method the paper leaves open: a choice the paper best supports, stated in a deviation that says what was assumed and why (docs/protocol.md, Author, step 1.6).",
            "type": "boolean"
          },
          "seed_sensitive": {
            "type": "boolean",
            "description": "True when the outcome is not the same under all five seeds the protocol asks for (docs/protocol.md, Author, step 3)."
          },
          "proposed": {
            "description": "A change of outcome found after the last verification round, held until a further round agrees with it.",
            "type": "object",
[... 191 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/ibl-2021 && python -c "
import json
nb=json.load(open('ibl_2021.ipynb'))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source']).split('\n')[0][:90]
    print(i, c['cell_type'][0], c['metadata'].get('tags',''), s)
"
```

```
0 m  # Reproducing The International Brain Laboratory (2021) from DANDI:000045
1 c  import zlib
2 m  ## Loading
3 c  assets = ib.list_assets()
4 c ['sanity'] print("subjects:", ses.subject_id.nunique(), " sessions:", len(ses), " trials:", len(t))
5 m  ### Clock checks
6 c ['sanity'] d = t[t.abs_contrast >= 50]
7 m  ### Problems in the data
8 c ['finding-duplicate-session'] key = ["choice", "contrastLeft", "contrastRight", "feedbackType", "response_times"]
9 c ['finding-history-truncated'] first = summ.sort_values("startdt").groupby("subject_id").first()
10 c ['finding-stop-time-outliers'] last_stop = tr.groupby("session_id").stop_time.max()
11 c ['finding-no-training-status'] print("trials table columns:", list(tr.columns.drop("session_id")))
12 c ['finding-start-time-local'] print("session_start_time strings:", ses.start.head(3).tolist())
13 c ['finding-probabilityleft-training'] x = tr.merge(ses[["session_id", "task"]])
14 c  summ = summ[~summ.session_id.isin(DUPLICATES)].copy()
15 m  ## Training status
16 c  status = {
17 m  ### Checks of the recomputed proficiency
18 c  x = ST[ST.complete & ST.p1_date.notna()]
19 m  ## cohort-counts
[... 133 more lines not kept]
```

**Agent calls Bash**

```bash
cd  && python -c "
import json
nb=json.load(open('executed/ibl-2021/ibl_2021.ipynb'))
for i in [42,43,44]:
    c=nb['cells'][i]
    print('=====',i); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        print('--- OUT'); print(''.join(o.get('text','')) or o.get('data',{}).get('text/plain',''))
"
```

```
===== 42
### fig2s2-variability-decreases

> Variability in performance across mice decreased with training but did not disappear; between training days 15 and 40, mean easy-trial performance rose from 80.7% to 91.1% while its s.d. across mice fell from 19.1% to 10.1%.
===== 43
rows = []
for name, d in [("1 all protocols, filtered", perf_by_day(P1_MICE)),
                ("2 50:50 days only, filtered", perf_by_day(P1_MICE, only_basic=True)),
                ("1 variant: rolling median", perf_by_day(P1_MICE, filt="rolling")),
                ("1 variant: days recounted over kept days", perf_by_day(P1_MICE, count="kept")),
                ("2 variant: rolling median", perf_by_day(P1_MICE, only_basic=True, filt="rolling")),
                ("2 variant: rolling median, days recounted over 50:50 days", perf_by_day(P1_MICE, only_basic=True, filt="rolling", count="kept"))]:
    for dd in [15, 40, 14, 39]:
        v = d[d.day == dd].perf_f
        rows.append(dict(reading=name, day=dd, n=len(v), mean=v.mean(), sd=v.std()))
d3 = perf_by_day(P1_MICE, filt=None)
d3["training_day"] = d3.day
for c in [15, 39]:
    v = d3[(d3.day - c).abs() < 2].perf
    rows.append(dict(reading="3 unfiltered, bin within 2 days", day=c, n=len(v), mean=v.mean(), sd=v.std()))
[... 39 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "fig2s2-variability-decreases" -A45 claims/ibl-2021.yaml | head -70
```

```
375:- id: fig2s2-variability-decreases
376-  statement: >-
377-    Variability in performance across mice decreased with training but did not disappear; between
378-    training days 15 and 40, mean easy-trial performance rose from 80.7% to 91.1% while its s.d.
379-    across mice fell from 19.1% to 10.1%.
380-  source: Results, Training succeeded but with different rates across mice and laboratories,
381-    paragraph 3; Figure 2, figure supplement 2
382-  quote: >-
383-    For example, between training days 15 and 40, when the average performance on easy trials of
384-    the mice increased from 80.7% to 91.1%, the variation across mice (s.d.) of performance on
385-    easy trials decreased from 19.1% to 10.1%.
386-  expected:
387-  - quantity: mean easy-trial performance, day 15
388-    value: 80.7
389-    tolerance: 8.07
390-    unit: "%"
391-  - quantity: mean easy-trial performance, day 40
392-    value: 91.1
393-    tolerance: 9.11
394-    unit: "%"
[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
date -u && python -c "
import json
nb=json.load(open('executed/ibl-2021/ibl_2021.ipynb'))
for i in [1,2,3,8,11,16,18]:
    c=nb['cells'][i]
    print('=====',i); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        print('--- OUT'); print((''.join(o.get('text','')) or ''.join(o.get('data',{}).get('text/plain','')))[:4000])
"
```

```
Sat Dec 12 07:50:16 UTC 2026
===== 1
import zlib
import datetime as dt
import warnings
import numpy as np
import pandas as pd
import scipy.stats as ss
import ibl_behavior as ib

warnings.filterwarnings("ignore", category=FutureWarning)
warnings.filterwarnings("ignore", category=RuntimeWarning)
pd.set_option("display.width", 200)
pd.set_option("display.max_columns", 30)
pd.set_option("display.max_rows", 200)
KEY = "ibl-2021"


def seed_of(claim):
    """The claim's seed (protocol, Author, step 3)."""
[... 177 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json
nb=json.load(open('executed/ibl-2021/ibl_2021.ipynb'))
for i in [24,25,27,28,30,33,37,38,49]:
    c=nb['cells'][i]
    print('=====',i); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        print('--- OUT'); print((''.join(o.get('text','')) or ''.join(o.get('data',{}).get('text/plain','')))[:5000])
"
```

```
===== 24
def time_to(st, which="p1"):
    """Per complete-history mouse reaching the criterion: training days and trials to it."""
    out = []
    for _, r in st[st.complete & st[f"{which}_date"].notna()].iterrows():
        d = days[days.subject_id == r.subject_id]
        k = d.training_day[d.date == r[f"{which}_date"]].iloc[0]
        out.append(dict(subject_id=r.subject_id, lab_number=r.lab_number,
                        days_A=k + 1, days_B=k,
                        trials_A=d.n_trials[d.training_day <= k].sum(), trials_B=d.n_trials[d.training_day < k].sum()))
    return pd.DataFrame(out)


TT = {k: time_to(st) for k, st in status.items()}
rows = []
for k, x in TT.items():
    for r in "AB":
        v = x[f"days_{r}"]
        rows.append(dict(P1=k, reading=r, n=len(v), mean=v.mean(), sd=v.std(), min=v.min(), max=v.max()))
print(pd.DataFrame(rows).round(2).to_string(index=False))
[... 289 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json
nb=json.load(open('entries/ibl-2021/ibl_2021.ipynb'))
print(''.join(nb['cells'][152]['source']))
print('=====0'); print(''.join(nb['cells'][0]['source']))
"; cat entries/ibl-2021/README.md
```

```
## Summary

| Claim | Outcome |
|---|---|
| cohort-counts | not reproduced |
| fig2g-days-to-proficiency | partially reproduced |
| fig2g-days-differ-across-labs | not reproduced |
| fig2s1-trials-to-proficiency | partially reproduced |
| fig2h-proportion-learned-40-days | reproduced |
| fig2bc-threshold-bias-iqr | not reproduced |
| fig2-abs-bias-threshold-during-training | reproduced |
| fig2s2-variability-decreases | partially reproduced |
| early-sessions-predict-slow-learners | blocked: methods underspecified |
| fig3c-easy-errors-basic | partially reproduced |
| fig3de-threshold-bias-basic | reproduced (assumption) |
| fig3cde-no-lab-difference-medians | reproduced |
| fig3cde-no-lab-difference-variances | reproduced |
| fig3s2a-trial-duration | not reproduced |
| fig3s2b-trials-per-session | partially reproduced |
| fig3f-classifier-chance-basic | reproduced |
[... 215 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "minute\|ten min\|about 1[0-9]" entries/ibl-2021/ibl_2021.ipynb | head -20; python -c "
import json
nb=json.load(open('executed/ibl-2021/ibl_2021.ipynb'))
for i in [80,81]:
    c=nb['cells'][i]
    print('=====',i); print(''.join(c['source'])[:3000])
    for o in c.get('outputs',[]):
        print('--- OUT'); print((''.join(o.get('text','')) or ''.join(o.get('data',{}).get('text/plain','')))[:3000])
"
```

```
15:    "  published version: the only other published version, 0.211209.1412, was made a minute earlier,\n",
109:    "the trials table are kept. This takes about ten minutes."
841:    "> During training mice were not systematically biased to one side; absolute bias averaged 9.8 +- 12.1 (s.d.), and contrast threshold, which stabilized after about 10 sessions, averaged 17.8 +- 11.7%."
1022:    "    per session, threshold, bias, lapses, trials per minute (code figure3cde).\"\"\"\n",
1189:    "**Result: reproduced.** The FDR-corrected Kruskal-Wallis p values are 0.3314 for easy-trial performance, 0.4414 for threshold and 0.6053 for bias, all at least 0.05. Trials per session and trials per minute do differ across labs (corrected p 0.0030 and 0.0031). With all 92 mice the three p values are 0.4628, 0.6023 and 0.6743."
1762:    "**Result: partially reproduced.** 90 complete-history mice meet the looser criterion (101 of all mice), against 150 +- 15. Trials per session differs across labs (corrected p = 0.0024), as the paper says, and the classifier is not above chance (2.5th percentile 0.029, null 0.109). But trials per minute also differs (corrected p = 0.0024), so not all the other five measures are similar."
===== 80
import time
SEED3 = seed_of("fig3s3-other-classifiers")
# Subsamples: Logistic Regression 1000 under the claim's seed and 100 under each other seed; Random
# Forest 100 and 25. The rule (2.5th percentile against the null mean) is the same as with 2000.
N3 = {"lr": (1000, 100), "rf": (100, 25)}
for name, label in [("lr", "Logistic Regression"), ("rf", "Random Forest")]:
    t0 = time.time()
    res = {off: ib.lab_classifier_parallel(M1[F1].values, M1.lab_number.values, N_MICE, N3[name][0 if off == 0 else 1], SEED3 + off, name)
           for off in [0, 1000, 2000, 3000, 4000]}
    acc, null = res[0]
    print(f"{label}: {N_MICE} mice per lab, {len(acc)} subsamples; accuracy mean {acc.mean():.3f} +- {acc.std():.3f}, 2.5th pct {np.percentile(acc, 2.5):.3f}; "
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/ibl-2021 && python - <<'EOF'
import json
p='ibl_2021.ipynb'
nb=json.load(open(p))
C=nb['cells']
def src(i): return ''.join(C[i]['source'])
def setsrc(i,s): C[i]['source']=s.splitlines(keepends=True)
def rep(i,a,b):
    s=src(i); assert s.count(a)==1,(i,a); setsrc(i,s.replace(a,b))

# timing of the load
rep(1,"import zlib\n","import zlib\nimport time\n")
rep(3,"assets = ib.list_assets()\n","T_LOAD = time.time()\nassets = ib.list_assets()\n")
rep(3,"summ = ib.session_summary(t, ses)","summ = ib.session_summary(t, ses)\nprint(\"loading took %.1f min\" % ((time.time() - T_LOAD) / 60))")

# finding 1: contrast sets of the neighbouring sessions
rep(8,"""          f"median easy-trial performance {near.perf_easy.median():.1f}%, same contrast set in {near.contrasts.apply(lambda s: s == r.contrasts).sum()} of {len(near)}")
""","""          f"median easy-trial performance {near.perf_easy.median():.1f}%, same contrast set in {near.contrasts.apply(lambda s: s == r.contrasts).sum()} of {len(near)}")
    for _, n in near.sort_values("date").iterrows():
        print(f"   {n.date} {n.task}: contrasts {sorted(float(v) for v in n.contrasts)}, {n.perf_easy:.1f}% on easy trials")
""")

# late P1 and first-date mice, for variants
rep(18,"""print(late[["nickname", "lab", "first_biased", "p1_date", "p1_level"]].to_string(index=False))
""","""print(late[["nickname", "lab", "first_biased", "p1_date", "p1_level"]].to_string(index=False))
LATE_P1 = set(late.subject_id)
FIRST_DATE = set(gaps[gaps["first"] == summ.date.min()].subject_id)
print("complete-history mice with a P1 whose first session is on the dataset's first date (%s), so that training may have begun before it:"
      % summ.date.min(), sorted(sid_info.nickname[s] for s in FIRST_DATE))
""")

rep(24,"""print("\\nby lab, main, reading A:")""","""for name, drop in [("late P1 left out", LATE_P1), ("late P1 and first-date mice left out", LATE_P1 | FIRST_DATE)]:
    v = TT["main"][~TT["main"].subject_id.isin(drop)].days_B
    print(f"variant, main, reading B, {name}: n = {len(v)}, mean {v.mean():.2f}, s.d. {v.std():.2f}, min {v.min()}, max {v.max()}")
print("\\nby lab, main, reading A:")""")

rep(27,"""print("expected p < 0.001; IQR Lab 2 8 +- 0.8, Lab 6 22 +- 2.2")""","""for name, drop in [("late P1 left out", LATE_P1), ("late P1 and first-date mice left out", LATE_P1 | FIRST_DATE)]:
    y = x[~x.subject_id.isin(drop)]
    g = [gg.days_A.values for _, gg in y.groupby("lab_number")]
    iqr = y.groupby("lab_number").days_A.quantile(.75) - y.groupby("lab_number").days_A.quantile(.25)
    print(f"variant, {name}: n = {len(y)}, Kruskal-Wallis p = {ss.kruskal(*g).pvalue:.4g}; IQR Lab 2 {iqr['Lab 2']:.2f}, Lab 6 {iqr['Lab 6']:.2f}")
print("expected p < 0.001; IQR Lab 2 8 +- 0.8, Lab 6 22 +- 2.2")""")

rep(30,"""print("expected mean 10800 +- 1080, s.d. 8600 +- 860, min 1000 +- 100, max 43000 +- 4300")
""","""for name, drop in [("late P1 left out", LATE_P1), ("late P1 and first-date mice left out", LATE_P1 | FIRST_DATE)]:
    v = TT["main"][~TT["main"].subject_id.isin(drop)].trials_B
    print(f"variant, main, reading B, {name}: n = {len(v)}, mean {v.mean():.0f}, s.d. {v.std():.0f}, min {v.min()}, max {v.max()}")
print("expected mean 10800 +- 1080, s.d. 8600 +- 860, min 1000 +- 100, max 43000 +- 4300")
""")

rep(33,"""print("expected 0.8 +- 0.08 at day 40, higher at the last day")""","""for name, drop in [("late P1 left out", LATE_P1), ("late P1 and first-date mice left out", LATE_P1 | FIRST_DATE)]:
    k = km_table(status["main"])
    k = k[~k.subject_id.isin(drop)]
    cum = 1 - KaplanMeierFitter().fit(k["T"], k["E"]).survival_function_["KM_estimate"]
    print(f"variant, main, {name}: n = {len(k)}; proportion at day 40 = {cum[cum.index <= 40].iloc[-1]:.3f}")
print("expected 0.8 +- 0.08 at day 40, higher at the last day")""")

# fig2bc: mask the rolling variant too, and explain the medfilt losses
rep(37,"""fits.loc[fits.n_sc < 6, "threshold_f"] = np.nan   # the code sets these to NaN again after the filter
""","""fits.loc[fits.n_sc < 6, "threshold_f"] = np.nan   # the code sets these to NaN again after the filter
fits.loc[fits.n_sc < 6, "threshold_r"] = np.nan   # the same for the rolling-median variant
fits.loc[fits.n_sc < 6, ["bias_f", "bias_r"]] = np.nan
# a day with a fit loses its filtered value when the filter window holds a day without a fit (NaN)
nb_nan = fits.groupby("subject_id").threshold.transform(lambda s: s.isna().shift(1, fill_value=False) | s.isna().shift(-1, fill_value=False))
lost = fits.threshold.notna() & fits.threshold_f.isna()
print("days with a fit whose medfilt value is NaN:", int(lost.sum()), "(days 0-9:", int((lost & (fits.day <= 9)).sum()),
      "); of these, with a neighbouring day without a fit:", int((lost & nb_nan).sum()))
""")
EOF
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
python - <<'EOF'
import json
p='ibl_2021.ipynb'
nb=json.load(open(p))
C=nb['cells']
s=''.join(C[37]['source'])
a='fits.loc[fits.n_sc < 6, ["bias_f", "bias_r"]] = np.nan\n'
assert s.count(a)==1
C[37]['source']=s.replace(a,'').splitlines(keepends=True)
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
EOF
git diff --stat 2>/dev/null; head -c 300 ibl_2021.ipynb; tail -c 200 ibl_2021.ipynb
```

```
Traceback (most recent call last):
  File "<stdin>", line 7, in <module>
AssertionError
{
 "cells": [
  {
   "cell_type": "markdown",
   "id": "6ba9e12d",
   "metadata": {},
   "source": [
    "# Reproducing The International Brain Laboratory (2021) from DANDI:000045\n",
    "\n",
    "Tests the findings of The International Brain Laboratory (2021), \"Standardized and reproducible\n",
finding-stop-time-outliers)."
   ]
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3",
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit1.py <<'EOF'
import json
p='ibl_2021.ipynb'
nb=json.load(open(p))
C=nb['cells']
def src(i): return ''.join(C[i]['source'])
def setsrc(i,s): C[i]['source']=s.splitlines(keepends=True)
def rep(i,a,b):
    s=src(i); assert s.count(a)==1,(i,a); setsrc(i,s.replace(a,b))

rep(1,"import zlib\n","import zlib\nimport time\n")
rep(3,"assets = ib.list_assets()\n","T_LOAD = time.time()\nassets = ib.list_assets()\n")
rep(3,"summ = ib.session_summary(t, ses)","summ = ib.session_summary(t, ses)\nprint(\"loading took %.1f min\" % ((time.time() - T_LOAD) / 60))")

rep(8,"""          f"median easy-trial performance {near.perf_easy.median():.1f}%, same contrast set in {near.contrasts.apply(lambda s: s == r.contrasts).sum()} of {len(near)}")
""","""          f"median easy-trial performance {near.perf_easy.median():.1f}%, same contrast set in {near.contrasts.apply(lambda s: s == r.contrasts).sum()} of {len(near)}")
    for _, n in near.sort_values("date").iterrows():
        print(f"   {n.date} {n.task}: contrasts {sorted(float(v) for v in n.contrasts)}, {n.perf_easy:.1f}% on easy trials")
""")

rep(18,"""print(late[["nickname", "lab", "first_biased", "p1_date", "p1_level"]].to_string(index=False))
""","""print(late[["nickname", "lab", "first_biased", "p1_date", "p1_level"]].to_string(index=False))
LATE_P1 = set(late.subject_id)
FIRST_DATE = set(gaps[gaps["first"] == summ.date.min()].subject_id)
print("complete-history mice with a P1 whose first session is on the dataset's first date (%s), so that training may have begun before it:"
      % summ.date.min(), sorted(sid_info.nickname[s] for s in FIRST_DATE))
""")

rep(24,"""print("\\nby lab, main, reading A:")""","""for name, drop in [("late P1 left out", LATE_P1), ("late P1 and first-date mice left out", LATE_P1 | FIRST_DATE)]:
    v = TT["main"][~TT["main"].subject_id.isin(drop)].days_B
    print(f"variant, main, reading B, {name}: n = {len(v)}, mean {v.mean():.2f}, s.d. {v.std():.2f}, min {v.min()}, max {v.max()}")
print("\\nby lab, main, reading A:")""")

rep(27,"""print("expected p < 0.001; IQR Lab 2 8 +- 0.8, Lab 6 22 +- 2.2")""","""for name, drop in [("late P1 left out", LATE_P1), ("late P1 and first-date mice left out", LATE_P1 | FIRST_DATE)]:
    y = x[~x.subject_id.isin(drop)]
    g = [gg.days_A.values for _, gg in y.groupby("lab_number")]
    iqr = y.groupby("lab_number").days_A.quantile(.75) - y.groupby("lab_number").days_A.quantile(.25)
    print(f"variant, {name}: n = {len(y)}, Kruskal-Wallis p = {ss.kruskal(*g).pvalue:.4g}; IQR Lab 2 {iqr['Lab 2']:.2f}, Lab 6 {iqr['Lab 6']:.2f}")
print("expected p < 0.001; IQR Lab 2 8 +- 0.8, Lab 6 22 +- 2.2")""")

rep(30,"""print("expected mean 10800 +- 1080, s.d. 8600 +- 860, min 1000 +- 100, max 43000 +- 4300")
""","""for name, drop in [("late P1 left out", LATE_P1), ("late P1 and first-date mice left out", LATE_P1 | FIRST_DATE)]:
    v = TT["main"][~TT["main"].subject_id.isin(drop)].trials_B
    print(f"variant, main, reading B, {name}: n = {len(v)}, mean {v.mean():.0f}, s.d. {v.std():.0f}, min {v.min()}, max {v.max()}")
print("expected mean 10800 +- 1080, s.d. 8600 +- 860, min 1000 +- 100, max 43000 +- 4300")
""")

rep(33,"""print("expected 0.8 +- 0.08 at day 40, higher at the last day")""","""for name, drop in [("late P1 left out", LATE_P1), ("late P1 and first-date mice left out", LATE_P1 | FIRST_DATE)]:
    k = km_table(status["main"])
    k = k[~k.subject_id.isin(drop)]
    cum = 1 - KaplanMeierFitter().fit(k["T"], k["E"]).survival_function_["KM_estimate"]
    print(f"variant, main, {name}: n = {len(k)}; proportion at day 40 = {cum[cum.index <= 40].iloc[-1]:.3f}")
print("expected 0.8 +- 0.08 at day 40, higher at the last day")""")

rep(37,"""fits.loc[fits.n_sc < 6, "threshold_f"] = np.nan   # the code sets these to NaN again after the filter
""","""fits.loc[fits.n_sc < 6, "threshold_f"] = np.nan   # the code sets these to NaN again after the filter
fits.loc[fits.n_sc < 6, "threshold_r"] = np.nan   # the same for the rolling-median variant
# a day with a fit loses its filtered value when the filter window holds a day without a fit (NaN)
nb_nan = fits.groupby("subject_id").threshold.transform(lambda s: s.isna().shift(1, fill_value=False) | s.isna().shift(-1, fill_value=False))
lost = fits.threshold.notna() & fits.threshold_f.isna()
print("days with a fit whose medfilt value is NaN:", int(lost.sum()), "(days 0-9:", int((lost & (fits.day <= 9)).sum()),
      "); of these, with a neighbouring day without a fit:", int((lost & nb_nan).sum()))
""")

# finding 9: its own cell after the Figure 3 measures (cell 49), moving the stimOn prints there
s=src(49)
a=s.index('s1c = S1[S1.subject_id.isin(M1.subject_id) & ~S1.noresp]')
b=s.index('print("mice per lab, main:"')
moved=s[a:b]
setsrc(49, s[:a]+s[b:])
new = ('print("trials without a stimulus onset time: %d of %d (%.1f%%)" % (t.stimOn_times.isna().sum(), len(t), 100 * t.stimOn_times.isna().mean()))\n'
       + moved.rstrip('\n'))
cell = {"cell_type":"code","execution_count":None,"id":"f9stimon01","metadata":{"tags":["finding-stimon-missing"]},"outputs":[],"source":new.splitlines(keepends=True)}
C.insert(50, cell)
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
print(new)
EOF
python $TMPDIR/edit1.py
```

```
print("trials without a stimulus onset time: %d of %d (%.1f%%)" % (t.stimOn_times.isna().sum(), len(t), 100 * t.stimOn_times.isna().mean()))
s1c = S1[S1.subject_id.isin(M1.subject_id) & ~S1.noresp]
print("\nS1 trials with a response (complete history): %d; without a stimulus onset time: %d"
      % (len(s1c), s1c.stimOn_times.isna().sum()))
print("missing stimOn by lab (fraction of trials with a response):", s1c.groupby("lab_number").stimOn_times.apply(lambda v: round(v.isna().mean(), 4)).to_dict())
print("mice with more than 10% missing:", int((s1c.groupby("subject_id").stimOn_times.apply(lambda v: v.isna().mean()) > 0.1).sum()))
print("all trials of the dataset without stimOn, by lab:", t.groupby("lab_number").stimOn_times.apply(lambda v: round(v.isna().mean(), 4)).to_dict())
```

**Agent calls Bash**

```bash
python -c "
import json,ast
nb=json.load(open('ibl_2021.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']=='code':
        ast.parse(''.join(c['source']))
print('ok', len(nb['cells']))
"; grep -n "s1c" ibl_2021.ipynb | head; date -u
```

```
ok 154
66:    "| fig5s1c-updating-by-contrast | tested |\n",
1100:    "s1c = S1[S1.subject_id.isin(M1.subject_id) & ~S1.noresp]\n",
1102:    "      % (len(s1c), s1c.stimOn_times.isna().sum()))\n",
1103:    "print(\"missing stimOn by lab (fraction of trials with a response):\", s1c.groupby(\"lab_number\").stimOn_times.apply(lambda v: round(v.isna().mean(), 4)).to_dict())\n",
1104:    "print(\"mice with more than 10% missing:\", int((s1c.groupby(\"subject_id\").stimOn_times.apply(lambda v: v.isna().mean()) > 0.1).sum()))\n",
2640:    "### fig5s1c-updating-by-contrast\n",
2651:     "claim:fig5s1c-updating-by-contrast"
2770:    "| fig5s1c-updating-by-contrast | reproduced |\n",
Sat Dec 12 07:51:45 UTC 2026
```

**Agent calls Bash**

```bash
sed -i 's/    for _, n in near.sort_values(\\"date\\").iterrows():/    for _, nn in near.sort_values(\\"date\\").iterrows():/; s/        print(f\\"   {n.date} {n.task}: contrasts {sorted(float(v) for v in n.contrasts)}, {n.perf_easy:.1f}% on easy trials\\")/        print(f\\"   {nn.date} {nn.task}: contrasts {sorted(float(v) for v in nn.contrasts)}, {nn.perf_easy:.1f}% on easy trials\\")/' ibl_2021.ipynb; grep -n "nn\.\|, nn in" ibl_2021.ipynb
```

```
247:    "    for _, nn in near.sort_values(\"date\").iterrows():\n",
248:    "        print(f\"   {nn.date} {nn.task}: contrasts {sorted(float(v) for v in nn.contrasts)}, {nn.perf_easy:.1f}% on easy trials\")\n",
```

**Agent calls Bash**

```bash
cd  && date -u && (time python tools/entry.py all entries/ibl-2021) > $TMPDIR/run1.log 2>&1; tail -30 $TMPDIR/run1.log; date -u
```

```
Sat Dec 12 07:51:58 UTC 2026
Installed kernelspec registry-ibl-2021 in executed/ibl-2021/.venv/share/jupyter/kernels/registry-ibl-2021
0 error(s)
pass  ibl_2021.ipynb  (3380 s)

real	56m38.016s
user	158m59.890s
sys	0m40.677s
Sat Dec 12 08:48:36 UTC 2026
```

**Agent calls Bash**

```bash
python - <<'EOF'
import json
nb=json.load(open('executed/ibl-2021/ibl_2021.ipynb'))
C=nb['cells']
def out(i):
    c=C[i]; s=''
    for o in c.get('outputs',[]):
        s+=(''.join(o.get('text','')) or ''.join(o.get('data',{}).get('text/plain','')))
    return s
for i in [3,8]: print('=====',i); print(out(i)[-2500:])
for i in [18,24,27,30,33]:
    print('=====',i); print('\n'.join(l for l in out(i).splitlines() if 'variant' in l or 'first date' in l or 'Kruskal' in l))
for i in [37,40,43,50,81]:
    print('=====',i); print(out(i))
EOF
```

```
===== 3
6615 assets; 6615 sessions read; 4260440 trials
loading took 14.3 min

===== 8
                                                                                      
0ea61fbc-f1c2-41ab-bff3-7eef9e45ecb9  CSHL_015  churchlandlab  2019-07-15T16:59:43+00:00  _iblrig_tasks_biasedChoiceWorld5.1.0            562 -4.666787e+18
5e45deab-73d7-4b00-a196-1b394b9855d1  CSHL_013  churchlandlab  2019-07-15T16:59:43+00:00  _iblrig_tasks_biasedChoiceWorld5.1.0            562 -4.666787e+18
choice                 identical: True
contrastLeft           identical: True
contrastRight          identical: True
feedbackType           identical: True
stimOn_times           identical: True
response_times         identical: True
feedback_times         identical: False  (non-missing in 342 and 562 trials; equal where both present: True)
goCue_times            identical: True
probabilityLeft        identical: True
included               identical: True
start_time             identical: True
stop_time              identical: True
[... 116 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "measured\|proposed" tools/*.py | head -30
```

```
tools/agent_run.py:6:    python tools/agent_run.py proposals ROLE PAPER        # "true" if the attempt has proposed changes
tools/agent_run.py:16:author-revise-3, the third round that settles changes proposed after the second. A repeat attempt
tools/agent_run.py:367:    """The claims of the paper's latest attempt that carry a proposed change of outcome."""
tools/agent_run.py:369:    return [o["claim"] for o in (found[0]["outcomes"] if found else []) if o.get("proposed")]
tools/build_site.py:428:                "proposed": o.get("proposed"),
tools/build_site.py:2007:    The notes are the agent's account of what it measured and mostly open with the result, so this line lets a
tools/build_site.py:2058:    if o.get("proposed"):
tools/build_site.py:2059:        tags += (f'<span class="tag">change to {e(OUTCOMES[o["proposed"]["outcome"]][0].lower())} '
tools/build_site.py:2060:                 f'proposed</span>')
tools/build_site.py:2062:    if o.get("proposed"):
tools/build_site.py:2064:                  f'{e(OUTCOMES[o["proposed"]["outcome"]][0].lower())}. {e(squash(o["proposed"]["reason"]))}</p>')
tools/build_site.py:4282:     "it agrees with each outcome. The author revises once more. Any change of outcome proposed after this goes to a "
tools/entry.py:447:                                    f"verification agreed with {verified!r}; record the change under `proposed`, "
tools/replicates.py:10:revision committed, and its third when the second left proposed changes (as chain.sh decides). One still going is
tools/replicates.py:55:    return "author-revise-3" in done or not any(o.get("proposed") for o in rec["outcomes"])
```

**Agent calls Bash**

```bash
sed -n 410,470p tools/entry.py
```

```
if number > len(its) or number in seen:
                report.error(where, f"`findings_review` names finding {number} " + ("twice" if number in seen else
                                    f"and the record has {len(its)} findings"))
            elif its[number - 1].get("severity"):
                report.error(where, f"`findings_review` rates finding {number}, which the attempt rated itself")
            seen.add(number)
        # A verification round's review of a finding points at the finding by its number in the record.
        for r, rnd in enumerate(attempt.get("verifications") or [], 1):
            for item in rnd.get("findings") or []:
                if item["finding"] > len(attempt.get("findings") or []):
                    report.error(where, f"verification round {r} reviews finding {item['finding']}, and the record "
                                        f"has {len(attempt.get('findings') or [])} findings")
        # The latest round that reviewed a claim decides it; a third round may review only some. Round 1
        # does not bind: the revision after it may change outcomes, and round 2 reviews them.
        agreed = {}
        for rnd in (attempt.get("verifications") or [])[1:]:
            for r in rnd["results"]:
                agreed[r["claim"]] = r.get("outcome") if r.get("agrees") else None
        kinds = lookup(kinds_by_target, attempt) or {}
        for outcome in attempt.get("outcomes", []):
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/ibl-2021 && python -c "
import json
nb=json.load(open('ibl_2021.ipynb'))
for i in [21,25,28,31,34,41,65]:
    print('=====',i); print(''.join(nb['cells'][i]['source']))
"
```

```
===== 21
**Result: not reproduced.** After leaving out the two mice outside project ibl_neuropixel_brainwide_01 (SWC_029 and SWC_030), the dataset holds 176 mice, of which 113 reach basic proficiency (P1) and 79 full proficiency (P2) under the main reading (115 and 79 when only the current session must show 0% and 6.25%; 101 and 79 when 1b replaces 1a from 2019-09-12). All three counts are below the paper's 206, 140 and 98 by more than the tolerance. Only 136 of these mice start their history at the first training stage. The dataset begins on 2019-06-11, so mice trained earlier are missing or cut (finding-history-truncated).
===== 25
**Result: partially reproduced.** Over the 82 complete-history mice reaching P1, reading B (days before the P1 day) gives a mean of 18.45 days, s.d. 10.80, a minimum of 4 and a maximum of 57. The mean and maximum are within tolerance; the s.d. (10.80 against 13.0 +- 1.3) and the minimum (4 against 3 +- 0.3) are not. Under reading A the mean is 19.45, also within tolerance, with the same s.d., a minimum of 5 and a maximum of 58. Under the current-session contrast check (variant), reading B gives 17.31, 10.26, 3 and 48. The paper has 140 mice.
===== 28
**Result: not reproduced.** Days to proficiency do not differ across the seven labs at the paper's level: Kruskal-Wallis p = 0.05013 under both readings (0.04123 and 0.08775 under the two P1 variants; one-way ANOVA p = 0.1512), against p < 0.001. The Lab 2 interquartile range is 7.75 days, within 8 +- 0.8; Lab 6's is 5.0 days against 22. The lab groups hold 6 to 26 mice.
===== 31
**Result: partially reproduced.** Under reading B the mean is 10864 trials, within tolerance; the s.d. is 7188 (expected 8600 +- 860), the fastest mouse took 1687 trials (expected 1000 +- 100) and the slowest 34265 (expected 43000 +- 4300). Under reading A the mean is 11601, also within tolerance, and the s.d. 7241. The code's 80% measure gives 7301 trials, within 7400 +- 740 (7301 with the rolling median, 7348 wit
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit2.py <<'EOF'
import json
p='ibl_2021.ipynb'
nb=json.load(open(p))
C=nb['cells']
def src(i): return ''.join(C[i]['source'])
def setsrc(i,s): C[i]['source']=s.splitlines(keepends=True)
def rep(i,a,b):
    s=src(i); assert s.count(a)==1,(i,a); setsrc(i,s.replace(a,b))

rep(2,"the trials table are kept. This takes about ten minutes.","the trials table are kept. The cell prints how long this took (14 to 21 minutes in the runs made so far).")

LATE = (" Five of the 82 mice get a recomputed P1 after their first full-task session, and two (NYU-07, SWC_001) start on the dataset's"
        " first date, so their training may have begun before it; NYU-07 is both. With the five left out (variant), reading B gives 17.91,"
        " s.d. 10.38, 4 and 57; with all six left out, 17.79, 10.39, 4 and 57. The outcome is the same.")
rep(25,"The paper has 140 mice.","The paper has 140 mice."+LATE)
rep(28,"The lab groups hold 6 to 26 mice.","The lab groups hold 6 to 26 mice. With the five mice whose recomputed P1 falls after their first full-task session left out (variant) p = 0.08765, and with the mice starting on the dataset's first date also left out p = 0.118; Lab 6's interquartile range stays 5.00 days.")
rep(31,"(7301 with the rolling median, 7348 with days recounted over kept days).","(7301 with the rolling median, 7348 with days recounted over kept days). With the five mice whose recomputed P1 falls after their first full-task session left out (variant), reading B gives a mean of 10550 and s.d. 7085 (10521 and 7128 with the first-date mice also left out); the fastest and slowest mice are unchanged.")
rep(34,"Under the 1b-from-2019-09-12 variant it is 0.609.","Under the 1b-from-2019-09-12 variant it is 0.609. With the five mice whose recomputed P1 falls after their first full-task session left out it is 0.753, and 0.748 with the first-date mice also left out.")

rep(38,"so it does not narrow (11.0 to 22.3 over all later days), and","so it does not narrow: its width is 11.4 in days 1-10 and 11.7 in days 11-40 (11.0 to 22.3, a width of 11.3, over all later days), and")
rep(38,"The pandas rolling median (variant) gives 11.4 to 25.0 and 11.4 to 23.8 for the threshold.",
    "The pandas rolling median (variant) gives 11.4 to 23.9 and 11.4 to 23.1 for the threshold. The medfilt series has 162 early threshold values against 174 unfiltered: 33 days with a fit (12 of them in days 1-10) lose their filtered value, each next to a day without a fit, whose missing value the filter passes on. The rolling median now drops the days without a fit too, so it has 174.")

rep(41,"with the pandas rolling median they are 9.25 and 18.27.","with the pandas rolling median they are 9.25 and 18.04.")

setsrc(44, "**Result: partially reproduced, as verified; the criterion gives reproduced, and the change is proposed for a third round.** "
 "Reading 2 (the Figure 2a,d data, with the code's filter and day count) at days 14 and 39, which the criterion names if the text counts from 1, "
 "as the code's day 0 is the first training day (fig2bc counts days 1-10 as code days 0-9), puts all four values within tolerance: "
 "the mean rises from 80.83% to 85.41% and the s.d. falls from 17.30% to 10.74% (expected 80.7 +- 8.07 and 91.1 +- 9.11; 19.1 +- 1.91 and 10.1 +- 1.01). "
 "The match is fragile: 12 mice remain at day 39, and the day-14 s.d. clears its lower bound (17.19) by 0.11. "
 "The rolling-median variant of reading 2 also matches (81.03% and 86.55%, s.d. 17.41% and 9.86%). "
 "No other reading does: reading 2 at days 15 and 40 gives s.d. values of 15.45% and 8.40%, reading 1 at days 14 and 39 an s.d. of 17.08% at day 14, "
 "reading 1 at days 15 and 40 s.d. values of 14.91% and 6.71%, and reading 3 16.12% and 9.10%. Under every reading the mean rises and the s.d. falls.")

rep(50,'print("all trials of the dataset without stimOn, by lab:"','print("all trials of the 176 mice without stimOn, by lab:"')
rep(50,'print("trials without a stimulus onset time: %d of %d','print("trials of the 176 mice without a stimulus onset time: %d of %d')

s=src(len(C)-1)
s=s.replace("| fig2s2-variability-decreases | partially reproduced |","| fig2s2-variability-decreases | partially reproduced (verified); reproduced proposed |")
s=s.replace("""  was on the full task with all contrasts that week, while CSHL_013 was at the first training
  stage; the copy under CSHL_013 is left out.""","""  was on the full task with all contrasts that week, while CSHL_013's sessions that week used the
  100% and 50% contrasts only (the first training stage); the copy under CSHL_013 is left out.""")
s=s.replace("""- Nine sessions have trial `stop_time` values of 4e11 to 1.3e13 s (finding-stop-time-outliers).""","""- Nine sessions have trial `stop_time` values of 4e11 to 1.3e13 s (finding-stop-time-outliers).
- `stimOn_times` is missing on 5.9% of the trials of the paper's mice, unevenly by lab; at basic
  proficiency Lab 4 lacks it on 14.9% of trials with a response (finding-stimon-missing).""")
s=s.replace("""- Fewer mice than the paper's:""","""- Five of the 82 complete-history mice with a P1 get it after their first full-task session, and
  NYU-07 starts on the dataset's first date, so its training may have begun before. Leaving these
  mice out changes no outcome (variants in the training-time cells). Gaps of 10 to 19 days before
  P1 in 17 mice may be sessions missing from the deposit; the files cannot tell.
- Fewer mice than the paper's:""")
setsrc(len(C)-1, s)
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
EOF
python $TMPDIR/edit2.py && python -c "
import json
nb=json.load(open('ibl_2021.ipynb'))
s=''.join(nb['cells'][-1]['source']); print('fig2s2' in s and 'proposed' in s, 'stimon-missing' in s, 'NYU-07' in s)"
```

```
True True True
```

**Agent calls Bash**

```bash
python - <<'EOF'
p='README.md'
s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
rep("| Variability across mice falls with training | Partially reproduced |","| Variability across mice falls with training | Partially reproduced (change to reproduced proposed) |")
rep("""- some trial stop times are not in seconds.""","""- some trial stop times are not in seconds;
- stimulus onset times are missing on 5.9% of the trials of the paper's mice, and on 14.9% of
  Lab 4's trials at basic proficiency.""")
rep("""  their first full-task session;""","""  their first full-task session, and the training-time results without those mice;""")
rep("""- `ibl_2021.ipynb`: the analysis. It takes about 45 minutes, ten of them streaming the 6615 files and
  twelve fitting the Random Forest and Logistic Regression lab classifiers.""","""- `ibl_2021.ipynb`: the analysis. It took 51 to 57 minutes in the runs made so far, 14 to 21 of them
  streaming the 6615 files and 13 to 19 fitting the Random Forest and Logistic Regression lab
  classifiers; both times are printed.""")
open(p,'w').write(s)
EOF
sed -i 's/  runtime_minutes: 45/  runtime_minutes: 57/' entry.yaml; grep runtime entry.yaml; date -u
```

```
runtime_minutes: 57
Sat Dec 12 08:49:39 UTC 2026
```

**Agent calls Bash**

```bash
cd  && grep -n "stamp" tools/entry.py | head -20
```

```
30:A run that passes leaves a stamp beside the executed copies (.clean-run.json):
616:    """The stamp of executed copies that a run now would only make again: made from this hash, each copy still as
619:        stamp = json.loads((output_dir / STAMP).read_text())
621:        if stamp["hash"] != entry_hash(entry_dir) or time.time() - stamp["finished"] > REUSE_DAYS * 86400:
623:        if [n["path"] for n in entry["notebooks"]] != [r["notebook"] for r in stamp["results"]]:
625:        for r in stamp["results"]:
628:        return stamp
635:    stamp = None if fresh else reusable(entry_dir, output_dir, max_minutes)
636:    if stamp:
637:        when = time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime(stamp["finished"]))
638:        for r in stamp["results"]:
641:              f"{stamp['hash'][:12]}). Nothing was executed and no environment was built; --fresh runs it again.")
```

**Agent calls Bash**

```bash
grep -n "def entry_hash" -A15 tools/entry.py
```

```
601:def entry_hash(entry_dir: Path) -> str:
602-    """A hash of everything a run of the entry's notebooks reads from the repository: every file of the entry (its
603-    notebooks, helpers, lock and entry.yaml, which names the Python and the dataset versions), the packages `run`
604-    adds, and RUN_VERSION. Two runs from the same hash execute the same code on the same data versions."""
605-    import hashlib
606-    h = hashlib.sha256(f"run {RUN_VERSION}; harness {' '.join(HARNESS)}; python {python_of(entry_dir)}\n".encode())
607-    for path in sorted(p for p in entry_dir.rglob("*") if p.is_file()):
608-        rel = path.relative_to(entry_dir)
609-        if any(part in ("__pycache__", ".ipynb_checkpoints", ".venv") or part.endswith(".pyc") for part in rel.parts):
610-            continue
611-        h.update(f"{rel.as_posix()}\0{file_hash(path)}\n".encode())
612-    return h.hexdigest()
613-
614-
615-def reusable(entry_dir: Path, output_dir: Path, max_minutes: float) -> dict | None:
616-    """The stamp of executed copies that a run now would only make again: made from this hash, each copy still as
```

**Agent calls Bash**

```bash
date -u && (time python tools/entry.py all entries/ibl-2021) > $TMPDIR/run2.log 2>&1; tail -8 $TMPDIR/run2.log; date -u
```

```
Sat Dec 12 08:49:47 UTC 2026
Installed kernelspec registry-ibl-2021 in executed/ibl-2021/.venv/share/jupyter/kernels/registry-ibl-2021
0 error(s)
pass  ibl_2021.ipynb  (3355 s)

real	56m9.332s
user	159m11.526s
sys	0m39.541s
Sat Dec 12 09:45:56 UTC 2026
```

**Agent calls Bash**

```bash
python - <<'EOF'
import json
nb=json.load(open('executed/ibl-2021/ibl_2021.ipynb'))
C=nb['cells']
def out(i):
    s=''
    for o in C[i].get('outputs',[]):
        s+=(''.join(o.get('text','')) or ''.join(o.get('data',{}).get('text/plain','')))
    return s
print(out(3)); print(out(50)); print(out(81)[-700:])
for i in [24,27,30,33]: print('\n'.join(l for l in out(i).splitlines() if l.startswith('variant, main, reading B, late') or 'variant, late' in l or 'variant, main, late' in l))
print('\n'.join(out(37).splitlines()[:9])); print(out(40)[-1400:-600]); print(out(43)[:900])
EOF
```

```
6615 assets; 6615 sessions read; 4260440 trials
loading took 13.8 min

trials of the 176 mice without a stimulus onset time: 243636 of 4162616 (5.9%)

S1 trials with a response (complete history): 167118; without a stimulus onset time: 2788
missing stimOn by lab (fraction of trials with a response): {'Lab 1': 0.0025, 'Lab 2': 0.0053, 'Lab 3': 0.0009, 'Lab 4': 0.1491, 'Lab 5': 0.0012, 'Lab 6': 0.0002, 'Lab 7': 0.0033}
mice with more than 10% missing: 1
all trials of the 176 mice without stimOn, by lab: {'Lab 1': 0.0273, 'Lab 2': 0.1473, 'Lab 3': 0.0425, 'Lab 4': 0.0928, 'Lab 5': 0.0108, 'Lab 6': 0.0649, 'Lab 7': 0.0038}

Logistic Regression: 5 mice per lab, 1000 subsamples; accuracy mean 0.077 +- 0.055, 2.5th pct 0.000; null mean 0.068; above chance: False
   other four seeds (100 subsamples each): accuracy mean 0.069 to 0.084; 2.5th pct 0.000 to 0.000; null mean 0.068 to 0.074; above chance [False]; 473 s
Random Forest: 5 mice per lab, 100 subsamples; accuracy mean 0.125 +- 0.062, 2.5th pct 0.029; null mean 0.110; above chance: False
   other four seeds (25 subsamples each): accuracy mean 0.119 to 0.139; 2.5th pct 0.029 to 0.046; null mean 0.105 to 0.112; above chance [False]; 659 s
reproduced when neither is above chance

variant, main, reading B, late P1 left out: n = 77, mean 17.91, s.d. 10.38, min 4, max 57
variant, main, reading B, late P1 and first-date mice left out: n = 76, mean 17.79, s.d. 10.39, min 4, max 57
variant, late P1 left out: n = 77, Kruskal-Wallis p = 0.08765; IQR Lab 2 7.75, Lab 6 5.00
variant, late P1 and first-date mice left out: n = 76, Kruskal-Wallis p = 0.118; IQR Lab 2 7.75, Lab 6 5.00
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
for n in 0.0338 0.1406 0.05013 "0.758" 707.4 "0.4415" "28.50" "8.49e-15" "6465" "0.124"; do printf "%s: " "$n"; grep -c -- "$n" executed/ibl-2021/ibl_2021.ipynb; done
```

```
0.0338: 2
0.1406: 2
0.05013: 3
0.758: 2
707.4: 3
0.4415: 2
28.50: 0
8.49e-15: 2
6465: 4
0.124: 3
```

**Agent calls Bash**

```bash
grep -o -- "28\.5[0-9]*[^0-9]" executed/ibl-2021/ibl_2021.ipynb | head; date -u
```

```
28.5%
28.5,
28.5 
28.5 
28.5%
28.5 
Sat Dec 12 09:46:08 UTC 2026
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/ibl-2021-02.yaml",
 "old_string": "  measured:\n  - 82.03\n  - 86.31\n  - 15.45\n  - 8.4\n  notes: 'Under every reading the mean rises and the s.d. falls from day 15 to day 40, but no reading has all four values\n    within tolerance; the s.d. values are below the paper''s. Reading 2 (50:50 days, code''s filter and day count): mean 82.03%\n    and 86.31%, s.d. 15.45% and 8.40% (expected 19.1 +- 1.91 and 10.1 +- 1.01); 58 mice at day 15, 12 at day 40. Reading 1:\n    86.49% and 91.65%, s.d. 14.91% and 6.71%. Reading 3 (unfiltered, binned): 86.08% and 91.59%, s.d. 16.12% and 9.10%. Variants:\n    rolling median and days recounted over 50:50 days, s.d. 15.62% and 6.43%; days recounted over kept days (reading 1), 14.86%\n    and 8.35%. Measured values are those of reading 2. The outcome changed from reproduced: with the code''s filter and day\n    count (verifier point 4), and with the two mice outside the paper''s project left out, the s.d. values fall below tolerance.'",
 "new_string": "  measured:\n  - 80.83\n  - 85.41\n  - 17.3\n  - 10.74\n  notes: 'Reading 2 (50:50 days, code''s filter and day count) at days 14 and 39, which the criterion names if the text counts\n    from 1, puts all four values within tolerance: mean 80.83% and 85.41%, s.d. 17.30% and 10.74% (expected 80.7 +- 8.07,\n    91.1 +- 9.11, 19.1 +- 1.91, 10.1 +- 1.01); 65 mice at day 14, 12 at day 39. The day-14 s.d. clears its lower bound (17.19)\n    by 0.11. The rolling-median variant of reading 2 also matches (81.03% and 86.55%, s.d. 17.41% and 9.86%). No other reading\n    does: reading 2 at days 15 and 40 gives s.d. 15.45% and 8.40%; reading 1 at days 14 and 39 gives s.d. 17.08% and 8.37%,\n    at days 15 and 40 14.91% and 6.71%; reading 3 (unfiltered, binned) 16.12% and 9.10%. Under every reading the mean rises\n    and the s.d. falls. Measured values are those of reading 2 at days 14 and 39, the reading that matches. The round-1 revision\n    changed the outcome from reproduced to partially reproduced, having missed the day 14 and 39 rows; round 2 verified partially\n    reproduced and the verifier would give reproduced, so the change back to reproduced is proposed.'\n  proposed:\n    outcome: reproduced\n    reason: The criterion holds the claim reproduced when the mean rises and the s.d. falls with all four values within tolerance\n      under one reading, and it names days 14 and 39 if the text counts from 1. Reading 2 at days 14 and 39 gives 80.83% and\n      85.41%, s.d. 17.30% and 10.74%, all within tolerance (cell claim:fig2s2-variability-decreases). The match is fragile,\n      with 12 mice at day 39 and the day-14 s.d. 0.11 above its lower bound."
}
```

```
The file attempts/ibl-2021-02.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/ibl-2021-02.yaml",
 "old_string": "    the paper's p = 0.25. One of the two parts holds, so the outcome is kept as partially reproduced; the verifier would give\n    not reproduced.",
 "new_string": "    the paper's p = 0.25. One of the two parts holds, so the outcome is partially reproduced; the round-2 verifier agrees."
}
```

```
The file attempts/ibl-2021-02.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/ibl-2021-02.yaml",
 "old_string": "    to 3.7 and -8.9 to 7.0. Four of eight bounds are within tolerance (both threshold lower bounds, the later threshold upper\n    bound, the later bias upper bound), and the threshold range does not narrow (it narrows to 11.0 to 22.3 over all later\n    days, three bounds within). Without the filter: threshold 10.4 to 24.3 then 10.8 to 23.7 (narrower), bias -9.5 to 5.9\n    then -9.2 to 7.4, two bounds within. Pandas rolling median (variant): threshold 11.4 to 25.0 then 11.4 to 23.8, bias -10.0\n    to 6.7 then -9.1 to 7.3, four within. No reading meets all eight. 2050 day fits of 82 mice, 1234 with six or more signed\n    contrasts. The outcome changed from partially reproduced: the bias ranges differ from the paper''s under every reading,\n    and with the code''s filter the threshold range does not narrow.'",
 "new_string": "    to 3.7 and -8.9 to 7.0. Four of eight bounds are within tolerance (both threshold lower bounds, the later threshold upper\n    bound, the later bias upper bound), and the threshold range does not narrow (width 11.4, then 11.7; over all later days\n    11.0 to 22.3, width 11.3, three bounds within). Without the filter: threshold 10.4 to 24.3 then 10.8 to 23.7 (narrower),\n    bias -9.5 to 5.9 then -9.2 to 7.4, two bounds within. Pandas rolling median (variant, now with the days without a fit\n    dropped as for the code''s filter): threshold 11.4 to 23.9 then 11.4 to 23.1, bias -10.0 to 6.7 then -9.1 to 7.3, four\n    within. No reading meets all eight. 2050 day fits of 82 mice, 1234 with six or more signed contrasts. The code''s filter\n    has 162 early threshold values against 174 unfiltered: 33 days with a fit (12 in days 1-10) lose their filtered value,\n    each next to a day without a fit, whose missing value the filter passes on. The outcome changed from partially reproduced\n    in round 1: the bias ranges differ from the paper''s under every reading, and with the code''s filter the threshold range\n    does not narrow.'"
}
```

```
The file attempts/ibl-2021-02.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/ibl-2021-02.yaml",
 "old_string": "bias is 8.40, outside tolerance (threshold 17.81); with the rolling median 9.25 and 18.27;",
 "new_string": "bias is 8.40, outside tolerance (threshold 17.81); with the rolling median 9.25 and 18.04;"
}
```

```
The file attempts/ibl-2021-02.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/ibl-2021-02.yaml",
 "old_string": "    in place of the code's 2000, to fit the notebook's time limit (about 12 minutes in four processes); the rule (2.5th percentile\n    against the null mean) is the same.",
 "new_string": "    in place of the code's 2000, to fit the notebook's time limit (13 to 19 minutes in four processes in the runs made, as\n    the cell prints); the rule (2.5th percentile against the null mean) is the same."
}
```

```
The file attempts/ibl-2021-02.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/ibl-2021-02.yaml",
 "old_string": "    the mean and maximum are within tolerance and the s.d. and minimum are not. With the pipeline's check of the current session\n    only (a variant), reading B gives 17.31, 10.26, 3 and 48.",
 "new_string": "    the mean and maximum are within tolerance and the s.d. and minimum are not. With the pipeline's check of the current session\n    only (a variant), reading B gives 17.31, 10.26, 3 and 48. Five of the 82 mice get a recomputed P1 after their first full-task\n    session, and NYU-07 (one of them) and SWC_001 start on the dataset's first date, so their training may have begun before\n    it; with the five left out reading B gives 17.91, 10.38, 4 and 57, and with all six 17.79, 10.39, 4 and 57, the same outcome.\n    17 mice have gaps of 10 to 19 days before P1, eight of them Lab 6 mice in August and September 2019; if the deposit lacks\n    sessions there, days to P1 are undercounted, which the files cannot tell.'"
}
```

```
The file attempts/ibl-2021-02.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/ibl-2021-02.yaml",
 "old_string": "    sessions there, days to P1 are undercounted, which the files cannot tell.'",
 "new_string": "    sessions there, days to P1 are undercounted, which the files cannot tell."
}
```

```
The file attempts/ibl-2021-02.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/ibl-2021-02.yaml",
 "old_string": "    differ at p < 0.05 either, so the outcome changed from partially reproduced to not reproduced.",
 "new_string": "    differ at p < 0.05 either, so the outcome changed from partially reproduced to not reproduced. With the five mice whose\n    recomputed P1 falls after their first full-task session left out (variant) p = 0.08765, and 0.118 with the two mice starting\n    on the dataset's first date also left out; Lab 6's interquartile range stays 5.0 days. Gaps of 10 to 19 days before P1\n    in 17 mice, eight of them in Lab 6, may be sessions missing from the deposit, which would undercount days to P1 and bear\n    on the Lab 6 range; the files cannot tell."
}
```

```
The file attempts/ibl-2021-02.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/ibl-2021-02.yaml",
 "old_string": "    days; the per-mouse variant gives 6190.'",
 "new_string": "    days; the per-mouse variant gives 6190. With the five mice whose recomputed P1 falls after their first full-task session\n    left out (variant), reading B gives 10550 and s.d. 7085 (10521 and 7128 with the mice starting on the dataset''s first\n    date also left out), with the same fastest and slowest mice.'"
}
```

```
The file attempts/ibl-2021-02.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/ibl-2021-02.yaml",
 "old_string": "    0.777; with 1b from 2019-09-12 0.609.'",
 "new_string": "    0.777; with 1b from 2019-09-12 0.609. With the five mice whose recomputed P1 falls after their first full-task session\n    left out 0.753, and 0.748 with the mice starting on the dataset''s first date also left out.'"
}
```

```
The file attempts/ibl-2021-02.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/ibl-2021-02.yaml",
 "old_string": "    sessions rests. It must be recomputed from the trials, which gives 113 and 79 (of the 176 mice of the paper's project)\n    proficient mice where the paper counts 140 and 98.",
 "new_string": "    sessions rests. It must be recomputed from the trials, which gives 113 and 79 (of the 176 mice of the paper's project)\n    proficient mice where the paper counts 140 and 98; these counts are printed in the cell claim:cohort-counts."
}
```

```
The file attempts/ibl-2021-02.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/ibl-2021-02.yaml",
 "old_string": "  statement: 'stimOn_times is missing on 257021 of 4260440 trials (6.0%), unevenly by lab: from 0.4% of trials in Lab 7 to\n    14.7% in Lab 2. At basic proficiency (S1) Lab 4 lacks it on 14.9% of trials with a response, the other labs on 0.02% to\n    0.53%. Trial durations and the 1b reaction-time criterion use only the trials that have it.'\n  notebook: ibl_2021.ipynb\n  output: sanity",
 "new_string": "  statement: 'stimOn_times is missing on 243636 of the 4162616 trials of the 176 mice of the paper''s project (5.9%; 257021\n    of 4260440 over the whole dataset), unevenly by lab: from 0.4% of trials in Lab 7 to 14.7% in Lab 2. At basic proficiency\n    (S1) Lab 4 lacks it on 14.9% of trials with a response, the other labs on 0.02% to 0.53%. Trial durations and the 1b reaction-time\n    criterion use only the trials that have it.'\n  notebook: ibl_2021.ipynb\n  output: finding-stimon-missing"
}
```

```
The file attempts/ibl-2021-02.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cat >> attempts/ibl-2021-02.yaml <<'EOF'
- date: '2026-12-12'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: Round 2. The full executed notebook with the conclusions and the summary, the helper module, the claims file
    and this record, with the paper's full text. Its report is transcripts/ibl-2021/verifier-2-report.md. Of its section 2,
    the sentences it found unsupported are corrected (cells 38 and 44, the summary, README and record timings, findings 1, 3
    and 9). Of its remaining points, the mice with a late recomputed P1 are now shown as variants in the training-time cells,
    the date gaps are named as a limitation in the notes, the twelve lost medfilt threshold values are explained in the fig2bc
    cell, and the rolling-median variant now drops the days without a fit. Its round-1 points 1 to 3 and 5 to 9 it found
    resolved.
  results:
  - claim: cohort-counts
    agrees: true
    outcome: not_reproduced
    reason: Agrees (37 of 39 outcomes). Point 1, the project filter, cutoff date and excluded session, is now applied (cell
      14).
    response: Outcome unchanged. Finding 3 now says that its counts (113 and 79) are printed in the cell claim:cohort-counts.
  - claim: fig2g-days-to-proficiency
    agrees: true
    outcome: partially_reproduced
    reason: Agrees. In 5 of 82 complete-history mice the recomputed P1 falls after the first biased session (cell 18); NYU-07
      starts on the dataset's first date, most likely began training before the deposit, so its days to P1 are inflated, and
      ibl_witten_15 is late by about 3 weeks. 17 of 82 mice have gaps of more than 7 days before P1, including 8 Lab 6 mice
      with 12- to 19-day gaps; if the deposit lacks those sessions, days to P1 are undercounted, which bears on the s.d. and
      minimum and is undecidable from the files. Neither is reported as a limitation.
    response: Outcome unchanged. The notebook now prints reading B without the five late-P1 mice (17.91, 10.38, 4, 57) and
      without them and the two mice starting on the dataset's first date (17.79, 10.39, 4, 57); the outcome is the same. The
      notes now name both the late P1 and the date gaps as limitations.
  - claim: fig2g-days-differ-across-labs
    agrees: true
    outcome: not_reproduced
    reason: Accepts the change since round 1, not reproduced with p = 0.0501 (cell 27). The late-P1 mice and the date gaps
      bear on it (the Lab 4 maximum, the Lab 6 IQR of 5.0 against 22).
    response: Outcome unchanged. Without the five late-P1 mice p = 0.08765, and 0.118 without the first-date mice too; the
      Lab 6 range stays 5.0 days. The notes say so and name the date gaps.
  - claim: fig2s1-trials-to-proficiency
    agrees: true
    outcome: partially_reproduced
    reason: Agrees. The late-P1 mice stay in fig2s1, with small effects on the means.
    response: Outcome unchanged. Without the five late-P1 mice reading B gives 10550 and s.d. 7085; the fastest and slowest
      mice are the same.
  - claim: fig2h-proportion-learned-40-days
    agrees: true
    outcome: reproduced
    reason: Agrees. The late-P1 mice stay in fig2h, with small effects.
    response: Outcome unchanged. Without the five late-P1 mice the proportion at day 40 is 0.753, and 0.748 without the first-date
      mice too.
  - claim: fig2bc-threshold-bias-iqr
    agrees: true
    outcome: not_reproduced
    reason: Accepts the change since round 1, not reproduced; at most 4 of 8 bounds are within tolerance under any reading
      (cell 37). Cell 38's "so it does not narrow (11.0 to 22.3 over all later days)" and the record's "narrows to 11.0 to 22.3
      over all later days" contradict each other; the width goes from 11.4 to 11.3. Twelve early medfilt threshold values are
      lost (162 against 174 unfiltered), which is not explained, and the rolling-median variant keeps threshold values from
      days with fewer than six contrasts (n_early 220).
    response: Outcome unchanged. Cell 38 and the notes now give the widths (11.4 in days 1-10, 11.7 in days 11-40, 11.3 over
      all later days). The cell now prints that 33 days with a fit (12 in days 1-10) lose their medfilt value, each next to
      a day without a fit. The rolling-median variant now drops the days without a fit (n_early 174), giving 11.4 to 23.9 then
      11.4 to 23.1; still four of eight bounds within tolerance.
  - claim: fig2-abs-bias-threshold-during-training
    agrees: true
    outcome: reproduced
    reason: Agrees. It rests on the unfiltered reading, which the criterion allows; under the code's filter the mean absolute
      bias is 8.40, outside tolerance, and the notes say so.
    response: Outcome unchanged. With the rolling-median variant now dropping the days without a fit, its threshold mean is
      18.04 (was 18.27); notes and cell 41 updated.
  - claim: fig2s2-variability-decreases
    agrees: false
    outcome: reproduced
    reason: The criterion names days 14 and 39 as part of each reading if the text counts from 1, and the notebook counts that
      way for fig2bc. Cell 43 prints reading 2 at day 14, mean 80.83 and s.d. 17.30, and at day 39, mean 85.41 and s.d. 10.74;
      all four are within tolerance, the mean rises and the s.d. falls, and the rolling-median variant also passes. Reproduced,
      and fragile, as only 12 mice remain at day 39 and the day-14 s.d. clears its lower bound (17.19) by 0.11. Cell 44's "no
      reading puts all four values within tolerance" and the same sentence in the notes, Summary and README are contradicted.
    response: The verified outcome (partially reproduced) is kept, as round 2 may not change it, and the change to reproduced
      is proposed under `proposed`. Cell 44, the notes, the measured values (now reading 2 at days 14 and 39), the Summary and
      the README now say that reading 2 at days 14 and 39 matches, and that the match is fragile.
  - claim: early-sessions-predict-slow-learners
    agrees: true
    outcome: blocked
    reason: Accepts the change since round 1, blocked (methods_underspecified) (cell 46).
    response: Outcome unchanged.
  - claim: fig3c-easy-errors-basic
    agrees: true
    outcome: partially_reproduced
    reason: Agrees. Point 8, the two dropped mice, are named (cell 49).
    response: Outcome unchanged.
  - claim: fig3de-threshold-bias-basic
    agrees: true
    outcome: reproduced
    reason: Agrees. The assumption (complete-history mice only) is stated and reasonable, and the record says the outcome turns
      on it; with all 92 mice the threshold s.d. is 4.28, outside tolerance (cell 54).
    response: Outcome unchanged; still marked `assumed`.
  - claim: fig3cde-no-lab-difference-medians
    agrees: true
    outcome: reproduced
    reason: Agrees (37 of 39 outcomes).
    response: Outcome unchanged.
  - claim: fig3cde-no-lab-difference-variances
    agrees: true
    outcome: reproduced
    reason: Agrees (37 of 39 outcomes).
    response: Outcome unchanged.
  - claim: fig3s2a-trial-duration
    agrees: true
    outcome: not_reproduced
    reason: Accepts the change since round 1, not reproduced (cell 63). Missing stimOn by lab is now printed (cell 49). Finding
      9's output tag points to `sanity`, which shows only the total; the by-lab figures it states are printed in cell 49.
    response: Outcome unchanged. The missing stimOn counts now have their own cell, finding-stimon-missing, which finding 9 names;
      its statement now gives the count over the paper's 176 mice that the cell prints, with the whole-dataset total from the
      sanity cell.
  - claim: fig3s2b-trials-per-session
    agrees: true
    outcome: partially_reproduced
    reason: Agrees (37 of 39 outcomes).
    response: Outcome unchanged.
  - claim: fig3f-classifier-chance-basic
    agrees: true
    outcome: reproduced
    reason: Agrees (37 of 39 outcomes).
    response: Outcome unchanged.
  - claim: fig3f-positive-control
    agrees: true
    outcome: reproduced
    reason: Agrees (37 of 39 outcomes).
    response: Outcome unchanged.
  - claim: fig3s3-other-classifiers
    agrees: true
    outcome: reproduced
    reason: Accepts the change since round 1, reproduced with fewer subsamples; neither classifier is above chance under any
      of the five seeds (cell 80). The "twelve" and "about 12 minutes" of the README and record do not match cell 80's 342 s
      + 469 s, about 13.5 min; loading ran 21 min against the "about ten minutes" of the README and cell 2, and the whole run
      about 51 min against "about 45".
    response: Outcome unchanged. Loading now prints its time (13.8 min in this run). The README, cell 2, the deviation and entry.yaml
      now give the ranges seen in the verifier's run and this one (loading 14 to 21 min, classifiers 13 to 19 min, the whole
      notebook 51 to 57 min).
  - claim: lab-link
    agrees: true
    outcome: reproduced
    reason: Agrees (37 of 39 outcomes).
    response: Outcome unchanged.
  - claim: fig3s1a-choice-consistency-basic
    agrees: true
    outcome: reproduced
    reason: Agrees (37 of 39 outcomes).
    response: Outcome unchanged.
  - claim: fig3s1bc-choice-consistency-full
    agrees: true
    outcome: partially_reproduced
    reason: In round 1 it said not reproduced and now accepts partially reproduced. The claim has two separate tests; (c) holds
      with p = 0.1406 and (b) fails with p = 0.0338 (cell 88), the same kind of rating it agreed to for fig3s4 and fig3s2b.
      The record's line "the verifier would give not reproduced" should be dropped or updated.
    response: Outcome unchanged; the notes now say that the round-2 verifier agrees.
  - claim: fig3s4-looser-criterion
    agrees: true
    outcome: partially_reproduced
    reason: Agrees (37 of 39 outcomes).
    response: Outcome unchanged.
  - claim: fig3s5-first-full-sessions
    agrees: true
    outcome: not_reproduced
    reason: Agrees. Point 5, the fig3s5 variants, are run (cell 96).
    response: Outcome unchanged.
  - claim: fig3s5a-prior-used-from-first-sessions
    agrees: true
    outcome: reproduced
    reason: Agrees (37 of 39 outcomes).
    response: Outcome unchanged.
  - claim: full-task-training-time
    agrees: true
    outcome: partially_reproduced
    reason: Agrees (37 of 39 outcomes).
    response: Outcome unchanged.
  - claim: fig4cd-biasshift-largest-at-zero
    agrees: true
    outcome: reproduced
    reason: Agrees (37 of 39 outcomes).
    response: Outcome unchanged.
  - claim: fig4de-biasshift-no-lab-difference
    agrees: true
    outcome: reproduced
    reason: Agrees (37 of 39 outcomes).
    response: Outcome unchanged.
  - claim: fig4f-threshold-unchanged-by-block
    agrees: true
    outcome: reproduced
    reason: Agrees (37 of 39 outcomes).
    response: Outcome unchanged.
  - claim: fig4gh-lapses-change-with-block
    agrees: true
    outcome: partially_reproduced
    reason: Agrees (37 of 39 outcomes).
    response: Outcome unchanged.
  - claim: fig4i-bias-shifts-with-block
    agrees: true
    outcome: partially_reproduced
    reason: Agrees (37 of 39 outcomes).
    response: Outcome unchanged.
  - claim: fig4fi-no-lab-difference
    agrees: true
    outcome: reproduced
    reason: Agrees (37 of 39 outcomes).
    response: Outcome unchanged.
  - claim: fig4j-classifier-chance-full
    agrees: true
    outcome: reproduced
    reason: Agrees (37 of 39 outcomes).
    response: Outcome unchanged.
  - claim: fig5cf-glm-weights
    agrees: true
    outcome: reproduced
    reason: Agrees (37 of 39 outcomes).
    response: Outcome unchanged.
  - claim: fig5dg-history-weights-higher-full
    agrees: true
    outcome: reproduced
    reason: Agrees (37 of 39 outcomes).
    response: Outcome unchanged.
  - claim: fig5s2-glm-accuracy
    agrees: true
    outcome: reproduced
    reason: Agrees (37 of 39 outcomes).
    response: Outcome unchanged.
  - claim: fig5s2-weights-similar-across-labs
    agrees: true
    outcome: not_reproduced
    reason: Agrees (37 of 39 outcomes).
    response: Outcome unchanged.
  - claim: fig5s1b-win-stay-lose-switch
    agrees: true
    outcome: reproduced
    reason: Agrees. Point 7, the per-task contrast filter, is shown as a variant (cell 141).
    response: Outcome unchanged.
  - claim: fig5s1c-updating-by-contrast
    agrees: true
    outcome: reproduced
    reason: Agrees (37 of 39 outcomes).
    response: Outcome unchanged.
  - claim: session-end-criteria
    agrees: true
    outcome: not_reproduced
    reason: Agrees (37 of 39 outcomes).
    response: Outcome unchanged.
  findings:
  - finding: 1
    agrees: true
    reason: Cell 8 shows the same rig SESSION_DATETIME to the microsecond under two subject IDs, all trial columns identical
      except feedback_times (equal where both are present), and neighbouring sessions that fit CSHL_015 and not CSHL_013;
      the output supports the duplication and the attribution to CSHL_015. It does not show the "100% and 50% only" detail.
      Critical is the right rating, as one session is deposited as two and filed under the wrong subject, and nothing in the
      files marks the copy. The finding gives no versions or fixed_in.
    response: Severity kept at critical. Cell 8 now prints each neighbouring session's contrasts, and CSHL_013's five are
      all [50.0, 100.0], which shows the 100% and 50% detail; the Summary says the same. The finding has no `versions` or `fixed_in`
      because the pinned version, 0.211209.1413, is the newest published one, so no later version could be checked.
EOF
python -c "import yaml;d=yaml.safe_load(open('attempts/ibl-2021-02.yaml'));print(len(d['verifications']), len(d['verifications'][1]['results']))"
```

```
2 39
```

**Agent calls Bash**

```bash
date -u; python tools/entry.py all entries/ibl-2021 2>&1 | tail -15
```

```
Sat Dec 12 09:47:50 UTC 2026
0 error(s)
pass  ibl_2021.ipynb  (3355 s, reused)
reused the executed copies of 2026-12-12 09:45 UTC: nothing the run reads has changed since (hash 8a3b71de428d). Nothing was executed and no environment was built; --fresh runs it again.
```

**Agent calls Bash**

```bash
ls tools | head -50; grep -n "def check\b\|attempts/" tools/entry.py | head
```

```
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
build_targets.py
build_zenodo_targets.py
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 182,215p tools/entry.py; grep -rn "proposed" tools/agent_run.py | head -5
```

```
def check(entry_dir: Path) -> Report:
    report = Report()
    rel = entry_dir.relative_to(ROOT)
    entry = validate(report, entry_dir / "entry.yaml", "entry")
    if entry is None:
        return report
    if entry.get("name") != entry_dir.name:
        report.error(rel / "entry.yaml", f"name {entry.get('name')!r} must match the directory name")

    listed = [n["path"] for n in entry.get("notebooks", [])]
    present = sorted(p.name for p in entry_dir.glob("*.ipynb"))
    for name in sorted(set(present) - set(listed)):
        report.error(rel / name, "notebook is not listed in entry.yaml")
    for name in sorted(set(listed) - set(present)):
        report.error(rel / "entry.yaml", f"listed notebook {name!r} does not exist")
    helpers = entry.get("helpers", [])
    for name in helpers:
        if not (entry_dir / name).is_file():
            report.error(rel / "entry.yaml", f"listed helper {name!r} does not exist")

[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json,yaml,jsonschema
s=json.load(open('schemas/attempt.schema.json'));d=yaml.safe_load(open('attempts/ibl-2021-02.yaml'))
jsonschema.validate(d,s);print('valid')
"; python tools/agent_run.py proposals author-revise-2 ibl-2021 2>&1 | tail -2; grep -n " — \|rather" attempts/ibl-2021-02.yaml entries/ibl-2021/README.md | head
```

```
valid
true
```

**Agent calls Bash**

```bash
grep -c "—\|rather" entries/ibl-2021/ibl_2021.ipynb; date -u
```

```
0
Sat Dec 12 09:48:08 UTC 2026
```

**Agent**

I worked through every point in the round-2 report. The entry was re-run from scratch with `python tools/entry.py all entries/ibl-2021`: 0 errors, the notebook passed in 56 min, and the record validates against the schema. I did not commit anything.

**Outcomes**
- No outcome changed, as round 2 requires.
- **fig2s2-variability-decreases:** stays partially reproduced, and a change to **reproduced** is now recorded under `proposed`. The verifier was right: the criterion also names days 14 and 39, and reading 2 at those days puts all four values within tolerance. The mean rises from 80.83 to 85.41 and the s.d. falls from 17.30 to 10.74. The match is fragile: only 12 mice remain at day 39, and the day-14 s.d. clears its lower bound by 0.11. The notebook conclusion, notes, measured values, summary and README now say this. A third verification round needs to settle it; the tool that checks for proposals returns `true`.
- **fig3s1bc:** the line saying the verifier would give not reproduced is removed. The round-2 verifier accepts partially reproduced.

**Corrected or added**
- **fig2bc narrowing sentence:** the notebook and the record now give the actual widths (11.4, then 11.7; 11.3 over all later days), so they no longer contradict each other.
- **Run times:** the loading cell now prints how long it took (13.8 min in this run). The README, the loading cell's text, the fig3s3 deviation and `entry.yaml` now give the ranges from the verifier's run and mine: loading 14 to 21 min, the two classifiers 13 to 19 min, the whole notebook 51 to 57 min.
- **Finding 1 (duplicate session):** the cell now prints each neighbouring session's contrasts. CSHL_013's five are all 50% and 100% only, which backs the statement. The severity stays `critical`, as the verifier agreed. It has no `versions` or `fixed_in` because the pinned version is the newest one published, so no later version could be checked.
- **Finding 3:** the statement now says where the counts 113 and 79 are printed.
- **Finding 9 (missing stimulus onset times):** it has its own cell, `finding-stimon-missing`, which prints the by-lab figures. The statement now gives that cell's count, 243,636 of 4,162,616 trials for the paper's 176 mice, plus the whole-dataset total.
- **Mice with a late recomputed P1:** five mice, plus two that start on the dataset's first date, are now shown as variants in the four training-time claims. Leaving them out changes no outcome; for example, the lab test gives p = 0.088 and 0.118.
- **Date gaps:** 17 mice have gaps of 10 to 19 days before P1. Whether sessions are missing there cannot be told from the files, so this is now in the notes as a limitation.
- **Lost filtered values in fig2bc:** the notebook now shows why 12 early threshold values disappear under the code's filter. A missing value on a neighbouring day spreads through the filter.
- **Rolling-median variant:** it now also drops days without a fit. Some numbers in the variants changed, but no outcome did.
- **Round-2 record:** all 39 claims and the review of finding 1 are recorded under `verifications`, with each response.

**Not done**
- No question was added to `questions/ibl-2021.yaml`, because the verifier reported no place where the claims file misreads the paper.
- Whether training days really line up with the paper's 50:50 days still rests on the claims file's answer. The verifier notes this touches only variants or fig2bc, which fails under every reading, so it is left as it is.

## End of run

51 turns, 119 minutes, $2.84 at API prices, result: success.
