# trepka-2022 · author-revise-1 · run 52472109243

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/trepka-2022/verifier-1-report.md; git ls-files | grep trepka; wc docs/protocol.md; wc entries/trepka-2022/*; ls -la entries/trepka-2022
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b10eb294-40a7-4af7-b1c3-4bdbb95527b0/tool-results/bzetca155.txt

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
Tue Dec 29 07:41:53 UTC 2026
**A. Outcomes** (43 claims: 28 tested, 15 blocked)

Outcomes are for run 0, the claim's own seed. "x of 5" counts the seed runs that reach "reproduced".

| Claim | My outcome | Reason |
|---|---|---|
| neuron-and-pair-yield | reproduced | Under the inclusion flag there are 802 neurons, 115–221 per session, and 68,579 pairs (cell 16). Reading (b), at least 3 spikes/s, gives 284 neurons and fails. The criterion needs only one reading. |
| simple-complex-counts | reproduced | The stored `MI_max` gives 236 and 566 (cell 18). This checks a deposited value, not a recomputed F1/F0. |
| fig1d-significant-ccgs | reproduced | 10,246 pairs (14.94%), 755–3,022 per session. All five session counts match exactly (cell 20). |
| table2-inhibitory-ccgs-rare | reproduced | 10,246 peaks and 136 troughs at 7 SD, 18,739 and 603 at 5 SD, all exact (cell 22). |
| fig2b-lag-grows-with-distance | reproduced | Slope 1.292 ms per 500 um, r_s 0.417, p ≈ 0 (cell 26). |
| fig2c-efficacy-decays-with-distance | reproduced | Half-decay 153.6 um, r_s −0.343 (cell 28). Only the part above the offset halves; the fitted curve never reaches half its value at zero. |
| fig2s1-s2-distance-every-session | reproduced | Signs hold in all five sessions. The largest p is 3.1e-7, for session 4 efficacy (cell 30). |
| fig2s3-distance-within-and-between-layers | reproduced | r_s is 0.215 and 0.329 for lag, −0.257 and −0.173 for efficacy, all p < 1e-5 (cell 32). In M2 alone, the between-layer efficacy correlation is +0.165. |
| distance-matching-is-close | reproduced | 5,078 of 5,123 matched pairs, 99.12% (cell 34). |
| fig4a-four-clusters-chosen | reproduced | Silhouette is highest at k = 3 (0.526, against 0.492 at 4), and at k = 3 in all five runs (cell 38). |
| fig4-four-classes | partially_reproduced | The sharp, forward and reverse classes are as described, with median lag 3 ms. The broad template has 0.049 before zero and 0.071 after, about 45% more on one side, which I do not ca
[... 112 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 45,
 "limit": 400
}
```

```
45	### 1. Get the paper
46	
47	The workflow puts the paper's full text, and its PDF where there is one, under
48	`paper/`: the main text, the Methods, and the supplement. Read the text; open
49	the PDF only to read a figure or a table the text garbles. If the full text is
50	not there, or lacks the Methods or a supplement the results rest on, stop:
51	write no claims, and end with a report that names what is missing, so that it
52	can be supplied. Never write claims from the abstract. Do not copy figures.
53	Do not look at the dataset's data: its title and description on the archive
54	are enough to know which paper and which experiments it is meant to hold. A
55	data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
56	documentation) is a longer description, to be read for that alone; it is not
57	the paper, and no claim comes from it.
58	
59	### 2. Read the paper's code
60	
61	Read the code the paper links to before writing criteria. Say what it holds,
62	and record the repository and commit read. Where the Methods leave a choice
63	open and the code settles it, follow the code and say so. Where they disagree,
64	follow the Methods for the main result and name the code's choice as a
[... 380 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 445,
 "limit": 375
}
```

```
445	- **Develop on a subset.** Build and debug each analysis on one or two
446	  sessions, or a few units, and run it on the whole dataset once, when it
447	  works; do not re-run whole notebooks to test a change. Time the subset and
448	  measure its peak memory (`resource.getrusage(resource.RUSAGE_SELF).ru_maxrss`,
449	  in kilobytes on Linux), and estimate the whole. If the estimate is over the
450	  notebook limit, over the time left (see "Time" above), or over 12 GB of
451	  memory, record the claim as blocked, `too_large`, with the estimate, and do
452	  not run it. To survey the dataset, read each file's
453	  metadata and array shapes, not its data.
454	
455	The notebook has these parts, in this order:
456	
457	1. **Header.** The paper, the dataset and version, the text the claims file
458	   was written from, and a table of the claims saying which are tested and which blocked.
459	2. **Data check.** A cell tagged `sanity` that prints what was loaded: counts
460	   by subject, session and condition, and the ranges and units of every
461	   variable used. State each check of the metadata against the data.
462	3. **One section per tested claim.** Quote the claim. The cells that show the
463	   result carry the tag `claim:<id>`.
464	   - Print the numbers the conclusion rests on; a figure alone is not enough.
[... 355 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/trepka-2022/{README.md,entry.yaml,requirements.in,v1ccg.py}; cat attempts/trepka-2022-01.yaml
```

```
<persisted-output>
Output too large (61.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b10eb294-40a7-4af7-b1c3-4bdbb95527b0/tool-results/baex3q14s.txt

Preview (first 2KB):
# Trepka, Zhu, Xia, Chen & Moore (2022) from DRYAD:x3ffbg7p2

Tests the findings of [Trepka et al. (2022)](https://doi.org/10.7554/eLife.79322) on
[their Dryad dataset](https://doi.org/10.5061/dryad.x3ffbg7p2) (version 205977): spike trains from five Neuropixels
recordings in single columns of macaque V1 under drifting gratings.

| Claim | Outcome |
|---|---|
| 802 neurons and 68,579 pairs in five sessions | Reproduced |
| 236 simple and 566 complex neurons | Reproduced |
| 10,246 pairs have a significant CCG | Reproduced |
| Significant troughs are far rarer than peaks | Reproduced |
| Peak lag grows with vertical distance (Figure 2b) | Reproduced |
| Peak efficacy decays with vertical distance (Figure 2c) | Reproduced |
| Both hold in every session, and within and between layers | Reproduced (two claims) |
| Distance matching is close | Reproduced |
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/trepka-2022; python3 - <<'E'
import json
n=json.load(open('reproduce_trepka_2022.ipynb'))
print(n['metadata'],len(n['cells']))
for i,c in enumerate(n['cells'][:48]):
    print(f"\n=== {i} {c['cell_type']} {c.get('id')} {c['metadata']} out={len(c.get('outputs',[]))}");print(''.join(c['source']))
E
```

```
{'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}} 126

=== 0 markdown b6589fc6 {} out=0
# Reproducing Trepka et al. (2022) from DRYAD:x3ffbg7p2

**Paper.** Trepka E, Zhu S, Xia R, Chen X, Moore T (2022). Functional interactions among neurons within single columns of
macaque V1. *eLife*. [doi:10.7554/eLife.79322](https://doi.org/10.7554/eLife.79322). The claims file was written from the
version of record (PubMed Central, PMC9662816) and the paper's code.

**Dataset.** [doi:10.5061/dryad.x3ffbg7p2](https://doi.org/10.5061/dryad.x3ffbg7p2), version id 205977. The paper cites the DOI
and no version. This is the only version Dryad lists, submitted 2022-11-12, so it is the one pinned. The files were
downloaded from Dryad before the run and are read in place. Their SHA-256 digests, which match Dryad's file list:

| File | SHA-256 |
|---|---|
| session_1.mat | 9039f926c0cdcf4963511b6ce2c58f26bc40ba6577c50412f52ef97c9be525ad |
| session_2.mat | 0792402f086e89889333d50023869bb8fd70658a15165f126281e25b2bf0a04e |
| session_3.mat | 8278e52a7fb7ba0fe6da014f55a5b7139e75d45d168e100c19884fb7f9bb0fb8 |
| session_4.mat | 3e46c20dc00bfe822051352a3229e04effd990724de2a4b485b55a36beeb6a57 |
| session_5.mat | 585587d7dab1e890a4488c5179dce357e548ef851e8891a320f90bea34eb863b |
[... 448 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/trepka-2022; python3 - <<'E'
import json
n=json.load(open('reproduce_trepka_2022.ipynb'))
for i,c in enumerate(n['cells']):
    if i<48: continue
    print(f"\n=== {i} {c['cell_type']} {c.get('id')} {c['metadata']} out={len(c.get('outputs',[]))}");print(''.join(c['source']))
E
```

```
<persisted-output>
Output too large (49.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b10eb294-40a7-4af7-b1c3-4bdbb95527b0/tool-results/bnufzo2gj.txt

Preview (first 2KB):
/bin/bash: line 1: cd: entries/trepka-2022: No such file or directory

=== 48 markdown 64e095fe {} out=0
**Result: reproduced.** The silhouette is highest at three clusters under all five seeds (0.526 to 0.560, against 0.492 to 0.511
at four). Four clusters explain more variance than three (0.638 against 0.563 in run 0), as any k-means fit would.

=== 49 code 2e01e174 {} out=0
NAMES = ["sharp", "broad", "forward", "reverse"]
SOURCES = {r: v.name_classes(both, raw[r]) for r in RUNS}
N = len(sig)


def describe(lab):
    """Template and lag measures of the four classes, over the CCGs in both directions."""
    rows = []
    for c in range(4):
[... 24 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b10eb294-40a7-4af7-b1c3-4bdbb95527b0/tool-results/bnufzo2gj.txt",
 "offset": 50,
 "limit": 420
}
```

```
50	print(pd.DataFrame({r: {q: judge_classes(d, q) for q in (.05, .1, .2, .3, .4)} for r, d in tables.items()}).to_string())
51	print("Paper: median absolute lag of the asynchronous classes 3 ms; the sharp template peaks at 0, the broad one at about -1 and 1")
52	print("Agreement of the classes between run 0 and each other run (share of CCGs with the same name):",
53	      [round(float((SOURCES[0] == SOURCES[r]).mean()), 3) for r in RUNS])
54	fig, ax = plt.subplots(1, 4, figsize=(12, 2.8), sharey=True, constrained_layout=True)
55	for c, a in enumerate(ax):
56	    for r in RUNS:
57	        a.plot(lags21, both[SOURCES[r] == c].mean(0), color="#1f5fa8" if r == 0 else "0.75", zorder=3 - (r > 0))
58	    a.axvline(0, color="0.6", lw=.6, ls=":")
59	    a.set(title=NAMES[c], xlabel="lag (ms), positive: reference leads")
60	ax[0].set_ylabel("mean corrected CCG")
61	plt.show()
62	
63	=== 52 markdown a9334987 {} out=0
64	**Result: partially reproduced.** In run 0 all four classes appear: a sharp class (width 1.5 ms, peak at 0), a wider one (7.8 ms, peak at 1 ms) and
65	two with density on opposite sides and median lags of 3 ms. The broad class is lopsided, with an imbalance of 0.18, so it is not
66	centered on zero by the limit of 0.1. The outcome rests on that limit: at 0.2 run 0 would be reproduced. It also depends on the seed: runs 2 and 3 are
67	reproduced and runs 0, 1 and 4 partially.
68	
69	=== 53 code c5b76da3 {} out=0
[... 400 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b10eb294-40a7-4af7-b1c3-4bdbb95527b0/tool-results/bnufzo2gj.txt",
 "offset": 470,
 "limit": 600
}
```

```
470	    middling = all(q["highest"] == "sharp" for q in t) and all(top[:2]) and t[2]["p"] < .01
471	    return "partially_reproduced" if sum(full) == 2 or all(top) or middling else "not_reproduced"
472	
473	
474	print(f"Level {LEVEL:.4f}")
475	pairings("fig6b-sharp-within-input-layers", [("4c-alpha",) * 2, ("4c-beta",) * 2, ("6",) * 2], False, judge_6b)
476	print("Paper: 233, 126 and 129 pairs; p < 1e-5, < 1e-5, < 1e-2")
477	
478	=== 91 markdown 4cd66dfa {} out=0
479	**Result: partially reproduced.** In run 0 the sharp class has the highest percentage in all three layers. The test across
480	classes and the difference from the broad class are significant within 4c-alpha and 4c-beta, not within layer 6 (p = 0.25). The pair counts (233,
481	126 and 129) are the paper's. Runs 2 and 3 are reproduced, runs 0 and 1 partially, and run 4 is not.
482	
483	=== 92 markdown 8ee51caa {} out=0
484	### fig6c-no-class-dominates-4ca-4cb
485	
486	> Among pairs of one 4c-alpha and one 4c-beta neuron, the four classes occur in statistically indistinguishable proportions.
487	
488	=== 93 code 08a35293 {'tags': ['claim:fig6c-no-class-dominates-4ca-4cb']} out=0
489	pairings("fig6c-no-class-dominates-4ca-4cb", [("4c-alpha", "4c-beta")], False, lambda t: "reproduced" if t[0]["p"] >= LEVEL else "not_reproduced")
[... 356 more lines not kept]
```

**Agent calls Bash**

```bash
cat v1ccg.py entry.yaml requirements.in; tail -30 README.md; ls  executed/trepka-2022 questions | head -60; nproc; free -g
```

```
"""Loading and measures for DRYAD:x3ffbg7p2 (version 205977), Trepka et al. (2022).

Spike trains of single V1 columns under drifting gratings, five sessions, one MATLAB v7.3 file each.

Where the parameters come from. "Criterion" is the claims file, which cites the paper's Methods and
the paper's code (github.com/et22/functional_connections_macaque_v1 at commit 39dda9d, "the code").

- WINDOW, MAX_LAG, JITTER, FLANK, the significance rule: criterion of fig1d-significant-ccgs
  (Methods, Cross-correlograms; config.m, analyze_ccgs.m, xcorr_gm.m, jitter.m, get_significant_ccgs.m).
- LAYER_EDGES: criterion of fig5s1-classes-differ-across-layers (helpers/split_layers_at_mean.m).
- MatlabTSNE, embed, kmeans, silhouette_sq: criterion of fig4a-four-clusters-chosen (compute_clusters.m). MATLAB is
  replaced by scikit-learn, with the settings of MATLAB's documentation (mathworks.com/help/stats/tsne.html and t-sne.html).
- near_coincidences: a bound for the blocked claim double-counted-spikes-rare (Methods, Data acquisition and spike sorting,
  "within 5 samples (0.167ms) and from pairs of neurons within 50 um"). It decides nothing.
- name_classes: criterion of fig4-four-classes.
- peak_width_code, peak_width_interp: criterion of async-ccgs-mostly-narrow (ccg_to_attributes.m).
- z_prop_test: helpers/z_prop_test.m. mad_linear, fit_exponential: Methods, Statistical analyses, and
  plot_figures123.ipynb.

Lag sign. A positive lag means that the reference neuron fires first (Methods formula).
[... 439 more lines not kept]
```

**Agent calls Bash**

```bash
cat ../../attempts/trepka-2022-01.yaml | head -c 29000
```

```
schema_version: 3
id: trepka-2022-01
datasets:
- archive: dryad
  id: x3ffbg7p2
  version: '205977'
  doi: 10.5061/dryad.x3ffbg7p2
  relation: primary
paper: doi:10.7554/elife.79322
date: '2026-12-29'
entry: trepka-2022
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 470 more lines not kept]
```

**Agent calls Bash**

```bash
cat ../../attempts/trepka-2022-01.yaml | tail -c +29001
```

```
lag has the simple cell leading in 1,430 pairs and the complex
    cell in 1,107; in session 1 it is 28 against 42. With the authors' stored clusters forward outnumbers
    reverse 35.9 to 26.0% (p = 8e-13 under a). With forward and reverse exchanged, as on the code's mirrored
    axis, the claim fails. The question for the authors is which expectation the test of the text used.
  deviations:
  - The classes come from the substituted t-SNE described under fig4a-four-clusters-chosen.
  - The clustering has the seed of fig4a-four-clusters-chosen, and one CCG per pair is drawn with this
    claim's seed; runs 1 to 4 add 1000 to 4000 to both. The paper used MATLAB's generator, whose draws
    cannot be repeated. The CCGs and the clustered values are rounded so that a seed repeats exactly;
    before that, differences in the last bit changed the classes between runs of this attempt, and the
    rounding moved table1-layer-effect-beyond-distance from partial to not reproduced and table1-distance-effect
    from partial to reproduced.
- claim: fig6b-sharp-within-input-layers
  outcome: partially_reproduced
  notebook: reproduce_trepka_2022.ipynb
  output: claim:fig6b-sharp-within-input-layers
  seed_sensitive: true
  notes: 233, 126 and 129 pairs, as in the paper. In run 0 the sharp class is highest in all three (4.62,
    2.26 and 1.62%), with p across classes 5e-15, 1e-6 and 0.25, and p against the broad class 2e-7, 2e-7
    and 0.17, so 6 with 6 fails. The outcome is partial, partial, reproduced, reproduced and not reproduced
[... 167 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u; ls -laR /tmp/dryad | head -30; ls paper; python3 - <<'E'
import yaml
c=yaml.safe_load(open('claims/trepka-2022.yaml'))
for k in c['claims']:
    if k['id'] in ('fig4a-four-clusters-chosen','fig4-four-classes','class-sizes','fig5c-within-vs-between-layers','table1-layer-effect-beyond-distance','fig5d-simple-leads-complex','fig6b-sharp-within-input-layers','fig7b-forward-into-layer23'): print(k['id'],'\nEXP',k.get('expected'),'\nCRIT',k.get('criterion'),'\n')
E
python3 - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json')) if __import__('os').path.exists('schemas/attempt.schema.json') else None
print(json.dumps(s['properties'].get('verifications'),indent=1) if s else 'no')
E
ls schemas; grep -l '^verifications' attempts/*.yaml | tail -3; git status --short | head
```

```
Tue Dec 29 07:42:11 UTC 2026
/tmp/dryad:
total 12
drwxr-xr-x  3 runner runner  4096 Dec 29 07:22 .
drwxrwxrwt 18 nobody nogroup 4096 Dec 29 07:42 ..
drwxr-xr-x  3 runner runner  4096 Dec 29 07:22 x3ffbg7p2

/tmp/dryad/x3ffbg7p2:
total 12
drwxr-xr-x 3 runner runner 4096 Dec 29 07:22 .
drwxr-xr-x 3 runner runner 4096 Dec 29 07:22 ..
drwxr-xr-x 2 runner runner 4096 Dec 29 03:46 205977

/tmp/dryad/x3ffbg7p2/205977:
total 227924
drwxr-xr-x 2 runner runner     4096 Dec 29 03:46 .
drwxr-xr-x 3 runner runner     4096 Dec 29 07:22 ..
-rw-r--r-- 1 runner runner     2128 Dec 29 03:46 README.md
-rw-r--r-- 1 runner runner    18317 Dec 29 03:46 README.pdf
-rw-r--r-- 1 runner runner 21239024 Dec 29 03:46 session_1.mat
[... 164 more lines not kept]
```

**Agent calls Bash**

```bash
cd  head -c 1200 executed/trepka-2022/result.json; python3 - <<'E'
import json
n=json.load(open('executed/trepka-2022/reproduce_trepka_2022.ipynb'))
for i in (2,7,45,47,51,72,76,79,85,90,102,117,120,123):
    c=n['cells'][i]
    print('=====',i)
    for o in c['outputs']:
        if 'text' in o: print(''.join(o['text']))
E
```

```
<persisted-output>
Output too large (31.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b10eb294-40a7-4af7-b1c3-4bdbb95527b0/tool-results/b2uhh8oj3.txt

Preview (first 2KB):
{
 "entry": "trepka-2022",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_trepka_2022.ipynb",
   "ok": true,
   "seconds": 837,
   "error": null
  }
 ]
}
===== 2
802 included neurons, 68579 pairs, 10246 significant, in 117 s

===== 7
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +1950 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b10eb294-40a7-4af7-b1c3-4bdbb95527b0/tool-results/b2uhh8oj3.txt; cat /tmp/dryad/x3ffbg7p2/205977/README.md; grep -n -A60 '^verifications' attempts/zhu-2026-01.yaml | head -90
```

```
<persisted-output>
Output too large (36.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b10eb294-40a7-4af7-b1c3-4bdbb95527b0/tool-results/bdfnu0f5u.txt

Preview (first 2KB):
.363  0.565  0.638  0.700  0.739  0.771  0.796  0.814  0.829
2 -0.0  0.368  0.568  0.641  0.701  0.741  0.772  0.796  0.813  0.829
3  0.0  0.364  0.565  0.638  0.699  0.739  0.772  0.795  0.813  0.829
4  0.0  0.367  0.604  0.665  0.718  0.751  0.778  0.803  0.821  0.838
Paper, Figure 4a: highest at 3 (about 0.51), about 0.50 at 4

===== 51
run 0: partially_reproduced
         ccgs  template_peak_lag  width_ms  density_before  density_after  median_abs_lag  mean_abs_lag  imbalance
name                                                                                                              
sharp    4338                  0     1.516           0.041          0.026             0.0         0.570     -0.217
broad    5073                  1     7.827           0.049          0.071             1.0         1.514      0.179
forward  4979                  2    10.916           0.013          0.069             3.0         3.869      0.695
reverse  6102                 -2    10.015           0.069          0.015             3.0         3.510     -0.639 

run 1: partially_reproduced
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
ls executed/trepka-2022/ -la; which python; python -V; ls ~/.venvs ~/.cache/uv 2>/dev/null | head; grep -n "venv\|uv \|def cmd\|stamp" tools/entry.py | head -60; grep -n -i "tsne\|t-sne" paper/*.txt | head -20
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat /tmp/dryad/x3ffbg7p2/205977/README.md; echo; echo =======; grep -n -A45 '^verifications' attempts/zhu-2026-01.yaml | cut -c1-220| head -60; ls -la /home/runner/.claude/projects/*/*/tool-results/
```

```
﻿# Functional Interactions Among Neurons within Single Columns of Macaque V1

## Overview
This dataset contains neural recordings from V1 in anesthetized macaques viewing oriented gratings as described in the associated paper. Five sessions of data were collected, sessions 1-3 from monkey 1 and sessions 4-5 from monkey 2. 

## Data format
The data for each session is formatted as a MATLAB structure named **data**. The **data** structure contains the following fields:

- **spiketrain**: array of size `n_trials` x `n_timepoints` x `n_neurons`. Spikes were binned with 1 ms resolution, from 100 ms before stimulus onset to 1000 ms after stimulus onset.
- **Cluster_celltype**: array of size `n_neurons`. The putative waveform class for each neuron.   0 corresponds to axonal-spiking, 1 to fast-spiking, 2 to regular-spiking medium, and 3 to regular-spiking long.
- **Cluster_celldepth**: array of size `n_neurons`. The depth of each neuron in microns. 0 is deeper and closer to the tip of the electrode.
- **Cluster_Included**: array of size `n_neurons`. Indicates whether a neuron is included for further analysis. A value of 1 indicates the neuron is included and 0 indicates the neuron is not included. The inclusion criteria are based on visual responsiveness and minimum firing rate.
- **Cluster_celllayer**: array of size `n_neurons`. The putative cortical layer of each cell.   1 corresponds to layer 6, 2 to layer 4c, 3 to layer 4A/B, 4 to layer 2, and 5 to white-matter.
- **MI_max**: array of size `n_neurons`. The modulation ratio of each neuron (F1/F0). Putative simple and complex cells have modulation ratios larger and smaller than one, respectively. 

See https://github.com/et22/functional_connections_macaque_v1 for analysis code, intermediate analysis output files, and instructions for replicating figures.
## Data usage and citation
Please inform the author of this dataset (Shude Zhu, [removed: an e-mail address]) if you plan to use the dataset for research, and please cite Zhu et al
[... 61 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b10eb294-40a7-4af7-b1c3-4bdbb95527b0/tool-results/b2uhh8oj3.txt",
 "offset": 50
}
```

```
50	0 -0.0  0.362  0.563  0.638  0.701  0.740  0.775  0.796  0.814  0.828
51	1  0.0  0.363  0.565  0.638  0.700  0.739  0.771  0.796  0.814  0.829
52	2 -0.0  0.368  0.568  0.641  0.701  0.741  0.772  0.796  0.813  0.829
53	3  0.0  0.364  0.565  0.638  0.699  0.739  0.772  0.795  0.813  0.829
54	4  0.0  0.367  0.604  0.665  0.718  0.751  0.778  0.803  0.821  0.838
55	Paper, Figure 4a: highest at 3 (about 0.51), about 0.50 at 4
56	
57	===== 51
58	run 0: partially_reproduced
59	         ccgs  template_peak_lag  width_ms  density_before  density_after  median_abs_lag  mean_abs_lag  imbalance
60	name                                                                                                              
61	sharp    4338                  0     1.516           0.041          0.026             0.0         0.570     -0.217
62	broad    5073                  1     7.827           0.049          0.071             1.0         1.514      0.179
63	forward  4979                  2    10.916           0.013          0.069             3.0         3.869      0.695
64	reverse  6102                 -2    10.015           0.069          0.015             3.0         3.510     -0.639 
65	
66	run 1: partially_reproduced
67	         ccgs  template_peak_lag  width_ms  density_before  density_after  median_abs_lag  mean_abs_lag  imbalance
68	name                                                                                                              
69	sharp    4026                  0     1.457           0.026          0.036             0.0         0.481      0.156
[... 350 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/trepka-2022/author-report.md; grep -n -i "imbalance\|0\.1 \|before the class" transcripts/trepka-2022/author*.md | head; python3 - <<'E'
import json
n=json.load(open('entries/trepka-2022/reproduce_trepka_2022.ipynb'))
for i in (50,51): print(i,''.join(n['cells'][i]['source'])[:2500])
E
mkdir -p $TMPDIR/dev; ls executed/trepka-2022/.venv/bin | head -5; echo $TMPDIR
executed/trepka-2022/.venv/bin/python - <<'E'
import sklearn,inspect
from sklearn.manifold import _t_sne as t
print(sklearn.__version__)
print(inspect.getsource(t._kl_divergence_bh)[:3500]); print(inspect.getsource(t._joint_probabilities_nn)[-1700:])
print(inspect.getsource(t.TSNE._tsne)); s=inspect.getsource(t.TSNE._fit); print(s[-5000:])
E
```

```
The attempt on Trepka et al. 2022 is finished and handed over for verification. Of 43 claims, 21 are reproduced, 4 partially reproduced, 3 not reproduced and 15 blocked. The final check gives 0 errors and the notebook runs through. I have not verified my own work, and nothing is committed.

## 1. Outcome per claim

"Seed" means the outcome changes between five random starts of the clustering. Run 0 decides.

| Claim | Outcome |
|---|---|
| neuron-and-pair-yield | reproduced |
| simple-complex-counts | reproduced |
| fig1d-significant-ccgs | reproduced |
| table2-inhibitory-ccgs-rare | reproduced |
| fig2b-lag-grows-with-distance | reproduced |
| fig2c-efficacy-decays-with-distance | reproduced |
| fig2s1-s2-distance-every-session | reproduced |
| fig2s3-distance-within-and-between-layers | reproduced |
| distance-matching-is-close | reproduced |
| fig4a-four-clusters-chosen | reproduced |
| class-peak-efficacies | reproduced |
| fig5a-async-pairs-farther-apart | reproduced |
[... 458 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "balance(b)\|def balance" transcripts/trepka-2022/author.md; grep -n -i "best k\|silhouette.*{\|peaks at 6\|six clusters\|early_exaggeration" transcripts/trepka-2022/author.md | head -40
python3 - <<'E'
p='entries/trepka-2022/v1ccg.py'
s=open(p).read()
s=s.replace('''def embed(z, seed, threads=1):
    """t-SNE to three dimensions with MATLAB's documented defaults (criterion of fig4a-four-clusters-chosen)."""
    return MatlabTSNE(n_components=3,''','''def embed(z, seed, threads=1, kind=MatlabTSNE):
    """t-SNE to three dimensions with MATLAB's documented defaults (criterion of fig4a-four-clusters-chosen).

    kind=TSNE is the first version of this analysis: the same settings with scikit-learn's own kernel and 250 exaggerated steps.
    """
    return kind(n_components=3,''')
s=s.replace('''    return first + [embed(z, s, threads=4) for s in seeds[4:]]
''','''    return first + [embed(z, s, threads=4) for s in seeds[4:]]


def embed_first_version(z, seeds):
    """embed with scikit-learn's own kernel and exaggeration, for up to four seeds at a time."""
    with ProcessPoolExecutor(4) as pool:
        return list(pool.map(embed, [z] * len(seeds), seeds, [1] * len(seeds), [TSNE] * len(seeds)))


def affinities(z, perplexity=30):
    """The joint probabilities of the clustered values, as scikit-learn's Barnes-Hut t-SNE computes them."""
    near = NearestNeighbors(n_neighbors=3 * perplexity + 1).fit(z).kneighbors_graph(mode="distance")
    near.data **= 2
    return _t_sne._joint_probabilities_nn(near, perplexity, 0)


def divergence(p, y, freedom=1, angle=.5):
    """The Kullback-Leibler divergence that t-SNE minimizes, of an embedding y under the affinities p."""
    y = np.ascontiguousarray(y, np.float32)
    return float(_t_sne._kl_divergence_bh(y.ravel(), p, freedom, *y.shape, angle=angle, num_threads=4)[0])
''')
s=s.replace('''from sklearn.manifold import TSNE
''','''from sklearn.manifold import TSNE, _t_sne
from sklearn.neighbors import NearestNeighbors
''')
s=s.replace('''- near_coincidences: a bound for the blocked claim double-counted-spikes-rare (Methods, Data acquisition and spike sorting,
  "within 5 samples (0.167ms) and from pairs of neurons within 50 um"). It decides nothing.''','''- affinities, divergence: scikit-learn's own functions for the quantity its t-SNE minimizes, used to compare embeddings.
- near_coincidences: a rough estimate for the blocked claim double-counted-spikes-rare (Methods, Data acquisition and spike
  sorting, "within 5 samples (0.167ms) and from pairs of neurons within 50 um"). It decides nothing.''')
a=s.index('    """For pairs of neurons within `reach` um, the spikes'); b=s.index('def session_ccgs')
s=s[:a]+'''    """For pairs of neurons within `reach` um, the spikes that another neuron's spike could overlap.

    Every spike whose partner fires in the same or a neighbouring 1 ms bin is counted, as a spike 0.167 ms away always is. Bins
    that hold several spikes count as several. Only the deposited trial segments are seen, not the recording between
    them, so the counts bound the overlap within the segments and are no strict bound on the paper's count.
    """
    x = spikes > 0
    wide = x.copy()
    wide[:, 1:] |= x[:, :-1]
    wide[:, :-1] |= x[:, 1:]
    total, rows = spikes.sum((1, 2), dtype=np.int64), []
    for i, k in zip(*np.triu_indices(len(x), 1)):
        if abs(depth[i] - depth[k]) <= reach:
            rows.append((i, k, total[i], total[k], spikes[i][wide[k]].sum(dtype=np.int64), spikes[k][wide[i]].sum(dtype=np.int64)))
    return np.array(rows, float)


'''+s[b:]
open(p,'w').write(s)
E
cat > $TMPDIR/dev/build.py <<'E'
import sys,os,json,time,pickle,types
sys.path.insert(0,'entries/trepka-2022')
import matplotlib; matplotlib.use('Agg')
import v1ccg as v
import resource
src=[''.join(c['source']) if c['cell_type']=='code' else '' for c in json.load(open('entries/trepka-2022/reproduce_trepka_2022.ipynb'))['cells']]
D=os.environ['TMPDIR']+'/dev/'
if __name__=='__main__':
    t=time.time(); g={'__name__':'nb'}
    exec(src[2],g); print('load',time.time()-t,flush=True)
    real=v.embed_all
    exec(src[45].split('scores, raw')[0],g); print('emb',time.time()-t,flush=True)
    z=g['z'].astype('float32')
    fv=v.embed_first_version(z,[v.seed("fig4a-four-clusters-chosen",r) for r in range(4)]); print('first',time.time()-t,flush=True)
    st=v.code_output("ccg_attributes_large_.mat"); cl=v.code_output("cluster_outputzscore.mat"); print('dl',time.time()-t,flush=True)
    keep={k:g[k] for k in ('units','cells','pairs','sig','sig21','near21','trial_counts','fields','profile','overlap','survey','embedded')}
    pickle.dump(dict(keep=keep,fv=fv,cl=cl),open(D+'cache.pkl','wb'))
    P=v.affinities(z)
    for r in range(5): print(r,v.divergence(P,g['embedded'][r]))
    m=cl["clust_data"][()]["tsne_mtx"].astype(float); import numpy as np
    print('stored',v.divergence(P,np.concatenate([m[::2],m[1::2]])), 'unpermuted',v.divergence(P,m))
    for r in range(4): print('fv',r,v.divergence(P,fv[r],2),v.divergence(P,fv[r],1))
    print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
E
time executed/trepka-2022/.venv/bin/python $TMPDIR/dev/build.py; date -u
```

```
Exit code 143
Command timed out after 1h 0m 0s
1774:    broad = b.width_ms > s.width_ms and abs(b.template_peak_lag) <= 1 and abs(balance(b)) < .1
2586:s=s.replace("abs(balance(b)) < .1","abs(b.imbalance) < limit")
1066:    return TSNE(n_components=3, perplexity=30, early_exaggeration=4, learning_rate=500, init="random", method="barnes_hut",
1382:    return TSNE(n_components=3, perplexity=30, early_exaggeration=4, learning_rate=500, init="random", method="barnes_hut",
1740:sil["best k"] = sil.idxmax(axis=1).astype(int)
2141:       2      3      4      5      6      7      8      9     10  best k
2246:    return MatlabTSNE(n_components=3, perplexity=30, early_exaggeration=4, learning_rate=500, init="random", method="barnes_hut",
2514:       2      3      4      5      6      7      8      9     10  best k
2832:The first version of this analysis, not run here, left both at scikit-learn's values. Its silhouettes were lower and highest at six clusters. The two settings
3601:       2      3      4      5      6      7      8      9     10  best k
3638:kw=dict(n_components=3,perplexity=30,early_exaggeration=4,learning_rate=500,init='random',angle=.5,max_iter=1000,min_grad_norm=1e-10,n_iter_without_progress=1000,random_state=1,n_jobs=1)
3770:       2      3      4      5      6      7      8      9     10  best k
802 included neurons, 68579 pairs, 10246 significant, in 113 s
load 114.53519892692566
Checksum of the clustered values: 2914176698
5 t-SNE runs on 20492 CCGs in 677 s
emb 791.3733196258545
```

**Agent calls Bash**

```bash
date -u; pkill -f dev/build.py; sed -n 1755,1770p transcripts/trepka-2022/author.md; sed -n 2125,2160p transcripts/trepka-2022/author.md | cut -c1-200
python3 - <<'E'
p='entries/trepka-2022/v1ccg.py'
s=open(p).read()
s=s.replace('''    """embed with scikit-learn's own kernel and exaggeration, for up to four seeds at a time."""
    with ProcessPoolExecutor(4) as pool:''','''    """embed with scikit-learn's own kernel and exaggeration, for up to four seeds at a time.

    The processes are started afresh: one forked after embed_all has used threads would hang.
    """
    with ProcessPoolExecutor(4, mp_context=get_context("spawn")) as pool:''')
s=s.replace('''from concurrent.futures import ProcessPoolExecutor
''','''from concurrent.futures import ProcessPoolExecutor
from multiprocessing import get_context
''')
open(p,'w').write(s)
E
cat > $TMPDIR/dev/load.py <<'E'
import sys,os,json,pickle
sys.path.insert(0,'entries/trepka-2022')
import matplotlib; matplotlib.use('Agg')
D=os.environ['TMPDIR']+'/dev/'
src=json.load(open('entries/trepka-2022/reproduce_trepka_2022.ipynb'))['cells']
g={'__name__':'nb'}; exec(''.join(src[2]['source']),g)
pickle.dump({k:g[k] for k in ('units','cells','pairs','sig','sig21','near21','trial_counts','fields','profile','overlap','survey')},open(D+'data.pkl','wb'))
E
cat > $TMPDIR/dev/dl.py <<'E'
import sys,os,pickle
sys.path.insert(0,'entries/trepka-2022')
import v1ccg as v
cl=v.code_output("cluster_outputzscore.mat")["clust_data"][()]
pickle.dump(dict(labels=cl["labels"],tsne=cl["tsne_mtx"]),open(os.environ['TMPDIR']+'/dev/cl.pkl','wb')); print('dl ok')
E
cat > $TMPDIR/dev/hang.py <<'E'
import sys,time
sys.path.insert(0,'entries/trepka-2022')
import numpy as np, v1ccg as v
if __name__=='__main__':
    z=np.random.default_rng(0).normal(size=(1200,21)).astype('float32'); t=time.time()
    a=v.embed_all(z,[1,2,3,4,5]); print('main',time.time()-t,flush=True)
    b=v.embed_first_version(z,[1,2,3,4]); print('first',time.time()-t)
    P=v.affinities(z); print([v.divergence(P,q) for q in a],[v.divergence(P,q,2) for q in b])
    m=v.MatlabTSNE(n_components=3,perplexity=30,early_exaggeration=4,learning_rate=500,init='random',max_iter=1000,min_grad_norm=1e-10,n_iter_without_progress=1000,random_state=1,n_jobs=1).fit(z); print('own attribute',m.kl_divergence_)
E
PY=executed/trepka-2022/.venv/bin/python
(timeout 300 $PY $TMPDIR/dev/load.py; echo load $?) & (timeout 200 $PY $TMPDIR/dev/dl.py; echo dl $?) & (timeout 200 $PY $TMPDIR/dev/hang.py; echo hang $?) & wait; date -u
```

```
Exit code 143
Tue Dec 29 08:43:39 UTC 2026
```

**Agent**

`pkill -f` matched its own shell. I'll check for leftover processes first, then rerun.

**Agent calls Bash**

```bash
ps aux | grep -i "[p]ython" | cut -c1-150; ls -la $TMPDIR/dev; grep -c 'spawn' entries/trepka-2022/v1ccg.py
```

```
total 12
drwxr-xr-x 2 runner runner 4096 Dec 29 07:43 .
drwx------ 7 runner runner 4096 Dec 29 07:42 ..
-rw-r--r-- 1 runner runner 1476 Dec 29 07:43 build.py
0
```

**Agent calls Bash**

```bash
sed -n 1755,1770p transcripts/trepka-2022/author.md; sed -n 2125,2160p transcripts/trepka-2022/author.md | cut -c1-200
python3 - <<'E'
p='entries/trepka-2022/v1ccg.py'
s=open(p).read()
s=s.replace('''    """embed with scikit-learn's own kernel and exaggeration, for up to four seeds at a time."""
    with ProcessPoolExecutor(4) as pool:''','''    """embed with scikit-learn's own kernel and exaggeration, for up to four seeds at a time.

    The processes are started afresh: one forked after embed_all has used threads would hang.
    """
    with ProcessPoolExecutor(4, mp_context=get_context("spawn")) as pool:''')
s=s.replace('''from concurrent.futures import ProcessPoolExecutor
''','''from concurrent.futures import ProcessPoolExecutor
from multiprocessing import get_context
''')
open(p,'w').write(s)
E
cat > $TMPDIR/dev/load.py <<'E'
import sys,os,json,pickle
sys.path.insert(0,'entries/trepka-2022')
import matplotlib; matplotlib.use('Agg')
D=os.environ['TMPDIR']+'/dev/'
src=json.load(open('entries/trepka-2022/reproduce_trepka_2022.ipynb'))['cells']
g={'__name__':'nb'}; exec(''.join(src[2]['source']),g)
pickle.dump({k:g[k] for k in ('units','cells','pairs','sig','sig21','near21','trial_counts','fields','profile','overlap','survey')},open(D+'data.pkl','wb'))
E
cat > $TMPDIR/dev/dl.py <<'E'
import sys,os,pickle
sys.path.insert(0,'entries/trepka-2022')
import v1ccg as v
cl=v.code_output("cluster_outputzscore.mat")["clust_data"][()]
pickle.dump(dict(labels=cl["labels"],tsne=cl["tsne_mtx"]),open(os.environ['TMPDIR']+'/dev/cl.pkl','wb')); print('dl ok')
E
cat > $TMPDIR/dev/hang.py <<'E'
import sys,time
sys.path.insert(0,'entries/trepka-2022')
import numpy as np, v1ccg as v
if __name__=='__main__':
    z=np.random.default_rng(0).normal(size=(1200,21)).astype('float32'); t=time.time()
    a=v.embed_all(z,[1,2,3,4,5]); print('main',time.time()-t,flush=True)
    b=v.embed_first_version(z,[1,2,3,4]); print('first',time.time()-t)
    P=v.affinities(z); print([v.divergence(P,q) for q in a],[v.divergence(P,q,2) for q in b])
    m=v.MatlabTSNE(n_components=3,perplexity=30,early_exaggeration=4,learning_rate=500,init='random',max_iter=1000,min_grad_norm=1e-10,n_iter_without_progress=1000,random_state=1,n_jobs=1).fit(z); print('own attribute',m.kl_divergence_)
E
PY=executed/trepka-2022/.venv/bin/python
(timeout 300 $PY $TMPDIR/dev/load.py; echo load $?) & (timeout 200 $PY $TMPDIR/dev/dl.py; echo dl $?) & (timeout 200 $PY $TMPDIR/dev/hang.py; echo hang $?) & wait; date -u
```

````
N = len(sig)


def describe(lab):
    """Template and lag measures of the four classes, over the CCGs in both directions."""
    rows = []
    for c in range(4):
        x = both[lab == c]
        t = x.mean(0)
        rows.append(dict(name=NAMES[c], ccgs=len(x), template_peak_lag=int(lags21[t.argmax()]), width_ms=v.half_width(t),
                         density_before=t[:10].sum(), density_after=t[11:].sum(), median_abs_lag=np.median(np.abs(lags21[x.argmax(1)])),
                         mean_abs_lag=np.abs(lags21[x.argmax(1)]).mean()))
    return pd.DataFrame(rows).set_index("name")


def judge_classes(d):
timeout 600 env/bin/python dev.py --load nb2.py > nb2.out 2>&1; head -c 26000 nb2.out
```

**Agent calls Bash**
[... 42 more lines not kept]
````

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/edit1.py <<'E'
import json,hashlib
p='entries/trepka-2022/reproduce_trepka_2022.ipynb'
n=json.load(open(p)); C=n['cells']
byid={c['id']:c for c in C}
src=lambda c:''.join(c['source'])
def put(c,s): c['source']=s.splitlines(keepends=True)
def rep(i,a,b,count=1):
    s=src(C[i]); assert s.count(a)>=1,(i,a); put(C[i],s.replace(a,b))
def new(kind,s,tag=None):
    c=dict(cell_type=kind,id=hashlib.sha1(s.encode()).hexdigest()[:8],metadata={'tags':[tag]} if tag else {},source=s.splitlines(keepends=True))
    if kind=='code': c.update(execution_count=None,outputs=[])
    return c
rep(7,'''"lag 432": r[431] if len(r) > 431 else np.nan,''','''"lag 432": (z[:, 432:] * z[:, :t - 432]).mean(),''')
rep(7,'''"at lag": int(r.argmax()) + 1})''','''"at lag": int(r.argmax()) + 1, "lags searched": f"1 to {len(r)}"})''')
rep(123,"i, k, ni, nk, near_i, near_k, same = a.T","i, k, ni, nk, near_i, near_k = a.T")
rep(123,'''print("Upper bounds on the paper's count, by what the 20% is a share of:")''','''print("By what the 20% is a share of (bounds for the deposited trial segments only, not for the whole recording):")''')
readme=[new('markdown','''### What the dataset's README says

The statements about the README in this notebook rest on this section of it.'''),
new('code','''text = (v.DATA_DIR / "README.md").read_text(encoding="utf-8-sig")
print("SHA-256 of README.md:", hashlib.sha256(text.encode("utf-8-sig")).hexdigest(), "\\n")
print(text[text.index("## Data format"):text.index("## Data usage")])''','dataset-readme')]
rep(2,"import time\nimport zlib","import hashlib\nimport time\nimport zlib")
first=[new('markdown','''### The first t-SNE version

The first version of the clustering used scikit-learn's own kernel (two degrees of freedom in three dimensions) and 250 exaggerated
steps. It departs from MATLAB's documentation, so it decides nothing. It is run here for the first four seeds, to show what the
change of settings did.'''),
new('code','''t0 = time.time()
earlier = v.embed_first_version(z.astype(np.float32), [v.seed("fig4a-four-clusters-chosen", r) for r in range(4)])
rows = {}
for r, y in enumerate(earlier):
    y = y.astype(float)
    rows[r] = {k: v.silhouette_sq(y, v.kmeans(y, k, v.seed("fig4a-four-clusters-chosen", r)).labels_) for k in range(2, 11)}
old = pd.DataFrame(rows).T
old["best k"] = old.idxmax(axis=1).astype(int)
print("Silhouette by number of clusters with scikit-learn's own kernel and exaggeration (rows: seed runs):"); print(old.round(3).to_string())
print(f"{time.time() - t0:.0f} s")''','variant-first-tsne')]
diverge=[new('markdown','''### How good an optimum each embedding is

t-SNE minimizes a Kullback-Leibler divergence. Here it is computed for each run and for the authors' stored embedding, all under the
affinities of this notebook's clustered values and with one degree of freedom. A lower value is a better optimum.'''),
new('code','''p_near = v.affinities(z.astype(np.float32))
stored_map = np.concatenate([their_map[::2], their_map[1::2]])          # the order of this notebook's CCGs
kl = {f"run {r}": v.divergence(p_near, embedded[r]) for r in RUNS}
kl["authors' stored embedding"] = v.divergence(p_near, stored_map)
kl["stored embedding, rows shuffled (reference)"] = v.divergence(p_near, stored_map[np.random.default_rng(v.seed("fig4a-four-clusters-chosen") + 1).permutation(len(stored_map))])
print("Kullback-Leibler divergence:"); print(pd.Series(kl).round(4).to_string())
print("Agreement of each run's classes with the stored ones:", {f"run {r}": round(float((lab == SOURCES[r]).mean()), 3) for r in RUNS})''','tsne-divergence')]
draws=[new('markdown','''### Random directions against random clusterings

Each outcome above rests on one clustering and one random choice of direction per pair. Here the clusters are held fixed and the
directions drawn 200 times, for each of the five runs and for the authors' stored clusters. The draws come from a second generator of each
claim. Both Table 1 claims are judged on the same draws, those of `table1-layer-effect-beyond-distance`. The row "p-values only" reads the
partial rule of `fig5c-within-vs-between-layers` ("when the first three hold") as asking for the p-values of the sharp, forward and
reverse classes and not for their tolerances.'''),
new('code','''DRAWS = 200
SHORT = {"reproduced": "R", "partially_reproduced": "P", "not_reproduced": "N"}


def judge_within_p(d):
    full = judge_within(d)
    return "partially_reproduced" if full == "not_reproduced" and all(d[f"p, {m}"] < 1e-5 for m in ("sharp", "forward", "reverse")) else full


def layered(claim):
    wanted, directed, judge = layer_tests[claim]
    return lambda lab, swap: [pairing(lab, swap, a, b, directed) for a, b in wanted], {claim: judge}


REPEATED = {"class-sizes": (sizes, {"class-sizes": judge_sizes}),
            "fig5c-within-vs-between-layers": (share_within, {"fig5c-within-vs-between-layers": judge_within, "  the same, p-values only": judge_within_p}),
            "table1-layer-effect-beyond-distance": (layer_regression, {"table1-layer-effect-beyond-distance": judge_layer, "table1-distance-effect": judge_distance}),
            "fig5d-simple-leads-complex": (leads, {"fig5d-simple-leads-complex": judge_leads}),
            **{c: layered(c) for c in ("fig6b-sharp-within-input-layers", "fig7b-forward-into-layer23")}}
counts, kept = {}, {}
for claim, (test, judges) in REPEATED.items():
    for r, labels in [*SOURCES.items(), ("stored", lab)]:
        rng = np.random.default_rng(v.seed(claim, 0 if r == "stored" else r) + 1)
        results = [test(labels, rng.random(N) < .5) for _ in range(DRAWS)]
        kept[claim, r] = results
        for name, judge in judges.items():
            c = pd.Series([SHORT[judge(d)] for d in results]).value_counts()
            counts.setdefault(name, {})[r if r == "stored" else f"run {r}"] = "/".join(str(c.get(q, 0)) for q in "RPN")
print(f"Outcomes over {DRAWS} draws of the directions with the clusters fixed, as reproduced/partial/not:"); print(pd.DataFrame(counts).T.to_string())


def spread(claim, value, r=0):
    q = [value(d) for d in kept[claim, r]]
    return " to ".join(f"{a:.3g}" for a in np.quantile(q, [.025, .975])) + f", median {np.median(q):.3g}"


print("\\nMiddle 95% of the draws:")
for r in (0, "stored"):
    print(" ", "run 0" if r == 0 else "stored clusters")
    print("    sharp pairs:", spread("class-sizes", lambda d: d["sharp pairs"], r), "; async, % of all:", spread("class-sizes", lambda d: d["async, % of all"], r), "; sync, % of all:", spread("class-sizes", lambda d: d["sync, % of all"], r))
    for m in NAMES:
        print(f"    within a layer, {m}:", spread("fig5c-within-vs-between-layers", lambda d: d[f"within, {m}"], r))
    print("    p of the broad share:", spread("fig5c-within-vs-between-layers", lambda d: d["p, broad"], r))
    for m in ("sharp", "broad", "async"):
        print(f"    layer coefficient, {m}:", spread("table1-layer-effect-beyond-distance", lambda d: d[f"layer, {m}"], r), "; p:", spread("table1-layer-effect-beyond-distance", lambda d: d[f"layer p, {m}"], r))
    print("    6 with 6, p across classes:", spread("fig6b-sharp-within-input-layers", lambda t: t[2]["p"], r))
    print("    4c-alpha to 2/3, p across classes:", spread("fig7b-forward-into-layer23", lambda t: t[3]["p"], r))
    print("    simple against complex, reading (b) p:", spread("fig5d-simple-leads-complex", lambda d: d["(b) p, class sizes"], r))''','direction-draws')]
C[122:122]=diverge+draws       # after the stored-cluster conclusion (cell 121)
C[49:49]=first
C[6:6]=readme
json.dump(n,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
E
cp entries/trepka-2022/reproduce_trepka_2022.ipynb $TMPDIR/dev/orig.ipynb
python3 $TMPDIR/dev/edit1.py; git diff --stat
cat > $TMPDIR/dev/try.py <<'E'
import sys,os,json,pickle,time,zlib,hashlib
sys.path.insert(0,'entries/trepka-2022')
import matplotlib; matplotlib.use('Agg')
D=os.environ['TMPDIR']+'/dev/'
import numpy as np, pandas as pd, statsmodels.api as sm, matplotlib.pyplot as plt
from scipy import stats
import v1ccg as v
g=dict(__name__='nb',zlib=zlib,hashlib=hashlib,time=time,np=np,pd=pd,sm=sm,plt=plt,stats=stats,v=v,started=time.time())
g.update(pickle.load(open(D+'data.pkl','rb'))); cl=pickle.load(open(D+'cl.pkl','rb'))
pd.set_option("display.width",250); pd.set_option("display.max_columns",40)
C=json.load(open('entries/trepka-2022/reproduce_trepka_2022.ipynb'))['cells']; code=[''.join(c['source']) for c in C if c['cell_type']=='code']
f=lambda k:next(s for s in code if k in s)
def run(s): t=time.time(); exec(s,g); print(f'[{time.time()-t:.1f}s]\n',flush=True)
run(f('README.md"')); run(f('"lag 432"')); run(f('either.max') if any('either.max' in s for s in code) else f('both_together'))
s=f('embed_all('); run(s.split('print("Checksum')[0])
g['N']=len(g['sig'])
lab21=cl['labels'].astype(int)-1; raw=np.concatenate([lab21[::2],lab21[1::2]])
g['RUNS']=range(1); g['raw']={0:raw}; g['their_map']=cl['tsne'].astype(float); g['their_labels']=lab21; g['embedded']=[np.concatenate([g['their_map'][::2],g['their_map'][1::2]])]
run(f('def describe(')); 
for k in ('def draw(','def sizes(','def ranks(','def share_within(','def layer_regression(','def leads(','LEVEL = ','def judge_6b(','def judge_7b('):
    s=f(k); 
    i=min([x for x in (s.find('\nby_run('),s.find('\nprint(f"Level'),s.find('\npairings(')) if x>0] or [len(s)]); run(s[:i])
g['lab']=v.name_classes(g['both'],raw)
g['layer_tests']={"fig6b-sharp-within-input-layers": ([("4c-alpha",) * 2, ("4c-beta",) * 2, ("6",) * 2], False, g['judge_6b']),"fig7b-forward-into-layer23": ([(a, "2/3") for a in ("6", "5", "4c-beta", "4c-alpha", "4A/B")], True, g['judge_7b'])}
run(f('stored_map =')); run(f('DRAWS = 200').replace('DRAWS = 200','DRAWS = 20'))
E
timeout 280 executed/trepka-2022/.venv/bin/python $TMPDIR/dev/try.py; date -u
```

```
entries/trepka-2022/reproduce_trepka_2022.ipynb | 176 +++++++++++++++++++++++-
 entries/trepka-2022/v1ccg.py                    |  49 +++++--
 2 files changed, 211 insertions(+), 14 deletions(-)
SHA-256 of README.md: 7bc01fbb2366e38af54c6af7faa95c10424c862bfdea7d3001450de448d5f184 

## Data format
The data for each session is formatted as a MATLAB structure named **data**. The **data** structure contains the following fields:

- **spiketrain**: array of size `n_trials` x `n_timepoints` x `n_neurons`. Spikes were binned with 1 ms resolution, from 100 ms before stimulus onset to 1000 ms after stimulus onset.
- **Cluster_celltype**: array of size `n_neurons`. The putative waveform class for each neuron.   0 corresponds to axonal-spiking, 1 to fast-spiking, 2 to regular-spiking medium, and 3 to regular-spiking long.
- **Cluster_celldepth**: array of size `n_neurons`. The depth of each neuron in microns. 0 is deeper and closer to the tip of the electrode.
- **Cluster_Included**: array of size `n_neurons`. Indicates whether a neuron is included for further analysis. A value of 1 indicates the neuron is included and 0 indicates the neuron is not included. The inclusion criteria are based on visual responsiveness and minimum firing rate.
- **Cluster_celllayer**: array of size `n_neurons`. The putative cortical layer of each cell.   1 corresponds to layer 6, 2 to layer 4c, 3 to layer 4A/B, 4 to layer 2, and 5 to white-matter.
- **MI_max**: array of size `n_neurons`. The modulation ratio of each neuron (F1/F0). Putative simple and complex cells have modulation ratios larger and smaller than one, respectively. 

See https://github.com/et22/functional_connections_macaque_v1 for analysis code, intermediate analysis output files, and instructions for replicating figures.

[0.0s]

Fields with one value per trial, by session:
[... 100 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/edit2.py <<'E'
import json
p='entries/trepka-2022/reproduce_trepka_2022.ipynb'
n=json.load(open(p)); C=n['cells']
def rep(a,b):
    hits=[c for c in C if a in ''.join(c['source'])]
    assert len(hits)==1,(len(hits),a)
    hits[0]['source']=''.join(hits[0]['source']).replace(a,b).splitlines(keepends=True)
rep('''correlation at a lag of 144 or 432 trials is not the largest in any session.''','''correlation at a lag of 144 or 432 trials is not the largest in any session (in session 4 the search for the largest stops at 359 trials, and
lag 432 is computed on its own, -0.037).''')
rep('''imbalance, the difference over the sum of the two sides, of less than 0.1, fixed before the classes were seen. The table shows other limits.''','''imbalance, the difference over the sum of the two sides, of less than 0.1. That limit is this notebook's own assumption, and the outcome
of run 0 rests on it. The table shows other limits.''')
rep('''The first version of this analysis, not run here, left both at scikit-learn's values. Its silhouettes were lower and highest at six clusters. The two settings
were then set from MATLAB's documentation, which the criterion asks for.''','''The first version of this analysis left both at scikit-learn's values. Its silhouettes were lower and highest at six clusters. The two settings
were then set from MATLAB's documentation, which the criterion asks for. The first version is run again below, under "The first t-SNE version".''')
rep('''corrected level of 0.0021. The four percentages in run 0 lie between 0.82 and 1.48%. In run 1 the uncorrected p is below 0.05.''','''corrected level of 0.0021. The four percentages in run 0 lie between 0.82 and 1.48%. In run 1 the uncorrected p is below 0.05. This is a
test without a significant result in a small sample, as in the paper. It does not show that the proportions are equal.''')
rep('''its Results to the printed digits.''','''its Results closely. The one value that differs in the printed digits is the coefficient of signal correlation for peak lag, -0.378 here and
-0.37 in the paper.''')
rep('''### A bound on double-counted spikes''','''### A rough estimate of double-counted spikes''')
rep('''`double-counted-spikes-rare` is blocked, as 1 ms bins cannot show spikes 0.167 ms apart. They do bound the count from above.''','''`double-counted-spikes-rare` is blocked, as 1 ms bins cannot show spikes 0.167 ms apart. Counting every spike with a partner's spike in the same or
a neighbouring bin gives at least the overlap within the deposited trial segments. The paper may have counted over the whole recording, which
the dataset does not hold, so these counts are no strict bound on the paper's.''')
rep('''The bounds are 681 pairs (share of either neuron's spikes) and 33 (share of both together). Neither is tight enough to test the paper's
count of 7.''','''The counts are 687 pairs (share of either neuron's spikes) and 33 (share of both together). Neither can test the paper's count of 7, and
nothing is decided from them.''')
rep('''The README says that depth 0 is''','''The README (printed above) says that depth 0 is''')
json.dump(n,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
E
python3 $TMPDIR/dev/edit2.py && python3 tools/entry.py check entries/trepka-2022; sed -i 's/runtime_minutes: 15/runtime_minutes: 25/' entries/trepka-2022/entry.yaml
grep -n "add_argument\|max.minutes" tools/entry.py | head -20; tail -4 $TMPDIR/dev/orig.ipynb | head -3; git diff --stat; date -u
```

**Agent calls Bash**

```bash
timeout 3400 python3 tools/entry.py run entries/trepka-2022 2>&1 | tail -15; date -u; python3 - <<'E'
import json
n=json.load(open('executed/trepka-2022/reproduce_trepka_2022.ipynb'))
for i,c in enumerate(n['cells']):
    t=c['metadata'].get('tags',[])
    if any(x in t for x in ('variant-first-tsne','tsne-divergence','direction-draws','bound-double-counted','finding-no-condition-labels')) or 'embed_all(' in ''.join(c['source']):
        print('=====',i,t); print(''.join(''.join(o.get('text',o.get('traceback',''))) for o in c['outputs']))
E
```

```
0 error(s)
29:that takes longer than --max-minutes fails, even if it ran without error.
562:                   max_minutes: float) -> int:
568:    if lock(entry_dir, version) or run(entry_dir, output_dir, timeout, max_minutes, fresh=True):
615:def reusable(entry_dir: Path, output_dir: Path, max_minutes: float) -> dict | None:
626:            if not r["ok"] or r["seconds"] > max_minutes * 60 or file_hash(output_dir / r["notebook"]) != r["sha256"]:
633:def run(entry_dir: Path, output_dir: Path, timeout: int, max_minutes: float, fresh: bool = False) -> int:
635:    stamp = None if fresh else reusable(entry_dir, output_dir, max_minutes)
671:        if ok and seconds > max_minutes * 60:
673:            error = f"took {seconds / 60:.0f} minutes; the limit is {max_minutes:.0f}"
735:    parser.add_argument("command", choices=["lock", "check", "run", "all", "handover", "upgrade-python", "hash"])
736:    parser.add_argument("entry", type=Path, nargs="+",
738:    parser.add_argument("--output-dir", type=Path, help="where executed notebooks go")
739:    parser.add_argument("--timeout", type=int, default=3600, help="seconds allowed per cell")
740:    parser.add_argument("--max-minutes", type=float, default=60,
742:    parser.add_argument("--fresh", action="store_true",
744:    parser.add_argument("--python", help="lock: the Python version to lock for (default: the entry's); "
746:    parser.add_argument("--before", type=Path, help="upgrade-python: the executed notebooks to compare with "
781:                              args.timeout, args.max_minutes)
791:    return run(entry_dir, output_dir, args.timeout, args.max_minutes, args.fresh)
[... 8 more lines not kept]
```

```
Installed kernelspec registry-trepka-2022 in executed/trepka-2022/.venv/share/jupyter/kernels/registry-trepka-2022
pass  reproduce_trepka_2022.ipynb  (1732 s)
Tue Dec 29 09:17:34 UTC 2026
===== 9 ['finding-no-condition-labels']
Fields with one value per trial, by session:
  1 1440 trials: none
  2 2160 trials: none
  3 2160 trials: none
  4 720 trials: none
  5 2160 trials: none

Could the order itself carry the condition? Mean correlation of the population's response between trials a fixed lag apart.
If trials cycled through 144 or 432 conditions, or were sorted by condition, one lag would stand out.
 session  lag 1  lag 36  lag 144  lag 432  95th percentile of all lags  largest  at lag lags searched
       1  0.124   0.099    0.060   -0.016                        0.099    0.137      15      1 to 719
       2  0.060   0.019    0.007   -0.003                        0.021    0.060       1     1 to 1079
       3  0.060   0.079    0.043    0.013                        0.063    0.091      13     1 to 1079
       4 -0.031   0.005    0.046   -0.037                        0.031    0.058     353      1 to 359
       5  0.078   0.031   -0.001   -0.018                        0.026    0.078       1     1 to 1079

[... 78 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,2125p transcripts/trepka-2022/author.md | grep -n -i "sharp\|density_\|median_abs_lag\|template" | cut -c1-170 | tail -45
cat > $TMPDIR/dev/edit3.py <<'E'
import json
h='entries/trepka-2022/v1ccg.py'; s=open(h).read()
a=s.index('def embed_first_version'); b=s.index('def affinities'); s=s[:a]+s[b:]
s=s.replace('from multiprocessing import get_context\n',''); assert 'get_context' not in s
open(h,'w').write(s)
p='entries/trepka-2022/reproduce_trepka_2022.ipynb'
n=json.load(open(p)); C=n['cells']
def find(a):
    hits=[i for i,c in enumerate(C) if a in ''.join(c['source'])]; assert len(hits)==1,(hits,a); return hits[0]
def rep(a,b):
    c=C[find(a)]; c['source']=''.join(c['source']).replace(a,b).splitlines(keepends=True)
def md(after,s,id):
    C.insert(find(after)+1,dict(cell_type='markdown',id=id,metadata={},source=s.splitlines(keepends=True)))
rep('''change of settings did.''','''change of settings did.'''); 
rep('''It is run here for the first four seeds, to show what the
change of settings did.''','''It is run here once, under the claim's
seed, to show what the change of settings did.''')
c=C[find('earlier = v.embed_first_version')]
c['source']='''t0 = time.time()
s0 = v.seed("fig4a-four-clusters-chosen")
earlier = v.embed(z.astype(np.float32), s0, threads=4, kind=v.TSNE).astype(float)
old = pd.Series({k: v.silhouette_sq(earlier, v.kmeans(earlier, k, s0).labels_) for k in range(2, 11)})
print("Silhouette by number of clusters with scikit-learn's own kernel and exaggeration, claim's seed:"); print(old.to_frame().T.round(3).to_string(index=False))
print("Highest at k =", old.idxmax(), f"; {time.time() - t0:.0f} s")'''.splitlines(keepends=True)
md('old.idxmax()','''With scikit-learn's own settings the silhouette is highest at six clusters, and it is lower at every number of clusters than in run 0
above. `fig4a-four-clusters-chosen` would not be reproduced with them, so its outcome depends on following MATLAB's documentation.''','a1f0c2d1')
md('stored_map = np.concatenate','''The five runs end at nearly the same divergence, 3.072 to 3.078, and run 0 is not a poorer optimum than the others. The authors' stored
embedding has 3.150 under these affinities, slightly higher. MATLAB minimized under its own affinities, which may differ a little, so this
does not rank the two programs. It does show that embeddings of about equal quality give different classes, and that the runs that fall short
do not do so for lack of convergence.''','a1f0c2d2')
md('DRAWS = 200','''Two kinds of shortfall can be told apart in run 0. The clusters decide `class-sizes` (never reproduced in 200 draws), `fig5d-simple-leads-complex`
and `fig6b-sharp-within-input-layers` (partial in all 200) and mostly `fig5c-within-vs-between-layers` (not reproduced in 165). The draw of
directions decides the others. With run 0's clusters `table1-layer-effect-beyond-distance` is reproduced in 144 draws, partial in 47 and not
reproduced in 9, so the outcome of the claim's own draw is the rarest of the three. `fig7b-forward-into-layer23` is reproduced in 183 and partial in
17. `table1-distance-effect` goes the other way, reproduced in 63 and partial in 136. The outcomes recorded are still those of each claim's own
seed, as the protocol fixes, and these three are not stable.

With the authors' stored clusters each claim is reproduced in at least 191 of 200 draws. If the partial rule of
`fig5c-within-vs-between-layers` asked for p-values alone, that claim would be partially reproduced in run 0 and not "not reproduced".''','a1f0c2d3')
rep('''holds 1,472 to 2,528 pairs over the five seeds. Runs 2 and 3''','''holds 1,472 to 2,528 pairs over the five seeds. With run 0's clusters no other draw of directions reproduces the claim (0 of 200, see "Random
directions against random clusterings"). Runs 2 and 3''')
rep('''mostly within layers (0.595 to 0.650) and both asynchronous classes mostly between them (within 0.198 to 0.307). Runs 2 and 3 are
reproduced, run 1 partially, and runs 0 and 4 not.''','''mostly within layers (0.595 to 0.650) and both asynchronous classes mostly between them (within 0.198 to 0.307). Runs 2 and 3 are
reproduced, run 1 partially, and runs 0 and 4 not. The partial rule is read here as asking for tolerance and p-value of the sharp, forward and
reverse classes. Read as asking for their p-values alone, it would make run 0 partially reproduced. With run 0's clusters 165 of 200 other
draws of directions are not reproduced either (see "Random directions against random clusterings").''')
rep('''p = 0.047). So one of the three effects holds, and the criterion asks for two. Runs 2 and 3 are reproduced, run 1 partially, and runs 0 and 4 not.''','''p = 0.047). So one of the three effects holds, and the criterion asks for two. Runs 2 and 3 are reproduced, run 1 partially, and runs 0 and 4 not.
**This outcome is not stable.** It turns on the random direction of each pair: with the same clusters, 144 of 200 other draws are reproduced, 47
partial and 9 not (see "Random directions against random clusterings"). It is recorded because the claim's own seed decides, and it is weak evidence
against the claim.''')
rep('''broad class shows no significant effect of distance there (p = 0.32 and 0.62).''','''broad class shows no significant effect of distance there (p = 0.32 and 0.62). This outcome is not stable either: with run 0's clusters, 63 of
200 other draws of directions are reproduced, 136 partial and 1 not.''')
rep('''mirrored axis, the claim fails.''','''mirrored axis, the claim fails. With run 0's clusters all 200 other draws of directions are partial too, so the shortfall comes from the clusters.''')
rep('''126 and 129) are the paper's. Runs 2 and 3 are reproduced, runs 0 and 1 partially, and run 4 is not.''','''126 and 129) are the paper's. Runs 2 and 3 are reproduced, runs 0 and 1 partially, and run 4 is not. With run 0's clusters all 200 other draws of
directions are partial too, so the shortfall comes from the clusters.''')
rep('''reverse exchanged the claim fails.
''' if False else '''just above it. The other four runs are reproduced.''','''just above it. The other four runs are reproduced, and with run 0's
clusters so are 183 of 200 other draws of directions, so the miss comes from the claim's own draw.''')
rep('''right order with p = 5e-5, where the paper gives p below 1e-5. So the outcomes above that fall short differ from the
paper in the t-SNE and its random start, not in the CCGs, the layers or the tests.''','''right order with p = 5e-5, where the paper gives p below 1e-5. So the outcomes above that fall short differ from the
paper in the substituted t-SNE, its random start and the random directions, not in the CCGs, the layers or the tests. They are not evidence against
the paper.''')
i=find('| neuron-and-pair-yield | reproduced |')
s=''.join(C[i]['source'])
a='''seed-sensitive outcomes all depend on this step, and with the authors' stored clusters each of these claims is reproduced.'''
assert a in s
s=s.replace(a,'''seed-sensitive outcomes all depend on these two steps, and with the authors' stored clusters each of these claims is reproduced. The seven
that fall short are therefore put down to the substituted t-SNE, its random start and the random directions. They are not evidence against the
paper. Three outcomes turn on the draw of directions alone: with run 0's clusters most other draws reproduce
`table1-layer-effect-beyond-distance` (144 of 200) and `fig7b-forward-into-layer23` (183), and most make `table1-distance-effect` partial (136).''')
C[i]['source']=s.splitlines(keepends=True)
json.dump(n,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
r='entries/trepka-2022/README.md'; s=open(r).read()
def rr(a,b):
    global s; assert a in s,a; s=s.replace(a,b)
rr('''The seven outcomes that fall short all come from the clustering. Its t-SNE starts at random, and the classes change with the start.
Under other seeds each of these claims is reproduced, and with the clusters the authors stored in their repository all of them
are. The CCGs themselves equal the authors' stored ones for every pair.''','''The seven outcomes that fall short rest on two random steps: the t-SNE behind the clusters, here a substitute for MATLAB's, and the
direction in which each pair is read. Under other seeds each of these claims is reproduced, and with the clusters the authors stored
in their repository all of them are. They are not evidence against the paper. Three outcomes turn on the direction draw alone. With the same
clusters, 144 of 200 other draws reproduce the layer effect of Table 1 and 183 reproduce Figure 7b, and 136 make the distance effect of Table 1
only partly reproduced. The CCGs themselves equal the authors' stored ones for every pair.''')
rr("It takes 10 to 15 minutes, most of it five t-SNE runs.","It takes about 20 minutes, most of it six t-SNE runs.")
open(r,'w').write(s)
E
python3 $TMPDIR/dev/edit3.py && sed -i 's/runtime_minutes: 25/runtime_minutes: 20/' entries/trepka-2022/entry.yaml && python3 tools/entry.py check entries/trepka-2022
grep -n -i "bound\|rather\|—" entries/trepka-2022/*.{py,md} | head; grep -n "—\| rather" entries/trepka-2022/*.ipynb | head -3
```

```
1090:def half_width(template):
1091:    """Full width at half of the maximum of a template over lags -10 to 10, with interpolated crossings."""
1092:    return peak_width_interp(template[None])[0]
1096:    """Relabel four clusters as 0 sharp, 1 broad, 2 forward, 3 reverse. ccg21 has lags -10 to 10.
1098:    The two clusters with the smallest mean absolute peak lag are synchronous, the narrower template
1099:    sharp; forward has more density where the reference leads (positive lags).
1753:NAMES = ["sharp", "broad", "forward", "reverse"]
1759:    """Template and lag measures of the four classes, over the CCGs in both directions."""
1764:        rows.append(dict(name=NAMES[c], ccgs=len(x), template_peak_lag=int(lags21[t.argmax()]), width_ms=v.half_width(t),
1765:                         density_before=t[:10].sum(), density_after=t[11:].sum(), median_abs_lag=np.median(np.abs(lags21[x.argmax(1)])),
1772:    balance = lambda q: (q.density_after - q.density_before) / (q.density_after + q.density_before)
1773:    sharp = s.template_peak_lag == 0 and s.width_ms == d.width_ms.min()
1774:    broad = b.width_ms > s.width_ms and abs(b.template_peak_lag) <= 1 and abs(balance(b)) < .1
1775:    sides = f.density_after > f.density_before and r.density_before > r.density_after
1776:    lag = all(abs(q.median_abs_lag - 3) <= 1 for q in (f, r))
1777:    if sharp and broad and sides and lag:
1779:    return "partially_reproduced" if sides and lag and (sharp or broad) else "not_reproduced"
1784:print("Paper: median absolute lag of the asynchronous classes 3 ms; the sharp template peaks at 0, the broad one at about -1 and 1")
1837:    return {"sharp pairs": n[0], "async, % of all": 100 * n[2:].sum() / len(pairs), "sync, % of all": 100 * n[:2].sum() / len(pairs),
1897:    p, larger = d["p sharp v broad"], d["median broad"] > d["median sharp"]
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
p='entries/trepka-2022/reproduce_trepka_2022.ipynb'
s=open(p).read()
import re
n=json.loads(s)
for c in n['cells']:
    t=''.join(c['source'])
    if 'do not do so for lack of convergence' in t:
        t=t.replace('''and that the runs that fall short
do not do so for lack of convergence.''','''and that the runs that fall short
did not end in a poorer optimum than those that do not.''')
        c['source']=t.splitlines(keepends=True); print('ok')
json.dump(n,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
E
timeout 3000 python3 tools/entry.py all entries/trepka-2022 2>&1 | tail -5; date -u; python3 - <<'E'
import json
n=json.load(open('executed/trepka-2022/reproduce_trepka_2022.ipynb')); o=json.load(open('entries/trepka-2022/reproduce_trepka_2022.ipynb'))
print([ (i,a) for i,(a,b) in enumerate(zip(n['cells'],o['cells'])) if a['source']!=b['source']][:1])
for i,c in enumerate(n['cells']):
    t=c['metadata'].get('tags',[])
    if any(x in t for x in ('variant-first-tsne','tsne-divergence','direction-draws','bound-double-counted','claim:table1-layer-effect-beyond-distance','claim:class-sizes')) or 'embed_all(' in ''.join(c['source']):
        print('=====',i,t); print(''.join(''.join(o.get('text',o.get('traceback',''))) for o in c['outputs'])[:3500])
E
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/record.py <<'E'
import yaml
p='attempts/trepka-2022-01.yaml'
raw=open(p).read(); d=yaml.safe_load(raw)
dump=lambda x: yaml.safe_dump(x,sort_keys=False,allow_unicode=True,width=100)
O={o['claim']:o for o in d['outcomes']}
def rep(c,a,b):
    assert a in O[c]['notes'],(c,a); O[c]['notes']=O[c]['notes'].replace(a,b)
def add(c,s): O[c]['notes']=O[c]['notes'].rstrip()+' '+s
rep('double-counted-spikes-rare','Counting spikes in the same or a neighbouring bin bounds the count from above, at 681 pairs within 50 um as a share of either neuron\'s spikes and 33 as a share of both together, too loose to test the paper\'s 7.','Counting spikes in the same or a neighbouring bin of the deposited trial segments gives 687 pairs within 50 um as a share of either neuron\'s spikes and 33 as a share of both together. These counts bound the overlap within the segments only, not over the whole recording, and cannot test the paper\'s 7.')
rep('fig4a-four-clusters-chosen','An earlier version with scikit-learn\'s own kernel and exaggeration, not run in the notebook, had its highest silhouette at 6; it departed from MATLAB\'s documentation, which the criterion asks for.','The first version, with scikit-learn\'s own kernel and exaggeration, has its highest silhouette at 6 (cell variant-first-tsne, claim\'s seed); it departs from MATLAB\'s documentation, which the criterion asks for, so the outcome depends on following that documentation. The final Kullback-Leibler divergences of the five runs are 3.072 to 3.078, and that of the authors\' stored embedding under the same affinities is 3.150.')
add('fig6c-no-class-dominates-4ca-4cb','This is a test without a significant result in a small sample and does not show that the proportions are equal.')
add('class-sizes','With the clusters of run 0 fixed, 200 other draws of the directions are all not reproduced, so the shortfall comes from the clusters.')
add('fig5c-within-vs-between-layers','With the clusters of run 0 fixed, 200 other draws of the directions give 1 reproduced, 34 partial and 165 not reproduced. With the stored clusters 191 are reproduced and 9 partial.')
O['fig5c-within-vs-between-layers']['deviations'].append('The criterion\'s partial rule ("when the first three hold and the broad class does not") does not say what has to hold. It is read as the tolerance and the p-value of the sharp, forward and reverse classes. Read as their p-values alone, it would make run 0 partially reproduced.')
add('table1-layer-effect-beyond-distance','The outcome is not stable. With the clusters of run 0 fixed, 200 other draws of the directions give 144 reproduced, 47 partial and 9 not reproduced, so the result of the claim\'s own seed, which decides, is the rarest one. With the stored clusters all 200 are reproduced.')
add('table1-distance-effect','The outcome is not stable. With the clusters of run 0 fixed, 200 other draws of the directions give 63 reproduced, 136 partial and 1 not reproduced.')
add('fig5d-simple-leads-complex','With the clusters of run 0 fixed, 200 other draws of the directions are all partial.')
add('fig6b-sharp-within-input-layers','With the clusters of run 0 fixed, 200 other draws of the directions are all partial.')
add('fig7b-forward-into-layer23','With the clusters of run 0 fixed, 200 other draws of the directions give 183 reproduced and 17 partial, so the miss comes from the claim\'s own draw. With the authors\' stored clusters the claim is reproduced.')
dv=O['fig4-four-classes']['deviations']
i=[k for k,x in enumerate(dv) if 'is assumed, set before' in x][0]
dv[i]=dv[i].replace('is assumed, set before the classes were computed;','is the author\'s own assumption;')
assert 'own assumption' in dv[i]
f=d['findings'][4]; assert f['statement'].startswith('The four classes depend')
f['statement']='The four classes depend on the random start of the t-SNE, as run here with a substitute for MATLAB\'s. Under five seeds the sharply synchronous class holds 1,472 to 2,528 of the 10,246 significant pairs (the paper has 1,408), and eight findings on the classes change outcome with the seed, although the five embeddings minimize the t-SNE\'s objective equally well. With the clusters stored in the paper\'s repository all of them are reproduced. The paper reports one start. Whether MATLAB\'s t-SNE varies as much was not tested.'
TUN='The deposit has no per-trial stimulus labels (cells 4 and 7). The paper\'s code reads data.conditionID, which was not deposited.'
R={
'neuron-and-pair-yield':('Under the inclusion flag there are 802 neurons, 115 to 221 per session, and 68,579 pairs (cell 16). Reading (b), at least 3 spikes/s, gives 284 neurons and fails. The criterion needs only one reading.',None),
'simple-complex-counts':('The stored MI_max gives 236 and 566 (cell 18). This checks a deposited value, not a recomputed F1/F0.','No change. The conclusion and the deviation already say so.'),
'fig1d-significant-ccgs':('10,246 pairs (14.94%), 755 to 3,022 per session. All five session counts match exactly (cell 20).',None),
'table2-inhibitory-ccgs-rare':('10,246 peaks and 136 troughs at 7 SD, 18,739 and 603 at 5 SD, all exact (cell 22).',None),
'fig2b-lag-grows-with-distance':('Slope 1.292 ms per 500 um, r_s 0.417, p about 0 (cell 26).',None),
'fig2c-efficacy-decays-with-distance':('Half-decay 153.6 um, r_s -0.343 (cell 28). Only the part above the offset halves; the fitted curve never reaches half its value at zero.','No change. The conclusion already says so.'),
'fig2s1-s2-distance-every-session':('Signs hold in all five sessions. The largest p is 3.1e-7, for session 4 efficacy (cell 30).',None),
'fig2s3-distance-within-and-between-layers':('r_s is 0.215 and 0.329 for lag, -0.257 and -0.173 for efficacy, all p < 1e-5 (cell 32). In M2 alone, the between-layer efficacy correlation is +0.165.','No change. The conclusion and the notes already say that this part does not hold in M2.'),
'distance-matching-is-close':('5,078 of 5,123 matched pairs, 99.12% (cell 34).',None),
'fig4a-four-clusters-chosen':('Silhouette is highest at k = 3 (0.526, against 0.492 at 4), and at k = 3 in all five runs (cell 38). (B5) The t-SNE settings were changed after a first version gave a silhouette peak at six clusters. This is disclosed, but the first version\'s output is not shown. The change is justified, though fig4a depends on it.','The first version is now run in the notebook under the claim\'s seed (variant-first-tsne); its silhouette is highest at six clusters, and the text says that the outcome depends on the settings. The final divergence of every run and of the stored embedding is added (tsne-divergence). Run 0 is not a poorer optimum. Outcome unchanged.'),
'fig4-four-classes':('The sharp, forward and reverse classes are as described, with median lag 3 ms. The broad template has 0.049 before zero and 0.071 after, about 45% more on one side, which I do not call "about equal" (cell 41). 2 of 5. (B3) The 0.1 imbalance limit is the author\'s own. The text says the limit was "fixed before the classes were seen"; this cannot be verified.','The notebook and the record no longer say when the limit was set and call it the author\'s own assumption. (The author\'s transcript, transcripts/trepka-2022/author.md, has the limit in the code before the first table of classes was printed; the notebook cannot show it.) Outcome unchanged.'),
'class-sizes':('2,212 sharp pairs against 1,408. Asynchronous 8.09% (lower limit 8.1) and synchronous 6.85% (upper limit 6.6) both miss (cell 44). 2 of 5.','200 draws of the directions with the clusters fixed are added (direction-draws). None reproduces the claim with the clusters of run 0, so the clusters decide it. Outcome unchanged.'),
'class-peak-efficacies':('Medians 0.0208, 0.0191, 0.0140, 0.0145, all in tolerance and in order (cell 46). 5 of 5.',None),
'fig5a-async-pairs-farther-apart':('Medians 94 and 166 um against 444 and 390 um; all four p < 1e-100 (cell 50).',None),
'fig5a-broad-farther-than-sharp':('157.5 against 94.0 um, p = 6e-29 (cell 52).',None),
'fig5s1-classes-differ-across-layers':('Undirected p = 2e-301 (cell 54).',None),
'fig5c-within-vs-between-layers':('Forward is 0.248, below its 0.261 limit. Broad is 0.488 with p = 0.22 (cell 56). The qualitative pattern holds. 2 of 5. (B10) The partial rule in the claims file ("when the first three hold") is ambiguous. I read it, as the notebook does, as tolerance and p for sharp, forward and reverse. If it meant only the p-values, run 0 would be partial.','The ambiguity is recorded as a deviation and the other reading is run (partially reproduced in run 0). Of 200 other draws of the directions with the clusters of run 0, 165 are not reproduced. Outcome unchanged.'),
'table1-layer-effect-beyond-distance':('Only the asynchronous effect holds. Sharp has p = 0.047 and broad p = 0.32 (cell 59). 2 of 5. (B1) It turns on the random direction draw alone. The draw in cell 61 gives sharp p = 0.148 with the asynchronous effect holding, so the result is partially_reproduced. The report should say this outcome is not stable.','The conclusion, the summary, the README and the notes now say that the outcome is not stable. With the clusters of run 0, 200 other draws give 144 reproduced, 47 partial and 9 not reproduced. The outcome stays, as the protocol lets the claim\'s own seed decide.'),
'table1-distance-effect':('-0.0043, -0.0017 and 0.0041 per um, all significant and in tolerance (cell 61). It also passes on the draw of cell 59. 3 of 5.','The added draws show that this outcome is not stable either (63 reproduced, 136 partial and 1 not reproduced of 200), and the conclusion and notes say so. Outcome unchanged.'),
'cell-type-pairings':('5.24, 63.00 and 31.76%, p = 1e-152 (cell 63).',None),
'fig5d-simple-leads-complex':('Forward 898 against reverse 873. Reading (a) gives p = 0.55 and reading (b) p = 0.0012 (cell 65). 3 of 5.','All 200 added draws of the directions are partial with the clusters of run 0, so the clusters decide it. Outcome unchanged.'),
'fig6b-sharp-within-input-layers':('4c-alpha and 4c-beta meet every condition. The 6 with 6 pairing has p = 0.25 (cell 69). 2 of 5; run 4 fails.','All 200 added draws of the directions are partial with the clusters of run 0, so the clusters decide it. Outcome unchanged.'),
'fig6c-no-class-dominates-4ca-4cb':('p = 0.17 with n = 114 (cell 71). This is a non-significant result in a small sample, not evidence that the proportions are equal.','The conclusion and the notes now say so. Outcome unchanged.'),
'input-layer-pair-distances':('106.0 and 80.8 um over significant pairs (cell 73). Over all pairs, 140.7 and 98.2 um fail.',None),
'fig6d-layer6-leads-4c':('Forward is highest in both pairings, p = 8e-16 and 1e-9, with sharp significantly lower (cell 75). 5 of 5.',None),
'fig7b-forward-into-layer23':('Forward is highest in all five pairings. The 4c-alpha p is 0.00219 against a level of 0.00208 (cell 77). 4 of 5. (B4) Some run 0 outcomes sit at a threshold. Each uses one direction draw per clustering, so draw noise and clustering noise cannot be separated.','The added draws separate them. With the clusters of run 0, 183 of 200 other draws are reproduced and 17 partial, so the miss comes from the claim\'s own draw. Outcome unchanged, as the claim\'s own seed decides.'),
'fig7c-synchronous-within-layer23':('p = 3.9e-5. Sharp 14.0% and broad 13.7% exceed 10.5 and 10.9%; sharp against broad p = 0.78 (cell 79).',None),
'async-ccgs-mostly-narrow':('Reading (a) gives 82.8% and (c) 78.3%, both in tolerance. Reading (b), 77.0%, narrowly misses the 77.4% limit (cell 81).',None),
'fig1b-contacts-per-neuron':('No waveforms, contact lists or contact counts.',None),
'double-counted-spikes-rare':('Only 1 ms bins; the claim needs a resolution of 0.167 ms. (B8) The "upper bounds" are not strict bounds on the paper\'s count. They use binarised bins and only the deposited 1.1 s trial segments. The notebook decides nothing from them.','The count now takes every spike in a bin (687 pairs in place of 681; 33 as before), and the text no longer calls the counts bounds on the paper\'s number. Outcome unchanged.'),
'signal-correlation-means':(TUN+' (B7) Cell 8 says the correlation at a lag of 144 or 432 trials is not the largest in any session. Lag 432 was not computed for session 4 (NaN, 720 trials).','Lag 432 is now computed for session 4 (-0.037) and the text says how far the search for the largest went. Outcome unchanged.'),
'glm-peak-lag':(TUN+' (B6) Cell 90 says the values match the paper "to the printed digits". The signal-correlation coefficient for lag is -0.3776, which rounds to -0.38, not the paper\'s -0.37.','The text now names this difference. Outcome unchanged.'),
}
res=[]
for o in d['outcomes']:
    c=o['claim']; reason,resp=R.get(c,(TUN,None))
    if c not in R: assert o['outcome']=='blocked' and o['blocked_by']=='metadata_insufficient',c
    res.append(dict(claim=c,agrees=True,outcome=o['outcome'],reason=reason,response=resp or 'No change.'))
d['verifications']=[dict(date='2026-12-29',kind='agent',by='Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
 reviewed='The first executed notebook with the conclusion cells and the summary removed, the helper module and the claims file, with the paper\'s full text. The verifier tested the helpers on synthetic inputs, compared the method with the authors\' code at commit 39dda9d and queried the Dryad API for version 205977. It could not read the dataset\'s README, which the notebook now prints. The seven outcomes that fall short should, in its words, "be attributed to the substitute t-SNE and its random start. They are not evidence against the paper"; the notebook and the README of the entry now say so. Its report is transcripts/trepka-2022/verifier-1-report.md.',results=res)]
open(p,'w').write(dump(d))
E
cp attempts/trepka-2022-01.yaml $TMPDIR/dev/rec.orig.yaml; python3 $TMPDIR/dev/record.py && git diff --stat attempts; ls tools; grep -rn "rather\|—" attempts/trepka-2022-01.yaml | head
```

```
ok
Installed kernelspec registry-trepka-2022 in executed/trepka-2022/.venv/share/jupyter/kernels/registry-trepka-2022
0 error(s)
pass  reproduce_trepka_2022.ipynb  (1125 s)
Tue Dec 29 09:37:46 UTC 2026
[]
===== 47 []
Checksum of the clustered values: 2914176698
5 t-SNE runs on 20492 CCGs in 655 s

===== 52 ['variant-first-tsne']
Silhouette by number of clusters with scikit-learn's own kernel and exaggeration, claim's seed:
 2     3     4     5     6     7     8     9     10
0.4 0.423 0.431 0.423 0.448 0.432 0.437 0.427 0.415
Highest at k = 6 ; 273 s

===== 60 ['claim:class-sizes']
                                    run 0                 run 1       run 2       run 3           run 4
sharp pairs                          2212                  2015        1524        1472            2528
async, % of all                     8.088                 8.389       8.914       8.918            7.58
[... 110 more lines not kept]
```

```
attempts/trepka-2022-01.yaml | 346 ++++++++++++++++++++++++++++++++++++++++---
 1 file changed, 328 insertions(+), 18 deletions(-)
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
[... 37 more lines not kept]
```

**Agent**

The run passed in 19 minutes, and the new outputs match the text I wrote. Now the final checks: the record against the schema, the unchanged claim outputs against the previous copy, and the diff.

**Agent calls Bash**

```bash
sed -i 's/minimize the t-SNE.s objective equally$/&/' attempts/trepka-2022-01.yaml
python3 - <<'E'
import json,yaml,re
p='attempts/trepka-2022-01.yaml'; d=yaml.safe_load(open(p))
f=d['findings'][4]; f['statement']=f['statement'].replace("objective equally well","objective about equally well"); assert 'about equally well' in f['statement']
open(p,'w').write(yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=100))
o=yaml.safe_load(open(__import__('os').environ['TMPDIR']+'/dev/rec.orig.yaml'))
print('outcomes unchanged:',[(a['claim'],a['outcome']) for a in o['outcomes']]==[(a['claim'],a['outcome']) for a in d['outcomes']], len(d['verifications'][0]['results']))
print('measured unchanged:',all(a.get('measured')==b.get('measured') for a,b in zip(o['outcomes'],d['outcomes'])))
old=open('/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b10eb294-40a7-4af7-b1c3-4bdbb95527b0/tool-results/b2uhh8oj3.txt').read()
n=json.load(open('executed/trepka-2022/reproduce_trepka_2022.ipynb'))
norm=lambda s:[l.strip() for l in s.splitlines() if l.strip()]
have=set(norm(old))
for c in n['cells']:
    t=c['metadata'].get('tags',[''])[0]
    if c['cell_type']=='code' and any(k in t for k in ('fig4','fig5c','table1','fig5d','fig6b','fig7b','variant-stored')):
        out=norm(''.join(''.join(x.get('text','')) for x in c['outputs'])); print(t,len(out),'lines, not in previous copy:',sum(l not in have for l in out))
print('conclusions mentioning outcomes:',sum('**Result:' in ''.join(c['source']) for c in n['cells']))
E
python3 tools/entry.py check entries/trepka-2022; python3 tools/entry.py run entries/trepka-2022 | tail -2
grep -nE " rather|—" entries/trepka-2022/*.md entries/trepka-2022/*.ipynb entries/trepka-2022/v1ccg.py attempts/trepka-2022-01.yaml | head; git status --short | grep -v '^?? \.'; date -u
```

```
outcomes unchanged: True 43
measured unchanged: True
claim:fig4a-four-clusters-chosen 15 lines, not in previous copy: 0
claim:fig4-four-classes 44 lines, not in previous copy: 0
claim:fig5c-within-vs-between-layers 19 lines, not in previous copy: 0
claim:table1-layer-effect-beyond-distance 27 lines, not in previous copy: 0
claim:table1-distance-effect 27 lines, not in previous copy: 0
claim:fig5d-simple-leads-complex 15 lines, not in previous copy: 0
claim:fig6b-sharp-within-input-layers 21 lines, not in previous copy: 0
claim:fig7b-forward-into-layer23 34 lines, not in previous copy: 0
variant-stored-tuning 47 lines, not in previous copy: 0
variant-stored-classes 60 lines, not in previous copy: 0
conclusions mentioning outcomes: 28
0 error(s)
pass  reproduce_trepka_2022.ipynb  (1125 s, reused)
reused the executed copies of 2026-12-29 09:37 UTC: nothing the run reads has changed since (hash 9a14cbe5e516). Nothing was executed and no environment was built; --fresh runs it again.
 M attempts/trepka-2022-01.yaml
 M entries/trepka-2022/README.md
 M entries/trepka-2022/entry.yaml
 M entries/trepka-2022/reproduce_trepka_2022.ipynb
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la scripts | head; ls -ld scripts; git status --short | head -30; git diff --stat
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 29 07:09 scripts
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 29 07:09 scripts
 M attempts/trepka-2022-01.yaml
 M entries/trepka-2022/README.md
 M entries/trepka-2022/entry.yaml
 M entries/trepka-2022/reproduce_trepka_2022.ipynb
 M entries/trepka-2022/v1ccg.py
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
?? .vscode
?? .zprofile
?? .zshrc
?? scripts
 attempts/trepka-2022-01.yaml                    | 346 ++++++++++++++++++++++--
 entries/trepka-2022/README.md                   |  10 +-
[... 4 more lines not kept]
```

**Agent**

The round-1 revision of `trepka-2022-01` is finished, and no outcome changed. The verifier agreed with all 43: 21 reproduced, 4 partially reproduced, 3 not reproduced and 15 blocked. The entry re-ran from a clean environment in 19 minutes, its check gives 0 errors, and the claim results are the same as before. Nothing is committed.

## Outcomes that are not stable
I redrew the random direction of each pair 200 times with the run 0 clusters (the claim's own seed) held fixed:

| Claim | Recorded outcome | Reproduced / partial / not, of 200 |
|---|---|---|
| table1-layer-effect-beyond-distance | not reproduced | 144 / 47 / 9 |
| table1-distance-effect | reproduced | 63 / 136 / 1 |
| fig7b-forward-into-layer23 | partially reproduced | 183 / 17 / 0 |
| fig5c-within-vs-between-layers | not reproduced | 1 / 34 / 165 |
| class-sizes | not reproduced | 0 / 0 / 200 |
| fig5d-simple-leads-complex, fig6b-sharp-within-input-layers | partially reproduced | 0 / 200 / 0 each |

- **Top three rows:** these turn on the direction draw. I kept their outcomes because the protocol lets the claim's own seed decide. The Table 1 layer effect is therefore only weak evidence against that claim.
- **Other four claims:** these shortfalls come from the clusters.
- **Authors' stored clusters:** each of these claims is reproduced in at least 191 of 200 draws.

## Added
- **Direction draws:** the table above, also run for the other four clusterings and the authors' stored clusters.
- **t-SNE quality:** the final divergence is 3.072 to 3.078 for the five runs and 3.150 for the authors' stored embedding. Run 0 is not a poorer optimum.
- **First t-SNE version:** its silhouette is highest at six clusters, as the notebook had said.
- **Dataset README:** its data-format section is now printed in the notebook.

## Corrected
- **Shortfalls:** the seven outcomes that fall short are now put down to the substitute t-SNE and the random steps, and described as no evidence against the paper. The matching finding in the record is reworded.
- **0.1 imbalance limit:** the notebook no longer says when it was set, and calls it my own assumption.
- **Figure 5c partial rule:** its ambiguity is recorded as a deviation. Read as p-values alone, run 0 would be partial.
- **Double-counted spikes:** the counts are no longer called bounds on the paper's number, and one changed from 681 to 687.
- **Smaller points:** I corrected the text on lag 432 in session 4, the -0.378 against -0.37 coefficient, and what the Figure 6c test can show.

## Not done
- **First t-SNE version on every seed:** the notebook runs it for the claim's seed only, to save about 10 minutes per run. An earlier full run today with four seeds also peaked at six each time.
- **MATLAB's own t-SNE:** it cannot be run here, so whether it varies as much with its start is untested.
- **Figure-only values:** I had only the paper's text, so values read from figure panels were not checked.
- **Reader questions:** none added, as the verifier found no misreading of the paper.

## End of run

32 turns, 117 minutes, $3.75 at API prices, result: success.
