# schwab-2020 · author-revise-1 · run 51887442832

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/schwab-2020/verifier-1-report.md; ls -R entries/schwab-2020 transcripts/schwab-2020 paper questions | head -80; wc docs/protocol.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1a352c05-61d2-4db0-9dd8-2fdddcad8015/tool-results/bw4ikku30.txt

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
Sat Dec 26 03:16:39 UTC 2026
## A. Outcomes

I tallied these from my own table against the 47 ids in the claims file: 28 reproduced, 9 partially_reproduced, 9 not_reproduced, 1 blocked. R means computed from 000947; D means the values stored in the Dryad deposit. "u[n]" is a cell in `units_and_responses.ipynb` and "p[n]" a cell in `pairs.ipynb`.

| Claim | Outcome | Reason |
|---|---|---|
| unit-link | reproduced | 391 of 394 units found (99.2%). SDF r > 0.9 for 98.6% of unit-directions (u[10]). |
| table1-unit-counts | reproduced | 207 GPi and 184 VLa units, both within tolerance (u[22]). |
| recording-trials-per-unit | reproduced | Mean 135.9 trials, minimum 16 per direction. Minimum duration is 191.9 s by spike span, just inside the 192.17 s limit; the 192.2 s recording length sits on the limit (u[24]). |
| table1-rest-rate | reproduced | 69.8 and 13.3 spikes/s, p = 9e-117 (u[26]). |
| table1-ap-width | reproduced (sensitive) | Only pairing (a)(ii) has both means in tolerance (0.250 and 0.467 ms). The other three give only the difference (u[28]). |
| hold-period-ramps | reproduced | 99.0% and 98.4% with a slope, 49.7% positive, p = 0.149. Fitting to the cue agrees (u[30]). |
| behavior-rt-mt | reproduced | Mean values, sessions of the deposit's table: reaction time p = 0.14 and 0.22, both movement-duration effects present. The reaction-time interaction is absent (p = 0.096). Medians (animal p = 0.047) or all sessions break the reaction-time part (u[33]). |
| behavior-error-rates | partially_reproduced | G 3.46% is below 3.6%; I 3.64% is within tolerance. Per-direction outliers (3.64%, 3.60%) would put both inside (u[35]). |
| figs3-emg-onset | reproduced | Every version of rule (a) is in tolerance: G -119 to -128 ms, I -125.5 to -138 ms. Rule (b) is later and out of tolerance (u[37]). |
| mvt-responsive-fraction | partially_reproduced | 100% and 98.9% are in tolerance, but p = 0.133 (u[41]). |
| monophasic-more-in-vla | reproduced | 65.2% and 80.7%, p = 2e-6. The
[... 195 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 45,460p docs/protocol.md
```

```
### 1. Get the paper

The workflow puts the paper's full text, and its PDF where there is one, under
`paper/`: the main text, the Methods, and the supplement. Read the text; open
the PDF only to read a figure or a table the text garbles. If the full text is
not there, or lacks the Methods or a supplement the results rest on, stop:
write no claims, and end with a report that names what is missing, so that it
can be supplied. Never write claims from the abstract. Do not copy figures.
Do not look at the dataset's data: its title and description on the archive
are enough to know which paper and which experiments it is meant to hold. A
data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
documentation) is a longer description, to be read for that alone; it is not
the paper, and no claim comes from it.

### 2. Read the paper's code

Read the code the paper links to before writing criteria. Say what it holds,
and record the repository and commit read. Where the Methods leave a choice
open and the code settles it, follow the code and say so. Where they disagree,
follow the Methods for the main result and name the code's choice as a
[... 396 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 460,819p docs/protocol.md
```

```
by subject, session and condition, and the ranges and units of every
   variable used. State each check of the metadata against the data.
3. **One section per tested claim.** Quote the claim. The cells that show the
   result carry the tag `claim:<id>`.
   - Print the numbers the conclusion rests on; a figure alone is not enough.
   - Give the range of every plotted quantity, or say how many points fall
     outside the axes.
   - When cells or trials come from several animals, break the result down by
     animal, or by session when there is one subject.
   - When a threshold or criterion is a choice, show how the result changes
     with it. Give every number its null or reference where the conclusion
     compares it with chance.
   - Report how much was dropped: units, trials, features, and fits that
     failed, did not converge or had nothing to fit.
   - Quote a bound or an effect size for every variant you show, not only the
     main one.
   - End with a short conclusion beginning "**Result: ...**". Every sentence
     in it must be backed by a number printed above it. Analyses run outside
     the notebook, while preparing, may be mentioned as not run here, but
     never decide an outcome or supply a number in the record.
[... 340 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/schwab-2020/schwab.py | head -420; wc entries/schwab-2020/*; ls questions/schwab* claims/schwab* records/schwab* 2>/dev/null; find . -name "*schwab*" -not -path "./.git/*"
```

```
"""Loading and measures for Schwab et al. 2020 (doi:10.1371/journal.pbio.3000829) on DANDI:000947
and DRYAD:0cfxpnvxm.

Where the parameters come from
------------------------------
Unless a function says otherwise, every window, threshold and test is the one the claims file gives
(claims/schwab-2020.yaml, its header "UNITS" and "DETECTION" and each criterion), which cites the
Methods or the deposited MATLAB scripts. Taken from elsewhere, or assumed:

- Units over several files. The deposit names a unit recorded in several files "A/B" (field `fname`);
  its trials are pooled over those files, as its rows of `evt_spkt` show.
- Sort code. Two units of Isis have different sort codes in RespSDFIncr and RespISIIncr; the one of
  RespISIIncr is used, as it leaves no two records with the same file, channel and code.
- Smoothing kernel cut at 5 SDs; spikes and intervals are taken from the whole spike train, so the
  functions have no edges at -1500 and +1000 ms (standard choices).
- Return to the home key: the `return_stop_time` column where a session has it. The 87 sessions of
  Gaia without it use the start of the next trial, which the animal starts from the home key
  (assumption; in the other sessions it follows the return by a median of 0.46 s).
- Burst search: the published surprise method of Legendy and Salcman as Wichmann and Soares use it
  (the Methods' references 102 and 54), written here from its description: runs of intervals shorter
[... 416 more lines not kept]
```

**Agent**

`summaries/schwab-2020-01.md` belongs to an earlier attempt, and the repeat-attempt rule says I must stay blind to those. I won't open it.

**Agent calls Bash**

```bash
sed -n 420,820p entries/schwab-2020/schwab.py
```

```
return b.mean(2), b.std(2, ddof=1)


def directional(o, alpha=.005):
    """FigS6_S8.m, "Test for directionality": spike counts per trial in 300 ms from the unit's earliest onset, left
    against right by rank sum; preferred direction, sign of its change and its latency."""
    N = len(o['area'])
    early = np.nanmin(np.c_[o['inc'], o['dec'], np.full(N, np.inf)], 1)
    p, pref, sign, lt, det = np.full(N, np.nan), np.zeros(N, int), np.zeros(N), np.full(N, np.nan), np.zeros(N)
    for i in np.where(np.isfinite(early))[0]:
        w0 = early[i] + 1500
        k, ch = [], []
        for d in (0, 1):
            r = o['rasters'][i][d]
            k.append(((r >= w0) & (r < w0 + 300)).sum(1))
            ch.append(k[d].mean() / .3 - (r < w0).sum(1).mean() / (w0 / 1000))
        p[i] = ranksum(*k)[1] if len(k[0]) and len(k[1]) and np.ptp(np.concatenate(k)) else 1.
        pref[i] = int(abs(ch[0]) < abs(ch[1]))
        sign[i] = np.sign(ch[pref[i]])
        a, b = o['inc'][i, pref[i]], o['dec'][i, pref[i]]
[... 380 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 820,1198p entries/schwab-2020/schwab.py; cat entries/schwab-2020/{README.md,entry.yaml,requirements.in}; ls -la executed executed/schwab-2020 executed/schwab-2020/handover /tmp/dryad/* questions/README.md
```

```
Exit code 2


@nb.njit(cache=False)
def _logsf(n, mu):
    """-ln P(X >= n), X Poisson with mean mu."""
    if mu <= 0:
        return 700.
    lt = -mu + n * np.log(mu)
    for k in range(2, n + 1):
        lt -= np.log(k)
    s, t, k = 1., 1., n
    while True:
        k += 1
        t *= mu / k
        s += t
        if t < 1e-12 * s or k > n + 2000:
            break
    return min(-(lt + np.log(s)), 700.)

[... 226 more lines not kept]
```

**Agent calls Bash**

```bash
wc attempts/schwab-2020-02.yaml claims/schwab-2020.yaml; head -c 45000 attempts/schwab-2020-02.yaml
```

```
<persisted-output>
Output too large (44.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1a352c05-61d2-4db0-9dd8-2fdddcad8015/tool-results/b5mbevfe2.txt

Preview (first 2KB):
  1055  10040  63171 attempts/schwab-2020-02.yaml
  1435  13551  85951 claims/schwab-2020.yaml
  2490  23591 149122 total
schema_version: 3
id: schwab-2020-02
datasets:
- archive: dandi
  id: 000947
  version: 0.261214.1219
  doi: 10.48324/dandi.000947/0.261214.1219
  relation: primary
- archive: dryad
  id: 0cfxpnvxm
  version: '79104'
  doi: 10.5061/dryad.0cfxpnvxm
  relation: primary
[... 39 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +45001 attempts/schwab-2020-02.yaml
```

```
s rare in both, and commonest
    on neighbouring channels (10 of 49).
  deviations:
  - The units are the 391 of the paper's 394 records found in 000947 (207 GPi, 184 VLa); three are not there
    (unit-link).
  - Assumed, pairs with c0 above 0.3 are left out as for GPi-VLa pairs, with c0 from the assumption of ccf-sensitivity
    (5 lags); this leaves 143 of 174.
  - The deposit's stored values (D) are reported beside the result from 000947 (R), which decides.
- claim: fig5-vla-decrease-after-gpi-bursts
  outcome: partially_reproduced
  notebook: pairs.ipynb
  output: claim:fig5-vla-decrease-after-gpi-bursts
  assumed: true
  notes: The VLa rate falls below the band after pause onsets, from 66 ms on (65 to 70 ms over the other seeds),
    where the paper has 50 ms, and it does so by at most 0.21 percentage points under the claim's seed. It
    does not after burst onsets or offsets, where the average is 102.03 and 101.38% of baseline over the 800
    ms that follow and lies above the band's lower edge by at least 2.55 points. The deposit's averages fall
    below their bands from 119, 96 and 50 ms, as printed, and stay low, at 96.62 and 96.78% after bursts. Without
    the VLa rates of the movement periods, with jittered surrogates (reading b) or with base 10, no event is
    followed by a decrease. Pairs are as many as in the paper for bursts (165 and 167, against 163 and 167)
[... 286 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; ls -la /tmp/dryad/0cfxpnvxm/79104 | head -50; ls docs docs/archives; sed -n 60,420p attempts/schwab-2020-02.yaml
```

```
Sat Dec 26 03:16:53 UTC 2026
total 282328
drwxr-xr-x 2 runner runner      4096 Dec 26 03:01 .
drwxr-xr-x 3 runner runner      4096 Dec 26 03:01 ..
-rw-r--r-- 1 runner runner 107014418 Dec 26 03:01 Data_Fig4_S10.mat
-rw-r--r-- 1 runner runner  10886610 Dec 26 03:01 Data_Fig5.mat
-rw-r--r-- 1 runner runner    463304 Dec 26 03:01 Data_Fig6.mat
-rw-r--r-- 1 runner runner     28736 Dec 26 03:01 Data_S11.mat
-rw-r--r-- 1 runner runner  56091138 Dec 26 03:01 Data_S12.mat
-rw-r--r-- 1 runner runner      1024 Dec 26 03:01 Data_S13.mat
-rw-r--r-- 1 runner runner   4910202 Dec 26 03:01 Data_S14.mat
-rw-r--r-- 1 runner runner   1002536 Dec 26 03:01 Data_S4.mat
-rw-r--r-- 1 runner runner    716984 Dec 26 03:01 Data_S5.mat
-rw-r--r-- 1 runner runner    376888 Dec 26 03:01 Data_S7.mat
-rw-r--r-- 1 runner runner      1377 Dec 26 03:01 Decreases.mat
-rw-r--r-- 1 runner runner     41393 Dec 26 03:01 Fig2_3_S8_S9.m
-rw-r--r-- 1 runner runner     40215 Dec 26 03:01 Fig4_S10to13.m
-rw-r--r-- 1 runner runner      8023 Dec 26 03:01 Fig5_S14.m
-rw-r--r-- 1 runner runner      3842 Dec 26 03:01 Fig6.m
-rw-r--r-- 1 runner runner       856 Dec 26 03:01 FigS2.m
[... 411 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 420,760p attempts/schwab-2020-02.yaml
```

```
would be partially reproduced.
  - The GPi median matches reading (b), Table 1, and not (a), the Results.
  - Outlier trials are found over all trials of a file, and the median cue time is taken per direction, the
    readings the claims file uses; the other readings are shown (Methods, Behavior; Methods, Spike sorting
    and detection).
  - The deposit's stored values (D) are reported beside the result from 000947 (R), which decides.
- claim: fig3c-vla-decr-lead-gpi-incr
  outcome: not_reproduced
  notebook: units_and_responses.ipynb
  output: claim:fig3c-vla-decr-lead-gpi-incr
  measured:
  - -80.0
  - -81.0
  notes: VLa decreases start at a median of -80.0 ms and GPi increases at -81.0 ms, with no difference (z =
    0.43, p = 0.67). No variant from 000947 finds the lead at p < 0.05, nor does either animal. The deposit
    gives the paper's result (-108.0 and -62.5 ms, p = 0.010). The deposit has 113 VLa decreases where 000947
    gives 162. The variant that follows its fits and ISI windows gives 83, at -92.0 ms (p = 0.28).
  deviations:
  - The units are the 391 of the paper's 394 records found in 000947 (207 GPi, 184 VLa); three are not there
    (unit-link).
[... 321 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,230p claims/schwab-2020.yaml
```

```
# Claims for Schwab, Kase, Zimnik, Rosenbaum, Codianni, Rubin & Turner (2020), "Neural activity
# during a simple reaching task in macaques is counter to gating and rebound in basal
# ganglia-thalamic communication", PLoS Biol 18(10), e3000829, doi:10.1371/journal.pbio.3000829,
# tested on DANDI:000947 and DRYAD:0cfxpnvxm.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
# protocol as stated in docs/protocol.md. It brings up to that protocol the file of 2026-10-19,
# which was read for 000947 alone, and keeps its claim ids.
#
# Text read. The version of record, full text from PubMed Central (PMC7584254),
# paper/10.1371-journal.pbio.3000829.txt: main text, Tables 1 to 3, Methods, and the legends of
# Figs 1 to 6 and S1 to S14. Paragraphs were numbered and Table 1 checked on the JATS XML at Europe
# PMC. The one supplement file supplied is the response to the reviewers; it adds no result. No PDF
# was supplied, so no figure image was read (S1 to S14 are images with their legends in the text).
#
# Code read. The MATLAB scripts deposited with the data, doi:10.5061/dryad.0cfxpnvxm, as mirrored
# on Zenodo record 4000719 (2020-08-24; a deposit, so no commit). Read, but for some plotting
# lines of Fig4_S10to13.m and FigS4.m: Fig2_3_S8_S9.m, FigS6_S8.m, Fig4_S10to13.m, Fig5_S14.m, Fig6.m, FigS2.m,
# FigS3.m, FigS4.m, FigS5.m, FigS7.m and PeriEventChange_SDF_pctchng.m (the detection function). The
# scripts start from stored results. Not deposited is the code that builds the SDFs, fits the
# control trend, computes the cross-correlations, noise correlations and their surrogates, sorts
[... 210 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('entries/schwab-2020/pairs.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"\n#### p[{i}] {c['cell_type']} {c['metadata'].get('tags','')}\n"+''.join(c['source']))
E
```

```
<persisted-output>
Output too large (40.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1a352c05-61d2-4db0-9dd8-2fdddcad8015/tool-results/becopelcs.txt

Preview (first 2KB):
#### p[0] markdown 
# Schwab et al. 2020: pairs of GPi and VLa units, bursts and pauses

Paper: Schwab, Kase, Zimnik, Rosenbaum, Codianni, Rubin and Turner (2020), "Neural activity during a simple reaching task in macaques is counter to gating and rebound in basal ganglia-thalamic communication", PLoS Biology 18(10), e3000829, [doi:10.1371/journal.pbio.3000829](https://doi.org/10.1371/journal.pbio.3000829).

Datasets:
- [DANDI:000947](https://dandiarchive.org/dandiset/000947/0.261214.1219), version 0.261214.1219 (doi:10.48324/dandi.000947/0.261214.1219), streamed. The paper cites no version, so the newest published one is pinned. The earlier version, 0.240510.2211, has other area labels for many units and no movement stop times in most sessions of one animal (compared in the units notebook).
- [DRYAD:0cfxpnvxm](https://doi.org/10.5061/dryad.0cfxpnvxm), version 79104, the paper's own deposit of scripts and stored results. It is the version supplied to this attempt. The files are read in place and checked against the archive's digests.

Claims: From `claims/schwab-2020.yaml`, written from the version of record (full text from PubMed Central, PMC7584254) and the deposited MATLAB scripts. Where a claim names both datasets, its criterion is applied twice, to the spike times and trials of 000947 (R), which decides the outcome, and to the deposit's stored values (D), which is reported beside it. The claims on single units, behaviour and the simulations of detection are in the other notebook.

| Claim | Status |
|---|---|
| `fig4-ccf-rare` | tested |
| `table2-ccf-fraction` | tested |
| `ccf-direction-specific` | tested |
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dump.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1])); a,b=int(sys.argv[2]),int(sys.argv[3])
for i,c in enumerate(nb['cells'][a:b],a):
    print(f"\n#### [{i}] {c['cell_type']} {c['metadata'].get('tags','')}\n"+''.join(c['source']))
print(len(nb['cells']))
E
python3 $TMPDIR/dump.py entries/schwab-2020/pairs.ipynb 1 24 | head -c 29500
```

```
#### [1] code 
import os, time, warnings
os.environ.setdefault("OMP_NUM_THREADS", "1")
warnings.filterwarnings("ignore", category=RuntimeWarning)
import numpy as np, pandas as pd, matplotlib.pyplot as plt
from scipy import stats
import schwab as sw
start = time.time()
np.set_printoptions(suppress=True, linewidth=150, legacy="1.25")
S = sw.load_dandi()
L = sw.load_list()
R = sw.records(L, S, sw.link(L, S))
P, PG = sw.make_pairs(R), sw.make_pairs(R, "GPi-GPi")
who = lambda P: np.array([R[i]["animal"] for i, _ in P])
SEEDS = range(5)                                                  # the claim's seed, and plus 1000 to 4000
print(f"{len(R)} units of the paper found in 000947; {len(P)} GPi-VLa pairs recorded together, {len(PG)} GPi-GPi pairs on different channels ({time.time() - start:.0f} s)")

#### [2] markdown 
## Data check

[... 191 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py entries/schwab-2020/pairs.ipynb 1 60 | tail -c +29501 | head -c 29500
```

```
:
    b, u, lo, hi = sw.first_below(avg, sur)
    a = avg[800:]
    return f"{name}: first below {b}, first above {u} ms; mean 0 to 100 ms {a[:101].mean():.2f}%, 0 to 800 ms {a.mean():.2f}%, lowest {a.min():.2f}% at {a.argmin()} ms, band {lo[800:].mean():.2f} to {hi[800:].mean():.2f}%, smallest margin above its lower edge {(avg - lo)[800:].min():.2f}"
for k, v in T.items():
    print(label(k))
    for x in v:
        print("    " + (report(x["event"], x["ta"].mean(0), x["sur"]) if len(x["pairs"]) else f"{x['event']}: no pair qualifies"))
for a in "GI":
    print(f"R, {a} (average only)", {x["event"]: f"n = {k.sum()}, 0 to 800 ms {x['ta'][k][:, 800:].mean():.2f}%" for x in T["R", 0] for k in [who([P[i] for i in x["pairs"]]) == a]})
print("D")
for e, (a, s) in zip(sw.EVENTS, stored):
    print("    " + report(e, a, s))
fig, ax = plt.subplots(2, 3, figsize=(12, 6), sharex=True, sharey=True)
t = np.arange(-800, 801)
for i, v in enumerate(([(x["ta"].mean(0), x["sur"]) for x in T["R", 0]], stored)):
    for j, (a, s) in enumerate(v):
        _, _, lo, hi = sw.first_below(a, s)
        ax[i, j].fill_between(t, lo, hi, color=".8"); ax[i, j].plot(t, a, "k", lw=.8); ax[i, j].axvline(0, ls="--", c="k", lw=.5)
        ax[i, j].set_title(f"{'RD'[i]}, {sw.EVENTS[j]}"); ax[1, j].set_xlabel("ms from the event")
[... 111 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py entries/schwab-2020/units_and_responses.ipynb 0 34 | head -c 29500
```

```
#### [0] markdown 
# Schwab et al. 2020: units, movement responses, latencies and simulations

Paper: Schwab, Kase, Zimnik, Rosenbaum, Codianni, Rubin and Turner (2020), "Neural activity during a simple reaching task in macaques is counter to gating and rebound in basal ganglia-thalamic communication", PLoS Biology 18(10), e3000829, [doi:10.1371/journal.pbio.3000829](https://doi.org/10.1371/journal.pbio.3000829).

Datasets:
- [DANDI:000947](https://dandiarchive.org/dandiset/000947/0.261214.1219), version 0.261214.1219 (doi:10.48324/dandi.000947/0.261214.1219), streamed. The paper cites no version, so the newest published one is pinned. The earlier version, 0.240510.2211, has other area labels for many units and no movement stop times in most sessions of one animal (compared in the units notebook).
- [DRYAD:0cfxpnvxm](https://doi.org/10.5061/dryad.0cfxpnvxm), version 79104, the paper's own deposit of scripts and stored results. It is the version supplied to this attempt. The files are read in place and checked against the archive's digests.

Claims: From `claims/schwab-2020.yaml`, written from the version of record (full text from PubMed Central, PMC7584254) and the deposited MATLAB scripts. Where a claim names both datasets, its criterion is applied twice, to the spike times and trials of 000947 (R), which decides the outcome, and to the deposit's stored values (D), which is reported beside it. The claims on pairs of units, bursts and pauses are in the other notebook.

| Claim | Status |
|---|---|
| `unit-link` | tested |
| `table1-unit-counts` | tested |
| `recording-trials-per-unit` | tested |
| `table1-rest-rate` | tested |
| `table1-ap-width` | tested |
| `hold-period-ramps` | tested |
| `behavior-rt-mt` | tested |
[... 341 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py entries/schwab-2020/units_and_responses.ipynb 0 99 | tail -c +29501 | head -c 29500
```

```
None:
        for d in (0, 1):
            x = t[t.valid & (t.d == d)]
            if len(x):
                rows.append(dict(f=f, animal=f[0], direction=d + 1, rt_mean=x.rt.mean() * 1000, rt_median=x.rt.median() * 1000, md_mean=x.md.mean() * 1000, md_median=x.md.median() * 1000))
B = pd.DataFrame(rows)
D2 = pd.concat([M.assign(direction=d, rt=M[f"RTm_{d}"] * 1000, md=M[f"MTm_{d}"] * 1000)[["animal", "f", "direction", "rt", "md"]] for d in (1, 2)])
def anova(name, x, col):
    r, df = sw.two_way(x, col)
    m = x.groupby(["animal", "direction"])[col].mean().round(1).values
    print(f"{name:48s} G left {m[0]}, right {m[1]}; I left {m[2]}, right {m[3]} ms | " + ", ".join(f"{k} F = {f:.3g} p = {p:.2g}" for k, (f, p) in r.items()) + f" | df {df}")
sets = {"sessions of the deposit's table": B[B.f.isin(M.f)], "files of the paper's units": B[B.f.isin(used_files)], "all pre-MPTP sessions": B}
for n, x in sets.items():
    print(f"R, {n}: {x.f.nunique()} sessions")
    for c in ("rt_mean", "rt_median", "md_mean", "md_median"):
        anova("   " + c, x, c)
print("D")
anova("   reaction time", D2, "rt")
anova("   movement duration (values present)", D2, "md")
j = B.merge(D2, on=["f", "direction"])
[... 353 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py entries/schwab-2020/units_and_responses.ipynb 0 99 | tail -c +59001 | head -c 29500
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py entries/schwab-2020/units_and_responses.ipynb 99 120
```

```
#### [99] markdown 
### Preferred direction of directional units

Claim `figs8ac-preferred-direction-latencies`. "Restricted to the preferred direction of directional units, VLa changes still precede GPi changes (by a median of 28 ms) and VLa decreases precede GPi increases (29.5 ms), while the lead of VLa increases over GPi decreases (28.5 ms) is not significant."

#### [100] code ['claim:figs8ac-preferred-direction-latencies']
def leads(g, v):
    return f"lead {np.median(g) - np.median(v):.1f} ms (GPi {np.median(g):.1f}, n = {len(g)}; VLa {np.median(v):.1f}, n = {len(v)}), p = {sw.ranksum(g, v)[1]:.3g}"
def preferred(name, q, o, sign):
    k = q["sig"] & np.isfinite(q["latency"])
    s = np.where(q[sign] < 0, -1, 1)
    L2 = lambda a, w: q["latency"][k & (o["area"] == a) & (True if w is None else s == w)]
    print(f"{name}\n    all: {leads(L2(G, None), L2(V, None))}\n    VLa increases over GPi decreases: {leads(L2(G, -1), L2(V, 1))}\n    VLa decreases over GPi increases: {leads(L2(G, 1), L2(V, -1))}")
for name in ("R", "D", "R cue both", "R valid b", "R fit all", "R as deposit", "000947 units"):
    preferred(name, DIR[name], A[name], "sign")
for name in ("R", "D"):
    preferred(f"{name}, grouped by the sign of the detected change", DIR[name], A[name], "detected")
for a in "GI":
    k = A["R"]["animal"] == a
    preferred(f"R, {a}", {x: y[k] for x, y in DIR["R"].items()}, sw.subset(A["R"], k), "sign")
[... 222 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py entries/schwab-2020/pairs.ipynb 24 51 | head -c 29000
```

```
#### [24] code ['claim:ccf-sign-balance']
for k, v in Q.items():
    t = []
    for p in sw.PERIODS:
        x = v[p]
        a, b = int((x["peak"][x["sig"]] > 0).sum()), int((x["peak"][x["sig"]] < 0).sum())
        t.append(f"{p}: {a} positive, {b} negative" + (f", p = {sw.chi2_equal(a, b)[1]:.2f}" if a + b else ""))
    print(f"{label(k):36s}", "; ".join(t))

#### [25] markdown 
**Result: reproduced.** Three significant peaks are positive and three negative over whole recordings (p = 1.00), and the other seeds give 3 against 3 to 5 (p of 0.48 or more). Six pairs give the test little power. The deposit gives 8 and 7. At rest 6 are positive and 1 negative (p = 0.06).

#### [26] markdown 
### Peaks and estimation noise

Claim `ccf-peak-tracks-noise`. "The size of a pair's cross-correlation peak grows with the width of its control confidence interval (r = 0.82, 0.62 and 0.61), so peaks reflect estimation noise."

#### [27] code ['claim:ccf-peak-tracks-noise']
for k, v in Q.items():
    print(f"{label(k):36s}", "; ".join(f"{p}: r = {v[p]['r']:.3f}, p = {stats.pearsonr(abs(v[p]['peak']), v[p]['q95'])[1]:.1g}" for p in sw.PERIODS))
[... 203 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1010,1198p entries/schwab-2020/schwab.py; head -12 entries/schwab-2020/README.md
```

```
w = s[:, 800:901].mean(1)
            null[e].append([(w < sl)[good[:, 0]].mean(), (w > sh)[good[:, 0]].mean()] if good.any() else [np.nan] * 2)
    with ThreadPoolExecutor(threads) as ex:
        for lo in range(0, len(P), 16):                             # holds 16 pairs at a time
            for k, x in zip(range(lo, len(P)), ex.map(one, range(lo, min(lo + 16, len(P))))):
                add(k, x)
    return [dict(event=EVENTS[e], pairs=keep[e], ta=np.array(T[e]), sur=tot[e] / np.maximum(cn[e], 1), n_all=int(n_all[e]), null=np.array(null[e]))
            for e in range(3)]


def first_below(avg, sur):
    """First ms from the event on at which the average is below the shifted band, first above it, and the band. As in
    Fig5_S14.m, whose samples count from 1: the band is shifted over samples 800 to 1601, and the time is the sample
    minus 800, one more than the lag of that sample on its axis."""
    lo, hi = shifted_band(sur, slice(799, None))
    b = np.where(avg[799:] < lo[799:])[0]
    u = np.where(avg[799:] > hi[799:])[0]
    return (int(b[0]) if len(b) else None), (int(u[0]) if len(u) else None), lo, hi


[... 182 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1000,1435p claims/schwab-2020.yaml
```

```
datasets:
  - "000947"
  - dryad-0cfxpnvxm
  expected:
  - quantity: Significant pairs, whole recordings
    value: 3.5
    tolerance: 0.9
    unit: percent
  - quantity: Significant pairs, rest
    value: 2.2
    tolerance: 1.1
    unit: percent
  - quantity: Significant pairs, movement
    value: 5.2
    tolerance: 1.7
    unit: percent
  criterion: Pairs, CCFs and surrogates as fig4-ccf-rare. A pair is significant when its peak exceeds the 95th percentile of the
    peaks of its own 400 surrogates (Table 2 footnote; Fig4_S10to13.m). The tolerances are one binomial standard error of
    the printed counts, since 10% of 4 pairs is less than one pair and the surrogates are random draws. Reproduced when
    no fraction is significantly above 5% and the three are within tolerance; partially reproduced when only the first
[... 416 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; sed -n 935,1012p entries/schwab-2020/schwab.py; grep -n -i "poisson\|jitter" paper/10.1371-journal.pbio.3000829.txt | cut -c1-1800
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n -i "c0\|c_0\|minimum reliably\|detectable\|prior to go-cue\|linear trend\|control period\|surprise\|duplicate\|same neuron" paper/10.1371-journal.pbio.3000829.txt | cut -c1-1500; python3 tools/entry.py --help | head -40; which python uv; ls questions/README.md && cat questions/README.md; tail -60 questions/adams-2017.yaml; sed -n '/^verifications/,$p' $(grep -l "^verifications" attempts/*.yaml | grep -v schwab | tail -1) | head -90
```

**Agent calls Bash**

```bash
cd /tmp/dryad/0cfxpnvxm/79104; grep -n -i "outlier\|CCFGPi\|c0\|CI\b" Fig4_S10to13.m | cut -c1-220 | head -120; echo; cat IsoutlierBCS.m
```

Result: not kept, because it reads the paper's text.

```
28:    meanpopcCCFWholeci(tt,1)=prctile(meanpopcCCFWhole(tt,:),2.5);
29:    meanpopcCCFWholeci(tt,2)=prctile(meanpopcCCFWhole(tt,:),97.5);
30:    meanpopcCCFRestci(tt,1)=prctile(meanpopcCCFRest(tt,:),2.5);
31:    meanpopcCCFRestci(tt,2)=prctile(meanpopcCCFRest(tt,:),97.5);
32:    meanpopcCCFMvtci(tt,1)=prctile(meanpopcCCFMvt(tt,:),2.5);
33:    meanpopcCCFMvtci(tt,2)=prctile(meanpopcCCFMvt(tt,:),97.5);
35:    meanpopcCCFWholeDiff1(tt,:)=meanpopcCCFWhole(tt,:)-meanpopcCCFWholeci(tt,1);
36:    meanpopcCCFWholeDiff2(tt,:)=meanpopcCCFWhole(tt,:)-meanpopcCCFWholeci(tt,2);
37:    meanpopcCCFRestDiff1(tt,:)=meanpopcCCFRest(tt,:)-meanpopcCCFRestci(tt,1);
38:    meanpopcCCFRestDiff2(tt,:)=meanpopcCCFRest(tt,:)-meanpopcCCFRestci(tt,2);
39:    meanpopcCCFMvtDiff1(tt,:)=meanpopcCCFMvt(tt,:)-meanpopcCCFMvtci(tt,1);
40:    meanpopcCCFMvtDiff2(tt,:)=meanpopcCCFMvt(tt,:)-meanpopcCCFMvtci(tt,2);
57:meanpopcCCFWholeciMC(:,1)=meanpopcCCFWholeci(:,1)+shift1Whole;
58:meanpopcCCFWholeciMC(:,2)=meanpopcCCFWholeci(:,2)+shift2Whole;
59:meanpopcCCFRestciMC(:,1)=meanpopcCCFRestci(:,1)+shift1Rest;
60:meanpopcCCFRestciMC(:,2)=meanpopcCCFRestci(:,2)+shift2Rest;
61:meanpopcCCFMvtciMC(:,1)=meanpopcCCFMvtci(:,1)+shift1Mvt;
62:meanpopcCCFMvtciMC(:,2)=meanpopcCCFMvtci(:,2)+shift2Mvt;
174:meanpopcCCFMvtci2neg=meanpopcCCFMvtci(:,2);
201:    GPThalShuffledNCAllci(1,tt)=prctile(GPThalShuffledNCAll(tt,:),2.5);
[... 54 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import re
t=open('paper/10.1371-journal.pbio.3000829.txt').read()
for pat in [r'[Mm]inimum[^.]{0,80}detect', r'Poisson', r'jitter', r'surprise',r'prior to go-cue',r'linear trend','before the end of a burst|before burst offset|end of a burst','Analysis of bursts','noise correlation[^.]*outlier|If the total spike']:
    for m in re.finditer(pat,t):
        print('##',pat,m.start(),t[max(0,m.start()-250):m.start()+450].replace('\n',' '),'\n')
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
date -u; nproc; free -g | head -2; sed -n 1,400p tools/entry.py | grep -n "venv\|cache\|uv " | head -40
```

```
Sat Dec 26 03:17:59 UTC 2026
4
               total        used        free      shared  buff/cache   available
Mem:              15           1          11           0           3          14
121:@functools.cache
132:@functools.cache
140:@functools.cache
```

**Agent**

Everything's read. The one outcome where the verifier and I differ is `ccf-sensitivity`. I'm setting up a working environment to develop the extra checks it asked for.

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q --python 3.13 v && VIRTUAL_ENV=$PWD/v uv pip install -q -r ~/work/encore-registry/encore-registry/entries/schwab-2020/requirements.lock.txt 2>&1 | tail -3; v/bin/python -c "import h5py,numba,remfile,matio;print('ok')"; echo $TMPDIR; date -u
cd - ; python3 - <<'E'
import re
t=open('paper/10.1371-journal.pbio.3000829.txt').read()
for pat in [r'swung sharply',r'200 ms',r'return to the home key',r'1 s\b[^.]{0,60}reach|within 1 s']:
    for m in list(re.finditer(pat,t))[:4]:
        print('##',pat,m.start(),t[max(0,m.start()-500):m.start()+500].replace('\n',' '),'\n')
E
```

**Agent calls WebSearch**

```json
{
 "query": "legendy_new3.m Wichmann surprise burst detection MATLAB \"poisscdf\" \"-log(1-p)\" Legendy Salcman function source code"
}
```

Result: not kept, because it reads the paper's text.

Result: the fetched text is not kept.

**Agent calls WebSearch**

```json
{
 "query": "\"legendy_new3\" github matlab burst detection Wichmann surprise"
}
```

**Agent calls Bash**

```bash
cd $TMPDIR; mkdir -p dl; for u in https://raw.githubusercontent.com/ellisonbg/x/none https://api.repository.cam.ac.uk/server/api/core/bitstreams/efd1b315-a58b-4591-a83b-089de0023aad/content; do curl -sL -m 60 -o dl/$(basename $u) -w "%{http_code} %{size_download}\n" $u; done; file dl/*; which pdftotext && pdftotext -layout dl/content dl/c.txt && grep -n -i "surprise" dl/c.txt | head -40
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; cat > $TMPDIR/load.py <<'E'
import os,sys,time,warnings,pickle
os.environ.setdefault("OMP_NUM_THREADS","1"); warnings.filterwarnings("ignore")
sys.path.insert(0,'entries/schwab-2020')
import numpy as np, pandas as pd
from scipy import stats
import schwab as sw
T=os.environ['TMPDIR']
t0=time.time()
S=sw.load_dandi(); L=sw.load_list(); R=sw.records(L,S,sw.link(L,S)); own=sw.records_own(S)
pickle.dump((S,L,R,own),open(T+'/d.pkl','wb'))
print(len(R),len(own),time.time()-t0)
E
sed -i 's/^cd.*//' /dev/null; PYTHONDONTWRITEBYTECODE=1 $TMPDIR/v/bin/python $TMPDIR/load.py
```

Result: the fetched text is not kept.

```
Exit code 1
404 14
500 227
dl/content: JSON text data
dl/none:    ASCII text, with no line terminators
```

```
sed: couldn't edit /dev/null: not a regular file
391 463 49.009132385253906
```

**Agent calls Bash**

```bash
cat > $TMPDIR/pre.py <<'E'
import os,sys,time,warnings,pickle
os.environ.setdefault("OMP_NUM_THREADS","1"); warnings.filterwarnings("ignore")
sys.path.insert(0,'entries/schwab-2020')
sys.dont_write_bytecode=True
import numpy as np, pandas as pd
from scipy import stats
import schwab as sw
np.set_printoptions(suppress=True,linewidth=170,legacy="1.25")
S,L,R,own=pickle.load(open(os.environ['TMPDIR']+'/d.pkl','rb'))
E
cat > $TMPDIR/a.py <<'E'
exec(open(os.environ['TMPDIR']+'/pre.py').read()) if 0 else None
E
cat > $TMPDIR/a.py <<'E'
from pre import *
F=[dict(files=f.split('/'),area=a,animal=n,ch=c,i=i) for i,(f,a,n,c) in enumerate(zip(L['fname'],L['area'],L['animal'],L['ch']))]
P=sw.make_pairs(R); PL=sw.make_pairs(F); PO=sw.make_pairs(own)
print('pairs R',len(P),'list 394',len(PL),'own',len(PO), 'list GPi-GPi',len(sw.make_pairs(F,'GPi-GPi')),'R',len(sw.make_pairs(R,'GPi-GPi')))
an=lambda P,R:{a:sum(R[i]['animal']==a for i,_ in P) for a in 'GI'}
print(an(P,R),an(PL,F),an(PO,own))
# same file only in the first file / counting each file separately
print('pairs counted once per shared file',sum(len(sw.shared(F[i],F[j])) for i,j in PL))
# raw stored cols
x=sw.mat('Data_Fig4_S10.mat'); print({k:getattr(v,'shape',None) for k,v in x.items() if not k.startswith('__')})
D=sw.mat('Data_S11.mat'); print({k:(getattr(v,'shape',None),[getattr(q,'shape',None) for q in v] if getattr(v,'dtype',None)==object else '') for k,v in D.items() if not k.startswith('__')})
c=D['c0'][0]; print(np.unique(np.round(c[np.isfinite(c)],5))[:60]); print(c[:20])
print('NaN positions whole',np.where(~np.isfinite(c))[0])
# own units: labels vs list
key={(f,int(L['ch'][i]),L['sort'][i]) for i in range(len(L['fname'])) for f in L['fname'][i].split('/')}
# session overlap
print(pd.Series([len({F[i]['files'][0] for i,_ in PL})]))
E
cd $TMPDIR && time v/bin/python a.py
```

```
pairs R 371 list 394 374 own 493 list GPi-GPi 175 R 174
{'G': 92, 'I': 279} {'G': 95, 'I': 279} {'G': 96, 'I': 397}
pairs counted once per shared file 390
{'CCF': (3,), 'NCs': (866, 2), 'cCCF': (3,), 'cNCs': (866, 2, 400)}
{'c0': ((3,), [(432,), (402,), (400,)]), 'confidenceGPiVLadistr': ((3,), [(432,), (402,), (400,)]), 'cp': ((3,), [(432,), (402,), (400,)]), 'peaksign': ((3,), [(432,), (402,), (400,)])}
[0.035   0.03525 0.0375  0.03975 0.04025 0.04225 0.043   0.044   0.04425 0.046   0.0485  0.049   0.05    0.05025 0.05075 0.0515  0.05175 0.05225 0.05325 0.0535  0.0545
 0.05475 0.055   0.05525 0.056   0.05625 0.05675 0.0575  0.05775 0.058   0.0585  0.05875 0.059   0.0595  0.06    0.0605  0.061   0.06125 0.06175 0.062   0.0625  0.06325
 0.06425 0.0645  0.065   0.06525 0.06575 0.0665  0.06725 0.068   0.06825 0.06875 0.069   0.0695  0.07025 0.07075 0.071   0.07125 0.0715  0.072  ]
[0.1205  0.114   0.1275  0.10825 0.16175 0.1255  0.181   0.1765  0.10325 0.077   0.0845  0.13075 0.09575 0.1035  0.166   0.12575 0.14075 0.1105  0.08925 0.13075]
NaN positions whole []
0    64
dtype: int64

real	0m3.533s
user	0m3.109s
sys	0m0.424s
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > $TMPDIR/b.py <<'E'
from pre import *
D=sw.mat('Data_S11.mat'); DC=sw.load_ccf('Data_Fig4_S10.mat','CCF','cCCF')
def lam(s):
    # s: lags x sets ; differences between sets at one lag are integers / lam
    d=np.abs(np.diff(np.sort(s.astype(float),1),axis=1)); 
    return d
for e,p in enumerate(sw.PERIODS):
    k=DC[p]['keep']; s=sw.mat('Data_Fig4_S10.mat')['cCCF'][e].transpose(0,2,1)[k] if e==0 else None
    sur=DC[p]['sur']; print(p,sur.shape,sur.dtype)
    if e==0:
        X=np.asarray(s,float); print(X.shape)
        for i in (0,1,50,200,400):
            v=np.sort(X[i][:,20]); d=np.diff(v); d=d[d>1e-9]; print(i,'smallest steps',np.sort(d)[:4],'n uniq',len(np.unique(np.round(v,9))),'var*',v.var(), 'c0',D['c0'][e][k][i])
E
cd $TMPDIR && time v/bin/python b.py
```

```
whole (427, 400, 41) float32
(427, 400, 41)
0 smallest steps [0.00243765 0.00243765 0.00243765 0.00243765] n uniq 82 var* 0.00205892551389827 c0 0.12050000000000001
1 smallest steps [0.00224739 0.00224739 0.00224739 0.00224739] n uniq 91 var* 0.0020430357469817485 c0 0.114
50 smallest steps [0.00431207 0.00431207 0.00431207 0.00431207] n uniq 67 var* 0.0038310194052564596 c0 0.16175000000000003
200 smallest steps [0.00043807 0.00043807 0.00043807 0.00043807] n uniq 162 var* 0.0003751491041990865 c0 0.05450000000000001
400 smallest steps [0.00527934 0.00527934 0.00527934 0.00527934] n uniq 63 var* 0.004565237228495447 c0 0.16700000000000004
rest (183, 400, 41) float32
movement (172, 400, 41) float32

real	0m4.233s
user	0m3.687s
sys	0m0.546s
Shell cwd was reset to
```

**Agent**

The step size gives each deposited pair's expected count exactly. Now I'll compare the authors' c0 with my simulation at those same counts, for each width of the imposed correlation.

**Agent calls Bash**

```bash
cat > $TMPDIR/c.py <<'E'
from pre import *
D=sw.mat('Data_S11.mat'); M=sw.mat('Data_Fig4_S10.mat')
LAM,C0D={}, {}
for e,p in enumerate(sw.PERIODS):
    s=np.asarray(M['cCCF'][e]).transpose(0,2,1); k=np.isfinite(M['CCF'][e].T).all(1)&(abs(M['CCF'][e].T).sum(1)>0)
    s=s[k].astype(float)
    v=np.sort(s[:,:,20],1); d=np.diff(v,axis=1); d[d<1e-8]=np.inf
    st=d.min(1); 
    # refine: median of steps within 1.5x min
    st=np.array([np.median(x[x<1.5*m]) for x,m in zip(d,st)])
    # check integer-ness
    q=(v-v[:,:1])/st[:,None]; err=np.abs(q-np.round(q)).max(1)
    LAM[p]=1/st; C0D[p]=D['c0'][e][k]
    a=C0D[p]*np.sqrt(LAM[p])
    print(p,k.sum(),'max integer error',np.percentile(err,[50,95,100]).round(4),'lam',np.percentile(LAM[p],[0,10,50,90,100]).round(0),'c0*sqrt(lam) pct',np.nanpercentile(a,[5,25,50,75,95]).round(2),'corr log',np.corrcoef(np.log(LAM[p]),np.log(C0D[p]))[0,1].round(4))
pickle.dump((LAM,C0D),open(os.environ['TMPDIR']+'/lam.pkl','wb'))
from concurrent.futures import ProcessPoolExecutor
def f(n): return n,{p:sw.c0(LAM[p],sw.seed('ccf-sensitivity')+e,n) for e,p in enumerate(sw.PERIODS)}
with ProcessPoolExecutor(4) as ex:
    for n,c in ex.map(f,(1,2,3,4,5,6,8,11)):
        print(n,{p:(np.nanmedian(np.log(c[p]/C0D[p])).round(3),np.nanstd(np.log(c[p]/C0D[p])).round(3)) for p in c},'whole pct',np.percentile(c['whole'],[90,50,10]).round(3),'D',np.percentile(C0D['whole'],[90,50,10]).round(3))
b=np.quantile(LAM['whole'],np.linspace(0,1,7))
for lo,hi in zip(b[:-1],b[1:]):
    m=(LAM['whole']>=lo)&(LAM['whole']<=hi); print(round(lo),round(hi),(C0D['whole']*np.sqrt(LAM['whole']))[m].mean().round(3))
E
cd $TMPDIR && time v/bin/python c.py
```

```
Exit code 1
whole 427 max integer error [0. 0. 0.] lam [  55.  159.  568. 1639. 4961.] c0*sqrt(lam) pct [2.3  2.4  2.46 2.53 2.62] corr log -0.9958
Traceback (most recent call last):
  File "/tmp/claude-1001/c.py", line 13, in <module>
    LAM[p]=1/st; C0D[p]=D['c0'][e][k]
                        ~~~~~~~~~~^^^
IndexError: boolean index did not match indexed array along axis 0; size of axis is 402 but size of corresponding boolean axis is 432

real	0m3.466s
user	0m3.012s
sys	0m0.454s
```

**Agent calls Bash**

```bash
cd $TMPDIR && python3 - <<'E'
s=open('c.py').read()
s=s.replace("C0D[p]=D['c0'][e][k]","c_=D['c0'][e]; C0D[p]=c_[k] if len(c_)==len(k) else c_[c_<=.3]; print(p,len(k),len(c_),(c_<=.3).sum(),k.sum())")
open('c.py','w').write(s)
E
time v/bin/python c.py
```

```
whole 432 432 427 427
whole 427 max integer error [0. 0. 0.] lam [  55.  159.  568. 1639. 4961.] c0*sqrt(lam) pct [2.3  2.4  2.46 2.53 2.62] corr log -0.9958
rest 432 402 183 183
rest 183 max integer error [0. 0. 0.] lam [ 28.  50.  85. 170. 352.] c0*sqrt(lam) pct [1.62 2.01 2.15 2.23 2.39] corr log -0.8843
movement 432 400 172 172
movement 172 max integer error [0. 0. 0.] lam [ 30.  64.  98. 204. 501.] c0*sqrt(lam) pct [1.64 1.99 2.15 2.3  2.52] corr log -0.8663
1 {'whole': (0.818, 0.051), 'rest': (0.974, 0.123), 'movement': (0.962, 0.132)} whole pct [0.456 0.235 0.138] D [0.198 0.103 0.061]
2 {'whole': (0.257, 0.05), 'rest': (0.408, 0.121), 'movement': (0.401, 0.133)} whole pct [0.259 0.133 0.08 ] D [0.198 0.103 0.061]
3 {'whole': (0.111, 0.053), 'rest': (0.267, 0.116), 'movement': (0.245, 0.132)} whole pct [0.22  0.118 0.069] D [0.198 0.103 0.061]
4 {'whole': (0.0, 0.052), 'rest': (0.135, 0.123), 'movement': (0.123, 0.132)} whole pct [0.2   0.105 0.06 ] D [0.198 0.103 0.061]
5 {'whole': (-0.081, 0.053), 'rest': (0.05, 0.12), 'movement': (0.043, 0.131)} whole pct [0.18  0.095 0.058] D [0.198 0.103 0.061]
6 {'whole': (-0.154, 0.053), 'rest': (-0.01, 0.118), 'movement': (-0.017, 0.13)} whole pct [0.166 0.09  0.053] D [0.198 0.103 0.061]
8 {'whole': (-0.201, 0.052), 'rest': (-0.074, 0.117), 'movement': (-0.08, 0.129)} whole pct [0.161 0.085 0.049] D [0.198 0.103 0.061]
11 {'whole': (-0.201, 0.052), 'rest': (-0.074, 0.117), 'movement': (-0.08, 0.129)} whole pct [0.161 0.085 0.049] D [0.198 0.103 0.061]
55 227 2.424
227 374 2.46
374 568 2.437
568 860 2.48
860 1262 2.485
1262 4961 2.483
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/c2.py <<'E'
from pre import *
LAM,C0D=pickle.load(open(os.environ['TMPDIR']+'/lam.pkl','rb'))
for e,p in enumerate(sw.PERIODS):
    c={n:sw.c0(LAM[p],sw.seed('ccf-sensitivity')+e,n) for n in (3,4,5,6)}
    for lo,hi in ((0,60),(60,100),(100,150),(150,250),(250,500),(500,1e5)):
        m=(LAM[p]>=lo)&(LAM[p]<hi)
        if m.sum()>4: print(p,lo,hi,m.sum(),'D c0*sqrt(lam)',(C0D[p]*np.sqrt(LAM[p]))[m].mean().round(2),'range c0',C0D[p][m].min().round(3),C0D[p][m].max().round(3),{n:np.median(np.log(c[n][m]/C0D[p][m])).round(3) for n in c})
E
cd $TMPDIR && time v/bin/python c2.py
```

```
whole 60 100 18 D c0*sqrt(lam) 2.43 range c0 0.239 0.294 {3: 0.143, 4: 0.023, 5: -0.08, 6: -0.137}
whole 100 150 22 D c0*sqrt(lam) 2.41 range c0 0.194 0.243 {3: 0.127, 4: 0.002, 5: -0.076, 6: -0.144}
whole 150 250 42 D c0*sqrt(lam) 2.45 range c0 0.147 0.208 {3: 0.132, 4: 0.013, 5: -0.081, 6: -0.155}
whole 250 500 109 D c0*sqrt(lam) 2.45 range c0 0.104 0.164 {3: 0.125, 4: 0.002, 5: -0.08, 6: -0.156}
whole 500 100000.0 235 D c0*sqrt(lam) 2.48 range c0 0.035 0.112 {3: 0.108, 4: -0.0, 5: -0.083, 6: -0.155}
rest 0 60 38 D c0*sqrt(lam) 1.88 range c0 0.184 0.3 {3: 0.394, 4: 0.269, 5: 0.183, 6: 0.095}
rest 60 100 84 D c0*sqrt(lam) 2.15 range c0 0.174 0.295 {3: 0.25, 4: 0.132, 5: 0.046, 6: -0.022}
rest 100 150 31 D c0*sqrt(lam) 2.18 range c0 0.148 0.272 {3: 0.253, 4: 0.131, 5: 0.047, 6: -0.034}
rest 150 250 23 D c0*sqrt(lam) 2.2 range c0 0.14 0.197 {3: 0.232, 4: 0.104, 5: 0.026, 6: -0.045}
rest 250 500 7 D c0*sqrt(lam) 2.1 range c0 0.095 0.135 {3: 0.291, 4: 0.122, 5: 0.066, 6: -0.027}
movement 0 60 15 D c0*sqrt(lam) 1.78 range c0 0.213 0.297 {3: 0.457, 4: 0.351, 5: 0.277, 6: 0.172}
movement 60 100 77 D c0*sqrt(lam) 2.15 range c0 0.155 0.299 {3: 0.248, 4: 0.13, 5: 0.042, 6: -0.032}
movement 100 150 47 D c0*sqrt(lam) 2.23 range c0 0.148 0.277 {3: 0.2, 4: 0.092, 5: 0.013, 6: -0.048}
movement 150 250 22 D c0*sqrt(lam) 2.17 range c0 0.125 0.196 {3: 0.226, 4: 0.117, 5: 0.026, 6: -0.026}
movement 250 500 10 D c0*sqrt(lam) 2.07 range c0 0.11 0.141 {3: 0.324, 4: 0.152, 5: 0.06, 6: 0.012}

real	0m23.396s
user	0m23.038s
sys	0m0.357s
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > $TMPDIR/n.py <<'E'
from pre import *
P=sw.make_pairs(R)
M=sw.mat('Data_Fig4_S10.mat'); x=M['NCs']; f=np.isfinite(x)
print('D finite rest/mvt',f.sum(0),'both periods',(f.all(1)).sum(),'either',f.any(1).sum())
for name,g in (('pairs adjacent rows',f.reshape(-1,2,2)),('halves',f.reshape(2,-1,2).transpose(1,0,2))):
    print(name,'both targets',g.all(1).sum(0),'one',(g.sum(1)==1).sum(0))
# minimal: exact zeros?
print('zeros',(x==0).sum(0))
t=time.time(); nc,sc,low=sw.noise_corr(R,S,P,sw.seed('fig4-noise-corr-rare'),nsur=400); print(time.time()-t)
np.savez(os.environ['TMPDIR']+'/nc.npz',nc=nc,sc=sc.astype('f4'),low=low)
# total counts
tot=np.zeros((len(P),2,2,2))
for k,(i,j) in enumerate(P):
    for d in (0,1):
        for w,p in enumerate(('rest','movement')):
            a,b,q,z=sw.series(R,S,i,j,p,(d,)); tot[k,d,w]=len(a),len(b)
np.save(os.environ['TMPDIR']+'/tot.npy',tot)
for w in (0,1):
    target=f.mean(0)[w]
    m=low[:,:,w].ravel(); print('period',w,'D share',target.round(3),'R mean-count threshold giving it',np.quantile(m,1-target).round(2),'share at >=5,>=10',(m>=5).mean().round(3),(m>=10).mean().round(3),'total threshold',np.quantile(tot[:,:,w].min(-1).ravel(),1-target))
    k=np.isfinite(nc[:,:,w])
    def test(a,b):
        return sw.ks_permutation(a,b)[1]
    for nm,sel in [(f'mean>={h}',low[:,:,w]>=h) for h in (0,2,3,4,5,6,7,8,9,10,12)]+[(f'total>={h}',tot[:,:,w].min(-1)>=h) for h in (100,200,300,400,500)]:
        a=nc[:,:,w][sel&k]; b=sc[:,:,w][sel&k]
        lo,hi=np.percentile(b,[2.5,97.5]); print('  ',nm,len(a),'p',test(a,b).round(3),'sig %',(100*np.mean((a<lo)|(a>hi))).round(1), (a>hi).sum(),(a<lo).sum())
from numpy import abs as A
for w in (0,1):
    a=x[f[:,w],w]; b=np.nan_to_num(M['cNCs'][f[:,w],w])
    print('D',w,'right',sw.ks_permutation(a,b)[1],'left',sw.ks_permutation(-a,-b)[1],'abs',sw.ks_permutation(A(a),A(b))[1])
E
cat > $TMPDIR/d.py <<'E'
from pre import *
# detect on D stored functions
n=np.zeros((len(L['area']),2))
for i,r in enumerate(L['rt']):
    for d in (0,1): n[i,d]=np.round(1500-1000*np.nanmedian(r[d]))
o=dict(area=L['area'],sdf=L['sdf'],isi=L['isi'])
for fit in ('control','all'):
    q=sw.redetect(o,fit,n)
    for k in ('inc','dec'):
        a,b=q[k],L[k]; both=np.isfinite(a)&np.isfinite(b)
        print(fit,k,'stored',np.isfinite(b).sum(),'recomputed',np.isfinite(a).sum(),'both',both.sum(),'equal',(a[both]==b[both]).sum(),'within 1',(abs(a[both]-b[both])<=1).sum(),'median abs diff',np.median(abs(a[both]-b[both])),'neither/agree on presence',(np.isfinite(a)==np.isfinite(b)).mean().round(4))
# trials
t=pd.concat([s['trials'].assign(f=f) for f,s in S.items() if s['trials'] is not None]); v=t[t.valid]
print('valid',len(v),'rt<0',(v.rt<0).sum(),'rt<.1',(v.rt<.1).sum(),'rt>1',(v.rt>1).sum(),'md>1',(v.md>1).sum())
print(v[(v.rt<0)|(v.md>1)][['f','rt','md']].to_string()[:1500])
E
cd $TMPDIR && (v/bin/python n.py > n.out 2>&1 & v/bin/python d.py > d.out 2>&1 & wait); cat n.out d.out
```

```
D finite rest/mvt [332 372] both periods 242 either 462
pairs adjacent rows both targets [119 125] one [ 94 122]
halves both targets [104 123] one [124 126]
zeros [0 0]
1.2243762016296387
period 0 D share 0.383 R mean-count threshold giving it 8.2 share at >=5,>=10 0.582 0.263 total threshold 394.0
Traceback (most recent call last):
  File "/tmp/claude-1001/n.py", line 26, in <module>
    lo,hi=np.percentile(b,[2.5,97.5]); print('  ',nm,len(a),'p',test(a,b).round(3),'sig %',(100*np.mean((a<lo)|(a>hi))).round(1), (a>hi).sum(),(a<lo).sum())
                                                                ^^^^^^^^^^^^^^^
AttributeError: 'float' object has no attribute 'round'
control inc stored 567 recomputed 585 both 547 equal 20 within 1 84 median abs diff 6.0 neither/agree on presence 0.9264
control dec stored 312 recomputed 343 both 277 equal 6 within 1 47 median abs diff 8.0 neither/agree on presence 0.8718
all inc stored 567 recomputed 556 both 555 equal 418 within 1 537 median abs diff 0.0 neither/agree on presence 0.9835
all dec stored 312 recomputed 277 both 277 equal 216 within 1 266 median abs diff 0.0 neither/agree on presence 0.9556
valid 23922 rt<0 52 rt<.1 67 rt>1 0 md>1 35
              f        rt        md
16   I_160719_5 -0.053330  0.389489
24   I_170404_2 -0.129761  0.671867
137  I_170515_1 -0.506634  0.865976
[... 39 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && sed -i "s/'p',test(a,b).round(3)/'p',round(test(a,b),3)/" n.py && cat > e.py <<'E'
from pre import *
rt=[np.concatenate(r) for r in L['rt']]; a=np.concatenate(rt)
print('D rt <0',(a<0).sum(),'of',len(a),'min',np.nanmin(a), 'records',sum((x<0).any() for x in rt))
t=pd.concat([s['trials'].assign(f=f) for f,s in S.items() if s['trials'] is not None]); 
b=t[t.rt<0]; print('all trials rt<0',len(b),'error',b.error.sum(),b[b.valid].f.value_counts().to_dict())
used={f for r in R for f in r['files']}; print('valid & in used files',b[b.valid&b.f.isin(used)].shape[0], 'units in them',sum(any(f in set(b[b.valid].f) for f in r['files']) for r in R))
print(b[b.valid][['start_time','cue_onset_time','movement_start_time','movement_stop_time']].head(4)); print(list(t.columns))
v=t[t.valid&(t.rt>0)]; print('percentiles rt>0',np.percentile(v.rt,[0,1,50,99,100]))
# matched dep record of the same
for i,f in enumerate(L['fname']):
    if 'I_170616_2' in f or 'I_170620_1' in f: print(f,L['ch'][i],[(len(x),(x<0).sum(),x.min().round(3)) for x in L['rt'][i]]); 
E
cat > w.py <<'E'
from pre import *
# trough times, on the first run
W=sw.ap_widths(R,S); pickle.dump(W,open(os.environ['TMPDIR']+'/W.pkl','wb'))
rate=24414.0625/1000
area=np.array([r['area'] for r in R])
tr={a:np.array([(np.argmin(W[i]['wave'])-30)/rate for i in range(len(R)) if W.get(i) and area[i]==a]) for a in sw.AREAS}
lim={a:np.array([(12+np.argmin(W[i]['wave'][12:50])-30)/rate for i in range(len(R)) if W.get(i) and area[i]==a]) for a in sw.AREAS}
for a in tr: print(a,'global trough pct',np.percentile(tr[a],[0,5,25,50,75,95,100]).round(2),'searched',np.percentile(lim[a],[0,5,25,50,75,95,100]).round(2),'within .1 ms of edge',np.mean((lim[a]<-.64)|(lim[a]>.72)).round(3))
E
(v/bin/python n.py > n.out 2>&1 & v/bin/python e.py > e.out 2>&1 & v/bin/python w.py > w.out 2>&1 & wait); cat n.out e.out w.out; date -u
```

```
D finite rest/mvt [332 372] both periods 242 either 462
pairs adjacent rows both targets [119 125] one [ 94 122]
halves both targets [104 123] one [124 126]
zeros [0 0]
1.316396951675415
period 0 D share 0.383 R mean-count threshold giving it 8.2 share at >=5,>=10 0.582 0.263 total threshold 394.0
   mean>=0 742 p 0.0 sig % 7.8 31 27
   mean>=2 625 p 0.0 sig % 7.5 22 25
   mean>=3 530 p 0.01 sig % 7.5 16 24
   mean>=4 477 p 0.0 sig % 7.8 14 23
   mean>=5 432 p 0.005 sig % 7.2 12 19
   mean>=6 361 p 0.013 sig % 7.2 11 15
   mean>=7 309 p 0.028 sig % 7.4 9 14
   mean>=8 292 p 0.025 sig % 7.5 9 13
   mean>=9 254 p 0.077 sig % 8.3 8 13
   mean>=10 195 p 0.163 sig % 6.7 5 8
   mean>=12 135 p 0.475 sig % 6.7 1 8
   total>=100 622 p 0.0 sig % 7.9 23 26
   total>=200 481 p 0.02 sig % 6.4 12 19
   total>=300 379 p 0.02 sig % 8.4 16 16
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/ks2.py <<'E'
from pre import *
M=sw.mat('Data_Fig4_S10.mat'); x=M['NCs']; f=np.isfinite(x)
def two(a,sur):
    n=sur.shape[1]; full=np.sort(sur[np.isfinite(sur)]); 
    def D(q,ref):
        g=np.sort(np.r_[q]); m=len(g)
        Fr=np.searchsorted(ref,g,'right')/len(ref); Fl=np.searchsorted(ref,g,'left')/len(ref); i=np.arange(m)
        return max((( i+1)/m-Fr).max(),(Fl-i/m).max())
    t=D(a,full)
    c=[]
    for k in range(n):
        q=np.sort(sur[:,k]); 
        rest=np.sort(np.delete(sur,k,1).ravel()); c.append(D(q,rest))
    return t,np.mean(np.array(c)>t),np.mean(np.array(c)>=t)
for w,n in ((0,.07),(1,.388)):
    print('D',w,'printed',n,'two-sided',two(x[f[:,w],w],np.nan_to_num(M['cNCs'][f[:,w],w])))
z=np.load(os.environ['TMPDIR']+'/nc.npz'); nc,sc,low=z['nc'],z['sc'],z['low']
for h in (0,8,10):
  for w in (0,1):
    k=np.isfinite(nc[:,:,w])&(low[:,:,w]>=h); print('R mean>=',h,w,k.sum(),two(nc[:,:,w][k],np.nan_to_num(sc[:,:,w][k])))
# CCF peaks: printed p .975,.675,.998 are one-sided as text says
# widths
W=pickle.load(open(os.environ['TMPDIR']+'/W.pkl','rb')); from scipy.signal import resample
area=np.array([r['area'] for r in R]); ani=np.array([r['animal'] for r in R]); ok=[i for i in range(len(R)) if W.get(i)]
fs=24.4140625
def wd(w,lo,hi,after,rng=None):
    w=resample(w,len(w)*8); s0,s1=int((30+lo*fs)*8),int((30+hi*fs)*8); m=s0+np.argmin(w[s0:s1])
    a,b=(m if after else 0),len(w)
    if rng: a,b=max(a,m-int(rng*fs*8)),min(b,m+int(rng*fs*8))
    return abs(a+np.argmax(w[a:b])-m)/fs/8
for lo,hi in ((-.74,.82),(-.4,1.4),(0,1.4),(0,1.6),(-1.2,2.4)):
  for rng in (None,.6,.8,1.,1.2):
    for after in (1,0):
      v=np.array([wd(W[i]['wave'],lo,hi,after,rng) for i in ok]); a=area[ok]
      print((lo,hi),'max within',rng,'after' if after else 'any',{q:v[a==q].mean().round(3) for q in sw.AREAS},'p %.1g'%sw.ranksum(v[a=='GPi'],v[a=='VLa'])[1])
print('up',{q:np.mean([W[i]['up'] for i in ok if area[i]==q]).round(2) for q in sw.AREAS})
E
cd $TMPDIR && time v/bin/python ks2.py
```

```
D 0 printed 0.07 two-sided (0.06908132530120481, 0.07, 0.07)
D 1 printed 0.388 two-sided (0.046720430107526856, 0.3875, 0.3875)
R mean>= 0 0 742 (0.08451819407008077, 0.0, 0.0)
R mean>= 0 1 742 (0.05323450134770891, 0.0275, 0.0275)
R mean>= 8 0 292 (0.0790582191780822, 0.0425, 0.0425)
R mean>= 8 1 324 (0.09033179012345682, 0.005, 0.005)
R mean>= 10 0 195 (0.06855128205128203, 0.335, 0.335)
R mean>= 10 1 246 (0.09832317073170732, 0.01, 0.01)
(-0.74, 0.82) max within None after {'GPi': 0.264, 'VLa': 0.556} p 2e-28
(-0.74, 0.82) max within None any {'GPi': 0.25, 'VLa': 0.467} p 7e-19
(-0.74, 0.82) max within 0.6 after {'GPi': 0.245, 'VLa': 0.449} p 1e-26
(-0.74, 0.82) max within 0.6 any {'GPi': 0.232, 'VLa': 0.394} p 2e-18
(-0.74, 0.82) max within 0.8 after {'GPi': 0.248, 'VLa': 0.495} p 1e-26
(-0.74, 0.82) max within 0.8 any {'GPi': 0.235, 'VLa': 0.432} p 1e-18
(-0.74, 0.82) max within 1.0 after {'GPi': 0.251, 'VLa': 0.511} p 2e-26
(-0.74, 0.82) max within 1.0 any {'GPi': 0.237, 'VLa': 0.449} p 8e-19
(-0.74, 0.82) max within 1.2 after {'GPi': 0.252, 'VLa': 0.517} p 2e-26
(-0.74, 0.82) max within 1.2 any {'GPi': 0.241, 'VLa': 0.45} p 8e-19
(-0.4, 1.4) max within None after {'GPi': 0.263, 'VLa': 0.531} p 5e-28
(-0.4, 1.4) max within None any {'GPi': 0.249, 'VLa': 0.447} p 3e-18
[... 44 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 230,262p claims/schwab-2020.yaml; python3 - <<'E'
t=open('paper/10.1371-journal.pbio.3000829.txt').read()
i=t.find('Statistical testing'); 
while i>0 and i<130000: print(i,t[i:i+2600],'\n---'); i=t.find('Statistical testing',i+50)
i=t.find('We tested the distribution'); print(t.count('one-sided'),[t[max(0,m-200):m+200] for m in [i for i in range(len(t)) if t.startswith('one-sided',i)][:4]])
E
sed -n '/^- id: fig4-ccf-rare/,/^- id: table2-ccf/p' claims/schwab-2020.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/g.py <<'E'
from pre import *
# rest: rel events; surrogate variant 'inside' prototype timing; P count
P=sw.make_pairs(R)
from collections import Counter
f=S['I_170616_2']; print(f['name'],f['trials'][['cue_onset_time','movement_start_time']].describe().round(1).to_string()[:400])
# list one file's groups
h=sw.open_nwb(S['I_160623_4']['asset'])
def walk(g,p='',d=0):
    for k in g:
        if d<3: print(p+'/'+k, getattr(g[k],'shape','')) 
        if hasattr(g[k],'keys') and d<2: walk(g[k],p+'/'+k,d+1)
walk(h)
print(list(h['general/extracellular_ephys/electrodes']))
E
cd $TMPDIR && v/bin/python g.py | head -150
```

```
I_170616_2        cue_onset_time  movement_start_time
count           108.0                125.0
mean            459.6                483.7
std             274.3                271.4
min              14.4                 14.6
25%             230.0                261.8
50%             449.0                478.8
75%             686.4                706.1
max             956.1                955.3
/acquisition 
/acquisition/ElectricalSeries 
/acquisition/ElectricalSeries/data (9504768, 16)
/acquisition/ElectricalSeries/electrodes (16,)
/acquisition/ElectricalSeries/starting_time ()
/analysis 
/file_create_date (1,)
/general 
/general/MPTPMetaData 
/general/devices 
/general/devices/DeviceEcephys 
[... 62 more lines not kept]
```

**Agent**

Everything I need is settled, so I'm editing the helper now.

**Agent calls Bash**

```bash
cp entries/schwab-2020/schwab.py $TMPDIR/schwab.orig.py; cat > $TMPDIR/edit.py <<'E'
p='entries/schwab-2020/schwab.py'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
r("""- Surprise S = -log(P): the natural logarithm, and P the chance of as many spikes as the burst has, or more, in
  its duration (Legendy and Salcman). Assumed, as these give the paper's mean durations of bursts and pauses;
  base 10 and a count of intervals are variants (`bursts_pauses`).
- Minimum detectable correlation c0: the paper gives no time course for the imposed correlation. `c0` puts it on a
  number of neighbouring 1 ms lags, and the notebook takes the number whose c0, relative to the 95th percentile of
  the surrogate peaks, comes nearest to the deposit's (assumption).
""","""- Surprise S = -log(P): P is the chance that a Poisson train has as many spikes as the burst, or more, in the burst's
  duration, which is Legendy and Salcman's definition of the measure (the Methods' reference 102). "log" is read as
  the natural logarithm, its usual meaning without a base and that of MATLAB's `log`, the language of the paper's
  scripts. Both are assumptions, as the paper gives no code; base 10 and a count of intervals are variants
  (`bursts_pauses`).
- Minimum detectable correlation c0: the paper gives no time course for the imposed correlation. `c0` puts it on a
  number of neighbouring 1 ms lags. The number is found from the deposit alone: `stored_counts` recovers the expected
  coincidence count of each deposited pair, and the notebook takes, per period, the number of lags whose simulated
  c0 at those counts is nearest to the c0 stored for the same pairs (assumption).
- Search for the trough of an action potential from 0.4 ms before to 1.4 ms after the stored spike time, as the
  troughs lie 0.5 to 1.2 ms after it (`_width`; a choice, as the paper gives none; other windows are shown).
""")
r("            s['duration'] = raw['data'].shape[0] / s['rate']\n","""            s['duration'] = raw['data'].shape[0] / s['rate']
            s['holds'] = sorted({f'{a}/{b}' for a in ('acquisition', 'processing', 'intervals', 'stimulus/presentation', 'analysis')
                                 if a in f for b in f[a]} | {'electrodes: ' + c for c in e}
                                | {'trials: ' + c for c in (g if g is not None else [])}
                                | {'units: ' + c for c in (f['units'] if 'units' in f else [])})
""")
r('''file) and valid_b (per direction)."""''','''file) and valid_b (per direction). valid_c is valid with the trials whose movement starts before the cue counted
    as errors."""''')
r("""    g = [ok & (d == k) for k in (0, 1)]
    t['valid_b']""","""    early = ok & ~(rt <= 0)
    t['valid_c'] = early & ~_outlier(rt, [early]) & ~_outlier(md, [early])
    g = [ok & (d == k) for k in (0, 1)]
    t['valid_b']""")
r('''(rows are waveforms); the spike is within 0.6 ms of its time."""''','''(rows are waveforms, with the spike time at sample 30
    of 90). The minimum is searched from 0.4 ms before to 1.4 ms after the spike time, the maximum over the whole cut (1.2
    ms before to 2.5 ms after)."""''')
r("    lo, hi = 12 * up, 50 * up\n","    lo, hi = 20 * up, 64 * up\n")
r("def series(R, S, i, j, period, dirs=(0, 1)):\n","def series(R, S, i, j, period, dirs=(0, 1), null=False):\n")
r('''    trials, the length, and the time covered (ms)."""''','''    trials, the length, and the time covered (ms). null=True pairs trains that cannot be synchronous: the VLa train
    is taken from the next trial, or, for whole recordings, moved by half the recording, end to start."""''')
r("""            seg = [(o + WINDOW[period][0], 500) for o in t.movement_start_time.values]
        for s0, D in seg:
            for l, st in ((g, a['spikes'][x]), (v, b['spikes'][y])):
                q = st[np""","""            seg = [(o + WINDOW[period][0], 500) for o in t.movement_start_time.values]
        gs, vs = a['spikes'][x], b['spikes'][y]
        if null and period == 'whole':
            vs = np.sort((vs + D / 2000) % (D / 1000))
        for k, (s0, D) in enumerate(seg):
            for l, st, s0 in ((g, gs, s0), (v, vs, seg[(k + null) % len(seg)][0])):
                q = st[np""")
r("nsur=400, kind='GPi-VLa', threads=4):\n    \"\"\"CCFs (pairs by 41","nsur=400, kind='GPi-VLa', threads=4,\n         null=False):\n    \"\"\"CCFs (pairs by 41")
r("series(R, S, *P[k], period, dirs)\n        if not","series(R, S, *P[k], period, dirs, null)\n        if not")
r('''def ks_permutation(x, sur):
    """Statistical testing, paragraph 2: x (n) against surrogates (n by sets). p is the share of control statistics
    above the test statistic."""''','''def ks_left(x, y_sorted):
    """The one-sided statistic the other way, large when x lies to the left of y."""
    x = np.sort(x)
    return max(0., (np.arange(1, len(x) + 1) / len(x) - np.searchsorted(y_sorted, x, side='right') / len(y_sorted)).max())


def ks_permutation(x, sur, two_sided=False):
    """Statistical testing, paragraph 2: x (n) against surrogates (n by sets). p is the share of control statistics
    above the test statistic. The Methods' statistic is one-sided, for a shift to the right; two_sided takes the larger of the
    two directions."""''')
r("    test = ks_right(x, allv)\n","    test = max(ks_right(x, allv), ks_left(x, allv)) if two_sided else ks_right(x, allv)\n")
r("""        ctl[k] = max(0., (cnt / (N - m) - np.arange(m) / m).max())
""","""        ctl[k] = max(0., (cnt / (N - m) - np.arange(m) / m).max())
        if two_sided:
            below = np.searchsorted(full, q, side='right') - np.searchsorted(q, q, side='right')
            ctl[k] = max(ctl[k], (np.arange(1, m + 1) / m - below / (N - m)).max())
""")
r("def c0(lam, seed_, shape=2, nsim=400):","""def stored_counts():
    \"\"\"Per period, for the deposited pairs with a CCF: the expected number of coincidences per 1 ms lag, (GPi spikes)(VLa
    rate), and the stored c0. A surrogate CCF is a count divided by that number, so its values at one lag differ
    between surrogates by multiples of its inverse, which gives the number. c0 is stored before pairs above 0.3 are left out, for
    more pairs than have a CCF; those at or below 0.3 are as many and in the same order. Also the largest departure from a multiple.\"\"\"
    x, y = mat('Data_Fig4_S10.mat'), mat('Data_S11.mat')
    out = {}
    for e, p in enumerate(PERIODS):
        c = x['CCF'][e]
        k = np.isfinite(c).all(0) & (np.abs(c).sum(0) > 0)
        v = np.sort(x['cCCF'][e][20][k] if x['cCCF'][e].shape[0] == 41 else x['cCCF'][e][:, 20][:, k].T, 1).astype(float)
        d = np.diff(v, axis=1)
        d[d < 1e-8] = np.inf
        step = np.array([np.median(q[q < 1.5 * q.min()]) for q in d])
        m = (v - v[:, :1]) / step[:, None]
        z = y['c0'][e][y['c0'][e] <= .3]
        assert len(z) == k.sum()
        out[p] = 1 / step, z, float(np.abs(m - np.round(m)).max())
    return out


def c0(lam, seed_, shape=2, nsim=400):""")
r("def triggered(R, S, P, seed_, log='ln', count='spikes', rest_only=False, surrogate='shuffle', align='movement', nsur=400,\n              threads=4):","def triggered(R, S, P, seed_, log='ln', count='spikes', rest_only=False, surrogate='shuffle', align='movement', nsur=400,\n              threads=4, inside=False):")
r('''    periods that are left out of the search for events."""''','''    periods that are left out of the search for events. inside drops a shuffled event that lands outside the rest segment it
    is moved to, which happens when that segment is shorter."""''')
r("""                    x = ref[good[perm[pos]]] + rel
""","""                    to = good[perm[pos]]
                    x = ref[to] + rel
                    if inside:
                        x = x[(x >= A[to]) & (x <= B[to])]
""")
open(p,'w').write(s)
E
python3 $TMPDIR/edit.py; python3 -c "
import scipy.io" 2>/dev/null; cat > $TMPDIR/h.py <<'E'
from pre import *
x=sw.mat('Data_Fig4_S10.mat'); print([q.shape for q in x['CCF']],[q.shape for q in x['cCCF']])
r=sw.stored_counts(); L0,_=pickle.load(open(os.environ['TMPDIR']+'/lam.pkl','rb'))
for p in r: print(p,len(r[p][0]),np.allclose(r[p][0],L0[p]),r[p][2])
print(sw.ks_permutation(x['NCs'][np.isfinite(x['NCs'][:,0]),0],np.nan_to_num(x['cNCs'][np.isfinite(x['NCs'][:,0]),0]),True))
e=sw.load_emg('G'); print('EMG',e[2][[0,-1]], sw.load_emg('I')[2][[0,-1]])
E
cd $TMPDIR && v/bin/python h.py
```

```
Exit code 1
[(41, 432), (41, 432), (41, 432)] [(432, 41, 400), (432, 41, 400), (432, 41, 400)]
Traceback (most recent call last):
  File "/tmp/claude-1001/h.py", line 3, in <module>
    r=sw.stored_counts(); L0,_=pickle.load(open(os.environ['TMPDIR']+'/lam.pkl','rb'))
  File "entries/schwab-2020/schwab.py", line 770, in stored_counts
    v = np.sort(x['cCCF'][e][20][k] if x['cCCF'][e].shape[0] == 41 else x['cCCF'][e][:, 20][:, k].T, 1).astype(float)
                                                                        ~~~~~~~~~~~~~~~~~~~^^^^^^
IndexError: boolean index did not match indexed array along axis 1; size of axis is 400 but size of corresponding boolean axis is 432
```

**Agent calls Bash**

```bash
cat > $TMPDIR/ed2.py <<'E'
p='entries/schwab-2020/schwab.py'; s=open(p).read()
a="v = np.sort(x['cCCF'][e][20][k] if x['cCCF'][e].shape[0] == 41 else x['cCCF'][e][:, 20][:, k].T, 1).astype(float)"
assert a in s; s=s.replace(a,"v = np.sort(x['cCCF'][e][k, 20].astype(float), 1)                # pairs by surrogates, at lag 0")
open(p,'w').write(s)
E
python3 $TMPDIR/ed2.py; cd $TMPDIR; v/bin/python h.py
cat > i.py <<'E'
from pre import *
P=sw.make_pairs(R)
t=time.time(); sw.triggered(R,S,P[:2],0,nsur=2); print('compile',time.time()-t)
t=time.time(); C=sw.ccfs(R,S,P[:40],'whole',1); print('40 whole',time.time()-t)
t=time.time(); C=sw.ccfs(R,S,P[:40],'whole',1,null=True); print('40 null',time.time()-t,len(C['ccf'])); C=sw.ccfs(R,S,P[:40],'rest',1,null=True); print(len(C['ccf']))
for kw in ({},dict(inside=True)):
    t=time.time(); x=sw.triggered(R,S,P[:40],1,nsur=100,**kw); print('trig',time.time()-t,[sw.first_below(q['ta'].mean(0),q['sur'])[:2] for q in x])
E
v/bin/python i.py
```

```
[(41, 432), (41, 432), (41, 432)] [(432, 41, 400), (432, 41, 400), (432, 41, 400)]
whole 427 True 2.2140511646284722e-10
rest 183 True 1.3073986337985843e-12
movement 172 True 3.723243935382925e-12
(0.06910348159555513, 0.07, 0.07317540840051935)
EMG [-0.50036735  0.50036735] [-0.50036735  0.50036735]
compile 2.068847179412842
40 whole 7.164208650588989
40 null 4.0443055629730225 39
37
trig 1.1788225173950195 [(None, None), (None, None), (62, None)]
trig 1.1293952465057373 [(None, None), (None, None), (68, None)]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py entries/schwab-2020/units_and_responses.ipynb 34 40 | cut -c1-900; date -u
```

```
#### [34] markdown 
### Ramps in the hold period

Claim `hold-period-ramps`. "The firing rate of most units ramps during the start-position hold period (97% of GPi and 98% of VLa units with a significant linear trend); slopes are distributed symmetrically around zero (49% positive, 51% negative), without a difference between GPi and VLa (rank sum p = 0.29)."

#### [35] code ['claim:hold-period-ramps']
def ramps(b, lo, hi, area):
    sig = (lo > 0) | (hi < 0)
    out = {a: sig[area == a].any(1).mean() * 100 for a in sw.AREAS}
    out["x"] = (b[sig] > 0).mean() * 100
    p, n = ((b > 0) & sig).any(1), ((b < 0) & sig).any(1)
    out["y"] = 100 * (p & ~n).sum() / ((p ^ n).sum())
    out["all"] = sw.ranksum(b[area == "GPi"].ravel(), b[area == "VLa"].ravel())[1]
    out["sig"] = sw.ranksum(np.where(sig, b, np.nan)[area == "GPi"].ravel(), np.where(sig, b, np.nan)[area == "VLa"].ravel())[1]
    out["mean"] = [round(np.nanmean(b[area == a]), 2) for a in sw.AREAS]
    out["chi"] = sw.chi2([[((b > 0) & sig)[area == a].sum(), ((b < 0) & sig)[area == a].sum()] for a in sw.AREAS])[1]
    out["both"] = int((p & n).sum())
    return out
def show(k, r):
    print(f"{k:34s} units with a slope: GPi {r['GPi']:.1f}%, VLa {r['VLa']:.1f}%; positive (x) {r['x']:.1f}% of slopes, (y) {r['y']:.1f}% of one-sign units ({r['both']} have both); "
[... 47 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nbed.py <<'E'
import json,sys
class NB:
    def __init__(s,p): s.p=p; s.raw=open(p).read(); s.nb=json.loads(s.raw); s.c=s.nb['cells']
    def src(s,c): return ''.join(c['source'])
    def set(s,c,t): c['source']=t.splitlines(True)
    def tag(s,t): 
        l=[c for c in s.c if t in c['metadata'].get('tags',[])]; assert len(l)==1,(t,len(l)); return l[0]
    def rep(s,c,a,b,n=1):
        t=s.src(c); assert t.count(a)==n,(t.count(a),a[:90]); s.set(c,t.replace(a,b))
    def after(s,c,cell): s.c.insert(s.c.index(c)+1,cell)
    def find(s,x):
        l=[c for c in s.c if x in s.src(c)]; assert len(l)==1,(x,len(l)); return l[0]
    def new(s,kind,text,tags=()):
        import hashlib
        d=dict(cell_type=kind,id=hashlib.md5(text.encode()).hexdigest()[:8],metadata=dict(tags=list(tags)) if tags else {},source=text.splitlines(True))
        if kind=='code': d.update(execution_count=None,outputs=[])
        return d
    def save(s): open(s.p,'w').write(json.dumps(s.nb,indent=1,ensure_ascii=False)+'\n')
E
cp entries/schwab-2020/*.ipynb $TMPDIR/; python3 - <<'E'
import json;n=json.load(open('entries/schwab-2020/pairs.ipynb'));print(n['nbformat'],n['nbformat_minor'],n['cells'][1].keys());r=open('entries/schwab-2020/pairs.ipynb').read();print(json.dumps(n,indent=1,ensure_ascii=False)+'\n'==r)
E
cat > $TMPDIR/u.py <<'E'
import sys,os; sys.path.insert(0,os.environ['TMPDIR'])
from nbed import NB
n=NB('entries/schwab-2020/units_and_responses.ipynb'); c=n.c
# early trials
t4=n.find('Sessions without a trial table:')if 0 else [x for x in c if 'print("Targets:"' in n.src(x)][0]
f=n.new('code','''# What the files hold: groups, and columns of the electrode, trial and unit tables, over every pre-MPTP file
from collections import Counter
hold = Counter(k for s in S.values() for k in s["holds"])
print(f"Contents of the {len(S)} pre-MPTP files, with the number of files that have each:")
for part in ("acquisition", "processing", "intervals", "stimulus", "analysis", "electrodes", "trials", "units"):
    print(f"  {part}:", {k.split("/", 1)[-1].split(": ")[-1]: v for k, v in sorted(hold.items()) if k.startswith(part)})
print("Names with stim, SCP or map:", [k for k in hold if any(w in k.lower().replace("stimulus/", "") for w in ("stim", "scp", "map"))])''',['sanity'])
n.after(t4,f)
g=n.tag('finding-no-return-times')
n.after(g,n.new('code','''# Trials whose movement starts before the go cue
e = pd.concat([s["trials"].assign(f=f) for f, s in S.items() if s["trials"] is not None])
e = e[e.rt <= 0]
print(f"{len(e)} trials in {e.f.nunique()} files have movement_start_time before cue_onset_time, by animal {e.f.str[0].value_counts().to_dict()}; with an error_onset_time: {int(e.error_onset_time.notna().sum())}")
print(f"{int(e.valid.sum())} of them pass the paper's outlier rule, by file: {e[e.valid].f.value_counts().to_dict()}; in files with units of the paper: {int((e.valid & e.f.isin(used_files)).sum())}; in sessions of the deposit's behaviour table: {int((e.valid & e.f.isin(M.f)).sum())}")
print("Examples:"); print(e[e.valid][["f", "cue_onset_time", "movement_start_time", "movement_stop_time"]].head(3).round(3).to_string(index=False))
print(f"Smallest reaction time stored in the deposit: {min(np.min(x) for r in L['rt'] for x in r):.3f} s")''',['finding-movement-before-cue']))
# variants
v=[x for x in c if 'jobs = [(R, {})' in n.src(x)][0]
n.rep(v,'A["D"] = L\n','''A["D"] = L
twice = np.array([r["files"] == ["G_140728_1"] and r["ch"] == 2 and r["area"] == "GPi" for r in R])
A["R once"] = sw.subset(A["R"], ~twice)
print("GPi units left out as the second record of one neuron:", twice.sum())
''')
n.rep(v,'"R as deposit", "000947 units"]\n','"R as deposit", "R once", "000947 units"]\n')
n.rep(n.find('| 000947 units | R'),"| 000947 units |","| R once | R without channel 2 of G_140728_1, the second record of one GPi neuron (see the problems below) |\n| 000947 units |")
for tag,q in (('claim:directional-units','A[k]) for k in ("R", "D", "R cue both", "R valid b", "R fit all", "R as deposit", "000947 units")'),
              ('claim:figs6b-form-consistent-across-directions','"R fit all", "R as deposit", "000947 units"'),('claim:figs8df-ten-percent-latencies','"R fit all", "R as deposit", "000947 units"'),('claim:figs8ac-preferred-direction-latencies','"R fit all", "R as deposit", "000947 units"')):
    n.rep(n.tag(tag),q,q.replace('"R as deposit", ','"R as deposit", "R once", '))
# detection fidelity
d=n.tag('finding-deposit-methods')
n.set(d,n.src(d)+'''
# the detection run on the deposit's own mean functions, against its stored onsets
nq = np.round(np.array([[1500 - 1000 * np.nanmedian(x) for x in r] for r in L["rt"]]))
for fit, t in (("all", "-1500 ms to the cue"), ("control", "the 700 ms of the Methods")):
    o = sw.redetect(dict(area=L["area"], sdf=L["sdf"], isi=L["isi"]), fit, nq)
    for k, w in (("inc", "increases"), ("dec", "decreases")):
        a, b = o[k], L[k]
        both = np.isfinite(a) & np.isfinite(b)
        print(f"Deposit's functions, trend over {t}, {w}: {np.isfinite(b).sum()} stored, {np.isfinite(a).sum()} found, {both.sum()} in both; of these {np.mean(a[both] == b[both]):.1%} have the stored onset, {np.mean(abs(a[both] - b[both]) <= 1):.1%} within 1 ms")''')
# widths
w=n.tag('claim:table1-ap-width')
n.rep(w,'x = get("mean_any")\n','x = get("mean_after")\n'); n.rep(w,'"   (a)(ii), {a}:','"   (a)(i), {a}:') if '"   (a)(ii), {a}:' in n.src(w) else n.rep(w,'(a)(ii), {a}','(a)(i), {a}')
n.rep(w,'for lo, hi in ((-.4, .8), (-.4, 1.2), (-.8, 1.6), (-1.2, 2.4)):','''trough = np.array([(np.argmin(W[i]["wave"]) - 30) / 24.4140625 if ok[i] else np.nan for i in range(len(R))])
for a in sw.AREAS:
    q = trough[(area == a) & ok]
    print(f"Time of the lowest point of the mean waveform after the stored spike time, {a}: percentiles 0, 5, 25, 50, 75, 95, 100 {np.percentile(q, [0, 5, 25, 50, 75, 95, 100]).round(2)} ms; outside the searched -0.4 to 1.4 ms: {np.sum((q < -.4) | (q > 1.4))} of {len(q)}")
print("Other windows for the whole waveform, or for the minimum alone (maximum up to 2.46 ms after the spike time):")
for lo, hi in ((-.4, 1.2), (-.4, 1.6), (-.4, 2.), (-1.2, 2.4)):''')
n.set(w,n.src(w)+'''
def minimum_in(w, lo, hi, after):
    w = resample(w, len(w) * up)
    a = int((30 + lo * 24.4140625) * up)
    m = a + np.argmin(w[a:int((30 + hi * 24.4140625) * up)])
    return abs((m + np.argmax(w[m:]) if after else np.argmax(w)) - m) / (24.4140625 * up)
for lo, hi in ((-.74, .82), (0, 1.4), (-.4, 1.8), (-1.2, 2.4)):
    for after in (True, False):
        print(line(f"   minimum in {lo} to {hi} ms, {'after the minimum' if after else 'largest'}", np.array([minimum_in(W[i]["wave"], lo, hi, after) if ok[i] else np.nan for i in range(len(R))])))''')
# behaviour
b=n.tag('claim:behavior-rt-mt')
n.rep(b,'''rows = []
for f, s in S.items():
    t = s["trials"]
    if t is not None:
        for d in (0, 1):
            x = t[t.valid & (t.d == d)]
            if len(x):
                rows.append(''','''def table(valid):
    rows = []
    for f, s in S.items():
        t = s["trials"]
        for d in (0, 1) if t is not None else ():
            x = t[t[valid] & (t.d == d)]
            if len(x):
                rows.append(''')
n.rep(b,'B = pd.DataFrame(rows)\n','    return pd.DataFrame(rows)\nB, Bc = table("valid"), table("valid_c")\n')
n.rep(b,'"all pre-MPTP sessions": B}','"all pre-MPTP sessions": B,\n        "sessions of the deposit\'s table, trials that start before the cue left out": Bc[Bc.f.isin(M.f)], "all pre-MPTP sessions, trials that start before the cue left out": Bc}')
e=n.tag('claim:behavior-error-rates')
n.rep(e,'b=(~t.valid_b).mean() * 100)','b=(~t.valid_b).mean() * 100, c=(~t.valid_c).mean() * 100)')
n.rep(e,'outliers per direction {g.b.mean():.2f}%"','outliers per direction {g.b.mean():.2f}%, with starts before the cue as errors {g.c.mean():.2f}%"')
m=n.tag('claim:figs3-emg-onset')
n.rep(m,'median cue {cue:.0f} ms, muscles {names}"','median cue {cue:.0f} ms, trace from {t[0] * 1000:.0f} to {t[-1] * 1000:.0f} ms, so {cue - t[0] * 1000:.0f} ms of control before the cue and not 700, muscles {names}"')
n.save()
E
python3 $TMPDIR/u.py
```

```
4 5 dict_keys(['cell_type', 'execution_count', 'id', 'metadata', 'outputs', 'source'])
True
```

**Agent calls Bash**

```bash
cat > $TMPDIR/p.py <<'E'
import sys,os; sys.path.insert(0,os.environ['TMPDIR'])
from nbed import NB
n=NB('entries/schwab-2020/pairs.ipynb'); c=n.c
x=[q for q in c if n.src(q).startswith('import os, time, warnings')][0]
n.rep(x,'P, PG = sw.make_pairs(R), sw.make_pairs(R, "GPi-GPi")\n','P, PG = sw.make_pairs(R), sw.make_pairs(R, "GPi-GPi")\nown = sw.records_own(S)                                           # variant: every unit of 000947 that meets the Methods\' minima\nPO = sw.make_pairs(own)\n')
s=[q for q in c if '# D: the deposit\'s stored CCFs' in n.src(q)][0]
n.set(s,n.src(s)+'''
# where the pairs that are missing in R come from: pairs of units with a file in common, by the paper's own list and by 000947
F = [dict(files=f.split("/"), area=a, animal=k, ch=c) for f, a, k, c in zip(L["fname"], L["area"], L["animal"], L["ch"])]
PL = sw.make_pairs(F)
print(f"GPi-VLa pairs: {len(PL)} from the {len(F)} units of the paper's list, {len(P)} from the {len(R)} found in 000947, {len(PO)} from 000947's own {len(own)} units, and {len(nc['NCs']) // 2} in the deposit's noise correlations; GPi-GPi pairs {len(sw.make_pairs(F, 'GPi-GPi'))} from the list and {len(PG)} from R")
print("Units by area: list", {a: int((L["area"] == a).sum()) for a in sw.AREAS}, "000947's own", {a: sum(r["area"] == a for r in own) for a in sw.AREAS})''')
k=n.tag('claim:ccf-sensitivity')
src=n.src(k); a=src.index('# The width of the imposed'); b=src.index('for k in SEEDS:')
src=src[:a]+'''# The width of the imposed correlation is not in the paper. It is found from the deposit alone: each deposited pair's expected
# coincidence count comes out of its surrogates, c0 is simulated at that count, and compared with the c0 stored for the same pair.
ST = sw.stored_counts()
print("Deposited pairs: expected coincidences per 1 ms lag, percentiles 10, 50, 90:", {p: np.percentile(v[0], [10, 50, 90]).round(0) for p, v in ST.items()}, "| largest departure of a surrogate from a whole count", f"{max(v[2] for v in ST.values()):.1g}")
FIT = {}
for n in (1, 2, 3, 4, 5, 6, 8, 11):
    q = {p: np.log(sw.c0(ST[p][0], sw.seed("ccf-sensitivity") + e, n) / ST[p][1]) for e, p in enumerate(sw.PERIODS)}
    FIT[n] = {p: np.median(v) for p, v in q.items()}
    print(f"D, correlation on {n:2d} lags, log of simulated over stored c0, median (SD):", {p: f"{np.median(v):.3f} ({v.std():.3f})" for p, v in q.items()})
WIDTH = {p: min(FIT, key=lambda n: abs(FIT[n][p])) for p in sw.PERIODS}
l, z, _ = ST["whole"]
cut = np.quantile(l, [0, .25, .5, .75, 1])
sim = sw.c0(l, sw.seed("ccf-sensitivity"), WIDTH["whole"])
print(f"Whole recordings, {WIDTH['whole']} lags, median log ratio by quarter of the counts:", [round(np.median(np.log(sim / z)[(l >= a) & (l <= b)]), 3) for a, b in zip(cut[:-1], cut[1:])], "| at the deposit's counts it gives c0 at 90, 50, 10% of pairs", np.percentile(sim, [90, 50, 10]).round(3) * 100, "%, stored", np.percentile(z, [90, 50, 10]).round(3) * 100, "%")
print("Lags taken:", WIDTH)
C0 = {}
for n in (1, 2, 3, 4, 5, 6, 8, 11):
    C0[n] = {p: sw.c0(C[p]["lam"], sw.seed("ccf-sensitivity") + e, n) for e, p in enumerate(sw.PERIODS)}
    a = C0[n]["whole"]; b = a[a <= .3]
    print(f"R, correlation on {n:2d} lags, whole recordings, c0 at 90, 50, 10% of pairs: kept pairs (n = {len(b)}) {np.percentile(b, [90, 50, 10]).round(4) * 100}%, all pairs (n = {len(a)}) {np.percentile(a, [90, 50, 10]).round(4) * 100}%")
CT = {p: C0[WIDTH[p]][p] for p in sw.PERIODS}
KEEP = {p: CT[p] <= .3 for p in sw.PERIODS}
print("Pairs kept:", {p: f"{KEEP[p].sum()} of {len(KEEP[p])}" for p in sw.PERIODS})
'''+src[b:]
src=src.replace('sw.seed("ccf-sensitivity", k), WIDTH)','sw.seed("ccf-sensitivity", k), WIDTH["whole"])').replace('C0[WIDTH]["whole"][k]','CT["whole"][k]').replace('C0[WIDTH][p][KEEP[p]]','CT[p][KEEP[p]]')
assert 'C0[WIDTH]' not in src
n.set(k,src)
q=n.find('Q = {("R", k)')
n.rep(q,'for n in (2, 11):\n','for n in (2, 4, 5, 11):\n')
n.rep(q,'for a in "GI":\n    Q[f"R, {a}", 0]','''once = lambda ps: np.array([not (R[i]["files"] == ["G_140728_1"] and R[i]["ch"] == 2) for i, _ in ps])
Q["R, one GPi neuron counted once", 0] = {p: sw.summary(C[p]["ccf"], C[p]["sur"], keep=KEEP[p] & once(C[p]["pairs"])) for p in sw.PERIODS}
co = {p: sw.ccfs(own, S, PO, p, sw.seed("fig4-ccf-rare") + j) for j, p in enumerate(sw.PERIODS)}
Q["000947 units", 0] = {p: sw.summary(co[p]["ccf"], co[p]["sur"], keep=sw.c0(co[p]["lam"], sw.seed("ccf-sensitivity") + e, WIDTH[p]) <= .3) for e, p in enumerate(sw.PERIODS)}
null = run(P, null=True)                                          # trains that cannot be synchronous
Q["null, trains out of step", 0] = {p: sw.summary(null[p]["ccf"], null[p]["sur"], keep=sw.c0(null[p]["lam"], sw.seed("ccf-sensitivity") + e, WIDTH[p]) <= .3) for e, p in enumerate(sw.PERIODS)}
for a in "GI":
    Q[f"R, {a}", 0]''')
d=n.tag('claim:ccf-direction-specific')
n.rep(d,'+ 10 + d, WIDTH) <= .3','+ 10 + d, WIDTH["movement"]) <= .3')
# GPi pairs
g=n.tag('claim:figs12-gpi-gpi-synchrony-low')
src=n.src(g)
src=src.replace('''    return x, o, int(((m < x["lo"]) | (m > x["hi"])).sum()), m
def line(name, x, o, out):
''','''    y = sw.summary(ccf, sur, slice(15, 26), keep=~o)                # variant: the band made again without the outliers
    x["again"] = y["out"]
    return x, o, int(((m < x["lo"]) | (m > x["hi"])).sum()), m
def line(name, x, o, out):
''').replace('without them outside at {out} lags")','without them outside at {out} lags (band made again without them: {x[\'again\']})")')
a=src.index('for k in SEEDS:'); b=src.index('D12 = sw.load_ccf')
src=src[:a]+'''twice = lambda i, j: R[i]["files"] == ["G_140728_1"] and {R[i]["ch"], R[j]["ch"]} == {1, 2}    # one neuron, not a pair
print("GPi-GPi pairs:", len(PG), "of which one neuron listed twice:", sum(twice(i, j) for i, j in PG))
for k in SEEDS:
    c = sw.ccfs(R, S, PG, "whole", sw.seed("figs12-gpi-gpi-synchrony-low", k), kind="GPi-GPi")
    c1 = sw.c0(c["lam"], sw.seed("figs12-gpi-gpi-synchrony-low", k) + 1, WIDTH["whole"]) <= .3
    dup = np.array([twice(i, j) for i, j in c["pairs"]])
    kk = c1 & ~dup
    x, o, out, m = gpi(c["ccf"][kk], c["sur"][kk])
    line(f"R, seed + {1000 * k}", x, o, out)
    line(f"   with the neuron listed twice", *gpi(c["ccf"][c1], c["sur"][c1])[:3])
    if k == 0:
        kp = [q for q, z in zip(c["pairs"], kk) if z]
        print("   outliers:", [(R[i]["files"], int(R[i]["ch"]), int(R[j]["ch"]), round(float(v), 2)) for (i, j), v, z in zip(kp, x["peak"], o) if z])
        line("   unscaled deviation", *gpi(c["ccf"][kk], c["sur"][kk], scale=1.)[:3])
        line("   every pair, whatever its c0", *gpi(c["ccf"][~dup], c["sur"][~dup])[:3])
        c5 = (sw.c0(c["lam"], sw.seed("figs12-gpi-gpi-synchrony-low", k) + 1, 5) <= .3) & ~dup
        line("   c0 on 5 lags", *gpi(c["ccf"][c5], c["sur"][c5])[:3])
        for a in "GI":
            z = who(kp) == a
            line(f"   {a}", *gpi(c["ccf"][kk][z], c["sur"][kk][z])[:3])
        near = np.array([abs(R[i]["ch"] - R[j]["ch"]) for i, j in kp])
        print("   significant pairs by distance in channel numbers:", {n: (int(x["sig"][near == n].sum()), int((near == n).sum())) for n in np.unique(near)})
'''+src[b:]
n.set(g,src)
# noise
z=n.find('def noise(nc, sc):')
n.rep(z,'abs=sw.ks_permutation(abs(a), abs(b))[1])','abs=sw.ks_permutation(abs(a), abs(b))[1], two=sw.ks_permutation(a, b, True)[1])')
n.rep(z,'for least in (5, 10): ','for least in (5, 8, 10): ')
n.rep(z,'N["R, scores beyond 3 either way", 0]','''N["000947 units", 0] = noise(*sw.noise_corr(own, S, PO, sw.seed("fig4-noise-corr-rare"))[:2])
o = once(P)
x = sw.noise_corr(R, S, P, sw.seed("fig4-noise-corr-rare"))
LOW = x[2]
N["R, one GPi neuron counted once", 0] = noise(*(q[o] for q in x[:2]))
N["R, scores beyond 3 either way", 0]''')
f=n.tag('finding-deposit-noise-pairs')
n.rep(f,'low = sw.noise_corr(R, S, P, 0, nsur=2)[0]','low, _, per_trial = sw.noise_corr(R, S, P, 0, nsur=2)')
n.set(f,n.src(f)+'''
kept = np.isfinite(x).mean(0)
print("Smallest mean count per trial, of the sparser unit, that would keep the deposit's share of R's pairs and targets, rest and movement:", [round(float(np.quantile(per_trial[:, :, w], 1 - kept[w])), 2) for w in (0, 1)])
for least in (1, 2, 5, 7, 8, 9, 10):
    print(f"   at least {least} spikes per trial: {[int((per_trial[:, :, w] >= least).sum()) for w in (0, 1)]} of {per_trial[:, :, 0].size} = {[round(100 * float((per_trial[:, :, w] >= least).mean()), 1) for w in (0, 1)]}%")
trials = np.array([[sum(int((S[f]["trials"].valid & (S[f]["trials"].d == d)).sum()) for f, _, _ in sw.shared(R[i], R[j])) for d in (0, 1)] for i, j in P])
for least in (10, 100, 200, 400):
    print(f"   at least {least} spikes over all trials: {[int((per_trial[:, :, w] * trials >= least - 1e-6).sum()) for w in (0, 1)]}")''')
h=n.tag('claim:fig4-noise-corr-rare')
n.rep(h,'absolute values {x[\'abs\']:.3f})','absolute values {x[\'abs\']:.3f}, two-sided {x[\'two\']:.4f})')
# bursts
t=n.find('T = {("R", k): sw.triggered')
n.rep(t,'("R, VLa rates at rest only", dict(rest_only=True)),','("R, shuffled events kept inside rest", dict(inside=True)), ("R, VLa rates at rest only", dict(rest_only=True)),\n                 ("R, kept inside rest, rates at rest only", dict(inside=True, rest_only=True)),')
n.rep(t,'print(f"{time.time() - t0:.0f} s; pairs per version (of','T["000947 units", 0] = sw.triggered(own, S, PO, sw.seed("fig5-vla-decrease-after-gpi-bursts"), nsur=200)\nprint(f"{time.time() - t0:.0f} s; pairs per version (of')
y=n.tag('claim:fig5-pairs-mostly-decreases')
n.rep(y,'"R, (b) events jittered")','"R, (b) events jittered", "R, shuffled events kept inside rest", "R, kept inside rest, rates at rest only")')
v=n.tag('claim:fig5d-pauses-follow-bursts')
n.rep(v,'after {[round(f(a, a + 100 + (a == 400)), 2) for a in range(0, 500, 100)]}; "','after {[round(f(a, a + 100 + (a == 400)), 2) for a in range(0, 500, 100)]}; mean over the 500, 300 and 200 ms before {[round(f(-a, 0), 2) for a in (500, 300, 200)]}; "')
n.save()
E
python3 $TMPDIR/p.py; sed -n 1,30p tools/entry.py >/dev/null; for f in units_and_responses pairs; do python3 - $f <<'E'
import json,sys,ast
for i,c in enumerate(json.load(open(f'entries/schwab-2020/{sys.argv[1]}.ipynb'))['cells']):
    if c['cell_type']=='code':
        try: ast.parse(''.join(c['source']))
        except SyntaxError as e: print(i,e)
E
done; python tools/entry.py check entries/schwab-2020 | tail -5; date -u
```

```
0 error(s)
Sat Dec 26 03:27:17 UTC 2026
```

**Agent**

The checks pass. Now a development run of both notebooks as scripts, side by side, to get the new numbers and catch errors before the clean run.

**Agent calls Bash**

```bash
cat > $TMPDIR/runnb.py <<'E'
import json,sys,os,time,traceback
sys.dont_write_bytecode=True
os.chdir('entries/schwab-2020'); sys.path.insert(0,'.')
import matplotlib; matplotlib.use('Agg')
g={'__name__':'__main__'}
if __name__=='__main__':
    for i,c in enumerate(json.load(open(sys.argv[1]+'.ipynb'))['cells']):
        if c['cell_type']!='code': continue
        t=time.time(); print(f"\n#### [{i}] {c['metadata'].get('tags','')}",flush=True)
        try: exec(compile(''.join(c['source']),f'cell{i}','exec'),g)
        except Exception: traceback.print_exc(file=sys.stdout)
        print(f'-- {time.time()-t:.0f} s',flush=True)
E
cd $TMPDIR; time (v/bin/python runnb.py units_and_responses > u.out 2>&1 & v/bin/python runnb.py pairs > p.out 2>&1 & wait); grep -n "Error\|Traceback" u.out p.out; grep -h "^-- " u.out p.out | sort -k2 -n | tail -8; date -u
```

```
real	32m35.781s
user	110m46.485s
sys	1m4.905s
-- 50 s
-- 50 s
-- 56 s
-- 215 s
-- 343 s
-- 360 s
-- 459 s
-- 655 s
Sat Dec 26 04:00:02 UTC 2026
Shell cwd was reset to
```

**Agent**

No errors. Reading the numbers.

**Agent calls Bash**

```bash
cd $TMPDIR; grep -v "^-- " p.out | head -c 29000
```

```
#### [1] 
391 units of the paper found in 000947; 371 GPi-VLa pairs recorded together, 174 GPi-GPi pairs on different channels (47 s)

#### [3] ['sanity']
Gaia_Analy.mat       sha256 b6779844340d4c16ceefbf0af462713f3528fece7275032b364e9f605cd10e2c  matches
Isis_Analy.mat       sha256 d5a0bc9ff1533d02180b6e7016be7c65d37eb1dea235dbe6ad7c70fe3bc9c8aa  matches
Data_Fig4_S10.mat    sha256 ecd5ec54fd8e0eca09983e04d48154bfd763f9e19e680154d08816600b20535e  matches
Data_S11.mat         sha256 1ddacb55d34146c8f3535a059b8046c17279f87d9367f4acaf8a0e39341e6c6f  matches
Data_S12.mat         sha256 b5f0c5c0d77345faf0e77589a130318dad4bf39e3c9c3c24fef364b5fcfe3901  matches
Data_Fig5.mat        sha256 a3545d29840862ea7e1c9b5ab9a1a776e387192a74f43de9a3255f5302872796  matches
000947 version 0.261214.1219
Pairs by animal: GPi-VLa {'G': 92, 'I': 279} GPi-GPi {'G': 49, 'I': 125}
Files with GPi-VLa pairs: 76 | pairs recorded over more than one file: 14
Share of a recording searched for bursts and pauses: [0.07 0.4  0.68] (min, median, max); seconds [  44.  262. 1281.]
Files without return times, where the next trial's start stands for the return: 66 of 159
VLa spikes within 0.5 ms of a GPi spike, over the number expected, percentiles 0, 5, 50, 95, 100: [0.75 0.93 1.03 1.17 1.35]

#### [4] ['sanity']
whole     stored: 432 columns, 427 not empty; c0 given for 432 pairs, at or below 0.3 for 427; mean of the stored CCFs 0.00012, of the surrogates -0.00000
rest      stored: 432 columns, 183 not empty; c0 given for 402 pairs, at or below 0.3 for 183; mean of the stored CCFs -0.00021, of the surrogates 0.00000
[... 152 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; grep -v "^-- " p.out | tail -c +29001 | head -c 29000
```

```
p = 0.06; movement: 2 positive, 0 negative, p = 0.16
R, c0 on 2 lags                      whole: 3 positive, 3 negative, p = 1.00; rest: 2 positive, 1 negative, p = 0.56; movement: 0 positive, 0 negative
R, c0 on 4 lags                      whole: 3 positive, 3 negative, p = 1.00; rest: 4 positive, 1 negative, p = 0.18; movement: 0 positive, 0 negative
R, c0 on 5 lags                      whole: 3 positive, 3 negative, p = 1.00; rest: 6 positive, 1 negative, p = 0.06; movement: 0 positive, 0 negative
R, c0 on 11 lags                     whole: 3 positive, 3 negative, p = 1.00; rest: 7 positive, 1 negative, p = 0.03; movement: 0 positive, 0 negative
R, every pair                        whole: 3 positive, 3 negative, p = 1.00; rest: 10 positive, 1 negative, p = 0.01; movement: 3 positive, 1 negative, p = 0.32
R, one train jittered in windows     whole: 4 positive, 3 negative, p = 0.71; rest: 6 positive, 1 negative, p = 0.06; movement: 3 positive, 0 negative, p = 0.08
R, both trains moved by 10 ms        whole: 2 positive, 4 negative, p = 0.41; rest: 4 positive, 1 negative, p = 0.18; movement: 3 positive, 0 negative, p = 0.08
R, one train moved by 10 ms          whole: 2 positive, 5 negative, p = 0.26; rest: 4 positive, 1 negative, p = 0.18; movement: 1 positive, 0 negative, p = 0.32
R, one GPi neuron counted once       whole: 3 positive, 3 negative, p = 1.00; rest: 7 positive, 1 negative, p = 0.03; movement: 0 positive, 0 negative
000947 units                         whole: 5 positive, 7 negative, p = 0.56; rest: 3 positive, 0 negative, p = 0.08; movement: 7 positive, 0 negative, p = 0.01
null, trains out of step             whole: 6 positive, 3 negative, p = 0.32; rest: 2 positive, 1 negative, p = 0.56; movement: 0 positive, 0 negative
R, G                                 whole: 1 positive, 1 negative, p = 1.00; rest: 2 positive, 0 negative, p = 0.16; movement: 0 positive, 0 negative
R, I                                 whole: 2 positive, 2 negative, p = 1.00; rest: 
[... 191 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; grep -v "^-- " p.out | tail -c +58001
```

```
first below None, first above None ms; mean 0 to 100 ms 98.23%, 0 to 800 ms 97.87%, lowest 92.17% at 576 ms, band 91.32 to 108.74%, smallest margin above its lower edge 0.39
R, S counts intervals
    burst onset: first below None, first above None ms; mean 0 to 100 ms 100.47%, 0 to 800 ms 101.58%, lowest 97.79% at 73 ms, band 96.52 to 106.08%, smallest margin above its lower edge 2.25
    burst offset: first below None, first above None ms; mean 0 to 100 ms 99.42%, 0 to 800 ms 101.56%, lowest 97.73% at 47 ms, band 97.01 to 106.40%, smallest margin above its lower edge 2.05
    pause onset: first below 66, first above None ms; mean 0 to 100 ms 97.87%, 0 to 800 ms 101.22%, lowest 96.43% at 70 ms, band 97.88 to 104.70%, smallest margin above its lower edge -0.19
000947 units
    burst onset: first below None, first above 429 ms; mean 0 to 100 ms 99.95%, 0 to 800 ms 101.53%, lowest 99.10% at 190 ms, band 98.65 to 102.86%, smallest margin above its lower edge 1.73
    burst offset: first below None, first above None ms; mean 0 to 100 ms 99.46%, 0 to 800 ms 101.11%, lowest 98.57% at 201 ms, band 98.39 to 102.62%, smallest margin above its lower edge 1.29
    pause onset: first below 77, first above None ms; mean 0 to 100 ms 98.15%, 0 to 800 ms 100.61%, lowest 97.13% at 76 ms, band 98.05 to 103.67%, smallest margin above its lower edge -0.09
R, G (average only) {'burst onset': 'n = 36, 0 to 800 ms 101.02%', 'burst offset': 'n = 39, 0 to 800 ms 100.91%', 'pause onset': 'n = 23, 0 to 800 ms 97.62%'}
R, I (average only) {'burst onset': 'n = 129, 0 to 800 ms 102.31%', 'burst offset': 'n = 128, 0 to 800 ms 101.52%', 'pause onset': 'n = 106, 0 to 800 ms 102.00%'}
D
    burst onset: first below 119, first above None ms; mean 0 to 100 ms 97.89%, 0 to 800 ms 96.62%, lowest 95.12% at 554 ms, band 97.07 to 102.78%, smallest margin above its lower edge -2.03
    burst offset: first below 96, first above None ms; mean 0 to 100 ms 98.28%, 0 to 800 ms 96.78%, lowest 94.55% at 532 ms, ban
[... 42 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; awk '/^#### /{p=0} /^#### .*(sanity|table1-ap|behavior|emg|before-cue|deposit-methods)/{p=1} p' u.out | cut -c1-1300 | head -c 29000
```

```
#### [3] ['sanity']
Gaia_Analy.mat         sha256 b6779844340d4c16ceefbf0af462713f3528fece7275032b364e9f605cd10e2c  matches
Isis_Analy.mat         sha256 d5a0bc9ff1533d02180b6e7016be7c65d37eb1dea235dbe6ad7c70fe3bc9c8aa  matches
Gaia_MvtSum.mat        sha256 b0b3d4560f367c7ccfde45ca22159b8066fcf80d16387a82330d73fda182ceab  matches
Isis_MvtSum.mat        sha256 532ace6fec3eb57ca7676c3ba28edc92d2b56b1ef0554dfb28398095f54f2858  matches
S3_EMGdata_NHP_G.mat   sha256 fdf8466b18e03d692846ce1020b26c593c7db522f87528aaa68fdbdc48ad3570  matches
S3_EMGdata_NHP_I.mat   sha256 0ba985a4f395badbb285bd936a7883d498c3ff4e2691f447209d814c2efd60e4  matches
Data_S5.mat            sha256 dee99d37ad728387ec83e378ac3b1a053e1e435525ce61eb576899a6da371ad3  matches
Data_S7.mat            sha256 4beca1ca99b9cdfd83f4cdc9421b168d5f04a694c48b703a418659b0549f78d4  matches
Data_Fig6.mat          sha256 ca63f19ffc5ce80c7f725cfbe9a3f23d3c542de7e34b626994a9e703a114cf10  matches
Increases.mat          sha256 c2efc8d0a26f9008e136fa103cd32b4f3a7a86baaa685c312cb318e05650f8e8  matches
Decreases.mat          sha256 81229594acdb3cacefa75ac3fefbb799340e80fab06d58f8df982c07506b0290  matches

000947 version 0.261214.1219: 378 files, 254 pre-MPTP

Units of the pre-MPTP sessions by animal and label (curated table, or sorted units where a file has no curated table):
curated   False  True   True 
area                         
GP            1      0      0
GPe           3      1      0
[... 157 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; awk '/^#### \[/{split($2,a,/[\[\]]/); p=(a[2]>=50 && a[2]<112)} p' u.out | grep -v "^-- " | grep -v "cue both\|valid b" | grep "####\|^R \|^R,\|fit all\|deposit\|once\|^D \|    " | cut -c1-420 | head -c 29500
```

```
#### [50] 
R             GPi: 207 of 207 units respond, forms (incr, decr, incr first, decr first) [191, 69, 80, 59]; VLa: 182 of 184 units respond, forms (incr, decr, incr first, decr first) [186, 95, 50, 17]
D             GPi: 206 of 209 units respond, forms (incr, decr, incr first, decr first) [189, 70, 66, 63]; VLa: 179 of 185 units respond, forms (incr, decr, incr first, decr first) [213, 77, 18, 18]
R fit all     GPi: 202 of 207 units respond, forms (incr, decr, incr first, decr first) [186, 76, 65, 51]; VLa: 178 of 184 units respond, forms (incr, decr, incr first, decr first) [195, 88, 47, 7]
R as deposit  GPi: 202 of 207 units respond, forms (incr, decr, incr first, decr first) [199, 72, 56, 47]; VLa: 175 of 184 units respond, forms (incr, decr, incr first, decr first) [230, 64, 16, 3]
R once        GPi: 206 of 206 units respond, forms (incr, decr, incr first, decr first) [191, 69, 78, 59]; VLa: 182 of 184 units respond, forms (incr, decr, incr first, decr first) [186, 95, 50, 17]
R, G          GPi: 103 of 103 units respond, forms (incr, decr, incr first, decr first) [111, 34, 33, 16]; VLa: 64 of 65 units respond, forms (incr, decr, incr first, decr first) [68, 29, 14, 8]
R, I          GPi: 104 of 104 units respond, forms (incr, decr, incr first, decr first) [80, 35, 47, 43]; VLa: 118 of 119 units respond, forms (incr, decr, incr first, decr first) [118, 66, 36, 9]
D, G          GPi: 102 of 105 units respond, forms (incr, decr, incr first, decr first) [109, 33, 29, 16]; VLa: 62 of 66 units respond, forms (incr, decr, incr first, decr first) [81, 20, 5, 4]
D, I          GPi: 104 of 104 units respond, forms (incr, decr, incr first, decr first) [80, 37, 37, 47]; VLa: 117 of 119 units respond, forms (incr, decr, incr first, decr first) [132, 57, 13, 14]
#### [52] ['claim:mvt-responsive-fraction']
R             GPi 100.0% (207 of 207), VLa 98.9% (182 of 184), chi-squared p = 0.133
D             GPi 98.6% (206 of 209), VLa 96.8% (179 of 185), chi-squared p = 0.231
[... 261 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import re
t=open('claims/schwab-2020.yaml').read()
for c in ['increases-nominally-more-in-vla','directional-units','figs6b-form-consistent-across-directions','fig3a-vla-leads-gpi','fig3b-gpi-decr-lag-vla-incr','latency-no-direction-difference','figs8df-ten-percent-latencies','figs9-latency-magnitude']:
    b=t[t.index('- id: '+c+'\n'):]; b=b[:b.index('\n- id:',5)]
    e=re.findall(r'value: (\S+)\n\s+tolerance: (\S+)',b); print('##',c,e,'\n',b[b.index('  criterion:'):],'\n')
E
python3 $TMPDIR/dump.py entries/schwab-2020/units_and_responses.ipynb 0 1 | tail -3; cat questions/README.md | head -3; sed -n 1,60p papers/datasets/schwab-2020.yaml; python3 - <<'E'
import json,glob
for f in glob.glob('schemas/*attempt*')+glob.glob('schema/*attempt*')+glob.glob('tools/*attempt*'): print(f)
E
grep -rn "seed_sensitive" --include=*.json . | head; date -u
```

```
## increases-nominally-more-in-vla [] 
   criterion: A chi-squared test of increases and decreases by area over detected changes, biphasic responses
    counted twice (Table 1 footnote), which gives p = 0.03 on the counts of Table 1 (318 of 517, 249 of 362).
    Reproduced when the share is higher in VLa with p < 0.05; partially reproduced when it is higher without. 

## directional-units [('52.9', '5.29'), ('31.3', '3.13')] 
   criterion: For responsive units, spike counts per trial in the 300 ms from the unit's earliest detected onset in
    either direction, left against right trials by a rank sum test at p < 0.005 (Methods, Spike sorting and
    detection, paragraph 8; FigS6_S8.m). The expected values are the printed counts as percentages. Reproduced
    when both are within tolerance; partially reproduced when more GPi than VLa units are directional but a
    value is outside. The denominator is the units with a detected change, as in the script. 

## figs6b-form-consistent-across-directions [('71', '7.1'), ('78', '7.8')] 
   criterion: Per area, a 4 by 4 table of the form for left and for right reaches (increase, decrease, increase
    first, decrease first), over units with a response in both directions, the percentage on the diagonal, and a
    chi-squared test of the table (S6B Fig; FigS6_S8.m). Reproduced when both percentages are within tolerance
    and both tests give p < 0.05; partially reproduced when more than half are on the diagonal in both areas with
    p < 0.05 but a value is outside. The script fills the increase-increase cell with
    all(Incr_only_inds(GP2_inds),2), which indexes the left column only and so counts every unit with an
    increase to the left, whatever its form to the right. That is a variant, as it differs from the text, and it
[... 58 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml,difflib
s=open('attempts/schwab-2020-02.yaml').read(); d=yaml.safe_load(s)
for w in (100,105,108,110,112,115,120):
    o=yaml.safe_dump(d,sort_keys=False,width=w,allow_unicode=True)
    n=sum(1 for l in difflib.unified_diff(s.splitlines(),o.splitlines(),lineterm='') if l[:1] in '+-'); print(w,n)
print(s[-300:]); print(len(d['findings']))
E
python3 - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json'))
print(json.dumps(s['properties']['verifications'],indent=0)[:3500])
E
```

```
100 1081
105 0
108 870
110 983
112 1022
115 1039
120 1038
e Methods do not say whether outlier trials and the median go cue time are taken per direction
    or over a file. Question for the authors. Which was used? Several medians and shares lie near the edge
    of their tolerance.
  notebook: units_and_responses.ipynb
  output: claim:fig3a-vla-leads-gpi

26
{
"type": "array",
"items": {
"type": "object",
"additionalProperties": false,
"required": [
[... 103 more lines not kept]
```

**Agent**

The record round-trips exactly through YAML, so I can edit it as data. Finalising the notebooks: a few more cells, then every conclusion that changed.

**Agent calls Bash**

```bash
cat > $TMPDIR/f6.py <<'E'
from pre import *
x=sw.mat('Data_Fig6.mat'); CC=x['CC']; print(x['lags'][98:111])
for a in (99,100):
    m=np.nanmean(np.nanmean(CC[:,:,a:a+11],2),1).reshape(3,5); N=np.array([5,20,100])[:,None]; c=np.arange(5)[None]/10; u=(N-1)/N*c+1/N; k=-(u*m).sum()/(u**2).sum(); print(x['lags'][a],(np.diff(-m,axis=1)>0).all(),(np.diff(-m,axis=0)<0).all(),k,1-((m+k*u)**2).sum()/((m-m.mean())**2).sum())
W=sw.ap_widths(R[:0],S) if 0 else None
E
cd $TMPDIR && v/bin/python f6.py; cd - >/dev/null
cat > $TMPDIR/texts.py <<'E'
# claim: (result word, text). The notebook's conclusion and the record's notes share the text.
T={}
T['table1-ap-width']=('reproduced',"With the width as the time from the minimum of the mean waveform to the maximum that follows it, pairing (a)(i), it is 0.263 ms in GPi and 0.531 ms in VLa (p = 5e-28), both within tolerance, GPi just below its upper bound of 0.264. GPi is narrower under all four pairings (p below 1e-11). The others put VLa outside the tolerance, by 0.003 ms with the largest maximum anywhere (0.249 and 0.447 ms), or GPi or both when single spikes are measured (0.382 and 0.625, 0.403 and 0.546 ms). The lowest point of the waveform lies 0.70 ms (GPi) and 0.74 ms (VLa) after the stored spike time at the median, so the minimum is searched from -0.4 to 1.4 ms. The means move with the windows. Pairing (a)(i) has both within tolerance in five of the eight other windows, and not when the waveform is cut at 1.2 ms (VLa 0.353 ms) or the minimum is searched only to 0.82 ms (GPi 0.264, VLa 0.556 ms) or from 0 ms (GPi 0.274 ms). The difference is larger in I (0.237 against 0.553 ms) than in G (0.289 against 0.490 ms).")
T['ccf-sensitivity']=('reproduced',"The paper does not give the time course of the imposed correlation, and it is found here from the deposit alone. The deposit's surrogates give the expected coincidence count of each of its pairs. With the correlation on 4 neighbouring 1 ms lags, c0 simulated at those counts equals the c0 stored for the same 427 pairs (median log ratio 0.000, SD 0.052, and 0.006 or less in size in each quarter of the counts), while 3 and 5 lags miss by 0.111 and -0.081. With 4 lags, correlations of 18.15, 10.0 and 5.75% can be detected in 90, 50 and 10% of the pairs of 000947, all within tolerance, the first by 0.06 points. The first is 18.0 to 18.58% under the four extra seeds. At seed + 1000 it is 18.0% both over the pairs kept and over all pairs, below its bound of 18.09%, which would be partially reproduced. The result rests on the width. With 3 lags the claim would hold (19.98, 11.0 and 6.5%), and with 5 it would not (17.0, 9.25 and 5.25%). The deposit's stored c0 gives 19.8, 10.3 and 6.1%, as printed. Over all pairs c0 follows the peak at r = 0.827, 0.587 and 0.626 in 000947 and 0.837, 0.854 and 0.890 in the deposit, whose significant pairs alone give the printed 0.98, 0.97 and 0.98.")
T['fig4-ccf-rare']=('reproduced',"Peaks are not larger than those of the jittered controls in whole recordings (p = 0.993, 338 pairs), at rest (p = 0.995, 147) or during movement (p = 0.985, 205). The smallest p over the five seeds is 0.985, and over all ways of jittering and rules for c0 0.388. 000947's own units give p = 1.000 in each period. The deposit gives 0.975, 0.675 and 0.998, the printed values.")
T['table2-ccf-fraction']=('partially_reproduced',"Significant pairs are 1.8% over whole recordings (6 of 338), 5.4% at rest (8 of 147) and 0.0% during movement (0 of 205). None is above 5% (binomial p of 0.45 or more, and all are below the 95th percentile of the controls), as the paper says, but each lies outside the tolerance around its printed value. Over the other four seeds the fractions are 1.8 to 2.4, 4.1 to 4.8 and 0.0 to 1.5%, always outside. The 5% is a generous reference. Trains put out of step, which cannot be synchronous, give 2.7, 2.0 and 0.0%, so for these trains the test finds fewer than 5% by chance, and \"not above 5%\" is weak evidence. The deposit gives the printed 15 of 427, 4 of 183 and 9 of 172.")
T['ccf-direction-specific']=('reproduced',"With each direction alone, 3 of 203 pairs are significant for left and 4 of 205 for right reaches (p = 0.71). Together they are 1.7%, against 0.0% over both directions (p = 0.059). The second test depends on the seed. The other seeds give 1.2 to 2.0% and p of 0.059, 0.059, 0.111 and, at seed + 1000, 0.044, which would be not reproduced. All these fractions are below 5%.")
T['fig4df-population-ccf']=('reproduced',"The population average stays inside the shifted band at all 41 lags in the three periods, with a smallest margin of 0.0022 (whole recordings), 0.0082 (rest) and 0.0067 (movement) of the VLa rate. It does so under all five seeds, in every variant, in each animal, in 000947's own units and in the deposit.")
T['ccf-sign-balance']=('reproduced',"Three significant peaks are positive and three negative over whole recordings (p = 1.00), and the other seeds give 3 against 3 to 5 (p of 0.48 or more). Six pairs give the test little power. The deposit gives 8 and 7. At rest 7 are positive and 1 negative (p = 0.03, and 0.06 to 0.10 under the other seeds), which is not the inhibition that gating predicts either.")
T['ccf-peak-tracks-noise']=('reproduced',"The peak grows with the 95th percentile of its controls at r = 0.824 over whole recordings, 0.584 at rest and 0.629 during movement, all within tolerance, as they are under all five seeds (0.822 to 0.835, 0.584 to 0.602 and 0.610 to 0.634). The values depend on which pairs the limit on c0 keeps. With c0 from 4 lags the movement value is 0.530 and with 2 lags the last two are 0.324 and 0.492, below their bounds, which would be partially reproduced. A surrogate set in the place of the data gives about the same (0.831, 0.601 and 0.585), as expected of peaks that are noise. The deposit gives 0.822, 0.619 and 0.611.")
T['figs12-gpi-gpi-synchrony-low']=('partially_reproduced',"One of the 174 pairs, G_140728_1 channels 1 and 2, is one neuron listed as two units and is left out. Of the other pairs, 15 of 142 (10.6%) are significant, within the 11.1% that the tolerance allows, and the mean CCF leaves its band at 4 lags. It still does at 3 lags without the two outliers, and also when the band is made again without them, where the paper has none, so this part does not hold. The other seeds give 9.9, 10.6, 12.7 and 10.6%, and the one at 12.7% would be not reproduced. With the neuron listed twice the values are 11.2%, 7 lags, and 3 lags without three outliers, which would be not reproduced. In the deposit 16 of 148 pairs are significant (10.8%, where the paper prints 13), and its mean leaves the band only with the three outliers in. Synchrony is rare in both, and commonest on neighbouring channels (9 of 48). It is more common in G (7 of 38) than in I (8 of 104), and in I the mean stays inside its band without the outlier.")
T['fig4-noise-corr-rare']=('not_reproduced',"Noise correlations lie to the right of the shuffled ones at rest (p < 0.0025) and during movement (p = 0.035), and under all five seeds (movement p of 0.020 to 0.035). The shift is small, a median of 0.0179 against 0.0012 at rest and none during movement (-0.0005 against 0.0013), where the distribution is wider on both sides (shift to the left p = 0.013). It comes from I (p < 0.0025 and p = 0.020) and is absent in G (p = 0.23 and 0.50). The deposit gives no shift to the right (p = 0.69 and 0.26). These are not the printed 0.07 and 0.388, which a two-sided version of the test gives (0.0700 and 0.3875). 000947 fails that version too (p < 0.0025 and p = 0.028). The deposit holds 332 and 372 correlations of 866, and the stated rule keeps all 742 here. A rule of at least 8 spikes per trial in both units keeps the deposit's shares (39.4 and 43.7% against 38.3 and 43.0%), and rest still differs (p = 0.025, two-sided 0.043). With at least 10 spikes per trial the one-sided test finds nothing (p = 0.16 and 0.48), but the two-sided one does during movement (p = 0.010).")
T['table2-noise-corr-fraction']=('partially_reproduced',"Of 742 pairs and targets, 7.8% are significant at rest and 7.4% during movement. The movement value is within tolerance of 7.2% and the rest value above the 6.6% allowed around 5.4%. By pair (reading b) the fractions are 14.6 and 13.7%. The five seeds give the same counts. With at least 8 spikes per trial, which keeps the deposit's shares of pairs and targets, they are 7.5 and 7.1%, with the same outcome. The deposit gives 18 of 332 and 27 of 372, the printed values.")
T['gpi-burst-pause-durations']=('reproduced',"With the surprise as Legendy and Salcman define it, from the burst's spikes, and the natural logarithm, bursts last 23.3 ms and pauses 178.9 ms over all events (a), both within tolerance; over units' means (b) they are 23.6 and 162.2 ms, and the pauses are then outside. The result depends on that reading. With base 10 they last 81.1 and 259.9 ms, and with intervals counted 42.3 ms (bursts). The two animals agree (23.2 and 23.4 ms, 171.7 and 182.8 ms).")
T['fig5-vla-decrease-after-gpi-bursts']=('partially_reproduced',"The VLa rate falls below the band after pause onsets, from 66 ms on (65 to 70 ms over the other seeds), where the paper has 50 ms, and it does so by at most 0.21 percentage points under the claim's seed. It does not after burst onsets or offsets, where the average is 102.03 and 101.38% of baseline over the 800 ms that follow and lies above the band's lower edge by at least 2.55 points. This evidence is weak. A shuffled event can land outside the rest segment it is moved to. When such events are dropped, the average after pauses stays above the band by 0.68 points, and the one after burst onsets touches it at 779 ms by 0.11 points. Without the VLa rates of the movement periods, with jittered surrogates (reading b) or with base 10, no event is followed by a decrease. 000947's own units give the result of the main analysis (after pauses only, from 77 ms). The deposit's averages fall below their bands from 119, 96 and 50 ms, as printed, and stay low, at 96.62 and 96.78% after bursts. Pairs are as many as in the paper for bursts (165 and 167, against 163 and 167) and fewer for pauses (129 against 153).")
T['fig5d-pauses-follow-bursts']=('partially_reproduced',"Pauses start less often than average shortly before the end of a burst, in a run of 160 ms that starts 176 ms before it (mean correlation x 1000 of -1.74 and -3.97 in the last two 100 ms) and more often after it, with a peak of 8.84 at 6 ms and positive means in each 100 ms up to 500 ms (4.31 or more). The run is short of the 200 ms the claim asks. The mean before the burst's end is negative over the last 200 and 300 ms (-2.85 and -0.80) and positive over all 500 ms (1.33). The deposit has the same shape with a run of 206 ms, which meets the criterion, and is negative over all 500 ms (-0.76). Both animals show it (169 and 154 ms).")
WORD={'reproduced':'reproduced','partially_reproduced':'partially reproduced','not_reproduced':'not reproduced'}
# additions to existing texts
ADD={}
ADD['behavior-rt-mt']=" Leaving out the trials that start before the cue changes nothing in the sessions of the deposit's table (p = 0.14, 0.26 and 0.12 for reaction time)."
ADD['behavior-error-rates']=" Counting the trials that start before the cue as errors gives 3.46% and 3.72%."
ADD['figs3-emg-onset']=" The traces start 500 ms before movement, so the control period is the 271 ms before the cue and not 700 ms."
ADD['directional-units']=" The variant that follows the deposit's fits and ISI windows gives 54.0% and 32.0%, both within tolerance, so VLa's small shortfall comes from how the functions are made."
ADD['figs6b-form-consistent-across-directions']=" With the trend fitted from -1500 ms to the cue, the period of the deposit's fits, 000947 gives 67.6 and 74.2%, both within tolerance, so the shortfall in VLa comes from the 700 ms of the Methods."
ADD['fig3a-vla-leads-gpi']=" With the trend and the ISI windows of the deposit, 000947 gives -47.0 and -85.5 ms (p = 0.009), as the paper."
ADD['fig3b-gpi-decr-lag-vla-incr']=" With the deposit's trend and ISI windows the GPi median is -22.0 ms, outside both readings, and the lag remains (p = 0.0009)."
ADD['figs8df-ten-percent-latencies']=" The variant that follows the deposit's fits and ISI windows gives leads of 45.0, 69.0 and 23.0 ms (p = 0.0004, 4e-6 and 0.55), which would be partially reproduced."
ADD['increases-nominally-more-in-vla']=" With the longer trend alone they are 61.1 and 63.7% (p = 0.44)."
ADD['figs9-latency-magnitude']=" The variant with the ISI windows would count as partially reproduced."
ADD['fig6-simulation']=" The stored axis runs from -1 to 9 ms over the samples the criterion names; at 0 to 10 ms both trends hold as well (k = K0, R2 = R0)."
E
echo ok
```

```
[-2 -1  0  1  2  3  4  5  6  7  8  9 10]
-1 True True 0.25964307371643586 0.9377733120976813
0 True True 0.2870706561826522 0.8949423313660769
ok
```

**Agent calls Bash**

```bash
cat > $TMPDIR/apply.py <<'E'
import sys,os; sys.path.insert(0,os.environ['TMPDIR'])
from nbed import NB
from texts import T,ADD,WORD
T['table1-ap-width']=(T['table1-ap-width'][0],T['table1-ap-width'][1].replace("The others put VLa outside the tolerance, by 0.003 ms with the largest maximum anywhere (0.249 and 0.447 ms), or GPi or both when single spikes are measured (0.382 and 0.625, 0.403 and 0.546 ms).","The others put a mean outside the tolerance, VLa by 0.003 ms with the largest maximum anywhere (0.249 and 0.447 ms), and GPi when single spikes are measured (0.382 and 0.625, 0.403 and 0.546 ms)."))
ADD['fig6-simulation']=ADD['fig6-simulation'].replace('K0','0.2871').replace('R0','0.895')
U=NB('entries/schwab-2020/units_and_responses.ipynb'); P=NB('entries/schwab-2020/pairs.ipynb')
def concl(claim):
    for n in (U,P):
        for i,c in enumerate(n.c):
            if 'claim:'+claim in c['metadata'].get('tags',[]):
                m=n.c[i+1]; assert n.src(m).startswith('**Result'),claim; return n,m
if __name__=='__main__':
    # pair count into a cell of its own
    s=[q for q in P.c if 'where the pairs that are missing in R' in P.src(q)][0]
    t=P.src(s); i=t.index('\n# where the pairs that are missing'); P.set(s,t[:i])
    P.after(P.tag('finding-duplicate-gpi-unit'),P.new('code','''# The deposit's pair data hold more pairs than the units of its own list can form, and name none of them
F = [dict(files=f.split("/"), area=a, animal=k, ch=c) for f, a, k, c in zip(L["fname"], L["area"], L["animal"], L["ch"])]
PL = sw.make_pairs(F)                                             # GPi and VLa units with a file in common
x = sw.mat("Data_Fig4_S10.mat")
print(f"GPi-VLa pairs: {len(x['NCs']) // 2} in the deposit's noise correlations and {x['CCF'][0].shape[1]} in its CCFs; {len(PL)} from the {len(F)} units of the paper's list, {len(P)} from the {len(R)} found in 000947, {len(PO)} from 000947's own {len(own)} units")
print(f"GPi-GPi pairs: {len(sw.make_pairs(F, 'GPi-GPi'))} from the list, {len(PG)} from R")
print("Units by area: list", {a: int((L["area"] == a).sum()) for a in sw.AREAS}, "000947's own", {a: sum(r["area"] == a for r in own) for a in sw.AREAS})
print("Variables of Data_Fig4_S10.mat, none of which names a unit or file:", [k for k in x if not k.startswith("__")])''',['finding-deposit-pair-count']))
    g=P.tag('finding-duplicate-gpi-unit')
    P.set(g,P.src(g)+'\nprint("GPi units of the paper in that file:", len(u), "| VLa units:", sum(r["files"] == ["G_140728_1"] and r["area"] == "VLa" for r in R))')
    c=U.tag('claim:fig6-simulation')
    U.rep(c,'print(f"Run time so far','''m1 = np.nanmean(np.nanmean(CC[:, :, 100:111], 2), 1).reshape(3, 5)
k1 = -(u * m1).sum() / (u ** 2).sum()
print(f"Variant, lags {x['lags'][100]} to {x['lags'][110]}: grows with c at every step {(np.diff(-m1, axis=1) > 0).all()}, shrinks with N at every step {(np.diff(-m1, axis=0) < 0).all()}, k = {k1:.4f}, R2 = {1 - ((m1 + k1 * u) ** 2).sum() / ((m1 - m1.mean()) ** 2).sum():.3f}")
print(f"Run time so far''')
    for k,(o,t) in T.items():
        n,m=concl(k); n.set(m,f'**Result: {WORD[o]}.** '+t)
    for k,t in ADD.items():
        n,m=concl(k); n.set(m,n.src(m).rstrip()+t)
    # summaries
    L9={'figs6b-form-consistent-across-directions':('Partially reproduced',1,0),'directional-units':('Partially reproduced',1,0),'latency-no-direction-difference':('Reproduced',1,0),'figs8df-ten-percent-latencies':('Not reproduced',1,0),
        'ccf-sensitivity':('Reproduced',1,1),'ccf-direction-specific':('Reproduced',0,1),'ccf-peak-tracks-noise':('Reproduced',1,0),'figs12-gpi-gpi-synchrony-low':('Partially reproduced',0,1)}
    import re
    def rows(txt):
        for k,(o,a,b) in L9.items():
            txt=re.sub(r'\| `'+k+r'` \| (Rep|Par|Not)[^\n]*',f"| `{k}` | {o} | {'yes' if a else ''} | {'yes' if b else ''} |",txt)
        return txt
    for n in (U,P):
        s=[q for q in n.c if n.src(q).startswith('## Summary')][0]; n.set(s,rows(n.src(s)))
    s=[q for q in P.c if P.src(q).startswith('## Summary')][0]
    P.rep(s,"- Pairs are the 371 GPi-VLa pairs of units found in 000947; the deposit has 432.\n","- Pairs are the 371 GPi-VLa pairs of units found in 000947. The paper's own list of 394 units gives 374, and the deposit stores 433, so most of the difference lies with units outside that list and not with the three that are missing. The main results on 000947's own 463 units are shown as a variant.\n")
    P.rep(s,"the minimum detectable correlation is simulated with an assumed time course.","the minimum detectable correlation is simulated with a time course found from the deposit's stored values (4 lags for whole recordings, 6 at rest and during movement).")
    P.rep(s,"What was found about the datasets:\n\n","- The one pair of GPi units that is a single neuron listed twice is left out.\n\nWhat was found about the datasets and the paper:\n\n")
    P.rep(s,"- The deposit's noise correlations cover fewer than half of the pairs and targets, which the stated rule does not explain.\n","- The deposit's noise correlations cover fewer than half of the pairs and targets, which the stated rule does not explain; a rule of at least 8 spikes per trial would keep as many.\n- The deposit's pair data name no units, and hold about 59 more pairs than its unit list can form.\n- The printed p-values for the noise correlations come from a two-sided test, where the Methods describe a one-sided one.\n")
    P.rep(s,"a small one after pauses is.","a small one after pauses is, and it is lost when the shuffled events are kept inside rest.")
    s=[q for q in U.c if U.src(q).startswith('## Summary')][0]
    U.rep(s,'The variant "R as deposit" follows them.\n','''The variant "R as deposit" follows them.

How much that matters. Run on the deposit's own mean functions with its longer fit, the detection finds 555 of its 567 increases and 277 of its 312 decreases, 96% or more of them within 1 ms of the stored onset, so the code follows the paper's script and the differences come from the choices below. The numbers are printed under each claim.

| Claim | R, as the Methods say | Longer trend ("R fit all") | Longer trend and ISIs of the window ("R as deposit") |
|---|---|---|---|
| `increases-nominally-more-in-vla` | Not reproduced | Partially reproduced | Reproduced |
| `directional-units` | Partially reproduced | Partially reproduced | Reproduced |
| `figs6b-form-consistent-across-directions` | Partially reproduced | Reproduced | Reproduced |
| `fig3a-vla-leads-gpi` | Reproduced | Not reproduced | Reproduced |
| `fig3b-gpi-decr-lag-vla-incr` | Reproduced | Reproduced | Partially reproduced |
| `latency-no-direction-difference` | Reproduced | Reproduced | Not reproduced |
| `figs8df-ten-percent-latencies` | Not reproduced | Not reproduced | Partially reproduced |
| `figs9-latency-magnitude` | Not reproduced | Not reproduced | Partially reproduced |
''')
    U.rep(s,"and 87 sessions of Gaia have no return times.","87 sessions of Gaia have no return times, and in 279 trials of Isis the movement starts before the go cue.")
    U.save(); P.save()
    import json; json.dump(L9,open(os.environ['TMPDIR']+'/L9.json','w'))
E
cp entries/schwab-2020/*.ipynb $TMPDIR/bak/ 2>/dev/null || (mkdir $TMPDIR/bak && cp entries/schwab-2020/*.ipynb $TMPDIR/bak/)
python3 $TMPDIR/apply.py && grep -c "—" entries/schwab-2020/*.ipynb entries/schwab-2020/schwab.py; grep -n -w "rather" entries/schwab-2020/*.ipynb; python3 $TMPDIR/dump.py entries/schwab-2020/pairs.ipynb 60 61
```

```
entries/schwab-2020/pairs.ipynb:0
entries/schwab-2020/units_and_responses.ipynb:0
entries/schwab-2020/schwab.py:0
60
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/schwab-2020/schwab.py'; s=open(p).read()
a="""- Smoothing kernel cut at 5 SDs; spikes and intervals are taken from the whole spike train, so the
  functions have no edges at -1500 and +1000 ms (standard choices).
"""
assert a in s
s=s.replace(a,"""- Smoothing kernel cut at 5 SDs (a standard choice). Spikes and intervals are taken from the whole spike train, so
  the functions have no edges at -1500 and +1000 ms. For the ISI function this is an assumption that changes some
  outcomes, as the deposit's ISI functions seem made from the spikes in the window only (`peri`, window=True).
- Trend of the control period: over the 700 ms before the median cue, as the Methods and the claims file say. The
  deposit's stored fits run from -1500 ms to the cue (`detect`, fit='all'), which changes some outcomes too.
""")
open(p,'w').write(s)
p='entries/schwab-2020/entry.yaml'; s=open(p).read(); s=s.replace('runtime_minutes: 24','runtime_minutes: 30'); open(p,'w').write(s)
E
date -u; python tools/entry.py --help | sed -n '/--max-minutes/,/fresh/p' | tail -8
```

```
Sat Dec 26 04:02:54 UTC 2026
that takes longer than --max-minutes fails, even if it ran without error.
A run that passes leaves a stamp beside the executed copies (.clean-run.json):
a hash of everything the run read (`hash` prints it) and of each executed
copy. `run` asked again with nothing changed since reuses those copies and says
so, without executing anything; --fresh executes all the same.
  --max-minutes MAX_MINUTES
                        a notebook that takes longer than this fails
  --fresh               run: execute even when the executed copies were made
```

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py entries/schwab-2020/units_and_responses.ipynb 121 122 | tail -45; sed -n 1,75p entries/schwab-2020/README.md | grep -v '^| `'
```

```
| `figs6b-form-consistent-across-directions` | Partially reproduced | yes |  |
| `figs6c-integrated-change-correlated` | Reproduced |  |  |
| `figs6d-polarity-similar` | Reproduced |  |  |
| `fig3a-vla-leads-gpi` | Reproduced | yes |  |
| `fig3b-gpi-decr-lag-vla-incr` | Reproduced | yes |  |
| `fig3c-vla-decr-lead-gpi-incr` | Not reproduced |  |  |
| `gating-conflict-fraction` | Reproduced |  |  |
| `latency-no-direction-difference` | Reproduced | yes |  |
| `figs8ac-preferred-direction-latencies` | Not reproduced |  |  |
| `figs8df-ten-percent-latencies` | Not reproduced | yes |  |
| `figs9-latency-magnitude` | Not reproduced | yes |  |
| `figs5-detection-bias` | Reproduced | yes |  |
| `figs7-no-latency-bias` | Not reproduced |  |  |
| `fig6-simulation` | Reproduced |  |  |

The rest of the claims are in `pairs.ipynb`.

How this differs from the paper:

- Units are those of the paper's list found in 000947 (391 of 394), with the paper's own sorting. The SDFs, ISI functions, onsets, correlations and bursts are computed again from the spike times.
[... 53 more lines not kept]
```

**Agent**

Updating the README, then starting the full clean run. I'll write the attempt record alongside it, since the run doesn't read the record.

**Agent calls Bash**

```bash
cat > $TMPDIR/readme.py <<'E'
import json,re,os,sys
sys.path.insert(0,os.environ['TMPDIR'])
from nbed import NB
U=NB('entries/schwab-2020/units_and_responses.ipynb'); s=[q for q in U.c if U.src(q).startswith('## Summary')][0]
U.rep(s,"so the code follows the paper's script and the differences come from the choices below.","so the code follows the paper's script closely, although 35 stored decreases are not found. Most of the difference between R and the deposit comes from the choices below."); U.save()
L=json.load(open(os.environ['TMPDIR']+'/L9.json'))
p='entries/schwab-2020/README.md'; t=open(p).read()
for k,(o,a,b) in L.items(): t,n=re.subn(r'\| `'+k+r'` \|[^\n]*',f"| `{k}` | {o} | {'yes' if a else ''} | {'yes' if b else ''} |",t); assert n==1
r=[l.split('|') for l in t.splitlines() if l.startswith('| `')]
from collections import Counter
c=Counter(x[2].strip() for x in r); ass=sum(x[3].strip()=='yes' for x in r); sd=sum(x[4].strip()=='yes' for x in r); print(c,ass,sd,len(r))
t=re.sub(r"Of 47 claims, .*? 1 blocked\. 16 of the\n",f"Of 47 claims, {c['Reproduced']} are reproduced, {c['Partially reproduced']} partially reproduced, {c['Not reproduced']} not reproduced and 1 blocked. {ass} of the\n",t)
t=t.replace("- The two published versions of 000947 are compared.\n","""- The two published versions of 000947 are compared.
- The groups and table columns of every pre-MPTP file are listed. None holds stimulation or mapping data.
- The detection of onsets is run on the deposit's own mean functions and compared with its stored onsets.
""")
open(p,'w').write(t)
E
python3 $TMPDIR/readme.py; sed -n 13,17p entries/schwab-2020/README.md; python tools/entry.py check entries/schwab-2020 | tail -4
```

```
Counter({'Reproduced': 28, 'Partially reproduced': 10, 'Not reproduced': 8, 'Blocked (data_missing)': 1}) 19 3 47
outcomes rest on an assumption about a method the paper leaves open. For claims on both datasets, the result from the spike
times of 000947 decides, and the result from the deposit's stored values is shown beside it.

| Claim | Outcome | Rests on an assumption | Depends on the seed |
|---|---|---|---|
0 error(s)
```

**Agent calls Bash**

```bash
date -u; python tools/entry.py all entries/schwab-2020 2>&1 | tail -25; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/rec.py <<'E'
import yaml,re,os,sys,json
sys.path.insert(0,os.environ['TMPDIR'])
import apply as A
T,ADD=A.T,A.ADD
src=os.environ['TMPDIR']+'/rec.orig.yaml'
p='attempts/schwab-2020-02.yaml'
if not os.path.exists(src): open(src,'w').write(open(p).read())
d=yaml.safe_load(open(src)); O={o['claim']:o for o in d['outcomes']}
old={k:o['outcome'] for k,o in O.items()}
for k,(o,t) in T.items(): O[k]['outcome']=o; O[k]['notes']=t
for k,t in ADD.items(): O[k]['notes']=O[k]['notes'].rstrip()+t
O['table1-ap-width']['measured']=[.263,.531]; O['ccf-sensitivity']['measured']=[18.15,10.0,5.75]; O['table2-ccf-fraction']['measured']=[1.8,5.4,0.0]
O['ccf-peak-tracks-noise']['measured']=[.824,.584,.629]; O['figs12-gpi-gpi-synchrony-low']['measured']=10.6
def flag(k,name,on):
    o=O[k]; o.pop(name,None)
    if on: o[name]=True
flag('figs12-gpi-gpi-synchrony-low','assumed',0); flag('ccf-peak-tracks-noise','seed_sensitive',0)
for k in ('ccf-sensitivity','ccf-direction-specific','figs12-gpi-gpi-synchrony-low'): flag(k,'seed_sensitive',1)
FIT=('directional-units','figs6b-form-consistent-across-directions','latency-no-direction-difference','figs8df-ten-percent-latencies')
for k in FIT: flag(k,'assumed',1)
def dev(k,start,new):
    l=O[k]['deviations']; i=[j for j,x in enumerate(l) if x.startswith(start)]; assert len(i)==1,(k,start,i)
    if new is None: l.pop(i[0])
    else: l[i[0]]=new
def add(k,x): O[k].setdefault('deviations',[]).append(x)
W='(4 lags for whole recordings, 6 at rest and during movement)'
for k,o in O.items():
    o['deviations']=[x.replace('(5 lags)',W) for x in o.get('deviations',[])] if 'deviations' in o else None
    if o['deviations'] is None: del o['deviations']
trend="Assumed, the ISI function is made from the whole spike train, where the deposit's functions seem made from the spikes in the window only. The control trend is fitted to the 700 ms before the median cue, as the Methods say (\"a 700-ms window that ended at the median time of target LED onset\") and the claims file takes over, where the deposit's stored fits run from -1500 ms to the cue. "
end={'directional-units':'With both of the deposit\'s choices the outcome would be reproduced.','figs6b-form-consistent-across-directions':'With the longer trend, alone or with the ISI windows, the outcome would be reproduced.','latency-no-direction-difference':'With both of the deposit\'s choices the outcome would be not reproduced.','figs8df-ten-percent-latencies':'With both of the deposit\'s choices the outcome would be partially reproduced.',
 'fig3a-vla-leads-gpi':'With the longer trend alone the outcome would be not reproduced, and with both of the deposit\'s choices reproduced.','fig3b-gpi-decr-lag-vla-incr':'With both of the deposit\'s choices the outcome would be partially reproduced.'}
for k,e in end.items(): add(k,trend+e)
Q=' A question on this is in questions/schwab-2020.yaml.'
for k in ('fig3a-vla-leads-gpi','fig4-noise-corr-rare','fig5d-pauses-follow-bursts','fig6-simulation'): O[k]['notes']+=Q
dev('table1-ap-width','Assumed, pairing','Assumed, pairing (a)(i), the time from the minimum of the unit\'s mean waveform to the maximum after it. Table 1 says "ms min-to-max", which names the minimum first, and this is the usual trough-to-peak width. The other three pairings would give partially reproduced.')
dev('table1-ap-width','The waveforms are cut','The waveforms are cut from the raw trace of 000947, high-pass filtered at 300 Hz as in the Methods, over the up to 1000 spikes of the data chunk that holds most of a unit\'s spikes. They run from 1.2 ms before to 2.5 ms after the stored spike time, and the minimum is searched from 0.4 ms before to 1.4 ms after it. Both windows are choices, as the paper gives none; others are shown.')
add('figs3-emg-onset','The control period is the trace from its start, 500 ms before movement, to the median cue (271 ms), as the deposited traces are too short for the 700 ms the paper uses for neurons.')
s='Assumed, S uses the natural logarithm'
for k in ('fig5-vla-decrease-after-gpi-bursts','fig5-pairs-mostly-decreases','fig5d-pauses-follow-bursts','gpi-burst-pause-durations'):
    dev(k,s,"Assumed, S = -log(P) with P the chance of as many spikes as the burst has, or more, in its duration, which is how Legendy and Salcman define it (the Methods' reference 102), and with the natural logarithm, the usual meaning of a log without a base and that of MATLAB, the language of the paper's scripts."+(' Base 10 would not reproduce the claim, and counting intervals would do so in part. The reading was first chosen, in round 1, because it gives the paper\'s durations, so the claim is a weak test of it.' if k=='gpi-burst-pause-durations' else ' Base 10 and a count of intervals are variants.'))
dev('ccf-sensitivity','Assumed, the time course',"Assumed, the time course of the imposed correlation, which the Methods do not give (Spike and rate correlations, paragraph 3). It is put on a number of neighbouring 1 ms lags, and the number is found per period from the deposit alone, as the one whose c0, simulated at each deposited pair's own coincidence count, is nearest to the c0 stored for that pair (4 lags for whole recordings, 6 at rest and during movement). Neither 000947 nor the printed percentiles enter the choice. The rule replaces that of round 1, which gave 5 lags and compared the ratio of c0 to the surrogate peaks between 000947 and the deposit; the results of 4 lags on 000947 were known when it was changed.")
dev('ccf-direction-specific','The pairs are those kept','The pairs are those kept for movement over both directions; leaving out pairs by the c0 of one direction alone keeps 104 and 82, none of them significant.')
dev('figs12-gpi-gpi-synchrony-low','Assumed, pairs with c0','Pairs with c0 above 0.3 are left out as for GPi-VLa pairs (4 lags). Of the pairs that meet the rate and count rules this leaves out none.')
add('figs12-gpi-gpi-synchrony-low','The pair of G_140728_1 channels 1 and 2 is left out, as the two units are one neuron (99% of their spikes coincide within 0.1 ms) and so are no pair of GPi units. The claims file counts each record of the paper\'s list as a unit; with that pair in, the outcome would be not reproduced.')
add('figs12-gpi-gpi-synchrony-low','The mean without the outliers is compared with the band of all pairs, as Fig4_S10to13.m does; a band made again without them gives the same.')
dev('fig4-noise-corr-rare',"A unit's window is left out",'A unit\'s window is left out when its total count over all trials is below 10 (Methods, "If the total spike count in a time bin across all trials of a unit was lower than 10"), which leaves out none here. The deposit leaves out more than half, by a rule that is not described; a mean of at least 8 spikes per trial in both units would leave out as many.')
add('fig4-noise-corr-rare','The one-sided test of the claims file and the Methods is judged. The two-sided one, which gives the printed p-values on the deposit, is a variant with the same outcome.')
add('fig5-vla-decrease-after-gpi-bursts','Shuffled events may land outside the rest segment they are moved to, when it is shorter; a variant drops those.')
O['fig1-vla-localization']['notes']="The mapping recordings made before formal data collection, with each thalamic neuron's position and its responses to GPi and SCP stimulation, are not in 000947. Its 254 pre-MPTP files hold one electrical series and, but for one, a table of reaching trials, and none has a group or a column for stimulation or mapping. The electrode tables give positions, but no response to stimulation. The Dryad deposit holds none either, and the paper names no other deposit of them."
order=['claim','outcome','blocked_by','notebook','output','measured','assumed','seed_sensitive','notes','deviations']
d['outcomes']=[{**{k:o[k] for k in order if k in o},**{k:v for k,v in o.items() if k not in order}} for o in d['outcomes']]
O={o['claim']:o for o in d['outcomes']}
# findings
F=d['findings']
def fnd(x):
    l=[f for f in F if x in f['statement']]; assert len(l)==1,(x,len(l)); return l[0]
f=fnd("counts one GPi neuron twice"); f['statement']="The paper's unit list counts one GPi neuron twice, G_140728_1 channels 1 and 2 (99% of spikes within 0.1 ms in 000947). Both are in Gaia_Analy.mat as separate units, so the neuron counts twice among the single units, and as a pair of GPi units with itself."
f=fnd('The stored onsets do not follow the Methods'); f['statement']="The stored onsets do not follow the Methods. The baseline trend is fitted from -1500 ms to the median cue of the direction, where the Methods subtract the trend of the 700 ms control period. On the deposit's own functions, the longer fit gives 96% or more of the onsets it finds within 1 ms of the stored ones, and the 700 ms fit 15 to 17%. The ISI functions behave as if made only from spikes between -1500 and +1000 ms, so they fall at both ends. With the Methods' version on 000947, VLa has 162 decreases where the deposit has 113, and their median onset is -80 ms and not -108 ms. Which version is used changes the outcome of eight claims (increases-nominally-more-in-vla, directional-units, figs6b-form-consistent-across-directions, fig3a-vla-leads-gpi, fig3b-gpi-decr-lag-vla-incr, latency-no-direction-difference, figs8df-ten-percent-latencies and figs9-latency-magnitude)."
f=fnd('leave out a unit\'s window from the noise'); f['statement']=f['statement'].replace('Question for the authors.','A rule of at least 8 spikes per trial in both units would keep about the same shares. Question for the authors.')
f=fnd('time course of the correlation imposed'); f['statement']="The time course of the correlation imposed in the simulations of the minimum detectable correlation c0 is not given (Methods, Spike and rate correlations, paragraph 3). The c0 stored for whole recordings is matched when the correlation is spread over 4 ms, and at rest and during movement over 6 ms. Question for the authors. Over how many ms was the added correlation spread, why does it seem to differ between the periods, and on what grid was it searched? The outcome of ccf-sensitivity depends on it."
F+= [dict(kind='identifier_missing',datasets=['dryad-0cfxpnvxm'],severity='major',statement="The pair data of the deposit name no units or files, and hold more pairs than its unit list can form. Data_Fig4_S10.mat has 433 GPi-VLa pairs for the noise correlations and 432 for the CCFs, while the 394 units of the list give 374 pairs recorded in a common file. About 59 pairs then involve units that the list does not have, and no pair can be traced to its units.",notebook='pairs.ipynb',output='finding-deposit-pair-count'),
 dict(kind='metadata_error',datasets=['000947'],severity='minor',statement="In 279 pre-MPTP trials of Isis, in 73 files, movement_start_time is before cue_onset_time. Only one of them has an error_onset_time. 52 pass the paper's rule for outliers, most of them in five files of June 2017. Only one of these is in a file with units of the paper.",notebook='units_and_responses.ipynb',output='finding-movement-before-cue'),
 dict(kind='paper_inconsistency',statement="The Methods describe a one-sided KS permutation test for differences in distributions, but the printed p-values for the noise correlations (0.07 at rest and 0.388 during movement) come from a two-sided one. On the deposit's stored values the two-sided test gives 0.0700 and 0.3875, and the one-sided test 0.685 and 0.263. The p-values printed for the peaks of the CCFs do come from the one-sided test.",notebook='pairs.ipynb',output='claim:fig4-noise-corr-rare')]
exec(open(os.environ['TMPDIR']+'/ver.py').read())
open(p,'w').write(yaml.safe_dump(d,sort_keys=False,width=105,allow_unicode=True))
from collections import Counter
print(Counter(o['outcome'] for o in d['outcomes']),sum(o.get('assumed',False) for o in d['outcomes']),[o['claim'] for o in d['outcomes'] if o.get('seed_sensitive')],len(F)); print({k:(old[k],O[k]['outcome']) for k in O if old[k]!=O[k]['outcome']})
E
cat > $TMPDIR/ver.py <<'E'
rep=open('transcripts/schwab-2020/verifier-1-report.md').read()
rows=re.findall(r'^\| ([a-z0-9-]+) \| (reproduced|partially_reproduced|not_reproduced|blocked)([^|]*) \| (.*) \|$',rep,re.M)
V={a:(b,c.strip(),r) for a,b,c,r in rows}; assert set(V)==set(O),set(O)^set(V)
B={}   # points of section B that bear on a claim, closely quoted
B['ccf-sensitivity']="(Problem 1) The width of the imposed correlation is picked to match the deposit's own c0 ratio, so R is not independent of D. The choice is nearly a tie, mean log distance 0.057 for 5 lags and 0.063 for 4. The claim concerns whole recordings only, and there 4 lags fits best, which reverses the outcome."
B['fig4-ccf-rare']="(Problem 1) The width also sets which pairs are kept at rest and during movement (46 to 167 and 68 to 219); the conclusions of the variants do not change. (Problem 9) R has 371 GPi-VLa pairs and the deposit 432 CCF columns. Three missing units are unlikely to explain this. The notebook neither explains the gap nor runs the header's variant (000947's own units) on pairs."
B['table2-ccf-fraction']="(Problem 7) In a synthetic null, Poisson trains gave 6.0% significant pairs and regular GPi-like trains 2.4 to 3.2%. The paper's 5% chance level is therefore too high for such trains, and \"not above 5%\" is weak evidence. The method is the paper's own."
B['gpi-burst-pause-durations']="(Problem 2) Natural log and spike counting are justified \"as these give the paper's mean durations\", which is the quantity this claim tests. Counting n or more spikes is defensible from Legendy and Salcman's definition, but that should be the stated reason."
B['fig3a-vla-leads-gpi']="(Problem 3) The deposit's stored fits run from -1500 ms to the cue. With the longer trend this claim loses significance. These non-reproductions reflect method details more than the recordings. (Problem 13) The claims file's header does not list the detection trend period as open."
B['figs6b-form-consistent-across-directions']="(Problem 3) With the longer trend it becomes reproduced."
B['increases-nominally-more-in-vla']="(Problem 3) With the longer trend and the ISI windows of the deposit it is reproduced (p = 0.00045)."
B['figs9-latency-magnitude']="(Problem 3) With both changes it becomes partial."
B['fig3b-gpi-decr-lag-vla-incr']="(Problem 3) With both changes it becomes partial."
B['fig4-noise-corr-rare']="(Problem 4) The printed rule removes nothing in R, while the deposit keeps 332 and 372 of 866, so the authors evidently applied a stricter rule. With at least 10 spikes per trial, R gives p = 0.163 and 0.482, which would be reproduced. On D the signed test gives 0.685 and 0.263, not the printed 0.07 and 0.388, so the claims file's signed reading is probably not the paper's test."
B['figs12-gpi-gpi-synchrony-low']="(Problem 5) G_140728_1 channels 1 and 2 share 99% of their spikes, yet count as a GPi-GPi pair. Removing it moves the fraction to 10.6%, inside tolerance. (Problem 10) The mean without outliers is compared with the band computed with them."
B['table1-ap-width']="(Problem 6) The comment says the spike lies within 0.6 ms of its time, but the search runs from -0.74 to +0.82 ms. Troughs sit near the edge of the search. The outcome depends on window and pairing."
B['fig5-vla-decrease-after-gpi-bursts']="(Problem 8) Trial-shuffle surrogates are biased, as events moved to a rest segment of another length can land in movement periods. The pause result is less secure, because it disappears with rest-only rates."
B['behavior-rt-mt']="(Problem 11) Valid trials include a reaction time of -2.48 s and a movement duration of 2.85 s. The rule follows the paper but lets clear errors through."
B['figs3-emg-onset']="(Problem 12) The control period is the whole trace up to the cue, not 700 ms. The docstring says so."
B['fig5d-pauses-follow-bursts']="(Problem 13) The claims file does not say over what period \"negative on average before\" is taken."
B['fig6-simulation']="(Problem 13) The claims file equates samples 100 to 110 with 0 to 10 ms, but the stored axis there runs from -1 to 9."
B['fig1-vla-localization']="All 378 assets of 000947 are reaching-task sessions (254 pre-MPTP, 124 post-MPTP), and no asset's metadata mentions stimulation, SCP or mapping. The 36 Dryad files are the scripts and the figure inputs, and none is named for mapping data. No part of the claim can be tested. A listing of one file's groups and electrode columns would confirm the absence."
fitcheck="As it asked, the detection is now run on the deposit's own mean functions. With the longer fit it finds 555 of 567 stored increases and 277 of 312 decreases, 96% or more of them within 1 ms."
A_="The outcome now carries `assumed`, a deviation gives its value under the deposit's trend and ISI windows, and the summary has a table of the eight claims these change. "
Rr={}
Rr['ccf-sensitivity']="Changed to reproduced, as the verifier gives it. The width no longer rests on a comparison of 000947 with the deposit. The deposit's surrogates give each of its pairs' expected coincidence count, and c0 simulated at those counts equals the stored c0 with 4 lags for whole recordings (median log ratio 0.000), and is nearest with 6 at rest and during movement. The three values are then 18.15, 10.0 and 5.75%. At one of the four extra seeds the first falls to 18.0%, below its bound, so the outcome is marked `seed_sensitive`."
Rr['fig4-ccf-rare']="The limit on c0 now uses the widths found for ccf-sensitivity, which keeps 338, 147 and 205 pairs. The pair counts are printed in a cell of their own. The paper's list of 394 units gives 374 pairs and the deposit has 433, so the three missing units explain 3 of the difference; a finding is added. The pair claims are now also run on 000947's own 463 units (493 pairs), with p = 1.000 in each period. Outcome unchanged."
Rr['table2-ccf-fraction']="A null from the recordings is added, with trains put out of step, which gives 2.7, 2.0 and 0.0% significant pairs, in line with the verifier's simulation. The result now says that \"not above 5%\" is weak evidence. Numbers updated for the new widths of c0. Outcome unchanged."
Rr['ccf-direction-specific']="Numbers updated for the pairs that the new width of c0 keeps. The second test is now close (p = 0.059) and gives 0.044 at one extra seed, so the outcome is marked `seed_sensitive`. Outcome unchanged."
Rr['fig4df-population-ccf']="Numbers updated for the pairs that the new width of c0 keeps; 000947's own units are added. Outcome unchanged."
Rr['ccf-sign-balance']="Numbers at rest updated for the pairs that the new width of c0 keeps (7 positive, 1 negative, p = 0.03). Outcome unchanged."
Rr['ccf-peak-tracks-noise']="With the widths of c0 found from the deposit the values are 0.824, 0.584 and 0.629, inside tolerance under all five seeds, so `seed_sensitive` is removed. The result says that 4 lags or 2 would put a value outside. Outcome unchanged."
Rr['gpi-burst-pause-durations']="The stated reason is now Legendy and Salcman's definition for the count, and the usual meaning of a log without a base, which is MATLAB's, for the logarithm. The deviation still says that the reading was first chosen by its result and that the claim is a weak test of it. Outcome unchanged."
Rr['fig3a-vla-leads-gpi']=A_+fitcheck+" The trend period is asked as a question to a reader. The variant with both of the deposit's choices gives p = 0.009. Outcome unchanged."
Rr['figs6b-form-consistent-across-directions']=A_+fitcheck+" Outcome unchanged."
Rr['increases-nominally-more-in-vla']="The deviation already named both choices. The value with the longer trend alone is added (p = 0.44). "+fitcheck+" Outcome unchanged."
Rr['figs9-latency-magnitude']="The notes now say that the variant with the deposit's choices would be partial. "+fitcheck+" Outcome unchanged."
Rr['fig3b-gpi-decr-lag-vla-incr']=A_.replace('The outcome now carries `assumed`, a deviation','A deviation')+"Outcome unchanged."
for k,x in (('directional-units','reproduced'),('latency-no-direction-difference','not reproduced'),('figs8df-ten-percent-latencies','partially reproduced')):
    Rr[k]=A_+f"With both of the deposit's choices this one would be {x}. Outcome unchanged."
Rr['fig4-noise-corr-rare']="The thresholds are printed. A mean of at least 8 spikes per trial in both units keeps the deposit's shares of pairs and targets in both periods; with it rest still differs (p = 0.025). A two-sided version of the test gives exactly the printed p-values on the deposit (0.0700 and 0.3875), so it is likely the paper's; 000947 fails it too. A finding and a question to a reader are added. Outcome unchanged."
Rr['table2-noise-corr-fraction']="The fractions under the rule that keeps the deposit's shares are added (7.5 and 7.1%), with the same outcome. No other change."
Rr['figs12-gpi-gpi-synchrony-low']="Changed to partially reproduced. The pair of one neuron listed twice is left out, as it is no pair, which puts the fraction at 10.6%, inside tolerance; the values with it are still shown. The mean stays outside the band at 3 lags without the outliers, also with the band made again on the remaining pairs, as asked. One of the four extra seeds gives 12.7%, so the outcome stays `seed_sensitive`. `assumed` is removed, as the limit on c0 leaves out no pair here."
Rr['table1-ap-width']="Fixed. The times of the troughs are printed. They lie 0.70 ms (GPi) and 0.74 ms (VLa) after the stored spike time at the median, and the old search cut some off. The minimum is now searched from -0.4 to 1.4 ms, the comment is corrected, and more windows are shown. With the troughs found, the pairing within tolerance is (a)(i), the maximum after the minimum (0.263 and 0.531 ms), and the assumption is changed to it. Outcome unchanged."
Rr['fig5-vla-decrease-after-gpi-bursts']="The averages with shuffled events kept inside rest segments are added, with all VLa rates and with rates at rest only. The decrease after pauses is then no longer below the band, and the one after burst onsets touches it at 779 ms. The result now calls the evidence weak. Under the criterion one event out of three still gives partial. The claim is also run on 000947's own units, with the same result. Outcome unchanged."
Rr['fig5-pairs-mostly-decreases']="000947's own units are added (9.9, 9.3 and 7.4% of pairs). The reason for the reading of the surprise is restated as for gpi-burst-pause-durations. Outcome unchanged."
Rr['behavior-rt-mt']="The paper's rule is kept, and a variant leaves out the trials that start before the cue, without effect on the outcome. There are 279 such trials, 52 of them valid, and one of these is in a file with units of the paper; a finding is added. Outcome unchanged."
Rr['behavior-error-rates']="The rates with the trials that start before the cue counted as errors are added (3.46 and 3.72%). Outcome unchanged."
Rr['figs3-emg-onset']="The deposited traces start 500 ms before movement, so a 700 ms control period is not possible. The length used (271 ms) is now printed, and recorded as a deviation. Outcome unchanged."
Rr['fig5d-pauses-follow-bursts']="The means over the last 200, 300 and 500 ms are printed (-2.85, -0.80 and 1.33, x 1000), the period is a recorded deviation, and the wording is asked as a question to a reader. Outcome unchanged."
Rr['fig6-simulation']="The same analysis at lags 0 to 10 ms is added, and both trends and the fit hold there. The axis is asked as a question to a reader. Outcome unchanged."
Rr['fig1-vla-localization']="The groups and the columns of the electrode, trial and unit tables of all 254 pre-MPTP files are now listed in the notebook. None is for stimulation or mapping. Outcome unchanged."
res=[]
for o in d['outcomes']:
    k=o['claim']; b,c,r=V[k]
    lead=(c.strip('(), ').replace('data_missing','data_missing')+'. ') if c else ''
    lead=lead[:1].upper()+lead[1:]
    if k=='fig1-vla-localization': lead,r='',''
    txt=(lead+r+(' ' if (lead or r) and k in B else '')+B.get(k,'')).strip().replace('(B1)','').replace('; B1)',')').replace('; B4)',')').replace('; B2)',')')
    res.append(dict(claim=k,agrees=b==old[k],outcome=b,reason=txt,response=Rr.get(k,'No change.')))
d['verifications']=[dict(date='2026-12-26',kind='agent',by='Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
 reviewed="The first executed notebooks with the conclusion cells and the summaries removed, the helper module and the claims file, with the paper's full text. The verifier tested the CCF sign convention, the jitter test, the onset detection, the burst search and the shuffled surrogates on synthetic data, and checked the file list and metadata of both archives. Cells are cited as u[n] in units_and_responses.ipynb and p[n] in pairs.ipynb, as numbered in those copies, and problems as numbered in its report, transcripts/schwab-2020/verifier-1-report.md.",results=res)]
print('disagree',[x['claim'] for x in res if not x['agrees']])
E
sed -i 's/^import sys,os; sys.path/import sys,os; sys.path/' $TMPDIR/apply.py; python3 $TMPDIR/rec.py
```

```
Sat Dec 26 04:03:39 UTC 2026
Installed kernelspec registry-schwab-2020 in executed/schwab-2020/.venv/share/jupyter/kernels/registry-schwab-2020
0 error(s)
pass  units_and_responses.ipynb  (299 s)
pass  pairs.ipynb  (1810 s)
Sat Dec 26 04:39:04 UTC 2026
```

```
disagree ['ccf-sensitivity']
Counter({'reproduced': 28, 'partially_reproduced': 10, 'not_reproduced': 8, 'blocked': 1}) 19 ['ccf-direction-specific', 'ccf-sensitivity', 'figs12-gpi-gpi-synchrony-low'] 29
{'ccf-sensitivity': ('not_reproduced', 'reproduced'), 'figs12-gpi-gpi-synchrony-low': ('not_reproduced', 'partially_reproduced')}
[This command modified 1 file you've previously read: attempts/schwab-2020-02.yaml. Call Read before editing.]
```

**Agent**

The clean run passed (5 and 30 minutes). Comparing its outputs with the numbers I wrote, and adding the questions for a reader.

**Agent calls Bash**

```bash
cat > questions/schwab-2020.yaml <<'E'
# Questions from attempt schwab-2020-02 (author revision after verifier round 1, 2026-12-26) about
# the claims file claims/schwab-2020.yaml. Each is asked under docs/protocol.md, "Hand over for
# verification", on a point the verifier reported. The attempt applied the criteria as written.
paper: doi:10.1371/journal.pbio.3000829
questions:
- claim: fig3a-vla-leads-gpi
  asked: 2026-12-26
  question: The header (DETECTION) fixes the control trend to the 700 ms before the median go cue and
    does not list the period of the fit as open. The Results and the legends of Figs 2 and S4 speak
    of the trend of activity before the go cue without a length, and the fits stored in the deposit
    run from -1500 ms to the cue. Should the header name the longer fit as a second reading, for this
    claim and the others that use the detected changes?
  passage: Methods, Spike sorting and detection, "a 700-ms window that ended at the median time of
    target LED onset) after any linear trend in the mean activity function from that period was
    subtracted"; Results, "linear trend ± confidence interval [CI] of activity prior to go-cue
    presentation".
  why: With the longer fit on 000947 this claim loses significance (p = 0.072) and would be not
    reproduced, figs6b-form-consistent-across-directions would be reproduced, and
    increases-nominally-more-in-vla would be partially reproduced.
- claim: fig4-noise-corr-rare
  asked: 2026-12-26
  question: The criterion takes the one-sided KS permutation test, for a shift to the right, on signed
    correlations, and says that this choice is the file's reading. On the deposit's stored values
    that test gives p = 0.685 and 0.263, not the printed 0.07 and 0.388. A two-sided version, the
    larger of the KS statistics in the two directions, gives 0.0700 and 0.3875. Should the criterion
    judge the two-sided test?
  passage: Results, Correlated activity in GPi-VLa cell pairs is rare and unbiased, paragraph 5,
    "the overall distribution of noise correlations was not significantly different from the control
    distribution (Fig 4G and 4H; p = 0.07 during rest, p = 0.388 during movement; permutation test)",
    which does not say one-sided, as paragraph 1 does for the CCFs; Methods, Statistical testing,
    paragraph 2, "We computed the one-sided KS statistic".
  why: The outcome on 000947 is not reproduced under both (two-sided p below 0.0025 at rest and 0.028
    during movement), but under a stricter rule for which correlations are kept the two tests differ.
    With at least 10 spikes per trial the one-sided test finds nothing and the two-sided one finds a
    difference during movement (p = 0.010).
- claim: fig5d-pauses-follow-bursts
  asked: 2026-12-26
  question: Partial reproduction asks that the mean be "negative on average before" the end of the
    burst, without saying over what period. Is it the 200 ms that the first part of the criterion
    names, or all 500 ms before it?
  passage: Results, VLa activity decreases with bursts and pauses in GPi activity, paragraph 2,
    "showed a broad (>200 ms) period of negative correlation (i.e., reduced likelihood of a pause) at
    negative time lags".
  why: On 000947 the mean is negative over the last 200 ms and positive over all 500 ms. The claim is
    partially reproduced under the first reading, which the attempt used, and not reproduced under the
    second.
- claim: fig6-simulation
  asked: 2026-12-26
  question: The criterion takes "0 to 10 ms (samples 100 to 110, Fig6.m)". On the lag axis stored in
    Data_Fig6.mat these samples are -1 to 9 ms. Should the criterion name the samples, as the script
    does, or the lags?
  passage: Fig6.m and the variable `lags` of Data_Fig6.mat; Results, Simulations suggest GPi-VLa
    communication scales with GPi synchrony and convergence, paragraph 1.
  why: It does not change the outcome here. Both trends hold at every step at -1 to 9 and at 0 to 10
    ms, with R2 of 0.938 and 0.895.
E
cat > $TMPDIR/cmp.py <<'E'
import json,re,os
T=os.environ['TMPDIR']
def outs(p):
    r={}
    for i,c in enumerate(json.load(open(p))['cells']):
        t=c['metadata'].get('tags',[])
        if c['cell_type']=='code':
            r[(i,tuple(t))]=''.join(''.join(o.get('text','')) for o in c['outputs'] if o['output_type']=='stream')
            for o in c['outputs']:
                if o['output_type']=='error': print('ERR',i)
    return r
for n,f in (('units_and_responses','u.out'),('pairs','p.out')):
    dev=set(re.sub(r'\d+ s\b','',l).strip() for l in open(f'{T}/{f}'))
    for k,v in outs(f'executed/schwab-2020/{n}.ipynb').items():
        new=[l for l in v.splitlines() if l.strip() and re.sub(r'\d+ s\b','',l).strip() not in dev]
        if new: print(n,k); [print('   ',l[:400]) for l in new]
E
python3 $TMPDIR/cmp.py; python tools/entry.py check entries/schwab-2020 | tail -8; ls tools | head -40
```

```
units_and_responses (119, ('claim:fig6-simulation',))
    Variant, lags 0 to 10: grows with c at every step True, shrinks with N at every step True, k = 0.2871, R2 = 0.895
    Run time so far 4.8 min
pairs (5, ('finding-duplicate-gpi-unit',))
    GPi units of the paper in that file: 2 | VLa units: 0
pairs (6, ('finding-deposit-pair-count',))
    GPi-VLa pairs: 433 in the deposit's noise correlations and 432 in its CCFs; 374 from the 394 units of the paper's list, 371 from the 391 found in 000947, 493 from 000947's own 463 units
    GPi-GPi pairs: 175 from the list, 174 from R
    Variables of Data_Fig4_S10.mat, none of which names a unit or file: ['CCF', 'NCs', 'cCCF', 'cNCs']
pairs (57, ('claim:fig5d-pauses-follow-bursts',))
    Run time 30.1 min
0 error(s)
__pycache__
agent_run.py
api_schemas
archive_transcripts.sh
archives
author_notes.py
authors.py
backfill_summaries.py
[... 32 more lines not kept]
```

**Agent**

The outputs match the development run. Last check: does every decimal in the conclusions appear in the printed outputs?

**Agent calls Bash**

```bash
cat > $TMPDIR/num.py <<'E'
import json,re
for n in ('units_and_responses','pairs'):
    C=json.load(open(f'executed/schwab-2020/{n}.ipynb'))['cells']
    S=json.load(open(f'entries/schwab-2020/{n}.ipynb'))['cells']; assert len(C)==len(S)
    al=''
    for c in C:
        if c['cell_type']=='code': al+=''.join(''.join(o.get('text','')) for o in c['outputs'] if o['output_type']=='stream')
    nums=[abs(float(x)) for x in re.findall(r'-?\d+\.?\d*(?:e-?\d+)?',al)]
    import bisect; nums.sort()
    for i,c in enumerate(S):
        t=''.join(c['source'])
        if t.startswith('**Result'):
            bad=[]
            for x in re.findall(r'\d+\.\d+',t):
                h=.5*10**-len(x.split('.')[1])*1.001; v=float(x)
                j=bisect.bisect_left(nums,v-h); ok=j<len(nums) and nums[j]<=v+h
                if not ok: bad.append(x)
            if bad: print(n,i,S[i-1]['metadata'].get('tags'),bad)
E
python3 $TMPDIR/num.py
python3 - <<'E'
import yaml
d=yaml.safe_load(open('attempts/schwab-2020-02.yaml'))
for r in d['verifications'][0]['results']:
    if r['claim'] in ('ccf-sensitivity','fig1-vla-localization','figs12-gpi-gpi-synchrony-low','table1-ap-width','fig3b-gpi-decr-lag-vla-incr','behavior-rt-mt','ccf-direction-specific','figs9-latency-magnitude','fig5-pairs-mostly-decreases'): print(r,'\n')
for o in d['outcomes']:
    if o['claim'] in ('figs12-gpi-gpi-synchrony-low','ccf-sensitivity','directional-units'): print(yaml.safe_dump(o,sort_keys=False,width=140))
E
grep -n -w "rather\|—" attempts/schwab-2020-02.yaml questions/schwab-2020.yaml entries/schwab-2020/{README.md,schwab.py}; date -u
```

```
units_and_responses 29 ['claim:recording-trials-per-unit'] ['174.7']
units_and_responses 71 ['claim:directional-units'] ['28.17']
units_and_responses 120 ['claim:fig6-simulation'] ['93.8']
pairs 10 ['claim:ccf-sensitivity'] ['18.09']
{'claim': 'table1-ap-width', 'agrees': True, 'outcome': 'reproduced', 'reason': 'Sensitive. Only pairing (a)(ii) has both means in tolerance (0.250 and 0.467 ms). The other three give only the difference (u[28]). (Problem 6) The comment says the spike lies within 0.6 ms of its time, but the search runs from -0.74 to +0.82 ms. Troughs sit near the edge of the search. The outcome depends on window and pairing.', 'response': 'Fixed. The times of the troughs are printed. They lie 0.70 ms (GPi) and 0.74 ms (VLa) after the stored spike time at the median, and the old search cut some off. The minimum is now searched from -0.4 to 1.4 ms, the comment is corrected, and more windows are shown. With the troughs found, the pairing within tolerance is (a)(i), the maximum after the minimum (0.263 and 0.531 ms), and the assumption is changed to it. Outcome unchanged.'} 

{'claim': 'behavior-rt-mt', 'agrees': True, 'outcome': 'reproduced', 'reason': "Mean values, sessions of the deposit's table: reaction time p = 0.14 and 0.22, both movement-duration effects present. The reaction-time interaction is absent (p = 0.096). Medians (animal p = 0.047) or all sessions break the reaction-time part (u[33]). (Problem 11) Valid trials include a reaction time of -2.48 s and a movement duration of 2.85 s. The rule follows the paper but lets clear errors through.", 'response': "The paper's rule is kept, and a variant leaves out the trials that start before the cue, without effect on the outcome. There are 279 such trials, 52 of them valid, and one of these is in a file with units of the paper; a finding is added. Outcome unchanged."} 

{'claim': 'fig3b-gpi-decr-lag-vla-incr', 'agrees': True, 'outcome': 'reproduced', 'reason': '-34.0 ms fits the Table 1 reading, and V
[... 86 more lines not kept]
```

**Agent calls Bash**

```bash
ls entries/schwab-2020; grep -rn "questions/" tools/*.py | head; ls schemas; for f in questions/*.yaml; do head -12 $f | grep -c "^dataset"; done | sort | uniq -c; python tools/entry.py all entries/schwab-2020 | tail -4; python tools/entry.py handover entries/schwab-2020 | tail -3; git status --short 2>/dev/null | head -20
```

```
README.md
__pycache__
entry.yaml
pairs.ipynb
requirements.in
requirements.lock.txt
schwab.py
units_and_responses.ipynb
tools/datasets.py:9:files in the repository (claims/, questions/, transcripts/, attempt branches, the paper store) are
tools/intake.py:248:        allowed = {claims_path, f"questions/{p}.yaml"}
tools/intake.py:299:            if x not in (claims_path, f"questions/{p}.yaml"):
tools/intake.py:309:        elif not (x.startswith(f"entries/{p}/") or x == f"questions/{p}.yaml" or x.startswith(f"questions/{p}/")):
tools/intake.py:312:        if not (authoring and (x.startswith(f"entries/{p}/") or x.startswith(f"questions/{p}/"))):
tools/migrate_paper_first.py:20:| questions/<folder>.yaml | questions/<key>.yaml | questions/<key>/<folder>.yaml |
tools/migrate_paper_first.py:165:            moves.append((f"questions/{folder}.yaml",
tools/migrate_paper_first.py:166:                          f"questions/{keys[doi]}/{folder}.yaml" if doi in several else f"questions/{keys[doi]}.yaml"))
tools/paper_records.py:14:    questions/<key>.yaml                   the author's questions on them
tools/paper_records.py:20:questions/<key>/<folder>.yaml, transcripts/<key>/<folder>/ and entries/<key>-<folder>/, one per dataset.
attempt.schema.json
claims.schema.json
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
ls entries/schwab-2020/__pycache__ && rm -r entries/schwab-2020/__pycache__; python tools/entry.py check entries/schwab-2020 | tail -1; date -u
```

```
schwab.cpython-313.pyc
0 error(s)
Sat Dec 26 04:41:04 UTC 2026
```

**Agent**

Round 1 of the review of `schwab-2020-02` is answered and recorded. Two outcomes changed. The clean run passed (5 and 30 minutes), the entry check gives 0 errors, and nothing is committed.

The 47 claims now stand at 28 reproduced, 10 partially reproduced, 8 not reproduced and 1 blocked. 19 outcomes rest on an assumption and 3 depend on the random seed.

## Outcomes that changed
- **`ccf-sensitivity`: not reproduced → reproduced**, as the verifier gave it.
  - The width of the imposed correlation now comes from the deposit alone. At each deposited pair's own coincidence count, 4 lags gives the stored c0 (median log ratio 0.000).
  - It is a narrow pass: the first value is 18.15% against a limit of 18.09%, and one extra seed would make it partial. I already knew the 4-lag results when I changed the rule, and the record says so.
- **`figs12-gpi-gpi-synchrony-low`: not reproduced → partially reproduced.** One "pair" was a single neuron listed twice. Without it, 10.6% of pairs are significant, which is inside tolerance.

## Corrected
- **Action potential width:** my search window cut off some troughs, which lie about 0.7 ms after the stored spike times. The outcome holds, but now under a different width definition: the maximum after the minimum.
- **Burst rule:** it is now justified by Legendy and Salcman's definition, not by the durations it produces.
- **A critical finding overstated its effect:** it said every pair with the duplicated neuron counts twice. The neuron only forms a pair with itself and counts twice among single units.

## Added
- **Onset detection:** run on the deposit's own functions, it finds 555 of 567 stored increases and 277 of 312 decreases. At least 96% of those are within 1 ms.
- **Trend period and interval functions:** a table shows the eight claims whose outcome depends on these choices.
- **Noise correlations:** a two-sided test on the deposit gives exactly the printed p-values, although the Methods describe a one-sided one. 000947 fails both.
- **Missing pairs:** the paper's unit list can form only 374 pairs, but the deposit holds 433.
- **VLa decrease after pauses:** it disappears when shuffled events are kept inside rest periods. The outcome stays partial, but the evidence is now called weak.
- **Other checks:** the pair claims also run on 000947's own units, and all 254 pre-MPTP files are confirmed to hold no stimulation or mapping data.
- **Records:** three new findings, and four questions for a reader in `questions/schwab-2020.yaml`.

## Not done
- **The authors' exact rules** for excluding noise correlations and detecting bursts are still unknown. They stay as questions for the authors.
- **35 stored decreases** are not recovered by the detection code, and I did not find out why.
- **`summaries/schwab-2020-01.md`**, from an earlier attempt, was in the checkout although this attempt is meant to be blind. I did not open it, but `tools/blind.sh` may need to remove it.

## End of run

67 turns, 85 minutes, $6.29 at API prices, result: success.
