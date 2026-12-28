# abramson-2023 · author-revise-1 · run 52137856187

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/abramson-2023/verifier-1-report.md; ls -la . entries/abramson-2023 transcripts/abramson-2023 paper questions; wc docs/protocol.md entries/abramson-2023/*
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9d2e9956-b341-4c90-b0c4-49c56b354559/tool-results/bfty1e73g.txt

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
<persisted-output>
Output too large (35.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9d2e9956-b341-4c90-b0c4-49c56b354559/tool-results/bew1g5e3u.txt

Preview (first 2KB):
Sun Dec 27 16:35:52 UTC 2026
## Verifier's report, round 1: Abramson et al. (2023), DRYAD:ngf1vhhxp

I read the notebook with its outputs, `treadmill.py`, the claims file and the paper. I ran helper functions on synthetic input and queried Dryad's API. I also read five of the authors' scripts at the commit the helper cites, to check the port. I did not download the dataset or re-run the notebook.

The readings are the 12 combinations named in the claims file. "acb" is the one adopted by its tie-break rule: closest to the paper's 444 and 235 cells.

### A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| fig1bc-session-types | partially_reproduced | All 15 deposited sessions have the expected type and 31 to 57 runs (cell 19). Three sessions have runs outside 31.5–53.9 cm/s (bk26-0401, bk33-0723, bk49-0210; 32 of 645 runs). The 9/9 split cannot be shown, because three BK49 sessions are not deposited. |
| cells-analysed | not_reproduced | No reading has all four counts in tolerance (cell 21). acb keeps 485 cells (285 + 200) of 760 recorded. The recorded total misses 930 ± 93 only because of missing data, so the "partial" clause fails too. The shortfall is not only missing data: the authors kept 347 fixed-distance cells in these same 15 sessions, against 285 here. |
| fig2-time-and-distance-cells | reproduced | Every reading gives at least 41 time and 39 distance cells by the p-value metric; acb gives 45 and 51 (cell 23). This is weak evidence, since the bar is two of each. |
| fig3a-fixed-distance-majority | partially_reproduced | acb gives 171/285 = 60.0%, just below the 60.3% limit (cell 25). Distance cells are the majority in all 12 readings, but only aca, bca and bcb are in tolerance. |
| fig3a-fixed-time-majority | reproduced
[... 2 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "transcripts/abramson-2023/verifier-1-report.md"
}
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md"
}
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

```
1	## Verifier's report, round 1: Abramson et al. (2023), DRYAD:ngf1vhhxp
2	
3	I read the notebook with its outputs, `treadmill.py`, the claims file and the paper. I ran helper functions on synthetic input and queried Dryad's API. I also read five of the authors' scripts at the commit the helper cites, to check the port. I did not download the dataset or re-run the notebook.
4	
5	The readings are the 12 combinations named in the claims file. "acb" is the one adopted by its tie-break rule: closest to the paper's 444 and 235 cells.
6	
7	### A. Outcomes
8	
9	| Claim | My outcome | Reason |
10	|---|---|---|
11	| fig1bc-session-types | partially_reproduced | All 15 deposited sessions have the expected type and 31 to 57 runs (cell 19). Three sessions have runs outside 31.5–53.9 cm/s (bk26-0401, bk33-0723, bk49-0210; 32 of 645 runs). The 9/9 split cannot be shown, because three BK49 sessions are not deposited. |
12	| cells-analysed | not_reproduced | No reading has all four counts in tolerance (cell 21). acb keeps 485 cells (285 + 200) of 760 recorded. The recorded total misses 930 ± 93 only because of missing data, so the "partial" clause fails too. The shortfall is not only missing data: the authors kept 347 fixed-distance cells in these same 15 sessions, against 285 here. |
13	| fig2-time-and-distance-cells | reproduced | Every reading gives at least 41 time and 39 distance cells by the p-value metric; acb gives 45 and 51 (cell 23). This is weak evidence, since the bar is two of each. |
14	| fig3a-fixed-distance-majority | partially_reproduced | acb gives 171/285 = 60.0%, just below the 60.3% limit (cell 25). Distance cells are the majority in all 12 readings, but only aca, bca and bcb are in tolerance. |
15	| fig3a-fixed-time-majority | reproduced | acb gives 129/200 = 64.5%. All readings give 63.3–68.8%, within 61.2–74.8% (cells 25, 26). |
16	| fig3a-type-depends-on-session | reproduced | acb gives χ² = 28.2, p = 1.1e-7. All readings have p < 0.001 in the right directi
[... 65 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la . entries/abramson-2023 transcripts/abramson-2023 paper questions attempts claims 2>&1 | head -120; wc entries/abramson-2023/*; git ls-files | grep -i abramson
```

```
.:
total 612
drwxr-xr-x  21 runner runner    4096 Dec 27 16:35 .
drwxr-xr-x   4 runner runner    4096 Dec 27 16:35 ..
crw-rw-rw-   1 nobody nogroup   1, 3 Dec 27 16:21 .bash_profile
crw-rw-rw-   1 nobody nogroup   1, 3 Dec 27 16:21 .bashrc
drwxr-xr-x   5 runner runner    4096 Dec 27 16:35 .claude
-rw-r--r--   1 runner runner       0 Dec 27 16:35 .env
-rw-r--r--   1 runner runner       0 Dec 27 16:35 .env.development
-rw-r--r--   1 runner runner       0 Dec 27 16:35 .env.development.local
-rw-r--r--   1 runner runner       0 Dec 27 16:35 .env.local
-rw-r--r--   1 runner runner       0 Dec 27 16:35 .env.production
-rw-r--r--   1 runner runner       0 Dec 27 16:35 .env.production.local
-rw-r--r--   1 runner runner       0 Dec 27 16:35 .env.test
-rw-r--r--   1 runner runner       0 Dec 27 16:35 .env.test.local
drwxr-xr-x  14 runner runner    4096 Dec 27 16:35 .git
crw-rw-rw-   1 nobody nogroup   1, 3 Dec 27 16:21 .gitconfig
drwxr-xr-x   4 runner runner    4096 Dec 27 16:30 .github
-rw-r--r--   1 runner runner    1147 Dec 27 16:30 .gitignore
-rw-r--r--   1 runner runner       0 Dec 27 16:35 .gitmodules
[... 124 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/abramson-2023-01.yaml
```

```
schema_version: 3
id: abramson-2023-01
datasets:
- archive: dryad
  id: ngf1vhhxp
  version: '288013'
  doi: 10.5061/dryad.ngf1vhhxp
  relation: primary
paper: doi:10.7554/elife.83930
date: '2026-12-27'
entry: abramson-2023
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 372 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/abramson-2023/treadmill.py
```

```
"""Loading and measures for DRYAD:ngf1vhhxp (Kraus et al. 2013 treadmill sessions), after Abramson et al. (2023).

Two procedures are implemented.

* The text procedure (`features`, `readings`): the paper's Methods, with the claims file's criterion
  "cells-analysed" for every parameter. 100 ms bins from treadmill start to 5 s after its stop (Methods,
  paragraphs 2 and 10), onset after at least 1 s of silence (Methods, paragraph 2), at least 10 valid runs
  and 0.5 Hz (Results, paragraph 4).
* The code procedure (`code_table`, `code_valid`): a port of NeuronFiringTimeVsDistance.m and AnalyzePopulation.m
  of https://github.com/derdikman/Abramson_code at commit CODE_COMMIT, including the behaviour the text does not
  describe.

Details the text leaves open and the code settles, taken from NeuronFiringTimeVsDistance.m: a spike at time t
falls in bin round(t / width) (bins are centred on multiples of the width, so the first is half as wide); the
runs are those of the `treadmill` table; the tuning curves of three speed groups are smoothed twice with
MATLAB's smoothdata "gaussian", the second time with a window of 100 bins.
The first of the two smoothings has MATLAB's automatic window, whose rule is not documented exactly. It is left
out (`first=1`), as the second, 100 bins wide, dominates it; the notebook shows what first windows of 10 and 50
bins would change.
"""
[... 451 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/abramson-2023.yaml | head -c 28000
```

```
# Claims for Abramson, Kraus, White, Hasselmo, Morris & Derdikman (2023), eLife 12:e83930,
# "Flexible coding of time or distance in hippocampal cells". Data in DRYAD:ngf1vhhxp.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-27, protocol as stated in docs/protocol.md. The dataset's files were not opened.
#
# Text read: the version of record, full text from PubMed Central (PMC10712950, JATS flattened),
# with its Methods and the legends of the figures and figure supplements. The equations and the
# published author response were read in eLife's own XML of version 2. The only supplementary file
# eLife lists is an MDAR checklist; the "supplementary Methods" the Results mention are the
# "Additional metrics" part of the Methods. No PDF or figure image was available, so numbers
# printed only inside figures (the counts by the FIT and p-value metrics, the per-animal counts,
# the TDI values) are not given here.
#
# Code read: https://github.com/derdikman/Abramson_code at commit
# 943dead3e093eea9c105ae83cebdd94b9011268c. It holds the MATLAB analysis of one session
# (NeuronFiringTimeVsDistance.m), the run over all sessions, the classification
# (AnalyzePopulation.m), the chi-square tests, the ROC, the shuffle and the firing-rate scripts,
# R scripts for the bar figures, and results files (.mat, .csv). The results files were not opened.
#
# Data the paper used: recordings of hippocampal (CA1) cells by Kraus et al. (2013), re-analysed.
[... 402 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/abramson-2023.yaml | tail -c +28001 | head -c 29000; ls -R executed | head -40; ls paper
```

```
te as in
    NeuronFiringTimeVsDistance.m (Spk.Avg), where the bins go from treadmill start to the run's last
    spike within the analysed period. Variants to show are the rate over the whole analysed period
    of each run, and the script as written, which intends the mean over runs but, through a loop
    index, takes the last run's value only.
- id: fig3b-roc-threshold
  statement: A CellType threshold of 0 best separates the two session types (maximum Youden index),
    classing 67% of cells as distance cells in fixed-distance sessions and 32% in fixed-time
    sessions.
  source: Results, paragraph 5; Figure 3b (the Results cite it as Figure 2d)
  quote: We found that the optimal threshold (maximum Youden index) for classification of a session
    based on the CellType metric, was 0. This threshold classifies 67% of the cells as Distance in
    the Distance sessions and only 32% on the Time sessions.
  depends_on:
  - cells-analysed
  - fig3a-fixed-distance-majority
  - fig3a-fixed-time-majority
  expected:
  - quantity: true positive rate at threshold 0 (distance cells in fixed-distance sessions)
    value: 67
[... 73 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/abramson-2023; cat README.md entry.yaml requirements.in; python3 - <<'E'
import json
nb=json.load(open('reproduce_abramson_2023.ipynb'))
s=''
for i,c in enumerate(nb['cells']):
    s+=f"\n#### [{i}] {c['cell_type']} id={c.get('id')} tags={c['metadata'].get('tags')}\n"+''.join(c['source'])+'\n'
import os
open(os.environ['TMPDIR']+'/nb.txt','w').write(s); print(len(s))
E
head -c 28000 $TMPDIR/nb.txt
```

```
<persisted-output>
Output too large (30.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9d2e9956-b341-4c90-b0c4-49c56b354559/tool-results/buw42l651.txt

Preview (first 2KB):
# Abramson, Kraus, White, Hasselmo, Morris & Derdikman (2023) from DRYAD:ngf1vhhxp

Tests the findings of [Abramson et al. (2023)](https://doi.org/10.7554/elife.83930) on
[doi:10.5061/dryad.ngf1vhhxp](https://doi.org/10.5061/dryad.ngf1vhhxp) (version id 288013), which holds 15 of the paper's 18 treadmill
sessions and 760 of its 930 cells.

| Claim | Outcome |
|---|---|
| Two session types, 31 to 57 runs, 35 to 49 cm/s | Partially reproduced |
| 679 of 930 cells analysed (444 and 235) | Not reproduced |
| There are time cells and distance cells | Reproduced |
| 67% distance cells in fixed-distance sessions | Partially reproduced (assumption) |
| 68% time cells in fixed-time sessions | Reproduced |
| Cell type depends on session type | Reproduced |
| The same by the FIT metric | Reproduced (assumption) |
| The same by the p-value metric | Reproduced |
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28001 $TMPDIR/nb.txt | head -c 29000
```

```
{(C0.p_tv < .05).mean():.1%}; 5% expected by chance")
fig, ax = plt.subplots(2, 2, figsize=(8, 5.5))
for j, (mask, p, title, col) in enumerate(((t, "p_sv", "Time cell", TIME), (d, "p_tv", "Distance cell", DIST))):
    c = C0[mask].sort_values(p).iloc[0]
    s = sessions[names.index(c.session)]
    T = s["treadmill"]
    pts = []
    for a, b, v in T[:, :3]:
        x = s["spikes"][c.cell]
        x = x[(x >= a) & (x <= b + tm.EXTRA)] - a
        o = tm.run_onset(x, 0.1)
        if o is not None and (ADOPTED[1] != "c" or o[0] * 0.1 <= b - a):
            pts.append((v, o[1]))
    v, on = np.array(pts).T
    for i, (x, y, xl, yl) in enumerate(((v, on * v, "speed (cm/s)", "onset distance (cm)"), (1 / v, on, "1/speed (s/cm)", "onset time (s)"))):
        k, q, r2, pv = tm.linfit(x, y)
        ax[i, j].plot(x, y, "o", ms=5, color=col)
        ax[i, j].plot(np.sort(x), k * np.sort(x) + q, color="#191919", lw=2)
        ax[i, j].set(xlabel=xl, ylabel=yl, ylim=(0, None), title=f"{title}, {c.session} cell {c.cell + 1}, p = {pv:.2g}" )
        print(f"{title} {c.session} cell {c.cell + 1}: {yl} on {xl}: slope {k:.3g}, R2 {r2:.2f}, p {pv:.2g}, n {len(x)}")
[... 421 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +57001 $TMPDIR/nb.txt; ls -la executed/* ; cat executed/*/*stamp* | head -30
```

```
in zip(ax, METRICS):
    for i, (k, col) in enumerate((("distance", DIST), ("time", TIME))):
        v = a.violinplot(o[m, k][3], [i], widths=.7, showextrema=False)
        v["bodies"][0].set(facecolor=col, alpha=.35)
        a.hlines(o[m, k][0], i - .3, i + .3, color="#191919", lw=2)
    a.axhline(0, color="#e7e7e7", zorder=0)
    a.set(xticks=[0, 1], xticklabels=["fixed distance", "fixed time"], title=m, ylim=(-1, 1))
ax[0].set_ylabel("TDI (line: actual, shape: shuffles)")
plt.tight_layout(); plt.show()
print("Shuffled TDI values lie within", round(min(v[3].min() for v in o.values()), 2), "to", round(max(v[3].max() for v in o.values()), 2))

#### [63] markdown id=c063 tags=None
**Result: not reproduced.** With runs cut at 16 s, no combination of the 12 selections, two ways of shuffling and two tests makes the six values significant, under any of the
five seeds, and none makes both CellType values significant. In the adopted reading time cells outnumber distance cells even in fixed-distance sessions (171 against 120, TDI -0.175; p = 0.703 by
session and 0.359 by cell, two-sided). The cut is what removes the effect: over whole runs without the 5 s after them, the same analysis gives 187 distance and 112 time cells. There,
and with the 5 s, all six values are significant one-sided when sessions are shuffled, and two-sided only when cells are. The authors' "16 s" table behaves in the same way, and
as shown above its fixed-distance runs were not cut at 16 s. The effect therefore holds in the analysis the authors' scripts ran and not in the one the paper describes.

#### [64] markdown id=c064 tags=None
## Summary
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
cd  head -c 27500 $TMPDIR/nb.txt | head -c 15000
```

```
#### [0] markdown id=c000 tags=None
# Reproducing Abramson et al. (2023) from DRYAD:ngf1vhhxp

**Paper.** Abramson S, Kraus BJ, White JA, Hasselmo ME, Morris G, Derdikman D (2023). Flexible coding of time or
distance in hippocampal cells. *eLife* 12:e83930. [doi:10.7554/elife.83930](https://doi.org/10.7554/elife.83930).
The claims file was written from the version of record (PubMed Central, PMC10712950).

**Dataset.** [doi:10.5061/dryad.ngf1vhhxp](https://doi.org/10.5061/dryad.ngf1vhhxp), Dryad version id 288013. The paper
cites no version. Dryad lists one version only, so it is the one pinned. The files are read where the registry stages
them; the SHA-256 of each is printed below and compared with Dryad's list.

**What the dataset holds.** 15 of the paper's 18 sessions (760 of its 930 cells): spike times, treadmill runs and tracking.
Three sessions of rat BK49 are not in it. Every claim is therefore tested on 15 sessions, seven of fixed distance and
eight of fixed time.

**Outside input, for reference only.** The paper's code repository, github.com/derdikman/Abramson_code at commit
943dead3e093eea9c105ae83cebdd94b9011268c, holds the scripts and the authors' per-cell results for all 18 sessions. They are
used to check the port of the scripts, to know the paper's counts in the 15 deposited sessions, and as reference values.
No outcome is computed from them.

[... 254 more lines not kept]
```

**Agent calls Bash**

```bash
cd  head -c 28200 $TMPDIR/nb.txt | tail -c +15001; ls -la executed/abramson-2023; cat executed/abramson-2023/result.json; ls /tmp/dryad/ngf1vhhxp/288013 | head -30; date -u
```

```
out.append((c[hi] - c[lo]) / (hi - lo))
    return np.array(out)


s = tm.load_session("bk41-0331")
P = tm.published("AnalyzedData_Onset+5sec_100msBins.mat")
P = P[P[:, 0] == tm.PAPER_SESSIONS.index(s["name"]) + 1]
T, hit, hit_null, posted, n = s["treadmill"], 0, 0, 0, 0
for c in [i for i in range(len(P)) if P[i, 29] > 0][:10]:
    times = [x[(x >= a) & (x < b + 5)] - a for x in [s["spikes"][c]] for a, b in T[:, :2]]
    times = [t if len(t) else np.array([0.1]) for t in times]
    g = tm.speed_groups(T[:, 2])[0]
    x = sum(np.bincount(tm.mround(times[r] / 0.1), minlength=500)[:500] for r in g) * 3 / len(T) / 0.1
    top = np.array([moving_mean_peaks(y, range(1, 61)).max(1) for y in moving_mean_peaks(x, range(1, 61))])
    n += 1
    hit += np.isclose(top, P[c, 29], rtol=1e-9).any()
    hit_null += np.isclose(top, P[c, 29] * 1.01, rtol=1e-9).any()
    posted += np.isclose(tm.group_curves(times, T[:, 2], 0.1)[0][0].max(), P[c, 29], rtol=0.02)
print(f"Peak rate of the slow runs, {n} cells of {s['name']}: two successive moving means (some windows up to 6 s) give the")
print(f"authors' value exactly in {hit} (a value 1% higher: {hit_null}); the posted script's Gaussian of 100 bins comes within 2% in {posted}")
[... 199 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import json
nb=json.load(open('executed/abramson-2023/reproduce_abramson_2023.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']=='code':
        o=''
        for x in c['outputs']:
            o+=''.join(x.get('text',[])) if 'text' in x else ('[err]' if x['output_type']=='error' else '[img]')
        print(f"#### [{i}] {c['metadata'].get('tags')}\n{o[:6000]}")
E
```

```
<persisted-output>
Output too large (59.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9d2e9956-b341-4c90-b0c4-49c56b354559/tool-results/bx1p34ov2.txt

Preview (first 2KB):
#### [1] None
15 sessions, 760 cells, loaded and measured in 13 s

#### [3] ['sanity']
Files Dryad lists for version 288013 and the SHA-256 of the copy read:
  bk26-0323.mat        969c0d3d96c1d941e03190cafa7e58ca17241ec994615063c4ec18fd1b5b137d  matches: True
  bk26-0326.mat        3ab544e477d30a63f4a3af8192e898cb6deea935e40a01ec20a6d44cb19c92f3  matches: True
  bk26-0401.mat        2d684b32b1e86e206f2efb1aca194d8fed5af40f3dc38f3aea49d6116ec8c4a6  matches: True
  bk33-0723.mat        a076f66dd29a84e01f1470d6c095eb7758dd10e3f4f6265bf75f3cf06ee71d19  matches: True
  bk35-0827.mat        8f260f25be2e52a6e75f7223416e4ab3762056e25a76adb73b6a6e014992f0dc  matches: True
  bk35-0831.mat        68f4f7aaf6d85d81860c061142f25df9a2cfd4b4174671e4bb4157e145a3ef83  matches: True
  bk35-0902.mat        b921e986284600e1a20c30ee8682c94528d0bc3fd18e2bc55d9143ac0df4e40c  matches: True
  bk41-0317.mat        b3c23ff47b8524f8afa0563748a4f672bc7729dea502b1198983db27c0570fd8  matches: True
  bk41-0325.mat        b699145f8fc112f7e465f780ff25c27625d6fb996f2509f345e201fedcaefbc5  matches: True
  bk41-0331.mat        76695736b235d6296baae4047debe3c6c862bd66f3ab601a4b4c86e4ba7c5549  matches: True
  bk41-0406.mat        310af36eb7f268009ea409db9e510cfdf7cf217dc2c06e109ef30d91131d15ba  matches: True
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "verifications" -A45 attempts/alonso-2020-01.yaml | head -90; grep -n "verification" -A60 schemas/*attempt* | head -150; ls questions | head; ls questions/*.yaml | head -3 | xargs head -30
```

```
445:verifications:
446-- date: '2026-11-28'
447-  kind: agent
448-  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
449-  reviewed: 'Round 1: the three executed notebooks with the conclusion cells and the summaries removed, the helper
450-    module and the claims file, with the paper''s full text under paper/. The verifier checked the archive through
451-    Dryad''s API (version 94811 is the only version; one zip of 99,026 bytes whose MD5 matches the one the notebook
452-    checks) and ran bursts, burst_stats, classify_cell, triphasic, cycle_largest_isi, shares and spike_shapes on
453-    synthetic spike trains and voltage traces. It found no place where the claims file misreads the paper. Its other
454-    points, answered in the responses or here: continuous irregular spiking with no gap over 200 ms is labelled
455-    other (kept; it does not decide an outcome, as every claim that meets it needs another class); the 0 mV threshold
456-    promised in the helper''s docstring is now computed (spike-threshold-variant cell: 22 of 76 runs change class,
457-    as some cells peak below 0 mV); the ramp update is described the same way in the helper and the ramps notebook
458-    (every 20 steps); KNMLBC read as KMNLBC stays a stated assumption; which 36 of the 38 models the paper used
459-    cannot be told from the files (finding 3).'
460-  results:
461-  - claim: deposit-models
462-    agrees: true
463-    outcome: not_reproduced
464-    reason: 'Cell 12: 3 of 38 models are within tolerance, against the 30 needed. The 0.20 variant gives 0 of 38,
[... 272 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/out.py <<'E'
import json,sys
nb=json.load(open('executed/abramson-2023/reproduce_abramson_2023.ipynb'))
want=set(map(int,sys.argv[1:]))
for i,c in enumerate(nb['cells']):
    if c['cell_type']=='code' and i in want:
        o=''
        for x in c['outputs']:
            o+=''.join(x.get('text',[])) if 'text' in x else ('[err]' if x['output_type']=='error' else '[img]')
        print(f"#### [{i}] {c['metadata'].get('tags')}\n{o}")
E
python3 $TMPDIR/out.py 13 14 15 16 22 28
```

```
#### [13] ['sanity']
100 ms bins: 334 cells with onsets in both; share of cells that agree: {'share of valid runs': 1.0, 'mean onset': 1.0, 'p of distance on speed': 1.0, 'p of time on 1/speed': 1.0, 'A of CellType': 1.0, 'B of CellType': 1.0, 'peak rate, slow runs': 0.0}
   cells kept: 319 (authors' table 546); by CellType [[118, 68], [37, 96]] authors' [[229, 118], [68, 131]]
200 ms bins, as the posted script sets: 314 cells with onsets in both; share of cells that agree: {'share of valid runs': 0.844, 'mean onset': 0.048, 'p of distance on speed': 0.124, 'p of time on 1/speed': 0.102, 'A of CellType': 0.051, 'B of CellType': 0.051, 'peak rate, slow runs': 0.0}
   cells kept: 299 (authors' table 546); by CellType [[103, 59], [42, 95]] authors' [[229, 118], [68, 131]]

What a first, automatic smoothing of 10 or 50 bins (left out here) would change in the text procedure:
  first window 10: cells kept under reading (2b) 326 -> 325; median change of maximum rate -0.003
  first window 50: cells kept under reading (2b) 326 -> 312; median change of maximum rate -0.060

#### [14] ['finding-smoothing']
Peak rate of the slow runs, 10 cells of bk41-0331: two successive moving means (some windows up to 6 s) give the
authors' value exactly in 8 (a value 1% higher: 0); the posted script's Gaussian of 100 bins comes within 2% in 0

#### [15] ['finding-silent-runs']
Authors' cells: 546; onsets used 23229, of which from a spike 17884; invented 23.0%; cells with fewer than 10 real onsets: 44
Distance cells among the 502 cells with 10 real onsets, with and without the invented ones:
  fixed-distance sessions: 66.7% -> 56.2% of 306
  fixed-time sessions: 33.2% -> 34.7% of 196
  (all the authors' cells of fixed-distance sessions, with them: 66.0% of 347)
[... 99 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 $TMPDIR/out.py 33 36 42 45 48 50 53 55 58
```

```
#### [33] ['claim:fig3a-type-depends-on-session']
reading  FD distance  FD time  FT distance  FT time chi2       p    outcome
    aaa          131      109           57      100 12.7 3.6e-04 reproduced
    aab          132      110           58      103 13.3 2.6e-04 reproduced
    aba          108       80           43       95 22.1 2.6e-06 reproduced
    abb          109       81           45       98 22.0 2.7e-06 reproduced
    aca          168      109           70      124 27.5 1.5e-07 reproduced
    acb          171      114           71      129 28.2 1.1e-07 reproduced
    baa          105       85           45       88 14.4 1.4e-04 reproduced
    bab          106       86           46       91 15.1 1.0e-04 reproduced
    bba          108       80           43       95 22.1 2.6e-06 reproduced
    bbb          109       81           45       98 22.0 2.7e-06 reproduced
    bca          136       85           62      107 23.7 1.1e-06 reproduced
    bcb          138       90           63      112 23.8 1.1e-06 reproduced

The paper's four counts give chi2 = 75.1
Variant, sessions as the unit: Mann-Whitney on the share of distance cells per session, p = 0.152

#### [36] ['claim:figs1-fit-metric']
[[distance, time] in fixed-distance, [distance, time] in fixed-time sessions]; (1) threshold 0.5 or 0.75, (2) outliers kept or removed
[... 176 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 $TMPDIR/out.py 61 62 | cut -c1-420; grep -n -i -B2 -A8 "match units\|CellType =\|Equation 3" paper/*.txt | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n 425,520p <(python3 -c "print(open('schemas/attempt.schema.json').read())" 2>/dev/null || cat schemas/*attempt*); cd $TMPDIR; curl -sS -m 40 -o old.m -w "%{http_code}\n" https://raw.githubusercontent.com/derdikman/Abramson_code/a70d30f/NeuronFiringTimeVsDistance.m; grep -n -i "smoothdata" old.m; for f in NeuronFiringTimeVsDistance AnalyzePopulation; do curl -sS -m 40 -o $f.m https://raw.githubusercontent.com/derdikman/Abramson_code/943dead3e093eea9c105ae83cebdd94b9011268c/$f.m; done; grep -n -i smoothdata Neuron*.m
```

Result: the fetched text is not kept.

**Agent**

The verifier gave the same outcome as mine on all 16 claims, so this round adds the outputs it asked for and tightens the wording. I'll prototype the new analyses before changing the notebook.

**Agent calls Bash**

```bash
cd  git status --short | head; ls executed/abramson-2023/.venv/bin | grep -i pyth
curl -sS -m 30 "https://api.github.com/repos/derdikman/Abramson_code/compare/a70d30f...943dead" | python3 -c "
import json,sys; d=json.load(sys.stdin); print(d.get('status'),d.get('ahead_by'),d.get('behind_by'),d.get('base_commit',{}).get('sha'),d.get('base_commit',{}).get('commit',{}).get('committer'))"
cat > $TMPDIR/proto.py <<'E'
import sys; sys.path.insert(0,'entries/abramson-2023')
import numpy as np, pandas as pd, treadmill as tm, zlib
from concurrent.futures import ProcessPoolExecutor
from functools import partial
if __name__=='__main__':
    pool=ProcessPoolExecutor(4); names=tm.available(); S=list(pool.map(tm.load_session,names))
    num={n:i+1 for i,n in enumerate(tm.PAPER_SESSIONS)}
    F=pd.DataFrame(sum(pool.map(tm.features,S),[]))
    pa=tm.published("AnalyzedData_Onset+5sec_100msBins.mat"); pub=np.vstack([pa[pa[:,0]==num[n]] for n in names]); V=tm.code_valid(pub)
    P=np.vstack(list(pool.map(partial(tm.code_table,width=0.1),S,[num[n] for n in names])))
    both=(P[:,3]>0)&(pub[:,3]>0)
    for c in (6,7): 
        ok=np.isclose(P[both,c],pub[both,c],rtol=1e-3,atol=1e-3); print('col',c,ok.mean(),both.sum(), np.c_[P[both,c],pub[both,c]][~ok][:5])
    C0=tm.readings(F,'a','c','b'); inn=F.set_index(['session','cell']).index.isin(C0.set_index(['session','cell']).index)
    for ty in ('distance','time'):
        q=V&~inn&(F.stype==ty).to_numpy(); g=F[q]
        print(ty,'dropped',q.sum(),'mean peak <.5',(g.mean_peak_rate<.5).sum(),'valid<10',(g.valid<10).sum(),'valid>=10 on<10',((g.valid>=10)&(g.valid_on<10)).sum())
        q=inn&~V&(F.stype==ty).to_numpy(); r=pub[q]
        print('  gained',q.sum(),'no onset',(r[:,3]<=.1).sum(),'mean<=1',(( r[:,3]>.1)&(r[:,9]<=1)).sum(),'rate',((r[:,3]>.1)&((r[:,27:30].max(1)>=15)|(r[:,27:30].max(1)<=.5))).sum())
    # onset 2x2
    acc=[]
    for s in S:
        R=pub[pub[:,0]==num[s['name']]]; v=tm.code_valid(R); T=s['treadmill']; pd_=tm.code_classes(R)['celltype'][1]
        for c in np.flatnonzero(v):
            x=s['spikes'][c]; tt=[x[(x>=a)&(x<b+5)]-a for a,b in T[:,:2]]; row={'stype':tm.session_type(s),'pub':pd_[c]}
            for win in (True,False):
                for inv in (True,False):
                    r=[tm.run_onset(t if len(t) or not inv else np.array([.1]),.1,win) for t in tt]
                    ok=np.array([y is not None for y in r]); row['n%d%d'%(win,inv)]=ok.sum()
                    row['%d%d'%(win,inv)]=tm.cell_stats(np.array([y[1] for y in r if y]),T[ok,2])['celltype']<0 if ok.sum()>2 else np.nan
            acc.append(row)
    A=pd.DataFrame(acc); B=A[A.n00>=10]; print('pub agrees',(A.pub==A['11']).mean()); print(B.groupby('stype')[['pub','11','10','01','00']].agg(lambda x:x.astype(float).mean()),B.stype.value_counts())
    # roc bootstrap
    ct=C0.celltype.to_numpy(); fd=(C0.stype=='distance').to_numpy(); thr,_,_=tm.roc(C0); I=(ct[:,None]<thr[None]).astype(float)
    sn,ix=np.unique(C0.session,return_inverse=True); sfd=np.array([fd[ix==i][0] for i in range(len(sn))]); K=np.array([I[ix==i].sum(0) for i in range(len(sn))]); N=np.bincount(ix)
    for k in (0,1000,2000,3000,4000):
        rng=np.random.default_rng(zlib.crc32(b"abramson-2023/fig3b-roc-threshold")+k)
        for by in ('cell','session'):
            Y=0
            for g,sg in ((fd,1),(~fd,-1)):
                if by=='cell': W=rng.multinomial(g.sum(),np.ones(g.sum())/g.sum(),2000); Y=Y+sg*(W@I[g])/g.sum()
                else:
                    h=sfd if sg==1 else ~sfd; W=rng.multinomial(h.sum(),np.ones(h.sum())/h.sum(),2000); Y=Y+sg*(W@K[h])/(W@N[h])[:,None]
            b=thr[Y.argmax(1)]; print(k,by,np.percentile(b,[2.5,50,97.5]),(np.abs(b)<.015).mean(),(Y[:,100]>=.9*Y.max(1)).mean())
    # scale
    t,d=tm.classify(C0,'celltype')
    for f in (1,1.5,2,3,10):
        a,b=C0.max_rate.to_numpy()[t],C0.max_rate.to_numpy()[d]*f; print(f,tm.kstest2(tm.hist10(a),tm.hist10(b)),tm.kstest2(a,b))
    print([ (k/10,round(tm.kstest2(np.arange(10.),np.arange(10.)+k)[1],3)) for k in range(1,8)])
    G=pd.DataFrame(sum(pool.map(partial(tm.features,width=.5),S),[])); H=G.assign(mean_peak_rate=9.)
    for r in tm.READINGS[:6]:
        for X in (G,H): C=tm.readings(X,*r); tb=tm.table(C,*tm.classify(C,'celltype')); print(r,len(C),tb.tolist(),tm.association(tb))
    pool.shutdown()
E
time executed/abramson-2023/.venv/bin/python $TMPDIR/proto.py
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd  grep -n -i "isoutlier\|rmoutlier\|polyfit\|fitlm\|regress" $TMPDIR/NeuronFiringTimeVsDistance.m; n=$(grep -n -i isoutlier $TMPDIR/NeuronFiringTimeVsDistance.m | head -1 | cut -d: -f1); sed -n "$((n-12)),$((n+45))p" $TMPDIR/NeuronFiringTimeVsDistance.m
cat > $TMPDIR/g.py <<'E'
import sys; sys.path.insert(0,'entries/abramson-2023')
import numpy as np, treadmill as tm
from scipy import stats
import itertools
def gesd(x,kf,alpha=.05,stop=False):
    x=np.asarray(x,float); n=len(x); keep=np.ones(n,bool); order=[]; last=0
    for i in range(1,kf(n)+1):
        idx=np.flatnonzero(keep); sd=x[idx].std(ddof=1)
        if not sd>0: break
        dev=np.abs(x[idx]-x[idx].mean()); j=idx[np.argmax(dev)]
        t=stats.t.ppf(1-alpha/(2*(n-i+1)),n-i-1)
        if dev.max()/sd>(n-i)*t/np.sqrt((n-i-1+t*t)*(n-i+1)): last=i
        elif stop: break
        order.append(j); keep[j]=False
    k=np.ones(n,bool); k[order[:last]]=False; return k
P=tm.published("AnalyzedData_Onset+5sec_100msBins.mat"); 
sess=[tm.load_session(n) for n in tm.available()]
data=[]
for s in sess:
    R=P[P[:,0]==tm.PAPER_SESSIONS.index(s['name'])+1]; T=s['treadmill']
    for c in np.flatnonzero(R[:,3]>0):
        x=s['spikes'][c]; tt=[x[(x>=a)&(x<b+5)]-a for a,b in T[:,:2]]
        r=[tm.run_onset(t if len(t) else np.array([.1]),.1,True) for t in tt]; ok=np.array([y is not None for y in r])
        on=np.array([y[1] for y in r if y]); v=T[ok,2]
        if ok.sum()<10 or not np.isclose(on.mean(),R[c,9],atol=1e-3): continue
        data.append((s['name'],c,on,v,R[c,6],R[c,7]))
print('cells',len(data))
for nm,kf,st in (('ceil',lambda n:int(np.ceil(.1*n)),0),('floor',lambda n:int(.1*n),0),('round',lambda n:int(.1*n+.5),0),('ceil stop',lambda n:int(np.ceil(.1*n)),1),('floor+1',lambda n:int(.1*n)+1,0),('none',lambda n:0,0)):
    good=0;bad=[]
    for s,c,on,v,m,k in data:
        o=gesd(on*v,kf,stop=bool(st)); g=np.isclose(tm.linfit(v[o],(on*v)[o])[0],m,atol=1e-3,rtol=1e-3) and np.isclose(tm.linfit(1/v[o],on[o])[0],k,atol=1e-2,rtol=1e-3)
        good+=g; 
        if not g: bad.append((s,c,len(on),int((~o).sum())))
    print(nm,good,bad[:14])
E
time executed/abramson-2023/.venv/bin/python $TMPDIR/g.py
```

```
581:        else    % Collect only the points with the valid Onset for the linear regression
644:            O = ~isoutlier(Distance,'gesd'); % Non outlier elements of Distance
645:            [fitDistTime,S] = polyfit(Time(O),Distance(O) ,1); % Linear regression between the Distance at the OnSet and its time
648:            mdlS_T = fitlm(Time,Distance);
650:            [fitTimeRVel,S] = polyfit(1./V(O),Time(O),1); % Linear regression between the OnSet time and 1/velocity
662:            mdlRV_T = fitlm(Time,1./V);
663:            mdlT_RV = fitlm(1./V,Time);
666:            m = mdlT_RV.Coefficients.Estimate(2); % regression coefficient
667:            m0 = mdlT_RV.Coefficients.Estimate(1); % regression constant
675:            [fitDistVel,S] = polyfit(V(O),Distance(O),1); % Linear regression between the OnSet distance and the velocity
686:            mdlS_V = fitlm(V,Distance);
689:            m = mdlS_V.Coefficients.Estimate(2); % regression coefficient
690:            m0 = mdlS_V.Coefficients.Estimate(1); % regression constant
697:            % Sort the residual errors by runs order and make a linear regression
700:            [fitTimeE,~] = polyfit(Rx,TimeResid,1); % Linear regression between the Run (corresponding to velocity) and the onset time
701:            [TimeE_fit,] = polyval(fitTimeE,Rx,S); %Regression error evaluation
702:            [fitDistanceE,~] = polyfit(Rx,DistanceResid,1); % Linear regression between the Run (corresponding to velocity) and the onset time
703:            [DistanceE_fit,] = polyval(fitDistanceE,Rx,S); %Regression error evaluation
712:            mdlTimeErr = fitlm(TimeResid,Rx);
713:            mdlDistanceErr = fitlm(DistanceResid,Rx);
[... 75 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/g.py'; s=open(p).read(); s=s[:s.index("for nm,kf,st in")]
s+='''
ce=lambda n:int(np.ceil(.1*n)); cnt=0
def fit(o,on,v): return tm.linfit(v[o],(on*v)[o])[0], tm.linfit(1/v[o],on[o])[0]
for s,c,on,v,m,k in data:
    o=gesd(on*v,ce); 
    if np.isclose(fit(o,on,v)[0],m,atol=1e-3,rtol=1e-3): continue
    d=on*v; n=len(on); z=(d-d.mean())/d.std(ddof=1); order=np.argsort(-np.abs(z)); found=[]
    for q in range(0,4):
        for rm in itertools.combinations(range(n),q):
            o2=np.ones(n,bool); o2[list(rm)]=False
            a=np.linalg.lstsq(np.c_[v[o2]-v[o2].mean()],d[o2]-d[o2].mean(),rcond=None)[0][0] if 0 else ((v[o2]-v[o2].mean())@(d[o2]-d[o2].mean()))/((v[o2]-v[o2].mean())**2).sum()
            if abs(a-m)<1e-6*max(1,abs(m)): found.append(rm)
        if found: break
    print(s,c,n,'ours',np.flatnonzero(~o),np.round(np.sort(z)[-4:],2),'theirs',found[:2],[np.round(z[list(f)],2) for f in found[:1]]); cnt+=1
    if cnt>14: break
'''
open(os.environ['TMPDIR']+'/g2.py','w').write(s)
E
time timeout 100 executed/abramson-2023/.venv/bin/python -u $TMPDIR/g2.py
```

```
cells 594
bk26-0323 5 41 ours [ 1  2 14 28 40] [2.52 2.55 2.55 2.81] theirs [] []
bk26-0323 16 41 ours [ 4  5 10 39 40] [0.25 0.31 4.15 4.45] theirs [] []
bk26-0323 28 41 ours [14 17 28 33 34] [2.37 2.47 2.55 2.63] theirs [] []
bk26-0323 30 41 ours [ 1 14 19 33 34] [2.12 2.14 2.28 2.29] theirs [] []
bk26-0326 22 46 ours [13 24 27 35 40] [2.81 2.89 3.01 3.11] theirs [] []
bk26-0326 33 45 ours [ 2 28 31 36 39] [1.77 3.04 3.06 3.25] theirs [] []
bk26-0326 35 46 ours [12 14 20 23 39] [2.41 2.63 2.65 2.89] theirs [] []
bk26-0326 37 46 ours [13 17 22 27 28] [2.39 2.41 2.43 2.44] theirs [] []
bk26-0326 42 46 ours [ 0  5 11 14 33] [1.38 2.56 3.72 3.81] theirs [] []
bk26-0326 57 45 ours [ 4  7 19 27 28] [2.84 2.87 3.   3.03] theirs [] []
bk26-0401 6 36 ours [ 1 14 25 26] [2.03 2.19 2.38 2.51] theirs [] []
bk26-0401 7 36 ours [14 17 18 30] [1.68 1.76 1.88 4.47] theirs [] []
bk26-0401 30 36 ours [ 4 12 19 21] [2.34 2.39 2.4  2.48] theirs [] []
bk26-0401 73 36 ours [20 22 23 30] [2.2  2.26 2.3  2.3 ] theirs [] []
bk33-0723 7 38 ours [ 6 11 15 19] [2.29 2.34 2.42 2.47] theirs [] []

real	0m26.550s
user	0m26.829s
sys	0m0.362s
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/g.py'; s=open(p).read(); s=s[:s.index("for nm,kf,st in")]
s+='''
import collections
ce=lambda n:int(np.ceil(.1*n)); H=collections.Counter(); ex=[]
for s,c,on,v,m,k in data:
    d=on*v; n=len(on); keep=np.ones(n,bool); hit=None
    sl=lambda a:np.isclose(tm.linfit(v[a],d[a])[0],m,atol=1e-3,rtol=1e-3) and np.isclose(tm.linfit(1/v[a],on[a])[0],k,atol=1e-3,rtol=1e-3)
    ours=int((~gesd(d,ce)).sum())
    seq=[keep.copy()]
    for i in range(12):
        idx=np.flatnonzero(keep); keep[idx[np.argmax(np.abs(d[idx]-d[idx].mean()))]]=False; seq.append(keep.copy())
    hits=[i for i,a in enumerate(seq) if sl(a)]
    lab=hits[0] if hits else None
    H['same' if ours in hits else ('ours=cap' if ours==ce(n) else 'ours<cap'), 'theirs-cap' if lab is not None and ours not in hits else '', (lab-ce(n)) if lab is not None and ours not in hits else (None if ours not in hits else 0)]+=1
    if ours not in hits: ex.append((s,c,n,ours,lab,np.isclose(tm.linfit(v[seq[ours]],d[seq[ours]])[0],m,atol=1e-3,rtol=1e-3), round(tm.linfit(1/v[seq[ours]],on[seq[ours]])[0],3),round(k,3)))
print(H); print(*ex[:25],sep="\\n")
'''
open(os.environ['TMPDIR']+'/g3.py','w').write(s)
E
time timeout 100 executed/abramson-2023/.venv/bin/python -u $TMPDIR/g3.py
```

```
cells 594
Counter({('same', '', 0): 539, ('ours=cap', 'theirs-cap', 1): 36, ('ours<cap', 'theirs-cap', -3): 7, ('ours<cap', 'theirs-cap', 1): 5, ('ours=cap', 'theirs-cap', 2): 3, ('ours=cap', 'theirs-cap', 3): 3, ('ours<cap', 'theirs-cap', 0): 1})
('bk26-0323', np.int64(3), 41, 1, 2, np.True_, nan, np.float64(0.0))
('bk26-0323', np.int64(4), 41, 1, 2, np.True_, nan, np.float64(0.0))
('bk26-0323', np.int64(5), 41, 5, 6, np.False_, np.float64(174.274), np.float64(0.0))
('bk26-0323', np.int64(9), 41, 1, 2, np.True_, nan, np.float64(0.0))
('bk26-0323', np.int64(16), 41, 5, 6, np.False_, np.float64(24.721), np.float64(21.387))
('bk26-0323', np.int64(28), 41, 5, 6, np.False_, np.float64(255.201), np.float64(25.028))
('bk26-0323', np.int64(30), 41, 5, 6, np.False_, np.float64(63.049), np.float64(-114.416))
('bk26-0323', np.int64(34), 41, 1, 2, np.True_, nan, np.float64(0.0))
('bk26-0323', np.int64(52), 41, 1, 2, np.True_, nan, np.float64(0.0))
('bk26-0323', np.int64(54), 41, 1, 2, np.True_, nan, np.float64(0.0))
('bk26-0323', np.int64(58), 41, 1, 2, np.True_, nan, np.float64(0.0))
('bk26-0326', np.int64(22), 46, 5, 7, np.False_, np.float64(-101.483), np.float64(0.0))
('bk26-0326', np.int64(33), 45, 5, 6, np.False_, np.float64(75.667), np.float64(-4.909))
('bk26-0326', np.int64(35), 46, 5, 6, np.False_, np.float64(158.307), np.float64(-34.406))
('bk26-0326', np.int64(37), 46, 5, 6, np.False_, np.float64(-28.756), np.float64(-216.909))
('bk26-0326', np.int64(42), 46, 5, 6, np.False_, np.float64(-182.367), np.float64(-133.134))
('bk26-0326', np.int64(57), 45, 5, 6, np.False_, np.float64(23.801), np.float64(2.649))
('bk26-0401', np.int64(6), 36, 4, 5, np.False_, np.float64(471.703), np.float64(301.726))
[... 11 more lines not kept]
```

**Agent**

The cause is clear. The authors' slopes match when more outliers are allowed than my cap of 10% of runs, so the port's cap looks too low. I'll find the cap that reproduces their table.

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/g.py'; s=open(p).read(); s=s[:s.index("for nm,kf,st in")]
s+='''
z=lambda a:0.0 if np.isnan(a) else a
def ok(o,on,v,m,k): return np.isclose(z(tm.linfit(v[o],(on*v)[o])[0]),m,atol=1e-3,rtol=1e-3) and np.isclose(z(tm.linfit(1/v[o],on[o])[0]),k,atol=1e-3,rtol=1e-3)
C=lambda f,a=0:(lambda n:int(np.ceil(f*n-1e-9))+a)
for nm,kf in (("ceil .1",C(.1)),("+1",C(.1,1)),("+2",C(.1,2)),("+3",C(.1,3)),("+4",C(.1,4)),("+6",C(.1,6)),("ceil .15",C(.15)),("ceil .2",C(.2)),("ceil .25",C(.25)),("ceil .3",C(.3)),("ceil .5",C(.5)),("floor .5",lambda n:n//2)):
    bad=[]
    for s,c,on,v,m,k in data:
        o=gesd(on*v,kf)
        if not ok(o,on,v,m,k): bad.append((s,int(c),len(on),int((~o).sum())))
    print(nm,len(data)-len(bad),"of",len(data),bad[:6])
'''
open(os.environ['TMPDIR']+'/g4.py','w').write(s)
E
timeout 170 executed/abramson-2023/.venv/bin/python -u $TMPDIR/g4.py; date -u
```

```
cells 594
ceil .1 556 of 594 [('bk26-0323', 5, 41, 5), ('bk26-0323', 16, 41, 5), ('bk26-0323', 28, 41, 5), ('bk26-0323', 30, 41, 5), ('bk26-0326', 22, 46, 5), ('bk26-0326', 33, 45, 5)]
+1 535 of 594 [('bk26-0323', 27, 41, 6), ('bk26-0323', 45, 41, 6), ('bk26-0323', 48, 41, 6), ('bk26-0323', 57, 41, 6), ('bk26-0323', 62, 41, 6), ('bk26-0323', 68, 41, 6)]
+2 496 of 594 [('bk26-0323', 16, 41, 7), ('bk26-0323', 27, 41, 6), ('bk26-0323', 28, 41, 7), ('bk26-0323', 30, 41, 7), ('bk26-0323', 45, 41, 7), ('bk26-0323', 48, 41, 7)]
+3 475 of 594 [('bk26-0323', 1, 41, 8), ('bk26-0323', 11, 41, 8), ('bk26-0323', 12, 41, 8), ('bk26-0323', 16, 41, 7), ('bk26-0323', 27, 41, 6), ('bk26-0323', 28, 41, 8)]
+4 462 of 594 [('bk26-0323', 1, 41, 9), ('bk26-0323', 11, 41, 9), ('bk26-0323', 12, 41, 9), ('bk26-0323', 16, 41, 7), ('bk26-0323', 27, 41, 6), ('bk26-0323', 28, 41, 9)]
+6 440 of 594 [('bk26-0323', 1, 41, 11), ('bk26-0323', 11, 41, 10), ('bk26-0323', 12, 41, 11), ('bk26-0323', 16, 41, 7), ('bk26-0323', 27, 41, 6), ('bk26-0323', 28, 41, 10)]
ceil .15 496 of 594 [('bk26-0323', 16, 41, 7), ('bk26-0323', 27, 41, 6), ('bk26-0323', 28, 41, 7), ('bk26-0323', 30, 41, 7), ('bk26-0323', 45, 41, 7), ('bk26-0323', 48, 41, 7)]
ceil .2 459 of 594 [('bk26-0323', 1, 41, 9), ('bk26-0323', 11, 41, 9), ('bk26-0323', 12, 41, 9), ('bk26-0323', 16, 41, 7), ('bk26-0323', 27, 41, 6), ('bk26-0323', 28, 41, 9)]
ceil .25 436 of 594 [('bk26-0323', 1, 41, 11), ('bk26-0323', 11, 41, 10), ('bk26-0323', 12, 41, 11), ('bk26-0323', 16, 41, 7), ('bk26-0323', 27, 41, 6), ('bk26-0323', 28, 41, 10)]
ceil .3 419 of 594 [('bk26-0323', 1, 41, 11), ('bk26-0323', 11, 41, 10), ('bk26-0323', 12, 41, 11), ('bk26-0323', 16, 41, 7), ('bk26-0323', 27, 41, 6), ('bk26-0323', 28, 41, 10)]
ceil .5 342 of 594 [('bk26-0323', 1, 41, 11), ('bk26-0323', 11, 41, 16), ('bk26-0323', 12, 41, 11), ('bk26-0323', 16, 41, 7), ('bk26-0323', 18, 38, 19), ('bk26-0323', 21, 41, 17)]
floor .5 345 of 594 [('bk26-0323', 1, 41, 11), ('bk26-0323', 11, 41,
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/g4.py'; s=open(p).read(); s=s[:s.index("C=lambda f")]
s+='''
def gb(x,union,center_last,alpha=.05):
    n=len(x); keep=np.ones(n,bool); out=np.zeros(n,bool); order=[]
    for i in range(1,int(np.ceil(.1*n))+1):
        idx=np.flatnonzero(keep); mu,sd=x[idx].mean(),x[idx].std(ddof=1)
        if not sd>0: break
        dev=np.abs(x[idx]-mu); j=idx[np.argmax(dev)]; order.append(j)
        t=stats.t.ppf(1-alpha/(2*(n-i+1)),n-i-1); lam=(n-i)*t/np.sqrt((n-i-1+t*t)*(n-i+1))
        if dev.max()/sd>lam: 
            out=np.abs(x-mu)>lam*sd
            if union: out[order]=True
        keep[j]=False
    return ~out
for nm,f in (("bounds",lambda x:gb(x,0,0)),("bounds or removed",lambda x:gb(x,1,0))):
    bad=[]
    for s,c,on,v,m,k in data:
        o=f(on*v)
        if not ok(o,on,v,m,k): bad.append((s,int(c),len(on),int((~o).sum())))
    print(nm,len(data)-len(bad),"of",len(data),bad[:8])
'''
open(os.environ['TMPDIR']+'/g5.py','w').write(s)
E
timeout 60 executed/abramson-2023/.venv/bin/python -u $TMPDIR/g5.py
```

```
cells 594
bounds 594 of 594 []
bounds or removed 594 of 594 []
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/edit.py <<'E'
import json
def sub(s,a,b,n=1):
    assert s.count(a)==n,(s.count(a),a[:80]); return s.replace(a,b)
p='entries/abramson-2023/treadmill.py'; s=open(p).read()
i=s.index('def gesd_keep'); j=s.index('def linfit')
s=s[:i]+'''def gesd_keep(x, alpha=0.05):
    """MATLAB ~isoutlier(x, "gesd"): generalized ESD test for up to ceil(10%) outliers. The values flagged are all
    those beyond the limits (mean and critical deviation) of the last significant step, which can be more than the
    number of steps. This is inferred from the authors' table, whose slopes it gives in every cell; the notebook
    shows it, with `capped` (only the values taken out in the steps) for comparison in `gesd_capped`."""
    return _gesd(x, alpha)[0]


def gesd_capped(x, alpha=0.05):
    """The same test, flagging only the values removed up to the last significant step."""
    return _gesd(x, alpha)[1]


def _gesd(x, alpha):
    x = np.asarray(x, float)
    n, left, order = len(x), np.ones(len(x), bool), []
    keep, capped = left.copy(), left.copy()
    for i in range(1, int(np.ceil(0.1 * n)) + 1):
        idx = np.flatnonzero(left)
        mean, sd = x[idx].mean(), x[idx].std(ddof=1)
        if not sd > 0:
            break
        dev = np.abs(x[idx] - mean)
        j = idx[np.argmax(dev)]
        order.append(j)
        t = stats.t.ppf(1 - alpha / (2 * (n - i + 1)), n - i - 1)
        limit = (n - i) * t / np.sqrt((n - i - 1 + t * t) * (n - i + 1)) * sd
        if dev.max() > limit:
            keep = np.abs(x - mean) <= limit
            capped[order] = False
        left[j] = False
    return keep, capped


'''+s[j:]
s=sub(s,'''shows it, with `capped` (only the values taken out in the steps) for comparison in `gesd_capped`."""''','''shows it beside `gesd_capped`, which flags only the values taken out in the steps."""''')
s=sub(s,'''    A_mult = (((s - s.mean()) * v) ** 2).sum()
''','''    A_mult, A_print = (((s - s.mean()) * v) ** 2).sum(), (v * (s - s.mean()) ** 2).sum()
''')
s=sub(s,'''if A_mult + B > 0 else np.nan    # reading (b)
''','''if A_mult + B > 0 else np.nan    # reading (b)
    out["celltype_print"] = (A_print - B) / (A_print + B) if A_print + B > 0 else np.nan   # (b), speed outside the square
''')
s=sub(s,'"celltype", "celltype_mult", "fit"','"celltype", "celltype_mult", "celltype_print", "fit"')
s=sub(s,'''               # reading 1a, silent runs count as 0
''','''               # reading 1a, silent runs count as 0
''') if '''               # reading 1a, silent runs count as 0
''' in s else s
i=s.index('@functools.lru_cache(maxsize=None)\ndef published'); j=s.index('def code_table')
s=s[:i]+'''@functools.lru_cache(maxsize=None)
def repository_file(name, commit=CODE_COMMIT):
    """The bytes of a file of the authors' repository at a commit, from GitHub's raw host or, when that answers 503,
    from its API."""
    path = name.replace("+", "%2B")
    routes = [(f"https://raw.githubusercontent.com/derdikman/Abramson_code/{commit}/{path}", {}),
              (f"https://api.github.com/repos/derdikman/Abramson_code/contents/{path}?ref={commit}",
               {"Accept": "application/vnd.github.raw+json"})]
    for wait in (1, 3, 10, 30, 60, 0):
        for url, headers in routes:
            try:
                with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=60) as r:
                    return r.read()
            except OSError as e:
                error = e
        time.sleep(wait)
    raise error


@functools.lru_cache(maxsize=None)
def published(name):
    """A results table (R) of the authors' repository: a row per cell, columns as AnalyzeAllData.m writes them."""
    return loadmat(io.BytesIO(repository_file(name)))["R"]


'''+s[j:]
s=sub(s,'CODE_URL = f"https://raw.githubusercontent.com/derdikman/Abramson_code/{CODE_COMMIT}/"\n','EARLIER_COMMIT = "a70d30fe86da125afe6530bc3950cba50f3f8fe3"      # the commit before it, with another smoothing\n')
s=sub(s,'''The first of the two smoothings''','''A run without a spike counts as a peak rate of 0 in the mean of the runs' peaks (reading 1a), a choice of this
attempt: the text does not say. The notebook shows that leaving such runs out changes nothing.
The first of the two smoothings''')
open(p,'w').write(s)

p='entries/abramson-2023/reproduce_abramson_2023.ipynb'; nb=json.load(open(p)); C={c['id']:c for c in nb['cells']}
g=lambda i:''.join(C[i]['source'])
def put(i,s): C[i]['source']=s.splitlines(True)
put('c013',sub(g('c013'),'''             ("A of CellType", 19)''','''             ("FIT slope m, outliers removed", 6), ("FIT slope k, outliers removed", 7), ("A of CellType", 19)''')+'''

# FIT slopes after outlier removal, in every cell with onsets in the authors' table, whatever the port's own selection
hits, total = {"gesd_keep": 0, "gesd_capped": 0}, 0
for s in sessions:
    R, T = pub[pub[:, 0] == number[s["name"]]], s["treadmill"]
    for c in np.flatnonzero(R[:, 3] > 0):
        times = [x[(x >= a) & (x < b + tm.EXTRA)] - a for x in [s["spikes"][c]] for a, b in T[:, :2]]
        on = [tm.run_onset(t if len(t) else np.array([0.1]), 0.1, True) for t in times]
        v, on = T[[o is not None for o in on], 2], np.array([o[1] for o in on if o is not None])
        total += 1
        for rule in hits:
            o = getattr(tm, rule)(on * v)
            slopes = np.nan_to_num([tm.linfit(v[o], (on * v)[o])[0], tm.linfit(1 / v[o], on[o])[0]])   # 0 when all onsets are equal
            hits[rule] += np.allclose(slopes, R[c, 6:8], rtol=1e-3, atol=1e-3)
print(f"\\nBoth FIT slopes equal to the authors', of {total} cells: all runs beyond the test's last limits removed {hits['gesd_keep']};",
      f"only the runs taken out step by step removed {hits['gesd_capped']}")''')
put('c014',g('c014')+'''
for commit, label in ((tm.EARLIER_COMMIT, "earlier"), (tm.CODE_COMMIT, "posted")):
    lines = [x.strip() for x in tm.repository_file("NeuronFiringTimeVsDistance.m", commit).decode("latin-1").splitlines() if "FiringTimePerSpeedGroups" in x and "smoothdata" in x]
    print(f"{label} script ({commit[:7]}), options of its two smoothings:", [x[x.rindex(")") if x.count('"') == 0 else x.index('"'):].rstrip(";") for x in lines])''')
put('c015','''import numpy as np
import pandas as pd
import treadmill as tm
# Runs without a spike: the posted script gives them one spike at 0.1 s, which then counts as an onset.
# The onsets of the authors' cells are computed with and without them, for each of two starts of the walk back from the
# peak: the script's (just after the peak bin) and the text's (the peak bin).
P = tm.published("AnalyzedData_Onset+5sec_100msBins.mat")
rows = []
for name in tm.available():
    s = tm.load_session(name)
    R, T = P[P[:, 0] == tm.PAPER_SESSIONS.index(name) + 1], s["treadmill"]
    published_distance = tm.code_classes(R)["celltype"][1]
    for c in np.flatnonzero(tm.code_valid(R)):
        times = [x[(x >= a) & (x < b + 5)] - a for x in [s["spikes"][c]] for a, b in T[:, :2]]
        row = {"stype": tm.session_type(s), "published": published_distance[c]}
        for start, window in (("script", True), ("text", False)):
            for silent, fill in (("with", True), ("without", False)):
                on = [tm.run_onset(np.array([0.1]) if fill and len(t) == 0 else t, 0.1, window) for t in times]
                ok = np.array([o is not None for o in on])
                row[f"n {silent}"] = ok.sum()
                row[f"{start} start, {silent}"] = tm.cell_stats(np.array([o[1] for o in on if o is not None]), T[ok, 2])["celltype"] < 0 if ok.sum() else np.nan
        rows.append(row)
A = pd.DataFrame(rows)
print(f"Authors' cells: {len(A)}; onsets used {A['n with'].sum()}, of which from a spike {A['n without'].sum()}; "
      f"invented {1 - A['n without'].sum() / A['n with'].sum():.1%}; cells with fewer than 10 real onsets: {(A['n without'] < 10).sum()}")
print("Cells whose class with the script's start and the invented onsets is the published one:", int((A["script start, with"] == A.published).sum()))
B = A[A["n without"] >= 10]
print(f"Share of distance cells among the {len(B)} cells with 10 real onsets, with and without the invented ones:")
print((100 * B.drop(columns=["n with", "n without"]).astype({c: float for c in B if "start" in c or c == "published"}).groupby("stype").mean()).round(1).to_string())
print("Cells:", B.stype.value_counts().to_dict())
g = A[A.stype == "distance"]
print(f"(all the authors' cells of fixed-distance sessions, with them: {g.published.mean():.1%} of {len(g)})")''')
put('c022',g('c022')+'''
print("\\nCells on which the authors' selection and the adopted reading differ, by the reason:")
inside = F.set_index(["session", "cell"]).index.isin(C0.set_index(["session", "cell"]).index)
why = np.select([F.mean_peak_rate < tm.MIN_PEAK, F.valid < 10, F.valid_on < 10], ["average peak below 0.5 Hz", "fewer than 10 runs with an onset from a spike", "10 such runs, but fewer with the peak before treadmill stop"], "")
print("  kept by the authors, not here:")
print(pd.crosstab(why[pub_valid & ~inside], F.stype[pub_valid & ~inside].to_numpy(), margins=True, rownames=["criterion failed"], colnames=[""]).to_string())
top = pub[:, 27:30].max(1)
why = np.select([pub[:, 3] <= 0.1, pub[:, 9] <= tm.MIN_MEAN_TIME, (top <= tm.MIN_PEAK) | (top >= tm.MAX_RATE)], ["no onsets in their table (their rule on the peaks of smoothed curves)", "mean onset not above 1 s", "maximum rate"], "")
print("  kept here, not by the authors:")
print(pd.crosstab(why[inside & ~pub_valid], F.stype[inside & ~pub_valid].to_numpy(), margins=True, rownames=["criterion failed"], colnames=[""]).to_string())''')
s=g('c028'); s=sub(s,'''print("\\nVariant, Equation 3 as printed (multiplied by speed):", w.tolist())''','''print("\\nVariant, Equation 3 multiplied by the speed: squared with the deviation", w.tolist(), "; outside the square, as the Methods print it",
      tm.table(C0, *tm.classify(C0, "celltype_print")).tolist())'''); put('c028',s)
put('c045',g('c045')+'''
# Reading (1a) counts a silent run as a peak rate of 0. Without them the mean is at least one spike per bin (2 Hz at 500 ms, 10 Hz at 100 ms).
same = {int(1000 * w): all(len(tm.readings(B, *r)) == len(tm.readings(B.assign(mean_peak_rate=1 / w), *r)) for r in tm.READINGS if r[0] == "a") for w, B in sorted(binned.items())}
print("\\nReading (1a) without the silent runs in the mean keeps the same number of cells, all six combinations, by bin width (ms):", same)''')
put('c053',g('c053')+'''
print("\\nHow much the test can see. p of the bars for a distance of 0.1 to 0.7 (10 bars a side):",
      [round(tm.kstest2(np.arange(10.), np.arange(10.) + k)[1], 3) for k in range(1, 8)])
t, d = tm.classify(C0, "celltype")
for f in (1, 2, 3):
    a, b = C0.max_rate.to_numpy()[t], f * C0.max_rate.to_numpy()[d]
    print(f"  adopted reading, distance cells' rates multiplied by {f}: p of bars {tm.kstest2(tm.hist10(a), tm.hist10(b))[1]:.3f}, p of cells {tm.kstest2(a, b)[1]:.1e}")''')
put('c058',g('c058')+'''


def best_thresholds(C, by, rng, n=2000):
    """Best threshold, and index at 0 over its maximum, in resamples of the cells of each session type or of its sessions."""
    thr = tm.roc(C)[0]
    below, fd = (C.celltype.to_numpy()[:, None] < thr).astype(float), (C.stype == "distance").to_numpy()
    unit = np.arange(len(C)) if by == "cell" else np.unique(C.session, return_inverse=True)[1]
    y = 0
    for q, sign in ((fd, 1), (~fd, -1)):
        _, u = np.unique(unit[q], return_inverse=True)
        k = u.max() + 1
        sums = np.array([np.bincount(u, below[q][:, i], k) for i in range(len(thr))]).T
        w = rng.multinomial(k, np.full(k, 1 / k), n)
        y = y + sign * (w @ sums) / (w @ np.bincount(u))[:, None]
    return thr[y.argmax(1)], y[:, 100] / y.max(1)


print("\\nBootstrap of the best threshold, adopted reading, 2000 resamples, claim's seed and four more:")
for by in ("cell", "session"):
    for k in (0, 1000, 2000, 3000, 4000):
        b, ratio = best_thresholds(C0, by, np.random.default_rng(zlib.crc32(b"abramson-2023/fig3b-roc-threshold") + k))
        lo, mid, hi = np.percentile(b, [2.5, 50, 97.5])
        print(f"  by {by:7s} seed +{k}: median {mid:+.2f}, 95% interval {lo:+.2f} to {hi:+.2f}; at -0.01, 0 or 0.01 in {(np.abs(b) < .015).mean():.0%}; index at 0 at least 90% of the maximum in {(ratio >= .9).mean():.0%}")''')
s=g('c062'); s=sub(s,'''show("whole runs without''','''t, d = tm.classify(N, "celltype")
print(pd.DataFrame({"session": N.session, "distance": d, "time": t}).groupby("session").sum().reindex(names).T.to_string())
show("whole runs without'''); put('c062',s)
new=[{'cell_type':'markdown','id':'c066','metadata':{},'source':'''## Outcomes by reading

The claims below were run under all 12 readings of the selection of cells. The table gives the outcome under each, R for reproduced, P for partially
reproduced and N for not reproduced.'''.splitlines(True)},
{'cell_type':'code','id':'c067','metadata':{'tags':['readings']},'execution_count':None,'outputs':[],'source':'''def three(ok):
    return {3: "reproduced", 0: "not_reproduced"}.get(ok, "partially_reproduced")


by_reading = {}
for i, r in enumerate(tm.READINGS):
    C, K = cells[r], tm.readings(F, *r, on="peak")
    fits = {g: tm.association(tm.table(C, *tm.classify(C, "fit", gesd=g))) for g in (False, True)}
    peak = {g: [tm.association(tm.table(K, *tm.classify(K, m, gesd=g))) for m in METRICS] for g in (False, True)}
    t, d = tm.classify(C, "pvalue")
    by_reading["".join(r)] = {
        "fig2-time-and-distance-cells": "reproduced" if min(t.sum(), d.sum()) >= 2 else "other",
        "fig3a-fixed-distance-majority": maj["FD outcome"][i], "fig3a-fixed-time-majority": maj["FT outcome"][i],
        "fig3a-type-depends-on-session": judge_dep(tables[r]),
        "figs1-fit-metric, all runs": fits[False], "figs1-fit-metric, outliers removed": fits[True],
        "figs1-pvalue-metric": tm.association(tm.table(C, t, d)),
        "figs1-peak-based, all runs": three(peak[False].count("reproduced")), "figs1-peak-based, outliers removed": three(peak[True].count("reproduced")),
        "bin-size-robust": three(sum(tm.association(tm.table(B, *tm.classify(B, "celltype"))) == "reproduced" for w in (0.05, 0.2, 0.5) for B in [tm.readings(binned[w], *r)])),
        "figs2-per-animal-dependence": "partially_reproduced" if count[r] >= 3 else "not_reproduced",
        "figs2-bk41-no-dependence": "reproduced" if animals(C)[0]["bk41"][2] >= .05 else "not_reproduced",
        "figs3-max-firing-rate-similar": rate_tests(C, "max_rate")["outcome"], "figs3-average-firing-rate-similar": rate_tests(C, "avg_rate")["outcome"],
        "fig3b-roc-threshold": judge_roc(C)["outcome"],
        "fig3c-shuffle": "/".join(sorted(set(sh.outcome[sh.reading == "".join(r)])))}
T = pd.DataFrame(by_reading).map(lambda x: "/".join(y[0].upper() for y in x.split("/")))
T["same in all"] = T.nunique(axis=1) == 1
print(T.to_string())
gap = sel.set_index("reading (1)(2)(3)")["distance from 444, 235"].sort_values()
print("\\nThe rule that chooses the reading: larger relative difference from 444 and 235, the three closest:", gap.head(3).round(3).to_dict())
print("Claims whose outcome differs between the adopted reading and the next closest:", T.index[T["".join(ADOPTED)] != T[gap.index[1]]].tolist())'''.splitlines(True)}]
k=[c['id'] for c in nb['cells']].index('c064'); nb['cells'][k:k]=new
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
E
head -c 300 entries/abramson-2023/reproduce_abramson_2023.ipynb | cat -A | head -5; python3 $TMPDIR/edit.py && git diff --stat && (time python tools/entry.py all entries/abramson-2023 2>&1 | tail -30)
```

```
{$
 "cells": [$
  {$
   "cell_type": "markdown",$
   "id": "c000",$
 .../abramson-2023/reproduce_abramson_2023.ipynb    | 168 ++++++++++++++++++---
 entries/abramson-2023/treadmill.py                 |  65 +++++---
 2 files changed, 191 insertions(+), 42 deletions(-)
Installed kernelspec registry-abramson-2023 in executed/abramson-2023/.venv/share/jupyter/kernels/registry-abramson-2023
0 error(s)
pass  reproduce_abramson_2023.ipynb  (149 s)

real	2m47.068s
user	3m53.034s
sys	0m7.004s
```

**Agent calls Bash**

```bash
cd  python3 $TMPDIR/out.py 13 14 15 36 42 64 65 66 67| cut -c1-330; python3 $TMPDIR/out.py 22 28 45 53 58 | grep -v "^    [ab][abc][ab] "; python3 $TMPDIR/out.py 62 | grep -A8 Variants | cut -c1-600
```

```
#### [13] ['sanity']
100 ms bins: 334 cells with onsets in both; share of cells that agree: {'share of valid runs': 1.0, 'mean onset': 1.0, 'p of distance on speed': 1.0, 'p of time on 1/speed': 1.0, 'FIT slope m, outliers removed': 1.0, 'FIT slope k, outliers removed': 1.0, 'A of CellType': 1.0, 'B of CellType': 1.0, 'peak rate, slow runs': 0.0}
   cells kept: 319 (authors' table 546); by CellType [[118, 68], [37, 96]] authors' [[229, 118], [68, 131]]
200 ms bins, as the posted script sets: 314 cells with onsets in both; share of cells that agree: {'share of valid runs': 0.844, 'mean onset': 0.048, 'p of distance on speed': 0.124, 'p of time on 1/speed': 0.102, 'FIT slope m, outliers removed': 0.045, 'FIT slope k, outliers removed': 0.048, 'A of CellType': 0.051, 'B of CellTy
   cells kept: 299 (authors' table 546); by CellType [[103, 59], [42, 95]] authors' [[229, 118], [68, 131]]

What a first, automatic smoothing of 10 or 50 bins (left out here) would change in the text procedure:
  first window 10: cells kept under reading (2b) 326 -> 325; median change of maximum rate -0.003
  first window 50: cells kept under reading (2b) 326 -> 312; median change of maximum rate -0.060

Both FIT slopes equal to the authors', of 594 cells: all runs beyond the test's last limits removed 594; only the runs taken out step by step removed 556

#### [14] ['finding-smoothing']
Peak rate of the slow runs, 10 cells of bk41-0331: two successive moving means (some windows up to 6 s) give the
authors' value exactly in 8 (a value 1% higher: 0); the posted script's Gaussian of 100 bins comes within 2% in 0
earlier script (a70d30f), options of its two smoothings: [')', ')']
posted script (943dead), options of its two smoothings: ['"gaussian")', '"gaussian",100)']

#### [15] ['finding-silent-runs']
executed/abramson-2023/.venv/lib/python3.13/site-packages/numpy/_core/_methods.py:219: RuntimeWarning: Degrees of freedom <= 0 for slice
[... 217 more lines not kept]
```

**Agent calls Bash**

```bash
cd  tail -12 entries/abramson-2023/README.md; executed/abramson-2023/.venv/bin/python -c "import yaml" 2>&1; python - <<'E'
import yaml
s=open('attempts/abramson-2023-01.yaml').read(); d=yaml.safe_load(s)
for w in range(96,112):
    print(w, yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=w)==s)
E
cat > $TMPDIR/edit2.py <<'E'
import json
def sub(s,a,b,n=1):
    assert s.count(a)==n,(s.count(a),a[:90]); return s.replace(a,b)
p='entries/abramson-2023/reproduce_abramson_2023.ipynb'; nb=json.load(open(p)); C={c['id']:c for c in nb['cells']}
g=lambda i:''.join(C[i]['source'])
def put(i,s): C[i]['source']=s.splitlines(True)
def ed(i,*prs):
    s=g(i)
    for a,b in prs: s=sub(s,a,b)
    put(i,s)
ed('c000',('counts are closest to the paper\'s decides, as an assumption.','counts are closest to the paper\'s decides, as an assumption. The section "Outcomes by reading" shows which outcomes depend on it.'))
ed('c015',('if ok.sum() else np.nan','if ok.sum() > 2 else np.nan'))
ed('c017',('''With 100 ms bins the port gives the authors' onsets, sums of squares and p-values in every compared cell, so''','''With 100 ms bins the port gives the authors' onsets, sums of squares, p-values and FIT slopes in every compared cell, so'''),
 ('''Three things in
the published results are not in the paper's text.''','''The slopes
come after the removal of outlying runs. They agree in all 594 cells with onsets in the authors' table when every run beyond the test's last limits
is removed, and in 556 when only the runs taken out step by step are. Three things in the published results are not in the paper's text.'''),
 ('''An earlier version of the script in the repository
  (commit a70d30f) smooths this way, with MATLAB's automatic windows, whose rule''','''The earlier version of the script in the repository
  (commit a70d30f) calls the smoothing twice without options, which in MATLAB is a moving mean with an automatic window, whose rule'''),
 ('''falls from 66.7% to 56.2% (306 cells).''','''falls from 66.7% to 56.2% (306 cells). The onsets alone cause this. Where the walk back from the peak starts,
  as in the script or as in the text, makes no difference to either share.'''))
ed('c023',('''It keeps fewer cells in fixed-distance sessions than the authors did, at least in part because it does not count
runs without a spike.''','''

Two things make the counts miss. The missing sessions explain the recorded total, and the 200 cells of fixed-time sessions (the authors kept 199 of
these). They do not explain the 285 cells of fixed-distance sessions, where the authors kept 347. The adopted reading drops 77 of those and adds 15 others.
Of the 77, 41 have fewer than 10 runs whose onset comes from a spike, and 36 have 10 such runs but fewer than 10 with the peak before treadmill stop.
None fails on its average peak rate.'''))
ed('c029',('''Equation 3 as printed makes every cell a time cell.''','''Equation 3 with a multiplication by the speed makes every cell a time cell, whether the speed is squared with the
deviation or stands outside the square, as the Methods print it. The outcome depends on the reading. The next closest, aca, would make it reproduced (60.6%).'''))
ed('c037',('''With outlying runs removed, six of the
12 readings fail one of these (p between 0.001 and 0.009), so''','''With outlying runs removed, four of the
12 readings (aaa, aab, baa, bab) fall short, with p of 0.002 to 0.003, so'''),('p = 3.1e-09 without outliers','p = 2.6e-09 without outliers'))
s=g('c043'); i=s.index('Only the FIT metric'); j=s.index('There the counts'); s=s[:i]+'So does the FIT metric with\noutlying runs removed (p at most 5e-04), so the outcome does not depend on the reading. '+s[j:].replace('There the counts are close','In the adopted reading the counts are close'); put('c043',s)
ed('c046',('so the outcome rests on the adopted reading.','so the outcome rests on the adopted reading. Leaving silent runs out of the average peak rate, where they count\nas 0 here, changes the number of cells at no bin width.'))
ed('c049',('BK49 cannot be tested; its one session\nalso leans','The outcome is partial because of missing data, not because a test failed. BK49 cannot be tested, as three of its four sessions are\nnot in the dataset; its one session also leans'))
ed('c054',('''It compares 10 bar heights with 10 others and could hardly find a difference.''','''It is weak support for similarity. It compares 10 bar heights with 10 others, so p falls below 0.05
only at a distance of 0.6 or more, and it stays at 0.313 when the rates of all distance cells are doubled or tripled, which the test on the cells' rates detects
(p = 6.9e-04 and 1.4e-10).'''))
ed('c056',('gives the same outcome in every reading.','gives p of at least 0.111 in every reading. As for the maximum rate, the test\nhas little power.'))
ed('c059',('The authors\' table gives','The best threshold is not\ndistinguishable from 0. Its 95% bootstrap interval is about -0.02 to 0.03 when cells are resampled and -0.02 to 0.05 at the widest when sessions are. The optimum is not well\nplaced, though, and the criterion\'s 90% is met in 23 to 24% of resamples of cells and 14 to 17% of resamples of sessions. The authors\' table gives'))
ed('c060',('''The seed is the claim's, crc32 of "abramson-2023/fig3c-shuffle", with four more (plus 1000 to 4000).''','''The paper and the claims file give no seed. It is the registry's standard one for a claim, crc32 of "abramson-2023/fig3c-shuffle", with four more (plus 1000 to 4000).'''))
s=g('c063'); i=s.index('The effect therefore holds'); s=s[:i]+'''

What fails is the result with every run truly cut at 16 s, as the paper describes it. This does not show that session type has no effect. The cut gives long runs of
different duration the same length, and the change comes from the sessions with such runs. In bk26-0401 and bk33-0723, where every run is longer than 16 s, distance cells
go from 53 of 72 and 24 of 26 to 19 of 69 and 10 of 23. In bk26-0323 and bk26-0326, where no run is, the counts are the same.'''; put('c063',s)
s=g('c064'); s=sub(s,'| figs1-peak-based | reproduced (assumption) |','| figs1-peak-based | reproduced |')
s=sub(s,'''and the script's filters on mean onset and maximum rate are not applied.
''','''and the script's filters on mean onset and maximum rate are not applied. The choice is a narrow one, 0.358 against 0.376 for "aca", which would change one outcome,
fig3a-fixed-distance-majority, to reproduced. Six others differ under readings further from the paper's counts.

**What the missing sessions decide.** They are why the nine and nine sessions of fig1bc-session-types cannot be shown, why the recorded total of cells-analysed is too low, and why
BK49 cannot be tested in figs2-per-animal-dependence. They are not why the speed range fails, why fixed-distance sessions have 285 cells where the authors kept 347, or why
the share of distance cells, the threshold and the shuffle miss their criteria.
''')
s=sub(s,'''the limit of 16 s behind Figure 3c was not applied to the fixed-distance sessions.''','''the limit of 16 s behind Figure 3c was not applied to the fixed-distance sessions. With a true limit the result of Figure 3c is not found.''')
s=sub(s,'''holds under every reading.''','''holds under every reading. That test treats cells as independent; with the
session as the unit the difference is not significant (p = 0.152).'''); put('c064',s)
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
p='entries/abramson-2023/README.md'; s=open(p).read(); s=sub(s,'| The same with the peak in place of the onset | Reproduced (assumption) |','| The same with the peak in place of the onset | Reproduced |'); open(p,'w').write(s)
E
python3 $TMPDIR/edit2.py; python3 $TMPDIR/out.py 62 | sed -n 4,8p; git log --format=%ad -1; date
```

```
A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

"Assumption" marks an outcome that rests on the reading adopted for the selection of cells, which the paper leaves open. The attempt
record, with the reasons and the differences from the paper's method, is
[`attempts/abramson-2023-01.yaml`](../../attempts/abramson-2023-01.yaml).

Checks made on the data: digests against Dryad's list, units, session types against the settings stored in the files, spike trains
deposited twice or shared between cells, spikes and treadmill times against the tracking, and the per-cell results of a port of the
authors' script against their published table.

- `reproduce_abramson_2023.ipynb`: the analysis, about two minutes.
- `treadmill.py`: loading the sessions, onsets, the three metrics, and the port of the authors' script.
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import yaml
ModuleNotFoundError: No module named 'yaml'
96 False
97 False
98 False
99 False
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/edit3.py <<'E'
import json,yaml
def sub(s,a,b,n=1):
    assert s.count(a)==n,(s.count(a),a[:90]); return s.replace(a,b)
p='entries/abramson-2023/reproduce_abramson_2023.ipynb'; nb=json.load(open(p)); C={c['id']:c for c in nb['cells']}
for i,a,b in (('c059','Its 95% bootstrap interval is about -0.02 to 0.03 when cells are resampled and -0.02 to 0.05 at the widest when sessions are.','Its 95% bootstrap interval is -0.03 to 0.03 when cells are resampled and -0.02 to 0.04 when sessions are (at most -0.03 to 0.05 over five seeds).'),
              ('c064','or why\nthe share of distance cells, the threshold and the shuffle miss their criteria.','or why\nthe share of distance cells and the threshold miss their criteria, since the authors\' own values in the 15 sessions meet them.')):
    C[i]['source']=sub(''.join(C[i]['source']),a,b).splitlines(True)
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')

p='attempts/abramson-2023-01.yaml'; d=yaml.safe_load(open(p)); O={o['claim']:o for o in d['outcomes']}
def n(c,*prs):
    for a,b in prs: O[c]['notes']=sub(O[c]['notes'],a,b)
def add(c,t): O[c]['notes']+=' '+t
add('fig1bc-session-types','The nine and nine sessions cannot be shown because of the missing ones.')
n('cells-analysed',("The outcome says that the dataset is incomplete, not that the paper's counts are wrong; the","The missing sessions explain the recorded total and the fixed-time count, not the 285 fixed-distance cells. Of the authors' 347 there, 77 are dropped here (41 with fewer than 10 runs whose onset comes from a spike, 36 with 10 such runs but fewer than 10 with the peak before treadmill stop) and 15 others are kept. The outcome does not show that the paper's counts are wrong; the"))
O['cells-analysed']['deviations']+=["Runs without a spike count as 0 in the average peak rate, a choice of this attempt. Leaving them out changes no count at 50, 100, 200 or 500 ms.",
 "Bins are centred on multiples of their width, as in NeuronFiringTimeVsDistance.m, where the text says only that the time is divided into 100 ms bins. Bins cut from the treadmill start keep 485 cells too and give the same outcomes for the two CellType majorities."]
n('fig3a-fixed-distance-majority',("The onsets the script gives to silent runs do for the most part; among","The onsets the script gives to silent runs do for the most part. Among"),
 ("is 66.7% with them and 56.2% without.","is 66.7% with them and 56.2% without, whichever start is used for the walk back from the peak. The outcome depends on a narrow choice of reading, as acb is chosen over aca by 0.358 against 0.376, and aca gives 60.6%, which would be reproduced."),
 ("Equation 3 as printed, multiplied by the speed, makes every cell a time cell.","Equation 3 multiplied by the speed makes every cell a time cell, with the speed squared or outside the square."))
n('figs1-fit-metric',("169, 97, 69 and 125, p = 3.1e-09","168, 98, 68 and 126, p = 2.6e-09"),("6 of 12 readings give p of 0.001 to 0.009","4 of 12 readings (aaa, aab, baa, bab) give p of 0.002 to 0.003"))
s=O['figs1-peak-based']['notes']; O['figs1-peak-based']['notes']=s[:s.index('With outlying runs removed')]+'With outlying runs removed, FIT gives p of at most 5e-04 and both majorities in all 12 readings too.'
del O['figs1-peak-based']['assumed']; dv=O['figs1-peak-based']['deviations']; k=[x for x in dv if x.startswith('The rule for keeping cells')]; assert len(k)==1; dv.remove(k[0])
n('figs3-max-firing-rate-similar',("It has little power.","It is weak support, since p falls below 0.05 only at a distance of 0.6 or more and stays at 0.313 when all distance cells' rates are doubled or tripled."))
add('figs3-average-firing-rate-similar','The test on bar heights has little power, as for the maximum rate.')
add('fig3b-roc-threshold','In a bootstrap the 95% interval of the best threshold is -0.03 to 0.03 over cells and -0.02 to 0.04 over sessions, so it is not distinguishable from 0. The index at 0 reaches 90% of the maximum in 23 to 24% of resamples of cells and 14 to 17% of resamples of sessions, over five seeds.')
n('fig3c-shuffle',("The cut at 16 s removes the effect.","The result does not survive a true cut at 16 s. This does not show that session type has no effect, as the cut gives long runs of different duration the same length. In bk26-0401 and bk33-0723, where all runs are longer than 16 s, distance cells go from 53 of 72 and 24 of 26 to 19 of 69 and 10 of 23."))
O['fig3c-shuffle']['deviations'].append("The paper and the claims file give no seed for the shuffle. The registry's standard seed for a claim is used, and four more.")
f=d['findings']
def fs(i,a,b): f[i]['statement']=sub(f[i]['statement'],a,b)
fs(4,"(fixed-time 33.2 to 34.7%).","(fixed-time 33.2 to 34.7%), and where the walk back from the peak starts makes no difference.")
fs(10,"eight outcomes rest","seven outcomes rest")
rep={
'fig1bc-session-types':(None,"All 15 deposited sessions have the expected type and 31 to 57 runs (cell 19). Three sessions have runs outside 31.5–53.9 cm/s (bk26-0401, bk33-0723, bk49-0210; 32 of 645 runs). The 9/9 split cannot be shown, because three BK49 sessions are not deposited.","No change of outcome. The notes and the summary now say which part fails on the data present (the speeds) and which is due to the missing sessions."),
'cells-analysed':(None,"No reading has all four counts in tolerance (cell 21). acb keeps 485 cells (285 + 200) of 760 recorded. The recorded total misses 930 ± 93 only because of missing data, so the \"partial\" clause fails too. The shortfall is not only missing data: the authors kept 347 fixed-distance cells in these same 15 sessions, against 285 here.","No change of outcome. The notes no longer put the shortfall on missing data alone. A new table gives the authors' cells that acb drops, by failed criterion. All 89 fail on the number of usable runs, 44 for silent runs and 45 for peaks after treadmill stop, so the smoothing is not the direct cause. The centred bins and the silent runs counted as 0 are now stated as deviations, and the second is shown to change no count."),
'fig2-time-and-distance-cells':(None,"Every reading gives at least 41 time and 39 distance cells by the p-value metric; acb gives 45 and 51 (cell 23). This is weak evidence, since the bar is two of each.","No change. The conclusion already says the bar is low."),
'fig3a-fixed-distance-majority':(None,"acb gives 171/285 = 60.0%, just below the 60.3% limit (cell 25). Distance cells are the majority in all 12 readings, but only aca, bca and bcb are in tolerance.","No change of outcome. The conclusion and notes now state how narrowly acb is chosen over aca and that aca would make this reproduced. Equation 3 with the speed outside the square, as the Methods sentence prints it, is added as a variant and also makes every cell a time cell. The claims file's reading (b) cannot decide in either form, so no question is asked of a reader."),
'fig3a-fixed-time-majority':(None,"acb gives 129/200 = 64.5%. All readings give 63.3–68.8%, within 61.2–74.8% (cells 25, 26).","No change."),
'fig3a-type-depends-on-session':(None,"acb gives χ² = 28.2, p = 1.1e-7. All readings have p < 0.001 in the right direction (cell 28). The pooled chi-square treats cells as independent. With sessions as the unit, the notebook's Mann-Whitney test gives p = 0.152. The outcome follows the paper's test, but this should be stated beside it.","No change of outcome. The p = 0.152 is stated beside the result in the conclusion and notes, and now in the summary too."),
'figs1-fit-metric':(None,"At the deciding threshold of 0.5, acb gives [[171,112],[71,131]], p = 4e-8, and p = 3e-9 with outliers removed (cell 30). With outliers removed, 6 of the 12 readings are only partial, so the adopted reading decides. The port check omits the FIT slopes (cell 13). The deciding FIT reading does not use GESD.","No change of outcome. Adding the slopes to the check showed an error in the port. The outlier rule removed too few runs in some cells, and the slopes agreed in 556 of 594 cells with onsets in the authors' table. With every run beyond the test's last limits removed they agree in all 594. The rule was corrected. With outliers removed, 4 readings are now partial, not 6, and acb gives p = 2.6e-09."),
'figs1-pvalue-metric':(None,"acb gives [[43,15],[8,30]], p = 3.4e-7. All 12 readings agree (cell 32).","No change."),
'figs1-peak-based':(None,"With outliers kept, all three metrics pass in all 12 readings. With outliers removed, FIT is partial in aab and bab only (cell 34).","No change of outcome. With the outlier rule corrected, FIT with outliers removed also passes in all 12 readings, so the outcome no longer rests on the adopted reading and is no longer marked as assumed."),
'bin-size-robust':(None,"acb holds at 50, 200 and 500 ms. Readings aaa, aab, baa and bab fail at 500 ms, so the adopted reading decides (cell 36).","No change of outcome. The notebook now shows that leaving silent runs out of the average peak rate changes no count at any width, including 500 ms."),
'figs2-per-animal-dependence':(None,"BK35, BK26, BK33 and BK45 all pass under acb (p ≤ 0.0081, cell 38). BK49's own 2×2 test cannot be made, because only one fixed-time session is deposited. Four of five is \"partially\" by the criterion, and the missing fifth is a data gap, not a failed test. BK26 has p = 0.0039 against the proportion found here (49.9%), but p = 0.114 against the paper's 55%.","No change of outcome. The conclusion now says that it is partial because of missing data, not a failed test. The dependence of BK26 on the reference was already stated and is kept."),
'figs2-bk41-no-dependence':(None,"acb gives χ² = 1.83, p = 0.176 (cell 39). This is fragile: bca and bcb give p = 0.024 and 0.026.","No change. The conclusion already gives both readings, and the new table of outcomes by reading shows them."),
'figs3-max-firing-rate-similar':(None,"acb gives p = 0.313 on bar heights, and all readings have p ≥ 0.05 (cell 41). On the cells' rates themselves, acb gives p = 0.185. The firing-rate test has little power: p falls below 0.05 only when D ≥ 0.6. \"Reproduced\" is weak support for similarity.","No change of outcome. The notebook now prints p for each distance and shows that doubling or tripling the rates of all distance cells leaves the paper's test at p = 0.313. The conclusion calls the support weak."),
'figs3-average-firing-rate-similar':(None,"acb gives p = 0.111 on bar heights and 0.450 on the rates (cell 42). abb and bbb give p = 0.031, so the adopted reading decides.","No change of outcome. The conclusion and notes now say that the test has little power."),
'fig3b-roc-threshold':(None,"acb has its optimum at −0.02, outside −0.01 to 0.01, and the index at 0 is 86.4% of the maximum, below 90% (cell 44). The other ten readings, all except aca and acb, are partial. A bootstrap interval for the best threshold under acb would show whether −0.02 differs from 0.","No change of outcome. The bootstrap was added, over cells and over sessions. The 95% intervals are -0.03 to 0.03 and -0.02 to 0.04, so -0.02 does not differ from 0, and the conclusion says so."),
'fig3c-shuffle':(None,"None of the 48 combinations passes. Under acb, all p-values are at least 0.114 (cells 46, 47). The shuffle failure needs careful wording: the fair conclusion is that the result does not survive true truncation, not that session type has no effect.","No change of outcome. The conclusion and notes are reworded that way. The counts per session without the cut were added, and show the change in the sessions with runs longer than 16 s. The seed is now described as the registry's standard one, not the claim's."),
}
assert list(rep)==[o['claim'] for o in d['outcomes']]
ver={'date':'2026-12-27','kind':'agent','by':'Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
'reviewed':"Round 1: the executed notebook with the conclusion cells and the summary removed, the helper module, the claims file and the paper. The verifier ran helper functions on synthetic input, queried Dryad's API and read five of the authors' scripts at the cited commit. It did not download the dataset or re-run the notebook. It agreed with all 16 outcomes and found none blocked. Its points on single claims are answered under each. On the others: a table of outcomes under the 12 readings was added, with the margin by which acb is chosen (problem 1); the summary lists what the missing sessions do and do not decide (problem 2); the finding on silent runs now computes the shares with and without the invented onsets for each start of the walk back from the peak, and the fall from 66.7 to 56.2% is due to the onsets alone (problem 8); the smoothing calls of the earlier script, commit a70d30f, are printed in the notebook. It could not check the published author response and the eLife XML equations, which the claims file cites and this attempt does not use, or the look of the figures.",
'results':[{'claim':c,'agrees':True,'outcome':O[c]['outcome'],'reason':r,'response':t} for c,(_,r,t) in rep.items()]}
new={}
for k_,v in d.items():
    if k_=='findings': new['verifications']=[ver]
    new[k_]=v
open(p,'w').write(yaml.safe_dump(new,sort_keys=False,allow_unicode=True,width=100))
E
python $TMPDIR/edit3.py && git diff --stat && grep -n "—\|\brather\b" attempts/abramson-2023-01.yaml entries/abramson-2023/{README.md,treadmill.py,*.ipynb}
sed -i 's/^    keep\[order/&/' entries/abramson-2023/treadmill.py; sed -n '/^def gesd_keep/,/^def linfit/p' entries/abramson-2023/treadmill.py
python tools/entry.py all entries/abramson-2023 2>&1 | tail -8; ls tools docs/agents | head -60
```

```
attempts/abramson-2023-01.yaml                     | 232 +++++++++++++++----
 entries/abramson-2023/README.md                    |   2 +-
 .../abramson-2023/reproduce_abramson_2023.ipynb    | 246 +++++++++++++++++----
 entries/abramson-2023/treadmill.py                 |  65 ++++--
 4 files changed, 437 insertions(+), 108 deletions(-)
def gesd_keep(x, alpha=0.05):
    """MATLAB ~isoutlier(x, "gesd"): generalized ESD test for up to ceil(10%) outliers. The values flagged are all
    those beyond the limits (mean and critical deviation) of the last significant step, which can be more than the
    number of steps. This is inferred from the authors' table, whose slopes it gives in every cell; the notebook
    shows it beside `gesd_capped`, which flags only the values taken out in the steps."""
    return _gesd(x, alpha)[0]


def gesd_capped(x, alpha=0.05):
    """The same test, flagging only the values removed up to the last significant step."""
    return _gesd(x, alpha)[1]


def _gesd(x, alpha):
    x = np.asarray(x, float)
[... 84 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat docs/agents/author-revise.md | head -60; python3 $TMPDIR/out.py 15 58 65 67 | grep -v "^    [ab][abc][ab] "; python tools/entry.py check entries/abramson-2023; ls tools/valid* ; git status --short | grep -v "^?? \."; python3 - <<'E'
import json
nb=json.load(open('entries/abramson-2023/reproduce_abramson_2023.ipynb'))
print(sum(len(c.get('outputs',[])) for c in nb['cells']))
for c in nb['cells']:
    if c['id'] in('c023','c043','c059','c063','c064'): print(c['id'],''.join(c['source']),'\n')
nb=json.load(open('executed/abramson-2023/reproduce_abramson_2023.ipynb'))
print([o for c in nb['cells'] for o in c.get('outputs',[]) if o.get('name')=='stderr'])
E
```

**Agent calls Bash**

```bash
cd  python tools/validate.py 2>&1 | grep -i "abramson\|error" | tail -8; python3 $TMPDIR/out.py 13 22 36 53 61 62 | md5sum; git diff attempts | grep "^-" | cut -c1-200 | head -60; ls summaries | grep abram; date -u
```

```
You are the author of the reproduction attempt `{attempt}` (entry `entries/{entry}`) in the reproduction registry, checked out in the current directory. An independent verifier has reviewed it; its round-{round} report is `{report}`. Follow docs/protocol.md, step 6 ("Hand over for verification") and the rules it refers to.

For each point in the report: fix what it found, or say why not. Add any output it asked for. Where it disagrees with an outcome, either change the outcome and say why, or keep it and record the disagreement. In round 2, no outcome may change: if you find one should, keep the verified outcome and write the change under `proposed` on that outcome (the new `outcome`, `blocked_by` if blocked, and a `reason`), with the analysis behind it shown in the notebook. A third verification round reviews proposed changes. Re-run the entry with `python tools/entry.py all entries/{entry}` and make every conclusion match the new numbers. Record the round under `verifications` in the attempt record: for each claim, whether the verifier agreed, the outcome it would give, its reason in its own words (quote or closely paraphrase the report, do not add to it), and what you changed in reply under `response`. In round 2 the verifier also reviews each finding rated `critical`: record what it said under the round's `findings` (the finding's number in the record's `findings`, from 1, whether it agreed, the severity it would give where it differs, and its reason in its own words). Where it did not agree, change the finding's `severity` to the verifier's, or keep it and record why under `response`. Keep the record's findings in their order and add any new one at the end, so that the numbers still point at the same findings. Do not commit or push: the workflow commits your changes.

The paper's full text is under `paper/`: read it to understand the claims. The claims file, which a reader wrote from the paper and a second reader checked, decides what is tested and how: do not 
[... 148 more lines not kept]
```

```
4c07f1755f6da6693c3672a4869400c8  -
--- a/attempts/abramson-2023-01.yaml
-    missing ones hold. Run distances within a fixed-distance session span 0.8 to 9.0 cm.
-    the claim even with their selection. The outcome says that the dataset is incomplete, not that the
-    paper's counts are wrong; the authors' table gives 930, 679, 444 and 235 exactly. The posted script
-    as written, with 200 ms bins, keeps 299 cells. Open question for the authors, which rule and which
-    smoothing gave the 679 cells (see the findings).
-    silent runs do for the most part; among the 306 of the authors' cells with 10 real onsets, the share
-    is 66.7% with them and 56.2% without. By session the share is 31 to 91%, with distance cells a minority
-    in 3 of 7 (bk26-0326, bk41-0317, bk41-0406). Mean and SEM over sessions 57.0 and 9.0%. The posted
-    script as written gives 103 of 162. Equation 3 as printed, multiplied by the speed, makes every cell
-    a time cell.
-    p = 4.1e-08; with outlying runs removed 169, 97, 69 and 125, p = 3.1e-09. With all runs, every reading
-    reproduces. With outliers removed, 6 of 12 readings give p of 0.001 to 0.009 and only part of the
-    result. Unclassified, 2.9% at a ratio of 0.5 and 16.3% at 0.75; 14 cells fall in both classes at 0.5.
-    The variant at 0.75 gives p = 1.7e-08. Labels as Equation 4 prints them reverse the result. The counts
-    in the dataset's ResultsSummary.xls (172, 76, 47, 93) fit a ratio above 1. Open question for the authors,
-    which threshold was used and whether outlying runs were removed.
-  assumed: true
-    With outlying runs removed, FIT gives p = 0.001 in two readings (aab, bab), which would make the claim
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import yaml,json,glob
d=yaml.safe_load(open('attempts/abramson-2023-01.yaml'))
try:
    import jsonschema; from datetime import date
    s=json.load(open(glob.glob('schemas/*attempt*')[0])); print(list(jsonschema.Draft202012Validator(s).iter_errors(json.loads(json.dumps(d,default=str))))[:3])
except ImportError as e: print(e)
from collections import Counter
print(Counter(o['outcome'] for o in d['outcomes']), sum(bool(o.get('assumed')) for o in d['outcomes']), len(d['findings']), len(d['verifications'][0]['results']))
E
ls -la executed/abramson-2023; git status --short claims questions paper
```

```
[]
Counter({'reproduced': 10, 'partially_reproduced': 3, 'not_reproduced': 3}) 7 12 16
total 452
drwxr-xr-x 3 runner runner   4096 Dec 27 16:48 .
drwxr-xr-x 3 runner runner   4096 Dec 27 16:35 ..
-rw-r--r-- 1 runner runner    320 Dec 27 16:48 .clean-run.json
drwxr-xr-x 5 runner runner   4096 Dec 27 16:46 .venv
-rw-r--r-- 1 runner runner 440883 Dec 27 16:48 reproduce_abramson_2023.ipynb
-rw-r--r-- 1 runner runner    174 Dec 27 16:48 result.json
```

**Agent**

The round-1 revision of `abramson-2023-01` is finished. No outcome changed, and the verifier agreed with all 16: 10 reproduced, 3 partially reproduced, 3 not reproduced, none blocked. The entry re-ran cleanly in about 2.5 minutes, its checks give 0 errors, and the attempt record fits its schema.

**Error found and corrected**
- **Outlier rule:** the verifier noted that my check against the authors' table left out the FIT slopes. Adding them showed that my outlier rule removed too few runs in some cells. The slopes matched the authors' in 556 of 594 cells before the fix and in all 594 after it.
- **FIT metric:** with outliers removed, 4 of the 12 cell-selection readings are now partial, where it was 6.
- **Peak-based claim (`figs1-peak-based`):** it now holds under all 12 readings, so it is no longer marked as resting on an assumption. Seven outcomes still are.

**Outputs added**
- **Outcomes by reading:** a table gives each claim's outcome under all 12 readings. The adopted reading (`acb`) wins narrowly over `aca`, which would make `fig3a-fixed-distance-majority` reproduced.
- **Dropped cells:** all 89 of the authors' cells that `acb` leaves out have too few usable runs, 44 because of silent runs and 45 because of peaks after treadmill stop.
- **Silent runs:** the invented onsets alone explain the fall from 66.7% to 56.2%.
- **Best ROC threshold:** the bootstrap interval is -0.03 to 0.03 over cells and -0.02 to 0.04 over sessions, so -0.02 cannot be told apart from 0.
- **Smaller checks:** these cover the low power of the firing-rate test, the other form of Equation 3, silent runs in the average peak rate, the earlier script's smoothing, and per-session counts without the 16 s cut.

**Wording corrected**
- The shuffle conclusion now says the result does not survive a true 16 s cut, not that session type has no effect.
- Failures caused by the three missing sessions are kept apart from the others.
- The shuffle seed is described as the registry's standard one.

**Not done**
- I added no question for a reader. The verifier found reading (b) of Equation 3 unclear, not misread, and both forms put every cell in the time class.
- I did not look up the published author response or the eLife XML equations, because no result here uses them.

Nothing was committed.

## End of run

34 turns, 14 minutes, $2.79 at API prices, result: success.
