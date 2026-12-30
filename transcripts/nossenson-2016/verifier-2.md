# nossenson-2016 · verifier-2 · run 51729378797

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  find . -type f -not -path './.claude/*' | xargs ls -la; cat round-1-report.md; for f in README.md *.y*ml *.json; do [ -f "$f" ] && echo "=== $f" && cat "$f"; done
```

```
<persisted-output>
Output too large (107.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/9e1f527c-4c86-4b36-be6b-b7566d4799be/tool-results/b35z1e1xs.txt

Preview (first 2KB):
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 25 05:08 ./.bash_profile
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 25 05:08 ./.bashrc
-rw-r--r-- 1 runner runner        0 Dec 25 05:53 ./.env
-rw-r--r-- 1 runner runner        0 Dec 25 05:53 ./.env.development
-rw-r--r-- 1 runner runner        0 Dec 25 05:53 ./.env.development.local
-rw-r--r-- 1 runner runner        0 Dec 25 05:53 ./.env.local
-rw-r--r-- 1 runner runner        0 Dec 25 05:53 ./.env.production
-rw-r--r-- 1 runner runner        0 Dec 25 05:53 ./.env.production.local
-rw-r--r-- 1 runner runner        0 Dec 25 05:53 ./.env.test
-rw-r--r-- 1 runner runner        0 Dec 25 05:53 ./.env.test.local
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 25 05:08 ./.gitconfig
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 25 05:08 ./.github
-rw-r--r-- 1 runner runner        0 Dec 25 05:53 ./.gitmodules
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 25 05:08 ./.idea
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 25 05:08 ./.mcp.json
-rw-r--r-- 1 runner runner        0 Dec 25 05:53 ./.npmrc
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cd  find . -type f -size +0 | grep -v .claude | xargs ls -la | tail -15; wc -c round-1-report.md; cat round-1-report.md README.md
```

```
-rw-r--r-- 1 runner runner    4687 Dec 25 05:40 ./README.md
-rw-r--r-- 1 runner runner   38747 Dec 25 05:40 ./mua.py
-rw-r--r-- 1 runner runner   50696 Dec 25 05:40 ./nossenson-2016-01.yaml
-rw-r--r-- 1 runner runner   41010 Dec 25 05:40 ./nossenson-2016.yaml
-rw-r--r-- 1 runner runner 1438373 Dec 25 05:53 ./paper/10.1016-j.neucom.2015.10.007.pdf
-rw-r--r-- 1 runner runner   84106 Dec 25 05:53 ./paper/10.1016-j.neucom.2015.10.007.txt
-rw-r--r-- 1 runner runner  138960 Dec 25 05:53 ./paper/bst-1.data-description.txt
-rw-r--r-- 1 runner runner 1707347 Dec 25 05:40 ./reproduce_nossenson_2016.ipynb
-rw-r--r-- 1 runner runner   11216 Dec 25 05:40 ./round-1-report.md
11216 round-1-report.md
## A. Outcomes

The claims file has 25 claims. The notebook tests all 25 and blocks none. My outcomes are 18 reproduced, 5 partially reproduced, 2 not reproduced and 0 blocked.

"Code's gains" means the notebook's main runs (`clean`, `raw`). "Exact gains" means its `exact` variant.

| Claim | Outcome | Reason |
|---|---|---|
| outliers-in-13-of-20-files | not_reproduced | 19 of 20 recordings have a sample above 6 SD under both SD readings, against 13 ± 1.3 (cell 14). File 15, which should be clean, has one at 6.2 SD. Thirteen is reached only with post hoc rules (at least 3 samples, or above 8 SD). |
| fig4-wider-histogram-during-stimulus | reproduced | The SD is larger during the stimulus in 20 of 20 under all four readings, with ratios of 1.08 to 1.49 (cell 16). |
[... 142 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "nossenson-2016-01.yaml"
}
```

```
1	schema_version: 3
2	id: nossenson-2016-01
3	datasets:
4	- archive: crcns
5	  id: bst-1
6	  version: unversioned
7	  doi: 10.6080/K0HT2M77
8	  relation: primary
9	paper: doi:10.1016/j.neucom.2015.10.007
10	date: 2026-12-22
11	entry: nossenson-2016
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 731 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "nossenson-2016.yaml"
}
```

```
1	# Claims for Nossenson, Magal & Messer (2016), "Detection of stimuli from multi-neuron activity:
2	# Empirical study and theoretical implications", Neurocomputing; data in CRCNS:bst-1.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
4	# protocol as stated in docs/protocol.md.
5	#
6	# Text read: the version of record (main text with Methods, from the PDF supplied under paper/;
7	# Figures 3, 5, 6, 7, 8 and 9 were read on the PDF pages). The supplement is not a file of its own
8	# under paper/. Its text (preprint dated 2015-11-07) is reproduced in the archive's documentation,
9	# paper/bst-1.data-description.txt, and was read there, as the paper's supplement: its legends and
10	# its Table 1. Its figures were not available as images, so no value or curve was read from them.
11	# Every quote is from the main text. The main text cites "Appendix B.5" (ROC curves) and "Appendix C"
12	# (stimulus timing); in the supplement as read these are its Figure 5 and its Table 1.
13	#
14	# Code: the main text links none. The archive's documentation says that the detector code is
15	# distributed with the data (MUA_detector_code.zip, top script
16	# MUA_real_data_detection_carmen_test_bench.m). It was NOT read, because it is one of the dataset's
17	# files, which a reader does not open. A detail called open below is open in the paper; that code
18	# may settle it, and the protocol then says to follow it where the Methods are silent.
19	#
20	# The data the paper used: 20 multi-unit recordings from the inferior colliculus and pontine
[... 485 more lines not kept]
```

**Agent calls Bash**

```bash
cd  mkdir -p $TMPDIR; cat > $TMPDIR/d.py <<'E'
import json,sys
nb=json.load(open('reproduce_nossenson_2016.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"\n##### CELL {i} [{c['cell_type']}] {c.get('metadata',{}).get('tags','')} {c.get('id','')}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        d=o.get('data',{})
        t=o.get('text') or d.get('text/plain') or ''
        if 'ename' in o: t=o['ename']+o['evalue']
        print('--- OUT', o.get('metadata',''), [k for k in d]); print(''.join(t))
E
python3 -I $TMPDIR/d.py > $TMPDIR/nb.txt; wc $TMPDIR/nb.txt; echo $TMPDIR; grep -n '##### CELL' $TMPDIR/nb.txt
```

```
1859  24225 170063 /tmp/claude-1001/nb.txt
/tmp/claude-1001
2:##### CELL 0 [markdown]  c000
70:##### CELL 1 [code]  c001
91:##### CELL 2 [markdown]  c002
94:##### CELL 3 [code] ['sanity'] c003
175:##### CELL 4 [markdown]  c004
178:##### CELL 5 [code] ['finding-stimulus-channel'] c005
208:##### CELL 6 [code] ['finding-channels-and-rates'] c006
226:##### CELL 7 [code] ['finding-voltage-scale'] c007
240:##### CELL 8 [code] ['finding-animals'] c008
248:##### CELL 9 [markdown]  c009
265:##### CELL 10 [code]  c009a
341:##### CELL 11 [code]  c010
348:##### CELL 12 [code]  c011
403:##### CELL 13 [markdown]  c012
406:##### CELL 14 [markdown]  c013
417:##### CELL 15 [code] ['claim:outliers-in-13-of-20-files'] c014
456:##### CELL 16 [markdown]  c015
459:##### CELL 17 [markdown]  c016
[... 74 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,248p /tmp/claude-1001/nb.txt | cut -c1-2500
```

```
##### CELL 0 [markdown]  c000
# Detecting stimuli from multi-neuron activity: Nossenson, Magal & Messer (2016) on CRCNS bst-1

**Paper.** Nossenson N, Magal A, Messer H (2016). Detection of stimuli from multi-neuron activity: Empirical study and theoretical implications. *Neurocomputing*. [doi:10.1016/j.neucom.2015.10.007](https://doi.org/10.1016/j.neucom.2015.10.007)

**Dataset.** [CRCNS bst-1](https://crcns.org/data-sets/brainstem/bst-1), [doi:10.6080/K0HT2M77](https://doi.org/10.6080/K0HT2M77), recorded as `crcns:bst-1/unversioned`. It holds 20 recordings of multi-unit activity from the inferior colliculus and pontine nucleus of anesthetized rats that heard bursts of white noise.

**Why this version.** CRCNS publishes one copy of this dataset and gives it no version number, and the paper cites none. The copy is identified by the MD5 of each file in the archive's `checksums.md5`; the data check computes the MD5 of every recording it reads, compares it with that list and prints it. The files are streamed from the archive's public bucket and nothing is saved to disk.

**Text the claims were read from.** The version of record with its Methods, and the supplement as reproduced in the dataset's documentation (`claims/nossenson-2016.yaml`). Where both are silent on a method, this notebook follows the authors' code, which is one of the dataset's files (`MUA_detector_code.zip`). M1 to M6 below are the shared methods at the head of the claims file; `mua.py` gives the source of each choice.

**What is compared.** A *model based detector* (a bank of Kalman filters giving the log likelihood ratio of a response to the stimulus) and three *energy detectors* (the squared voltage through a leaky integrator with memory Tmemory, a fraction of the stimulus duration Ts). Each is thresholded. PD is the share of stimulus time it flags and PFA the share of stimulus-free time.

MD5 of the recordings read, from `checksums.md5`:

| File | MD5 |
|---|---|
| `data/MUA_file_1.mat` | `1c4dd7f3
[... 229 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 248,600p /tmp/claude-1001/nb.txt | cut -c1-2500
```

```
##### CELL 9 [markdown]  c009
## Fits and detectors

Every recording goes through two stages (`mua.stage1`, `mua.stage2`), in parallel. The runs are:

- `clean`: outliers removed at six SD taken over all stimuli (M2, reading a). `clean10`: six SD over the first 10 stimuli (reading b), where that selects other samples.
- `raw`: no removal anywhere, the fit included.
- `approx` and `approx_raw`: as `clean` and `raw`, with the Kalman gains of the authors' code. They leave out files 10 to 12, which hold much of the computation.
- `code`: the authors' own pipeline (their filters, durations, gains, and five SD of the steady response), on files 1, 5 and 15.
- Checks on files 5 and 15: `wide` also sets 5 ms on each side of an outlier to zero; `other` and `approx_other` use the fit from the start that reached the lower likelihood.

**The gains.** The criterion asks for Kalman filters "with the covariance of the fitted model", and the paper says that the model's parameters completely determine them (section 2.2.1). In that model one noise drives both the filter's state and the sample. The authors' code drops the covariance between the two (`MUA_parameter_estimation_carmen.m`, lines 511 to 536, printed below: the state noise `B_k` and the sample noise `D_k` enter apart). Where the Methods and the code disagree, the Methods come first, so the main runs keep that covariance, for every claim, and the code's gains are a variant shown beside them. The fit maximizes the likelihood of the full model in both, so in the variant the fit and the detector do not hold quite the same model.

**Assumption, used by every claim on the model based detector.** The paper does not give the detector's register range or onset prior; those of the authors' code are used (`MUA_detector.m`, `MUA_real_data_detection_carmen_test_bench.m`, printed below).

**Assumption, the fit.** The paper asks for the maximum of the likelihood by a gradient search, and gives no bounds, starts or spectral settings. The li
[... 337 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 600,985p /tmp/claude-1001/nb.txt | cut -c1-2500
```

```
<persisted-output>
Output too large (31.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/9e1f527c-4c86-4b36-be6b-b7566d4799be/tool-results/b1szi1lay.txt

Preview (first 2KB):
##### CELL 22 [markdown]  c021
**Result: reproduced, on an assumption.** In all 20 recordings, and under all four readings, at least 91% of each histogram's area lies under the Gaussian of the same mean and variance. This rests on an assumed limit of 90%, which is lenient: a Laplace distribution scores 0.86 and fails, but a t distribution with 5 degrees of freedom scores 0.91 and passes. At 95% file 20 fails and 19 of 20 pass; a t distribution with 10 degrees of freedom scores 0.96. The tails are heavier than Gaussian where outliers are kept, and in file 20 also without them (excess kurtosis 2.4 during the stimulus and 2.5 outside it).

##### CELL 23 [markdown]  c022
## Mean response near zero, falling as 1/sqrt(n)

`mean-response-near-zero`

> The stimulus-aligned mean of the multi-unit response is close to zero and approaches zero as more responses are averaged, at the rate expected for averaging noise.
>
> "The empirical mean of the multi-unit response to stimulus was close to zero and it further approached zero as the number of waveform averages grew"
>
> (Results 3.1.2, paragraph 1; supplement Figure 3 (50 repetitions))

##### CELL 24 [code] ['claim:mean-response-near-zero'] c023
rows, grow = [], []
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 985,1360p /tmp/claude-1001/nb.txt | cut -c1-2500
```

**Agent calls Bash**

```bash
sed -n 1360,1636p /tmp/claude-1001/nb.txt | cut -c1-2500
```

**Agent calls Bash**

```bash
sed -n 1636,1860p /tmp/claude-1001/nb.txt | cut -c1-3500
```

```
<persisted-output>
Output too large (29.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/9e1f527c-4c86-4b36-be6b-b7566d4799be/tool-results/bgspx685s.txt

Preview (first 2KB):
##### CELL 70 [code]  c069
def better(k, run, part, rng_, mod="model"):
    """Whether the model based PD is above that of each energy detector, and where it is not."""
    c = D[k, run]["cmp"][part, mod, rng_]
    return all(v["ok"] for v in c.values()), c

##### CELL 71 [code] ['claim:fig9b-model-better-after-removal'] c070
for run in ("clean", "approx", "code", "wide", "other", "approx_other"):
    for part in ("a", "b"):
        for rng_ in ("all", "low"):
            ok, c = better(5, run, part, rng_)
            print(f"file 5 {run:14s} part {part} PFA {'0 to 1    ' if rng_ == 'all' else '0 to 0.015'}: higher at every PFA {ok}; " + "; ".join(f"{q}: least difference {v['min']:+.5f}, not above on {v['share']:.1%}" + (f" (below within PFA {v['below'][0]:.3f} to {v['below'][1]:.3f})" if v["below"] else "") for q, v in c.items()))
raw_e = {q: float((D[5, "clean"]["grid"]["a"]["model"] - D[5, "raw"]["grid"]["a"][q])[g][1:].min()) for q in D[5, "raw"]["names"]}
print("variant, energy detectors on the raw signal, PFA up to 0.015, least difference:", {q: round(v, 4) for q, v in raw_e.items()})
fig, ax = plt.subplots(1, 2, figsize=(10, 3.6), sharey=True, layout="constrained")
for a, run, t in zip(ax, ("raw", "clean"), ("before outlier removal", "after outlier removal")):
[... 7 more lines not kept]
```

```
<persisted-output>
Output too large (34.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/9e1f527c-4c86-4b36-be6b-b7566d4799be/tool-results/b6xn3wof9.txt

Preview (first 2KB):
##### CELL 45 [markdown]  c044
## Likelihood ratio drops sharply at offset

`fig6b-likelihood-ratio-drops-at-offset`

> When the stimulus stops, the likelihood ratio falls sharply below its baseline, whereas the energy statistics fall more slowly, and less steeply the longer the integration time.
>
> "When the stimulus stops, the true likelihood ratio de clines sharply below the baseline level, whereas the decline of the energy test statistic ... is generally slower and it becomes less steep as the integration time grows"
>
> (Results 3.1.3, paragraph 2; Figure 6b (file 15))

##### CELL 46 [code] ['claim:fig6b-likelihood-ratio-drops-at-offset'] c045
for run in MEAN15:
    pre, M, _, n = MEAN15[run]
    half, slope = {}, {}
    for q, m in M.items():
[... 11 more lines not kept]
```

```
##### CELL 82 [markdown]  c081
## The gap is large only at very low PFA

`gap-large-only-at-low-false-alarm`

> Across recordings the advantage of the model based detector is substantial mainly at very low false alarm probabilities, and the energy detector is close to optimal at moderate and high ones.
>
> "also show that the performance gap in favor of the optimal detector is substantial mainly in very low probabilities of false alarm. Thus, in moderate to high probabilities of false alarm, the energy detector is close to optimum"
>
> (Introduction, last paragraph but one; Discussion 4.1 and 4.2; supplement Figure 5)

##### CELL 83 [code] ['claim:gap-large-only-at-low-false-alarm'] c082
def gaps(run, part, best):
    out = {}
    for k in mua.FILES:
        if (k, run) not in D: continue
        o = D[k, run]; G = o["grid"][part]; e = np.max([G[q] for q in o["names"]], 0) if best == "each PFA" else G[o["names"][1]]
        df = G["model"] - e; hi = mua.PFA_GRID >= .01
        out[k] = {**{x: float(np.interp(x, mua.PFA_GRID, df)) for x in (mua.LOW, .01, .1, .5)}, "largest from 0.01": float(df[hi].max())}
    return pd.DataFrame(out).T
[... 203 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 625,775p /tmp/claude-1001/nb.txt | cut -c1-2500
```

```
for sig in ("raw", "clean"):
    q = mr[mr.signal == sig]
    for a in ("SD", "peak"):
        for r, e in (("first", "expected"), ("all", "expected all")):
            ok = (q[f"{a} {r}"] / q[e] - 1).abs() <= .1
            print(f"{sig:5s} {a:4s} {r:5s}: within 10% of 1/sqrt(n) in {ok.sum()} of 20 (outside: {q.file[~ok].tolist()}); falls at every step in {q[a + ' falls'].sum()} of 20; "
                  f"median ratio times sqrt(n) {np.median(q[f'{a} {r}'] / q[e]):.3f}")
--- OUT  []
Amplitude of the mean over the raw amplitude (0 to 0.8 s)
 file signal  n first  expected  SD first  peak first  n all  expected all  SD all  peak all  SD falls  peak falls
    1    raw       50     0.141     0.141       0.114     56         0.134   0.134     0.103      True        True
    1  clean       50     0.141     0.141       0.124     56         0.134   0.134     0.112      True        True
    2    raw       43     0.152     0.152       0.153     43         0.152   0.152     0.153      True        True
    2  clean       43     0.152     0.153       0.161     43         0.152   0.153     0.161      True        True
    3    raw       50     0.141     0.141       0.116     60         0.129   0.129     0.124      True        True
    3  clean       50     0.141     0.141       0.116     60         0.129   0.129     0.124      True        True
    4    raw       50     0.141     0.143       0.167     60         0.129   0.131     0.150      True       False
    4  clean       50     0.141     0.143       0.167     60         0.129   0.131     0.150      True       False
    5    raw       50     0.141     0.139       0.121     60         0.129   0.128     0.105      True        True
    5  clean       50     0.141     0.139       0.123     60         0.129   0.128     0.106      True        True
[... 131 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 775,925p /tmp/claude-1001/nb.txt | cut -c1-2500
```

```
##### CELL 32 [markdown]  c031
## The fitted model matches the variance curve

`fig5-model-fits-variance`

> The time course of the response variance is consistent with the prediction of the authors' two-state neuron population model.
>
> "Observe that the response-variance is consistent with the prediction of the model by Nossenson & Messer (2010, 2011)"
>
> (Results 3.1.2, paragraph 2; Figure 5 (file 5); supplement Figure 4 (all files))

##### CELL 33 [code] ['claim:fig5-model-fits-variance'] c032
ml = pd.DataFrame({k: S[k]["refined"] for k in mua.FILES}).T
ml = ml.div(ml.base, axis=0)
for name, t in (("least squares", levels("clean", 1)), ("maximum likelihood", ml)):
    print(f"{name}: peak > steady > before in {((t.peak > t.steady) & (t.steady > 1)).sum()} of 20; minimum after offset below the level before in {(t.low < 1).sum()} of 20")
e = levels("clean", 0)
print("Empirical curve: peak and plateau in", int(((e.peak > e.steady) & (e.steady > 1)).sum()), ", undershoot and return in", int(under["clean"].sum()), "of 20")
r2 = {k: 1 - np.mean((S[k]["curves"]["emp"][20:] - S[k]["curves"]["fit"][20:])**2) / np.var(S[k]["curves"]["emp"][20:]) for k in mua.FILES}
print("Residual of the fit (rms over the level without stimulus):", fits["residual/off"].min().round(2), "to", fits["residual/off"].max().round(2))
[... 131 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 925,1086p /tmp/claude-1001/nb.txt | cut -c1-2500
```

```
##### CELL 42 [markdown]  c041
## Shapes of the averaged statistics after onset

`fig6b-shapes-after-onset`

> All four statistics rise sharply at stimulus onset; the likelihood ratio then stays elevated, while the energy statistic with the shortest memory follows the variance, with emphasized stimulus edges, and its transient becomes longer and smoother as the memory grows.
>
> "The energy test statistic of the energy detector with the shortest memory is similar to the empiri ... cal variance and it exhibits an emphasized response to stimuli edges ... (Tmemory) grows, the transient response of the energy statistic due to stimuli edges ... becomes longer and smother"
>
> (Results 3.1.3, paragraph 2; Figure 6b (file 15))

##### CELL 43 [code] ['claim:fig6b-shapes-after-onset'] c042
fs15, Ns15 = S[15]["fs"], S[15]["Ns"]
MEAN15 = {}
for run in ("clean", "raw", "approx"):
    pre, A = aligned(D[15, run]); MEAN15[run] = (pre, {q: a.mean(0) for q, a in A.items()}, {q: a.std(0) for q, a in A.items()}, len(A["model"]))
    print(f"file 15, {run}, mean of {len(A['model'])} responses, time from the delayed onset")
    tmax = {}
    for q, m in MEAN15[run][1].items():
        base, sd = m[:pre].mean(), m[pre:pre + Ns15]
[... 141 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1086,1240p /tmp/claude-1001/nb.txt | cut -c1-2500
```

```
##### CELL 51 [markdown]  c050
## Energy detector Ts/8: 90% detection at PFA 0.007

`fig7a-energy-detector-90-percent`

> In file 15 the first energy detector to reach 90% detection is the one with the intermediate integration time (Ts/8), at a false alarm probability of 0.007.
>
> "to cross this detection probability is the detector with the intermediate integration time (Tmemory = Ts/8), and it reaches 90% detection probability at a false alarm probabil ity of 0.007"
>
> (Results 3.2.1, paragraph 2; Figure 7a (file 15))

##### CELL 52 [code] ['claim:fig7a-energy-detector-90-percent'] c051
for run in ("raw", "clean", "code"):
    for part in ("a", "b", "code"):
        r = D[15, run]["pfa90"][part]
        print(f"  {run:5s} part {part:4s}:", {q: round(r[q][0], 5) for q in D[15, run]["names"]}, "first:", min(D[15, run]["names"], key=lambda q: r[q][0]))
--- OUT  []
  raw   part a   : {'Ts/32': 0.02156, 'Ts/8': 0.00752, 'Ts/2': 0.08136} first: Ts/8
  raw   part b   : {'Ts/32': 0.0216, 'Ts/8': 0.00768, 'Ts/2': 0.08627} first: Ts/8
  raw   part code: {'Ts/32': 0.02154, 'Ts/8': 0.00754, 'Ts/2': 0.08165} first: Ts/8
[... 133 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1240,1366p /tmp/claude-1001/nb.txt | cut -c1-2500
```

**Agent calls Bash**

```bash
sed -n 1384,1484p /tmp/claude-1001/nb.txt | cut -c1-2500
```

**Agent calls Bash**

```bash
sed -n 1484,1636p /tmp/claude-1001/nb.txt | cut -c1-2500
```

```
##### CELL 63 [markdown]  c062
## With outliers, energy detectors win at low PFA

`fig9a-energy-better-with-outliers`

> In file 5, before outlier removal, the model based detector no longer outperforms at very low false alarm probabilities, and the energy detectors with Ts/32 and Ts/8 do better there.
>
> "Note that in the presence of outlier, the optimal detector no longer outperforms the energy detector at very low probabilities of false alarm and the energy detectors with Tmemory = {Ts/32, Ts/8} perform better at these operating points"
>
> (Results 3.2.2, The effect of outliers; Figure 9a (file 5))

##### CELL 64 [code] ['claim:fig9a-energy-better-with-outliers'] c063
for run, part in ((r, p) for r in ("raw", "approx_raw") for p in ("a", "b")):
    print(f"-- {run}")
    o = D[5, run]; M_ = o["M"][part]; low = o["low"][part]; k5 = int(.005 * M_)
    both = (low["Ts/32"][:k5] > low["model"][:k5]) & (low["Ts/8"][:k5] > low["model"][:k5]); idx = np.flatnonzero(both)
    print(f"part {part}: both energy detectors above the model based one for PFA {idx[0] / M_:.5f} to {idx[-1] / M_:.5f} ({both.mean():.0%} of 0 to 0.005)" if len(idx) else f"part {part}: never both")
    for q in o["names"]:
        ab = np.flatnonzero(low[q] > low["model"]); print(f"    {q}: above the model based detector up to PFA {ab[-1] / M_:.5f}, by at most {float((low[q] - low['model']).max()):.3f}" if len(ab) else f"    {q}: never above")
    print("    PD at PFA", {x: {q: round(float(low[q][int(x * M_)]), 3) for q in low if q != "model_nd1"} for x in (.001, .002, .003, .004, .005, .006, .01)})
[... 105 more lines not kept]
```

```
##### CELL 77 [code] ['claim:outlier-removal-restores-roc'] c076
def low_table(run, part="a"):
    return pd.DataFrame({k: {"better": better(k, run, part, "low")[0], "least difference": min(v["min"] for v in better(k, run, part, "low")[1].values()),
                             "share not above": max(v["share"] for v in better(k, run, part, "low")[1].values())} for k in OUT if (k, run) in D}).T
c_, r_ = low_table("clean"), low_table("raw")
print(pd.concat({"after removal": c_, "without removal": r_}, axis=1).to_string())
for part in ("a", "b"):
    print(f"part {part}: model above all three over 0 to 0.015 after removal in {int(low_table('clean', part).better.sum())} of {len(OUT)}, without removal in {int(low_table('raw', part).better.sum())}")
print("order reversed at low PFA without removal:", [k for k in OUT if r_["least difference"][k] < 0], "; after removal:", [k for k in OUT if c_["least difference"][k] < 0])
print("higher everywhere only after removal:", [k for k in OUT if c_.better[k] and not r_.better[k]], "; only without it:", [k for k in OUT if r_.better[k] and not c_.better[k]])
print("after removal, never more than 0.01 below:", int((c_["least difference"] > -.01).sum()), "of", len(OUT))
for run in ("approx", "approx_raw"):
    t = low_table(run); print(f"variant {run}: above in {int(t.better.sum())} of {len(t)}; not in {[k for k in t.index if not t.better[k]]}")
def after_outlier(k, run, ms=20):
    ev = D[k, run]["alarms"][1]; n = sum(e["samples"] for e in ev)
    return n, sum(e["samples"] for e in ev if e["ms after outlier"] <= ms) / n if n else np.nan
print("\nFalse alarm samples at the threshold of 90% detection, and the share in stretches that begin within 20 ms after a removed outlier")
print(pd.DataFrame({k: {"exact gains, samples": after_outlier(k, "clean")[0], "share": after_outlier(k, "clean")[1], **({"code's gains, samples": after_outlier(k, "approx")[0], "share ": after_outlier(k, "approx")[1]} if (k, "approx") in D else {})} for k in OUT}
[... 133 more lines not kept]
```

```
file 5 clean          part b PFA 0 to 1    : higher at every PFA False; Ts/32: least difference -0.51690, not above on 0.3% (below within PFA 0.000 to 0.003); Ts/8: least difference -0.60288, not above on 0.9% (below within PFA 0.000 to 0.544); Ts/2: least difference -0.05177, not above on 0.2% (below within PFA 0.000 to 0.002)
file 5 clean          part b PFA 0 to 0.015: higher at every PFA False; Ts/32: least difference -0.51690, not above on 21.2% (below within PFA 0.000 to 0.003); Ts/8: least difference -0.60288, not above on 22.7% (below within PFA 0.000 to 0.003); Ts/2: least difference -0.05177, not above on 13.8% (below within PFA 0.000 to 0.002)
file 5 approx         part a PFA 0 to 1    : higher at every PFA False; Ts/32: least difference -0.00025, not above on 8.9% (below within PFA 0.616 to 0.705); Ts/8: least difference -0.00031, not above on 8.9% (below within PFA 0.463 to 0.551); Ts/2: least difference +0.00000, not above on 0.0%
file 5 approx         part a PFA 0 to 0.015: higher at every PFA True; Ts/32: least difference +0.14886, not above on 0.0%; Ts/8: least difference +0.01168, not above on 0.0%; Ts/2: least difference +0.45414, not above on 0.0%
file 5 approx         part b PFA 0 to 1    : higher at every PFA False; Ts/32: least difference -0.00019, not above on 13.0% (below within PFA 0.505 to 0.660); Ts/8: least difference -0.00040, not above on 12.2% (below within PFA 0.435 to 0.557); Ts/2: least difference +0.00000, not above on 0.0%
file 5 approx         part b PFA 0 to 0.015: higher at every PFA True; Ts/32: least difference +0.13972, not above on 0.0%; Ts/8: least difference +0.01139, not above on 0.0%; Ts/2: least difference +0.45804, not above on 0.0%
file 5 code           part a PFA 0 to 1    : higher at every PFA False; Ts/32: least difference -0.00042, not above on 35.2% (below within PFA 0.512 to 0.867); Ts/8: least difference -0.00072, not above on 35.5% (below within PFA 0.349 to 0.852); Ts/2: least difference +0.00000, not above
[... 93 more lines not kept]
```

**Agent**

The re-executed outputs differ from the conclusions in several places. In file 5 this reverses a claim, so I'm checking the exact lines and the fitting code for the cause.

**Agent calls Bash**

```bash
sed -n 1380,1384p /tmp/claude-1001/nb.txt; cd  python3 -I - <<'E'
import json
nb=json.load(open('reproduce_nossenson_2016.ipynb'));print(nb['metadata']);print([c.get('execution_count') for c in nb['cells'] if c['cell_type']=='code'])
for i,c in enumerate(nb['cells']):
  for o in c.get('outputs',[]):
    if o['output_type'] not in('stream','display_data'):print(i,o['output_type'])
E
sed -n 1,330p mua.py
```

```
ax[0].set_ylabel("detection probability"); ax[1].legend(loc="lower right"); plt.show()
--- OUT  []
file 5 clean          part a PFA 0 to 1    : higher at every PFA False; Ts/32: least difference -0.45909, not above on 0.3% (below within PFA 0.000 to 0.003); Ts/8: least difference -0.51909, not above on 0.3% (below within PFA 0.000 to 0.003); Ts/2: least difference -0.03213, not above on 0.1% (below within PFA 0.000 to 0.001)
file 5 clean          part a PFA 0 to 0.015: higher at every PFA False; Ts/32: least difference -0.45909, not above on 16.7% (below within PFA 0.000 to 0.003); Ts/8: least difference -0.51909, not above on 17.4% (below within PFA 0.000 to 0.003); Ts/2: least difference -0.03213, not above on 9.9% (below within PFA 0.000 to 0.001)
file 5 clean          part b PFA 0 to 1    : higher at every PFA False; Ts/32: least difference -0.51690, not above on 0.3% (below within PFA 0.000 to 0.003); Ts/8: least difference -0.60288, not above on 0.9% (below within PFA 0.000 to 0.544); Ts/2: least difference -0.05177, not above on 0.2% (below within PFA 0.000 to 0.002)
{'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}, 'language_info': {'codemirror_mode': {'name': 'ipython', 'version': 3}, 'file_extension': '.py', 'mimetype': 'text/x-python', 'name': 'python', 'nbconvert_exporter': 'python', 'pygments_lexer': 'ipython3', 'version': '3.13.18'}}
[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36]
"""Loading and detectors for CRCNS bst-1, after Nossenson, Magal & Messer (2016).

Data: crcns:bst-1/unversioned (doi:10.6080/K0HT2M77), streamed from the public bucket.

Where each choice comes from ("paper" is doi:10.1016/j.neucom.2015.10.007; "supplement" is its
supplementary material; "code" is MUA_detector_code.zip, distributed with the data set; M1 to M6 are
the shared methods at the head of claims/nossenson-2016.yaml):

- Channel: third column of 
[... 321 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 330,700p mua.py
```

```
S = _step(P, ax, Bx, dx, an, Bn, dn, q0, sv2, K)
        if i > 50 and abs(S - old) < 1e-10 * S:
            break
        old = S
    z = np.zeros((12, ntr))
    E, V = np.empty((n, ntr)), np.empty(n)
    for t in range(n):
        V[t] = _step(P, ax, Bx, dx, an, Bn, dn, rate[t], sv2, K)
        for j in range(ntr):
            z0, z6 = z[0, j], z[6, j]
            e = R[j, t] - z0 - z6
            E[t, j] = e
            for i in range(5):
                z[i, j] = -ax[i] * z0 + z[i + 1, j] + K[i] * e
                z[i + 6, j] = -an[i] * z6 + z[i + 7, j] + K[i + 6] * e
            z[5, j] = -ax[5] * z0 + K[5] * e
            z[11, j] = -an[5] * z6 + K[11] * e
    return E, V


[... 352 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -i -E "channel 2|tetrode|channels|rat |rats|15 ?khz|volt|TiN|\.csv|stimulus duration|Tone" paper/bst-1.data-description.txt | cut -c1-260 | head -70; grep -n -i -E "13 files|20 files|six times|completely|7\.?5E|1\.178|77\.|15 ?kHz|60 stim|0\.035" paper/10.1016-j.neucom.2015.10.007.txt | cut -c1-300
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n 640,660p paper/10.1016-j.neucom.2015.10.007.txt; echo ----; sed -n 815,935p paper/10.1016-j.neucom.2015.10.007.txt; echo; sed -n 700,860p mua.py
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python3 -I - <<'E'
import re
try:
    import yaml
except ImportError: raise SystemExit('no yaml')
from collections import Counter
r=yaml.safe_load(open('nossenson-2016-01.yaml'));c=yaml.safe_load(open('nossenson-2016.yaml'))
ids=[x['id'] for x in c['claims']];print(len(ids),[o['claim'] for o in r['outcomes']]==ids)
print(Counter(o['outcome'] for o in r['outcomes']),sum(bool(o.get('assumed')) for o in r['outcomes']))
for i,f in enumerate(r['findings'],1):print(i,f['kind'],f.get('severity'),f.get('output'))
v=r['verifications'][0]['results'];print(len(v),[x['claim'] for x in v if not x['agrees']])
rep=open('round-1-report.md').read()
rows={m[0]:m[2].strip() for m in re.findall(r'^\| ([\w-]+) \| (\w+) \| (.*) \|$',rep,re.M)}
for x in v:
    if x['reason']!=rows.get(x['claim']):print('\nDIFF',x['claim'],'\n R:',x['reason'],'\n 1:',rows.get(x['claim']))
E
grep -n -i "energy detector\|0\.0035\|Ts/" paper/bst-1.data-description.txt | sed -n '1,5p'
```

Result: not kept, because it reads the paper's text.

**Agent**

Cell numbers are 0-based positions in the re-executed notebook, counting markdown cells. By the claims file and the attempt record there are 25 claims, with 16 stated as reproduced, 6 partially reproduced and 3 not reproduced. 10 outcomes are marked `assumed: true`.

**Main result: the text and the outputs come from different runs.** The conclusions, Summary, README and record quote detector numbers that the re-executed outputs do not show, and three stated outcomes fail on the printed numbers.
- The clearest case is the file 5 fit. The text says the other start's log likelihood is 35 lower. Cell 12 prints a difference of -0.00, with all four searches at the same value.
- That shared solution behaves like the one the text calls inferior: its PD at 1.178E-4 is 0.
- The likely cause is that the search ends in a different local maximum from run to run. The outputs cannot prove this. The record's response says the old search "differed between runs"; the new one appears to as well.

## 1. Outcomes and assumptions

| Claim | Stated | Agree? | Reason |
|---|---|---|---|
| outliers-in-13-of-20-files | not reproduced | yes | 19 of 20 (cell 15) |
| fig4-wider-histogram-during-stimulus | reproduced | yes | 20 of 20, four readings (cell 18) |
| fig4-gaussian-shape | reproduced, assumed | yes | Overlap at least 0.912 (cell 21). The 90% limit is stated and lenient, and now described so. |
| mean-response-near-zero | reproduced | yes | 20 of 20 by SD (cell 24) |
| fig5-variance-peak-and-plateau | reproduced | yes | 20 of 20 (cell 27) |
| fig5-variance-undershoot-after-offset | partial | yes | 12 of 20 in the data (cell 30) |
| fig5-model-fits-variance | partial | yes | The same 12 of 20 (cell 33) |
| fig6-energy-noise-falls-with-memory | reproduced, assumed | yes | 0.428 > 0.221 > 0.117 under (b) (cell 37). The criterion allows (b). |
| fig6-likelihood-ratio-flat-baseline | reproduced | yes | 0.025 against at least 0.071 under (b) (cell 40) |
| fig6b-shapes-after-onset | reproduced | yes | Cell 43 |
| fig6b-likelihood-ratio-drops-at-offset | reproduced | yes | Cell 46 |
| fig7a-model-detector-90-percent | reproduced, assumed | yes | 0 false alarm samples in parts a and b, from both starts (cell 49) |
| fig7a-energy-detector-90-percent | reproduced | yes | Ts/8 is first, at 0.0075 and 0.0077 (cell 52) |
| fig7-energy-near-optimal-from-one-percent | partial, assumed | yes | 0.0441 and 0.0443 against 0.044 (cell 55). The criterion defines no partial outcome, so the label is a judgment. It is fair for so small a miss. |
| fig7-long-memory-lags | reproduced | yes | 0.197 in part a (cell 58) |
| fig8-outlier-saturates-model-detector | reproduced | yes | 411 against 257 ms (cell 61) |
| fig9a-energy-better-with-outliers | reproduced | yes | Cell 64 |
| energy-detector-less-affected-by-outliers | reproduced, assumed | yes | Holds in file 5 (0.94 against at most 0.58). The median disagrees with the paper's gains (cell 67). |
| **fig9b-model-better-after-removal** | reproduced, assumed | **no: not reproduced** | With the main gains it is False in both parts and both ranges. Up to PFA 0.015 the model falls as much as 0.52 (a) and 0.60 (b) below Ts/8 (cell 71). Only the code's gains, the authors' pipeline and the `wide` check pass. |
| fig9b-detection-at-low-false-alarm | not reproduced, assumed | yes, but not on its numbers | The model PD is 0.0 in every part, not 0.596 (cell 74) |
| outlier-removal-restores-roc | not reproduced, assumed | yes | 8 of 19 (a) and 9 of 19 (b) (cell 77) |
| **model-better-in-19-of-20** | partial, assumed | **no: not reproduced** | The best main count is 10 of 20 (cell 80). Partial needs "most recordings", and 10 is not most. The code's gains give 12 of 17, which would be partial. |
| **gap-large-only-at-low-false-alarm** | partial, assumed | **no: not reproduced** | 9 of 20, where 19 are needed (cell 83). In part a the median lead at 1.178E-4 is -0.009, so the half about very low PFA fails. The criterion defines no partial outcome, which is the ground the author used for `outlier-removal-restores-roc`. |
| recording-1-mixed-result | partial | yes | Crossing at 0.63 (a) and 0.58 (b) with Ts/2 (cell 86) |
| recording-1-lower-performance | reproduced | yes | Cell 89 |

My tally on the printed outputs is 15 reproduced, 4 partially reproduced and 6 not reproduced.

**Assumptions**
- **Kalman gains:** stated and reasonable. The Methods come before the code, and the choice is applied to every claim.
- **Register range and prior from the code:** reasonable, and M6 allows it. Cell 9 says every claim on the model based detector uses it, but the record labels it ASSUMPTION for some of those claims and not for others.
- **Fit of highest likelihood:** stated and reasonable as a rule. The printed run does not bear it out for file 5, because the record itself reports a solution 35 higher.
- **PFA range 0 to 0.015, and file 5 as the recording meant:** both stated, and both allowed by the criteria.

**Claims file:** I found no misreading of the paper that changes an outcome. The limit of 0.044 comes from a value read off Figure 7a, so a miss of 0.0001 carries little weight.

## 2. Sentences the outputs do not support

**Conclusions and other notebook text.** The attempt record's notes repeat the "**Result:" errors except where marked.

| Cell | Quote | Printed |
|---|---|---|
| 13 (notebook only) | "the second stage moves it off that bound in all but file 11" | Files 5 and 11 both end at 0.01 (cell 12) |
| 13 (notebook only) | "file 19 ends with a large gradient" | File 19 ends at 19.9. The large ones are file 9 (2,961,062) and file 6 (180,114). |
| 41 | "with the code's gains it is 0.050" | 0.047 (cell 40) |
| 50 | "the PFA is 0.0015 (1506 samples, all but 10 of them in one event" | 0.0014, 1410 samples, all but 9 (cell 49) |
| 50 | "gives 10 false alarm samples, a PFA of 1.0E-5" | 6 samples, 6.0E-6 (a); 11 samples, 1.35E-5 (b) |
| 50 | "The authors' full pipeline gives 2.2E-5 (22 samples)" | 5.7E-4 (568 samples), about 26 times higher |
| 56 | "With the code's gains the largest difference is 0.031" | 0.032 (a), 0.031 (b) (cell 55) |
| 62 | "to 2666", "410 ms", "399 and 203 ms" | 2707, 411 ms, 398 and 203 ms (cell 61). Minor. |
| 65 | "by up to 0.62 and 0.63" | 0.62 and 0.62 (a), 0.64 and 0.64 (b) (cell 64). Minor. |
| 68 | "up to 0.95"; "0.09 for the model"; "0.44" | 0.94; 0.08; 0.45 (cell 67). Minor. |
| **72** | "above all three energy detectors at every PFA up to 0.015 ... by at least 0.012" | False in parts a and b (cell 71) |
| **72** | "Over all PFA it is also above everywhere when the part after the first 10 stimuli is scored"; "falls below Ts/32 by 0.0001 at PFA between 0.61 and 0.65" | Part b is False, by up to 0.60. In part a the deficit is 0.46 to Ts/32, below PFA 0.003. |
| **72** | "from the other start, whose log likelihood is 35 lower, the order is reversed" | Difference -0.00 (cell 12). Both starts are reversed. |
| **75** | "finds 0.596 ... over the whole recording they are 0.617 and 0.157"; "far above the energy detectors" | Model 0.0 in all parts, below Ts/32 (0.157 and 0.198) (cell 74) |
| 75 | "2099 of the 2119 false alarm samples ... begin 6 ms after" | 2903 of 2908, beginning 7 ms after |
| 75 | "gives 0.883 and 0.196"; "give 0.924 and 0.198" | 0.890 and 0.196; 0.928 and 0.198 |
| 78 | "in 9 of the 19 ... (10 after the first 10 stimuli)" | 8 and 9 (cell 77) |
| 78 | "restores the order in files 5, 7 and 17" | Files 7 and 17 only |
| 81 | "The highest count ... is 11 of 20"; the list of failing files | 10 of 20; file 5 also fails (cell 80) |
| 81 | "Over the whole recording the counts are 9 and 10"; "up to 0.75" | 9 and 9; 0.74 |
| 84 | "in 10 of 20 recordings, for both parts" | 9 of 20 in both (cell 83) |
| **84** | "the median lead is 0.063 (0.23 after the first 10 stimuli), and in 9 recordings the energy detector is ahead" | -0.009 (0.056); 10 recordings |
| 87 | "The code's gains put the last crossing with Ts/2 at 0.62 and 0.58" | 0.61 to 0.62, and 0.57 (cell 86). Minor. |
| 90 | "medians of 0.43"; "two other recordings share the zero" | 0.42; three others (cell 89) |

- The notes to `fig9b-detection-at-low-false-alarm` should add that the authors' full pipeline gives only 0.74 to 0.76 (cell 74), which is outside the tolerance.
- The record's `measured` values 0.5959 (fig9b) and 11 (19 of 20) are wrong; they are 0.0 and 10.
- The record's gap note says "no recording has more than 0.08 at 0.1" without a limit. The notebook prints this for part a only.

**Summary (cell 91)**
- "16 claims are reproduced, 6 partially and 3 are not" matches the record but not the outputs (section 1).
- In the gains table, the paper's-model column is wrong for four claims: `fig9b-model-better` "reproduced", "0.596 and 0.198", "9 of 19" as the part a count, and "at most 11 of 20". "10 of 20" for the gap is also wrong. The code's column has small errors (0.0015, 0.031, 0.924).
- "In file 5 they matter: the fit from the other start gives a worse detector" is not shown. Both starts give the same detector in this run.

**README**
- "After removal, model detector better at every PFA: Reproduced" is not supported. The labels for 19 of 20 and for the gap follow section 1.
- "two other claims would be reproduced" with the code's gains is incomplete. On the outputs `fig9b-model-better-after-removal` is a third.
- "about 47 minutes" is not printed. Cell 11 prints 31 minutes up to the end of the detector passes.
- The dataset checks listed are supported by cells 3 to 8 and 12.

**Record: responses and findings**
- These responses repeat the superseded numbers: likelihood ratio baseline, fig8 (410 ms), `fig9b-model-better`, `fig9b-detection`, restores, 19 of 20, gap and `recording-1-lower-performance`.
- The `fig9b-model-better` response says "With the converged fit the claim also holds with the exact gains". Cell 71 shows the opposite.
- Finding 7: "file 5 detects 0.60" should be 0. Its 0.92 and 0.0015 should be 0.93 and 0.0014.
- Finding 8: "holds for one of the two parts scored" should be neither.
- Finding 16: "6 ms" and "0.883" should be 7 ms and 0.890.
- Finding 12: the stop bands and the energy memories for files 10 and 16 are not printed by any cell.

**My round-1 reasons**
- 21 of 25 are verbatim, and one more differs only in punctuation (`recording-1-mixed-result`). The other three add text from my problem list.
- In `fig7a-model-detector-90-percent` the added text drops a sentence, so "Neither choice reproduces all of them" has no referent. It should restore "Exact gains reproduce fig7a-model but break both fig9b claims and the gap claim" and "I scored every claim on the code's gains".
- The two recorded disagreements are correct for round 1.

## 3. Round-1 points

**Resolved**
- **B2:** the cause is shown. 2903 of 2908 false alarm samples in file 5 follow removed outliers (cell 74).
- **B3, the file 20 fit:** it now gains 5978. The mismatch between text and output is back, in cell 13.
- **B4:** the 150-iteration cap is gone, and the longest search took 103 steps.
- **B6:** the paper's gains now run on all 20 files. The code's gains still omit files 10 to 12, which is disclosed.
- **B7 to B11:** resolved.

**Partly resolved**
- **B1:** the gains are chosen on principle and the dependence is tabulated, but the table does not match the outputs.
- **B5:** the choices are listed in `mua.py`, except the second stage's own limits on the rates (R0 at least 0.01). Files 5, 11 and 17 end at R0 = 0.01.

**Remaining, and bearing on a conclusion**
1. The text and record must be regenerated from the outputs, or the outputs from the run described. This decides `fig9b-model-better-after-removal` and affects 19 of 20, the gap, restores and `fig9b-detection`.
2. The fit is not shown to be repeatable. In files 4 and 15 only one of four searches reached the best value (cell 12). More starts, or fixed and saved fit parameters, would settle it.
3. "Converged" only means that steps stopped gaining. Files 6 and 9 end with very large gradients, so a maximum is not shown there.
4. The gap outcome with the code's gains stays conditional on files 10 to 12.

## 4. Critical findings

No finding is rated `critical`, so there is none to check. The six dataset findings are rated `major` (1 to 3) or `minor` (4 to 6), and the outputs of the cells they name show what they state (cells 5 to 8). I saw nothing in the outputs that calls for a `critical` rating. I would rate finding 2 (missing electrode channels) `minor`: it is evident from the files, and the paper's analysis uses one channel per recording.

## End of run

24 turns, 3 minutes, $1.82 at API prices, result: success.
