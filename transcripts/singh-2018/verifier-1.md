# singh-2018 · verifier-1 · run 52986189581

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -not -path './.claude/*' | head -100 | xargs wc -c; find . -iname '*claims*' | xargs cat
```

```
0 ./package-lock.json
      0 ./.env.test.local
      0 ./package.json
      0 ./.gitmodules
wc: ./.ripgreprc: Permission denied
wc: ./scripts: Permission denied
wc: ./.bashrc: Permission denied
      0 ./yarn.lock
wc: ./.profile: Permission denied
wc: ./.gitconfig: Permission denied
      0 ./.env.development
      0 ./.yarnrc.yml
      0 ./.env.test
  20859 ./variant_script_epochs.ipynb
  22517 ./simon.py
      0 ./.npmrc
      0 ./pnpm-lock.yaml
      0 ./bunfig.toml
  52345 ./paper/10.1016-j.neuropsychologia.2018.05.020.txt
wc: ./.mcp.json: Permission denied
[... 17 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "singh-2018.yaml",
 "allow_large": true
}
```

**Agent calls Read**

```json
{
 "file_path": "simon.py"
}
```

```
1	"""Loading, cleaning and measures for the Simon conflict EEG of OPENNEURO:ds003509.
2	
3	Singh, Richardson, Narayanan & Cavanagh (2018), Neuropsychologia,
4	doi:10.1016/j.neuropsychologia.2018.05.020. Resting EEG and demographics of the same participants are
5	in OPENNEURO:ds003490 (same laboratory, same original participant numbers).
6	
7	Recordings are streamed at their pinned snapshot into memory and reduced to condition averages.
8	Nothing is written to disk.
9	
10	Where the parameters come from. "Criterion" is the claims file (claims/singh-2018.yaml), chiefly
11	fig3j-cue-conflict-theta, which cites the paper's Methods ("EEG Recording and Preprocessing") and the
12	authors' scripts. Those scripts are also in the dataset, under code/Scripts used in manuscript/.
13	
14	- Channels, epochs (-2 to 2 s around training cues), CPz re-created, FASTER and pop_rejchan for bad
15	  channels, FASTER for bad epochs, blink components after ICA, average reference: criterion. The data
16	  are taken on to 5 s after the cue once cleaned, as fig4f-response-theta-alpha-attenuated says.
17	- FASTER measures (Nolan et al. 2010, which the Methods cite), written from the published algorithm:
18	  channels by variance corrected for the distance to the reference (FCz) with a quadratic, and by the
19	  Hurst exponent (dispersional analysis); epochs by deviation from the channel means, variance and
20	  amplitude range; |z| > 3. pop_rejchan has the defaults of EEGLAB: kurtosis above 400,
[... 441 more lines not kept]
```

```
1	# Claims for Singh, Richardson, Narayanan & Cavanagh (2018), Neuropsychologia,
2	# doi:10.1016/j.neuropsychologia.2018.05.020, "Mid-frontal theta activity is diminished during
3	# cognitive control in Parkinson's disease". Data in OPENNEURO:ds003509.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
5	# protocol as stated in docs/protocol.md. The dataset's files were not opened; its title and README
6	# on the archive were read.
7	#
8	# Text read: the full text as served by PubMed Central (PMC6524769, JATS flattened), with the
9	# Methods, Table 1 and all figure legends. No PDF or figure image was supplied, so numbers printed
10	# only inside figures (the ANOVA results in Figures 7 and 8, the panels of Figure 9) are not given.
11	# The supplement was not supplied. It holds Table S1 (medication doses), Figure S1 (inter-trial phase
12	# consistency) and Figure S2 (variants of the classification). The main findings rest on the main
13	# text; only figs1-itpc-reduced-to-responses and figs2-classification-robust point to it.
14	#
15	# Code read: the scripts of PRED+CT accession d005, which the paper names (predictsite.com, link
16	# http://bit.ly/2FauZTt to a shared folder "PD Conflict Task", no version or commit). Read, from
17	# "Scripts used in manuscript", the .m files, all dated 2018-03-05: Step1_CC_PreProcess_TASK,
18	# Step1_PreProcess_REST, APPLE_PDDys_CC, the Step2_CC_* scripts, Figure2 to Figure6, FigureS1_CTL_OFF
19	# (Figure 7 of the paper), FigureS2_ON_OFF (Figure 8), FigureS3_ITPC (Figure S1),
20	# POWER_ROI_Statistics_Fig3to6, _FigS1 and _FigS2, Figures3_6_ALL_ERPs_Amplitude_Statistics, anova_rm,
[... 1178 more lines not kept]
```

**Agent calls Bash**

```bash
cat stats_simon.py study.py; cat > $TMPDIR/nb.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
for i,c in enumerate(nb['cells']):
    print(f'=== [{i}] {c["cell_type"]} ec={c.get("execution_count")}'); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[])) or str(o.get('evalue',''))
        print('--- out',o['output_type'],[k for k in o.get('data',{})]); print(t)
E
python3 -I $TMPDIR/nb.py reproduce_singh_2018.ipynb > $TMPDIR/nb.txt; python3 -I $TMPDIR/nb.py variant_script_epochs.ipynb > $TMPDIR/var.txt; wc $TMPDIR/*.txt; echo $TMPDIR
```

```
"""Statistics for the Singh et al. (2018) entry: ANOVA, cluster test, classifiers.

Sources are given in the docstrings; "script" is code/Scripts used in manuscript/ of the dataset.
"""
from __future__ import annotations

import zlib

import numpy as np
from scipy import ndimage, stats

PAPER = "singh-2018"


def seed_of(claim, shift=0):
    """The claim's seed (docs/protocol.md, Author, step 3)."""
    return zlib.crc32(f"{PAPER}/{claim}".encode()) + shift


def anova(a, b):
[... 391 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.neuropsychologia.2018.05.020.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 95000 $TMPDIR/nb.txt | cut -c1-900
```

```
<persisted-output>
Output too large (92.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/28ba0bb3-3f99-43b8-a5dd-55c4d7b4976f/tool-results/bzpb08to1.txt

Preview (first 2KB):
=== [0] markdown ec=None
# Reproducing Singh et al. (2018) from OpenNeuro ds003509

**Paper.** Singh A, Richardson SP, Narayanan N, Cavanagh JF (2018). Mid-frontal theta activity is diminished during
cognitive control in Parkinson's disease. *Neuropsychologia*.
[doi:10.1016/j.neuropsychologia.2018.05.020](https://doi.org/10.1016/j.neuropsychologia.2018.05.020). The claims file was
written from the full text in PubMed Central (PMC6524769) and the authors' scripts; the supplement was not available.

**Dataset.** [ds003509](https://openneuro.org/datasets/ds003509/versions/1.1.0), version 1.1.0
(10.18112/openneuro.ds003509.v1.1.0): EEG of 28 patients with Parkinson's disease (PD), each with one session ON and one
OFF medication, and 28 controls, during a Simon conflict task. The paper cites no OpenNeuro version, so the most recent
one is used. The only earlier version, 1.0.0, has the same files except `dataset_description.json` and `CHANGES`, by the
archive's checksums.

**Second dataset.** [ds003490](https://openneuro.org/datasets/ds003490/versions/1.1.0), version 1.1.0
(10.18112/openneuro.ds003490.v1.1.0), from the same laboratory, also the most recent. It holds the resting EEG of 50 of
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/var.txt | cut -c1-900
```

```
=== [0] markdown ec=None
# Variant: cleaning with the script's wider set of epochs

The main notebook, `reproduce_singh_2018.ipynb`, cleans the epochs around the training cues, as the Methods say. The
script `APPLE_PDDys_CC.m` cleans them together with the epochs around feedback and the stimuli of the test phase, from
-1.5 to 5 s, and the claims file names this as a variant (fig3j-cue-conflict-theta, "Preprocessing"), as the z-scores
that flag channels and epochs, and the ICA, depend on the set. This notebook repeats the four ANOVAs of region theta and
the group cluster tests with that set, for the 28 controls and the patients ON medication. No outcome is decided here.

Data: OpenNeuro ds003509, version 1.1.0 (10.18112/openneuro.ds003509.v1.1.0). The choice of the version, the readings
and the measures are explained in the main notebook and in `simon.py` and `study.py`.
=== [1] code ec=1
import time
import warnings

import numpy as np
import pandas as pd

import simon as S
import stats_simon as ST
[... 182 more lines not kept]
```

**Agent calls Bash**

```bash
cut -c1-1500 $TMPDIR/nb.txt > $TMPDIR/n2.txt; wc -c $TMPDIR/n2.txt; grep -n '^=== ' $TMPDIR/n2.txt
```

```
268436 /tmp/claude-1001/n2.txt
1:=== [0] markdown ec=None
89:=== [1] code ec=1
127:=== [2] markdown ec=None
132:=== [3] code ec=2
152:=== [4] code ec=3
189:=== [5] code ec=4
211:=== [6] code ec=5
226:=== [7] code ec=6
248:=== [8] code ec=7
260:=== [9] code ec=8
274:=== [10] markdown ec=None
279:=== [11] code ec=9
298:=== [12] markdown ec=None
300:=== [13] code ec=10
425:=== [14] markdown ec=None
434:=== [15] code ec=11
453:=== [16] code ec=12
498:=== [17] markdown ec=None
502:=== [18] markdown ec=None
[... 124 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "limit": 420
}
```

```
1	=== [0] markdown ec=None
2	# Reproducing Singh et al. (2018) from OpenNeuro ds003509
3	
4	**Paper.** Singh A, Richardson SP, Narayanan N, Cavanagh JF (2018). Mid-frontal theta activity is diminished during
5	cognitive control in Parkinson's disease. *Neuropsychologia*.
6	[doi:10.1016/j.neuropsychologia.2018.05.020](https://doi.org/10.1016/j.neuropsychologia.2018.05.020). The claims file was
7	written from the full text in PubMed Central (PMC6524769) and the authors' scripts; the supplement was not available.
8	
9	**Dataset.** [ds003509](https://openneuro.org/datasets/ds003509/versions/1.1.0), version 1.1.0
10	(10.18112/openneuro.ds003509.v1.1.0): EEG of 28 patients with Parkinson's disease (PD), each with one session ON and one
11	OFF medication, and 28 controls, during a Simon conflict task. The paper cites no OpenNeuro version, so the most recent
12	one is used. The only earlier version, 1.0.0, has the same files except `dataset_description.json` and `CHANGES`, by the
13	archive's checksums.
14	
15	**Second dataset.** [ds003490](https://openneuro.org/datasets/ds003490/versions/1.1.0), version 1.1.0
16	(10.18112/openneuro.ds003490.v1.1.0), from the same laboratory, also the most recent. It holds the resting EEG of 50 of
17	the 56 participants, under the same original numbers, and a table with the demographics of all 56. The resting claims,
18	Table 1 and the classifiers that use resting alpha need it. The link claim checks that the people are the same.
19	
20	**How to read the outcomes.** Each claim is tested by the criterion of `claims/singh-2018.yaml`, quoted in part here. An
[... 400 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 420,
 "limit": 480
}
```

```
420	Fewest error and post-error trials in a recording used: 4 0
421	Recordings where the two blink rules pick the same components: 65 of 83
422	Clock check, t of C3-C4 at the press, left against right: median 3.3, 68 of 83 above 2; labels shifted by one trial: median 0.1, 4 above 2
423	  below 2: [['sub-002', 'ses-01', 1.6], ['sub-004', 'ses-02', 1.5], ['sub-012', 'ses-01', -0.1], ['sub-012', 'ses-02', 0.9], ['sub-016', 'ses-02', 1.0], ['sub-020', 'ses-02', 1.9], ['sub-021', 'ses-01', 1.2], ['sub-021', 'ses-02', 1.8], ['sub-027', 'ses-01', 0.4], ['sub-027', 'ses-02', 1.5], ['sub-029', 'ses-02', 1.6], ['sub-038', 'ses-01', 1.2], ['sub-041', 'ses-01', 1.1], ['sub-055', 'ses-01', 1.5], ['sub-056', 'ses-01', 2.0]]
424	
425	=== [14] markdown ec=None
426	**What the checks show.** Every recording was read at 500 Hz, the rate of the Methods, and holds the training trials
427	that its event file describes, with 320 correct responses in a full session (80 trials in each of four blocks, each
428	trial repeated until it is answered correctly). The exceptions are named under "Problems in the data", and sub-004
429	session 1, with 301. Signals have the size expected of EEG in microvolts, though the files state no unit.
430	
431	The event times share the clock of the EEG in the recordings where the difference between C3 and C4 before a press
432	separates left from right presses (t above 2), and labels shifted by one trial do not. That holds for most recordings.
433	For those listed as "below 2" the contrast is too weak to show it, and they are taken as they are.
434	=== [15] code ec=11
435	# The response deadline, from the slowest response accepted (750 ms, or 1500 ms where doubled)
436	qc["doubled"] = qc.rt_max > 1000
437	print("Recordings with responses after 1 s:", qc[qc.doubled].groupby("state").id.apply(list).to_dict(), "(paper: four PD, the same for both sessions, and one control)")
438	w = qc[qc.state != "CTL"].pivot(index="id", columns="state", values="rt_max"); w = w[(w.
[... 461 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 892,
 "limit": 450
}
```

```
892	=== [43] markdown ec=None
893	### fig2a-rest-alpha-higher-in-pd
894	
895	> At rest, alpha power (9 to 12 Hz) at Cz was higher in PD than in controls.
896	
897	Results, EEG at Rest; Figure 2A and its legend. *"there were no differences in theta activity but significant increases in alpha activity in the PD group"*
898	=== [44] code ec=24
899	RT_A = rest_tests(9, 12)
900	v = {k: x[0] < 0 and ST.found(x[1]) for k, x in RT_A.items() if k[0] == "spec_avg"}
901	OUT["fig2a-rest-alpha-higher-in-pd"] = "reproduced" if v["spec_avg", "veog", "tsv"] else "not_reproduced"
902	print("-> PD higher with p <= 0.05 under", sum(v.values()), "of", len(v), "readings:", OUT["fig2a-rest-alpha-higher-in-pd"])
903	al = Y.read_xlsx(files, roi_xlsx, "Alpha").iloc[:28, :3].astype(float)
904	al = {"CTL": pd.Series(al.iloc[:, 0].values, order["Control"].values), "ON": pd.Series(al.iloc[:, 1].values, order["PD"].values)}
905	f = lambda P: band(P, 9, 12)
906	mine = pd.concat([rest_values("CTL", "veog", "spec_avg", f), rest_values("ON", "veog", "spec_avg", f)]); th = pd.concat([al["CTL"], al["ON"]]).loc[mine.index]
907	print(f"Check on the authors' sheet: correlation with these values r={np.corrcoef(mine, th)[0, 1]:.3f}.")
908	print("  authors' values, 28 and 28:", "t=%.2f p=%.4f" % stats.ttest_ind(al["CTL"], al["ON"])[:2], "; the same, only the participants in ds003490:", "t=%.2f p=%.4f" % stats.ttest_ind(*(al[s][al[s].index.isin(rest_people.index)] for s in ("CTL", "ON")))[:2])
909	lc, lp = (np.log10(rest_values(s, "veog", "spec_avg", f)) for s in ("CTL", "ON"))
910	print("  log-transformed power (not the paper's test): t=%.2f p=%.4f" % stats.ttest_ind(lc, lp)[:2])
911	--- out stream []
[... 430 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 1339,
 "limit": 430
}
```

```
1339	=== [64] markdown ec=None
1340	### fig3m-cue-conflict-topography
1341	
1342	> The scalp topography of cue-related conflict theta was similar in the two groups, with few differences, over para-median leads.
1343	
1344	Results, Cue-related EEG activity; Figure 3K to 3M. *"Cue-related activity had similar scalp topography with a few differences over para-median leads"*
1345	=== [65] code ec=34
1346	L = np.array(LABELS)
1347	def topo(contrast, r=ADOPTED):
1348	    c, p = Y.scalp(study, contrast, "ON", r); t, pv = stats.ttest_ind(c, p)
1349	    return c, p, t, pv
1350	v = {}
1351	for r in READINGS:
1352	    c, p, t, pv = topo("cue", r); k = int((pv < .05).sum()); rr = np.corrcoef(c.mean(0), p.mean(0))[0, 1]
1353	    for nm, few in (("under half", k < 30), ("at most 6", k <= 6)): v[r, nm] = yes(rr > 0 and few and k > 0)
1354	    print(r, f"r of the mean maps {rr:.2f}; {k} of 60 electrodes differ: controls higher {Y.names(L, (pv < .05) & (t > 0))}; PD higher {Y.names(L, (pv < .05) & (t < 0))}")
1355	settle("fig3m-cue-conflict-topography", v, (ADOPTED, "at most 6"))
1356	--- out stream []
1357	veog     fill  tsv    r of the mean maps 0.36; 6 of 60 electrodes differ: controls higher C3 Oz O2 C1 PO8 P6; PD higher none
1358	veog     fill  script r of the mean maps 0.36; 6 of 60 electrodes differ: controls higher C3 Oz O2 C1 PO8 P6; PD higher none
[... 410 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 1768,
 "limit": 430
}
```

```
1768	=== [92] markdown ec=None
1769	### fig5d-error-correct-theta-alpha-attenuated
1770	
1771	> PD patients had less theta and alpha power than controls around responses, over correct and error responses together.
1772	
1773	Results, Error-related EEG; Figure 5D. *"patients had less theta and alpha power after both error and correct responses"*
1774	=== [93] code ec=47
1775	CT["error"], v = tests("fig5d-error-correct-theta-alpha-attenuated", Y.mean_map("correct", "error"), both)
1776	record_cluster("fig5d-error-correct-theta-alpha-attenuated", v)
1777	for c in ("correct", "error"):
1778	    print("variant,", c, "responses alone"); Y.cluster_table(study, "fig5d-error-correct-theta-alpha-attenuated", lambda m: Y.db_map(m, c), readings=[ADOPTED], seeds=1)
1779	--- out stream []
1780	*veog     fill  tsv    all    seed+0    n=28,26 points theta +4076/-0 alpha +1265/-0; largest: mass 23374.4 (95% 8509) p=0.003 (3.4, 14.1) Hz (-170, 1000) ms, 100% positive ; significant clusters: 1
1781	 veog     fill  script all    seed+0    n=28,26 points theta +4173/-0 alpha +1352/-0; largest: mass 24822.4 (95% 8576) p=0.003 (3.1, 14.1) Hz (-186, 1000) ms, 100% positive ; significant clusters: 1
1782	 veog     first tsv    all    seed+0    n=28,27 points theta +4062/-0 alpha +1286/-0; largest: mass 23555.7 (95% 9241) p=0.000 (3.4, 14.1) Hz (-176, 1000) ms, 100% positive ; significant clusters: 1
1783	 veog     first script all    seed+0    n=28,27 points theta +4198/-0 alpha +1373/-0; largest: mass 24984.6 (95% 8977) p=0.000 (3.1, 14.1) Hz (-190, 1000) ms, 100% positive ; significant clusters: 1
1784	 template fill  tsv    all    seed+0    n=28,26 points theta +4310/-0 alpha +1308/-0; largest: mass 32881.9 (95% 8313) p=0.000 (1.0, 14.1) Hz (-176, 1000) ms, 100% positive ; significant clusters: 1
1785	 template fill  script all    seed+0    n=28,26 points theta +4364/-0 alpha +1349/-0; largest: mass 35335.7 (95% 8392) p=0.000 (1.0, 14.1) Hz (-188, 1000) ms, 100% positive ; significant cl
[... 412 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 2197,
 "limit": 420
}
```

```
2197	=== [112] markdown ec=None
2198	### fig7-off-group-effects
2199	
2200	> PD patients OFF medication also had different, attenuated theta power from controls in all four contrasts (cue conflict, response conflict, error, post-error).
2201	
2202	Results, Boundary Conditions; Figure 7 and its legend. *"all contrasts had a main effect for group"*
2203	=== [113] code ec=56
2204	FOUR = ("cue", "response", "error", "post_error"); OFF = {}
2205	for c in FOUR + ("post_error_b",):
2206	    OFF[c] = roi(c, "OFF")
2207	def four(rule):
2208	    """rule(contrast, ANOVA) -> bool for each contrast; under every reading, with both readings of post-error trials."""
2209	    return {(r, nm): [bool(rule(c.replace("_b", ""), OFF[c][r])) for c in ("cue", "response", "error", nm)] for r in READINGS for nm in ("post_error", "post_error_b")}
2210	grade = lambda q, part: "reproduced" if sum(q) == 4 else "partially_reproduced" if sum(q) in part else "not_reproduced"
2211	q = four(lambda c, a: ST.found(a["group"][1]) and a["means"][1].mean() < a["means"][0].mean())
2212	print("Adopted reading, cue, response, error, post-error:", q[PA], "p =", [round(OFF[c][ADOPTED]["group"][1], 4) for c in FOUR])
2213	settle("fig7-off-group-effects", {k: grade(x, (2, 3)) for k, x in q.items()}, PA)
2214	--- out stream []
2215	cue: cue_con and cue_inc, controls first, then PD OFF
2216	
[... 400 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 2615,
 "limit": 390
}
```

```
2615	=== [130] markdown ec=None
2616	### visit-number-no-effect
2617	
2618	> Whether patients were seen ON first or OFF first had no main effect and no interaction in any ANOVA.
2619	
2620	Results, Boundary Conditions. *"We included the visit number as a factor in all ANOVAs; there were no significant main or interaction effects in any case"*
2621	=== [131] code ec=64
2622	def visit(ctl, pat, on_first):
2623	    """Visit order (PD ON first against PD OFF first) on participants x 2 tables: F of the main effect and of its
2624	    interaction with condition. Error pooled over the three groups (df 53), as when the factor joins the ANOVA; and
2625	    from patients alone (df 26)."""
2626	    out = {}
2627	    for e, f in (("visit", lambda x: x.mean(1)), ("visit x condition", lambda x: x[:, 1] - x[:, 0])):
2628	        a, b, c = f(pat[on_first]), f(pat[~on_first]), f(ctl); ss = lambda *g: sum(((x - x.mean()) ** 2).sum() for x in g)
2629	        for nm, g in (("pooled", (a, b, c)), ("PD only", (a, b))):
2630	            df = sum(map(len, g)) - len(g); F = (a.mean() - b.mean()) ** 2 / (ss(*g) / df * (1 / len(a) + 1 / len(b))); out[e, nm] = (F, float(stats.f.sf(F, 1, df)))
2631	    return out
2632	v = {}
2633	order1 = lambda r: np.array([study.session(i, "ON", r.p820) == "ses-01" for i in study.pd])
2634	for r in READINGS:
[... 370 more lines not kept]
```

**Agent**

Most of the notebook is read. Next are the last cell, tests of the helper functions on synthetic inputs, and a check of the archive for the six missing resting recordings.

**Agent calls Bash**

```bash
tail -n +2998 $TMPDIR/nb.txt | cut -c1-1500; python3 -c "import picard,sklearn,scipy,pandas,mne" ; ls docs 2>&1
```

```
Exit code 2
=== [142] code ec=69
cid = "figs2-classification-robust"
pd_ids, ctl_ids = features("ON")[1], features("CTL")[1]; mate = patients["MATCH CTL_ID"]
ok = all(mate[i] in ctl_ids for i in pd_ids); print("Every patient's matched control is among the", len(ctl_ids), "controls:", ok)
prs = [ctl_ids.index(mate[i]) for i in pd_ids]
VAR = {"LASSO": dict(kw=dict(method="lasso")), "5-fold": dict(kw=dict(held=5)), "10-fold": dict(kw=dict(held=2)), "matched pairs": dict(kw=dict(pairs=prs)),
       "OFF medication": dict(state="OFF"), "conflict or error condition alone": dict(single=True), "raw alpha": dict(alpha="raw")}
def stable(seed=0, show=False, **f):
    base = np.mean(run("fig9-combined-classification", seed=seed, **f)); n = 0
    if show: print(f"Main result: mean of patients and controls {base:.1f}%; 10% of it is {base / 10:.1f} points")
    for nm, k in VAR.items():
        x = run(cid, seed=seed, **{**f, **k}); m = np.mean(x); fit = abs(m - base) <= .1 * base and m > 50; n += fit
        if show: print(f"  {nm:34s} patients {x[0]:.1f}% controls {x[1]:.1f}% mean {m:.1f}%  within 10%: {fit}")
    return "reproduced" if n == len(VAR) else "partially_reproduced" if n > len(VAR) / 2 else "not_reproduced", int(n)
v = {}
for r in READINGS:
    for pe in ("post_error", "post_error_b"):
        o = stable(r=r, pe=pe, show=(r, pe) == PA); v[r, pe] = o[0]
settle(cid, v, PA)
[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t.py <<'E'
import sys; sys.path.insert(0,'
import numpy as np, simon as S, stats_simon as ST
from scipy import stats
rng=np.random.default_rng(0)
# anova vs t-tests/regression
a=rng.normal(0,1,(28,2));b=rng.normal(.4,1,(28,2))
r=ST.anova(a,b); print(r)
print('group',stats.ttest_ind(a.mean(1),b.mean(1)).statistic**2,'int',stats.ttest_ind(a[:,1]-a[:,0],b[:,1]-b[:,0]).statistic**2)
# direct SS condition
X=np.r_[a,b];d=X[:,1]-X[:,0]; g=np.r_[np.zeros(28),np.ones(28)]
res=sum(((d[g==k]-d[g==k].mean())**2).sum() for k in (0,1))/54
print('cond',56*d.mean()**2/res)
# wavelet: sinusoid power & time localisation
t=np.arange(4096)/500; 
W=S.wavelet_spectra(8)
for f in (4,8,20):
    P=np.abs(np.fft.ifft(np.fft.fft(np.cos(2*np.pi*f*t))*W,axis=-1))**2
    print('peak',f,S.FREX[P[:,2000].argmax()])
x=np.zeros(4096);x[1500]=1; P=np.abs(np.fft.ifft(np.fft.fft(x)*W,axis=-1))**2; print('impulse at',set(P.argmax(1)))
print('theta',S.FREX[S.THETA][[0,-1]], len(S.THETA))
# FPR of cluster test, small maps smooth
from scipy.ndimage import gaussian_filter
fp=dict(b=0,sw=0,sc=0);N=60
for i in range(N):
    A=gaussian_filter(rng.normal(size=(28,20,60)),(0,2,5));B=gaussian_filter(rng.normal(size=(28,20,60)),(0,2,5)); s=rng.normal(size=(28,1,1))*0.05
    for k,kw in (('b',dict(kind='between')),('sw',dict(kind='within',labels='swap')),('sc',dict(kind='within',labels='script'))):
        q=ST.cluster_test(A+(s if k!='b' else 0),B+(s if k!='b' else 0),n_perm=200,seed=i,**kw); fp[k]+=(q['mass']>q['threshold']).any()
print('FPR of',N,fp)
# classify null and signal, orientation
print('null',np.mean([ST.classify(rng.normal(size=(28,3)),rng.normal(size=(28,3)),i) for i in range(20)],0))
print('signal',ST.classify(rng.normal(2,1,(28,3)),rng.normal(0,1,(28,3)),1), ST.classify(rng.normal(2,1,(28,3)),rng.normal(0,1,(28,3)),1,method='lasso',held=1))
print('PD spread',ST.classify(np.r_[rng.normal(0,1,(24,1)),rng.normal(8,1,(4,1))],rng.normal(0,1,(28,1)),1))
# spline
import pandas as pd
u=rng.normal(size=(60,3));u/=np.linalg.norm(u,axis=1)[:,None]
f=u[:,0]+.5*u[:,1]*u[:,2]; M=S.spline_matrix(u,np.array([3,17])); print('spline',f[[3,17]],(M@f)[[3,17]])
tr=pd.DataFrame(dict(resp=[1,2,0,1,1,2,1]));print(S.previous_response(tr,np.array([1,1,1,1,0,1,1],bool)))
for p in (.0506,.0499,.0546,.056): print(p,ST.found(p))
E
python3 $TMPDIR/t.py
cat > $TMPDIR/api.py <<'E'
import requests
q='{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) { filename size } } }'
for d,v in (("ds003509","1.1.0"),("ds003490","1.1.0")):
    r=requests.post("https://openneuro.org/crn/graphql",json={"query":q%(d,v)},timeout=120).json()
    f=[x['filename'] for x in r['data']['snapshot']['files']]
    print(d,len(f),'rest-like:',[x for x in f if 'rest' in x.lower()][:8], len([x for x in f if x.endswith('_eeg.fdt')]))
    print('  subs',len({x.split('/')[0] for x in f if x.startswith('sub-')}))
    print('  code', [x for x in f if x.startswith('code') and 'BEH' not in x][:60])
E
python3 $TMPDIR/api.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/t.py", line 2, in <module>
    import numpy as np, simon as S, stats_simon as ST
ModuleNotFoundError: No module named 'numpy'
Traceback (most recent call last):
  File "/tmp/claude-1001/api.py", line 1, in <module>
    import requests
ModuleNotFoundError: No module named 'requests'
```

**Agent**

There's no numpy here. I'll try installing it in a throwaway environment, and query the archive with the standard library.

**Agent calls Bash**

```bash
cd $TMPDIR && sed -i 's/import requests/import json,urllib.request/; s|r=requests.post("\(.*\)",json=\(.*\),timeout=120).json()|r=json.load(urllib.request.urlopen(urllib.request.Request("\1",data=json.dumps(\2).encode(),headers={"Content-Type":"application/json","User-Agent":"python-client"}),timeout=120))|' api.py && python3 api.py 2>&1 | cut -c1-6000; (python3 -m venv v && v/bin/pip -q install numpy scipy pandas requests scikit-learn) 2>&1 | tail -3; v/bin/python t.py; cd
```

```
ds003509 1807 rest-like: ['code/Scripts used in manuscript/REST_ICAs.xlsx', 'code/Scripts used in manuscript/Step1_PreProcess_REST.m'] 84
  subs 56
  code ['code/CC_Behavior.mat', 'code/CC_Behavior_CTL.mat', 'code/CC_Triggers.m', 'code/Convert2BIDS_PD_CC.m', 'code/Scripts used in manuscript/APPLE_PDDys_CC.m', 'code/Scripts used in manuscript/BV_Chanlocs_60.mat', 'code/Scripts used in manuscript/CC_ICAs.xlsx', 'code/Scripts used in manuscript/Figure1_All_RTs.xlsx', 'code/Scripts used in manuscript/Figure2_SFFT_TOPO.m', 'code/Scripts used in manuscript/Figure3_Cue_ERP_TF_TOPO.m', 'code/Scripts used in manuscript/Figure4_Resp_CORRECT_ERPs_TF_TOPO.m', 'code/Scripts used in manuscript/Figure5_Resp_ERPs_TF_TOPO.m', 'code/Scripts used in manuscript/Figure6_PostError_ERP_TF_TOPO_Corr.m', 'code/Scripts used in manuscript/FigureS1_CTL_OFF.m', 'code/Scripts used in manuscript/FigureS2_ON_OFF.m', 'code/Scripts used in manuscript/FigureS3_ITPC.m', 'code/Scripts used in manuscript/Figures3_6_ALL_ERPs_Amplitude_Statistics.m', 'code/Scripts used in manuscript/ONOFF.mat', 'code/Scripts used in manuscript/POWER_ROI_Statistics_Fig3to6.m', 'code/Scripts used in manuscript/POWER_ROI_Statistics_FigS1.m', 'code/Scripts used in manuscript/POWER_ROI_Statistics_FigS2.m', 'code/Scripts used in manuscript/REST_ICAs.xlsx', 'code/Scripts used in manuscript/Run_Thresh_2D.m', 'code/Scripts used in manuscript/Step1_CC_PreProcess_TASK.m', 'code/Scripts used in manuscript/Step1_PreProcess_REST.m', 'code/Scripts used in manuscript/Step2_CC_PostCorrectError_Process.m', 'code/Scripts used in manuscript/Step2_CC_PostProcess_CORRECT_Trials.m', 'code/Scripts used in manuscript/Step2_CC_PostProcess_Cue_Resp.m', 'code/Scripts used in manuscript/Step2_CC_PostProcess_SFFT.m', 'code/Scripts used in manuscript/anova_rm.m', 'code/Scripts used in manuscript/classificaiton scripts/All_ERP_INFO.xlsx', 'code/Scripts used in manuscript/classificaiton scripts/All_POWER_ROI_INFO.xlsx', 'code/Scripts used in manuscript/c
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
grep -c "Figure1_All_RTs" $TMPDIR/nb.txt *.py; grep -n -i "swap\|binomial\|at most 6\|pooled\|assum" $TMPDIR/nb.txt *.py | grep -v "seed+\|differing" | cut -c1-220 | head -40; rm -rf $TMPDIR/v
```

```
/tmp/claude-1001/nb.txt:0
simon.py:0
stats_simon.py:0
study.py:0
/tmp/claude-1001/nb.txt:25:disagree, the reading `veog, fill, tsv` decides and the outcome rests on that assumption. Post-error claims also have
/tmp/claude-1001/nb.txt:1223:        o[s] = Y.cluster_table(study, claim, (lambda m: Y.db_map(m, b), lambda m: Y.db_map(m, a)), kind="within", state=s, labels=("swap", "script"), after=after)
/tmp/claude-1001/nb.txt:1228:def count(claim, v, label="swap"):
/tmp/claude-1001/nb.txt:1229:    for l in ("swap", "script"):
/tmp/claude-1001/nb.txt:1235:map_figure([("Controls minus PD, cue", CT["cue"]["maps"][(ADOPTED, "all", 0)]), ("Controls, incongruent minus congruent", W3["CTL"]["maps"][(ADOPTED, "swap", 0)]),
/tmp/claude-1001/nb.txt:1236:            ("PD ON, incongruent minus congruent", W3["ON"]["maps"][(ADOPTED, "swap", 0)])])
/tmp/claude-1001/nb.txt:1280:labels 'swap': adopted reproduced; readings {'reproduced': 8}; five seeds {'reproduced': 5}
/tmp/claude-1001/nb.txt:1353:    for nm, few in (("under half", k < 30), ("at most 6", k <= 6)): v[r, nm] = yes(rr > 0 and few and k > 0)
/tmp/claude-1001/nb.txt:1355:settle("fig3m-cue-conflict-topography", v, (ADOPTED, "at most 6"))
/tmp/claude-1001/nb.txt:1510:labels 'swap': adopted partially_reproduced; readings {'partially_reproduced': 8}; five seeds {'partially_reproduced': 5}
/tmp/claude-1001/nb.txt:1525:map_figure([("Controls minus PD, response", CT["response"]["maps"][(ADOPTED, "all", 0)]), ("Controls, incongruent minus congruent", W4["CTL"]["maps"][(ADOPTED, "swap", 0)]),
/tmp/claude-1001/nb.txt:1526:            ("PD ON, incongruent minus congruent", W4["ON"]["maps"][(ADOPTED, "swap", 0)]), ("Controls minus PD, conflict effect", CT["response_diff"]["maps"][(ADOPTED, "all", 0)])])
/tmp/claude-1001/nb.txt:1882:    for nm, few in (("under half", k < 30), ("at most 6", k <= 6)): v[r, nm] = yes(few)
/tmp/claude-1001/nb.txt:1884:settle("fig5g-error-topography", v, (ADOPTED, "at most 6"))
/tmp/claude-1001/nb.txt:2624: 
[... 25 more lines not kept]
```

**Agent**

## A. Outcomes

The claims file has 55 claims, and the notebook tests all of them. My outcomes are 43 reproduced, 8 partially_reproduced, 4 not_reproduced and 0 blocked.

"Adopted" means the reading `veog, fill, tsv`. For post-error claims it also means reading (a), the previous kept response.

| Claim | Outcome | Reason |
|---|---|---|
| link-rest-participants | reproduced | All 50 of 50 participants match, and group, sex, age and medication order all agree (cell 20). |
| table1-groups-matched | reproduced | All five measures have p ≥ 0.41 and the means match Table 1 (cell 23). |
| table1-bdi-higher-in-pd | reproduced | 7.64 against 4.93, p=0.046, both means within tolerance (cell 25). |
| fig1b-rt-conflict | reproduced | F=88.7 to 126.3 and both groups are slower on incongruent trials, in 8 of 8 readings (cell 28). |
| fig1b-rt-no-group-effect | reproduced | Group p ≥ 0.507 and interaction p ≥ 0.700 in every reading (cell 30). |
| fig1c-error-rates-similar | reproduced | p ≥ 0.287 throughout. Both means are within tolerance in 6 of 8 readings, and one is enough (cell 32). |
| fig1d-post-error-slowing | reproduced | F=64 to 77, both groups slower, 8 of 8 readings (cell 34). |
| fig1d-post-error-no-group-effect | reproduced | Group p ≥ 0.565 and interaction p ≥ 0.392 (cell 36). |
| rt-no-prior-congruency-effect | partially_reproduced | Interactions with group are absent. The prior effect (F=8.68, p=0.005) and the Gratton interaction (F=253) are clearly present (cell 38). |
| fig2a-rest-theta-no-difference | reproduced | t(48)=-0.98, p=0.33, with only 25 and 25 participants (cell 42). |
| fig2a-rest-alpha-higher-in-pd | not_reproduced | t(48)=-1.88, p=0.066, 0 of 4 readings. The direction is right but the test is inconclusive: the authors' own values also lose significance on this subset (p=0.081, cell 44). |
| fig2b-baseline-theta-no-difference | reproduced | p=0.83, 8 of 8 readings (cell 46). |
| fig2b-baseline-alpha-differs | reproduced | PD higher, t=-2.39, p=0.021, 8 of 8 readings (cell 48). |
| fig3c-cue-erp-no-effects | reproduced | p=0.31, 0.18 and 0.76, 8 of 8 readings (cell 57). |
| fig3f-cue-theta-alpha-attenuated | reproduced | One cluster (p=0.021) covers both theta and alpha, in all readings and seeds (cell 59). |
| fig3gh-cue-conflict-theta-both-groups | reproduced | Both groups have a significant theta cluster under both permutation schemes (cell 61). |
| fig3j-cue-conflict-theta | reproduced | F=50.99 (paper 49.6), 8 of 8 readings (cell 53). |
| fig3j-cue-theta-lower-in-pd | reproduced | F=4.35, p=0.042. Fragile: 3 of 8 readings fail, all with the template blink rule (p=0.056 to 0.063, cell 55). |
| fig3ij-cue-conflict-no-interaction | reproduced | Interaction p=0.32 and no significant cluster (cell 63). |
| fig3m-cue-conflict-topography | reproduced | Maps correlate at r=0.36 and 6 of 60 electrodes differ. This is exactly at the "at most 6" limit and rests on the reader's readings (cell 65). |
| fig4c-response-erp-conflict | not_reproduced | F=1.46, p=0.23. The smallest p over readings is 0.083 (cell 68). |
| fig4c-response-erp-no-group-effect | reproduced | p=0.50 and 0.71, 8 of 8 readings (cell 70). |
| fig4f-response-theta-alpha-attenuated | reproduced | Cluster p=0.002 covers both bands, in all readings (cell 72). |
| fig4gh-response-conflict-controls-only | partially_reproduced | With swapped conditions both groups are significant and controls have the larger mass (16190 against 9215). With the script's shuffle it is reproduced in 7 of 8 readings (cell 74). |
| fig4i-response-conflict-no-cluster | reproduced | The largest cluster has p=0.33 (cell 76). |
| fig4j-response-conflict-theta | reproduced | F=41.3, 8 of 8 readings (cell 78). |
| fig4j-response-theta-lower-in-pd | reproduced | F=6.37, p=0.015, 8 of 8 readings (cell 80). |
| fig4j-response-conflict-interaction | reproduced | F=4.25, p=0.044, 8 of 8 readings. Fragile: p=0.057 with 3 to 10 cycles, and p ≥ 0.05 in 21 of 56 leave-one-out runs (cell 82). |
| fig4m-response-conflict-topography | partially_reproduced | Parts 2 and 3 hold. Part 1 fails because the control maximum is at AFz, which comes from control 895 (cell 84). |
| fig5c-error-erp | partially_reproduced | Errors F=13.5, but the group effect has p=0.0499 (cell 91). |
| fig5d-error-correct-theta-alpha-attenuated | reproduced | Cluster p=0.003 covers both bands, 8 of 8 readings (cell 93). |
| fig5f-error-theta | reproduced | F=11.27, p=0.0015 (cell 87). |
| fig5f-error-theta-lower-in-pd | reproduced | F=4.91, p=0.031, 8 of 8 readings (cell 89). |
| fig5ef-error-no-interaction | not_reproduced | The region interaction is absent (p=0.95), but a 1.0 to 7.5 Hz cluster from 38 to 1000 ms is significant (p=0.003) in 8 of 8 readings (cell 95). It is not significant with the script's epochs (p=0.091, variant notebook). |
| fig5g-error-topography | reproduced | 0 of 60 electrodes differ. Rests on the reader's reading of "few" (cell 97). |
| fig6c-post-error-erp | partially_reproduced | At -25 and 25 ms the main effect has p=0.023, but the group effect has p=0.0506. That counts as found under the claims file's header rule. At -55 and 15 ms there is no effect (cell 106). Rests on a p between 0.05 and 0.055. |
| fig6e-post-error-theta | reproduced | F=6.25, p=0.016 (paper 6.37), 13 of 16 readings (cell 100). |
| fig6e-post-error-theta-lower-in-pd | reproduced | F=13.75, 16 of 16 readings (cell 102). |
| fig6e-post-error-interaction | reproduced | F=7.53, p=0.008, 16 of 16 readings (cell 104). |
| fig6f-post-error-topography | partially_reproduced | 6 of 9 central electrodes are significant, but the maximum is at AFz (cell 108). |
| fig6g-post-error-theta-disease-duration | not_reproduced | rho=0.344, p=0.073. Under reading (b) rho=0.54, p=0.003, which would be partial (cell 110). |
| fig7-off-group-effects | reproduced | All four p ≤ 0.0086 with PD lower (cell 113). |
| fig7-off-condition-effects | partially_reproduced | Three of four agree. The error contrast has p=0.085 (cell 115). |
| fig7-off-interactions | reproduced | p=0.008, 0.003, 0.16 and 0.59, as the legend says (cell 117). |
| fig8abc-no-medication-effect | reproduced | Smallest p is 0.142 with the paper's test. The within-participant variant finds a cue interaction (p=0.032, cell 120). |
| fig8abc-condition-effects | reproduced | Cue and response p < 0.001, error p=0.089 (cell 122). |
| fig8d-post-error-on-against-off | reproduced | Interaction p=0.015 and paired p=0.017, both lower ON (cell 124). |
| off-no-correlation-disease-duration | reproduced | rho=-0.26, p=0.19 (cell 127). |
| no-correlation-updrs | reproduced | Post-error p=0.165 ON and 0.247 OFF. With four contrasts, OFF response conflict has p=0.030, but the criterion adopts (a) (cell 129). |
| visit-number-no-effect | reproduced | All p ≥ 0.065 over all readings. The response ERP, reported only, has visit by condition p=0.045 (cell 131). |
| figs1-itpc-reduced-to-responses | reproduced | No difference map is significant. Correct and post-correct are reduced in PD (cell 133). |
| fig9-combined-classification | reproduced | 67.8% and 76.2%, reading (a), five of five seeds. Only 4 of 16 readings reproduce it, and n is 25 and 25 (cell 136). |
| fig9-single-theta-classification | reproduced | Holds only with the binomial definition of chance and sensitivity read as the controls' accuracy. With 45 to 55% it is not reproduced (cell 138). |
| fig9-alpha-classification | reproduced | 88.2% and 23.0% under reading (b). Two of five seeds give partial (cell 140). |
| figs2-classification-robust | partially_reproduced | 6 of 7 variants meet the limit. LASSO does not (62.7% against 72.0%, cell 142). |

**Chance level.** The paper gives no numeric chance level for the classifiers. The notebook uses 32.1 to 67.9% (binomial, n=28) or 45 to 55%.

## B. Problems

1. **[affects a conclusion] Cell 106, `main_only` (cell 91): the header's p-value rule is not applied.** The header says an effect "counts as found when p, rounded to two decimals, is 0.05 or less", and that outcomes resting on 0.05 to 0.055 must be marked.
   - Cell 0 limits this rule to criteria that name it, and `main_only` uses p < 0.05.
   - For fig6c the adopted group effect is p=0.0506, so the printed "reproduced" becomes partially_reproduced.
   - fig5c stays partial, but its three "reproduced" readings (p=0.0500 to 0.0529) would become partial too.
   - If the phrase "at 0.05" in the criterion is meant to override the header, the claims file should say so.

2. **[affects a conclusion] Cell 138: the choice of chance level decides fig9-single.** The criterion gives two readings and no tie rule. The code adopts `binomial`, and I found no stated reason in the cells I was given.
   - The other reading gives not_reproduced in all five seeds.
   - The binomial range is wide enough to call 35% and 36% "near chance".
   - In its favour, the authors' own values would not fully meet 45 to 55% either.

3. **[affects a conclusion] Cell 74, `count`: the permutation scheme decides fig4gh.** `swap` is adopted without a stated reason. The paper's own scheme (`script`) gives the paper's result in 7 of 8 readings and all five seeds. `swap` is the valid paired test, so the choice is reasonable, but it must be stated as an assumption.

4. **[affects a conclusion] Cells 84 and 108: one bad electrode in one control drives two topography outcomes.** Control 895 has 17.7 dB at AFz, and the next control has 1.8 dB. The cleaning did not flag the channel.
   - Without 895 the control maximum for fig4m moves to Cz, so part 1 would hold. Parts 2 and 3 were not recomputed.
   - For fig6f the maximum moves to PO3 under (a), still partial, and to FC1 under (b), which would be reproduced.

5. **[affects a conclusion] Variant notebook, cell 3: fig5ef depends on the cleaning set.** With the script's epochs the error-difference cluster is not significant (p=0.091), which would reproduce the claim. This was run for one reading and one seed, with a different sample (27 and 27, control 911 dropped). The not_reproduced outcome should carry this caveat.

6. **[affects a conclusion] Cells 42, 44, 136 and 140: six participants have no resting data.** Tests use 25 and 25 instead of 28 and 28, and classifiers train on 24 instead of 27. The resting alpha result should be described as inconclusive, not as evidence against the paper.

7. **[does not affect a conclusion] Cells 136, 138 and 140: sensitivity and specificity are oriented differently between claims.** The combined classifier passes only under (a) with the main seed, while alpha and the single contrasts pass only under (b). The criteria allow this per claim, but one figure cannot use both. Under (b) throughout, the combined result is partial for the main seed (76.2 against a limit of 75.9) and passes for the other four.

8. **[does not affect a conclusion] Cells 65, 97 and 131: `at most 6` and `pooled` are adopted without a stated reason.** All readings agree, so nothing changes.

9. **[does not affect a conclusion] Cell 46: a named variant was not run.** The fig2b criterion asks for the average over all cleaned epochs, including feedback and test phase. Only the script's window range was run, and the variant notebook omits these spectra.

10. **[does not affect a conclusion] Cell 17: the statement about participant 820 is too strong.** Session 2 as ON fits the authors' values better for cue, response and post-error. For the error contrast the ON correlation is better with the dataset's label (0.994 against 0.984).

11. **[does not affect a conclusion] `Study.stack`: maps and electrode tests leave out participants without a value.** Under `fill` these tests have 26 or 27 PD, while the ANOVAs fill in the group mean. This is stated in `study.py`, and the `first` reading gives the same outcomes.

12. **[does not affect a conclusion] Cell 142: "10-fold" holds out 2 of 25 (8%), not 10%.**

13. **[does not affect a conclusion] Cell 65: the differing electrodes are listed but not compared with the para-median leads, as the fig3m criterion asks.** They are C3, C1, Oz, O2, PO8 and P6, so four of six are posterior.

**Checks that found no fault**
- On synthetic data, `anova` matches t-tests and direct sums of squares.
- The wavelets peak at the right frequency and time, and the theta bins run from 3.95 to 8.07 Hz.
- `cluster_test` gave false positives in 4, 4 and 1 of 60 null runs (between, swap, script).
- `classify` gives about 50% on noise and scales with training data only, so I found no leakage.
- `spline_matrix` and `previous_response` behave as described.
- Outcomes derive from the loaded data. The authors' spreadsheets of theta and ERP values are used only as checks.

**Claims file against the paper.** I found no misreading that changes an outcome. Three criteria list readings without saying which decides: fig4gh, fig9-single and fig6e.

**Blocked claims.** The notebook blocks none. The archive's file list confirms that ds003509 1.1.0 has no resting recordings (84 recordings, 56 participants) and that ds003490 1.1.0 has 50 participants and 75 recordings. The six missing people cannot be recovered from either.

## C. What I could not check

- **Cleaning and ICA (`clean`).** I did not run it, as Picard was not installed and the data were not to be downloaded. A table of blink component maps, or Cz before and after removal, would help. The largest VEOG correlation is as low as 0.01 in some recordings.
- **pop_rejchan settings.** The helper uses EEGLAB defaults (kurtosis above 400, not normalised). I could not confirm that `APPLE_PDDys_CC.m` calls it that way. Printing that line would settle it.
- **Why 59 of 60 channels fail in participant 824's ON session.** Cell 4 shows Cz as bad, but almost all channels are flagged after re-referencing to FCz, which suggests a transient at FCz. Kurtosis per channel, before and after re-referencing, would show this.
- **fig4m without control 895.** Printing parts 2 and 3 for that variant would show whether it becomes reproduced.
- **fig5ef robustness.** All readings and five seeds in the variant notebook, plus the main analysis without control 911, would separate the effect of cleaning from that of the sample.
- **Reaction times and error rates against the authors' values.** `Figure1_All_RTs.xlsx` is in the archive but not used. A comparison could settle the summary measure and the error-rate denominator.
- **Event timing.** The clock check is inconclusive (t of 2 or less) in 15 of 83 recordings, as the notebook says.

## End of run

20 turns, 3 minutes, $2.58 at API prices, result: success.
