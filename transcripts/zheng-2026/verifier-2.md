# zheng-2026 · verifier-2 · run 51959530339

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -laR . | head -60; wc -c *; cat round-1-report.md
```

```
.:
total 840
drwxr-xr-x 6 runner runner    4096 Dec 26 14:29 .
drwxr-xr-x 8 runner runner    4096 Dec 26 14:29 ..
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 26 14:12 .bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 26 14:12 .bashrc
drwxr-xr-x 5 runner runner    4096 Dec 26 14:29 .claude
-rw-r--r-- 1 runner runner       0 Dec 26 14:29 .env
-rw-r--r-- 1 runner runner       0 Dec 26 14:29 .env.development
-rw-r--r-- 1 runner runner       0 Dec 26 14:29 .env.development.local
-rw-r--r-- 1 runner runner       0 Dec 26 14:29 .env.local
-rw-r--r-- 1 runner runner       0 Dec 26 14:29 .env.production
-rw-r--r-- 1 runner runner       0 Dec 26 14:29 .env.production.local
-rw-r--r-- 1 runner runner       0 Dec 26 14:29 .env.test
-rw-r--r-- 1 runner runner       0 Dec 26 14:29 .env.test.local
drwx------ 2 runner runner    4096 Dec 26 14:29 .git
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 26 14:12 .gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 26 14:12 .github
-rw-r--r-- 1 runner runner       0 Dec 26 14:29 .gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 26 14:12 .idea
[... 150 more lines not kept]
```

**Agent calls Bash**

```bash
cat README.md; head -c 48000 zheng-2026-01.yaml
```

```
<persisted-output>
Output too large (50.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/41dbddfe-c4d4-44e5-83b0-6d61451c12e3/tool-results/bekzgq560.txt

Preview (first 2KB):
# Zheng et al. (2026) from OpenNeuro ds008610

Tests the findings of [Zheng et al. (2026)](https://doi.org/10.1038/s41467-026-75826-8) on
[OPENNEURO:ds008610](https://openneuro.org/datasets/ds008610/versions/1.0.0), which holds local field
potentials (LFP) recorded in the thalamic nucleus VPL of two macaques during focused ultrasound (FUS)
and tactile stimulation. The dataset has no spikes, no control without ultrasound and no fMRI. Claims
on those use the paper's source data on
[Figshare](https://doi.org/10.6084/m9.figshare.32329938.v1) where it holds them, and are blocked
where it does not.

| Claim | Outcome |
|---|---|
| The deposited traces are averages of recordings in this dataset (link, added by this attempt) | Partially reproduced |
| Tactile stimulation changes LFP power at its onset and offset | Reproduced |
| FUS evokes a negative deflection and a rebound, absent without FUS | Reproduced |
| The LFP amplitude is larger for tactile stimulation than for FUS | Not reproduced |
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +48001 zheng-2026-01.yaml; ls -la paper
```

```
E) and ses-ieeg02 (called the LFP dataset), with the same start
    time and an identical LFP array (MD5 of all samples and channels). Seven of them have different run
    numbers in the two sessions. Nothing in the files says so, and pooling sessions counts these runs
    twice.
  notebook: reproduce_zheng_2026.ipynb
  output: finding-duplicate-sessions
- kind: data_missing
  about: data
  severity: major
  statement: The dataset holds no spikes, although the README describes a spikes dataset. All 65 files
    hold only the 1-kHz LFP. There are also no control runs without ultrasound, which the paper compares
    with (15 runs).
  notebook: reproduce_zheng_2026.ipynb
  output: finding-no-spikes
- kind: data_missing
  about: data
  severity: major
  statement: Of the paper's 41 ultrasound runs, 26 can be identified in the dataset by their run-averaged
    trace (22 as averages of all trials, 4 with some trials left out), and the dataset has 31 distinct
    runs on the VPL. At least 10 of the 41 are therefore absent, and 15 match nothing. Nothing says which
[... 381 more lines not kept]
```

**Agent calls Bash**

```bash
cat zheng-2026.yaml
```

```
<persisted-output>
Output too large (54.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/41dbddfe-c4d4-44e5-83b0-6d61451c12e3/tool-results/bpni1fn3h.txt

Preview (first 2KB):
# Claims for Zheng et al. (2026), "Transcranial focused ultrasound modulates spiking, LFP, and
# BOLD activity in the primate thalamus", Nature Communications, on OPENNEURO:ds008610.
#
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub
# Actions"), 2026-12-26, protocol as stated in docs/protocol.md.
#
# Text read: the version of record as served by Europe PMC (PMC13500481, open access JATS,
# flattened), with its Results, figure legends, Discussion and Methods, and the Supplementary
# Information PDF (Figures S1 to S7, Tables S1 to S5), whose pages were also viewed. The images
# of the main figures were not available to the reader: anything shown only as a mark in a main
# figure (which 50-ms columns carry asterisks in Figure 3, the unmarked comparisons of Figure
# 6c and 6e to 6i) is named as unseen where it matters.
#
# Code: the paper links none and has no code availability statement. It says "custom-written
# codes in Matlab" with FieldTrip, Offline Sorter, NeuroExplorer and GraphPad Prism 10. The
# figshare record it cites (doi:10.6084/m9.figshare.32329938) lists source-data spreadsheets for
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -I - <<'E'
import json
nb=json.load(open('reproduce_zheng_2026.ipynb'))
o=open('nb.txt','w')
for i,c in enumerate(nb['cells']):
    o.write(f"\n##### [{i}] {c['cell_type']}\n"+''.join(c['source'])+'\n')
    for x in c.get('outputs',[]):
        t=x.get('text') or x.get('data',{}).get('text/plain') or x.get('traceback','')
        o.write('--- OUT\n'+''.join(t)+'\n')
E
wc nb.txt; grep -n '^##### ' nb.txt | tr '\n' ' '
```

```
2190  24395 176639 nb.txt
2:##### [0] markdown 64:##### [1] code 96:##### [2] markdown 99:##### [3] code 275:##### [4] markdown 283:##### [5] code 321:##### [6] markdown 328:##### [7] code 373:##### [8] markdown 376:##### [9] code 392:##### [10] markdown 395:##### [11] code 433:##### [12] markdown 444:##### [13] code 551:##### [14] code 638:##### [15] markdown 647:##### [16] markdown 653:##### [17] code 698:##### [18] markdown 717:##### [19] code 740:##### [20] markdown 743:##### [21] code 765:##### [22] markdown 772:##### [23] code 872:##### [24] markdown 879:##### [25] markdown 884:##### [26] code 940:##### [27] markdown 948:##### [28] code 978:##### [29] markdown 985:##### [30] code 1030:##### [31] markdown 1034:##### [32] markdown 1041:##### [33] code 1077:##### [34] markdown 1082:##### [35] markdown 1089:##### [36] code 1188:##### [37] markdown 1195:##### [38] code 1237:##### [39] markdown 1244:##### [40] code 1283:##### [41] markdown 1290:##### [42] markdown 1295:##### [43] code 1329:##### [44] markdown 1332:##### [45] markdown 1337:##### [46] code 1420:##### [47] markdown 1427:##### [48] markdown 1432:##### [49] code 1482:##### [50] markdown 1487:##### [51] markdown 1492:##### [52] code 1533:##### [53] markdown 1537:##### [54] markdown 1542:##### [55] code 1578:##### [56] markdown 1583:##### [57] markdown 1588:##### [58] code 1626:##### [59] markdown 1631:##### [60] markdown 1637:##### [61] code 1664:##### [62] markdown 1668:##### [63] code 1697:##### [64] markdown 1705:##### [65] code 1741:##### [66] markdown 1745:##### [67] code 1763:##### [68] markdown 1770:##### [69] code 1834:##### [70] markdown 1840:##### [71] markdown 1845:##### [72] code 1864:##### [73] markdown 1868:##### [74] markdown 1873:##### [75] code 1887:##### [76] markdown 1892:##### [77] markdown 1897:##### [78] code 1911:##### [79] markdown 1915:##### [80] markdown 1920:##### [81] code 1946:##### [82] markdown 1949:##### [83] markdown 1954:##### [84] code 2023:##### [85] markdown 2032:#####
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 24000 zheng-2026-01.yaml
```

```
schema_version: 3
id: zheng-2026-01
datasets:
- archive: openneuro
  id: ds008610
  version: 1.0.0
  doi: 10.18112/openneuro.ds008610.v1.0.0
  relation: primary
paper: doi:10.1038/s41467-026-75826-8
date: '2026-12-26'
entry: zheng-2026
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 309 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +24001 zheng-2026-01.yaml | head -c 24500; cat README.md | tail -n +15
```

```
. Set B
    gives 4 of 5 and 4 of 15, set A 3 of 5 and 6 of 15. With windows that share no edge step sets C and
    B give 5 of 5 (theta late 0.027 and 0.032) with 7 and 5 of 15, and set A 3 of 5 with 8 of 15, which
    are partially reproduced as well; a baseline that ends before the spectral window reaches the onset
    changes no marked comparison. As a share of each step, sets C and B give 3 of 5 and set A 2 of 5,
    which would not be reproduced. The deposited values give 5 of 5 and 2 of 15 (beta baseline p = 0.046,
    gamma early p = 0.028).
  deviations:
  - The 15 runs without ultrasound are the authors' deposited run averages, as the dataset has none. Their
    channels were chosen by the authors.
  - Assumed. Power is that of the run-averaged trace, the evoked response, not the average of single-trial
    power. The Methods average the trials of a run first, and the deposited delta, theta and alpha powers
    correlate at 0.92 to 0.97 with this reading and at 0.23 to 0.47 with trial-averaged power.
  - Assumed. The share of all steps, reading (b) of the criterion, is judged, because its scale fits Figure
    S4.
  - Assumed. In set A the channel of a run is the one with the largest valley-to-peak amplitude in the
    run average (z-scored on its own baseline); in sets B and C it is the paper's own. The Methods say
    only that time series at channels "with the strongest LFP responses within each run were selected
    for group analysis" (criterion of fig2e-tactile-lfp-larger, details 1 and 2). In 14 of the 26 identified
    ultrasound runs the paper's channel is not the one with the largest amplitude.
[... 346 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,440p nb.txt | head -c 29900
```

```
##### [0] markdown
# Reproducing Zheng et al. (2026) from OpenNeuro ds008610

Paper. Zheng N, Yang PF, Phipps MA, et al. (2026). Transcranial focused ultrasound modulates spiking,
LFP, and BOLD activity in the primate thalamus. *Nature Communications*.
[doi:10.1038/s41467-026-75826-8](https://doi.org/10.1038/s41467-026-75826-8). The claims file was written
from the version of record (PMC13500481) and its Supplementary Information.

Dataset. [OPENNEURO:ds008610](https://openneuro.org/datasets/ds008610/versions/1.0.0), snapshot 1.0.0,
doi:10.18112/openneuro.ds008610.v1.0.0 (openneuro:ds008610/1.0.0). The paper cites no version of it, and 1.0.0 is the only published
snapshot. It holds the 1-kHz local field potential (LFP) of two macaques, recorded with 32 channels in the
thalamic nucleus VPL during focused ultrasound (FUS) on the VPL, FUS on the insula, and tactile stimulation. It has no
spikes, no control without FUS, and no fMRI. The identifier of every NWB file and events table read is printed in the data check.

Second source. The paper's Data availability statement names a Figshare record of source data,
[doi:10.6084/m9.figshare.32329938.v1](https://doi.org/10.6084/m9.figshare.32329938.v1) (figshare:32329938/1, the only version). It
holds run-averaged LFP traces, band powers per run, and the firing rates of the responsive units, processed by the authors.
Claims the OpenNeuro dataset cannot test alone use it: "with inputs" takes only the 15 runs without FUS (or, for one claim, the spikes)
from it, "elsewhere" is tested on it alone. Those tests start from the authors' processed values, so they check the paper's last
steps and not the recordings, the spike sorting or the selection of units.
[... 346 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 440,770p nb.txt | head -c 29900
```

```
Each deposited trace is correlated with the run average of every channel of every run over 4 s. `r_next` is the best value in any other run.
Each trace is then compared with the unfiltered run averages, with weighted sums of the 32 channels, and with weighted sums of the single trials of one channel, which cover any subset of trials.

##### [13] code
match = {k: v.match_rows(x, R) for k, x in dep.items()}
for k, m in match.items():
    m["start"] = runs.start[m.run].values
    m["group"] = runs.group[m.run].values
    m["trials"] = runs.trials[m.run].values
    m["channel"] += 1
    print(f"\nDeposited {k} traces")
    print((m if k != "no FUS" else m[["row", "r", "r_next", "group"]]).round(3).to_string(index=False))

# Every deposited trace against every run again: unfiltered average, weighted sums of channels, weighted sums of trials.
order = [(k, i) for k, x in dep.items() for i in range(len(x))]
explained = v.explain_all(files, runs, np.vstack(list(dep.values())))
rec, KEPT = [], {k: {} for k in dep}
for n, (k, i) in enumerate(order):
    r = np.array([e[n]["trials"] for e in explained])
    b = int(r.argmax())
[... 310 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 770,1090p nb.txt | head -c 29900
```

```
> The z-scored valley-to-peak LFP amplitude is larger for tactile stimulation than for ultrasound on the VPL (15.33 against 10.37).

##### [23] code
def amplitude_table(sets, windows=(.05, .5), n_channels=(1,)):
    out = []
    for sname, pairs in sets.items():
        for zname in ("run average", "single trials") if sname != "C" else ("run average",):
            for n in n_channels:
                for wt in windows:
                    for ordered in (True, False):
                        q = {}
                        for g in ("tactile", "FUS"):
                            w = wt if g == "tactile" else .5
                            vals = [v.valley_peak(v.zscore(x), w, ordered)[0] for x in tr["C"][g]] if sname == "C" else []
                            for r, ch in pairs[g] if sname != "C" else ():
                                z = v.zscore(R[r]["mean"]) if zname == "run average" else R[r]["ztrial"]
                                cs = [ch] if sname == "B" else v.strongest(R[r], w, ordered, n)
                                vals.append(v.valley_peak(z[:, cs], w, ordered).mean(0))
                            q[g] = np.array(vals)
                        out.append(dict(runs=sname, z=zname, channels=n, tactile_window_ms=int(wt * 1000), peak="after valley" if ordered else "any order",
[... 301 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1089,1430p nb.txt | head -c 29900
```

```
##### [36] code
LOW = ["broadband", "delta", "theta", "alpha"]
READ = {"percent change (c)": v.percent, "share of all steps (b)": v.share_all, "share of step (a)": v.share_step}
print("Steps in 0 to 500 ms where FUS exceeds no FUS at p < 0.05 (Mann-Whitney; Welch in brackets), of 11")
for s in ("C", "B", "A", "D"):
    for name, fn in READ.items():
        P = pw["evoked", s]
        c = {b: (len(v.steps_that_differ(fn(P["FUS"], b), fn(P["no FUS"], b))[0]),
                 len(v.steps_that_differ(fn(P["FUS"], b), fn(P["no FUS"], b), test=lambda x, y: stats.ttest_ind(x, y, equal_var=False).pvalue)[0])) for b in v.BANDS}
        print(f"  set {s}, {name:23s}", {b: f"{a} ({t})" for b, (a, t) in c.items()})
P4 = {k: v.evoked_power(tr["C"][k], 250) for k in ("FUS", "no FUS")}
print("  set C, percent change, 4-Hz grid ", {b: len(v.steps_that_differ(v.percent(P4["FUS"], b, 4), v.percent(P4["no FUS"], b, 4))[0]) for b in v.BANDS})
print("  the paper's deposited values     ", {b: len(v.steps_that_differ(dep3[b]["FUS"], dep3[b]["no FUS"])[0]) for b in dep3})
print("  set C, percent change, baseline steps that end before onset ", {b: len(v.steps_that_differ(v.percent(pw["evoked", "C"]["FUS"], b, base=v.CLEAN), v.percent(pw["evoked", "C"]["no FUS"], b, base=v.CLEAN))[0]) for b in v.BANDS})
print("\nSteps, set C, percent change:", {b: v.steps_that_differ(v.percent(pw["evoked", "C"]["FUS"], b), v.percent(pw["evoked", "C"]["no FUS"], b))[0] for b in LOW})
print("Mean change at 100 ms (times baseline), set C, FUS and no FUS:", {b: [round(float(v.percent(pw["evoked", "C"][g], b)[:, STEPS == .1].mean()), 2) for g in ("FUS", "no FUS")] for b in v.BANDS})
def spectral_peak(p):
    q = (p / p[:, :, v.SBASE].mean(2, keepdims=True) - 1).mean(0)[1:][:, STIM]
    a = np.unravel_index(q.argmax(), q.shape)
    return f"{a[0] + 1} Hz at {STEPS[STIM][a[1]] * 1000:.0f} ms ({q[a]:.1f} times)"
[... 322 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1427,1750p nb.txt | head -c 29900
```

```
##### [48] markdown
## fig3-tactile-fus-temporal-patterns

> The time course of LFP power differs between tactile stimulation, which gives brief increases just after onset and offset, and ultrasound, in all frequency bands.

##### [49] code
print("Steps with a difference between FUS and tactile runs at p < 0.05: in 0 to 500 ms (11 steps), and in 0 to 1000 ms (21 steps)")
LONG = (STEPS >= 0) & (STEPS <= 1)
for key in (("evoked", "C"), ("evoked", "B"), ("evoked", "A"), ("trial", "B"), ("trial", "A"), ("evoked", "D")):
    for name, fn in list(READ.items())[:2]:
        c = {b: tuple(sum(len(q) for q in v.steps_that_differ(fn(pw[key]["FUS"], b), fn(pw[key]["tactile"], b), w)) for w in (STIM, LONG)) for b in list(v.BANDS)[1:]}
        print(f"  {key[0]:6s} set {key[1]}, {name:23s}", c, "bands with one:", sum(a > 0 for a, _ in c.values()), "and", sum(a > 0 for _, a in c.values()))
c = {b: tuple(sum(len(q) for q in v.steps_that_differ(dep3[b]["FUS"], dep3[b]["tactile"], w)) for w in (STIM, LONG)) for b in list(v.BANDS)[1:]}
print("  the paper's deposited values          ", c)
chance(b"zheng-2026/fig3-tactile-fus-temporal-patterns", ("FUS", "tactile"), list(v.BANDS)[1:], False)
--- OUT
Steps with a difference between FUS and tactile runs at p < 0.05: in 0 to 500 ms (11 steps), and in 0 to 1000 ms (21 steps)

--- OUT
  evoked set C, percent change (c)      {'delta': (4, 8), 'theta': (4, 6), 'alpha': (1, 1), 'beta': (4, 6), 'gamma': (11, 21)} bands with one: 5 and 5
[... 304 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1751,2000p nb.txt | head -c 29900
```

```
a.axvspan(0, 500, color="0.93", zorder=0)
    a.set(title=f"{len(P20[k])} {k}-responsive units", xlabel="Time from onset (ms)", ylabel="Rate (spikes/s, mean and SEM)", xlim=(-500, 1000), ylim=(0, None))
    print(k, f"mean PSTH {m[25:].min():.2f} to {m[25:].max():.2f} spikes/s; first bin (0 to 20 ms) {m[50]:.1f}, first bin after offset {m[75]:.1f}")
fig.tight_layout()
plt.show()
--- OUT
FUS mean PSTH 0.15 to 30.25 spikes/s; first bin (0 to 20 ms) 19.7, first bin after offset 1.1
tactile mean PSTH 1.31 to 10.31 spikes/s; first bin (0 to 20 ms) 7.1, first bin after offset 1.8

--- OUT
<Figure size 1080x306 with 2 Axes>

##### [68] markdown
Lines are means and bands SEMs over units.

## fig5ab-sustained-vs-phasic-spiking

> Spiking rises throughout the 500 ms of ultrasound, while tactile stimulation of the same length evokes brief spiking at onset and offset.

##### [69] code
[... 230 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 2000,2190p nb.txt | head -c 29900
```

```
260 0.417      0.41         0.201     0.00973       0.466     0.617       0.301     0.317
280 0.583      0.41         0.451       0.702       0.604     0.133        0.59     0.607
300     0      0.41        0.0417    3.62e-05       0.368    0.0438     0.00641  0.000977
320   0.5      0.41         0.385       0.345       0.566     0.335       0.538     0.837
340 0.583      0.41         0.399       0.409       0.576     0.268       0.526     0.915
360   0.5      0.41         0.253      0.0356       0.495     0.945       0.404     0.682
380 0.167      0.41         0.174     0.00467       0.443     0.396       0.147    0.0449
400  0.25      0.41         0.188     0.00679       0.453     0.484       0.147    0.0449
420  0.25      0.41         0.188     0.00679       0.453     0.484        0.16    0.0488
440 0.667      0.41         0.465       0.792       0.613    0.0997       0.609     0.452
460   0.5      0.41         0.333       0.162       0.538     0.575       0.417     0.747
480     1      0.41         0.399       0.409       0.584     0.217       0.545     0.701
Null: each unit's bins shuffled over baseline and stimulation, 100 times under each of five seeds (the claim's, +1000 to +4000)

--- OUT
   unpaired: raised bins in the null, mean 0.00, more than one in 0.0%; as many as observed (0) in 100.0% (by seed [1.0, 1.0, 1.0, 1.0, 1.0]); lowered bins in the null, mean 9.10
   paired  : raised bins in the null, mean 0.09, more than one in 0.8%; as many as observed (2) in 0.8% (by seed [0.0, 0.0, 0.02, 0.01, 0.01]); lowered bins in the null, mean 2.87
   pooled  : raised bins in the null, mean 0.50, more than one in 8.2%; as many as observed (3) in 2.6% (by seed [0.03, 0.02, 0.05, 0.01, 0.02]); lowered bins in the null, mean 0.17

baseline 500 ms (25 bins): bins (raised, lowered) of 25 at p < 0.05: {'unpaired': (0, 9), 'paired': (1, 5), 'pooled': (3, 1)}
[... 170 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 370,435p nb.txt | cut -c1-1500
```

```
In one of the two sessions only: {('sub-01', 'ses-ieeg01'): 1, ('sub-01', 'ses-ieeg02'): 7}


##### [8] markdown
No spikes and no control without FUS.

##### [9] code
with v.open_nwb(files, info.file[0]) as f:
    print(info.file[0], "\n top-level groups:", list(f), "\n acquisition:", list(f["acquisition"]), "\n units table present:", "units" in f)
print("files whose only data object is the 1-kHz LFP:", int((info.objects == "acquisition/lfp/data").sum()), "of", len(info))
print("files in ses-ieeg01, which the README calls 'Spikes dataset':", int((info.ses == "ses-ieeg01").sum()))
print("event types in the whole dataset:", sorted(info.kind.unique()), "(no control without ultrasound)")
--- OUT
sub-01/ses-ieeg01/ieeg/sub-01_ses-ieeg01_task-FUS_acq-VPL_run-005_ieeg.nwb 
 top-level groups: ['acquisition', 'analysis', 'file_create_date', 'general', 'identifier', 'processing', 'session_description', 'session_start_time', 'specifications', 'stimulus', 'timestamps_reference_time'] 
 acquisition: ['lfp'] 
 units table present: False
files whose only data object is the 1-kHz LFP: 65 of 65
files in ses-ieeg01, which the README calls 'Spikes dataset': 24
event types in the whole dataset: ['FUS_pulse', 'Tactile'] (no control without ultrasound)
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 28000 zheng-2026.yaml
```

```
# Claims for Zheng et al. (2026), "Transcranial focused ultrasound modulates spiking, LFP, and
# BOLD activity in the primate thalamus", Nature Communications, on OPENNEURO:ds008610.
#
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub
# Actions"), 2026-12-26, protocol as stated in docs/protocol.md.
#
# Text read: the version of record as served by Europe PMC (PMC13500481, open access JATS,
# flattened), with its Results, figure legends, Discussion and Methods, and the Supplementary
# Information PDF (Figures S1 to S7, Tables S1 to S5), whose pages were also viewed. The images
# of the main figures were not available to the reader: anything shown only as a mark in a main
# figure (which 50-ms columns carry asterisks in Figure 3, the unmarked comparisons of Figure
# 6c and 6e to 6i) is named as unseen where it matters.
#
# Code: the paper links none and has no code availability statement. It says "custom-written
# codes in Matlab" with FieldTrip, Offline Sorter, NeuroExplorer and GraphPad Prism 10. The
# figshare record it cites (doi:10.6084/m9.figshare.32329938) lists source-data spreadsheets for
# Figures 1 to 6, S4 and S6 and no code. The spreadsheets were not opened.
#
# What the reader knew of the dataset: its title and the description (README) shown on its
# archive page, and, from the registry's target list, its counts of files by type. No data,
[... 436 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28001 zheng-2026.yaml
```

```
ases
  statistics:
  - about: FUS against tactile, 50-ms columns marked with one asterisk
    test: two-tailed Mann-Whitney test (legend); two-tailed two-sample t-test (Results)
    p: 0.05
    p_relation: "<"
    n: 41 FUS and 6 tactile runs
  - about: FUS against tactile, 50-ms columns marked with two asterisks
    test: two-tailed Mann-Whitney test (legend); two-tailed two-sample t-test (Results)
    p: 0.01
    p_relation: "<"
    n: 41 FUS and 6 tactile runs
  depends_on:
  - fig2c-tactile-lfp-onset-offset
  - fig3-low-frequency-power-increase
  criterion: Power method, test and readings of fig3-low-frequency-power-increase, FUS against
    tactile runs. Reproduced when every one of delta, theta, alpha, beta and gamma has at least one
    50-ms step after onset with a difference at p < 0.05; partially reproduced for three or four
    bands. The span of steps tested is not stated in the text; the readings are (a) 0 to 500 ms
    and (b) 0 to 1000 ms, which takes in the offset response and the post window of Figure S4. The
[... 398 more lines not kept]
```

**Agent calls Bash**

```bash
cat vpl_fus.py; python3 -I - <<'E'
import json,re,base64,os
nb=json.load(open('reproduce_zheng_2026.ipynb'))
for i,c in enumerate(nb['cells']):
    m=c.get('metadata',{})
    if m or c.get('id'): print(i,c.get('id'),{k:v for k,v in m.items() if k!='execution'})
    for x in c.get('outputs',[]):
        d=x.get('data',{}).get('image/png')
        if d: open(f"fig_{i}.png",'wb').write(base64.b64decode(''.join(d)))
E
```

```
"""Loading and measures for OPENNEURO:ds008610 (snapshot 1.0.0) and the paper's source data
(FIGSHARE:32329938, version 1). Zheng et al. (2026), doi:10.1038/s41467-026-75826-8.

Where the parameters come from.
- Notch at 60 and 120 Hz, band-pass 1 to 150 Hz, trials averaged within a run, one value per run,
  Hann window of 0.25 s, bands, baseline of 500 ms: the criteria of fig2e-tactile-lfp-larger and
  fig3-low-frequency-power-increase, which cite the paper's Methods (Analysis, paragraph 1).
- Trial window -1 to 3 s: the Methods say -1 to 1.5 s. The deposited traces hold 4000 samples and the
  deposited spectra 81 steps of 50 ms, which fit -1 to 3 s. The extra time only adds steps after
  1.5 s, which no claim uses, except as the "all steps" total of one normalisation.
- Two-pass Butterworth filters of order 4 (notch 1 Hz to each side): FieldTrip's default type, a
  standard choice for a detail the paper leaves open.
- 1 Hz frequency grid: reading (b) of the criterion; the deposited spectra have 80 rows (1 to 80 Hz).
- Valley and peak are searched in the 500 ms of stimulation, the peak after the valley (criterion of
  fig2e-tactile-lfp-larger, detail 3). Assumption, for the tactile latencies only: 0 to 50 ms. The
  Results put the tactile peak at about 24 ms, right after the valley, and Figure 2 shows that part in
  an expanded view. Both windows are shown.
- `explain_rows`: which trials the paper averaged is not stated. It is read from the paper's deposited
  traces by least squares; a trial is kept when its weight is above half the largest.
- Assumption: power is that of the run-averaged trace (`evoked_power`), as the Methods average the
[... 503 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml,collections
c=yaml.safe_load(open('zheng-2026.yaml'));a=yaml.safe_load(open('zheng-2026-01.yaml'))
ci=[x['id'] for x in c['claims']];ai=[x['claim'] for x in a['outcomes']];vi=[x['claim'] for x in a['verifications'][0]['results']]
print(len(ci),len(ai),len(vi),set(ci)^set(ai),set(ci)^set(vi))
print(collections.Counter(x['outcome'] for x in a['outcomes']), sum(bool(x.get('assumed')) for x in a['outcomes']))
print([x['claim'] for x in a['outcomes'] if x.get('assumed')])
for i,f in enumerate(a['findings'],1): print(i,f['kind'],f['about'],f.get('severity'),f.get('output'),f.get('versions'),f.get('fixed_in'),f['statement'][:60])
E
grep -n -i -E "exclud|reject|discard|artifact|artefact|removed|20[- ]ms|smooth" paper/*.txt | cut -c1-900
```

Result: not kept, because it reads the paper's text.

**Agent**

The text checks are done. Last step is looking at the two figures that conclusions lean on.

**Agent calls Read**

```json
{
 "file_path": "fig_28.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "fig_88.png"
}
```

Result: no output.

**Agent**

**Report: verifier, round 2, Zheng et al. 2026 on OPENNEURO:ds008610 1.0.0**

I read the notebook outputs and figures, `vpl_fus.py`, the claims file, the attempt record, the README and the paper text. I did not download data or re-run the notebook. Cell numbers count from 0.

The claims file and the record both hold 31 claims, with the same ids. The outcomes are 10 reproduced, 8 partially reproduced, 3 not reproduced and 10 blocked. The Summary and README tables agree with the record.

## 1. Outcomes and assumptions

"Stated" means that the assumption is written in the record and I find it reasonable.

| Claim | Outcome in record | Agree | Assumptions and comments |
|---|---|---|---|
| source-data-trace-link | partially | yes | None flagged. 22 of 41 FUS rows match by the criterion, and 26 once left-out trials are allowed (cell 14). |
| fig2c-tactile-lfp-onset-offset | reproduced | yes | Stated. Holds in sets A to D (cell 30). |
| fig2d-fus-lfp-deflection | reproduced | yes | Stated. Holds in sets A to D and in each subject (cell 33). |
| fig2e-tactile-lfp-larger | not | yes | Stated. Rests on the run set: set A with 0–500 ms would be reproduced (p = 0.036, cell 23). |
| fig2f-tactile-lfp-faster | partially | yes, with a reservation | Stated, but the outcome does not follow from the criterion (see 3a). |
| fig3-low-frequency-power-increase | reproduced | yes | Stated (cell 36). |
| fig3i-beta-gamma-limited | not | yes | Stated. The share of all steps in A, B and D, and percent change in D, would give partial (cell 40). |
| fig3-early-phase-stronger | reproduced | yes | None needed (cell 43). |
| figs4-window-comparison | partially | yes | Stated. Half-open windows also give partial (cell 46). |
| fig3-tactile-fus-temporal-patterns | reproduced | yes | Stated. Holds for evoked power only (cell 49). |
| fig6b-insula-fus-lfp-power | reproduced | yes | Stated. Holds for evoked power and the share of all steps only (cell 52). |
| fig6c-time-to-valley-differs | not | yes | None needed (cell 55). |
| fig6-remote-similar-to-direct | partially (was reproduced) | yes, weakly | The run set is stated. The order of valley and peak is a second assumption, and is not declared (see 3b). |
| discussion-response-latency | partially | yes | Not flagged, correctly, as all sets agree. One deviation still begins "Assumed." (cell 81). |
| fig4-channels-increase-rate | reproduced | yes | Stated (cell 65). |
| fig5ab-sustained-vs-phasic-spiking | reproduced | yes | Stated (cell 69). |
| fig5d-baseline-rate-lower | reproduced | yes | At the edge of the interval, and said so (cell 72). |
| fig5e-maximum-rate-higher | partially | yes | None (cell 75). |
| figs6-no-lasting-effect | reproduced | yes | None (cell 78). |
| fig6j-insula-fus-spiking | partially (was reproduced) | yes | Stated, but the mix of tests decides the outcome (see 3c). |
| fig1d-vpl-stronger-faster-than-insula | partially | yes | None needed (cell 87). |
| The 10 blocked claims | blocked: data_missing | yes | No spikes, images, CT or run values are available. |

**Claims file.** I found no misreading that changes a test. Its header still says "The spreadsheets were not opened", yet the link criterion and the `data: elsewhere` fields rely on them. I noted this in round 1. The record does not mention it.

## 2. Sentences the numbers do not support

**Affects how a conclusion is read**

1. **Record, fig6c:** "All readings have the same direction, so the smaller number of thalamus runs may be the reason."
   - The same measure on all 41 deposited thalamus traces still gives p = 0.0665 and superiority 0.784 (cell 55). Set C gives 0.0625 and 0.798.
   - So the number of runs does not explain the failure. What differs is the latency measured from the trace against the deposited value (p = 0.0297).
   - Cell 56 also leaves out the 0.0665.

2. **Summary (cell 90):** "The other 26 do, 22 of them as averages of all trials at r above 0.9 and four only when some trials are left out". Finding 3 repeats this: "22 as averages of all trials, 4 with some trials left out".
   - Cell 14 shows trials left out in 17 of the 26 FUS rows, so in 13 of the 22.
   - Those 22 correlate above 0.9 with the all-trial average; they are not all averages of all trials. As written, this conflicts with finding 21 (23 of 35 rows).

**Not shown in the outputs**

3. **Finding 8:** "21 files have 96 channels, of which 33 to 96 hold only zeros, and channels.tsv marks them good". The Summary says "64 empty channels in 21 files are marked good". Cell 11 checks one file, and only its first 20 s. Check all 21 or limit the wording.
4. **Record, fig3-low-frequency-power-increase:** "The 4 Hz grid gives the same outcome." Cell 36 prints only step counts for that grid. The outcome also needs the spectral peak below 10 Hz, which is not printed.
5. **Record, fig3-tactile-fus-temporal-patterns:** "The gamma difference at every step comes partly from the baseline". Plausible, but cell 49 prints no FUS–tactile comparison with the shortened baseline.
6. **Cell 64:** "up to 69 of 102 units, from different channels and trials". No output gives the channels of the Figure 5 units.

**Incomplete**

7. **Finding 1:** "Nothing in the files says so". The identical start times in the NWB files reveal it, and cell 7 finds the pairs that way. "No file states it" would be accurate.
8. **Cells 28 and 29:** The amplitude panel shows set A with the 0–50 ms window (tactile 8.2 to 20.5). The adopted reading is set C with 0–500 ms. Neither the figure nor the text says so.
9. **Cell 70:** It explains the 20 lowered tactile bins as a bias of the unpaired test. The paired test also lowers 15 of the 20 (cell 69), which is not mentioned. The claim is unaffected.

I found no other unsupported sentence in the "Result" conclusions, Summary, README or notes.

**My round-1 reasons.** The record states them faithfully, though condensed. Three remarks:
- **figs4:** My statement that alpha early fails (p = 0.12) was wrong. The failing comparison is theta late (p = 0.118), and alpha early is p = 0.027 (cell 46). The author's correction is right.
- **fig6-remote:** `agrees: true` refers to the earlier outcome, "reproduced". The response says that it changed.
- **Omitted:** My two remarks on the claims file are missing: the unopened spreadsheets, and Figure 1b called group-level in the Results but one subject in the legend.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1 direction in `bin_tests` | Resolved. Direction now comes from ranks, with paired, pooled and shuffled checks (cells 69, 84). |
| B2 tactile window | Resolved for fig2e. For fig2f both windows are shown, but see (a). |
| B3 run-set rule | Resolved for fig2e. One rule is stated in cell 0, which also says set C was added after round 1. For fig2f see (a). |
| B4 normalisation | Resolved (table in cell 18). |
| B5 evoked power | Resolved. Stated in the conclusions. |
| B6 window edges | Resolved. No outcome changes (cells 46, 52). |
| B7 units with 5 trials, shared timing | Resolved (cells 70, 76, finding 15). |
| B8 chance levels | Resolved (cells 36, 49). |
| B9 confounds | Resolved for fig2e and fig6c. Open for fig6-remote, see (b). |
| B10 channel selection | Resolved by disclosure (cell 34). |
| B11 order of tactile rows | Resolved (cells 14, 15). |
| B12 Figure 4 | Resolved as far as the data allow. The pressure cannot be known. |
| B13 claims file | Open. Does not affect a conclusion. |
| Double-gamma fit | Resolved. The first fit was a poor solution (cells 87, 88). |
| Unmatched rows | Resolved. Five more rows are identified and 15 remain unmatched (cell 14). |
| Duplicate files | Resolved by whole-array hashes (cell 7). |

**What remains and bears on a conclusion**

- **(a) fig2f.**
  - Under the criterion, the declared reading (set C, 0–50 ms) gives "reproduced": all four means are in tolerance and both p = 0.0005 (cell 26).
  - The 0–500 ms window fails the test on time to peak (p = 0.957). Because the criterion's "partially" needs both tests to hold, that window gives "not reproduced".
  - "Partially" is therefore a judgement between two readings, and it departs from the rule that set C is adopted. I find it fair, because the short window nearly forces the peak result.
  - The record should say that it departs from the criterion, and that 0–500 ms alone would be "not reproduced".

- **(b) fig6-remote.**
  - The outcome rests on the difference in time to peak (p = 0.024), which vanishes when the peak may come before the valley (p = 0.58, cell 58). The note says this, but the deviations do not list the reading as an assumption.
  - All insula runs come from sub-02 on one day. FUS time to peak in set A averages 289 ms in sub-02 and 426 ms in sub-01 (cell 26).
  - The difference is therefore confounded with subject and day, as in fig6c. Neither the conclusion nor the note says so. A comparison with the sub-02 or same-day runs should be printed.

- **(c) fig6j.**
  - The unpaired test for both parts gives "not reproduced", and the record says this.
  - The paired test for both parts gives two raised bins with the 250 ms baseline, which would be "reproduced" (cell 84). With the 500 ms baseline it gives one bin, so "partially".
  - The record should add the paired reading. "Partially" remains the best summary.

- **(d) Set C was adopted after the results of sets A and B were known.** This is disclosed. Compared with set B, it changes the outcome of fig6-remote only.

## 4. Findings rated `critical`

One finding is rated `critical`.

**Finding 1 (duplicate sessions).**
- **Shown by the outputs:** Yes, in cell 7, which carries the named tag `finding-duplicate-sessions`.
  - It lists 23 recordings present in both ses-ieeg01 and ses-ieeg02. All 23 have the same start time and an identical MD5 of the whole array.
  - Seven have different run numbers.
  - Cell 3 confirms 31 distinct FUS recordings on the VPL (17 and 14).
- **Rating:** `critical` is right. It is the case of one recording deposited as two, and pooling the sessions silently counts 23 runs twice. Reword "Nothing in the files says so", as in section 2, item 7.
- **Versions:** It gives no `versions` or `fixed_in`. 1.0.0 is the only snapshot, so there is nothing to compare.

I would not raise any other finding to `critical`. The artefact run (finding 4, cell 21) is evident from the values, and `major` is fair because it moves the spectral peak of set A.

## End of run

22 turns, 3 minutes, $1.94 at API prices, result: success.
