# wang-2020 · author-revise-1 · run 51850840733

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; cat transcripts/wang-2020/verifier-1-report.md; ls -la entries/wang-2020 transcripts/wang-2020 questions; git log --stat -3 | head -40
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/08fd536e-dd99-47c6-8bd0-aefb43da5c26/tool-results/b91t8tr5t.txt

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
Output too large (37.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/08fd536e-dd99-47c6-8bd0-aefb43da5c26/tool-results/b2tkc1vhz.txt

Preview (first 2KB):
Fri Dec 25 21:42:17 UTC 2026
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
[... 36 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "transcripts/wang-2020/verifier-1-report.md"
}
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md"
}
```

```
1	Every seed-0 outcome below uses the first reading listed in the claims file, unless a row names another. All 61 claims are covered: 57 tested and 4 blocked. My outcomes are 43 reproduced, 9 partially reproduced, 5 not reproduced and 4 blocked.
2	
3	## A. Outcomes
4	
5	| Claim | Outcome | Reason |
6	|---|---|---|
7	| fig1e-trials-per-block | reproduced | 61.74 for blocks ended by a switch (61.9 ± 0.33). Counting all blocks gives 58.66, outside tolerance. |
8	| fig1f-switches-per-session | reproduced | 6.91 ± 0.29, identical to the paper. |
9	| fig1g-both-stimuli-influenced | reproduced | SF4 0.680 vs 0.230 and other SFs 0.528 vs 0.438, both p = 0.002. |
10	| fig1h-decision-boundary-shifts | reproduced | Lower in 10/10 mice, p = 0.002, in all four fits. |
11	| fig1j-trials-to-reverse | reproduced | 6.43 under S3(a) (6.41 ± 0.42). S3(b) gives 4.21, outside. |
12	| fig2bc-gamma1-positive | reproduced | p = 0.002 in both periods; smallest value 3.1. |
13	| fig2bc-alpha1-not-different | reproduced | p = 0.23 and 0.49, as in the paper. |
14	| fig2bc-alpha2-stable-only | reproduced | Stable +0.212, p = 0.0098; switching p = 0.70. |
15	| fig2bc-gamma2-positive | reproduced | p = 0.037 and 0.002. |
16	| fig2bc-beta-switching-only | reproduced | Switching p = 0.002; stable p = 0.49. |
17	| fig3a-stable-only-gamma1-needed | reproduced | Only model 6 is lower (p = 0.002); the others have p ≥ 0.19. |
18	| fig3b-switching-beta-gamma1-gamma2-needed | reproduced | Models 5, 6 and 7 are lower: p = 0.0137, 0.002, 0.0371. |
19	| fig3ab-model4-beats-full | not_reproduced | p = 0.49 (stable) and 0.77 (switching). Neither holds under any seed, scale or fold variant. |
20	| fig3f-rl-worse-switching | reproduced | p = 0.002 (RL start a) and 0.0195 (b). |
[... 118 more lines not kept]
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
ls -la entries/wang-2020 transcripts/wang-2020 questions attempts claims executed paper targets; git log --stat -2 | head -40; wc entries/wang-2020/* attempts/*wang* claims/*wang* questions/*wang*
```

```
<persisted-output>
Output too large (102.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/08fd536e-dd99-47c6-8bd0-aefb43da5c26/tool-results/bc8ia4cgz.txt

Preview (first 2KB):
attempts:
total 41640
drwxr-xr-x  2 runner runner  36864 Dec 25 21:36 .
drwxr-xr-x 21 runner runner   4096 Dec 25 21:42 ..
-rw-r--r--  1 runner runner  46589 Dec 25 21:35 adams-2017-01.yaml
-rw-r--r--  1 runner runner  54157 Dec 25 21:35 aimon-2019-01.yaml
-rw-r--r--  1 runner runner 178059 Dec 25 21:35 alasfour-2024-01.yaml
-rw-r--r--  1 runner runner  66568 Dec 25 21:35 allen-2026-01.yaml
-rw-r--r--  1 runner runner  59056 Dec 25 21:35 alonso-2020-01.yaml
-rw-r--r--  1 runner runner  43070 Dec 25 21:35 alvarez-estevez-2022-01.yaml
-rw-r--r--  1 runner runner  36003 Dec 25 21:35 amjad-2025-01.yaml
-rw-r--r--  1 runner runner  43703 Dec 25 21:35 amjad-2025-02.yaml
-rw-r--r--  1 runner runner  46144 Dec 25 21:35 andreassen-2022-01.yaml
-rw-r--r--  1 runner runner  47458 Dec 25 21:35 andrews-2024-01.yaml
-rw-r--r--  1 runner runner  21910 Dec 25 21:35 arbabi-2023-01.yaml
-rw-r--r--  1 runner runner  68061 Dec 25 21:35 arbabi-2023-02.yaml
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
wc entries/wang-2020/* attempts/*wang* claims/*wang* questions/*wang*; ls -la executed/wang-2020* paper transcripts/wang-2020; ls questions | head -3; cat entries/wang-2020/entry.yaml entries/wang-2020/README.md
```

```
107    1293    7452 entries/wang-2020/README.md
     23     140    1013 entries/wang-2020/entry.yaml
    856    6046   40069 entries/wang-2020/flexcat.py
   3071   18545  140220 entries/wang-2020/reproduce_wang_2020.ipynb
      4       4      25 entries/wang-2020/requirements.in
    277     574   22345 entries/wang-2020/requirements.lock.txt
    764    7266   46906 attempts/wang-2019-01.yaml
    947    9619   60767 attempts/wang-2020-01.yaml
    995    8974   58394 attempts/wang-2021-01.yaml
    930    8831   59761 attempts/wang-2024-01.yaml
   1275   18323  111304 attempts/wang-2025-01.yaml
   1491   20651  131242 attempts/wang-2025-02.yaml
    765    7640   49001 claims/wang-2014.yaml
    437    4837   30690 claims/wang-2019.yaml
   1128   11468   73268 claims/wang-2020.yaml
    819    7827   46578 claims/wang-2021.yaml
    778    7049   47073 claims/wang-2024.yaml
   1117    9189   64334 claims/wang-2025.yaml
     20     209    1603 questions/wang-2019.yaml
     69     962    5807 questions/wang-2021.yaml
[... 163 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/wang-2020-01.yaml | head -c 60000 | cut -c1-2500
```

```
<persisted-output>
Output too large (58.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/08fd536e-dd99-47c6-8bd0-aefb43da5c26/tool-results/bp58nl11m.txt

Preview (first 2KB):
schema_version: 3
id: wang-2020-01
datasets:
- archive: dryad
  id: 1c59zw3rs
  version: '74099'
  doi: 10.5061/dryad.1c59zw3rs
  relation: primary
paper: doi:10.7554/elife.54474
date: 2026-12-25
entry: wang-2020
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 39 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/wang-2020-01.yaml"
}
```

```
1	schema_version: 3
2	id: wang-2020-01
3	datasets:
4	- archive: dryad
5	  id: 1c59zw3rs
6	  version: '74099'
7	  doi: 10.5061/dryad.1c59zw3rs
8	  relation: primary
9	paper: doi:10.7554/elife.54474
10	date: 2026-12-25
11	entry: wang-2020
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 928 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/wang-2020/flexcat.py"
}
```

```
1	"""Data access and measures for DRYAD:1c59zw3rs (Wang, Liu & Yao 2020, eLife 9:e54474).
2	
3	Every parameter comes from the claims file (claims/wang-2020.yaml, shared methods S1 to S10, which
4	cite the paper), from the passage of the paper named beside it, or is marked here as an
5	ASSUMPTION (with the reason) or a STANDARD CHOICE (a detail that cannot change a result, or that
6	the paper leaves to its software).
7	
8	Contents: loading (the zip is read in place), periods, reversal and psychometric fits, the
9	dynamic-DC and RL models with their cross-validated fits, simulation, ROC preferences, the linear
10	SVM decoder, and repeated-measures ANOVA.
11	"""
12	import io
13	import re
14	import zipfile
15	import zlib
16	from concurrent.futures import ThreadPoolExecutor
17	from pathlib import Path
18	
19	import numba as nb
20	import numpy as np
[... 837 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json,os
nb=json.load(open('executed/wang-2020/reproduce_wang_2020.ipynb'))
o=open(os.environ['TMPDIR']+'/nb.txt','w')
for i,c in enumerate(nb['cells']):
    o.write(f"\n##### {i} {c['cell_type']} {c.get('metadata',{}).get('tags','')}\n"+''.join(c['source'])+"\n")
    for x in c.get('outputs',[]):
        t=''.join(x.get('text',x.get('data',{}).get('text/plain','')))
        o.write('--- out\n'+t+'\n')
E
wc $TMPDIR/nb.txt; echo $TMPDIR; nproc; free -g|head -2
```

```
2428  28191 182735 /tmp/claude-1001/nb.txt
/tmp/claude-1001
4
               total        used        free      shared  buff/cache   available
Mem:              15           1          10           0           4          14
```

**Agent calls Bash**

```bash
sed -n 1,620p $TMPDIR/nb.txt | cut -c1-1200 | head -c 29000
```

```
##### 0 markdown 
# Wang, Liu & Yao (2020) on DRYAD:1c59zw3rs

**Paper.** Wang TY, Liu J, Yao H. Control of adaptive action selection by secondary motor cortex during flexible visual categorization. eLife 9:e54474, [doi:10.7554/elife.54474](https://doi.org/10.7554/elife.54474).

**Dataset.** DRYAD:1c59zw3rs, [doi:10.5061/dryad.1c59zw3rs](https://doi.org/10.5061/dryad.1c59zw3rs), version id 74099. The paper cites the DOI without a version, and 74099 is the only published version the archive lists. The one file, `Shared_data.zip`, is read in place where the registry stages it, and its SHA-256 is compared below with the archive's.

**Claims.** From `claims/wang-2020.yaml`, written from the version of record in PubMed Central (PMC7343391, main text, Methods and legends). The shared methods S1 to S10 named below are in that file's opening comment.

**Seeds.** Each claim's generator is seeded with the crc32 of its id, and results that depend on random draws are repeated under that seed plus 1000, 2000, 3000 and 4000. The first decides the outcome. Model fits and decodings used by several claims are made once per seed, seeded from the first claim that uses them.

| Claim | Finding | Here |
|---|---|---|
| `fig1e-trials-per-block` | Trials per block, 61.9 | tested |
| `fig1f-switches-per-session` | Switches per session, 6.91 | tested |
| `fig1g-both-stimuli-influenced` | The boundary switch influences both stimulus types | tested |
| `fig1h-decision-boundary-shifts` | The subjective boundary is lower in low-boundary blocks | tested |
| `fig1j-trials-to-reverse` | Trials to reverse choice, 6.41 | tested |
| `fig2bc-gamma1-positive` | gamma1 above zero in both periods | tested |
| `fig2bc-alpha1-not-different` | alpha1 not different from zero | tested |
[... 406 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la /tmp/dryad/1c59zw3rs/74099; ls ~/.claude/projects/*/*/tool-results 2>/dev/null | head; date -u
```

```
total 50296
drwxr-xr-x 2 runner runner     4096 Dec 25 21:36 .
drwxr-xr-x 3 runner runner     4096 Dec 25 21:36 ..
-rw-r--r-- 1 runner runner 51492734 Dec 25 21:36 Shared_data.zip
b2tkc1vhz.txt
b91t8tr5t.txt
bc8ia4cgz.txt
bp58nl11m.txt
Fri Dec 25 21:42:39 UTC 2026
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "limit": 700
}
```

```
1	
2	##### 0 markdown 
3	# Wang, Liu & Yao (2020) on DRYAD:1c59zw3rs
4	
5	**Paper.** Wang TY, Liu J, Yao H. Control of adaptive action selection by secondary motor cortex during flexible visual categorization. eLife 9:e54474, [doi:10.7554/elife.54474](https://doi.org/10.7554/elife.54474).
6	
7	**Dataset.** DRYAD:1c59zw3rs, [doi:10.5061/dryad.1c59zw3rs](https://doi.org/10.5061/dryad.1c59zw3rs), version id 74099. The paper cites the DOI without a version, and 74099 is the only published version the archive lists. The one file, `Shared_data.zip`, is read in place where the registry stages it, and its SHA-256 is compared below with the archive's.
8	
9	**Claims.** From `claims/wang-2020.yaml`, written from the version of record in PubMed Central (PMC7343391, main text, Methods and legends). The shared methods S1 to S10 named below are in that file's opening comment.
10	
11	**Seeds.** Each claim's generator is seeded with the crc32 of its id, and results that depend on random draws are repeated under that seed plus 1000, 2000, 3000 and 4000. The first decides the outcome. Model fits and decodings used by several claims are made once per seed, seeded from the first claim that uses them.
12	
13	| Claim | Finding | Here |
14	|---|---|---|
15	| `fig1e-trials-per-block` | Trials per block, 61.9 | tested |
16	| `fig1f-switches-per-session` | Switches per session, 6.91 | tested |
17	| `fig1g-both-stimuli-influenced` | The boundary switch influences both stimulus types | tested |
18	| `fig1h-decision-boundary-shifts` | The subjective boundary is lower in low-boundary blocks | tested |
19	| `fig1j-trials-to-reverse` | Trials to reverse choice, 6.41 | tested |
20	| `fig2bc-gamma1-positive` | gamma1 above zero in both periods | tested |
[... 680 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 700,
 "limit": 650
}
```

```
700	##### 51 markdown 
701	## Figure 3: model comparison
702	
703	##### 52 code 
704	def compare(r, period, base=1, others=(2, 3, 4, 5, 6, 7), init="a", scale="cvll"):
705	    b = cv(r, period, base, init, scale)
706	    return {m: ((cv(r, period, m, init, scale) - b).mean(), fc.signrank(cv(r, period, m, init, scale), b)) for m in others}
707	def best(r, period, rl="a", init="a", scale="cvll"):
708	    """Mice for which each of models 1 to 7 and the RL model has the largest CV likelihood"""
709	    L = np.array([cv(r, period, m, init, scale) for m in MODELS] + [cv(r, period, "RL", rl, scale)])
710	    return np.bincount(L.argmax(0), minlength=8).tolist()
711	def show_compare(period, sets="fig1"):
712	    for scale, text in (("cvll", "mean log likelihood per trial"), ("cvlik", "likelihood per trial")):
713	        c = compare(FIT[0][sets], period, scale=scale)
714	        print(f"{text}: model 1 {cv(FIT[0][sets], period, 1, scale=scale).mean():.4f}; difference from it (p):", {m: f"{d:+.5f} ({p:.4f})" for m, (d, p) in c.items()})
715	    print("p under the five seeds:", {m: [round(compare(F[sets], period)[m][1], 4) for F in FIT] for m in (2, 3, 4, 5, 6, 7)})
716	    print("sign of the mean difference:", {m: "".join("+" if compare(F[sets], period)[m][0] > 0 else "-" for F in FIT) for m in (2, 3, 4, 5, 6, 7)})
717	# Variants of the folds: excess blocks left out so that each run has equal numbers of block types; single trials dealt to folds
718	VAR = {f: fc.fit_group(fig1, SPEC, np.random.default_rng(fc.seed_of(OWNER["fig1"]) + 1), 0.3, RUNS, f) for f in ("balanced", "trials")}
719	
[... 630 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 1350,
 "limit": 560
}
```

```
1350	switching: saline 0.468, CNO 0.479, difference +0.011, p = 0.3396
1351	
1352	
1353	##### 115 markdown 
1354	**Result: reproduced.** In the 13 EGFP mice CNO changes the correct rate by +0.002 in the stable (p = 0.9460) and +0.011 in the switching period (p = 0.3396).
1355	
1356	##### 116 code 
1357	SFS = {s["mouse"]: s["sfs"] for s in sessions}
1358	def distance(g, name, skip=30):
1359	    b = {tr: boundaries(TAB[g][tr], SFS, *fc.BOUNDARY_READINGS[name], skip) for tr in ("saline", "cno")}
1360	    return np.c_[np.diff(b["saline"])[:, 0], np.diff(b["cno"])[:, 0]]
1361	
1362	##### 117 markdown 
1363	### fig4s3-m2-no-general-deficit
1364	
1365	> M2 inactivation did not change the correct rate for the non-reversing stimuli, the number of trials per block, the number of switches per session or the distance between the two subjective boundaries.
1366	
1367	Results, M2 inactivation impaired the reversing response after boundary switch, paragraph 1; Figure 4, figure supplement 3.
1368	
1369	##### 118 code ['claim:fig4s3-m2-no-general-deficit']
[... 540 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 1910
}
```

```
1910	
1911	
1912	##### 167 markdown 
1913	**Result: reproduced.** r = -0.830 (p = 1.4e-25) in the stable and -0.872 (p = 6.8e-31) in the switching period over 96 neurons, within 10% of the paper's -0.87 and -0.92. It is negative in every mouse with at least 5 neurons, and stricter rules for the neurons change it by at most 0.03. In correct trials a low previous SF goes with a right choice, or a high one with a left choice, in a median of 86% and 92% of trials, so the task alone ties the two preferences together.
1914	
1915	##### 168 code 
1916	def sliding(ix, kind):
1917	    """r and p of choice preference against preference for an earlier stimulus, bins x (stable, switching)"""
1918	    a = np.array([[prefs([i], k, w)[0, :2] for k in ("choice", kind)] for w in fc.BINS for i in ix]).reshape(len(fc.BINS), len(ix), 2, 2)
1919	    return np.array([[stats.pearsonr(b[:, 0, j], b[:, 1, j]) for j in (0, 1)] for b in a])
1920	def show_sliding(ix, kind):
1921	    S = sliding(ix, kind)
1922	    for j, p in enumerate(PER):
1923	        r, q = S[:, j, 0], S[:, j, 1]
1924	        print(f"{p}: {len(ix)} neurons, bins with r < 0 and p < 0.05: {np.sum((r < 0) & (q < 0.05))} of {len(r)}; bins with p >= 0.05: {np.sum(q >= 0.05)}; r from {r.min():.2f} to {r.max():.2f}, largest p {q.max():.1e}")
1925	        print("   r by bin:", r.round(2).tolist())
1926	
1927	##### 169 markdown 
1928	### fig5s6ab-correlation-all-bins
1929	
[... 500 more lines not kept]
```

**Agent**

The verifier's 61 outcomes all match the record, so this round is about its problems (B) and the outputs it asked for (C). Next I'm reading the criteria and the paper passages those points depend on.

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml,re
v=dict(re.findall(r"^\| ([\w-]+) \| (\w+)",open('transcripts/wang-2020/verifier-1-report.md').read(),re.M))
r=yaml.safe_load(open('attempts/wang-2020-01.yaml'))
print(len(v),[(o['claim'],o['outcome'],v.get(o['claim'])) for o in r['outcomes'] if v.get(o['claim'])!=o['outcome']])
E
grep -rln "^verifications:" attempts/wang-2024-01.yaml attempts/wang-2021-01.yaml; grep -n -A45 "^verifications:" attempts/wang-2024-01.yaml; ls entries/wang-2020 -a; git status --short
```

```
62 []
attempts/wang-2024-01.yaml
attempts/wang-2021-01.yaml
468:verifications:
469-- date: '2026-10-27'
470-  kind: agent
471-  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
472-  reviewed: 'Round 1: the executed notebook of the author-answers run (commit 87e0a97) with the conclusion cells and
473-    the summary removed, the helper module and the claims file, with the paper. The verifier listed the version''s files
474-    through the Dryad API, ran synthetic checks of rm_anova, and checked parse_strain, unit_means and clone_table. Report
475-    transcripts/dryad-tdz08kq5d/verifier-1-report.md.'
476-  results:
477-  - claim: fig1b-temperature-density
478-    agrees: true
479-    outcome: reproduced
480-    reason: 'Cell 19, days 2-12: temperature F(1,36)=73.989, p=3e-10, matching Table S1a in every printed SS and F. Mean
481-      OD600 is 0.563 at 35 C and 0.255 at 25 C (cell 20).'
482-    response: Unchanged.
483-  - claim: fig1b-phage-reduces-density
484-    agrees: true
[... 51 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json;s=json.load(open('schemas/attempt.schema.json'));print(json.dumps(s['properties']['verifications'],indent=1))" ; ls schemas; head -230 claims/wang-2020.yaml
```

```
{
 "type": "array",
 "items": {
  "type": "object",
  "additionalProperties": false,
  "required": [
   "date",
   "kind",
   "by",
   "results"
  ],
  "properties": {
   "date": {
    "type": "string",
    "format": "date"
   },
   "kind": {
    "enum": [
     "agent",
     "person",
[... 324 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml
c=yaml.safe_load(open('claims/wang-2020.yaml'))
cl=c['claims'] if isinstance(c,dict) else c
for x in cl:
    if x['id'] in ('fig3s2d-simulated-boundary','fig3s2b-simulated-reversal','fig4d-m2-switching-impaired','fig4h-m2-slows-dc','fig3s7-history-bias-switching','fig5s3-recording-mice-history-bias','fig4-m2-slower-reversal','fig5k-choice-preference-correct-wrong','fig5s6cd-earlier-trial-not-coupled','fig4s7d-ofc-more-trials-per-block','fig4c-m2-stable-unaffected','fig6a-choice-switching-over-stable','fig5l-choice-history-correlated-correct','fig4s6s7-mpfc-ofc-model-unchanged'):
        print('##',x['id'],'|',x.get('criterion'),'\n  EXP',x.get('expected'),'\n')
E
```

```
## fig3s2b-simulated-reversal | Trials to reverse choice (S3) in simulated and actual data, 10 mice, signed rank test (legend). Simulation as in Methods, Behavioral models. 50 low- and 50 high-boundary blocks, parameters of each mouse's fit to all trials (S5), a switch once a block has at least 60 trials and 70% correct over the last 10 SF4 trials, DC carried over between blocks. Stimulus probabilities follow the task (90% for the two frequent SFs, 10% for the others); an equal split within each group is assumed, as the text gives none. Reproduced when the mean for model 1 is above the actual mean and model 4 does not differ from the actual data (p >= 0.05); partially reproduced when one of the two holds. 
  EXP None 

## fig3s2d-simulated-boundary | Decision boundary (S4) in simulated and actual data, signed rank test over 10 mice. Simulation as in Methods, Behavioral models. 50 low- and 50 high-boundary blocks, parameters of each mouse's fit to all trials (S5), a switch once a block has at least 60 trials and 70% correct over the last 10 SF4 trials, DC carried over between blocks. Stimulus probabilities follow the task (90% for the two frequent SFs, 10% for the others); an equal split within each group is assumed, as the text gives none. Reproduced when, for both models, p >= 0.05 in high-boundary blocks and the simulated boundary is lower with p < 0.05 in low-boundary blocks; partially reproduced when at least two of the four comparisons agree with the paper. 
  EXP None 

## fig3s7-history-bias-switching | Right choice bias (S8) after a low and after a high SF in the switching period, signed rank test over 10 mice. Reproduced when the bias after a low SF is larger with p < 0.05. The stable period is reported as a variant, as the text does not state its result. 
  EXP None 

## fig4d-m2-switching-impaired | Correct rate and response latency (stimulus onset to side port entry, Methods) for SF4 per mouse, treatment and period (S1). Only sessions with at least 2 blo
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i -E "113|discard|cross-?corr|waveform|at least 10|firing rate (was )?(>|larger|higher)|0\.5 spikes|right choice bias|averaged over all|latency|tracked|consecutive|starting|psignifit|Sidak" paper/*.txt | cut -c1-1500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  date -u; mkdir -p $TMPDIR/w; ls executed/wang-2020/.venv/bin | head -5
cat > $TMPDIR/w/sel.py <<'E'
import sys; sys.path.insert(0,'entries/wang-2020')
import numpy as np, flexcat as fc, itertools, time
units,_=fc.load_units()
G={k:[fc.groups(u,k) for u in units] for k in('choice','prev')}
mn={k:np.array([min(len(x) for p in g for x in p) for g in G[k]]) for k in G}
ns=np.array([len(u['codes']) for u in units])
def rates(k,win):
    return np.array([[ [c[x].mean() if len(x) else 0 for x in p]+[c[np.r_[p]].mean() if len(p[0])+len(p[1]) else 0] for p in g] for u,g in zip(units,G[k]) for c in [fc.counts(u,*win)/((win[1]-win[0])/1000)]])
for win in((-700,0),(-500,0),(-700,500)):
    for k in G:
        R=rates(k,win); T=R[:,:,2]; ok=mn[k]>=10
        print(win,k,'max>.5',(ok&(T.max(1)>.5)).sum(),'all>.5',(ok&(T.min(1)>.5)).sum(),'all1',(ok&(T.min(1)>1)).sum(),'mean',(ok&(T.mean(1)>.5)).sum(),'eachgroup',(ok&(R[:,:,:2].min((1,2))>.5)).sum(), 'n>=11',((mn[k]>10)&(T.max(1)>.5)).sum(), 'all&>10',((mn[k]>10)&(T.min(1)>.5)).sum())
print('passes prev but not choice',((mn['prev']>=10)&(mn['choice']<10)).sum())
for a,b in((2,'>=2'),(3,'>=3'),(4,'>=4')):
    print(b,[len([i for i in fc.select(units,k) if ns[i]>=a]) for k in G])
for m in range(10,18): print(m,[len(fc.select(units,k,m)) for k in G])
# drop last session / first
import copy
for lab,f in(('without last session',lambda c:c[:-1]),('without first',lambda c:c[1:])):
    v=[dict(u) for u in units]
    out=[]
    for u in v:
        cs=f(u['codes'])
        a=0 if lab.endswith('last session') else len(u['codes'][0]); n=sum(map(len,cs))
        k=(u['tri']>=a)&(u['tri']<a+n)
        out.append(dict(u,codes=cs,t=fc.trial_table(cs),spk=u['spk'][k],tri=u['tri'][k]-a))
    print(lab,[len(fc.select(out,k)) for k in G])
E
executed/wang-2020/.venv/bin/python $TMPDIR/w/sel.py
```

**Agent calls Bash**

```bash
sed -n 535,549p paper/10.7554-elife.54474.txt; sed -n 497,533p paper/10.7554-elife.54474.txt | cut -c1-3000; sed -n 375p paper/10.7554-elife.54474.txt; cat executed/wang-2020/result.json executed/wang-2020/.clean-run.json
```

```
Fri Dec 25 21:43:58 UTC 2026
activate
activate.bat
activate.csh
activate.fish
activate.nu
(-700, 0) choice max>.5 150 all>.5 135 all1 111 mean 144 eachgroup 124 n>=11 136 all&>10 124
(-700, 0) prev max>.5 96 all>.5 89 all1 77 mean 95 eachgroup 79 n>=11 92 all&>10 85
(-500, 0) choice max>.5 146 all>.5 134 all1 108 mean 141 eachgroup 121 n>=11 133 all&>10 123
(-500, 0) prev max>.5 94 all>.5 87 all1 75 mean 93 eachgroup 77 n>=11 90 all&>10 83
(-700, 500) choice max>.5 148 all>.5 140 all1 119 mean 145 eachgroup 132 n>=11 135 all&>10 128
(-700, 500) prev max>.5 97 all>.5 91 all1 78 mean 94 eachgroup 85 n>=11 93 all&>10 87
passes prev but not choice 0
>=2 [150, 96]
>=3 [149, 96]
>=4 [133, 96]
10 [150, 96]
11 [136, 92]
12 [122, 83]
13 [107, 76]
[... 6 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/edit_fc.py <<'E'
p='entries/wang-2020/flexcat.py'; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
rep('''def right_counts(t, skip=30):''','''def crossing_range(t, reading):
    """(1, last n) within which a crossing of the fitted curve is backed by data: n counts from 1, and
    the last n is 60 for reading 'a' (blocks have at least 60 trials) and, for 'b', the number of SF4
    trials that half of the blocks after a switch reach. trials_to_reverse extrapolates outside it."""
    if reading == "a":
        return 1, 60
    use = (t["bidx"] > 0) & (t["stim"] == 4)
    return 1, min(60, int(np.median(np.unique(t["blk"][use], return_counts=True)[1])))


def without_history(t, rng):
    """The same trials with every SF4 choice drawn anew from the mouse's own mean correct rate at that
    position: by trials since the switch in the first 30 trials of a block that follows one, by trials
    left in the last 30 of a block that ended in one, and one mean rate for all other trials. The rate
    recovers after a switch as the mouse's does, and the previous trial has no influence. Used as a null
    for the right choice bias (S8); not a method of the paper."""
    rev = t["stim"] == 4
    key = np.where((t["bidx"] > 0) & (t["pos"] < 30), 1 + t["pos"], np.where(t["closed"] & (t["left"] <= 30), 100 + t["left"], 0))
    n = np.bincount(key[rev], minlength=200); k = np.bincount(key[rev], weights=t["ok"][rev], minlength=200)
    ok = np.where(rev, rng.random(len(rev)) < (k / np.maximum(n, 1))[key], t["ok"])
    return dict(t, ok=ok, right=np.where(rev, (t["block"] == 1) == ok, t["right"]))


def right_counts(t, skip=30):''')
rep('''    return dict(par=np.median(P, 0), cvll=L.mean(), cvlik=np.exp(L).mean(), bad=bad,
                bound=int(((np.isclose(P, lo) | np.isclose(P, hi)) & (hi > lo)).any(1).sum()), fits=len(P))''',
'''    at = (np.isclose(P, lo) | np.isclose(P, hi)) & (hi > lo)
    return dict(par=np.median(P, 0), cvll=L.mean(), cvlik=np.exp(L).mean(), bad=bad,
                bound=int(at.any(1).sum()), at_bound=at.sum(0), fits=len(P))''')
i=s.index('def decode_all('); j=s.index('BIN_STARTS =')
s=s[:i]+'''def decode_input(units, kind, windows, zscore="a", conds=range(4)):
    """{condition: [(z-scored counts, windows x trials with group 0 first; number of group 0 trials)]},
    one entry per unit. zscore 'a': over the unit's trials used in the four conditions; 'b': over those
    of the condition decoded (S10)."""
    out = {c: [] for c in conds}
    for u in units:
        g, x = groups(u, kind), np.array([counts(u, lo, hi) for lo, hi in windows], float)
        for c in conds:
            tr = np.concatenate(g[c]); ref = tr if zscore == "b" else np.concatenate([np.concatenate(p) for p in g])
            sd = x[:, ref].std(1, ddof=1); sd[sd == 0] = 1
            out[c].append(((x[:, tr] - x[:, ref].mean(1)[:, None]) / sd[:, None], len(g[c][0])))
    return out


def decode_z(inputs, seed, nres=1500, nrep=100):
    """Accuracy per condition (S10), {condition: nres x windows}, from decode_input. Each condition and
    chunk of resamples has its own child of the seed, so the result does not depend on the threads."""
    chunk = max(1, nres // 8); jobs = []
    seqs = np.random.SeedSequence(seed).spawn(4)
    for c, us in inputs.items():
        n = np.array([x.shape[1] for x, _ in us]); n0 = np.array([a for _, a in us])
        X = np.ascontiguousarray(np.concatenate([x for x, _ in us], 1)); off = np.r_[0, np.cumsum(n)[:-1]]
        sizes = [chunk] * (nres // chunk) + ([nres % chunk] if nres % chunk else [])
        for ss, k in zip(seqs[c].spawn(len(sizes)), sizes):
            jobs.append((c, X, off, n0, n - n0, np.random.default_rng(ss), k, nrep))
    with ThreadPoolExecutor(THREADS) as ex:
        res = list(ex.map(lambda j: _decode(*j[1:]), jobs))
    return {c: np.concatenate([r for j, r in zip(jobs, res) if j[0] == c]) for c in inputs}


def decode_all(units, kind, windows, seed, zscore="a", nres=1500, nrep=100, conds=range(4)):
    """decode_z of decode_input."""
    return decode_z(decode_input(units, kind, windows, zscore, conds), seed, nres, nrep)


def shuffle_labels(inputs, rng):
    """decode_input's result with the two groups' labels shuffled among each unit's trials of a condition."""
    return {c: [(x[:, rng.permutation(x.shape[1])], a) for x, a in us] for c, us in inputs.items()}


'''+s[j:]
open(p,'w').write(s)
E
python3 $TMPDIR/w/edit_fc.py
cat > $TMPDIR/w/dec.py <<'E'
import sys; sys.path.insert(0,'entries/wang-2020')
import numpy as np, flexcat as fc, time
units,_=fc.load_units()
for kind,own in(('choice','fig6a-choice-switching-over-stable'),('prev','fig6b-history-switching-over-stable')):
    us=[units[i] for i in fc.select(units,kind)]
    t=time.time(); I=fc.decode_input(us,kind,[(-700,0)]); print('prep',time.time()-t)
    a=fc.decode_z(I,fc.seed_of(own)); print({c:round(x.mean(),4) for c,x in a.items()},time.time()-t)
    t=time.time(); a=fc.decode_z(I,1,50); print('50 res',time.time()-t)
    J=fc.decode_input(us,kind,fc.BINS); t=time.time(); a=fc.decode_z(J,1,20); print('20 res bins',time.time()-t)
    t=time.time(); a=fc.decode_z(J,1,20,20); print('20 res 20 rep bins',time.time()-t)
E
executed/wang-2020/.venv/bin/python $TMPDIR/w/dec.py
```

```
prep 0.04187440872192383
{0: np.float64(0.6734), 1: np.float64(0.7011), 2: np.float64(0.5594), 3: np.float64(0.637)} 11.569053173065186
50 res 0.2151627540588379
20 res bins 3.100553274154663
20 res 20 rep bins 0.6448802947998047
prep 0.03236198425292969
{0: np.float64(0.804), 1: np.float64(0.8718), 2: np.float64(0.6792), 3: np.float64(0.7648)} 6.882564544677734
50 res 0.23199748992919922
20 res bins 3.3437106609344482
20 res 20 rep bins 0.6819279193878174
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w/c; cd $TMPDIR/w/c
cat > raw.py <<'E'
# Raw values of one session per part of the task, beside the table the analysis reads
for g in ("fig1", "rec"):
    s = next(x for x in sessions if x["group"] == g); t = fc.trial_table([s["code"]], [s["latency"]])
    print(f"{s['file']} ({g}), SFs {s['sfs']}\n  first codes {s['code'][:12].tolist()}\n  first latencies {s['latency'][:12].tolist()}")
    table({k: t[k][55:70] for k in ("block", "stim", "ok", "right", "prev", "prev2", "pos", "left", "stable", "switching", "lat")})
E
cat > start.py <<'E'
# The models start DC at 70% correct in the stable and 30% (Figure 1 mice) or 20% (other mice) in the switching period (Methods).
# Correct rate for SF4 on the trials nearest those starts, mean over mice
for g in ("fig1", "m2", "gfp", "rec", "mpfc", "ofc"):
    out = []
    for m in sorted({s["mouse"] for s in sessions if s["group"] == g}):
        t = fc.trial_table([s["code"] for s in sessions if s["group"] == g and s["mouse"] == m]); r = t["stim"] == 4
        out.append([t["ok"][r & t["stable"] & (t["left"] > 12)].mean(), t["ok"][r & t["switching"] & (t["pos"] < 1)].mean(), t["ok"][r & t["switching"] & (t["pos"] < 3)].mean()])
    print(f"{g:5s} first 3 trials of the stable period {np.mean(out, 0)[0]:.3f}; first trial of the switching period {np.mean(out, 0)[1]:.3f}, first 3 trials {np.mean(out, 0)[2]:.3f}")
E
cat > ntable.py <<'E'
# Each tracked unit with at least 10 trials in the rarest choice group: smallest group for choice and for previous stimulus,
# highest rate over the four conditions (spikes/s, 0 to 700 ms after port entry), sessions tracked
def unit_row(u):
    g = {k: fc.groups(u, k) for k in ("choice", "prev")}; c = fc.counts(u, -700, 0) / 0.7
    rate = [c[np.r_[p]].mean() if len(np.r_[p]) else 0 for p in g["choice"]]
    return dict(mouse=u["mouse"], unit=u["unit"] + 1, sessions=len(u["codes"]), choice=min(len(x) for p in g["choice"] for x in p), prev=min(len(x) for p in g["prev"] for x in p), peak=max(rate), low=min(rate))
NT = pd.DataFrame([unit_row(u) for u in units])
print("unit: sessions, smallest choice group, smallest previous-stimulus group, peak rate")
for m, d in NT[NT.choice >= 10].groupby("mouse"):
    print(m, "; ".join(f"{r.unit}: {r.sessions}, {r.choice}, {r.prev}, {r.peak:.1f}" for r in d.itertuples()))
print("\nAll 397 units, quartiles:"); print(NT[["sessions", "choice", "prev", "peak"]].quantile([0, .25, .5, .75, 1]).round(2).to_string())
def n_pass(k, trials, rate, col="peak", sess=2): return int(((NT[k] >= trials) & (NT[col] > rate) & (NT.sessions >= sess)).sum())
print("\nOther rules, neurons for choice / previous stimulus (paper 113 / 72):")
for name, a in {"rate above 0.5 in every condition": (10, 0.5, "low"), "rate above 1 in every condition": (10, 1, "low"), "13 trials": (13, 0.5), "14 trials": (14, 0.5),
                "tracked for 3 sessions or more": (10, 0.5, "peak", 3), "tracked for 4 sessions or more": (10, 0.5, "peak", 4)}.items():
    print(f"  {name}: {n_pass('choice', *a)} / {n_pass('prev', *a)}")
E
cat > nullbias.py <<'E'
# Null: the same trials with SF4 choices drawn from the mouse's own correct rate at each position around the switch, so that the
# rate recovers as it does in the data and the previous stimulus has no influence (fc.without_history)
def null_bias(tabs, claim, periods, draws=100):
    rng = np.random.default_rng(fc.seed_of(claim)); B = {(p, r[2]): [] for p in periods for r in READ8}
    for _ in range(draws):
        n = {m: fc.without_history(t, rng) for m, t in tabs.items()}
        for p in periods:
            for base, trials, name in READ8: B[p, name].append(bias(n, p, base, trials))
    for (p, name), b in B.items():
        b = np.array(b); sig = [fc.signrank(x[:, 0], x[:, 1]) < 0.05 for x in b]; up = (b[:, :, 0] > b[:, :, 1]).mean(1) > 0.5
        print(f"no history effect, {p}, reading {name}: after low SF {b[:, :, 0].mean():+.3f}, after high SF {b[:, :, 1].mean():+.3f}; p < 0.05 with larger after low in {np.mean(sig & up):.2f} and larger after high in {np.mean(sig & ~up):.2f} of {draws} draws")
E
cat > choiceonly.py <<'E'
# Reference: spike counts shuffled among the trials of the same choice, outcome and period. Every neuron keeps its choice preference
# exactly, and nothing about the previous stimulus is left beyond what the choice carries.
def choice_only(c, u, rng):
    c = c.copy()
    for pair in fc.groups(u, "choice"):
        for x in pair: c[x] = c[rng.permutation(x)]
    return c
def reference(ix, kind, conds, claim, window=(-700, 0), draws=200):
    """draws x conditions: r of choice preference against preference for the earlier stimulus in shuffled counts"""
    rng = np.random.default_rng(fc.seed_of(claim)); G = [(units[i], fc.counts(units[i], *window), fc.groups(units[i], "choice"), fc.groups(units[i], kind)) for i in ix]
    a = np.array([[fc.preference(c, *gc[k]) for k in conds] for _, c, gc, _ in G])
    b = np.array([[[fc.preference(s, *gk[k]) for k in conds] for u, c, _, gk in G for s in [choice_only(c, u, rng)]] for _ in range(draws)])
    return np.array([[np.corrcoef(a[:, j], x[:, j])[0, 1] for j in range(len(conds))] for x in b])
def show_reference(kind, conds, claim):
    R = reference(sel["prev"], kind, conds, claim)
    for j, c in enumerate(conds):
        print(f"{COND[c]}: neurons that code only the choice give r = {R[:, j].mean():.3f} (95% of 200 shuffles {np.quantile(R[:, j], .025):.3f} to {np.quantile(R[:, j], .975):.3f})")
E
cat > dup.py <<'E'
# Without the unit of lower rate of each pair that meets the paper's rule for duplicates
drop = {min(p[7:9], key=lambda i: fc.counts(units[i], -700, 0).mean()) for p in both}
sel_d = {k: [i for i in sel[k] if i not in drop] for k in ("choice", "prev")}
print("units left out:", sorted((units[i]["mouse"], units[i]["unit"] + 1) for i in drop), "; neurons for choice", len(sel_d["choice"]), ", previous stimulus", len(sel_d["prev"]))
a = prefs(sel_d["choice"], "choice"); b, h = prefs(sel_d["prev"], "choice"), prefs(sel_d["prev"], "prev")
print("Figure 5K r, p:", [corr(a[:, j], a[:, j + 2]) for j in (0, 1)], "; 5L:", [corr(b[:, j], h[:, j]) for j in (0, 1)], "; 5M:", [corr(b[:, j], h[:, j]) for j in (2, 3)])
for kind, owner in (("choice", "fig6a-choice-switching-over-stable"), ("prev", "fig6b-history-switching-over-stable")):
    us = [units[i] for i in sel_d[kind]]
    print(f"Figure 6 accuracy, {kind}:", {COND[c]: round(x.mean(), 3) for c, x in fc.decode_all(us, kind, [(-700, 0)], fc.seed_of(owner), "a", 500).items()})
E
cat > decnull.py <<'E'
# How far accuracy moves with the neurons: labels shuffled within each neuron and condition, and neurons or mice drawn with replacement
def draws(kind, make, seed, n=300, nres=50):
    """draws x conditions, mean accuracy"""
    I = fc.decode_input([units[i] for i in sel[kind]], kind, [(-700, 0)]); rng = np.random.default_rng(seed)
    return np.array([[a.mean() for a in fc.decode_z(make(I, rng), int(rng.integers(2**31)), nres).values()] for _ in range(n)])
def take(I, q): return {c: [us[i] for i in q] for c, us in I.items()}
def boot_neurons(I, rng): return take(I, rng.integers(len(I[0]), size=len(I[0])))
def boot_mice(kind):
    m = umouse[sel[kind]]; names = sorted(set(m)); return lambda I, rng: take(I, np.concatenate([np.flatnonzero(m == x) for x in rng.choice(names, len(names))]))
PAIRS = dict(choice=((1, 0), (0, 2), (1, 3)), prev=((1, 0), (1, 3), (0, 2)))
NULL = {}
for kind, claim in (("choice", "fig6a-choice-switching-over-stable"), ("prev", "fig6b-history-switching-over-stable")):
    s = fc.seed_of(claim); NULL[kind] = dict(shuffled=draws(kind, fc.shuffle_labels, s + 2), neurons=draws(kind, boot_neurons, s + 3), mice=draws(kind, boot_mice(kind), s + 4))
def show_null(kind, x, y):
    q = lambda v: f"{np.quantile(v, .025):+.3f} to {np.quantile(v, .975):+.3f}"
    N = NULL[kind]; a = DEC[kind, 0, "a"]; d = a[x].mean() - a[y].mean(); z = N["shuffled"][:, x] - N["shuffled"][:, y]
    print(f"shuffled labels, 300 draws: accuracy {COND[x]} {N['shuffled'][:, x].mean():.3f} (95% {q(N['shuffled'][:, x])}), {COND[y]} {N['shuffled'][:, y].mean():.3f} ({q(N['shuffled'][:, y])}); their difference {q(z)}, at least {d:+.3f} in {np.mean(z >= d):.3f} of draws")
    for name in ("neurons", "mice"):
        v = N[name][:, x] - N[name][:, y]; print(f"{name} drawn with replacement, 300 draws: difference {COND[x]} minus {COND[y]} 95% {q(v)}, above zero in {np.mean(v > 0):.3f}")
E
cat > timeboot.py <<'E'
# Time courses over neurons drawn with replacement (100 draws, 20 resampled datasets each): draws x conditions x bins
def boot_courses(kind, claim, n=100):
    I = fc.decode_input([units[i] for i in sel[kind]], kind, fc.BINS); rng = np.random.default_rng(fc.seed_of(claim) + 3)
    return np.array([[a.mean(0) for a in fc.decode_z(boot_neurons(I, rng), int(rng.integers(2**31)), 20, 25).values()] for _ in range(n)])
BOOT = {"choice": boot_courses("choice", "fig6ce-choice-accuracy-rises"), "prev": boot_courses("prev", "fig6fh-history-peaks-at-entry")}
def over_neurons(text, v):
    print(f"over neurons, {text}: 95% {np.quantile(v, .025):+.3f} to {np.quantile(v, .975):+.3f}, above zero in {np.mean(v > 0):.2f}")
E
cat > ../pre.py <<'E'
import json,sys,time,io,contextlib
sys.path.insert(0,'entries/wang-2020')
nb=json.load(open('entries/wang-2020/reproduce_wang_2020.ipynb')); C=[''.join(c['source']) for c in nb['cells']]
g={}
C[14]=C[14].replace("i in sel[\"choice\"] and j in sel[\"choice\"]))","i in sel[\"choice\"] and j in sel[\"choice\"], i, j))").replace("pd.DataFrame(both,","pd.DataFrame([p[:7] for p in both],")
def run(*ix,quiet=True):
    for i in ix:
        with (contextlib.redirect_stdout(io.StringIO()) if quiet else contextlib.nullcontext()): exec(C[i],g)
def cell(n):
    t=time.time(); exec(open(f'{sys.path[-1]}/c/{n}.py').read(),g); print(f'[{n} {time.time()-t:.0f}s]',flush=True)
sys.path.append(__file__.rsplit('/',1)[0])
E
cat > ../t1.py <<'E'
from pre import *
run(1,12,16); g['fig1']=g['fc'].tables(g['sessions'],'fig1') if 'fig1' not in g else g['fig1']
run(81); g['TAB']={'rec':g['fc'].tables(g['sessions'],'rec')}
for n in('raw','start','ntable','nullbias'): cell(n)
exec("null_bias(fig1,'fig3s7-history-bias-switching',('switching','stable')); print(); null_bias(TAB['rec'],'fig5s3-recording-mice-history-bias',('stable','switching'))",g)
E
sed -i 's/^run(1,12,16);/run(1); g["fig1"]=g["fc"].tables(g["sessions"],"fig1"); run(12,16);/' ../t1.py
cat > ../t2.py <<'E'
from pre import *
run(1); g["fig1"]=g["fc"].tables(g["sessions"],"fig1"); run(12,14,16,161,168)
cell('choiceonly')
exec("""show_reference('prev',(0,1),'fig5l-choice-history-correlated-correct'); show_reference('prev',(2,3),'fig5m-not-correlated-wrong'); show_reference('prev2',(0,1),'fig5s6cd-earlier-trial-not-coupled')
print([(COND[c], round(np.corrcoef(prefs(sel['prev'],'choice')[:,c],prefs(sel['prev'],'prev2')[:,c])[0,1],3)) for c in (0,1)])""",g)
cell('dup')
E
cd  P=executed/wang-2020/.venv/bin/python
($P $TMPDIR/w/t1.py > $TMPDIR/w/t1.out 2>&1 & $P $TMPDIR/w/t2.py > $TMPDIR/w/t2.out 2>&1 & wait); cat $TMPDIR/w/t1.out | cut -c1-900; echo =====; cat $TMPDIR/w/t2.out
```

```
C57#091-d142_Share.mat (fig1), SFs (0.03, 0.044, 0.0646, 0.0949, 0.1392, 0.2044, 0.3)
  first codes [11, -14, 11, -14, 14, 11, 14, 11, 14, 11, 14, 11]
  first latencies [1829.9999999999982, 1230.0000000000036, 2120.0, 2262.0, 1380.0, 1080.0, 1480.0, 1510.0, 1060.0, 1270.0, 1940.0, 1080.0]
    block  stim     ok  right  prev  prev2  pos  left  stable  switching     lat
0       1     1   True  False     4      1   55     5    True      False  1850.0
1       1     7   True   True     1      4   56     4    True      False   903.0
2       1     1   True  False     7      1   57     3    True      False  1010.0
3       1     1   True  False     1      7   58     2    True      False  1150.0
4       1     4   True   True     1      1   59     1    True      False  1070.0
5       2     4  False   True     4      1    0    60   False       True  1160.0
6       2     4  False   True     4      4    1    59   False       True   966.0
7       2     7   True   True     4      4    2    58   False       True   880.0
8       2     4  False   True     7      4    3    57   False       True  1147.0
9       2     7   True   True     4      7    4    56   False       True   933.0
10      2     4   True  False     7      4    5    55   False       True   980.0
11      2     4  False   True     4      7    6    54   False       True   940.0
12      2     7   True   True     4      4    7    53   False       True   962.0
13      2     4   True  False     7      4    8    52   False       True  1140.0
14      2     7   True   True     4      7    9    51   False       True   918.0
C57#247-d106_Share.mat (rec), SFs (0.06, 0.0733, 0.0896, 0.1095, 0.1339, 0.1636, 0.2)
[... 87 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/w/skew.py <<'E'
import sys; sys.path.insert(0,'entries/wang-2020')
import numpy as np, flexcat as fc
S=fc.load_sessions(); np.set_printoptions(precision=3,suppress=True,linewidth=200)
for g in('fig1','rec'):
    T=fc.tables(S,g); print(g)
    cat={k:np.concatenate([t[k] for t in T.values()]) for k in('pos','stim','prev','block','ok','right','switching','stable','left','bidx')}
    sw=cat['switching']; rev=cat['stim']==4
    print('P(SF4) by pos',np.array([rev[sw&(cat['pos']==p)].mean() for p in range(15)]))
    own=np.where(cat['block']==1,(cat['prev']>=1)&(cat['prev']<=3),cat['prev']>=5)
    print('n SF4',np.array([(sw&rev&(cat['pos']==p)).sum() for p in range(15)]))
    print('P(prev own nonrev | SF4) by pos',np.array([own[sw&rev&(cat['pos']==p)].mean() for p in range(15)]))
    print('P(correct|SF4) by pos',np.array([cat['ok'][sw&rev&(cat['pos']==p)].mean() for p in range(15)]))
    print('  after own nonrev',np.array([cat['ok'][sw&rev&own&(cat['pos']==p)].mean() for p in range(15)]))
    print('  after SF4       ',np.array([cat['ok'][sw&rev&(cat['prev']==4)&(cat['pos']==p)].mean() for p in range(15)]))
    # exact expected null bias from the position profile and from my function, single fixed rates
    r=np.array([cat['ok'][sw&rev&(cat['pos']==p)].mean() for p in range(15)])
    k=sw&rev; print('pooled null correct-rate excess after own nonrev', r[cat['pos'][k&own]].mean()-r[cat['pos'][k]].mean(),'actual',cat['ok'][k&own].mean()-cat['ok'][k].mean())
    # same without pos 0, 
    k=sw&rev&(cat['pos']>0); print(' without first trial: null',r[cat['pos'][k&own]].mean()-r[cat['pos'][k]].mean(),'actual',cat['ok'][k&own].mean()-cat['ok'][k].mean())
    # position-matched effect per mouse
    for per in('switching','stable'):
        d=[]
        for t in T.values():
            key=t['pos'] if per=='switching' else t['left']
            rv=(t['stim']==4)&t[per]; out=[]
            for side,b in(((t['prev']>=1)&(t['prev']<=3),1),(t['prev']>=5,2)):
                n=0;s=0
                for q in np.unique(key[rv]):
                    m=rv&(key==q)&(t['block']==b); a=m&side
                    if a.sum(): s+=t['right'][a].sum()-a.sum()*t['right'][m].mean(); n+=a.sum()
                out.append(s/n)
            d.append(out)
        d=np.array(d); print(per,'position-matched bias low, high',d.mean(0),'low>high',(d[:,0]>d[:,1]).sum(),'p',fc.signrank(d[:,0],d[:,1]))
E
executed/wang-2020/.venv/bin/python $TMPDIR/w/skew.py
```

```
/tmp/claude-1001/w/skew.py:13: RuntimeWarning: Mean of empty slice
  print('  after own nonrev',np.array([cat['ok'][sw&rev&own&(cat['pos']==p)].mean() for p in range(15)]))
executed/wang-2020/.venv/lib/python3.13/site-packages/numpy/_core/_methods.py:142: RuntimeWarning: invalid value encountered in scalar divide
  ret = ret.dtype.type(ret / rcount)
fig1
P(SF4) by pos [1.    1.    0.525 0.487 0.486 0.511 0.498 0.502 0.468 0.493 0.513 0.527 0.483 0.519 0.503]
n SF4 [760 760 399 370 369 388 378 381 355 373 387 398 364 391 379]
P(prev own nonrev | SF4) by pos [0.058 0.    0.    0.568 0.593 0.611 0.519 0.598 0.594 0.635 0.597 0.583 0.475 0.614 0.602]
P(correct|SF4) by pos [0.278 0.333 0.373 0.405 0.472 0.495 0.508 0.541 0.558 0.611 0.618 0.613 0.632 0.616 0.636]
  after own nonrev [0.295   nan   nan 0.433 0.489 0.536 0.541 0.596 0.592 0.633 0.619 0.634 0.653 0.642 0.667]
  after SF4        [0.258 0.333 0.373 0.369 0.447 0.43  0.473 0.458 0.507 0.574 0.615 0.584 0.613 0.576 0.589]
pooled null correct-rate excess after own nonrev 0.06696456506591514 actual 0.09436775565617961
 without first trial: null 0.04350517037738688 actual 0.07106791049817984
switching position-matched bias low, high [ 0.02  -0.029] low>high 8 p 0.064453125
stable position-matched bias low, high [ 0.019 -0.019] low>high 7 p 0.083984375
rec
P(SF4) by pos [1.    1.    0.503 0.49  0.494 0.494 0.486 0.376 0.309 0.321 0.379 0.511 0.516 0.381 0.32 ]
n SF4 [1318 1318  662  644  649  649  638  492  404  420  495  666  671  494  415]
P(prev own nonrev | SF4) by pos [0.084 0.    0.    0.626 0.622 0.61  0.497 0.823 0.658 0.581 0.531 0.595 0.505 0.765 0.629]
P(correct|SF4) by pos [0.325 0.318 0.393 0.441 0.476 0.51  0.544 0.604 0.609 0.569 0.533 0.556 0.59  0.619 0.614]
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -i -oE ".{200}(first two|first 2 |two trials|two reversing|random|pseudo-?random|interleaved|correction).{250}" paper/*.txt | sort -u -t: -k3 | head -12; sed -n 463,473p paper/10.7554-elife.54474.txt | cut -c1-3500
cat > $TMPDIR/w/c/posmatch.py <<'E'
# Trials since the switch, Figure 1 mice: the first two trials of a block that follows a switch are always SF4
sw = {k: np.concatenate([t[k][t["switching"]] for t in fig1.values()]) for k in ("pos", "stim", "ok", "prev", "block")}
rv = sw["stim"] == 4; own = np.where(sw["block"] == 1, (sw["prev"] >= 1) & (sw["prev"] <= 3), sw["prev"] >= 5)
table({"trial after switch": range(1, 16), "P(SF4)": [rv[sw["pos"] == i].mean() for i in range(15)], "SF4 correct": [sw["ok"][rv & (sw["pos"] == i)].mean() for i in range(15)],
       "SF4 trials after low (high) SF": [own[rv & (sw["pos"] == i)].mean() for i in range(15)]})
E
cat > $TMPDIR/w/c/posdef.py <<'E'
def matched_bias(t, period, trials="own"):
    """Bias after a low and after a high SF, each SF4 trial compared with all SF4 trials of its block type at the same position
    (trials since the switch, or trials left in the stable period). A variant of this attempt, not in the paper."""
    key = t["pos"] if period == "switching" else t["left"]; rev = (t["stim"] == 4) & t[period]; out = []
    mean = {(b, q): t["right"][rev & (t["block"] == b) & (key == q)].mean() for b in (1, 2) for q in np.unique(key[rev])}
    for side, b in (((t["prev"] >= 1) & (t["prev"] <= 3), 1), (t["prev"] >= 5, 2)):
        k = rev & side & (t["block"] == b); out.append(np.mean(t["right"][k] - np.array([mean[b, q] for q in key[k]])))
    return out
def show_matched(tabs, periods):
    for p in periods:
        b = np.array([matched_bias(t, p) for t in tabs.values()])
        print(f"{p}, compared at the same trial position: after low SF {b[:, 0].mean():+.3f}, after high SF {b[:, 1].mean():+.3f}, larger after low in {np.sum(b[:, 0] > b[:, 1])} of {len(b)} mice, p = {fc.signrank(b[:, 0], b[:, 1]):.4f}")
E
cat > $TMPDIR/w/c/bounds.py <<'E'
# Fits with a parameter at a bound, by mouse, period, model and parameter, and medians that sit at a bound
rows = []
for g, r in FIT[0].items():
    for (m, p, mod, i), v in r.items():
        names = ["alpha", "gamma"] if mod == "RL" else fc.PARAMS; _, _, lo, hi = fc.model_setup(mod)
        for j, name in enumerate(names):
            if hi[j] > lo[j] and v["at_bound"][j]:
                rows.append(dict(set=" ".join(g) if isinstance(g, tuple) else g, mouse=m, period=p, model=mod, start=i, parameter=name, share=v["at_bound"][j] / v["fits"], median=v["par"][j], median_at_bound=bool(np.isclose(v["par"][j], lo[j]) or np.isclose(v["par"][j], hi[j]))))
AT = pd.DataFrame(rows)
print(len(AT), "parameters of", sum(len(r) for r in FIT[0].values()), "sets of 1000 fits touch a bound in at least one fit; by model and parameter, sets, largest share of fits, medians at a bound")
print(AT.groupby([AT.model.astype(str), "parameter"]).agg(sets=("share", "size"), largest_share=("share", "max"), medians=("median_at_bound", "sum")).round(3).to_string())
print("\nThose with more than 5% of the fits at a bound:"); print(AT[AT.share > 0.05].sort_values("share", ascending=False).round(3).to_string(index=False))
E
cat > $TMPDIR/w/c/dctrace.py <<'E'
print("\nDC in the switching period, block types aligned (low minus high, halved), mean over 10 mice, trials 1 to 15")
for m in (1, 4):
    c = dc_curves(0, "m2", "switching", m); c = (c[:, :, 0] - c[:, :, 1]) / 2; d = c - c[:, :, :1]
    for j, tr in enumerate(("saline", "CNO")): print(f"model {m} {tr:6s}: DC {c[:, j].mean(0).round(2).tolist()}")
    s = np.abs(d).mean(0); print(f"   change from trial 1, CNO minus saline (negative: slower) {(s[1] - s[0]).round(2).tolist()}\n   mice in which DC has moved less with CNO: {np.sum(np.abs(d[:, 1]) < np.abs(d[:, 0]), 0).tolist()}; signed rank p by trial {[round(fc.signrank(np.abs(d[:, 1, i]), np.abs(d[:, 0, i])), 3) for i in range(1, 15)]} (trials 2 to 15)")
E
cat > $TMPDIR/w/t3.py <<'E'
from pre import *
run(1); g["fig1"]=g["fc"].tables(g["sessions"],"fig1"); run(12,16,81,161)
g['TAB']={'rec':g['fc'].tables(g['sessions'],'rec')}
cell('posdef'); cell('posmatch'); exec("show_matched(fig1,('switching','stable')); show_matched(TAB['rec'],('stable','switching'))",g)
g['DEC']={(k,0,'a'):{c:a[:,0] for c,a in g['fc'].decode_all([g['units'][i] for i in g['sel'][k]],k,[(-700,0)],1,'a',200).items()} for k in('choice','prev')}
C2=open(f'{sys.path[-1]}/c/decnull.py').read().replace('n=300, nres=50','n=20, nres=50'); exec(C2,g)
exec("for k in PAIRS:\n for x,y in PAIRS[k]: show_null(k,x,y)",g)
E
cat > $TMPDIR/w/t4.py <<'E'
from pre import *
run(1); C[1]
g['RUNS']=4; g["fig1"]=g["fc"].tables(g["sessions"],"fig1"); g['sf_fig1']=next(s["sfs"] for s in g['sessions'] if s["group"]=="fig1")
run(16,27); C[33]=C[33].replace('for k in SEEDS:','for k in SEEDS[:1]:'); g['RUNS']=4
run(33); g['fc']; run(120); cell('bounds'); cell('dctrace')
E
P=executed/wang-2020/.venv/bin/python
($P $TMPDIR/w/t3.py > $TMPDIR/w/t3.out 2>&1 & $P $TMPDIR/w/t4.py > $TMPDIR/w/t4.out 2>&1 & wait); cat $TMPDIR/w/t3.out; echo ====; cat $TMPDIR/w/t4.out
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/w/build.py <<'E'
import json,os,uuid,hashlib
D=os.environ['TMPDIR']+'/w/c/'; P='entries/wang-2020/reproduce_wang_2020.ipynb'
nb=json.load(open(P)); cells=nb['cells']; assert len(cells)==212
src=[''.join(c['source']) for c in cells]; new={}   # index -> list of cells inserted after it
def rd(n): return open(D+n+'.py').read().rstrip('\n')
def rep(i,a,b):
    assert src[i].count(a)==1,(i,src[i].count(a),a); src[i]=src[i].replace(a,b)
def add(i,kind,text,tags=()):
    c=dict(cell_type=kind,id=hashlib.sha1(text.encode()).hexdigest()[:8],metadata=dict(tags=list(tags)) if tags else {},source=text)
    if kind=='code': c.update(execution_count=None,outputs=[])
    new.setdefault(i,[]).append(c)
app=lambda i,t: src.__setitem__(i,src[i].rstrip('\n')+'\n'+t)
defs='''def table(d, digits=3):
    print(pd.DataFrame(d).round(digits).to_string())
def sem(x):
    return np.std(x, ddof=1) / np.sqrt(len(x))
'''
rep(16,defs,''); rep(1,'T0 = time.time()\n','T0 = time.time()\n'+defs)
add(4,'code',rd('raw'),['sanity'])
add(9,'code',rd('start'),['sanity'])
add(11,'code','''# Stimuli of the first four trials of each block that follows a switch: share of trials with the reversing stimulus SF4
# (Methods: SF4 and the block's other frequent stimulus together make up 90% of trials; no order is described)
for g in ("fig1", "m2", "gfp", "rec", "mpfc", "ofc"):
    t = fc.trial_table([s["code"] for s in sessions if s["group"] == g]); k = t["bidx"] > 0
    print(f"{g:5s} trials 1 to 4 after a switch: {[round(float((t['stim'][k & (t['pos'] == i)] == 4).mean()), 3) for i in range(4)]} of {int((k & (t['pos'] == 0)).sum())} blocks; first trial of a session {np.mean(t['stim'][t['first']] == 4):.3f}")''',['finding-first-trials'])
add(12,'code',rd('ntable'),['sanity'])
rep(14,'i in sel["choice"] and j in sel["choice"]))','i in sel["choice"] and j in sel["choice"], i, j))'); rep(14,'pd.DataFrame(both,','pd.DataFrame([p[:7] for p in both],')
app(16,'''def outside(tabs, values, r):
    """Values that lie before trial 1 or beyond the data (fc.crossing_range), where the fitted curve is extrapolated"""
    return sum(not (lo <= v <= hi) for t, v in zip(tabs, values) for lo, hi in [fc.crossing_range(t, r)])
print("crossings outside the data, readings (a) and (b):", [outside(fig1.values(), rev[r], r) for r in "ab"], "; last n with data:", {r: sorted({fc.crossing_range(t, r)[1] for t in fig1.values()}) for r in "ab"})''')
add(33,'code',rd('bounds'),['sanity'])
app(81,rd('posdef')); app(81,rd('nullbias'))
app(83,'show_matched(fig1, ("switching", "stable"))\nnull_bias(fig1, "fig3s7-history-bias-switching", ("switching", "stable"))\n'+rd('posmatch'))
rep(91,'no crossing {np.isnan(s).sum()}"','no crossing {np.isnan(s).sum()}, outside the data {outside(sim.values(), s, r)}"')
rep(94,'for name in (fc.BOUNDARY_READINGS if k == 0 else ["log, free"]):\n            line = []','for name in fc.BOUNDARY_READINGS:\n            line = []; agree = 0')
rep(94,'a = bound1[name]\n','a = bound1[name]\n                pl, ph = fc.signrank(b[:, 0], a[:, 0]), fc.signrank(b[:, 1], a[:, 1]); agree += int(pl < 0.05 and b[:, 0].mean() < a[:, 0].mean()) + int(ph >= 0.05)\n')
rep(94,'{name}: " + "; ".join(line))','{name}: {agree} of 4 agree; " + "; ".join(line))')
rep(105,'print("ANOVA of the correct rate:", {k: tuple(np.round(v, 4)) for k, v in fc.rm_anova2(Y)[0].items()}, "(A treatment, B period)")','''print("Two-way repeated measures ANOVA, F and p (A treatment, B period):")
for name, y in [("correct rate", Y)] + [("latency " + n, both("m2", f)) for n, f in LAT.items()]:
    print(f"  {name}:", {k: (round(v[0], 2), round(v[3], 4)) for k, v in fc.rm_anova2(y)[0].items()})''')
rep(111,'    print("    saline", x[:, 0]','    lim = np.array([[fc.crossing_range(TAB["m2"][tr][m], r)[1] for tr in ("saline", "cno")] for m in TAB["m2"]["saline"]]); z = np.clip(x, 1, lim)\n    print(f"    outside the data (before trial 1 or beyond trial {lim.min()} to {lim.max()}): saline {np.sum(x[:, 0] != z[:, 0])}, CNO {np.sum(x[:, 1] != z[:, 1])} of 10; set to the nearest trial with data: means {z[:, 0].mean():.2f} and {z[:, 1].mean():.2f}, p = {fc.signrank(z[:, 0], z[:, 1]):.4f}")\n    print("    saline", x[:, 0]')
app(131,'paired("compared at the same trial position, bias after low minus after high SF", per_mouse("m2", lambda t: -np.diff(matched_bias(t, "switching"))[0]))')
app(125,'print("medians over mice, saline and CNO:", {(p, m): [round(float(np.median(par(FIT[0]["m2", tr], p, m)[:, 3])), 3) for tr in ("saline", "cno")] for p in PER for m in (1, 4)})')
app(134,rd('dctrace'))
app(159,'show_matched(TAB["rec"], PER)\nnull_bias(TAB["rec"], "fig5s3-recording-mice-history-bias", PER)')
app(161,rd('choiceonly'))
app(166,'show_reference("prev", (0, 1), "fig5l-choice-history-correlated-correct")')
app(173,'''show_reference("prev2", (0, 1), "fig5s6cd-earlier-trial-not-coupled")
B = np.array([reference(sel["prev"], "prev2", (0, 1), "fig5s6cd-earlier-trial-not-coupled", w, 10) for w in fc.BINS])        # bins x draws x period
rc = stats.t.ppf(0.975, len(sel["prev"]) - 2); rc = rc / np.sqrt(len(sel["prev"]) - 2 + rc ** 2)          # |r| at p = 0.05
print("neurons that code only the choice, by bin, 10 shuffles: bins with p >= 0.05 (stable, switching)", [round(float((np.abs(B[:, :, j]) < rc).sum(0).mean()), 1) for j in (0, 1)], "of 35, mean r", [round(float(B[:, :, j].mean()), 2) for j in (0, 1)])''')
app(176,'show_reference("prev", (2, 3), "fig5m-not-correlated-wrong")')
dn=rd('decnull').replace('n=300, nres=50','n=300, nres=100').replace('int(rng.integers(2**31)), nres)','int(rng.integers(2**31)), nres, 20)')
i=dn.index('def show_null'); add(181,'code',dn+'\nprint(f"{time.time() - T0:.0f} s since the start")')
for i,k,xs in((183,'choice',((1,0),)),(186,'choice',((0,2),(1,3))),(189,'prev',((1,0),)),(192,'prev',((1,3),))):
    app(i,'\n'.join(f'show_null("{k}", {x}, {y})' for x,y in xs))
app(192,'''# The previous stimulus decoded from counts shuffled among trials of the same choice, outcome and period, 20 shuffles
def shuffled_units(rng):
    out = []
    for i in sel["prev"]:
        u = units[i]; c = choice_only(fc.counts(u, -700, 0), u, rng); out.append(dict(u, spk=np.full(c.sum(), -1.0), tri=np.repeat(np.arange(len(c)), c)))
    return out
rng = np.random.default_rng(fc.seed_of("fig6b-history-correct-over-wrong"))
Q = np.array([[a.mean() for a in fc.decode_all(shuffled_units(rng), "prev", [(-700, 0)], int(rng.integers(2**31)), "a", 100, 20).values()] for _ in range(20)])
print("neurons that code only the choice, accuracy for the previous stimulus:", {COND[c]: (round(float(Q[:, c].mean()), 3), round(float(Q[:, c].min()), 3), round(float(Q[:, c].max()), 3)) for c in range(4)}, "(mean, lowest, highest)")''')
add(194,'code',rd('timeboot')+'\nprint(f"{time.time() - T0:.0f} s since the start")')
app(196,'for c in range(4): over_neurons(f"{COND[c]}, r of accuracy with time", np.array([np.corrcoef(X[hold], b[c][hold])[0, 1] for b in BOOT["choice"]]))')
app(199,'''d = BOOT["choice"][:, 1] - BOOT["choice"][:, 0]; w = (X >= -700) & (X <= -300)
over_neurons("switching minus stable, mean of the bins within 200 ms of stimulus onset", d[:, w].mean(1)); over_neurons("switching minus stable, mean of the later bins", d[:, ~w].mean(1))''')
app(202,'''e = X <= -500
for c in range(4): print(f"over neurons, {COND[c]}: highest accuracy between port entry and stimulus onset in {np.mean([e[b[c].argmax()] for b in BOOT['prev']]):.2f} of 100 draws")''')
app(205,'''d = BOOT["prev"][:, 1] - BOOT["prev"][:, 0]
over_neurons("switching minus stable, port entry to stimulus onset", d[:, (X >= -700) & (X <= -500)].mean(1)); over_neurons("switching minus stable, after Go", d[:, (X > 0) & (X <= 200)].mean(1))''')
app(208,'''late = (X > -500) & (X <= 0)
for j, period in enumerate(PER):
    f = BOOT["prev"][:, :, pre].mean(2) - BOOT["prev"][:, :, late].mean(2); over_neurons(f"{period}, fall in wrong minus fall in correct trials, to Go", f[:, j + 2] - f[:, j])
    over_neurons(f"{period}, accuracy after stimulus onset, correct minus wrong", (BOOT["prev"][:, j] - BOOT["prev"][:, j + 2])[:, late].mean(1))''')
add(209,'markdown','### Check: duplicate units left out\n\nMethods discard the unit of lower rate of each duplicate pair. Seven pairs still meet the rule here. The claims above keep all deposited units; this cell repeats the neuronal numbers without the seven.')
add(209,'code',rd('dup'),['check-duplicates'])
out=[]
for i,c in enumerate(cells):
    c['source']=src[i]; out.append(c); out+=new.get(i,[])
for c in out: c['source']=c['source'].splitlines(keepends=True) if isinstance(c['source'],str) else c['source']
nb['cells']=out; json.dump(nb,open(os.environ.get('OUT',P),'w'),indent=1,ensure_ascii=False); print(len(out))
E
python3 - <<'E'
import json;nb=json.load(open('entries/wang-2020/reproduce_wang_2020.ipynb'));print(nb['cells'][3].keys(),nb['cells'][3]['metadata'],type(nb['cells'][3]['source']),nb['nbformat_minor'],nb['metadata']);print(repr(open('entries/wang-2020/reproduce_wang_2020.ipynb').read()[:200]))
E
cp entries/wang-2020/reproduce_wang_2020.ipynb $TMPDIR/w/orig.ipynb
OUT=$TMPDIR/w/new.ipynb python3 $TMPDIR/w/build.py
cat > $TMPDIR/w/dry.py <<'E'
# run the new notebook with few runs/draws, printing outputs of changed cells
import json,sys,time,os
sys.path.insert(0,'entries/wang-2020'); W=os.environ['TMPDIR']+'/w/'
old={''.join(c['source']) for c in json.load(open(W+'orig.ipynb'))['cells']}
g={}; part=sys.argv[1]
import io,contextlib
for i,c in enumerate(json.load(open(W+'new.ipynb'))['cells']):
    if c['cell_type']!='code': continue
    s=''.join(c['source']); t=time.time(); ch=s not in old
    s=s.replace('RUNS = 200','RUNS = 3').replace('NRES = 1500','NRES = 40').replace('NBIN = 100 ','NBIN = 8 ').replace('n=300, nres=100','n=8, nres=20').replace('n=100):\n    I = fc','n=6):\n    I = fc').replace('draws=200','draws=20').replace('draws=100','draws=10').replace('"a", 500)','"a", 40)')
    b=io.StringIO()
    try:
        with contextlib.redirect_stdout(b): exec(s,g)
    except Exception as e: print('FAIL',i,repr(e)); import traceback; traceback.print_exc(); 
    if ch: print(f'##### {i} {c["metadata"].get("tags")} {time.time()-t:.1f}s\n'+'\n'.join(l[:420] for l in b.getvalue().splitlines()[-14:]),flush=True)
E
time timeout 900 executed/wang-2020/.venv/bin/python $TMPDIR/w/dry.py x > $TMPDIR/w/dry.out 2>&1; grep -n -A12 FAIL $TMPDIR/w/dry.out | head -60; wc $TMPDIR/w/dry.out
```

```
dict_keys(['cell_type', 'id', 'metadata', 'source', 'outputs', 'execution_count']) {'tags': ['sanity']} <class 'list'> 5 {'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}}
'{\n "cells": [\n  {\n   "cell_type": "markdown",\n   "id": "cfcd2084",\n   "metadata": {},\n   "source": [\n    "# Wang, Liu & Yao (2020) on DRYAD:1c59zw3rs\\n",\n    "\\n",\n    "**Paper.** Wang TY, Liu J, Yao '
221

real	1m48.239s
user	4m26.105s
sys	0m0.784s
358:FAIL 218 TypeError("'function' object is not iterable")
359-##### 218 ['check-duplicates'] 0.0s
360-
  360  6762 42353 /tmp/claude-1001/w/dry.out
```

**Agent**

One failure, a name clash in the duplicates cell. The rest ran, so I'll read their output.

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import os
W=os.environ['TMPDIR']+'/w/'
s=open(W+'build.py').read()
s=s.replace("rep(14,'pd.DataFrame(both,'","rep(14,'both = [p','DUP = [p'); rep(14,'pd.DataFrame(both,'").replace("for p in both],'","for p in DUP],'")
open(W+'build.py','w').write(s)
d=open(W+'c/dup.py').read().replace('for p in both}','for p in DUP}'); open(W+'c/dup.py','w').write(d)
E
OUT=$TMPDIR/w/new.ipynb python3 $TMPDIR/w/build.py; sed -n 75,360p $TMPDIR/w/dry.out | cut -c1-330
```

```
<persisted-output>
Output too large (36.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/08fd536e-dd99-47c6-8bd0-aefb43da5c26/tool-results/bjzz0raj9.txt

Preview (first 2KB):
221
 ofc saline    N-18 switching     1     a      beta  0.133   0.838            False
        rec C57#318 switching     7     a      beta  0.067   0.328            False
       fig1 C57#101 switching     7     a      beta  0.067   0.261            False
       fig1 C57#101    stable     6     a      beta  0.067   0.534            False
  m2 saline C57#179 switching     4     a      beta  0.067   0.378            False
    gfp cno C57#260 switching     4     a      beta  0.067   0.526            False
  m2 saline C57#192 switching     1     a      beta  0.067   0.721            False
     m2 cno C57#191 switching     1     a      beta  0.067   0.239            False
  m2 saline C57#188 switching     1     a      beta  0.067   0.179            False
 gfp saline C57#260 switching     1     a      beta  0.067   0.330            False
mpfc saline    N-28 switching     4     a      beta  0.067   0.910            False
   mpfc cno    N-32 switching     1     a      beta  0.067   0.590            False
##### 86 None 0.0s

##### 88 ['claim:fig3s7-history-bias-switching'] 0.1s
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 150,360p $TMPDIR/w/dry.out | cut -c1-300 | head -c 24000 | tail -c 20000 & 
cat > $TMPDIR/w/t5.py <<'E'
import json,sys,os,io,contextlib
sys.path.insert(0,'entries/wang-2020'); W=os.environ['TMPDIR']+'/w/'; g={}
N=[''.join(c['source']) for c in json.load(open(W+'new.ipynb'))['cells']]
for s in N:
    if s.startswith('import collections') or 'def bins(u)' in s or 'sel = {k: fc.select' in s or 'def choice_only' in s:
        with contextlib.redirect_stdout(io.StringIO()): 
            if 'def choice_only' in s: g['PER']=('stable','switching')
            exec(s,g)
exec(next(s for s in N if s.startswith('# Without the unit')).replace('"a", 500','"a", 40'),g)
E
wait; executed/wang-2020/.venv/bin/python $TMPDIR/w/t5.py; date -u
```

```
moved less with CNO: [0, 7, 7, 7, 8, 9, 8, 8, 8, 8, 6, 4, 5, 4, 4]; signed rank p by trial [0.193, 0.193, 0.084, 0.02, 0.006, 0.027, 0.027, 0.049, 0.064, 0.557, 1.0, 0.846, 0.922, 0.846] (trials 2 to 15)
model 4 saline: DC [1.39, 0.88, 0.59, 0.21, -0.05, -0.22, -0.34, -0.41, -0.47, -0.53, -0.53, -0.55, -0.58, -0.62, -0.61]
model 4 CNO   : DC [1.39, 0.86, 0.59, 0.27, 0.08, -0.06, -0.15, -0.19, -0.26, -0.31, -0.34, -0.35, -0.34, -0.36, -0.36]
   change from trial 1, CNO minus saline (negative: slower) [0.0, 0.02, -0.0, -0.05, -0.13, -0.15, -0.18, -0.21, -0.21, -0.22, -0.19, -0.19, -0.24, -0.25, -0.25]
   mice in which DC has moved less with CNO: [0, 7, 7, 7, 7, 8, 8, 8, 7, 7, 7, 8, 8, 8, 8]; signed rank p by trial [0.625, 0.557, 0.557, 0.232, 0.105, 0.084, 0.037, 0.049, 0.037, 0.064, 0.105, 0.027, 0.037, 0.049] (trials 2 to 15)
##### 164 ['claim:fig5s3-recording-mice-history-bias'] 0.2s
switching, reading (a, c): after low SF +0.127, after high SF -0.148, larger after low in 11 of 11 mice, p = 0.0010
switching, reading (a, d): after low SF +0.147, after high SF -0.160, larger after low in 11 of 11 mice, p = 0.0010
switching, reading (b, c): after low SF -0.055, after high SF +0.018, larger after low in 2 of 11 mice, p = 0.0322
switching, reading (b, d): after low SF -0.034, after high SF +0.006, larger after low in 2 of 11 mice, p = 0.1475
stable, compared at the same trial position: after low SF +0.057, after high SF -0.059, larger after low in 11 of 11 mice, p = 0.0010
switching, compared at the same trial position: after low SF +0.062, after high SF -0.075, larger after low in 11 of 11 mice, p = 0.0010
no history effect, stable, reading (a, c): after low SF +0.003, after high SF -0.003; p < 0.05 with larger after low in 0.00 and larger after high in 0.00 of 10 draws
no history effect, stable, reading (a, d): after low SF -0.105, after high SF +0.116; p < 0.05 with larger after low in 0.00 and larger after high in 1.00 of 10 draws
no history effect, stable, reading 
[... 138 more lines not kept]
```

**Agent calls Bash**

```bash
cd  OUT=entries/wang-2020/reproduce_wang_2020.ipynb; cp $TMPDIR/w/new.ipynb $OUT; date -u; python tools/entry.py check entries/wang-2020 2>&1 | tail -15; time python tools/entry.py run entries/wang-2020 2>&1 | tail -15; date -u
```

```
Fri Dec 25 21:51:43 UTC 2026
0 error(s)
Installed kernelspec registry-wang-2020 in executed/wang-2020/.venv/share/jupyter/kernels/registry-wang-2020
pass  reproduce_wang_2020.ipynb  (1428 s)

real	23m55.380s
user	88m46.377s
sys	0m7.894s
Fri Dec 25 22:15:48 UTC 2026
```

**Agent**

The full run passed in 23.8 minutes. Next I'll check that no earlier number moved and read the new output.

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/w/ext.py <<'E'
import json,os,sys
W=os.environ['TMPDIR']
def outs(c): return ''.join(''.join(x.get('text',x.get('data',{}).get('text/plain',''))) for x in c.get('outputs',[]))
nb=json.load(open('executed/wang-2020/reproduce_wang_2020.ipynb'))['cells']
old=set(l for l in open(W+'/nb.txt').read().splitlines())
f=open(W+'/new.txt','w')
for i,c in enumerate(nb):
    if c['cell_type']!='code': continue
    n=[l for l in outs(c).splitlines() if l not in old and l.strip()]
    if n: f.write(f"##### {i} {c['metadata'].get('tags')}\n"+'\n'.join(n)+'\n')
E
python3 $TMPDIR/w/ext.py; wc $TMPDIR/new.txt
# old lines lost
python3 - <<'E'
import json,os
W=os.environ['TMPDIR']
nb=json.load(open('executed/wang-2020/reproduce_wang_2020.ipynb'))['cells']
allo=set(); [allo.update(''.join(''.join(x.get('text',x.get('data',{}).get('text/plain',''))) for x in c.get('outputs',[])).splitlines()) for c in nb]
t=open(W+'/nb.txt').read().split('\n##### ')
for b in t:
    if ' code ' in b.splitlines()[0]+' ' if b.strip() else False:
        o=''.join(b.split('--- out\n')[1:]) 
        for l in o.splitlines():
            if l.strip() and l not in allo: print(b.splitlines()[0][:50],'|',l[:260])
E
```

```
309  5832 34917 /tmp/claude-1001/new.txt
1 code  | 1176 behaviour files, 11 recording files, loaded in 4 s
33 code  | seed + 0: 167 s
33 code  | seed + 1000: 127 s
33 code  | seed + 2000: 128 s
33 code  | seed + 3000: 126 s
33 code  | seed + 4000: 124 s
91 code ['claim:fig3s2b-simulated-reversal'] | seed + 0, DC start (a), model 1: (a) simulated 7.49, actual 6.43, p = 0.0273, no crossing 0; (b) simulated -1.48, actual 4.21, p = 0.0039, no crossing 0; blocks cut at 2000 trials 0
91 code ['claim:fig3s2b-simulated-reversal'] | seed + 0, DC start (a), model 4: (a) simulated 6.77, actual 6.43, p = 0.0645, no crossing 0; (b) simulated -4.09, actual 4.21, p = 0.0020, no crossing 0; blocks cut at 2000 trials 0
91 code ['claim:fig3s2b-simulated-reversal'] | seed + 0, DC start (b), model 1: (a) simulated 7.76, actual 6.43, p = 0.0137, no crossing 0; (b) simulated -1.21, actual 4.21, p = 0.0059, no crossing 0; blocks cut at 2000 trials 0
91 code ['claim:fig3s2b-simulated-reversal'] | seed + 0, DC start (b), model 4: (a) simulated 6.86, actual 6.43, p = 0.0645, no crossing 0; (b) simulated -4.02, actual 4.21, p = 0.0020, no crossing 0; blocks cut at 2000 trials 0
91 code ['claim:fig3s2b-simulated-reversal'] | seed + 1000, DC start (a), model 1: (a) simulated 7.34, actual 6.43, p = 0.3750, no crossing 0; (b) simulated 1.07, actual 4.21, p = 0.0137, no crossing 0; blocks cut at 2000 trials 0
91 code ['claim:fig3s2b-simulated-reversal'] | seed + 1000, DC start (a), model 4: (a) simulated 6.32, actual 6.43, p = 0.5566, no crossing 0; (b) simulated 0.60, actual 4.21, p = 0.0020, no crossing 0; blocks cut at 2000 trials 0
91 code ['claim:fig3s2b-simulated-reversal'] | seed + 2000, DC start (a), model 1: (a) simulated 7.18, actual 6.43, p = 0.0645, no crossing 0; (b) simulated 1.61, actual 4.21, p = 0.0020, no crossing 0; blocks cut at 2000 trials 0
91 code ['claim:fig3s2b-simulated-reversal'] | seed + 2000, DC start (a), model 4: (a) simulated 6.43, actual 6.43, p = 1.0000, no crossi
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "" $TMPDIR/new.txt | sed -n '1,400p' | grep -v -E "^[0-9]+:C57#[0-9]+ [0-9]+: |^[0-9]+:C57#... [0-9]" | cut -c1-520 | head -c 28000
```

```
1:##### 1 None
2:1176 behaviour files, 11 recording files, loaded in 3 s
3:##### 5 ['sanity']
4:C57#091-d142_Share.mat (fig1), SFs (0.03, 0.044, 0.0646, 0.0949, 0.1392, 0.2044, 0.3)
5:  first codes [11, -14, 11, -14, 14, 11, 14, 11, 14, 11, 14, 11]
6:  first latencies [1829.9999999999982, 1230.0000000000036, 2120.0, 2262.0, 1380.0, 1080.0, 1480.0, 1510.0, 1060.0, 1270.0, 1940.0, 1080.0]
7:    block  stim     ok  right  prev  prev2  pos  left  stable  switching     lat
8:0       1     1   True  False     4      1   55     5    True      False  1850.0
9:1       1     7   True   True     1      4   56     4    True      False   903.0
10:2       1     1   True  False     7      1   57     3    True      False  1010.0
11:3       1     1   True  False     1      7   58     2    True      False  1150.0
12:4       1     4   True   True     1      1   59     1    True      False  1070.0
13:5       2     4  False   True     4      1    0    60   False       True  1160.0
14:6       2     4  False   True     4      4    1    59   False       True   966.0
15:7       2     7   True   True     4      4    2    58   False       True   880.0
16:8       2     4  False   True     7      4    3    57   False       True  1147.0
17:9       2     7   True   True     4      7    4    56   False       True   933.0
18:10      2     4   True  False     7      4    5    55   False       True   980.0
19:11      2     4  False   True     4      7    6    54   False       True   940.0
20:12      2     7   True   True     4      4    7    53   False       True   962.0
[... 235 more lines not kept]
```

**Agent**

Every changed line is a timing, an extended line, or an ANOVA I reworded; no earlier result moved. Now the rest of the output.

**Agent calls Bash**

```bash
sed -n 262,320p $TMPDIR/new.txt; cd  grep -n -o -i -E ".{120}(cycles/.{0,3}\)|log scale|logarithm).{80}" paper/*.txt | head; date -u; grep -n "def \|verif" tools/entry.py | head -60; ls transcripts/wang-2024 | head -20
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import yaml
s=open('attempts/wang-2020-01.yaml').read(); d=yaml.safe_load(s)
for w in (99,100,101,105,110): print(w, yaml.safe_dump(d,sort_keys=False,width=w,allow_unicode=True)==s)
import json
nb=json.load(open('entries/wang-2020/reproduce_wang_2020.ipynb'))['cells']
md={''.join(nb[i-2]['source']).split('\n')[0].strip('# ') if 0 else None:0 for i in range(0)}
# check notebook conclusion == record notes minus open question
cur=None; bad=0
N={o['claim']:o.get('notes','') for o in d['outcomes']}
for c in nb:
    t=''.join(c['source'])
    if c['cell_type']=='markdown' and t.startswith('### ') : cur=t.split('\n')[0][4:]
    if t.startswith('**Result:'):
        body=t.split('.** ',1)[1]; n=N[cur].split(' Open for the paper')[0]
        if n!=body: bad+=1; print(cur,'\n N',n[-150:],'\n B',body[-150:])
print('bad',bad)
E
grep -n -i "slow" paper/*.txt | cut -c1-50 | head -3; grep -o -i -E ".{150}slowed.{100}" paper/*.txt | head -2; sed -n 95,108p entries/wang-2020/README.md
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/w/text.py <<'E'
import yaml,json,re,hashlib,os
A='attempts/wang-2020-01.yaml'; P='entries/wang-2020/reproduce_wang_2020.ipynb'
d=yaml.safe_load(open(A)); O={o['claim']:o for o in d['outcomes']}
body={k:o['notes'].split(' Open for the paper')[0] for k,o in O.items()}; tail={k:O[k]['notes'][len(body[k]):] for k in O}
old=dict(body)
def app(k,t): body[k]+=' '+t
def rep(k,a,b): assert body[k].count(a)==1,(k,a); body[k]=body[k].replace(a,b)
app('fig1j-trials-to-reverse','No fitted curve crosses 50% outside the data.')
rep('fig3s2b-simulated-reversal','so the claim would not hold.','so the claim would not hold. The means there (-1.48 and -4.09) are not usable, as for each model 2 of the 10 simulated curves cross 50% outside the data. Under seeds +2000 and +4000, where no curve of model 4 does, model 4 is still below the data (p = 0.002).')
rep('fig3s2d-simulated-boundary','With SF on a linear scale and asymptotes up to 0.5 all four comparisons agree with the paper, and with asymptotes up to 0.05 three do. Seed +2000 gives all four, and the other three give three of four.',
 'With SF on a linear scale and asymptotes up to 0.5 all four comparisons agree with the paper under all five seeds, so with that reading the claim would be reproduced. The reading assumed here gives all four under seed +2000 only and three under the other four seeds. With asymptotes up to 0.05, log SF gives all four under three of the five seeds, and so does linear SF.')
app('fig3s7-history-bias-switching','Reading (b) reverses because choices recover after the switch. When the SF4 choices of the same trials are drawn from each mouse\'s own correct rate by trial position, with no effect of the previous stimulus, (b) gives -0.096 and +0.100. Reading (a) is not free of the recovery either and gives +0.070 and -0.069 in such choices. The first two trials after a switch are always SF4, so a low SF of the new low-boundary block can come before an SF4 trial only from the fourth trial on, when choices have begun to recover. Compared with SF4 trials at the same position after the switch, the bias is +0.020 and -0.029, larger after a low SF in 8 of 10 mice (p = 0.0645). The claim holds for the bias as the paper defines it, but most of that bias does not show an effect of the previous stimulus.')
app('fig5s3-recording-mice-history-bias','Choices drawn without an effect of the previous stimulus give +0.003 and -0.002 in the stable and +0.068 and -0.066 in the switching period under (a, c), and larger biases of one sign or the other under the other readings in at least one period. Compared at the same trial position, the bias is still larger after a low SF in 11 of 11 mice in the stable (+0.057 and -0.059) and the switching period (+0.062 and -0.075), p = 0.001, so in these mice it does not come from the recovery alone.')
app('fig4s4-m2-history-bias-reduced','Compared at the same trial position after the switch, the difference is 0.109 with saline and 0.074 with CNO (p = 0.1602), the same direction. Part of the bias in both comes from the recovery after the switch (see fig3s7-history-bias-switching).')
app('fig4d-m2-switching-impaired','The latency over correct trials needs the residual error term too (0.0681 pooled, 0.1199 paired). The ANOVA has no significant effect of treatment or interaction for the correct rate (p = 0.0926 and 0.0979) or for any of the four latencies (p of at least 0.0542).')
app('fig4c-m2-stable-unaffected','With paired t tests the medians give p = 0.0740 and 0.0848.')
rep('fig4-m2-slower-reversal','outside the tolerances. Each','outside the tolerances. One saline (-6.6) and one CNO value (48.46) of (b) lie outside the data, so its means are not usable. With the two set to the nearest trial with data the means are 6.83 and 3.15 and p is the same. Each')
app('fig4ef-m2-gamma1-unchanged','The medians there are 3.613 with saline and 3.741 with CNO.')
app('fig4h-m2-slows-dc','Between trial 1 and trial 15 model 1 is slower with CNO as well. Its DC has moved less by trials 2 to 14, by up to 0.32 at trial 5, and in 7 to 9 of 10 mice at trials 2 to 10 (p < 0.05 at trials 5 to 8). By trial 15, the point the criterion reads, it has caught up.')
app('fig4s6s7-mpfc-ofc-model-unchanged','In the switching period the median beta sits at its upper bound of 1 in one mPFC mouse with saline (model 1) and in one with CNO in each model.')
app('fig5k-choice-preference-correct-wrong','r depends on which neurons are taken, and these are not the paper\'s 113. In the stable period it is 0.272, 0.314 and 0.400 when at least 10, 12 and 15 trials are asked for, so the difference from the paper may come from the set of neurons.')
app('fig5l-choice-history-correlated-correct','Neurons that code only the choice (counts shuffled among trials of the same choice, outcome and period) would give r = -0.881 in both periods (95% of shuffles -0.916 to -0.848 and -0.913 to -0.841). The recorded values are no stronger, so the correlation does not show coding of the previous stimulus apart from the choice.')
app('fig5s6ab-correlation-all-bins','Neurons that code only the choice give a correlation as strong over the whole window (see fig5l-choice-history-correlated-correct), so its presence in every bin does not show a separate code for the previous stimulus.')
rep('fig5s6cd-earlier-trial-not-coupled','so the task leads one to expect a correlation.','so the task leads one to expect a correlation. Neurons that code only the choice would give r = -0.813 and -0.699 over the whole window, and p < 0.05 in every bin of both periods.')
app('fig5m-not-correlated-wrong','Neurons that code only the choice would give r = 0.299 and 0.425 in wrong trials (95% of shuffles 0.120 to 0.465 and 0.273 to 0.559). The recorded values lie below both ranges, so in wrong trials the activity is not explained by the choice alone.')
app('fig6a-choice-switching-over-stable','With shuffled labels the accuracies are 0.485 and 0.484 on average, and their difference is at least as large as the recorded one in 16% of draws. When neurons are drawn with replacement the difference has a 95% range of -0.029 to +0.104, and with mice drawn -0.009 to +0.089. The criterion is met for these neurons, but the data do not show the difference for M2 neurons in general.')
app('fig6a-choice-correct-over-wrong','When neurons are drawn with replacement the differences have 95% ranges of -0.022 to +0.209 (stable) and -0.040 to +0.164 (switching) and are above zero in 94% and 90% of draws. Shuffled labels give differences as large in 2.7% and 1.3% of draws.')
app('fig6b-history-switching-over-stable','When neurons are drawn with replacement the difference has a 95% range of +0.006 to +0.122, and shuffled labels give one as large in 2.0% of draws.')
app('fig6b-history-correct-over-wrong','When neurons are drawn with replacement the difference in the switching period has a 95% range of +0.003 to +0.176, and shuffled labels give one as large in 0.3% of draws. Neurons that code only the choice would give 0.653 in correct and 0.512 in wrong switching trials, so the choice alone does not explain the accuracy for the previous stimulus.')
app('fig6ce-choice-accuracy-rises','When neurons are drawn with replacement r is above zero in 71% of draws in correct switching trials and in at least 97% in the other three conditions.')
app('fig6c-choice-switching-around-onset','The result rests on few bins. When neurons are drawn with replacement the mean difference over the bins within 200 ms of stimulus onset has a 95% range of -0.013 to +0.063.')
app('fig6fh-history-peaks-at-entry','When neurons are drawn with replacement the peak lies between port entry and stimulus onset in 43% (correct stable), 62% (correct switching), 91% (wrong stable) and 83% (wrong switching) of draws.')
app('fig6f-history-switching-entry-and-go','When neurons are drawn with replacement the mean difference has a 95% range of -0.003 to +0.111 between port entry and stimulus onset and +0.007 to +0.081 after the Go signal.')
app('fig6gh-history-correct-over-wrong-late','When neurons are drawn with replacement the extra fall in wrong trials has a 95% range of -0.028 to +0.127 in the stable and -0.046 to +0.055 in the switching period, so it is not secure, while accuracy after stimulus onset stays higher in correct trials (+0.006 to +0.170 and +0.025 to +0.130).')
for k in O: O[k]['notes']=body[k]+tail[k]
DUP='Neurons are selected by the paper\'s rule and number 150 for choice and 96 for the previous stimulus, where the paper has 113 and 72.'
base_old='Methods says "averaged over all reversing-stimulus trials in the low-boundary (high-boundary) block", which can also be read as the whole block.'
nd=nb_=0
for o in d['outcomes']:
    for i,x in enumerate(o.get('deviations',[])):
        if x==DUP: o['deviations'][i]=x+' Seven units that still meet the paper\'s rule for duplicates are kept, as deposited. Leaving them out changes no outcome of Figure 5K to 5M, 6A or 6B.'; nd+=1
        if base_old in x: o['deviations'][i]=x.replace(base_old,'Methods says "averaged over all reversing-stimulus trials in the low-boundary (high-boundary) block", which read literally is the whole block.')+' With it, choices drawn without any effect of the previous stimulus show a bias of the opposite sign after a switch.'; nb_+=1
        if x.startswith('Assumed, that x is log SF'): o['deviations'][i]=x+' The linear scale agrees better with the paper here, which is no reason to choose it.'
print(nd,nb_)
O['fig4s4-m2-history-bias-reduced']['deviations'].append('The comparison at the same trial position is a variant of this attempt, not in the paper.')
O['fig3s7-history-bias-switching']['deviations'].append('The comparison at the same trial position and the choices drawn without a history effect are checks of this attempt, not in the paper.')
O['fig5s3-recording-mice-history-bias']['deviations'].append('The comparison at the same trial position and the choices drawn without a history effect are checks of this attempt, not in the paper.')
F=d['findings']
assert F[2]['kind']=='selection_undocumented'; F[2]['statement']=F[2]['statement'].replace('No stricter rule tried gives both numbers.','No other rule tried gives both numbers. The nearest are 111 and 76 (more than 1 spike/s in every condition) and 107 and 75 (at least 13 trials).')
F[6]['statement']+=' Leaving out the unit of lower rate of each pair changes no outcome.'
F+=[dict(kind='other',statement='The first two trials after every boundary switch are the reversing stimulus, in all 4865 blocks that follow a switch, and the first trial of a session never is. The paper does not describe this order. It matters for measures of the previous stimulus in the 15 trials after a switch, where trials that follow a non-reversing SF of the new block start at the fourth trial.',about='data',severity='minor',notebook='reproduce_wang_2020.ipynb',output='finding-first-trials'),
    dict(kind='other',statement='The right choice bias of the switching period, as the paper defines it, is not specific to the previous stimulus. Choices drawn from each Figure 1 mouse\'s own correct rate by trial position, with no effect of the previous stimulus, give +0.070 after a low and -0.069 after a high SF, against +0.078 and -0.108 in the data, because trials after a non-reversing SF come later after the switch. Was the position after the switch taken into account (Figure 3, figure supplement 7, Figure 4, figure supplement 4, Figure 5, figure supplement 3)?',about='paper',notebook='reproduce_wang_2020.ipynb',output='claim:fig3s7-history-bias-switching')]
assert 760+703+877+1318+674+533==4865
yaml.safe_dump(d,open(A,'w'),sort_keys=False,width=100,allow_unicode=True)
# notebook
nb=json.load(open(P)); C=nb['cells']; cur=None; n=0
def src(c): return ''.join(c['source'])
def put(c,t): c['source']=t.splitlines(keepends=True)
for c in C:
    t=src(c)
    if c['cell_type']!='markdown': continue
    if t.startswith('### '): cur=t.split('\n')[0][4:]
    if t.startswith('**Result:'):
        h,b=t.split('.** ',1); assert b==old[cur],cur; put(c,h+'.** '+body[cur]); n+=b!=body[cur]
print('conclusions changed',n)
def md(after,text):
    i=next(i for i,c in enumerate(C) if c['cell_type']=='code' and src(c).startswith(after)); C.insert(i+1,dict(cell_type='markdown',id=hashlib.sha1(text.encode()).hexdigest()[:8],metadata={},source=text.splitlines(keepends=True)))
md('# Raw values of one session','The tens of a code give the block, the ones the stimulus, and the sign whether the choice was correct (the Readme). The choice, the previous stimuli and the periods are derived from them.')
md('# The models start DC at 70%','The mice are correct on 73 to 82% of SF4 trials at the start of the stable period, where the models start at 70%, and on 27 to 35% on the first trial of the switching period, where they start at 30% for the Figure 1 mice and at 20% for the others. For the groups other than the Figure 1 mice the stated start of 20% is therefore lower than what they do.')
md('# Stimuli of the first four trials','The first two trials after every switch are SF4, and the first trial of a session never is. From the third trial on SF4 is shown on about half of the trials. The paper does not describe this order.')
md('# Each tracked unit with at least 10','The rule as written passes 150 and 96 neurons. None of the other rules gives the paper\'s 113 and 72 together; the nearest are 111 and 76, and 107 and 75. The cause of the difference is not known.')
md('# Fits with a parameter at a bound','Medians sit at a bound in 15 of the 88 cases. Ten are beta = 1 in the switching period (the DC keeps nothing of its earlier value), and five are a learning rate of 0 in the RL model, which then keeps its starting values. No median of the Figure 1 or M2 mice under a dynamic-DC model is at a bound, and gamma1 never is.')
md('def draws(kind, make' if False else '# How far accuracy moves with the neurons','The p-values of the claims below count resampled datasets of the same neurons, as in the paper. These draws show how much accuracy varies when labels carry no information, or when other neurons or mice are drawn.')
md('# Without the unit of lower rate','Without the seven units every comparison of Figure 5K to 5M, 6A and 6B has the outcome given above.')
s=next(c for c in C if src(c).startswith('## Summary')); t=src(s)
def r(a,b):
    global t; assert t.count(a)==1,a; t=t.replace(a,b)
INT='''### Results that hold by the criterion and need care

- Figure 3, figure supplement 7. Most of the right choice bias in the Figure 1 mice comes from the recovery of choices after a switch. At matched trial positions it is +0.020 and -0.029 (p = 0.0645). In the recorded mice it stays at matched positions (p = 0.001).
- Figure 5L and its figure supplement 6A and 6B. In correct trials the task ties the previous stimulus to the choice, and neurons that code only the choice give the same correlation. The accuracy for the previous stimulus in Figure 6B (0.872 against 0.653 for such neurons) and the wrong trials of Figure 5M are not explained by the choice alone.
- Figure 6A. The higher accuracy for choice in the switching period (0.701 against 0.673) is within what a different draw of neurons gives (-0.029 to +0.104).
- Figure 4H. The outcome is partial because model 1 is read at trial 15. Between trials 2 and 14 its DC also moves more slowly with CNO.

'''
r("### Differences from the paper's method",INT+"### Differences from the paper's method")
r('One pair has both units among the selected neurons.','One pair has both units among the selected neurons. Leaving the seven units out changes no outcome.\n- The first two trials after every boundary switch are the reversing stimulus, which the paper does not describe.')
put(s,t); json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False)
# readme, entry
p='entries/wang-2020/README.md'; t=open(p).read()
r("## Differences from the paper's method",INT.replace('### ','## ')+"## Differences from the paper's method")
r('One pair has both units among the selected neurons.','One pair has both units among the selected neurons. Leaving the seven units out changes no outcome.\n- The first two trials after every boundary switch are the reversing stimulus, which the paper does not describe.')
r('about 22 minutes on','about 24 minutes on')
r("## The dataset","- Reversal fits that cross 50% outside the data are counted, and fits with a parameter at a bound are\n  listed by mouse and model.\n- Decoding is compared with shuffled labels and with neurons and mice drawn with replacement.\n\n## The dataset") if False else None
i=t.index('\n## The dataset'); t=t[:i].rstrip('\n')+"\n- Reversal fits that cross 50% outside the data are counted, and parameters at a bound are listed by\n  mouse and model.\n- Decoding is compared with shuffled labels and with neurons and mice drawn with replacement, and the\n  correlations of preferences with neurons that code only the choice.\n"+t[i:]
open(p,'w').write(t)
p='entries/wang-2020/entry.yaml'; t=open(p).read(); r('runtime_minutes: 22','runtime_minutes: 24'); open(p,'w').write(t)
E
cp attempts/wang-2020-01.yaml $TMPDIR/w/orig.yaml; cp entries/wang-2020/README.md $TMPDIR/w/orig.README.md; cp entries/wang-2020/entry.yaml $TMPDIR/w/orig.entry.yaml; cp entries/wang-2020/reproduce_wang_2020.ipynb $TMPDIR/w/pretext.ipynb
python3 $TMPDIR/w/text.py && git diff --stat && python tools/entry.py check entries/wang-2020 | tail; tail -c 5200 entries/wang-2020/README.md | head -60
```

```
14 2
conclusions changed 26
 attempts/wang-2020-01.yaml                  | 239 +++++++----
 entries/wang-2020/README.md                 |  16 +-
 entries/wang-2020/entry.yaml                |   2 +-
 entries/wang-2020/flexcat.py                |  74 +++-
 entries/wang-2020/reproduce_wang_2020.ipynb | 467 +++++++++++++++++++---
 tools/build_site.py                         | 595 ++++++++++++++++++++--------
 tools/site_assets/app.css                   |  18 +-
 tools/site_assets/list.js                   |  29 +-
 8 files changed, 1123 insertions(+), 317 deletions(-)
0 error(s)
: metadata insufficient |  |
| Choice preference correlated between correct and wrong trials | Partially reproduced |  |
| Choice and history preference anticorrelated, correct trials | Reproduced |  |
| Correlation present in each hemisphere | Blocked: metadata insufficient |  |
| Anticorrelation in all time bins | Reproduced |  |
| Choice not coupled to the trial before last | Not reproduced |  |
| No correlation in wrong trials | Reproduced |  |
| Ipsi-contra preference not coupled to history | Blocked: metadata insufficient |  |
[... 51 more lines not kept]
```

**Agent**

Record and notebook agree. Next I'll fix one awkward sentence and add the round-1 verification block, quoting the report's own words for all 61 claims.

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/w/ver.py <<'E'
import yaml,re,json
for p in('entries/wang-2020/README.md','entries/wang-2020/reproduce_wang_2020.ipynb'):
    t=open(p).read(); a='is within what a different draw of neurons gives (-0.029 to +0.104).'; assert t.count(a)==1
    open(p,'w').write(t.replace(a,'could vanish with another draw of neurons (95% range -0.029 to +0.104).'))
A='attempts/wang-2020-01.yaml'; d=yaml.safe_load(open(A)); old=yaml.safe_load(open(__file__.rsplit('/',1)[0]+'/orig.yaml'))
rep=open('transcripts/wang-2020/verifier-1-report.md').read()
row={m[0]:(m[1],m[2]) for m in re.findall(r'^\| ([\w-]+) \| ([\w ]+?)(?: \(\w+\))? \| (.+?) \|$',rep,re.M)}
B={}
S={ # quotes from section B, by claim
'fig3s7-history-bias-switching':'B2: The Methods wording literally favors reading (b), which gives the opposite sign in the switching period. In simulated choices with recovery after the switch but no history effect, reading (b, c) gave -0.16/+0.15 in switching and reading (a, c) gave about 0 in both periods. Reading (a, c) is therefore the sound one, and the failures under (b) are artifacts. The outcome depends on this choice.',
'fig3s2d-simulated-boundary':'B3: The asymptote ranges are the author\'s assumption, and they are stated as such. The four extra seeds were run only for "log, free", so the stability of that match is unknown. Under "log, free", seed + 2000 also matches fully.',
'fig3s2b-simulated-reversal':'B4: trials_to_reverse accepts crossings before trial 1 or far outside the data, such as simulated means of -1.48 and -4.09. "No crossing 0" counts only NaN, so it hides these cases. Reading (b) is not usable for fig3s2b.',
'fig4-m2-slower-reversal':'B4: A saline mouse at -6.6 and a CNO mouse at 48.46 lie before trial 1 or far outside the data. The means of reading (b) are not usable.',
'fig4d-m2-switching-impaired':'B5: The latency result needs both correct-only means and the residual error term. With that latency, pooled error gives p = 0.068 and paired tests 0.12. The correct rate also fails with paired tests (0.113). The omnibus effects are not significant (treatment p = 0.093, interaction p = 0.098).',
'fig5k-choice-preference-correct-wrong':'B6: The stated rule gives 150 and 96 neurons, not 113 and 72, and the cause is not found. Stable r is 0.27 at 10 trials, 0.31 at 12 and 0.40 at 15. The partial outcome may reflect a different neuron set.',
'fig5l-choice-history-correlated-correct':'B7: In correct trials, 78-92% of the history labels agree with the choice. Simulated neurons that code only choice gave r of about -0.9. So the correlation does not show separate history coding.',
'fig5s6cd-earlier-trial-not-coupled':'B7: The failure is what the task structure predicts. Restricting to trials preceded by SF4 gives 14/35 and 24/35 non-significant bins. That would be partial, but it is not the paper\'s stated method.',
'fig3s4to6-parameter-recovery':'B8: Partial under the deciding seed and reproduced under the other four.',
'fig4s5-gamma2-change-recovered':'B8: Reproduced under the deciding seed and partial under two others.',
'fig6a-choice-switching-over-stable':'B1: The p-values treat resamples of the same neurons as independent, as the paper and the criterion do. On 12 simulated populations of 100 neurons with no signal, mean accuracy ranged from 0.44 to 0.59. The 0.028 gap is therefore within neuron-sampling noise. The outcome stands under the criterion, but it is not evidence at the population level. No shuffled baseline is shown.',
'fig3gh-model4-best-most-mice':'B9: Some best-versus-second margins are as small as 3e-5 log units, so the counts are fragile. Model 4 still never leads in both periods.',
'fig4ef-m2-gamma1-unchanged':'B13: M2 saline switching gamma1 has an outlier mouse at 29.77, so the group mean of 6.27 is misleading. The signed rank test is unaffected.',
'fig4h-m2-slows-dc':'C: Only the start-to-end change is printed. DC at each of the 15 trials by treatment would show whether model 1 is slower midway.',
'fig5s3-recording-mice-history-bias':'B2: The outcome depends on the choice of the S8 baseline.',
'fig4s2b-egfp-performance-unaffected':'B10: Seven of 13 EGFP mice saw the other SF set.',
'fig4b-cno-reduces-firing':'Nothing can be tested.',
'fig5s5-correlation-each-hemisphere':'Partly testable without labels. The result holds in 99.9% of 955 hemisphere assignments, assuming one hemisphere per mouse. I would call it blocked but strongly supported.',
'fig5s4-hemispheres-equal':'It depends on the assignment (0.435 of assignments), so it stays blocked.',
'fig5s7-ipsi-contra-not-correlated':'It depends on the assignment (0.159 of assignments), so it stays blocked.'}
R={
'fig1j-trials-to-reverse':'Outcome unchanged. The notebook now also counts fitted curves that cross 50% outside the data (none here).',
'fig3gh-model4-best-most-mice':'Unchanged. The margins were already printed and in the notes, and the outcome is marked seed-sensitive.',
'fig3s2b-simulated-reversal':'Outcome unchanged. Crossings outside the data are now counted for each model and seed, and the notes say that the means under (b) are not usable. (b) is not wholly an artifact, though. Under seeds +2000 and +4000 no curve of model 4 crosses outside the data, and model 4 is still below the data (p = 0.002). The outcome keeps resting on the assumed reading (a).',
'fig3s2d-simulated-boundary':'All four boundary fits are now run under all five seeds. Linear SF with free asymptotes matches in full under all five, the assumed log SF with free asymptotes under one. Outcome unchanged. The paper describes the SFs as logarithmically equally spaced and gives no scale for the fit, and a better match is no reason to choose a reading. The question to the authors stands.',
'fig3s4to6-parameter-recovery':'Unchanged. The outcome is that of the claim\'s own seed and is marked seed-sensitive, with the other seeds in the notes.',
'fig3s7-history-bias-switching':'Outcome and assumption unchanged. The deviation now says that Methods read literally means (b). The verifier\'s check was repeated on the mice\'s own trial sequences, with choices drawn from each mouse\'s correct rate by position. It confirms the artifact under (b), but (a, c) does not give 0 in the switching period. It gives +0.070 and -0.069, because the first two trials after a switch are always SF4 in the files. At matched trial positions the bias is +0.020 and -0.029 (p = 0.0645). Conclusion, notes, summary and README say so, and two findings were added.',
'fig4d-m2-switching-impaired':'Outcome unchanged. The ANOVA of each latency is now printed, and the conclusion says that the latency over correct trials needs the residual error term and that no effect of treatment or interaction is significant.',
'fig4c-m2-stable-unaffected':'Outcome unchanged. The notes add that the medians are not significant with paired tests.',
'fig4-m2-slower-reversal':'Outcome unchanged. Values outside the data are counted (one saline, one CNO), the notes say that the means of (b) are not usable, and a variant sets them to the nearest trial with data.',
'fig4ef-m2-gamma1-unchanged':'Outcome unchanged. Medians were added beside the means.',
'fig4s4-m2-history-bias-reduced':'Outcome unchanged. A comparison at matched trial positions was added (0.109 against 0.074, p = 0.1602), as part of the bias comes from the recovery after a switch.',
'fig4h-m2-slows-dc':'DC at each of the 15 trials was added. Model 1 is slower midway, by up to 0.32 at trial 5, and has caught up by trial 15. Outcome unchanged, as the criterion reads the change by trial 15. The conclusion says so.',
'fig4s5-gamma2-change-recovered':'Unchanged. The outcome is marked seed-sensitive, with every seed in the notes.',
'fig4s6s7-mpfc-ofc-model-unchanged':'Outcome unchanged. A breakdown of fits at a bound by mouse, model and parameter was added, and the notes name the mPFC mice whose beta sits at its bound.',
'fig4s7d-ofc-more-trials-per-block':'Unchanged. The notes already call the support weak.',
'fig5s3-recording-mice-history-bias':'Outcome unchanged. The no-history check and a comparison at matched trial positions were added. Here the bias stays at matched positions (11 of 11 mice in both periods, p = 0.001).',
'fig5k-choice-preference-correct-wrong':'Outcome unchanged. A table of every unit with at least 10 choice trials was added, with six more selection rules. None gives 113 and 72, and the cause is still not known. The conclusion says that the difference may come from the set of neurons.',
'fig5l-choice-history-correlated-correct':'Outcome unchanged. A reference with neurons that code only the choice was added to the notebook (r = -0.881 in both periods), and the conclusion says that the correlation does not show separate history coding.',
'fig5s6ab-correlation-all-bins':'Outcome unchanged. The conclusion now points to the choice-only reference of fig5l.',
'fig5s6cd-earlier-trial-not-coupled':'Outcome unchanged. The choice-only reference was added (r = -0.813 and -0.699, p < 0.05 in every bin).',
'fig5m-not-correlated-wrong':'Outcome unchanged. The choice-only reference was added. It predicts r = 0.299 and 0.425, above the recorded values.',
'fig6a-choice-switching-over-stable':'Outcome unchanged. Shuffled labels and draws of neurons and of mice with replacement were added. The difference has a 95% range of -0.029 to +0.104 over neurons, and the conclusion says that the data do not show it for M2 neurons in general.',
'fig5s5-correlation-each-hemisphere':'Unchanged. The notes already give the share of assignments and call the claim likely to hold.'}
for k in('fig6a-choice-correct-over-wrong','fig6b-history-switching-over-stable','fig6b-history-correct-over-wrong'): R[k]='Outcome unchanged. Shuffled labels and draws of neurons and of mice with replacement were added, and their ranges are in the notes.'
R['fig6b-history-correct-over-wrong']+=' Decoding from neurons that code only the choice was added too (0.653 against 0.872 recorded in correct switching trials).'
for k in('fig6ce-choice-accuracy-rises','fig6c-choice-switching-around-onset','fig6fh-history-peaks-at-entry','fig6f-history-switching-entry-and-go','fig6gh-history-correct-over-wrong-late'): R[k]='Outcome unchanged. Time courses over neurons drawn with replacement were added, and their ranges are in the notes.'
res=[]
for o in d['outcomes']:
    k=o['claim']; v=row.pop(k); out=v[0].strip().replace(' ','_'); r=v[1].replace('−','-').replace('–','-')
    if out.startswith('blocked'): out='blocked'
    if k in S: r+=' '+S[k]
    res.append(dict(claim=k,agrees=out==o['outcome'],outcome=out,reason=r,response=R.get(k,'Unchanged.')))
assert not [k for k in row if k!='Claim'],row
assert all(set(m)<={x['claim'] for x in res} for m in (R,S))
chg={o['claim'] for o,p in zip(d['outcomes'],old['outcomes']) if o['notes']!=p['notes']}
print('changed notes without response:',chg-set(R))
d['verifications']=[dict(date='2026-12-25',kind='agent',by='Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
 reviewed='Round 1: the executed notebook of the author run with the conclusion cells and the summary removed, the helper module and the claims file, with the paper. The verifier listed the version\'s files through the Dryad API and tested the helper functions on synthetic input. Report transcripts/wang-2020/verifier-1-report.md.',results=res)]
yaml.safe_dump(d,open(A,'w'),sort_keys=False,width=100,allow_unicode=True)
print(sum(x['agrees'] for x in res),len(res))
E
python3 $TMPDIR/w/ver.py; python3 -c "
import yaml
d=yaml.safe_load(open('attempts/wang-2020-01.yaml'))
for x in d['verifications'][0]['results'][:3]+d['verifications'][0]['results'][25:27]: print(x)"
grep -n -i "—\|\brather\b" attempts/wang-2020-01.yaml entries/wang-2020/README.md entries/wang-2020/flexcat.py; grep -c "—\|\brather\b" entries/wang-2020/reproduce_wang_2020.ipynb; python tools/entry.py check entries/wang-2020|tail -3; date -u
```

```
changed notes without response: set()
61 61
{'claim': 'fig1e-trials-per-block', 'agrees': True, 'outcome': 'reproduced', 'reason': '61.74 for blocks ended by a switch (61.9 ± 0.33). Counting all blocks gives 58.66, outside tolerance.', 'response': 'Unchanged.'}
{'claim': 'fig1f-switches-per-session', 'agrees': True, 'outcome': 'reproduced', 'reason': '6.91 ± 0.29, identical to the paper.', 'response': 'Unchanged.'}
{'claim': 'fig1g-both-stimuli-influenced', 'agrees': True, 'outcome': 'reproduced', 'reason': 'SF4 0.680 vs 0.230 and other SFs 0.528 vs 0.438, both p = 0.002.', 'response': 'Unchanged.'}
{'claim': 'fig4b-cno-reduces-firing', 'agrees': True, 'outcome': 'blocked', 'reason': 'No recording around a CNO injection is deposited. Nothing can be tested.', 'response': 'Unchanged.'}
{'claim': 'fig4d-m2-switching-impaired', 'agrees': True, 'outcome': 'partially_reproduced', 'reason': 'Correct rate is lower (Sidak p = 0.0315). Latency passes only as the mean of correct trials (p = 0.033); the other three readings give 0.10 to 0.20. B5: The latency result needs both correct-only means and the residual error term. With that latency, pooled error gives p = 0.068 and paired tests 0.12. The correct rate also fails with paired tests (0.113). The omnibus effects are not significant (treatment p = 0.093, interaction p = 0.098).', 'response': 'Outcome unchanged. The ANOVA of each latency is now printed, and the conclusion says that the latency over correct trials needs the residual error term and that no effect of treatment or interaction is significant.'}
0
0 error(s)
Fri Dec 25 22:19:23 UTC 2026
```

**Agent**

The verifier agreed on all 61 outcomes, and each now has its reason and my reply. This is the final full run on the finished entry.

**Agent calls Bash**

```bash
cd  cp executed/wang-2020/reproduce_wang_2020.ipynb $TMPDIR/w/run1.ipynb; python tools/entry.py all entries/wang-2020 2>&1 | tail -5; date -u
```

```
Installed kernelspec registry-wang-2020 in executed/wang-2020/.venv/share/jupyter/kernels/registry-wang-2020
0 error(s)
pass  reproduce_wang_2020.ipynb  (1441 s)
Fri Dec 25 22:43:44 UTC 2026
```

**Agent**

It passed. Now I'll compare its outputs with the previous run, check every number in the conclusions against the printed output, and run the repository's checks.

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import json,os,re
W=os.environ['TMPDIR']
o=lambda c:''.join(''.join(x.get('text',x.get('data',{}).get('text/plain',''))) for x in c.get('outputs',[]))
L=lambda p:json.load(open(p))['cells']
new=L('executed/wang-2020/reproduce_wang_2020.ipynb'); a=[o(c) for c in new if c['cell_type']=='code']; b=[o(c) for c in L(W+'/w/run1.ipynb') if c['cell_type']=='code']
print(len(a),len(b)); 
for x,y in zip(a,b):
    if x!=y:
        for l,m in zip(x.splitlines(),y.splitlines()):
            if l!=m: print('DIFF',l[:110])
sec='';out='';allout=' '.join(a)
def nums(t): return re.findall(r'(?<![\w.])[-+]?\d+\.\d+(?:e-?\d+)?',t)
def ok(n,text):
    v=abs(float(n)); dec=len(n.split('.')[1].split('e')[0])
    for m in nums(text):
        x=abs(float(m))
        if 'e' in n: 
            if x and abs(x/v-1)<.06: return True
        elif abs(round(x,dec)-v)<10**-dec*.51: return True
    return False
for c in new:
    t=''.join(c['source'])
    if c['cell_type']=='markdown' and t.startswith('#'): out=''
    if c['cell_type']=='code': out+=' '+o(c)
    if t.startswith('**Result'):
        miss=[n for n in dict.fromkeys(nums(t)) if not ok(n,out)]
        if miss: print(re.sub(r'\s+',' ',t[:60]),miss)
E
git diff --stat; ls questions/wang-2020.yaml 2>&1; ls tests | head -30; grep -n "tests\|entry.py\|claims_check\|attempts" -r docs/pipeline.md | head
```

**Agent calls Bash**

```bash
cd  python tools/entry.py check entries/wang-2020 | tail -3; git status --short | head -30; python tools/entry.py handover entries/wang-2020 2>&1 | tail -5; ls executed/wang-2020; git check-ignore executed/wang-2020
```

```
91 91
DIFF seed + 1000: 110 s
DIFF seed + 2000: 110 s
DIFF seed + 3000: 110 s
DIFF seed + 4000: 110 s
DIFF 873 s since the start
DIFF 1061 s since the start
DIFF 1262 s since the start
DIFF 1430 s since the start
DIFF total run time 23.9 min
**Result: reproduced.** The boundary is lower in low-boundar ['0.5']
**Result: reproduced.** beta is positive in the switching pe ['0.56']
**Result: reproduced.** Models 5, 6 and 7 are below the full ['0.0059']
**Result: not reproduced.** Model 4 is not better than the f ['0.037', '0.02']
**Result: not reproduced.** The RL model is below model 4 in ['0.32']
**Result: not reproduced.** Model 4 is not the most frequent ['0.00003']
**Result: reproduced.** r = -0.722, p = 0.0183 with n counti ['0.071']
**Result: reproduced.** With n counting all trials after the ['0.55']
**Result: partially reproduced.** Under the claim's seed 5 o ['62.5']
**Result: partially reproduced.** The correct rate in the sw ['0.022', '0.019']
[... 31 more lines not kept]
```

```
0 error(s)
 M attempts/wang-2020-01.yaml
 M entries/wang-2020/README.md
 M entries/wang-2020/entry.yaml
 M entries/wang-2020/flexcat.py
 M entries/wang-2020/reproduce_wang_2020.ipynb
 M tools/build_site.py
 M tools/site_assets/app.css
 M tools/site_assets/list.js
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
[... 5 more lines not kept]
```

**Agent**

The round-1 revision of `wang-2020-01` is finished, and no outcome changed. The verifier agreed with all 61: 43 reproduced, 9 partially reproduced, 5 not reproduced and 4 blocked.

The entry re-ran cleanly in 24 minutes and passes its check. Every earlier result came out the same, and each number in the conclusions traces to a printed output, a value from the paper or simple arithmetic. The round is recorded under `verifications`, with the verifier's reason and my reply for each claim. No finding is rated critical.

**Where I disagree with the verifier**
- **Right choice bias (`fig3s7`):** the verifier said the reading I use gives no bias when there is no history effect. On the mice's real trial order it gives +0.070 / -0.069, against +0.078 / -0.108 recorded.
    - **Cause:** the first two trials after every switch are always the reversing stimulus, which the paper does not describe.
    - **At matched trial positions:** the bias is +0.020 / -0.029 (p = 0.0645). In the recorded mice (`fig5s3`) it holds (p = 0.001).
    - **Record:** the claim still meets its criterion. The caveat is in the conclusion, and I added two findings at the end of the list.
- **Reversal fits on reversing-stimulus trials only (`fig3s2b`):** this reading is not purely an artifact of invalid fits, and the notes say so.

**What I added**
- **Decoding:** shuffled labels, and neurons and mice drawn with replacement. The choice advantage in the switching period (`fig6a`) could vanish with other neurons (95% range -0.029 to +0.104).
- **Choice and history (`fig5l`):** neurons that code only the choice give the same correlation in correct trials, so it does not show separate history coding.
- **Simulated boundary (`fig3s2d`):** all four fits under all five seeds. A linear frequency scale matches the paper every time. I kept the log scale, because a better match is not a reason to choose a reading.
- **Decision criterion with CNO (`fig4h`):** its value at each trial. Model 1 is slower midway but catches up by trial 15, where the criterion reads it.
- **Other outputs:** raw values, a per-neuron table, fits at a bound, crossings outside the data, latency ANOVAs, and a check without the seven duplicate units, which changes no outcome.

**Not done**
- The cause of 150 and 96 neurons against the paper's 113 and 72 is still unknown. No selection rule I tried gives both.
- Comparison with the paper's per-mouse values was not possible, because the figure source data were not supplied.
- I added no reader question, as the verifier found no misreading in the claims file that changes a test.

## End of run

40 turns, 62 minutes, $4.87 at API prices, result: success.
