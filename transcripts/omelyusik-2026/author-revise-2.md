# omelyusik-2026 · author-revise-2 · run 52557099328

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls -la . entries/omelyusik-2026 transcripts/omelyusik-2026 questions attempts 2>/dev/null; cat transcripts/omelyusik-2026/verifier-2-report.md; wc docs/protocol.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c96853af-4238-4b45-b019-bdefac577b40/tool-results/bxj03cvcx.txt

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
Output too large (92.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c96853af-4238-4b45-b019-bdefac577b40/tool-results/b1a98ztn6.txt

Preview (first 2KB):
Tue Dec 29 16:09:27 UTC 2026
.:
total 628
drwxr-xr-x  21 runner runner    4096 Dec 29 16:09 .
drwxr-xr-x   4 runner runner    4096 Dec 29 16:09 ..
crw-rw-rw-   1 nobody nogroup   1, 3 Dec 29 15:53 .bash_profile
crw-rw-rw-   1 nobody nogroup   1, 3 Dec 29 15:53 .bashrc
drwxr-xr-x   5 runner runner    4096 Dec 29 16:09 .claude
-rw-r--r--   1 runner runner       0 Dec 29 16:09 .env
-rw-r--r--   1 runner runner       0 Dec 29 16:09 .env.development
-rw-r--r--   1 runner runner       0 Dec 29 16:09 .env.development.local
-rw-r--r--   1 runner runner       0 Dec 29 16:09 .env.local
-rw-r--r--   1 runner runner       0 Dec 29 16:09 .env.production
-rw-r--r--   1 runner runner       0 Dec 29 16:09 .env.production.local
-rw-r--r--   1 runner runner       0 Dec 29 16:09 .env.test
-rw-r--r--   1 runner runner       0 Dec 29 16:09 .env.test.local
[... 21 more lines not kept]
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

**Agent calls Bash**

```bash
ls -la entries/omelyusik-2026 entries/omelyusik-2026/* transcripts/omelyusik-2026 questions registry* paper 2>/dev/null | head -80; wc transcripts/omelyusik-2026/*report*
```

```
-rw-r--r-- 1 runner runner   7243 Dec 29 15:54 entries/omelyusik-2026/README.md
-rw-r--r-- 1 runner runner    931 Dec 29 15:54 entries/omelyusik-2026/entry.yaml
-rw-r--r-- 1 runner runner  33804 Dec 29 15:54 entries/omelyusik-2026/owm.py
-rw-r--r-- 1 runner runner 179540 Dec 29 15:54 entries/omelyusik-2026/reproduce_omelyusik_2026.ipynb
-rw-r--r-- 1 runner runner     38 Dec 29 15:54 entries/omelyusik-2026/requirements.in
-rw-r--r-- 1 runner runner  61528 Dec 29 15:54 entries/omelyusik-2026/requirements.lock.txt

entries/omelyusik-2026:
total 328
drwxr-xr-x   2 runner runner   4096 Dec 29 15:54 .
drwxr-xr-x 712 runner runner  28672 Dec 29 15:54 ..
-rw-r--r--   1 runner runner   7243 Dec 29 15:54 README.md
-rw-r--r--   1 runner runner    931 Dec 29 15:54 entry.yaml
-rw-r--r--   1 runner runner  33804 Dec 29 15:54 owm.py
-rw-r--r--   1 runner runner 179540 Dec 29 15:54 reproduce_omelyusik_2026.ipynb
-rw-r--r--   1 runner runner     38 Dec 29 15:54 requirements.in
-rw-r--r--   1 runner runner  61528 Dec 29 15:54 requirements.lock.txt

paper:
total 8336
[... 67 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "transcripts/omelyusik-2026/verifier-2-report.md"
}
```

```
1	# Verifier report, round 2: omelyusik-2026
2	
3	**Basis**
4	- The claims file has 56 claims, and the attempt record has the same 56 ids. The record gives 25 reproduced, 16 partially reproduced, 11 not reproduced and 4 blocked.
5	- I compared the conclusions, record notes, summary and tagged outputs by script and by reading.
6	    - All 52 "Result" conclusions match the record's notes word for word.
7	    - The summary table matches the record.
8	    - Every `output` name in the record exists in the notebook, and no cell has an error.
9	- `docs/protocol.md` was not in my materials. I therefore take the "claim's own seed decides" rule from the record and could not check it.
10	- I did not download the recordings or re-run the notebook.
11	
12	## 1. Outcomes
13	
14	I agree with 54 of the 56 outcomes, including the 4 blocked ones. The two disagreements both depend on the seed rule.
15	
16	| Claim | Record | Mine | Reason |
17	|---|---|---|---|
18	| figs10-pbc-other-rois | reproduced | partially reproduced | Cell 174: with all 32768 sign flips, which leaves nothing to random draws, the within-LMTG cluster has p = 0.058. It also fails in the other four seeds and at quantile 0.975. |
19	| figs9-pbc-bottom-up-performance | not reproduced | reproduced, fragile | Cell 171: the claim holds in 93 of 100 splits with the 400–600 ms baseline. Averaged over splits, with one value per pair, p = 0.011. It holds in only 27 of 100 with the other baseline. |
20	
[... 115 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/omelyusik-2026/README.md entries/omelyusik-2026/entry.yaml entries/omelyusik-2026/requirements.in; wc attempts/omelyusik-2026-01.yaml; ls -la executed/omelyusik-2026* questions/omelyusik* papers/author-notes/omely* papers/datasets/omely*; cat questions/omelyusik* papers/author-notes/omely*; cat transcripts/omelyusik-2026/author-revise-1-report.md; df -h . | tail -1; nproc; free -g|head -2; git status --short|head
```

```
# Omelyusik et al. (2026) from OpenNeuro ds006136

Tests the findings of [Omelyusik et al. (2026)](https://doi.org/10.1016/j.neuroimage.2026.121718) on
[OPENNEURO:ds006136](https://openneuro.org/datasets/ds006136/versions/1.0.1), snapshot 1.0.1, which
holds intracranial recordings of the left and right middle frontal gyri (LMFG, RMFG) and middle
temporal gyri (LMTG, RMTG) of 13 patients in an object working memory task.

| Claim | Outcome |
|---|---|
| Utah cohort, 56, 31, 11 and 2% of trials with 3, 2, 1 and 0 items correct | Reproduced |
| Performance does not change with trial number | Reproduced |
| Performance does not depend on item position | Blocked: data missing |
| 84% of PFC and 83% of MTG channels are broadband modulated | Not reproduced |
| LMFG beta power falls and high gamma power rises in encoding and delay | Partially reproduced |
| Beta and high gamma come in brief bursts in every region and period | Reproduced |
| LMFG delay burst rates, 1.7 (high gamma) and 0.04 (beta) per second | Reproduced |
| LMFG beta burst rate falls in encoding and delay, high gamma rises in the delay | Partially reproduced |
| RMFG beta power falls in encoding only, high gamma does not change | Partially reproduced |
| RMFG burst rates do not change | Reproduced |
| LMFG beta and high gamma burst rates are anticorrelated (r = -0.08, 9 of 12) | Partially reproduced (reproduced with the toolbox's burst edges) |
[... 163 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/omelyusik-2026/owm.py
```

```
<persisted-output>
Output too large (33KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c96853af-4238-4b45-b019-bdefac577b40/tool-results/btuzxsvph.txt

Preview (first 2KB):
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
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/omelyusik-2026; python3 - <<'E'
import json
nb=json.load(open('reproduce_omelyusik_2026.ipynb'))
with open('/tmp/claude/nb.txt','w') if __import__('os').path.isdir('/tmp/claude') else open('nb.txt','w') as f:
    for i,c in enumerate(nb['cells']):
        f.write(f"\n=== {i} {c['cell_type']} {c['metadata'].get('tags','')}\n"+''.join(c['source'])+'\n')
    print(f.name)
E
wc /tmp/claude/nb.txt
```

```
Exit code 1
nb.txt
wc: /tmp/claude/nb.txt: No such file or directory
```

**Agent calls Bash**

```bash
cd  echo $TMPDIR; mv entries/omelyusik-2026/nb.txt $TMPDIR/nb.txt; wc $TMPDIR/nb.txt; sed -n 30,2000p entries/omelyusik-2026/owm.py
```

```
<persisted-output>
Output too large (31.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c96853af-4238-4b45-b019-bdefac577b40/tool-results/bewb7xag6.txt

Preview (first 2KB):
/tmp/claude-1001
  1899  21371 143413 /tmp/claude-1001/nb.txt
import numpy as np
import pandas as pd
from scipy import ndimage, optimize, signal, stats

DATASET, TAG = "ds006136", "1.0.1"
FS, T = 1000, 6498
BETA, GAMMA, BROAD = (12, 30), (70, 140), (30, 140)
PERIODS = {"F": (100, 1000), "E": (1000, 2500), "D": (2500, 6000)}
UTAH = [f"P{i}" for i in range(1, 8)]
MISSOURI = ["MU1", "MU2-s1", "MU2-s2", "MU3", "MU4", "MU5", "MU6"]
ROIS = ["LMFG", "RMFG", "LMTG", "RMTG"]
E_, D_ = (1000, 2500), (2500, 6500)  # encoding and delay of the PERIOD RULE


[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
cd  head -c 29000 $TMPDIR/nb.txt
```

```
=== 0 markdown 
# Frontotemporal bursting in human working memory (Omelyusik et al. 2026)

Paper. Omelyusik, Davis, Nair, Noudoost, Hackett, Smith, Rahimpour, Rolston and Kundu, "Frontotemporal bursting supports human working memory", NeuroImage 327 (2026), 121718, [doi:10.1016/j.neuroimage.2026.121718](https://doi.org/10.1016/j.neuroimage.2026.121718).

Dataset. OpenNeuro [ds006136](https://openneuro.org/datasets/ds006136/versions/1.0.1), snapshot 1.0.1 (doi:10.18112/openneuro.ds006136.v1.0.1), read from the archive as it is needed and never written to disk.

Why this version. The paper cites 1.0.0. This notebook pins 1.0.1, the newest snapshot, which was named in the request for this attempt. All EDF files are the same in both. Snapshot 1.0.1 adds 14 tables that give the number of each kept trial, and without them the trials of two channels cannot be paired, which every coupling analysis needs. The cell `finding-trialids-missing-in-1-0-0` shows the difference.

Text the claims were written from. The full text at PubMed Central (PMC13143355) and the supplement (NIHMS2147048), with the paper's code. The claims, their expected values and their criteria are in `claims/omelyusik-2026.yaml`, written before this analysis.

From outside the dataset. Method details come from the paper's code, [V-Marco/FT-bursting-WM](https://github.com/V-Marco/FT-bursting-WM) at commit ba9ab09, and the toolbox it requires, [V-Marco/burst_toolbox](https://github.com/V-Marco/burst_toolbox) at bc43e00. No data come from there. The helper `owm.py` says where each parameter comes from.

Terms. LMFG, RMFG, LMTG and RMTG are the left and right middle frontal and middle temporal gyri. Beta is 12 to 30 Hz and high gamma 70 to 140 Hz. A trial has fixation (F, 0 to 1000 ms), encoding (E, 1000 to 2500 ms) and delay (D, 2500 to 6500 ms). "Correct" is 3 of 3 items and "incorrect" 0 or 1. PBC is phase-burst coupling.

| Claim | Status |
|---|---|
| fig1b-performance | tested |
| behaviour-no-learning | t
[... 397 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/omelyusik-2026/owm.py",
 "offset": 80
}
```

```
80	
81	
82	def edf_header(buf):
83	    n = int(buf[252:256])
84	    h = dict(n_signals=n, header_bytes=int(buf[184:192]), n_records=int(buf[236:244]),
85	             record_s=float(buf[244:252]))
86	    pos = 256
87	    for key, width in [("label", 16), ("transducer", 80), ("unit", 8), ("pmin", 8), ("pmax", 8),
88	                       ("dmin", 8), ("dmax", 8), ("prefilter", 80), ("spr", 8), ("reserved", 32)]:
89	        h[key] = [buf[pos + i * width: pos + (i + 1) * width].decode("latin1").strip() for i in range(n)]
90	        pos += n * width
91	    return h
92	
93	
94	def read_edf(buf):
95	    """Every signal of an EDF file (one common rate) as float32 in its physical unit, and the header."""
96	    h = edf_header(buf)
97	    spr = np.array(h["spr"], int)
98	    raw = np.frombuffer(buf, "<i2", offset=h["header_bytes"]).reshape(h["n_records"], spr.sum())
99	    edge = np.r_[0, np.cumsum(spr)]
[... 616 more lines not kept]
```

**Agent calls Bash**

```bash
cd  tail -c +29000 $TMPDIR/nb.txt | head -c 29500
```

```
The deposited flags themselves give 83.9 and 83.3%, so the channels the paper analysed are known and every later claim uses them. The filter's transients at the start and end of the trial do not explain the zeros. The change of mean power from fixation to stimulus 1 is small against the SD over time (median -0.16 SD, largest 1.22), and leaving the first and last 50 ms out of the SD brings one of 85 channels above 2 SD. What stays open is the rule that made the flags, which is a question for the paper's authors (over what is the SD taken, and how is stimulus power summarised?).

=== 35 markdown 
## Power and burst rates against fixation

Clusters are printed as sign[first ms-last ms]. `main` is the criterion's test (null N-a); the other rows are its variants.

=== 36 code 
def powers(region, band, recs=UTAH):
    cs = select(chans, region, recs)
    return cs, lambda kind: less_base(np.stack([c["power_code" if kind == "bursts_code" else "power"][band] for c in cs]), 400, 600)
def rates(region, band, recs=UTAH):
    cs = select(chans, region, recs)
    return cs, lambda kind: less_base(rate(cs, band, "correct", kind), 400, 600)
curves = {}
def against_fixation(claim, measure, region, bands, rule, recs=UTAH):
    out = []
    for n, band in enumerate(bands):
        cs, make = measure(region, band, recs)
        out.append(cluster_runs(claim, make, f"{region}, {band}", nth=n, kinds="bursts_code" if measure is powers else True))
[... 391 more lines not kept]
```

**Agent calls Bash**

```bash
cd  tail -c +58500 $TMPDIR/nb.txt | head -c 29500
```

```
** Both averages are negative, -0.0125 in LMTG (24 of 29 channels with p < 0.05) and -0.0121 in RMTG (7 of 12), and the values do not all match. LMTG is weaker than the paper's -0.03 in every main reading. For RMTG, reading (a), r = -0.04, is matched by one combination (-0.0382 with 8 channels, up to 6300 ms), and reading (b), r = -0.008, by none. With one rate shifted in time, 75 or 76% (LMTG) and 78 to 80% (RMTG) of channels have p < 0.05, and the averages are as low as observed in 15 to 24% and 28 to 41% of shifts over the five seeds.

=== 94 markdown 
### The four Utah regions under the paper's own burst detection

The toolbox does not test the duration of runs above threshold that touch the first or last sample of a trial, and it filters with order 6. This cell shows one reading of the correlation, the same for all regions, under each way of detecting bursts.


=== 95 code ['correlation-burst-detection']
want = {"LMFG": (-0.08, 9), "RMFG": (-0.03, 12), "RMTG": (-0.04, 24), "LMTG": (-0.01, 12)}
print("whole trial (T-a), channels of either sign (K-a), r over the significant ones (V-b)")
for region, w in want.items():
    cs = select(chans, region)
    row = []
    for kind in ("bursts", "bursts_edge", "bursts_code"):
        r, p = owm.spearman_rows(rate(cs, "beta", "correct", kind), rate(cs, "gamma", "correct", kind))
        row.append(f"{r[p < 0.05].mean():+.4f} ({int((p < 0.05).sum())})")
    print(f"{region}: paper {w[0]} ({w[1]} of {len(cs)}); main {row[0]}; toolbox edges {row[1]}; toolbox edges, order 6 {row[2]}")


[... 364 more lines not kept]
```

**Agent calls Bash**

```bash
cd  tail -c +88000 $TMPDIR/nb.txt | head -c 29000
```

**Agent calls Bash**

```bash
cd  tail -c +117000 $TMPDIR/nb.txt
```

```
own beside it.

=== 140 markdown 
### fig5a-dpli-correct

**Claim.** In correct trials LMFG leads RMTG in the beta band during the delay (directed phase lag index raised above fixation).

> We found that LMFG led multisensory RMTG ( Fig. 5a ). There was a significant dPLI elevation in the beta band during the delay period in correct trials

(Results, Directional phase lag index (dPLI); Figure 5a)

=== 141 code ['claim:fig5a-dpli-correct']
delay = (t >= 2.5) & (t <= 6.5)
dpli_test("correct", "fig5a-dpli-correct", lambda cl: REP if any(s > 0 and m[beta][:, delay].any() for s, m in cl) else NOT)

=== 142 markdown 
**Result: not reproduced.** With the phase difference wrapped, as the index is defined, no cluster is found and the largest summed |t| is 2.0 against a threshold of 8.9. With the raw difference of unwrapped phases, as the paper's code has it, LMFG leads over 1.92 to 3.71 s and 4.16 to 5.06 s at 12 to 39 Hz, and the claim would be reproduced. The paper's code thus does give the paper's result, and this outcome rests entirely on wrapping the difference. All five seeds agree in each reading. The sign of the raw difference agrees with that of the wrapped one in 58.5% of cells, where 50% is chance, so reading (b) says little about which region leads. Which was intended, and whether Figure 5a holds with wrapped phases, is a question for the paper's authors.

=== 143 markdown 
### fig5a-dpli-incorrect
[... 349 more lines not kept]
```

```
ect trials and then tested for PBC in correct trials. Here one random half of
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
[... 303 more lines not kept]
```

**Agent**

I've read the round-2 report and most of the notebook. Next I'm reading the attempt record and the outputs of the last run, then I'll plan the edits.

**Agent calls Bash**

```bash
cd  date -u; python3 - <<'E'
import yaml
r=yaml.safe_load(open('attempts/omelyusik-2026-01.yaml'))
print({k:(v if not isinstance(v,(list,dict)) else type(v).__name__+str(len(v))) for k,v in r.items()})
print(r['provenance']); print(r.get('datasets'),r.get('inputs'))
for i,f in enumerate(r['findings'],1): print(i,f)
for v in r['verifications']:
    print({k:x for k,x in v.items() if k!='claims'}); print(v['claims'][:3] if isinstance(v['claims'],list) else list(v['claims'].items())[:3])
E
sed -n 1,70p attempts/omelyusik-2026-01.yaml
```

```
<persisted-output>
Output too large (36KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c96853af-4238-4b45-b019-bdefac577b40/tool-results/bv2dqhm5a.txt

Preview (first 2KB):
Tue Dec 29 16:09:47 UTC 2026
{'schema_version': 3, 'id': 'omelyusik-2026-01', 'datasets': 'list1', 'paper': 'doi:10.1016/j.neuroimage.2026.121718', 'date': datetime.date(2026, 12, 29), 'entry': 'omelyusik-2026', 'provenance': 'dict4', 'inputs': 'list2', 'outcomes': 'list56', 'findings': 'list19', 'verifications': 'list1'}
{'kind': 'agent', 'accountable': {'name': 'CatalystNeuro'}, 'agent': {'harness': 'Claude Code', 'model': 'claude-opus-5-6', 'protocol': 'pilot-20'}, 'runner': {'platform': 'GitHub Actions', 'url': 'https://github.com/encorescience/encore-registry/actions/runs/52526769609'}}
[{'archive': 'openneuro', 'id': 'ds006136', 'version': '1.0.1', 'doi': '10.18112/openneuro.ds006136.v1.0.1', 'relation': 'primary'}] [{'what': "Method details that the paper's text leaves open (burst detection steps, cluster test, period borders, PBC, phase locking, dPLI, the GLME formula), read from the paper's analysis code. No data were taken from it.", 'source': 'https://github.com/V-Marco/FT-bursting-WM at commit ba9ab099e8bd19a64af156172f8b90e64e312b1d'}, {'what': "The same, from the toolbox the paper's code requires.", 'source': 'https://github.com/V-Marco/burst_toolbox at commit bc43e00dd1ff2d9b3929a2f345e4bbc93bd62054'}]
1 {'kind': 'data_missing', 'about': 'data', 'severity': 'major', 'statement': 'Patient MU7, whom the paper analyses (Figures S17 and S18), is not in the dataset. The README speaks of 13 subjects and the paper has 14. Three claims cannot be tested and a fourth only in part.', 'notebook': 'reproduce_omelyusik_2026.ipynb', 'output': 'finding-mu7-missing', 'versions': ['1.0.0', '1.0.1']}
...
</persisted-output>
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import yaml
r=yaml.safe_load(open('attempts/omelyusik-2026-01.yaml'))
from collections import Counter
c=Counter()
for o in r['outcomes']:
    print('##',o['claim'],{k:v for k,v in o.items() if k not in('claim','notes','deviations')})
    for d in o.get('deviations',[]): c[d]+=1
for d,n in c.most_common(): print(n,'|',d)
E
```

```
## fig1b-performance {'outcome': 'reproduced', 'notebook': 'reproduce_omelyusik_2026.ipynb', 'output': 'claim:fig1b-performance', 'measured': [61.3, 28.2, 8.5, 2.0]}
## behaviour-no-learning {'outcome': 'reproduced', 'notebook': 'reproduce_omelyusik_2026.ipynb', 'output': 'claim:behaviour-no-learning'}
## behaviour-no-position-effect {'outcome': 'blocked', 'blocked_by': 'data_missing'}
## figs1-broadband-modulated {'outcome': 'not_reproduced', 'notebook': 'reproduce_omelyusik_2026.ipynb', 'output': 'claim:figs1-broadband-modulated', 'measured': [0.0, 0.0]}
## fig2a-lmfg-power {'outcome': 'partially_reproduced', 'notebook': 'reproduce_omelyusik_2026.ipynb', 'output': 'claim:fig2a-lmfg-power'}
## fig2b-single-trial-bursts {'outcome': 'reproduced', 'notebook': 'reproduce_omelyusik_2026.ipynb', 'output': 'claim:fig2b-single-trial-bursts'}
## figs3-lmfg-delay-rate {'outcome': 'reproduced', 'notebook': 'reproduce_omelyusik_2026.ipynb', 'output': 'claim:figs3-lmfg-delay-rate', 'measured': [1.743, 0.038]}
## fig2c-lmfg-burst-rate {'outcome': 'partially_reproduced', 'notebook': 'reproduce_omelyusik_2026.ipynb', 'output': 'claim:fig2c-lmfg-burst-rate'}
## figs4a-rmfg-power {'outcome': 'partially_reproduced', 'notebook': 'reproduce_omelyusik_2026.ipynb', 'output': 'claim:figs4a-rmfg-power'}
## figs4c-rmfg-burst-rate {'outcome': 'reproduced', 'notebook': 'reproduce_omelyusik_2026.ipynb', 'output': 'claim:figs4c-rmfg-burst-rate'}
## fig2d-lmfg-anticorrelation {'outcome': 'partially_reproduced', 'notebook': 'reproduce_omelyusik_2026.ipynb', 'output': 'claim:fig2d-lmfg-anticorrelation', 'measured': [-0.0474, 12]}
## figs4d-rmfg-anticorrelation {'outcome': 'partially_reproduced', 'notebook': 'reproduce_omelyusik_2026.ipynb', 'output': 'claim:figs4d-rmfg-anticorrelation', 'measured': [-0.0157, 13]}
## figs5-short-window-correlations {'outcome': 'reproduced', 'notebook': 'reproduce_omelyusik_2026.ipynb', 'output': 'claim:figs5-short-window-correlations'}
## fig3a-rmtg-power {'outcome
[... 82 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import json,os
nb=json.load(open('executed/omelyusik-2026/reproduce_omelyusik_2026.ipynb'))
T=os.environ['TMPDIR']
with open(T+'/out.txt','w') as f:
    for i,c in enumerate(nb['cells']):
        if c['cell_type']=='code':
            f.write(f"\n=== {i} {c['metadata'].get('tags','')}\n"+''.join(''.join(o.get('text','')) for o in c['outputs']))
E
wc $TMPDIR/out.txt; cat executed/omelyusik-2026/.clean-run.json executed/omelyusik-2026/result.json; head -c 28000 $TMPDIR/out.txt
```

```
1681  22488 165860 /tmp/claude-1001/out.txt
{
 "entry": "omelyusik-2026",
 "hash": "142ea8a3b27debc5ba6683b0fbe40dea0d78b1b3ac4ac1ad6bd6ceb98dfc0082",
 "finished": 1798558336,
 "results": [
  {
   "notebook": "reproduce_omelyusik_2026.ipynb",
   "ok": true,
   "seconds": 425,
   "sha256": "7eb3b50d53c1eb8d4742717ffb888914c347c87ec1b3f9406c80b99f576e7ab9"
  }
 ]
}
{
 "entry": "omelyusik-2026",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_omelyusik_2026.ipynb",
[... 367 more lines not kept]
```

**Agent calls Bash**

```bash
cd  tail -c +28000 $TMPDIR/out.txt | head -c 29000
```

```
within tolerance: True
D to 6500, bursts across the border left out, main: gamma 1.710 (SD 0.979), beta 0.038 (SD 0.018); within tolerance: True
D to 6500, bursts across the border left out, toolbox edges, order 6: gamma 1.704 (SD 0.987), beta 0.037 (SD 0.015); within tolerance: True
D to 6500, bursts across the border counted , main: gamma 1.728 (SD 0.990), beta 0.038 (SD 0.017); within tolerance: True
D to 6500, bursts across the border counted , toolbox edges, order 6: gamma 1.729 (SD 0.998), beta 0.039 (SD 0.015); within tolerance: True
by subject (first reading): {'P1': (1.7, 0.042), 'P3': (1.47, 0.041), 'P6': (1.901, 0.034)}
paper {'gamma': (1.7, 0.98), 'beta': (0.04, 0.02)} ; OUTCOME reproduced

=== 47 ['claim:fig2c-lmfg-burst-rate']
-- LMFG, beta
   n = 12; threshold on summed |t| 14.8; largest clusters before the threshold: -[4500-5400] 19.9, -[2200-2600] 11.2, -[1500-2000] 8.9
   windows with nan 0 of 732
   p of the largest clusters from all 4096 sign flips: -[4500-5400] 0.0356, -[2200-2600] 0.1172, -[1500-2000] 0.1689
   main (N-a, q 0.95)           -[4500-5400]
   N-a, q 0.975                 -[4500-5400]
   N-a, windows to 6498 ms      -[4500-5400]
   N-b, q 0.95                  -[1500-2000], -[2200-2600], -[4500-5400]
   N-b, q 0.975                 -[2200-2600], -[4500-5400]
   toolbox edges                -[4500-5400]
   toolbox edges, order 6       -[4500-5400]
[... 300 more lines not kept]
```

**Agent calls Bash**

```bash
cd  tail -c +57000 $TMPDIR/out.txt | head -c 29500
```

**Agent calls Bash**

```bash
cd  tail -c +86500 $TMPDIR/out.txt|cut -c1-1500 | head -c 29500
```

```
in 24, of which negative 15; matches: none
      r by channel: {'MU1': [-0.03, -0.06, 0.08, -0.01], 'MU2-s1': [-0.02, 0.04, -0.12, -0.11, -0.01, 0.15, 0.04, 0.05], 'MU2-s2': [0.13, -0.02, 0.07, -0.09, -0.11, -0.07, 0.01, -0.13, 0.14], 'MU3': [-0.03, 0.01, -0.05], 'MU5': [-0.08, -0.04, 0.08, -0.03, -0.14]}
   main                   T-b: r over all -0.0176, over significant -0.0203; p < 0.05 in 24, of which negative 15; matches: none
   toolbox edges          T-a: r over all -0.0195, over significant -0.0226; p < 0.05 in 24, of which negative 16; matches: none
   toolbox edges          T-b: r over all -0.0201, over significant -0.0228; p < 0.05 in 23, of which negative 15; matches: none
   toolbox edges, order 6 T-a: r over all -0.0183, over significant -0.0240; p < 0.05 in 22, of which negative 14; matches: none
   toolbox edges, order 6 T-b: r over all -0.0181, over significant -0.0262; p < 0.05 in 21, of which negative 14; matches: T-b K-a V-b
   reference: gamma shifted in time, 100 shifts: 75% of channels have p < 0.05; mean r -0.000 (SD 0.017); share of shifts with mean r at or beyond the observed: 0.24
   seed +1000: gamma shifted in time, 100 shifts: 75% of channels have p < 0.05; mean r +0.002 (SD 0.014); share of shifts with mean r at or beyond the observed: 0.16
   seed +2000: gamma shifted in time, 100 shifts: 75% of channels have p < 0.05; mean r +0.000 (SD 0.017); share of shifts with mean r at or beyond the observed: 0.23
   seed +3000: gamma shifted in time, 100 shifts: 76% of channels have p < 0.05; mean r -0.004 (SD 0.015); share of shifts with mean r at or beyond the observed: 0.24
   seed +4000: gamma shifted in time, 100 shifts: 75% of channels have p < 0.05; mean r +0.002 (SD 0.017); share of shifts with mean r at or beyond the observed: 0.15
-- RMTG, 12 channels; expected r -0.04 within 0.005, 8 channels within 0.8
   main                   T-a: r over all -0.0121, over significant -0.0237; p < 0.05 in 7, of which negative 4; matches: none
     
[... 299 more lines not kept]
```

```
p=0.7447 
   G-a, ref D correct     period F=1.37 p=0.2598   performance F=3.05 p=0.0845   interaction F=0.30 p=0.7447 
   G-a, ref D incorrect   period F=1.47 p=0.2364   performance F=3.05 p=0.0845   interaction F=0.30 p=0.7447 
   G-b, effects           period F=2.54 p=0.0850   performance F=16.93 p=0.0001*  interaction F=0.30 p=0.7447 
-- RMFG gamma: 14 channels or pairs, DF2 = 78
   means, correct   0.03182 0.03111 0.03061 | incorrect 0.0321 0.03771 0.03421
   G-a, ref F correct     period F=0.09 p=0.9144   performance F=0.01 p=0.9233   interaction F=1.21 p=0.3028 
   G-a, ref F incorrect   period F=1.95 p=0.1495   performance F=0.01 p=0.9233   interaction F=1.21 p=0.3028 
   G-a, ref E correct     period F=0.09 p=0.9144   performance F=5.28 p=0.0242*  interaction F=1.21 p=0.3028 
   G-a, ref E incorrect   period F=1.95 p=0.1495   performance F=5.28 p=0.0242*  interaction F=1.21 p=0.3028 
   G-a, ref D correct     period F=0.09 p=0.9144   performance F=1.57 p=0.2145   interaction F=1.21 p=0.3028 
   G-a, ref D incorrect   period F=1.95 p=0.1495   performance F=1.57 p=0.2145   interaction F=1.21 p=0.3028 
   G-b, effects           period F=0.82 p=0.4425   performance F=4.43 p=0.0385*  interaction F=1.21 p=0.3028 
-- LMTG beta: 15 channels or pairs, DF2 = 84
   means, correct   0.02301 0.02938 0.02613 | incorrect 0.01505 0.02745 0.01643
   G-a, ref F correct     period F=0.54 p=0.5832   performance F=1.70 p=0.1959   interaction F=0.45 p=0.6419 
   G-a, ref F incorrect   period F=2.47 p=0.0904   performance F=1.70 p=0.1959   interaction F=0.45 p=0.6419 
   G-a, ref E correct     period F=0.54 p=0.5832   performance F=0.10 p=0.7528   interaction F=0.45 p=0.6419 
   G-a, ref E incorrect   period F=2.47 p=0.0904   performance F=0.10 p=0.7528   interaction F=0.45 p=0.6419 
   G-a, ref D correct     period F=0.54 p=0.5832   performance F=2.52 p=0.1161   interaction F=0.45 p=0.6419 
[... 262 more lines not kept]
```

**Agent calls Bash**

```bash
cd  awk '/^=== 171/{p=1} p' $TMPDIR/out.txt > $TMPDIR/out2.txt; wc $TMPDIR/out2.txt; head -c 29500 $TMPDIR/out2.txt
```

```
399  6746 48020 /tmp/claude-1001/out2.txt
=== 171 ['claim:figs9-pbc-bottom-up-performance']
-- RMTG phase, LMFG bursts: 66 pairs or channels; correct trials 80.3, incorrect 29.3, parts 2.36 on average, 156 in all; none left out: True
   raw PBC F E D: correct [0.0504, 0.0462, 0.0382], incorrect [0.043, 0.0477, 0.0339]; Tukey, delay, correct against incorrect p = 8.6e-01 (156 rows without gaps)
   baseline (400, 600), all parts pooled: -[4500-4900], -[4900-5300] | N-b -[200-500], -[900-1300], -[1300-1700], -[4500-4900], -[4900-5300], -[5900-6300]
      seeds +1000 to +4000: -[900-1700], -[2300-2900], -[4500-4900], -[4900-5300] | -[800-1900], -[2300-2900], -[4900-5400] | -[800-2000], -[2300-2900], -[4900-5300], -[5900-6300] | -[900-1900], -[2300-2700], -[4900-5300]
   baseline (400, 600), one value per pair: none | N-b -[2300-2600], -[4900-5200]
      seeds +1000 to +4000: -[2300-2800] | -[2300-2900], -[4900-5400] | -[2300-2800], -[4900-5300], -[5900-6300] | none
   baseline (200, 800), all parts pooled: +[3400-3900] | N-b +[400-800], +[3400-3900], -[4500-4800], -[4900-5200]
      seeds +1000 to +4000: +[3300-3900] | -[1000-1500], -[4900-5300] | -[1200-1700], -[4900-5300] | -[1000-1700], +[3400-3900]
   baseline (200, 800), one value per pair: +[3400-3900] | N-b +[3400-3900]
      seeds +1000 to +4000: +[3400-3900] | none | none | +[3400-3900]
((400, 600), False) ['not reproduced', 'reproduced', 'reproduced', 'reproduced', 'reproduced']
((400, 600), True) ['not reproduced', 'not reproduced', 'not reproduced', 'not reproduced', 'not reproduced']
((200, 800), False) ['not reproduced', 'not reproduced', 'reproduced', 'reproduced', 'reproduced']
((200, 800), True) ['not reproduced', 'not reproduced', 'not reproduced', 'not reproduced', 'not reproduced']
OUTCOME not reproduced under (a) and not reproduced under (b), with the claim's own seed; either reading by seed: ['not reproduced', 'reproduced', 'reproduced', 'reproduced', 'reproduced']
   Reference: phase and bursts fr
[... 179 more lines not kept]
```

**Agent calls Bash**

```bash
cd  tail -c +29500 $TMPDIR/out2.txt | head -c 29500
```

```
.004767 0.005687 0.005346 0.005817
   G-a, ref F correct     period F=2.57 p=0.0537   performance F=1.18 p=0.2779   interaction F=1.49 p=0.2150 
   G-a, ref F incorrect   period F=1.15 p=0.3276   performance F=1.18 p=0.2779   interaction F=1.49 p=0.2150 
   G-a, ref D1 correct    period F=2.57 p=0.0537   performance F=0.26 p=0.6100   interaction F=1.49 p=0.2150 
   G-a, ref D1 incorrect  period F=1.15 p=0.3276   performance F=0.26 p=0.6100   interaction F=1.49 p=0.2150 
   G-a, ref D2 correct    period F=2.57 p=0.0537   performance F=3.02 p=0.0830   interaction F=1.49 p=0.2150 
   G-a, ref D2 incorrect  period F=1.15 p=0.3276   performance F=3.02 p=0.0830   interaction F=1.49 p=0.2150 
   G-a, ref D3 correct    period F=2.57 p=0.0537   performance F=11.17 p=0.0009*  interaction F=1.49 p=0.2150 
   G-a, ref D3 incorrect  period F=1.15 p=0.3276   performance F=11.17 p=0.0009*  interaction F=1.49 p=0.2150 
   G-b, effects           period F=2.23 p=0.0843   performance F=11.14 p=0.0009*  interaction F=1.49 p=0.2150 
   outcome by coding: G-a, ref F correct: reproduced; G-a, ref F incorrect: reproduced; G-a, ref D1 correct: reproduced; G-a, ref D1 incorrect: reproduced; G-a, ref D2 correct: reproduced; G-a, ref D2 incorrect: reproduced; G-a, ref D3 correct: not reproduced; G-a, ref D3 incorrect: not reproduced; G-b, effects: not reproduced
   OUTCOME under the adopted coding (G-a, ref F incorrect): reproduced; the codings DIFFER
   highest pair and cell: 0.029 bits; by subject {'P1': [0.0047, 0.0065, 0.0047, 0.0048], 'P6': [0.0044, 0.0053, 0.0048, 0.0048]}
-- (b) states over bursts, bits: 66 channels or pairs, DF2 = 520
   means, correct   0.2169 0.1952 0.1585 0.1607 | incorrect 0.2141 0.2241 0.2076 0.2135
   G-a, ref F correct     period F=6.19 p=0.0004*  performance F=0.03 p=0.8606   interaction F=2.51 p=0.0578 
   G-a, ref F incorrect   period F=0.36 p=0.7788   performance F=0.03 p=0.8606   interaction F=2.51 p=0.0578 
   G-a, ref D1 correct    period F=6.19 p=0.0004*
[... 186 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "^findings\|^verifications\|^outcomes" attempts/omelyusik-2026-01.yaml; awk '/^findings/{p=1} /^verifications/{p=0} p' attempts/omelyusik-2026-01.yaml
```

```
30:outcomes:
1136:findings:
1292:verifications:
findings:
- kind: data_missing
  about: data
  severity: major
  statement: Patient MU7, whom the paper analyses (Figures S17 and S18), is not in the dataset. The README
    speaks of 13 subjects and the paper has 14. Three claims cannot be tested and a fourth only in part.
  notebook: reproduce_omelyusik_2026.ipynb
  output: finding-mu7-missing
  versions: &id001
  - 1.0.0
  - 1.0.1
- kind: metadata_error
  about: data
  severity: major
  statement: The electrode tables do not agree with the channel labels. Of 143 channels, 34 have no row
    in electrodes.tsv (all 17 of MU2 among them) and MU3 LMTG-124 has -999 for its coordinates. For 7
    of the other 108 the coordinate lies in the hemisphere opposite to the label (P6 RMTG-57, 58 and 59,
[... 139 more lines not kept]
```

**Agent calls Bash**

```bash
cd  awk '/^verifications/{p=1} p' attempts/omelyusik-2026-01.yaml | head -c 29500; sed -n 25,75p attempts/omelyusik-2026-01.yaml; cat transcripts/omelyusik-2026/verifier-1-report.md | head -90
```

```
<persisted-output>
Output too large (34.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c96853af-4238-4b45-b019-bdefac577b40/tool-results/bhg7pn7wz.txt

Preview (first 2KB):
verifications:
- date: '2026-12-29'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: The first executed notebook with the conclusion cells and the summary removed, the helper
    module and the claims file, with the paper. `agrees` compares the verifier's outcome with the one
    the author had recorded then. The verifier listed the files of both snapshots for the blocked claims
    and tested the helpers on synthetic inputs. It did not download the recordings or run the notebook
    again. It found no misreading in the claims file that changes an outcome, so no question was asked
    of a reader. Its report is transcripts/omelyusik-2026/verifier-1-report.md.
  results:
  - claim: fig1b-performance
    agrees: true
    outcome: reproduced
    reason: 61.3, 28.2, 8.5 and 2.0% are all within tolerance. This is reading (b), kept trials.
    response: The cell and the conclusion now say that reading (a) cannot be run on this dataset (problem
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls tools; grep -n "proposed\|agrees\|critical\|measured" tools/entry.py | head -60; ls schema* 2>/dev/null; grep -ln "round: 2" attempts/*.yaml | head -5; wc -l claims/omelyusik-2026.yaml
```

```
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
build_targets.py
build_zenodo_targets.py
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 400,460p tools/entry.py; python3 -c "
import json;s=json.load(open('schema/attempt.schema.json'))
import sys
def f(o,p=''):
    if isinstance(o,dict):
        if 'proposed' in o or 'verifications' in o: 
            for k in('proposed','verifications'):
                if k in o: print(k,json.dumps(o[k])[:4500])
        [f(v) for v in o.values()]
    if isinstance(o,list): [f(v) for v in o]
f(s)"; grep -n "claim: \|reason:" attempts/omelyusik-2026-01.yaml | awk -F: '$1>1292' | head -5
python3 - <<'E'
import yaml
r=yaml.safe_load(open('attempts/omelyusik-2026-01.yaml'))
for c in r['verifications'][0]['results']: print(c['claim'],c['agrees'],c['outcome'],'|',c['reason'])
E
```

```
report.error(where, f"finding {n}: notebook {shown!r} is not in the entry")
                elif shown in present and tag:
                    cells = nbformat.read(entry_dir / shown, as_version=4).cells
                    if not any(tag in c.metadata.get("tags", []) for c in cells):
                        report.error(where, f"finding {n}: no cell tagged {tag!r} in {shown}")
        # A later review of an earlier attempt's findings (`findings_review`) rates those about the data, each once,
        # by its number in the record; an attempt that rates its own findings (pilot-18 on) has no such review.
        seen = set()
        for item in (attempt.get("findings_review") or {}).get("findings") or []:
            number, its = item["finding"], attempt.get("findings") or []
            if number > len(its) or number in seen:
                report.error(where, f"`findings_review` names finding {number} " + ("twice" if number in seen else
                                    f"and the record has {len(its)} findings"))
            elif its[number - 1].get("severity"):
                report.error(where, f"`findings_review` rates finding {number}, which the attempt rated itself")
            seen.add(number)
        # A verification round's review of a finding points at the finding by its number in the record.
        for r, rnd in enumerate(attempt.get("verifications") or [], 1):
            for item in rnd.get("findings") or []:
                if item["finding"] > len(attempt.get("findings") or []):
[... 107 more lines not kept]
```

**Agent calls Bash**

```bash
cd  head -100 transcripts/omelyusik-2026/verifier-1-report.md
```

```
# Verifier report, round 1: omelyusik-2026

**Basis**
- The claims file has 56 claims. The notebook tests 52 and blocks 4, and its ids match the claims file.
- My outcomes are 26 reproduced, 16 partially reproduced, 10 not reproduced and 4 blocked.
- Main test means order 5 filter, null N-a, quantile 0.95.
- Where the five seeds disagree, I take the majority and say so.
- `docs/protocol.md` and `docs/archives/` were not among my materials, so I worked from the instructions given to me.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| fig1b-performance | reproduced | 61.3, 28.2, 8.5 and 2.0% are all within tolerance. This is reading (b), kept trials. |
| behaviour-no-learning | reproduced | F(1, 4243) = 1.42, p = 0.23; logit p = 0.235. It uses 1415 trials, against the paper's 1469. |
| behaviour-no-position-effect | blocked (data_missing) | The archive has no item position or identity (section 4). |
| figs1-broadband-modulated | not_reproduced | At 2 SD, readings (a) and (c) give 0%. Reading (b) gives 90.3 and 94.4%, and MTG is outside 83 ± 8.3. The deposited flags match the paper, but they are not a test. |
| fig2a-lmfg-power | partially_reproduced | Beta falls in 2100-3400 ms. High gamma has no cluster (47.8 against a threshold of 76.2). |
| fig2b-single-trial-bursts | reproduced | The lowest mean rate in any cell is 0.03 bursts/s. Median durations are about 35 and 175 ms. |
| figs3-lmfg-delay-rate | reproduced | 1.74 and 0.038 bursts/s; all readings are within tolerance. |
[... 80 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 30,60p attempts/omelyusik-2026-01.yaml; python3 - <<'E'
import yaml
r=yaml.safe_load(open('attempts/omelyusik-2026-01.yaml'))
import json
nb=json.load(open('entries/omelyusik-2026/reproduce_omelyusik_2026.ipynb'))
md={}
cur=None
for c in nb['cells']:
    s=''.join(c['source'])
    for t in c['metadata'].get('tags',[]):
        if t.startswith('claim:'): cur=t[6:]
    if s.startswith('**Result:'): md[cur]=s
for o in r['outcomes']:
    n=o['notes']; m=md.get(o['claim'])
    if m:
        body=m.split('** ',1)[1]
        print(o['claim'], body.strip()==n.strip(), n[:0] if body.strip()==n.strip() else n)
    else: print(o['claim'],'NO MD')
c=yaml.safe_load(open('claims/omelyusik-2026.yaml'))
for x in c['claims']:
    if x['id'] in('figs9-pbc-bottom-up-performance','figs10-pbc-other-rois','figs11-top-pbc-performance','figs3-trial-by-trial-glme','figs12-mutual-information','figs8b-parallel-dynamics'): print(x['id'],x.get('criterion'),x.get('expected'))
E
head -110 claims/omelyusik-2026.yaml
```

```
outcomes:
- claim: fig1b-performance
  outcome: reproduced
  notebook: reproduce_omelyusik_2026.ipynb
  output: claim:fig1b-performance
  measured:
  - 61.3
  - 28.2
  - 8.5
  - 2.0
  notes: The means over the 7 subjects are 61.3, 28.2, 8.5 and 2.0% for 3, 2, 1 and 0 items correct, all
    within the printed spread of the paper's 56, 31, 11 and 2%. Only reading (b), the trials kept for
    analysis, can be tested. Counting trials within each channel first gives 61.3, 28.0, 8.7 and 2.0%.
    Reading (a), all trials performed, cannot be run on this dataset.
  deviations:
  - Uses the trials kept on at least one channel; the trials that were performed and then removed for
    artifacts are not in the dataset. Reading (a) of the criterion, all trials performed, is not tested.
- claim: behaviour-no-learning
  outcome: reproduced
  notebook: reproduce_omelyusik_2026.ipynb
[... 183 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u; python3 - <<'E'
import yaml
r=yaml.safe_load(open('attempts/omelyusik-2026-01.yaml'))
print([o['claim'] for o in r['outcomes'] if any('toolbox edges' in d for d in o.get('deviations',[]))])
raw=open('attempts/omelyusik-2026-01.yaml').read()
import io
for w in (105,110,100):
    d=yaml.safe_dump(r,sort_keys=False,allow_unicode=True,width=w)
    print(w,d==raw,len(d),len(raw))
for f in r['verifications'][0]['results']:
    if f['claim'] in('figs10-pbc-other-rois','figs9-pbc-bottom-up-performance','fig3c-rmtg-beta-burst-rate','figs11-top-pbc-performance'): print(f)
E
ls -la executed/omelyusik-2026/.venv/bin | head; executed/omelyusik-2026/.venv/bin/python -c "import numpy,scipy,astropy;print(numpy.__version__)"; which uv; sed -n 1,60p tools/entry.py | head -80; find . -name "attempt.schema.json" -not -path "./.git/*"
```

```
Tue Dec 29 16:10:56 UTC 2026
['fig2b-single-trial-bursts', 'figs3-lmfg-delay-rate', 'fig2c-lmfg-burst-rate', 'figs4c-rmfg-burst-rate', 'fig2d-lmfg-anticorrelation', 'figs4d-rmfg-anticorrelation', 'figs5-short-window-correlations', 'fig3c-rmtg-beta-burst-rate', 'figs3-rmtg-delay-rate', 'figs6c-lmtg-beta-late-delay', 'fig3d-rmtg-anticorrelation', 'figs6d-lmtg-anticorrelation', 'fig4a-lmfg-gamma-performance', 'fig4a-lmfg-beta-performance', 'fig4a-rmtg-beta-performance', 'fig4b-lmfg-period-averages', 'fig4b-rmtg-beta-period', 'figs7a-raw-rate-performance', 'figs7a-rmfg-lmtg-raw-rate', 'figs7bc-lmtg-gamma-incorrect', 'figs3-trial-by-trial-glme', 'figs16-scales-with-number-correct', 'figs8b-parallel-dynamics', 'fig5b-pbc-delay-raw', 'fig5c-pbc-top-down', 'fig5c-pbc-bottom-up', 'figs18-pbc-by-patient', 'fig5d-nonuniform-pairs', 'fig5d-preferred-phase', 'figs9-pbc-performance', 'figs9-pbc-bottom-up-performance', 'figs10-pbc-other-rois', 'figs11-top-pbc-performance', 'figs12-mutual-information', 'figs14c-missouri-burst-rates', 'figs14c-rmtg-beta-rate-cohorts', 'figs15c-missouri-lmfg-anticorrelation', 'figs15c-missouri-mtg-anticorrelation', 'figs15c-missouri-rmfg-positive', 'figs14e-missouri-pbc']
105 False 112279 112523
110 False 112037 112523
100 True 112523 112523
{'claim': 'fig3c-rmtg-beta-burst-rate', 'agrees': False, 'outcome': 'reproduced', 'reason': 'Borderline. The delay cluster is robust. The encoding cluster (17.1 against 17.4) passes in 3 of 5 seeds; the main seed alone gives partial.', 'response': "Kept as partially reproduced; the disagreement stands. The protocol takes the outcome under the claim's own seed and marks the claim seed_sensitive when the seeds differ, so a majority of seeds does not decide. Added a finer null (problem 7). With 10,000 permutations the encoding cluster has p = 0.0535, which gives the same outcome as the claim's own seed. Added the check without the RMTG channels whose coordinates are in the left hemisphere (problem 12): the outcome i
[... 77 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import json,subprocess
p=subprocess.run("find . -name attempt.schema.json -not -path './.git/*'",shell=True,capture_output=True,text=True).stdout.split()
s=json.load(open(p[0]))
def f(o):
    if isinstance(o,dict):
        for k in('proposed','verifications'):
            if k in o and isinstance(o[k],dict): print(k,json.dumps(o[k])[:4000])
        for v in o.values(): f(v)
    elif isinstance(o,list):
        for v in o: f(v)
f(s)
E
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json'))
def f(o):
    if isinstance(o,dict):
        for k in('proposed','verifications'):
            if k in o and isinstance(o[k],dict): print(k,json.dumps(o[k])[:4500])
        for v in o.values(): f(v)
    elif isinstance(o,list):
        for v in o: f(v)
f(s)
E
python3 - <<'E'
import json,os
nb=json.load(open('entries/omelyusik-2026/reproduce_omelyusik_2026.ipynb'))
# dev session script: definitions only
T=os.environ['TMPDIR']
src=[]
for i in (1,36,72,103,137):
    src.append(''.join(nb['cells'][i]['source']))
src.append(''.join(nb['cells'][166]['source']))
s177=''.join(nb['cells'][177]['source']).split('hit = {}')[0]; src.append(s177)
open(T+'/dev_base.py','w').write('\n'.join(src))
E
echo ok
```

```
verifications {"type": "array", "items": {"type": "object", "additionalProperties": false, "required": ["date", "kind", "by", "results"], "properties": {"date": {"type": "string", "format": "date"}, "kind": {"enum": ["agent", "person", "paper_author"]}, "by": {"type": "string"}, "results": {"type": "array", "items": {"type": "object", "additionalProperties": false, "required": ["claim", "agrees"], "properties": {"claim": {"type": "string"}, "agrees": {"type": "boolean"}, "reason": {"description": "The verifier's reason, in its own words.", "type": "string"}, "response": {"description": "What the author changed or replied, kept apart from the verifier's reason.", "type": "string"}, "outcome": {"description": "The outcome the verifier would give.", "enum": ["reproduced", "partially_reproduced", "not_reproduced", "blocked"]}}}}, "reviewed": {"description": "What was reviewed, e.g. a commit, when the attempt changed afterwards.", "type": "string"}, "findings": {"description": "From protocol pilot-18, in round 2: what the verifier said of each finding the record rates `critical` (docs/protocol.md, the attempt record).", "type": "array", "items": {"type": "object", "additionalProperties": false, "required": ["finding", "agrees"], "properties": {"finding": {"description": "The finding's number in this record's `findings`, from 1.", "type": "integer", "minimum": 1}, "agrees": {"description": "Whether the verifier agreed that the outputs show the finding and that it is critical.", "type": "boolean"}, "severity": {"description": "The severity the verifier would give, where it differs.", "enum": ["critical", "major", "minor", "none"]}, "reason": {"description": "The verifier's reason, in its own words.", "type": "string"}, "response": {"description": "What the author changed or replied.", "type": "string"}}}}}}}
proposed {"description": "A change of outcome found after the last verification round, held until a further round agrees with it.", "type": "object", "additionalProper
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u
cat > $TMPDIR/new_balanced.py <<'E'
def balanced_sets(claim, prs, extra=0, nth=0, per_pair=False, use=None, mismatch=False, kind="bursts"):
    """BALANCED PBC of the correct parts and the incorrect set, one row per part (or per pair), and their sizes."""
    rng = np.random.default_rng(seed(claim, extra + 2 * nth))
    C, I, size = [], [], []
    for k, (a, b) in enumerate(prs):
        c, i, m = owm.balanced_pbc(a, b, rng, kind, None if use is None else use[k], mismatch)
        size.append((len(owm.common(a, b, "correct")[0]), m, len(c)))
        C.append(c.mean(0, keepdims=True) if per_pair else c)
        I.append(np.repeat(i[None], 1 if per_pair else len(c), 0))
    return np.concatenate(C), np.concatenate(I), np.array(size)
def balanced_clusters(claim, C, I, base, extra=0, nth=0, null="a"):
    """Clusters of correct less incorrect."""
    st = starts_for()
    d = owm.window_means(less_base(C, *base), st) - owm.window_means(less_base(I, *base), st)
    return spans(cluster_test(d, seed(claim, extra + 2 * nth + 1), null)[0], st)
def balanced(claim, prs, base, extra=0, nth=0, per_pair=False, use=None, mismatch=False):
    """Clusters under N-a and N-b, and the PBC they come from."""
    C, I, size = balanced_sets(claim, prs, extra, nth, per_pair, use, mismatch)
    return *(balanced_clusters(claim, C, I, base, extra, nth, null) for null in "ab"), C, I, size
NB = {}   # clusters under N-b with the claim's own seed, by claim, test, baseline and rows
E
cat > $TMPDIR/edges.py <<'E'
# The claims whose own cell does not give an outcome with the toolbox's edge rule alone, or not with either variant.
KINDS = {"main": "bursts", "toolbox edges": "bursts_edge", "toolbox edges, order 6": "bursts_code"}
BASES = ((400, 600), (200, 800))
edge_outcomes = {}
def put(claim, name, outcome, text):
    edge_outcomes.setdefault(claim, {})[name] = outcome
    print(f"{claim}, {name}: {text} -> {outcome}")
def small(res): return {k: {t: p < 0.05 for t, (_, p) in v.items()} for k, v in res.items()}
def pv(res, coding=ADOPTED): return ", ".join(f"{t} p = {p:.4f}" for t, (_, p) in res[coding].items())
def all_codings(cells, s, codings=CODINGS): return {k: owm.glme(cells, s, r) for k, r in codings.items()}
def by_all(rule, codings=CODINGS):
    o = {k: rule(k) for k in codings}
    return o[ADOPTED], "every coding agrees" if len(set(o.values())) == 1 else "by coding " + "; ".join(f"{k.replace('G-a, ref ', '')}: {v}" for k, v in o.items())
for name, kind in KINDS.items():
    low = min(owm.trial_rates(select(chans, r), b, p, PERIODS, "out", kind).mean(0).min() for r in ROIS for b in ("beta", "gamma") for p in ("correct", "incorrect"))
    put("fig2b-single-trial-bursts", name, REP if low > 0 else NOT, f"lowest mean rate {low:.4f} bursts/s")
    for claim, region, want in (("figs3-lmfg-delay-rate", "LMFG", {"gamma": (1.7, 0.98), "beta": (0.04, 0.02)}), ("figs3-rmtg-delay-rate", "RMTG", {"gamma": (0.72, 0.23), "beta": (0.19, 0.1)})):
        v = {b: owm.trial_rates(select(chans, region), b, "correct", PERIODS, "out", kind)[:, 2].mean() for b in want}
        put(claim, name, REP if all(abs(v[b] - m) <= tol for b, (m, tol) in want.items()) else NOT, f"high gamma {v['gamma']:.3f}, beta {v['beta']:.3f} bursts/s (delay to 6000 ms, bursts across the border left out)")
    x, y = (rate(select(chans, "LMFG"), b, "correct", kind) for b in ("beta", "gamma"))
    r, p = (np.array(v) for v in zip(*(owm.spearman_rows(x[:, s:s + 150], y[:, s:s + 150]) for s in np.arange(0, T - 149, 15))))
    both_ = (((p < 0.05) & (r > 0)).any(1) & ((p < 0.05) & (r < 0)).any(1)).mean()
    put("figs5-short-window-correlations", name, REP if both_ > 0.5 else NOT, f"windows with a positive and a negative LMFG channel {100 * both_:.0f}%")
    v = [owm.spearman_rows(*(rate(select(chans, r_), b, "correct", kind).mean(0)[None, :stop] for r_, b in ab)) for ab in ((("LMFG", "gamma"), ("RMTG", "beta")), (("LMFG", "beta"), ("RMTG", "gamma"))) for stop in (T, 6300)]
    ok = [q[0][0] > 0 and q[1][0] < 0.05 for q in v]
    put("figs8b-parallel-dynamics", name, REP if all(ok) else PART if all(ok[:2]) or all(ok[2:]) else NOT, "r = " + ", ".join(f"{q[0][0]:+.3f}" for q in v) + " (each pair to the trial's end and to 6300 ms)")
    t = {b: all_codings(*rate_cells(chans, "LMFG", b, "sub", kind)) for b in ("beta", "gamma")}
    o, how = by_all(lambda k: NOT if any(any(small(t[b])[k].values()) for b in t) else REP)
    put("fig4b-lmfg-period-averages", name, o, f"beta {pv(t['beta'])}; high gamma {pv(t['gamma'])}; {how}")
    t = {b: all_codings(*rate_cells(chans, "RMTG", b, "sub", kind)) for b in ("beta", "gamma")}
    s = {b: small(t[b]) for b in t}
    o = {k: NOT if not s["beta"][k]["period"] else PART if s["beta"][k]["performance"] or s["beta"][k]["interaction"] or any(s["gamma"][k].values()) else REP for k in CODINGS}
    put("fig4b-rmtg-beta-period", name, NOT if NOT in o.values() else REP if set(o.values()) == {REP} else PART, f"beta {pv(t['beta'])}; high gamma {pv(t['gamma'])}; by coding " + "; ".join(f"{k.replace('G-a, ref ', '')}: {v_}" for k, v_ in o.items()))
    y = {(r_, b): rate_cells(chans, r_, b, "raw", kind) for r_ in ROIS for b in ("beta", "gamma")}
    t = {k: all_codings(*v_) for k, v_ in y.items()}
    s = {k: small(v_) for k, v_ in t.items()}
    diff = {b: float((y["RMTG", b][0][:, :, 0] - y["RMTG", b][0][:, :, 1]).mean()) for b in ("beta", "gamma")}
    def raw_rule(k):
        beta = s["RMTG", "beta"][k]["performance"] and diff["beta"] > 0
        gamma = s["RMTG", "gamma"][k]["performance"] and diff["gamma"] < 0
        return REP if beta and gamma and not any(any(s["LMFG", b][k].values()) for b in ("beta", "gamma")) else PART if beta else NOT
    o, how = by_all(raw_rule)
    put("figs7a-raw-rate-performance", name, o, f"RMTG beta {diff['beta']:+.4f}, {pv(t['RMTG', 'beta'])}; RMTG high gamma {diff['gamma']:+.4f}, {pv(t['RMTG', 'gamma'])}; LMFG beta {pv(t['LMFG', 'beta'])}; LMFG high gamma {pv(t['LMFG', 'gamma'])}; {how}")
    def other_rule(k):
        want = {("RMFG", "beta", "performance"), ("LMTG", "gamma", "period"), ("LMTG", "beta", "period")}
        found = {(r_, b, term) for r_ in ("RMFG", "LMTG") for b in ("beta", "gamma") for term, yes in s[r_, b][k].items() if yes}
        return REP if found == want else PART if found & want else NOT
    o, how = by_all(other_rule)
    put("figs7a-rmfg-lmtg-raw-rate", name, o, f"RMFG beta {pv(t['RMFG', 'beta'])}; LMTG high gamma {pv(t['LMTG', 'gamma'])}; LMTG beta {pv(t['LMTG', 'beta'])}; {how}")
    trial = {}
    for d_name, periods in RATE_PERIODS.items():
        for cut in ("out", "in"):
            (b, s_), (g, _) = rate_cells(chans, "RMTG", "beta", "trial", kind, periods, cut), rate_cells(chans, "LMFG", "gamma", "trial", kind, periods, cut)
            t_ = all_codings(b, s_)
            qb, qg = (tukey([q[:, i, j] for j in (0, 1) for i in (0, 1, 2)]) for q in (b, g))
            good = [qb[0, 2] < 0.05 and b[:, 2, 0].mean() > b[:, 0, 0].mean(), qb[2, 5] < 0.05 and b[:, 2, 0].mean() > b[:, 2, 1].mean(), qg[0, 2] < 0.05 and g[:, 2, 0].mean() > g[:, 0, 0].mean()]
            def trial_rule(k):
                main = [small(t_)[k][n] for n in ("period", "performance")]
                return REP if all(main) and all(good) else PART if any(main) and any(good) else NOT
            trial[d_name, cut] = by_all(trial_rule), f"RMTG beta {pv(t_)}; Tukey RMTG beta F to D p = {qb[0, 2]:.4f}, D correct against incorrect p = {qb[2, 5]:.4f}, LMFG high gamma F to D p = {qg[0, 2]:.4f}"
    (o, how), text = trial["D to 6000", "out"]
    put("figs3-trial-by-trial-glme", name, o, f"{text}; {how}; the four readings of the periods {[v_[0][0] for v_ in trial.values()]}")
    m = {(r_, b, low_): period_means(less_base(rate(select(chans, r_), b, "correct", kind), 200, 800) - less_base(rate(select(chans, r_), b, low_, kind), 200, 800))[:, 2].mean() for r_, b in (("LMFG", "gamma"), ("RMTG", "beta")) for low_ in ("incorrect", "under3")}
    ok = [m[q + ("incorrect",)] > m[q + ("under3",)] > 0 for q in (("LMFG", "gamma"), ("RMTG", "beta"))]
    put("figs16-scales-with-number-correct", name, REP if all(ok) else PART if any(ok) else NOT, "delay, fewer than 2 and fewer than 3 correct: " + ", ".join(f"{' '.join(k[:2])} {v_:+.5f}" for k, v_ in m.items()))
    v = {c: rate(select(chans, "RMTG", recs), "beta", "correct", kind) for c, recs in (("Utah", UTAH), ("Missouri", MISSOURI))}
    v = {span: [float(q[:, a:b].mean()) for q in v.values()] for span, (a, b) in {"delay": (2500, 6000), "whole trial": (0, T)}.items()}
    put("figs14c-rmtg-beta-rate-cohorts", name, REP if any(all(abs(q - 0.04) <= 0.005 for q in w) for w in v.values()) else NOT, "Utah and Missouri: " + "; ".join(f"{k} {w[0]:.4f} and {w[1]:.4f}" for k, w in v.items()))
    m = period_means(pbc_of(TOP, kind)); p = tukey(m.T)
    put("fig5b-pbc-delay-raw", name, REP if p[0, 2] < 0.05 and m[:, 2].mean() > m[:, 0].mean() else NOT, f"F E D {m.mean(0).round(4).tolist()}, Tukey F-D p = {p[0, 2]:.1e}")
    pct, near_ = {}, {}
    for direction, prs in (("LMFG phase, RMTG bursts", TOP), ("RMTG phase, LMFG bursts", BOTTOM)):
        n = np.stack([pbc(a, b, "correct", kind)[1][3000:5500].sum(0) for a, b in prs])
        p = np.array([rayleightest(np.deg2rad(np.repeat(EDGES, q.astype(int)))) for q in n])
        for reading, thr in (("a", 0.05 / 66), ("b", 0.05 / (66 * 4500))):
            two = EDGES[np.argsort(-(n[p < thr] / n[p < thr].sum(1, keepdims=True)).mean(0))[:2]].tolist()
            pct[direction, reading], near_[direction, reading] = 100 * (p < thr).mean(), (near(two, WANT[direction]), two)
    mean = {q: np.mean([w for (_, r_), w in pct.items() if r_ == q]) for q in "ab"}
    put("fig5d-nonuniform-pairs", name, REP if any(abs(w - 13) <= 1.3 for w in mean.values()) else NOT, f"mean of the two directions, reading (a) {mean['a']:.1f}%, (b) {mean['b']:.1f}%")
    put("fig5d-preferred-phase", name, REP if any(all(near_[d, q][0] for d in WANT) for q in "ab") else PART if any(near_["LMFG phase, RMTG bursts", q][0] for q in "ab") else NOT, "two highest bins " + "; ".join(f"{d}, ({q}) {w[1]}" for (d, q), w in near_.items()))
    v = np.array([[[owm.mutual_information(a, b, q, w, kind) for q in ("correct", "incorrect")] for w in WIN] for a, b in TOP])
    t = [all_codings(v[..., k], [a["subject"] for a, _ in TOP], CODE4) for k in (0, 1)]
    o = [by_all(lambda c: NOT if any(small(t_)[c].values()) else REP, CODE4) for t_ in t]
    put("figs12-mutual-information", name, o[0][0] if o[0][0] == o[1][0] else "blocked, as the estimators disagree", "; ".join(f"({e}) {pv(t_)}; {how}" for e, t_, (_, how) in zip("ab", t, o)))

def held(prs, claim, kind, nth, want, e):
    C, I, _ = balanced_sets(claim, prs, e, nth, kind=kind)
    return {b: balanced_clusters(claim, C, I, b, e, nth) for b in BASES}
jobs = [(c, prs, name, e) for c, prs in (("figs9-pbc-performance", TOP), ("figs9-pbc-bottom-up-performance", BOTTOM)) for name in KINDS for e in SEEDS]
def run9(j): return held(j[1], j[0], KINDS[j[2]], 0, None, j[3])
with multiprocessing.get_context("fork").Pool(4) as pool:
    res9 = pool.map(run9, range(0)) if not jobs else [None] * 0
E
echo
```

```
Tue Dec 29 16:12:05 UTC 2026
```

**Agent calls Bash**

```bash
cd 
python3 - <<'E'
import os
T=os.environ['TMPDIR']
s=open(T+'/edges.py').read()
s=s[:s.index('def held(')]
s+='''TESTS9 = {"figs9-pbc-performance": (TOP, (1, *D_)), "figs9-pbc-bottom-up-performance": (BOTTOM, (-1, 1000, 1500))}
tops = {name: {g: [prs[i] for i in top20(prs, by, kind=kind)] for g, (prs, by) in GROUPS.items()} for name, kind in KINDS.items()}
jobs = [(c, name, g, n, e) for name in KINDS for e in SEEDS for c, g, n in [(c, None, 0) for c in TESTS9] + [("figs11-top-pbc-performance", g, n) for n, g in enumerate(GROUPS)]]
def run_job(i):
    c, name, g, n, e = jobs[i]
    C, I, _ = balanced_sets(c, TESTS9[c][0] if g is None else tops[name][g], e, n, kind=KINDS[name])
    return [balanced_clusters(c, C, I, b, e, n) for b in BASES]
with multiprocessing.get_context("fork").Pool(4) as pool:
    done = dict(zip(jobs, pool.map(run_job, range(len(jobs)))))
for name in KINDS:
    for c, (_, want) in TESTS9.items():
        ok = [[has(done[c, name, None, 0, e][n], *want) for e in SEEDS] for n in (0, 1)]
        put(c, name, REP if ok[0][0] or ok[1][0] else NOT, "own seed " + " and ".join(f"{show(done[c, name, None, 0, 0][n])} with baseline {BASES[n]}" for n in (0, 1)) + f"; the claim holds under {sum(ok[0])} and {sum(ok[1])} of 5 seeds")
    first, second, *rest = GROUPS
    v = {(rank, BASES[n]): [sum(has(done["figs11-top-pbc-performance", name, g, list(GROUPS).index(g), e][n], 1, *D_) for g in (head, *rest)) for e in SEEDS] for rank, head in (("(a)", first), ("(b)", second)) for n in (0, 1)}
    put("figs11-top-pbc-performance", name, [NOT, PART, PART, REP][v["(a)", BASES[0]][0]], f"comparisons of 3 with a delay cluster, by seed, ranking and baseline {v}")
print("\\nClaims whose outcome differs from the main one:")
for c, o in edge_outcomes.items():
    if len(set(o.values())) > 1: print("  ", c, o)
print("same under all three:", [c for c, o in edge_outcomes.items() if len(set(o.values())) == 1])
'''
open(T+'/edges.py','w').write(s)
b=open(T+'/dev_base.py').read()
i=b.index('def balanced(claim'); j=b.index('def balanced_report(')
b=b[:i]+open(T+'/new_balanced.py').read()+b[j:]
b=b.replace('def top20(prs, by, use=None):','def top20(prs, by, use=None, kind="bursts"):').replace('b["bursts"]["gamma"][j[u]]','b[kind]["gamma"][j[u]]')
assert 'b[kind]["gamma"][j[u]]' in b
import json
nb=json.load(open('entries/omelyusik-2026/reproduce_omelyusik_2026.ipynb'))
g=lambda i:''.join(nb['cells'][i]['source'])
b+='\n'+'\n'.join(l for l in g(164).split('\n')[:2])+'\nEDGES = np.arange(-180, 180, 20)\n'+'\n'.join(g(182).split('\n')[:2])
b+='\ntop, bottom = pbc_of(TOP), pbc_of(BOTTOM)\n'
open(T+'/dev_base.py','w').write(b)
E
mkdir -p $TMPDIR/dev; cat > $TMPDIR/dev/run1.py <<'E'
import sys,os,time
sys.path.insert(0,'entries/omelyusik-2026')
import matplotlib; matplotlib.use('Agg')
T=os.environ['TMPDIR']
if __name__=='__main__':
    exec(compile(open(T+'/dev_base.py').read(),'base','exec'))
    t0=time.time()
    exec(compile(open(T+'/'+sys.argv[1]).read(),sys.argv[1],'exec'))
    print('time',time.time()-t0)
E
export OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1; time executed/omelyusik-2026/.venv/bin/python $TMPDIR/dev/run1.py edges.py > $TMPDIR/edges.out 2>&1; tail -c 27000 $TMPDIR/edges.out
```

```
real	0m26.810s
user	1m2.828s
sys	0m5.252s
143 channels of 14 recordings from ds006136 snapshot 1.0.1, 21 s
Traceback (most recent call last):
  File "/tmp/claude-1001/dev/run1.py", line 8, in <module>
    exec(compile(open(T+'/'+sys.argv[1]).read(),sys.argv[1],'exec'))
                      ~^~~~
TypeError: unsupported operand type(s) for +: 'int' and 'str'
```

**Agent**

The name `T` clashed with the helper's constant, so that run died before the analysis started. I'll cache the loaded recordings once, then run the three burst-detection variants in parallel.

**Agent calls Bash**

```bash
cd  export OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
cat > $TMPDIR/dev/cache.py <<'E'
import sys,os,pickle
sys.path.insert(0,'entries/omelyusik-2026')
import owm
if __name__=='__main__':
    f=owm.list_files(); c,h=owm.load_all(f,owm.UTAH+owm.MISSOURI)
    for x in c: x['lfp']=None
    pickle.dump((f,c,h),open(os.environ['TMPDIR']+'/chans.pkl','wb'),4)
E
cat > $TMPDIR/dev/run1.py <<'E'
import sys,os,time
sys.path.insert(0,'entries/omelyusik-2026')
import matplotlib; matplotlib.use('Agg')
TMP=os.environ['TMPDIR']
if __name__=='__main__':
    import pickle, resource
    b=open(TMP+'/dev_base.py').read()
    b=b.replace("files = owm.list_files()\nchans, headers = owm.load_all(files, UTAH + MISSOURI)","files, chans, headers = pickle.load(open(TMP+'/chans.pkl','rb'))")
    exec(compile(b,'base','exec'))
    s=open(TMP+'/'+sys.argv[1]).read()
    for r in sys.argv[2:]:
        a,c=r.split('=>'); assert a in s,a; s=s.replace(a,c)
    t0=time.time()
    exec(compile(s,sys.argv[1],'exec'))
    print('time',time.time()-t0,'rss GB',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
E
P=executed/omelyusik-2026/.venv/bin/python
$P $TMPDIR/dev/cache.py; ls -la $TMPDIR/chans.pkl; free -g|sed -n 2p
K='KINDS = {"main": "bursts", "toolbox edges": "bursts_edge", "toolbox edges, order 6": "bursts_code"}'
time ( $P $TMPDIR/dev/run1.py edges.py "$K=>KINDS = {\"main\": \"bursts\"}" 'Pool(4)=>Pool(1)' > $TMPDIR/e1.out 2>&1 &
$P $TMPDIR/dev/run1.py edges.py "$K=>KINDS = {\"toolbox edges\": \"bursts_edge\"}" 'Pool(4)=>Pool(1)' > $TMPDIR/e2.out 2>&1 &
$P $TMPDIR/dev/run1.py edges.py "$K=>KINDS = {\"toolbox edges, order 6\": \"bursts_code\"}" 'Pool(4)=>Pool(1)' > $TMPDIR/e3.out 2>&1 & wait )
for i in 1 2 3; do cat $TMPDIR/e$i.out; echo; done
```

```
-rw-r--r-- 1 runner runner 1313205335 Dec 29 16:13 /tmp/claude-1001/chans.pkl
Mem:              15           1           8           0           5          13

real	0m33.296s
user	1m28.344s
sys	0m5.297s
143 channels of 14 recordings from ds006136 snapshot 1.0.1, 1 s
fig2b-single-trial-bursts, main: lowest mean rate 0.0305 bursts/s -> reproduced
figs3-lmfg-delay-rate, main: high gamma 1.743, beta 0.038 bursts/s (delay to 6000 ms, bursts across the border left out) -> reproduced
figs3-rmtg-delay-rate, main: high gamma 0.721, beta 0.188 bursts/s (delay to 6000 ms, bursts across the border left out) -> reproduced
figs5-short-window-correlations, main: windows with a positive and a negative LMFG channel 88% -> reproduced
figs8b-parallel-dynamics, main: r = +0.633, +0.624, +0.227, +0.203 (each pair to the trial's end and to 6300 ms) -> reproduced
fig4b-lmfg-period-averages, main: beta period p = 0.0361, performance p = 0.9510, interaction p = 0.0557; high gamma period p = 0.3659, performance p = 0.8168, interaction p = 0.4281; every coding agrees -> not reproduced
fig4b-rmtg-beta-period, main: beta period p = 0.0476, performance p = 0.9111, interaction p = 0.3572; high gamma period p = 0.5294, performance p = 0.6656, interaction p = 0.9493; by coding F correct: reproduced; F incorrect: reproduced; E correct: reproduced; E incorrect: reproduced; D correct: partially reproduced; D incorrect: partially reproduced; G-b, effects: partially reproduced -> partially reproduced
figs7a-raw-rate-performance, main: RMTG beta +0.0168, period p = 0.1507, performance p = 0.0127, interaction p = 0.5289; RMTG high gamma -0.0062, period p = 0.4650, performance p = 0.0303, interaction p = 0.9393; LMFG beta period p = 0.0405, performance p = 0.4278, interaction p = 0.0617; LMFG high gamma period p = 0.3653, performance p = 0.9938, interaction p = 0.4276; every coding agrees -> partially reproduced
figs7a-rmfg-lmtg-raw-rate, main: RMFG beta period p = 0.2364, performance p = 0.0087, interacti
[... 64 more lines not kept]
```

**Agent calls Bash**

```bash
cd  export OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
cat > $TMPDIR/control.py <<'E'
# The seven outcomes that change, with the same number of other channels left out. Utah: every choice of 3 of the 6 RMTG channels of P6
# that are not in doubt, which also leaves 27 channels and 48 pairs. Missouri: every choice of 4 of the 12 channels.
from itertools import combinations
P6 = [c["name"] for c in select(chans, "RMTG", ["P6"])]
OTHER = [n for n in P6 if n not in ODD]
SETS_OUT = [tuple(n for n in ODD if n in P6)] + list(combinations(OTHER, len(P6) - len(OTHER)))
COUNTS = {"LMFG phase, RMTG bursts": (TOP, 1), "RMTG phase, LMFG bursts": (BOTTOM, 0)}   # pairs, and which member is in RMTG
COUNTS = {d: (prs, k, np.stack([pbc(a, b)[1][3000:5500].sum(0) for a, b in prs])) for d, (prs, k) in COUNTS.items()}
RAYLEIGH = {d: np.array([rayleightest(np.deg2rad(np.repeat(EDGES, q.astype(int)))) for q in n]) for d, (_, _, n) in COUNTS.items()}
def without(i):
    out = SETS_OUT[i]
    cs, o = [c for c in select(chans, "RMTG") if c["name"] not in out], {}
    b, g = (fixtest(np.stack([c["power"][k] for c in cs]), "fig3a-rmtg-power", n) for n, k in enumerate(("beta", "gamma")))
    o["fig3a-rmtg-power"] = NOT if not has(g, -1, *E_) else REP if not (has(g, 0, *D_) or has(b, 0, *E_) or has(b, 0, *D_)) else PART
    left_ = [c for c in chans if c["name"] not in out]
    t = {b: {k: {n: p < 0.05 for n, (_, p) in owm.glme(*rate_cells(left_, "RMTG", b, "sub"), r).items()} for k, r in CODINGS.items()} for b in ("beta", "gamma")}
    v = {NOT if not t["beta"][k]["period"] else PART if t["beta"][k]["performance"] or t["beta"][k]["interaction"] or any(t["gamma"][k].values()) else REP for k in CODINGS}
    o["fig4b-rmtg-beta-period"] = NOT if NOT in v else REP if v == {REP} else PART
    y, s = rate_cells(left_, "RMTG", "beta", "trial")
    e, q = owm.glme(y, s, CODINGS[ADOPTED]), tukey([y[:, i, j] for j in (0, 1) for i in (0, 1, 2)])
    o["figs3-trial-by-trial-glme"] = PART if min(e["period"][1], e["performance"][1]) < 0.05 and min(q[0, 2], q[2, 5]) < 0.05 else NOT   # the LMFG comparison fails in any case
    keep = np.array([a["name"] not in out for a, _ in BOTTOM])
    b = fixtest(bottom[keep], "fig5c-pbc-bottom-up")
    o["fig5c-pbc-bottom-up"] = NOT if has(b, 0, *E_) or has(b, 0, *D_) else REP
    ok = {}
    for d, (prs, k, n) in COUNTS.items():
        kept = np.array([pr[k]["name"] not in out for pr in prs])
        for reading, thr in (("a", 0.05 / kept.sum()), ("b", 0.05 / (kept.sum() * 4500))):
            m = n[kept & (RAYLEIGH[d] < thr)]
            ok[d, reading] = len(m) > 0 and near(EDGES[np.argsort(-(m / m.sum(1, keepdims=True)).mean(0))[:2]].tolist(), WANT[d])
    first = "LMFG phase, RMTG bursts"
    o["fig5d-preferred-phase"] = REP if any(all(ok[d, r] for d in WANT) for r in "ab") else PART if any(ok[first, r] for r in "ab") else NOT
    prs = [pr for pr in BOTTOM if pr[0]["name"] not in out]
    C, I, _ = balanced_sets("figs9-pbc-bottom-up-performance", prs)
    o["figs9-pbc-bottom-up-performance"] = REP if any(has(balanced_clusters("figs9-pbc-bottom-up-performance", C, I, b, 0), -1, 1000, 1500) for b in BASES) else NOT
    return o
with multiprocessing.get_context("fork").Pool(4) as pool:
    control = pool.map(without, range(len(SETS_OUT)))
recorded = {"fig3a-rmtg-power": PART, "fig4b-rmtg-beta-period": PART, "figs3-trial-by-trial-glme": PART, "fig5c-pbc-bottom-up": NOT, "fig5d-preferred-phase": REP, "figs9-pbc-bottom-up-performance": NOT}
print(f"Utah, 3 of the 9 RMTG channels of P6 left out: outcome in the main analysis, without the 3 in doubt, and over the {len(SETS_OUT) - 1} choices of 3 others")
for c, main in recorded.items():
    v = [o[c] for o in control]
    print(f"   {c}: {main}; {v[0]}; " + ", ".join(f"{k} {v[1:].count(k)}" for k in (REP, PART, NOT) if k in v[1:]) + f"; another outcome than the main one in {sum(k != main for k in v[1:])} of {len(v) - 1}")
u = rate(select(chans, "RMTG"), "beta")[:, 2500:6000].mean(1)
names_m = [c["name"] for c in select(chans, "RMTG", MISSOURI)]
m = rate(select(chans, "RMTG", MISSOURI), "beta")[:, 2500:6000].mean(1)
v = np.array([np.delete(m, k).mean() for k in combinations(range(len(m)), 4)])
now = m[[n not in ODD for n in names_m]].mean()
print(f"Missouri, 4 of the 12 RMTG channels left out, mean beta rate in the delay: without the 4 in doubt {now:.4f}; over all {len(v)} choices of 4, {v.min():.4f} to {v.max():.4f}, "
      f"outside 0.04 ± 0.005 in {100 * np.mean(np.abs(v - 0.04) > 0.005):.0f}%, as low as without those in doubt in {int((v <= now + 1e-9).sum())}")
E
python3 - <<'E'
import json,os
T=os.environ['TMPDIR']
nb=json.load(open('entries/omelyusik-2026/reproduce_omelyusik_2026.ipynb'))
s=''.join(nb['cells'][201]['source']).split('\n')
pre='\n'.join([s[0],'st = starts_for()',[l for l in s if l.startswith('def fixtest')][0],'BASES = ((400, 600), (200, 800))'])
open(T+'/control_dev.py','w').write(pre+'\n'+open(T+'/control.py').read())
E
time executed/omelyusik-2026/.venv/bin/python $TMPDIR/dev/run1.py control_dev.py
python3 - <<'E'
import yaml
c=yaml.safe_load(open('claims/omelyusik-2026.yaml'))
for x in c['claims']:
    if x['id'] in('fig4b-lmfg-period-averages','fig4b-rmtg-beta-period','figs7a-raw-rate-performance','figs7a-rmfg-lmtg-raw-rate','fig5d-preferred-phase','figs9-pbc-performance'): print(x['id'],x.get('criterion'))
E
```

```
143 channels of 14 recordings from ds006136 snapshot 1.0.1, 1 s
Utah, 3 of the 9 RMTG channels of P6 left out: outcome in the main analysis, without the 3 in doubt, and over the 20 choices of 3 others
   fig3a-rmtg-power: partially reproduced; not reproduced; reproduced 13, not reproduced 7; another outcome than the main one in 20 of 20
   fig4b-rmtg-beta-period: partially reproduced; not reproduced; reproduced 1, partially reproduced 4, not reproduced 15; another outcome than the main one in 16 of 20
   figs3-trial-by-trial-glme: partially reproduced; not reproduced; partially reproduced 15, not reproduced 5; another outcome than the main one in 5 of 20
   fig5c-pbc-bottom-up: not reproduced; reproduced; reproduced 3, not reproduced 17; another outcome than the main one in 3 of 20
   fig5d-preferred-phase: reproduced; partially reproduced; reproduced 10, partially reproduced 7, not reproduced 3; another outcome than the main one in 10 of 20
   figs9-pbc-bottom-up-performance: not reproduced; reproduced; reproduced 17, not reproduced 3; another outcome than the main one in 17 of 20
Missouri, 4 of the 12 RMTG channels left out, mean beta rate in the delay: without the 4 in doubt 0.0229; over all 495 choices of 4, 0.0224 to 0.0504, outside 0.04 ± 0.005 in 53%, as low as without those in doubt in 4
time 10.640214204788208 rss GB 1.48592

real	0m16.352s
user	0m37.808s
sys	0m1.777s
fig4b-lmfg-period-averages A claim of absence, judged on the paper's test. The 1/trial RATE less its mean over 200 to 800 ms, averaged over F, E and D (PERIODS), per channel and performance (72 values); GLME. Reproduced when none of the three terms has p < 0.05 for either band. The main result is G-a, the model as the paper's script runs it; G-b is shown as a variant.
fig4b-rmtg-beta-period As fig4b-lmfg-period-averages, for RMTG. Reproduced when period has p < 0.05 for beta, and performance and the interaction for beta and all three terms for high gamma do not. Partially reproduced when the p
[... 4 more lines not kept]
```

**Agent**

The control matters. Leaving out three other P6 channels changes most of the same outcomes, so those changes mostly reflect having fewer channels, not wrong labels. I'll now build the notebook edits.

**Agent calls Bash**

```bash
cd  date -u
python3 - <<'E'
import json,os
T=os.environ['TMPDIR']
s=open(T+'/control.py').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r('SETS_OUT = [tuple(','SETS_OUT = [(), tuple(')
i=s.index('recorded = {'); j=s.index('u = rate(')
s=s[:i]+'''print(f"Utah, 3 of the 9 RMTG channels of P6 left out: outcome with all channels, without the 3 in doubt, and over the {len(SETS_OUT) - 2} choices of 3 others")
for c, main in control[0].items():
    v = [o[c] for o in control[2:]]
    print(f"   {c}: {main}; {control[1][c]}; " + ", ".join(f"{k} {v.count(k)}" for k in (REP, PART, NOT) if k in v) + f"; not the outcome with all channels in {sum(k != main for k in v)} of {len(v)}")
'''+s[j:]
r('u = rate(select(chans, "RMTG"), "beta")[:, 2500:6000].mean(1)\n','')
open(T+'/control.py','w').write(s)
nb=json.load(open('entries/omelyusik-2026/reproduce_omelyusik_2026.ipynb'))
g=''.join(nb['cells'][201]['source']).split('\n')
open(T+'/control_dev.py','w').write('\n'.join([g[0],'st = starts_for()',[l for l in g if l.startswith('def fixtest')][0],'BASES = ((400, 600), (200, 800))'])+'\n'+s)
# sidecar over all recordings
open(T+'/sidecar.py','w').write('''print("\\nevery recording: RecordingDuration, seconds of the EDF, channel types, SoftwareFilters, channels in the trialids table and in the EDF")
for r in UTAH + MISSOURI:
    p, h = owm.paths(r), headers[r]
    meta, ch, ids = json.loads(owm.fetch(files[p["json"]]["url"])), owm.tsv(files, p["channels"]), owm.tsv(files, p["ids"])
    print(f"   {r}: {meta['RecordingDuration']}, {h['n_records'] * h['record_s']:.0f}, {'/'.join(sorted(set(ch['type'])))}, {meta['SoftwareFilters']}, {ids.groupby(['region', 'channel']).ngroups}, {len(ch)}")
''')
E
P=executed/omelyusik-2026/.venv/bin/python; export OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
(time $P $TMPDIR/dev/run1.py control_dev.py) & $P $TMPDIR/dev/run1.py sidecar.py & wait
```

```
Tue Dec 29 16:15:34 UTC 2026
143 channels of 14 recordings from ds006136 snapshot 1.0.1, 1 s
143 channels of 14 recordings from ds006136 snapshot 1.0.1, 1 s

every recording: RecordingDuration, seconds of the EDF, channel types, SoftwareFilters, channels in the trialids table and in the EDF
   P1: 6499, 1489, EEG, n/a, 18, 18
   P2: 6499, 1547, EEG, n/a, 7, 7
   P3: 6499, 1021, EEG, n/a, 8, 8
   P4: 6499, 774, EEG, n/a, 9, 9
   P5: 6499, 1229, EEG, n/a, 14, 14
   P6: 6499, 1378, EEG, n/a, 17, 17
   P7: 6499, 1508, EEG, n/a, 12, 12
   MU1: 6499, 598, EEG, n/a, 16, 6
   MU2-s1: 6499, 683, EEG, n/a, 11, 8
   MU2-s2: 6499, 501, EEG, n/a, 11, 9
   MU3: 6499, 702, EEG, n/a, 22, 5
   MU4: 6499, 657, EEG, n/a, 10, 7
   MU5: 6499, 696, EEG, n/a, 14, 11
   MU6: 6499, 689, EEG, n/a, 15, 12
time 6.55560827255249 rss GB 1.48542
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd 
cat > $TMPDIR/apply.py <<'E'
import json,os,subprocess,yaml,re
T=os.environ['TMPDIR']; NB='entries/omelyusik-2026/reproduce_omelyusik_2026.ipynb'; REC='attempts/omelyusik-2026-01.yaml'
OWM='entries/omelyusik-2026/owm.py'; RD='entries/omelyusik-2026/README.md'
head=lambda p: subprocess.run(['git','show','HEAD:'+p],capture_output=True,text=True,check=True).stdout
raw=head(NB); nb=json.loads(raw)
IND=1
def dump(n): return json.dumps(n,indent=IND,ensure_ascii=False)+'\n'
assert dump(nb).strip()==raw.strip(), 'format'
get=lambda i:''.join(nb['cells'][i]['source'])
def put(i,s): nb['cells'][i]['source']=s.splitlines(keepends=True)
def sub(i,*prs):
    s=get(i)
    for a,b in prs:
        assert s.count(a)==1,(i,s.count(a),a); s=s.replace(a,b)
    put(i,s)

# ---- code
sub(12,('for r in ("P1", "MU3"):\n','for r in ("P1", "MU3"):   # two recordings in full\n')); put(12,get(12).rstrip('\n')+'\n'+open(T+'/sidecar.py').read().rstrip('\n'))
sub(125,('by_coding(rule)\n','by_coding(rule, final=False)\n'))
s=get(166); i=s.index('def balanced(claim'); j=s.index('def balanced_report(')
put(166,s[:i]+open(T+'/new_balanced.py').read()+s[j:])
sub(166,('            sp, nb, C, I, size = runs_[0]\n','            sp, nb, C, I, size = runs_[0]\n            NB[claim, nth, base, one] = nb\n'))
sub(171,('balanced_mismatch("figs9-pbc-bottom-up-performance", BOTTOM)\n','''print("outcome with the code's null N-b, claim's own seed, all parts pooled:", {b: REP if has(NB["figs9-pbc-bottom-up-performance", 0, b, False], -1, 1000, 1500) else NOT for b in ((400, 600), (200, 800))})
balanced_mismatch("figs9-pbc-bottom-up-performance", BOTTOM)
'''))
sub(177,('def top20(prs, by, use=None):','def top20(prs, by, use=None, kind="bursts"):'),('b["bursts"]["gamma"][j[u]]','b[kind]["gamma"][j[u]]'),
 ('print("OUTCOME under the adopted ranking','''for rank, first in (("(a)", 0), ("(b)", 1)):
    for base in ((400, 600), (200, 800)):
        q = [has(NB["figs11-top-pbc-performance", n, base, False], 1, *D_) for n in (first, 2, 3)]
        print(f"with the code's null N-b, all parts pooled, ranking {rank}, baseline {base}: {sum(q)} of 3 with a delay cluster, claim's own seed: {verdict3(sum(q))}")
print("OUTCOME under the adopted ranking'''))

# ---- markdown
sub(6,('Channel, pair and subject counts equal the paper\'s.',"The counts of channels and of channel pairs equal the paper's for the 13 subjects that are here. The paper has a fourteenth, MU7 (cell `finding-mu7-missing`)."),
 ('In P4, MU1 and MU5 this response is weak, so there the timing is not established by this check.','In P4, MU1 and MU5 this response is weak throughout. In MU4 it is as weak during the first stimulus (1.17 and 1.30 over 1100 to 1500 ms, against 0.94 before) and clearer from the second (1.76 and 2.03). In these four the timing is not established by this check.'))
CTRL='`opposite-hemisphere-control`'
sub(57,('and the claim would not be reproduced.','and the claim would not be reproduced. That does not show that their labels are wrong, as leaving out any 3 of the other 6 RMTG channels of P6 changes the outcome too (in 20 of 20 choices, 7 of them without the suppression; cell '+CTRL+').'))
sub(84,('An average this small',"With the toolbox's edge rule alone the averages are -0.018 to -0.024 and no reading matches, so the claim would be partially reproduced. With that rule and the toolbox's order 6 filter it is reproduced. An average this small"))
sub(87,("With the toolbox's edge rule r is -0.018 to -0.036 and 5 or 6 channels are negative, still outside tolerance in every reading, but over the whole trial 6 of 11 channels are negative and the claim would be partially reproduced.",
 "With the toolbox's edge rule, with or without its order 6 filter, r is -0.018 to -0.036 and 5 or 6 channels are negative. One of these averages, -0.0359 over the significant channels, is within 0.005 of -0.04, but 10 channels have p < 0.05 there where the paper has 9, so no reading matches both values. Over the whole trial 6 of 11 channels are negative and the claim would be partially reproduced."))
sub(123,("that the paper's own Figure 2 describes.","that the paper's own Figure 2 describes. With the toolbox's burst detection (its edge rule and its order 6 filter) the period effect on beta has p = 0.051 with fixation and incorrect as the references, the coding closest to the printed F values, and the claim would be reproduced under that coding and not under most others. With the edge rule alone nothing changes (cell `toolbox-edges`)."))
sub(126,('Without the RMTG channels',"The toolbox's burst detection gives the same outcome (cell `toolbox-edges`). Without the RMTG channels"),
 ('and p < 0.0001 with effects coding.','and p < 0.0001 with effects coding. Leaving out 3 other RMTG channels of P6 changes the outcome in 16 of 20 choices (cell '+CTRL+'), so this may reflect fewer channels and not wrong labels.'))
sub(129,('and the outcome is the same in all seven.',"and the outcome is the same in all seven. With the toolbox's burst detection (its edge rule and its order 6 filter) period on LMFG beta has p = 0.052 and the claim would be reproduced under the adopted coding, though not under most others. With the edge rule alone nothing changes (cell `toolbox-edges`)."))
sub(135,('Two post hoc comparisons hold, the rise','With bursts that cross a border of a period left out, two post hoc comparisons hold, the rise'),
 ('All four readings of the periods and all seven codings give the same outcome; in them the LMFG comparison has p = 0.060 to 0.132.',
  "When such bursts are counted, other parts carry the outcome. Performance then has an effect (p = 0.004 and 0.003 for the two ends of the delay) and period does not (p = 0.287 and 0.327), the rise from fixation to delay fails (p = 0.196 and 0.451) and the higher rate in correct trials holds (p = 0.007 and 0.017). All four readings of the periods and all seven codings give the same outcome; in them the LMFG comparison has p = 0.060 to 0.132. With the toolbox's edge rule and order 6 filter both main effects hold (p = 0.031 and 0.034), the LMFG comparison does not (p = 0.060), and the outcome is the same (cell `toolbox-edges`)."),
 ('and both post hoc comparisons still hold.','and both post hoc comparisons still hold, so the claim would not be reproduced under that coding. Leaving out 3 other RMTG channels of P6 does the same in 5 of 20 choices (cell '+CTRL+').'))
sub(152,('in encoding and in the delay, under every null, variant and seed.','in encoding and in the delay. Both periods hold under every null, variant and seed. The cluster at 1300 to 1900 ms is absent at the 0.975 quantile of N-a, where encoding rests on the start of the cluster at 2000 ms.'))
sub(155,('there is no cluster and the claim would be reproduced.','there is no cluster and the claim would be reproduced. Leaving out 3 other RMTG channels of P6 removes the cluster in 3 of 20 choices (cell '+CTRL+').'),
 ('and disappears with the toolbox\'s edge rule and order 6 filter, the settings of the paper\'s code, under which the claim would be reproduced.',"and stays with the toolbox's edge rule alone. It disappears when the toolbox's order 6 filter is used as well, the settings of the paper's code, under which the claim would be reproduced."))
sub(165,('so the second direction no longer matches.','so the second direction no longer matches. Leaving out 3 other RMTG channels of P6 also breaks the match in 10 of 20 choices (cell '+CTRL+'), so the modes are not stable against the choice of channels.'))
sub(172,('under its own seed with the first baseline, and under all five.','under its own seed with the first baseline, and under all five. The same happens when 3 other RMTG channels of P6 are left out, in 17 of 20 choices (cell '+CTRL+"). With the code's null N-b the claim holds under its own seed with the first baseline. With the toolbox's edge rule and order 6 filter it holds under all five seeds with that baseline, and with the edge rule alone nothing changes (cell `toolbox-edges`)."))
sub(180,('and within LMTG (3 channels; +[3100-4400]). Within RMTG (6 channels) there is none.',
 'and within LMTG (3 channels; +[3100-4400]). Within RMTG (6 channels) there is none. The size of the effect, as raw delay PBC in correct and incorrect trials, is 0.0992 and 0.0551 for RMTG phase with LMFG bursts, 0.2276 and 0.1722 within RMTG, and 0.2153 and 0.2339 within LMTG. Within LMTG raw delay PBC is thus lower in correct trials, and the cluster there appears only after the baseline is subtracted.'),
 ('Three checks weaken what holds.',"With the code's null N-b all three have a delay cluster under the adopted choices, and so they do with the toolbox's edge rule and order 6 filter under the claim's own seed (2, 1, 2 and 2 of 3 under the other seeds; cell `toolbox-edges`). Three checks weaken what holds."),
 ('the clusters with correct above incorrect mostly remain.','the clusters with correct above incorrect mostly remain, and within LMTG observed less mismatched PBC has clusters below zero late in the delay (for example -[5500-6300]) under all three seeds and both baselines.'))
sub(183,('With effects coding performance has an effect with both',"With the toolbox's edge rule and order 6 filter the outcome is the same, and the absence holds in 3 of 9 and 1 of 9 codings (cell `toolbox-edges`). With effects coding performance has an effect with both"))
sub(196,('(8 channels) and the claim would not be reproduced.','(8 channels) and the claim would not be reproduced. Leaving out any 4 of the 12 channels moves the mean outside the tolerance in 53% of the 495 choices, and to a value this low in 4 of them (cell '+CTRL+').'))
sub(200,('This cell repeats the main analysis of every claim that uses RMTG without them.','The first cell repeats the main analysis of every claim that uses RMTG without them. That leaves fewer channels, which can change an outcome by itself, so the second cell leaves out the same number of other RMTG channels.'))
sub(204,('Seven claims that are not or only partly reproduced (','Nine claims that are not or only partly reproduced ('),
 ('fig4a-lmfg-beta-performance and figs7bc-lmtg-gamma-incorrect) are reproduced when',"fig4a-lmfg-beta-performance, figs7bc-lmtg-gamma-incorrect, and with the baseline of 400 to 600 ms figs9-pbc-bottom-up-performance and figs11-top-pbc-performance) are reproduced when"),
 ('The means go the way the paper says in all of them.','The means go the way the paper says in the first seven.'),
 ("Burst detection. The paper's toolbox does not test the duration of runs cut by the edge of a trial, and the Methods do not allow for this. With the toolbox's own detection fig2d-lmfg-anticorrelation and figs4d-rmfg-anticorrelation would be reproduced, figs15c-missouri-lmfg-anticorrelation partially reproduced and fig5c-pbc-bottom-up reproduced.",
  "Burst detection. The paper's toolbox does not test the duration of runs cut by the edge of a trial, and it filters with order 6 where the Methods give order 5. With its edge rule alone fig2d-lmfg-anticorrelation and figs4d-rmfg-anticorrelation would be reproduced, and figs15c-missouri-lmfg-anticorrelation and figs6d-lmtg-anticorrelation partially reproduced. With its filter as well, figs6d-lmtg-anticorrelation is reproduced again, and so would be fig5c-pbc-bottom-up, fig4b-lmfg-period-averages and figs7a-raw-rate-performance (both under the adopted coding), figs9-pbc-bottom-up-performance, and figs11-top-pbc-performance under the claim's own seed. No other outcome changes (cell `toolbox-edges` and the claims' own cells)."),
 ('and figs14e-missouri-pbc could not be tested (cell `opposite-hemisphere`).','and figs14e-missouri-pbc could not be tested (cell `opposite-hemisphere`). Much of this may come from testing fewer channels, as leaving out as many other channels often changes the same outcomes (cell '+CTRL+').'))
def cell(kind,cid,src,tags=()):
    c=dict(cell_type=kind,id=cid,metadata={'tags':list(tags)} if tags else {},source=src.rstrip('\n').splitlines(keepends=True))
    if kind=='code': c.update(execution_count=None,outputs=[])
    return c
new_edges=[cell('markdown','toolbox-edges-md',"## The toolbox's burst detection on the other claims\n\nThe paper's toolbox never tests the duration of a run above threshold that touches the first or last sample of a trial, and it filters with order 6. The cells of the cluster tests and of the correlations over a trial show both variants. This cell gives the outcome of every other claim that uses bursts with the edge rule alone and with both, by the claim's own rule, beside the main result."),
 cell('code','toolbox-edges-code',open(T+'/edges.py').read(),['toolbox-edges']),
 cell('markdown','toolbox-edges-res',"The edge rule alone changes none of these outcomes. With the toolbox's order 6 filter as well, four change. fig4b-lmfg-period-averages and figs7a-raw-rate-performance become reproduced under the adopted coding, as the period effect on the LMFG beta rate moves from p = 0.036 to 0.051 and from 0.040 to 0.052. figs9-pbc-bottom-up-performance holds under its own seed and the other four with the first baseline. figs11-top-pbc-performance has all three comparisons under its own seed and not under the others. The Methods give order 5, so the main results stand. The order 6 filter without the edge rule was not run.")]
new_ctrl=[cell('code','opposite-hemi-control',open(T+'/control.py').read(),['opposite-hemisphere-control']),
 cell('markdown','opposite-hemi-res',"Most of these outcomes also change when other channels are left out. For fig3a-rmtg-power, fig4b-rmtg-beta-period and figs9-pbc-bottom-up-performance they do so in 20, 16 and 17 of 20 choices, and for fig5d-preferred-phase in 10. A changed outcome without the 3 channels in doubt is therefore no evidence that they are mislabelled. It is less usual for figs3-trial-by-trial-glme (5 of 20) and fig5c-pbc-bottom-up (3 of 20). In the Missouri cohort only 4 of 495 choices of 4 channels give a beta rate as low as leaving out the 4 in doubt, which belong to MU1, MU4 and MU5 while the other 8 are all of MU6, so subject and coordinates cannot be told apart.")]
nb['cells'][202:202]=new_ctrl
nb['cells'][200:200]=new_edges
old=json.loads(raw)
has_id='id' in old['cells'][0]
if not has_id:
    for c in nb['cells']: c.pop('id',None)
open(NB,'w').write(dump(nb) if raw.endswith('\n') else dump(nb)[:-1])

# ---- helper
s=head(OWM)
def rs(s,a,b):
    assert s.count(a)==1,(s.count(a),a); return s.replace(a,b)
s=rs(s,'''def by_coding(rule, codings=CODINGS, adopted=ADOPTED):
''','''def by_coding(rule, codings=CODINGS, adopted=ADOPTED, final=True):
    """The outcome under each coding, and under the adopted one; final=False where the criterion takes another rule."""
''')
s=rs(s,'''    print(f"   OUTCOME under the adopted coding ({adopted}): {out[adopted]}; "''','''    print(f"   {'OUTCOME under' if final else 'under'} the adopted coding ({adopted}): {out[adopted]}; "''')
open(OWM,'w').write(s)
print('ok',has_id,len(nb['cells']))
E
python3 $TMPDIR/apply.py && git diff --stat
```

```
ok True 210
 entries/omelyusik-2026/owm.py                      |   5 +-
 .../omelyusik-2026/reproduce_omelyusik_2026.ipynb  | 284 ++++++++++++++++++---
 2 files changed, 256 insertions(+), 33 deletions(-)
```

**Agent calls Bash**

```bash
cd 
cat > $TMPDIR/record.py <<'E'
import json,os,yaml
exec(open(os.environ['TMPDIR']+'/apply.py').read().split('# ---- code')[0].replace("assert dump","assert True or dump"))
nb=json.load(open(NB)); r=yaml.safe_load(head(REC))
def rs(s,a,b):
    assert s.count(a)==1,(s.count(a),a); return s.replace(a,b)
O={o['claim']:o for o in r['outcomes']}
# notes follow the conclusions
cur=None
for c in nb['cells']:
    for t in c['metadata'].get('tags',[]):
        if t.startswith('claim:'): cur=t[6:]
    s=''.join(c['source'])
    if s.startswith('**Result:'):
        h,b=s.split('** ',1); word=h[len('**Result: '):].rstrip('.').replace(' ','_')
        assert word==O[cur]['outcome'],cur
        O[cur]['notes']=b.strip()
# deviations
A='Its rule is shown as the variant "toolbox edges".'
SAME='Its rule, alone and with the toolbox\'s order 6 filter, is shown in the cell `toolbox-edges` and gives the same outcome.'
BOTH='Its rule is shown in the cell `toolbox-edges` and gives the same outcome alone. With the toolbox\'s order 6 filter as well the claim is reproduced'
other={'fig4b-lmfg-period-averages':BOTH+' under the coding closest to the printed F values.','figs7a-raw-rate-performance':BOTH+' under the coding closest to the printed F values.',
 'figs9-pbc-bottom-up-performance':BOTH+'.','figs11-top-pbc-performance':BOTH+" under the claim's own seed."}
cell=['fig2b-single-trial-bursts','figs3-lmfg-delay-rate','figs3-rmtg-delay-rate','figs5-short-window-correlations','figs8b-parallel-dynamics','fig4b-lmfg-period-averages','fig4b-rmtg-beta-period','figs7a-raw-rate-performance','figs7a-rmfg-lmtg-raw-rate','figs3-trial-by-trial-glme','figs16-scales-with-number-correct','figs14c-rmtg-beta-rate-cohorts','fig5b-pbc-delay-raw','fig5d-nonuniform-pairs','fig5d-preferred-phase','figs12-mutual-information','figs9-pbc-performance','figs9-pbc-bottom-up-performance','figs11-top-pbc-performance']
def dev(c,f):
    k=[i for i,d in enumerate(O[c]['deviations']) if A in d]; assert len(k)==1,c
    O[c]['deviations'][k[0]]=f(O[c]['deviations'][k[0]])
for c in cell: dev(c,lambda d:rs(d,A,other.get(c,SAME)))
dev('figs6d-lmtg-anticorrelation',lambda d:d+' With it alone this claim is partially reproduced, and with its order 6 filter as well it is reproduced.')
dev('fig5c-pbc-bottom-up',lambda d:rs(d,'With it and its order 6 filter this claim is reproduced.','Alone it gives the same outcome, and with its order 6 filter as well this claim is reproduced.'))
# findings
F=r['findings']
def fs(n,*prs):
    for a,b in prs: F[n-1]['statement']=rs(F[n-1]['statement'],a,b)
fs(2,('Without the 7 channels seven claims on RMTG have another outcome and an eighth cannot be tested (cell opposite-hemisphere).',
 'Without the 7 channels seven claims on RMTG have another outcome, two of them (fig4b-rmtg-beta-period and figs3-trial-by-trial-glme) only under the adopted coding of the model, and an eighth cannot be tested (cell opposite-hemisphere). This is no evidence that the labels are wrong, as leaving out as many other channels often changes the same outcomes (cell opposite-hemisphere-control).'))
fs(4,('The gaps in trial_idx show','The gaps in trial_idx, a column that only 1.0.1 has, show'))
fs(5,('The trialids table of MU3 lists 22 channels where its EDF has 5.','In 1.0.1, the only version with trialids tables, those of all seven Missouri recordings list more channels than the EDF holds (22 against 5 for MU3).'),
 ('while the EDF of P1 lasts 1489 s','in all 14 recordings, while the EDFs last 501 to 1547 s'))
fs(7,('Seven claims that are not or only partly reproduced here are reproduced with the code\'s null (','Nine claims that are not or only partly reproduced here are reproduced with the code\'s null ('),
 ('fig4a-lmfg-beta-performance and figs7bc-lmtg-gamma-incorrect).','fig4a-lmfg-beta-performance, figs7bc-lmtg-gamma-incorrect, and with a baseline of 400 to 600 ms figs9-pbc-bottom-up-performance and figs11-top-pbc-performance).'))
i=F[17]['statement'].index('Four outcomes depend on it.')
F[17]['statement']=F[17]['statement'][:i]+("It also filters with order 6 where the Methods give order 5. Nine outcomes depend on these two settings. With the edge rule alone fig2d-lmfg-anticorrelation and figs4d-rmfg-anticorrelation are reproduced, and figs15c-missouri-lmfg-anticorrelation and figs6d-lmtg-anticorrelation partially reproduced. "
 "With the order 6 filter as well, figs6d-lmtg-anticorrelation is reproduced again, and so are fig5c-pbc-bottom-up, fig4b-lmfg-period-averages and figs7a-raw-rate-performance (both under the adopted coding of the model), figs9-pbc-bottom-up-performance, and figs11-top-pbc-performance under the claim's own seed (cell toolbox-edges and the claims' own cells). For these five the edge rule alone changes nothing. Which settings gave the published figures?")
# round 1 reasons, as the verifier's table has them
R1={x['claim']:x for x in r['verifications'][0]['results']}
def r1(c,a,b): R1[c]['reason']=rs(R1[c]['reason'],a,b)
r1('fig3c-rmtg-beta-burst-rate','Borderline. ','reproduced, borderline. ')
r1('figs9-pbc-bottom-up-performance','Fragile. ','reproduced, fragile. ')
r1('figs6d-lmtg-anticorrelation','(values only). ','reproduced (values only). ')
for c in ('figs16-scales-with-number-correct','fig5d-preferred-phase','figs12-mutual-information'): r1(c,'(weak). ','reproduced (weak). ')
r1('fig5a-dpli-incorrect','As above.','As above (fig5a-dpli-correct). No cluster with the wrapped phase difference. The raw difference gives one (B3).')
for c in ('figs17c-mu7-pbc','mu7-performance'): r1(c,'Same.','Same (figs17b-mu7-rmtg-beta). MU7 is not in the archive.')
# round 2
AG='I agree with 54 of the 56 outcomes, including the 4 blocked ones.'
E13="The record says of the toolbox's edge rule that it \"is shown as the variant 'toolbox edges'\". No such variant is printed for this claim."
RSP="Added the variant in the cell `toolbox-edges`, with the edge rule alone and with the order 6 filter as well. "
S=RSP+"The outcome is the same with both. The deviation now names the cell."
X="Added the cell `opposite-hemisphere-control`, which leaves out as many other channels. "
HL="No reference removes the same number of other channels, so a changed outcome may reflect fewer channels and not wrong labels. The conclusions that cite this cell should say so."
AS="Its assumption (`assumed`) is stated and reasonable. "
v={
'figs10-pbc-other-rois':(False,'partially_reproduced','With all 32768 sign flips, which leaves nothing to random draws, the within-LMTG cluster has p = 0.058. It also fails in the other four seeds and at quantile 0.975. If the seed rule is as the record quotes it, the recorded outcome follows it, is marked `seed_sensitive`, and the evidence against it is disclosed.',
 "Kept as reproduced; the disagreement stands. docs/protocol.md, which the verifier did not have, says in step 3 \"The outcome is the one under the claim's own seed: the criterion is applied as it is written.\" No change is proposed, since the rule and not an analysis settles it. The conclusion already says that the exact test gives partially reproduced. The README no longer counts this claim among those whose rise remains with mismatched trials."),
'figs9-pbc-bottom-up-performance':(False,'reproduced','reproduced, fragile. The claim holds in 93 of 100 splits with the 400-600 ms baseline. Averaged over splits, with one value per pair, p = 0.011. It holds in only 27 of 100 with the other baseline. If the seed rule is as the record quotes it, the recorded outcome follows it, is marked `seed_sensitive`, and the evidence against it is disclosed. '+E13,
 "Kept as not reproduced; the disagreement stands. docs/protocol.md, step 3, takes the outcome under the claim's own seed, and no change is proposed for that reason. "+RSP+"The edge rule alone changes nothing. With the order 6 filter as well the claim holds under all five seeds with the first baseline, and the conclusion says so. The cell now prints the outcome under the code's null, which holds with that baseline, and the claim is added to the count of those that depend on that null. "+X+"The claim holds in 17 of its 20 choices."),
'fig3c-rmtg-beta-burst-rate':(True,None,'I now agree with partially reproduced. The encoding cluster has p = 0.0535 with 10,000 flips.','No change.'),
'fig4b-rmtg-beta-period':(True,None,'The record now gives the outcome I gave. The cell still prints a first "OUTCOME ... reproduced" line before the final one. '+E13+' "Seven claims on RMTG have another outcome" holds for this claim only under the adopted coding.',
 RSP+"The outcome is the same with both. The first line of the cell no longer reads OUTCOME. Finding 2 now says that the change holds only under the adopted coding. "+X+"The outcome changes in 16 of its 20 choices, and the conclusion says so."),
'figs3-trial-by-trial-glme':(True,None,'"Two post hoc comparisons hold" is true only when bursts across a border are left out. When they are counted, fixation to delay has p = 0.196 and 0.451, and period is not significant under the adopted coding. The outcome is the same, but different parts carry it. '+E13,
 "The conclusion now says which parts carry the outcome in each reading. "+RSP+"The outcome is the same with both, and with the order 6 filter both main effects hold. "+X+"The outcome changes in 5 of its 20 choices. Finding 2 says that the change holds only under the adopted coding."),
'figs11-top-pbc-performance':(True,None,AS+'All four combinations are shown. The conclusion says the within-LMTG comparison has "a delay cluster with correct above incorrect". That is true only after baseline subtraction. Raw delay PBC within LMTG is lower in correct trials, 0.2153 against 0.2339. Observed less mismatched PBC within LMTG has negative clusters late in the delay. The criterion asks for the size of the effect, and the conclusion does not give it. '+E13,
 "The conclusion now gives raw delay PBC in correct and incorrect trials for the three comparisons, says that within LMTG it is lower in correct trials, and reports the negative clusters. "+RSP+"The edge rule alone changes nothing, and with the order 6 filter the claim is reproduced under its own seed and not under the others. The cell now prints the outcome under the code's null, which is reproduced with the adopted choices, and the claim is added to that count."),
'figs12-mutual-information':(True,None,AS+'This is the weakest one. The outcome holds in 6 of 9 and 2 of 9 codings, and neither estimator is the paper\'s. The conclusion says so. '+E13,
 RSP+"The outcome is the same with both. With the order 6 filter the absence holds in 3 of 9 and 1 of 9 codings, which the conclusion now says."),
'fig5a-dpli-correct':(True,None,AS+"It is the definition the paper cites. The record says the paper's code gives the opposite outcome.",'No change.'),
'fig5a-dpli-incorrect':(True,None,AS+"It is the definition the paper cites. The record says the paper's code gives the opposite outcome.",'No change.'),
'figs7a-rmfg-lmtg-raw-rate':(True,None,AS+'Six of seven codings give the outcome. '+E13,S),
'figs8b-parallel-dynamics':(True,None,AS+'Set by the claims file. '+E13,S),
'figs6d-lmtg-anticorrelation':(True,None,AG+' This claim does change with the edge rule alone, to partially reproduced. Neither its conclusion nor the finding says so.','The conclusion, the deviation, finding 18, the summary and the README now say so.'),
'fig5c-pbc-bottom-up':(True,None,AG+' This claim does not change with the edge rule alone. Its cluster stays under "toolbox edges" and goes only when order 6 is added. '+HL,
 'The conclusion, the deviation, finding 18, the summary and the README now say this. '+X+'The cluster goes in 3 of its 20 choices, and the conclusion says so.'),
'fig5c-pbc-top-down':(True,None,AG+' The spans, including 1300-1900 ms, are said to hold "under every null, variant and seed". The 1300-1900 ms cluster is absent at N-a, quantile 0.975. The outcome is not affected.','Corrected. The conclusion now says that both periods hold throughout and that this cluster is absent at the 0.975 quantile.'),
'figs15c-missouri-lmfg-anticorrelation':(True,None,AG+' "Still outside tolerance in every reading". The value -0.0359 is within 0.005 of -0.04. It is the channel count (10 or 6 against 9) that fails.','Corrected in the conclusion.'),
'fig3a-rmtg-power':(True,None,AG+' '+HL,X+'The outcome changes in all 20 of its choices, 7 of them to not reproduced, and the conclusion says so.'),
'fig5d-preferred-phase':(True,None,AG+' '+HL,X+'The outcome changes in 10 of its 20 choices, and the conclusion says so. '+"The outcome with the toolbox's edge rule alone, which was not printed, is in the cell `toolbox-edges` and is the same."),
'figs14c-rmtg-beta-rate-cohorts':(True,None,AG+' '+E13+' '+HL,S+' '+X+'The mean leaves the tolerance in 53% of the 495 choices of 4 channels and is as low as without the channels in doubt in 4, and the conclusion says so.'),
'figs1-broadband-modulated':(True,None,AG+' My round-1 question on why it fails is also answered. Edge transients do not explain the zeros.','No change.'),
'fig4b-lmfg-period-averages':(True,None,AG+' '+E13,RSP+'The edge rule alone changes nothing. With the order 6 filter the period effect on beta has p = 0.051 and the claim is reproduced under the adopted coding, which the conclusion and finding 18 now say. The Methods give order 5, so the outcome stands.'),
'figs7a-raw-rate-performance':(True,None,AG+' '+E13+' Several of these have p values near 0.05, for example 0.040.',RSP+'The edge rule alone changes nothing. With the order 6 filter that p value is 0.052 and the claim is reproduced under the adopted coding, which the conclusion and finding 18 now say. The Methods give order 5, so the outcome stands.'),
'figs9-pbc-performance':(True,None,AG+' '+E13,S),
'figs14e-missouri-pbc':(True,None,AG,'No change. Without the channels in doubt no pair is left, so the check with fewer other channels does not apply.'),
}
for c in ('fig2b-single-trial-bursts','figs5-short-window-correlations'): v[c]=(True,None,AG+' '+E13,S)
res=[]
for o in r['outcomes']:
    c=o['claim']; a,out,why,resp=v.get(c,(True,None,AG,'No change.'))
    if c not in v and c in cell: resp="No change to the outcome. The outcome with the toolbox's edge rule alone, which was not printed, is in the cell `toolbox-edges` and is the same."
    res.append(dict(claim=c,agrees=a,outcome=out or o['outcome'],reason=why,response=resp))
assert not set(v)-set(O)
r['verifications']=r['verifications'][:1]+[dict(date='2026-12-29',kind='agent',by=r['verifications'][0]['by'],
 reviewed=("The full executed notebook of the first revision, with its conclusions and summary, the helper module, the claims file and the attempt record. The verifier did not download the recordings or run the notebook again, and docs/protocol.md was not in its materials. It rated round 1's points resolved except where the reasons below say otherwise, and found no misreading of the paper that changes an outcome, so no question was asked of a reader. "
 "No finding is rated critical and the verifier would raise none to critical, so no review of findings is recorded. Beyond the claims, the revision corrected the count of claims that depend on the code's null (nine, not seven), findings 2, 4, 5, 7 and 18, the text on the data check, and the README on PBC. After round 2 the cells `toolbox-edges` and `opposite-hemisphere-control` and three printed lines were added. Its report is transcripts/omelyusik-2026/verifier-2-report.md."),results=res)]
open(REC,'w').write(yaml.safe_dump(r,sort_keys=False,allow_unicode=True,width=100))
# README
s=head(RD)
s=rs(s,"| LMTG burst rates are anticorrelated (r = -0.01, 12 of 15) | Reproduced |","| LMTG burst rates are anticorrelated (r = -0.01, 12 of 15) | Reproduced (partially with the toolbox's burst edges alone) |")
FL="with the toolbox's burst edges and filter"
s=rs(s,"| PBC of RMTG phase and LMFG bursts does not change | Not reproduced |",f"| PBC of RMTG phase and LMFG bursts does not change | Not reproduced (reproduced {FL}) |")
s=rs(s,"| LMFG period averages show no effect of period or performance | Not reproduced |",f"| LMFG period averages show no effect of period or performance | Not reproduced (reproduced {FL}, under one coding) |")
s=rs(s,"| Raw burst rates depend on performance in RMTG and not in LMFG | Partially reproduced |",f"| Raw burst rates depend on performance in RMTG and not in LMFG | Partially reproduced (reproduced {FL}, under one coding) |")
s=rs(s,"holds in 93 of 100 random splits with one baseline |",f"holds in 93 of 100 random splits with one baseline, and {FL} |")
s=rs(s,"| Pairs with the highest PBC separate correct and incorrect trials | Partially reproduced, on an assumption |",f"| Pairs with the highest PBC separate correct and incorrect trials | Partially reproduced, on an assumption (reproduced {FL}, under one seed) |")
i=s.index('The reproduced PBC results repeat'); j=s.index('The attempt record, with the reasons')
s=s[:i]+"""PBC of LMFG phase and RMTG bursts rises in the delay (Figures 5b, 5c and S18), and is higher in correct
trials (Figure S9), just as much when phase and bursts come from different trials. These results are
reproduced and are not evidence of coupling within trials. PBC between LMFG and LMTG and within LMTG
(Figure S10) does not rise with mismatched trials, but there too the observed PBC is not significantly
above the mismatched. The paper prints no PBC value for most of these claims, so they are judged on the
direction and time of the effect.

The paper's toolbox detects bursts with two settings that the Methods do not give, a rule for bursts cut
by the edge of a trial and a filter of order 6 instead of 5. The table marks the outcomes that change with
them (cell `toolbox-edges` and the claims' own cells).

All seven channels whose coordinates contradict their hemisphere are labelled RMTG. The notebook repeats
every RMTG claim without them, and some outcomes change (cell `opposite-hemisphere`). Most of those also
change when as many other channels are left out (cell `opposite-hemisphere-control`).

"""+s[j:]
s=rs(s,"(weak in P4, MU1\nand MU5)","(weak in P4, MU1,\nMU4 and MU5)")
open(RD,'w').write(s)
from collections import Counter
print(Counter(o['outcome'] for o in r['outcomes']),sum(x['agrees'] for x in res))
E
python3 $TMPDIR/record.py && python tools/entry.py check entries/omelyusik-2026 2>&1 | tail -15; grep -nE "—|\brather\b" entries/omelyusik-2026/* attempts/omelyusik-2026-01.yaml | cut -c1-150 | head; git diff attempts | head -150 | cut -c1-200
```

```
Counter({'reproduced': 25, 'partially_reproduced': 16, 'not_reproduced': 11, 'blocked': 4}) 54
0 error(s)
diff --git a/attempts/omelyusik-2026-01.yaml b/attempts/omelyusik-2026-01.yaml
index c8c9d397..e44055b7 100644
--- a/attempts/omelyusik-2026-01.yaml
+++ b/attempts/omelyusik-2026-01.yaml
@@ -116,8 +116,8 @@ outcomes:
   deviations:
   - A run above threshold that touches the first or last sample of a trial is tested for duration like
     any other burst, as the Methods ask that power exceed the threshold "for at least 3 cycles" (Methods,
-    burst detection). The paper's toolbox never tests such runs, so short ones stay. Its rule is shown
-    as the variant "toolbox edges".
+    burst detection). The paper's toolbox never tests such runs, so short ones stay. Its rule, alone and
+    with the toolbox's order 6 filter, is shown in the cell `toolbox-edges` and gives the same outcome.
   - Bursts cut by the border of a period are left out, as the toolbox's extract_burst_bounds does; the
     paper does not say.
 - claim: figs3-lmfg-delay-rate
@@ -133,8 +133,8 @@ outcomes:
   deviations:
   - A run above threshold that touches the first or last sample of a trial is tested for duration like
[... 132 more lines not kept]
```

**Agent calls Bash**

```bash
cd 
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/record.py'; s=open(p).read()
a="for c in ('fig2b-single-trial-bursts','figs5-short-window-correlations'): v[c]"
assert s.count(a)==1
s=s.replace(a,"for c in ('figs9-pbc-bottom-up-performance','fig4b-rmtg-beta-period','figs3-trial-by-trial-glme'): v[c]=(v[c][0],v[c][1],v[c][2]+' '+HL,v[c][3])\n"+a)
a="from collections import Counter\n"
s=s.replace("open(RD,'w').write(s)",'s=rs(s,"It takes about seven minutes.","It takes about nine minutes.")\nopen(RD,\'w\').write(s)')
open(p,'w').write(s)
E
python3 $TMPDIR/record.py && date -u && time python tools/entry.py all entries/omelyusik-2026 2>&1 | tail -15; date -u
```

```
Counter({'reproduced': 25, 'partially_reproduced': 16, 'not_reproduced': 11, 'blocked': 4}) 54
Tue Dec 29 16:18:24 UTC 2026
Installed kernelspec registry-omelyusik-2026 in executed/omelyusik-2026/.venv/share/jupyter/kernels/registry-omelyusik-2026
0 error(s)
pass  reproduce_omelyusik_2026.ipynb  (475 s)

real	8m14.251s
user	13m36.715s
sys	0m13.517s
Tue Dec 29 16:26:38 UTC 2026
```

**Agent**

The clean run passed. Now I'll compare the new outputs with the previous run and with the edited text.

**Agent calls Bash**

```bash
cd 
python3 - <<'E'
import json,os
T=os.environ['TMPDIR']
nb=json.load(open('executed/omelyusik-2026/reproduce_omelyusik_2026.ipynb'))
txt=[];err=0
for c in nb['cells']:
    if c['cell_type']=='code':
        err+=any(o['output_type']=='error' for o in c['outputs'])
        txt.append(f"\n=== {c['metadata'].get('tags','')}\n"+''.join(''.join(o.get('text','')) for o in c['outputs']))
print('errors',err); open(T+'/new.txt','w').write(''.join(txt))
import re
old=re.sub(r'=== \d+ ','=== ',open(T+'/out.txt').read()); open(T+'/old.txt','w').write(old)
src=json.load(open('entries/omelyusik-2026/reproduce_omelyusik_2026.ipynb'))
print('same sources',[ ''.join(a['source'])==''.join(b['source']) for a,b in zip(nb['cells'],src['cells'])].count(False), 'outputs in committed',sum(bool(c.get('outputs')) for c in src['cells']))
E
diff $TMPDIR/old.txt $TMPDIR/new.txt | cut -c1-420; cat executed/omelyusik-2026/result.json; git status --short | grep -v '^??'; git status --short entries attempts questions
```

```
errors 0
same sources 0 outputs in committed 0
28c28
< EDF unit and physical range of every signal: {('', '-1', '1'), ('uV', '-1000', '1000')} ; samples per second: {'57', '1000'}
---
> EDF unit and physical range of every signal: {('uV', '-1000', '1000'), ('', '-1', '1')} ; samples per second: {'1000', '57'}
113a114,129
> every recording: RecordingDuration, seconds of the EDF, channel types, SoftwareFilters, channels in the trialids table and in the EDF
>    P1: 6499, 1489, EEG, n/a, 18, 18
>    P2: 6499, 1547, EEG, n/a, 7, 7
>    P3: 6499, 1021, EEG, n/a, 8, 8
>    P4: 6499, 774, EEG, n/a, 9, 9
>    P5: 6499, 1229, EEG, n/a, 14, 14
>    P6: 6499, 1378, EEG, n/a, 17, 17
>    P7: 6499, 1508, EEG, n/a, 12, 12
>    MU1: 6499, 598, EEG, n/a, 16, 6
>    MU2-s1: 6499, 683, EEG, n/a, 11, 8
>    MU2-s2: 6499, 501, EEG, n/a, 11, 9
>    MU3: 6499, 702, EEG, n/a, 22, 5
>    MU4: 6499, 657, EEG, n/a, 10, 7
[... 116 more lines not kept]
```

**Agent calls Bash**

```bash
cd 
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/record.py'; s=open(p).read()
a="i=F[17]['statement'].index("
s=s.replace(a,"fs(12,('All three comparisons hold only with','With the cited null and the burst detection of the Methods, all three comparisons hold only with'))\n"+a,1)
open(p,'w').write(s)
E
python3 $TMPDIR/record.py && python tools/entry.py all entries/omelyusik-2026 2>&1 | tail -4
python3 - <<'E'
import yaml,re,json,subprocess
r=yaml.safe_load(open('attempts/omelyusik-2026-01.yaml'))
o=yaml.safe_load(subprocess.run(['git','show','HEAD:attempts/omelyusik-2026-01.yaml'],capture_output=True,text=True).stdout)
print('outcomes unchanged',[x['outcome'] for x in r['outcomes']]==[x['outcome'] for x in o['outcomes']], 'findings',len(r['findings']),[f['kind'] for f in r['findings']]==[f['kind'] for f in o['findings']])
for n in (2,4,5,7,12,18): print(n,r['findings'][n-1]['statement'])
v=r['verifications'][1]['results']; print(len(v),[(x['claim'],x['outcome']) for x in v if not x['agrees']])
txt=open('attempts/omelyusik-2026-01.yaml').read()+open('entries/omelyusik-2026/README.md').read()+open('entries/omelyusik-2026/reproduce_omelyusik_2026.ipynb').read()
print('dash',txt.count('\u2014'),'rather',len(re.findall(r'\brather\b',txt,re.I)))
E
rm -rf $TMPDIR/chans.pkl $TMPDIR/dev; git status --short | grep -v '^?? \.'; date -u
```

```
Counter({'reproduced': 25, 'partially_reproduced': 16, 'not_reproduced': 11, 'blocked': 4}) 54
0 error(s)
pass  reproduce_omelyusik_2026.ipynb  (475 s, reused)
reused the executed copies of 2026-12-29 16:26 UTC: nothing the run reads has changed since (hash c40dd539b15a). Nothing was executed and no environment was built; --fresh runs it again.
outcomes unchanged True findings 19 True
2 The electrode tables do not agree with the channel labels. Of 143 channels, 34 have no row in electrodes.tsv (all 17 of MU2 among them) and MU3 LMTG-124 has -999 for its coordinates. For 7 of the other 108 the coordinate lies in the hemisphere opposite to the label (P6 RMTG-57, 58 and 59, MU1 RMTG-107, MU4 RMTG-139 and 140, MU5 RMTG-159), and all 7 are among the modulated channels the paper analyses. P3 LMTG-18 and LMFG-16 are given coordinates about 69 mm apart, yet their signals correlate at r = -0.70 within trials. Without the 7 channels seven claims on RMTG have another outcome, two of them (fig4b-rmtg-beta-period and figs3-trial-by-trial-glme) only under the adopted coding of the model, and an eighth cannot be tested (cell opposite-hemisphere). This is no evidence that the labels are wrong, as leaving out as many other channels often changes the same outcomes (cell opposite-hemisphere-control). The files do not settle whether the labels or the coordinates are wrong.
4 Only trials kept after artifact rejection are in the dataset, and the performed trials that were removed are not listed. The Utah cohort has 1415 trials, where the degrees of freedom of the paper's behavioural models imply 1469. The gaps in trial_idx, a column that only 1.0.1 has, show that trials are missing but not why.
5 The sidecar files describe the recordings wrongly. RecordingDuration is 6499, which is about the length of one trial in ms, in all 14 recordings, while the EDFs last 501 to 1547 s. Channels are typed EEG though they are intracranial, SoftwareFilters is n/a though the paper filtered the data, and
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls -la scripts | head; ls -la --time-style=full-iso -d scripts
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 29 15:53 scripts
crw-rw-rw- 1 nobody nogroup 1, 3 2026-12-29 15:53:23.179982359 +0000 scripts
```

**Agent**

No outcome changed in the round-2 revision: the record still gives 25 claims reproduced, 16 partially reproduced, 11 not reproduced and 4 blocked. `entry.py all` gives 0 errors and the notebook runs in about 8 minutes. I have not committed or pushed anything.

## Outcomes
The verifier agreed with 54 of the 56 outcomes. I kept the other two and recorded the disagreement, because the protocol takes the outcome under the claim's own seed. For the same reason I proposed no changes, so round 3 has nothing to review.

| Claim | Record | Verifier |
|---|---|---|
| `figs9-pbc-bottom-up-performance` | not reproduced | reproduced, fragile |
| `figs10-pbc-other-rois` | reproduced | partially reproduced |

## Added
- **The toolbox's burst detection (`toolbox-edges`):** this shows the variant that 13 records said was shown and was not, and covers six more claims that lacked the edge rule alone.
    - The edge rule alone changes none of these 19 outcomes.
    - With the toolbox's order 6 filter as well, four would be reproduced: `fig4b-lmfg-period-averages`, `figs7a-raw-rate-performance`, `figs9-pbc-bottom-up-performance` and `figs11-top-pbc-performance`. The Methods give order 5, so the recorded outcomes stand.
- **Control for the opposite-hemisphere check (`opposite-hemisphere-control`):** this leaves out as many other RMTG channels as the check does. That often changes the same outcomes, in 3 to 20 of 20 choices depending on the claim. The changes are therefore no evidence that the labels are wrong, and the conclusions now say so.
- **Smaller outputs:** results under the code's null for `figs9-pbc-bottom-up-performance` and `figs11-top-pbc-performance`, and the sidecar check for all 14 recordings.

## Corrected
- Nine claims, not seven, depend on the null used by the paper's code.
- The `figs11-top-pbc-performance` conclusion now gives effect sizes. It also says that raw phase-burst coupling (PBC) within LMTG is lower in correct trials.
- Findings 2, 4, 5, 7, 12 and 18 are corrected. Finding 18 now lists nine outcomes that depend on the toolbox's settings.
- The other sentences the verifier quoted are fixed in the conclusions, summary and README.
- The round-1 reasons that had become fragments are restored from the verifier's table.

## Not done
- **No question to a reader:** the verifier found no misreading in the claims file that changes an outcome.
- **No review of critical findings:** none is rated critical.
- **Order 6 filter without the edge rule:** I did not run this, so the filter's effect alone is not shown. The notebook says so.

## End of run

44 turns, 18 minutes, $4.40 at API prices, result: success.
