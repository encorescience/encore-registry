# fontenele-2024 · author-revise-2 · run 51935023149

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls -la entries/fontenele-2024 transcripts/fontenele-2024 questions paper; cat transcripts/fontenele-2024/verifier-2-report.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5c5e46bb-112f-48ac-a496-9d520df8bff8/tool-results/b9ngmz1mk.txt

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
Output too large (30.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5c5e46bb-112f-48ac-a496-9d520df8bff8/tool-results/bdk9uwavf.txt

Preview (first 2KB):
Sat Dec 26 10:44:51 UTC 2026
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
[... 50 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "transcripts/fontenele-2024/verifier-2-report.md"
}
```

```
1	Cells are counted from 0. R is the recordings notebook and M the model notebook. As in round 1, `docs/protocol.md` was not among my materials. I did not download the data or re-run anything.
2	
3	## 1. Outcomes and assumptions
4	
5	The claims file has 44 claims and the attempt record 44 outcomes, with matching ids: 29 reproduced, 8 partially reproduced, 7 not reproduced, 0 blocked. 31 are marked `assumed: true`. The README table and both Summary tables match the record.
6	
7	**I agree with all 44 stated outcomes.** Six differed from mine in round 1:
8	
9	| Claim | Now | My view |
10	|---|---|---|
11	| fig1g-crackling-noise | partially reproduced | Agree (R29). It fails with continuous sizes and discrete durations. It passes with discrete sizes under slope (a), and with both likelihoods continuous. |
12	| figs3-discard-top-loadings | partially reproduced | Agree (R65). |
13	| fig3gh-isi-units-more-consistent | partially reproduced | Agree (R109). |
14	| tables1-previous-studies | partially reproduced | Agree (R129). |
15	| fig1ei-five-pcs-keep-criticality | reproduced (kept) | I now agree. The Methods do describe the slope as a fit to the log(S) versus log(T) plots of Figure 1G and 1I, which supports slope (a). A discrete likelihood for durations follows the routine the bounds come from. The support is thin: 6 of 11, the sixth at 9.94% against a 10% limit, and only 2 of 11 with continuous durations (R32). |
16	| figs3-discard-half | not reproduced (kept) | I agree, given the quoted rule that the claim's own seed decides (0.7980, R62). I could not check that rule. The five-seed mean is 0.802, so this is not evidence against the paper, and R63 and the notes say so. |
17	
18	**Assumptions.** Every outcome marked `assumed: true` states its assumption in the deviations, and each is reasonable. I found no unmarked outcome that needs the flag. The main ones are:
19	- **Exponent bounds of 0.9 to 3.5.** Reasonable, but the paper does not settle them (see section 3).
20	- **
[... 82 more lines not kept]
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
ls -la transcripts/fontenele-2024 executed/*fontenele-2024* summaries/*fontenele* questions/fontenele* attempts/*fontenele* claims/*fontenele*; cat questions/fontenele-2024.yaml; git log --stat -2 | head -60; cat entries/fontenele-2024/entry.yaml entries/fontenele-2024/README.md
```

```
ls: cannot access 'summaries/*fontenele*': No such file or directory
ls: cannot access 'questions/fontenele*': No such file or directory
-rw-r--r-- 1 runner runner 91925 Dec 26 10:31 attempts/fontenele-2024-01.yaml
-rw-r--r-- 1 runner runner 60193 Dec 26 10:31 claims/fontenele-2024.yaml

executed/fontenele-2024:
total 668
drwxr-xr-x 3 runner runner   4096 Dec 26 10:20 .
drwxr-xr-x 3 runner runner   4096 Dec 26 10:44 ..
-rw-r--r-- 1 runner runner    491 Dec 26 10:20 .clean-run.json
drwxr-xr-x 5 runner runner   4096 Dec 26 10:07 .venv
-rw-r--r-- 1 runner runner 178705 Dec 26 10:20 model_fontenele_2024.ipynb
-rw-r--r-- 1 runner runner 482646 Dec 26 10:14 recordings_fontenele_2024.ipynb
-rw-r--r-- 1 runner runner    282 Dec 26 10:20 result.json

transcripts/fontenele-2024:
total 680
drwxr-xr-x   2 runner runner   4096 Dec 26 10:31 .
drwxr-xr-x 543 runner runner  20480 Dec 26 10:31 ..
-rw-r--r--   1 runner runner   8269 Dec 26 10:31 author-report.md
[... 166 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/fontenele-2024-01.yaml | head -c 48000
```

```
<persisted-output>
Output too large (46.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5c5e46bb-112f-48ac-a496-9d520df8bff8/tool-results/b2k5yigrd.txt

Preview (first 2KB):
schema_version: 3
id: fontenele-2024-01
datasets:
- archive: figshare
  id: '25451788'
  version: '1'
  doi: 10.6084/m9.figshare.25451788.v1
  relation: primary
paper: doi:10.1126/sciadv.adj9303
date: '2026-12-26'
entry: fontenele-2024
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +48001 attempts/fontenele-2024-01.yaml | head -c 45000
```

```
<persisted-output>
Output too large (42.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5c5e46bb-112f-48ac-a496-9d520df8bff8/tool-results/bumazdg4k.txt

Preview (first 2KB):
 units, because the paper's code (mhpSim.m) divides its rate argument
    by N. Reading (b), 6 per unit as the equation is written, was run too. The code rules reading (b)
    out, so its results do not count against the claim.
  - The Hawkes process is drawn as the equivalent Poisson cluster process, not event by event as in mhpSim.m,
    which is too slow here; the two agree on a network of 100 units.
  - Assumption. The Methods give no bounds on the fitted exponent and no least number of events, and without
    them the goodness-of-fit rule also passes exponential data over 4 decades. The bounds of the authors'
    later routine plfit2023.m are used (exponent 0.9 to 3.5, more than 20 events), whose steps are those
    of the Methods; it is in the repository of a later paper by the same authors, not linked by this one.
    The bounds of ref. 38, the method the paper says it built on (0.7 to 2.0), are as well supported by
    the text, but Figures 2G and 2J show mean exponents above 2 at small bins (read by eye), which they
    could not give. Variants use those bounds, none, and, for the recordings, a port of plfit2023.m with
    all its choices.
  - The threshold for the model is not stated; 8% is taken, as for the recordings.
- claim: fig3f-model-exponents-match
  outcome: reproduced
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dump.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
for i,c in enumerate(nb['cells']):
    print(f"\n##### {i} {c['cell_type']} {c['metadata'].get('tags','')}")
    print(''.join(c['source']))
    if len(sys.argv)>2:
        for o in c.get('outputs',[]):
            t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[]))
            print('--OUT--\n'+t)
E
for n in recordings model; do python3 $TMPDIR/dump.py executed/fontenele-2024/${n}_fontenele_2024.ipynb o > $TMPDIR/$n.txt; wc $TMPDIR/$n.txt; done; cat executed/fontenele-2024/.clean-run.json executed/fontenele-2024/result.json; cat entries/fontenele-2024/crit.py; echo $TMPDIR
```

```
2203  24357 156536 /tmp/claude-1001/recordings.txt
  556  6967 45862 /tmp/claude-1001/model.txt
{
 "entry": "fontenele-2024",
 "hash": "e7f50064fa0805d5801c0ffbd41d8f3523e01c907caa05ed83a1514b0e9bb27b",
 "finished": 1798280431,
 "results": [
  {
   "notebook": "recordings_fontenele_2024.ipynb",
   "ok": true,
   "seconds": 443,
   "sha256": "fd30b90afdb4119d41f50b1c1df5d3ca1872327a0ef14a022e59103eb07af956"
  },
  {
   "notebook": "model_fontenele_2024.ipynb",
   "ok": true,
   "seconds": 359,
   "sha256": "d7e1238f71ca11023fbf98a7a4f6f5f0632f3e42a7d0e5aee87a3e2dc242e362"
  }
 ]
[... 630 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/fontenele-2024-01.yaml",
 "limit": 480
}
```

```
1	schema_version: 3
2	id: fontenele-2024-01
3	datasets:
4	- archive: figshare
5	  id: '25451788'
6	  version: '1'
7	  doi: 10.6084/m9.figshare.25451788.v1
8	  relation: primary
9	paper: doi:10.1126/sciadv.adj9303
10	date: '2026-12-26'
11	entry: fontenele-2024
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 460 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/fontenele-2024-01.yaml",
 "offset": 481,
 "limit": 420
}
```

```
481	    later routine plfit2023.m are used (exponent 0.9 to 3.5, more than 20 events), whose steps are those
482	    of the Methods; it is in the repository of a later paper by the same authors, not linked by this one.
483	    The bounds of ref. 38, the method the paper says it built on (0.7 to 2.0), are as well supported by
484	    the text, but Figures 2G and 2J show mean exponents above 2 at small bins (read by eye), which they
485	    could not give. Variants use those bounds, none, and, for the recordings, a port of plfit2023.m with
486	    all its choices.
487	- claim: figs4-zero-threshold-misses-power-law
488	  outcome: reproduced
489	  notebook: recordings_fontenele_2024.ipynb
490	  output: claim:figs4-zero-threshold-misses-power-law
491	  notes: Sizes 2.04, 0.71, 0.24 and 0.00 decades at 50, 100, 200 and 500 ms at zero, against 3.07, 3.30,
492	    3.32 and 2.74 at 8%; durations 1.54, 0.52, 0.18 and 0.00 against 2.21, 2.48, 2.58 and 2.09. Both readings
493	    of zero give the same, as does every variant of the fit. At 100 ms and more there are few avalanches
494	    at zero (median 9 at 100 ms, none at 200 ms).
495	  deviations:
496	  - 11 recordings, all that are deposited, where the paper has 19.
497	  - A recording with too few avalanches to fit has range 0, as Fig. S4 draws it.
498	- claim: fig2g-size-exponent
499	  outcome: partially_reproduced
500	  notebook: recordings_fontenele_2024.ipynb
[... 400 more lines not kept]
```

**Agent calls Bash**

```bash
wc -l attempts/fontenele-2024-01.yaml; grep -n "^verifications\|^findings\|^- round\|^  round\|^- number\|scope" attempts/fontenele-2024-01.yaml | head -20; grep -n "response:" attempts/fontenele-2024-01.yaml | head -80 | wc -l; ls schemas; grep -ln "round: 2" attempts/*.yaml | head -3
```

```
1352 attempts/fontenele-2024-01.yaml
946:findings:
1027:verifications:
44
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
```

**Agent calls Read**

```json
{
 "file_path": "attempts/fontenele-2024-01.yaml",
 "offset": 900,
 "limit": 453
}
```

```
900	  - 11 recordings, all that are deposited, where the paper has 19.
901	  - The filter is a zero-phase Butterworth high pass at 0.1 Hz of order 2, a standard choice.
902	  - dc is by reading (a) of [F], the first number of PCs removed that takes the size range below 1.5 decades.
903	    Reading (b) gives no dc in any recording, and the 208-unit recording that would decide between them
904	    is not in the dataset.
905	  - dc rests on the assumed bounds of the power-law fit (see fig1k-critical-dimension). The result was
906	    repeated with the dc that ref. 38's bounds give.
907	- claim: fig4g-wheel-speed
908	  outcome: reproduced
909	  notebook: recordings_fontenele_2024.ipynb
910	  output: claim:fig4g-wheel-speed
911	  assumed: true
912	  notes: 'The criterion holds under (a) activity filtered, medians +0.003 and +0.001; (b) both filtered,
913	    +0.001 and +0.000; (c) neither, +0.096 and +0.037, higher in 9 of 11 recordings. Only (c) shows a
914	    correlation of a size that matters, 0.17 to 0.30 in recordings 0, 6, 7, 8 and 9, and there the median
915	    exceeds that of wheel speed shifted in time (95% below +0.018). Under (a) and (b) the medians are
916	    too small to support ''correlated with wheel speed''. Figure 4G shows a median near 0.4, read by eye.
917	    The outcome''s support is therefore (c); the paper''s filter removes the effect. Correlations at shifts
918	    from -30 to +30 s do not support an offset of the wheel by the 18.9 s that its files end early, but
919	    a shared clock was not established in recordings 1 and 2. Question for the authors: was the activity
[... 433 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,700p $TMPDIR/recordings.txt | cut -c1-900 | head -c 60000 > $TMPDIR/r1; grep -n "^##### " $TMPDIR/recordings.txt | awk -F: '{print $1": "$2}' | paste -sd' ' | head -c 9000; python - <<'E'
import json
d=json.load(open('schemas/attempt.schema.json'))
print(json.dumps(d['properties']['verifications'],indent=1)[:6000])
E
grep -ln "^  findings:" attempts/*.yaml | head -4
```

```
2: ##### 0 markdown  79: ##### 1 code  102: ##### 2 markdown  105: ##### 3 code ['sanity'] 171: ##### 4 markdown  180: ##### 5 code ['finding-wheel-ends-early'] 244: ##### 6 markdown  249: ##### 7 markdown  252: ##### 8 code ['finding-recordings-missing'] 267: ##### 9 code ['finding-unit-selection'] 281: ##### 10 code ['finding-duplicate-units'] 322: ##### 11 markdown  326: ##### 12 code  361: ##### 13 markdown  366: ##### 14 markdown  369: ##### 15 code  409: ##### 16 markdown  413: ##### 17 code ['claim 428: ##### 18 markdown  431: ##### 19 markdown  435: ##### 20 code ['claim 446: ##### 21 markdown  449: ##### 22 markdown  453: ##### 23 code ['claim 465: ##### 24 markdown  468: ##### 25 markdown  472: ##### 26 code ['claim 522: ##### 27 markdown  525: ##### 28 markdown  529: ##### 29 code ['claim 581: ##### 30 markdown  584: ##### 31 markdown  588: ##### 32 code ['claim 647: ##### 33 markdown  650: ##### 34 markdown  654: ##### 35 code ['claim 685: ##### 36 markdown  688: ##### 37 markdown  692: ##### 38 code ['claim 733: ##### 39 markdown  736: ##### 40 markdown  740: ##### 41 code ['claim 780: ##### 42 markdown  783: ##### 43 markdown  787: ##### 44 code ['claim 815: ##### 45 markdown  818: ##### 46 markdown  822: ##### 47 code ['claim 836: ##### 48 markdown  839: ##### 49 markdown  843: ##### 50 code ['claim 866: ##### 51 markdown  869: ##### 52 markdown  873: ##### 53 code ['claim 910: ##### 54 markdown  913: ##### 55 markdown  917: ##### 56 code ['claim 951: ##### 57 markdown  954: ##### 58 markdown  960: ##### 59 code  977: ##### 60 code ['claim 986: ##### 61 markdown  989: ##### 62 code ['claim 999: ##### 63 markdown  1002: ##### 64 markdown  1006: ##### 65 code ['claim 1030: ##### 66 markdown  1033: ##### 67 markdown  1037: ##### 68 code ['claim 1063: ##### 69 markdown  1066: ##### 70 markdown  1070: ##### 71 code ['claim 1084: ##### 72 markdown  1087: ##### 73 markdown  1091: ##### 74 code ['claim 1119: ##### 75 markdown  1122: ##### 76 markdown  1126: #
[... 113 more lines not kept]
```

**Agent**

I've read the report and the record. The verifier agrees with all 44 outcomes, so what remains is text corrections and a few added outputs. Next I'm reading the notebook cells involved.

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n '1,104p;249,410p' recordings.txt | cut -c1-1500
```

```
##### 0 markdown 
# Low-dimensional criticality in motor cortex (Fontenele et al. 2024): the recordings

**Paper.** Fontenele AJ, Sooter JS, Norman VK, Gautam SH, Shew WL (2024). Low-dimensional criticality embedded in
high-dimensional awake brain dynamics. *Science Advances* 10, eadj9303. [doi:10.1126/sciadv.adj9303](https://doi.org/10.1126/sciadv.adj9303).
The claims file was written from the version of record (PMC11051676) and its supplement.

**Dataset.** [Figshare 25451788](https://doi.org/10.6084/m9.figshare.25451788.v1), version 1, the version the task pins, the only one
published, and the item the paper cites. It holds spike times and wheel speed of 11 recordings, `SPK_Rec_0` to `SPK_Rec_10`.
The paper analysed 19. The analysis code the paper says is there is not.

**The power-law fit.** The Methods do not bound the exponent. The rule they give, applied without bounds, passes exponential data
over 4 decades, so this attempt assumes the bounds of a later routine by the same authors, `plfit2023.m` (exponents 0.9 to 3.5, more than 20
events). The bounds of ref. 38, on which the paper says it built (0.7 to 2.0), are as well supported by the text. They are not the main choice
because Figures 2G and 2J show mean exponents above 2 at small bins (read by eye), which those bounds could not give. The choice matters: fig1g, fig1ef-rest,
fig1k and, through the critical dimension, figs3-discard-20-percent come out differently with ref. 38's bounds, and their conclusions say so.

In the outputs: `main` is the assumed fit (sizes continuous, durations discrete); `cont` has both continuous; `auto` treats whole-number sizes as discrete;
`plfit2023` is a port of the authors' routine with all its choices at once (`auto`, and cut-offs on a grid of 10 per decade, which is coarser than the
"all the possible pairs" of the Methods); `ref38`, `wide` (0.9 to 5) and `literal` (no bounds) change the bounds. `all pairs` is the main fit with every pair
[... 246 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n '525,690p;733,782p;815,820p;866,872p' recordings.txt | cut -c1-1500
```

```
##### 28 markdown 
## fig1g-crackling-noise
> Avalanche sizes and durations of the full population sum follow the crackling noise scaling law at a bin of 50 ms.

##### 29 code ['claim:fig1g-crackling-noise']
def scaling(signal, grid="ms", fit="main", slope="one", pct="8"):
    """Measured and predicted exponents, recordings by bins."""
    tau, tau_t, k = (table(q, signal, grid, fit, pct) for q in ("tau", "tau_t", slope))
    p, pt = crit.predicted(tau, tau_t, k)
    return tau, tau_t, p, pt, k
for fit in ALL:
    for slope, text in (("one", "(a) single avalanches"), ("avg", "(b) mean size per duration")):
        tau, tau_t, p, pt, k = (x[50] for x in scaling("full", fit=fit, slope=slope))
        e, et = abs(p.mean() - tau.mean()) / tau.mean(), abs(pt.mean() - tau_t.mean()) / tau_t.mean()
        print(f"{fit:15s}{text:27s} tau {tau.mean():.2f} predicted {p.mean():.2f} ({e:.0%}); tau_t {tau_t.mean():.2f} predicted {pt.mean():.2f} ({et:.0%}); within 15%: {int(e <= .15) + int(et <= .15)} of 2")
tau, tau_t, p, pt, k = (x[50] for x in scaling("full"))
print("\nper recording (main fit, slope a):")
print(pd.DataFrame(dict(tau=tau, tau_pred=p, tau_t=tau_t, tau_t_pred=pt, slope=k, ratio=(tau_t - 1) / (tau - 1))).round(2).to_string())
--OUT--
main           (a) single avalanches       tau 1.42 predicted 1.67 (17%); tau_t 1.85 predicted 1.54 (16%); within 15%: 0 of 2
[... 209 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n '954,1086p;1193,1310p' recordings.txt | cut -c1-1800
```

```
##### 58 markdown 
## figs3-discard-20-percent, figs3-discard-half
> Discarding a random 20% of the neurons changes the critical subspace very little; the subsampled and original activity correlate above 0.9 in 18 of 19 recordings.

> Discarding half of the recorded neurons still gives a correlation above 0.8 on average with the original critical subspace.

##### 59 code 
def subset_corr(c, d, keep):
    """Correlation of the critical population sum with that rebuilt from PCs 1..d of the units kept."""
    lam, V = np.linalg.eigh(c.cov[np.ix_(keep, keep)])
    v = V[:, ::-1][:, :d]
    w = np.zeros(c.N)
    w[keep] = v @ v.sum(0)
    return corr_through(c.cov, c.weights(1, d), w)
def random_subsets(claim, frac):
    """Mean over 100 subsets per recording, for each of the five seeds."""
    out = []
    for s in crit.seeds(claim):
        rng = np.random.default_rng(s)
        out.append([np.mean([subset_corr(c, int(d), np.sort(rng.permutation(c.N)[int(round(frac * c.N)):])) for _ in range(100)])
[... 231 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n '1311,1330p;1412,1610p;1705,1735p;1868,1935p' recordings.txt | cut -c1-1800
```

```
##### 88 markdown 
## fig2g-size-exponent
> At an 8% threshold the size exponent falls as the bin grows up to 10 ms, and is then relatively steady and close to 1.5.

##### 89 code ['claim:fig2g-size-exponent']
for fit in ("main", "cont", "plfit2023", "ref38", "wide", "literal"):
    for sig in ("PC1-dca", "PC1-dcH", "full"):
        a = table("tau", sig, fit=fit).mean(); hi = a[a.index > 10]
        course = bool(a[1] > a[10] and abs(a[1] - a[10]) > hi.max() - hi.min())
        value = bool(abs(hi.mean() - 1.5) <= .15 or abs(a[50] - 1.5) <= .15)
        print(f"{fit:15s}{sig:8s} (a) mean above 10 ms {hi.mean():.2f}, (b) at 50 ms {a[50]:.2f} (1.35 to 1.65): {value}; 1 ms {a[1]:.2f}, 10 ms {a[10]:.2f}, spread above 10 ms {hi.max() - hi.min():.2f}: course {course}")
a = table("tau", "PC1-dca"); print("\nPC1-dca, main fit, mean by bin:"); print(a.mean().round(2).to_string()); print("per recording at 1 ms:", a[1].round(2).tolist(), "\nranges there:", table("rS", "PC1-dca")[1].round(2).tolist())

def at_bound(q, sig, fit):
    """Fits whose exponent sits on a bound of the fit, recordings by bins."""
    lo, hi = crit.BOUNDS[fit if fit in crit.BOUNDS else "authors"]
    x = table(q, sig, fit=fit)
    return (x <= lo + 1e-6) | (x >= hi - 1e-6)
print("\nfits with tau on a bound, of the recordings that have a fit, by bin; and the means without them")
for fit in ("main", "plfit2023", "ref38", "wide"):
[... 299 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n '1995,2045p;2101,2203p' recordings.txt | cut -c1-2500
```

```
##### 125 markdown 
### fig4g-wheel-speed
> Population activity in the critical subspace is correlated with wheel speed, while that in the desynchronized subspace is not.

##### 126 code ['claim:fig4g-wheel-speed']
def wheel_corr(i, fx, fw):
    """Correlation of both subspaces' sums with wheel speed, interpolated from 8 Hz to the 50 ms bins."""
    r, n = recs[i], int(recs[i]["wt"][-1] / crit.DT)
    w = np.interp((np.arange(n) + .5) * crit.DT, r["wt"], r["ws"])
    w = crit.highpass(w) if fw else w
    return [np.corrcoef(w, s[0][:n])[0, 1] for s in sub[fx][i]]
for lab, fx, fw in (("(a) activity filtered", True, False), ("(b) both filtered", True, True), ("(c) neither", False, False)):
    v = np.array([wheel_corr(i, fx, fw) for i in range(R)]); m = np.median(v, 0)
    print(f"{lab}: medians {m[0]:+.3f} critical, {m[1]:+.3f} desynchronized; higher in {(v[:, 0] > v[:, 1]).sum()} of {R}; positive and larger: {bool(m[0] > 0 and m[0] > m[1])}; desynchronized under 0.1: {bool(abs(m[1]) < .1)}\n  critical {v[:, 0].round(2)}\n  desynchronized {v[:, 1].round(2)}")
rng = np.random.default_rng(crit.seeds("fig4g-wheel-speed")[0])
null = []
for i in range(R):                                     # wheel speed shifted in time by 60 s or more, around the end
    r, n = recs[i], int(recs[i]["wt"][-1] / crit.DT)
    w = np.interp((np.arange(n) + .5) * crit.DT, r["wt"], r["ws"])
    null.append([[np.corrcoef(np.roll(w, k), sub[f][i][0][0][:n])[0, 1] for k in rng.integers(1200, n - 1200, 200)] for f in (True, False)])
[... 135 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cut -c1-1500 model.txt
```

```
<persisted-output>
Output too large (44.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5c5e46bb-112f-48ac-a496-9d520df8bff8/tool-results/b3462pxmt.txt

Preview (first 2KB):
##### 0 markdown 
# Low-dimensional criticality in motor cortex (Fontenele et al. 2024): the model

**Paper.** Fontenele AJ, Sooter JS, Norman VK, Gautam SH, Shew WL (2024). Low-dimensional criticality embedded in
high-dimensional awake brain dynamics. *Science Advances* 10, eadj9303. [doi:10.1126/sciadv.adj9303](https://doi.org/10.1126/sciadv.adj9303).
The claims file was written from the version of record (PMC11051676) and its supplement.

**Dataset.** [Figshare 25451788](https://doi.org/10.6084/m9.figshare.25451788.v1), version 1, the version the task pins, the only one
published, and the item the paper cites. It holds spike times and wheel speed of 11 recordings, `SPK_Rec_0` to `SPK_Rec_10`.
The paper analysed 19. The analysis code the paper says is there is not.

**The model.** The paper simulates a multivariate Hawkes process; no simulated data are deposited. The model is written here from the paper
and its code, `mhpSim.m` and `getLocCon.m` (Figshare 24530434, versions 1 and 2). The recordings are used for the number of avalanches
to match and for the comparisons. The MD5 of each data file is printed in the data check.

**The rate mu.** `mhpSim.m` divides its rate argument by the number of units, so mu = 6 is shared by all units, reading (a), and the outcomes are those of (a). The claims file also names
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cut -c1-1300 $TMPDIR/model.txt | sed -n '30,330p'
```

```
| fig1ef-power-law-avalanches | dataset | tested in recordings_fontenele_2024.ipynb |
| fig1g-crackling-noise | dataset | tested in recordings_fontenele_2024.ipynb |
| fig1ei-five-pcs-keep-criticality | dataset | tested in recordings_fontenele_2024.ipynb |
| fig1ef-rest-not-power-law | dataset | tested in recordings_fontenele_2024.ipynb |
| fig1j-first-pcs-carry-power-law | dataset | tested in recordings_fontenele_2024.ipynb |
| fig1k-critical-dimension | dataset | tested in recordings_fontenele_2024.ipynb |
| figs1-subspace-stable | dataset | tested in recordings_fontenele_2024.ipynb |
| figs1-stability-needs-coarse-graining | dataset | tested in recordings_fontenele_2024.ipynb |
| cv-spike-count-range | dataset | tested in recordings_fontenele_2024.ipynb |
| cv-isi-range | dataset | tested in recordings_fontenele_2024.ipynb |
| figs2-unrelated-to-running | dataset | tested in recordings_fontenele_2024.ipynb |
| figs3-discard-20-percent | dataset | tested in recordings_fontenele_2024.ipynb |
| figs3-discard-half | dataset | tested in recordings_fontenele_2024.ipynb |
| figs3-discard-top-loadings | dataset | tested in recordings_fontenele_2024.ipynb |
| fig2a-variance-first-five-pcs | dataset | tested in recordings_fontenele_2024.ipynb |
| fig2b-engaged-neurons | dataset | tested in recordings_fontenele_2024.ipynb |
| fig2c-correlation-with-population-sum | dataset | tested in recordings_fontenele_2024.ipynb |
| fig2d-range-needs-coarse-graining | dataset | tested in recordings_fontenele_2024.ipynb |
| fig2d-remaining-pcs-never-two-decades | dataset | tested in recordings_fontenele_2024.ipynb |
| fig2f-threshold-dependence | dataset | tested in recordings_fontenele_2024.ipynb |
[... 281 more lines not kept]
```

**Agent calls Bash**

```bash
cut -c1-1500 $TMPDIR/model.txt | sed -n '331,560p'
```

```
mu b cont    PC1-dca slope avg: inside the recordings' range, of 3, per seed [0, 1, 0, 0, 0]; ratio off the slope by ['597%', '72%', '316%', '199%', '219%']
mu b ref38   full    slope one: inside the recordings' range, of 3, per seed [0, 2, 0, 0, 0]; ratio off the slope by ['112%', '83%', '44%', '19%', '5%']
mu b ref38   full    slope avg: inside the recordings' range, of 3, per seed [0, 2, 0, 0, 0]; ratio off the slope by ['112%', '82%', '42%', '15%', '1%']
mu b ref38   PC1-dca slope one: inside the recordings' range, of 3, per seed [0, 2, 0, 0, 0]; ratio off the slope by ['112%', '83%', '44%', '19%', '5%']
mu b ref38   PC1-dca slope avg: inside the recordings' range, of 3, per seed [0, 2, 0, 0, 0]; ratio off the slope by ['112%', '82%', '42%', '15%', '1%']

main fit, mu (a):
  tau    model [1.5, 1.61, 1.5, 1.52, 1.44]; recordings 1.04 to 1.89, median 1.43
  tau_t  model [1.66, 1.76, 1.68, 1.7, 1.55]; recordings 1.21 to 2.19, median 1.62
  one    model [1.26, 1.27, 1.25, 1.26, 1.27]; recordings 1.19 to 1.38, median 1.32
  avg    model [1.25, 1.25, 1.24, 1.24, 1.26]; recordings 1.13 to 1.28, median 1.21
  model (tau_t - 1)/(tau - 1): [1.32, 1.24, 1.35, 1.34, 1.24] [15 s]


##### 16 markdown 
**Result: reproduced, on an assumption.** At 15 mean interspike intervals the model gives tau 1.50, tau_t 1.66 and a slope of 1.26, each inside the range of the recordings (1.04 to 1.89, 1.21 to 2.19 and 1.19 to 1.38). Its exponents' ratio is 5% off its slope, and 2 to 8% under the five seeds.

##### 17 markdown 
## fig3gh-experiments-match-near-critical-model
> The power-law ranges of the recordings, as a function of the time bin in mean interspike intervals, agree best with the near-critical model (0.99), and not with the subcritical one (0.9).
[... 205 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '688,735p' $TMPDIR/recordings.txt; python - <<'E'
import re
t=open('claims/fontenele-2024.yaml').read()
for c in ['fig1j-first','figs2-unrel','fig2f-thr','figs6-model','fig2gj','fig4g','fig2b','figs3-discard-top','figs3-discard-half','fig3f']:
    i=t.find('- id: '+c); j=t.find('\n- id: ',i+5); print(t[i:j],'\n')
E
sed -n 1,60p claims/fontenele-2024.yaml
```

```
##### 37 markdown 
## fig1j-first-pcs-carry-power-law
> The size power-law range stays high whatever number of leading PCs is kept, but drops markedly once more than a few leading PCs are removed.

##### 38 code ['claim:fig1j-first-pcs-carry-power-law']
for name in ("authors", "ref38", "literal"):
    k = np.array([x.min() for x in kept[name]])
    below = np.array([bool((x[1:14] < 1.5).any()) for x in removed[name]])
    print(f"{name:8s}PCs 1 to d at 1.5 or more for every d in {(k >= 1.5).sum()} of {R} (lowest {k.min():.2f}); PCs d+1 to N below 1.5 by d = 13 in {below.sum()} of {R}")
print("\nmain fit, size range after removing d PCs:")
print(pd.DataFrame({d: [x[d] for x in removed["authors"]] for d in (0, 1, 2, 3, 4, 5, 6, 8, 10, 13, 20, 40)}).round(2).to_string())
print("\nshare of all d from 1 to N/2 with a range below 1.5 after removal:", [round(float((x[1:len(x) // 2] < 1.5).mean()), 2) for x in removed["authors"]])
fig, ax = plt.subplots(2, 6, figsize=(14, 4.6), sharey=True)
for i, a in enumerate(ax.flat[:R]):
    a.plot(np.arange(1, len(kept["authors"][i]) + 1), kept["authors"][i], ".", ms=3, color="tab:red")
    a.plot(np.arange(len(removed["authors"][i])), removed["authors"][i], ".", ms=3, color="tab:blue"); a.axhline(1.5, ls="--", c="k", lw=.7); a.set_title(f"rec {i}", fontsize=9)
ax.flat[-1].axis("off"); ax[1, 0].set(xlabel="cutoff dimension", ylabel="size range (dec)"); plt.tight_layout(); plt.show()
print(f"plotted ranges run from {min(min(x.min() for x in kept['authors']), min(x.min() for x in removed['authors'])):.2f} to {max(x.max() for x in kept['authors']):.2f}")
--OUT--
authors PCs 1 to d at 1.5 or more for every d in 11 of 11 (lowest 1.96); PCs d+1 to N below 1.5 by d = 13 in 10 of 11
[... 253 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '1739,1868p' $TMPDIR/recordings.txt; sed -n '1034,1062p' $TMPDIR/recordings.txt >/dev/null; which python; python -V; ls executed/fontenele-2024/.venv/bin | head -30; grep -n "findings:" -A12 attempts/allen-2026-01.yaml | grep -n "finding:" -A8; nproc; free -g | head -2; date -u
```

```
##### 106 code ['claim:fig3gh-experiments-in-isi-units']
for fit in crit.FITS:
    for sig in ("full", "PC1-dca"):
        s, t = table("rS", sig, "isi", fit).mean(), table("rT", sig, "isi", fit).mean(); up = [15, 20, 30, 50, 70, 100]
        a, b = bool(s[1] < 2 and (s[up] > 2).all()), bool((t[up] > t[1]).all())
        print(f"{fit:15s}{sig:8s} size range at one <ISI> {s[1]:.2f}, lowest from 15 to 100 {s[up].min():.2f}: {a}; duration {t[1]:.2f}, lowest from 15 {t[up].min():.2f}: {b}")
print("\nmean ranges, main fit:"); print(pd.DataFrame({(q, s): table(q, s, "isi").mean() for q in ("rS", "rT") for s in ("full", "PC1-dca")}).T.round(2).to_string())
--OUT--
main           full     size range at one <ISI> 1.96, lowest from 15 to 100 2.13: True; duration 1.26, lowest from 15 1.90: True
main           PC1-dca  size range at one <ISI> 1.83, lowest from 15 to 100 2.26: True; duration 1.37, lowest from 15 1.92: True
cont           full     size range at one <ISI> 1.96, lowest from 15 to 100 2.13: True; duration 1.36, lowest from 15 1.42: True
cont           PC1-dca  size range at one <ISI> 1.83, lowest from 15 to 100 2.26: True; duration 1.42, lowest from 15 1.50: True
auto           full     size range at one <ISI> 1.63, lowest from 15 to 100 2.15: True; duration 1.26, lowest from 15 1.90: True
auto           PC1-dca  size range at one <ISI> 1.83, lowest from 15 to 100 2.26: True; duration 1.37, lowest from 15 1.92: True
plfit2023      full     size range at one <ISI> 1.62, lowest from 15 to 100 2.00: True; duration 1.24, lowest from 15 1.73: True
plfit2023      PC1-dca  size range at one <ISI> 1.76, lowest from 15 to 100 1.96: False; duration 1.35, lowest from 15 1.82: True

--OUT--
ref38          full     size range at one <ISI> 1.33, lowest from 15 to 100 2.27: True; duration 0.78, lowest from 15 1.90: True
ref38          PC1-dca  size range at one <ISI> 2.16, lowest from 15 to 100 2.31: False; duration 0.91, lowest from 15 1.70: True
[... 155 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '171,248p;913,953p;1087,1167p;1330,1410p' $TMPDIR/recordings.txt | cut -c1-900
```

```
##### 4 markdown 
The README's description (unit id and time in seconds; wheel speed at 8 Hz) agrees with the values. The
wheel speed has no unit, which no claim needs, as each uses it relative to its maximum or in a correlation.

Do wheel speed and spikes share a clock? The correlation of wheel speed with the population count, both in 0.125 s
bins, is computed at every shift from -30 to +30 s and compared with shifts of 30 to 600 s. Every wheel file ends
about 18.9 s before the last spike. If the wheel had started that much later than the spikes, on a clock of its own, the correlation would peak at
+18.9 s (a positive shift pairs the wheel with later spikes).

##### 5 code ['finding-wheel-ends-early']
scan = {}
for r in recs:
    x, w = crit.Counts(r, 0.125).X, r["ws"]
    def cc(k):
        i = np.arange(max(0, -k), min(len(w), len(x) - k))
        return np.corrcoef(w[i], x[i + k])[0, 1]
    lags = np.arange(-240, 241)
    v = scan[r["rec"]] = np.array([cc(k) for k in lags])
    q95 = np.quantile(np.abs([cc(k) for k in np.r_[-4800:-239:40, 240:4801:40]]), .95)
    k, near = np.argmax(np.abs(v)), np.abs(v[216:265]).max()
[... 261 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '95,260p' entries/fontenele-2024/hawkes.py; sed -n 1,80p tools/entry.py; cat .gitignore | head -50; git status --short | head; sed -n 60,110p claims/fontenele-2024.yaml
```

```
d = start[j + 1] - start[j]
        k = rng.poisson(w * d) if d > 0 else 0
        if n + k > len(t):
            t, u = _grow(t, int(1.5 * (n + k))), _grow(u, int(1.5 * (n + k)))
        for _ in range(k):
            s = t[i] + rng.exponential(1.0)
            if s < T:
                t[n], u[n] = s, target[start[j] + int(rng.random() * d)]
                n += 1
        i += 1
    return t[:n], u[:n]


def simulate(rng, net, L, T, mu_total=None, mu_unit=None, rho=None):
    """Spike times in [0, T) and units. With mu_total (reading a) the run starts 10/(1-L) earlier and
    that part is dropped. With mu_unit (reading b) such a lead-in would cost far more than the run, so it starts at
    the stationary mean intensity, whose fluctuations are about 0.3% there."""
    start, target = net
    n = len(start) - 1
    w = L / (largest_eigenvalue(net) if rho is None else rho)
[... 332 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t1.py <<'E'
import os,sys,time
os.environ["OPENBLAS_NUM_THREADS"]="1"
sys.path.insert(0,os.path.abspath("entries/fontenele-2024"))
import numpy as np, crit, hawkes
files=crit.list_files()
t=time.time(); r=crit.load_recording(files,5); print("load",time.time()-t)
c=crit.Counts(r,.05); c.pca()
t=time.time(); k=[crit.fit_power_law(crit.avalanches(c.psum(1,d))[0])["range"] for d in range(1,c.N+1)]; print("kept main",time.time()-t)
t=time.time(); k=[crit.plfit2023(crit.avalanches(c.psum(1,d))[0])["range"] for d in range(1,c.N+1)]; print("kept port",time.time()-t,min(k))
for ms in (3,50,500):
    c=crit.Counts(r,ms/1000); c.pca(); t=time.time(); x=crit.removal_curve(c,stop_below=True,bounds="ref38"); print(ms,"dcH38",len(x)-1,time.time()-t)
rng=lambda s: (0,s,3,False,False,"a",600000)
t=time.time(); print(hawkes.lattice_job(rng(1)),time.time()-t)
E
date -u; NUMBA_CACHE_DIR=$TMPDIR/nb executed/fontenele-2024/.venv/bin/python $TMPDIR/t1.py; sed -n '1168,1192p' $TMPDIR/recordings.txt; sed -n '1937,1963p' $TMPDIR/recordings.txt; sed -n '817,835p' $TMPDIR/recordings.txt; sed -n '783,816p' $TMPDIR/recordings.txt;git status --short | grep -v '^??'
```

```
Sat Dec 26 10:46:13 UTC 2026
load 2.472637176513672
kept main 4.769567251205444
kept port 1.519277811050415 2.931457870689005
3 dcH38 0 0.016757488250732422
50 dcH38 2 0.04436755180358887
500 dcH38 15 0.09564733505249023
[{'seed': 0, 'side': 3, 'periodic': False, 'self': False, 'mu': 'a', 'fit': 'authors', 'spikes': 769791, 'start': np.float64(4.543484456978157), 'dc': 21}, {'seed': 0, 'side': 3, 'periodic': False, 'self': False, 'mu': 'a', 'fit': 'ref38', 'spikes': 769791, 'start': np.float64(4.543484456978157), 'dc': 25}] 4.097895622253418
##### 79 markdown 
## fig2d-remaining-pcs-never-two-decades
> For the subspace of PCs 6 to N the size power-law range never exceeds two decades at any time bin.

##### 80 code ['claim:fig2d-remaining-pcs-never-two-decades']
for sig, fits in (("PC6-N", crit.FITS), ("PCdca+1-N", ("main", "cont", "ref38"))):
    for fit in fits:
        a = table("rS", sig, fit=fit)
        print(f"{sig:10s}{fit:15s} highest mean over bins {a.mean().max():.2f} at {a.mean().idxmax()} ms; single recording and bin pairs above 2: {(a > 2).sum().sum()} of {a.notna().sum().sum()}, in {(a > 2).any(axis=1).sum()} recordings")
--OUT--
PC6-N     main            highest mean over bins 1.73 at 200.0 ms; single recording and bin pairs above 2: 7 of 143, in 5 recordings
PC6-N     cont            highest mean over bins 1.73 at 200.0 ms; single recording and bin pairs above 2: 7 of 143, in 5 recordings
[... 93 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit1.py <<'E'
import nbformat, re
R='entries/fontenele-2024/recordings_fontenele_2024.ipynb'; M='entries/fontenele-2024/model_fontenele_2024.ipynb'
def sub(c,a,b,n=1):
    assert c.source.count(a)==n,(c.source.count(a),a); c.source=c.source.replace(a,b)
nb=nbformat.read(R,4); C=nb.cells
sub(C[5],"'  aligned within 3 s'","'  above the far shifts within 3 s'")
# duplicates
i=C[10].source.index("dup = [shared(r) for r in recs]")
C[10].source=C[10].source[:i].replace("n, tr = len(rec[\"ids\"]), None\n","n = len(rec[\"ids\"])\n")+'''dup = [shared(r) for r in recs]
for r, d in zip(recs, dup):
    print(f"rec {r['rec']:2d}: {len(d)} pairs", "; ".join(f"unit {r['ids'][s]:.0f} in {r['ids'][l]:.0f}: {round(f * k)} of {k} spikes, {100 * f:.1f}% (chance {c:.1%})"
                                                         for s, l, f, k, c in sorted(d, key=lambda q: -q[2])))
share = np.array([q[2] for d in dup for q in d])
print(f"pairs in all: {len(share)}; every spike shared in {(share == 1).sum()}, 95% or more in {(share >= .95).sum()}, 80% or more in {(share >= .8).sum()}, 50 to 80% in {(share < .8).sum()}")
print("\\nwhat the smaller units do to pairwise correlations of the counts in 50 ms bins")
for r, d in zip(recs, dup):
    rho = np.corrcoef(crit.Counts(r, crit.DT).Z.toarray().T)
    keep = np.setdiff1d(np.arange(len(rho)), [q[0] for q in d])
    off = lambda x: x[np.triu_indices(len(x), 1)]
    pairs = [rho[q[0], q[1]] for q in d]
    print(f"rec {r['rec']:2d}: units {len(rho)}, without the smaller units {len(keep)}; mean over all pairs {off(rho).mean():.4f} and {off(rho[np.ix_(keep, keep)]).mean():.4f}"
          + (f"; median over the pairs that share spikes {np.median(pairs):.2f}" if pairs else ""))'''
sub(C[15],'kept = {n: [d["kept", n] for d in D] for n in ("authors", "ref38", "literal")}','kept = {n: [d["kept", n] for d in D] for n in ("authors", "ref38", "literal", "plfit2023")}')
sub(C[38],'for name in ("authors", "ref38", "literal"):','for name in ("authors", "ref38", "literal", "plfit2023"):')
sub(C[38],'{name:8s}PCs 1 to d','{name:10s}PCs 1 to d')
for k in (56,83,86): sub(C[k],'for fit in ("main", "cont", "ref38", "literal"):','for fit in ("main", "cont", "plfit2023", "ref38", "literal"):')
sub(C[59],'def random_subsets(claim, frac):\n    """Mean over 100 subsets per recording, for each of the five seeds."""','def random_subsets(claim, frac, dims=dca):\n    """Mean over 100 subsets per recording, for each of the five seeds."""')
sub(C[59],'for c, d in zip(c50, dca)])','for c, d in zip(c50, dims)])')
s=C[65].source; h,b=s.split('\n',1)
C[65].source=h+'\ndef top_loadings(dims):\n'+'\n'.join('    '+l for l in b.replace('zip(c50, dca)','zip(c50, dims)').split('\n'))+'\ntop_loadings(dca)'
sub(C[92],'tau gap {a:.0%} below 10 ms, {b:.0%} above; tau_t gap {at:.0%} below, {bt:.0%} above -> {v}','tau gap {a:.1%} below 10 ms, {b:.1%} above; tau_t gap {at:.1%} below, {bt:.1%} above -> {v}')
s=C[126].source
i=s.index('for lab, fx, fw in'); j=s.index('rng = np.random')
blk=s[i:j].rstrip('\n')
s=s[:i]+'def wheel_table(sub):\n'+'\n'.join('    '+l for l in blk.replace('wheel_corr(i, fx, fw)','wheel_corr(i, fx, fw, sub)').split('\n'))+'\nwheel_table(sub)\n'+s[j:]
s=s.replace('def wheel_corr(i, fx, fw):','def wheel_corr(i, fx, fw, sub=sub):')
C[126].source=s
C[131].source='''## Dependent claims with another critical dimension
The critical dimension depends on the bounds of the fit. Here every claim that takes the critical dimension at 50 ms and no other result of the fit (Figure 4, Figs. S1 and S3,
Figure 2B) and Fig. S2 are repeated with the critical dimensions that ref. 38's bounds give, with the seeds of the claims. The `ref38` lines of the other claims above change the fit and keep the critical
dimension of the main fit.'''
C[132].source='''d38 = np.array([crit.critical_dimension(x)[0] for x in removed["ref38"]]).astype(int)
print("dc with ref. 38's bounds:", d38)
print("\\nfigs1, halves of a recording")
for ms in (5, 50, 500):
    v = np.array([halves(r, ms / 1000, d) for r, d in zip(recs, d38)]); print(f"{ms} ms: median {np.median(v):.3f}, above 0.9 in {(v > .9).sum()} of {R}")
print("\\nfigs3, random subsets, the five seeds")
v = random_subsets("figs3-discard-20-percent", 0.2, d38); print(f"20% dropped: above 0.9 in {(v > .9).sum(1)} of {R} (10 needed)")
v = random_subsets("figs3-discard-half", 0.5, d38); print(f"half dropped: mean {v.mean(1).round(4)} (above 0.8 expected)")
print("\\nfigs3, top loadings (above 0.8 expected)")
top_loadings(d38)
print("\\nfig2b, engaged units; dc held at its 50 ms value, or found again at each bin with ref. 38's bounds")
eng = pd.DataFrame(crit.run_jobs(crit.engaged_job, [(r, ms, d, "ref38") for ms in (3, 50, 500) for r, d in zip(recs, d38)]))
for col in ("raw_held", "raw_found", "reb_held", "reb_found"):
    x = 100 * eng.pivot(index="rec", columns="ms", values=col).div(info.units, axis=0); s = x.mean()
    n = eng.pivot(index="rec", columns="ms", values=col).mean()
    print(f"{col}: mean units at 3, 50, 500 ms {n[3]:.1f}, {n[50]:.1f}, {n[500]:.1f}; share {s[3]:.1f}%, {s[50]:.1f}%, {s[500]:.1f}%; criterion met: {bool(n[500] > n[50] > n[3] and s[500] >= 20 and s[3] < 10)}; recordings with a dc at 3 ms: {x[3].notna().sum()}")
print("\\nfigs2, relation to the fraction of time running (threshold 0.0125)")
G = [crit.fit_all(c.psum(1, int(d)), fits=("ref38",))[0] for c, d in zip(c50, d38)]
print("; ".join("{} r = {:+.2f}, p = {:.3f}".format(q, *stats.pearsonr(run, [g[q] for g in G])) for q in ("rS", "rT", "tau", "tau_t")))
print("\\nFigure 4, filtered")
sub38 = {f: [subspaces(c, int(d), f) for c, d in zip(c50, d38)] for f in (True, False)}
f = lambda g: np.array([[g(s) for s in x] for x in sub38[True]])
for lab, g in (("variance", lambda s: s[0].var()), ("skewness", lambda s: stats.skew(s[0])), ("correlation time (s)", lambda s: .05 * crit.drop_lag(crit.autocorrelation(s[0], 2000))), ("mean pairwise correlation", lambda s: s[1])):
    v = f(g); print(f"{lab}: medians {np.median(v[:, 0]):.3f} and {np.median(v[:, 1]):.3f}, higher in the critical subspace in {(v[:, 0] > v[:, 1]).sum()}")
print("\\nfig4g, wheel speed")
wheel_table(sub38)'''
nbformat.write(nb,R)
nb=nbformat.read(M,4); C=nb.cells
sub(C[15],'for fit in ("main", "cont", "ref38"):','for fit in ("main", "cont", "ref38", "literal"):')
nbformat.write(nb,M)
p='entries/fontenele-2024/crit.py'; s=open(p).read()
s=s.replace('''def run_jobs(func, jobs, workers=4):''','''def engaged_job(args):
    """Units correlated above 0.2 with the critical population sum (fig2b-engaged-neurons), as in bin_job,
    with dc held at `d` and found again at this bin with the given bounds; raw is by the units' original
    counts, reb by their rebuilt ones."""
    rec, ms, d, bounds = args
    c = Counts(rec, ms / 1000)
    lam, V = c.pca()
    curve = removal_curve(c, stop_below=True, bounds=bounds)
    found = len(curve) - 1 if curve[-1] < CUTOFF and len(curve) > 1 else np.nan
    out = dict(rec=rec["rec"], ms=ms)
    for name, k in (("held", d), ("found", found)):
        out[f"raw_{name}"] = out[f"reb_{name}"] = np.nan
        if np.isfinite(k):
            k = int(k)
            w = c.weights(1, k)
            var = w @ c.cov @ w
            Cr = (V[:, :k] * lam[:k]) @ V[:, :k].T
            out[f"raw_{name}"] = int(((c.cov @ w) / np.sqrt(np.diag(c.cov) * var) > 0.2).sum())
            out[f"reb_{name}"] = int(((Cr @ w) / np.sqrt(np.diag(Cr).clip(1e-300) * var) > 0.2).sum())
    return out


def run_jobs(func, jobs, workers=4):''',1)
a='''    out["removed", "plfit2023"] = removal_curve(c, fit=plfit2023)\n'''
assert a in s
s=s.replace(a,a+'''    out["kept", "plfit2023"] = np.array([plfit2023(avalanches(c.psum(1, d))[0])["range"] for d in range(1, c.N + 1)])\n''')
open(p,'w').write(s)
p='entries/fontenele-2024/hawkes.py'; s=open(p).read()
a='    for b in ("authors", "ref38"):\n        curve'
assert a in s
s=s.replace(a,'''    # no bounds only on the paper's own lattice, as that curve seldom stops early
    for b in ("authors", "ref38") + (("literal",) if reading == "a" and not periodic and not self_connections else ()):
        curve''')
open(p,'w').write(s)
E
python $TMPDIR/edit1.py && git diff --stat
cat > $TMPDIR/t2.py <<'E'
import os,sys,time,nbformat
os.chdir("entries/fontenele-2024"); sys.path.insert(0,os.getcwd())
C=nbformat.read("recordings_fontenele_2024.ipynb",4).cells
import matplotlib; matplotlib.use("Agg")
g=globals()
def run(k):
    t=time.time(); exec(C[k].source,g); print(f"--- cell {k}: {time.time()-t:.0f} s",flush=True)
run(1)
info=pd.DataFrame(dict(units=[len(r["ids"]) for r in recs])); info["running"]=[(r["ws"]>.15*r["ws"].max()).mean() for r in recs]
run(10)
c50=[crit.Counts(r,crit.DT) for r in recs]
dca=np.array([6.,6,17,4,8,1,1,4,1,2,4]); d38_=[6,6,17,3,2,2,2,6,1,2,2]
def corr_through(C, a, b): return (a @ C @ b) / np.sqrt((a @ C @ a) * (b @ C @ b))
exec(C[44].source[:C[44].source.index("stab =")],g); run_=info.running.to_numpy()
run(59); exec("run2=run",g)
removed={"ref38":[np.r_[np.full(d,2.),1.] for d in d38_]}
s=C[112].source; exec(s,g)
exec(C[65].source,g); exec(C[126].source.split("rng = np")[0],g)
src=C[132].source.replace("pearsonr(run,","pearsonr(run_,")
t=time.time(); exec(src,g); print(time.time()-t)
E
cat > $TMPDIR/t3.py <<'E'
import os,sys,time
os.environ["OPENBLAS_NUM_THREADS"]="1"
sys.path.insert(0,os.path.abspath("entries/fontenele-2024")); import hawkes
for side in (3,9):
    t=time.time(); print([(x['fit'],x['dc']) for x in hawkes.lattice_job((0,1,side,False,False,"a",600000))],time.time()-t)
E
export NUMBA_CACHE_DIR=$TMPDIR/nb PYTHONDONTWRITEBYTECODE=1; P=executed/fontenele-2024/.venv/bin/python
(timeout 240 $P $TMPDIR/t3.py > $TMPDIR/t3.log 2>&1 &) ; OPENBLAS_NUM_THREADS=1 timeout 300 $P $TMPDIR/t2.py 2>&1 | cut -c1-1500; cat $TMPDIR/t3.log; date -u
```

```
entries/fontenele-2024/crit.py                     |  23 +++++
 entries/fontenele-2024/hawkes.py                   |   3 +-
 entries/fontenele-2024/model_fontenele_2024.ipynb  |   2 +-
 .../fontenele-2024/recordings_fontenele_2024.ipynb | 104 +++++++++++++--------
 4 files changed, 92 insertions(+), 40 deletions(-)
figshare:25451788/1: 23 files, 11 recordings loaded in 24 s
--- cell 1: 25 s
rec  0: 1 pairs unit 199 in 186: 10702 of 10922 spikes, 98.0% (chance 0.6%)
rec  1: 1 pairs unit 162 in 178: 592 of 684 spikes, 86.5% (chance 0.1%)
rec  2: 3 pairs unit 271 in 265: 102 of 106 spikes, 96.2% (chance 0.0%); unit 235 in 266: 140 of 176 spikes, 79.5% (chance 0.0%); unit 202 in 250: 103 of 141 spikes, 73.0% (chance 0.4%)
rec  3: 8 pairs unit 10 in 9: 129 of 129 spikes, 100.0% (chance 0.7%); unit 24 in 16: 151 of 151 spikes, 100.0% (chance 0.5%); unit 71 in 74: 131 of 131 spikes, 100.0% (chance 0.2%); unit 11 in 9: 439 of 440 spikes, 99.8% (chance 0.7%); unit 20 in 9: 427 of 436 spikes, 97.9% (chance 0.7%); unit 65 in 74: 4232 of 4342 spikes, 97.5% (chance 0.2%); unit 90 in 89: 143 of 181 spikes, 79.0% (chance 0.1%); unit 103 in 106: 103 of 159 spikes, 64.8% (chance 0.4%)
rec  4: 1 pairs unit 212 in 195: 1339 of 1495 spikes, 89.6% (chance 0.8%)
rec  5: 17 pairs unit 40 in 33: 101 of 101 spikes, 100.0% (chance 0.5%); unit 265 in 263: 734 of 734 spikes, 100.0% (chance 0.2%); unit 253 in 263: 3969 of 3973 spikes, 99.9% (chance 0.2%); unit 369 in 33: 446 of 447 spikes, 99.8% (chance 0.5%); unit 206 in 226: 177 of 185 spikes, 95.7% (chance 0.9%); unit 177 in 176: 2452 of 2623 spikes, 93.5% (chance 0.8%); unit 220 in 226: 197 of 211 spikes, 93.4% (chance 0.9%); unit 265 in 253: 667 of 734 spikes, 90.9% (chance 0.1%); unit 187 in 175: 488 of 557 spikes, 87.6% (chance 0.2%); unit 164 in 176: 194 of 224 spikes, 86.6% (chance 0.8%); unit 134 in 123: 4022 of 4691 spikes, 85.7% (chance 0.3%); unit 137 in 142: 138 of 169 spikes, 81.7% (chance 0.8%); unit 192 in 213: 135 of 170 spike
[... 91 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
t=open('claims/fontenele-2024.yaml').read()
for c in ['figs3-discard-20','fig4e','fig4f','fig4d','figs1-sub','figs7','fig1g','fig1ei']:
    i=t.find('- id: '+c); j=t.find('\n- id: ',i+5); k=t.find('  criterion:',i); print(c,t[k:j],'\n')
E
sed -n '472,527p' $TMPDIR/recordings.txt; grep -n "log(S)\|best fit\|goodness\|plfit" paper/*.txt | cut -c1-900
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/edit2.py <<'E'
import nbformat
R='entries/fontenele-2024/recordings_fontenele_2024.ipynb'; M='entries/fontenele-2024/model_fontenele_2024.ipynb'
def sub(c,a,b):
    assert c.source.count(a)==1,(c.source.count(a),a); c.source=c.source.replace(a,b)
nb=nbformat.read(R,4); C=nb.cells
sub(C[0],'''The choice matters: fig1g, fig1ef-rest,
fig1k and, through the critical dimension, figs3-discard-20-percent come out differently with ref. 38's bounds, and their conclusions say so.''',
'''The choice matters: fig1g, fig1ef-rest,
fig1k, fig2gj, the model claim figs6 and, through the critical dimension, figs3-discard-20-percent and figs3-discard-half come out differently with ref. 38's bounds, and their conclusions say so.''')
C[30].source='''**Result: partially reproduced, on an assumption.** The result turns on how the sizes of the full sum are fitted, which the paper leaves open. Durations are whole numbers of bins and get a discrete likelihood, as in the authors' later routine and as for fig1ei. The sizes of the full sum are whole numbers too. With a continuous likelihood for them, the main fit, the mean measured and predicted exponents differ by 17% (tau 1.42 against 1.67) and 16% (tau_t 1.85 against 1.54), over the 15% cut-off, and every pair of cut-offs gives 18% and 17%. With a discrete one, as that routine has for whole numbers, both agree under slope (a) (14% and 14%, or 15% and 14% in the port of that routine) and neither under slope (b). With both likelihoods continuous, the other reading the claims file names, both agree (13% and 13%; 15% and 14% under slope (b)). With ref. 38's bounds they agree within 2 to 4%, which would be reproduced.'''
sub(C[33],"on whole-number durations having a discrete likelihood, as in that routine.","on a discrete likelihood for durations, which are whole numbers of bins, as in that routine. The rebuilt sizes are not whole numbers, so the choice left open for fig1g does not arise.")
C[39].source+=" With no bounds on the exponent it does so in none, so the claim depends on the bounds."
sub(C[61],"So do the critical dimensions from ref. 38's bounds (last section before the summary).","With the critical dimensions from ref. 38's bounds the claim's seed gives 9 too, so the outcome would change (9 to 11 under the five seeds; last section before the summary).")
C[63].source+=" With the critical dimensions from ref. 38's bounds the mean is 0.806 under the claim's seed and 0.806 to 0.814 under the five, which would be reproduced (last section before the summary)."
C[66].source+=" With the critical dimensions from ref. 38's bounds the split is the same: 0.848 and 0.842 rounded down, 0.779 and 0.762 rounded up."
C[72].source+=" With the critical dimensions from ref. 38's bounds the shares are 4.7%, 18.4% and 40.2%."
sub(C[93],"and without them they are 23% and 24%.","and without them they are 23% and 24%; either would be reproduced.")
C[104].source+=" At 30 intervals durations favour the log-normal in 9 to 11 of 11 with a discrete likelihood and in 5 to 8 with a continuous one."
C[127].source+=" With the critical dimensions from ref. 38's bounds the unfiltered medians are +0.096 and +0.010, higher in 10 of 11, and the criterion is not met with the activity alone filtered, where both medians are +0.001."
s=C[134]
sub(s,'''Bounds on the power-law exponent are assumed, and fig1g, fig1ef-rest, fig1k
and figs3-discard-20-percent change with ref. 38's bounds.''','''Bounds on the power-law exponent are assumed. With ref. 38's bounds
fig1g, fig1ef-rest, fig2gj and figs3-discard-half would be reproduced, fig1k partially reproduced, and figs3-discard-20-percent would no longer reach its count. In the model notebook figs6 would be reproduced.''')
sub(s,"47 pairs in all, up to 100%.","47 pairs in all, 6 of them with every spike shared.")
nbformat.write(nb,R)
nb=nbformat.read(M,4); C=nb.cells
sub(C[0],"`ref38` has the bounds of ref. 38 (0.7 to 2.0) and `literal` none.","`ref38` has the bounds of ref. 38 (0.7 to 2.0) and `literal` none.\nOf the claims here only figs6 comes out differently with ref. 38's bounds.")
C[16].source+=" With both likelihoods continuous the three stay inside, but the ratio is 14% off its slope, over the 10% limit, which would be partially reproduced."
C[25].source+=" With ref. 38's bounds the spreads are 0.73 at 0.99, 1.08 at 0.9 and 0.75 at 0.7, smallest at 0.99 under the claim's seed and in four of five seeds, which would be reproduced."
sub(C[30],"Bounds on the power-law exponent are assumed.","Bounds on the power-law exponent are assumed; with ref. 38's, figs6 would be reproduced.")
nbformat.write(nb,M)
p='entries/fontenele-2024/README.md'; s=open(p).read()
i=s.index("The bounds are taken from a later routine"); j=s.index("The deposit is not the paper's sample.")
s=s[:i]+'''The bounds are taken from a later routine by the same authors, `plfit2023.m`. With those of ref. 38, which the paper built on, seven outcomes
would change: fig1g, fig1ef-rest, fig2gj, figs3-discard-half and figs6 to reproduced, fig1k to partially reproduced, and figs3-discard-20-percent would fall one recording
short. The notebooks repeat every claim that rests on the bounds, or on the critical dimension at 50 ms that they give, with ref. 38's bounds. For the recordings, the claims on the fit itself are also shown
with no bounds and with a port of the authors' routine. The model claims are shown with no bounds, on the paper's own lattice only for figs7.

'''+s[j:]
open(p,'w').write(s)
E
python $TMPDIR/edit2.py && sed -n 55,85p entries/fontenele-2024/README.md; git diff entries/fontenele-2024/hawkes.py; date -u
time python tools/entry.py all entries/fontenele-2024 2>&1 | tail -20; date -u
```

```
A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

Most outcomes rest on one assumption. The paper does not say which exponents its power-law fit allowed, and without bounds the fit
accepts data that are not power laws. The bounds are taken from a later routine by the same authors, `plfit2023.m`. With those of ref. 38, which the paper built on, seven outcomes
would change: fig1g, fig1ef-rest, fig2gj, figs3-discard-half and figs6 to reproduced, fig1k to partially reproduced, and figs3-discard-20-percent would fall one recording
short. The notebooks repeat every claim that rests on the bounds, or on the critical dimension at 50 ms that they give, with ref. 38's bounds. For the recordings, the claims on the fit itself are also shown
with no bounds and with a port of the authors' routine. The model claims are shown with no bounds, on the paper's own lattice only for figs7.

The deposit is not the paper's sample. 8 recordings are missing, and an unstated limit on units (at least 100 spikes, none above 10.0007 Hz) seems to apply, so the
descriptive claims that failed (recordings-and-units, mean-firing-rate, fig1c, cv-spike-count-range) are not clean evidence against the paper.

`table_s1.py` reads Table S1 of the supplement, which exists only as a picture, by character recognition, for tables1-previous-studies.

Checks made: file sizes and MD5, sorting and sampling grid of the spike times, wheel sampling rate, missing values, recordings deposited
twice, units that share spikes, alignment of wheel speed and spikes at shifts up to 30 s, the fit on synthetic data, the grid of cut-offs against all pairs,
PCA against numpy, and the simulator against a port of the paper's code.
diff --git a/entries/fontenele-2024/hawkes.py b/entries/fontenele-2024/hawkes.py
index 4c53b7ec..5c3d4ff9 100644
--- a/entries/fontenele-2024/hawkes.py
+++ b/entries/fontenele-2024/hawkes.py
[... 20 more lines not kept]
```

**Agent**

Both notebooks pass. Now I'm comparing the new outputs with the text.

**Agent calls Bash**

```bash
for n in recordings model; do python3 $TMPDIR/dump.py executed/fontenele-2024/${n}_fontenele_2024.ipynb o > $TMPDIR/${n}2.txt; diff <(cut -c1-1800 $TMPDIR/$n.txt|grep -v -- "--OUT--"|grep -v '^$') <(cut -c1-1800 $TMPDIR/${n}2.txt|grep -v -- "--OUT--"|grep -v '^$') | grep '^>' | grep -v '^> #####' > $TMPDIR/d$n; done
grep -n "plfit2023\|PC1-dca slope\|run time\|literal\|pairs in all\|holds\|dropped\|raw_\|reb_\|median\|(a)\|(c)\|above the far\| r = " $TMPDIR/drecordings | cut -c1-420; echo; cut -c1-420 $TMPDIR/dmodel; grep -n "def entry_hash" -A25 tools/entry.py
```

```
3:>           f"{'  above the far shifts within 3 s' if near > q95 else '  not established'}")
4:> rec  0: first wheel sample 0.0625 s, steps 0.1250 to 0.1250 s, ends 18.84 s before the last spike; r at 0 +0.238, at +18.8 s +0.054, largest within 30 s +0.242 at +0.12 s; 95% of |r| at far shifts below 0.113  above the far shifts within 3 s
5:> rec  3: first wheel sample 0.0625 s, steps 0.1250 to 0.1250 s, ends 18.92 s before the last spike; r at 0 -0.027, at +18.9 s -0.023, largest within 30 s -0.041 at -1.00 s; 95% of |r| at far shifts below 0.027  above the far shifts within 3 s
6:> rec  4: first wheel sample 0.0625 s, steps 0.1250 to 0.1250 s, ends 18.92 s before the last spike; r at 0 +0.046, at +18.9 s +0.056, largest within 30 s +0.113 at -1.88 s; 95% of |r| at far shifts below 0.099  above the far shifts within 3 s
7:> rec  5: first wheel sample 0.0625 s, steps 0.1250 to 0.1250 s, ends 18.87 s before the last spike; r at 0 +0.088, at +18.9 s +0.046, largest within 30 s +0.101 at +0.50 s; 95% of |r| at far shifts below 0.031  above the far shifts within 3 s
8:> rec  6: first wheel sample 0.0625 s, steps 0.1250 to 0.1250 s, ends 18.93 s before the last spike; r at 0 +0.187, at +18.9 s +0.021, largest within 30 s +0.197 at +0.25 s; 95% of |r| at far shifts below 0.037  above the far shifts within 3 s
9:> rec  7: first wheel sample 0.0625 s, steps 0.1250 to 0.1250 s, ends 18.85 s before the last spike; r at 0 +0.368, at +18.9 s +0.142, largest within 30 s +0.403 at +1.50 s; 95% of |r| at far shifts below 0.114  above the far shifts within 3 s
10:> rec  8: first wheel sample 0.0625 s, steps 0.1250 to 0.1250 s, ends 18.84 s before the last spike; r at 0 +0.249, at +18.8 s +0.160, largest within 30 s +0.419 at -6.88 s; 95% of |r| at far shifts below 0.157  above the far shifts within 3 s
11:> rec  9: first wheel sample 0.0625 s, steps 0.1250 to 0.1250 s, ends 18.82 s before the last spike; r at 0 +0.309, at +18.8 s +0.001, largest within 30 s +0.332 at -1.25 s; 95% o
[... 141 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit3.py <<'E'
import nbformat
M='entries/fontenele-2024/model_fontenele_2024.ipynb'
nb=nbformat.read(M,4); C=nb.cells
C[28].source+=" With no bounds on the exponent no run on the paper's lattice has a critical dimension, so the claim depends on the bounds."
nbformat.write(nb,M)
p='entries/fontenele-2024/README.md'; s=open(p).read()
a="The notebooks repeat every claim that rests on the bounds, or on the critical dimension at 50 ms that they give, with ref. 38's bounds. For"
assert a in s
s=s.replace(a,"""The notebooks repeat with ref. 38's bounds the claims on the fit (with the critical dimension of the main fit held) and those that take only the critical dimension
at 50 ms. The critical subspace lines of the figs5 claims are not repeated; the full population sum gives those outcomes by itself. For""")
s=s.replace("on the paper's own lattice only for figs7.","on the paper's own lattice only for figs7. A few ranges in the variant fits move with the\nrounding of the computer that runs them, where a fit lies at the edge of the goodness-of-fit rule.")
open(p,'w').write(s)
E
python $TMPDIR/edit3.py; date -u; python tools/entry.py all entries/fontenele-2024 2>&1 | tail -4; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/rt.py <<'E'
import yaml
p='attempts/fontenele-2024-01.yaml'; s=open(p).read(); d=yaml.safe_load(s)
for w in (96,98,100,102,104,105,110):
    o=yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=w)
    print(w,o==s,sum(a!=b for a,b in zip(o.split('\n'),s.split('\n'))))
E
python $TMPDIR/rt.py
cat > $TMPDIR/rec.py <<'E'
import yaml
p='attempts/fontenele-2024-01.yaml'; d=yaml.safe_load(open(p).read())
O={o['claim']:o for o in d['outcomes']}
def n(c,a,b):
    assert O[c]['notes'].count(a)==1,(c,a); O[c]['notes']=O[c]['notes'].replace(a,b)
def dev(c,start,new):
    k=[i for i,x in enumerate(O[c]['deviations']) if x.startswith(start)]; assert len(k)==1,(c,start,k); O[c]['deviations'][k[0]]=new
# fits: which variants are shown
old="Variants use those bounds, none, and, for the recordings, a port of plfit2023.m with all its choices."
for c,o in O.items():
    for i,x in enumerate(o['deviations']):
        if old in x and o['notebook'].startswith('model'):
            o['deviations'][i]=x.replace(old,"Variants use those bounds and none"+(", the latter on the paper's own lattice only." if c.startswith('figs7') else "."))
        elif old in x:
            o['deviations'][i]=x.replace(old,"Variants use those bounds, none, and a port of plfit2023.m with all its choices.")
n('fig1g-crackling-noise',"The sizes of the full sum are whole numbers too. With a discrete likelihood for them, as plfit2023.m has,","The sizes of the full sum are whole numbers. With a discrete likelihood for them and for durations, as plfit2023.m has,")
n('fig1g-crackling-noise',"With ref. 38's bounds they are 2% and 2%. The outcome was not reproduced in round 1 and is changed because the allowed readings split and the paper supports neither better.","With ref. 38's bounds they are 2% and 2%, which would be reproduced. The outcome was not reproduced in round 1 and is changed because the result turns on the likelihood of these whole-number sizes, which the paper leaves open. A discrete likelihood for durations is the better supported choice, here as for fig1ei-five-pcs-keep-criticality, where the rebuilt sizes are not whole numbers and the question does not arise.")
dev('fig1g-crackling-noise','Assumption. The likelihood is open',"Assumption. Durations are whole numbers of bins and get a discrete likelihood, as in plfit2023.m and as for fig1ei-five-pcs-keep-criticality. Whether the sizes of the full sum, whole numbers as well, had a continuous likelihood (reading (a) of [D], the main fit, fixed before the results were seen) or a discrete one (as in plfit2023.m) is open, and the two give different outcomes, so the claim is taken as partially reproduced. Reading (b) of [D], both continuous, is shown as a variant.")
n('fig1ei-five-pcs-keep-criticality',"each of which would be partially reproduced.","each of which would be partially reproduced. With ref. 38's bounds it is 6 of 11.")
n('fig1j-first-pcs-carry-power-law',"The same counts with ref. 38's bounds.","The same counts with ref. 38's bounds and with a port of plfit2023.m.")
n('figs2-unrelated-to-running',"(smallest p 0.143).","(smallest p 0.143), a port of plfit2023.m among them, nor with the dc and the fit of ref. 38's bounds (smallest p 0.129).")
n('figs3-discard-20-percent',"With the dc of ref. 38's bounds it is 9 of 11, below what is needed, so the outcome also rests on the assumed bounds.","With the dc of ref. 38's bounds it is 9 of 11 under the claim's seed (9, 9, 9, 11 and 10 under the five), below what is needed, so the outcome also rests on the assumed bounds.")
n('figs3-discard-half',"With the dc of ref. 38's bounds the mean is 0.807.","With the dc of ref. 38's bounds the mean is 0.8064 under the claim's seed and 0.8140, 0.8123, 0.8081 and 0.8063 under the other four, which would be reproduced, so the outcome also rests on the assumed bounds.")
n('figs3-discard-top-loadings',"0.874 and 0.877.","0.874 and 0.877. With the dc of ref. 38's bounds the split is the same (rounded down 0.848 and 0.842, rounded up 0.779 and 0.762, to the nearest 0.799 and 0.789).")
n('fig2b-engaged-neurons',"over the 8 recordings that have a dc at 3 ms.","over the 8 recordings that have a dc at 3 ms. With the dc of ref. 38's bounds they are 4.7%, 18.4% and 40.2% (dc fixed) and 4.6%, 18.4% and 41.5% (found at each bin, where only 1 recording has a dc at 3 ms), and the criterion is met.")
n('fig2f-threshold-dependence',"both likelihoods and ref. 38's bounds.","both likelihoods, ref. 38's bounds and a port of plfit2023.m.")
n('figs4-zero-threshold-misses-power-law',"as does every variant of the fit.","as do the five fits run for this claim (the main one, both likelihoods continuous, a port of plfit2023.m, ref. 38's bounds and none).")
n('fig2gj-scaling-law-above-10-ms',"Agreement above 10 ms holds in every bounded variant of this signal.","Agreement above 10 ms holds in every bounded variant of this signal but one, both likelihoods continuous with the slope from mean sizes, where the gap in tau is 15.3%.")
n('fig2gj-scaling-law-above-10-ms',"with ref. 38's bounds 41% and 41%,","with ref. 38's bounds (dc of the main fit) 41% and 41%,")
n('figs5-lognormal',"here most recordings favour the log-normal for durations too.","here the discrete likelihood favours the log-normal for durations too in most recordings, while the continuous one does in 5 to 8 of 11, by signal and number of parameters counted.")
n('fig3f-model-exponents-match',"but the ratio is 14% off under the claim's seed.","but the ratio is 14% off under the claim's seed (7 to 28% under the five), over the 10% limit, which would be partially reproduced. Ref. 38's bounds and none give the same as the main fit for the full sum.")
n('figs6-model-subsampling',"It is smallest at 0.99 under two of the five seeds, which would be reproduced.","It is smallest at 0.99 under two of the five seeds, which would be reproduced. With ref. 38's bounds it is 0.73, 1.08 and 0.75, smallest at 0.99 under the claim's seed and in four of the five, which would be reproduced, so the outcome also rests on the assumed bounds. With no bounds it is 0.76, 0.71 and 0.53.")
n('figs7-local-connectivity-higher-dimension',"With mu of 6 per unit the range","With no bounds no run on the paper's lattice has a dc, so the claim depends on the bounds. With mu of 6 per unit the range")
n('fig4g-wheel-speed',"The outcome's support is therefore (c); the paper's filter removes the effect.","The outcome's support is therefore (c); the paper's filter removes the effect. With the dc of ref. 38's bounds (c) gives +0.096 and +0.010, higher in 10 of 11, (b) +0.001 and -0.001, and (a) +0.001 for both, where the criterion is not met.")
F=d['findings']
assert '47 pairs' in F[3]['statement'] and 'ref. 38 (0.7' in F[5]['statement']
F[3]['statement']="47 pairs of units within a recording share more than half of the smaller unit's spikes within 0.5 ms, where chance is below 1%. In 6 pairs every spike is shared and in 18 at least 95% are, for example 3969 of the 3973 spikes of unit 253 with unit 263 in recording 5. Recording 5 has 17 pairs and recording 3 has 8; only recording 6 has none. The smaller unit appears to hold another unit's spikes. That inflates unit counts (by 16 of 127 in recording 5) and correlates the units of such a pair, with a median of 0.13 to 0.80 per recording in 50 ms bins, where the mean over all pairs of units is at most 0.02. That mean changes by less than 0.001 without the smaller units. Leaving them out changes two critical dimensions, and not the outcomes of fig1k-critical-dimension and fig1c-pcs-for-95-percent (shown with fig1k-critical-dimension); the other outcomes were not checked."
i=F[5]['statement'].index("The bounds of ref. 38 (0.7 to 2.0) change")
F[5]['statement']=F[5]['statement'][:i]+"The bounds of ref. 38 (0.7 to 2.0) change the outcome of fig1g-crackling-noise, fig1ef-rest-not-power-law, fig1k-critical-dimension, fig2gj-scaling-law-above-10-ms, figs3-discard-20-percent, figs3-discard-half and figs6-model-subsampling."

# round 2
AG="I agree with all 44 stated outcomes."
bounds38="Section 2, item 4, the list of claims that ref. 38's bounds change is incomplete."
port="Section 2, item 2, the deviations say that variants use a port of plfit2023.m with all its choices, and the port is not shown for this claim"
dc="Section 2, item 1, the deviations say that the result was repeated with the dc that ref. 38's bounds give, which is false for this claim."
aligned="The fig1g notes say the paper supports neither likelihood better, while the fig1ei response calls discrete durations the better supported reading."
sample="Point 5 of round 1, not the paper's sample, is resolved in the conclusions, README and Summary."
X={
'recordings-and-units':(f"{AG} {sample} Point 13, the false premise in the claims file, is resolved.",None),
'mean-firing-rate':(f"{AG} {sample}",None),'fig1c-pcs-for-95-percent':(f"{AG} {sample}",None),'cv-spike-count-range':(f"{AG} {sample}",None),
'fig1g-crackling-noise':(f"Agree (R29). It fails with continuous sizes and discrete durations. It passes with discrete sizes under slope (a), and with both likelihoods continuous. {aligned} Both outcomes can stand if fig1g rests on the open choice for whole-number sizes, and its wording should say that. {bounds38}","The conclusion, the notes and the assumption now rest the outcome on the open likelihood of the whole-number sizes, with discrete durations as for fig1ei. The effect of ref. 38's bounds is listed in the README, the header, the summary and finding 6."),
'fig1ei-five-pcs-keep-criticality':(f"I now agree. The Methods do describe the slope as a fit to the log(S) versus log(T) plots of Figure 1G and 1I, which supports slope (a). A discrete likelihood for durations follows the routine the bounds come from. The support is thin, 6 of 11, the sixth at 9.94% against a 10% limit, and only 2 of 11 with continuous durations (R32). {aligned}","The conclusion now says that durations are discrete here as for fig1g, and that the rebuilt sizes are not whole numbers, so the choice left open there does not arise."),
'fig1ef-rest-not-power-law':(f"{AG} Point 1, the exponent bounds, is partly resolved; the choice is now explained and its effect stated, but the list of affected claims is incomplete. Point 2, the authors' full routine, is resolved.","No change for this claim. The list of affected claims is completed."),
'fig1j-first-pcs-carry-power-law':(f"{AG} {port} (R38).","The port was added. It gives the same counts as the main fit (11 of 11 kept, 10 of 11 removed)."),
'fig1k-critical-dimension':(f"{AG} The critical dimension as the first drop below 1.5 decades is reasonable, since reading (b) is undefined in every recording (R41).",None),
'figs2-unrelated-to-running':(f"{AG} {port} (R56).","The port was added, and the test with the dc and the fit of ref. 38's bounds. No correlation is significant in either."),
'figs3-discard-20-percent':(f"{AG} It is in the record's list of claims that ref. 38's bounds change.","The repeat with ref. 38's dc now uses the claim's own five seeds (9, 9, 9, 11 and 10 of 11)."),
'figs3-discard-half':("I agree, given the quoted rule that the claim's own seed decides (0.7980, R62). I could not check that rule. The five-seed mean is 0.802, so this is not evidence against the paper, and R63 and the notes say so. Section 2, item 4, with ref. 38's bounds the mean becomes 0.807, above 0.8 (R132, a different random draw). The notes give the number but not the consequence.","The rule is in docs/protocol.md (Author, step 3). The repeat with ref. 38's dc now uses the claim's own five seeds (0.8063 to 0.8140, 0.8064 under the claim's seed). The conclusion and the notes say that it would be reproduced."),
'figs3-discard-top-loadings':(f"Agree (R65). Point 11, the sign of loadings, is resolved; the rule is declared and the opposite sign shown. {dc}","The claim was run with ref. 38's dc. The two roundings fall on both sides of 0.8 there too (0.848 and 0.842 rounded down, 0.779 and 0.762 rounded up)."),
'fig2b-engaged-neurons':(f"{AG} {dc} R71 uses only the main dc or the dc found at each bin.","The claim was run with ref. 38's dc, held and found again at each bin. The criterion is met in both (4.7%, 18.4% and 40.2% with dc held)."),
'fig2f-threshold-dependence':(f"{AG} {port} (R83).","The port was added. Both parts of the criterion hold with it."),
'figs4-zero-threshold-misses-power-law':(f"{AG} Section 2, item 6, the notes say \"as does every variant of the fit\", and R86 shows four of the seven fits, main, cont, ref38 and literal. Item 3, figs4 has no port.","The port was added, and the notes now name the five fits run. All give the same."),
'fig2g-size-exponent':(f"{AG} Point 3, exponents at the bounds, is resolved. Counts and means without them are printed (R89, R92), and neither outcome changes.",None),
'fig2gj-scaling-law-above-10-ms':(f"{AG} Section 2, item 5, \"Agreement above 10 ms holds in every bounded variant of this signal\" is marginally false. For cont, PC1-dca, slope avg, R92 prints 25% below and 15% above for tau and rates it \"partial\", which is only possible if the tau gap above 10 ms is just over 15%. Item 4, the claim becomes reproduced with ref. 38's bounds (R92), and the list of affected claims omits it.","The gaps are now printed to 0.1%. That variant is at 15.3%, and the notes name it as the exception. The claim was added to every list of those that ref. 38's bounds change."),
'figs5-exponential-without-coarse-graining':(f"{AG} Point 9, the continuous likelihood at one interval, is resolved (R95, R98).",None),
'figs5-lognormal':(f"{AG} Section 2, item 7, \"here most recordings favour the log-normal for durations too\" is true for discrete durations (9 to 11 of 11). With continuous durations and two parameters, the full sum gives 5 of 11 (R103).","The notes and the conclusion now give both, 9 to 11 of 11 with a discrete likelihood and 5 to 8 with a continuous one."),
'fig3gh-isi-units-more-consistent':("Agree (R109). Point 10, dropping recording 10, is resolved (R109).",None),
'fig3f-model-exponents-match':(f"{AG} With continuous durations, fig3f is also 14% off under the claim's seed (M15). The notes give the 14% but not that this would make the claim partially reproduced. Section 2, item 2, M15 shows no unbounded fit.","The conclusion and the notes now say that it would be partially reproduced with both likelihoods continuous. The unbounded fit was added, and for the full sum it gives the same as the main fit."),
'figs6-model-subsampling':(f"{AG} Section 2, item 4, with ref. 38's bounds the claim becomes reproduced under the claim's seed and in 4 of 5 seeds, with spreads of 0.73, 1.08 and 0.75 (M24). This is stated nowhere, including M25 and the notes.","The conclusion, the notes, both summaries, the README and finding 6 now say so."),
'fig4d-skewness':(f"{AG} Point 7, skewness, is resolved (R117, R118).",None),
'fig4g-wheel-speed':(f"{AG} Point 8, the wheel-speed criterion, is resolved (R127). Point 6, wheel alignment, is resolved as far as the data allow; an 18.9 s offset is not supported, and recordings 1 and 2 stay not established. R5 labels recording 8 \"aligned within 3 s\" although its peak is at -6.88 s; R6 explains this. {dc}","The claim was run with ref. 38's dc. The unfiltered result holds (+0.096 and +0.010, higher in 10 of 11), and the criterion is not met with the activity alone filtered. The label in R5 now reads \"above the far shifts within 3 s\"."),
'tables1-previous-studies':("Agree (R129). Point 4, Table S1 blocked, is resolved (R129).",None),
}
mu={'fig3dg-model-power-law-near-criticality','fig3gh-experiments-match-near-critical-model','fig3i-model-one-dimensional','figs7-local-connectivity-higher-dimension'}
res=[]
for c in O:
    r,a=X.get(c,(f"{AG} Point 12, mu (b), is resolved." if c in mu else AG,None))
    if c.startswith('figs7'): a="No change of outcome. The fit with no bounds was added for the paper's lattice, as the deviations had said it was shown. No run has a critical dimension there."
    res.append(dict(claim=c,agrees=True,outcome=O[c]['outcome'],reason=r,response=a if a and a.startswith('No change') else ("No change of outcome. "+a if a else "No change.")))
d['verifications']=d['verifications'][:1]+[dict(date='2026-12-26',kind='agent',by=d['verifications'][0]['by'],
 reviewed="The full executed notebooks of the revised entry with their conclusions, the helper modules, the README, the attempt record and the claims file. Report in transcripts/fontenele-2024/verifier-2-report.md. The verifier did not have docs/protocol.md, and did not download the data or re-run anything. R and M in the reasons are cells of the recordings and the model notebook, counted from 0. The verifier found no misreading of the paper in the claims file.",
 results=res,
 findings=[dict(finding=4,agrees=True,
  reason="The cell shows the main facts, 47 pairs in all, 17 in recording 5, 8 in recording 3 and none only in recording 6. Critical is right. A spike train that holds another unit's spikes is named in the definition, and nothing in the README or files flags it (R8). The case is strongest for the pairs near 100% and weaker for those nearer the 50% cut-off. Limits, R10 prints 28 of the 47 pairs; \"All of them are shared\" rests on percentages rounded to whole numbers; \"Inflates unit counts and pairwise correlations\" is an inference, as no correlation without these units is printed; the effect on critical dimensions is shown in R41, not R10, and only the critical dimension, the PC share and the full-sum size range were checked there.",
  response="Rating kept. The cell now prints all 47 pairs with exact counts, and the pairwise correlations with and without the smaller units. The exact counts corrected the statement. Unit 253 of recording 5 shares 3969 of its 3973 spikes, not all, and 6 other pairs share every spike. The mean pairwise correlation of a recording changes by less than 0.001, so the statement no longer says that it is inflated in general, only for the pairs themselves. It also says what was checked without the smaller units and where.")])]
open(p,'w').write(yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=100))
E
echo ok; ls protocol.lock && cat transcripts/fontenele-2024/verifier-2.md | head -40 | cut -c1-600; grep -n "yaml.safe_dump\|yaml.dump" transcripts/fontenele-2024/author-revise-1.md | head
```

```
Sat Dec 26 11:02:11 UTC 2026
Installed kernelspec registry-fontenele-2024 in executed/fontenele-2024/.venv/share/jupyter/kernels/registry-fontenele-2024
0 error(s)
pass  recordings_fontenele_2024.ipynb  (407 s)
pass  model_fontenele_2024.ipynb  (332 s)
Sat Dec 26 11:14:48 UTC 2026
```

````
96 False 1250
98 False 1218
100 True 0
102 False 1304
104 False 1264
105 False 1257
110 False 1220
ok
protocol.lock
# fontenele-2024 · verifier-2 · run 51931906920

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -laR . | grep -v '^total' | head -60; cat round-1-report.md; wc -c *
```

```
[... 32 more lines not kept]
````

**Agent calls Bash**

```bash
cp attempts/fontenele-2024-01.yaml $TMPDIR/old.yaml; python $TMPDIR/rec.py && python tools/entry.py all entries/fontenele-2024 2>&1 | tail -4
python - <<'E'
import yaml,os,re
t=os.environ.get('TMPDIR','/tmp/claude-1001')
a=yaml.safe_load(open(t+'/old.yaml'));b=yaml.safe_load(open('attempts/fontenele-2024-01.yaml'))
assert [(o['claim'],o['outcome'],o.get('assumed'),o.get('seed_sensitive'),o.get('measured')) for o in a['outcomes']]==[(o['claim'],o['outcome'],o.get('assumed'),o.get('seed_sensitive'),o.get('measured')) for o in b['outcomes']]
assert a['verifications'][0]==b['verifications'][0]; print(len(b['verifications'][1]['results']),[f['kind'] for f in a['findings']]==[f['kind'] for f in b['findings']])
raw=open('attempts/fontenele-2024-01.yaml').read()+open('entries/fontenele-2024/README.md').read()
print('emdash',raw.count('—'),'rather',len(re.findall(r'\brather\b',raw)))
E
grep -c "—" entries/fontenele-2024/*.ipynb; grep -cw "rather" entries/fontenele-2024/*.ipynb
for n in recordings model; do python3 $TMPDIR/dump.py executed/fontenele-2024/${n}_fontenele_2024.ipynb o > $TMPDIR/${n}3.txt; diff $TMPDIR/${n}2.txt $TMPDIR/${n}3.txt | grep '^>' | grep -v "OUT\|run time\| s\]" | cut -c1-300 | head -20; done
git status --short | grep -v '^??'; git status --short entries attempts questions; date -u
```

```
0 error(s)
pass  recordings_fontenele_2024.ipynb  (407 s, reused)
pass  model_fontenele_2024.ipynb  (332 s, reused)
reused the executed copies of 2026-12-26 11:14 UTC: nothing the run reads has changed since (hash 5feec27b2768). Nothing was executed and no environment was built; --fresh runs it again.
44 True
emdash 0 rather 0
entries/fontenele-2024/model_fontenele_2024.ipynb:0
entries/fontenele-2024/recordings_fontenele_2024.ipynb:0
entries/fontenele-2024/model_fontenele_2024.ipynb:0
entries/fontenele-2024/recordings_fontenele_2024.ipynb:0
> figshare:25451788/1: 23 files, 11 recordings loaded in 24 s
> 
> 
> 
> critical dimensions in 81 s
> 559 recording and bin pairs in 225 s; 38353 fits of a size and a duration distribution
> 
> 
> 
> 
[... 26 more lines not kept]
```

**Agent**

The round-2 revision is finished: no outcome changed, nothing is proposed for a third round, and nothing is committed. The verifier agreed with all 44 outcomes (29 reproduced, 8 partially reproduced, 7 not reproduced). I re-ran the entry with `tools/entry.py all`: 0 errors, and both notebooks pass (about 7 and 6 minutes).

**Added outputs**
- **Ref. 38's critical dimension:** top-loadings, fig2b, fig4g and figs2 are now repeated with it, and the two random-subset claims use their own five seeds.
    - Top-loadings, fig2b and figs2 come out the same.
    - fig4g holds on unfiltered activity (+0.096 against +0.010). Its criterion is not met when only the activity is filtered.
- **Port of the authors' fitting routine:** added to fig1j, figs2, fig2f and figs4, all with the same result as the main fit.
- **Fit without bounds:** added to fig3f and figs7. For figs7 no run then has a critical dimension, and its conclusion now says so.

**Corrected text**
- **Effect of ref. 38's bounds:** the list of outcomes they would change is now complete, at seven. It adds fig2gj, figs3-discard-half and figs6 to fig1g, fig1ef-rest, fig1k and figs3-discard-20-percent.
- **fig1g and fig1ei:** both now give the same reasoning on the likelihood. fig1g rests on how its whole-number sizes were fitted, which the paper leaves open.
- **Notes and conclusions:** I corrected fig2gj (one variant is at 15.3%), figs4, figs5-lognormal and fig3f, and the README.

**Critical finding (number 4)**
- The verifier agreed with the rating, and I kept it.
- Printing all 47 pairs with exact counts showed two errors in my statement, now fixed:
    - Unit 253 of recording 5 shares 3969 of its 3973 spikes, not all of them. Six other pairs do share every spike.
    - The shared spikes do not raise a recording's average pairwise correlation; it changes by less than 0.001 without the smaller units.

**Not done**
- **Reader questions:** none added, because the verifier found no misreading in the claims file.
- **Main critical dimension kept:** where the fit itself is repeated with ref. 38's bounds (such as fig2f, fig2g and fig2gj), the critical dimension stays that of the main fit. The critical-subspace lines of figs5 are not repeated. The README says both.
- **Finding 4 checks:** without the smaller units of the duplicate pairs, only fig1k and fig1c were compared with their criteria. The finding says so.

A few ranges in the variant fits shifted slightly between computers through rounding. No outcome depends on them, and the README notes it.

## End of run

34 turns, 31 minutes, $3.15 at API prices, result: success.
