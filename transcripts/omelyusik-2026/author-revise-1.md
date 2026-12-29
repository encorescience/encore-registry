# omelyusik-2026 · author-revise-1 · run 52542618762

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls -R entries/omelyusik-2026 transcripts/omelyusik-2026 paper | head -80; cat transcripts/omelyusik-2026/verifier-1-report.md; wc docs/protocol.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f7aeca56-a58b-4f3e-8538-bd791ce9ad03/tool-results/b5da5patr.txt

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
Tue Dec 29 14:50:58 UTC 2026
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
package.json
paper
papers
pnpm-lock.yaml
[... 171 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 50,
 "limit": 420
}
```

```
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
65	variant. When more sources disagree (the Methods, the analysis code, the
66	stimulus software), the Methods come first, then the paper's analysis code,
67	then other software.
68	
69	### 3. Write the claims file
[... 400 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 470,
 "limit": 350
}
```

````
470	     with it. Give every number its null or reference where the conclusion
471	     compares it with chance.
472	   - Report how much was dropped: units, trials, features, and fits that
473	     failed, did not converge or had nothing to fit.
474	   - Quote a bound or an effect size for every variant you show, not only the
475	     main one.
476	   - End with a short conclusion beginning "**Result: ...**". Every sentence
477	     in it must be backed by a number printed above it. Analyses run outside
478	     the notebook, while preparing, may be mentioned as not run here, but
479	     never decide an outcome or supply a number in the record.
480	4. **Summary.** A table of all claims and outcomes, how the analysis differs
481	   from the paper's, and what was found about the dataset.
482	
483	### 4. Lock, check and run
484	
485	```bash
486	python tools/entry.py lock entries/<name>
487	python tools/entry.py all  entries/<name>    # check, then run from a clean environment
488	```
489	
[... 330 more lines not kept]
````

**Agent calls Bash**

```bash
ls attempts questions claims executed summaries tools docs| head -150; cat questions/omelyusik-2026.yaml; cat entries/omelyusik-2026/README.md entries/omelyusik-2026/entry.yaml; cat transcripts/omelyusik-2026/author-report.md; wc entries/omelyusik-2026/* attempts/omelyusik* claims/omelyusik*; nproc; free -g; df -h .
```

```
attempts:
abramson-2023-01.yaml
adams-2017-01.yaml
agarwal-2018-01.yaml
aimon-2019-01.yaml
aksenov-2026-01.yaml
alagapan-2016-01.yaml
alasfour-2024-01.yaml
ali-2023-01.yaml
allen-2026-01.yaml
alonso-2020-01.yaml
alvarez-estevez-2022-01.yaml
amjad-2025-01.yaml
amjad-2025-02.yaml
ammann-2025-01.yaml
anderson-2025-01.yaml
andreassen-2022-01.yaml
andrews-2024-01.yaml
arbabi-2023-01.yaml
arbabi-2023-02.yaml
[... 316 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/omelyusik-2026/owm.py | head -400
```

```
"""Loading and measures for OPENNEURO:ds006136 (Omelyusik et al. 2026), snapshot 1.0.1.

Where each parameter comes from. "Criterion" is claims/omelyusik-2026.yaml, whose opening comment
defines POWER, BURSTS, PERIODS, CLUSTER-FIX, CLUSTER-PERF, N-a, N-b, GLME, PBC and the readings, and
cites the paper or its code for each. "Code" is github.com/V-Marco/FT-bursting-WM at ba9ab09 and the
package it requires, github.com/V-Marco/burst_toolbox at bc43e00.

- Bands 12-30 and 70-140 Hz, filter order 5 (criterion POWER; Methods, Detection of
  broadband-modulated channels). Order 6 is the toolbox's (dsp.py), a variant.
- Burst threshold, baseline trials, durations and extension: criterion BURSTS; the steps are those
  of toolbox bursts.py, detect_bursts. One detail differs. In the toolbox a run above threshold that
  touches the first or last sample of a trial is never tested for duration, so short ones stay. The
  Methods ask for "at least 3 cycles" of every burst, so the main result tests those runs too
  (`edge=False`); the variants "toolbox edges" keep them (`edge=True`), with order 5 and with order 6.
- Phase: Hilbert angle after an order 6 band-pass (criterion PBC; coupling.py).
- Cluster tests: criterion CLUSTER-FIX and CLUSTER-PERF. Swapping the members of a pair flips the
  sign of their difference, so permutations are sign flips. When all 2^n flips number fewer than the
  permutations asked for they are all used, as scipy's permutation_test does (the function the code
  calls). A permutation without a cluster counts as a largest cluster of 0 in N-a (Maris and
  Oostenveld 2007, cited by the Methods); the code drops it, as N-b does here.
[... 380 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 400,700p entries/omelyusik-2026/owm.py
```

```
n, k = len(G[0]), len(G)
    df = k * (n - 1)
    mse = sum(((g - g.mean()) ** 2).sum() for g in G) / df
    m = np.array([g.mean() for g in G])
    return stats.studentized_range.sf(np.abs(m[:, None] - m[None]) / np.sqrt(mse / n), k, df)


# ---------------------------------------------------------------- pairs and coupling
def pairs(chans, a, b, recs=UTAH):
    return [(x, y) for r in recs for x in select(chans, a, [r]) for y in select(chans, b, [r])]


def common(a, b, perf):
    """Row indices, in each channel, of the trials of a condition that both channels kept."""
    _, i, j = np.intersect1d(np.where(cond(a, perf), a["trial"], -1), np.where(cond(b, perf), b["trial"], -2),
                             return_indices=True)
    return i, j


def phase_counts(phase, bursts):
[... 260 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json,os
nb=json.load(open('entries/omelyusik-2026/reproduce_omelyusik_2026.ipynb'))
o=open(os.environ['TMPDIR']+'/nb.txt','w')
for i,c in enumerate(nb['cells']):
    o.write(f"\n##### [{i}] {c['cell_type']} {c['metadata'].get('tags','')}\n"+''.join(c['source'])+'\n')
o.close()
E
wc $TMPDIR/nb.txt; echo $TMPDIR; ls -la executed/omelyusik-2026 tools; grep -n '^#####' $TMPDIR/nb.txt | awk 'NR%20==0'
```

```
1674  17259 115991 /tmp/claude-1001/nb.txt
/tmp/claude-1001
executed/omelyusik-2026:
total 1048
drwxr-xr-x 3 runner runner    4096 Dec 29 14:14 .
drwxr-xr-x 3 runner runner    4096 Dec 29 14:50 ..
-rw-r--r-- 1 runner runner     322 Dec 29 14:14 .clean-run.json
drwxr-xr-x 5 runner runner    4096 Dec 29 14:10 .venv
-rw-r--r-- 1 runner runner 1050499 Dec 29 14:14 reproduce_omelyusik_2026.ipynb
-rw-r--r-- 1 runner runner     176 Dec 29 14:14 result.json

tools:
total 984
drwxr-xr-x  8 runner runner   4096 Dec 29 14:36 .
drwxr-xr-x 21 runner runner   4096 Dec 29 14:51 ..
drwxr-xr-x  2 runner runner   4096 Dec 29 14:36 __pycache__
-rw-r--r--  1 runner runner  23913 Dec 26 17:10 agent_run.py
drwxr-xr-x  2 runner runner   4096 Dec 29 14:36 api_schemas
-rwxr-xr-x  1 runner runner   1290 Dec 26 17:10 archive_transcripts.sh
drwxr-xr-x  3 runner runner   4096 Dec 29 14:36 archives
[... 59 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json,os
nb=json.load(open('executed/omelyusik-2026/reproduce_omelyusik_2026.ipynb'))
o=open(os.environ['TMPDIR']+'/ex.txt','w')
for i,c in enumerate(nb['cells']):
    o.write(f"\n##### [{i}] {c['cell_type']} {c['metadata'].get('tags','')}\n"+''.join(c['source'])+'\n')
    for x in c.get('outputs',[]):
        t=''.join(x.get('text','')) or ''.join(x.get('data',{}).get('text/plain',''))
        o.write('>>> '+t+'\n')
o.close()
E
wc $TMPDIR/ex.txt; cut -c1-1500 $TMPDIR/ex.txt | sed -n 1,430p
```

**Agent calls Bash**

```bash
cat attempts/omelyusik-2026-01.yaml | head -520
```

```
<persisted-output>
Output too large (29.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f7aeca56-a58b-4f3e-8538-bd791ce9ad03/tool-results/b7xxafkw7.txt

Preview (first 2KB):
  3169  34289 242600 /tmp/claude-1001/ex.txt

##### [0] markdown 
# Frontotemporal bursting in human working memory (Omelyusik et al. 2026)

Paper. Omelyusik, Davis, Nair, Noudoost, Hackett, Smith, Rahimpour, Rolston and Kundu, "Frontotemporal bursting supports human working memory", NeuroImage 327 (2026), 121718, [doi:10.1016/j.neuroimage.2026.121718](https://doi.org/10.1016/j.neuroimage.2026.121718).

Dataset. OpenNeuro [ds006136](https://openneuro.org/datasets/ds006136/versions/1.0.1), snapshot 1.0.1 (doi:10.18112/openneuro.ds006136.v1.0.1), read from the archive as it is needed and never written to disk.

Why this version. The paper cites 1.0.0. This notebook pins 1.0.1, the newest snapshot, which was named in the request for this attempt. All EDF files are the same in both. Snapshot 1.0.1 adds 14 tables that give the number of each kept trial, and without them the trials of two channels cannot be paired, which every coupling analysis needs. The cell `finding-trialids-missing-in-1-0-0` shows the difference.

Text the claims were written from. The full text at PubMed Central (PMC13143355) and the supplement (NIHMS2147048), with the paper's code. The claims, their expected values and their criteria are in `claims/omelyusik-2026.yaml`, written before this analysis.

From outside the dataset. Method details come from the paper's code, [V-Marco/FT-bursting-WM](https://github.com/V-Marco/FT-bursting-WM) at commit ba9ab09, and the toolbox it requires, [V-Marco/burst_toolbox](https://github.com/V-Marco/burst_toolbox) at bc43e00. No data come from there. The helper `owm.py` says where each parameter comes from.

Terms. LMFG, RMFG, LMTG and RMTG are the left and right middle frontal and middle temporal gyri. Beta is 12 to 30 Hz and high gamma
[... 5 more lines not kept]
```

```
<persisted-output>
Output too large (33.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f7aeca56-a58b-4f3e-8538-bd791ce9ad03/tool-results/bfaj2qvqm.txt

Preview (first 2KB):
schema_version: 3
id: omelyusik-2026-01
datasets:
- archive: openneuro
  id: ds006136
  version: 1.0.1
  doi: 10.18112/openneuro.ds006136.v1.0.1
  relation: primary
paper: doi:10.1016/j.neuroimage.2026.121718
date: 2026-12-29
entry: omelyusik-2026
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
cut -c1-1800 $TMPDIR/ex.txt > $TMPDIR/ex2.txt; wc -c $TMPDIR/ex2.txt
```

```
242600 /tmp/claude-1001/ex2.txt
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/ex2.txt",
 "limit": 760,
 "allow_large": true
}
```

```
1	
2	##### [0] markdown 
3	# Frontotemporal bursting in human working memory (Omelyusik et al. 2026)
4	
5	Paper. Omelyusik, Davis, Nair, Noudoost, Hackett, Smith, Rahimpour, Rolston and Kundu, "Frontotemporal bursting supports human working memory", NeuroImage 327 (2026), 121718, [doi:10.1016/j.neuroimage.2026.121718](https://doi.org/10.1016/j.neuroimage.2026.121718).
6	
7	Dataset. OpenNeuro [ds006136](https://openneuro.org/datasets/ds006136/versions/1.0.1), snapshot 1.0.1 (doi:10.18112/openneuro.ds006136.v1.0.1), read from the archive as it is needed and never written to disk.
8	
9	Why this version. The paper cites 1.0.0. This notebook pins 1.0.1, the newest snapshot, which was named in the request for this attempt. All EDF files are the same in both. Snapshot 1.0.1 adds 14 tables that give the number of each kept trial, and without them the trials of two channels cannot be paired, which every coupling analysis needs. The cell `finding-trialids-missing-in-1-0-0` shows the difference.
10	
11	Text the claims were written from. The full text at PubMed Central (PMC13143355) and the supplement (NIHMS2147048), with the paper's code. The claims, their expected values and their criteria are in `claims/omelyusik-2026.yaml`, written before this analysis.
12	
13	From outside the dataset. Method details come from the paper's code, [V-Marco/FT-bursting-WM](https://github.com/V-Marco/FT-bursting-WM) at commit ba9ab09, and the toolbox it requires, [V-Marco/burst_toolbox](https://github.com/V-Marco/burst_toolbox) at bc43e00. No data come from there. The helper `owm.py` says where each parameter comes from.
14	
15	Terms. LMFG, RMFG, LMTG and RMTG are the left and right middle frontal and middle temporal gyri. Beta is 12 to 30 Hz and high gamma 70 to 140 Hz. A trial has fixation (F, 0 to 1000 ms), encoding (E, 1000 to 2500 ms) and delay (D, 2500 to 6500 ms). "Correct" is 3 of 3 items and "incorrect" 0 or 1. PBC is phase-burst coupling.
16	
17	| Claim | Status |
18	|---|---|
19	| fig
[... 741 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/ex2.txt",
 "offset": 761,
 "limit": 760,
 "allow_large": true
}
```

```
761	for region in ROIS:
762	    for band in ("beta", "gamma"):
763	        cs = select(chans, region)
764	        r = {p: owm.trial_rates(cs, band, p, PERIODS, "out") for p in ("correct", "incorrect")}
765	        low.append(min(v.mean(0).min() for v in r.values()))
766	        dur = np.concatenate([e - s for c in cs for s, e in (owm.runs(b) for b in c["bursts"][band])])
767	        print(f"{region} {band:5s} bursts/s, F E D: correct " + " ".join(f"{v:.3f}" for v in r["correct"].mean(0)) + " | incorrect "
768	              + " ".join(f"{v:.3f}" for v in r["incorrect"].mean(0))
769	              + f" | channels with none in some cell {int(((r['correct'] == 0) | (r['incorrect'] == 0)).any(1).sum())} of {len(cs)}"
770	              + f" | duration median {np.median(dur):.0f} ms, 5th to 95th percentile {np.percentile(dur, 5):.0f} to {np.percentile(dur, 95):.0f} ({len(dur)} bursts)")
771	print("lowest mean rate", round(min(low), 4), "; OUTCOME", REP if min(low) > 0 else NOT)
772	>>> LMFG beta  bursts/s, F E D: correct 0.043 0.035 0.038 | incorrect 0.031 0.072 0.043 | channels with none in some cell 8 of 12 | duration median 171 ms, 5th to 95th percentile 144 to 268 (645 bursts)
773	
774	>>> LMFG gamma bursts/s, F E D: correct 1.020 1.371 1.743 | incorrect 1.037 1.329 1.377 | channels with none in some cell 0 of 12 | duration median 35 ms, 5th to 95th percentile 29 to 64 (21580 bursts)
775	RMFG beta  bursts/s, F E D: correct 0.085 0.070 0.090 | incorrect 0.048 0.034 0.060 | channels with none in some cell 9 of 14 | duration median 175 ms, 5th to 95th percentile 145 to 287 (1218 bursts)
776	RMFG gamma bursts/s, F E D: correct 0.828 0.816 0.826 | incorrect 0.806 0.960 0.915 | channels with none in some cell 0 of 14 | duration median 34 ms, 5th to 95th percentile 29 to 55 (14266 bursts)
777	
778	>>> LMTG beta  bursts/s, F E D: correct 0.096 0.126 0.125 | incorrect 0.071 0.129 0.082 | channels with none in some cell 7 of 15 | duration median 179 ms, 5th to 95th percentile 145
[... 742 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/ex2.txt",
 "offset": 1521,
 "limit": 850,
 "allow_large": true
}
```

```
1521	        g = [v for v in g if len(v)]
1522	        if len(g) > 1 and sum(map(len, g)) > len(g): anova.append(stats.f_oneway(*g).pvalue)
1523	    sig = np.isfinite(p) & (p < 0.05)
1524	    print(f"{region}: {len(st)} windows; with a positive and a negative channel {100 * (pos & neg).mean():.0f}% (positive {100 * pos.mean():.0f}%, negative {100 * neg.mean():.0f}%); "
1525	          f"channel windows undefined (a rate is constant) {100 * np.isnan(r).mean():.0f}%; of defined ones significant {100 * sig.sum() / np.isfinite(r).sum():.0f}%; "
1526	          f"ANOVA on patient p < 0.05 in {sum(np.array(anova) < 0.05)} of {len(anova)} windows")
1527	    if region == "LMFG": print("   OUTCOME", REP if (pos & neg).mean() > 0.5 else NOT)
1528	>>> LMFG: 424 windows; with a positive and a negative channel 88% (positive 95%, negative 93%); channel windows undefined (a rate is constant) 38%; of defined ones significant 71%; ANOVA on patient p < 0.05 in 18 of 424 windows
1529	   OUTCOME reproduced
1530	
1531	>>> RMTG: 424 windows; with a positive and a negative channel 100% (positive 100%, negative 100%); channel windows undefined (a rate is constant) 7%; of defined ones significant 73%; ANOVA on patient p < 0.05 in 15 of 424 windows
1532	
1533	>>> RMFG: 424 windows; with a positive and a negative channel 100% (positive 100%, negative 100%); channel windows undefined (a rate is constant) 10%; of defined ones significant 71%; ANOVA on patient p < 0.05 in 23 of 424 windows
1534	
1535	>>> LMTG: 424 windows; with a positive and a negative channel 100% (positive 100%, negative 100%); channel windows undefined (a rate is constant) 7%; of defined ones significant 73%; ANOVA on patient p < 0.05 in 23 of 424 windows
1536	
1537	
1538	##### [96] markdown 
1539	**Result: reproduced.** In 88% of 424 windows LMFG has at least one channel with a significant positive and one with a significant negative correlation, and in the other three regions this holds in 100%. As over the whole trial, p va
[... 831 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/ex2.txt",
 "offset": 2371,
 "limit": 820,
 "allow_large": true
}
```

```
2371	   N-b, q 0.95                  +[1300-1900], +[2000-3900], +[4000-6300]
2372	   N-b, q 0.975                 +[1300-1900], +[2000-3900], +[4000-6300]
2373	   toolbox edges                +[1300-1900], +[2000-3900], +[4000-6300]
2374	   toolbox edges, order 6       +[1300-1900], +[2000-3300], +[3400-4000], +[4000-6300]
2375	   main, seeds +1000 to +4000   +[1300-1900], +[2000-3900], +[4000-6300] | +[1300-1900], +[2000-3900], +[4000-6300] | +[1300-1900], +[2000-3900], +[4000-6300] | +[1300-1900], +[2000-3900], +[4000-6300]
2376	
2377	>>>    PBC less baseline, x1000, mean over F E D: all -1.152±0.77 +6.333±1.4 +11.49±2; P1 (n=12) +1.425 +3.779 +1.069; P6 (n=54) -1.725 +6.901 +13.81
2378	
2379	>>>    outcome by variant: main (N-a, q 0.95): reproduced; N-a, q 0.975: reproduced; N-a, windows to 6498 ms: reproduced; N-b, q 0.95: reproduced; N-b, q 0.975: reproduced; toolbox edges: reproduced; toolbox edges, order 6: reproduced; seed +1000: reproduced; seed +2000: reproduced; seed +3000: reproduced; seed +4000: reproduced
2380	   OUTCOME reproduced; the five seeds agree
2381	
2382	Reference: the phase of one trial with the bursts of another trial of the same condition (10 circular shifts of the trial order)
2383	
2384	>>>   seed +0: F E D observed [0.0109, 0.0184, 0.0235], mismatched trials [0.0107, 0.0171, 0.0241]; clusters, mismatched against fixation: +[1200-6300]; observed less mismatched: none
2385	
2386	>>>   seed +1000: F E D observed [0.0109, 0.0184, 0.0235], mismatched trials [0.0108, 0.0172, 0.0243]; clusters, mismatched against fixation: +[1200-6300]; observed less mismatched: none
2387	
2388	>>>   seed +2000: F E D observed [0.0109, 0.0184, 0.0235], mismatched trials [0.0108, 0.017, 0.0239]; clusters, mismatched against fixation: +[1200-6300]; observed less mismatched: none
2389	
2390	>>>   seed +3000: F E D observed [0.0109, 0.0184, 0.0235], mismatched trials [0.0109, 0.017, 0.0241]; clusters, mismatched against fixation: +[1900-6300]; observed less misma
[... 780 more lines not kept]
```

**Agent**

I've read the protocol, the report and the executed notebook. Next I'll read the attempt record and the criteria the disputed claims rest on.

**Agent calls Bash**

```bash
sed -n 28,620p attempts/omelyusik-2026-01.yaml > $TMPDIR/r1.txt; sed -n 620,1160p attempts/omelyusik-2026-01.yaml > $TMPDIR/r2.txt; date -u
```

```
Tue Dec 29 14:51:23 UTC 2026
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/r1.txt",
 "allow_large": true
}
```

```
1	- what: The same, from the toolbox the paper's code requires.
2	  source: https://github.com/V-Marco/burst_toolbox at commit bc43e00dd1ff2d9b3929a2f345e4bbc93bd62054
3	outcomes:
4	- claim: fig1b-performance
5	  outcome: reproduced
6	  notebook: reproduce_omelyusik_2026.ipynb
7	  output: claim:fig1b-performance
8	  measured:
9	  - 61.3
10	  - 28.2
11	  - 8.5
12	  - 2.0
13	  notes: The means over the 7 subjects are 61.3, 28.2, 8.5 and 2.0% for 3, 2, 1 and 0 items correct, all
14	    within the printed spread of the paper's 56, 31, 11 and 2%. Only reading (b), the trials kept for
15	    analysis, can be tested. Counting trials within each channel first gives 61.3, 28.0, 8.7 and 2.0%.
16	  deviations:
17	  - Uses the trials kept on at least one channel; the trials that were performed and then removed for
18	    artifacts are not in the dataset. Reading (a) of the criterion, all trials performed, is not tested.
19	- claim: behaviour-no-learning
20	  outcome: reproduced
[... 574 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/r2.txt",
 "allow_large": true
}
```

```
1	  - A run above threshold that touches the first or last sample of a trial is tested for duration like
2	    any other burst, as the Methods ask that power exceed the threshold "for at least 3 cycles" (Methods,
3	    burst detection). The paper's toolbox never tests such runs, so short ones stay. Its rule is shown
4	    as the variant "toolbox edges".
5	- claim: fig5c-pbc-top-down
6	  outcome: reproduced
7	  notebook: reproduce_omelyusik_2026.ipynb
8	  output: claim:fig5c-pbc-top-down
9	  notes: PBC of LMFG phase and RMTG bursts is above fixation over 1300 to 1900, 2000 to 3900 and 4000
10	    to 6300 ms, in encoding and in the delay, under every null, variant and seed. Two results limit what
11	    this means. First, when the phase of one trial is paired with the bursts of another, PBC rises just
12	    as much (0.0107, 0.0171 and 0.0241 in fixation, encoding and delay, against 0.0109, 0.0184 and 0.0235
13	    observed), with a cluster that starts between 1100 and 1900 ms and ends at 6300 ms under all five
14	    seeds, and observed less mismatched PBC has no cluster. The rise is therefore not evidence of coupling
15	    between the regions within a trial. PBC from few samples is biased upward, and the number of burst
16	    samples per ms falls from 3.28 in fixation to 2.26 in the delay. Second, the effect is P6's (delay
17	    +13.8 x 1000, P1 +1.1). Leaving out the 3 P6 channels whose coordinates are in the left hemisphere
18	    keeps it (+[1900-3100], +[3400-3900] and +[4000-5800]).
19	  deviations:
20	  - Bins of the phase and the 150 ms sum follow the criterion; windows in which a pair has no burst give
[... 515 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,190p claims/omelyusik-2026.yaml; tail -60 claims/omelyusik-2026.yaml
```

```
# Claims for Omelyusik, Davis, Nair, Noudoost, Hackett, Smith, Rahimpour, Rolston & Kundu,
# "Frontotemporal bursting supports human working memory", NeuroImage 327 (2026), 121718, on
# OPENNEURO:ds006136.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-29, protocol as stated in docs/protocol.md (pilot-20).
#
# Text read: the full text as served by PubMed Central (PMC13143355, open access, JATS flattened
# to paper/10.1016-j.neuroimage.2026.121718.txt), with main text, Methods, Tables 1 and 2 and
# the legends of Figures 1 to 5; and the supplement (NIHMS2147048-supplement-1.docx, SI Methods
# and Results, Figures S1 to S18 with their images, Tables S1 and S2). No PDF was supplied, so
# the images of main Figures 1 to 5 were not seen. Quotes marked "supplement" in `source` are in
# the docx, not in the .txt; check them against text extracted from the docx.
#
# Code read: github.com/V-Marco/FT-bursting-WM, commit ba9ab099e8bd19a64af156172f8b90e64e312b1d
# (utils.py, figure_23.ipynb, figure_4.ipynb, figure_5.ipynb, matlab_scripts), and the package it
# requires, github.com/V-Marco/burst_toolbox, commit bc43e00dd1ff2d9b3929a2f345e4bbc93bd62054
# (dsp.py, bursts.py, stats.py, coupling.py). They cover Figures 2 to 5. They hold no code for
# the behaviour, the Spearman correlations, the trial-balanced PBC, the mutual information, or
# the choice of broadband-modulated channels. Listing the notebooks also showed the first rows
# of the printed LFP and power tables; no use was made of them. The stored figure outputs of the
[... 230 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml
c=yaml.safe_load(open('claims/omelyusik-2026.yaml'))
for x in c['claims']:
    print('##',x['id'],'| exp',x.get('expected'));print('   CRIT',x.get('criterion'))
E
```

```
## fig1b-performance | exp [{'quantity': 'trials with 3 of 3 items correct, mean over subjects', 'value': 56, 'tolerance': 19, 'unit': '%'}, {'quantity': 'trials with 2 of 3 items correct, mean over subjects', 'value': 31, 'tolerance': 11, 'unit': '%'}, {'quantity': 'trials with 1 of 3 items correct, mean over subjects', 'value': 11, 'tolerance': 8, 'unit': '%'}, {'quantity': 'trials with 0 of 3 items correct, mean over subjects', 'value': 2, 'tolerance': 1, 'unit': '%'}]
   CRIT Per subject, the percentage of trials with each number correct, then the mean over the 7 subjects. The tolerance is the printed spread (SD or SEM is not said). The paper does not say whether trials later removed for artifacts are included. The readings are (a) all trials performed and (b) the trials kept for analysis. Reproduced when all four values are within tolerance under one reading.
## behaviour-no-learning | exp None
   CRIT A claim of absence, judged on the paper's test. A GLME of performance on trial number with a random intercept for patient. Reproduced when p for trial number is not below 0.05. DF2 of 4405 means 4407 observations, which divides by 3, so the unit is read as the item (3 per trial, 1469 trials). The response distribution is not stated; fitglme's default (normal, identity link, as in the code's scripts) is the main result, and a binomial model with a logit link is a variant.
## behaviour-no-position-effect | exp None
   CRIT A claim of absence, judged on the paper's test. A GLME of each item's 0/1 result on its position, with random intercepts for subject and item identity. DF1 of 1 for three positions means that position entered as a number. Reproduced when p for position is not below 0.05. The response distribution is treated as in behaviour-no-learning. The test needs each item's position and identity.
## figs1-broadband-modulated | exp [{'quantity': 'modulated channels in PFC (LMFG and RMFG)', 'value': 84, 'tolerance': 8.4, 'unit': '%'}, {'quantity': 'modulated c
[... 105 more lines not kept]
```

**Agent calls Bash**

```bash
grep -ln "^verifications" attempts/*.yaml | tail -3; f=$(grep -ln "seed_sensitive" attempts/*.yaml | xargs grep -ln "^verifications" | tail -1); echo $f; grep -n -A60 "^verifications" $f | head -90; grep -n -i "verif\|seed_sens\|proposed" tools/entry.py | head -60; ls schemas
```

```
attempts/zhu-2026-01.yaml
attempts/zhuang-2025-01.yaml
attempts/zynudheen-2026-01.yaml
attempts/zhu-2023-02.yaml
737:verifications:
738-- date: '2026-12-11'
739-  kind: agent
740-  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
741-  reviewed: The first executed notebook with the conclusion cells and the summary removed, the helper module and
742-    the claims file, with the paper's full text. The verifier checked the DANDI asset list and metadata for the
743-    blocked claims and tested the helpers counts_in, binned, split_15, the spike-to-trial assignment, selectivity_test,
744-    selectivity_timecourse and boxcar on synthetic inputs. Its report is transcripts/zhu-2023/verifier-1-report.md.
745-  results:
746-  - claim: methods-recording-yield
747-    agrees: true
748-    outcome: reproduced
749-    reason: 'Cell 17 gives 1451 cells (expected 1366 ± 136.6), 36 mice, and 261 or 264 sessions (expected 271 ±
750-      27.1), all in the left hemisphere. Penetrations come to 528 only if each probe shank counts as one (264 files
751-      gives 264). That reading is the author''s, but it fits the paper''s exact 542 = 2 × 271 and its 2-shank probes.
752-      Problem 10: Cell 17 computes n_pen but never prints it.'
[... 61 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; mkdir -p $TMPDIR/docx && cd $TMPDIR/docx && python3 -I - "$OLDPWD" <<'E'
import zipfile,re,sys,glob
p=glob.glob(sys.argv[1]+'/*.docx')[0]
z=zipfile.ZipFile(p); z.extractall('.')
x=z.read('word/document.xml').decode()
t='\n'.join(re.sub('<[^>]+>','',q) for q in re.split('</w:p>',x))
open('t.txt','w').write(t)
for n in z.namelist():
    if 'media' in n: print(n,z.getinfo(n).file_size)
E
grep -n -i "partition\|~5\|top 20\|S11\|S12\|S9\|PBC versus\|Gribkova\|reference" t.txt | cut -c1-1800
cd  grep -n -i "wrap\|3 cycles\|edge" paper/*.txt | cut -c1-900; head -c 300 executed/omelyusik-2026/.clean-run.json; ls executed/omelyusik-2026/.venv/bin | head -30
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/docx/word/media/image11.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/docx/word/media/image12.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
executed/omelyusik-2026/.venv/bin/python - <<'E'
import inspect
from scipy.signal import _spectral_py as s
import re
src=inspect.getsource(s.spectrogram); print(src[src.index("if mode in ['angle'") :][:500] if "if mode in ['angle'" in src else src[-900:])
E
executed/omelyusik-2026/.venv/bin/python --version; grep -n "Python\|\.python" tools/entry.py | head
```

```
if mode in ['angle', 'phase']:
            Sxx = np.angle(Sxx)
            if mode == 'phase':
                # Sxx has one additional dimension for time strides
                if axis < 0:
                    axis -= 1
                Sxx = np.unwrap(Sxx, axis=axis)

        # mode =='complex' is same as `stft`, doesn't need modification

    return freqs, time, Sxx

Python 3.13.18
74:READS_A_FIGURE = re.compile(r"""(imread|Image\.open|IPython\.display\.Image|display\.Image)\s*\(""")
210:            report.error(rel / "requirements.lock.txt", f"locked for Python {locked_for.group(1)}, but entry.yaml "
508:    """The Python version an entry runs on: its entry.yaml's `python`, else the version its lock was compiled for
536:    """Pin every package, with its hashes, for the entry's Python version, which entry.yaml then records."""
542:        print(f"wrote {entry_dir.name}/requirements.lock.txt (Python {version}, with hashes)")
563:    """Lock the entry for another Python version, run it, and compare what each claim's cells print with the run in
571:        print(f"error: Python {version} could not lock or run the entry; it stays on {python_of(entry_dir)}",
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/owm_edit.py <<'E'
p='entries/omelyusik-2026/owm.py'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
r('''def fix_diff(x, starts, base=(400, 600)):''','''def fine_test(d, s, q=0.95, n_perm=10000):
    """N-a with a finer null than the criterion's 1000 permutations, to see what random draws leave open: every
    sign flip where there are at most 2^15 (15 pairs or fewer), else n_perm random ones. Returns the significant
    clusters, as cluster_test, and [(sign, summed |t|, windows, p)] of all clusters, the number of flips and
    whether they are all there are."""
    exact = len(d) <= 15
    f = flips(len(d), 2 ** 15 if exact else n_perm, np.random.default_rng(s))
    big = largest_1d(t_flipped(d, f))
    crit = np.quantile(big, q)
    cl = clusters_of(t_flipped(d, np.ones((1, len(d))))[0])
    ps = [(g, v, m, (np.sum(big >= v - 1e-9) + (not exact)) / (len(big) + (not exact))) for g, v, m in cl]
    return [c for c in cl if c[1] > crit], sorted(ps, key=lambda c: -c[1]), len(f), exact


def fix_diff(x, starts, base=(400, 600)):''')
r('''def balanced_pbc(a, b, rng, kind="bursts"):
    """Correct trials shuffled''','''def mismatched_pbc(a, b, rng, perf="correct", n=10):
    """Reference for PBC: the phase of one trial with the bursts of another of the same condition, the mean over
    n circular shifts of the trial order. It keeps the number of bursts and whatever is locked to the trial."""
    i, j = common(a, b, perf)
    return np.mean([pbc_from_counts(phase_counts(a["phase"][i], b["bursts"]["gamma"][np.roll(j, k)]))
                    for k in rng.choice(np.arange(1, len(j)), min(n, len(j) - 1), replace=False)], 0)


def balanced_pbc(a, b, rng, kind="bursts", use=None, mismatch=False):
    """Correct trials shuffled''')
r('''trials left over after n whole parts are not used. (parts, incorrect, n_inc)."""
    i, j = common(a, b, "correct")
    k, l = common(a, b, "incorrect")
    m = len(k)
    order = rng.permutation(len(i))
    parts = [pbc_from_counts(phase_counts(a["phase"][i[o]], b[kind]["gamma"][j[o]]))
             for o in (order[r * m:(r + 1) * m] for r in range(len(i) // m))]
    return np.array(parts), pbc_from_counts(phase_counts(a["phase"][k], b[kind]["gamma"][l])), m
''','''trials left over after n whole parts are not used. (parts, incorrect, n_inc).
    `use` limits the correct trials to some positions among the common ones. `mismatch` pairs the phase of each
    trial with the bursts of another trial of its part (5 circular shifts, averaged), which keeps every count."""
    i, j = common(a, b, "correct")
    if use is not None:
        i, j = i[use], j[use]
    k, l = common(a, b, "incorrect")
    m = len(k)
    order = rng.permutation(len(i))
    shifts = rng.choice(np.arange(1, m), min(5, m - 1), replace=False) if mismatch else [0]

    def one(x, y):
        return np.mean([pbc_from_counts(phase_counts(a["phase"][x], b[kind]["gamma"][np.roll(y, h)])) for h in shifts], 0)
    parts = [one(i[o], j[o]) for o in (order[r * m:(r + 1) * m] for r in range(len(i) // m))]
    return np.array(parts), one(k, l), m
''')
r('''SEEDS = (0, 1000, 2000, 3000, 4000)
''','''SEEDS = (0, 1000, 2000, 3000, 4000)
FINE = "N-a, finer null"
''')
r('''            print(f"   windows with nan {int((~np.isfinite(d)).sum())} of {d.size}")
''','''            print(f"   windows with nan {int((~np.isfinite(d)).sum())} of {d.size}")
            fine, ps, n_f, exact = fine_test(d, seed(claim, nth + 9000))
            res[FINE] = spans(fine, st)
            print(f"   p of the largest clusters from {'all' if exact else 'random'} {n_f} sign flips: " + (", ".join(
                f"{'+' if c[0] > 0 else '-'}[{st[c[2]][0]}-{st[c[2]][-1] + 200}] {c[3]:.4f}" for c in ps[:3]) or "no cluster"))
''')
r('''    for v in VARIANTS:
        if v in res:
''','''    for v in (*VARIANTS, FINE):
        if v in res:
''')
r('''    print("   outcome by variant: " + "; ".join''','''    names.sort(key=lambda v: v == FINE)
    print("   outcome by variant: " + "; ".join''')
open(p,'w').write(s)
E
python3 $TMPDIR/owm_edit.py
cat > $TMPDIR/dev.py <<'E'
import sys,time; sys.path.insert(0,'entries/omelyusik-2026')
import warnings; warnings.filterwarnings("ignore")
import numpy as np, owm
from owm import *
t0=time.time(); files=owm.list_files(); chans,_=owm.load_all(files,UTAH); print('load',time.time()-t0)
B=pairs(chans,"RMTG","LMFG"); st=starts_for()
m=[len(common(a,b,"incorrect")[0]) for a,b in B]; n=[len(common(a,b,"correct")[0]) for a,b in B]
print('inc',min(m),max(m),'corr/inc ratio mean',np.mean(np.array(n)/m), 'by subj',{s:np.mean([x/y for x,y,(a,_) in zip(n,m,B) if a['rec']==s]) for s in('P1','P6')})
lm=[c for c in select(chans,"LMTG")]; print('LMTG inc',[int((c['nc']<=1).sum()) for c in lm])
claim="figs9-pbc-bottom-up-performance"
def split(e):
    rng=np.random.default_rng(seed(claim,e)); C=[];I=[]
    for a,b in B:
        c,i,_=balanced_pbc(a,b,rng); C.append(c);I.append(np.repeat(i[None],len(c),0))
    return np.concatenate(C),np.concatenate(I)
t0=time.time()
for e in SEEDS:
    C,I=split(e)
    for base in((400,600),(200,800)):
        d=window_means(less_base(C,*base),st)-window_means(less_base(I,*base),st)
        f,ps,_,_=fine_test(d,seed(claim,9000+e)); print(e,base,show(spans(f,st)),[(c[0],int(st[c[2]][0]),round(c[1],1),round(float(c[3]),4)) for c in ps[:5]])
    print(time.time()-t0)
E
executed/omelyusik-2026/.venv/bin/python $TMPDIR/dev.py; date -u
```

```
load 16.086296319961548
inc 17 38 corr/inc ratio mean 2.8224560854202867 by subj {'P1': np.float64(4.089258796758798), 'P6': np.float64(2.5409443717895073)}
LMTG inc [30, 19, 26, 28, 30, 34, 10, 8, 4, 10, 10, 6, 6, 12, 14]
0 (400, 600) -[4500-4900], -[4900-5300] [(-1, 4900, 11.2, 0.0414), (-1, 4500, 11.0, 0.0428), (-1, 900, 9.2, 0.0646), (-1, 5900, 9.2, 0.0653), (-1, 1300, 8.1, 0.0837)]
0 (200, 800) +[3400-3900] [(1, 3400, 11.8, 0.0317), (1, 400, 7.8, 0.089), (-1, 4900, 7.0, 0.1192), (-1, 4500, 6.7, 0.1332), (-1, 6000, 5.5, 0.1656)]
0.8603172302246094
1000 (400, 600) -[900-1700], -[2300-2900], -[4500-4900], -[4900-5300] [(-1, 900, 22.3, 0.0088), (-1, 2300, 15.5, 0.0237), (-1, 4900, 12.3, 0.0385), (-1, 4500, 11.1, 0.0477), (-1, 100, 8.3, 0.0824)]
1000 (200, 800) +[3300-3900] [(1, 3300, 15.1, 0.016), (-1, 4900, 8.8, 0.0669), (-1, 4500, 5.7, 0.1558), (1, 400, 5.4, 0.1644), (1, 2100, 5.4, 0.1664)]
1.7090532779693604
2000 (400, 600) -[800-1900], -[2300-2900], -[4900-5400] [(-1, 800, 30.6, 0.0032), (-1, 2300, 17.3, 0.0157), (-1, 4900, 16.7, 0.0177), (-1, 4500, 11.0, 0.053), (-1, 6000, 7.6, 0.1086)]
2000 (200, 800) -[1000-1500], -[4900-5300] [(-1, 1000, 11.3, 0.0413), (-1, 4900, 10.9, 0.0442), (1, 3500, 7.8, 0.094), (-1, 4500, 7.5, 0.1006), (-1, 2300, 7.3, 0.111)]
2.5624046325683594
3000 (400, 600) -[800-2000], -[2300-2900], -[4500-4900], -[4900-5300], -[5900-6300] [(-1, 800, 35.1, 0.0015), (-1, 2300, 15.0, 0.017), (-1, 4900, 13.9, 0.0206), (-1, 5900, 12.4, 0.0297), (-1, 4500, 10.1, 0.0494)]
3000 (200, 800) -[1200-1700], -[4900-5300] [(-1, 1200, 10.1, 0.0372), (-1, 4900, 10.1, 0.0374), (1, 3400, 7.9, 0.0703), (-1, 6000, 6.9, 0.1127), (1, 400, 6.1, 0.1415)]
3.4160094261169434
4000 (400, 600) -[900-1900], -[2300-2700], -[4900-5300] [(-1, 900, 26.4, 0.0007), (-1, 4900, 12.1, 0.0244), (-1, 2300, 10.7, 0.0361), (-1, 4500, 8.8, 0.0669), (1, 3400, 7.3, 0.11)]
4000 (200, 800) -[1000-1700], +[3400-3900] [(-1, 1000, 14.8, 0.0133), (1, 3400, 11.8, 0.0294), (-1, 4900, 9.2, 0.0616), (1
[... 2 more lines not kept]
```

**Agent**

Each split takes under a second, so a distribution over 100 random splits is cheap. Next, the notebook's code cells. I'll write the conclusions once I have the numbers.

**Agent calls Bash**

```bash
cat > $TMPDIR/nb_code.py <<'E'
import json,re
P='entries/omelyusik-2026/reproduce_omelyusik_2026.ipynb'
nb=json.load(open(P)); C=nb['cells']
def src(i): return ''.join(C[i]['source'])
def put(i,s): C[i]['source']=s.splitlines(keepends=True)
def r(i,a,b,n=1):
    s=src(i); assert s.count(a)==n,(i,a,s.count(a)); put(i,s.replace(a,b))
def new(kind,s,tag=None):
    c={'cell_type':kind,'metadata':{'tags':[tag]} if tag else {},'source':s.splitlines(keepends=True),'id':None}
    if kind=='code': c.update(outputs=[],execution_count=None)
    return c
ins={}
r(1,'cluster_runs, cluster_test, fix_diff,','cluster_runs, cluster_test, fine_test, fix_diff,')
# B8
put(19,src(19)+'''
gap = np.abs(np.log(tab.iloc[:, 2:].clip(lower=0.01)).sub(np.log(tab.paper), axis=0))
print("\\nthe same without the values of one group of effects at a time, closest coding and the next:")
for name, out in {"RMTG beta sub (fig4b-rmtg-beta-period)": lambda e: e.startswith("RMTG beta sub"), "raw RMTG and LMFG (figs7a-raw-rate-performance)": lambda e: " raw " in e and e.startswith("RMTG"),
                  "raw RMFG and LMTG (figs7a-rmfg-lmtg-raw-rate)": lambda e: " raw " in e and not e.startswith("RMTG"), "RMTG beta trial (figs3-trial-by-trial-glme)": lambda e: e.startswith("RMTG beta trial"),
                  "all of these": lambda e: " raw " in e or e.startswith(("RMTG beta sub", "RMTG beta trial"))}.items():
    g = gap[~tab.effect.map(out)]
    print(f"   {name}, {len(g)} values left: " + ", ".join(f"{k} {v:.2f}" for k, v in g.mean().nsmallest(3).items()))
''')
# B13
put(23,src(23)+'''
print("Reading (b), the trials kept for analysis. Reading (a), all trials performed, cannot be run: the dataset holds only kept trials (cell finding-behaviour-only-kept-trials).")
''')
r(29,'print("OUTCOME", REP if ok and chi.pvalue < 0.001 and pM[3].mean() > pU[3].mean() else NOT)',
'''test = chi.pvalue < 0.001 and pM[3].mean() > pU[3].mean()
print("values within tolerance:", bool(ok), "; test holds with Missouri higher:", bool(test), "; OUTCOME", REP if ok and test else PART if test else NOT)
print("Reading (b), the trials kept for analysis. Reading (a), all trials performed, cannot be run: the dataset holds only kept trials.")''')
# C, figs1
put(33,src(33)+'''
print("\\nWhy (a) and (c) give 0. Change of mean broadband power from fixation to stimulus 1, in units of the SD of each reading, over 85 channels")
def dist(v): return f"median {np.median(v):+.2f}, range {min(v):+.2f} to {max(v):+.2f}, |change| above 2 in {sum(abs(x) > 2 for x in v)}"
fixed = lambda c, a, b: c["broad_mean"][a:b]
print("(a) SD over all of fixation:             ", dist([(c["broad_mean"][1000:1500].mean() - fixed(c, 0, 1000).mean()) / fixed(c, 0, 1000).std() for c in cs]))
print("(a) without its first and last 50 ms:    ", dist([(c["broad_mean"][1000:1500].mean() - fixed(c, 50, 950).mean()) / fixed(c, 50, 950).std() for c in cs]))
print("(c) SD over trials:                      ", dist([(c["broad_stim"].mean() - c["broad_fix"].mean()) / c["broad_fix"].std(ddof=1) for c in cs]))
print("SD over all of fixation / SD without its first and last 50 ms:", dist([fixed(c, 0, 1000).std() / fixed(c, 50, 950).std() for c in cs]).split(", |")[0])
inner = lambda c: bool((np.abs(c["broad_mean"][1000:1500] - fixed(c, 50, 950).mean()) > 2 * fixed(c, 50, 950).std()).any())
print(f"(b) with that SD, percent of channels, PFC and MTG: {pct(inner, ('LMFG', 'RMFG')):.1f} {pct(inner, ('LMTG', 'RMTG')):.1f}")
''')
# B2: outcome per burst detection
s=src(72)
s=s.replace('match, seen = select(chans, region, recs), [], {}','match, seen, by = select(chans, region, recs), [], {}, {}')
s=s.replace('''            if kind == "bursts":
                match += hit''','''            old = by.setdefault(name, (False, False))
            by[name] = old[0] or bool(hit), old[1] or bool(sign * V["V-a"] > 0 and K["K-b"] > len(cs) / 2)
            if kind == "bursts":
                match += hit''')
s=s.replace('''    x, y = rate(cs, "beta"), rate(cs, "gamma")
    for extra''','''    if judge_n:
        print("   outcome by burst detection: " + "; ".join(f"{k} {REP if m else PART if p_ else NOT}" for k, (m, p_) in by.items()))
    x, y = rate(cs, "beta"), rate(cs, "gamma")
    for extra''')
assert 'by.setdefault' in s and 'if judge_n:' in s; put(72,s)
r(92,'(23, 2.3))','(23, 2.3), judge_n=False)'); r(92,'(8, 0.8))','(8, 0.8), judge_n=False)',2)
ins[93]=[new('markdown','''### The four Utah regions under the paper's own burst detection

The toolbox does not test the duration of runs above threshold that touch the first or last sample of a trial, and it filters with order 6. This cell shows one reading of the correlation, the same for all regions, under each way of detecting bursts.
'''),new('code','''want = {"LMFG": (-0.08, 9), "RMFG": (-0.03, 12), "RMTG": (-0.04, 24), "LMTG": (-0.01, 12)}
print("whole trial (T-a), channels of either sign (K-a), r over the significant ones (V-b)")
for region, w in want.items():
    cs = select(chans, region)
    row = []
    for kind in ("bursts", "bursts_edge", "bursts_code"):
        r, p = owm.spearman_rows(rate(cs, "beta", "correct", kind), rate(cs, "gamma", "correct", kind))
        row.append(f"{r[p < 0.05].mean():+.4f} ({int((p < 0.05).sum())})")
    print(f"{region}: paper {w[0]} ({w[1]} of {len(cs)}); main {row[0]}; toolbox edges {row[1]}; toolbox edges, order 6 {row[2]}")
''','correlation-burst-detection')]
# B1
r(123,'by_coding(rule);','''by_coding(rule)
both = {k: rule(k) for k in CODINGS}
ga, gb = [v for k, v in both.items() if k.startswith("G-a")], both["G-b, effects"]
print(f"The criterion takes the outcome G-a and G-b both give. G-a gives {sorted(set(ga))}, G-b {gb}. What holds in every coding is the period effect; the absence of a performance effect does not.")
print("OUTCOME", ga[0] if len(set(ga + [gb])) == 1 else NOT if NOT in ga + [gb] else PART)''')
# B4
put(135,src(135)+'''def clusters(x, s): return show(spans(cluster_test(x, s)[0], starts_for()))
def mismatch_report(claim, prs, nth=0):
    """The rise against fixation when phase and bursts come from different trials of the condition."""
    x, st = pbc_of(prs), starts_for()
    print("   Reference: the phase of one trial with the bursts of another trial of the same condition (10 circular shifts of the trial order)")
    for extra in SEEDS:
        rng = np.random.default_rng(seed(claim, 1 + 50 * nth + extra))
        sur = np.stack([owm.mismatched_pbc(a, b, rng) for a, b in prs])
        print(f"     seed +{extra}: F E D observed {period_means(x).mean(0).round(4).tolist()}, mismatched {period_means(sur).mean(0).round(4).tolist()}; clusters, mismatched against fixation: "
              f"{clusters(fix_diff(sur, st), seed(claim, 2 + 50 * nth + extra))}; observed less mismatched: {clusters(fix_diff(x - sur, st), seed(claim, 3 + 50 * nth + extra))}")
    n = np.stack([pbc(a, b)[1].sum(1) for a, b in prs])
    print("   mean number of burst samples per ms, summed over trials, F E D:", period_means(n).mean(0).round(2).tolist())
''')
r(136,'same += ','same += ',1)
r(136,'''print("Share of cells with''','''gap = lambda axis: np.mean([(np.abs(np.diff(owm.signal.spectrogram(c["lfp"][:20].astype(float), fs=1000, mode="phase")[2], axis=axis)) > np.pi).mean() for c in TOP[0]])
print(f"Which axis scipy's mode 'phase' unwraps: steps above 180 degrees between neighbours in frequency {100 * gap(1):.1f}%, in time {100 * gap(2):.1f}%")
print("Share of cells with''')
s=src(149); a=s.index('print("\\nReference'); b=s.index('odd = (')
put(149,s[:a]+'mismatch_report("fig5c-pbc-top-down", TOP)\n'+s[b:])
r(156,'judge([r6]','mismatch_report("figs18-pbc-by-patient", pairs(chans, "LMFG", "RMTG", ["P6"]))\njudge([r6]')
put(172,src(172)+'''
print("LMFG phase, LMTG bursts"); mismatch_report("figs10-pbc-other-rois", pairs(chans, "LMFG", "LMTG"), 1)
print("within LMTG channels"); mismatch_report("figs10-pbc-other-rois", [(c, c) for c in select(chans, "LMTG")], 2)
''')
s=src(164)
s=s.replace('extra=0, nth=0, per_pair=False):','extra=0, nth=0, per_pair=False, use=None, mismatch=False):')
s=s.replace('''    for a, b in prs:
        c, i, m = owm.balanced_pbc(a, b, rng)
''','''    for k, (a, b) in enumerate(prs):
        c, i, m = owm.balanced_pbc(a, b, rng, use=None if use is None else use[k], mismatch=mismatch)
''')
s+='''def balanced_mismatch(claim, prs, nth=0):
    """The same comparison when phase and bursts come from different trials of a part, with one value per part
    (the main test) and per pair. The parts are the same in both, and so is every count of trials and bursts."""
    print("   Reference: phase and bursts from different trials of the same part")
    for base in ((400, 600), (200, 800)):
        for e in SEEDS[:3]:
            _, _, C, I, size = balanced(claim, prs, base, e, nth)
            _, _, Cm, Im, _ = balanced(claim, prs, base, e, nth, mismatch=True)
            st, w = starts_for(), np.repeat(np.arange(len(size)), size[:, 2])
            f = lambda x: owm.window_means(less_base(x, *base), st)
            mis, obs = f(Cm) - f(Im), f(C) - f(I)
            pair = lambda d: np.stack([d[w == k].mean(0) for k in np.unique(w)])
            m = [period_means(x)[:, 2] for x in (C, I, Cm, Im)]
            print(f"     baseline {base}, seed +{e}: raw delay PBC, correct and incorrect: observed {np.nanmean(m[0]):.4f} {np.nanmean(m[1]):.4f}, mismatched {np.nanmean(m[2]):.4f} {np.nanmean(m[3]):.4f}; clusters: mismatched "
                  f"{clusters(mis, seed(claim, 60 + e + nth))}; observed less mismatched {clusters(obs - mis, seed(claim, 70 + e + nth))}; the last with one value per pair {clusters(pair(obs - mis), seed(claim, 80 + e + nth))}")
'''
put(164,s)
put(166,src(166)+'''
size = np.array([(len(owm.common(a, b, "correct")[0]), len(owm.common(a, b, "incorrect")[0])) for a, b in TOP])
ratio = size[:, 0] / size[:, 1]
print(f"whole parts per pair {(ratio // 1).mean():.2f} on average, {(ratio // 1).min():.0f} to {(ratio // 1).max():.0f}; correct over incorrect trials {ratio.mean():.2f}; the supplement gives the same mean trial numbers (80.35 and 29.3) and '~5 partitions'")
balanced_mismatch("figs9-pbc-performance", TOP)
''')
put(169,src(169)+'''
balanced_mismatch("figs9-pbc-bottom-up-performance", BOTTOM)
print("How much hangs on the split of the correct trials: 100 random splits")
held = {b: [] for b in ((400, 600), (200, 800))}
mean = []
for k in range(100):
    _, _, C, I, size = balanced("figs9-pbc-bottom-up-performance", BOTTOM, (400, 600), 10000 + 10 * k)
    for base in held:
        d = owm.window_means(less_base(C, *base), starts_for()) - owm.window_means(less_base(I, *base), starts_for())
        held[base].append(has(spans(cluster_test(d, seed("figs9-pbc-bottom-up-performance", 10001 + 10 * k))[0], starts_for()), -1, 1000, 1500))
    w = np.repeat(np.arange(len(size)), size[:, 2])
    mean.append(np.stack([(C - I)[w == q].mean(0) for q in np.unique(w)]))
print("   share of splits in which the claim holds:", {b: float(np.mean(v)) for b, v in held.items()}, "; under either baseline:", float(np.mean(np.any(list(held.values()), 0))))
mean = np.nanmean(mean, 0)
for base in held:
    _, ps, n, _ = fine_test(owm.window_means(less_base(mean, *base), starts_for()), seed("figs9-pbc-bottom-up-performance", 9000))
    print(f"   one value per pair, mean over the 100 splits, baseline {base}: p from {n} sign flips " + ", ".join(f"{'+' if c[0] > 0 else '-'}[{starts_for()[c[2]][0]}-{starts_for()[c[2]][-1] + 200}] {c[3]:.4f}" for c in ps[:4]))
''')
# B5
s=src(175)
a=s.index('def top20'); b=s.index('hit = {}')
s='''def top20(prs, by, use=None):
    """The 20% of prs with the highest delay PBC in correct trials of the pairs `by`, as positions in prs."""
    def delay(k, a, b):
        i, j = owm.common(a, b, "correct")
        u = slice(None) if use is None else use[k]
        return np.nanmean(owm.pbc_from_counts(owm.phase_counts(a["phase"][i[u]], b["bursts"]["gamma"][j[u]]))[2500:6000])
    v = np.array([delay(k, a, b) for k, (a, b) in enumerate(by)])
    return np.argsort(-v)[:round(0.2 * len(v))]
def groups(channels):
    own = {r: [(c, c) for c in select(channels, r)] for r in ("RMTG", "LMTG")}
    bottom = pairs(channels, "RMTG", "LMFG")
    return {"RMTG phase, LMFG bursts, ranked (a) by its own PBC": (bottom, bottom),
            "RMTG phase, LMFG bursts, ranked (b) by LMFG phase and RMTG bursts": (bottom, [(b, a) for a, b in bottom]),
            "within RMTG": (own["RMTG"], own["RMTG"]), "within LMTG": (own["LMTG"], own["LMTG"])}
GROUPS = groups(chans)
SETS = {k: [prs[i] for i in top20(prs, by)] for k, (prs, by) in GROUPS.items()}
'''+s[b:]
s=s.replace('name, n, per_pair=False)','name, n)')
s=s.replace('hit[name, base] = [has(x, 1, *D_) for x in r]','hit[name, base, _] = [has(x, 1, *D_) for x in r]')
a=s.index('names = list(SETS)')
s=s[:a]+'''names = list(SETS)
def verdict3(v): return NOT if v == 0 else REP if v == 3 else PART
print("subjects in Figure S11: RMTG phase and LMFG bursts 13 pairs (1 subject), within RMTG 6 channels (2 subjects), within LMTG 3 channels (1 subject)")
result = {}
for one in (False, True):
    for rank, first in (("(a)", names[0]), ("(b)", names[1])):
        for base in ((400, 600), (200, 800)):
            v = [sum(hit[s, base, one][e] for s in (first, *names[2:])) for e in range(5)]
            result[rank, base, one] = [verdict3(q) for q in v]
            print(f"{'one value per pair' if one else 'all parts pooled'}, ranking {rank}, baseline {base}: comparisons with a delay cluster, by seed {v} of 3: {result[rank, base, one]}")
print("OUTCOME under the adopted ranking (a) and baseline (400, 600):", result["(a)", (400, 600), False][0])
'''
put(175,s)
ins[175]=[new('code','''# The channels are chosen by their PBC in correct trials and then tested for PBC in correct trials. Here one random half of
# the correct trials chooses them and the other half is compared with the incorrect trials.
cid = "figs11-top-pbc-performance"
seen = {}
for e in SEEDS:
    for n, (name, (prs, by)) in enumerate(GROUPS.items()):
        rng = np.random.default_rng(seed(cid, 100 + n + e))
        order = [rng.permutation(len(owm.common(a, b, "correct")[0])) for a, b in prs]
        first, second = [o[: len(o) // 2] for o in order], [o[len(o) // 2:] for o in order]
        top = top20(prs, by, first)
        fits = [i for i in top if len(second[i]) >= len(owm.common(*prs[i], "incorrect")[0])]
        for base in ((400, 600), (200, 800)):
            for one in (False, True):
                sp, _, C, I, size = balanced(cid, [prs[i] for i in fits], base, 100 + e, n, one, [second[i] for i in fits])
                seen.setdefault((name, base, one), []).append((has(sp, 1, *D_), show([q for q in sp if q[0] > 0]), len(fits), len(top), len(C), float(np.nanmean((period_means(C) - period_means(I))[:, 2]))))
for (name, base, one), v in seen.items():
    print(f"{name}, baseline {base}, {'one value per pair' if one else 'parts pooled'}: delay cluster in {sum(q[0] for q in v)} of 5 splits; pairs used {[q[2] for q in v]} of {v[0][3]}, rows {[q[4] for q in v]}; "
          f"raw delay PBC, correct less incorrect {[round(q[5], 3) for q in v]}; clusters with correct above " + " | ".join(q[1] for q in v))
for one in (False, True):
    for rank, first in (("(a)", names[0]), ("(b)", names[1])):
        for base in ((400, 600), (200, 800)):
            v = [sum(seen[s, base, one][e][0] for s in (first, *names[2:])) for e in range(5)]
            print(f"independent selection, {'one value per pair' if one else 'parts pooled'}, ranking {rank}, baseline {base}: comparisons with a delay cluster, by split {v} of 3")
print("With 3 channels there are 8 sign flips, so with one value per channel no cluster within LMTG can pass the 0.95 quantile")
''','figs11-independent-selection'),
 new('code','''for n, (name, prs) in enumerate(SETS.items()):
    print(name); balanced_mismatch("figs11-top-pbc-performance", prs, 100 + n)
''','figs11-mismatched')]
put(178,src(178)+'''
print("mean over pairs, periods and conditions:", {n: round(float(v[..., k].mean()), 4) for k, n in enumerate(("(a)", "(b)"))}, "bits; the bars of Figure S12 lie at about 0.3 to 0.5 bits")
''')
# B12
ins[195]=[new('markdown','''## Channels whose coordinates are in the other hemisphere

Seven channels labelled RMTG have coordinates in the left hemisphere (cell `finding-electrode-locations`). The files do not say whether the label or the coordinate is wrong. This cell repeats the main analysis of every claim that uses RMTG without them.
'''),new('code','''ODD = ["P6:RMTG-57", "P6:RMTG-58", "P6:RMTG-59", "MU1:RMTG-107", "MU4:RMTG-139", "MU4:RMTG-140", "MU5:RMTG-159"]
left = [c for c in chans if c["name"] not in ODD]
U, M = select(left, "RMTG"), select(left, "RMTG", MISSOURI)
top_, bottom_ = pairs(left, "LMFG", "RMTG"), pairs(left, "RMTG", "LMFG")
st = starts_for()
def fixtest(x, claim, nth=0, base=(400, 600)): return spans(cluster_test(fix_diff(x, st, base), seed(claim, nth))[0], st)
def say(claim, text, outcome): print(f"{claim}: {text} -> {outcome}")
print(f"RMTG channels left: Utah {len(U)} of 30, Missouri {len(M)} of 12; LMFG and RMTG pairs left: Utah {len(top_)} of 66, Missouri {len(pairs(left, 'LMFG', 'RMTG', MISSOURI))} of 16\\n")
b, g = (fixtest(np.stack([c["power"][k] for c in U]), "fig3a-rmtg-power", n) for n, k in enumerate(("beta", "gamma")))
say("fig3a-rmtg-power", f"beta {show(b)}; high gamma {show(g)}", NOT if not has(g, -1, *E_) else REP if not (has(g, 0, *D_) or has(b, 0, *E_) or has(b, 0, *D_)) else PART)
b = fixtest(rate(U, "beta"), "fig3c-rmtg-beta-burst-rate"); say("fig3c-rmtg-beta-burst-rate", show(b), one_or_both(b))
v = {k: owm.trial_rates(U, k, "correct", PERIODS, "out")[:, 2].mean() for k in ("gamma", "beta")}
say("figs3-rmtg-delay-rate", f"high gamma {v['gamma']:.3f}, beta {v['beta']:.3f}", REP if abs(v["gamma"] - 0.72) <= 0.23 and abs(v["beta"] - 0.19) <= 0.1 else NOT)
for name, cs in (("fig3d-rmtg-anticorrelation", U), ("figs15c-missouri-mtg-anticorrelation, RMTG part", M)):
    for span, stop in (("T-a", T), ("T-b", 6300)):
        r, p = owm.spearman_rows(rate(cs, "beta")[:, :stop], rate(cs, "gamma")[:, :stop]); s = p < 0.05
        print(f"{name}, {span}: r {r.mean():+.4f} over all, {r[s].mean():+.4f} over significant; p < 0.05 in {int(s.sum())} of {len(cs)}, negative {int((s & (r < 0)).sum())}")
d50 = lambda band, low="incorrect": less_base(rate(U, band), 200, 800) - less_base(rate(U, band, low), 200, 800)
b = spans(cluster_test(owm.window_means(d50("beta"), starts_for(50)), seed("fig4a-rmtg-beta-performance"))[0], starts_for(50))
say("fig4a-rmtg-beta-performance", show(b), "a delay cluster" if has(b, 1, *D_) else NOT)
for claim, mode in (("fig4b-rmtg-beta-period", "sub"), ("figs7a-raw-rate-performance, RMTG part", "raw"), ("figs3-trial-by-trial-glme, RMTG part", "trial")):
    for band in ("beta", "gamma"):
        y, s = rate_cells(left, "RMTG", band, mode)
        print(f"{claim}, {band}: " + " | ".join(f"{k}: " + ", ".join(f"{t} p = {p:.4f}" for t, (F, p) in owm.glme(y, s, CODINGS[k]).items()) for k in (ADOPTED, "G-b, effects")))
        if mode == "trial" and band == "beta":
            q = tukey([y[:, i, j] for j in (0, 1) for i in (0, 1, 2)]); print(f"   Tukey, F to D in correct trials p = {q[0, 2]:.4f}; D, correct against incorrect p = {q[2, 5]:.4f}")
m = [period_means(d50("beta", low))[:, 2].mean() for low in ("incorrect", "under3")]
print(f"figs16-scales-with-number-correct, RMTG beta: {m[0]:+.5f} with fewer than 2 correct, {m[1]:+.5f} with fewer than 3")
lm = select(left, "LMFG")
print("figs8b-parallel-dynamics:", ", ".join(f"LMFG {a} with RMTG {b} r = {owm.spearman_rows(rate(lm, a).mean(0)[None], rate(U, b).mean(0)[None])[0][0]:+.3f}" for a, b in (("gamma", "beta"), ("beta", "gamma"))))
for perf in ("correct", "incorrect"):
    f, t, _ = owm.dpli(*top_[0], perf, True); keep_ = (f > 10) & (f < 40)
    x = np.stack([owm.dpli(a, b, perf, True)[2] for a, b in top_])[:, keep_]
    x = x - x[:, :, 1:4].mean(2, keepdims=True)
    print(f"fig5a-dpli-{perf}, wrapped: {len(cluster_test(x, seed('fig5a-dpli-' + perf))[0])} clusters")
x = {"top": pbc_of(top_), "bottom": pbc_of(bottom_)}
m = period_means(x["top"]); say("fig5b-pbc-delay-raw", f"F E D {m.mean(0).round(4).tolist()}, Tukey F-D p = {tukey(m.T)[0, 2]:.1e}", REP if tukey(m.T)[0, 2] < 0.05 else NOT)
b = fixtest(x["top"], "fig5c-pbc-top-down"); say("fig5c-pbc-top-down", show(b), one_or_both(b))
b = fixtest(x["bottom"], "fig5c-pbc-bottom-up"); say("fig5c-pbc-bottom-up", show(b), NOT if has(b, 0, *E_) or has(b, 0, *D_) else REP)
b = fixtest(x["top"][[a["rec"] == "P6" for a, _ in top_]], "figs18-pbc-by-patient"); say("figs18-pbc-by-patient, P6", show(b), PART if has(b, 1, *E_) or has(b, 1, *D_) else NOT)
share = []
for name, prs in (("LMFG phase, RMTG bursts", top_), ("RMTG phase, LMFG bursts", bottom_)):
    n = np.stack([pbc(a, b)[1][3000:5500].sum(0) for a, b in prs])
    s = np.array([rayleightest(np.deg2rad(np.repeat(np.arange(-180, 180, 20), v.astype(int)))) for v in n]) < 0.05 / (len(prs) * 4500)
    share.append(100 * s.mean()); dens = (n[s] / n[s].sum(1, keepdims=True)).mean(0)
    print(f"fig5d, {name}: {int(s.sum())} of {len(prs)} pairs non-uniform with the code's correction; two highest bins {np.arange(-180, 180, 20)[np.argsort(-dens)[:2]].tolist()}")
print(f"fig5d-nonuniform-pairs, mean of the two directions {np.mean(share):.1f}%")
for claim, prs, want in (("figs9-pbc-performance", top_, (1, *D_)), ("figs9-pbc-bottom-up-performance", bottom_, (-1, 1000, 1500))):
    for base in ((400, 600), (200, 800)):
        sp = [balanced(claim, prs, base, e)[0] for e in SEEDS]
        print(f"{claim}, baseline {base}: {show(sp[0])}; the claim holds under {sum(has(q, *want) for q in sp)} of 5 seeds, own seed {has(sp[0], *want)}")
o = {}
for n, (name, (prs, by)) in enumerate(groups(left).items()):
    for base in ((400, 600), (200, 800)): o[name, base] = has(balanced("figs11-top-pbc-performance", [prs[i] for i in top20(prs, by)], base, 0, n)[0], 1, *D_)
print("figs11-top-pbc-performance, delay cluster with correct above incorrect:", {f"{k[0]}, {k[1]}": bool(q) for k, q in o.items()})
keep66 = [b["name"] not in ODD for _, b in TOP]
for k, name in enumerate(("(a)", "(b)")):
    e = owm.glme(v_mi[keep66][..., k], [a["subject"] for a, _ in top_], CODE4[ADOPTED]); print(f"figs12-mutual-information, estimator {name}, adopted coding: " + ", ".join(f"{t} p = {p:.3f}" for t, (F, p) in e.items()))
ppl_ = {p: less_base(np.stack([owm.ppl(a, b, p) for a, b in top_]), 100, 900) for p in ("correct", "incorrect")}
b, g = fixtest(ppl_["correct"], "figs13-ppl-frontotemporal"), spans(cluster_test(owm.window_means(ppl_["correct"] - ppl_["incorrect"], st), seed("figs13-ppl-frontotemporal", 1))[0], st)
say("figs13-ppl-frontotemporal", f"correct {show(b)}; correct less incorrect {show(g)}", [NOT, PART, REP][has(b, -1, 4500, 6500) + has(g, -1, *D_)])
prs = [(a, b) for a, b in pairs(left, "RMTG", "RMTG") if a is not b]
b = fixtest(less_base(np.stack([owm.ppl(a, b) for a, b in prs]), 100, 900), "figs13-plv-rmtg"); say("figs13-plv-rmtg", f"{len(prs)} ordered pairs, {show(b)}", one_or_both(b))
b = fixtest(rate(M, "beta"), "figs14c-missouri-burst-rates", 1); say("figs14c-missouri-burst-rates, RMTG part", show(b), NOT if has(b, 0, *D_) else REP)
m = [rate(q, "beta")[:, 2500:6000].mean() for q in (U, M)]; say("figs14c-rmtg-beta-rate-cohorts", f"delay, Utah {m[0]:.4f}, Missouri {m[1]:.4f}", REP if all(abs(q - 0.04) <= 0.005 for q in m) else NOT)
print("figs14e-missouri-pbc: no pair is left, as all four RMTG channels of MU1, MU4 and MU5 have coordinates on the left")
''','opposite-hemisphere')]
r(178,'v = np.array([[[owm','v = v_mi = np.array([[[owm')
import uuid
out=[]
for i,c in enumerate(C):
    out.append(c)
    for n in ins.get(i,[]):
        if 'id' in C[0]: n['id']=uuid.uuid5(uuid.NAMESPACE_URL,'omelyusik'+''.join(n['source'])[:200]).hex[:8]
        else: n.pop('id',None)
        out.append(n)
nb['cells']=out
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
E
git show HEAD:entries/omelyusik-2026/reproduce_omelyusik_2026.ipynb > entries/omelyusik-2026/reproduce_omelyusik_2026.ipynb
python3 $TMPDIR/nb_code.py && git diff --stat && cat > $TMPDIR/part.py <<'E'
# run setup cells plus those whose tag matches argv, as a script
import json,sys,re,time
sys.path.insert(0,'entries/omelyusik-2026')
import matplotlib; matplotlib.use('Agg')
nb=json.load(open('entries/omelyusik-2026/reproduce_omelyusik_2026.ipynb'))
pat=re.compile(sys.argv[1]); SETUP=('def against_fixation','def anticorrelation','def against_incorrect','def pbc_of','def balanced(')
g={'__name__':'nb'}
for c in nb['cells']:
    s=''.join(c['source']); t=' '.join(c['metadata'].get('tags',[]))
    if c['cell_type']!='code': continue
    first='owm.load_all' in s
    if first or (not t and any(k in s for k in SETUP)) or pat.search(t):
        t0=time.time(); print('=====',t,flush=True)
        exec(compile(s,t or 'setup','exec'),g); print(f'   [{time.time()-t0:.0f}s]',flush=True)
E
PY=executed/omelyusik-2026/.venv/bin/python
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
( $PY $TMPDIR/part.py 'glme-coding|fig1b|figs14a|figs1-b|anticorr|correlation-b|fig4b-rmtg|fig3c|figs7bc|behav' > $TMPDIR/o1.txt 2>&1 &
 $PY $TMPDIR/part.py 'dpli-phase|fig5c-pbc-top|figs18|figs10|figs9' > $TMPDIR/o2.txt 2>&1 &
 $PY $TMPDIR/part.py 'dpli-phase|figs11|figs12|opposite' > $TMPDIR/o3.txt 2>&1 & wait )
tail -4 $TMPDIR/o?.txt; grep '^   \[' $TMPDIR/o?.txt; date -u
```

```
entries/omelyusik-2026/owm.py                      |  47 ++-
 .../omelyusik-2026/reproduce_omelyusik_2026.ipynb  | 345 ++++++++++++++++++---
 2 files changed, 341 insertions(+), 51 deletions(-)
error: unexpected argument '-4' found

  tip: to pass '-4' as a value, use '-- -4'

Usage: tail [OPTION]... [FILE]...

For more information, try '--help'.
/tmp/claude-1001/o1.txt:   [58s]
/tmp/claude-1001/o2.txt:   [57s]
/tmp/claude-1001/o2.txt:   [0s]
/tmp/claude-1001/o2.txt:   [0s]
/tmp/claude-1001/o2.txt:   [0s]
/tmp/claude-1001/o3.txt:   [57s]
/tmp/claude-1001/o3.txt:   [0s]
/tmp/claude-1001/o3.txt:   [0s]
/tmp/claude-1001/o3.txt:   [0s]
Tue Dec 29 14:56:38 UTC 2026
```

**Agent calls Bash**

```bash
for i in 1 2 3; do echo "#### $i"; tail -n 25 $TMPDIR/o$i.txt | cut -c1-400; done
```

```
#### 1
===== 
143 channels of 14 recordings from ds006136 snapshot 1.0.1, 57 s
   [58s]
===== finding-behaviour-only-kept-trials
Traceback (most recent call last):
  File "/tmp/claude-1001/part.py", line 14, in <module>
    exec(compile(s,t or 'setup','exec'),g); print(f'   [{time.time()-t0:.0f}s]',flush=True)
    ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "finding-behaviour-only-kept-trials", line 1, in <module>
NameError: name 'tU' is not defined
#### 2
===== 
143 channels of 14 recordings from ds006136 snapshot 1.0.1, 55 s
   [57s]
===== 
   [0s]
===== 
   [0s]
===== 
[... 29 more lines not kept]
```

**Agent**

Two string joins in my edit were missing a newline. For faster iterations I'll syntax-check every cell first, load the data once, and fork the groups in parallel from that copy.

**Agent calls Bash**

```bash
sed -i "s/put(135,src(135)+'''def clusters/put(135,src(135)+'''\ndef clusters/; s/^s+='''def balanced_mismatch/s+='''\ndef balanced_mismatch/" $TMPDIR/nb_code.py
git show HEAD:entries/omelyusik-2026/reproduce_omelyusik_2026.ipynb > entries/omelyusik-2026/reproduce_omelyusik_2026.ipynb
python3 $TMPDIR/nb_code.py
cat > $TMPDIR/part.py <<'E'
import json,sys,re,time,os
sys.path.insert(0,'entries/omelyusik-2026')
import matplotlib; matplotlib.use('Agg')
nb=json.load(open('entries/omelyusik-2026/reproduce_omelyusik_2026.ipynb'))
SETUP=('def against_fixation','def anticorrelation','def against_incorrect','def pbc_of','def balanced(')
cells=[(''.join(c['source']),' '.join(c['metadata'].get('tags',[]))) for c in nb['cells'] if c['cell_type']=='code']
for s,t in cells: compile(s,t or 'setup','exec')
g={'__name__':'nb'}
exec(cells[0][0],g); exec(next(s for s,t in cells if 'tU, clashU' in s).split('rows, dup')[0],g)
for s,t in cells[1:]:
    if not t and any(k in s for k in SETUP): exec(s,g)
kids=[]
for n,pat in enumerate(sys.argv[1:],1):
    pid=os.fork()
    if pid==0:
        f=open(f"{os.environ['TMPDIR']}/o{n}.txt",'w'); os.dup2(f.fileno(),1); os.dup2(f.fileno(),2)
        for s,t in cells:
            if t and re.search(pat,t):
                t0=time.time(); print('=====',t,flush=True)
                try: exec(compile(s,t,'exec'),g)
                except Exception:
                    import traceback; traceback.print_exc()
                print(f'   [{time.time()-t0:.0f}s]',flush=True)
        sys.stdout.flush(); os._exit(0)
    kids.append(pid)
for k in kids: os.waitpid(k,0)
E
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
time executed/omelyusik-2026/.venv/bin/python $TMPDIR/part.py 'glme-coding|claim:fig1b|figs14a|figs1-b|anticorr|rmfg-positive|correlation-b|fig4b-rmtg|fig3c|figs7bc|figs6c|dpli-phase' 'fig5c-pbc-top|figs18|figs10|figs9-pbc-perf' 'figs9-pbc-bottom|figs12' 'figs11'
grep -c Traceback $TMPDIR/o?.txt; grep '^   \[\|^=====' $TMPDIR/o?.txt | paste - - | cut -c20-; date -u
```

```
143 channels of 14 recordings from ds006136 snapshot 1.0.1, 21 s
trials with different items on two channels: Utah 0 Missouri 0

real	2m55.952s
user	7m21.350s
sys	0m6.800s
/tmp/claude-1001/o1.txt:0
/tmp/claude-1001/o2.txt:0
/tmp/claude-1001/o3.txt:0
/tmp/claude-1001/o4.txt:0
.txt:===== glme-coding	/tmp/claude-1001/o1.txt:   [1s]
.txt:===== claim:fig1b-performance	/tmp/claude-1001/o1.txt:   [0s]
.txt:===== claim:figs14a-missouri-performance	/tmp/claude-1001/o1.txt:   [0s]
.txt:===== claim:figs1-broadband-modulated	/tmp/claude-1001/o1.txt:   [0s]
.txt:===== claim:fig3c-rmtg-beta-burst-rate	/tmp/claude-1001/o1.txt:   [0s]
.txt:===== claim:figs6c-lmtg-beta-late-delay	/tmp/claude-1001/o1.txt:   [0s]
.txt:===== claim:fig2d-lmfg-anticorrelation	/tmp/claude-1001/o1.txt:   [3s]
.txt:===== claim:figs4d-rmfg-anticorrelation	/tmp/claude-1001/o1.txt:   [3s]
.txt:===== claim:fig3d-rmtg-anticorrelation	/tmp/claude-1001/o1.txt:   [7s]
.txt:===== claim:figs6d-lmtg-anticorrelation	/tmp/claude-1001/o1.txt:   [3s]
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/nb_code.py'; s=open(p).read()
a=s.index("held = {b: [] for b in"); b=s.index('print("   share of splits in which')
s=s[:a]+'''BASES = ((400, 600), (200, 800))
def one_split(k):
    _, _, C, I, size = balanced("figs9-pbc-bottom-up-performance", BOTTOM, (400, 600), 10000 + 10 * k)
    d = [owm.window_means(less_base(C, *b), starts_for()) - owm.window_means(less_base(I, *b), starts_for()) for b in BASES]
    w = np.repeat(np.arange(len(size)), size[:, 2])
    return ([has(spans(cluster_test(x, seed("figs9-pbc-bottom-up-performance", 10001 + 10 * k))[0], starts_for()), -1, 1000, 1500) for x in d],
            np.stack([(C - I)[w == q].mean(0) for q in np.unique(w)]))
with multiprocessing.get_context("fork").Pool(4) as pool:
    splits = pool.map(one_split, range(100))
held = {b: [v[0][n] for v in splits] for n, b in enumerate(BASES)}
'''+s[b:].replace("mean = np.nanmean(mean, 0)\n","mean = np.nanmean([v[1] for v in splits], 0)\n",1)
s=s.replace("ins={}\n","ins={}\nr(1,'import json\\n','import json\\nimport multiprocessing\\n')\n",1)
open(p,'w').write(s)
E
git show HEAD:entries/omelyusik-2026/reproduce_omelyusik_2026.ipynb > entries/omelyusik-2026/reproduce_omelyusik_2026.ipynb
python3 $TMPDIR/nb_code.py
cp $TMPDIR/o1.txt $TMPDIR/r1o.txt; cp $TMPDIR/o2.txt $TMPDIR/r2o.txt; cp $TMPDIR/o4.txt $TMPDIR/r4o.txt; cp $TMPDIR/o3.txt $TMPDIR/r3o.txt
time executed/omelyusik-2026/.venv/bin/python $TMPDIR/part.py 'fig5c-pbc-top-down|glme-coding' 'figs11-top|figs12|opposite' 2>&1 | tail -n 3
cat $TMPDIR/o2.txt | sed -n '/opposite/,$p' | cut -c1-900
```

**Agent calls Bash**

```bash
cd $TMPDIR; grep -v "seed +[1-4]000: gamma shifted" r1o.txt | cut -c1-1100
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat r2o.txt r3o.txt | cut -c1-1100
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat r4o.txt | cut -c1-1300
```

```
143 channels of 14 recordings from ds006136 snapshot 1.0.1, 21 s
trials with different items on two channels: Utah 0 Missouri 0

real	1m0.477s
user	2m28.135s
sys	0m6.680s
===== opposite-hemisphere
RMTG channels left: Utah 27 of 30, Missouri 8 of 12; LMFG and RMTG pairs left: Utah 48 of 66, Missouri 0 of 16

fig3a-rmtg-power: beta none; high gamma none -> not reproduced
fig3c-rmtg-beta-burst-rate: +[3500-6300] -> partially reproduced
figs3-rmtg-delay-rate: high gamma 0.738, beta 0.200 -> reproduced
fig3d-rmtg-anticorrelation, T-a: r -0.0296 over all, -0.0368 over significant; p < 0.05 in 21 of 27, negative 13
fig3d-rmtg-anticorrelation, T-b: r -0.0377 over all, -0.0467 over significant; p < 0.05 in 22 of 27, negative 15
figs15c-missouri-mtg-anticorrelation, RMTG part, T-a: r -0.0201 over all, -0.0420 over significant; p < 0.05 in 4 of 8, negative 3
figs15c-missouri-mtg-anticorrelation, RMTG part, T-b: r -0.0291 over all, -0.0411 over significant; p < 0.05 in 6 of 8, negative 5
fig4a-rmtg-beta-performance: none -> not reproduced
fig4b-rmtg-beta-period, beta: G-a, ref F incorrect: period p = 0.0617, performance p = 0.8409, interaction p = 0.3489 | G-b, effects: period p = 0.0000, performance p = 0.0284, interaction p = 0.3489
fig4b-rmtg-beta-period, gamma: G-a, ref F incorrect: period p = 0.3377, performance p = 0.5606, interaction p = 0.9006 | G-b, effects: period p = 0.2486, performance p = 0.0996, interaction p = 0.9006
figs7a-raw-rate-performance, RMTG part, beta: G-a, ref F incorrect: period p = 0.1705, performance p = 0.0107, interaction p = 0.5137 | G-b, effects: period p = 0.0009, performance p = 0.0000, interaction p = 0.5137
[... 28 more lines not kept]
```

```
143 channels of 14 recordings from ds006136 snapshot 1.0.1, 21 s
trials with different items on two channels: Utah 0 Missouri 0
===== glme-coding
                      effect  paper  F correct  F incorrect  E correct  E incorrect  D correct  D incorrect  G-b, effects
        RMTG beta sub period   3.47      10.23         3.10      10.23         3.10      10.23         3.10         12.30
  RMTG gamma raw performance   5.01       4.77         4.77       4.54         4.54       6.70         6.70         15.88
   RMTG beta raw performance   7.02       6.34         6.34      12.34        12.34      16.81        16.81         34.22
   RMFG beta raw performance   7.53       7.25         7.25       7.22         7.22       3.05         3.05         16.93
       LMTG gamma raw period   5.36       0.33         5.33       0.33         5.33       0.33         5.33          2.69
        LMTG beta raw period   3.35       0.54         2.47       0.54         2.47       0.54         2.47          2.57
       LMTG gamma sub period   6.05       0.28         4.64       0.28         4.64       0.28         4.64          2.34
  LMTG gamma sub interaction   3.76       2.57         2.57       2.57         2.57       2.57         2.57          2.57
        LMTG beta sub period   3.40       0.60         2.71       0.60         2.71       0.60         2.71          2.82
      LMFG beta trial period   3.15       0.17         4.39       0.17         4.39       0.17         4.39          1.46
 LMFG beta trial interaction   3.47       3.09         3.09       3.09         3.09       3.09         3.09          3.09
 RMFG beta trial performance   9.25       6.26         6.26       5.73         5.73       3.74         3.74         15.54
      RMTG beta trial period   3.72      11.34         3.10      11.34         3.10      11.34         3.10         13.13
 RMTG beta trial performance   6.57       3.73         3.73       9.53         9.53      17.84        17.84         28.46
RMTG gamma trial perform
[... 285 more lines not kept]
```

```
143 channels of 14 recordings from ds006136 snapshot 1.0.1, 21 s
trials with different items on two channels: Utah 0 Missouri 0
===== claim:fig5c-pbc-top-down
-- LMFG phase, RMTG bursts
   n = 66; threshold on summed |t| 10.7; largest clusters before the threshold: +[4000-6300] 81.0, +[2000-3900] 60.3, +[1300-1900] 13.9
   windows with nan 0 of 4026
   p of the largest clusters from random 10000 sign flips: +[4000-6300] 0.0001, +[2000-3900] 0.0001, +[1300-1900] 0.0223
   main (N-a, q 0.95)           +[1300-1900], +[2000-3900], +[4000-6300]
   N-a, q 0.975                 +[2000-3900], +[4000-6300]
   N-a, windows to 6498 ms      +[1300-1900], +[2000-3900], +[4000-6400]
   N-b, q 0.95                  +[1300-1900], +[2000-3900], +[4000-6300]
   N-b, q 0.975                 +[1300-1900], +[2000-3900], +[4000-6300]
   toolbox edges                +[1300-1900], +[2000-3900], +[4000-6300]
   toolbox edges, order 6       +[1300-1900], +[2000-3300], +[3400-4000], +[4000-6300]
   N-a, finer null              +[1300-1900], +[2000-3900], +[4000-6300]
   main, seeds +1000 to +4000   +[1300-1900], +[2000-3900], +[4000-6300] | +[1300-1900], +[2000-3900], +[4000-6300] | +[1300-1900], +[2000-3900], +[4000-6300] | +[1300-1900], +[2000-3900], +[4000-6300]
   PBC less baseline, x1000, mean over F E D: all -1.152±0.77 +6.333±1.4 +11.49±2; P1 (n=12) +1.425 +3.779 +1.069; P6 (n=54) -1.725 +6.901 +13.81
   outcome by variant: main (N-a, q 0.95): reproduced; N-a, finer null: reproduced; N-a, q 0.975: reproduced; N-a, windows to 6498 ms: reproduced; N-b, q 0.95: reproduced; N-b, q 0.975: reproduced; toolbox edges: reproduced; toolbox edges, order 6: reproduced; seed +1000: reproduced; seed +2000: reproduced; seed +3000: reproduced; seed +4000: reproduced
   OUTCOME reproduced; the five seeds agree
   Reference: the phase of one trial with the bursts of another trial of the same condition (10 circular shifts of the trial order)
[... 183 more lines not kept]
```

```
143 channels of 14 recordings from ds006136 snapshot 1.0.1, 21 s
trials with different items on two channels: Utah 0 Missouri 0
===== claim:figs11-top-pbc-performance
-- RMTG phase, LMFG bursts, ranked (a) by its own PBC: 13 pairs or channels; correct trials 64.1, incorrect 25.2, parts 2.15 on average, 28 in all; none left out: True
   raw PBC F E D: correct [0.0705, 0.1074, 0.0992], incorrect [0.0735, 0.0777, 0.0551]; Tukey, delay, correct against incorrect p = 1.8e-04 (28 rows without gaps)
   baseline (400, 600), all parts pooled: -[100-500], -[1200-1700], +[1600-2400], +[3400-3900], +[4200-4800], +[5300-5700] | N-b -[100-500], -[1200-1700], +[1600-2400], +[3400-3900], +[4200-4800], +[5300-5700]
      seeds +1000 to +4000: -[100-500], -[1200-1700], +[1700-2400], +[3400-3800], +[4200-4700] | -[100-500], -[1300-1700], +[1700-2400], +[3400-3800], +[4200-4700] | -[100-500], -[1300-1700], +[1600-2400], +[3400-3800], +[4200-4700] | -[100-500], +[1700-2400], +[3400-3900], +[3900-4800]
   baseline (400, 600), one value per pair: -[100-500], +[1600-2400], +[3300-3800], +[4200-4700], +[5100-5800] | N-b -[100-500], -[1300-1700], +[1600-2400], +[3300-3800], +[4200-4700], +[5100-5800]
      seeds +1000 to +4000: -[100-500], -[1300-1700], +[3400-3800], +[4200-4700] | -[1300-1700], +[1700-2400], +[3400-3800], +[4200-4700] | -[100-500], +[1600-2400], +[3400-3900], +[4200-4700] | +[1600-2400], +[3400-3900], +[4200-5000], +[5300-6000]
   baseline (200, 800), all parts pooled: -[100-500], +[400-900], +[1600-2400], +[3300-5000], +[5100-5800] | N-b -[100-500], +[400-900], +[900-1300], -[1300-1600], +[1600-2400], +[3300-5000], +[5100-5800]
      seeds +1000 to +4000: -[100-500], +[400-900], +[900-1300], +[1600-2400], +[3300-5000], +[5300-5800] | -[100-500], +[400-900], +[1600-2400], +[3300-5000], +[5300-5800] | -[100-500], +[400-900], +[1600-2400], +[3300-5000], +[5100-5800] | -[100-500], +[400-900], +[1600-2400], +[3300-5000], +[5100-5800]
   baseline (200, 800), one value per pair: 
[... 108 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/nb_code.py'; s=open(p).read()
s=s.replace('"raw RMTG and LMFG (figs7a-raw-rate-performance)"','"raw RMTG (figs7a-raw-rate-performance)"')
text = r"""
# ---- text
def app(i,t): put(i,src(i).rstrip()+' '+t)
app(17,"The draws of a permutation test also matter for clusters near the threshold. Each test therefore also gives p values from a finer null N-a, with all 2^n sign flips where there are 15 pairs or fewer and 10,000 random ones otherwise (row `N-a, finer null`). The outcome stays the one of the criterion's 1000 permutations under the claim's own seed.")
app(20,"Leaving out the values that belong to any one of the tested claims, or to all of them, keeps the same coding closest (0.20 to 0.28), with encoding and incorrect level with it (0.25) in one case. Encoding and incorrect gives the same outcomes. The printed F values can choose here because the paper's own script leaves the reference levels to its input. For the phase lag of Figure 5a the choice goes the other way, against the reading that gives the paper's result, because there the paper cites a definition that settles it.")
app(24,"Reading (a), all trials performed, cannot be run on this dataset.")
app(30,"Only the trials kept for analysis can be counted.")
r(34,"What stays open is the rule","The filter's transients at the start and end of the trial do not explain the zeros. The change of mean power from fixation to stimulus 1 is small against the SD over time (median -0.16 SD, largest 1.22), and leaving the first and last 50 ms out of the SD brings one of 85 channels above 2 SD. What stays open is the rule")
r(60,"Under N-b both are significant.","With 10,000 permutations the encoding cluster has p = 0.0535, so it lies on the border and the finer test gives the outcome of the claim's own seed. Under N-b both are significant.")
app(60,"The verifier would call this reproduced, by the majority of seeds. The protocol takes the claim's own seed.")
r(66,"with any variant or seed.","with any variant or seed (p = 0.083 over all 32768 sign flips).")
r(75,"so the paper's numbers come from its code's burst detection.","so the outcome depends on how bursts cut by the edge of a trial are treated, and with the paper's own burst detection the claim is reproduced. The Methods ask for at least 3 cycles of every burst, which is the main result here.")
r(78,"the variants with the toolbox's edge rule do (r = -0.0261 or -0.0253, 11 channels).","the variants with the toolbox's edge rule do (r = -0.0261 or -0.0253, 11 channels). The outcome therefore depends on how bursts cut by the edge of a trial are treated, and with the paper's own burst detection the claim is reproduced.")
app(78,"The data do not show an anticorrelation in RMFG beyond what slow drifts give.")
app(81,"The match holds under all three ways of detecting bursts.")
r(87,"still outside tolerance in every reading.","still outside tolerance in every reading, but over the whole trial 6 of 11 channels are negative and the claim would be partially reproduced. The outcome therefore depends on how bursts cut by the edge of a trial are treated.")
r(87,"Time shifts give a mean r as low in 17 to 30% of cases over the five seeds.","With one rate shifted in time, 74 to 77% of channels have p < 0.05, and the mean r is as low as observed in 17 to 30% of shifts over the five seeds.")
r(90,"Time shifts give a mean r as high in 10 to 12% of cases over the five seeds.","With one rate shifted in time, 77 to 79% of channels have p < 0.05, and the mean r is as high as observed in 10 to 12% of shifts over the five seeds.")
r(93,"Time shifts give averages as low in 15 to 24% (LMTG) and 28 to 41% (RMTG) of cases over the five seeds.","With one rate shifted in time, 75 or 76% (LMTG) and 78 to 80% (RMTG) of channels have p < 0.05, and the averages are as low as observed in 15 to 24% and 28 to 41% of shifts over the five seeds.")
r(113,"Under the five seeds the outcome","Over all 32768 sign flips the first cluster has p = 0.034 and the next two 0.090 and 0.134, which gives the same outcome. Under the five seeds the outcome")
put(124,"**Result: partially reproduced.** The effect of period on the RMTG beta rate holds in every coding (F = 3.10, p = 0.048 with fixation and incorrect as the references; paper 3.47), and the interaction (p = 0.357) and the high gamma terms (p = 0.188 to 0.949) are not significant in any. The absence of an effect of performance on beta does not hold in every coding. It holds in four of the six reference codings (p = 0.170 to 0.911) and fails with delay as the reference (p = 0.035) and with effects coding (p = 0.038). The criterion takes the outcome that G-a and G-b both give. G-b gives partially reproduced, so the claim is not reproduced in full, although the coding closest to the paper's printed F values would give reproduced.")
r(137,"which unwraps them over time, and compares","which unwraps them over frequency (steps above 180 degrees remain between neighbours in time, in 87.0% of cells, and not in frequency), and compares")
app(137,"A comment in the paper's code calls the phase \"without unwrapping\", so the unwrapping looks unintended.") if False else None
r(140,"and the claim would be reproduced. All five seeds","and the claim would be reproduced. The paper's code thus does give the paper's result, and this outcome rests entirely on wrapping the difference. All five seeds")
r(143,"and the claim would be reproduced. All five seeds","and the claim would be reproduced. The paper's code thus does give the paper's result, and this outcome rests entirely on wrapping the difference. All five seeds")
app(147,"The rise is as large with phase and bursts from different trials, so it is not evidence of coupling within trials.")
r(153,"This","This") if "This " in src(153) else None
app(157,"The rise in P6 is as large when phase and bursts come from different trials (0.0109, 0.0183 and 0.0273 in fixation, encoding and delay, against 0.0111, 0.0197 and 0.0266 observed), and observed less mismatched PBC has no cluster under any seed, so it is not evidence of coupling within trials.")
app(167,"The difference is not evidence of coupling within trials. When phase and bursts are paired from different trials of the same part, which keeps the number of trials and bursts, delay PBC is as different (0.0794 against 0.0406), clusters in the delay remain under each of three seeds and both baselines, and observed less mismatched PBC has no cluster. A lower RMTG high gamma burst rate in correct trials (figs7a-raw-rate-performance) would raise PBC in this way, as the measure is biased upward with few bursts. There are 2.36 whole parts per pair (2 to 4), where the supplement says about 5 for the same mean numbers of trials (80.35 and 29.3).")
put(170,"**Result: not reproduced.** Under the claim's own seed no cluster with incorrect above correct has a window in 1000 to 1500 ms, with either baseline; the clusters of that sign are at 4500 to 5300 ms. The outcome is the one of that seed, as the protocol asks, and it is not typical. Under the other four seeds the claim holds with the first baseline (for example -[900-1700] at seed +1000), and under three of them with the second. Over 100 random splits of the correct trials it holds in 93% with the first baseline and in 27% with the second. With one value per pair it holds under none of the five seeds, but with each pair's value averaged over the 100 splits, which removes the split's noise, the cluster at 900 to 1800 ms has p = 0.011 with the first baseline (none near that time with the second). The data therefore favour the claim when the baseline is 400 to 600 ms, and the verifier would call it reproduced and fragile. The mismatched trials show the same early clusters, so the difference is not evidence of coupling within trials.")
put(173,"**Result: reproduced.** PBC rises above fixation briefly in the delay for LMFG phase and LMTG bursts (+[2500-3100], p = 0.008; every variant and seed) and, under the claim's own seed, within LMTG channels (+[2800-3200], summed |t| 9.0 against 8.1). The second part is weak. It is significant under none of the other four seeds, so the outcome is reproduced once and partially reproduced four times, and over all 32768 sign flips it has p = 0.058. The outcome is the one of the claim's own seed, as the protocol asks; the exact test, like the verifier, gives partially reproduced. The first part comes from P3 (delay +12.9 x 1000, P1 +0.1). With phase and bursts from different trials neither set has a cluster against fixation, but observed less mismatched PBC has none either (delay 0.0149 against 0.0143 to 0.0145 between the regions, and 0.0161 against 0.0163 to 0.0167 within LMTG), so coupling within trials is not shown.")
put(176,"**Result: partially reproduced.** With the adopted choices, two of the three comparisons have a delay cluster with correct above incorrect, RMTG phase with LMFG bursts (13 pairs, all P6; for example +[4200-4800]) and within LMTG (3 channels; +[3100-4400]). Within RMTG (6 channels) there is none. With a baseline of 200 to 800 ms all three have one, and the claim would be reproduced. With the pairs ranked by the other direction, as the figure's legend says, RMTG phase with LMFG bursts has none in the delay under any seed. Each reading gives the same outcome under all five seeds. Three checks weaken what holds. First, the channels are chosen for high PBC in the correct trials that are then tested. When one half of the correct trials chooses them and the other half is tested, with the adopted choices the first comparison holds in 2 of 5 splits and the other two in none, though half the trials also give less power. Second, with one value per pair or channel only the first comparison holds. The 30 rows within LMTG come from 3 channels, whose 8 sign flips cannot reach p < 0.05. Third, with phase and bursts from different trials the clusters with correct above incorrect mostly remain. The selected channels are also not those of Figure S11, which has 2 subjects within RMTG and 1 within LMTG, against 3 and 2 here. Which ranking and which baseline were used is a question for the paper's authors.")
put(179,"**Result: reproduced.** Under the adopted coding no term is significant with either estimator (smallest p 0.215 with probabilities over samples and 0.058, the interaction, with probabilities over bursts). This is weak support, as it depends on the coding. The absence holds in 6 of the 9 codings with the first estimator and in 2 of 9 with the second. With effects coding performance has an effect with both (p = 0.0009 and 0.0001), with lower mutual information in correct trials. Neither estimator is the paper's. The means are 0.005 and 0.199 bits and the highest value of any pair 0.029 and 0.523, while the bars of Figure S12 lie at about 0.3 to 0.5 bits with points up to about 1.5. What the estimator was is a question for the paper's authors.")
# without the seven channels
odd = " Without the RMTG channels whose coordinates are in the left hemisphere (cell `opposite-hemisphere`) "
def o(i,t): put(i,src(i).rstrip()+odd+t)
o(57,"the suppression has no significant cluster and the claim would not be reproduced.")
o(124,"the period effect has p = 0.062 with the closest coding and p < 0.0001 with effects coding.")
o(133,"the RMTG beta effects of period and performance have p = 0.081 and 0.064 under the adopted coding, and both post hoc comparisons still hold.")
o(153,"there is no cluster and the claim would be reproduced.")
o(163,"5 of 48 and 8 of 48 pairs pass, and their modes are -20 and 20, and -20 and -60 degrees, so the second direction no longer matches.")
o(170,"the claim holds under its own seed with the first baseline, and under all five.")
o(192,"the Missouri mean is 0.0229 (8 channels) and the claim would not be reproduced.")
o(195,"no Missouri pair is left, so the claim rests on channels whose hemisphere is in doubt.")
# summary
s_=src(198)
for a,b in (("| fig4b-rmtg-beta-period | reproduced |","| fig4b-rmtg-beta-period | partially reproduced |"),): 
    assert s_.count(a)==1; s_=s_.replace(a,b)
a="The coupling. PBC of LMFG phase and RMTG bursts rises in the delay as reported, but it rises as much when the phase and the bursts come from different trials, and it comes from one patient, P6."
assert a in s_
s_=s_.replace(a,a+" The higher PBC in correct than in incorrect trials also remains when trials are mismatched. No PBC claim here shows coupling within trials.")
a="How the analysis differs from the paper's."
s_=s_.replace(a,"Burst detection. The paper's toolbox does not test the duration of runs cut by the edge of a trial, and the Methods do not allow for this. With the toolbox's own detection fig2d-lmfg-anticorrelation and figs4d-rmfg-anticorrelation would be reproduced, figs15c-missouri-lmfg-anticorrelation partially reproduced and fig5c-pbc-bottom-up reproduced.\n\nRandom draws. Four outcomes depend on the seed (fig3c-rmtg-beta-burst-rate, figs7bc-lmtg-gamma-incorrect, figs9-pbc-bottom-up-performance and figs10-pbc-other-rois). The first two agree with a finer test. The other two do not: figs9-pbc-bottom-up-performance holds in 93 of 100 random splits with the first baseline, and the second part of figs10-pbc-other-rois has p = 0.058 over all sign flips.\n\n"+a)
a="for 7 of the other 108 the coordinate lies in the hemisphere opposite to the channel's label."
assert a in s_
s_=s_.replace(a,a+" All 7 are labelled RMTG, and without them fig3a-rmtg-power, fig4b-rmtg-beta-period, figs3-trial-by-trial-glme, fig5c-pbc-bottom-up, fig5d-preferred-phase, figs9-pbc-bottom-up-performance and figs14c-rmtg-beta-rate-cohorts would have other outcomes, and figs14e-missouri-pbc could not be tested (cell `opposite-hemisphere`).")
put(198,s_)
"""
text=text.replace("""app(137,"A comment in the paper's code calls the phase \\"without unwrapping\\", so the unwrapping looks unintended.") if False else None\n""","").replace("""r(153,"This","This") if "This " in src(153) else None\n""","")
s=s.replace("import uuid\nout=[]",text+"\nimport uuid\nout=[]")
s=s.replace("rather","")
open(p,'w').write(s)
E
git show HEAD:entries/omelyusik-2026/reproduce_omelyusik_2026.ipynb > entries/omelyusik-2026/reproduce_omelyusik_2026.ipynb
python3 $TMPDIR/nb_code.py && sed -i 's/^  runtime_minutes: 5/  runtime_minutes: 9/' entries/omelyusik-2026/entry.yaml
git diff -U0 | grep '^+' | grep -n "—\|\brather\b" | head; python3 tools/entry.py --help | head -30; date -u
```

```
usage: entry.py [-h] [--output-dir OUTPUT_DIR] [--timeout TIMEOUT]
                [--max-minutes MAX_MINUTES] [--fresh] [--python PYTHON]
                [--before BEFORE]
                {lock,check,run,all,handover,upgrade-python,hash}
                entry [entry ...]

Lock, check and run one entry. This is the whole local workflow for a deposit.

    python tools/entry.py lock  entries/<name>   # pin the environment
    python tools/entry.py check entries/<name>   # validate metadata and conventions
    python tools/entry.py check entries/*/       # the same for every entry, in one process
    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
    python tools/entry.py all   entries/<name>   # check, then run
    python tools/entry.py handover entries/<name> # the verifier's package, from the executed copies

`lock` compiles the entry's requirements.in (direct dependencies only) into
requirements.lock.txt with every version pinned.

`check` validates entry.yaml, and the claims and attempt files that mention
the entry, against the schemas, and applies the conventions that keep a result
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/OUTCOME\|holds under/p' $TMPDIR/o1.txt | head; curl -sL https://raw.githubusercontent.com/V-Marco/FT-bursting-WM/ba9ab099e8bd19a64af156172f8b90e64e312b1d/figure_5.ipynb -o $TMPDIR/f5.ipynb; curl -sL https://raw.githubusercontent.com/V-Marco/burst_toolbox/bc43e00dd1ff2d9b3929a2f345e4bbc93bd62054/burst_toolbox/coupling.py -o $TMPDIR/coupling.py; grep -n -i "unwrap" $TMPDIR/f5.ipynb $TMPDIR/coupling.py | cut -c1-300; wc -c $TMPDIR/f5.ipynb $TMPDIR/coupling.py; grep -rn "unwrap" claims/omelyusik-2026.yaml
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
(cd $TMPDIR; for f in coupling.py src/burst_toolbox/coupling.py src/coupling.py; do curl -sL https://raw.githubusercontent.com/V-Marco/burst_toolbox/bc43e00dd1ff2d9b3929a2f345e4bbc93bd62054/$f | grep -n -i -B3 -A3 "unwrap" ; done; grep -n -i "phase_lag\|dpli\|spectrogram" f5.ipynb | cut -c1-200 | head) &
unset OMP_NUM_THREADS OPENBLAS_NUM_THREADS
time python3 tools/entry.py all entries/omelyusik-2026 2>&1 | tail -n 25; wait; date -u
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
python3 - <<'E'
import json,re
nb=json.load(open('executed/omelyusik-2026/reproduce_omelyusik_2026.ipynb'))
old=json.load(open(__import__('os').environ['TMPDIR']+'/old.json')) if 0 else None
for c in nb['cells']:
    if c['cell_type']!='code': continue
    t=' '.join(c['metadata'].get('tags',[])); o=''.join(''.join(x.get('text','')) for x in c['outputs'])
    if t.startswith('claim:'):
        for l in o.splitlines():
            if 'outcome by variant' in l:
                m=dict(re.findall(r'(main \(N-a, q 0.95\)|N-a, finer null|toolbox edges, order 6|toolbox edges|N-b, q 0.95): ([a-z ]+)',l)); print(t[6:],m)
            elif re.match(r'\s*OUTCOME',l): print('   ',l.strip()[:130])
            elif 'p of the largest' in l: print('     ',l.strip()[:220])
            elif 'share of splits' in l or 'mean over the 100' in l: print(l)
    if t in('opposite-hemisphere','dpli-phase-difference'): print(t,'\n',o[:700])
E
```

```
OUTCOME reproduced
    OUTCOME reproduced
    OUTCOME not reproduced
      p of the largest clusters from all 4096 sign flips: -[2100-3400] 0.0146, -[4700-5500] 0.0615, -[1400-2100] 0.0938
      p of the largest clusters from all 4096 sign flips: +[3400-5500] 0.0527, +[2300-3400] 0.0752, +[1300-1600] 0.2729
fig2a-lmfg-power {'main (N-a, q 0.95)': 'partially reproduced', 'N-a, finer null': 'partially reproduced', 'N-b, q 0.95': 'reproduced', 'toolbox edges, order 6': 'partially reproduced'}
    OUTCOME partially reproduced; the five seeds agree
      p of the largest clusters from all 4096 sign flips: -[4500-5400] 0.0356, -[2200-2600] 0.1172, -[1500-2000] 0.1689
      p of the largest clusters from all 4096 sign flips: +[3600-4900] 0.0620, +[4900-5400] 0.1499, +[1300-1600] 0.2896
fig2c-lmfg-burst-rate {'main (N-a, q 0.95)': 'partially reproduced', 'N-a, finer null': 'partially reproduced', 'N-b, q 0.95': 'reproduced', 'toolbox edges': 'partially reproduced', 'toolbox edges, order 6': 'partially reproduced'}
    OUTCOME partially reproduced; the five seeds agree
      p of the largest clusters from all 16384 sign flips: -[1900-2700] 0.0264, -[1100-1900] 0.0292, -[5300-5500] 0.2472
      p of the largest clusters from all 16384 sign flips: no cluster
figs4a-rmfg-power {'main (N-a, q 0.95)': 'partially reproduced', 'N-a, finer null': 'partially reproduced', 'N-b, q 0.95': 'partially reproduced', 'toolbox edges, order 6': 'partially reproduced'}
    OUTCOME partially reproduced; the five seeds agree
      p of the largest clusters from all 16384 sign flips: -[1300-1500] 0.5983, -[3200-3400] 0.6171
      p of the largest clusters from all 16384 sign flips: +[300-500] 0.5929
figs4c-rmfg-burst-rate {'main (N-a, q 0.95)': 'reproduced', 'N-a, finer null': 'reproduced', 'N-b, q 0.95': 'reproduced', 'toolbox edges': 'reproduced', 'toolbox edges, order 6': 'reproduced'}
    OUTCOME reproduced; the five seeds agree
      p of the largest clusters from random 10000 sign flips: no 
[... 108 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json,yaml
s=json.load(open('schemas/attempt.schema.json')); d=s.get('$defs',{})
v=s['properties']['verifications']; print(json.dumps(v)[:3500])
t=open('attempts/omelyusik-2026-01.yaml').read(); y=yaml.safe_load(t)
for w in (100,104,105,106,110):
    print(w, yaml.dump(y,sort_keys=False,allow_unicode=True,width=w)==t)
E
python3 tools/entry.py check entries/omelyusik-2026; sed -n 400,460p tools/entry.py
```

```
{"type": "array", "items": {"type": "object", "additionalProperties": false, "required": ["date", "kind", "by", "results"], "properties": {"date": {"type": "string", "format": "date"}, "kind": {"enum": ["agent", "person", "paper_author"]}, "by": {"type": "string"}, "results": {"type": "array", "items": {"type": "object", "additionalProperties": false, "required": ["claim", "agrees"], "properties": {"claim": {"type": "string"}, "agrees": {"type": "boolean"}, "reason": {"description": "The verifier's reason, in its own words.", "type": "string"}, "response": {"description": "What the author changed or replied, kept apart from the verifier's reason.", "type": "string"}, "outcome": {"description": "The outcome the verifier would give.", "enum": ["reproduced", "partially_reproduced", "not_reproduced", "blocked"]}}}}, "reviewed": {"description": "What was reviewed, e.g. a commit, when the attempt changed afterwards.", "type": "string"}, "findings": {"description": "From protocol pilot-18, in round 2: what the verifier said of each finding the record rates `critical` (docs/protocol.md, the attempt record).", "type": "array", "items": {"type": "object", "additionalProperties": false, "required": ["finding", "agrees"], "properties": {"finding": {"description": "The finding's number in this record's `findings`, from 1.", "type": "integer", "minimum": 1}, "agrees": {"description": "Whether the verifier agreed that the outputs show the finding and that it is critical.", "type": "boolean"}, "severity": {"description": "The severity the verifier would give, where it differs.", "enum": ["critical", "major", "minor", "none"]}, "reason": {"description": "The verifier's reason, in its own words.", "type": "string"}, "response": {"description": "What the author changed or replied.", "type": "string"}}}}}}}
100 True
104 False
105 False
106 False
110 False
0 error(s)
                    report.error(where, f"finding {n}: notebook {shown!r} is not in the entry")
                elif show
[... 59 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/fix.py <<'E'
import os
p=os.environ['TMPDIR']+'/nb_code.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r("which unwraps them over frequency (steps above 180 degrees remain between neighbours in time, in 87.0% of cells, and not in frequency), and compares","which unwraps them over frequency (in the first pair, 87.0% of steps between neighbours in time are above 180 degrees and none between neighbours in frequency), and compares")
r('''r(140,"and the claim would be''','''r(137,"Assumption. The outcome","The code's own comment on that call is \\"phase = without unwrapping\\" (coupling.py, line 192), so the unwrapping looks unintended. Assumption. The outcome")
r(140,"and the claim would be''')
r('''r(60,"Under N-b both''','''r(39,"does not pass the threshold of 76.2.","does not pass the threshold of 76.2 (p = 0.053 over all 4096 sign flips).")
r(60,"Under N-b both''')
r("No PBC claim here shows coupling within trials.","No PBC cluster claim checked this way shows coupling within trials.")
r("would have other outcomes, and figs14e","would have other outcomes (under the adopted coding for the two models), and figs14e")
open(p,'w').write(s)
p='entries/omelyusik-2026/README.md'; s=open(p).read()
r("| RMTG beta period averages depend on period only | Reproduced, on an assumption |","| RMTG beta period averages depend on period only | Partially reproduced |")
r("| LMFG beta and high gamma burst rates are anticorrelated (r = -0.08, 9 of 12) | Partially reproduced |","| LMFG beta and high gamma burst rates are anticorrelated (r = -0.08, 9 of 12) | Partially reproduced (reproduced with the toolbox's burst edges) |")
r("| The same in RMFG (r = -0.03, 12 of 14) | Partially reproduced |","| The same in RMFG (r = -0.03, 12 of 14) | Partially reproduced (reproduced with the toolbox's burst edges) |")
r("| Not reproduced, depends on the seed |","| Not reproduced under the claim's seed; holds in 93 of 100 random splits with one baseline |")
r("| PBC rises briefly in the delay for LMFG with LMTG and within LMTG | Reproduced, depends on the seed |","| PBC rises briefly in the delay for LMFG with LMTG and within LMTG | Reproduced under the claim's seed; partially reproduced with all sign flips |")
r("| Missouri LMFG burst rates are anticorrelated (r = -0.04, 9 of 11) | Not reproduced |","| Missouri LMFG burst rates are anticorrelated (r = -0.04, 9 of 11) | Not reproduced (partially with the toolbox's burst edges) |")
r("without an effect. The main results use the cited method and the notebook shows both. The attempt\nrecord,","""without an effect. The main results use the cited method and the notebook shows both.

The reproduced PBC results repeat the paper's numbers and are not evidence of coupling within trials.
PBC rises in the delay, and is higher in correct trials, just as much when phase and bursts come from
different trials.

All seven channels whose coordinates contradict their hemisphere are labelled RMTG. The notebook repeats
every RMTG claim without them, and some outcomes change (cell `opposite-hemisphere`).

The attempt record,""")
r("It takes about four minutes.","It takes about seven minutes.")
open(p,'w').write(s)
E
python3 $TMPDIR/fix.py
git show HEAD:entries/omelyusik-2026/reproduce_omelyusik_2026.ipynb > entries/omelyusik-2026/reproduce_omelyusik_2026.ipynb; python3 $TMPDIR/nb_code.py
cat > $TMPDIR/rec.py <<'E'
import json,yaml,re
P='attempts/omelyusik-2026-01.yaml'
import subprocess
y=yaml.safe_load(subprocess.check_output(['git','show','HEAD:'+P]))
nb=json.load(open('entries/omelyusik-2026/reproduce_omelyusik_2026.ipynb'))
out={o['claim']:o for o in y['outcomes']}
cur=None
for c in nb['cells']:
    s=''.join(c['source'])
    for t in c['metadata'].get('tags',[]):
        if t.startswith('claim:'): cur=t[6:]
    m=re.match(r'\*\*Result: ([a-z ]+)\.\*\* (.*)',s,re.S)
    if m and c['cell_type']=='markdown':
        o=out[cur]; o['notes']=m[2].strip().replace('\n',' ')
        new=m[1].replace(' ','_')
        if new!=o['outcome']: print('CHANGED',cur,o['outcome'],new); o['outcome']=new
E_='A run above threshold that touches the first or last'
o=out['fig4b-rmtg-beta-period']; del o['assumed']
o['deviations'][0]=("The coding of the GLME's factors is not stated in the paper, and the codings disagree. The criterion takes the outcome that "
 "reference coding (G-a) and effects coding (G-b) both give. Reference coding with fixation and incorrect as the references, the closest to "
 "the printed F values, gives reproduced and effects coding gives partially reproduced. The outcome is what holds under both, the period effect.")
for k,t in {'fig2d-lmfg-anticorrelation':'With it this claim is reproduced.','figs4d-rmfg-anticorrelation':'With it this claim is reproduced.',
 'figs15c-missouri-lmfg-anticorrelation':'With it this claim is partially reproduced.','fig5c-pbc-bottom-up':'With it and its order 6 filter this claim is reproduced.'}.items():
    d=out[k]['deviations']; i=[n for n,x in enumerate(d) if x.startswith(E_)][0]; d[i]+=' '+t
for k in ('fig5a-dpli-correct','fig5a-dpli-incorrect'):
    out[k]['deviations'][0]=out[k]['deviations'][0].replace("reading (b), which is shown beside it.","reading (b), which is shown beside it and gives the paper's result. The definition is followed here, while the coding of the GLMEs is chosen by its fit to the printed values, because the paper cites a definition of this index and gives nothing that settles the coding.")
    assert 'gives nothing' in out[k]['deviations'][0]
fine="Beside the criterion's 1000 permutations, a finer null (all sign flips for 15 pairs or fewer, 10,000 otherwise) is shown. It does not decide the outcome."
for o in y['outcomes']:
    if any(x.startswith('The cluster test uses the null of Maris') for x in o.get('deviations',[])) and o['claim'] not in ('figs9-pbc-performance','figs9-pbc-bottom-up-performance','figs11-top-pbc-performance'):
        o['deviations'].append(fine)
out['figs9-pbc-bottom-up-performance']['deviations'].append("The split of the correct trials is random. Beside the five seeds, 100 random splits are shown. They do not decide the outcome.")
out['figs9-pbc-performance']['deviations'].append('The supplement speaks of "~5 partitions" of the correct trials per pair. Its procedure and its mean trial numbers give 2.36 whole parts here, and that is what is used.')
out['figs11-top-pbc-performance']['deviations'].append("The channels are selected and tested on the same correct trials, as in the paper. A selection on one half of the correct trials and a test on the other is shown as a check.")
F=y['findings']
def rep(i,a,b):
    assert a in F[i]['statement'],(i,a); F[i]['statement']=F[i]['statement'].replace(a,b)
rep(1,"The files do not settle","Without the 7 channels seven claims on RMTG have another outcome and an eighth cannot be tested (cell opposite-hemisphere). The files do not settle")
rep(7,"scipy's spectrogram has unwrapped over time","scipy's spectrogram (mode \"phase\") has unwrapped over frequency, though the code's comment on that call is \"phase = without unwrapping\"")
rep(8,"The outcomes of fig4b-rmtg-beta-period, figs7a-rmfg-lmtg-raw-rate and figs12-mutual-information depend on it.","The outcomes of figs7a-rmfg-lmtg-raw-rate and figs12-mutual-information depend on it, and fig4b-rmtg-beta-period would be reproduced with it and is partially reproduced with effects coding.")
rep(9,"were 0.029 and 0.523 bits.","were 0.029 and 0.523 bits, with means of 0.005 and 0.199 bits where the bars of Figure S12 lie at about 0.3 to 0.5.")
rep(12,"Which ranking and baseline were used?","The selected channels also differ. Figure S11 has 2 subjects within RMTG and 1 within LMTG, against 3 and 2 here. Which ranking and baseline were used?")
F[13]['statement']=F[13]['statement'].replace("It comes from one of the two patients, P6.","It comes from one of the two patients, P6. The higher delay PBC in correct than in incorrect trials (Figure S9) also remains with mismatched trials (0.0794 against 0.0406, observed 0.0767 against 0.0405), and observed less mismatched PBC has no cluster there either.")
assert 'Figure S9' in F[13]['statement']
F.append(dict(kind='code_mismatch',about='paper',statement="The Methods ask that a burst exceed the threshold \"for at least 3 cycles\". The paper's toolbox (bursts.py of burst_toolbox at bc43e00) does not test the duration of runs above threshold that touch the first or last sample of a trial, so short ones stay. Four outcomes depend on it. With the toolbox's detection fig2d-lmfg-anticorrelation, figs4d-rmfg-anticorrelation and fig5c-pbc-bottom-up (with the order 6 filter) are reproduced, and figs15c-missouri-lmfg-anticorrelation is partially reproduced."))
F.append(dict(kind='paper_inconsistency',about='paper',statement="The supplement (PBC versus WM performance) gives \"~5 partitions\" of the correct trials per channel pair, each of the size of the incorrect set, and means of 80.35 correct and 29.3 incorrect trials per pair. The dataset gives the same means (80.3 and 29.3) and 2.36 whole partitions per pair, 2 to 4. How were the partitions formed?"))
# ---- verification
rows={}
for l in open('transcripts/omelyusik-2026/verifier-1-report.md'):
    m=re.match(r'\| ([a-z0-9-]+) \| (.+?) \| (.+?) \|$',l.strip())
    if m and m[1] in out: rows[m[1]]=(m[2],m[3])
assert len(rows)==56
R={}
seed_rule="The protocol takes the outcome under the claim's own seed and marks the claim seed_sensitive when the seeds differ, so a majority of seeds does not decide. "
R['fig3c-rmtg-beta-burst-rate']="Kept as partially reproduced; the disagreement stands. "+seed_rule+"Added a finer null (problem 7). With 10,000 permutations the encoding cluster has p = 0.0535, which gives the same outcome as the claim's own seed."
R['figs9-pbc-bottom-up-performance']="Kept as not reproduced; the disagreement stands. "+seed_rule+"Added 100 random splits of the correct trials (problem 7). The claim holds in 93% of them with the first baseline and 27% with the second, and averaged over the splits the cluster has p = 0.011 with one value per pair. The conclusion now says that the data favour the claim with the first baseline. Also added the mismatched-trial reference, which shows the same early clusters."
R['figs10-pbc-other-rois']="Kept as reproduced; the disagreement stands. "+seed_rule+"Added all 32768 sign flips (problem 7), which give p = 0.058 for the cluster within LMTG and so the verifier's outcome, and the conclusion says so. Added the mismatched-trial reference (problem 4). It has no cluster against fixation, and observed less mismatched has none either."
R['fig4b-rmtg-beta-period']="Changed from reproduced to partially reproduced (problem 1). The criterion takes the outcome G-a and G-b both give, G-b gives partially reproduced, and what holds in both is the period effect. The cell now prints this outcome, and it no longer rests on the assumed coding."
R['fig1b-performance']="The cell and the conclusion now say that reading (a) cannot be run on this dataset (problem 13)."
R['figs14a-missouri-performance']="The cell now has the criterion's partially reproduced branch and says that reading (a) cannot be run (problem 13). The outcome is unchanged."
R['figs1-broadband-modulated']="Added the change of power from fixation to stimulus 1 in units of the SD, with and without the first and last 50 ms of fixation (part C). Edge transients do not explain the zeros. The change is small against the SD (median -0.16)."
ed="The conclusion and the deviations now say that the outcome depends on how bursts cut by the trial's edge are treated, and the cell prints the outcome under each burst detection (problem 2). Added a cell with the four Utah regions under the paper's own detection, and a finding on the toolbox. The Methods' rule stays the main result. "
R['fig2d-lmfg-anticorrelation']=ed+"The time-shift reference is in the conclusion (problem 10)."
R['figs4d-rmfg-anticorrelation']=ed+"The conclusion now also says that the anticorrelation does not exceed the time-shift reference (problem 10)."
R['figs15c-missouri-lmfg-anticorrelation']=ed+"The conclusion now gives the time-shift reference in full (problem 10)."
for k in ('figs15c-missouri-mtg-anticorrelation','figs15c-missouri-rmfg-positive'): R[k]="The conclusion now gives the share of time-shifted channels with p < 0.05 beside the share of shifts that reach the average r (problem 10)."
R['fig3d-rmtg-anticorrelation']="The cell now prints the outcome under each burst detection, and all agree. The time-shift reference is in the conclusion (problem 10)."
R['figs6d-lmtg-anticorrelation']="The cell now prints the outcome under each burst detection. The time-shift reference is in the conclusion (problem 10)."
dp="The conclusion now says that the paper's code reproduces the claim and that the outcome rests entirely on wrapping the difference. The deviation explains why the definition is followed here while the coding of the GLMEs is chosen by fit (problem 3). The text now says that scipy unwraps over frequency, shown by a printed check (problem 9)."
R['fig5a-dpli-correct']=R['fig5a-dpli-incorrect']=dp
R['fig5b-pbc-delay-raw']="The conclusion now says that the rise is not evidence of coupling within trials (problem 4)."
R['fig5c-pbc-top-down']="The conclusion already gave the mismatched-trial reference and the burst counts (problem 4). They are unchanged, and the summary and the README now say what they mean for the PBC claims."
R['fig5c-pbc-bottom-up']="The deviations now say that the outcome depends on the toolbox's edge rule together with its order 6 filter, and a finding records the toolbox's rule (problem 2)."
R['figs18-pbc-by-patient']="Added the mismatched-trial reference for P6 (problem 4). It rises as much as the observed PBC, and the conclusion says so."
R['figs9-pbc-performance']="Added the mismatched-trial reference (problem 4). The difference between correct and incorrect trials remains with it and observed less mismatched has no cluster, so the conclusion says the result is not evidence of coupling within trials. The number of parts per pair (2.36 against the supplement's ~5) is now printed, in the conclusion and a finding (problem 11)."
R['figs11-top-pbc-performance']="Added a selection on half of the correct trials with the test on the other half, one value per pair or channel, the mismatched-trial reference, a comparison of the subjects with Figure S11 and a single printed outcome (problem 5). With independent selection two of the three comparisons hold in no split under the adopted choices. The outcome is unchanged and the conclusion says what weakens it."
R['figs12-mutual-information']="The conclusion now gives the number of codings under which the absence holds (6 of 9 and 2 of 9) and the mean values against Figure S12, and says that neither estimator is the paper's (problem 6)."
R['figs7bc-lmtg-gamma-incorrect']="Added all 32768 sign flips (problem 7). The cluster at 750 to 1400 ms has p = 0.034, which gives the same outcome."
gl="The cell on the coding now shows that the same coding stays closest when the values of tested claims are left out, and says that the runner-up gives the same outcomes (problem 8)."
for k in ('figs7a-raw-rate-performance','figs7a-rmfg-lmtg-raw-rate','figs3-trial-by-trial-glme'): R[k]=gl
R['fig2a-lmfg-power']="Added all 4096 sign flips (problem 7). The high gamma cluster has p = 0.053, which gives the same outcome."
R['figs6c-lmtg-beta-late-delay']="Added all 32768 sign flips (problem 7). The late cluster has p = 0.083, which gives the same outcome."
hemi={'fig3a-rmtg-power':'the suppression has no significant cluster and the claim would not be reproduced','fig3c-rmtg-beta-burst-rate':'the outcome is the same','figs3-rmtg-delay-rate':'the outcome is the same','fig3d-rmtg-anticorrelation':'the values still match','fig4a-rmtg-beta-performance':'the outcome is the same',
 'fig4b-rmtg-beta-period':'the period effect has p = 0.062 with the closest coding and stays significant with effects coding','figs7a-raw-rate-performance':'the RMTG effects of performance hold','figs3-trial-by-trial-glme':'neither main effect is significant under the adopted coding','figs16-scales-with-number-correct':'the pattern in RMTG holds','figs8b-parallel-dynamics':'both correlations stay positive (+0.633 and +0.167)',
 'fig5a-dpli-correct':'there is still no cluster','fig5a-dpli-incorrect':'there is still no cluster','fig5b-pbc-delay-raw':'the outcome is the same','fig5c-pbc-top-down':'the outcome is the same','fig5c-pbc-bottom-up':'there is no cluster and the claim would be reproduced','figs18-pbc-by-patient':'the outcome is the same','fig5d-nonuniform-pairs':'the mean is 13.5% and still matches',
 'fig5d-preferred-phase':"the second direction's modes no longer match",'figs9-pbc-performance':'the outcome is the same','figs9-pbc-bottom-up-performance':'the claim holds under its own seed with the first baseline','figs11-top-pbc-performance':'the outcome is the same','figs12-mutual-information':'the outcome is the same','figs13-ppl-frontotemporal':'the outcome is the same','figs13-plv-rmtg':'the outcome is the same',
 'figs14c-missouri-burst-rates':'the outcome is the same','figs14c-rmtg-beta-rate-cohorts':'the Missouri mean is 0.0229 and the claim would not be reproduced','figs15c-missouri-mtg-anticorrelation':'the RMTG average stays negative','figs14e-missouri-pbc':'no pair is left, so it cannot be tested'}
for k,t in hemi.items(): R[k]=(R.get(k,'')+f" Added the check without the RMTG channels whose coordinates are in the left hemisphere (problem 12): {t}.").strip()
res=[]
for o in y['outcomes']:
    k=o['claim']; v,why=rows[k]
    vo=re.match(r'(reproduced|partially_reproduced|not_reproduced|blocked)',v)[1]
    before=yaml.safe_load(subprocess.check_output(['git','show','HEAD:'+P])) if 0 else ORIG[k] if 'ORIG' in globals() else None
    extra=v[len(vo):].strip(' ,')
    res.append(dict(claim=k,outcome=vo,reason=(extra[0].upper()+extra[1:]+'. ' if extra and vo!='blocked' else '')+why,response=R.get(k,'No change.')))
orig={o['claim']:o['outcome'] for o in yaml.safe_load(subprocess.check_output(['git','show','HEAD:'+P]))['outcomes']}
for x in res:
    x['agrees']=orig[x['claim']]==x['outcome']
res=[dict(claim=x['claim'],agrees=x['agrees'],outcome=x['outcome'],reason=x['reason'],response=x['response']) for x in res]
print('disagree:',[(x['claim'],x['outcome']) for x in res if not x['agrees']])
rev=("The first executed notebook with the conclusion cells and the summary removed, the helper module and the claims file, with the paper. `agrees` compares the verifier's outcome with the one the author had recorded then. "
 "The verifier listed the files of both snapshots for the blocked claims and tested the helpers on synthetic inputs. It did not download the recordings or run the notebook again. It found no misreading in the claims file that changes an outcome, so no question was asked of a reader. "
 "Its report is transcripts/omelyusik-2026/verifier-1-report.md.")
y['verifications']=[dict(date='2026-12-29',kind='agent',by='Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',reviewed=rev,results=res)]
t=yaml.dump(y,sort_keys=False,allow_unicode=True,width=100)
assert '—' not in t and not re.search(r'\brather\b',t), re.findall(r'.{30}(?:—|rather).{20}',t)
open(P,'w').write(t)
from collections import Counter; print(Counter(o['outcome'] for o in y['outcomes']), len(R))
E
python3 $TMPDIR/rec.py
grep -c 'E_=' $TMPDIR/rec.py; python3 tools/entry.py all entries/omelyusik-2026 2>&1 | tail -n 8; date -u; git status --short | head -20
```

```
CHANGED fig4b-rmtg-beta-period reproduced partially_reproduced
Traceback (most recent call last):
  File "/tmp/claude-1001/rec.py", line 42, in <module>
    rep(12,"Which ranking and baseline were used?","The selected channels also differ. Figure S11 has 2 subjects within RMTG and 1 within LMTG, against 3 and 2 here. Which ranking and baseline were used?")
    ~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/rec.py", line 37, in rep
    assert a in F[i]['statement'],(i,a); F[i]['statement']=F[i]['statement'].replace(a,b)
           ^^^^^^^^^^^^^^^^^^^^^^
AssertionError: (12, 'Which ranking and baseline were used?')
1
Installed kernelspec registry-omelyusik-2026 in executed/omelyusik-2026/.venv/share/jupyter/kernels/registry-omelyusik-2026
0 error(s)
pass  reproduce_omelyusik_2026.ipynb  (378 s)
Tue Dec 29 15:17:37 UTC 2026
 M entries/omelyusik-2026/README.md
 M entries/omelyusik-2026/entry.yaml
 M entries/omelyusik-2026/owm.py
 M entries/omelyusik-2026/reproduce_omelyusik_2026.ipynb
?? .bash_profile
?? .bashrc
[... 9 more lines not kept]
```

**Agent**

The notebook run passed. The record script stopped on a wrong finding index (Figure S11 is finding 12, so index 11). I'll fix that and check the record.

**Agent calls Bash**

```bash
sed -i 's/^rep(12,/rep(11,/' $TMPDIR/rec.py && python3 $TMPDIR/rec.py && python3 tools/entry.py check entries/omelyusik-2026 && python3 - <<'E'
import yaml,json,re
y=yaml.safe_load(open('attempts/omelyusik-2026-01.yaml')); o={x['claim']:x for x in y['outcomes']}
nb=json.load(open('executed/omelyusik-2026/reproduce_omelyusik_2026.ipynb')); T=''.join(''.join(c['source']) for c in nb['cells'])
# summary and README agree with the record
for k,x in o.items():
    w=x['outcome'].replace('_',' ')
    assert re.search(r'\| '+k+r' \| '+w,T),k
rd=open('entries/omelyusik-2026/README.md').read(); rows=[l.split('|')[2].strip() for l in rd.splitlines() if l.startswith('| ')][1:]
cl=[c['id'] for c in yaml.safe_load(open('claims/omelyusik-2026.yaml'))['claims']]
ks=[k for k in o]; print(len(rows),len(cl))
from collections import Counter
f=lambda r: 'blocked' if r.startswith('Blocked') else 'partially_reproduced' if r.startswith('Partially') else 'not_reproduced' if r.startswith('Not') else 'reproduced'
print(Counter(map(f,rows)),Counter(x['outcome'] for x in o.values()))
for r in y['verifications'][0]['results'][:2]+[x for x in y['verifications'][0]['results'] if not x['agrees']]: print(r)
print(len(y['findings']), [k for k in o if o[k].get('seed_sensitive')],[k for k in o if o[k].get('assumed')])
for c in nb['cells']:
    s=''.join(c['source'])
    if c['cell_type']=='markdown' and ('**Result' in s) and '—' in s: print('dash',s[:80])
    if 'opposite-hemisphere' in c['metadata'].get('tags',[]): print(''.join(''.join(x.get('text','')) for x in c['outputs'])[-600:])
print(''.join(nb['cells'][-1]['source'])[-3600:])
E
grep -n "ran in\|minutes" executed/omelyusik-2026/reproduce_omelyusik_2026.ipynb | tail -3; git diff --stat; git diff claims questions | wc -l
```

```
CHANGED fig4b-rmtg-beta-period reproduced partially_reproduced
disagree: [('fig3c-rmtg-beta-burst-rate', 'reproduced'), ('fig4b-rmtg-beta-period', 'partially_reproduced'), ('figs9-pbc-bottom-up-performance', 'reproduced'), ('figs10-pbc-other-rois', 'partially_reproduced')]
Counter({'reproduced': 25, 'partially_reproduced': 16, 'not_reproduced': 11, 'blocked': 4}) 41
0 error(s)
56 56
Counter({'reproduced': 25, 'partially_reproduced': 16, 'not_reproduced': 11, 'blocked': 4}) Counter({'reproduced': 25, 'partially_reproduced': 16, 'not_reproduced': 11, 'blocked': 4})
{'claim': 'fig1b-performance', 'agrees': True, 'outcome': 'reproduced', 'reason': '61.3, 28.2, 8.5 and 2.0% are all within tolerance. This is reading (b), kept trials.', 'response': 'The cell and the conclusion now say that reading (a) cannot be run on this dataset (problem 13).'}
{'claim': 'behaviour-no-learning', 'agrees': True, 'outcome': 'reproduced', 'reason': "F(1, 4243) = 1.42, p = 0.23; logit p = 0.235. It uses 1415 trials, against the paper's 1469.", 'response': 'No change.'}
{'claim': 'fig3c-rmtg-beta-burst-rate', 'agrees': False, 'outcome': 'reproduced', 'reason': 'Borderline. The delay cluster is robust. The encoding cluster (17.1 against 17.4) passes in 3 of 5 seeds; the main seed alone gives partial.', 'response': "Kept as partially reproduced; the disagreement stands. The protocol takes the outcome under the claim's own seed and marks the claim seed_sensitive when the seeds differ, so a majority of seeds does not decide. Added a finer null (problem 7). With 10,000 permutations the encoding cluster has p = 0.0535, which gives the same outcome as the claim's own seed. Added the check without the RMTG channels whose coordinates are in the left hemisphere (problem 12): the outcome is the same."}
{'claim': 'fig4b-rmtg-beta-period', 'agrees': False, 'outcome': 'partially_reproduced', 'reason': 'The period effect holds. G-a (F, incorrect) gives reproduced and G-b adds a performance effect (p = 0.038
[... 45 more lines not kept]
```

**Agent**

Of 56 claims, 25 are now reproduced, 16 partially reproduced, 11 not reproduced and 4 blocked. `entry.py all` gives 0 errors, and the notebook runs in about 6 minutes. I checked the record, README and notebook summary against each other, and they agree. I committed and pushed nothing.

## Outcomes
**Changed:** `fig4b-rmtg-beta-period` goes from reproduced to partially reproduced. Its criterion asks for the outcome that both factor codings give, and they share only the period effect.

**Kept, with the disagreement recorded:** the protocol takes the outcome under the claim's own seed, while the verifier took the majority of seeds.

| Claim | Mine | Verifier | What the new output shows |
|---|---|---|---|
| `fig3c-rmtg-beta-burst-rate` | partially reproduced | reproduced | With 10,000 permutations the encoding cluster has p = 0.0535, which supports my outcome. |
| `figs9-pbc-bottom-up-performance` | not reproduced | reproduced | It holds in 93 of 100 random trial splits with the 400–600 ms baseline and in 27 with the other. The data favour the verifier with the first baseline. |
| `figs10-pbc-other-rois` | reproduced | partially reproduced | Over all sign flips the within-LMTG cluster has p = 0.058, which supports the verifier. |

The notebook says plainly where the data favour the verifier.

## Added
- **Phase-burst coupling (PBC) control:** phase and bursts were paired from different trials for figs18, figs9, figs10 and figs11. Higher PBC in correct trials (figs9) remains with mismatched trials, so it is not evidence of coupling within trials.
- **figs11:** channels are now also selected on one half of the correct trials and tested on the other. Two of the three comparisons then hold in no split under the adopted choices.
- **Opposite-hemisphere channels:** every claim using RMTG was repeated without the seven channels whose coordinates contradict their label. Seven claims would have another outcome, and `figs14e-missouri-pbc` could not be tested.
- **Finer permutation tests:** they agree with the recorded outcome for every fixation and burst-rate cluster claim except figs10.
- **figs1:** filter edge effects do not explain why two of the readings give 0%.
- **Two new findings about the paper:**
  - Its toolbox skips the duration test for bursts cut by a trial's edge, and four outcomes depend on this.
  - Its "~5 partitions" does not fit its own trial counts; I get 2.36.

## Corrected
- scipy unwraps phase over frequency, not over time as I had written.
- The Figure 5a conclusions now say that the paper's own code reproduces both claims.
- The Missouri performance cell now has the partially reproduced branch it lacked.
- The correlation, mutual information and GLME-coding texts now carry the caveats the verifier asked for.

## Not done
- **No question to a reader:** the verifier found no misreading in the claims file that changes an outcome.
- **Main Figures 1 to 5 not compared:** their images are not in `paper/`.
- **Mismatched-trial control:** it was run on three seeds for the correct-against-incorrect comparisons and on five elsewhere. I did not run it for the Figure 5d claims, which the report did not ask for.

## End of run

41 turns, 27 minutes, $4.74 at API prices, result: success.
