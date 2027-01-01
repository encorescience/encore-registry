# mcguire-2014 · author-revise-2 · run 53107472749

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/mcguire-2014/verifier-2-report.md; ls -R entries/mcguire-2014 | head -80; ls transcripts/mcguire-2014 questions; wc docs/protocol.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b39cc73f-a323-416b-8101-c974dfa5f0e9/tool-results/bjb7xl6bf.txt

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
Fri Jan  1 07:41:13 UTC 2027
**Verifier report, round 2: McGuire et al. (2014), ds003772**

I did not re-run the notebook or open any data. Cell numbers are those of the notebook supplied for this round.

**Main finding.** The conclusions, the attempt record and the README were written from a different run than the notebook supplied.
- For `fig6b-residual-in-common-rois`, the text says reproduced and the notebook prints `partially_reproduced`.
- Many smaller numbers also differ. Where I compared them, the printed values match my round-1 figures (for example cerebellum p = 0.084, and fig6c z = 0.42).

## 1. Outcomes

The attempt record holds 42 claims: 25 reproduced, 10 partially reproduced, 4 not reproduced and 3 blocked. I agree with 41.

**Disagree: `fig6b-residual-in-common-rois`.** It should be partially reproduced.
- Cell 129 gives left parietal p = 0.0078 (t-test) and 0.0140 (signed-rank), against a threshold of 0.0071. No region survives in any sphere reading.
- Six of seven medians are positive, which the criterion calls partial. The cell's verdict line says so.
- Cell 132 finds the full criterion met in 0 of 7 sphere positions.
- The correct tally is 24 reproduced, 11 partially reproduced, 4 not reproduced and 3 blocked. Cell 149 prints 24, 11 and 4 for the tested claims.

**Agree, with the caveat already stated in the record:**
[... 525 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 130,
 "limit": 420
}
```

```
130	     is chosen), the criterion names the readings the paper's text allows,
131	     before the analysis, and the notebook runs each of them. The outcome is
132	     the one they all give; when they give different outcomes, the author
133	     adopts the reading the paper best supports, as an assumption, or blocks
134	     the claim as `methods_underspecified` when no choice is defensible
135	     (author, step 1.6), with every result shown. An outcome that rests on a
136	     choice the paper does not make is marked as resting on an assumption.
137	   - For a claim of absence ("no difference", "did not change"), the
138	     criterion names the test and threshold the paper used. The claim is
139	     reproduced when that test does not find the effect and not reproduced
140	     when it does; give the size of the effect either way. The rule for
141	     several readings does not apply: absence is judged on the paper's test
142	     alone, as written, even when the test mixes in a condition that does
143	     not belong (show the cleaner test as a variant).
144	   - If a criterion turns out unable to decide (two candidates tied), break
145	     the tie as the paper's methods or code imply, record it as a deviation,
146	     and show the other result.
147	   - `data`: what the paper's test of the finding uses, from the paper:
148	     `dataset` (the default: the data the paper describes recording),
149	     `with_labels`, `with_inputs` or `elsewhere` (step 4, and author, step
[... 400 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 550
}
```

```
550	  verification round, with its `reason` (see "Hand over for verification").
551	- **`inputs`**: everything used that is not in the dataset, each with where
552	  it came from (a DOI, or a repository at a commit).
553	- **`findings`**: the problems the attempt found, whatever the outcomes.
554	  A finding says what is wrong, missing or unclear; a check that passed is
555	  not one (step 2). Each is about one of two things, and is shown where it
556	  belongs:
557	  - **the data** (`about: data`): the dataset's files or metadata. Something
558	    is wrong, missing, undocumented or mislabelled, or differs from what the
559	    paper says the files hold. These are for the data owner and the archive,
560	    on the dataset's page. A mismatch between the files and the paper is about
561	    the data: it is what a user of the dataset needs to know.
562	  - **the paper** (`about: paper`): the paper, its methods or its published
563	    code, with nothing wrong in the files. These are on the paper's page.
564	
565	  The kinds are `metadata_error`, `data_missing`, `identifier_missing`,
566	  `format_error` (files that break their own format, such as unsorted spike
567	  times) and `metadata_insufficient` (a variable without a description or a
568	  needed mapping), which are about the data; `methods_unavailable`,
569	  `code_mismatch` (published code that disagrees with the paper or the data)
[... 251 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/mcguire-2014/author-revise-1-report.md entries/mcguire-2014/entry.yaml entries/mcguire-2014/README.md; cat tools/entry.py | head -250; grep -rl mcguire-2014 --include=*.yaml . | head; git status --short; ls -la; nproc; free -g; df -h .
```

```
I've answered every point in the round-1 report and re-run the entry from clean: it passes in 41 minutes. All 39 tested outcomes match the record, and the entry check gives 0 errors. Nothing is committed.

## Outcomes
The tally is now 25 reproduced, 10 partially reproduced, 4 not reproduced and 3 blocked. One outcome changed:

- **`fig6b-residual-in-common-rois`: partially reproduced to reproduced.** I changed nothing in this analysis. The run the verifier saw gave p = 0.0078 for left parietal. This run, on a different type of processor, gives 0.0070, and the threshold is 0.0071.
- **Why I changed it:** the criterion is applied as written to the run of record. A new cell shifts the regions by a tenth of a voxel, and the criterion then holds in 5 of 7 positions. Round 2 should look at this one closely.

## Kept, but fragile
- **`fig2c-reward-learning` and `fig6a-residual-update-dmfc`:** both depend on my extra rule of also dropping the update that ends in an invalid placement. Under the plain rule the first would be partial and the second not reproduced. I kept the rule as a stated assumption, and the question to the authors now asks about it.
- **`figs5b-ppi-by-region`:** it passes only on the number of regions, with the fourth at p = 0.0498, and the regions are not the paper's.
- **`fig5c-individual-differences-reward`:** with the 6 mm spheres, it holds only with the BLOCK response shape.

## Added or corrected
- **New outputs:**
  - a comparison of the invalid-trial rules
  - outcomes of each map claim by response shape (HRF)
  - 9 mm spheres for every analysis of the common regions
  - the preprocessing checks that were computed but never printed
- **Inferior DMFC region (`fig6c`):** the search is now limited to rostral and inferior cingulate. The outcomes are the same, but it may still not be the paper's region.
[... 433 more lines not kept]
```

**Agent calls Bash**

```bash
ls -laR executed | head -40; lscpu | grep -E "Model name|Flags" | cut -c1-200; python3 -c "
import nbformat
nb=nbformat.read('executed/mcguire-2014/reproduce_mcguire_2014.ipynb',4)
print(len(nb.cells))"; tail -5 executed/mcguire-2014/.clean-run.json; python3 tools/entry.py hash entries/mcguire-2014
```

```
executed:
total 12
drwxr-xr-x  3 runner runner 4096 Jan  1 07:41 .
drwxr-xr-x 21 runner runner 4096 Jan  1 07:41 ..
drwxr-xr-x  3 runner runner 4096 Jan  1 07:15 mcguire-2014

executed/mcguire-2014:
total 1112
drwxr-xr-x 3 runner runner    4096 Jan  1 07:15 .
drwxr-xr-x 3 runner runner    4096 Jan  1 07:41 ..
-rw-r--r-- 1 runner runner     319 Jan  1 07:15 .clean-run.json
drwxr-xr-x 5 runner runner    4096 Jan  1 06:49 .venv
-rw-r--r-- 1 runner runner 1114281 Jan  1 07:15 reproduce_mcguire_2014.ipynb
-rw-r--r-- 1 runner runner     173 Jan  1 07:15 result.json

executed/mcguire-2014/.venv:
total 32
drwxr-xr-x 5 runner runner 4096 Jan  1 06:49 .
drwxr-xr-x 3 runner runner 4096 Jan  1 07:15 ..
-rw-r--r-- 1 runner runner    1 Jan  1 06:49 .gitignore
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/mcguire-2014-01.yaml | wc; awk '/^verifications/{p=1} p' attempts/mcguire-2014-01.yaml | wc; awk '/^verifications/{exit} {print}' attempts/mcguire-2014-01.yaml | head -c 60000 | head -c 29000; grep -n "verifications\|findings" -A30 schemas/attempt.schema.json | head -150
```

```
<persisted-output>
Output too large (33.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b39cc73f-a323-416b-8101-c974dfa5f0e9/tool-results/bss310oxh.txt

Preview (first 2KB):
   1254   13194   84925
    349    3463   22419
schema_version: 3
id: mcguire-2014-01
datasets:
- archive: openneuro
  id: ds003772
  version: 1.0.1
  doi: 10.18112/openneuro.ds003772.v1.0.1
  relation: primary
paper: doi:10.1016/j.neuron.2014.10.013
date: 2026-12-31
entry: mcguire-2014
provenance:
  kind: agent
  accountable:
[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
grep -rn "processor\|cpu\|model name\|thread" -i entries/mcguire-2014/*.py | head -30; wc entries/mcguire-2014/*.py
```

```
entries/mcguire-2014/model.py:17:from concurrent.futures import ThreadPoolExecutor
entries/mcguire-2014/model.py:33:    with ThreadPoolExecutor(8) as p:
entries/mcguire-2014/prep.py:20:for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"):
entries/mcguire-2014/regions.py:6:from concurrent.futures import ThreadPoolExecutor
entries/mcguire-2014/regions.py:206:        with ThreadPoolExecutor(4) as p:
  346  2464 17074 entries/mcguire-2014/model.py
  422  2823 22313 entries/mcguire-2014/prep.py
  238  1911 14021 entries/mcguire-2014/regions.py
 1006  7198 53408 total
```

**Agent calls Bash**

```bash
cat executed/mcguire-2014/.clean-run.json executed/mcguire-2014/result.json; grep -n "verifications" tools/entry.py | head -30; grep -n "latest\|proposed" tools/entry.py | head -40
python3 - <<'E'
import nbformat,os
nb=nbformat.read('executed/mcguire-2014/reproduce_mcguire_2014.ipynb',4)
o=[]
for i,c in enumerate(nb.cells):
    o.append(f"\n#### CELL {i} {c.cell_type} {c.metadata.get('tags','')}\n{c.source}")
    for x in c.get('outputs',[]):
        t=x.get('text') or x.get('data',{}).get('text/plain','')
        o.append("--> "+t)
open(os.environ['TMPDIR']+'/old.txt','w').write("\n".join(o))
print(os.environ['TMPDIR'],len("\n".join(o)))
E
sed -n 1,420p entries/mcguire-2014/prep.py
```

```
{
 "entry": "mcguire-2014",
 "hash": "5dcc8758224a3060f2c44e5cf507aacc8563dc519635f0038320d90358a71154",
 "finished": 1798787703,
 "results": [
  {
   "notebook": "reproduce_mcguire_2014.ipynb",
   "ok": true,
   "seconds": 1544,
   "sha256": "341d8e0608d80da3283d774ad58a4c2ca27c285340c37f6fcdc26c208ef57348"
  }
 ]
}
{
 "entry": "mcguire-2014",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_mcguire_2014.ipynb",
   "ok": true,
[... 436 more lines not kept]
```

**Agent calls Bash**

```bash
cut -c1-900 $TMPDIR/old.txt | head -c 48000 | head -c 29500
```

```
#### CELL 0 markdown 
# McGuire, Nassar, Gold & Kable (2014) on OpenNeuro ds003772

Paper. McGuire, Nassar, Gold and Kable (2014), "Functionally Dissociable Influences on Learning Rate in a Dynamic Environment", Neuron, [doi:10.1016/j.neuron.2014.10.013](https://doi.org/10.1016/j.neuron.2014.10.013).

Dataset. [OpenNeuro ds003772](https://openneuro.org/datasets/ds003772/versions/1.0.1), snapshot 1.0.1, doi:10.18112/openneuro.ds003772.v1.0.1. The paper cites no version, so the most recent published snapshot is used. The only other one is 1.0.0, and 1.0.1 changes the references only. Files are read anonymously at the version-pinned addresses of the OpenNeuro API. Each file's `id`, its checksum, is printed by the first cell below.

Text. The claims were written from the accepted author manuscript in PubMed Central (PMC4437663), without Table S1 and without the figures' images. The letters M1 to M9 (methods) and O1 to O9 (details the paper leaves open, each with its readings) are defined in the header of `claims/mcguire-2014.yaml`.

Outside inputs. FSL's MNI152 template and the Harvard-Oxford atlases, from TemplateFlow (tpl-MNI152NLin6Asym, 2 mm), pinned by MD5 in `prep.py`.

| Claim | Status |
|---|---|
| `fig2c-cpp-learning` | tested |
| `fig2c-ru-learning` | tested |
| `fig2c-fixed-learning-rate` | tested |
| `fig2c-reward-learning` | tested |
| `behavior-regression-fit` | tested |
| `behavior-bias-and-edge` | tested |
| `behavior-variants-equivalent` | tested |
[... 302 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; grep -vE "^sub-[a-z]+[0-9]+/" old.txt > o2.txt; wc o2.txt; head -c 29000 <(tail -c +4600 o2.txt)
```

```
2296  27266 209195 o2.txt
9:.2f} GB; files read have the ids in the listing, for example")
for n in ("participants.tsv", f"sub-{subs[0]}/func/sub-{subs[0]}_task-changepoint_run-1_events.tsv", f"sub-{subs[0]}/func/sub-{subs[0]}_task-changepoint_run-1_bold.nii.gz"):
    print("  ", n, files[n]["id"])
print(f"participants {len(people)}, female {(people.sex=='f').sum()}, age mean {people.age.mean():.1f} SD {people.age.std():.1f} range {people.age.min()}-{people.age.max()} (paper: 32, 17, 22.4, 3.0, 18-30)")
print("runs", d.groupby(["sub", "run"]).ngroups, "| trials", len(d), "| trials per run", d.groupby(["sub", "run"]).size().value_counts().to_dict())
print(d[["onset", "duration", "noise", "rew", "cp", "mu", "X", "B", "delta", "update"]].describe().loc[["min", "50%", "mean", "max"]].round(2).to_string())
g = d.groupby(["sub", "run"])
print("first onset", g.onset.min().min(), "to", g.onset.min().max(), "s: the 3 s placing period comes before it, so onset is the bag drop; median trial spacing", round(g.onset.diff().median(), 3), "s (paper 4.6)")
e = d.X - d.mu
print("SD of outcome around state, pooled: low noise %.2f (10), high noise %.2f (25)" % (e[d.noise == 10].std(), e[d.noise == 25].std()))
sdr = g.apply(lambda x: pd.Series(dict(noise=x.noise.iloc[0], sd=(x.X - x.mu).std())))
print("per run, low", sdr[sdr.noise == 10].sd.min().round(1), "to", sdr[sdr.noise == 10].sd.max().round(1), "| high", sdr[sdr.noise == 25].sd.min().round(1), "to", sdr[sdr.noise == 25].sd.max().round(1), ": every noise label agrees with its data")
ch = g.mu.diff().fillna(0) != 0
print("state changes without isChangeTrial:", int((ch & (d.cp == 0)).sum()), "| isChangeTrial without a change of state:", int((~ch & (d.cp == 1)).sum()), "(the new state can equal the old)")
print("change points per trial %.3f (paper's H 0.1); fewest trials between change points:" % d.cp.mean(), int(d[d.cp == 1].groupby(["sub", "run"]).trial.diff().min()))
print("positive outcomes %.3f of trials; correlation of reward 
[... 369 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; tail -c +33600 o2.txt | head -c 29500
```

```
d      
   bbaa reproduced      
   bbab reproduced      
   bbba reproduced      
   bbbb reproduced      
reading aaaa
--> behavior-variants-equivalent: reproduced


#### CELL 35 markdown 
**Result: Reproduced.** With main effects added, with centred predictors, and in low-noise and high-noise runs alone, all four coefficients are positive with p < 0.05. The largest p at the base reading is 0.0061, for reward in high-noise runs. All 16 readings agree.

#### CELL 36 markdown 
### `figs1a-trialwise-learning-rate`

Estimated directly on single trials, the overall learning rate is 0.55, and it is greater after change points (0.94) than otherwise (0.51).

> The overall trial-wise learning rate (median of medians from individual participants) was 0.55 (IQR 0.43 to 0.76). Learning rate was greater after change points (median=0.94, IQR 0.88 to 0.95) than otherwise (median=0.51, IQR 0.40 to 0.73; median difference=0.34, IQR 0.15 to 0.46, signed-rank p <0.001)

(Figure S1A legend, paragraph 2)
[... 323 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; tail -c +63100 o2.txt | head -c 29500
```

```
rrelated`

The predicted BOLD time courses for CPP and RU are largely uncorrelated (median r 0.10).

> theoretical BOLD time courses for CPP and RU were largely uncorrelated (computing these terms from the normative model and then convolving with the HRF, median r =0.10, IQR 0.08 to 0.13)

(Results, Selective effects of learning-rate variables, paragraph 3)

#### CELL 62 code ['claim:cpp-ru-bold-predictors-uncorrelated']
rows = []
for o1, h, o9 in itertools.product("ab", M.HRF, "ab"):
    c = np.array([np.corrcoef(RG.F[s].reg(RG.F[s].x["cpp_" + o1], h, o9), RG.F[s].reg(RG.F[s].x["ru_" + o1], h, o9))[0, 1] for s in subs]); m = np.median(c)
    rows.append(dict(reading=f"{o1} {h} {o9}", r=M.iqr(c), outcome="reproduced" if abs(m - .1) <= .025 else "partially_reproduced" if abs(m) < .2 else "not_reproduced"))
t = pd.DataFrame(rows); CRT = t; print(t.to_string(index=False)); print("paper 0.10 [0.08, 0.13]"); verdict("cpp-ru-bold-predictors-uncorrelated", R.best_reading(t, "a BLOCK a")[0])
MB = ("a", "BLOCK", "a", "a")       # base reading for the maps
-->   reading                     r              outcome
a BLOCK a  0.107 [0.080, 0.134]           reproduced
a BLOCK b  0.106 [0.080, 0.134]           reproduced
  a GAM a 0.022 [-0.006, 0.044] partially_reproduced
  a GAM b 0.021 [-0.006, 0.044] partially_reproduced
[... 365 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; tail -c +92600 o2.txt | head -c 29500
```

**Agent calls Bash**

```bash
cd $TMPDIR; tail -c +122100 o2.txt | head -c 29500
```

```
OMMON, "all+")
t3 = [M.tmap(main[:, i0, j]) for j in range(3)]; low = np.min(t3, 0); print("without cluster correction: the voxel within 15 mm of each printed peak with the highest minimum t, and which corrected maps have a voxel there")
for n, p in R.COMMON.items():
    w = np.flatnonzero(R.sphere(G, p, 15)); k = w[low[w].argmax()]; print(f"  {n:11s} min t {low[k]:.2f} at {G.xyz[k].astype(int).tolist()}, {np.linalg.norm(G.xyz[k]-p):.0f} mm away; CPP, RU, reward t", [round(float(q[k]), 1) for q in t3], "| corrected", [bool((K0[c][w] > 0).any()) for c in ("cpp", "ru", "rew")])
print("cluster with the largest mass within 15 mm of each printed peak, before correction: voxels (corrected p)"); thr, tab = stats.t.isf(.001, 31), {}
for j, n in enumerate(("CPP", "RU", "reward")):
    Z = np.ascontiguousarray(main[:, i0, j], np.float32); null = M._max_mass(G.signs(R.seed("fig5a-three-way-conjunction")), Z, (Z.astype(float) ** 2).sum(0) + 1e-20, G.nbr, thr); lab, nl = G.label(t3[j] > thr); mass = np.bincount(lab, t3[j], nl + 1); mass[0] = 0; size = np.bincount(lab, minlength=nl + 1)
    at = {k: max(np.unique(lab[R.sphere(G, p, 15)]), key=lambda q: mass[q]) for k, p in R.COMMON.items()}; tab[n] = {k: f"{size[q]} ({(1 + (null >= mass[q]).sum()) / 5001:.4f})" if q else "none" for k, q in at.items()}
print(pd.DataFrame(tab).to_string())
--> readings (O1 HRF O6 O9) by what they find, n = number of the 36 readings
       outcome R parietal L parietal R insula DMFC L insula R lat. PFC PCC  n
not_reproduced        yes        yes        -    -        -          -   - 28
not_reproduced        yes        yes      yes    -        -          -   -  8
outcome counts: {'not_reproduced': 36} | by HRF: {'BLOCK': {'not_reproduced': 12}, 'GAM': {'not_reproduced': 12}, 'DG': {'not_reproduced': 12}}
base reading a BLOCK a a -> not_reproduced
best outcome: not_reproduced | adopted reading: a BLOCK a a
best outcome over the 3 readings with O1a, O6a and O9a, five seeds: ['not_reproduced', 'not_repr
[... 286 more lines not kept]
```

```
-0.005, 0.036] 0.0088  0.0079   0.0054 0.0622   -0.0034 0.1491     reproduced
     spheres   LSA, baseline removed only, amplitudes as measured 0.018 [-0.007, 0.035] 0.0118  0.0091   0.0056 0.0341   -0.0045 0.0984     reproduced
     spheres    LSS, CPP, RU, reward removed, amplitudes z-scored  0.039 [0.016, 0.056] 0.0026  0.0193   0.0098 0.0570   -0.0124 0.0294     reproduced
     spheres      LSS, baseline removed only, amplitudes z-scored  0.042 [0.015, 0.067] 0.0022  0.0208   0.0161 0.0118   -0.0099 0.0433     reproduced
     spheres    LSA, CPP, RU, reward removed, amplitudes z-scored 0.029 [-0.006, 0.066] 0.0148  0.0144   0.0093 0.1064   -0.0059 0.0945     reproduced
     spheres      LSA, baseline removed only, amplitudes z-scored 0.025 [-0.011, 0.069] 0.0165  0.0124   0.0095 0.0739   -0.0075 0.0837     reproduced
spheres 9 mm LSS, CPP, RU, reward removed, amplitudes as measured  0.014 [0.003, 0.025] 0.0047  0.0071   0.0041 0.0194   -0.0038 0.2539     reproduced
spheres 9 mm   LSS, baseline removed only, amplitudes as measured  0.015 [0.006, 0.025] 0.0026  0.0075   0.0068 0.0047   -0.0027 0.3694     reproduced
spheres 9 mm LSA, CPP, RU, reward removed, amplitudes as measured 0.010 [-0.003, 0.036] 0.0093  0.0048   0.0075 0.0650   -0.0014 0.1838     reproduced
spheres 9 mm   LSA, baseline removed only, amplitudes as measured 0.013 [-0.004, 0.032] 0.0073  0.0066   0.0082 0.0253   -0.0017 0.1240     reproduced
spheres 9 mm    LSS, CPP, RU, reward removed, amplitudes z-scored  0.044 [0.015, 0.068] 0.0011  0.0218   0.0119 0.0165   -0.0108 0.0739     reproduced
spheres 9 mm      LSS, baseline removed only, amplitudes z-scored  0.043 [0.014, 0.074] 0.0007  0.0215   0.0162 0.0041   -0.0072 0.0984     reproduced
spheres 9 mm    LSA, CPP, RU, reward removed, amplitudes z-scored 0.024 [-0.006, 0.072] 0.0205  0.0118   0.0098 0.1024   -0.0073 0.1438     reproduced
spheres 9 mm      LSA, baseline removed only, amplitudes z-scored 0.024 [-0.010, 0.070] 0.0228  0.0122   0.008
[... 249 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; tail -c +151600 o2.txt | head -c 29500
```

```
e F test gives r2 = 0.357, F = 1.90, p = 0.11, against 0.40, 2.31 and 0.060, and no single correlation is significant at 0.05/7 (smallest p 0.035). All seven correlations are positive. The size of the relation agrees with the paper, and its absence is fragile. In the 6 mm spheres p is above 0.05 in 72 of 288 readings, all with BLOCK. That is every BLOCK reading without invalid trials (smallest p 0.077) and half of those with them. GAM and the double gamma are always significant (p = 0.018 and 0.017 with the other details as adopted). In 9 mm spheres p is above 0.05 in 192 of 288 readings, and with the adopted details it is 0.34, 0.093 and 0.071 for the three HRFs. In the overlap variant it is below 0.05 in all.

#### CELL 125 markdown 
### `fig6a-residual-clusters-not-model-factors`

The two residual-related DMFC clusters show no significant effects of CPP, RU or reward, even when tested as regions of interest.

> These two residual-related clusters did not show significant effects of CPP, RU, or reward, even when tested as ROIs

(Results, Residual learning-rate modulation, paragraph 1)

#### CELL 126 code ['claim:fig6a-residual-clusters-not-model-factors']
full = G.clusters(np.where(kres > 0, kres, 0))[1]; lab = np.unique(full[(kres > 0) & A["DMFC"]]); CL6 = {"superior cluster": (full == lab[0])} if len(lab) else {}
CL6["not a cluster, 15 mm sphere at (6, 42, 9)"] = R.sphere(G, G.xyz[ki], 15); ts = RG.series(list(CL6.values())); ps = []
for rr in [ad6]:
    b = roi_betas(ts, rr)
    for j, n in enumerate(CL6):
        for i, v in enumerate(("CPP", "RU", "reward")):
            p = M.signed_rank(b[:, i, j]); ps.append((n, v, np.median(b[:, i, j]), M.tmap(b[:, i, j]), p, stats.ttest_1samp(b[:, i, j], 0).pvalue, min(1, 6 * p)))
t = pd.DataFrame(ps, columns=["region", "factor", "median", "t", "p signed-rank", "p t-test", "signed-rank x6"]); print(t.round(4).to_string(index=False)); print("residual map the same under the four other seeds:", [bool((residual(ad6, R.seed(c
[... 242 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; tail -c +181100 o2.txt | head -c 29500
```

```
0015, 0.0872, 0.0, 0.0036, 0.0739]

--> variant DG LSA | median z [0.311, 0.434, 0.515, 0.85, 0.676, 0.521, 0.305] | p [0.1386, 0.0454, 0.065, 0.0019, 0.0205, 0.0165, 0.0622]
--> common-rois-bold-model-fit: partially_reproduced


#### CELL 141 markdown 
**Result: Partially reproduced.** In the 6 mm spheres all seven medians are positive and four regions have p < 0.05 (left parietal, both insulae and right lateral PFC). Six medians are above 0.297 (0.33 less 10%); right parietal is at 0.015. The paper has six significant regions, all but right lateral PFC. Both estimators give a partial reproduction in the 6 mm spheres, in 9 mm spheres (five regions) and in the overlap variant (four). With LSS the other two HRFs give four significant regions each, and with LSA two and three.

#### CELL 142 markdown 
### `common-rois-bold-coefficients`

Learning is greater on trials with higher BOLD in the common regions; median coefficients are positive in all seven and significant in right and left parietal cortex and PCC only.

> Coefficients indicated greater learning on trials with higher BOLD activity (all median coefficients >0) but this trend only reached statistical significance in three ROIs (signed-rank p <0.05 in right and left parietal and PCC; 0.06< p <0.2 for all other ROIs)

(Results, Residual learning-rate modulation, paragraph 4)

#### CELL 143 code ['claim:common-rois-bold-coefficients']
rows = []
[... 259 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/mcguire-2014/requirements.in; grep -E "^(numpy|scipy|numba|llvmlite|antspyx|scikit-image)=" entries/mcguire-2014/requirements.lock.txt; P=$PWD/executed/mcguire-2014/.venv/bin/python; $P -c "
import numpy as np; np.show_config(); np.show_runtime()" | tail -60; sed -n 420,425p entries/mcguire-2014/prep.py
mkdir -p $TMPDIR/t; cat > $TMPDIR/t/one.py <<'E'
import sys,os,pickle,time
sys.path.insert(0,'entries/mcguire-2014')
import prep, numpy as np
f=prep.snapshot_files(); tm=prep.templates(f); m=prep.on_grid(tm["mask"],tm["affine"])>0
t=time.time(); r=prep.participant(sys.argv[1],f,tm,m); r['secs']=time.time()-t
pickle.dump(r,open(sys.argv[2],'wb'))
E
cd $TMPDIR/t
run(){ $P one.py bb914 $1.pkl >$1.log 2>&1; echo $1 $?; }
(run def1)& 
(NUMBA_CPU_NAME=haswell NUMBA_CPU_FEATURES= OPENBLAS_CORETYPE=Haswell NPY_ENABLE_CPU_FEATURES="AVX2 FMA3" run pin1)&
(NUMBA_CPU_NAME=haswell NUMBA_CPU_FEATURES= run nbonly)&
(OPENBLAS_CORETYPE=Haswell NPY_ENABLE_CPU_FEATURES="AVX2 FMA3" run nponly)&
wait; tail -3 *.log
```

**Agent calls Bash**

```bash
awk '/^outcomes/{p=1} p' attempts/mcguire-2014-01.yaml | head -c 29000
```

**Agent calls Bash**

```bash
awk '/^outcomes/{p=1} p' attempts/mcguire-2014-01.yaml | tail -c +29001 | head -c 29500
```

**Agent calls Bash**

```bash
awk '/^outcomes/{p=1} p' attempts/mcguire-2014-01.yaml | tail -c +58501; sed -n 410,450p tools/entry.py; python3 - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json'))
print(json.dumps(s['properties']['verifications'],indent=1)); print(json.dumps(s['properties']['outcomes']['items']['properties'].get('proposed'),indent=1))
E
```

```
Exit code 1
antspyx
matplotlib
nibabel
numba
numpy
pandas
scikit-image
scipy
antspyx==0.6.3 \
llvmlite==0.50.0 \
numba==0.68.1 \
numpy==2.3.5 \
scikit-image==0.26.0 \
scipy==1.15.3 \
    endian: little
    family: x86_64
    system: linux
Python Information:
  path: /tmp/build-env-w_be3r90/bin/python
[... 69 more lines not kept]
```

```
outcomes:
- claim: fig2c-cpp-learning
  outcome: reproduced
  notebook: reproduce_mcguire_2014.ipynb
  output: claim:fig2c-cpp-learning
  measured: 0.529
  notes: The median coefficient is 0.529 (paper 0.53), signed-rank p = 4.7e-10, positive in 32 of 32 participants.
    All 16 readings meet the criterion.
  deviations:
  - The edge term's equation is in an image that was not supplied (O2). Both readings are run, with the
    distance from the centre divided by 150.
- claim: fig2c-ru-learning
  outcome: reproduced
  notebook: reproduce_mcguire_2014.ipynb
  output: claim:fig2c-ru-learning
  measured: 0.31
  notes: The median coefficient is 0.310 (paper 0.32), p = 1.5e-06, positive in 29 of 32 participants.
    All 16 readings meet the criterion.
  deviations:
  - The edge term's equation is in an image that was not supplied (O2). Both readings are run, with the
[... 423 more lines not kept]
```

```
d physiological terms are z-scored before the products, as the
    Figure S5 legend says; the amplitudes of the common regions are in percent of the run mean. Amplitudes
    that are z-scored too are the variant.
  - Assumption (O5). The paper says only 'an HRF'. AFNI's BLOCK shape is adopted, because with it the
    predicted CPP and RU time courses correlate at a median of 0.107, next to the printed 0.10, and the
    paper used AFNI. GAM and the double gamma are run as well.
  - The criterion asks for a match under one reading, and the readings do not all give it, so the outcome
    rests on the reading adopted.
- claim: fig5b-individual-differences-normative
  outcome: not_reproduced
  notebook: reproduce_mcguire_2014.ipynb
  output: claim:fig5b-individual-differences-normative
  measured: 0.266
  assumed: true
  notes: In 6 mm spheres at the printed peaks, which stand in for the paper's seven clusters, the regions
    explain r2 = 0.266 of the variance (F = 1.24, p = 0.32), against 0.44 (F = 2.74, p < 0.030) in the
    paper. Over 144 readings r2 is 0.207 to 0.352 there, 0.201 to 0.308 in 9 mm spheres and 0.278 to 0.371
    in the overlap variant, and p is never below 0.094. This is a result about these regions. The clusters
    of the paper, which the conjunction does not give here, were not tested. Question for the authors,
    how the values of a region were combined and which HRF was used.
[... 375 more lines not kept]
```

```
<persisted-output>
Output too large (31KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b39cc73f-a323-416b-8101-c974dfa5f0e9/tool-results/b9nihpqtk.txt

Preview (first 2KB):
 the start of the trial 3 s before it, as the first onsets (from 3.21
    s) and the response in visual cortex show. The duration is 1.6 s in every row and trial_type holds
    one value, so neither marks the events of a trial.
  notebook: reproduce_mcguire_2014.ipynb
  output: finding-home-position
- kind: methods_unavailable
  statement: The paper does not say which HRF was used in the GLM ('an HRF', and 'a canonical HRF' in
    the Figure S2 legend). The outcomes of several claims, such as fig3-cpp-bold, fig5c-individual-differences-reward
    and figs5-ppi-matched, differ between AFNI's BLOCK, AFNI's GAM and the double gamma. Which one was
    it, and with which parameters?
- kind: methods_unavailable
  statement: It is not clear how the residual update entered the GLM. The Methods say the residual of
    the behavioural regression, the Results describe a learning rate higher or lower than predicted. Effects
    in DMFC appear only when the residual is multiplied by the sign of the prediction error. Was this
    done, or was the residual divided by the error, or used as it stands?
- kind: methods_unavailable
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b39cc73f-a323-416b-8101-c974dfa5f0e9/tool-results/b9nihpqtk.txt; sed -n 30,420p $F | cut -c1-400; date -u
```

```
- kind: methods_unavailable
  statement: The Figure S1B legend names three terms of interest but not the other terms of the model.
    The printed values come out when the fixed rate, RU and reward terms are kept, and not when only the
    intercept and edge term are. Were they kept?
- kind: methods_unavailable
  statement: The paper does not say how the values in a region of interest were combined over voxels,
    which test was used for the regions of Figure 6A and 6B, or how the inferior and superior DMFC peaks
    were told apart when one participant was left out. The text of the accepted manuscript also gives
    no coordinates for the two DMFC clusters.
verifications:
- date: '2027-01-01'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: Round 1. The executed notebook with the conclusion cells and the summary removed, the helper
    modules and the claims file. The verifier did not re-run the notebook. It tested helper functions
    on synthetic data, and checked the blocked claims against the archive's file list. It found no leakage
    and no misreading in the claims file. Cell numbers in the reasons are those of the notebook it was
    given. Its report is transcripts/mcguire-2014/verifier-1-report.md.
  results:
  - claim: fig2c-cpp-learning
[... 372 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t/cmp.py <<'E'
import pickle,sys,numpy as np
L=lambda n: pickle.load(open(n+'.pkl','rb'))
ref=L(sys.argv[1]); print(sys.argv[1], ref['secs'])
for n in sys.argv[2:]:
    r=L(n); a=np.concatenate(ref['Y']).astype(float); b=np.concatenate(r['Y']).astype(float); g=ref['good']&r['good']
    print(n,round(r['secs']),'same Y',np.array_equal(a,b),'max',np.abs(a-b).max(),'rms/sd',np.sqrt(((a-b)[:,g]**2).mean())/a[:,g].std(),'motion',np.abs(ref['motion']-r['motion']).max(),ref['log']['bbr_move'],r['log']['bbr_move'])
E
cd $TMPDIR/t; $OLDPWD/executed/mcguire-2014/.venv/bin/python cmp.py def1 nponly nbonly pin1; cat pin1.log | head -5
```

```
def1 199.3632514476776
nponly 203 same Y False max 0.0078125 rms/sd 2.4408190834179782e-05 motion 1.4210854715202004e-14 [0.7, 0.12, 0.01, -0.3, -0.13, 0.4] [0.7, 0.12, 0.01, -0.3, -0.13, 0.4]
nbonly 197 same Y True max 0.0 rms/sd 0.0 motion 0.0 [0.7, 0.12, 0.01, -0.3, -0.13, 0.4] [0.7, 0.12, 0.01, -0.3, -0.13, 0.4]
pin1 204 same Y False max 0.0078125 rms/sd 2.4408190834179782e-05 motion 1.4210854715202004e-14 [0.7, 0.12, 0.01, -0.3, -0.13, 0.4] [0.7, 0.12, 0.01, -0.3, -0.13, 0.4]
Warning: NIftI spatial units are 'unknown'. Assuming mm for spatial dimensions.
Warning: NIftI time units are 'unknown'. Assuming seconds for time dimension.
Warning: NIftI spatial units are 'unknown'. Assuming mm for spatial dimensions.
Warning: NIftI time units are 'unknown'. Assuming seconds for time dimension.
Warning: NIftI spatial units are 'unknown'. Assuming mm for spatial dimensions.
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/t; P=executed/mcguire-2014/.venv/bin/python
cat > al.py <<'E'
import sys,pickle,os
sys.path.insert(0,'entries/mcguire-2014')
import prep, numpy as np
if __name__=="__main__":
    import multiprocessing as mp
    f=prep.snapshot_files(); tm=prep.templates(f); m=prep.on_grid(tm["mask"],tm["affine"])>0
    out={}
    with mp.get_context("spawn").Pool(2,initializer=prep.quiet) as p:
        S=["id926","tq315","kd918","fd967","cs928","tt415"]
        for s,r in zip(S,p.map(prep.one,[(s,f,tm,m,True) for s in S],1)): out[s]=dict(Mb=r["Mb"],t1b=r["t1b"],log=r["log"],und=r["und"])
    pickle.dump(out,open(sys.argv[1],'wb'))
E
export E="SSSE3 SSE41 POPCNT SSE42 AVX F16C FMA3 AVX2"
(time $P al.py d.pk >d.log 2>&1) & (OPENBLAS_CORETYPE=Haswell NPY_ENABLE_CPU_FEATURES="$E" $P al.py p.pk >p.log 2>&1)& wait
$P - <<'E'
import pickle,numpy as np
a,b=(pickle.load(open(x,'rb')) for x in('d.pk','p.pk'))
for s in a:
    c=np.array([0,-20,20,1.]); d=np.linalg.inv(a[s]["Mb"])@c-np.linalg.inv(b[s]["Mb"])@c
    print(s,"BBR shift mm %.5f"%np.linalg.norm(d[:3]),"t1b max",np.abs(a[s]["t1b"]-b[s]["t1b"]).max(),"und",np.abs(a[s]["und"]-b[s]["und"]).max(),a[s]["log"]["bbr"],b[s]["log"]["bbr"],a[s]["log"]["bbr_move"],b[s]["log"]["bbr_move"])
E
date -u
```

**Agent calls Bash**

```bash
python3 - <<'E'
import nbformat
nb=nbformat.read('entries/mcguire-2014/reproduce_mcguire_2014.ipynb',4)
for i in (2,3,4): print(i,nb.cells[i].source[:1500]); print('---')
print(len(nb.cells), [i for i,c in enumerate(nb.cells) if 'numpy' in c.source][:4])
ex=nbformat.read('executed/mcguire-2014/reproduce_mcguire_2014.ipynb',4)
print(all(a.source==b.source for a,b in zip(nb.cells,ex.cells)))
E
git diff HEAD --stat; cat questions/mcguire-2014.yaml 2>/dev/null; grep -ln "^  findings:" attempts/*.yaml | head -3; python3 - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json'))
print(json.dumps(s['properties']['verifications'],indent=1)[:5000])
E
```

```
real	6m3.620s
user	11m27.954s
sys	0m10.554s
id926 BBR shift mm 0.02670 t1b max 0.0 und 3.576775384317443e-05 [0.925, 0.462] [0.925, 0.462] [0.6, 0.33, 0.15, -0.04, -0.78, -4.46] [0.58, 0.34, 0.16, -0.03, -0.78, -4.44]
tq315 BBR shift mm 0.02237 t1b max 0.0 und 183.46354419085662 [0.487, 0.36] [0.487, 0.36] [1.36, 0.96, 0.17, -0.41, -0.53, 2.16] [1.35, 0.98, 0.17, -0.41, -0.52, 2.15]
kd918 BBR shift mm 0.00685 t1b max 0.0 und 2.7537012698530816e-05 [0.646, 0.332] [0.646, 0.332] [2.22, -1.16, -2.01, 1.51, -1.48, -1.33] [2.22, -1.17, -2.01, 1.51, -1.47, -1.32]
fd967 BBR shift mm 0.00000 t1b max 0.0 und 2.6108345153375012e-05 [0.508, 0.387] [0.508, 0.387] [1.55, -0.07, -1.29, 0.14, -1.08, -0.33] [1.55, -0.07, -1.29, 0.14, -1.08, -0.33]
cs928 BBR shift mm 0.00000 t1b max 0.0 und 2.2048710064836996e-05 [0.399, 0.303] [0.399, 0.303] [1.87, 0.62, -0.42, 0.38, -0.77, 0.83] [1.87, 0.62, -0.42, 0.38, -0.77, 0.83]
tt415 BBR shift mm 0.00000 t1b max 0.0 und 1.682910631473078e-05 [0.306, 0.267] [0.306, 0.267] [-0.56, 0.07, -0.69, 0.45, -0.21, 1.32] [-0.56, 0.07, -0.69, 0.45, -0.21, 1.32]
Fri Jan  1 07:52:17 UTC 2027
Shell cwd was reset to
```

```
2 ## Setup and data check
---
3 import re, sys, time, itertools, warnings
import multiprocessing as mp
import numpy as np, pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
import prep, model as M, regions as R
warnings.filterwarnings("ignore")
np.set_printoptions(precision=3, suppress=True, linewidth=170)
pd.set_option("display.width", 220); pd.set_option("display.max_columns", 30); pd.set_option("display.max_rows", 200)
T0 = time.time()
OUT = {}                                            # outcome of each tested claim, from the code
def verdict(claim, outcome):
    OUT[claim] = outcome; print(f"--> {claim}: {outcome}")
---
4 people = pd.read_csv(__import__("io").BytesIO(prep.fetch(files["participants.tsv"]["urls"][0])), sep="\t")
d = M.add_model(M.load_events(files)); subs = sorted(d["sub"].unique())
print(f"ds003772 {prep.VERSION}: {len(files)} files, {sum(f['size'] for f in files.values())/1e9:.2f} GB; files read have the ids in the listing, for example")
for n in ("participants.tsv", f"sub-{subs[0]}/func/sub-{subs[0]}_task-changepoint_run-1_events.tsv", f"sub-{subs[0]}/func/sub-{subs[0]}_task-changepoint_run-1_bold.nii.gz"):
[... 124 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t/edit.py <<'E'
import nbformat
p='entries/mcguire-2014/prep.py'; s=open(p).read()
old='''    os.environ.setdefault(_v, "1")
'''
new='''    os.environ.setdefault(_v, "1")
# One instruction set on every processor. NumPy, OpenBLAS and Numba otherwise choose theirs from the processor, sums then
# round differently, and the boundary-based registration ends up to 0.03 mm elsewhere, which moves p values that lie at a
# threshold. AVX2 is used because the processors in common use have it. Set before NumPy is imported; workers inherit it.
# A standard choice for a detail the paper does not give, not a reading of it.
for _v, _x in (("NPY_ENABLE_CPU_FEATURES", "SSSE3 SSE41 POPCNT SSE42 AVX F16C FMA3 AVX2"), ("OPENBLAS_CORETYPE", "Haswell"),
               ("NUMBA_CPU_NAME", "haswell"), ("NUMBA_CPU_FEATURES", "")):
    os.environ.setdefault(_v, _x)
'''
assert s.count(old)==1; s=s.replace(old,new)
old='''def fetch(url, tries=6'''
new='''def arithmetic():
    """The instruction sets in use: NumPy's highest, the kernels of the two OpenBLAS libraries, and Numba's target."""
    import ctypes, glob, scipy
    from numpy._core._multiarray_umath import __cpu_features__ as have
    out = {"NumPy": "AVX512" if have["AVX512F"] else "AVX2" if have["AVX2"] else "older", "Numba": nb.config.CPU_NAME}
    for m, f in ((np, "scipy_openblas_get_corename64_"), (scipy, "scipy_openblas_get_corename")):
        c = getattr(ctypes.CDLL(glob.glob(os.path.dirname(m.__file__) + ".libs/libscipy_openblas*")[0]), f); c.restype = ctypes.c_char_p
        out["OpenBLAS of " + m.__name__] = c().decode()
    return out


def fetch(url, tries=6'''
assert s.count(old)==1; s=s.replace(old,new); open(p,'w').write(s)

f='entries/mcguire-2014/reproduce_mcguire_2014.ipynb'; nb=nbformat.read(f,4); C=nb.cells
def sub(i,a,b):
    assert C[i].source.count(a)==1,(i,a,C[i].source.count(a)); C[i].source=C[i].source.replace(a,b)
sub(3,'T0 = time.time()','T0 = time.time(); print("instruction sets in use:", prep.arithmetic())')
C[7].source+='''
by = d.assign(dev=d.X - d.mu).groupby(["sub", "run"]).agg(noise=("noise", "first"), sd=("dev", "std"))
print("the same in all %d runs: labelled low (10) %.1f to %.1f, labelled high (25) %.1f to %.1f" % (len(by), *by.sd[by.noise == 10].agg(["min", "max"]), *by.sd[by.noise == 25].agg(["min", "max"])))'''
C[6].source+='''
on = d.groupby(["sub", "run"]).onset.min(); print("first onset of a run %.2f to %.2f s, so the 3 s placing period fits before it; the shared-clock cell shows the response in visual cortex to follow the onset" % (on.min(), on.max()))'''
assert 'calcarine' in C[58].source; C[58].metadata['tags']=C[58].metadata.get('tags',[])+['shared-clock']
nbformat.write(nb,f)
E
python3 $TMPDIR/t/edit.py; git diff --stat; git diff entries/mcguire-2014/*.ipynb | head -60
cd entries/mcguire-2014; time ../../executed/mcguire-2014/.venv/bin/python -c "
import prep; print(prep.arithmetic())"; rm -rf __pycache__; cd ../..; python3 tools/entry.py check entries/mcguire-2014 | tail -5; date -u
```

```
entries/mcguire-2014/prep.py                      | 18 +++++++++
 entries/mcguire-2014/reproduce_mcguire_2014.ipynb | 45 +++++++++++++----------
 2 files changed, 44 insertions(+), 19 deletions(-)
diff --git a/entries/mcguire-2014/reproduce_mcguire_2014.ipynb b/entries/mcguire-2014/reproduce_mcguire_2014.ipynb
index 99e82a19..4a57b228 100644
--- a/entries/mcguire-2014/reproduce_mcguire_2014.ipynb
+++ b/entries/mcguire-2014/reproduce_mcguire_2014.ipynb
@@ -98,7 +98,7 @@
     "warnings.filterwarnings(\"ignore\")\n",
     "np.set_printoptions(precision=3, suppress=True, linewidth=170)\n",
     "pd.set_option(\"display.width\", 220); pd.set_option(\"display.max_columns\", 30); pd.set_option(\"display.max_rows\", 200)\n",
-    "T0 = time.time()\n",
+    "T0 = time.time(); print(\"instruction sets in use:\", prep.arithmetic())\n",
     "OUT = {}                                            # outcome of each tested claim, from the code\n",
     "def verdict(claim, outcome):\n",
     "    OUT[claim] = outcome; print(f\"--> {claim}: {outcome}\")"
@@ -166,7 +166,8 @@
     "flag = 100 * err.err / d.groupby(\"sub\").size()\n",
     "print(\"participants without an invalid trial, placement rule only:\", int((err.invalid == 0).sum()), \"(paper 18, with the home-position rule)\")\n",
     "print(\"percentage of invalid trials, flagged and next: max %.2f; flagged only: max %.2f (paper 10.2)\" % (pct.max(), flag.max()))\n",
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t/edit2.py <<'E'
import nbformat
f='entries/mcguire-2014/reproduce_mcguire_2014.ipynb'; nb=nbformat.read(f,4); C=nb.cells
def sub(i,a,b):
    assert C[i].source.count(a)==1,(i,a,C[i].source.count(a)); C[i].source=C[i].source.replace(a,b)
sub(94,'print(pd.DataFrame(tab).T.to_string())' if 'tab).T' in C[94].source else 'print(pd.DataFrame(tab).to_string())','print(pd.DataFrame(tab).to_string()); print("cluster-defining t %.2f; regions whose highest minimum t reaches it: %s" % (thr, [n for n, p in R.COMMON.items() if low[R.sphere(G, p, 15)].max() > thr]))')
sub(140,'for j in range(7)])\nverdict','for j in range(7)], "| below 0.05:", [R.NAMES[j] for j in range(7) if M.signed_rank(z[:, j]) < .05])\nverdict')
nbformat.write(nb,f)
E
python3 $TMPDIR/t/edit2.py
cat > $TMPDIR/t/quick.py <<'E'
import nbformat,sys,os,matplotlib; matplotlib.use('Agg')
os.chdir('entries/mcguire-2014'); sys.path.insert(0,'.'); sys.dont_write_bytecode=True
nb=nbformat.read('reproduce_mcguire_2014.ipynb',4) if 0 else __import__('json').load(open('reproduce_mcguire_2014.ipynb'))
g={'__name__':'x'}
for i in (1,3,4,6,7):
    print('##',i); exec(''.join(nb['cells'][i]['source']),g)
for c in nb['cells']:
    if c['cell_type']=='code': compile(''.join(c['source']),'c','exec')
E
sed -i 's/import nbformat,sys,os/import sys,os/' $TMPDIR/t/quick.py
executed/mcguire-2014/.venv/bin/python $TMPDIR/t/quick.py | grep -v "^sub-" | tail -45
```

```
## 1
483 files read, with the id of each
participants.tsv  02f80e26aa98c88a9641f6f60fd94520d3802695
task-changepoint_bold.json  1603ddb277094a91d8af0e8a6556a1e263e7c27a
task-changepoint_events.json  47e387927c921934acac297d184f379c919f34a6
## 3
instruction sets in use: {'NumPy': 'AVX512', 'Numba': 'haswell', 'OpenBLAS of numpy': 'SkylakeX', 'OpenBLAS of scipy': 'Haswell'}
## 4
ds003772 1.0.1: 491 files, 6.88 GB; files read have the ids in the listing, for example
   participants.tsv 02f80e26aa98c88a9641f6f60fd94520d3802695
   sub-bb914/func/sub-bb914_task-changepoint_run-1_events.tsv ab9deaecd25e6d98b40236d8a24eb498dd674b54
   sub-bb914/func/sub-bb914_task-changepoint_run-1_bold.nii.gz MD5E-s49346670--ff74e0e8a6ffd8c08ec13a15a6fb8b86.nii.gz
participants 32, female 17, age mean 22.4 SD 3.0 range 18-30 (paper: 32, 17, 22.4, 3.0, 18-30)
runs 128 | trials 15358 | trials per run {120: 126, 119: 2}
       onset  duration  noise  rew   cp      mu       X       B   delta  update
min     3.21       1.6  10.00  0.0  0.0    0.00    0.00    0.00 -281.97 -274.34
50%   275.70       1.6  25.00  0.0  0.0  148.00  147.00  148.82   -0.92    0.00
mean  277.17       1.6  17.62  0.5  0.1  148.51  148.42  149.68   -1.26   -0.15
max   560.27       1.6  25.00  1.0  1.0  300.00  300.00  300.00  278.58  288.16
first onset 3.2101 to 4.2449 s: the 3 s placing period comes before it, so onset is the bag drop; median trial spacing 4.615 s (paper 4.6)
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import nbformat
f='entries/mcguire-2014/reproduce_mcguire_2014.ipynb'; nb=nbformat.read(f,4); c=nb.cells[3]
a='print("instruction sets in use:", prep.arithmetic())'; assert a in c.source
c.source=c.source.replace(a,a+'; assert prep.arithmetic()["NumPy"] == "AVX2", "prep must be imported before NumPy"')
nbformat.write(nb,f)
E
date -u; python tools/entry.py all entries/mcguire-2014 2>&1 | tail -15; date -u
```

```
Fri Jan  1 07:53:24 UTC 2027
Installed kernelspec registry-mcguire-2014 in executed/mcguire-2014/.venv/share/jupyter/kernels/registry-mcguire-2014
0 error(s)
pass  reproduce_mcguire_2014.ipynb  (2240 s)
Fri Jan  1 08:31:08 UTC 2027
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t/dump.py <<'E'
import nbformat,sys,re
nb=nbformat.read(sys.argv[1],4); o=[]
for i,c in enumerate(nb.cells):
    if i==1: continue
    o.append(f"\n#### CELL {i} {c.cell_type}")
    if c.cell_type=='markdown' and len(sys.argv)>3: o.append(c.source)
    for x in c.get('outputs',[]):
        t=x.get('text') or x.get('data',{}).get('text/plain',''); o.append(t)
open(sys.argv[2],'w').write("\n".join(o))
E
cd $TMPDIR; cp $OLDPWD/executed/mcguire-2014/reproduce_mcguire_2014.ipynb run1.ipynb; python3 t/dump.py run1.ipynb new.txt
python3 - <<'E'
import re,os
t=open('old.txt').read(); parts=re.split(r'\n#### CELL (\d+) (\w+).*\n',t); o=[]
# outputs only from old dump: after first '--> '
for i,k,b in zip(parts[1::3],parts[2::3],parts[3::3]):
    if i=='1': continue
    o.append(f"\n#### CELL {i} {k}"); 
    if k=='code':
        j=b.find('\n--> '); 
        if j>=0: o.append(re.sub(r'\n--> (?!\w[\w-]*: (repro|part|not_))','\n',b[j:]).strip())
open('oldo.txt','w').write("\n".join(o))
E
grep -v '^$' oldo.txt >a; grep -v '^$' new.txt>b; diff a b | grep -E "^[<>]" | cut -c1-260 | grep -v "^. bd\|t_" | head -c 28000; grep "instruction sets in\|total run" new.txt
```

```
> instruction sets in use: {'NumPy': 'AVX2', 'Numba': 'haswell', 'OpenBLAS of numpy': 'Haswell', 'OpenBLAS of scipy': 'Haswell'}
> first onset of a run 3.21 to 4.24 s, so the 3 s placing period fits before it; the shared-clock cell shows the response in visual cortex to follow the onset
> the same in all 128 runs: labelled low (10) 8.6 to 11.3, labelled high (25) 19.5 to 27.1
< reading      all   change    other     diff            p  trials    outcome
>                             reading      all   change    other     diff            p  trials    outcome
< reading                     rho            p  negative  trials    outcome
>                                                          reading                     rho            p  negative  trials    outcome
< participants preprocessed: 32 in 19.3 min
> participants preprocessed: 32 in 27.7 min
< cc528           0.820        0.436      0.416              0.446       0.6             0.42      1.93  0.0186  0.8877       0.8780           0.8307         1.147    0.973   0.9967
> cc528           0.820        0.436      0.416              0.446       0.6             0.42      1.93  0.0186  0.8877       0.8780           0.8307         1.160    0.973   0.9967
< fd967           0.827        0.557      0.415              0.446       1.5             0.20      1.03  0.0202  0.8358       0.8128           0.7381         1.090    0.974   0.9957
> fd967           0.827        0.557      0.415              0.447       1.5             0.20      1.03  0.0202  0.8358       0.8128           0.7381         1.090    0.974   0.9957
< hu2138          0.813        0.355      0.342              0.364       0.9             0.32      0.84  0.0168  0.7972       0.7952           0.7580         0.869    0.973   0.9993
> hu2138          0.813        0.355      0.342              0.363       0.9             0.32      0.84  0.0168  0.7972       0.7952           0.7580         0.869    0.973   0.9993
< lh2143          0.827        0.369      0.355 
[... 224 more lines not kept]
```

**Agent**

The pinned run gives the numbers in the existing text (0.0099, 4.07, 3.80), so the earlier text came from an AVX2 machine. Next, the outcomes near a threshold.

**Agent calls Bash**

```bash
cd $TMPDIR; python3 - <<'E'
import re
t=open('new.txt').read(); P=dict(re.findall(r'#### CELL (\d+) \w+\n(.*?)(?=\n\n#### CELL|\Z)',t,re.S))
for i in '111 114 117 120 123 126 129 132 134 137 140 143'.split():
    x=P[i]
    if i in('111',): x='\n'.join(l for l in x.split('\n') if 'overlap' not in l)
    print('##',i); print(x)
print(P['149'][-200:])
print('146 counts'); 
E
```

```
Exit code 1
## 111
     regions                                              reading  parietal  cerebellum   Lcb   Rcb  p_parietal  p_cerebellum  p_Lcb  p_Rcb  p_aPFC_vs_parietal
     spheres LSS, CPP, RU, reward removed, amplitudes as measured     0.012       0.019 0.017 0.016       0.262         0.077  0.065  0.029               0.184
     spheres   LSS, baseline removed only, amplitudes as measured     0.014       0.012 0.014 0.016       0.071         0.074  0.062  0.045               0.160
     spheres LSA, CPP, RU, reward removed, amplitudes as measured     0.005       0.020 0.011 0.024       0.524         0.057  0.115  0.011               0.050
     spheres   LSA, baseline removed only, amplitudes as measured     0.009       0.023 0.016 0.023       0.524         0.036  0.077  0.018               0.084
     spheres    LSS, CPP, RU, reward removed, amplitudes z-scored     0.019       0.032 0.033 0.039       0.270         0.074  0.062  0.031               0.039
     spheres      LSS, baseline removed only, amplitudes z-scored     0.019       0.018 0.035 0.027       0.134         0.060  0.065  0.045               0.065
     spheres    LSA, CPP, RU, reward removed, amplitudes z-scored     0.001       0.032 0.030 0.037       0.500         0.068  0.091  0.023               0.054
     spheres      LSA, baseline removed only, amplitudes z-scored     0.005       0.032 0.027 0.034       0.561         0.062  0.074  0.031               0.119
spheres 9 mm LSS, CPP, RU, reward removed, amplitudes as measured     0.003       0.014 0.012 0.013       0.278         0.106  0.095  0.052               0.172
spheres 9 mm   LSS, baseline removed only, amplitudes as measured     0.010       0.010 0.012 0.007       0.084         0.071  0.054  0.077               0.129
spheres 9 mm LSA, CPP, RU, reward removed, amplitudes as measured     0.001       0.013 0.011 0.015       0.665         0.106  0.160  0.024               0.045
spheres 9 mm   LSA, baseline removed only, amplitudes as meas
[... 69 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; python3 - <<'E'
import re
t=open('new.txt').read(); P=dict(re.findall(r'#### CELL (\d+) \w+\n(.*?)(?=\n\n#### CELL|\Z)',t,re.S))
import collections
print(collections.Counter((l.split()[0]+(' 9' if '9 mm' in l else ''),l.split()[-1]) for l in P['146'].split('\n') if 'reproduced' in l and l.strip().startswith(('sph','over'))))
print([l for l in P['146'].split('\n') if 'BLOCK a i signed' in l])
for i in '67 70 73 76 79 82 85 88 91 97 100'.split(): print('##',i); print('\n'.join(l for l in P[i].split('\n') if re.search('outcome counts|five|two-sided|n$|  \d+$|partially_rep|reproduced ',l))[:1500])
print(P['103'][:400]); print(P['103'][-2600:]); print(P['108'][-900:]); print(P['132'])
E
```

```
Exit code 1
<stdin>:6: SyntaxWarning: invalid escape sequence '\d'
Counter({('spheres', 'partially_reproduced'): 24, ('overlap', 'partially_reproduced'): 22, ('spheres 9', 'partially_reproduced'): 18, ('spheres 9', 'not_reproduced'): 6, ('overlap', 'reproduced'): 2})
['     spheres  BLOCK a i signed-rank        14        4        3                       DMFC (rate); R lat. PFC (error); PCC (error) partially_reproduced', 'spheres 9 mm  BLOCK a i signed-rank        14        4        3                       DMFC (rate); R lat. PFC (error); PCC (error) partially_reproduced', '     overlap  BLOCK a i signed-rank        14        5        3                                           DMFC (rate); PCC (error) partially_reproduced']
## 67
Traceback (most recent call last):
  File "<stdin>", line 6, in <module>
KeyError: '67'
```

**Agent calls Bash**

```bash
cd $TMPDIR/t; P=executed/mcguire-2014/.venv/bin/python
sed -n 440,460p $OLDPWD/tools/entry.py
cat > fm.py <<'E'
import sys,os,pickle
if sys.argv[1]=="native":
    import numpy
    os.environ["OPENBLAS_CORETYPE"]="SkylakeX"
sys.path.insert(0,'entries/mcguire-2014'); sys.dont_write_bytecode=True
import prep, numpy as np
from concurrent.futures import ThreadPoolExecutor
f=prep.snapshot_files(); subs=sorted({k.split('/')[0][4:] for k in f if k.startswith('sub-')}); K=("phase1","phase2","magnitude1")
with ThreadPoolExecutor(8) as p: V=dict(zip([(s,k) for s in subs for k in K],p.map(lambda a:np.asarray(prep.nifti(prep.fetch(f[f"sub-{a[0]}/fmap/sub-{a[0]}_{a[1]}.nii.gz"]["urls"][0])).dataobj,np.float32).squeeze(),[(s,k) for s in subs for k in K])))
out={}
for s in subs:
    a=[V[s,k] for k in K]; sh,hz,m=prep.fieldmap_shift(*a); out[s]=(sh,m)
    sh2,_,m2=prep.fieldmap_shift(a[0].astype(float),a[1].astype(float),a[2]); out[s]+=(sh2,)
pickle.dump((prep.arithmetic(),out),open(sys.argv[2],'wb'))
E
$P fm.py native fn.pk & $P fm.py pinned fp.pk & wait
$P - <<'E'
import pickle,numpy as np
(x,a),(y,b)=(pickle.load(open(q,'rb')) for q in('fn.pk','fp.pk')); print(x,y)
for s in a:
    d=np.abs(a[s][0]-b[s][0]); e=np.abs(a[s][2]-b[s][0]); g=np.abs(a[s][2]-b[s][2])
    if max(d.max(),e.max(),g.max())>.01: print(s,"native-avx2: max %.2f vox, n>0.1: %d"%(d.max(),(d>.1).sum()),"at",np.unravel_index(d.argmax(),d.shape),"| native64 vs avx2-32: n",(e>.1).sum(),"| 64 vs 64 across sets n",(g>.1).sum(), "sd",a[s][0][a[s][1]].std().round(3),b[s][0][b[s][1]].std().round(3),a[s][2][a[s][1]].std().round(3))
E
date -u
```

```
"list them under `inputs`")
            if outcome.get("blocked_by") == "dataset_missing" and not attempt.get("missing_datasets"):
                report.error(where, f"claim {outcome.get('claim')!r} is blocked for a missing dataset; list the "
                                    "dataset under `missing_datasets`, with why it could not be used")
            verified = agreed.get(outcome.get("claim"))
            if verified and outcome.get("outcome") != verified:
                report.error(where, f"claim {outcome.get('claim')!r} is {outcome.get('outcome')!r}, but the last "
                                    f"verification agreed with {verified!r}; record the change under `proposed`, "
                                    "and verify it in another round")
            # Only the latest attempt is held to the claims file as it is now: a later reading of the paper may
            # drop or rename a claim that an earlier attempt tested (tingley-2018, 2026-11-16).
            if outcome.get("claim") not in known and path == mine[-1]:
                report.error(path.relative_to(ROOT), f"claim {outcome.get('claim')!r} is not in the claims file")
            notebook = outcome.get("notebook")
            # A claim that was tested names the notebook that tested it. One whose outcome changed from blocked
            # in a late revision can be left without (andrews-2024, 2026-11-13): the site then lists it with the
            # claims no notebook tests.
            if outcome.get("outcome") != "blocked" and not notebook:
                report.error(path.relative_to(ROOT), f"claim {outcome.get('claim')!r} is {outcome.get('outcome')!r} "
                             "and names no notebook; give the notebook that tests it (`notebook`) and its cell (`output`)")
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 85,238p entries/mcguire-2014/regions.py; grep -n "def roi_glm" -A22 entries/mcguire-2014/model.py
```

```
"SFS": p["R SFG"] and _inside(k, A["SFS L"], 1), "insulae": f["R insula"] and f["L insula"],
         "-vmPFC": m["vmPFC"], "-MTL": m["L MTL"] and m["R MTL"]}
    n = sum(r.values()); return ("reproduced" if n == 8 else "partially_reproduced" if r["parietal"] and n > 4 else "not_reproduced"), r


def judge_fig3_rew(G, A, K):
    k = K["rew"]; f = found(G, k, COMMON, 1); v = {s: G.near(k, REW_POS[s + " ventral striatum"], 1, side=s)[0] > 0 for s in "LR"}
    r = {"VS": v["L"] and v["R"], "DMFC": f["DMFC"], "insulae": f["R insula"] and f["L insula"], "parietal": f["R parietal"] and f["L parietal"]}
    n = sum(r.values()); return ("reproduced" if n == 4 else "partially_reproduced" if r["VS"] and n > 1 else "not_reproduced"), r


def conj(G, K, name):
    s = {"cpp": [(1, "cpp"), (1, "cpp-ru"), (1, "cpp-rew")], "ru": [(1, "ru"), (-1, "cpp-ru"), (1, "ru-rew")],
         "rew": [(1, "rew"), (-1, "cpp-rew"), (-1, "ru-rew")], "all": [(1, "cpp"), (1, "ru"), (1, "rew")]}[name[:-1]]
    return G.conjunction([g * K[m] for g, m in s], 1 if name[-1] == "+" else -1)


def judge_cpp_pos(G, A, K):
    r = found(G, conj(G, K, "cpp+"), CPP_POS, 1); c = r["L calcarine"] or r["R calcarine"]
    return ("reproduced" if c and r["PCC"] else "partially_reproduced" if c else "not_reproduced"), r
[... 157 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t/edit3.py <<'E'
import nbformat
p='entries/mcguire-2014/prep.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r('''# round differently, and the boundary-based registration ends up to 0.03 mm elsewhere, which moves p values that lie at a
# threshold. AVX2 is used because the processors in common use have it. Set before NumPy is imported; workers inherit it.
''','''# round differently. Rounding decides near ties in the unwrapping of the fieldmap phase, so small patches at the edge of the
# brain move by a whole wrap in a few participants, and p values that lie at a threshold move with them (the notebook shows
# it, `variant-unwrap`). AVX2 is used because the processors in common use have it. Set before NumPy is imported; workers
# inherit it.
''')
r('def participant(sub, files, tmpl, mask, align_only=False):','def participant(sub, files, tmpl, mask, align_only=False, phase=np.float32):')
r('''the motion parameters, and checks."""
    import ants''','''the motion parameters, and checks. `phase` is the precision in which the fieldmap's phase difference is taken; 64 bit is
    a variant that shows what rounding does to the unwrapping."""
    import ants''')
r('fieldmap_shift(fm["phase1"], fm["phase2"], fm["magnitude1"])','fieldmap_shift(fm["phase1"].astype(phase), fm["phase2"].astype(phase), fm["magnitude1"])')
open(p,'w').write(s)
f='entries/mcguire-2014/reproduce_mcguire_2014.ipynb'; nb=nbformat.read(f,4); C=nb.cells
md1=nbformat.v4.new_markdown_cell('''Rounding in the fieldmap. The phase of the fieldmap is unwrapped along a path that ranks neighbours by reliability. At the edge of the brain the ranks can be nearly tied, and then rounding decides to which side a patch is unwrapped. The next cell takes the phase difference in 32 bit, as above, and in 64 bit, and counts the voxels whose shift changes. It then preprocesses again, in 64 bit, the four participants in whom most voxels change, and keeps their time courses in the common regions for `fig6b-residual-in-common-rois`, which lies at a threshold.''')
c1=nbformat.v4.new_code_cell('''rows = []
for s in subs:
    p1, p2, mg = (np.asarray(prep.nifti(prep.fetch(files[f"sub-{s}/fmap/sub-{s}_{k}.nii.gz"]["urls"][0])).dataobj, np.float32).squeeze() for k in ("phase1", "phase2", "magnitude1"))
    a32, a64 = (prep.fieldmap_shift(p1.astype(t), p2.astype(t), mg)[0] for t in (np.float32, np.float64)); q = np.abs(a32 - a64); rows.append(dict(participant=s, voxels_moved=int((q > .1).sum()), largest_change=round(float(q.max()), 2)))
t = pd.DataFrame(rows).sort_values("voxels_moved", ascending=False, kind="stable"); print("voxels whose shift changes by more than 0.1 voxel between 32 and 64 bit, and the largest change (voxels), of", a32.size, "in the image\\n" + t[t.voxels_moved > 0].to_string(index=False)); print("participants with none:", int((t.voxels_moved == 0).sum()))
ALT = {}
with mp.get_context("spawn").Pool(2, initializer=prep.quiet, maxtasksperchild=1) as pool:
    for r in pool.imap_unordered(prep.one, [(s, files, tm, mask0, False, np.float64) for s in t.participant[:4]]):
        ALT[r["sub"]] = np.column_stack([np.concatenate([y[:, good][:, R.sphere(G, p, 6)].astype(np.float32).mean(1) for y in r["Y"]]) for p in R.COMMON.values()]).astype(float)
for s, a in ALT.items():
    o = np.column_stack([Y[s][:, R.sphere(G, p, 6)].astype(np.float32).mean(1) for p in R.COMMON.values()]); print(s, "RMS difference of the region time courses as a share of their SD:", dict(zip(R.COMMON, (np.sqrt(((a - o) ** 2).mean(0)) / o.std(0)).round(4).tolist())))''')
c1.metadata['tags']=['variant-unwrap']
md2=nbformat.v4.new_markdown_cell('TBD')
c2=nbformat.v4.new_code_cell('''def residual_beta(s, y):
    f = RG.F[s]; x = f.x; a, hh, o6, z, o2, o4 = ad6; e = M.residual_reading(FITS[a + o2 + "a" + o4][1][RG.index[s]].to_numpy(), x.delta, o6)
    return M.roi_glm(f, y, [x.X, x["cpp_" + a], x["ru_" + a], x.rew, e], hh, z)[4]
b0 = BET["spheres", ad6][:, 3]; rows = []
for who in [[]] + [[s] for s in ALT] + [list(ALT)]:
    b = b0.copy()
    for s in who: b[subs.index(s)] = residual_beta(s, ALT[s])
    p6 = stats.ttest_1samp(b, 0).pvalue; s6 = [R.NAMES[j] for j in range(7) if p6[j] < .05 / 7]; rows.append({"64 bit in": ", ".join(who) if len(who) < 2 else "all four", "t-test p, L parietal": p6[1], "signed-rank p": M.signed_rank(b[:, 1]), "PCC, t-test p": p6[6], "survive, t-test": "; ".join(s6), "fig6b meets": bool((np.median(b, 0) > 0).sum() >= 5 and s6 == ["L parietal"])})
print(pd.DataFrame(rows).round(5).to_string(index=False)); print("threshold %.5f" % (.05 / 7))''')
c2.metadata['tags']=['variant-unwrap-fig6b']
i=next(i for i,c in enumerate(C) if 'variant-shift' in c.metadata.get('tags',[]))
C[i+1:i+1]=[md2,c2]
i=next(i for i,c in enumerate(C) if c.source.startswith('L = pd.DataFrame({s: dict(t1_template_r'))
C[i+1:i+1]=[md1,c1]
nbformat.write(nb,f)
E
python3 $TMPDIR/t/edit3.py
cat > $TMPDIR/t/dev.py <<'E'
import sys,os,json
os.chdir('entries/mcguire-2014'); sys.path.insert(0,'.'); sys.dont_write_bytecode=True; os.environ['PYTHONDONTWRITEBYTECODE']='1'; os.environ['MPLBACKEND']='Agg'
if __name__=="__main__":
    nb=json.load(open('reproduce_mcguire_2014.ipynb')); g=globals()
    S=[''.join(c['source']) for c in nb['cells'] if c['cell_type']=='code']
    def get(k): return next(s for s in S if k in s)
    def run(s): exec(compile(s,'c','exec'),g)
    run(get('files = prep.snapshot')); run(get('T0 = time.time()')); run(get('d = M.add_model'))
    subs=["bb914","cc528"]; d=d[d["sub"].isin(subs)].reset_index(drop=True)
    for k in ("FITS = {o:","FITV =","mask0 = prep.on_grid"): run(get(k))
    run(get('L = pd.DataFrame({s: dict(t1')); run(get('ALT = {}'))
    RG=R.Regions(d,Y,motion,G); RB=ad6=("a","BLOCK","a","a","a","a")
    TS={("spheres","BLOCK"):RG.series([R.sphere(G,p,6) for p in R.COMMON.values()])}
    src=get('def roi_betas'); i=src.index('def roi_betas'); j=src.index('def regress'); run(src[i:j]); BET={("spheres",ad6):roi_betas(TS["spheres","BLOCK"],ad6)}
    run(get('def residual_beta')); print(np.abs(np.array([residual_beta(s,TS["spheres","BLOCK"][s]) for s in subs])-BET["spheres",ad6][:,3]).max(),"should be 0"); print(b0[:,1],b[:,1])
    import resource; print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
E
time executed/mcguire-2014/.venv/bin/python $TMPDIR/t/dev.py 2>&1 | grep -v "^sub-" | tail -45; date -u
```

```
483 files read, with the id of each
participants.tsv  02f80e26aa98c88a9641f6f60fd94520d3802695
task-changepoint_bold.json  1603ddb277094a91d8af0e8a6556a1e263e7c27a
task-changepoint_events.json  47e387927c921934acac297d184f379c919f34a6
instruction sets in use: {'NumPy': 'AVX2', 'Numba': 'haswell', 'OpenBLAS of numpy': 'Haswell', 'OpenBLAS of scipy': 'Haswell'}
ds003772 1.0.1: 491 files, 6.88 GB; files read have the ids in the listing, for example
   participants.tsv 02f80e26aa98c88a9641f6f60fd94520d3802695
   sub-bb914/func/sub-bb914_task-changepoint_run-1_events.tsv ab9deaecd25e6d98b40236d8a24eb498dd674b54
   sub-bb914/func/sub-bb914_task-changepoint_run-1_bold.nii.gz MD5E-s49346670--ff74e0e8a6ffd8c08ec13a15a6fb8b86.nii.gz
participants 32, female 17, age mean 22.4 SD 3.0 range 18-30 (paper: 32, 17, 22.4, 3.0, 18-30)
runs 128 | trials 15358 | trials per run {120: 126, 119: 2}
       onset  duration  noise  rew   cp      mu       X       B   delta  update
min     3.21       1.6  10.00  0.0  0.0    0.00    0.00    0.00 -281.97 -274.34
50%   275.70       1.6  25.00  0.0  0.0  148.00  147.00  148.82   -0.92    0.00
mean  277.17       1.6  17.62  0.5  0.1  148.51  148.42  149.68   -1.26   -0.15
max   560.27       1.6  25.00  1.0  1.0  300.00  300.00  300.00  278.58  288.16
first onset 3.2101 to 4.2449 s: the 3 s placing period comes before it, so onset is the bag drop; median trial spacing 4.615 s (paper 4.6)
SD of outcome around state, pooled: low noise 9.78 (10), high noise 23.89 (25)
per run, low 8.6 to 11.3 | high 19.5 to 27.1 : every noise label agrees with its data
state changes without isChangeTrial: 0 | isChangeTrial without a change of state: 3 (the new state can equal the old)
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/g=globals()/GLOB=globals()/; s/,g)$/,GLOB)/' $TMPDIR/t/dev.py
time executed/mcguire-2014/.venv/bin/python $TMPDIR/t/dev.py 2>&1 | grep -v "^sub-" | tail -45 | cut -c1-400; date -u
```

```
signed-rank p, two-sided
reading  p_intercept  p_fixed   p_cpp    p_ru  p_reward  p_edge
   aaaa      1.0e+00  1.0e+00 5.0e-01 5.0e-01   5.0e-01 5.0e-01
   aaab      1.0e+00  1.0e+00 5.0e-01 5.0e-01   5.0e-01 5.0e-01
   aaba      1.0e+00  1.0e+00 5.0e-01 5.0e-01   5.0e-01 5.0e-01
   aabb      1.0e+00  1.0e+00 5.0e-01 5.0e-01   5.0e-01 5.0e-01
   abaa      1.0e+00  1.0e+00 5.0e-01 5.0e-01   5.0e-01 5.0e-01
   abab      1.0e+00  1.0e+00 5.0e-01 5.0e-01   5.0e-01 5.0e-01
   abba      1.0e+00  1.0e+00 5.0e-01 5.0e-01   5.0e-01 5.0e-01
   abbb      1.0e+00  1.0e+00 5.0e-01 5.0e-01   5.0e-01 5.0e-01
   baaa      1.0e+00  1.0e+00 5.0e-01 5.0e-01   5.0e-01 5.0e-01
   baab      1.0e+00  1.0e+00 5.0e-01 5.0e-01   5.0e-01 5.0e-01
   baba      1.0e+00  1.0e+00 5.0e-01 5.0e-01   5.0e-01 5.0e-01
   babb      1.0e+00  1.0e+00 5.0e-01 5.0e-01   5.0e-01 5.0e-01
   bbaa      1.0e+00  1.0e+00 5.0e-01 5.0e-01   5.0e-01 5.0e-01
   bbab      1.0e+00  1.0e+00 5.0e-01 5.0e-01   5.0e-01 5.0e-01
   bbba      1.0e+00  1.0e+00 5.0e-01 5.0e-01   5.0e-01 5.0e-01
   bbbb      1.0e+00  1.0e+00 5.0e-01 5.0e-01   5.0e-01 5.0e-01
trials used, O4a 949 | O4b 952 of 960
Traceback (most recent call last):
[... 30 more lines not kept]
```

**Agent**

The plotting lines assume 32 participants, so I'll drop them in this development copy only.

**Agent calls Bash**

```bash
sed -i "s/^    def run(s): .*/    def run(s):\n        s='\\\\n'.join(l for l in s.split('\\\\n') if not l.startswith(('fig, ax','for i, k in enumerate([\"fixed\"','ax.','print(\"plotted')))\n        exec(compile(s,'c','exec'),GLOB)/" $TMPDIR/t/dev.py; sed -n 5,13p $TMPDIR/t/dev.py
time executed/mcguire-2014/.venv/bin/python $TMPDIR/t/dev.py 2>&1 | grep -v "^sub-" | tail -32 | cut -c1-400; date -u
```

```
S=[''.join(c['source']) for c in nb['cells'] if c['cell_type']=='code']
    def get(k): return next(s for s in S if k in s)
    def run(s):
        s='\n'.join(l for l in s.split('\n') if not l.startswith(('fig, ax','for i, k in enumerate(["fixed"','ax.','print("plotted')))
        exec(compile(s,'c','exec'),GLOB)
    run(get('files = prep.snapshot')); run(get('T0 = time.time()')); run(get('d = M.add_model'))
    subs=["bb914","cc528"]; d=d[d["sub"].isin(subs)].reset_index(drop=True)
    for k in ("FITS = {o:","FITV =","mask0 = prep.on_grid"): run(get(k))
    run(get('L = pd.DataFrame({s: dict(t1')); run(get('ALT = {}'))
   bbbb      1.0e+00  1.0e+00 5.0e-01 5.0e-01   5.0e-01 5.0e-01
trials used, O4a 949 | O4b 952 of 960
rule reading  rows  fixed   cpp    ru  reward p_fixed   p_cpp    p_ru p_reward  r2_fit  r2_cpp_ru
   a    aaaa   949  0.162 0.664 0.529   0.086 1.0e+00 5.0e-01 5.0e-01  5.0e-01   0.944        1.0
   a    abaa   949  0.154 0.666 0.527   0.086 1.0e+00 5.0e-01 5.0e-01  5.0e-01   0.944        1.0
   a    baaa   949  0.152 0.675 0.565   0.090 1.0e+00 5.0e-01 5.0e-01  5.0e-01   0.944        1.0
   a    bbaa   949  0.144 0.677 0.564   0.090 1.0e+00 5.0e-01 5.0e-01  5.0e-01   0.943        1.0
   p    aaap   950  0.158 0.667 0.538   0.086 1.0e+00 5.0e-01 5.0e-01  5.0e-01   0.942        1.0
   p    abap   950  0.151 0.669 0.535   0.086 1.0e+00 5.0e-01 5.0e-01  5.0e-01   0.942        1.0
   p    baap   950  0.148 0.678 0.573   0.091 1.0e+00 5.0e-01 5.0e-01  5.0e-01   0.942        1.0
   p    bbap   950  0.140 0.680 0.572   0.091 1.0e+00 5.0e-01 5.0e-01  5.0e-01   0.942        1.0
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/    for k in ("FITS = {o:"/    tm=prep.templates(files)\n&/; s/subs=\["bb914","cc528"\]/subs=["bb914","cc528"]; globals().update(subs=subs)/; s/^import sys,os,json/import sys,os,json,time/' $TMPDIR/t/dev.py
time executed/mcguire-2014/.venv/bin/python $TMPDIR/t/dev.py 2>&1 | grep -v "^sub-" | tail -24 | cut -c1-500; date -u
```

```
b    bbab   952  0.144 0.677 0.563   0.090 1.0e+00 5.0e-01 5.0e-01  5.0e-01   0.942        1.0
erroneous placements: 1 | rows whose update is made by one: 1 | median |update| there 36, in all other rows 6.3
rule p keeps 1 of those rows; rules a and n keep none
brain mask on the 3 mm grid: 67676 voxels
participants preprocessed: 2 in 2.2 min
       t1_template_r  bbr_scanner  bbr_final  bbr_opposite_sign  moved_mm  largest_step_mm  range_mm  spikes  fmap_r  fmap_r_none  fmap_r_opposite  shift_sd_vox  point_r  in_mask
bb914          0.816        0.390      0.381              0.414       0.4             0.27      1.14  0.0200  0.8534       0.8475           0.8160         1.125    0.971   0.9970
cc528          0.820        0.436      0.416              0.446       0.6             0.42      1.93  0.0186  0.8877       0.8780           0.8307         1.160    0.973   0.9967
fieldmap: the sign used gives the lower boundary cost in 2 of 2 participants
fmap_r: correlation of the mean EPI, undistorted with the sign used, with the undistorted magnitude image; fmap_r_none: without correction; fmap_r_opposite: with the other sign. Before the two images are aligned.
fmap_r above fmap_r_none in 2 and above fmap_r_opposite in 2 of 2 participants; medians [0.871, 0.863, 0.823]
shift_sd_vox: SD of the voxel shift in the brain, median 1.14; point_r: structural image sampled at the grid's points against the template, 0.971 to 0.973
group mask, voxels with data in every participant: 67279 of 67676
Traceback (most recent call last):
  File "/tmp/claude-1001/t/dev.py", line 14, in <module>
    run(get('L = pd.DataFrame({s: dict(t1')); run(get('ALT = {}'))
    ~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/t/dev.py", line 9, in run
    exec(compile(s,'c','exec'),GLOB)
    ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/t/dev.py'; s=open(p).read()
s=s.replace("        s='\\n'.join(","        if 'FITS = {o:' in s: s='\\n'.join(")
open(p,'w').write(s)
E
time executed/mcguire-2014/.venv/bin/python $TMPDIR/t/dev.py 2>&1 | grep -v "^sub-" | tail -19 | cut -c1-500; date -u
```

```
fmap_r above fmap_r_none in 2 and above fmap_r_opposite in 2 of 2 participants; medians [0.871, 0.863, 0.823]
shift_sd_vox: SD of the voxel shift in the brain, median 1.14; point_r: structural image sampled at the grid's points against the template, 0.971 to 0.973
group mask, voxels with data in every participant: 67279 of 67676
voxels whose shift changes by more than 0.1 voxel between 32 and 64 bit, and the largest change (voxels), of 180224 in the image
participant  voxels_moved  largest_change
      bb914           267            5.22
      cc528           219            4.41
participants with none: 0
cc528 RMS difference of the region time courses as a share of their SD: {'R parietal': 0.0018, 'L parietal': 0.0039, 'R insula': 0.0011, 'DMFC': 0.0009, 'L insula': 0.0012, 'R lat. PFC': 0.0011, 'PCC': 0.0021}
bb914 RMS difference of the region time courses as a share of their SD: {'R parietal': 0.0, 'L parietal': 0.0, 'R insula': 0.0, 'DMFC': 0.0, 'L insula': 0.0, 'R lat. PFC': 0.0, 'PCC': 0.0}
64 bit in  t-test p, L parietal  signed-rank p  PCC, t-test p survive, t-test  fig6b meets
                        0.36052            0.5        0.50059                        False
    cc528               0.36044            0.5        0.50059                        False
    bb914               0.36049            0.5        0.50059                        False
 all four               0.36041            0.5        0.50059                        False
threshold 0.00714
0.0 should be 0
[-0.001 -0.006] [-0.001 -0.006]
0.935248

[... 5 more lines not kept]
```

**Agent**

The new cells work. Before the full run I'll check every number in the existing conclusions against the pinned run's output.

**Agent calls Bash**

```bash
cat > $TMPDIR/t/nums.py <<'E'
import nbformat,re,sys
nb=nbformat.read(sys.argv[1],4); C=nb.cells
def out(c): return "\n".join((x.get('text') or x.get('data',{}).get('text/plain','')) for x in c.get('outputs',[]))
O=[out(c) for c in C]; N=lambda s:[float(v) for v in re.findall(r'(?<![\w.])-?\d+\.?\d*(?:e-?\d+)?',s)]
ALL={i:N(o) for i,o in enumerate(O)}
for i,c in enumerate(C):
    if c.cell_type!='markdown' or i<11: continue
    if c.source.startswith(('### ','## Im')) : continue
    near=[v for j in range(max(0,i-2),min(len(C),i+2)) for v in ALL[j]]; every=[v for j,k in ALL.items() if j!=1 for v in k]
    miss=[]
    for m in re.finditer(r'(?<![\w.,(/])-?\d+\.\d+(?:e-?\d+)?',c.source):
        t=m.group(); v=float(t); dp=len(t.split('e')[0].split('.')[1]); tol=.501*10**-dp*(10**int(t.split('e')[1]) if 'e' in t else 1)
        ok=lambda L: any(abs(abs(x)-abs(v))<=tol for x in L)
        if not ok(near): miss.append(t+('' if ok(every) else '!!')+' <'+c.source[max(0,m.start()-45):m.end()+12].replace('\n',' ')+'>')
    if miss: print('CELL',i,c.source[:0]); [print('   ',x) for x in miss]
E
python3 $TMPDIR/t/nums.py $TMPDIR/run1.ipynb
```

```
CELL 26 
    0.0024 < invalid trials themselves are dropped, p is 0.0024 to 0.0057, >
    0.0057 <rials themselves are dropped, p is 0.0024 to 0.0057, and when e>
    0.0018 <o 0.0057, and when every trial is kept it is 0.0018 to 0.005. E>
CELL 35 
    0.05 < all four coefficients are positive with p < 0.05. The larges>
CELL 38 
    0.55 <erence of 0.398 (p = 9.3e-10). The paper has 0.55, 0.94, 0.51>
    0.94 < of 0.398 (p = 9.3e-10). The paper has 0.55, 0.94, 0.51 and 0>
    0.51 <398 (p = 9.3e-10). The paper has 0.55, 0.94, 0.51 and 0.34. A>
    0.34 <9.3e-10). The paper has 0.55, 0.94, 0.51 and 0.34. All four r>
CELL 44 
    0.001 <, 0.11 and -0.20 in the paper, each with p < 0.001. This holds>
CELL 47 
    0.64 <ively with r2 = 0.653 (p = 2.3e-08), against 0.64 in the pape>
    0.697 <arrower rules for leaving them out (0.637 to 0.697). The 8 rea>
CELL 53 
    0.975 <the rate doubled gives 0.974, just under the 0.975 that the cr>
CELL 68 
    0.057 <ft insula has 57 voxels and a corrected p of 0.057 (printed un>
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; python3 - <<'E'
import nbformat
nb=nbformat.read('run1.ipynb',4); C=nb.cells
def out(i): return "\n".join((x.get('text') or x.get('data',{}).get('text/plain','')) for x in C[i].get('outputs',[]))
import re
for i in (117,120,126,134,137): print('##',i); print(out(i)[:3800])
x=out(123).split('\n'); print('\n'.join(x[:19])); print('\n'.join(l for l in x if l.startswith(('BLOCK','DG','GAM','  ','sph','r2','adop','over')) and 'HRF' not in l)[-1500:])
E
```

```
## 117
spheres | r2 0.207 to 0.352 | F 0.9 to 1.86 | p 0.122 to 0.525 over 144 readings
spheres 9 mm | r2 0.201 to 0.308 | F 0.86 to 1.52 | p 0.207 to 0.549 over 144 readings
overlap | r2 0.278 to 0.371 | F 1.32 to 2.02 | p 0.094 to 0.284 over 144 readings
     regions    r2     F     p
     spheres 0.266 1.242 0.320
spheres 9 mm 0.255 1.173 0.354
     overlap 0.319 1.610 0.181
paper: r2 = 0.44, F = 2.74, p < 0.030
adopted reading a BLOCK a a a a
--> fig5b-individual-differences-normative: not_reproduced

## 120
     regions  R parietal  L parietal  R insula  DMFC  L insula  R lat. PFC    PCC  p_DMFC  positive
     spheres       0.056       0.209     0.344 0.220     0.195       0.017 -0.126   0.227         6
spheres 9 mm       0.067       0.239     0.309 0.251     0.186       0.044 -0.150   0.166         6
     overlap       0.072       0.239     0.387 0.272     0.365       0.171 -0.135   0.132         6
spheres | DMFC r 0.213 to 0.284 smallest p 0.115 | positive regions 5 to 6 | any region at 0.05/7: False
spheres 9 mm | DMFC r 0.247 to 0.298 smallest p 0.098 | positive regions 6 to 6 | any region at 0.05/7: False
overlap | DMFC r 0.272 to 0.369 smallest p 0.038 | positive regions 6 to 6 | any region at 0.05/7: True
[... 104 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; python3 - <<'E'
import nbformat
nb=nbformat.read('run1.ipynb',4); C=nb.cells
def out(i): return "\n".join((x.get('text') or x.get('data',{}).get('text/plain','')) for x in C[i].get('outputs',[]))
print(out(114)[2200:]); print(out(140)); print(out(143)); print(out(103)[:420]); print(out(103)[-2700:]); print(out(108)[-1100:]); print(out(100)); print(out(149)[-160:])
for i in (67,70,73,76,79,82,85,88,91,97): print('##',i,'\n'.join(l for l in out(i).split('\n') if 'counts' in l or 'base' in l or 'seeds' in l or 'adopted' in l or l.startswith(('reprod','partial','not_','  ')) and l.rstrip()[-1:].isdigit())[:1100])
E
```

```
6 0.5119    0.0111      0.0309 0.8900      3                              not_reproduced
spheres 9 mm   LSA, baseline removed only, amplitudes as measured      0.0454      0.0358    0.1024 0.4319    0.0266      0.0280 0.8609      4                        partially_reproduced
spheres 9 mm    LSS, CPP, RU, reward removed, amplitudes z-scored      0.0001      0.0433    0.1491 0.0065    0.0184      0.0358 0.2240      5       R parietal; DMFC partially_reproduced
spheres 9 mm      LSS, baseline removed only, amplitudes z-scored      0.0002      0.0148    0.1491 0.0065    0.0194      0.0595 0.1240      4       R parietal; DMFC partially_reproduced
spheres 9 mm    LSA, CPP, RU, reward removed, amplitudes z-scored      0.0908      0.1491    0.0595 0.5733    0.0165      0.0739 0.9046      1                              not_reproduced
spheres 9 mm      LSA, baseline removed only, amplitudes z-scored      0.0803      0.0678    0.2032 0.5483    0.0454      0.0454 0.9339      2                              not_reproduced
     overlap LSS, CPP, RU, reward removed, amplitudes as measured      0.0000      0.0140    0.1386 0.0908    0.0837      0.0118 0.0872      3             R parietal       not_reproduced
     overlap   LSS, baseline removed only, amplitudes as measured      0.0000      0.0118    0.1438 0.0770    0.0708      0.0105 0.0650      3             R parietal       not_reproduced
     overlap LSA, CPP, RU, reward removed, amplitudes as measured      0.0325      0.0570    0.1600 0.9192    0.2951      0.0294 0.8034      2                              not_reproduced
     overlap   LSA, baseline removed only, amplitudes as measured      0.0216      0.0309    0.3309 0.8177    0.3127      0.0228 0.8754      3                              not_reproduced
     overlap    LSS, CPP, RU, reward removed, amplitudes z-scored      0.0000      0.0148    0.1024 0.0803    0.0433      0.0099 0.0708      4             R parietal           reproduced
     overlap      LSS, baseline removed o
[... 208 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t/edit4.py <<'E'
import nbformat
f='entries/mcguire-2014/reproduce_mcguire_2014.ipynb'; nb=nbformat.read(f,4); C=nb.cells
def sub(key,a,b):
    i=[i for i,c in enumerate(C) if key in c.source]; assert len(i)==1,(key,i); c=C[i[0]]
    assert c.source.count(a)==1,(key,a,c.source.count(a)); c.source=c.source.replace(a,b)
sub('GAM gives every map claim its stated outcome','So no one HRF gives every printed result, and the two claims named here rest on different HRFs.','So no one HRF gives every printed result. GAM gives `fig3-cpp-bold` and `fig4b-ru-selective-positive` their stated outcomes together. The readings adopted for the two differ, GAM for the first and BLOCK for the second.')
sub('## Summary\n','The three-way overlap in DMFC, insula, lateral PFC and PCC is present without cluster correction but does not survive it here.','Near every printed peak of the three-way overlap all three effects are positive. In DMFC and both insulae they also reach the cluster-defining threshold (t = 3.37) in one voxel, and in right lateral PFC and PCC they do not (lowest t 3.10 and 3.13). Of the seven regions only the two parietal ones survive cluster correction at the base reading.')
sub('print(pd.Series(OUT, name="outcome")','print("total run time','RECORD = {"fig6b-residual-in-common-rois": "partially_reproduced"}      # the outcome two verification rounds gave; the change is proposed, see the section of the claim\nprint("outcomes of record that differ from the code\'s:", {c: {"code": OUT[c], "record": o} for c, o in RECORD.items() if OUT[c] != o}, "| outcomes of record:", pd.Series({**OUT, **RECORD}).value_counts().to_dict())\nprint("total run time')
nbformat.write(nb,f)
E
python3 $TMPDIR/t/edit4.py && date -u && python tools/entry.py all entries/mcguire-2014 2>&1 | tail -8; date -u
cp executed/mcguire-2014/reproduce_mcguire_2014.ipynb $TMPDIR/run2.ipynb
python3 - <<'E'
import nbformat,os
nb=nbformat.read(os.environ['TMPDIR']+'/run2.ipynb',4)
for c in nb.cells:
    if set(c.metadata.get('tags',[]))&{'variant-unwrap','variant-unwrap-fig6b','variant-shift'} or 'RECORD =' in c.source:
        for x in c.outputs: print((x.get('text') or str(x))[-3000:])
E
```

```
Fri Jan  1 08:41:04 UTC 2027
Installed kernelspec registry-mcguire-2014 in executed/mcguire-2014/.venv/share/jupyter/kernels/registry-mcguire-2014
0 error(s)
pass  reproduce_mcguire_2014.ipynb  (2512 s)
Fri Jan  1 09:23:17 UTC 2027
voxels whose shift changes by more than 0.1 voxel between 32 and 64 bit, and the largest change (voxels), of 180224 in the image
participant  voxels_moved  largest_change
      bb914           267            5.22
      bd484           231           10.11
     ll2026           220            3.02
      cc528           219            4.41
      pv536           196            3.12
      tm943           153            3.69
     nb2042           101            0.78
      bn968            79            3.42
      kt925            76            0.83
       ug71            66            0.78
     lh2143            58            3.54
      cs928            56            0.78
      tt415            54            0.64
[... 78 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/t; P=executed/mcguire-2014/.venv/bin/python
cat > ns.py <<'E'
import sys,os,pickle
if sys.argv[1]=="native": import numpy; os.environ["OPENBLAS_CORETYPE"]="SkylakeX"
sys.path.insert(0,'entries/mcguire-2014'); sys.dont_write_bytecode=True
import prep, numpy as np
f=prep.snapshot_files(); tm=prep.templates(f); get=lambda r,s: prep.nifti(prep.fetch(f[f"sub-{s}/func/sub-{s}_task-changepoint_run-{r}_bold.nii.gz"]["urls"][0]))
out={}
for s in sys.argv[3:]:
  for r in range(1,5):
    im=get(r,s); data=prep.slice_time(np.asarray(im.dataobj,np.float32),np.array(tm["slice_times"])); H=prep.NVOL//2
    if r==1: ref,ra=data[...,H].copy(),im.affine; al=prep.Aligner(ref)
    M=np.linalg.inv(im.affine)@ra; res={}
    for seq in (range(H,prep.NVOL),range(H-1,-1,-1)):
        cur=res.get(H,M)
        for v in seq: cur=al.fit(data[...,v],cur,30 if v==H else 12); res[v]=cur
    out[s,r]=(np.array([prep.params(res[v],(np.array(ref.shape)-1)/2) for v in range(prep.NVOL)]),data.mean(),float(data.std()))
pickle.dump(out,open(sys.argv[2],'wb'))
E
$P ns.py native a1 ns968 & $P ns.py pinned b1 ns968 & $P ns.py native a2 lh2143 & $P ns.py pinned b2 lh2143 & wait
$P - <<'E'
import pickle,numpy as np
for i in "12":
    a,b=(pickle.load(open(x+i,'rb')) for x in 'ab')
    for k in a: d=np.abs(a[k][0]-b[k][0]); print(k,"max rot %.2e rad, max trans %.5f vox"%(d[:,:3].max(),d[:,3:].max()),"volumes >1e-4:",int((d.max(1)>1e-4).sum()),"at",d.max(1).argmax(), a[k][1]-b[k][1])
E
date -u
```

```
('ns968', 1) max rot 2.40e-16 rad, max trans 0.00000 vox volumes >1e-4: 0 at 27 0.0
('ns968', 2) max rot 3.07e-16 rad, max trans 0.00000 vox volumes >1e-4: 0 at 15 0.0
('ns968', 3) max rot 4.94e-16 rad, max trans 0.00000 vox volumes >1e-4: 0 at 10 0.0
('ns968', 4) max rot 4.39e-16 rad, max trans 0.00000 vox volumes >1e-4: 0 at 83 0.0
('lh2143', 1) max rot 1.38e-16 rad, max trans 0.00000 vox volumes >1e-4: 0 at 2 0.0
('lh2143', 2) max rot 1.31e-16 rad, max trans 0.00000 vox volumes >1e-4: 0 at 42 0.0
('lh2143', 3) max rot 1.32e-16 rad, max trans 0.00000 vox volumes >1e-4: 0 at 1 0.0
('lh2143', 4) max rot 1.96e-16 rad, max trans 0.00000 vox volumes >1e-4: 0 at 37 0.0
Fri Jan  1 09:24:21 UTC 2027
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/t; P=executed/mcguire-2014/.venv/bin/python
cat > full.py <<'E'
import sys,os,pickle
if sys.argv[1]=="native": import numpy; os.environ["OPENBLAS_CORETYPE"]="SkylakeX"
sys.path.insert(0,'entries/mcguire-2014'); sys.dont_write_bytecode=True
import prep, numpy as np
s=sys.argv[2]; f=prep.snapshot_files(); tm=prep.templates(f); m=prep.on_grid(tm["mask"],tm["affine"])>0
ijk=np.array(np.nonzero(m)); xyz=(prep.GRID_AFFINE[:3,:3]@ijk+prep.GRID_AFFINE[:3,3:]).T
r=prep.participant(s,f,tm,m); w=(np.linalg.norm(xyz-np.array([-30,-93,15]),axis=1)<=6)&r["good"]
Y=np.concatenate(r["Y"]); pickle.dump(dict(roi=Y[:,w].astype(np.float32),xyz=xyz[w],sd=Y.astype(np.float32).std(0),log=r["log"],Y0=Y[:200].astype(np.float32),good=r["good"],allxyz=xyz),open(f"{sys.argv[1]}_{s}.pk",'wb'))
E
cat > fcmp.py <<'E'
import pickle,sys,numpy as np
for s in sys.argv[1:]:
    a,b=(pickle.load(open(f"{x}_{s}.pk",'rb')) for x in("native","pinned")); 
    A,B=a["roi"].mean(1),b["roi"].mean(1); d=np.sqrt(((a["Y0"]-b["Y0"])**2).mean(0))/b["sd"]; d[~(a["good"]&b["good"])]=0
    print(s,"ROI rms/sd %.4f"%(np.sqrt(((A-B)**2).mean())/B.std()) if a["roi"].shape==b["roi"].shape else (s,a["roi"].shape,b["roi"].shape),"| brain voxels >5%% changed: %d, >50%%: %d"%((d>.05).sum(),(d>.5).sum()),"worst at",b["allxyz"][d.argmax()],"good",a["good"].sum(),b["good"].sum())
    print("   ",{k:(a["log"][k],b["log"][k]) for k in a["log"] if k[:2]!="t_" and a["log"][k]!=b["log"][k]})
E
for s in ns968 tq315; do for k in native pinned; do $P full.py $k $s >/dev/null 2>$k$s.err & done; done; wait; $P fcmp.py ns968 tq315; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/t; P=executed/mcguire-2014/.venv/bin/python
for s in tc923 lh2143; do for k in native pinned; do $P full.py $k $s >/dev/null 2>$k$s.err & done; done; wait; $P fcmp.py tc923 lh2143; date -u
```

```
ns968 ROI rms/sd 0.0020 | brain voxels >5% changed: 0, >50%: 0 worst at [ 39. -78. -21.] good 67334 67337
    {'fmap_corr': ({-1: 0.7387, 0: 0.7518, 1: 0.6802}, {-1: 0.7383, 0: 0.7518, 1: 0.6802}), 'fmap_move_vox': ([-0.038, 0.002, 0.015, -0.332, 0.04, -0.387], [-0.038, 0.002, 0.015, -0.333, 0.038, -0.388]), 'bbr_move': ([-0.05, 0.28, -0.2, -0.13, -0.55, 0.68], [-0.04, 0.3, -0.2, -0.15, -0.56, 0.66]), 'spikes': ([0.0179, 0.0181, 0.0207, 0.0223], [0.0179, 0.0181, 0.0207, 0.0222])}
tq315 ROI rms/sd 0.3135 | brain voxels >5% changed: 53, >50%: 1 worst at [-27. -96.  18.] good 67540 67540
    {'fmap_corr': ({-1: 0.6522, 0: 0.6671, 1: 0.66}, {-1: 0.6522, 0: 0.6671, 1: 0.6601}), 'fmap_move_vox': ([-0.049, 0.004, 0.009, -0.248, -1.224, -1.244], [-0.049, 0.004, 0.009, -0.249, -1.222, -1.246]), 'bbr_move': ([1.17, 1.09, 0.32, -0.62, -0.4, 2.25], [1.17, 1.1, 0.33, -0.62, -0.41, 2.24])}
Fri Jan  1 09:28:27 UTC 2027
Shell cwd was reset to
```

```
tc923 ROI rms/sd 0.0002 | brain voxels >5% changed: 53, >50%: 0 worst at [ -9.   6. -30.] good 67445 67444
    {'shift_sd_vox': (1.182, 1.181)}
lh2143 ROI rms/sd 0.0018 | brain voxels >5% changed: 0, >50%: 0 worst at [ -9.   0. -36.] good 67544 67544
    {'shift_sd_vox': (0.951, 0.952), 'bbr_move': ([-0.38, -0.48, 0.37, -0.31, -0.41, 0.42], [-0.37, -0.48, 0.37, -0.31, -0.41, 0.42]), 'spikes': ([0.0219, 0.0225, 0.0242, 0.0257], [0.022, 0.0224, 0.0242, 0.0257])}
Fri Jan  1 09:32:05 UTC 2027
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t/edit5.py <<'E'
import nbformat
p='entries/mcguire-2014/prep.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r('align_only=False, phase=np.float32):','align_only=False, phase=np.float64):')
r('''`phase` is the precision in which the fieldmap's phase difference is taken; 64 bit is
    a variant that shows what rounding does to the unwrapping."""''','''`phase` is the precision in which the fieldmap's phase difference is taken. In
    64 bit fewer voxels are tied in the unwrapping than in 32 bit, which is a variant. `moved` is the change of the shift
    between the two, in voxels, at each voxel of the mask."""''')
r('''    log["shift_sd_vox"] = round(float(shift[fmask].std()), 3)
''','''    other = np.float32 if phase is np.float64 else np.float64
    moved = np.abs(fieldmap_shift(fm["phase1"].astype(other), fm["phase2"].astype(other), fm["magnitude1"])[0] - shift)
    log["shift_sd_vox"] = round(float(shift[fmask].std()), 3)
''')
r('''    shift = ndi.map_coordinates(shift, q, order=1, mode="nearest").reshape(ref.shape)
''','''    shift, moved = (ndi.map_coordinates(v, q, order=1, mode="nearest").reshape(ref.shape) for v in (shift, moved))
''')
r('''    pe[1] += tmpl["fmap_sign"] *''','''    moved = ndi.map_coordinates(moved, pe, order=1, mode="nearest")
    pe[1] += tmpl["fmap_sign"] *''')
r('good=good, log=log)','good=good, moved=moved[inb], log=log)')
a=s.index('# One instruction set on every processor.'); b=s.index('for _v, _x in (("NPY_ENABLE')
s=s[:a]+'''# One instruction set on every processor. NumPy, OpenBLAS and Numba otherwise choose theirs from the processor, and sums then
# round differently. Rounding decides near ties in the unwrapping of the fieldmap phase and the last steps of the search in
# `bbr`, so a run on another processor gives slightly other numbers. AVX2 is used because the processors in common use have
# it. Set before NumPy is imported; workers inherit it. A standard choice for a detail the paper does not give, not a
# reading of it.
'''+s[b:]
open(p,'w').write(s)
f='entries/mcguire-2014/reproduce_mcguire_2014.ipynb'; nb=nbformat.read(f,4); C=nb.cells
i=next(i for i,c in enumerate(C) if c.source.startswith('Rounding in the fieldmap.'))
C[i].source='''Rounding in the fieldmap. The phase of the fieldmap is unwrapped along a path that ranks neighbours by reliability. At the edge of the brain the ranks can be nearly tied, and then rounding decides to which side a voxel is unwrapped. The phase difference is taken in 64 bit, where fewer are tied than in 32 bit. The next cell lists where the two precisions give another shift in the brain mask. The participants in whom this lies within 9 mm of a common peak (a 6 mm sphere and the reach of the smoothing) are preprocessed again in 32 bit, and their time courses in the common regions are kept for `fig6b-residual-in-common-rois`, which lies at a threshold.'''
c=C[i+1]; a=c.source.index('ALT = {}')
c.source='''rows = []
for s in subs:
    v = P[s]["moved"]; w = v[good] > .1; rows.append(dict(participant=s, voxels_moved=int((v > .1).sum()), largest_change=round(float(v.max()), 2), regions="; ".join(n for n, p in R.COMMON.items() if (w & R.sphere(G, p, 9)).any())))
t = pd.DataFrame(rows); print("voxels of the brain mask whose shift changes by more than 0.1 voxel between 64 and 32 bit, the largest change, and the common regions within reach\\n" + t[t.voxels_moved > 0].to_string(index=False)); print("participants with none:", int((t.voxels_moved == 0).sum())); again = t.participant[t.regions != ""].tolist(); print("preprocessed again in 32 bit:", again)
'''+c.source[a:].replace('for s in t.participant[:4]','for s in again').replace('np.float64','np.float32')
c=next(c for c in C if 'variant-unwrap-fig6b' in c.metadata.get('tags',[]))
c.source=c.source.replace('for who in [[]] + [[s] for s in ALT] + [list(ALT)]:','for who in [[]] + [[s] for s in ALT] + ([list(ALT)] if len(ALT) > 1 else []):').replace('"64 bit in"','"32 bit in"').replace('"all four"','"all of them"')
for c in C:
    if 'RECORD = {' in c.source:
        a=c.source.index('RECORD = {'); b=c.source.index('print("total run time'); c.source=c.source[:a]+c.source[b:]
nbformat.write(nb,f)
E
python3 $TMPDIR/t/edit5.py; grep -n "2.0\*\|32 bit\|64" entries/mcguire-2014/prep.py | head
sed -i 's/\["bb914","cc528"\]/["tq315","bb914"]/' $TMPDIR/t/dev.py
sed -i '/should be 0/a\    import pickle; Q=pickle.load(open(os.environ["TMPDIR"]+"/t/native_tq315.pk","rb")); Z=pickle.load(open(os.environ["TMPDIR"]+"/t/pinned_tq315.pk","rb")); w=R.sphere(G,R.COMMON["L parietal"],6); y=Y["tq315"][:,w].astype(np.float32).mean(1); [print(n,"rms/sd vs 64 bit",np.sqrt(((q["roi"].mean(1)-y)**2).mean())/y.std()) for n,q in (("AVX512 32",Q),("AVX2 32",Z))]' $TMPDIR/t/dev.py
executed/mcguire-2014/.venv/bin/python $TMPDIR/t/dev.py 2>&1 | grep -v "^sub-" | tail -19 | cut -c1-400; date -u
```

```
56:    for m, f in ((np, "scipy_openblas_get_corename64_"), (scipy, "scipy_openblas_get_corename")):
119:    w = np.empty((3, 4)); idx = np.empty((3, 4), np.int64)
296:def participant(sub, files, tmpl, mask, align_only=False, phase=np.float64):
299:    64 bit fewer voxels are tied in the unwrapping than in 32 bit, which is a variant. `moved` is the change of the shift
313:        assert data.shape == (64, 64, 44, NVOL), data.shape
342:    other = np.float32 if phase is np.float64 else np.float64
402:            _cubic(ndi.spline_filter(runs[r][..., v].astype(np.float64), 3, mode="mirror"), p, o)
fmap_r: correlation of the mean EPI, undistorted with the sign used, with the undistorted magnitude image; fmap_r_none: without correction; fmap_r_opposite: with the other sign. Before the two images are aligned.
fmap_r above fmap_r_none in 1 and above fmap_r_opposite in 1 of 2 participants; medians [0.753, 0.757, 0.738]
shift_sd_vox: SD of the voxel shift in the brain, median 1.07; point_r: structural image sampled at the grid's points against the template, 0.971 to 0.971
group mask, voxels with data in every participant: 67424 of 67676
voxels of the brain mask whose shift changes by more than 0.1 voxel between 64 and 32 bit, the largest change, and the common regions within reach
participant  voxels_moved  largest_change    regions
      tq315            24            0.54 L parietal
participants with none: 1
preprocessed again in 32 bit: ['tq315']
tq315 RMS difference of the region time courses as a share of their SD: {'R parietal': 0.0005, 'L parietal': 0.3323, 'R insula': 0.0008, 'DMFC': 0.0013, 'L insula': 0.0007, 'R lat. PFC': 0.0012, 'PCC': 0.0008}
32 bit in  t-test p, L parietal  signed-rank p  PCC, t-test p                                       survive, t-test  fig6b meets
                        0.45142            0.5        0.50100                                                              False
    tq315               0.13408            0.5        0.00016 R pa
[... 7 more lines not kept]
```

**Agent**

The new rule picks exactly tq315, and the 64-bit result matches the run the verifier saw to 1e-5. Next is the full run with 64-bit phase, which will supply the final numbers.

**Agent calls Bash**

```bash
python tools/entry.py all entries/mcguire-2014 2>&1 | tail -8; date -u
cp executed/mcguire-2014/reproduce_mcguire_2014.ipynb $TMPDIR/run3.ipynb
python3 - <<'E'
import nbformat,os
nb=nbformat.read(os.environ['TMPDIR']+'/run3.ipynb',4)
for c in nb.cells:
    if set(c.metadata.get('tags',[]))&{'variant-unwrap','variant-unwrap-fig6b','variant-shift','claim:fig6b-residual-in-common-rois'} or 'print("total run' in c.source:
        for x in c.outputs: print((x.get('text') or str(x))[-4200:])
E
python3 $TMPDIR/t/nums.py $TMPDIR/run3.ipynb
```

```
Installed kernelspec registry-mcguire-2014 in executed/mcguire-2014/.venv/share/jupyter/kernels/registry-mcguire-2014
0 error(s)
pass  reproduce_mcguire_2014.ipynb  (2372 s)
Fri Jan  1 10:17:28 UTC 2027
voxels of the brain mask whose shift changes by more than 0.1 voxel between 64 and 32 bit, the largest change, and the common regions within reach
participant  voxels_moved  largest_change    regions
      bd484             6            0.21           
      cc528            23            0.54           
      cs928             6            0.21           
     lb2136             8            0.23           
     nb2042             3            0.16           
      pv536            12            0.28           
     qb2027             6            0.18           
      tq315            24            0.54 L parietal
       ug71             3            0.27           
participants with none: 23
preprocessed again in 32 bit: ['tq315']

tq315 RMS difference of the region time courses as a share of their SD: {'R parietal': 0.0005, 'L parietal': 0.3323, 'R insula': 0.0008, 'DMFC': 0.0013, 'L insula': 0.0007, 'R lat. PFC': 0.0012, 'PCC': 0.0008}

[... 169 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > t/show.py <<'E'
import nbformat,sys,re
nb=nbformat.read('run3.ipynb',4)
def out(key):
    c=next(c for c in nb.cells if key in c.metadata.get('tags',[])); return "\n".join((x.get('text') or x.get('data',{}).get('text/plain','')) for x in c.get('outputs',[]))
def g(key,pat,n=260):
    print('##',key); [print('  ',l[:n]) for l in out(key).split('\n') if re.search(pat,l)]
c='claim:'
g(c+'fig3-reward-bold','DMFC|insula  '); g(c+'fig3-ru-bold','^parti|DMFC \(|L insula'); g(c+'fig3-cpp-bold','^ +repr|^part|counts')
g(c+'fig4b-ru-selective-positive','counts'); g(c+'fig4b-ru-selective-negative','PCC')
g(c+'fig5a-three-way-conjunction','min t|\(0|reaches|^not'); g(c+'fig6a-residual-update-dmfc','smallest|five|highest|shared|^ +[12] |^ +[pn] .* a  ',420)
g(c+'figs5-ppi-matched','^ +spheres|overlap L|GAM|DG|phys'); g(c+'figs5-ppi-other-ru-regions','^ +sph|^sph|^ +over|adopted|rows'); g(c+'figs5b-ppi-by-region','sph|over|variant',330)
E
python3 t/show.py
```

```
/tmp/claude-1001/t/show.py:8: SyntaxWarning: invalid escape sequence '\('
  g(c+'fig3-reward-bold','DMFC|insula  '); g(c+'fig3-ru-bold','^parti|DMFC \(|L insula'); g(c+'fig3-cpp-bold','^ +repr|^part|counts')
/tmp/claude-1001/t/show.py:10: SyntaxWarning: invalid escape sequence '\('
  g(c+'fig5a-three-way-conjunction','min t|\(0|reaches|^not'); g(c+'fig6a-residual-update-dmfc','smallest|five|highest|shared|^ +[12] |^ +[pn] .* a  ',420)
## claim:fig3-reward-bold
                outcome  VS DMFC insulae parietal  n
             R insula    (33, 21, 6)   5.04  5.47   3.83                      0        17.2    NaN
                 DMFC    (3, 18, 51)   5.49  3.88   3.09                      0        21.2    NaN
             L insula   (-30, 18, 6)   4.12  4.02   3.92                      0        18.5    NaN
## claim:fig3-ru-bold
   partially_reproduced      yes        yes    -           yes yes       -    yes  yes 34
   partially_reproduced      yes        yes  yes           yes yes       -    yes  yes  2
       DMFC (Table 2)     (3, 18, 51)   5.49  3.88   3.09                      0        15.3    NaN
   L insula (Table 2)    (-30, 18, 6)   4.12  4.02   3.92                      0        22.0    NaN
## claim:fig3-cpp-bold
   partially_reproduced    yes  yes yes yes       - yes  yes  yes    yes 12
             reproduced    yes  yes yes yes     yes yes  yes  yes    yes 24
   outcome counts: {'reproduced': 24, 'partially_reproduced': 12} | by HRF: {'BLOCK': {'partially_reproduced': 12}, 'GAM': {'reproduced': 12}, 'DG': {'reproduced': 12}}
## claim:fig4b-ru-selective-positive
   outcome counts: {'reproduced': 23, 'not_reproduced': 11, 'partially_reproduced': 2} | by HRF: {'BLOCK': {'reproduced': 10, 'partially_reproduced': 2}, 'GAM': {'reproduced': 12}, 'DG': {'not_reproduced': 11, 'reproduced': 1}}
[... 104 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed '/^c=.claim/,$d' t/show.py > t/show2.py; cat >> t/show2.py <<'E'
c='claim:'
g(c+'fig5b-individual-differences-normative','r2|sph|over'); g(c+'fig5b-dmfc-correlation','sph|over'); g(c+'fig5c-individual-differences-reward','sph|over| a DG| a GAM|BLOCK|^ +b |^DG|^GAM|r2|adopted')
g(c+'fig6a-residual-clusters-not-model-factors','super|variant|voxels'); g(c+'fig6c-dmfc-bold-model-fit','.',420); g(c+'fig6c-dmfc-bold-coefficients','O6|read'); g(c+'common-rois-bold-model-fit','.',330); g(c+'common-rois-bold-coefficients','.',260)
import collections
print(collections.Counter((('9' if '9 mm' in l else l.split()[0]),l.split()[-1]) for l in out(c+'figs4-common-rois-beyond-error-size').split('\n') if l.strip().startswith(('sph','over'))))
g(c+'figs4-common-rois-beyond-error-size','BLOCK a i s'); g('variant-hrf','DG|GAM|BLOCK|/'); print(out(c+'fig5a-negative-conjunction')[:400]); print(out(c+'fig4cd-timecourses')[:600]); print([l for c2 in nb.cells for x in c2.get('outputs',[]) for l in (x.get('text') or '').split('\n') if 'fmap_r above' in l or 'instruction sets in use' in l])
E
python3 t/show2.py
```

```
## claim:fig5b-individual-differences-normative
   spheres | r2 0.207 to 0.351 | F 0.89 to 1.86 | p 0.122 to 0.526 over 144 readings
   spheres 9 mm | r2 0.2 to 0.307 | F 0.86 to 1.52 | p 0.208 to 0.552 over 144 readings
   overlap | r2 0.278 to 0.371 | F 1.32 to 2.02 | p 0.094 to 0.285 over 144 readings
        regions    r2     F     p
        spheres 0.265 1.238 0.322
   spheres 9 mm 0.254 1.169 0.356
        overlap 0.318 1.600 0.183
   paper: r2 = 0.44, F = 2.74, p < 0.030
## claim:fig5b-dmfc-correlation
        spheres       0.057       0.207     0.344 0.220     0.195       0.017 -0.126   0.227         6
   spheres 9 mm       0.068       0.238     0.309 0.251     0.185       0.044 -0.149   0.166         6
        overlap       0.072       0.239     0.387 0.272     0.361       0.171 -0.135   0.132         6
   spheres | DMFC r 0.214 to 0.285 smallest p 0.114 | positive regions 5 to 6 | any region at 0.05/7: False
   spheres 9 mm | DMFC r 0.247 to 0.298 smallest p 0.097 | positive regions 6 to 6 | any region at 0.05/7: False
   overlap | DMFC r 0.272 to 0.369 smallest p 0.038 | positive regions 6 to 6 | any region at 0.05/7: True
## claim:fig5c-individual-differences-reward
        regions         reading O3     r2      F      p  smallest_p  positive
        spheres a BLOCK a a a a  a 0.3573 1.9059 0.1129      0.0352         7
        spheres a BLOCK a a a a  b 0.3573 1.9059 0.1129      0.0352         7
[... 156 more lines not kept]
```

**Agent**

Every remaining mismatch is a small text number. I'll apply one replacement list to both the notebook and the record so they can't drift apart, then add the round 2 entry.

**Agent calls Bash**

```bash
cat > $TMPDIR/t/final.py <<'E'
import nbformat,yaml,re,os
W=lambda s:re.sub(r'\s+',' ',s)
# claim -> replacements, for the result cell and the notes alike
REP={
'fig3-cpp-bold':[('a corrected p of 0.057','a corrected p of 0.058')],
'fig3-reward-bold':[('3.91 in the left','3.92 in the left'),('21 to 38 voxels','20 to 38 voxels'),('p = 0.10 to 0.24','p = 0.10 to 0.25')],
'fig4b-ru-selective-negative':[('-4.07','-4.06')],
'fig5a-three-way-conjunction':[('smallest t of 3.10 (right lateral PFC) to 4.69','highest minimum t of 3.09 (right lateral PFC) to 4.68'),('(20 and 21 voxels, corrected p = 0.24)','(20 voxels each, corrected p = 0.24 and 0.25)'),
   ('The overlap is therefore weaker here than in the paper, not absent.','In right lateral PFC and PCC (3.13) this is below the cluster-defining threshold of 3.37, so only in DMFC and the insulae is the overlap there without correction.')],
'figs5-ppi-matched':[('[0.008, 0.027]','[0.007, 0.027]'),('p = 0.0099, against','p = 0.0083, against'),('0.039 (p = 0.0026)','0.039 (p = 0.0024)'),('p = 0.023), and CPP','p = 0.021), and CPP'),('(p = 0.22; p = 0.031','(p = 0.20; p = 0.031'),('(p = 0.0093)','(p = 0.0078)'),('(0.008, p = 0.074)','(0.008, p = 0.068)')],
'figs5-ppi-other-ru-regions':[('0.071 and 0.098','0.071 and 0.102')],
'figs5b-ppi-by-region':[('(p = 0.0004)','(p = 0.0003)'),('left parietal (p = 0.23)','left parietal (p = 0.22)'),('(p = 0.15), as in','(p = 0.14), as in'),('met in 6 of 7 positions','met in all 7 positions')],
'fig5b-individual-differences-normative':[('r2 = 0.266','r2 = 0.265'),('0.207 to 0.352','0.207 to 0.351'),('0.201 to 0.308','0.200 to 0.307')],
'fig5b-dmfc-correlation':[('0.213 to 0.284','0.214 to 0.285')],
'fig5c-individual-differences-reward':[('F = 1.90','F = 1.91'),('smallest p 0.077','smallest p 0.076'),('p = 0.018 and 0.017','p = 0.0182 and 0.0165')],
'fig6a-residual-update-dmfc':[('is 3.80 at','is 3.81 at')],
'fig6c-dmfc-bold-model-fit':[('p = 0.014)','p = 0.0125)'),('(0.04, p = 0.20)','(0.04, p = 0.19)'),('(inferior p = 0.043)','(inferior p = 0.036)'),('0.69 to 0.75','0.68 to 0.75')],
'fig6c-dmfc-bold-coefficients':[('p = 0.26)','p = 0.29)'),('0.065 to 0.36','0.068 to 0.37')],
'common-rois-bold-model-fit':[('is at 0.015','is at 0.013'),('in 9 mm spheres (five regions) and in the overlap variant (four).','and in 9 mm spheres (five regions). In the overlap variant LSS gives four significant regions and a partial reproduction, and LSA three, which would be not reproduced.'),('with LSA two and three','with LSA two (GAM) and four (double gamma)')],
'common-rois-bold-coefficients':[('(p = 0.0018)','(p = 0.0019)'),('(p = 0.0498), with both','(p = 0.0475), with both')],
}
F6=('In the 6 mm spheres six of seven medians are positive, and no region survives correction. Left parietal comes nearest, with p = 0.0078 by the t-test and 0.0140 by the signed-rank test, against a threshold of 0.0071 (paper, corrected p = 0.030). PCC has p = 0.0116 and 0.0148. '
 'The result lies close to the threshold. Moving the spheres by a tenth of a voxel gives p = 0.0072 to 0.0087 for left parietal by the t-test, and none of 7 positions meets the full criterion (`variant-shift`). With the fieldmap of one participant, tq315, unwrapped in 32 bit, p is 0.0070, left parietal alone survives and the full criterion is met (`variant-unwrap-fig6b`). '
 'In 9 mm spheres left parietal does not survive (p = 0.0096 by the t-test, where PCC does, and 0.017 by the signed-rank test, where none does). In the overlap variant left parietal (p = 0.0039) and PCC (p = 0.0057) both survive, which is a partial reproduction. With the signed residual the effects are mostly negative and none is significant. With the signed-rank test, GAM leaves only PCC (p = 0.0069), and the double gamma leaves left parietal and PCC (p = 0.0036 and 0.0044).')
def app(s,k):
    for a,b in REP[k]:
        assert s.count(a)==1,(k,a,s.count(a)); s=s.replace(a,b)
    return s
f='entries/mcguire-2014/reproduce_mcguire_2014.ipynb'; nb=nbformat.read(f,4); C=nb.cells
def cell(t): i=[i for i,c in enumerate(C) if t in c.metadata.get('tags',[])]; assert len(i)==1,t; return i[0]
for k in REP:
    c=C[cell('claim:'+k)+1]; assert c.source.startswith('**Result'),k; c.source=app(c.source,k)
i=cell('claim:fig6b-residual-in-common-rois')+1; assert C[i].source.startswith('**Result: Reproduced.** This is decided'); C[i].source='**Result: Partially reproduced.** '+F6
i=cell('variant-shift')-1; assert C[i].source.startswith('Results at a threshold.')
C[i].source='Results at a threshold. Two outcomes lie so near a threshold that a small change of the images can matter, this one and `figs5b-ppi-by-region`. The next cell moves the spheres by a tenth of a voxel (0.3 mm) in each direction and applies both criteria again, each at the reading it was adopted under. The outcome stays the one the criterion gives at the unmoved spheres.'
i=cell('variant-unwrap-fig6b')-1; assert C[i].source=='TBD'
C[i].source='''The same test with the participant whose left parietal sphere is touched by rounding in the fieldmap (`variant-unwrap`) preprocessed in 32 bit. At the edge of the left occipital cortex of tq315 the shift of a few voxels differs between the two precisions, and the time course of the sphere changes by a third of its SD. That alone takes p from 0.0078 to 0.0070 and would turn the outcome into a full reproduction. Runs made before this revision, which took the phase in 32 bit, gave one or the other value depending on the processor (not run here). 64 bit is kept because fewer voxels are tied in it and because it gives the outcome that both verification rounds gave, so a full reproduction would rest on how one voxel's tie is broken.'''
c=next(c for c in C if c.source.startswith('## Summary'))
def s(a,b): assert c.source.count(a)==1,a; c.source=c.source.replace(a,b)
s('25 reproduced, 10 partially reproduced','24 reproduced, 11 partially reproduced'); s('| `fig6b-residual-in-common-rois` | Reproduced |','| `fig6b-residual-in-common-rois` | Partially reproduced |')
s('(lowest t 3.10 and 3.13)','(3.09 and 3.13)')
s('- `fig6b-residual-in-common-rois` holds at p = 0.0070 against 0.0071, by one of two tests. A shift of a tenth of a voxel can undo it.','- `fig6b-residual-in-common-rois` misses a full reproduction at p = 0.0078 against 0.0071. With the fieldmap of one participant unwrapped in 32 bit it is 0.0070, and the full criterion is met.')
s('- The common regions are 6 mm spheres','- The preprocessing runs with one instruction set (AVX2) on every processor and takes the fieldmap phase in 64 bit, so that a run elsewhere gives the same numbers as far as these settings decide them.\n- The common regions are 6 mm spheres')
nbformat.write(nb,f)

p='attempts/mcguire-2014-01.yaml'; raw=open(p).read(); D=yaml.safe_load(raw)
dump=lambda d: yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=100)
print('roundtrip identical:',dump(yaml.safe_load(raw))==raw)
O={o['claim']:o for o in D['outcomes']}
for k in REP: O[k]['notes']=app(W(O[k]['notes']),k)
o=O['fig6b-residual-in-common-rois']; o['outcome']='partially_reproduced'; o['notes']=F6.replace('`','')+' Question for the authors, how the residual update entered the GLM and which test was used.'
o['deviations'].append('The fieldmap phase is taken in 64-bit arithmetic, and NumPy, OpenBLAS and Numba use one instruction set on every processor. The paper says nothing of either. In 32 bit one participant, tq315, has another shift at the edge of the left parietal sphere, and the outcome would be reproduced. The variant is shown.')
O['fig5b-individual-differences-normative']['measured']=0.265
O['figs4-common-rois-beyond-error-size']['deviations'].append("Assumption. The paper does not say whose prediction error was used, which other modulators the model held or which test was made. The participant's error, no other modulator and the signed-rank test are the base reading. The model's error, the outcome and the residual update as further modulators, and the t-test are run as well, and all 24 readings in the 6 mm spheres agree.")
fi=D['findings']; assert 'hu2138' in fi[2]['statement'] and 'task-changepoint_events.json' in fi[5]['statement']
a='and the response in visual cortex show.'; st=W(fi[5]['statement']); assert a in st
fi[5]['statement']=st.replace(a,'printed by the named cell) and the response in visual cortex (the cell tagged shared-clock) show.').replace('(from 3.21 s) ','(from 3.21 s, ')
# round 1 responses that quote numbers of the replaced run
R1={r['claim']:r for r in D['verifications'][0]['results']}
def rr(k,a,b): t=W(R1[k]['response']); assert t.count(a)==1,(k,a); R1[k]['response']=t.replace(a,b)
rr('figs5b-ppi-by-region','met in 6 of 7 positions','met in all 7 positions'); rr('fig5b-individual-differences-normative','0.201 to 0.308','0.200 to 0.307'); rr('fig5b-dmfc-correlation','0.247 to 0.298','0.247 to 0.298')
rr('fig6c-dmfc-bold-model-fit','(inferior p = 0.014, superior 0.20)','(inferior p = 0.0125, superior 0.19)'); rr('fig6c-dmfc-bold-coefficients','(p = 0.26)','(p = 0.29)')
R1['fig6b-residual-in-common-rois']['response']=('Outcome changed from partially reproduced to reproduced, with no change in this analysis, because a run on a processor of another type gave p = 0.0070 for left parietal, below 0.05/7 = 0.0071. The run handed over for round 2 did not show this, and the change is withdrawn (see round 2). A new cell moves the spheres by a tenth of a voxel. The 9 mm spheres asked for under C are added as a variant to every analysis of the common regions. Left parietal does not survive there (p = 0.0096).')
# round 2
same='I agree with the other 33 outcomes without further comment.'
cav={'fig2c-reward-learning':'Rests on dropping updates that end in an invalid placement (cells 13, 25).','fig3-cpp-bold':'Needs GAM or double gamma (cell 67).','fig4b-ru-selective-positive':'Fails in 11 of 12 double-gamma readings (cell 82).','figs5-ppi-matched':'p = 0.0093; p = 0.071 with double gamma (cell 108).','figs5b-ppi-by-region':'By the count only; fourth region p = 0.0498 (cell 114).','fig5c-individual-differences-reward':'Holds with BLOCK only in the 6 mm spheres (cell 123).','fig6a-residual-update-dmfc':'Needs the sign-of-error residual and the same trial rule (cell 103).','fig6a-residual-clusters-not-model-factors':'Uncorrected CPP p = 0.023 in the one real cluster (cell 126).'}
mis='(Small numerical mismatches, no outcome affected) '
extra={'fig3-reward-bold':mis+'Text 21 to 38 voxels, p = 0.10 to 0.24; printed 21 to 37, 0.11 to 0.24.','fig4b-ru-selective-negative':mis+'Text t = -4.07; printed -4.06.',
'fig5a-three-way-conjunction':'(Overstated) "The three-way overlap in DMFC, insula, lateral PFC and PCC is present without cluster correction". In cell 94 the best minimum t is 3.09 in lateral PFC and 3.13 in PCC. Both are below the cluster-defining threshold of about 3.37. The wording holds only for DMFC and the insulae.',
'fig6a-residual-update-dmfc':mis+'Text p = 0.033, t = 3.80, seeds 0.027 to 0.033; printed 0.032, 3.81, 0.028 to 0.033.','figs5-ppi-matched':mis+'Text IQR from 0.008, p = 0.0099, CPP by aPFC p = 0.22 and 0.031, GAM p = 0.0093, double gamma 0.074; printed 0.007, 0.0093, 0.21 and 0.029, 0.0083, 0.071.',
'figs5-ppi-other-ru-regions':mis+'Text cerebellum p = 0.077, double gamma 0.098; printed 0.084, 0.102.','figs5b-ppi-by-region':mis+'Text left parietal 0.23, PCC 0.15; printed 0.224, 0.144.','fig5b-individual-differences-normative':mis+'Text r2 = 0.266, up to 0.352, 9 mm 0.201 to 0.308; printed 0.265, 0.351, 0.200 to 0.307.',
'fig5c-individual-differences-reward':mis+'Text F = 1.90, smallest p 0.077, double gamma 0.017; printed 1.91, 0.076, 0.016.','fig6c-dmfc-bold-model-fit':mis+'Text z = 0.41, p = 0.014, whole-label p = 0.043; printed 0.42, 0.0125, 0.036.','fig6c-dmfc-bold-coefficients':mis+'Text inferior p = 0.26, other HRFs 0.065 to 0.36; printed 0.29, 0.068 to 0.37.',
'common-rois-bold-model-fit':'(Wrong counts, outcome unchanged) "With LSS the other two HRFs give four significant regions each, and with LSA two and three." Cell 140 gives five (GAM) and four (double gamma) with LSS, and two and four with LSA.','common-rois-bold-coefficients':mis+'Text left parietal 0.0018, overlap right parietal 0.0498; printed 0.0021, 0.0475.',
'figs4-common-rois-beyond-error-size':'The choice of prediction error, modulators and test is raised only as a question, or not at all, not as a deviation. All 24 readings in the 6 mm spheres agree, so nothing depends on it.'}
num='Every number in the result and the notes now comes from the run supplied with this revision. Outcome unchanged.'
resp={k:num for k in extra}
resp['fig5a-three-way-conjunction']='The Summary, the result and the notes now say that the uncorrected overlap reaches the cluster-defining threshold in DMFC and the insulae only, and the cell prints the threshold and the regions that reach it. '+num
resp['common-rois-bold-model-fit']='The cell now prints the significant regions for each HRF. In the new run GAM and the double gamma give four each with LSS, and two and four with LSA. In the overlap variant LSA now gives three regions, which is said. '+num
resp['figs4-common-rois-beyond-error-size']='The three choices are now stated as an assumption under deviations. Outcome unchanged.'
resp['fig3-cpp-bold']='The text on the HRFs now says that GAM gives this claim and fig4b-ru-selective-positive their stated outcomes together, and that only the adopted readings differ. '+num
resp['fig4b-ru-selective-positive']='The text on the HRFs is corrected as under fig3-cpp-bold. Outcome unchanged.'
res=[]
for o in D['outcomes']:
    k=o['claim']
    if k=='fig6b-residual-in-common-rois':
        res.append(dict(claim=k,agrees=False,outcome='partially_reproduced',reason='It should be partially reproduced. Cell 129 gives left parietal p = 0.0078 (t-test) and 0.0140 (signed-rank), against a threshold of 0.0071. No region survives in any sphere reading. Six of seven medians are positive, which the criterion calls partial. Cell 132 finds the full criterion met in 0 of 7 sphere positions. If two runs straddle the fig6b threshold, report both.',
          response='Outcome changed from reproduced to partially reproduced, as the verifier gives it, in the record, the result, the Summary and the README. The two runs differed because NumPy chose its instructions from the processor. In 32-bit arithmetic one voxel tie in the unwrapping of the fieldmap of participant tq315, at the edge of the left parietal sphere, then fell either way, and p was 0.0078 or 0.0070. prep.py now fixes the instruction set and takes the phase in 64 bit. The notebook gives p = 0.0078 and prints partially reproduced, and a new cell shows 0.0070, and the full criterion met, with that participant in 32 bit. The 64-bit choice was made after both values were known. No change of outcome is proposed, as a full reproduction would rest on that one tie.'))
        continue
    reason=' '.join(x for x in (cav.get(k),extra.get(k)) if x) or same
    if k in cav: reason='Agree, with the caveat already stated in the record. '+reason
    res.append(dict(claim=k,agrees=True,outcome=o['outcome'],reason=reason,response=resp.get(k,'No change.')))
assert set(cav)|set(extra)<=set(O)
D['verifications']=D['verifications'][:1]+[dict(date='2027-01-01',kind='agent',by=D['verifications'][0]['by'],reviewed='Round 2. The full executed notebook with the conclusions and the summary, the attempt record and the README. The verifier did not re-run the notebook or open any data. Its main finding is that the conclusions, the attempt record and the README were written from a different run than the notebook supplied. It found no misreading in the claims file, and every assumption stated and reasonable. No finding is rated critical, and it saw nothing that calls for that rating. It found the major and minor ratings reasonable. It noted that the cells named by findings 3 and 6 did not show all they state, and both cells now print it or the statement names the other cell. Cell numbers in the reasons are those of the notebook it was given. Its report is transcripts/mcguire-2014/verifier-2-report.md.',results=res)]
open(p,'w').write(dump(D))

p='entries/mcguire-2014/README.md'; t=open(p).read()
def q(a,b):
    global t
    assert t.count(a)==1,a; t=t.replace(a,b)
q('only the left parietal cluster is significant after correction. | Reproduced |','only the left parietal cluster is significant after correction. | Partially reproduced |')
q('It takes 25 to 50 minutes depending on the processor, most of it preprocessing','It takes about 40 minutes (the last cell prints the time), most of it preprocessing')
q('listed in `prep.py`. The attempt record','listed in `prep.py`. NumPy, OpenBLAS and Numba are held to one instruction set (AVX2), which the\nprocessor must have, because results at a threshold otherwise change with the processor. The attempt record')
open(p,'w').write(t)
import collections; print(collections.Counter(o['outcome'] for o in D['outcomes']))
E
python3 $TMPDIR/t/final.py && grep -n "—\| rather\|: :" attempts/mcguire-2014-01.yaml entries/mcguire-2014/README.md entries/mcguire-2014/prep.py | head; git diff --stat; python3 tools/entry.py check entries/mcguire-2014; python3 $TMPDIR/t/show.py 2>/dev/null | grep -c . ; python3 - <<'E'
import nbformat,os
nb=nbformat.read(os.environ['TMPDIR']+'/run3.ipynb',4)
c=next(c for c in nb.cells if 'claim:figs5-ppi-matched' in c.metadata.get('tags',[])); print("\n".join(l for x in c.outputs for l in (x.get('text') or '').split('\n') if l.strip().startswith('overlap')))
E
python3 - <<'E'
import yaml; d=yaml.safe_load(open('attempts/mcguire-2014-01.yaml')); print(d['findings'][5]['statement']); print(d['findings'][2]['statement'])
E
```

```
roundtrip identical: True
Counter({'reproduced': 24, 'partially_reproduced': 11, 'not_reproduced': 4, 'blocked': 3})
 attempts/mcguire-2014-01.yaml                     | 420 ++++++++++++++++++----
 entries/mcguire-2014/README.md                    |   7 +-
 entries/mcguire-2014/prep.py                      |  34 +-
 entries/mcguire-2014/reproduce_mcguire_2014.ipynb | 153 +++++---
 4 files changed, 496 insertions(+), 118 deletions(-)
0 error(s)
0
     overlap LSS, CPP, RU, reward removed, amplitudes as measured  0.019 [0.001, 0.039] 0.0050  0.0096   0.0051 0.0325   -0.0084 0.0125     reproduced
     overlap   LSS, baseline removed only, amplitudes as measured  0.021 [0.003, 0.038] 0.0039  0.0105   0.0064 0.0125   -0.0072 0.0309     reproduced
     overlap LSA, CPP, RU, reward removed, amplitudes as measured 0.014 [-0.016, 0.041] 0.0708  0.0071   0.0045 0.1438   -0.0052 0.0872 not_reproduced
     overlap   LSA, baseline removed only, amplitudes as measured 0.014 [-0.012, 0.046] 0.0545  0.0071   0.0030 0.0984   -0.0045 0.0837 not_reproduced
     overlap    LSS, CPP, RU, reward removed, amplitudes z-scored  0.045 [0.007, 0.093] 0.0021  0.0226   0.0099 0.0622   -0.0150 0.0069     reproduced
     overlap      LSS, baseline removed only, amplitudes z-scored  0.047 [0.009, 0.090] 0.0017  0.0235   0.0142 0.0175   -0.0129 0.0132     reproduced
     overlap    LSA, CPP, RU, reward removed, amplitudes z-scored 0.028 [-0.030, 0.076] 0.0837  0.0140   0.0039 0.2462   -0.0108 0.0708 not_reproduced
     overlap      LSA, baseline removed only, amplitudes z-scored 0.028 [-0.023, 0.078] 0.0770  0.0141   0.0069 0.1838   -0.0105 0.0708 not_reproduced
task-changepoint_events.json does not describe onset, duration or trial_type. The onset is the time of the bag drop, not the start of the trial 3 s before it, as the first onsets (from 3.21 s, printed by the named cell) and the response in visual cortex (the cell tagged shared-clock) show. The duration is 1.6 s in every row and trial_type h
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import nbformat,yaml,re
f='entries/mcguire-2014/reproduce_mcguire_2014.ipynb'; nb=nbformat.read(f,4); n=0
for c in nb.cells:
    for a,b in (('p = 0.057 to 0.091','p = 0.0545 to 0.0837'),("64 bit is kept because fewer voxels are tied in it and because it gives the outcome that both verification rounds gave, so a full reproduction would rest on how one voxel's tie is broken.","64 bit is kept because runs on two instruction sets differed in fewer participants with it (not run here). The choice was made after both values were known. A full reproduction would rest on how one tie is broken.")):
        if c.cell_type=='markdown' and a in c.source: c.source=c.source.replace(a,b); n+=1
nbformat.write(nb,f)
p='attempts/mcguire-2014-01.yaml'; D=yaml.safe_load(open(p))
o=next(o for o in D['outcomes'] if o['claim']=='figs5-ppi-matched'); assert 'p = 0.057 to 0.091' in o['notes']; o['notes']=o['notes'].replace('p = 0.057 to 0.091','p = 0.0545 to 0.0837')
open(p,'w').write(yaml.safe_dump(D,sort_keys=False,allow_unicode=True,width=100)); print(n)
# merge new text with run3 outputs, for the number check
import os
r=nbformat.read(os.environ['TMPDIR']+'/run3.ipynb',4)
assert len(r.cells)==len(nb.cells) and all(a.source==b.source for a,b in zip(r.cells,nb.cells) if a.cell_type=='code')
for a,b in zip(r.cells,nb.cells): a.source=b.source
nbformat.write(r,os.environ['TMPDIR']+'/merged.ipynb')
E
python3 $TMPDIR/t/nums.py $TMPDIR/merged.ipynb | sed -n '/CELL 53/,$p'; grep -n "—\|[Rr]ather" attempts/mcguire-2014-01.yaml entries/mcguire-2014/*.{md,py,ipynb}; date -u
```

```
2
CELL 53 
    0.975 <the rate doubled gives 0.974, just under the 0.975 that the cr>
CELL 70 
    0.058 <ft insula has 57 voxels and a corrected p of 0.058 (printed un>
CELL 73 
    0.24 <t the DMFC peak has 20 voxels (corrected p = 0.24) and the on>
    0.47 <0.24) and the one at the left insula 10 (p = 0.47), as printe>
CELL 76 
    0.10 <38 voxels and do not survive correction (p = 0.10 to 0.25, pr>
    0.25 <s and do not survive correction (p = 0.10 to 0.25, printed un>
CELL 103 
    0.10 <nted correlation of CPP and RU (0.022, paper 0.10). BLOCK fit>
CELL 114 
    0.48 <h LSS the other two HRFs agree (parietal p = 0.48 and 0.49, c>
    0.49 < other two HRFs agree (parietal p = 0.48 and 0.49, cerebellum>
    0.102 <etal p = 0.48 and 0.49, cerebellum 0.071 and 0.102, printed un>
CELL 132 
    0.0072 < the spheres by a tenth of a voxel gives p = 0.0072 to 0.0087 f>
    0.0087 <es by a tenth of a voxel gives p = 0.0072 to 0.0087 for left pa>
[... 17 more lines not kept]
```

**Agent**

All the numbers are backed by the output; the ones listed are only printed in another cell. Only text changed since the last run, so this final run also tests repeatability.

**Agent calls Bash**

```bash
python tools/entry.py all entries/mcguire-2014 2>&1 | tail -4; date -u
python3 - <<'E'
import nbformat,os,re,yaml
a=nbformat.read(os.environ['TMPDIR']+'/merged.ipynb',4); b=nbformat.read('executed/mcguire-2014/reproduce_mcguire_2014.ipynb',4)
t=lambda c:[re.sub(r'\s+',' ',"".join((x.get('text') or x.get('data',{}).get('text/plain','')) for x in c.get('outputs',[])))]
for i,(x,y) in enumerate(zip(a.cells,b.cells)):
    assert x.source==y.source
    if t(x)!=t(y): print('differs',i,y.source[:60].replace('\n',' '))
txt="".join(t(b.cells[-1])); print(txt[-120:])
D=yaml.safe_load(open('attempts/mcguire-2014-01.yaml')); O=dict(re.findall(r'--> ([\w-]+): (\w+)'," ".join(t(c)[0] for c in b.cells)))
print('record vs code mismatches:',[(o['claim'],o['outcome'],O.get(o['claim'])) for o in D['outcomes'] if o['outcome']!='blocked' and O.get(o['claim'])!=o['outcome']],len(O))
print('tags ok:',all(any(o['output'] in c.metadata.get('tags',[]) for c in b.cells) for o in D['outcomes']+[f for f in D['findings'] if f.get('output')]))
E
python3 $TMPDIR/t/nums.py executed/mcguire-2014/reproduce_mcguire_2014.ipynb | grep '!!'; python3 tools/entry.py check entries/mcguire-2014; rm -rf entries/mcguire-2014/__pycache__; git status --short | grep -v '^??'; git diff entries/mcguire-2014/README.md | grep '^[+-]'
```

```
Installed kernelspec registry-mcguire-2014 in executed/mcguire-2014/.venv/share/jupyter/kernels/registry-mcguire-2014
0 error(s)
pass  reproduce_mcguire_2014.ipynb  (2390 s)
Fri Jan  1 10:59:49 UTC 2027
differs 55 mask0 = prep.on_grid(tm["mask"], tm["affine"]) > 0 print("br
differs 153 print(pd.Series(OUT, name="outcome").to_string()); print(pd.
r-size partially_reproduced {'reproduced': 24, 'partially_reproduced': 11, 'not_reproduced': 4} total run time 39.7 min 
record vs code mismatches: [] 39
tags ok: True
0 error(s)
 M attempts/mcguire-2014-01.yaml
 M entries/mcguire-2014/README.md
 M entries/mcguire-2014/prep.py
 M entries/mcguire-2014/reproduce_mcguire_2014.ipynb
--- a/entries/mcguire-2014/README.md
+++ b/entries/mcguire-2014/README.md
-| Residual learning-rate effects are weakly present in the common regions; coefficients tend to be positive, and only the left parietal cluster is significant after correction. | Reproduced |
+| Residual learning-rate effects are weakly present in the common regions; coefficients tend to be positive, and only the left parietal cluster is significant after correction. | Partially reproduced |
-preprocessing steps are done with other software, listed in `prep.py`. The attempt record, with the
+preprocessing steps are done with other software, listed in `prep.py`. NumPy, OpenBLAS and Numba are held to one instruction set (AVX2), which the
[... 3 more lines not kept]
```

**Agent**

I've answered every point in the round 2 report except one: there is still no comparison with FSL or AFNI. The entry was re-run from clean and passes in 40 minutes. The printed outcome now matches the record for all 39 tested claims, and the entry check gives 0 errors. Nothing is committed.

## Outcomes
The tally is 24 reproduced, 11 partially reproduced, 4 not reproduced and 3 blocked.

- **`fig6b-residual-in-common-rois`: reproduced to partially reproduced**, as the verifier asked. Left parietal has p = 0.0078 against a threshold of 0.0071.
- No other outcome changed, and I propose no changes, so no third round is needed.

## Why the text and the notebook disagreed
- **Cause:** NumPy picks its instructions from the processor, and rounding then decided a near tie in one participant's fieldmap (tq315), at the edge of the left parietal region. Depending on the machine, p came out as 0.0078 or 0.0070.
- **Fix:** `prep.py` now uses one instruction set (AVX2) everywhere and computes the fieldmap phase in 64-bit.
- **Check:** two full runs on this machine gave identical outputs apart from run times. I could not test a second type of processor.
- **Please note:** I chose 64-bit after seeing both p values. A new cell shows that putting that one participant back in 32-bit gives p = 0.0070 and would count as a full reproduction. The record says both.

## Corrected or added
- **Numbers:** every number in the conclusions, Summary and notes was checked against the new run, including the region counts for `common-rois-bold-model-fit`.
- **Three-way overlap:** the text now says that, without cluster correction, it reaches the threshold only in DMFC and the insulae (besides the two parietal regions, which survive correction).
- **HRF wording:** the sentence about two claims resting on different HRFs is corrected.
- **`figs4-common-rois-beyond-error-size`:** its open method choices are now stated as an assumption.
- **Findings 3 and 6:** their cells now print the missing evidence, and finding 6 also names the cell that shows the visual response.
- **Round 1 replies:** those quoting old numbers are updated.
- **Round 2:** recorded for all 42 claims. No finding is rated `critical`, so there were none to review.

## Not done
- **FSL and AFNI comparison:** neither can be installed in the locked environment, so they remain a possible reason for the missing weak clusters.
- **Questions for a reader:** none added, because the verifier found no misreading in the claims file.

## End of run

53 turns, 199 minutes, $5.39 at API prices, result: success.
