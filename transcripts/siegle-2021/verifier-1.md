# siegle-2021 · verifier-1 · run 51732081499

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f | grep -v '/\.' | head -100 | xargs ls -la; wc $(find . -name '*.py' -o -name '*.yaml' -o -name '*.yml' -o -name '*.md' | grep -v '/\.')
```

```
-rw-r--r-- 1 runner runner   19182 Dec 25 06:06 ./behaviour_tables.ipynb
-rw-r--r-- 1 runner runner       0 Dec 25 06:11 ./bunfig.toml
-rw-r--r-- 1 runner runner  124006 Dec 25 06:06 ./cross_correlograms.ipynb
-rw-r--r-- 1 runner runner       0 Dec 25 06:11 ./package-lock.json
-rw-r--r-- 1 runner runner       0 Dec 25 06:11 ./package.json
-rw-r--r-- 1 runner runner  156262 Dec 25 06:11 ./paper/10.1038-s41586-020-03171-x.txt
-rw-r--r-- 1 runner runner       0 Dec 25 06:11 ./pnpm-lock.yaml
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 25 05:26 ./scripts
-rw-r--r-- 1 runner runner   71768 Dec 25 06:06 ./siegle-2021.yaml
-rw-r--r-- 1 runner runner   34587 Dec 25 06:06 ./siegle.py
-rw-r--r-- 1 runner runner  201697 Dec 25 06:06 ./survey_and_hierarchy.ipynb
-rw-r--r-- 1 runner runner       0 Dec 25 06:11 ./yarn.lock
   742   4241  34587 ./siegle.py
  1203  10856  71768 ./siegle-2021.yaml
     0      0      0 ./pnpm-lock.yaml
  1945  15097 106355 total
```

**Agent calls Bash**

```bash
sed -n 1,420p siegle-2021.yaml
```

```
# Claims for Siegle, Jia et al. (2021), "Survey of spiking in the mouse visual system reveals
# functional hierarchy", Nature 592, 86-92, doi:10.1038/s41586-020-03171-x, tested on
# DANDI:000253, DANDI:000022 and DANDI:000021.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
# protocol as stated in docs/protocol.md. Brought up to that protocol from the file of 2026-10-23
# (pilot-10), which was read for 000253 alone, keeping its claim ids.
#
# Text read: the NIH author manuscript in PubMed Central (PMC10399640, NIHMS1920814), as served
# by NCBI PMC (paper/10.1038-s41586-020-03171-x.txt). It holds the main text, the Methods, the
# legends of Figures 1 to 4 and of Extended Data Figures 1 to 10, and the data and code
# availability statements. The version of record was not read. No PDF was available, so the
# published figures were not seen. The Supplementary Information of the version of record is not in
# the text; the main text and Methods cite no supplementary figure or table, so no claim rests on it.
#
# Code read: github.com/AllenInstitute/neuropixels_platform_paper at commit
# 4f8bcc26fa6fbec1ae687c650bacc9ea67a7036d (the figure code the paper links). It holds one folder
# per figure (Figure1 to Figure4, ExtDataFigure1, 4 and 10), common/create_units_table.py (the
# unit table built from AllenSDK metrics plus data/time_to_first_spike.csv, data/layer_info.csv
# and data/timescale_metrics.csv), functions for time to first spike, modulation index and
# exponential fits, the precomputed CCG matrices of Fig. 2 (data/processed_data/*.npy), and the
[... 400 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 420,820p siegle-2021.yaml
```

**Agent calls Bash**

```bash
sed -n 820,1203p siegle-2021.yaml
```

```
- "000021"
  - "000022"
  depends_on:
  - fig3-unit-counts
  expected:
    quantity: Pearson r, spontaneous time to first spike against baseline firing rate
    value: -0.98
    tolerance: 0.098
  criterion: The latency procedure of fig3c-latency-hierarchy ("the same procedure", Methods),
    with the same units, applied to the 1 s grey interval before each flash. Two parts. The
    absence of a correlation with hierarchy is judged on the paper's test, Pearson at p < 0.05
    over the eight areas (it holds when p >= 0.05). The negative correlation with baseline rate
    holds when r is within tolerance and p < 0.05. The baseline rate is the mean over units of the
    unit's overall firing rate, as Figure3/get_flash_PSTH.py computes it (firing_rate) and the
    Extended Data Fig. 9c legend words it ("mean firing rate for a given area"); the rate in the
    grey interval is a variant. Open detail, the part of the 1 s searched; the readings are (a)
    from 30 to 250 ms after the interval starts, trials without a spike left out, the procedure as
    written, (b) from 30 ms to the end of the interval. The absence is judged under (a); the
    correlation with baseline rate under either. Variant from the code, 1.53 to 1.70 s after flash
    onset (get_flash_PSTH.py). Reproduced when both parts hold, partially when one does.
[... 364 more lines not kept]
```

```
value are within tolerance; partially when one is. Figure2/ccg_distribution_model_final.ipynb
    computes the SD this way and prints 4.23, with an s.e.m. of 0.14 (cells 6 and 7), which is not
    the paper's 3.7; the paper's value stands as the expected one.
- id: ed7c-v1-leads-am-follows
  statement: On average V1 units lead the units of the other cortical areas, while AM follows
    the other areas, placing AM at the top of the hierarchy.
  source: Results, A functional hierarchy of visual areas, paragraph 3; Extended Data Fig. 7c
  quote: On average, V1 units lead the activity of units in other areas ( Extended Data Fig. 7c ,
    left column); by contrast, area AM follows other regions
  data: dataset
  datasets:
  - "000022"
  depends_on:
  - fig2-sharp-peak-pairs
  criterion: For each mouse and ordered pair of cortical areas, the median peak offset of the
    sharp peaks, averaged across mice (Extended Data Fig. 7c legend). Reproduced when the mean
    median offset is positive with V1 as source for each of the five other areas as target, and
    positive with AM as target for each of the five other areas as source. V1 to AM is in both
    sets, so there are nine distinct pairs; partially reproduced when at least seven of the nine
    hold.
[... 381 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,400p siegle.py
```

```
"""Loading and measures for Siegle, Jia et al. (2021) on dandisets 000021 and 000022.

Where the parameters come from. "Methods" is the paper's Methods section; "criterion" is the claim's
criterion in claims/siegle-2021.yaml; "code" is the paper's repository
(github.com/AllenInstitute/neuropixels_platform_paper at 4f8bcc26) or the AllenSDK (v1.8.0), which
the paper names as the code for its stimulus metrics.

- Gabor responses: spike counts over the 250 ms presentation (Methods, Receptive field analysis).
- Where the Methods and the code disagree, the Methods give the main result and the code a variant
  (protocol, Reader, step 2).
- Receptive field p-value (`p_rf0` to `p_rf4`, one per seed): chi-square statistic against 1,000
  shuffles of the locations (Methods). The AllenSDK draws the presentations with replacement in place
  of a shuffle (chisquare_categorical.py); that is `p_rf_sdk`.
- Receptive field area: Gaussian smoothing with sigma 1, threshold max - 1 SD, largest contiguous
  region, 100 deg2 per pixel (Methods, criterion). The AllenSDK's default threshold is max - 0.5 SD
  and it keeps the region with the highest peak; that is `area_rf_sdk`.
- At least 10 spikes in the gabor presentations, or no receptive field is computed (AllenSDK
  minimum_spike_count).
- Modulation index: Methods formula, Welch spectrum of the PSTH in 10 ms bins at the condition with
  the most spikes, blank sweeps left out (Methods, AllenSDK). The AllenSDK uses 1 ms bins and
[... 380 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 400,742p siegle.py
```

```
s0, s1 = dg.start_time.values, dg.stop_time.values
    gap = np.where(np.diff(s0) > 4)[0]
    b0, b1 = s0[np.r_[0, gap + 1]], s1[np.r_[gap, len(s0) - 1]]
    units["fr_dg"] = [np.sum(np.searchsorted(st, b1) - np.searchsorted(st, b0)) / np.sum(b1 - b0) for st in spikes]
    ok = dg.temporal_frequency.notna().values
    key = dg.loc[ok, ["orientation", "temporal_frequency", "contrast"]]
    cond = key.groupby(list(key.columns)).ngroup().values
    ntr = np.bincount(cond)
    d0, tfs = s0[ok], key.temporal_frequency.values
    vis = ~units.area.isin(HPC).values
    mi10, mi1 = np.full(len(units), np.nan), np.full(len(units), np.nan)
    for i in np.where(vis)[0]:
        c = count_matrix(spikes[i], d0, np.array([0, 2.0]))[:, 0]
        if c.sum() == 0:
            continue
        best = np.argmax(np.bincount(cond, weights=c) / ntr)
        sel = cond == best
        p10 = count_matrix(spikes[i], d0[sel], np.arange(201) / 100).mean(0)
        p1 = count_matrix(spikes[i], d0[sel], np.arange(0, 2.0, 0.001)).mean(0)
        mi10[i] = modulation_index(p10, tfs[sel][0], 100, 1024)
[... 323 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/d.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
for i,c in enumerate(nb['cells']):
    print(f"\n=== [{i}] {c['cell_type']}"); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        print('--- out',o['output_type'])
        if 'text' in o: print(''.join(o['text']))
        elif 'data' in o:
            print(list(o['data'])); print(''.join(o['data'].get('text/plain','')))
        else: print(str(o)[:2000])
E
for n in survey_and_hierarchy cross_correlograms behaviour_tables; do python3 $TMPDIR/d.py $n.ipynb > $TMPDIR/$n.txt; wc $TMPDIR/$n.txt; done; head -c 50000 $TMPDIR/survey_and_hierarchy.txt
```

```
<persisted-output>
Output too large (49KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/a5a55b54-3e05-4638-8c50-f5c804906ed5/tool-results/bdc8qs7wr.txt

Preview (first 2KB):
  942  8027 57286 /tmp/claude-1001/survey_and_hierarchy.txt
  598  5059 32825 /tmp/claude-1001/cross_correlograms.txt
  216  1766 11795 /tmp/claude-1001/behaviour_tables.txt

=== [0] markdown
# The survey and the functional hierarchy of Siegle et al. (2021)

Siegle, Jia et al. (2021), "Survey of spiking in the mouse visual system reveals functional hierarchy", Nature 592, 86-92, [doi:10.1038/s41586-020-03171-x](https://doi.org/10.1038/s41586-020-03171-x). The claims file was written from the NIH author manuscript (PMC10399640).

Versions: [DANDI:000021/0.251116.2246](https://dandiarchive.org/dandiset/000021/0.251116.2246) (Brain Observatory 1.1 stimulus set, 32 sessions) and
[DANDI:000022/0.251116.2247](https://dandiarchive.org/dandiset/000022/0.251116.2247) (Functional Connectivity stimulus set, 26 sessions). The paper cites no version, and each dandiset has one published version.
[DANDI:000253/0.240923.1441](https://dandiarchive.org/dandiset/000253/0.240923.1441), its newest version, is opened only to check what it holds; no claim rests on it.

This notebook streams the spike times of 58 sessions and recomputes every unit metric. Outside inputs are the hierarchy scores and three unit tables of the paper's repository. The other notebooks of this entry are `cross_correlograms.ipynb` and `behaviour_tables.ipynb`.

| Claim | Status |
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 20,420p $TMPDIR/survey_and_hierarchy.txt
```

```
| fig1g-receptive-fields | tested |
| fig3c-latency-hierarchy | tested |
| ed9a-latency-pairs | tested |
| fig3f-rf-size-hierarchy | tested |
| ed9d-rf-size-pairs | tested |
| fig3i-modulation-index-hierarchy | tested |
| ed9e-modulation-index-pairs | tested |
| ed9fg-intrinsic-timescale-not-correlated | tested |
| fig3l-response-decay-timescale-hierarchy | tested |
| ed9h-response-decay-pairs | tested |
| fig3-unit-counts | tested |
| ed9bc-spontaneous-latency | tested |
| ed9ij-firing-rate-not-correlated | tested |
| ed10b-layerwise-hierarchy | tested |
| ed10b-layers | tested |
| link-unit-tables | tested |
| methods-gaze-stability | tested |
| fig4b-behaviour-performance | blocked, data missing |

fig4b-behaviour-performance is blocked: The paper names no deposit of the 21 behaviour sessions. They are not in 000021 or 000022, which hold the passive viewing sessions, nor in 000253, a later oddball experiment. The behaviour tables of the paper's repository hold no hit or false alarm rates.
[... 380 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 420,700p $TMPDIR/survey_and_hierarchy.txt
```

```
Three sets of definitions are used throughout. methods: the Methods' windows (first spike 30 to 250 ms, decay timescale 0 to 250 ms, location shuffle,
10 ms bins for the modulation index, receptive field threshold of 1 SD); this decides the outcomes. code: the windows of the paper's
code (30 to 200 ms; 40 to 290 ms) and the AllenSDK's receptive field test and modulation index. table: as code, with the authors' own latency table.

=== [29] code
SETS = {"methods": dict(p="p_rf0", latency="tfs", ac="ac", mi="mi"),
        "code": dict(p="p_rf_sdk", latency="tfs_200", ac="ac_code", mi="mi_sdk"),
        "table": dict(p="p_rf_sdk", latency="tfs_csv", ac="ac_code", mi="mi_sdk")}
K = {k: s.fig3_units(U, p=d["p"], latency=d["latency"]) for k, d in SETS.items()}
KA = {k: K[k] & s.decay_ok(U, d["ac"]) for k, d in SETS.items()}
seed_sel = [s.fig3_units(U, p=f"p_rf{k}") for k in range(5)]

def show(label, m):
    r, p = s.against_hierarchy(m)
    print(f"{label:34s} r = {r:.3f}, p = {p:.2g} | " + ", ".join(f"{s.NAMES[a]} {v:.4g}" for a, v in m.items()))
    return r, p

=== [30] markdown
### fig3-unit-counts

[... 261 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 700,942p $TMPDIR/survey_and_hierarchy.txt
```

```
methods                      not significant: ['LM-LP', 'LM-RL', 'PM-AM', 'RL-LP'] | pairs that disagree with the paper: 4 ['LM-LP', 'LM-RL', 'RL-AL', 'RL-LP']
corrected p of the paper's exceptions: {'RL-AL': 0.0006, 'PM-AM': 0.0869} | largest significant: {'RL-AL': 0.0006, 'LM-AL': 0.0002}

--- out stream
AllenSDK index               not significant: ['LM-RL', 'PM-AM', 'RL-AL'] | pairs that disagree with the paper: 1 ['LM-RL']
code                         not significant: ['PM-AM', 'RL-AL'] | pairs that disagree with the paper: 0 []

--- out stream
table                        not significant: ['PM-AM', 'RL-AL'] | pairs that disagree with the paper: 0 []
five seeds:
  seed                       not significant: ['LM-LP', 'LM-RL', 'PM-AM', 'RL-LP'] | pairs that disagree with the paper: 4 ['LM-LP', 'LM-RL', 'RL-AL', 'RL-LP']

--- out stream
  seed                       not significant: ['LM-LP', 'LM-RL', 'PM-AM', 'RL-LP'] | pairs that disagree with the paper: 4 ['LM-LP', 'LM-RL', 'RL-AL', 'RL-LP']

--- out stream
  seed                       not significant: ['LM-LP', 'LM-RL', 'PM-AM', 'RL-LP'] | pairs that disagree with the paper: 4 ['LM-LP', 'LM-RL', 'RL-AL', 'RL-LP']
  seed                       not significant: ['LM-LP', 'LM-RL', 'PM-AM', 'RL-LP'] | pairs that disagree with the paper: 4 ['LM-LP', 'LM-RL', 'RL-AL', 'RL-LP']

--- out stream
[... 222 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,330p $TMPDIR/cross_correlograms.txt
```

**Agent calls Bash**

```bash
sed -n 330,598p $TMPDIR/cross_correlograms.txt
```

**Agent calls Bash**

```bash
cat $TMPDIR/behaviour_tables.txt
```

```
=== [0] markdown
# Cross-correlograms and the directionality score of Siegle et al. (2021)

Siegle, Jia et al. (2021), "Survey of spiking in the mouse visual system reveals functional hierarchy", Nature 592, 86-92, [doi:10.1038/s41586-020-03171-x](https://doi.org/10.1038/s41586-020-03171-x). The claims file was written from the NIH author manuscript (PMC10399640).

Versions: [DANDI:000021/0.251116.2246](https://dandiarchive.org/dandiset/000021/0.251116.2246) (Brain Observatory 1.1 stimulus set, 32 sessions) and
[DANDI:000022/0.251116.2247](https://dandiarchive.org/dandiset/000022/0.251116.2247) (Functional Connectivity stimulus set, 26 sessions). The paper cites no version, and each dandiset has one published version.
The CCG claims rest on 000022, which has 75 repeats of each grating direction and the 30 min grey screen.

This notebook streams the spike times of 26 sessions and computes the jitter-corrected CCG of every pair of cortical units. Outside inputs are the hierarchy scores and the layer table of the paper's repository. The other notebooks of this entry are `survey_and_hierarchy.ipynb` and `behaviour_tables.ipynb`.

| Claim | Status |
|---|---|
| fig2-sharp-peak-pairs | tested |
| fig2d-v1-leads-lm-example | tested |
| fig2-neighbour-offsets-across-mice | tested |
| ed7a-offset-spread | tested |
| ed7c-v1-leads-am-follows | tested |
| ed7d-median-offset-vs-hierarchy | tested |
| fig2f-directionality-vs-anatomy | tested |
[... 309 more lines not kept]
```

```
--- out stream
(b) V1-LM 3.50 (14), V1-RL -0.24 (17), V1-AL 2.53 (18), V1-PM 3.90 (10), V1-AM 3.88 (20), LM-AM 3.79 (12), RL-AM 1.67 (12), AL-AM 3.29 (14), PM-AM -0.14 (14) | positive 7 of 9
(c) V1-LM 4.08 (13), V1-RL -0.50 (11), V1-AL 2.44 (16), V1-PM 3.44 (9), V1-AM 4.64 (18), LM-AM 3.58 (12), RL-AM 4.17 (6), AL-AM 2.57 (7), PM-AM -0.30 (10) | positive 7 of 9

--- out stream
(b), one rate per unit: [ 2.89 -0.8   3.88  3.69  5.79  4.38  4.25  3.53  0.23] positive 8


=== [16] markdown
### ed7d-median-offset-vs-hierarchy

> The median peak offset between two cortical areas is correlated with the difference in their anatomical hierarchy scores.

(Extended Data Fig. 7d)

=== [17] code
for lab, PP in (("", P), (", one rate per unit", P1)):
    for r in READ:
        print(f"({r}){lab}", {k: round(float(v), 5) for k, v in s.hierarchy_corr(lambda a, b: median_offset(PP[r][0], a, b)[0]).items()})
--- out stream
[... 248 more lines not kept]
```

```
=== [0] markdown
# The behaviour tables of Siegle et al. (2021)

Siegle, Jia et al. (2021), "Survey of spiking in the mouse visual system reveals functional hierarchy", Nature 592, 86-92, [doi:10.1038/s41586-020-03171-x](https://doi.org/10.1038/s41586-020-03171-x). The claims file was written from the NIH author manuscript (PMC10399640).

These claims rest on the metrics of the change detection experiments, which the authors deposited in their repository (https://github.com/AllenInstitute/neuropixels_platform_paper at commit 4f8bcc26fa6fbec1ae687c650bacc9ea67a7036d). No spikes are analysed here. The passive viewing sessions are in the dandisets the other notebooks read (dandi:000021/0.251116.2246 and dandi:000022/0.251116.2247).
The other notebooks of this entry are `survey_and_hierarchy.ipynb` and `cross_correlograms.ipynb`.

| Claim | Status |
|---|---|
| anatomical-hierarchy-order | tested |
| fig4e-behaviour-latency-hierarchy | tested |
| fig4f-change-modulation-hierarchy | tested |
| ed9k-cmi-hit-not-miss | tested |
| ed9lmn-other-responses-not-correlated | tested |
| fig4h-decoder-behaviour-hierarchy | tested |
| ed9p-decoders-above-chance | tested |

=== [1] code
import re
[... 194 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; F=10.1038-s41586-020-03171-x.txt; for p in "Response latency" "time to first spike" "Receptive field analysis" "Modulation index" "odulation index" "timescale" "[Jj]itter" "gaze" "successful targeting" "332" "peak offset" "rank-sum" "Directionality score" "Data availability" "hippocamp" "within-area"; do echo "##### $p"; grep -n -o -E ".{0,700}$p.{0,900}" $F | head -8 | cut -c1-1700; done | head -c 60000
```

**Agent calls Bash**

```bash
python3 -c "
for m in ('h5py','remfile','numba','scipy','pandas','requests'):
    try: print(m, __import__(m).__version__ if hasattr(__import__(m),'__version__') else 'ok')
    except Exception as e: print(m,'MISSING',e)
"
for d in 000021/versions/0.251116.2246 000022/versions/0.251116.2247 000253/versions/0.240923.1441; do curl -s -m 60 "https://api.dandiarchive.org/api/dandisets/$d/assets/?page_size=1000" -o $TMPDIR/a.json; python3 -I -c "
import json,sys
d=json.load(open(sys.argv[1]));r=d['results'];print(d['count'],d['next'],len(r));p=[a for a in r if '_probe-' in a['path']];print('session files',len(r)-len(p),'probe files',len(p),{x['path'].split('.')[-1] for x in r});print([ (a['path'],a['size']) for a in r[:3]])" $TMPDIR/a.json; done
curl -s -m 60 "https://api.dandiarchive.org/api/dandisets/?search=visual%20behavior%20neuropixels&page_size=20" | python3 -I -c "
import json,sys
for r in json.load(sys.stdin)['results']: 
  v=r.get('most_recent_published_version') or r.get('draft_version'); print(r['identifier'],v['name'])"
curl -s -m 60 "https://api.dandiarchive.org/api/dandisets/?search=change%20detection&page_size=20" | python3 -I -c "
import json,sys
for r in json.load(sys.stdin)['results']: 
  v=r.get('most_recent_published_version') or r.get('draft_version'); print(r['identifier'],v['name'])"
```

```
Exit code 143
Command timed out after 1h 0m 0s
##### Response latency
7:ero). All subsequent analysis was based on significant CCG sharp peaks. A Wilcoxon rank-sum test was used to compare the distribution of CCG peak offsets between neighbouring areas (defined by the anatomical hierarchical score) and the distribution of CCG peak offset within an area. The significance test was performed within each mouse, and the P values were combined across 25 mice using Fisher’s method. V1–LM vs V1–V1, P = 0; LM–RL vs LM–LM, P = 1.9 × 10 −5 ; RL–AL vs RL–RL, P = 2.4 × 10 −5 ; AL–PM vs AL–AL, P = 0.081; PM–AM vs PM–PM, P = 3.2 × 10 −4 . All between-area distributions are significantly different from the within-area distributions at the 5% confidence level, except for AL–PM. Response latency. Response latency was calculated as the time to first spike (TFS). TFS was estimated in each trial by looking for the time of first spike 30 ms after stimulus onset. If no spike was detected within 250 ms after stimulus onset, that trial was not included. The overall latency for each unit was defined as the median TFS across trials. As a control, we calculated TFS using the same procedure, but during the 1-s pre-stimulus interval with a mean-luminance grey screen. Under these conditions, TFS for individual areas was not correlated with anatomical hierarchy score (Pearson’s r = 0.57, P = 0.14), but was strongly negatively correlated with their baseline firing rates (Pearson’s r = −0.98, P = 0.00001; Extended Data Fig. 9b , c ). Modulation index. The stimulus modulation index (MI) reflects how spiking activity of each unit is modulated by the temporal frequency of the drifting grating sti
##### time to first spike
7:G sharp peaks. A Wilcoxon rank-sum test was used to compare the distribution of CCG peak offsets between neighbouring areas (defined by the anatomical hierarchical score) and the distribution of CCG peak offset within an area. The significance test was performed within each mouse, a
[... 5 more lines not kept]
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > $TMPDIR/g.py <<'E'
import sys
t=open('paper/10.1038-s41586-020-03171-x.txt').read()
def show(k,b=100,a=1200,n=2):
    i=-1
    for _ in range(n):
        i=t.find(k,i+1)
        if i<0: break
        print(f'\n## {k} @{i}\n',t[max(0,i-b):i+a])
show('Receptive field analysis',0,2200,1)
show('Modulation index. ',0,1500,1)
show('timescale. ',0,2600,1)
show('Cross-correlation analysis',0,4500,1)
show('Directionality score',0,900,1)
show('Eye and pupil tracking',0,2600,1)
show('successful targeting',900,500,1)
show('332',500,300,3)
show('Extended Data Fig. 7 ',0,2500,1)
show('1.4%',500,300,1)
show('Data availability',0,1200,2)
E
timeout 50 python3 -I $TMPDIR/g.py
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && python3 -m venv v 2>&1 | tail -1; timeout 240 v/bin/pip install -q numpy scipy pandas h5py remfile requests numba 2>&1 | tail -3; v/bin/python -c "import h5py,remfile,numba,scipy;print('ok')"
```

**Agent calls Bash**

```bash
for q in 000713 001051; do curl -s -m 30 "https://api.dandiarchive.org/api/dandisets/$q/versions/draft/" | python3 -I -c "
import json,sys
d=json.load(sys.stdin);print(d['name'],'|',d.get('description','')[:900],'|',[(r.get('relation'),r.get('identifier'),r.get('url')) for r in d.get('relatedResource') or []],d.get('assetsSummary',{}).get('numberOfSubjects'))"; done
```

```
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/v/bin/python3 -m pip install --upgrade pip
ok
Shell cwd was reset to
```

Result: the fetched text is not kept.

**Agent**

The main reading is done. Next I'm checking the archive for the blocked distance claim and testing the helper functions on synthetic data.

**Agent calls Bash**

```bash
cat > $TMPDIR/z.py <<'E'
import sys; sys.path.insert(0,' sys.dont_write_bytecode=True
import siegle as s, numpy as np
from concurrent.futures import ThreadPoolExecutor
def one(a):
    f=s.open_nwb(a['asset_id']); e=f['general/extracellular_ephys/electrodes']
    x,y,z=[e[k][:] for k in 'xyz']; return a['path'][-60:],list(e.keys()),bool(np.array_equal(y,z,equal_nan=True)),x[:2],y[:2],z[:2]
A=[a for a in s.list_assets('000022') if '_probe-' in a['path']][::50]
A+=[a for a in s.list_assets('000021') if '_probe-' in a['path']][::90]
B=[a for a in s.list_assets('000022') if '_probe-' not in a['path']][:1]
with ThreadPoolExecutor(3) as ex:
    for r in ex.map(one,A+B): print(*r)
E
timeout 170 $TMPDIR/v/bin/python -I $TMPDIR/z.py 2>&1 | tail -20
```

```
2845/sub-744912845_ses-766640955_probe-773592315_ecephys.nwb ['filtering', 'group', 'group_name', 'id', 'imp', 'local_index', 'location', 'probe_horizontal_position', 'probe_id', 'probe_vertical_position', 'valid_data', 'x', 'y', 'z'] True [8134. 8124.] [3363. 3329.] [3363. 3329.]
6810/sub-760946810_ses-781842082_probe-792586881_ecephys.nwb ['filtering', 'group', 'group_name', 'id', 'imp', 'local_index', 'location', 'probe_horizontal_position', 'probe_id', 'probe_vertical_position', 'valid_data', 'x', 'y', 'z'] True [8472. 8491.] [3474. 3446.] [3474. 3446.]
9582/sub-800249582_ses-819186360_probe-820311754_ecephys.nwb ['filtering', 'group', 'group_name', 'id', 'imp', 'local_index', 'location', 'probe_horizontal_position', 'probe_id', 'probe_vertical_position', 'valid_data', 'x', 'y', 'z'] True [8546. 8537.] [2732. 2699.] [2732. 2699.]
3573/sub-699733573_ses-715093703_probe-810755797_ecephys.nwb ['filtering', 'group', 'group_name', 'id', 'imp', 'local_index', 'location', 'probe_horizontal_position', 'probe_id', 'probe_vertical_position', 'valid_data', 'x', 'y', 'z'] True [8164. 8154.] [3547. 3513.] [3547. 3513.]
0263/sub-730760263_ses-755434585_probe-760642631_ecephys.nwb ['filtering', 'group', 'group_name', 'id', 'imp', 'local_index', 'location', 'probe_horizontal_position', 'probe_id', 'probe_vertical_position', 'valid_data', 'x', 'y', 'z'] True [8302. 8313.] [3969. 3943.] [3969. 3943.]
1236/sub-776061236_ses-797828357_probe-805579749_ecephys.nwb ['filtering', 'group', 'group_name', 'id', 'imp', 'local_index', 'location', 'probe_horizontal_position', 'probe_id', 'probe_vertical_position', 'valid_data', 'x', 'y', 'z'] True [7902. 7907.] [4167. 4143.] [4167. 4143.]
sub-744912845/sub-744912845_ses-766640955.nwb ['filtering', 'group', 'group_name', 'id', 'imp', 'local_index', 'location', 'probe_horizontal_position', 'probe_id', 'probe_vertical_position', 'valid_data', 'x', 'y', 'z'] True [7403. 7394.] [279. 252.] [279. 252.]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t.py <<'E'
import sys; sys.path.insert(0,' sys.dont_write_bytecode=True
import siegle as s, numpy as np
from scipy.ndimage import gaussian_filter
r=np.random.default_rng(0)
# CCG: 5 units; unit1 driven by unit0 +4ms; unit3 driven by unit2 at 0; unit4 indep
G=[]
for g in range(4):
    X=(r.random((5,75,2000))<np.array([.02,.01,.02,.01,.02])[:,None,None]).astype(np.uint8)
    m=r.random((75,2000))<.15
    X[1,:,4:]|=X[0,:,:-4]&m[:,4:]; X[3]|=X[2]&m
    G.append(X)
print('peaks',s.ccg_peaks(G,threads=2))
# brute-force compare for pair
def brute(G,i,j):
    acc=0
    for X in G:
        X=X.astype(float); n,M,T=X.shape
        sh=s._jitter_shape(X,25); J=s.jitter_expected(X.astype(np.uint8),sh)
        out=[]
        for l in s.LAGS:
            a=slice(max(0,-l),T-max(0,l)); b=slice(max(0,l),T-max(0,-l))
            f=lambda Y:(Y[i][:,a]*Y[j][:,b]).sum()/M/(T-abs(l))/np.sqrt(X[i].mean()*X[j].mean())
            out.append(f(X)-f(J))
        acc=acc+np.array(out)/4
    n_=abs(s.LAGS)<=10; f_=abs(s.LAGS)>=50
    return acc[n_].argmax()-10, acc[n_].max()/acc[f_].std()
print('brute 0-1',brute(G,0,1),'2-3',brute(G,2,3))
# null false positive rate, independent units low rate
X=[(r.random((60,75,2000))<.004).astype(np.uint8) for _ in range(4)]
print('null peaks of 1770 @8 (2Hz~4Hz):',len(s.ccg_peaks(X,threads=2)[0]))
# rf p
cat=np.repeat(np.arange(81),45); N=r.poisson(.5,(len(cat),500)); p=s.rf_pvalues(N,cat,1); print('null p<.01',(p<.01).mean())
N[:, :50]+=r.poisson(1.5*np.exp(-((cat%9-4)**2+(cat//9-4)**2)/4)[:,None],(len(cat),50)); print('tuned',(s.rf_pvalues(N[:,:50],cat,1)<.01).mean())
xx,yy=np.meshgrid(range(9),range(9)); print('area',s.rf_area(np.exp(-((xx-4)**2+(yy-4)**2)/4)))
t=np.arange(200)/100
for tf in (1,2,4,8,15): print('mi',tf,s.modulation_index(5+5*np.sin(2*np.pi*tf*t),tf,100,1024),end=' ')
print(); st=np.array([.01,.05,1.2,2.04]); print('tfs',s.first_spike(st,np.array([0.,1.,2.]),.03,.25))
x=np.arange(1,26)*10.; print('fit',s.fit_exp(x,3*np.exp(-x/60)+.2))
print('null DS diag', s.ds(np.r_[[1,2,3],[-1,-2,-3]]))
E
timeout 170 $TMPDIR/v/bin/python -I $TMPDIR/t.py
```

**Agent calls Bash**

```bash
cat > $TMPDIR/h.py <<'E'
import numpy as np
from math import sqrt
S=dict(V1=-.357,LM=-.093,RL=-.059,AL=.152,PM=.327,AM=.441)
O=list(S)
D=np.array([[0,.58,.06,.52,.59,.63],[-.58,0,-.24,.01,.62,.59],[-.06,.24,0,.21,.87,.58],[-.52,-.01,-.21,0,.1,.5],[-.59,-.62,-.87,-.1,0,-.07],[-.63,-.59,-.58,-.5,.07,0]])
o=['V1','RL','LM','AL','PM','AM']
P=[(o[i],o[j]) for i in range(6) for j in range(i,6)]
x=np.array([S[b]-S[a] for a,b in P]);y=np.array([D[O.index(a),O.index(b)] for a,b in P])
k=np.array([a!=b for a,b in P])
from scipy.stats import pearsonr
print('21',pearsonr(x,y),'15',pearsonr(x[k],y[k])); m=D.mean(1);print('THS',m.max()-m.min())
# gaze, tolerance arithmetic
print(1.61/1.4, 13333/15713, 5871/7837)
E
timeout 60 $TMPDIR/v/bin/python -I $TMPDIR/h.py
```

```
peaks (array([0, 2]), array([1, 3]), array([4, 0]), array([132.20857239, 137.68548584]))
brute 0-1 (np.int64(4), np.float64(132.2085938143845)) 2-3 (np.int64(0), np.float64(137.68546098754166))
null peaks of 1770 @8 (2Hz~4Hz): 0
null p<.01 0.012
tuned 1.0
area 500.0
mi 1 9.428209456614772 mi 2 9.428209456614773 mi 4 9.428209456614772 mi 8 9.428209456614773 mi 15 9.42820945661477 
tfs 0.05
fit (np.float64(59.999999999999986), np.float64(7.413276945530988e-15))
null DS diag 0.0
```

```
21 PearsonRResult(statistic=np.float64(0.7941242986087735), pvalue=np.float64(1.7233734205569964e-05)) 15 PearsonRResult(statistic=np.float64(0.6512164734625292), pvalue=np.float64(0.008545267140067994))
THS 0.7716666666666667
1.1500000000000001 0.8485330617959651 0.7491387010335587
```

**Agent calls Bash**

```bash
grep -c '^- id:' siegle-2021.yaml; grep '^- id:' siegle-2021.yaml | tr '\n' ' '
```

```
41
- id: methods-sessions-passing-qc - id: survey-total-units - id: methods-probes-ccf - id: methods-area-targeting - id: ed1jk-units-per-experiment - id: fig1g-receptive-fields - id: fig2-sharp-peak-pairs - id: fig2d-v1-leads-lm-example - id: fig2-neighbour-offsets-across-mice - id: ed7a-offset-spread - id: ed7c-v1-leads-am-follows - id: ed7d-median-offset-vs-hierarchy - id: fig2f-directionality-vs-anatomy - id: ed7e-distance-does-not-explain - id: ed7fg-absent-in-spontaneous - id: ed8-total-hierarchy-score - id: fig3c-latency-hierarchy - id: ed9a-latency-pairs - id: fig3f-rf-size-hierarchy - id: ed9d-rf-size-pairs - id: fig3i-modulation-index-hierarchy - id: ed9e-modulation-index-pairs - id: ed9fg-intrinsic-timescale-not-correlated - id: fig3l-response-decay-timescale-hierarchy - id: ed9h-response-decay-pairs - id: fig3-unit-counts - id: ed9bc-spontaneous-latency - id: ed9ij-firing-rate-not-correlated - id: ed10b-layerwise-hierarchy - id: ed10b-layers - id: ed10ce-superficial-lead-deep - id: anatomical-hierarchy-order - id: fig4b-behaviour-performance - id: fig4e-behaviour-latency-hierarchy - id: fig4f-change-modulation-hierarchy - id: ed9k-cmi-hit-not-miss - id: ed9lmn-other-responses-not-correlated - id: fig4h-decoder-behaviour-hierarchy - id: ed9p-decoders-above-chance - id: link-unit-tables - id: methods-gaze-stability
```

**Agent**

# Verification report, round 1: Siegle, Jia et al. 2021

S = `survey_and_hierarchy.ipynb`, C = `cross_correlograms.ipynb`, B = `behaviour_tables.ipynb`. Numbers in brackets are cell indices.

Of the 41 claims in the claims file, I find 25 reproduced, 10 partially reproduced, 4 not reproduced and 2 blocked.

## A. Outcomes

The Methods' definitions decide, as the claims file says. CCG claims are read under (b), all non-noise units, where readings differ. Reading (b) is nearest to the paper's 2,089,890 possible pairs.

| Claim | Outcome | Reason |
|---|---|---|
| methods-sessions-passing-qc | reproduced | 58 sessions and 58 mice; genotypes 30/8/12/8, all exact (S[12]). |
| survey-total-units | reproduced | 99,844 non-noise units (S[14]). |
| methods-probes-ccf | reproduced | 332 probes, 284 mapped, 5.72 per mouse (S[16]). |
| methods-area-targeting | partially_reproduced | Reading (a): AM, V1, AL and RL are within tolerance. PM (62.1% against 72%) and LM (72.4% against 85%) are not (S[18]). Four of six meets the partial rule. |
| ed1jk-units-per-experiment | reproduced | 686 ± 145, 120 ± 48, 56 ± 30 and 6.1 ± 1.1 (S[20]). |
| fig1g-receptive-fields | partially_reproduced | Visual 0.609 is within. Hippocampus is 0.0161 pooled and 0.0173 per mouse, above the 0.0154 limit under all five seeds; chance is 0.01. The AllenSDK test gives 0.0137 and 0.0144, both within (S[22]). See B1. |
| fig2-sharp-peak-pairs | reproduced | Reading (b): 17,326 peaks of 2,116,259 pairs, 0.92% per mouse, all within (C[7]). Readings (a) and (c) miss. |
| fig2d-v1-leads-lm-example | reproduced | At least two mice match under every reading, three of 14 under (b) (C[9]). The test is lenient. |
| fig2-neighbour-offsets-across-mice | partially_reproduced | Four of five pairs agree under every reading. AL-PM is significant (p = 0.022 under (b)), where the paper has 0.081 (C[11]). |
| ed7a-offset-spread | partially_reproduced | The neighbour mean is 0.98 ms under (b), within. The SD is 4.22 to 4.63 ms, outside 3.5 to 3.9 under every reading (C[13]). |
| ed7c-v1-leads-am-follows | partially_reproduced | Seven of nine pairs are positive under every reading. V1-RL and PM-AM are negative (C[15]). |
| ed7d-median-offset-vs-hierarchy | reproduced | r = 0.78, p = 3e-5 under (b); significant under all readings (C[17]). |
| fig2f-directionality-vs-anatomy | reproduced | r = 0.795 (b) and 0.756 (c) are within 0.666 to 0.814. Reading (a), 0.823, is just outside (C[19]). |
| ed7e-distance-does-not-explain | blocked (metadata_insufficient) | The z coordinate copies y in every session file. I confirmed the same in probe files (see below). |
| ed7fg-absent-in-spontaneous | reproduced | p = 0.51, 0.23 and 0.98 with units chosen in the grey period (C[26]). The evidence is weak; see B6. |
| ed8-total-hierarchy-score | partially_reproduced | THS is 0.773 under (b), below the 0.801 limit, but lies between 0.15 and 1.54. It is 0.933 (a) and 0.869 (c), both within (C[22]). The criterion defines no partial; strictly under (b) it fails. |
| fig3c-latency-hierarchy | reproduced | r = 0.958, p = 0.00018 (S[33]). |
| ed9a-latency-pairs | partially_reproduced | One of 28 pairs disagrees, RL-AL (S[43]). |
| fig3f-rf-size-hierarchy | reproduced | r = 0.958, p = 0.00018 (S[35]). |
| ed9d-rf-size-pairs | partially_reproduced | Two pairs disagree, LM-AL and RL-AL (S[45]). |
| fig3i-modulation-index-hierarchy | reproduced | r = -0.953, p = 0.00026, LGN highest (S[37]). |
| ed9e-modulation-index-pairs | not_reproduced | Four pairs disagree, above the limit of two. The code's definitions give none (S[47]). |
| ed9fg-intrinsic-timescale-not-correlated | reproduced | r = -0.147, p = 0.73 (S[51]). See B7. |
| fig3l-response-decay-timescale-hierarchy | reproduced | r = 0.808, p = 0.015, within 0.774 to 0.946 (S[39]). |
| ed9h-response-decay-pairs | not_reproduced | Five pairs disagree. The code's window gives none (S[49]). |
| fig3-unit-counts | not_reproduced | 13,333 and 5,871 are both below tolerance. The code's definitions give 16,960 and 8,348, both within (S[31]). |
| ed9bc-spontaneous-latency | reproduced | Reading (a): p = 0.50 with hierarchy; r = -0.987 with firing rate (S[53]). |
| ed9ij-firing-rate-not-correlated | reproduced | r = -0.325, p = 0.43 (S[55]). |
| ed10b-layerwise-hierarchy | reproduced | 16 of 16 signs as expected (S[57]). |
| ed10b-layers | not_reproduced | All four differences have the stated sign and are significant. Only receptive field area (106 deg²) is within tolerance; latency 1.37 ms, MI 0.115 and decay 7.73 ms are not (S[59]). Partial needs two parts. |
| ed10ce-superficial-lead-deep | reproduced | DS is 0.33 (mean over areas) and 0.29 (pooled) under (b), positive under every reading (C[28]). |
| anatomical-hierarchy-order | reproduced | The scores give the stated order (B[6]). The bootstrap test was not run, and the notebook does not say so. |
| fig4b-behaviour-performance | blocked (data_missing) | No deposit of the 21 sessions is named (see below). |
| fig4e-behaviour-latency-hierarchy | reproduced | r = 0.917, p = 0.0013 (B[8]). |
| fig4f-change-modulation-hierarchy | reproduced | r = 0.828, p = 0.011; active is positive and above passive in 8 of 8 areas (B[10]). |
| ed9k-cmi-hit-not-miss | reproduced | Hit r = 0.853, p = 0.007; miss p = 0.197 (B[12]). |
| ed9lmn-other-responses-not-correlated | reproduced | Active p = 0.129, 0.568 and 0.801 (B[14]). |
| fig4h-decoder-behaviour-hierarchy | reproduced | r = 0.881, p = 0.004. The LGN interval, -0.047 to 0.017, includes zero, on three sessions (B[16]). |
| ed9p-decoders-above-chance | reproduced | All eight areas are above 0.5 under both readings; hierarchy p = 0.144 (B[18]). |
| link-unit-tables | partially_reproduced | All ids match and both timescales agree for 99.9% of units. Latency agrees for only 25.9% (S[27]). |
| methods-gaze-stability | partially_reproduced | On `raw` gaze the mean is within, but the maximum (15.96 radial, 15.06 per axis) exceeds 14.96. On `filtered` gaze both values are within under both readings (S[24]). The criterion defines no partial. |

**Blocked claims, checked on the archive**
- **ed7e:** I read the electrode tables of six probe files (three per dandiset) and one session file. In all seven, z equals y, so the probe files offer no way round. 000253 holds a different experiment. No part is testable as stated. The two-coordinate correlation in C[24] (r = 0.567, p = 0.007) is significant, so the block should not be read as support for the claim.
- **fig4b:** 000021, 000022 and 000253 do not hold these sessions. DANDI:000713 ("Allen Institute - Visual Behavior - Neuropixels", 81 subjects) looks related from its title. The paper does not name it, and I did not establish whether it contains the 21 sessions. No part is testable from the named data.

## B. Problems

1. **[affects a conclusion]** `session_metrics`, S[22], S[37], S[47], S[59]: the criteria for fig1g and fig3i name AllenSDK metrics (`p_value_rf`, `mod_idx_dg`) beside the Methods' description. The notebook treats the SDK versions only as variants.
   - fig1g becomes reproduced with the SDK test.
   - ed9e becomes partial with the SDK index alone, and reproduced with the full code set.
   - ed10b-layers becomes partial with the SDK index alone (MI 0.088).
   - The write-up should say these outcomes depend on the definition.
2. **[affects a conclusion]** S[29], S[31], S[49], S[59]: the misses in fig3-unit-counts, ed9h and ed10b-layers come from the Methods' windows. With the code's windows the first two are met and ed10b-layers has three of four parts. These are discrepancies between the paper's text and its code, not evidence against the findings. The choice of the Methods follows the claims file.
3. **[affects a conclusion]** C[1], C[22]: 26 mice are used, not the paper's 25, because the ids cannot be matched. The criterion allows this. Leaving out one mouse moves THS under (b) from 0.701 to 0.856, which crosses the 0.801 limit, so the ed8 miss is not robust. The same check is absent for AL-PM (p = 0.022, six mice) and for fig2f (0.795 against a limit of 0.814).
4. **[affects a conclusion]** S[24]: "frames with a valid ellipse fit" is equated with `raw_gaze_mapping` without evidence. The Methods describe NaN for failed fits and no blink filter, so the choice is reasonable. It still decides the outcome and should be stated as an assumption.
5. **[does not affect a conclusion]** `offsets(both=True)`, C[17], C[19]: entering within-area pairs in both directions forces the six diagonal DS values and medians to zero. Six of the 21 points are then fixed near the origin.
   - Without the diagonal, fig2f under (b) falls to r = 0.652 (I get p = 0.009 from the printed matrix).
   - Counting pairs once gives 0.809, still within tolerance.
   - The 15-pair result is not shown for ed7d.
   - Doubling also inflates n in the rank-sum tests of C[11], but the single-count variant agrees.
6. **[does not affect a conclusion]** C[26]: the absence in ed7fg rests on few between-area peaks (138, 227 and 87 across 15 area pairs and 26 mice). With grating-selected units, reading (a) is significant (r = 0.531, p = 0.013). The result is "not detected", with low power.
7. **[does not affect a conclusion]** S[51]: 8,844 of the 15,971 intrinsic timescales sit at the 1 ms fit bound, so the area means are not meaningful timescales. The absence holds without them (p = 0.82).
8. **[does not affect a conclusion]** S[33]: the latency correlation vanishes for dark flashes alone (r = -0.399, p = 0.33) and is 0.797 for light flashes alone. This should accompany the fig3c result.
9. **[does not affect a conclusion]** S[27]: the latency table is compared only with the 200 ms window. Layer codes above zero also fall on about 14,500 hippocampal units. That check passes only with depth above zero, a condition the criterion does not state.
10. **[does not affect a conclusion]** S[18]: all six rates fall below the paper's. If the paper's rates are counts out of 61, PM should be at least 41 of 58 and LM at least 49. The files give 36 and 42, so the three unreleased sessions cannot explain the gap. The notebook does not discuss this.
11. **[does not affect a conclusion]** S[0]: the fig4b block does not mention DANDI:000713.
12. **[does not affect a conclusion]** Claims file: fig4b-behaviour-performance has `data: dataset` but lists no dataset. In the passages I compared, I found no misreading of the paper.

**Helper functions tested on synthetic input, no fault found**
- `ccg_peaks` recovered planted lags of 4 ms and 0 ms and matched a brute-force calculation. It gave no false peaks in 1,770 independent pairs.
- `rf_pvalues` gave 1.2% below 0.01 on null data and detected all tuned units.
- `modulation_index`, `first_spike`, `fit_exp`, `rf_area` and `ds` behaved as expected.
- The printed DS matrix gives r = 0.794 and THS = 0.772, matching the notebook.

I found no train/test leakage: no decoder is trained here.

## C. What I could not check

- **The paper's code.** It was outside my materials, so I did not confirm that the notebook's descriptions of it are right (both-direction offsets, `autocorr2D`, the 1e-5 added to p, the hierarchy scores). Printing the cited lines would allow it.
- **Sensitivity to the 26th mouse.** Leave-one-out ranges for the peak counts, the five neighbour p-values, ed7a, ed7c and fig2f would show it.
- **Which gaze product the paper used.** The number of mice and frames dropped by each, with the distribution per mouse, would help.
- **Origin of the authors' latency table.** Agreement of `tfs_csv` with the 250 and 500 ms windows, and by flash colour, would help.
- **Power of the spontaneous test.** Peaks per area pair, and the grating correlation after subsampling to the same number of peaks, would show whether an effect was detectable.
- **ed7d without the diagonal.** The correlation over 15 pairs was not printed.
- **Raw spike data.** I did not re-run the notebook, so its outputs are taken as executed.

## End of run

23 turns, 63 minutes, $2.41 at API prices, result: success.
