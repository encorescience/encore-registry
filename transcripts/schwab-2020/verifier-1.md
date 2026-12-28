# schwab-2020 · verifier-1 · run 51846846273

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -not -path './.claude/*' | head -100 | xargs ls -la; cat *.yaml *.yml 2>/dev/null | head -400
```

```
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 25 20:56 ./.bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 25 20:56 ./.bashrc
-rw-r--r-- 1 runner runner       0 Dec 25 21:30 ./.env
-rw-r--r-- 1 runner runner       0 Dec 25 21:30 ./.env.development
-rw-r--r-- 1 runner runner       0 Dec 25 21:30 ./.env.development.local
-rw-r--r-- 1 runner runner       0 Dec 25 21:30 ./.env.local
-rw-r--r-- 1 runner runner       0 Dec 25 21:30 ./.env.production
-rw-r--r-- 1 runner runner       0 Dec 25 21:30 ./.env.production.local
-rw-r--r-- 1 runner runner       0 Dec 25 21:30 ./.env.test
-rw-r--r-- 1 runner runner       0 Dec 25 21:30 ./.env.test.local
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 25 20:56 ./.gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 25 20:56 ./.github
-rw-r--r-- 1 runner runner       0 Dec 25 21:30 ./.gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 25 20:56 ./.idea
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 25 20:56 ./.mcp.json
-rw-r--r-- 1 runner runner       0 Dec 25 21:30 ./.npmrc
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 25 20:56 ./.profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 25 20:56 ./.ripgreprc
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 25 20:56 ./.vscode
-rw-r--r-- 1 runner runner       0 Dec 25 21:30 ./.yarnrc
[... 415 more lines not kept]
```

**Agent calls Bash**

```bash
ls docs 2>&1; sed -n 385,800p schwab-2020.yaml
```

**Agent calls Bash**

```bash
sed -n 800,1300p schwab-2020.yaml
```

**Agent calls Bash**

```bash
sed -n 1,620p schwab.py
```

```
ls: cannot access 'docs': No such file or directory
  - "000947"
  - dryad-0cfxpnvxm
  statistics:
  - test: chi-squared
    p: 0.02
  expected:
  - quantity: GPi movement-responsive units
    value: 99
    tolerance: 9.9
    unit: percent
  - quantity: VLa movement-responsive units
    value: 94
    tolerance: 9.4
    unit: percent
  criterion: A unit is responsive when an increase or a decrease is detected (header, DETECTION) for at least one
    direction. Reproduced when both fractions are within tolerance and a chi-squared test finds fewer VLa than
    GPi units responsive (p < 0.05); partially reproduced when only the fractions hold. VLa is read as (a) 94%,
    the Results, or (b) 88.1% (163 of 185, tolerance 8.81), Table 1; either counts. Fig2_3_S8_S9.m finds units
    without a response by row number, and row numbers restart for each animal, so its count can take two units
[... 397 more lines not kept]
```

```
<persisted-output>
Output too large (29.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/4ff7361c-6522-450b-99bd-0550e80b26d7/tool-results/bbfzuv905.txt

Preview (first 2KB):
  - quantity: Median lead of VLa, all changes
    value: 28
    tolerance: 2.8
    unit: ms
  - quantity: Median lead of VLa increases over GPi decreases
    value: 28.5
    tolerance: 2.85
    unit: ms
  - quantity: Median lead of VLa decreases over GPi increases
    value: 29.5
    tolerance: 2.95
    unit: ms
  criterion: Directional units only. The preferred direction is the one whose rate in the 300 ms window differs more from
    baseline (Methods, Spike sorting and detection, paragraph 8). One latency per unit in that direction; for a
    biphasic response, the onset of the change with the sign of the rate difference in the window (FigS6_S8.m, whose
    baseline is the rate from the start of the raster to the window). For the second and third comparisons that script
[... 14 more lines not kept]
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
[... 600 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 620,1300p schwab.py
```

```
for i, a in enumerate(R):
        for j, b in enumerate(R):
            if kind == 'GPi-VLa':
                ok = a['area'] == 'GPi' and b['area'] == 'VLa'
            else:
                ok = i < j and a['area'] == b['area'] == 'GPi' and a['ch'] != b['ch']
            if ok and shared(a, b):
                P.append((i, j))
    return P


def series(R, S, i, j, period, dirs=(0, 1)):
    """Spike samples (1 ms) of the two units over the files they share, laid end to end with zeros between files or
    trials, the length, and the time covered (ms)."""
    a, b = R[i], R[j]
    g, v, pos, T = [], [], 40, 0
    for f, x, y in shared(a, b):
        if period == 'whole':
            D = int(np.ceil(S[f]['duration'] * 1000 / 20)) * 20
            seg = [(0., D)]
[... 559 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 800,1060p schwab-2020.yaml
```

```
- quantity: Median lead of VLa, all changes
    value: 28
    tolerance: 2.8
    unit: ms
  - quantity: Median lead of VLa increases over GPi decreases
    value: 28.5
    tolerance: 2.85
    unit: ms
  - quantity: Median lead of VLa decreases over GPi increases
    value: 29.5
    tolerance: 2.95
    unit: ms
  criterion: Directional units only. The preferred direction is the one whose rate in the 300 ms window differs more from
    baseline (Methods, Spike sorting and detection, paragraph 8). One latency per unit in that direction; for a
    biphasic response, the onset of the change with the sign of the rate difference in the window (FigS6_S8.m, whose
    baseline is the rate from the start of the raster to the window). For the second and third comparisons that script
    calls a unit increasing or decreasing by the sign of this rate difference, also when its one detected change has the
    other sign; this is followed, and grouping by the sign of the detected change is a variant. Leads are differences of medians. Reproduced
    when the three leads are within tolerance and the first and third tests, not the second, give p < 0.05; partially
    reproduced when VLa leads in all three medians and the first test gives p < 0.05.
[... 241 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1060,1300p schwab-2020.yaml
```

```
leaves in any. The mean and the bounds are compared at the same sample. The script reverses the
    bounds to plot them, and its reversal of the mean (fliplr) has no effect if the mean is a column, so the figure may
    pair them the wrong way round; that pairing is a variant for D.
- id: ccf-sign-balance
  statement: Among the significant GPi-VLa cross-correlations over whole recordings, positive and negative peaks are about
    equally common (8 and 7), against the inhibition that gating predicts.
  source: Results, Correlated activity in GPi-VLa cell pairs is rare and unbiased, paragraph 2; S10A-C Fig
  quote: roughly equal numbers of the CCF peaks detected as significant were positive and negative (8 versus 7, respectively; p
    = 0.79, chi-squared test
  datasets:
  - "000947"
  - dryad-0cfxpnvxm
  depends_on:
  - table2-ccf-fraction
  statistics:
  - test: chi-squared
    p: 0.79
    n: 15 pairs
  criterion: A claim of absence, judged on the paper's test, a chi-squared test of the numbers of positive and negative
    significant peaks against equal numbers, which gives the printed p on 8 and 7. Whole recordings, sign of the largest
[... 221 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/show.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
for i,c in enumerate(nb['cells']):
    print(f'\n##### [{i}] {c["cell_type"]}'); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        d=o.get('data',{})
        t=''.join(o.get('text',[])) or ''.join(d.get('text/plain','')) or str(o.get('evalue',''))
        print('--- out', [k for k in d]); print(t[:9000])
E
python3 $TMPDIR/show.py units_and_responses.ipynb > $TMPDIR/u.txt; python3 $TMPDIR/show.py pairs.ipynb > $TMPDIR/p.txt; wc $TMPDIR/*.txt; head -c 28000 $TMPDIR/u.txt
```

```
911  13159  80272 /tmp/claude-1001/p.txt
  1516  18747 114528 /tmp/claude-1001/u.txt
  2427  31906 194800 total

##### [0] markdown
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
[... 379 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 57000 $TMPDIR/u.txt | tail -c +28000
```

```
ms to that direction's median cue:", np.unique(np.round(L["fit_n"] - cue)), "| median samples fitted", np.median(L["fit_n"]))
# and its ISI functions fall towards both ends of the window, as when only intervals inside it are used
for name, y in (("deposit", L["isi"][ix]), ("000947, whole spike train", A["R"]["isi"]), ("000947, intervals inside the window", A["R as deposit"]["isi"])):
    k = L["area"][ix] == "VLa"
    e = [np.nanmedian(y[k][:, :, c] / np.nanmean(y[k][:, :, 500:1000], 2)) for c in (0, 250, 1000, 2250, 2500)]
    print(f"Median VLa ISI function at -1500, -1250, -500, +750, +1000 ms over its mean from -1000 to -500 ms, {name}: {np.round(e, 2)}")
--- out []
Samples in each stored fit (from its R2 and F) minus samples from -1500 ms to that direction's median cue: [-0.] | median samples fitted 1257.0
Median VLa ISI function at -1500, -1250, -500, +750, +1000 ms over its mean from -1000 to -500 ms, deposit: [0.82 0.86 1.02 0.78 0.8 ]
Median VLa ISI function at -1500, -1250, -500, +750, +1000 ms over its mean from -1000 to -500 ms, 000947, whole spike train: [1.01 1.01 0.98 0.88 0.92]
Median VLa ISI function at -1500, -1250, -500, +750, +1000 ms over its mean from -1000 to -500 ms, 000947, intervals inside the window: [0.35 0.82 1.02 0.68 0.35]


##### [20] markdown
## Database and activity at rest

##### [21] markdown
### Units per area

Claim `table1-unit-counts`. "209 single units met the criteria to be included as GPi neurons (105 in NHP G, 104 in NHP I) and 185 as VLa neurons (66 and 119)."
[... 347 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 86000 $TMPDIR/u.txt | tail -c +57000
```

```
o = A[name] if name in A else animals[name[-1]][name[0]]
    F = sw.forms(o)
    txt, tot = [], np.zeros(2)
    for a in sw.AREAS:
        f = F[o["area"] == a]
        n = np.array([(f == k).sum() for k in (1, 2, 3, 4)])
        up, dn = n[0] + n[2] + n[3], n[1] + n[2] + n[3]
        tot += up, dn
        txt.append(f"{a} forms {np.round(100 * n / n.sum(), 1)}% (increase only first: {n.argmax() == 0}), increases {100 * up / (up + dn):.1f}% of {up + dn} (p = {sw.chi2_equal(up, dn)[1]:.2g})")
    print(f"{name:13s} " + "; ".join(txt) + f"; pooled {tot.astype(int)} p = {sw.chi2_equal(*tot)[1]:.2g}")
--- out []
R             GPi forms [47.9 17.3 20.1 14.8]% (increase only first: True), increases 61.3% of 538 (p = 1.4e-07); VLa forms [53.4 27.3 14.4  4.9]% (increase only first: True), increases 61.0% of 415 (p = 7.9e-06); pooled [583 370] p = 5.2e-12
D             GPi forms [48.7 18.  17.  16.2]% (increase only first: True), increases 61.5% of 517 (p = 1.7e-07); VLa forms [65.3 23.6  5.5  5.5]% (increase only first: True), increases 68.8% of 362 (p = 8.8e-13); pooled [567 312] p = 7.9e-18
R cue both    GPi forms [48.1 17.3 19.8 14.8]% (increase only first: True), increases 61.5% of 537 (p = 1.1e-07); VLa forms [53.7 27.6 14.4  4.3]% (increase only first: True), increases 61.0% of 413 (p = 7.5e-06); pooled [582 368] p = 3.8e-12
R valid b     GPi forms [47.2 17.3 20.4 15.1]% (increase only first: True), increases 61.0% of 539 (p = 3e-07); VLa forms [53.6 27.2 14.3  4.9]% (increase only first: True), increases 61.1% of 416 (p = 6.5e-06); pooled [583 372] p = 8.6e-12
R fit all     GPi forms [49.2 20.1 17.2 13.5]% (increase only first: True), increases 61.1% of 494 (p = 7.5e-07); VLa forms [57.9 26.1 13.9  2.1]% (increase only first: True), increases 63.7% of 391 (p = 6.3e-08); pooled [551 334] p = 3e-13
R as deposit  GPi forms [53.2 19.3 15.  12.6]% (increase only first: True), increases 63.3% of 477 (p = 6.1e-09); VLa forms [73.5 20.4  5.1  1. ]% (increase only first: True
[... 362 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +86000 $TMPDIR/u.txt
```

```
-28.0 ms, p = 0.117; GPi decreases left minus right 26.0 ms, p = 0.097; VLa increases left minus right 12.0 ms, p = 0.928; VLa decreases left minus right 1.0 ms, p = 0.913

--- out []
D             GPi increases left minus right -19.0 ms, p = 0.684; GPi decreases left minus right 39.5 ms, p = 0.071; VLa increases left minus right 6.5 ms, p = 0.816; VLa decreases left minus right -0.5 ms, p = 0.696
R cue both    GPi increases left minus right -28.0 ms, p = 0.104; GPi decreases left minus right 25.0 ms, p = 0.082; VLa increases left minus right 8.5 ms, p = 0.944; VLa decreases left minus right 0.5 ms, p = 0.867
R valid b     GPi increases left minus right -20.5 ms, p = 0.210; GPi decreases left minus right 32.0 ms, p = 0.058; VLa increases left minus right 14.0 ms, p = 0.889; VLa decreases left minus right 4.0 ms, p = 0.905
R fit all     GPi increases left minus right -37.0 ms, p = 0.332; GPi decreases left minus right 25.0 ms, p = 0.118; VLa increases left minus right 8.5 ms, p = 0.873; VLa decreases left minus right -31.0 ms, p = 0.813
R as deposit  GPi increases left minus right -37.0 ms, p = 0.332; GPi decreases left minus right 36.5 ms, p = 0.048; VLa increases left minus right 8.5 ms, p = 0.873; VLa decreases left minus right -31.5 ms, p = 0.863
000947 units  GPi increases left minus right -11.0 ms, p = 0.270; GPi decreases left minus right 22.0 ms, p = 0.297; VLa increases left minus right 14.5 ms, p = 0.897; VLa decreases left minus right 42.5 ms, p = 0.761
R, G          GPi increases left minus right -2.5 ms, p = 0.419; GPi decreases left minus right 41.5 ms, p = 0.244; VLa increases left minus right -2.0 ms, p = 0.611; VLa decreases left minus right 67.0 ms, p = 0.408
R, I          GPi increases left minus right -47.0 ms, p = 0.200; GPi decreases left minus right 52.0 ms, p = 0.157; VLa increases left minus right 27.0 ms, p = 0.716; VLa decreases left minus right -44.5 ms, p = 0.501


##### [74] markdown
### Preferred direction of directional units

Claim `f
[... 358 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1300,1500p schwab-2020.yaml
```

```
trials shuffled within a recording, the GPi events of one trial's rest period set against the VLa train of another, as
    for the noise correlations, and (b) spikes jittered within 20 ms, as for the CCFs. (b) leaves rate changes slower than
    20 ms in the surrogates (Methods, Spike and rate correlations, paragraph 2), so its band would follow a slow decrease,
    and (a) is the better supported. How trials of unequal length are aligned in (a) is open too. Also open, the logarithm in S = -log(P), read as (i) natural or (ii) base 10; the baseline rate of a unit
    (its mean rate over the periods searched is used); and the search for bursts, which follows reference 54. If the
    readings differ, the author chooses as the protocol says.
- id: fig5-pairs-mostly-decreases
  statement: Few GPi-VLa pairs show a significant change of VLa rate after GPi burst onsets (11.6% of 163), burst offsets (7.8% of
    167) or pause onsets (8.5% of 153), and more than two-thirds of those changes are decreases.
  source: Results, VLa activity decreases with bursts and pauses in GPi activity, paragraph 3; Table 2
  quote: Only small fractions of GPi-VLa pairs showed any significant change in VLa activity following GPi burst onsets, burst
    offsets, or pause onsets ... decreases in VLa firing rate were far more common than increases, composing more than
    two-thirds of the significant effects for all events
  datasets:
  - "000947"
  statistics:
  - about: decreases against increases, burst onsets
    test: chi-squared
    p: 0.04
    n: 19 pairs
[... 116 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 28000 $TMPDIR/p.txt
```

```
##### [0] markdown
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
| `fig4df-population-ccf` | tested |
| `ccf-sign-balance` | tested |
| `ccf-peak-tracks-noise` | tested |
| `ccf-sensitivity` | tested |
[... 306 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28000 $TMPDIR/p.txt | head -c 27500
```

```
whole: 15 of 427 = 3.5% (binomial p above 5% 0.94; 95th percentile of controls 6.8%); rest: 4 of 183 = 2.2% (binomial p above 5% 0.98; 95th percentile of controls 7.7%); movement: 9 of 172 = 5.2% (binomial p above 5% 0.49; 95th percentile of controls 7.6%)
D, samples 21 to 31                  whole: 20 of 427 = 4.7% (binomial p above 5% 0.65; 95th percentile of controls 6.8%); rest: 3 of 183 = 1.6% (binomial p above 5% 1.00; 95th percentile of controls 7.7%); movement: 3 of 172 = 1.7% (binomial p above 5% 0.99; 95th percentile of controls 8.1%)


##### [14] markdown
### Each direction alone

Claim `ccf-direction-specific`. "Computing cross-correlations separately for the two movement directions does not raise the fraction of significant pairs (4.1%, 14 of 342), and neither direction has more (6 and 8 of 171)."

##### [15] code
base = Q["R", 0]["movement"]
kept = [p for p, k in zip(C["movement"]["pairs"], KEEP["movement"]) if k]
def by_direction(k):
    out = []
    for d in (0, 1):
        c = sw.ccfs(R, S, kept, "movement", sw.seed("ccf-direction-specific", k) + d, dirs=(d,))
        out.append((sw.summary(c["ccf"], c["sur"]), c))
    return out
for k in SEEDS:
    x = by_direction(k)
[... 276 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +55500 $TMPDIR/p.txt
```

```
e whole-recording CCFs   rest: 54 of 682 = 7.9%, (b) by pair 50 of 341 = 14.7%; movement: 53 of 682 = 7.8%, (b) by pair 49 of 341 = 14.4%
R, seed + 1000                         rest: 58 of 742 = 7.8%, (b) by pair 54 of 371 = 14.6%; movement: 55 of 742 = 7.4%, (b) by pair 51 of 371 = 13.7%
R, seed + 2000                         rest: 58 of 742 = 7.8%, (b) by pair 54 of 371 = 14.6%; movement: 55 of 742 = 7.4%, (b) by pair 51 of 371 = 13.7%
R, seed + 3000                         rest: 58 of 742 = 7.8%, (b) by pair 54 of 371 = 14.6%; movement: 55 of 742 = 7.4%, (b) by pair 51 of 371 = 13.7%
R, seed + 4000                         rest: 58 of 742 = 7.8%, (b) by pair 54 of 371 = 14.6%; movement: 55 of 742 = 7.4%, (b) by pair 51 of 371 = 13.7%
R, scores beyond 3 either way          rest: 59 of 742 = 8.0%, (b) by pair 54 of 371 = 14.6%; movement: 54 of 742 = 7.3%, (b) by pair 50 of 371 = 13.5%
D                                      rest: 18 of 332 = 5.4%; movement: 27 of 372 = 7.3%


##### [31] markdown
### Signs of the noise correlations

Claim `noise-corr-sign-balance`. "Significant noise correlations are positive and negative about equally often (44% and 56% at rest, 41% and 59% during movement)."

##### [32] code
for k, v in N.items():
    t = []
    for p, x in v.items():
        s, f = (x["sur"] > x["hi"]).sum(0), (x["sur"] < x["lo"]).sum(0)
        t.append(f"{p}: {x['pos']} positive, {x['neg']} negative, p = {sw.chi2_equal(x['pos'], x['neg'])[1]:.2f}, permutation p {np.mean(f / np.maximum(s + f, 1) > x['neg'] / max(x['pos'] + x['neg'], 1)):.2f}")
[... 269 more lines not kept]
```

**Agent**

I've read both notebooks and the helper module. Next I'll check the open details against the paper and the archives.

**Agent calls Bash**

```bash
cd paper; grep -n -i -E "fewer than 10|fewer than 100|score ?>|Poisson|surprise|jitter|minimum reliably|detectable|10% of|linear trend|interspike interval|ISI function|high-pass|action potential|homing|home.?key|baseline period|exclude|omitted|simultaneous" 10.1371-journal.pbio.3000829.txt | cut -c1-2500 | head -60
```

```
7:212 plosbiol PLoS Biology PLoS Biol PLOS PMC7584254 7584254 7584254 33048920 10.1371/journal.pbio.3000829 Neural activity during a simple reaching task in macaques is counter to gating and rebound in basal ganglia–thalamic communication Schwab Bettina C Formal analysis, Methodology, Software, Visualization, Writing – original draft 1 2 Kase Daisuke Data curation, Formal analysis, Investigation 3 4 Zimnik Andrew Data curation, Investigation, Writing – review & editing 5 Rosenbaum Robert Investigation, Methodology, Software, Writing – review & editing 6 Codianni Marcello G Formal analysis, Methodology, Software 7 Rubin Jonathan E Conceptualization, Funding acquisition, Investigation, Methodology, Software, Supervision, Writing – review & editing 4 7 Turner Robert S Conceptualization, Formal analysis, Funding acquisition, Investigation, Methodology, Project administration, Software, Supervision, Validation, Visualization, Writing – review & editing 3 4 * Gail Alexander Academic Editor 8 1 Department of Neurophysiology and Pathophysiology, University Medical Center Hamburg-Eppendorf, Hamburg, Germany 2 Technical Medical Center, University of Twente, Enschede, the Netherlands 3 Department of Neurobiology, University of Pittsburgh, Pittsburgh, Pennsylvania, United States of America 4 Center for the Neural Basis of Cognition, University of Pittsburgh, Pittsburgh, Pennsylvania, United States of America 5 Department of Neuroscience, Columbia University Medical Center, New York, New York, United States of America 6 Department of Applied and Computational Mathematics and Statistics, University of Notre Dame, South Bend, Indiana, United States of America 7 Department of Mathematics, University of Pittsburgh, Pittsburgh, Pennsylvania, United States of America 8 German Primate Center, GERMANY The authors have declared that no competing interests exist. ✉ * E-mail: [removed: an e-mail address] 13 10 2020 18 10 e3000829 e3000829 28 10 2020 © 2020 Schwab et al This is an open access article d
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s 'https://api.dandiarchive.org/api/dandisets/000947/versions/0.261214.1219/' | python3 -c "
import json,sys;d=json.load(sys.stdin)
print(d.get('description'));print(json.dumps(d.get('assetsSummary'),indent=0)[:2500]);print(d.get('relatedResource'))"
curl -s 'https://api.dandiarchive.org/api/dandisets/000947/versions/0.261214.1219/assets/?page_size=1000' > a.json
python3 -c "
import json,re,collections
r=json.load(open('a.json'));print(r['count']);p=[x['path'] for x in r['results']]
print(p[:4],p[-3:]);print(collections.Counter(re.sub(r'\d+','#',x) for x in p).most_common(30))
print([x for x in p if re.search('stim|map|SCP',x,re.I)])
s=sorted(r['results'],key=lambda x:x['size']);print(s[0]['asset_id'],s[0]['path'],s[0]['size'])"
curl -s 'https://datadryad.org/api/v2/versions/79104/files' | python3 -c "
import json,sys;d=json.load(sys.stdin);print(d.get('total'));[print(f['path'],f['size'],f.get('description')) for f in d['_embedded']['stash:files']]"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
python3 - <<'E'
import re
t=open('paper/10.1371-journal.pbio.3000829.txt').read()
def show(a,n):
    for m in list(re.finditer(a,t))[:2]:
        print('>>>',a,m.start()); print(t[m.start():m.start()+n],'\n')
show('Spike sorting and detection',7500)
show('Spike and rate correlations',6500)
show('Analysis of bursts and pauses',4000)
show('Statistical testing',3500)
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import re
t=open('paper/10.1371-journal.pbio.3000829.txt').read()
for a in ['prior to the end of a burst','swung sharply','S1 Fig','action potentials of GPi neurons','approximately 1.2-s','S5 Fig','S12','median absolute','natural log','electrical stimulation','prior to formal','noise correlations','432|433','S7 Fig']:
    for m in list(re.finditer(a,t))[:3]:
        print('>>>',a,m.start(),t[max(0,m.start()-500):m.start()+500].replace('\n',' '),'\n')
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
curl -s 'https://api.dandiarchive.org/api/assets/ab6bc651-3ecd-4e63-ac21-76152db7c877/' | head -c 3000; echo; curl -s 'https://datadryad.org/api/v2/versions/79104/files?page=2' | python3 -c "
import json,sys;d=json.load(sys.stdin);[print(f['path'],f['size']) for f in d['_embedded']['stash:files']]"; curl -s https://datadryad.org/api/v2/versions/79104 | python3 -c "
import json,sys;d=json.load(sys.stdin);print(d.get('abstract'),d.get('methods'),d.get('usageNotes'))"; python3 -c "import numba,scipy,h5py,remfile;print('ok')"
```

Result: the fetched text is not kept.

**Agent**

The stated methods match the claims file, so I'll now run the helper functions on synthetic inputs. I'll stub out numba and the I/O packages if they aren't installed.

**Agent calls Bash**

```bash
python3 -c "
import importlib
for m in ['numpy','scipy','pandas','h5py','remfile','requests','numba','matplotlib']:
    try: importlib.import_module(m); print(m,'ok')
    except Exception as e: print(m,'NO')"; (python3 -m venv $TMPDIR/v && $TMPDIR/v/bin/pip -q install numpy scipy pandas numba h5py remfile requests 2>&1 | tail -3; $TMPDIR/v/bin/python -c "import numba,scipy,remfile;print('venv ok')")
```

```
numpy NO
scipy NO
pandas NO
h5py NO
remfile NO
requests NO
numba NO
matplotlib NO

[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/v/bin/python3 -m pip install --upgrade pip
venv ok
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t.py <<'E'
import sys; sys.path.insert(0,'
import numpy as np, pandas as pd, schwab as sw
rng=np.random.default_rng(1)
def gam(rate,T,k,ref=0.):
    n=int(rate*T*1.3)+50; i=ref+rng.gamma(k,(1/rate-ref)/k,n); t=np.cumsum(i); return t[t<T]
# 1 CCF
T=600
def mk(k,ref,N=250,rv=13):
    R=[];S={}
    for q in range(N):
        f=f'G_{q}'; S[f]=dict(duration=float(T),trials=None)
        R.append(dict(animal='G',area='GPi',ch=1,files=[f],spikes=[gam(70,T,k,ref)]))
        R.append(dict(animal='G',area='VLa',ch=2,files=[f],spikes=[gam(rv,T,1,0)]))
    return R,S
for name,k,ref in (('Poisson',1,0.),('gamma k=4 ref 3ms',4,.003),('gamma k=1.5 ref 2ms',1.5,.002)):
    R,S=mk(k,ref); P=sw.make_pairs(R); c=sw.ccfs(R,S,P,'whole',3)
    x=sw.summary(c['ccf'],c['sur']); print('null',name,'sig frac',x['sig'].mean(),'KS p',x['p'],'out',x['out'],'med peak',np.median(abs(x['peak'])),'q95',np.median(x['q95']), flush=True)
R,S=mk(1,0.,N=20)
for i in range(0,len(R),2):
    g=R[i]['spikes'][0]; R[i+1]['spikes'][0]=np.sort(np.r_[R[i+1]['spikes'][0],(g+.0052)[rng.random(len(g))<.03]])
    R[i+1]['spikes'][0]=R[i+1]['spikes'][0][R[i+1]['spikes'][0]<T]
c=sw.ccfs(R,S,sw.make_pairs(R),'whole',3); m=c['ccf'].mean(0); print('planted +5 ms: argmax lag',m.argmax()-20,m.max(),'sig',sw.summary(c['ccf'],c['sur'])['sig'].mean())
# 2 detect
t=np.arange(2501); z=[];mi=0
for r in range(200):
    y=sw.smooth(rng.normal(50,60,2501+400)); y=y+t*.002; y[1450:1700]+=25
    o=sw.detect(y,1280); z.append(o[0])
z=np.array(z); print('detect step at -50: median',np.nanmedian(z),'miss',np.isnan(z).mean())
fa=[np.isfinite(sw.detect(sw.smooth(rng.normal(50,60,2901)),1280)[0]) for _ in range(500)]; print('false alarms',np.mean(fa))
# 3 bursts
f='G_x'; D=600.; on=np.arange(6,590,6.); tr=pd.DataFrame(dict(start_time=on-3,stop_time=on+1.5,return_stop_time=on+1.2,movement_start_time=on,rt=.2,d=0,valid=True))
g=gam(60,D,4,.002); planted=np.sort(rng.choice(on[1:-1]-2,60,replace=False)); g=np.sort(np.r_[g,np.concatenate([p+np.arange(8)*.003 for p in planted])])
b,p,rt=sw.bursts_pauses(g,dict(trials=tr,duration=D)); print('bursts',len(b),'planted found',np.mean([np.any(abs(b[:,0]-q)<.02) for q in planted]))
# Poisson false bursts/pauses
g0=gam(70,D,1); b0,p0,_=sw.bursts_pauses(g0,dict(trials=tr,duration=D)); print('Poisson: bursts',len(b0),'pauses',len(p0),'mean ms',1000*np.diff(b0[:,:2],axis=1).mean() if len(b0) else None)
# 4 triggered: null with VLa task modulation around movement; no burst relation
def trig(dip,mod,N=40,align='movement'):
    R=[];S={}
    for q in range(N):
        f=f'G_{q}'; dur=900.; on=np.cumsum(rng.uniform(4.5,8,140)); on=on[on<dur-5]
        S[f]=dict(duration=dur,trials=pd.DataFrame(dict(start_time=on-3,stop_time=on+1.5,return_stop_time=on+1.2,movement_start_time=on,rt=.2,d=0,valid=True)))
        g=gam(70,dur,1)
        if True:
            g=np.sort(np.r_[g,np.concatenate([x+np.arange(8)*.003 for x in rng.uniform(1,dur-1,300)])])
        b=sw.bursts_pauses(g,S[f])[0]
        tt=np.arange(int(dur*1000)); rate=np.full(len(tt),30.)
        for o in on: rate[int((o-.2)*1000):int((o+.6)*1000)]*=mod
        for x in b[:,0]: rate[int(x*1000)+100:int(x*1000)+300]*=dip
        v=np.where(rng.random(len(tt))<rate/1000)[0]/1000.
        R+= [dict(animal='G',area='GPi',ch=1,files=[f],spikes=[g]),dict(animal='G',area='VLa',ch=2,files=[f],spikes=[v])]
    return sw.triggered(R,S,sw.make_pairs(R),5,nsur=200,surrogate='shuffle',align=align)
for dip,mod in ((1,1),(1,1.6),(.85,1.),(.85,1.6)):
    x=trig(dip,mod)[0]; a=x['ta'].mean(0) if len(x['pairs']) else None
    if a is None: print('none'); continue
    b,u,lo,hi=sw.first_below(a,x['sur']); print('triggered dip',dip,'mod',mod,'pairs',len(x['pairs']),'below',b,'above',u,'late mean',a[800:].mean().round(2),'sur mean',x['sur'][:,800:].mean().round(2),'band',lo[800:].mean().round(2),hi[800:].mean().round(2),flush=True)
# 5 c0
lam=np.array([70*13*.001*700]*30)
for w in (1,2,4,5): print('c0 width',w,np.median(sw.c0(lam,1,w)))
E
$TMPDIR/v/bin/python $TMPDIR/t.py
```

```
null Poisson sig frac 0.06 KS p 0.885 out 0 med peak 0.05179015929897851 q95 0.082106635
null gamma k=4 ref 3ms sig frac 0.032 KS p 0.9875 out 0 med peak 0.04933726149703335 q95 0.08121613
null gamma k=1.5 ref 2ms sig frac 0.024 KS p 0.9925 out 0 med peak 0.05014298893131583 q95 0.08132395
planted +5 ms: argmax lag 5 1.5232313792596837 sig 1.0
detect step at -50: median -49.0 miss 0.235
false alarms 0.062
bursts 60 planted found 1.0
Poisson: bursts 1250 pauses 25 mean ms 5.995002670991489
triggered dip 1 mod 1 pairs 40 below None above None late mean 99.92 sur mean 100.07 band 98.89 101.26
triggered dip 1 mod 1.6 pairs 40 below None above 64 late mean 103.6 sur mean 102.04 band 100.9 103.26
triggered dip 0.85 mod 1.0 pairs 40 below 35 above None late mean 95.8 sur mean 99.58 band 98.27 100.86
triggered dip 0.85 mod 1.6 pairs 40 below 88 above 439 late mean 99.17 sur mean 101.63 band 100.38 102.95
c0 width 1 0.22
c0 width 2 0.12500000000000003
c0 width 4 0.09750000000000003
c0 width 5 0.09000000000000002
```

**Agent calls Bash**

```bash
cd $TMPDIR; timeout 60 curl -s 'https://api.dandiarchive.org/api/dandisets/000947/versions/0.261214.1219/assets/?page_size=1000&metadata=true' > am.json; python3 - <<'E'
import json,re,collections
r=json.load(open('am.json'))['results'];print(len(r))
d=collections.Counter(re.sub(r'\s+',' ',g.get('description') or '')[:330] for x in r for g in x['metadata'].get('wasGeneratedBy',[]) if g.get('schemaKey')=='Session')
for k,v in d.most_common(12): print(v,k)
print('stim mentions',sum(bool(re.search('stimul|peduncle|SCP|mapping',json.dumps(x['metadata']),re.I)) for x in r))
print(collections.Counter(v for x in r for v in x['metadata'].get('variableMeasured',[]) if isinstance(v,str)), r[0]['metadata'].get('variableMeasured'))
E
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
grep -c '^- id:' schwab-2020.yaml; grep '^- id:' schwab-2020.yaml | nl
```

```
47
     1	- id: unit-link
     2	- id: table1-unit-counts
     3	- id: recording-trials-per-unit
     4	- id: table1-rest-rate
     5	- id: table1-ap-width
     6	- id: hold-period-ramps
     7	- id: behavior-rt-mt
     8	- id: behavior-error-rates
     9	- id: figs3-emg-onset
    10	- id: mvt-responsive-fraction
    11	- id: monophasic-more-in-vla
    12	- id: increases-most-common
    13	- id: increases-nominally-more-in-vla
    14	- id: fig2c-population-increase
    15	- id: integrated-change-positive
    16	- id: directional-units
    17	- id: figs6a-population-no-direction-effect
    18	- id: figs6b-form-consistent-across-directions
    19	- id: figs6c-integrated-change-correlated
[... 28 more lines not kept]
```

**Agent**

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
| monophasic-more-in-vla | reproduced | 65.2% and 80.7%, p = 2e-6. The VLa value is just above its 80.0% limit (u[43]). |
| increases-most-common | partially_reproduced | The order holds and pooled p = 5e-12. VLa 53.4% and 61.0% are below tolerance (u[45]). |
| increases-nominally-more-in-vla | not_reproduced | GPi 61.3%, VLa 61.0%, p = 0.91. D gives p = 0.027 (u[47]). |
| fig2c-population-increase | reproduced | Mean minus SEM is above zero for most of the epoch in both areas (u[49]). |
| integrated-change-positive | reproduced | 3.80 and 1.86 spikes, both p < 1e-11 (u[51]). |
| directional-units | partially_reproduced | GPi 50.7% is in tolerance. VLa 28.0% is just below 28.17% (u[53]). |
| figs6a-population-no-direction-effect | reproduced | Smallest p is 0.087 in GPi and 0.340 in VLa (u[55]). |
| figs6b-form-consistent-across-directions | partially_reproduced | GPi 64.6% is in tolerance. VLa 66.3% is below 70.2% (u[57]). |
| figs6c-integrated-change-correlated | reproduced | r = 0.640 and 0.794 (u[59]). |
| figs6d-polarity-similar | reproduced | p = 0.448 (u[61]). |
| fig3a-vla-leads-gpi | reproduced (fragile) | -51.5 and -83.0 ms, p = 0.021. The limits are -51.7 and -81. Significance is lost with the deposit's trend period (0.072), with 000947's own units (0.38) and in animal I alone (0.45) (u[65]). |
| fig3b-gpi-decr-lag-vla-incr | reproduced | -34.0 ms fits the Table 1 reading, and VLa is -88.0 ms, p = 5e-4. Animal I alone gives p = 0.2 (u[67]). |
| fig3c-vla-decr-lead-gpi-incr | not_reproduced | -81 and -80 ms, p = 0.67. D reproduces it (u[69]). |
| gating-conflict-fraction | reproduced | 95.69% and 4.31%. Weak evidence: the reverse order gives 4.95% (u[71]). |
| latency-no-direction-difference | reproduced | Four tests, smallest p = 0.097 (u[73]). |
| figs8ac-preferred-direction-latencies | not_reproduced | The leads are 29, 38 and 35 ms, and the first test gives p = 0.151. D also fails (u[75]). |
| figs8df-ten-percent-latencies | not_reproduced | The first test gives p = 0.052, and the third lead is reversed (-20.5 ms, p = 0.01) (u[77]). |
| figs9-latency-magnitude | not_reproduced | VLa rho = -0.111 (p = 0.078) and -0.060 (p = 0.45). D reproduces it (u[80]). |
| figs5-detection-bias | reproduced | VLa gap is 0.321 below 100% and 0.035 above. GPi curves stay within the wider SD band at every size, but not the narrower (30 sizes) (u[83]). |
| figs7-no-latency-bias | not_reproduced | GPi increases against VLa decreases: p = 6e-5. The script's vectors give 0.003 (u[85]). |
| fig6-simulation | reproduced | Both trends hold at every step, R2 = 0.938 (u[87]). |
| fig4-ccf-rare | reproduced | p = 0.993, 0.915 and 0.985 (p[11]). |
| table2-ccf-fraction | partially_reproduced | 1.8%, 5.7% and 0.0%. None is above 5%, and none is in tolerance (p[13]). |
| ccf-direction-specific | reproduced | p = 0.996 between directions, 0.155 for the pooled fraction (p[15]). |
| fig4df-population-ccf | reproduced | No lag is outside the band in any period (p[17]). |
| ccf-sign-balance | reproduced | 3 positive and 3 negative, p = 1.00; only 6 pairs (p[19]). |
| ccf-peak-tracks-noise | reproduced | r = 0.824, 0.580 and 0.560. Movement falls below 0.549 in 2 of 5 seeds (p[21]). |
| ccf-sensitivity | reproduced (low confidence) | At the author's 5-lag width all three percentiles miss (17.0, 9.3, 5.3%). Widths of 3 and 4 lags put all three in tolerance, as does D (19.8, 10.3, 6.1%) (p[8]; B1). |
| fig4-noise-corr-rare | not_reproduced | Rest p = 0.000, movement p = 0.035. The absolute-value and score variants also fail (p[28]; B4). |
| table2-noise-corr-fraction | partially_reproduced | Movement 7.4% is in tolerance. Rest 7.8% is not (p[30]). |
| noise-corr-sign-balance | reproduced | 31/27 and 27/28, p = 0.60 and 0.89 (p[32]). |
| figs12-gpi-gpi-synchrony-low | not_reproduced (borderline) | 16 of 143 = 11.2% against a limit of 11.1%, and the mean stays outside the band at 3 lags without the outliers. One seed (10.5%), or removing a duplicated unit (10.6%), makes it partial. D reproduces it (p[23]). |
| fig5-vla-decrease-after-gpi-bursts | partially_reproduced (weak) | Only pause onset falls below the band (66 ms, not 50). Burst averages rise. The pause effect is lost with VLa rates at rest only (p[38]). |
| fig5-pairs-mostly-decreases | not_reproduced | Decreases against increases: 7/9, 8/9 and 10/4. Decreases do not outnumber increases after bursts (p[40]). |
| fig5d-pauses-follow-bursts | partially_reproduced | Positive for 0 to 500 ms. The negative run before is 160 ms, not more than 200. The mean over the full 500 ms before is positive, so "partial" rests on the last 200 ms (p[42]). |
| gpi-burst-pause-durations | reproduced (circular choice) | 23.3 ms and 178.9 ms (p[35]; B2). |
| fig1-vla-localization | blocked, data_missing | See the check below. |

**Blocked claim, checked at the archives.**
- All 378 assets of 000947 are reaching-task sessions (254 pre-MPTP, 124 post-MPTP). No asset's metadata mentions stimulation, SCP or mapping.
- The 36 Dryad files are the scripts and the figure inputs, and none is named for mapping data.
- No part of the claim can be tested.

## B. Problems

1. **[affects a conclusion] c0 width is tuned to the deposit (p[8], `c0`).**
   - The width of the imposed correlation is picked to match the deposit's own c0 ratio, so R is not independent of D.
   - The choice is nearly a tie: mean log distance 0.057 for 5 lags, 0.063 for 4.
   - The claim concerns whole recordings only. There, 4 lags fits best (ratio 1.29 against 1.35; 5 lags gives 1.19), and that reverses the outcome.
   - The width also sets which pairs are kept at rest and during movement (46 to 167 and 68 to 219). The conclusions of the `fig4-ccf-rare` and `table2-ccf-fraction` variants do not change.

2. **[affects a conclusion] Burst surprise chosen by its result (`schwab.py` docstring, `bursts_pauses`, p[35]).**
   - Natural log and spike counting are justified "as these give the paper's mean durations". That is the quantity `gpi-burst-pause-durations` tests.
   - The other readings give bursts of 42, 81 and 101 ms.
   - Counting n or more spikes is defensible from Legendy and Salcman's definition, but that should be the stated reason.

3. **[affects a conclusion] Trend period and ISI function (`detect`, `activity`, u[19]).**
   - The notebook shows that the deposit's stored fits run from -1500 ms to the cue. Its stored ISI functions also fall towards the window edges. R uses the 700 ms trend and whole-train intervals.
   - The 700 ms trend follows the Methods and the claims file. Whole-train ISIs are the author's own "standard choice".
   - With the longer trend, `fig3a-vla-leads-gpi` loses significance (p = 0.072) and `figs6b-form-consistent-across-directions` becomes reproduced.
   - With both changes, `increases-nominally-more-in-vla` is reproduced (p = 0.00045), and `figs9-latency-magnitude` and `fig3b-gpi-decr-lag-vla-incr` become partial.
   - These non-reproductions reflect method details more than the recordings.

4. **[affects a conclusion] Noise-correlation exclusion (p[26], p[28]).**
   - The printed rule removes nothing in R (742 of 742 kept), while the deposit keeps 332 and 372 of 866. The authors evidently applied a stricter rule.
   - With at least 10 spikes per trial, R gives p = 0.163 and 0.482, which would be reproduced.
   - On D, the signed test gives 0.685 and 0.263, not the printed 0.07 and 0.388. The claims file's signed reading is therefore probably not the paper's test.

5. **[affects a conclusion] Duplicated neuron (u[13], p[5], p[23]).** G_140728_1 channels 1 and 2 share 99% of their spikes, yet count as a GPi-GPi pair with a peak of 4.76. Removing it moves `figs12-gpi-gpi-synchrony-low` from 11.2% to 10.6%, inside tolerance.

6. **[affects a conclusion] Action potential window (`_width`, u[28]).**
   - The comment says the spike lies within 0.6 ms of its time, but the search runs from -0.74 to +0.82 ms.
   - Cutting the window at 0.8 ms collapses the after-minimum widths to about 0.08 ms. Troughs therefore sit near the edge of the search.
   - VLa means range from 0.35 to 0.53 ms over the wider windows, so the outcome depends on window and pairing.

7. **[does not affect a conclusion] Jitter test is conservative (`_ccf_pair`, p[13]).**
   - In my synthetic null, Poisson trains gave 6.0% significant pairs. Regular GPi-like trains gave 2.4 to 3.2%.
   - The paper's 5% chance level is therefore too high for such trains. R's 6 of 338 and 0 of 183 lie below it.
   - "Not above 5%" is weak evidence. The method is the paper's own.

8. **[does not affect a conclusion] Trial-shuffle surrogates are biased (`triggered`).**
   - Events moved to a rest segment of another length can land in movement periods.
   - In my simulation with movement-modulated VLa rates and no burst effect, the average rose above the band at 64 ms. R shows the same after burst onsets (about 88 ms).
   - Start alignment and rest-only rates still show no decrease after bursts.
   - The pause result is less secure, because it disappears with rest-only rates.

9. **[does not affect a conclusion, as far as shown] Fewer pairs than the paper (p[1], p[4]).** R has 371 GPi-VLa pairs. The deposit has 432 CCF columns and 866 noise pair-targets (433 pairs). Three missing units are unlikely to explain this. The 218 VLa units of the Results might. The notebook neither explains the gap nor runs the header's variant (000947's own units) on pairs.

10. **[does not affect a conclusion] Outlier band (`gpi`, p[23]).** The mean without outliers is compared with the band computed with them. D passes under the same procedure.

11. **[does not affect a conclusion] Outlier rule (`_outlier`, u[4]).** Valid trials include a reaction time of -2.48 s and a movement duration of 2.85 s. The rule follows the paper but lets clear errors through.

12. **[does not affect a conclusion] EMG control period (`emg_onsets`).** It uses the whole trace up to the cue, not 700 ms. The docstring says so.

13. **Claims file, places to correct:**
    - The header does not list the detection trend period as open. The Results describe the baseline as the trend "prior to go-cue presentation", and the deposit fits -1500 ms to the cue. [affects a conclusion]
    - `fig6-simulation` equates samples 100 to 110 with 0 to 10 ms, but the stored axis there runs from -1 to 9 (u[87]). [does not affect a conclusion]
    - `fig5d-pauses-follow-bursts` does not say over what period "negative on average before" is taken. [affects a conclusion]

**Checks that passed.**
- On synthetic data, the CCF sign convention was correct: a planted +5 ms lag was recovered at +5.
- Step onsets were found with a median error of 1 ms, and all 60 planted bursts were found.
- A planted VLa dip after bursts was detected.
- I found no hard-coded results and no train/test leakage.

## C. What I could not check

- **Fidelity to the MATLAB scripts** (`detect`, `ten_percent`, `directional`, `first_below`). The scripts were not among my materials. Printing D's onsets recomputed from its stored SDF and ISI functions against its stored onsets would settle `detect`.
- **Source of the missing pairs.** Print the pair count from the paper's 394 units and from 000947's own units, and run the pair claims on the latter.
- **The authors' noise-correlation exclusion.** Print which thresholds reproduce 332 and 372 of 866.
- **Trough position at the search edge.** Print the distribution of trough times relative to spike times, per area.
- **`figs12-gpi-gpi-synchrony-low` without outliers.** Print the result with the band recomputed on the remaining pairs.
- **Pause effect.** Print the pause-triggered average with surrogates restricted to events that stay inside rest segments.
- **Stimulation data inside the NWB files.** I checked asset metadata only and opened no file. A listing of one file's groups and electrode columns would confirm their absence.
- **Protocol wording.** `docs/protocol.md` and `docs/archives/` were not in the directory. I applied the claims file's own rules where readings differ.

## End of run

25 turns, 6 minutes, $2.53 at API prices, result: success.
