# peyrache-2015 · author-revise-1 · run 52420819992

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/peyrache-2015/verifier-1-report.md; ls -la entries/peyrache-2015 transcripts/peyrache-2015 paper questions attempts 2>/dev/null; wc docs/protocol.md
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
<persisted-output>
Output too large (88.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4732b86b-e67a-4a3c-8551-6d9511b92a40/tool-results/b6w9ohp6w.txt

Preview (first 2KB):
Tue Dec 29 01:03:42 UTC 2026
**Verifier report, round 1: doi:10.1038/nn.3968**

I decided outcomes from the printed outputs. "Lab" means the stored `is_hd_cell` flags. hd-a and hd-b are the criterion's two fit readings.

## A. Outcomes

Tally over the 35 claims: 23 reproduced, 7 partially reproduced, 5 not reproduced, 0 blocked.

| Claim | My outcome | Reason |
|---|---|---|
| recording-sample | reproduced | 7 mice, 42 sessions, 21 with both structures, 3 mice with both (cell 24, reading a). |
| supptable1-per-animal | reproduced | hd-b gets 8 of 10 HD counts within 10%, exactly the threshold; hd-a gets 7. The lab flags' 10 of 10 is not independent (B1, B2). |
| hd-cell-fraction | reproduced | hd-b: 256/721, 117/357, session mean 0.439, PoS 0.328, all within tolerance. The session selection is fitted (B2). |
| hd-fraction-hd-shanks | reproduced | 0.687 (lab), 0.676 (hd-a) and 0.738 (hd-b), against 0.71 ± 0.071. |
| ensemble-sizes | reproduced, lab flags only | 8.34 ± 5.07 and 5.29 ± 2.83. Under hd-a the PoS mean is 4.19 and under hd-b 5.57, both outside 4.5–5.5. |
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
wc transcripts/peyrache-2015/*; ls -la entries/peyrache-2015 attempts/peyrache* questions/peyrache* claims/peyrache* papers/*/peyrache* paper executed/peyrache-2015 2>&1; wc entries/peyrache-2015/* attempts/peyrache* claims/peyrache*
```

```
102   1241   7536 transcripts/peyrache-2015/author-report.md
  5102  44213 349544 transcripts/peyrache-2015/author.md
   120   2038  12420 transcripts/peyrache-2015/verifier-1-report.md
   881   6794  49158 transcripts/peyrache-2015/verifier-1.md
  6205  54286 418658 total
ls: cannot access 'questions/peyrache*': No such file or directory
-rw-r--r-- 1 runner runner 42501 Dec 29 00:55 attempts/peyrache-2009-01.yaml
-rw-r--r-- 1 runner runner 54815 Dec 29 00:56 attempts/peyrache-2015-03.yaml
-rw-r--r-- 1 runner runner 48258 Dec 29 00:55 claims/peyrache-2009.yaml
-rw-r--r-- 1 runner runner 69729 Dec 29 00:55 claims/peyrache-2015.yaml
-rw-r--r-- 1 runner runner   166 Dec 29 00:55 papers/datasets/peyrache-2009.yaml
-rw-r--r-- 1 runner runner   217 Dec 29 00:55 papers/datasets/peyrache-2015.yaml

entries/peyrache-2015:
total 468
drwxr-xr-x   2 runner runner   4096 Dec 29 00:56 .
drwxr-xr-x 696 runner runner  24576 Dec 29 00:56 ..
-rw-r--r--   1 runner runner   3448 Dec 29 00:56 README.md
-rw-r--r--   1 runner runner   1025 Dec 29 00:56 entry.yaml
-rw-r--r--   1 runner runner 160318 Dec 29 00:56 reproduce_peyrache_2015.ipynb
[... 33 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "transcripts/peyrache-2015/verifier-1-report.md"
}
```

```
1	**Verifier report, round 1: doi:10.1038/nn.3968**
2	
3	I decided outcomes from the printed outputs. "Lab" means the stored `is_hd_cell` flags. hd-a and hd-b are the criterion's two fit readings.
4	
5	## A. Outcomes
6	
7	Tally over the 35 claims: 23 reproduced, 7 partially reproduced, 5 not reproduced, 0 blocked.
8	
9	| Claim | My outcome | Reason |
10	|---|---|---|
11	| recording-sample | reproduced | 7 mice, 42 sessions, 21 with both structures, 3 mice with both (cell 24, reading a). |
12	| supptable1-per-animal | reproduced | hd-b gets 8 of 10 HD counts within 10%, exactly the threshold; hd-a gets 7. The lab flags' 10 of 10 is not independent (B1, B2). |
13	| hd-cell-fraction | reproduced | hd-b: 256/721, 117/357, session mean 0.439, PoS 0.328, all within tolerance. The session selection is fitted (B2). |
14	| hd-fraction-hd-shanks | reproduced | 0.687 (lab), 0.676 (hd-a) and 0.738 (hd-b), against 0.71 ± 0.071. |
15	| ensemble-sizes | reproduced, lab flags only | 8.34 ± 5.07 and 5.29 ± 2.83. Under hd-a the PoS mean is 4.19 and under hd-b 5.57, both outside 4.5–5.5. |
16	| sleep-duration | reproduced | 5.005 ± 0.943 h under reading (a). |
17	| adn-pos-peak-rate | reproduced | Median ratio 3.02, p = 2.2e-14. |
18	| adn-pos-hd-information | reproduced | Means 1.404 and 1.050 bits/spike, p = 4e-8. |
19	| supfig2a-unimodality | not_reproduced | The closest reading gives 13.6% and 27.0%, against 10.8–13.2% and 28.8–35.2%. No reading puts either fraction in range. |
20	| fig2a-rates-preserved | reproduced | Lab r = 0.79–0.93 throughout. The hd-a and hd-b PoS values (0.61–0.70) pass only the 0.5 threshold. |
[... 101 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/peyrache-2015-03.yaml
```

```
<persisted-output>
Output too large (53.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4732b86b-e67a-4a3c-8551-6d9511b92a40/tool-results/b2xhlgvlg.txt

Preview (first 2KB):
schema_version: 3
id: peyrache-2015-03
datasets:
- archive: dandi
  id: '000056'
  version: 0.261106.1949
  doi: 10.48324/dandi.000056/0.261106.1949
  relation: primary
- archive: crcns
  id: th-1
  version: unversioned
  doi: 10.6080/K0G15XS1
  relation: primary
paper: doi:10.1038/nn.3968
date: 2026-12-28
entry: peyrache-2015
[... 48 more lines not kept]
```

**Agent calls Bash**

```bash
cat executed/peyrache-2015/.clean-run.json executed/peyrache-2015/result.json entries/peyrache-2015/entry.yaml entries/peyrache-2015/README.md; cat transcripts/peyrache-2015/author-report.md
```

**Agent calls Bash**

```bash
sed -n 1,560p entries/peyrache-2015/thhd.py
```

```
{
 "entry": "peyrache-2015",
 "hash": "e21754f4fe30149321c4aac9d31429c72342ac7b65cbf6b6a5518f22ec04658e",
 "finished": 1798504558,
 "results": [
  {
   "notebook": "reproduce_peyrache_2015.ipynb",
   "ok": true,
   "seconds": 3013,
   "sha256": "8b162e85144af3e1823045146646e6dc86c507ceae586c4ee19f8fe30507f856"
  }
 ]
}
{
 "entry": "peyrache-2015",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_peyrache_2015.ipynb",
   "ok": true,
[... 196 more lines not kept]
```

```
"""Loading and measures for the thalamic and post-subicular recordings of Peyrache et al. (2015).

Peyrache, Lacroix, Petersen & Buzsaki (2015), Nature Neuroscience 18, 569-575, doi:10.1038/nn.3968.
Data: DANDI:000056 at version 0.261106.1949 (NWB, streamed) and CRCNS:th-1 (unversioned, streamed from the
public bucket crcnsarchive). Nothing is written to disk.

What comes from where:

- Spikes, unit tables, waveforms, LFP, epochs and brain states: DANDI:000056.
- Head direction: DANDI:000056 (the lab's .ang files) where a file has it. Mouse28-140314 and Mouse32-140822
  have none there, and take it from th-1 (PositionFiles.tar.gz and Mouse32-140822.zip). Mouse32-140820 has it
  in neither dataset: it is computed here from the raw LED positions (assumption, `load_session`).
- Brain states: the paper's scoring (`sleep_states`) where the file has it, th-1's .states files for
  Mouse25-140131, Mouse25-140204 and Mouse32-140822, whose NWB files lack it, and for Mouse28-140314 the lab's later buzcode scoring inside the sleep epochs
  (assumption: no other scoring is public). Mouse32-140820 has no scoring at all.

Where the parameters come from. "Methods" is the paper's Methods, "criterion" the claims file:

- Tuning curves: 1 degree bins, 6 degree s.d. smoothing, times without both LEDs left out (Methods, Head
  direction cells). HD cell: concentration > 1, peak > 1 Hz, Rayleigh p < 0.001 (same). The two readings of the
[... 540 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 560,1149p entries/peyrache-2015/thhd.py
```

```
n[k] = np.bincount(deg_bin(d[np.isfinite(d)]), minlength=360)
        L = 0.0
        for k in range(folds):
            nt, ot = n.sum(0) - n[k], occ.sum(0) - occ[k]
            w = (ot > 0).astype(float)
            r = np.divide(nt, ot, out=np.zeros(360), where=ot > 0)
            num, den = (gaussian_filter1d(v, 6.0, mode="wrap") for v in (r, w))
            f = np.maximum(np.divide(num, den, out=np.zeros(360), where=den > 1e-9), FLOOR_HZ)
            f0 = max(nt.sum() / ot.sum(), FLOOR_HZ)
            L += (n[k] * np.log(f / f0)).sum() - ((f - f0) * occ[k]).sum()
        out.append(L / np.log(2) / n.sum() if n.sum() else np.nan)
    return np.array(out)


def second_peak(tc, trough):
    """Whether the tuning curve has another local maximum of at least half the maximum, (trough) separated from
    the main peak by a point below half the maximum on both sides."""
    m, top = tc.argmax(), tc.max()
    peaks = np.flatnonzero((tc > np.roll(tc, 1)) & (tc >= np.roll(tc, -1)) & (tc >= top / 2))
    for p in peaks:
[... 570 more lines not kept]
```

**Agent**

Now the notebook, with outputs of the executed copy.

**Agent calls Bash**

```bash
cat > $TMPDIR/dump.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]));lo,hi=int(sys.argv[2]),int(sys.argv[3])
for i,c in enumerate(nb['cells']):
    if not lo<=i<hi: continue
    print(f"\n##### {i} {c['cell_type']} {c['metadata'].get('tags','')} id={c.get('id')}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain') or o.get('traceback','')
        print('--> '+''.join(t)[:6000])
E
for r in "0 22" "22 40" "40 60" "60 74" "74 90" "90 120"; do set -- $r; python3 $TMPDIR/dump.py executed/peyrache-2015/reproduce_peyrache_2015.ipynb $1 $2 > $TMPDIR/nb_$1.txt; wc -c $TMPDIR/nb_$1.txt; done; echo $TMPDIR; sed -n 40,891p attempts/peyrache-2015-03.yaml | head -c 24000
```

**Agent calls Bash**

```bash
sed -n 40,891p attempts/peyrache-2015-03.yaml | tail -c +24001 | head -c 29000
```

```
24839 /tmp/claude-1001/nb_0.txt
20758 /tmp/claude-1001/nb_22.txt
28201 /tmp/claude-1001/nb_40.txt
26164 /tmp/claude-1001/nb_60.txt
37606 /tmp/claude-1001/nb_74.txt
46889 /tmp/claude-1001/nb_90.txt
/tmp/claude-1001
    open field, 39 sessions and 20 with both, also within tolerance. The table's 50 counts the 21 sessions
    with both structures under PoS and 8 of them again under ADn; the distinct sessions are 42.
- claim: supptable1-per-animal
  outcome: reproduced
  notebook: reproduce_peyrache_2015.ipynb
  output: claim:supptable1-per-animal
  measured:
  - 65
  - 54
  - 16
  - 17
  - 23
  - 42
[... 364 more lines not kept]
```

```
(p = 7.2e-11) and
    -0.30 (p = 2.0e-21) in ADn and 0.51 and -0.24 pooled. Beyond 90 degrees the mean is -0.036, much smaller.
    PoS pairs alone show no significant excess at 0 degrees in that reading (p = 0.21, 11 pairs).
  deviations:
  - The thalamic sample is the 29 sessions whose counts give Supplementary Table 1 (finding-selection),
    since the files do not say which were kept. The Methods read "we discarded from analysis sessions
    separated by less than three days during which the thalamic probe was not moved" (Methods, Head direction
    cells).
  - HD cells are taken from the flags stored in the DANDI files (`is_hd_cell`), the lab's own classification,
    as the first reading, because they give the paper's 242 and 111 cells exactly. The criterion's readings
    (hd-a) and (hd-b) are shown beside them.
- claim: fig4c-noise-adn-vs-pos
  outcome: reproduced
  notebook: reproduce_peyrache_2015.ipynb
  output: claim:fig4c-noise-adn-vs-pos
  measured:
  - 96
  - 201
  - 79
  - 171
[... 441 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 860,891p attempts/peyrache-2015-03.yaml; head -c 25000 $TMPDIR/nb_0.txt
```

**Agent calls Bash**

```bash
cat $TMPDIR/nb_22.txt
```

```
statement: The rate threshold for cross-correlation analyses ("at least at 0.5 Hz in any of the three
    brain states") can mean each state or at least one. The pair counts of Figures 2b and 3a fit the first
    and those of Figure 4c the second. Question for the authors. Which rule was used in which figure?
    The p < 1e-5 of Figure 3a is reached here only under the second.
  notebook: reproduce_peyrache_2015.ipynb
  output: claim:fig3a-adn-stronger-than-pos
- kind: methods_unavailable
  statement: The Methods do not say which spikes enter the cross-correlograms for monosynaptic connections,
    nor how pairs are counted. Question for the authors. Were spikes of the whole recording used, and
    do the 6960 and 3394 pairs count each pair once per direction? ADn HD by PoS pairs number 3460 and
    ADn HD by pyramidal pairs 1564 here, about half of these.
  notebook: reproduce_peyrache_2015.ipynb
  output: claim:fig7-adn-pos-connections
- kind: methods_unavailable
  statement: The Methods do not say whether the prediction of spike trains from an assembly has a constant
    term, nor whether the readout windows of 123, 133 and 79 ms are standard deviations. Question for
    the authors. With a constant term the ADn to PoS prediction is stronger in all three states; without
    one, not in REM.
  notebook: reproduce_peyrache_2015.ipynb
  output: claim:fig5e-adn-predicts-pos
[... 377 more lines not kept]
```

```
##### 22 code ['finding-selection'] id=c022
# Which thalamic sessions give Supplementary Table 1's counts of recorded cells and of (lab-flagged) HD cells?
PAPER = {"Mouse12": (5, 217, 63), "Mouse17": (9, 245, 52), "Mouse20": (5, 49, 15), "Mouse24": (2, 22, 17),
         "Mouse25": (3, 27, 23), "Mouse28": (3, 55, 37), "Mouse32": (2, 105, 35)}
PAPER_POS = {"Mouse24": (4, 48, 9), "Mouse25": (10, 135, 53), "Mouse28": (7, 174, 49)}
g = CELLS.groupby(["structure", "mouse", "session"]).agg(n=("unit", "size"), hd=("lab_hd", "sum"))
SELECTED = []
for m, (ns, n, h) in PAPER.items():
    q = g.loc["ADn", m]
    if ns == len(q):
        SELECTED += list(q.index)
        print(f"{m} ADn: all {ns} sessions, {q.n.sum()} cells ({n} in the paper), {q.hd.sum()} HD ({h})")
        continue
    sub = list(itertools.combinations(q.index, ns))
    hit = [c for c in sub if q.n[list(c)].sum() == n and q.hd[list(c)].sum() == h]
    print(f"{m} ADn: {ns} of {len(q)} sessions; {sum(q.n[list(c)].sum() == n for c in sub)} of {len(sub)} subsets have {n} cells, and {len(hit)} also {h} HD cells:", [tuple(x[8:] for x in c) for c in hit])
    ok = [c for c in hit if all((pd.to_datetime(b[8:], format="%y%m%d") - pd.to_datetime(a[8:], format="%y%m%d")).days >= 3
                                or TABLE.thal_depth[a] != TABLE.thal_depth[b] for a, b in zip(c, c[1:]))]
    print("   of these, by the Methods' rule (at least 3 days apart, or the thalamic probe moved):", [tuple(x[8:] for x in c) for c in ok])
    SELECTED += list(ok[0])
[... 295 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/nb_40.txt
```

```
##### 40 markdown  id=c040
**Result: Reproduced.** Reading (a), the home-cage epochs, gives 5.005 h (s.d. 0.943) over 41 sessions, within tolerance. Reading (b),
time scored as SWS or REM, gives 3.242 h (s.d. 0.629). Sessions range from 2.574 to 7.915 h under (a).

##### 41 markdown  id=c041
### adn-pos-peak-rate

> ADn HD cells have peak rates almost three times those of PoS HD cells.

Source. Results, paragraph 1; Supplementary Figure 2b.

Quote. "ADn neurons exhibited peak rates almost three times higher than PoS cells ( Supplementary Fig. 2b ; p < 10 –10 , Mann-Whitney U-test, n = 242 ADn and n = 111 PoS HD cells)"

How the test differs from the paper, and what is assumed:

- The thalamic sample is the 29 sessions whose counts give Supplementary Table 1 (finding-selection), since the
  files do not say which were kept. The Methods read "we discarded from analysis sessions separated by less than
  three days during which the thalamic probe was not moved" (Methods, Head direction cells).
- HD cells are taken from the flags stored in the DANDI files (`is_hd_cell`), the lab's own classification, as
  the first reading, because they give the paper's 242 and 111 cells exactly. The criterion's readings (hd-a)
[... 334 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/nb_60.txt
```

**Agent calls Bash**

```bash
head -c 24000 $TMPDIR/nb_74.txt
```

```
##### 60 markdown  id=c060
**Result: Partially reproduced.** SWS is faster than waking in 96% of ADn pairs and 82% of PoS pairs, with median ratios of 12.5 and 5.6 (lab,
rate-a, both turning directions). With turning in both directions averaged, the ADn ratio lies between 12.4
and 13.4 in all readings, above the band of 9 to 11, and the PoS ratio between 4.5 and 7.4, below it. The
ratio is above 5 in both structures with Wilcoxon p < 0.05 in every such reading but one (lab, rate-a,
different shanks, PoS 4.52), which is partial reproduction by the criterion. The signed reading of the model
gives ADn medians of 24 to 33 and upper quartiles that diverge.

##### 61 markdown  id=c061
### fig2f-rem-similar-to-wake

> The angular velocity of the internal HD signal estimated from cross-correlograms is similar during REM sleep
> and waking.

Source. Results, paragraph 3; Figure 2e,f.

Quote. "Angular velocity of the internal HD signal was similar during waking and REM ( Fig. 2e,f )."

How the test differs from the paper, and what is assumed:

[... 282 more lines not kept]
```

```
##### 74 markdown  id=c074
**Result: Partially reproduced.** The estimate from spike train covariances is better than the one from tuning curve covariances in all 20 ADn
(p = 1.9e-06) and all 10 PoS ensembles (p = 2.0e-03). It does not come within 25% of the Bayesian decoder in
both structures. Median errors are 13.2 against 11.1 degrees in ADn (ratio 1.198) and 21.9 against 16.0 in PoS
(1.370), and the median ratio per ensemble is 1.292 and 1.322. When the independent variance of each cell is
added to the signal matrix (signal_d), the advantage of the spike train covariances disappears (better in 11
of 20 and 6 of 10 ensembles, p = 0.43 and 0.11), and the claim would fail.

##### 75 markdown  id=c075
### fig4e-ole-covariance

> In the ADn the covariance-based OLE is about 50% better than the signal-based OLE, and the gain is
> significantly larger than in the PoS.

Source. Results, paragraph 5; Figure 4d,e.

Quote. "In the ADn, where noise correlations were highest for overlapping HD cells, the covariance-based OLE was approximately 50% better than the signal-based OLE ( Fig. 4d,e ), and significantly stronger than in the PoS ( Fig. 4e ; p < 0.05; Mann-Whitney’s U-test; n = 20 ADn and 8 PoS cell ensembles, respectively)"

How the test differs from the paper, and what is assumed:

[... 263 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +24001 $TMPDIR/nb_74.txt
```

```
121/104/15/1      False     True
  hd-a < 60 deg   wake  geo_peak      0.33          0.17                     7/40/1/7      False     True
  hd-a < 60 deg    SWS mean_rate     0.096        0.0011                 121/104/15/1      False    False
  hd-a < 60 deg    SWS  geo_peak      0.28          0.48                     7/40/1/7      False     True
  hd-a < 60 deg    REM mean_rate      0.19         0.008                 121/104/15/1      False    False
  hd-a < 60 deg    REM  geo_peak      0.36          0.65                     7/40/1/7      False     True
  hd-a < 60 deg pooled mean_rate     0.013       2.3e-05                 363/312/45/3      False    False
  hd-a < 60 deg pooled  geo_peak       0.1          0.15                  21/120/3/21      False     True
  hd-b      all   wake mean_rate       0.8          0.76                416/350/104/6      False     True
  hd-b      all   wake  geo_peak      0.66          0.86                 25/123/11/44      False     True
  hd-b      all    SWS mean_rate      0.89          0.24                416/350/104/6      False     True
  hd-b      all    SWS  geo_peak      0.86          0.92                 25/123/11/44      False     True
  hd-b      all    REM mean_rate      0.96          0.76                416/350/104/6      False     True
  hd-b      all    REM  geo_peak      0.91          0.81                 25/123/11/44      False     True
  hd-b      all pooled mean_rate      0.88          0.68             1248/1050/312/18      False     True
  hd-b      all pooled  geo_peak      0.76          0.99                75/369/33/132      False     True
  hd-b < 60 deg   wake mean_rate     0.001         0.038                 134/116/44/3      False    False
  hd-b < 60 deg   wake  geo_peak     0.017         0.071                    9/41/4/21      False     True
  hd-b < 60 deg    SWS mean_rate    0.0012        0.0021                 134/116/44/3      False    False
  hd-b < 60 deg    SWS  geo_peak     0.022          0.28   
[... 93 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 24000 $TMPDIR/nb_90.txt
```

```
##### 90 markdown  id=c090
### fig4c-noise-adn-vs-pos

> The correlation excess at 0 degrees and deficit at 60 degrees are stronger for ADn pairs than for PoS pairs.

Source. Results, paragraph 5; Figure 4c.

Quote. "These signal correlations were stronger for ADn than PoS neurons (p < 10 –9 , Kruskal-Wallis one-way analysis of variance; ADn-ADn pairs"

How the test differs from the paper, and what is assumed:

- The thalamic sample is the 29 sessions whose counts give Supplementary Table 1 (finding-selection), since the
  files do not say which were kept. The Methods read "we discarded from analysis sessions separated by less than
  three days during which the thalamic probe was not moved" (Methods, Head direction cells).
- HD cells are taken from the flags stored in the DANDI files (`is_hd_cell`), the lab's own classification, as
  the first reading, because they give the paper's 242 and 111 cells exactly. The criterion's readings (hd-a)
  and (hd-b) are shown beside them.

##### 91 code ['claim:fig4c-noise-adn-vs-pos'] id=c091
rows = []
[... 297 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +24001 $TMPDIR/nb_90.txt
```

```
== "HD" else COARSE
    v = g[list(w)].values.astype(float)
    GLM[kind] = g.assign(best=np.nanmax(np.where(np.isnan(v), -np.inf, v), 1), window=w[np.nanargmax(np.where(np.isnan(v), -np.inf, v), 1)])
    clock("GLM, " + kind)
--> [GLM, HD: 27.6 min since the start]

--> [GLM, HD+intercept: 29.9 min since the start]

--> [GLM, all cells: 33.5 min since the start]

--> [GLM, HD, all targets: 36.6 min since the start]


##### 106 markdown  id=c106
### fig5d-adn-predicts-pos-reliably

> ADn assemblies predict PoS spike trains reliably in all brain states.

Source. Results, paragraph 6; Figure 5d,e.

[... 272 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py executed/peyrache-2015/reproduce_peyrache_2015.ipynb 120 200 > $TMPDIR/nb_120.txt; wc -c $TMPDIR/nb_120.txt; head -c 28000 $TMPDIR/nb_120.txt
```

```
37072 /tmp/claude-1001/nb_120.txt

##### 120 markdown  id=c120
### fig6b-adn-synchrony

> Fast synchrony between ADn HD cell pairs decreases with the difference of their preferred directions, in all
> brain states.

Source. Results, paragraph 7; Figure 6b,c; Supplementary Figure 7a.

Quote. "The degree of synchrony decreased with the magnitude of difference between the preferred head directions of the neurons ( Fig. 6b ; p < 10 –10 ; Kruskal-Wallis test, n = 970 ADn HD cell pairs) in all brain states"

How the test differs from the paper, and what is assumed:

- The thalamic sample is the 29 sessions whose counts give Supplementary Table 1 (finding-selection), since the
  files do not say which were kept. The Methods read "we discarded from analysis sessions separated by less than
  three days during which the thalamic probe was not moved" (Methods, Head direction cells).
- Run on the lab's stored HD flags only (242 and 111 cells, the paper's numbers), not on (hd-a) and (hd-b), to
  keep the notebook within its time limit.
- Brain states are the paper's scoring from DANDI or, for three sessions, from th-1. For Mouse28-140314 only the
[... 323 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28001 $TMPDIR/nb_120.txt
```

```
d 19 of 20 sessions, Wilcoxon p = 1.1e-17
control random, seed +2000: spike-triggered 80 to 250 Hz power is 5.5 dB above control (median of 161 cells), above it in 127 cells and 18 of 20 sessions, Wilcoxon p = 3.9e-18
control random, seed +3000: spike-triggered 80 to 250 Hz power is 4.8 dB above control (median of 161 cells), above it in 121 cells and 17 of 20 sessions, Wilcoxon p = 4.0e-16
control random, seed +4000: spike-triggered 80 to 250 Hz power is 4.9 dB above control (median of 161 cells), above it in 136 cells and 19 of 20 sessions, Wilcoxon p = 3.6e-18
by animal (dB above jitter): {'Mouse24': 6.0, 'Mouse25': 4.8, 'Mouse28': 5.5}

--> <Figure size 800x300 with 2 Axes>
--> [done: 50.0 min since the start]


##### 139 markdown  id=c139
**Result: Reproduced.** Around ADn HD cell spikes the 80 to 250 Hz power of the averaged PoS LFP exceeds that around jittered spikes
by 5.3 dB (median of 161 cells), in 19 of 20 sessions (Wilcoxon p = 2.4e-17), and exceeds that at random times
by 5.1 dB. Over the five seeds the excess is 4.4 to 5.4 dB over jittered and 4.8 to 5.5 dB over random times,
and the outcome is the same.

##### 140 markdown  id=c140
## Summary

Of 35 claims, 23 are reproduced, 7 partially reproduced and 5 not reproduced.
[... 112 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml
d=yaml.safe_load(open('claims/peyrache-2015.yaml'))
print([k for k in d])
W="hd-cell-fraction supptable1-per-animal ensemble-sizes fig3a-adn-stronger-than-pos fig4c-noise-adn-vs-pos fig6a-fast-oscillation fig6b-adn-synchrony fig7-adn-pos-connections fig7c-adn-triggered-pos-lfp fig7d-same-preferred-direction fig7e-driven-pos-hd-information fig7e-interneurons-no-difference fig5e-adn-predicts-pos fig5d-adn-predicts-pos-reliably fig2f-rem-similar-to-wake fig5b-adn-decoded-tuning fig3b-packet-coherence adn-pos-peak-rate fig4d-ole-near-bayesian fig3a-packet-60-degrees".split()
for c in d['claims']:
    if c['id'] in W: print('\n==',c['id'],'\nEXP',c.get('expected'),'\nCRIT',c.get('criterion'),'\nSTAT',c.get('statistics'))
E
```

```
['schema_version', 'paper', 'claims', 'checks']

== supptable1-per-animal 
EXP [{'quantity': 'ADn HD cells, m12', 'value': 63, 'tolerance': 6.3}, {'quantity': 'ADn HD cells, m17', 'value': 52, 'tolerance': 5.2}, {'quantity': 'ADn HD cells, m20', 'value': 15, 'tolerance': 1.5}, {'quantity': 'ADn HD cells, m24', 'value': 17, 'tolerance': 1.7}, {'quantity': 'ADn HD cells, m25', 'value': 23, 'tolerance': 2.3}, {'quantity': 'ADn HD cells, m28', 'value': 37, 'tolerance': 3.7}, {'quantity': 'ADn HD cells, m32', 'value': 35, 'tolerance': 3.5}, {'quantity': 'PoS HD cells, m24', 'value': 9, 'tolerance': 0.9}, {'quantity': 'PoS HD cells, m25', 'value': 53, 'tolerance': 5.3}, {'quantity': 'PoS HD cells, m28', 'value': 49, 'tolerance': 4.9}] 
CRIT HD cells classified as in the opening comment, under readings (hd-a) and (hd-b), counted per animal and structure; recorded cells per animal are reported beside them. Reproduced when at least 8 of the 10 HD counts are within tolerance under one reading; partially reproduced for 5 to 7. The threshold of 8 of 10 is fixed here, as the paper states no rule for a table. 
STAT None

== hd-cell-fraction 
EXP [{'quantity': 'thalamic HD cells', 'value': 242, 'tolerance': 24.2, 'unit': 'cells'}, {'quantity': 'thalamic recorded cells', 'value': 720, 'tolerance': 72, 'unit': 'cells'}, {'quantity': 'average fraction of thalamic cells classified as HD cells', 'value': 0.41, 'tolerance': 0.041}, {'quantity': 'PoS HD cells', 'value': 111, 'tolerance': 11.1, 'unit': 'cells'}, {'quantity': 'PoS recorded cells', 'value': 357, 'tolerance': 35.7, 'unit': 'cells'}, {'quantity': 'fraction of PoS cells classified as HD cells', 'value': 0.31, 'tolerance': 0.031}] 
CRIT HD cells by the rule of the opening comment, readings (hd-a) and (hd-b), in the waking epoch of each session kept by the Methods. The pooled thalamic fraction is 242/720 = 34%, so "41% on average" is an average over units of the sample; readings (a) the mean over sessions, (b) the mean over anim
[... 91 more lines not kept]
```

**Agent calls Bash**

```bash
head -60 claims/peyrache-2015.yaml; grep -n -i "0.5 Hz\|cross-correlation\|wavelet\|interneuron\|three days\|putative" paper/10.1038-nn.3968.txt | cut -c1-1800
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
date -u; sed -n 60,140p claims/peyrache-2015.yaml; python3 - <<'E'
import re
t=open('paper/10.1038-nn.3968.txt').read()
for p in ["0\.5 ?Hz","moved","trough","wavelet","mono-synaptic connections","at least 0","Bayesian reconstruction","number of putative","read out windows|readout"]:
    print('\n#####',p)
    for m in list(re.finditer(p,t))[:7]:
        print('  ..',t[max(0,m.start()-450):m.end()+450].replace('\n',' '))
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('entries/peyrache-2015/reproduce_peyrache_2015.ipynb')); ex=json.load(open('executed/peyrache-2015/reproduce_peyrache_2015.ipynb'))
print(len(nb['cells']),len(ex['cells']), all(a['source']==b['source'] and a['id']==b['id'] for a,b in zip(nb['cells'],ex['cells'])))
E
ls; ls docs tools questions | head -80; nproc; free -g | head -2; ls executed/peyrache-2015/.venv/*; grep -n "verifications" -r attempts/*.yaml | head -3; cat executed/peyrache-2015/.venv/bin/python3 >/dev/null && executed/peyrache-2015/.venv/bin/python -c "import dandi,numba;print('ok')"
```

```
141 141 True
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
[... 168 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
t=open('paper/10.1038-nn.3968.txt').read()
i=t.find('After 4–7 days of recovery'); print(t[i-2600:i+200].replace('\n',' '))
i=t.find('Detection of mono-synaptic connections The'); print('\n',t[i:i+2600].replace('\n',' '))
i=t.find('is a modified exponential function'); print('\n',t[i-1500:i+100].replace('\n',' '))
E
grep -n -A60 '"verifications"' schemas/attempt*.json | head -120; ls schemas
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '/^verifications/,/^[a-u]/p' attempts/abramson-2023-01.yaml | head -60; cat questions/README.md | head -40; python3 tools/entry.py --help | head -40; cat docs/agents/author-revise* 2>/dev/null | head -60
```

```
verifications:
- date: '2026-12-27'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: 'Round 1: the executed notebook with the conclusion cells and the summary removed, the helper
    module, the claims file and the paper. The verifier ran helper functions on synthetic input, queried
    Dryad''s API and read five of the authors'' scripts at the cited commit. It did not download the dataset
    or re-run the notebook. It agreed with all 16 outcomes and found none blocked. Its points on single
    claims are answered under each. On the others: a table of outcomes under the 12 readings was added,
    with the margin by which acb is chosen (problem 1); the summary lists what the missing sessions do
    and do not decide (problem 2); the finding on silent runs now computes the shares with and without
    the invented onsets for each start of the walk back from the peak, and the fall from 66.7 to 56.2%
    is due to the onsets alone (problem 8); the smoothing calls of the earlier script, commit a70d30f,
    are printed in the notebook. It could not check the published author response and the eLife XML equations,
    which the claims file cites and this attempt does not use, or the look of the figures.
    The cell numbers in the reasons are those of the notebook handed over in this round, which had no conclusion cells, so they do not match the present notebook. The reasons
    for figs2-per-animal-dependence, figs3-max-firing-rate-similar and fig3c-shuffle include shortened
    versions of points from the report''s list of problems.'
  results:
  - claim: fig1bc-session-types
[... 109 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
t=open('paper/10.1038-nn.3968.txt').read()
i=t.find('implanted with recording electrodes'); print(repr(t[i-500:i+40]))
i=t.find('Head direction cells'); print(repr(t[i-600:i+300]))
E
mkdir -p $TMPDIR/dev; cat > $TMPDIR/dev/setup.py <<'E'
import json,sys,os,pickle
sys.path.insert(0,'entries/peyrache-2015')
import matplotlib; matplotlib.use('Agg')
nb=json.load(open('entries/peyrache-2015/reproduce_peyrache_2015.ipynb'))
G=globals()
for i in (2,4,22,54):
    exec(''.join(nb['cells'][i]['source']),G)
both = CELLS.groupby("session").structure.nunique() == 2
pickle.dump(dict(DATA=DATA,U=U,CELLS=CELLS,CURVES=CURVES,PAIRS=PAIRS,SELECTED=SELECTED,URLS=URLS,TABLE=TABLE),open(os.environ['TMPDIR']+'/dev/state.pkl','wb'),protocol=5)
f=H.open_nwb(URLS['Mouse28-140313']); print(list(f['units'])); 
for k in f['units']: 
    d=f['units'][k].attrs.get('description'); print(k,f['units'][k].shape,str(d)[:300])
g=f["processing/ecephys/LFP/lfp"]["data"]; print(g.shape,g.chunks)
E
time executed/peyrache-2015/.venv/bin/python $TMPDIR/dev/setup.py; ls -la $TMPDIR/dev; date -u
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cat > common.py <<'E'
import sys,os,pickle,itertools,time,warnings
os.environ.setdefault("OPENBLAS_NUM_THREADS","1")
warnings.filterwarnings("ignore")
sys.path.insert(0,'entries/peyrache-2015')
import numpy as np,pandas as pd,thhd as H
from scipy.stats import *
pd.set_option("display.width",200,"display.max_columns",40,"display.max_rows",200)
globals().update(pickle.load(open(os.environ['TMPDIR']+'/dev/state.pkl','rb')))
STATES=H.STATES
both = CELLS.groupby("session").structure.nunique() == 2
BOTH=[k for k in DATA if both[k]]
def cells(k, st, hd="lab"):
    q = CELLS[(CELLS.session == k) & (CELLS.structure == st) & CELLS[H.HD_SETS[hd][0]]]
    return q.unit.values
E
cat > wave.py <<'E'
from common import *
from scipy.interpolate import CubicSpline
def feats(w,norm,lo,hi,fs=20000.,up=10):
    if not np.isfinite(w).all() or np.ptp(w)==0: return np.nan,np.nan
    n=len(w); x=CubicSpline(np.arange(n),w)(np.arange(0,n-1+1e-9,1/up)); x=x-np.median(w[:6]); m=x.argmin()
    t2p=x[m:].argmax()/up/fs*1e3
    pad=np.r_[np.full(1000,x[0])*np.linspace(0,1,1000),x,np.full(1000,x[-1])*np.linspace(1,0,1000)]
    f=np.geomspace(lo,hi,200); F=np.fft.fft(pad); om=2*np.pi*np.fft.fftfreq(len(pad),1/fs/up)
    P=[]
    for v in f:
        s=6/(2*np.pi*v); P.append((np.abs(np.fft.ifft(F*(np.sqrt(s) if norm else 1)*np.exp(-.5*(s*om-6)**2)*(om>0)))**2).max())
    return 1e3/f[int(np.argmax(P))],t2p
P=CELLS[CELLS.structure=="PoS"]
print("lab waveform present:",{c:P[c].map(lambda w:isinstance(w,np.ndarray) and np.isfinite(w).all()).sum() for c in P if 'wave' in c})
print({c:P[c].map(lambda w:np.shape(w)).value_counts().to_dict() for c in P if 'wave' in c})
print(P.groupby('session').lab_mean_waveform.apply(lambda v:v.map(lambda w:isinstance(w,np.ndarray)).mean()).to_dict() if 'lab_mean_waveform' in P else '')
out={}
for norm in (1,0):
  for lo,hi in ((400,3000),(200,5000)):
    q=np.array([feats(w,norm,lo,hi) for w in P.buzcode_mean_waveform]); out[norm,lo]=q
    c=pd.Series([H.cell_class(a,b) for a,b in q]); print("buzcode norm",norm,lo,hi,c.value_counts().to_dict(),"dur quantiles",np.nanpercentile(q[:,0],[5,25,50,75,95]).round(2),"t2p",np.nanpercentile(q[:,1],[5,25,50,75,95]).round(2))
t=out[1,400][:,1]; print("t2p hist",np.histogram(t,np.arange(0,1.3,.06)))
print("dur hist",np.histogram(out[1,400][:,0],np.arange(.3,2.6,.1)))
E
cat > glm.py <<'E'
from common import *
k="Mouse28-140313"
for src,tgt in (("ADn","PoS"),):
  for st in ("SWS","wake"):
    A,B=cells(k,src),cells(k,tgt); t=time.time(); r=H.predict_targets(DATA[k],A,B[:1],st,[.05]); 
    t=time.time(); r=H.predict_targets(DATA[k],A,B[:3],st,[.05,.07]); print(st,len(A),"src; per target-window s",(time.time()-t)/6, "bins",sum(np.diff(DATA[k]['states'][st]).ravel())*100)
x,_,edges=H.binned(DATA[k],np.r_[A,B[:1]],DATA[k]['states']['SWS'],.01)
t=time.time(); X=H.gauss_smooth(x[:-1],edges,5)/.01; print("smooth",time.time()-t); X=np.ascontiguousarray(X.T,dtype=np.float32); y=x[-1].astype(float); fold=np.minimum((np.arange(len(y))*10)//len(y),9).astype(np.int64)
n=[0]; o=H._glm_pass
def cnt(*a): n[0]+=1; return o(*a)
H._glm_pass=cnt; t=time.time(); r=H.glm_predict(X,y,fold); dt=time.time()-t; print("passes",n,dt,dt/n[0],r)
print("positive r share",np.mean(X@r[1]>0))
E
cat > jit.py <<'E'
from common import *
S=[k for k in SELECTED]
def n(k,sets): 
    m=np.zeros(1,bool); q=CELLS[(CELLS.session==k)&(CELLS.structure=="ADn")]; m=sum(q[H.HD_SETS[s][0]] for s in sets)>0; return m.sum()
print("pairs lab",sum(n(k,["lab"])*(n(k,["lab"])-1)//2 for k in S),"union",sum(n(k,H.HD_SETS)*(n(k,H.HD_SETS)-1)//2 for k in S))
k="Mouse12-120806"; A=cells(k,"ADn"); s=DATA[k]
tr=[s["spikes"][i][H.in_intervals(s["spikes"][i],s["states"]["REM"])] for i in A]; pr=list(itertools.combinations(range(len(A)),2))
H.jitter_z((tr[:2],pr[:1],0,2)); t=time.time(); H.jitter_z((tr,pr,0,20)); print("REM 20 jitters",len(pr),"pairs",time.time()-t)
P=PAIRS[(PAIRS.type=="ADn-ADn")&PAIRS.paper]
E
PY=executed/peyrache-2015/.venv/bin/python
(timeout 170 $PY wave.py > wave.out 2>&1 & timeout 170 $PY glm.py > glm.out 2>&1 & timeout 170 $PY jit.py > jit.out 2>&1 & wait); tail -n 40 wave.out glm.out jit.out
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; grep -n "def cmd_run\|def check\|max.minutes\|80\|local path\|def cmd_all" tools/entry.py | head -30; grep -n -i "round\|agrees\|verif" tools/*.py | head -50
```

```
==> wave.out <==
lab waveform present: {'buzcode_mean_waveform': np.int64(357), 'lab_mean_waveform': np.int64(0)}
{'buzcode_mean_waveform': {(32,): 357}, 'lab_mean_waveform': {(): 357}}
{'Mouse24-131213': 0.0, 'Mouse24-131216': 0.0, 'Mouse24-131217': 0.0, 'Mouse24-131218': 0.0, 'Mouse25-140123': 0.0, 'Mouse25-140124': 0.0, 'Mouse25-140128': 0.0, 'Mouse25-140129': 0.0, 'Mouse25-140130': 0.0, 'Mouse25-140131': 0.0, 'Mouse25-140203': 0.0, 'Mouse25-140204': 0.0, 'Mouse25-140205': 0.0, 'Mouse25-140206': 0.0, 'Mouse28-140310': 0.0, 'Mouse28-140311': 0.0, 'Mouse28-140312': 0.0, 'Mouse28-140313': 0.0, 'Mouse28-140314': 0.0, 'Mouse28-140317': 0.0, 'Mouse28-140318': 0.0}
buzcode norm 1 400 3000 {'pyramidal': 170, 'interneuron': 158, 'undetermined': 29} dur quantiles [0.48 0.64 0.93 1.26 1.57] t2p [0.19 0.27 0.49 0.6  0.74]
buzcode norm 1 200 5000 {'pyramidal': 170, 'interneuron': 157, 'undetermined': 30} dur quantiles [0.48 0.64 0.93 1.26 1.59] t2p [0.19 0.27 0.49 0.6  0.74]
buzcode norm 0 400 3000 {'undetermined': 165, 'interneuron': 164, 'pyramidal': 28} dur quantiles [0.33 0.48 0.67 0.82 1.05] t2p [0.19 0.27 0.49 0.6  0.74]
buzcode norm 0 200 5000 {'undetermined': 165, 'interneuron': 164, 'pyramidal': 28} dur quantiles [0.33 0.47 0.67 0.82 1.04] t2p [0.19 0.27 0.49 0.6  0.74]
t2p hist (array([ 4,  0,  6, 38, 70, 38,  8, 12, 42, 54, 38, 14, 33,  0,  0,  0,  0,
        0,  0,  0,  0]), array([0.  , 0.06, 0.12, 0.18, 0.24, 0.3 , 0.36, 0.42, 0.48, 0.54, 0.6 ,
       0.66, 0.72, 0.78, 0.84, 0.9 , 0.96, 1.02, 1.08, 1.14, 1.2 , 1.26]))
dur hist (array([ 8, 18, 32, 54, 32, 29, 19, 31, 35, 20, 34, 15, 16,  6,  4,  2,  1,
        0,  0,  0,  0,  1]), array([0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1. , 1.1, 1.2, 1.3, 1.4, 1.5,
       1.6, 1.7, 1.8, 1.9, 2. , 2.1, 2.2, 2.3, 2.4, 2.5]))

==> glm.out <==
SWS 15 src; per target-window s 0.4842037757237752 bins 1121600.0
wake 15 src; per target-window s 0.11233460903167725 bins 228639.99999999997
smooth 0.20879244804382324
passes [8] 0.4820923
[... 8 more lines not kept]
```

```
29:that takes longer than --max-minutes fails, even if it ran without error.
182:def check(entry_dir: Path) -> Report:
476:    """Whether a local path in the code is inside the dataset directory `encore check` gave (ENCORE_LOCAL_DATA):
477:    the one local path an entry on a local dataset may name."""
496:        report.error(where, "names a local path; stream the data from the archive")
562:                   max_minutes: float) -> int:
568:    if lock(entry_dir, version) or run(entry_dir, output_dir, timeout, max_minutes, fresh=True):
615:def reusable(entry_dir: Path, output_dir: Path, max_minutes: float) -> dict | None:
626:            if not r["ok"] or r["seconds"] > max_minutes * 60 or file_hash(output_dir / r["notebook"]) != r["sha256"]:
633:def run(entry_dir: Path, output_dir: Path, timeout: int, max_minutes: float, fresh: bool = False) -> int:
635:    stamp = None if fresh else reusable(entry_dir, output_dir, max_minutes)
671:        if ok and seconds > max_minutes * 60:
673:            error = f"took {seconds / 60:.0f} minutes; the limit is {max_minutes:.0f}"
740:    parser.add_argument("--max-minutes", type=float, default=60,
781:                              args.timeout, args.max_minutes)
791:    return run(entry_dir, output_dir, args.timeout, args.max_minutes, args.fresh)
tools/agent_run.py:1:"""Prepare one agent run on a target: its prompt, and for a verifier its materials.
tools/agent_run.py:15:author, verifier-1, author-revise-1, verifier-2, author-revise-2, the order in which an attempt goes through docs/protocol.md, and verifier-3 and
tools/agent_run.py:16:author-revise-3, the third round that settles changes proposed after the second. A repeat attempt
tools/agent_run.py:23:`package` copies what a verifier is given into DEST: for round 1, the output
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cat > conn.py <<'E'
from common import *
import json
feat=[H.waveform_features(w) if isinstance(w,np.ndarray) and s=="PoS" else (np.nan,np.nan) for w,s in zip(CELLS.buzcode_mean_waveform,CELLS.structure)]
CELLS["cls"]=[H.cell_class(a,b) for a,b in feat]
def f(a):
    k,sc=a; u=CELLS[CELLS.session==k]; iv=None
    if sc:
        iv=np.concatenate([DATA[k]["states"][x] for x in STATES]); iv=iv[np.argsort(iv[:,0])]
    return H.connections((DATA[k],u[u.structure=="ADn"].unit.values,u[u.structure=="PoS"].unit.values,iv,None))
t=time.time()
for sc in (0,1):
    c=pd.concat(H.pmap(f,[(k,sc) for k in BOTH],2),ignore_index=True)
    V=CELLS.set_index(["session","unit"])
    a,b=(V.loc[pd.MultiIndex.from_arrays([c.session,c[x]])].reset_index() for x in("adn","pos"))
    R={e:q[["rate_wake","rate_SWS","rate_REM"]].astype(float).fillna(0).values for e,q in (("a",a),("b",b))}
    c["rate-a"]=(R["a"].min(1)>=.5)&(R["b"].min(1)>=.5); c["rate-b"]=(R["a"].max(1)>=.5)&(R["b"].max(1)>=.5); c["none"]=True
    for h in ("lab_hd","hd_a","hd_b"): c["A"+h]=a[h].values==True; c["B"+h]=b[h].values==True
    c["cls"]=b.cls.values; c["ct"]=b["info"].values
    c.to_pickle(f"conn{sc}.pkl"); print("spikes",sc,time.time()-t)
    for r in ("none","rate-b","rate-a"):
        for nm,m in (("allxall",c.none),("hd-a xall",c.Ahd_a),("hd-b xall",c.Ahd_b),("labxall",c.Alab_hd),("hd-a xpyr",c.Ahd_a&(c.cls=="pyramidal")),("hd-b xpyr",c.Ahd_b&(c.cls=="pyramidal")),("labxpyr",c.Alab_hd&(c.cls=="pyramidal"))):
            q=c[m&c[r]]; print(r,nm,len(q),int(q.up_full.sum()),int(q.down_full.sum()),round(100*q.up_full.mean(),3),round(100*q.down_full.mean(),3), "hollow",round(100*q.up_hollow.mean(),3),round(100*q.down_hollow.mean(),3))
    for h in ("hd_a","hd_b","lab_hd"):
        for r in ("none","rate-b","rate-a"):
            q=c[c[r]&c["A"+h]]; post=set(map(tuple,q[q.up_full][["session","pos"]].values)); tested=set(map(tuple,q[["session","pos"]].values))
            for cl in ("pyramidal","interneuron"):
                P=CELLS[(CELLS.structure=="PoS")&(CELLS.cls==cl)&CELLS["info"].notna()]
                key=list(zip(P.session,P.unit)); m=np.array([x in post for x in key]); tt=np.array([x in tested for x in key])
                A,B,B2=P[m]["info"],P[~m]["info"],P[~m&tt]["info"]
                print(h,r,cl,len(A),len(B),"med",round(A.median(),3),round(B.median(),3),"p %.3g"%mannwhitneyu(A,B).pvalue,"| tested only",len(B2),"p %.3g"%mannwhitneyu(A,B2).pvalue)
E
cat > fig6.py <<'E'
from common import *
S=[k for k in SELECTED if len(cells(k,"ADn"))>1]
JOB=[(k,st) for st in ("SWS","REM","wake") for k in S if len(DATA[k]["states"][st])]
def f(a):
    (k,st),sd=a; A=cells(k,"ADn"); s=DATA[k]
    tr=[s["spikes"][i][H.in_intervals(s["spikes"][i],s["states"][st])] for i in A]
    return H.jitter_z((tr,list(itertools.combinations(range(len(A)),2)),sd,100)).astype(np.float32)
t=time.time(); Z=np.concatenate(H.pmap(f,[(j,H.seed("fig6a-fast-oscillation")+n) for n,j in enumerate(JOB)],2)); print("t",time.time()-t)
V=CELLS.set_index(["session","unit"]); r=V[["rate_wake","rate_SWS","rate_REM"]].astype(float).fillna(0)
M=pd.DataFrame([dict(session=k,state=st,i=i,j=j,same=V.shank[k,i]==V.shank[k,j],offset=H.adiff(float(V.pd_a[k,i]),float(V.pd_a[k,j])),a=min(r.loc[(k,i)].min(),r.loc[(k,j)].min()),b=min(r.loc[(k,i)].max(),r.loc[(k,j)].max())) for k,st in JOB for i,j in itertools.combinations(cells(k,"ADn"),2)])
M["split"]=[k=="Mouse17-130129" and {i,j}=={18,20} for k,i,j in zip(M.session,M.i,M.j)]
np.save("Z6.npy",Z); M.to_pickle("M6.pkl")
P=np.concatenate([H.morlet_power(z).max(2) for z in np.array_split(Z,60)]) # placeholder
B=(H.FREQS>=80)&(H.FREQS<=250)
lag=np.arange(-100,101)*.5
for st in STATES:
  for nm,rr in (("none",M.a>-1),("rate-b",M.b>=.5),("rate-a",M.a>=.5)):
    m=((M.state==st)&~M.same&~M.split&rr).values; W=[H.morlet_power(z) for z in np.array_split(Z[m],8)]; W=np.concatenate(W).astype(np.float32)
    tot=W.sum(0); pk=lambda p: H.FREQS[B][p.max(1)[B].argmax()]
    loo=[pk(tot-w) for w in W]; u,c=np.unique(loo,return_counts=True)
    m2=((M.state==st)&~M.same&rr).values
    print(st,nm,m.sum(),"peak",pk(tot),"LOO",dict(zip(u,c)),"with split",pk(H.morlet_power(Z[m2]).sum(0)), "all shanks n",((M.state==st)&rr).sum())
    z=Z[m].mean(0); z=(z+z[::-1])/2; se=Z[m].std(0)/np.sqrt(m.sum())
    if nm!="none": print("  mean z at lag 0..12ms:",dict(zip(lag[100:125:1],z[100:125].round(2))),"se",se[100].round(2),se[112].round(2))
E
cat > glm2.py <<'E'
from common import *
import numba as nb
@nb.njit(fastmath=True)
def part(r,y,dt,d,h):
    f=0.0
    for t in range(len(r)):
        v=r[t]
        if v<0:
            e=np.exp(v)*dt; f+=e-y[t]*v; d[t]=e-y[t]; h[t]=np.sqrt(e)
        else:
            q=y[t]/(1+v); f+=(1+v)*dt-(y[t]*np.log(1+v) if y[t] else 0.0); d[t]=dt-q; h[t]=np.sqrt(q/(1+v))
    return f
@nb.njit(fastmath=True)
def scale(X,h,out):
    for t in range(X.shape[0]):
        for a in range(X.shape[1]): out[t,a]=X[t,a]*h[t]
def passes(X,y,fold,w,dt,nf,B=8192):
    c=X.shape[1]; f=np.zeros(nf); g=np.zeros((nf,c)); H_=np.zeros((nf,c,c)); lim=np.searchsorted(fold,np.arange(nf+1)); w=w.astype(np.float32)
    d=np.empty(B,np.float32); h=np.empty(B,np.float32); buf=np.empty((B,c),np.float32)
    for k in range(nf):
        for a in range(lim[k],lim[k+1],B):
            b=min(a+B,lim[k+1]); x=X[a:b]; n=b-a
            f[k]+=part(x@w,y[a:b],dt,d[:n],h[:n]); g[k]+=d[:n]@x; scale(x,h[:n],buf[:n]); H_[k]+=buf[:n].T@buf[:n]
    return f,g,H_
k="Mouse28-140313"; A,B=cells(k,"ADn"),cells(k,"PoS")
x,_,edges=H.binned(DATA[k],np.r_[A,B[:6]],DATA[k]['states']['SWS'],.01)
fold=np.minimum((np.arange(x.shape[1])*10)//x.shape[1],9).astype(np.int64)
old=H._glm_pass
for sd in (.03,.2):
    X=np.ascontiguousarray((H.gauss_smooth(x[:len(A)],edges,sd/.01)/.01).T,dtype=np.float32)
    for q in range(3):
        y=x[len(A)+q].astype(float)
        res=[]
        for fn in (old,passes):
            H._glm_pass=fn; H.glm_predict(X[:20000],y[:20000],fold[:20000]*0,nf=1); t=time.time(); r=H.glm_predict(X,y,fold); res.append((round(time.time()-t,3),r[0]))
        print(sd,q,res)
E
(timeout 230 $PY conn.py > conn.out 2>&1 & timeout 230 $PY fig6.py > fig6.out 2>&1 & timeout 170 $PY glm2.py > glm2.out 2>&1 & wait) ; PY=executed/peyrache-2015/.venv/bin/python; ls; echo $PY
```

```
__pycache__
common.py
conn.out
conn.py
fig6.out
fig6.py
glm.out
glm.py
glm2.out
glm2.py
jit.out
jit.py
setup.py
state.pkl
wave.out
wave.py
executed/peyrache-2015/.venv/bin/python
Shell cwd was reset to
```

**Agent**

The shell didn't keep the interpreter path, so nothing ran. I'm rerunning.

**Agent calls Bash**

```bash
cd $TMPDIR/dev; PY=executed/peyrache-2015/.venv/bin/python
(timeout 280 $PY conn.py > conn.out 2>&1 & timeout 280 $PY fig6.py > fig6.out 2>&1 & timeout 170 $PY glm2.py > glm2.out 2>&1 & wait); cat glm2.out fig6.out conn.out; date -u
```

```
0.03 0 [(0.97, np.float64(1.1015721287044236)), (0.508, np.float64(1.1015721200960202))]
0.03 1 [(1.962, np.float64(1.2345980329549384)), (0.928, np.float64(1.23459801398668))]
0.03 2 [(1.086, np.float64(1.4140236953831429)), (0.7, np.float64(1.4140236429053081))]
0.2 0 [(1.0, np.float64(0.8015963575726294)), (0.534, np.float64(0.8015960474129118))]
0.2 1 [(0.846, np.float64(0.8801105248455079)), (0.447, np.float64(0.8801090665785547))]
0.2 2 [(1.151, np.float64(1.2578919538401137)), (0.704, np.float64(1.2578917233483407))]
t 60.66345524787903
wake none 563 peak 154.0 LOO {np.float64(154.0): np.int64(563)} with split 154.0 all shanks n 1249
wake rate-b 537 peak 154.0 LOO {np.float64(154.0): np.int64(537)} with split 154.0 all shanks n 1209
  mean z at lag 0..12ms: {np.float64(0.0): np.float32(1.46), np.float64(0.5): np.float32(1.11), np.float64(1.0): np.float32(0.73), np.float64(1.5): np.float32(0.33), np.float64(2.0): np.float32(-0.12), np.float64(2.5): np.float32(-0.52), np.float64(3.0): np.float32(-0.68), np.float64(3.5): np.float32(-0.64), np.float64(4.0): np.float32(-0.54), np.float64(4.5): np.float32(-0.69), np.float64(5.0): np.float32(-0.24), np.float64(5.5): np.float32(-0.13), np.float64(6.0): np.float32(0.01), np.float64(6.5): np.float32(0.08), np.float64(7.0): np.float32(0.15), np.float64(7.5): np.float32(0.06), np.float64(8.0): np.float32(0.05), np.float64(8.5): np.float32(0.04), np.float64(9.0): np.float32(-0.08), np.float64(9.5): np.float32(0.06), np.float64(10.0): np.float32(0.07), np.float64(10.5): np.float32(0.07), np.float64(11.0): np.float32(0.09), np.float64(11.5): np.float32(0.09), np.float64(12.0): np.float32(0.09)} se 0.19 0.05
wake rate-a 374 peak 154.0 LOO {np.float64(154.0): np.int64(374)} with split 154.0 all shanks n 904
  mean z at lag 0..12ms: {np.float64(0.0): np.float32(1.94), np.float64(0.5): np.float32(1.43), np.float64(1.0): np.float32(0.97), np.float64(1.5): np.float32(0.42), np.float64(2.0): np.float32(-0.17), np.float64(2.5): np.
[... 92 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; PY=executed/peyrache-2015/.venv/bin/python
grep -h "min since" $TMPDIR/nb_*.txt; python3 - <<'E'
import json
ex=json.load(open('executed/peyrache-2015/reproduce_peyrache_2015.ipynb'))
for i,c in enumerate(ex['cells']):
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',''))
        if 'min since' in t: print(i,t.strip()[-70:])
E
cat > lfp.py <<'E'
from common import *
k=sys.argv[1]; s=DATA[k]; f=H.open_nwb(URLS[k]); g=f["processing/ecephys/LFP/lfp"]["data"]; N=g.chunks[0]
print(k,g.shape,g.chunks,"channels",g.shape[1]); 
nch=g.shape[0]//N; w=s["states"]["wake"]; c0=int(np.ceil(w[0,0]*1250/N))
print("nch",nch,"wake",w[:1],"c0",c0)
for q in (0,c0,nch//4,3*nch//4,nch-1):
    a,b=q*N/1250,(q+1)*N/1250
    print(q,{x:round(sum(max(0,min(b,d)-max(a,c)) for c,d in s["states"][x])) for x in STATES})
t=time.time(); x=g[c0*N:(c0+1)*N,3]; print("one chunk",time.time()-t)
E
cat > sect.py <<'E'
from common import *
# Agreement of readings with lab flags on ADn / PoS cells
for st in ("ADn","PoS"):
    q=CELLS[(CELLS.structure==st)]
    for nm,m in (("all",q.unit>=0),("both-structure sessions",q.session.isin(BOTH))):
        print(st,nm,{h:(int((q[m][h]!=q[m].lab_hd).sum()),int(q[m][h].sum())) for h in("hd_a","hd_b","lab_hd")})
print("cell_type present?", 'cell_type' in CELLS)
# Mouse24 alternative
alt=[x if x!="Mouse24-131216" else "Mouse24-131217" for x in SELECTED]
for h in H.HD_SETS:
    for nm,S in (("used",SELECTED),("alt",alt),("all",list(DATA))):
        q=CELLS[(CELLS.structure=="ADn")&CELLS.session.isin(S)]; n=q.groupby("session")[H.HD_SETS[h][0]].agg(["sum","mean"])
        print(h,nm,q[H.HD_SETS[h][0]].sum(),len(q),n["mean"].mean().round(3),n["sum"].mean().round(2),n["sum"].std().round(2))
E
(for k in Mouse25-140130 Mouse28-140312; do timeout 100 $PY lfp.py $k > lfp_$k.out 2>&1 & done; timeout 100 $PY sect.py > sect.out 2>&1 & wait); cat lfp_*.out sect.out
```

```
clock = lambda what: print(f"[{what}: {(time.time() - T0) / 60:.1f} min since the start]")
--> [loaded: 4.0 min since the start]
--> [tuning curves and information: 4.0 min since the start]
--> [jittered correlograms, fig6b: 43.5 min since the start]
--> [connections: 45.1 min since the start]
--> [done: 50.0 min since the start]
[pairs: 6.1 min since the start]
[decoders: 12.1 min since the start]
--> [GLM, HD: 27.6 min since the start]
--> [GLM, HD+intercept: 29.9 min since the start]
--> [GLM, all cells: 33.5 min since the start]
--> [GLM, HD, all targets: 36.6 min since the start]
--> [jittered correlograms, fig6a: 39.8 min since the start]
2 [loaded: 4.0 min since the start]
4 [tuning curves and information: 4.0 min since the start]
54 07 (Fig. 3a), ADn-PoS 512, PoS-PoS 92
[pairs: 6.1 min since the start]
65 ': 10}} (paper: 20 ADn and 8 PoS)
[decoders: 12.1 min since the start]
94 ('PoS', 'Mouse28', 'REM'): 0.32}
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
cp entries/peyrache-2015/thhd.py $TMPDIR/dev/thhd_old.py
cat > $TMPDIR/dev/edit_helper.py <<'E'
p='entries/peyrache-2015/thhd.py'; t=open(p).read()
def sub(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:80]); t=t.replace(a,b)
# --- docstring
i=t.index("- Assumptions, each also stated"); j=t.index("- Standard choices that cannot")
t=t[:i]+'''- HD sets (`HD_SETS`): the criterion's readings (hd-a) and (hd-b) decide the outcomes. The lab's stored flags
  (`is_hd_cell`, "lab") are the lab's own result and not a reading of the criterion. They are shown as a variant,
  and settle only which of (hd-a) and (hd-b) to follow where the two disagree on a claim of absence.
- Rate rule: "In all cross-correlation analyses, only cells firing at least at 0.5 Hz in any of the three brain
  states were included" (Methods, Head direction cells). It is applied to pair correlations, noise correlations,
  the correlograms at 0.5 ms and the connections, as "rate-a" (each state) and "rate-b" (at least one).
- Waveform classes (`waveform_features`). The Methods give the duration as "the inverse of the maximum power
  associated frequency in its power spectrum (obtained from a wavelet transform)" and no wavelet. Assumption: a complex
  Morlet wavelet (w0 = 6) with the usual 1/sqrt(scale) normalisation, which conserves energy across scales. Without that factor
  most broad spikes fall below 0.9 ms and few cells are pyramidal, which the notebook shows. The search range,
  400 to 3000 Hz (0.33 to 2.5 ms), and the tapered padding are standard choices; 200 to 5000 Hz is shown too.
- Assumptions, each also stated with the claims that rest on it: the reading of the rate rule where the outcome
  depends on it; the prediction of spike trains has no constant term (`predict_targets`), as the Methods name
  none; the optimal linear estimator, which the paper does not describe, is the criterion's (`waking_decoders`).
'''+t[j:]
# --- lab's own cell classes
sub('''    for k in ("buzcode_mean_waveform", "lab_mean_waveform"):
        if k in g:
            u[k] = list(g[k][:])''','''    for k in ("buzcode_mean_waveform", "lab_mean_waveform"):
        if k in g:
            u[k] = list(g[k][:])
    u["lab_class"] = _text(g["cell_type"][:]) if "cell_type" in g else "not classified"''')
# --- OLE
i=t.index("def waking_decoders("); j=t.index("def decoded_speeds(")
t=t[:i]+'''def waking_decoders(s, idx, curves):
    """Median absolute error (deg) in waking of the Bayesian decoder and of the optimal linear estimators, by
    window. OLE (criterion, after Salinas & Abbott 1994): weights Q^-1 L, L the product of smoothed counts and
    (cos, sin) of the head direction. `cov` and `signal` take Q as the raw second-moment matrix, sum of x x' over
    time without removing the mean (the correlation matrix of Salinas & Abbott), of the smoothed counts or of the tuning
    curves read at the head direction. `cov_c` and `signal_c` remove the means first, so that Q and L are covariances. `signal_d`
    is `signal` with its diagonal replaced by the actual second moment of each cell's smoothed counts, so that it
    differs from `cov` only off the diagonal, that is by the noise correlations between cells.

    The moments are summed per segment and added up for each training set, the same sums as over the training bins."""
    x, t, edges = binned(s, idx, s["states"]["wake"], BIN_S)
    d = hd_at(s, t)
    ok = np.isfinite(d)
    fc, seg = fold_curves(s, idx)
    nf, c = len(seg), len(idx)
    fold = np.full(len(t), -1)
    for k, iv in enumerate(seg):
        fold[in_intervals(t, iv)] = k
    B = np.c_[np.cos(d), np.sin(d)]
    bins = [np.flatnonzero(ok & (fold == k)) for k in range(nf)]
    n = np.array([len(b) for b in bins])
    sb = np.array([B[b].sum(0) for b in bins])
    occ = np.array([np.bincount(deg_bin(d[b]), minlength=360) for b in bins]).astype(float)        # segments x degrees
    trig = np.array([[np.bincount(deg_bin(d[b]), B[b, j], minlength=360) for j in (0, 1)] for b in bins])
    signal = []                                      # the tuning curves' moments, which no window changes
    for k in range(nf):
        f, o, g = fc[k] * BIN_S, occ.sum(0) - occ[k], trig.sum(0) - trig[k]
        signal.append(((f * o) @ f.T, f @ g.T, f @ o))
    out = {}
    for w in DECODE_WINDOWS_S:
        y = gauss_smooth(x, edges, w / BIN_S)
        out["bayes_full", w] = np.median(adiff(decode(y, curves[idx])[ok], d[ok]))
        Y = [y[:, b].astype(float) for b in bins]
        yy, yb, sy = (np.array(v) for v in ([a @ a.T for a in Y], [a @ B[b] for a, b in zip(Y, bins)], [a.sum(1) for a in Y]))
        err = {k: [] for k in ("bayes", "cov", "signal", "cov_c", "signal_c", "signal_d")}
        for k in range(nf):
            m, te = n.sum() - n[k], d[bins[k]]
            err["bayes"].append(adiff(decode(y[:, bins[k]], fc[k]), te))
            Qy, L, my, mb = (yy.sum(0) - yy[k]) / m, (yb.sum(0) - yb[k]) / m, (sy.sum(0) - sy[k]) / m, (sb.sum(0) - sb[k]) / m
            Qf, mf = signal[k][0] / m, signal[k][2] / m
            Qd = Qf.copy()
            np.fill_diagonal(Qd, np.diag(Qy))
            Lc = L - np.outer(my, mb)
            for name, Q, l, a, b in (("cov", Qy, L, 0, 0), ("signal", Qf, L, 0, 0), ("signal_d", Qd, L, 0, 0),
                                     ("cov_c", Qy - np.outer(my, my), Lc, my, mb), ("signal_c", Qf - np.outer(mf, mf), Lc, my, mb)):
                e = (Y[k].T - a) @ np.linalg.lstsq(Q, l, rcond=None)[0] + b
                err[name].append(adiff(np.arctan2(e[:, 1], e[:, 0]), te))
        for k, v in err.items():
            out[k, w] = np.median(np.concatenate(v))
    return out


'''+t[j:]
sub("        signal.append(((f * o) @ f.T, f @ g.T, f @ o))","        signal.append(((f * o) @ f.T, f @ o))"); sub("signal[k][2] / m","signal[k][1] / m")
sub("        f, o, g = fc[k] * BIN_S, occ.sum(0) - occ[k], trig.sum(0) - trig[k]\n","        f, o = fc[k] * BIN_S, occ.sum(0) - occ[k]\n")
sub("    trig = np.array([[np.bincount(deg_bin(d[b]), B[b, j], minlength=360) for j in (0, 1)] for b in bins])\n","")
sub("    nf, c = len(seg), len(idx)\n    fold = np.full","    nf = len(seg)\n    fold = np.full")
# --- coherence, several seeds at once
sub('def coherence(s, idx, curves, rng, n_ref=5000, stride=10, windows=COHERENCE_WINDOWS_S):','def coherence(s, idx, curves, rngs, n_ref=5000, stride=10, windows=COHERENCE_WINDOWS_S):')
sub('paper gives none). Returns {(state, window, distance, reference): (mean, median)}."""','''paper gives none). `rngs` is {name: (generator, windows)}: each generator draws its own reference vectors, at its
    windows. Returns {name: {(state, window, distance, reference): (mean, median)}}."""''')
i=t.index("            for ref in (\"decoded\", \"actual\", \"random\"):\n                R = np.empty"); j=t.index("    return out\n",i)
block=t[i:j]
block="            for key, (rng, wanted) in rngs.items():\n                if w not in wanted:\n                    continue\n"+"".join("    "+l+"\n" if l else "\n" for l in block.rstrip("\n").split("\n"))
block=block.replace("out[k, w, dist, name] =","out[key][k, w, dist, name] =")
t=t[:i]+block+t[j:]
i=t.index("def coherence("); j=t.index("    for w in windows:",i)
t=t[:i]+t[i:j].replace("    out = {}\n","    out = {key: {} for key in rngs}\n")+t[j:]
# --- GLM kernel
i=t.index("@nb.njit(fastmath=True, cache=False)\ndef _glm_pass"); j=t.index("@nb.njit(fastmath=True, cache=False)\ndef _glm_test")
t=t[:i]+'''@nb.njit(fastmath=True, cache=False)
def _glm_terms(r, y, dt, d, h):
    """Negative log-likelihood of one block with g(r) = exp(r) below 0 and 1 + r above; fills the first derivative
    in r (d) and the square root of the second (h)."""
    f = 0.0
    for t in range(len(r)):
        v = r[t]
        if v < 0:
            e = np.exp(v) * dt
            f += e - y[t] * v
            d[t], h[t] = e - y[t], np.sqrt(e)
        else:
            q = y[t] / (1 + v)
            f += (1 + v) * dt - (y[t] * np.log(1 + v) if y[t] else 0.0)
            d[t], h[t] = dt - q, np.sqrt(q / (1 + v))
    return f


def _glm_pass(X, y, fold, w, dt, nf, block=8192):
    """Per fold (contiguous): negative log-likelihood, gradient and Hessian of the GLM."""
    c = X.shape[1]
    f, g, H = np.zeros(nf), np.zeros((nf, c)), np.zeros((nf, c, c))
    lim, w = np.searchsorted(fold, np.arange(nf + 1)), w.astype(np.float32)
    d, h = np.empty(block, np.float32), np.empty(block, np.float32)
    for k in range(nf):
        for a in range(lim[k], lim[k + 1], block):
            x = X[a:min(a + block, lim[k + 1])]
            n = len(x)
            f[k] += _glm_terms(x @ w, y[a:a + n], dt, d[:n], h[:n])
            g[k] += d[:n] @ x
            z = x * h[:n, None]
            H[k] += z.T @ z
    return f, g, H


'''+t[j:]
# --- waveform
sub('def waveform_features(w, fs=20000.0):','def waveform_features(w, fs=20000.0, normalised=True, band=(400, 3000)):')
sub('''    and trough-to-peak time (ms), from the mean waveform on the largest channel, upsampled ten times (Methods,
    Classification of PoS neurons)."""''','''    and trough-to-peak time (ms), from the mean waveform on the largest channel, upsampled ten times (Methods,
    Classification of PoS neurons). `normalised` gives the wavelets equal energy at every scale (see above)."""''')
sub("f = np.geomspace(400, 3000, 200)","f = np.geomspace(*band, 200)")
sub("F * np.sqrt(s) * np.exp(","F * (np.sqrt(s) if normalised else 1) * np.exp(")
# --- LFP
i=t.index("def triggered_lfp(args):"); j=t.index("# ---------------------------------------------------------------- tables")
t=t[:i]+'''def triggered_lfp(args):
    """The PoS LFP around the spikes of each ADn HD cell of a session (Figure 7c legend).

    Three storage chunks of 14 min are read: the first that begins in waking, and those a quarter and three
    quarters into the recording, before and after it. The channel is the PoS channel with the largest 80 to 250 Hz
    power at the start of the waking chunk (criterion, l-b). Per cell and brain state, the average LFP in +-20 ms
    around its spikes, the same around spikes jittered by +-10 ms, and around as many random times drawn from the
    same chunk and state. `avg` holds {(seed, cell, control, state): (spikes, LFP, band-passed LFP)}."""
    from scipy.signal import butter, sosfiltfilt
    s, url, cells, sd, seeds = args
    f = open_nwb(url)
    if "LFP" not in f["processing/ecephys"]:
        return None
    g = f["processing/ecephys/LFP/lfp"]
    e = f["general/extracellular_ephys/electrodes"]
    loc = _text(e["location"][:])[g["electrodes"][:]]
    bad = e["bad_channel"][:][g["electrodes"][:]] if "bad_channel" in e else np.zeros(len(loc), bool)
    d, N = g["data"], g["data"].chunks[0]
    uv = float(d.attrs["conversion"]) * 1e6
    sos = butter(4, [80, 250], "bandpass", fs=LFP_HZ, output="sos")
    chans = np.flatnonzero((loc == "Postsubiculum") & ~bad)
    nch = d.shape[0] // N
    c0 = min(int(np.ceil(s["states"]["wake"][0, 0] * LFP_HZ / N)), nch - 1)
    first = d[c0 * N:(c0 + 1) * N, chans.min():chans.max() + 1][:, chans - chans.min()]
    ch = int(sosfiltfilt(sos, first[:200000].astype(np.float32), axis=0).var(0).argmax())
    first, ch = first[:, ch].copy(), int(chans[ch])
    H = 25
    win = np.arange(-H, H + 1)
    acc = {}
    use = sorted({nch // 4, c0, 3 * nch // 4})
    for q in use:
        x = (first if q == c0 else d[q * N:(q + 1) * N, ch]).astype(np.float32) * uv
        band = sosfiltfilt(sos, x).astype(np.float32)
        t0 = q * N / LFP_HZ
        ivs = {k: _clip(s["states"][k], [(t0 + .1, t0 + len(x) / LFP_HZ - .1)]) for k in STATES}
        for sdx in seeds:
            rng = np.random.default_rng(sd + sdx + 7 * q)
            for c in cells:
                for k in STATES:
                    t = s["spikes"][c]
                    t = t[in_intervals(t, ivs[k])] - t0
                    if not len(t):
                        continue
                    L = np.cumsum(ivs[k][:, 1] - ivs[k][:, 0])
                    r = rng.uniform(0, L[-1], len(t))
                    i = np.searchsorted(L, r, side="right").clip(max=len(L) - 1)
                    rand = ivs[k][i, 0] + r - np.r_[0, L][i] - t0
                    for key, tt in (("spike", t), ("jitter", t + rng.uniform(-.01, .01, len(t))), ("random", rand)):
                        i = np.rint(tt * LFP_HZ).astype(int)
                        i = i[(i > H) & (i < len(x) - H)]
                        a = acc.setdefault((sdx, c, key, k), [0, np.zeros(len(win)), np.zeros(len(win))])
                        a[0] += len(i)
                        for p in range(0, len(i), 20000):
                            m = i[p:p + 20000, None] + win
                            a[1] += x[m].sum(0)
                            a[2] += band[m].sum(0)
    return {"session": s["name"], "channel": ch, "chunks": use, "waking chunk": c0, "of": nch,
            "avg": {k: (n, a / max(n, 1), b / max(n, 1)) for k, (n, a, b) in acc.items()}}


'''+t[j:]
sub('HD_SETS = {"lab": ("lab_hd", "pd_a", "peak_a"), "hd-a": ("hd_a", "pd_a", "peak_a"), "hd-b": ("hd_b", "pd_b", "peak_b")}',
    'HD_SETS = {"hd-a": ("hd_a", "pd_a", "peak_a"), "hd-b": ("hd_b", "pd_b", "peak_b"), "lab": ("lab_hd", "pd_a", "peak_a")}')
open(p,'w').write(t)
E
python3 $TMPDIR/dev/edit_helper.py && python3 -m py_compile entries/peyrache-2015/thhd.py; rm -rf entries/peyrache-2015/__pycache__
grep -n "lab's stored\|lab_hd\|Assumption" entries/peyrache-2015/thhd.py
cat > $TMPDIR/dev/cmp.py <<'E'
from common import *
import importlib.util
sp=importlib.util.spec_from_file_location("old",os.environ['TMPDIR']+"/dev/thhd_old.py"); O=importlib.util.module_from_spec(sp); sp.loader.exec_module(O)
what=sys.argv[1]
if what=="ole":
    for k,st in (("Mouse12-120806","ADn"),("Mouse28-140313","PoS")):
        t=time.time(); a=O.waking_decoders(DATA[k],cells(k,st),CURVES[k]); t1=time.time(); b=H.waking_decoders(DATA[k],cells(k,st),CURVES[k]); t2=time.time()
        print(k,st,len(cells(k,st)),"old",t1-t,"new",t2-t1,"max diff",max((abs(a[q]-b[q]),q) for q in a)); 
        t=time.time(); H.decoded_speeds(DATA[k],cells(k,st),CURVES[k]); print("speeds",time.time()-t)
if what=="coh":
    k="Mouse28-140313"; I=cells(k,"ADn"); W=H.COHERENCE_WINDOWS_S
    t=time.time(); a=O.coherence(DATA[k],I,CURVES[k],np.random.default_rng(1)); a1=O.coherence(DATA[k],I,CURVES[k],np.random.default_rng(2),windows=(.05,.3)); t1=time.time()
    b=H.coherence(DATA[k],I,CURVES[k],{0:(np.random.default_rng(1),W),1:(np.random.default_rng(2),(.05,.3))}); t2=time.time()
    print("old",t1-t,"new",t2-t1,max(np.abs(np.subtract(a[q],b[0][q])).max() for q in a),max(np.abs(np.subtract(a1[q],b[1][q])).max() for q in a1),len(a)==len(b[0]))
if what=="glm":
    k="Mouse28-140313"; W=[.03,.07,.2]
    for st in ("SWS","REM"):
        A,B=cells(k,"ADn"),cells(k,"PoS")[:4]
        H.predict_targets(DATA[k],A,B[:1],"REM",[.3]); O.predict_targets(DATA[k],A,B[:1],"REM",[.3])
        t=time.time(); a=O.predict_targets(DATA[k],A,B,st,W); t1=time.time(); b=H.predict_targets(DATA[k],A,B,st,W); t2=time.time(); print(st,"old",t1-t,"new",t2-t1,np.abs(a-b).max(), a.round(3).tolist())
E
cd $TMPDIR/dev; PY=executed/peyrache-2015/.venv/bin/python; export PYTHONDONTWRITEBYTECODE=1
(for w in ole coh glm; do timeout 200 $PY cmp.py $w > cmp_$w.out 2>&1 & done; wait); cat cmp_*.out; date -u
```

```
33:- HD sets (`HD_SETS`): the criterion's readings (hd-a) and (hd-b) decide the outcomes. The lab's stored flags
40:  associated frequency in its power spectrum (obtained from a wavelet transform)" and no wavelet. Assumption: a complex
44:- Assumptions, each also stated with the claims that rest on it: the reading of the rate rule where the outcome
223:                      "lab_hd": g["is_hd_cell"][:], "lab_kappa": g["hd_kappa"][:], "lab_peak": g["hd_peak_rate"][:],
1131:HD_SETS = {"hd-a": ("hd_a", "pd_a", "peak_a"), "hd-b": ("hd_b", "pd_b", "peak_b"), "lab": ("lab_hd", "pd_a", "peak_a")}
1139:    cols = ["structure", "shank", "hd_a", "hd_b", "lab_hd", "pd_a", "pd_b", "peak_a", "rate_wake", "rate_SWS", "rate_REM"]
old 27.335222005844116 new 17.81729030609131 0.0 0.0 True
SWS old 9.831629753112793 new 6.519917249679565 3.075779423378222e-07 [[1.102, 1.175, 0.802], [1.235, 1.283, 0.88], [1.414, 1.549, 1.258], [0.448, 0.529, 0.43]]
REM old 0.8789701461791992 new 0.5796775817871094 1.1637579899748118e-07 [[1.048, 1.132, 1.14], [0.96, 1.0, 0.918], [1.641, 1.732, 1.775], [0.607, 0.62, 0.595]]
Traceback (most recent call last):
  File "/tmp/claude-1001/dev/cmp.py", line 8, in <module>
    print(k,st,len(cells(k,st)),"old",t1-t,"new",t2-t1,"max diff",max((abs(a[q]-b[q]),q) for q in a));
                                                                  ~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/dev/cmp.py", line 8, in <genexpr>
    print(k,st,len(cells(k,st)),"old",t1-t,"new",t2-t1,"max diff",max((abs(a[q]-b[q]),q) for q in a));
                                                                       ~~~^^^^^^^^^^^
  File "executed/peyrache-2015/.venv/lib/python3.13/site-packages/scipy/stats/_distribution_infrastructure.py", line 5665, in abs
    return FoldedDistribution(X)
  File "executed/peyrache-2015/.venv/lib/python3.13/site-packages/scipy/stats/_distribution_infrastructure.py", line 5540, in __init__
    super().__init__(X, *args, **kwargs)
[... 6 more lines not kept]
```

**Agent**

Coherence and the GLM match the old versions: coherence exactly, the GLM to 3e-7 bits. The decoder comparison failed only because the test script overrode `abs`, so I'm rerunning that part.

**Agent calls Bash**

```bash
cd $TMPDIR/dev; PY=executed/peyrache-2015/.venv/bin/python; export PYTHONDONTWRITEBYTECODE=1
sed -i 's/max((abs(a\[q\]-b\[q\]),q) for q in a)/max((np.abs(a[q]-b[q]),q) for q in a)/' cmp.py; timeout 100 $PY cmp.py ole; cd - >/dev/null; python3 $TMPDIR/dump.py entries/peyrache-2015/reproduce_peyrache_2015.ipynb 93 95 | tail -30
```

```
Mouse12-120806 ADn 19 old 13.525222301483154 new 5.651629447937012 max diff (np.float64(1.1225222351640696e-07), ('signal_c', 1.0))
speeds 1.184626817703247
Mouse28-140313 PoS 11 old 11.700972318649292 new 5.172392845153809 max diff (np.float64(3.941977411159314e-09), ('signal_c', 0.45))
speeds 1.3513545989990234
  files do not say which were kept. The Methods read "we discarded from analysis sessions separated by less than
  three days during which the thalamic probe was not moved" (Methods, Head direction cells).
- Run on the lab's stored HD flags only (242 and 111 cells, the paper's numbers), not on (hd-a) and (hd-b), to
  keep the notebook within its time limit.
- Brain states are the paper's scoring from DANDI or, for three sessions, from th-1. For Mouse28-140314 only the
  lab's later buzcode scoring is public, and it is used inside the sleep epochs. Mouse32-140820 has no scoring
  and enters waking analyses only.
- Every tenth 10 ms bin is scored.
- The null, packets expected at the decoded angle of a random other bin, is added by this attempt.

##### 94 code ['claim:fig3b-packet-coherence'] id=c094
def _coh(a):
    (k, st, hd), extra, w = a
    return H.coherence(DATA[k], cells(k, st, hd), CURVES[k], np.random.default_rng(H.seed("fig3b-packet-coherence", extra)), windows=w)
E3 = ensembles("lab")
COH = {0: H.pmap(_coh, [(e, 0, H.COHERENCE_WINDOWS_S) for e in E3])}
[... 14 more lines not kept]
```

**Agent**

The decoder rewrite matches to 1e-7 degrees and runs 2.4 times faster. Before rebuilding the notebook cells, I'm reading the criteria I haven't checked in full.

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml
d=yaml.safe_load(open('claims/peyrache-2015.yaml'))
W="supfig5-rate-independent fig2f-sws-tenfold-faster fig4b-noise-correlations fig4e-ole-covariance fig5b-sleep-tuning-similar fig5e-readout-windows fig2a-rates-preserved fig2b-pair-correlations-preserved fig2e-decoded-speed adn-pos-hd-information supfig2a-unimodality decoding-tracks-hd hd-fraction-hd-shanks".split()
for c in d['claims']:
    if c['id'] in W: print('\n==',c['id'],'\nEXP',[(e['quantity'],e['value'],e['tolerance']) for e in ([c['expected']] if isinstance(c.get('expected'),dict) else c.get('expected') or [])],'\nCRIT',c.get('criterion'))
E
```

```
== hd-fraction-hd-shanks 
EXP [('average fraction of HD cells on thalamic shanks with at least one HD cell', 0.71, 0.071)] 
CRIT For each session and thalamic shank with at least one HD cell, the fraction of its cells that are HD cells. The average is open; readings (a) the mean over shank-sessions, (b) the pooled fraction over those shanks. Reproduced when the value is within tolerance under one reading and HD reading.

== adn-pos-hd-information 
EXP [('ADn HD information', 1.44, 0.144), ('PoS HD information', 1.11, 0.111)] 
CRIT Cross-validated HD information of each HD cell (Methods, Information measures; 10 segments of the waking epoch). Whether 1.44 and 1.11 are medians or means is not stated; readings (a) medians, (b) means. Reproduced when both values are within tolerance under one reading and a two-sided Mann-Whitney U-test gives ADn higher with p < 1e-6; partially reproduced when the test holds and a value is outside.

== supfig2a-unimodality 
EXP [('fraction of ADn HD cells not unimodal', 0.12, 0.012), ('fraction of PoS HD cells not unimodal', 0.32, 0.032)] 
CRIT A peak is a local maximum of the smoothed tuning curve. What separates two peaks is not given; readings (a) any other local maximum of 50% or more of the maximum, (b) such a maximum separated from the main peak by a trough below 50% of the maximum. Reproduced when both fractions are within tolerance under one reading; partially reproduced when one is.

== fig2a-rates-preserved 
EXP [('ADn HD cells in the comparison', 215, 21.5), ('PoS HD cells in the comparison', 62, 6.2)] 
CRIT For each HD cell in a session with SWS and REM, the mean rate in waking, SWS and REM; Pearson's r across cells of waking against SWS and of waking against REM, per structure. The figure legend gives the r values only in insets, which could not be read (no article PDF), so "strongly" is open; readings (a) r of at least 0.7, (b) r of at least 0.5. The cells included (215 and 62 of 242 and 111) are open; readings (a) HD cells
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/edit_nb.py <<'E'
import json,copy,sys
P='entries/peyrache-2015/reproduce_peyrache_2015.ipynb'
nb=json.load(open(P)); C=nb['cells']; S={i:''.join(c['source']) for i,c in enumerate(C)}
def sub(i,a,b,n=1):
    assert S[i].count(a)==n,(i,S[i].count(a),a[:90]); S[i]=S[i].replace(a,b)
sub(2,'STATES, SETS = H.STATES, list(H.HD_SETS)','STATES, SETS, MAIN = H.STATES, list(H.HD_SETS), "hd-b"          # hd-b is shown where one set stands for all: it gives the paper\'s cell counts')
sub(22,"    SELECTED += list(ok[0])\n","    SELECTED += list(ok[0])\n    if len(ok) > 1:\n        OTHER = sorted(set(ok[0]) - set(ok[1])), sorted(set(ok[1]) - set(ok[0]))\n")
sub(22,'def cells(k, st, hd="lab"):','''ALT = [k for k in SELECTED if k not in OTHER[0]] + OTHER[1]          # the second subset that fits Mouse24
SAMPLES = {"used": SELECTED, "Mouse24's other pair": ALT, "all sessions": list(DATA)}
print("a second subset fits as well: it has", OTHER[1], "in place of", OTHER[0], "(results with it under `Other samples of thalamic sessions`)")
def cells(k, st, hd=MAIN):''')
S[27]=S[27].replace('''def fractions(hd, paper=True):
    A = CELLS[(CELLS.structure == "ADn") & (CELLS.paper | (not paper))]''','''def fractions(hd, sample):
    A = CELLS[(CELLS.structure == "ADn") & CELLS.session.isin(SAMPLES[sample])]''').replace('"ADn sessions": "paper\'s" if paper else "all"','"ADn sessions": sample').replace("[fractions(h, p) for p in (True, False) for h in SETS]","[fractions(h, p) for p in SAMPLES for h in SETS]")
sub(30,'q = CELLS[CELLS.structure == "ADn"].groupby("mouse")','''q = CELLS[(CELLS.structure == "ADn") & (CELLS.mouse == "Mouse24") & CELLS.session.isin(ALT)]
print("Mouse24 with its other pair of sessions:", {x: int(q[H.HD_SETS[x][0]].sum()) for x in SETS}, "of", len(q), "(paper: 17 of 22)")
q = CELLS[CELLS.structure == "ADn"].groupby("mouse")''')
sub(33,'x == "lab"','x == MAIN')
sub(42,'q = CELLS[CELLS.lab_hd & CELLS.paper]\nprint(q.groupby(["structure", "mouse"]).peak_a','q = CELLS[CELLS[H.HD_SETS[MAIN][0]] & CELLS.paper]\nprint(f"by animal ({MAIN}), median:\\n", q.groupby(["structure", "mouse"]).peak_b')
sub(45,'print(q.assign(','print(f"by animal ({MAIN}), mean:\\n", q.assign(')
sub(48,'print(CELLS[CELLS.lab_hd & CELLS.paper]','print(f"by animal ({MAIN}, a):\\n", CELLS[CELLS[H.HD_SETS[MAIN][0]] & CELLS.paper]')
sub(51,'v = CELLS[CELLS.lab_hd &','v = CELLS[CELLS[H.HD_SETS[MAIN][0]] &'); sub(51,'by animal (lab set)','by animal ({MAIN})'); sub(51,'print("\\nby animal','print(f"\\nby animal'); 
sub(54,'''PAIRS["paper"] = (PAIRS.type != "ADn-ADn") | PAIRS.session.isin(SELECTED)
def pairs(hd="lab", rate="rate-a", kind=None, cross_shank=False, sleep=False, paper=True):
    m = PAIRS[hd] & PAIRS[rate] & (PAIRS.paper | (not paper))''','''def pairs(hd=MAIN, rate="rate-a", kind=None, cross_shank=False, sleep=False, sample="used"):
    m = PAIRS[hd] & PAIRS[rate] & ((PAIRS.type != "ADn-ADn") | PAIRS.session.isin(SAMPLES[sample]))''')
sub(56,'"by animal (lab, rate-a):"','f"by animal ({MAIN}, rate-a):"')
sub(59,'row.update({t: np.exp(k.median()),','''if v == "v":                                # without the fits that end at the limit of the speed grid
                e = q.edge_wake | q[f"edge_{num}"]
                row[t + " no limit"], row[t + " at limit"] = (q[f"v_{num}"] / q.v_wake)[~e].median(), e.mean()
            row.update({t: np.exp(k.median()),''')
sub(59,'"\\nmedian speeds (deg/s), lab, rate-a:"','f"\\nmedian speeds (deg/s), {MAIN}, rate-a:"')
sub(59,'print("fits at the end of the grid (speed not determined):"','print("fits at the end of the grid in any state (speed not determined):"')
sub(62,'"by animal (lab, rate-a):"','f"by animal ({MAIN}, rate-a):"')
S[62]+='''
e = q.edge_wake | q.edge_REM
print("both fits at the same limit, so a ratio near 1 without a determined speed:", ((q.edge_wake & q.edge_REM) & (np.abs(np.log(q.v_REM / q.v_wake)) < .1)).groupby(q.type).sum().to_dict(), "of", q.groupby("type").size().to_dict(), "pairs")
r = np.log(q.v_REM / q.v_wake)[~e]
print("without limit-bound fits: median ratio", np.exp(r.groupby(q.type).median()).round(3).to_dict(), "| quartiles", {t: "%.2f to %.2f" % tuple(np.exp(v.quantile([.25, .75]))) for t, v in r.groupby(q.type)}, "| Wilcoxon p", {t: f"{wilcoxon(v).pvalue:.2g}" for t, v in r.groupby(q.type)})'''
S[65]='''def ensembles(hd, need=6, sample="used"):
    return [(k, st, hd) for k in DATA for st in ("ADn", "PoS") if (st == "PoS" or k in SAMPLES[sample]) and len(cells(k, st, hd)) >= need]
def by_cells(fn, items):
    """fn once for each distinct ensemble: two HD sets often name the same cells."""
    key = lambda e: (e[0], e[1], tuple(cells(*e)))
    first = {key(e): e for e in items}
    done = dict(zip(first, H.pmap(fn, first.values())))
    return {e: done[key(e)] for e in items}
def _speeds(a):
    k, st, hd = a
    return H.decoded_speeds(DATA[k], cells(k, st, hd), CURVES[k]) if len(DATA[k]["states"]["SWS"]) else None
def _wakedec(a):
    k, st, hd = a
    return H.waking_decoders(DATA[k], cells(k, st, hd), CURVES[k])
ENS = [e for h in SETS for e in ensembles(h)]
ENS_ALT = [e for h in SETS for e in ensembles(h, sample="Mouse24's other pair")]
ENS_ANY = list(dict.fromkeys(ENS + ENS_ALT))
SPEEDS, WAKEDEC = by_cells(_speeds, ENS_ANY), by_cells(_wakedec, ENS_ANY)
print({h: {st: sum(e[1] == st and e[2] == h for e in ENS) for st in ("ADn", "PoS")} for h in SETS}, "(paper: 20 ADn and 8 PoS)")
clock("decoders")'''
sub(67,'for e, x in SPEEDS.items() if e[2] == "lab" and x]','for e, x in ((e, SPEEDS[e]) for e in ENS) if e[2] == MAIN and x]')
sub(67,'print("by animal (lab, step b, decoded), median ratio:','print(f"by animal ({MAIN}, step b, decoded), median ratio:'); sub(67,'is zero (lab):"','is zero:"')
sub(70,'"by animal (lab, cross-validated):"','f"by animal ({MAIN}, cross-validated):"'); sub(70,'e[2] == "lab"','e[2] == MAIN',2)
sub(73,'e[2] == "lab"','e[2] == MAIN'); sub(73,'print("\\nADn, lab set, median','print(f"\\nADn, {MAIN}, median')
sub(76,'o = OLE[OLE["HD set"] == "lab"]','o = OLE[OLE["HD set"] == MAIN]'); sub(76,'print("by animal (lab), median','print(f"by animal ({MAIN}), median'); sub(76,'print("ensembles (lab):"','print(f"ensembles ({MAIN}):"')
sub(79,'print(R3A[R3A["HD set"].eq("lab") & R3A.shanks.eq("all")]','print(R3A[R3A["HD set"].isin(["hd-a", "hd-b"]) & R3A.shanks.eq("all")]')
sub(79,'print("by animal (lab, rate-a), Pearson','print(f"by animal ({MAIN}, rate-a), Pearson')
sub(82,'print("by animal (lab, rate-a), median','print(f"by animal ({MAIN}, rate-a), median')
S[82]+='''
# Which rate rule did the paper use? Its pair counts against both readings, with the 10% tolerance.
ref = {"Fig. 3a, all": (907, 92, 512), "Fig. 2b": (970, 92, None), "Fig. 3a, < 60 deg": (345, 55, None), "Fig. 4c, 0 deg": (96, 29, 77), "Fig. 4c, 60 deg": (200, 57, 157)}
sel = {"Fig. 3a, all": lambda o: o >= 0, "Fig. 2b": lambda o: o >= 0, "Fig. 3a, < 60 deg": lambda o: o < 60, "Fig. 4c, 0 deg": lambda o: o <= 15, "Fig. 4c, 60 deg": lambda o: o.between(45, 75)}
rows, fit = [], {}
for f, h, r in itertools.product(ref, SETS, ("rate-a", "rate-b")):
    n = [int(sel[f](pairs(h, r, t).offset).sum()) for t in H.TYPES]
    ok = [within(a, b, .1 * b) for a, b in zip(n, ref[f]) if b]
    fit[h, r] = fit.get((h, r), np.zeros(2, int)) + (sum(ok), len(ok))
    rows.append({"figure": f, "HD set": h, "rate": r, "ADn-ADn / PoS-PoS / ADn-PoS": "/".join(map(str, n)), "paper": "/".join(str(b or "-") for b in ref[f]), "within 10%": f"{sum(ok)} of {len(ok)}"})
print("\\npair counts against the paper's:\\n", pd.DataFrame(rows).to_string(index=False))
print("within 10%, over the five sets of counts:", {k: "%d of %d" % tuple(v) for k, v in fit.items()})'''
sub(85,'for h, near, st, rate in itertools.product(SETS, (False, True), (*STATES, "pooled"), ("mean_rate", "geo_peak")):\n    q = pairs(h, "rate-a")','for h, thr, near, st, rate in itertools.product(SETS, ("rate-a", "rate-b"), (False, True), (*STATES, "pooled"), ("mean_rate", "geo_peak")):\n    q = pairs(h, thr)')
sub(85,'rows.append({"HD set": h, "pairs"','rows.append({"HD set": h, "threshold": thr, "pairs"'); sub(85,'print("by animal (lab, < 60 deg)','print(f"by animal ({MAIN}, rate-a, < 60 deg)')
sub(88,'print("\\nby animal (lab, rate-a, norm','print(f"\\nby animal ({MAIN}, rate-a, norm')
S[94]='''W_ALL, W_DEC = H.COHERENCE_WINDOWS_S, (.05, .3)
def _coh(a):                                      # five seeds for the main set, the claim's seed at the decoder's windows for the others
    k, st, hd = a
    rng = lambda x: np.random.default_rng(H.seed("fig3b-packet-coherence", x))
    return H.coherence(DATA[k], cells(k, st, hd), CURVES[k], {0: (rng(0), W_ALL), **{x: (rng(x), W_DEC) for x in (1000, 2000, 3000, 4000)}} if hd == MAIN else {0: (rng(0), W_DEC)}, windows=W_ALL if hd == MAIN else W_DEC)
COH = by_cells(_coh, ensembles(MAIN) + [e for h in SETS if h != MAIN for e in ensembles(h)])
def coh(h, st, state, dist, ref, seed=0, w=None):
    w = w or H.SMOOTH_S[state]
    return np.array([c[seed][state, w, dist, ref] for e, c in COH.items() if e[2] == h and e[1] == st and (state, w, dist, ref) in c[seed]])
rows = []
for st, state, dist, ref in itertools.product(("ADn", "PoS"), STATES, ("euclid", "corr"), ("decoded", "actual", "random", "null")):
    m, sd = coh(MAIN, st, state, dist, ref), [np.median(coh(MAIN, st, state, dist, ref, x)[:, 1]) for x in (0, 1000, 2000, 3000, 4000)]
    rows.append({"structure": st, "state": state, "distance": dist, "reference": ref, "n": len(m), "mean": np.median(m[:, 0]), "median": np.median(m[:, 1]), "lowest ensemble": m.min(),
                 "five seeds": f"{min(sd):.3f}-{max(sd):.3f}", **{f"{int(1000 * v)} ms": np.median(coh(MAIN, st, state, dist, ref, 0, v)[:, 1]) for v in W_ALL}})
print(f"{MAIN}: coherence, median over ensembles (mean and median over time bins, at the decoder's window; then the median by window):\\n", pd.DataFrame(rows).round(3).to_string(index=False))
rows = [{"HD set": h, "structure": st, "distance": dist, "reference": ref, "n": len(coh(h, st, "wake", dist, ref)), **{f"{state} {s}": np.median(coh(h, st, state, dist, ref)[:, j]) for state in STATES for j, s in enumerate(("mean", "median"))}}
        for h, st, dist, ref in itertools.product(SETS, ("ADn", "PoS"), ("euclid", "corr"), ("decoded", "actual", "random", "null"))]
R3B = pd.DataFrame(rows)
print("\\nevery HD set, median over ensembles:\\n", R3B.round(3).to_string(index=False))
v = R3B[R3B.reference != "null"].set_index(["HD set", "structure", "distance", "reference"]).drop(columns="n")
print("lowest value of any reading against the bound of 0.05:", v.groupby("HD set").min().min(axis=1).round(3).to_dict())
print(f"by animal ({MAIN}, euclid, decoded, median):", {(st, m, state): round(float(np.median(q)), 2) for st in ("ADn", "PoS") for m in sorted({e[0][:7] for e in COH}) for state in STATES
      if len(q := [c[0][state, H.SMOOTH_S[state], "euclid", "decoded"][1] for e, c in COH.items() if e[2] == MAIN and e[1] == st and e[0][:7] == m and (state, .05, "euclid", "decoded") in c[0]])})
clock("coherence")'''
sub(99,'v = CROSS[(CROSS.hd == "lab")','v = CROSS[(CROSS.hd == MAIN)'); sub(99,'print("by animal (lab, a):','print(f"by animal ({MAIN}, a):')
S[105]='''FINE = np.r_[.010, .015, .022, .032, .042, np.geomspace(.05, .2, 13), .26, .35, .5, .7, 1.0]
COARSE = np.array([.03, .05, .08, .126, .2, .35])
of = lambda k, st: CELLS[(CELLS.session == k) & (CELLS.structure == st)].unit.values
KINDS = {"HD": ("HD", "HD", False, FINE), "HD+intercept": ("HD", "HD", True, COARSE), "all cells": ("all", "HD", False, COARSE), "HD, all targets": ("HD", "all", False, COARSE)}
WANT, TODO = [], {}                                   # each distinct assembly is fitted once, for the targets of every HD set that has it
for kind, (a, b, icpt, w) in KINDS.items():
    for h, k, (src, tgt), st in itertools.product(SETS, BOTH, (("ADn", "PoS"), ("PoS", "ADn")), STATES):
        if len(cells(k, src, h)) < 6 or not len(cells(k, tgt, h)) or not len(DATA[k]["states"][st]) or (b == "all" and h != MAIN):
            continue
        A, B = (of(k, s) if x == "all" else cells(k, s, h) for x, s in ((a, src), (b, tgt)))
        key = (k, src, st, tuple(A), icpt, len(w))
        WANT.append((kind, h, key, B))
        TODO.setdefault(key, set()).update(B)
def _glm(key):
    k, src, st, A, icpt, n = key
    B = np.array(sorted(TODO[key]))
    return dict(zip(B, H.predict_targets(DATA[k], np.array(A), B, st, FINE if n == len(FINE) else COARSE, intercept=icpt)))
order = sorted(TODO, key=lambda q: -len(TODO[q]) * q[5] * np.diff(DATA[q[0]]["states"][q[2]]).sum() * len(q[3]))          # the longest first
FIT = dict(zip(order, H.pmap(_glm, order)))
rows = []
for kind, h, key, B in WANT:
    w = KINDS[kind][3]
    for b in B:
        v = FIT[key][b]
        i = int(np.argmax(np.where(np.isnan(v), -np.inf, v)))
        rows.append((kind, h, key[0], b, key[1], key[2], v[i], w[i], v))
GLM = pd.DataFrame(rows, columns=["kind", "hd", "session", "unit", "source", "state", "best", "window", "curve"])
print(len(TODO), "assembly and state combinations fitted,", sum(map(len, TODO.values())), "target fits; targets with 20 spikes or fewer in a state, not fitted:", int(GLM[(GLM.kind == "HD") & (GLM.hd == MAIN)].best.isna().sum()))
clock("spike train prediction")'''
S[107]='''def bits(kind, src, state, hd=MAIN):
    g = GLM[(GLM.kind == kind) & (GLM.hd == hd) & (GLM.source == src) & (GLM.state == state) & np.isfinite(GLM.best)]
    return g, g[g.best > 0]
for kind, h in ((k, h) for k in KINDS for h in SETS if len(GLM[(GLM.kind == k) & (GLM.hd == h)])):
    for st in STATES:
        g, k = bits(kind, "ADn", st, h)
        print(f"{h}, assembly {kind}, {st}: {len(k)} of {len(g)} PoS targets predicted; best-window information median {g.best.median():.3f} bits/spike (all targets), {k.best.median():.3f} (predicted); Wilcoxon p all {wilcoxon(g.best).pvalue:.1e}, predicted {wilcoxon(k.best).pvalue:.1e}")
    p = GLM[(GLM.kind == kind) & (GLM.hd == h) & (GLM.source == "ADn")].groupby(["session", "unit"]).best.max()
    print(f"   predicted in at least one state: {(p > 0).sum()} of {len(p)} (paper: 86)")
for h in SETS:
    v = {st: np.array([c[13] for c in bits("HD", "ADn", st, h)[0].curve]) for st in STATES}
    print(f"{h}, fixed window of {1000 * FINE[13]:.0f} ms, no choice of the best:", {st: f"{(x > 0).mean():.2f} above 0, p = {wilcoxon(x).pvalue:.1e}" for st, x in v.items()})
g = GLM[(GLM.kind == "HD") & (GLM.hd == MAIN) & (GLM.source == "ADn")]
print(f"by animal ({MAIN}), median:", g.groupby([g.session.str[:7], "state"]).best.median().round(2).to_dict())'''
S[110]='''for h, lo in itertools.product(SETS, (0, .05)):
    m = {st: bits("HD", "ADn", st, h)[1].query("best > @lo").window * 1000 for st in STATES}
    print(f"{h}, targets above {lo} bits/spike: (a) s.d.", {k: f"{v.median():.0f} ms ({v.quantile(.25):.0f}-{v.quantile(.75):.0f}, n = {len(v)})" for k, v in m.items()}, "| (b) full width at half maximum", {k: f"{2.3548 * v.median():.0f} ms" for k, v in m.items()},
          "| within tolerance (a)", [bool(within(m[s].median(), p, .1 * p)) for s, p in (("wake", 123), ("REM", 133), ("SWS", 79))], "(b)", [bool(within(2.3548 * m[s].median(), p, .1 * p)) for s, p in (("wake", 123), ("REM", 133), ("SWS", 79))])
for kind, h in itertools.product(("HD+intercept", "all cells"), SETS):
    print(f"{h}, {kind} (coarse grid), s.d.:", {st: f"{1000 * bits(kind, 'ADn', st, h)[1].window.median():.0f} ms" for st in STATES})
for h in SETS:
    j = bits("HD", "ADn", "wake", h)[1].merge(bits("HD", "ADn", "SWS", h)[1], on=["session", "unit"])
    print(f"{h}: SWS window shorter than waking in", (j.window_y < j.window_x).sum(), "of", len(j), "cells, Wilcoxon p = %.1e" % wilcoxon(np.log(j.window_y / j.window_x)).pvalue)
g = g[g.best > 0]
print(f"by animal ({MAIN}), median s.d. (ms):", (1000 * g.window).groupby([g.session.str[:7], g.state]).median().round(0).unstack().to_dict("index"))
fig, ax = plt.subplots(figsize=(5, 3))
for st, col in zip(STATES, (BLUE, ORANGE, AQUA)):
    ax.plot(1000 * FINE, np.median(np.stack(bits("HD", "ADn", st)[1].curve), 0), color=col, label=st)
ax.set(xscale="log", xlabel="readout window s.d. (ms)", ylabel="information, median (bits/spike)"); ax.legend(); plt.show()'''
S[113]='''rows = []
for kind, h in ((k, h) for k in KINDS for h in SETS if len(GLM[(GLM.kind == k) & (GLM.hd == h)])):
    for j, name in ((1, "predicted"), (0, "all")):
        row, gap = {"assembly": kind, "HD set": h, "targets kept": name}, {}
        for st in STATES:
            A, B = bits(kind, "ADn", st, h)[j].best, bits(kind, "PoS", st, h)[j].best
            gap[st] = (A.median() - B.median()) / A.median()
            row.update({st: f"{A.median():.3f} / {B.median():.3f}", "n " + st: f"{len(A)}/{len(B)}", "p " + st: mannwhitneyu(A, B).pvalue, "gap " + st: gap[st]})
            row["holds"] = row.get("holds", 0) + int(row["p " + st] < .05 and gap[st] > 0)
        rows.append({**row, "largest gap": max(gap, key=gap.get)})
print("PoS targets from ADn / ADn targets from PoS, median bits per spike at the best window; in how many states the test holds:\\n", pd.DataFrame(rows).to_string(index=False, float_format=lambda v: f"{v:.2g}"))
p = GLM[GLM.source == "PoS"].groupby(["kind", "hd", "session", "unit"]).best.max().gt(0).groupby(["kind", "hd"]).agg(["sum", "size"])
print("\\nADn cells predicted from PoS assemblies in at least one state (paper: 62):\\n", p.rename(columns={"sum": "predicted", "size": "tested"}).to_string())
q = GLM[(GLM.source == "PoS") & (GLM.kind == "HD") & (GLM.hd == MAIN)]
print("of these, in the thalamic sessions the paper's table keeps:", q[q.session.isin(SELECTED)].groupby(["session", "unit"]).best.max().gt(0).agg(["sum", "size"]).to_dict(), "| predicted in all three states:", int(q.groupby(["session", "unit"]).best.min().gt(0).sum()))
g = GLM[(GLM.kind == "HD") & (GLM.hd == MAIN)]
print(f"by animal ({MAIN}), median:", g.groupby(["source", g.session.str[:7], "state"]).best.median().unstack().round(2).to_dict("index"))'''
S[116]='''ANY = lambda k: CELLS[(CELLS.session == k) & (CELLS.structure == "ADn") & (CELLS.hd_a | CELLS.hd_b | CELLS.lab_hd)].unit.values          # HD cells by any of the sets
JOB = [(k, st) for ks in (SELECTED, OTHER[1]) for st in ("SWS", "REM", "wake") for k in ks if len(DATA[k]["states"][st]) and len(ANY(k)) > 1]
def _fast(a):
    (k, st), sd = a
    A = ANY(k); s = DATA[k]
    tr = [s["spikes"][i][H.in_intervals(s["spikes"][i], s["states"][st])] for i in A]
    return H.jitter_z((tr, list(itertools.combinations(range(len(A)), 2)), sd, 100)).astype(np.float32)
V = CELLS.set_index(["session", "unit"])
META = pd.DataFrame([(k, st, i, j) for k, st in JOB for i, j in itertools.combinations(ANY(k), 2)], columns=["session", "state", "i", "j"])
E1, E2 = (V.loc[pd.MultiIndex.from_arrays([META.session, META[e]])].reset_index() for e in "ij")
META["same"] = (E1.shank == E2.shank).values
RATE = {e: q[["rate_wake", "rate_SWS", "rate_REM"]].astype(float).fillna(0).values for e, q in (("i", E1), ("j", E2))}
META["rate-a"] = np.minimum(RATE["i"].min(1), RATE["j"].min(1)) >= .5          # the Methods' rule for "all cross-correlation analyses"
META["rate-b"] = np.minimum(RATE["i"].max(1), RATE["j"].max(1)) >= .5
META["no rule"] = True
for h, (flag, pdir, _) in H.HD_SETS.items():
    META[h] = (E1[flag] & E2[flag]).values
    META["offset " + h] = H.adiff(E1[pdir].astype(float).values, E2[pdir].astype(float).values)
# Units 18 and 20 of Mouse17-130129 are one cell sorted twice (finding-split-units).
META["split"] = [k == "Mouse17-130129" and {i, j} == {18, 20} for k, i, j in zip(META.session, META.i, META.j)]
def fmask(st, h=MAIN, rate="rate-a", shanks="different", split=False, sample="used"):
    m = META[h] & META[rate] & META.session.isin(SAMPLES[sample])
    if st != "pooled": m &= META.state == st
    if shanks == "different": m &= ~META.same
    if not split: m &= ~META.split
    return m.values
def fast(claim):
    out = {}
    for x in (0, 1000, 2000, 3000, 4000):
        sds = [H.seed(claim, x) + n for n in range(len(JOB))]       # one stream per session and state, from the claim's seed
        out[x] = np.concatenate(H.pmap(_fast, list(zip(JOB, sds))))
    return out
print("rates of units 18 and 20 of Mouse17-130129 (Hz):", {i: V.loc[("Mouse17-130129", i), ["rate_wake", "rate_SWS", "rate_REM"]].astype(float).round(2).to_dict() for i in (18, 20)}, "| the pair passes (rate-a):", bool(META[META.split]["rate-a"].any()), "and (rate-b):", bool(META[META.split]["rate-b"].any()))
print("waking pairs (paper: 970 ADn HD cell pairs, Fig. 6b):\\n", pd.DataFrame([{"HD set": h, "rate": r, "all shanks": fmask("wake", h, r, "all", True).sum(), "different shanks": fmask("wake", h, r).sum(), "all within 970 +- 97": bool(within(fmask("wake", h, r, "all", True).sum(), 970, 97))} for h in SETS for r in ("no rule", "rate-b", "rate-a")]).to_string(index=False))
Z6A = fast("fig6a-fast-oscillation")
clock("jittered correlograms, fig6a")'''
S[118]='''BAND = (H.FREQS >= 80) & (H.FREQS <= 250)
def _power(a):
    z, w = a
    return np.tensordot(w, H.morlet_power(z).astype(np.float32), (0, 0))
def powers(z, masks):
    """Wavelet power (frequencies x lags) summed over the pairs of each mask, and the frequency of its peak in 80 to 250 Hz."""
    w = np.stack(masks, 1).astype(np.float32)
    used = np.flatnonzero(w.any(1))
    return np.sum(H.pmap(_power, [(z[c], w[c]) for c in np.array_split(used, max(1, len(used) // 120))]), 0)
def peak(p):
    v = p.max(1)[BAND]
    return int(H.FREQS[BAND][v.argmax()]), 0 < v.argmax() < BAND.sum() - 1
def _leave(a):
    z, tot = a
    p = H.morlet_power(z, H.FREQS[BAND])
    return [int(H.FREQS[BAND][(tot - q).max(1).argmax()]) for q in p]
READ = [(st, h, r) for h in SETS for r in ("rate-a", "rate-b") for st in STATES]
masks = {(*x, v): fmask(*x, **kw) for x in READ for v, kw in (("main", {}), ("split pair kept", {"split": True}), ("same shank too", {"shanks": "all"}))}
masks.update({(st, h, r, "Mouse24's other pair"): fmask(st, h, r, sample="Mouse24's other pair") for st, h, r in READ})
animals = sorted(set(META.session.str[:7]))
masks.update({(st, MAIN, "rate-a", a): fmask(st) & (META.session.str[:7] == a).values for st in STATES for a in animals})
POW = {x: dict(zip(masks, powers(Z6A[x], list(masks.values())))) for x in Z6A}
rows = []
for st, h, r in READ:
    k, m = (st, h, r, "main"), masks[st, h, r, "main"]
    f, inner = peak(POW[0][k])
    loo = np.concatenate([_leave((z, POW[0][k][BAND])) for z in ()] + H.pmap(_leave, [(z, POW[0][k][BAND]) for z in np.array_split(Z6A[0][m], max(1, m.sum() // 60))])) if h != "lab" else np.array([np.nan])
    rows.append({"HD set": h, "rate": r, "state": st, "pairs": int(m.sum()), "peak Hz": f, "inside 80-250": inner, "in 117-176": 117 <= f <= 176, "five seeds": sorted({peak(POW[x][k])[0] for x in POW}), "leaving one pair out": f"{np.min(loo):.0f} to {np.max(loo):.0f}",
                 "split pair kept": peak(POW[0][st, h, r, "split pair kept"])[0], "its five seeds": [peak(POW[x][st, h, r, "split pair kept"])[0] for x in POW], "same shank too": peak(POW[0][st, h, r, "same shank too"])[0]})
R6A = pd.DataFrame(rows)
print("frequency of the largest average wavelet power in 80 to 250 Hz, pairs on different shanks:\\n", R6A.to_string(index=False))
print(f"by animal ({MAIN}, rate-a; animals with 5 pairs or more):", {st: {a: peak(POW[0][st, MAIN, "rate-a", a])[0] for a in animals if masks[st, MAIN, "rate-a", a].sum() >= 5} for st in STATES})
# Is it an oscillation or one central peak? The mean correlogram, both sides averaged, and the power with parts of it removed.
lag = np.arange(-100, 101) * .5
print("\\nmean z-scored correlogram (z, both sides averaged) by lag in ms:")
fig, axs = plt.subplots(1, 2, figsize=(9, 3))
for st, col in zip(STATES, (BLUE, ORANGE, AQUA)):
    for r in ("rate-a", "rate-b"):
        z = Z6A[0][fmask(st, MAIN, r)].astype(float); z = (z + z[:, ::-1]) / 2
        mean, sem = z.mean(0)[100:], z.std(0, ddof=1)[100:] / np.sqrt(len(z))
        T = 1000 / R6A[(R6A["HD set"] == MAIN) & (R6A.rate == r) & (R6A.state == st)]["peak Hz"].iloc[0]
        at = lambda x: z[:, 100:][:, np.abs(lag[100:] - x) <= .75].mean(1)
        print(f"{MAIN}, {r}, {st}: " + " ".join(f"{l:g}:{v:.2f}" for l, v in zip(lag[100:121], mean)) + f" (s.e.m. {sem[0]:.2f} at 0, {sem[6:21].mean():.2f} beyond 3 ms)")
        for name, x in (("half a period", T / 2), ("one period", T), ("one and a half", 1.5 * T), ("two periods", 2 * T)):
            v = at(x); print(f"      {name} ({x:.1f} ms): {v.mean():+.2f} +- {v.std(ddof=1) / np.sqrt(len(v)):.2f}, Wilcoxon p = {wilcoxon(v).pvalue:.1e}")
        cut = {"central 2 ms only": np.where(np.abs(lag) <= 2, z, 0), "without the central 2 ms": np.where(np.abs(lag) <= 2, 0, z)}
        print("      peak of the power from the", {n: peak(H.morlet_power(q).sum(0))[0] for n, q in cut.items()}, "Hz")
        if r == "rate-a": axs[0].plot(lag[60:141], z.mean(0)[60:141], color=col, label=st)
    v = POW[0][st, MAIN, "rate-a", "main"].max(1)
    axs[1].plot(H.FREQS, v / v[BAND].max(), color=col, label=st)
axs[0].axhline(0, color="0.4", lw=1); axs[0].set(xlabel="lag (ms)", ylabel="mean correlogram (z)"); axs[0].legend()
axs[1].axvspan(130, 160, color="0.9", zorder=0); axs[1].set(xlabel="frequency (Hz); grey: 130 to 160", ylabel="average wavelet power (band peak = 1)", ylim=(0, 1.3)); plt.tight_layout(); plt.show()
print("average power above the plotted range at low frequencies, largest value:", {st: round(float((lambda v: v.max() / v[BAND].max())(POW[0][st, MAIN, "rate-a", "main"].max(1))), 2) for st in STATES})
clock("wavelet power")'''
S[118]=S[118].replace('np.concatenate([_leave((z, POW[0][k][BAND])) for z in ()] + H.pmap(','np.concatenate(H.pmap(')
S[121]='''Z6B = fast("fig6b-adn-synchrony")
def sync(x, amp, st, h, r, **kw):
    z, m = Z6B[x], fmask(st, h, r, **kw)
    a = (z[:, 90:111].max(1) if amp == "peak" else z[:, 100])[m]
    g = (META["offset " + h][m] // 30).clip(upper=5).astype(int).values
    v = [a[g == i] for i in range(6)]
    return kruskal(*v).pvalue, [round(float(q.mean()), 2) for q in v], int(m.sum())
rows = []
V6 = [(h, r, "different", {}) for h in SETS for r in ("rate-a", "rate-b")] + [(MAIN, r, n, kw) for r in ("rate-a", "rate-b") for n, kw in (("different, split pair kept", {"split": True}), ("all", {"shanks": "all"}))]
for (h, r, shank, kw), amp, st in itertools.product(V6, ("peak", "zero"), (*STATES, "pooled")):
    p, m, n = sync(0, amp, st, h, r, **kw)
    rows.append({"HD set": h, "rate": r, "shanks": shank, "amplitude": amp, "state": st, "n": n, "p": p, "mean z by 30 deg group": m, "falls": m[0] > m[-1], "p over five seeds": "%.0e to %.0e" % tuple(np.sort([sync(x, amp, st, h, r, **kw)[0] for x in Z6B])[[0, -1]])})
R6B = pd.DataFrame(rows)
print(R6B.to_string(index=False, float_format=lambda v: f"{v:.1e}"))
ok = R6B.groupby(["HD set", "rate", "shanks", "amplitude"], sort=False).apply(lambda g: pd.Series({"falls with p < 0.05 in each state": bool((g.falls & (g.p < .05))[g.state != "pooled"].all()), "pooled p < 1e-10": bool((g.p < 1e-10)[g.state == "pooled"].all()), "waking p < 1e-10": bool((g.p < 1e-10)[g.state == "wake"].all())}))
print("\\n", ok.to_string())
a = pd.Series(Z6B[0][:, 90:111].max(1)); o = META["offset " + MAIN]; m = fmask("pooled") & ((o < 30) | (o >= 90)).values
print(f"by animal ({MAIN}, rate-a), mean peak z of pairs on different shanks below 30 and above 90 degrees:", a[m].groupby([META.session[m].str[:7], o[m] < 30]).mean().round(1).unstack().rename(columns={True: "< 30", False: "> 90"}).astype(float).round(1).to_dict("index"))
clock("jittered correlograms, fig6b")'''
S[124]='''# PoS cell classes from the waveform, under the choices the Methods leave open, and the lab's later classes in the files.
CLASSES = {"used": {}, "band 200-5000 Hz": {"band": (200, 5000)}, "no 1/sqrt(scale)": {"normalised": False}}
W = CELLS[CELLS.structure == "PoS"].buzcode_mean_waveform
FEAT = {c: pd.DataFrame([H.waveform_features(w, **kw) for w in W], index=W.index, columns=["duration", "t2p"]) for c, kw in CLASSES.items()}
CLS = pd.DataFrame({c: [H.cell_class(a, b) for a, b in f.values] for c, f in FEAT.items()}, index=W.index)
CLS["lab's later classes"] = CELLS.lab_class[W.index].map({"pE": "pyramidal", "pI": "interneuron"}).fillna("undetermined")
print("PoS cells by class (paper, reporting checklist: 11 + 170 = 181 pyramidal, 13 + 79 = 92 interneurons, so 84 of 357 undetermined):\\n", CLS.apply(lambda c: c.value_counts()).fillna(0).astype(int).to_string())
print("values of the lab's classes:", CELLS.lab_class[W.index].value_counts().to_dict())
print("lab_mean_waveform: PoS cells that have one:", int(CELLS.lab_mean_waveform[W.index].map(lambda w: np.ndim(w) > 0 and np.isfinite(w).all()).sum()), "of", len(W), "| sessions with the column:", U[U.lab_mean_waveform.map(np.ndim) > 0].session.nunique(), "of", len(DATA))
f = FEAT["used"]
print("used classes against duration and trough-to-peak, counts:\\n", pd.crosstab(pd.cut(f.duration, [0, .6, .9, .95, 1.2, 3]), pd.cut(f.t2p, [0, .2, .3, .42, .5, .6, 1])).to_string())
print("cells with a long trough-to-peak (> 0.42 ms) called broad (duration > 0.95 ms):", {c: f"{((q.duration > .95) & (q.t2p > .42)).sum()} of {(q.t2p > .42).sum()}" for c, q in FEAT.items()})
fig, axs = plt.subplots(1, 2, figsize=(8, 3), sharey=True)
for ax, c in zip(axs, ("used", "no 1/sqrt(scale)")):
    for n, col in (("pyramidal", ORANGE), ("interneuron", BLUE), ("undetermined", "0.5")):
        q = FEAT[c][CLS[c] == n]; ax.plot(q.duration, q.t2p, ".", ms=4, color=col, label=f"{n} ({len(q)})")
    ax.axvline(.9, color="0.6", lw=1); ax.axhline(.42, color="0.6", lw=1); ax.set(title=c, xlabel="duration (ms)", xlim=(.2, 2.6), ylim=(0, 1)); ax.legend(fontsize=7)
axs[0].set_ylabel("trough-to-peak (ms)"); plt.tight_layout(); plt.show()
print("cells outside the plotted range:", {c: int((~q.duration.between(.2, 2.6) | ~q.t2p.between(0, 1)).sum()) for c, q in FEAT.items()})
def _conn(a):
    k, scored, sd = a
    u = CELLS[CELLS.session == k]
    iv = np.concatenate([DATA[k]["states"][x] for x in STATES]) if scored else None
    return H.connections((DATA[k], u[u.structure == "ADn"].unit.values, u[u.structure == "PoS"].unit.values, iv[np.argsort(iv[:, 0])] if scored else None, sd))
def conn_table(scored, jitter):
    c = pd.concat(H.pmap(_conn, [(k, scored, H.seed("fig7-adn-pos-connections") + n if jitter else None) for n, k in enumerate(BOTH)]), ignore_index=True)
    a, b = (V.loc[pd.MultiIndex.from_arrays([c.session, c[x]])].reset_index() for x in ("adn", "pos"))
    r = [np.nan_to_num(x[["rate_wake", "rate_SWS", "rate_REM"]].astype(float).values) for x in (a, b)]
    c["rate-a"], c["rate-b"], c["no rule"] = np.minimum(r[0].min(1), r[1].min(1)) >= .5, np.minimum(r[0].max(1), r[1].max(1)) >= .5, True
    for h, (flag, pdir, _) in H.HD_SETS.items():
        c["adn " + h], c["pos " + h], c["diff " + h] = a[flag].values, b[flag].values, np.angle(np.exp(1j * (b[pdir].astype(float).values - a[pdir].astype(float).values)))
    pos = CELLS.reset_index().set_index(["session", "unit"])["index"]
    row = pos.loc[pd.MultiIndex.from_arrays([c.session, c.pos])].values
    return c.assign(**{"cls " + n: CLS[n].loc[row].values for n in CLS})
CONN = {"whole recording": conn_table(False, True), "scored states": conn_table(True, False)}
READ7 = (("whole recording", "full"), ("whole recording", "hollow"), ("whole recording", "jitter"), ("scored states", "full"), ("scored states", "hollow"))
clock("connections")'''
S[126]='''REF = {"up": .0445, "down": .0035, "pyr up": .0041, "pyr down": .0018}
def fractions7(sp, base, r, h, cls="used"):
    """Counts and fractions for ADn cells (HD cells of set h, or all) by PoS cells, all and pyramidal."""
    c = CONN[sp]; c = c[c[r]]
    q = c if h == "all ADn" else c[c["adn " + h]]
    y = (c if h == "all ADn" else q); y = y[y["cls " + cls] == "pyramidal"]
    v = [int(x[f"{d}_{base}"].sum()) for x in (q, y) for d in ("up", "down")]
    f = [v[0] / len(q), v[1] / len(q), v[2] / len(y), v[3] / len(y)]
    ok = [within(a, b, .1 * b) for a, b in zip(f, REF.values())]
    return {"spikes": sp, "baseline": base, "rate": r, "ADn cells": h, "pairs": len(q), "up": v[0], "down": v[1], "up %": 100 * f[0], "down %": 100 * f[1], "pyr pairs": len(y), "pyr up": v[2], "pyr down": v[3], "pyr up %": 100 * f[2], "pyr down %": 100 * f[3],
            "p half": binomtest(v[2], v[2] + v[3]).pvalue if v[2] + v[3] else np.nan, "p down rate": binomtest(v[2], len(y), max(v[3], 1) / len(y)).pvalue, "ok": "".join("yn"[not o] for o in ok)}
R7 = pd.DataFrame([fractions7(sp, base, r, h) for (sp, base), r, h in itertools.product(READ7, ("rate-a", "rate-b", "no rule"), ("all ADn", *SETS))])
print("up is ADn to PoS, down PoS to ADn; ok marks the four fractions (up, down, pyramidal up, pyramidal down) within 10% of the paper's:\\n", R7.to_string(index=False, float_format=lambda v: f"{v:.3g}"))
print("\\npaper: 6960 pairs, 4.45% and 0.35%; 3394 pyramidal pairs, 0.41% and 0.18% (14 and 6)")
print("readings with both overall fractions within tolerance:", int(R7.ok.str.startswith("yy").sum()), "of", len(R7), "| with the first only:", int(R7.ok.str.startswith("yn").sum()), "| with the second only:", int(R7.ok.str.startswith("ny").sum()))
print("ratio of up to down over all readings: %.1f to %.1f" % ((R7.up / R7.down).min(), (R7.up / R7.down).max()))
print("twice the pairs of ADn HD cells:", {(h, r): (2 * int(q.pairs), 2 * int(q["pyr pairs"])) for h in SETS for r in ("rate-b", "no rule") for q in [R7[(R7["ADn cells"] == h) & (R7.rate == r)].iloc[0]]}, "(paper: 6960 and 3394)")
print("\\npyramidal pairs under other cell classes (whole recording, full baseline, rate-b):\\n", pd.DataFrame([{"class": n, **{k: v for k, v in fractions7("whole recording", "full", "rate-b", h, n).items() if k == "ADn cells" or k.startswith("pyr") or k.startswith("p ")}} for n in CLS for h in SETS]).to_string(index=False, float_format=lambda v: f"{v:.3g}"))
c = CONN["whole recording"]; c = c[c["rate-b"]]
print("\\nfirst lag of ADn to PoS connections (ms): median %.2f, range %.2f to %.2f" % tuple(c.up_lag.quantile([.5, 0, 1])))
print("by animal (all pairs, rate-b), % up and down:", c.groupby(c.session.str[:7])[["up_full", "down_full"]].mean().mul(100).round(2).to_dict("index"))
print("connected pairs by PoS class:", c[c.up_full]["cls used"].value_counts().to_dict())'''
S[129]='''rows = []
for (sp, base), r, h in itertools.product(READ7, ("rate-a", "rate-b"), SETS):
    c = CONN[sp]; q = c[c[f"up_{base}"] & c[r] & c["adn " + h] & c["pos " + h]]
    d = q["diff " + h].values
    R, p = H.rayleigh(d)
    rows.append({"spikes": sp, "baseline": base, "rate": r, "HD set": h, "n": len(q), "Rayleigh R": R, "Rayleigh p": p, "median deg": np.rad2deg(np.median(d)), "median abs deg": np.rad2deg(np.median(np.abs(d))), "Wilcoxon p": wilcoxon(d).pvalue, "by animal": q.session.str[5:7].value_counts().to_dict()})
R7D = pd.DataFrame(rows)
print("connected pairs of an ADn and a PoS HD cell (paper: 12):\\n", R7D.to_string(index=False, float_format=lambda v: f"{v:.2g}"))
print("both tests as the criterion asks in", int(((R7D["Rayleigh p"] < .05) & (R7D["Wilcoxon p"] > .05)).sum()), "of", len(R7D), "readings")'''
S[132]='''def driven(cls, sp, base, h, r, name="used"):
    """HD information of the PoS cells of a class with and without an ADn HD cell connected to them. Cells that enter no pair under the rate rule are left out."""
    c = CONN[sp]; c = c[c[r] & c["adn " + h]]
    post, tested = (set(map(tuple, x[["session", "pos"]].values)) for x in (c[c[f"up_{base}"]], c))
    q = CELLS.loc[CLS.index[CLS[name] == cls]]; q = q[q["info"].notna()]
    key = list(zip(q.session, q.unit))
    m, t = np.array([x in post for x in key]), np.array([x in tested for x in key])
    A, B, C = q[m]["info"], q[t & ~m]["info"], q[~m]["info"]
    return {"spikes": sp, "baseline": base, "rate": r, "HD set": h, "class": name, "driven": A.median(), "n driven": len(A), "others": B.median(), "n others": len(B), "difference": A.median() - B.median(), "p": mannwhitneyu(A, B).pvalue,
            "n others, untested too": len(C), "p, untested too": mannwhitneyu(A, C).pvalue, "driven by animal": q[m].session.str[5:7].value_counts().to_dict()}
def table7(cls):
    a = [driven(cls, sp, base, h, r) for (sp, base), r, h in itertools.product(READ7, ("rate-a", "rate-b"), SETS)]
    b = [driven(cls, "whole recording", "full", h, "rate-b", n) for n in CLS if n != "used" for h in SETS]
    return pd.DataFrame(a), pd.DataFrame(b)
a, b = table7("pyramidal")
print("PoS pyramidal cells, median HD information (bits per spike); paper: 11 driven and 170 others, p = 0.011:\\n", a.to_string(index=False, float_format=lambda v: f"{v:.3g}"))
print("p < 0.05 with driven cells higher in", int(((a.p < .05) & (a.difference > 0)).sum()), "of", len(a), "readings;", {k: f"{int((g.p < .05).sum())} of {len(g)}" for k, g in a.groupby("spikes")})
print("\\nunder other cell classes:\\n", b.to_string(index=False, float_format=lambda v: f"{v:.3g}"))'''
S[135]='''a, b = table7("interneuron")
print("PoS interneurons, median HD information (bits per spike); paper: 13 driven and 79 others, p = 0.38:\\n", a.to_string(index=False, float_format=lambda v: f"{v:.3g}"))
print("a difference at p < 0.05 by HD set:", {k: f"{int((g.p < .05).sum())} of {len(g)}" for k, g in a.groupby("HD set")}, "| by HD set with the Methods' baseline (full or hollow):", {k: f"{int((g.p < .05).sum())} of {len(g)}" for k, g in a[a.baseline != "jitter"].groupby("HD set")})
q = CONN["whole recording"]; q = q[q.up_full & q["rate-b"] & (q["cls used"] == "interneuron")]
s = {h: set(map(tuple, q[q["adn " + h]][["session", "pos"]].values)) for h in SETS}
print("interneurons driven under hd-b and not under the lab's flags:", {k: (round(float(V.loc[k, "info"]), 4)) for k in sorted(s["hd-b"] - s["lab"])}, "| under hd-a and not the lab's:", sorted(s["hd-a"] - s["lab"]), "| under the lab's and not hd-a:", sorted(s["lab"] - s["hd-a"]))
B2 = CELLS[CELLS.session.isin(BOTH) & (CELLS.structure == "ADn")]
print("ADn HD cells in these sessions, and cells whose class differs from the lab's flag:", {h: (int(B2[H.HD_SETS[h][0]].sum()), int((B2[H.HD_SETS[h][0]] != B2.lab_hd).sum())) for h in SETS})
print("\\nunder other cell classes:\\n", b.to_string(index=False, float_format=lambda v: f"{v:.3g}"))'''
S[138]='''def _lfp(a):
    k, n = a
    return H.triggered_lfp((DATA[k], URLS[k], np.array([i for i in of(k, "ADn") if any(V.loc[(k, i), f] for f in ("hd_a", "hd_b", "lab_hd"))]), H.seed("fig7c-adn-triggered-pos-lfp") + n, (0, 1000, 2000, 3000, 4000)))
LFP = [r for r in H.pmap(_lfp, [(k, n) for n, k in enumerate(BOTH)]) if r]
LAG = np.arange(-25, 26) / H.LFP_HZ * 1000
near = np.abs(LAG) <= 5
L = pd.DataFrame([{"session": r["session"], "seed": x, "cell": c, "kind": kind, "state": st, "n": n, "raw": a * n, "band": b * n} for r in LFP for (x, c, kind, st), (n, a, b) in r["avg"].items()])
print("sessions with PoS LFP:", len(LFP), "of", len(BOTH), "(missing:", sorted(set(BOTH) - {r["session"] for r in LFP}), ") | storage chunks of 14 min read, the waking one and the session's number:", {r["session"][5:]: (r["chunks"], r["waking chunk"], r["of"]) for r in LFP})
q = L[(L.seed == 0) & (L.kind == "spike")]
print("ADn HD cell spikes in the chunks read, by state:", q.groupby("state").n.sum().to_dict(), "| sessions with waking spikes:", q[(q.state == "wake") & (q.n > 0)].session.nunique())
def power7(states, h=MAIN, seed=0):
    """Per cell with at least 100 spikes: the 80 to 250 Hz power of its average within 5 ms, for spikes and both controls."""
    q = L[(L.seed == seed) & L.state.isin(states) & pd.Series([V.loc[k, H.HD_SETS[h][0]] for k in zip(L.session, L.cell)], index=L.index)]
    g = q.groupby(["session", "cell", "kind"]).agg(n=("n", "sum"), band=("band", "sum"), raw=("raw", "sum"))
    g = g[g.n >= 100]
    return g.assign(power=[((b / n)[near] ** 2).mean() for b, n in zip(g.band, g.n)])
rows = []
for h, st in itertools.product(SETS, ("all states", *STATES)):
    for x in ((0, 1000, 2000, 3000, 4000) if st == "all states" else (0,)):
        w = power7(STATES if st == "all states" else (st,), h, x).power.unstack().dropna()
        for ctl in ("jitter", "random"):
            d = np.log10(w.spike / w[ctl]); s = d.groupby("session").median() > 0
            rows.append({"HD set": h, "state": st, "seed": x, "control": ctl, "cells": len(w), "dB above control": 10 * d.median(), "cells above": int((d > 0).sum()), "sessions above": f"{s.sum()} of {len(s)}", "Wilcoxon p": wilcoxon(d).pvalue})
R7C = pd.DataFrame(rows)
print("80 to 250 Hz power of the spike-triggered PoS LFP:\\n", R7C.to_string(index=False, float_format=lambda v: f"{v:.2g}"))
w = power7(STATES).power.unstack().dropna()
print(f"by animal ({MAIN}, dB above jitter):", (10 * np.log10(w.spike / w.jitter)).groupby(w.index.get_level_values(0).str[:7]).median().round(1).to_dict())
fig, axs = plt.subplots(1, 2, figsize=(8, 3))
g = power7(STATES).reset_index()
for kind, col in (("spike", BLUE), ("jitter", ORANGE), ("random", AQUA)):
    q = g[g.kind == kind]
    raw = np.stack([a / n for a, n in zip(q.raw, q.n)])
    axs[0].plot(LAG, np.mean([a / n for a, n in zip(q.band, q.n)], 0), color=col, label=kind)
    P = np.abs(np.fft.rfft((raw - raw.mean(1, keepdims=True)) * np.hanning(len(LAG)), 256, axis=1)) ** 2
    axs[1].plot(np.fft.rfftfreq(256, 1 / H.LFP_HZ)[5:], 10 * np.log10(P.mean(0))[5:], color=col, label=kind)
axs[0].set(xlabel="time from spike (ms)", ylabel="80 to 250 Hz LFP (uV)"); axs[1].set(xlabel="frequency (Hz)", ylabel="power of the average (dB)", xlim=(0, 625)); axs[0].legend(); plt.tight_layout(); plt.show()
clock("PoS LFP")'''
VAR='''rows = []
for name, h in itertools.product(SAMPLES, ("hd-a", "hd-b", "lab")):
    A = CELLS[(CELLS.structure == "ADn") & CELLS.session.isin(SAMPLES[name]) & CELLS[H.HD_SETS[h][0]]]
    B = CELLS[(CELLS.structure == "PoS") & CELLS[H.HD_SETS[h][0]]]
    n, pk = A.groupby("session").size(), H.HD_SETS[h][2]
    p = lambda t="ADn-ADn", r="rate-a", s=False: pairs(h, r, t, sleep=s, sample=name)
    q, a3 = p(s=True), {r: [mannwhitneyu(*(p(t, r).query("offset < 60")["r_" + st].dropna() for t in ("ADn-ADn", "PoS-PoS"))).pvalue for st in STATES] for r in ("rate-a", "rate-b")}
    c4 = [kruskal(*(v[v.offset <= 15].noise_raw_50 if o == 0 else v[v.offset.between(45, 75)].noise_raw_50 for v in (p(t, "rate-b") for t in H.TYPES))).pvalue for o in (0, 60)]
    row = {"sample": name, "HD set": h, "HD cells": len(A), "per session": f"{n.mean():.2f} +- {n.std():.2f}", "peak ratio": A[pk].astype(float).median() / B[pk].astype(float).median(), "info": A["info"].mean(), "info p": mannwhitneyu(A["info"], B["info"]).pvalue,
           "second peak": CELLS.multi_a[A.index].mean(), "2b r SWS": q.r_wake.corr(q.r_SWS), "2b r REM": q.r_wake.corr(q.r_REM), "2f SWS": (q.v_SWS / q.v_wake).median(), "2f REM": (q.v_REM / q.v_wake).median(),
           "3a cross": H.crossing(p().offset.values, p().r_wake.values, 20), "3a max p a": max(a3["rate-a"]), "3a max p b": max(a3["rate-b"]), "4c max p": max(c4)}
    E = {"used": ENS, "Mouse24's other pair": ENS_ALT}.get(name)
    if E:
        E = [e for e in E if e[2] == h]
        x, W = [SPEEDS[e] for e in E if SPEEDS[e]], {st: [e for e in E if e[1] == st] for st in ("ADn", "PoS")}
        ole = {st: np.array([best(e, "cov") / best(e, "signal") for e in W[st]]) for st in W}
        row.update({"2e SWS": np.median([v["SWS", "b"] / v["wake", "b"] for v in x]), "2e REM": np.median([v["REM", "b"] / v["wake", "b"] for v in x]), "error deg": np.median([WAKEDEC[e]["bayes", .3] for e in W["ADn"]]),
                    "4d cov/Bayes": np.median([best(e, "cov") for e in W["ADn"]]) / np.median([best(e, "bayes") for e in W["ADn"]]), "4e ratio": np.median(ole["ADn"]), "4e p": mannwhitneyu(ole["ADn"], ole["PoS"]).pvalue,
                    "6a Hz": "/".join(str(peak(POW[0][st, h, "rate-a", "main" if name == "used" else name])[0]) for st in STATES), "6b p pooled": sync(0, "peak", "pooled", h, "rate-a", sample=name)[0], "6b max p": max(sync(0, "peak", st, h, "rate-a", sample=name)[0] for st in STATES)})
    rows.append(row)
print("ADn results by sample of thalamic sessions (PoS cells do not change; columns start with the figure):\\n", pd.DataFrame(rows).set_index(["sample", "HD set"]).T.to_string(float_format=lambda v: f"{v:.3g}"))
clock("done")'''
VARMD='''## Other samples of thalamic sessions

The thalamic sample is inferred from Supplementary Table 1, and two pairs of sessions fit Mouse24 equally well. The
main ADn results with the other pair, and those that need no further computation with all sessions.'''
# anything left that names lab as default?
for i,s in S.items(): C[i]['source']=s.splitlines(True)
md={"cell_type":"markdown","id":"c140a","metadata":{},"source":VARMD.splitlines(True)}
cd={"cell_type":"code","id":"c140b","metadata":{"tags":["sessions-variant"]},"execution_count":None,"outputs":[],"source":VAR.splitlines(True)}
C[140:140]=[md,cd]
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write("\n")
import ast
for i,c in enumerate(C):
    if c['cell_type']=='code': ast.parse(''.join(c['source']))
print("ok",len(C)); print([i for i,c in enumerate(C) if c['cell_type']=='code' and '"lab"' in ''.join(c['source'])])
E
cp entries/peyrache-2015/reproduce_peyrache_2015.ipynb $TMPDIR/dev/orig.ipynb; tail -c 200 entries/peyrache-2015/reproduce_peyrache_2015.ipynb | head -5; python3 - <<'E'
import json;s=open('entries/peyrache-2015/reproduce_peyrache_2015.ipynb').read();n=json.loads(s)
print(s==json.dumps(n,indent=1,ensure_ascii=False)+"\n", ''.join(n['cells'][24]['source'])[:80], [i for i,c in enumerate(n['cells']) if 'BOTH =' in ''.join(c['source'])])
E
python3 $TMPDIR/dev/edit_nb.py; date -u
```

```
etadata": {
  "kernelspec": {
   "display_name": "Python 3",
   "language": "python",
   "name": "python3"
True both = CELLS.groupby("session").structure.nunique() == 2
def flanked(k):
    ep, [124]
ok 143
[118, 135, 141]
Tue Dec 29 01:27:22 UTC 2026
```

**Agent**

The edited notebook parses. I'm testing the new cells on the cached data, one independent group per process, starting with the quick ones.

**Agent calls Bash**

```bash
cd $TMPDIR/dev; sed -i "s/^S\[27\]=S\[27\]/S[24]=S[24].replace('nunique() == 2\\\\n','nunique() == 2\\\\nBOTH = [k for k in DATA if both[k]]\\\\n',1)\nS[27]=S[27]/" edit_nb.py; grep -n "^S\[24\]" edit_nb.py
cat > runc.py <<'E'
import sys,os,json,pickle,time,io,contextlib,traceback
out=sys.argv[1]; ids=[int(x) for x in sys.argv[2].split(",")]
os.environ["OPENBLAS_NUM_THREADS"]="1"
R='entries/peyrache-2015/'; sys.path.insert(0,R)
import matplotlib; matplotlib.use('Agg')
nb=json.load(open(R+'reproduce_peyrache_2015.ipynb')); src=[''.join(c['source']) for c in nb['cells']]
G={'__name__':'__main__'}
head=src[2].split("URLS = H.asset_urls()")[0]; exec(head,G)
import types; sys.modules['__main__'].__dict__.update(G); G=sys.modules['__main__'].__dict__
st=pickle.load(open(os.environ['TMPDIR']+'/dev/state.pkl','rb')); G.update(st)
if os.path.exists('lab_class.pkl'):
    lc=pickle.load(open('lab_class.pkl','rb')); G['CELLS']['lab_class']=[lc.get((k,i),"not classified") for k,i in zip(G['CELLS'].session,G['CELLS'].unit)]
f=open(out,'w')
import matplotlib.pyplot as plt
figs=[0]
def show(*a,**k): figs[0]+=1; plt.savefig(f"{out}_{figs[0]}.png",dpi=70); plt.close('all')
G['plt'].show=show
for i in [22,24]+ids:
    b=io.StringIO(); t=time.time()
    s=src[i]
    if i==22: s=s
    if i==24: s="\n".join(src[24].split("\n")[:2])
    if i==54: s="def pairs"+src[54].split("def pairs")[1]
    try:
        with contextlib.redirect_stdout(b): exec(s,G)
    except Exception: b.write(traceback.format_exc())
    f.write(f"\n##### {i} ({time.time()-t:.0f} s)\n"+(b.getvalue() if i not in (22,24) else "")); f.flush()
if len(sys.argv)>3: pickle.dump({k:G[k] for k in sys.argv[3].split(",")},open(out+".pkl","wb"))
E
cat > lc.py <<'E'
from common import *
from concurrent.futures import ThreadPoolExecutor
def g(k): return k,H._text(H.open_nwb(URLS[k])["units"]["cell_type"][:])
with ThreadPoolExecutor(8) as ex: d={(k,i):v for k,x in ex.map(g,BOTH) for i,v in enumerate(x)}
pickle.dump(d,open('lab_class.pkl','wb')); print(pd.Series(list(d.values())).value_counts())
E
cp orig.ipynb ~/work/encore-registry/encore-registry/entries/peyrache-2015/reproduce_peyrache_2015.ipynb; cd ~/work/encore-registry/encore-registry; python3 $TMPDIR/dev/edit_nb.py; cd $TMPDIR/dev
PY=~/work/encore-registry/encore-registry/executed/peyrache-2015/.venv/bin/python; export PYTHONDONTWRITEBYTECODE=1
(timeout 200 $PY runc.py oA 54,27,30,33,36,42,45,48,51,56,59,62,79,82,85,88,91 > eA 2>&1 & (timeout 90 $PY lc.py && timeout 280 $PY runc.py oF 124,126,129,132,135) > eF 2>&1 & wait); tail -3 eA eF; grep -n "#####\|Error" oA oF; date -u
```

```
12:S[24]=S[24].replace('nunique() == 2\n','nunique() == 2\nBOTH = [k for k in DATA if both[k]]\n',1)
ok 143
[118, 135, 141]
error: unexpected argument '-3' found

  tip: to pass '-3' as a value, use '-- -3'

Usage: tail [OPTION]... [FILE]...

For more information, try '--help'.
oA:2:##### 22 (0 s)
oA:4:##### 24 (0 s)
oA:6:##### 54 (0 s)
oA:23:##### 27 (0 s)
oA:39:##### 30 (0 s)
oA:62:##### 33 (0 s)
oF:2:##### 22 (0 s)
oF:4:##### 24 (0 s)
Tue Dec 29 01:29:45 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; for f in eA eF; do echo "== $f"; tail -n 8 $f; done; cd - >/dev/null; free -g | head -2; python3 $TMPDIR/dump.py entries/peyrache-2015/reproduce_peyrache_2015.ipynb 24 25 | head -5
```

```
== eA
Traceback (most recent call last):
  File "/tmp/claude-1001/dev/runc.py", line 27, in <module>
    f.write(f"\n##### {i} ({time.time()-t:.0f} s)\n"+(b.getvalue() if i not in (22,24) else "")); f.flush()
    ^^^^^^^
AttributeError: 'str' object has no attribute 'write'
== eF
Traceback (most recent call last):
  File "/tmp/claude-1001/dev/runc.py", line 27, in <module>
    f.write(f"\n##### {i} ({time.time()-t:.0f} s)\n"+(b.getvalue() if i not in (22,24) else "")); f.flush()
    ^^^^^^^
  File "executed/peyrache-2015/.venv/lib/python3.13/site-packages/pandas/core/generic.py", line 6434, in __getattr__
    return object.__getattribute__(self, name)
           ~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^
AttributeError: 'DataFrame' object has no attribute 'write'
               total        used        free      shared  buff/cache   available
Mem:              15           1           8           0           6          14

##### 24 code ['claim:recording-sample'] id=c024
both = CELLS.groupby("session").structure.nunique() == 2
[... 2 more lines not kept]
```

**Agent**

My test runner's variable names clash with the notebook's. I'm moving the runner into a function.

**Agent calls Bash**

```bash
cd $TMPDIR/dev; python3 - <<'E'
s=open('runc.py').read()
i=s.index("f=open(out,'w')")
body=s[i:]
s=s[:i]+"def _main(out=out,ids=ids,src=src,G=G,io=io,time=time,contextlib=contextlib,traceback=traceback,pickle=pickle,sys=sys):\n"+"".join("    "+l+"\n" for l in body.split("\n"))+"\n_main()\n"
open('runc.py','w').write(s)
E
PY=~/work/encore-registry/encore-registry/executed/peyrache-2015/.venv/bin/python; export PYTHONDONTWRITEBYTECODE=1
(timeout 200 $PY runc.py oA 54,27,30,33,36,42,45,48,51,56,59,62,79,82,85,88,91 > eA 2>&1 & timeout 280 $PY runc.py oF 124,126,129,132,135 > eF 2>&1 & wait); for f in eA eF; do tail -n 5 $f; done; grep -n "#####\|Error" oA oF; date -u
```

```
oA:2:##### 22 (0 s)
oA:4:##### 24 (0 s)
oA:6:##### 54 (0 s)
oA:23:##### 27 (0 s)
oA:39:##### 30 (0 s)
oA:62:##### 33 (0 s)
oA:70:##### 36 (0 s)
oA:82:##### 42 (0 s)
oA:92:##### 45 (0 s)
oA:102:##### 48 (0 s)
oA:112:##### 51 (0 s)
oA:126:##### 56 (0 s)
oA:142:##### 59 (0 s)
oA:173:##### 62 (0 s)
oA:203:##### 79 (1 s)
oA:259:##### 82 (1 s)
oA:310:##### 85 (2 s)
oA:412:##### 88 (1 s)
oA:442:##### 91 (0 s)
oF:2:##### 22 (0 s)
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; python3 - <<'E'
s=open('edit_nb.py').read()
a='''V = CELLS.set_index(["session", "unit"])
META = pd'''
assert s.count(a)==1; s=s.replace(a,"META = pd")
a='''def cells(k, st, hd=MAIN):\''''
assert s.count(a)==1; s=s.replace(a,'V = CELLS.set_index(["session", "unit"])\n'+a)
open('edit_nb.py','w').write(s)
E
cat > rebuild.sh <<'E'
cp $TMPDIR/dev/orig.ipynb ~/work/encore-registry/encore-registry/entries/peyrache-2015/reproduce_peyrache_2015.ipynb; cd ~/work/encore-registry/encore-registry; python3 $TMPDIR/dev/edit_nb.py; cd $TMPDIR/dev
E
. ./rebuild.sh; PY=~/work/encore-registry/encore-registry/executed/peyrache-2015/.venv/bin/python; export PYTHONDONTWRITEBYTECODE=1
(timeout 280 $PY runc.py oF 124,126,129,132,135 > eF 2>&1 & timeout 400 $PY runc.py oB 65,67,70,73,76 ENS,ENS_ALT,SPEEDS,WAKEDEC > eB 2>&1 & wait); for f in eB eF; do tail -n 5 $f; done; cat oF; grep -n "#####\|Error\|min since" oB; date -u
```

**Agent calls Bash**

```bash
cat $TMPDIR/dev/oA
```

```
ok 143
[118, 135, 141]

##### 22 (0 s)

##### 24 (0 s)

##### 124 (186 s)
PoS cells by class (paper, reporting checklist: 11 + 170 = 181 pyramidal, 13 + 79 = 92 interneurons, so 84 of 357 undetermined):
               used  band 200-5000 Hz  no 1/sqrt(scale)  lab's later classes
interneuron    158               157               164                    0
pyramidal      170               170                28                    0
undetermined    29                30               165                  357
values of the lab's classes: {'[]': 357}
lab_mean_waveform: PoS cells that have one: 0 of 357 | sessions with the column: 20 of 42
used classes against duration and trough-to-peak, counts:
 t2p          (0.0, 0.2]  (0.2, 0.3]  (0.3, 0.42]  (0.42, 0.5]  (0.5, 0.6]  (0.6, 1.0]
duration                                                                             
(0.0, 0.6]           16          35            3            0           1           2
(0.6, 0.9]            0          67           35            6           3           3
[... 179 more lines not kept]
```

```
<persisted-output>
Output too large (54.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4732b86b-e67a-4a3c-8551-6d9511b92a40/tool-results/bb9b6otbd.txt

Preview (first 2KB):
##### 22 (0 s)

##### 24 (0 s)

##### 54 (0 s)
HD set   rate    shanks  ADn-ADn  PoS-PoS  ADn-PoS
  hd-a rate-a       all      888       46      404
  hd-a rate-a different      360       24      404
  hd-a rate-b       all     1183      196      786
  hd-a rate-b different      516      104      786
  hd-b rate-a       all      994      110      614
  hd-b rate-a different      416       53      614
  hd-b rate-b       all     1364      372     1141
  hd-b rate-b different      614      190     1141
   lab rate-a       all      904       97      538
   lab rate-a different      374       53      538
[... 16 more lines not kept]
```

**Agent**

Two of these failures have one cause: the lab's later cell classes are empty (`[]`) for every PoS cell, so there's no such variant to run. I'm dropping it. Next, the pair-based results.

**Agent calls Bash**

```bash
sed -n 23,260p $TMPDIR/dev/oA | cut -c1-330 | head -c 29000
```

```
##### 27 (0 s)
HD set         ADn sessions  ADn HD  ADn  mean over sessions  mean over animals  pooled  PoS HD  PoS  PoS fraction  counts ok  fractions ok (a)
  hd-a                 used     239  721               0.410              0.482   0.331      88  357         0.246      False             False
  hd-b                 used     256  721               0.439              0.514   0.355     117  357         0.328       True              True
   lab                 used     242  721               0.417              0.490   0.336     111  357         0.311       True              True
  hd-a Mouse24's other pair     239  721               0.410              0.482   0.331      88  357         0.246      False             False
  hd-b Mouse24's other pair     257  721               0.442              0.521   0.356     117  357         0.328       True              True
   lab Mouse24's other pair     242  721               0.417              0.490   0.336     111  357         0.311       True              True
  hd-a         all sessions     339  855               0.521              0.476   0.396      88  357         0.246      False             False
  hd-b         all sessions     364  855               0.564              0.518   0.426     117  357         0.328      False             False
   lab         all sessions     343  855               0.528              0.484   0.401     111  357         0.311      False             False

hd_a against the lab's flag: {False: {False: 738, True: 47}, True: {False: 20, True: 407}}

hd_b against the lab's flag: {False: {False: 712, True: 19}, True: {False: 46, True: 435}}

##### 30 (0 s)
structure   mouse  recorded  paper recorded  paper HD  hd-a  hd-b  lab
      ADn Mouse12       217             217        63    66    65   63
      ADn Mouse17       245             245        52    50    54   52
[... 218 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 259,480p $TMPDIR/dev/oA | cut -c1-420 | head -c 29500; cd $TMPDIR/dev; python3 -c "
import pickle,collections;print(collections.Counter(pickle.load(open('lab_class.pkl','rb')).values()))"
```

```
Exit code 1
##### 82 (1 s)
median correlation of pairs closer than 60 degrees, ADn-ADn / PoS-PoS:
 HD set   rate    shanks  n ADn  n PoS          wake  p wake           SWS   p SWS           REM   p REM
  hd-a rate-a       all    292     16 0.305 / 0.112   0.048 0.155 / 0.058   0.017 0.233 / 0.074   0.036
  hd-a rate-a different    117      9 0.256 / 0.115    0.34 0.122 / 0.049     0.2 0.182 / 0.073    0.21
  hd-a rate-b       all    377     66 0.274 / 0.064   2e-07 0.147 / 0.023 4.6e-09 0.223 / 0.071 1.9e-06
  hd-a rate-b different    149     36 0.224 / 0.064 0.00081 0.113 / 0.016 0.00048 0.173 / 0.056  0.0037
  hd-b rate-a       all    327     47 0.309 / 0.061 2.6e-05 0.156 / 0.049 1.3e-05 0.230 / 0.037 4.1e-05
  hd-b rate-a different    142     19 0.280 / 0.052  0.0074 0.146 / 0.044  0.0067 0.217 / 0.022  0.0035
  hd-b rate-b       all    424    133 0.266 / 0.062 2.7e-13 0.144 / 0.025 2.9e-14 0.206 / 0.054 6.9e-12
  hd-b rate-b different    178     65 0.242 / 0.068 1.8e-06 0.122 / 0.017 9.9e-07 0.189 / 0.054 1.9e-05
   lab rate-a       all    307     40 0.305 / 0.097 5.9e-05 0.163 / 0.051 5.5e-05 0.234 / 0.074 0.00011
   lab rate-a different    130     20 0.266 / 0.112   0.031 0.148 / 0.047   0.022 0.199 / 0.065   0.023
   lab rate-b       all    388    116 0.267 / 0.078 2.4e-11 0.146 / 0.033 5.6e-13 0.219 / 0.075 2.5e-10
   lab rate-b different    159     60 0.235 / 0.091 0.00012 0.118 / 0.032 1.5e-05 0.178 / 0.075 0.00057
by animal (hd-b, rate-a), median waking correlation: {('ADn-ADn', 'Mouse12'): {'size': 113, 'median': 0.372}, ('ADn-ADn', 'Mouse17'): {'size': 48, 'median': 0.114}, ('ADn-ADn', 'Mouse20'): {'size': 4, 'median': 0.151}, ('ADn-ADn', 'Mouse24'): {'size': 13, 'median': 0.099}, ('ADn-ADn', 'Mouse25'): {'size': 28, 'median': 0.252}, ('ADn-ADn', 'Mouse28'): {'size': 61, 'median': 0.245}, ('ADn-ADn', 'Mouse32'): {'size': 60,

pair counts against the paper's:
            figure HD set   rate ADn-ADn / PoS-PoS / ADn-PoS      paper within 10%
[... 78 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 8,140p $TMPDIR/dev/oB | cut -c1-300
```

```
[decoders: 3.2 min since the start]

##### 67 (0 s)
HD set ensembles  n       step        waking  wake deg/s    SWS   REM  SWS/wake   range  REM/wake SWS faster  SWS ok  REM ok
  hd-a       ADn 18  (a) 10 ms (w-a) decoded       20.04  99.15 12.03      4.92 3.7-7.7      0.58      18/18   False   False
  hd-a       ADn 18  (a) 10 ms  (w-b) actual       80.01  99.15 12.03      1.29 0.7-1.7      0.15      15/18   False   False
  hd-a       ADn 18 (b) window (w-a) decoded       21.94 141.75 14.34      6.37 4.5-8.6      0.60      18/18   False   False
  hd-a       ADn 18 (b) window  (w-b) actual       35.91 141.75 14.34      4.08 2.7-6.0      0.39      18/18   False   False
  hd-a       PoS  4  (a) 10 ms (w-a) decoded       11.78  33.99  9.66      2.81 2.1-3.8      0.83        4/4   False    True
  hd-a       PoS  4  (a) 10 ms  (w-b) actual       71.51  33.99  9.66      0.51 0.2-0.8      0.14        0/4   False   False
  hd-a       PoS  4 (b) window (w-a) decoded       16.93  49.58 13.96      3.33 1.8-4.6      0.87        4/4   False    True
  hd-a       PoS  4 (b) window  (w-b) actual       29.14  49.58 13.96      2.11 0.9-3.0      0.52        3/4   False   False
  hd-a      both 22  (a) 10 ms (w-a) decoded       19.40  95.35 11.89      4.70 2.1-7.7      0.59      22/22   False   False
  hd-a      both 22  (a) 10 ms  (w-b) actual       78.89  95.35 11.89      1.22 0.2-1.7      0.15      15/22   False   False
  hd-a      both 22 (b) window (w-a) decoded       21.47 135.97 14.34      5.91 1.8-8.6      0.62      22/22   False   False
  hd-a      both 22 (b) window  (w-b) actual       33.29 135.97 14.34      3.66 0.9-6.0      0.41      21/22   False   False
  hd-b       ADn 20  (a) 10 ms (w-a) decoded       19.60  98.65 11.89      4.81 3.6-7.7      0.58      20/20   False   False
  hd-b       ADn 20  (a) 10 ms  (w-b) actual       82.14  98.65 11.89      1.25 0.7-1.7      0.15      15/20   False   False
  hd-b       ADn 20 (b) window (w-a) decoded       22.13 139.84 14.09    
[... 94 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; grep -A3 "readings where both hold" oA | cut -c1-900; grep -n "lab    rate.*pooled\|hd-b    rate-b.*pooled\|hd-a    rate-b.*pooled" oA | cut -c1-200
python3 - <<'E'
import os
p='edit_nb.py'; s=open(p).read()
for a,b in ((''', and the lab's later classes in the files.''','.'),('''CLS["lab's later classes"] = CELLS.lab_class[W.index].map({"pE": "pyramidal", "pI": "interneuron"}).fillna("undetermined")\n''',''),('''print("values of the lab's classes:", CELLS.lab_class[W.index].value_counts().to_dict())\n''','')):
    assert s.count(a)==1,a; s=s.replace(a,b)
open(p,'w').write(s)
p=os.path.expanduser('~/work/encore-registry/encore-registry/entries/peyrache-2015/thhd.py'); s=open(p).read()
a='''    u["lab_class"] = _text(g["cell_type"][:]) if "cell_type" in g else "not classified"\n'''
assert s.count(a)==1; open(p,'w').write(s.replace(a,''))
s=open('runc.py').read(); s=s.replace("    for i in [22,24]+ids:","    pre=[x for x in sys.argv[4:]]\n    for q in pre: G.update(pickle.load(open(q,'rb')))\n    for i in [22,24]+ids:"); s=s.replace("if len(sys.argv)>3:","if len(sys.argv)>3 and sys.argv[3]!='-':"); open('runc.py','w').write(s)
E
. ./rebuild.sh; PY=~/work/encore-registry/encore-registry/executed/peyrache-2015/.venv/bin/python; export PYTHONDONTWRITEBYTECODE=1
(timeout 1500 $PY runc.py oE 48,54,73,116,118,121,141 - oB.pkl > eE 2>&1 & timeout 280 $PY runc.py oF 124,126,129,132,135 > eF 2>&1 & wait); tail -n 4 eE; grep -n "#####\|Error\|min since" oE oF; date -u
```

```
readings where both hold: {} of {'hd-a': 32, 'hd-b': 32, 'lab': 32} | smallest region p: {'hd-a': '7.4e-11', 'hd-b': '2.4e-20', 'lab': '2.3e-15'} | rate effect absent: {'hd-a': 23, 'hd-b': 21, 'lab': 22} | region p < 0.05: {'hd-a': 9, 'hd-b': 15, 'lab': 13}
by animal (hd-b, rate-a, < 60 deg), the three mice with both structures, median waking correlation: {('Mouse24', 'ADn-ADn'): 0.099, ('Mouse24', 'PoS-PoS'): 0.384, ('Mouse25', 'ADn-ADn'): 0.252, ('Mouse25', 'PoS-PoS'): 0.104, ('Mouse28', 'ADn-ADn'): 0.278, ('Mouse28', 'PoS-PoS'): 0.052}

##### 88 (1 s)
334:  hd-a    rate-b      all pooled mean_rate      0.25          0.26              1662/1064/582/6      False     True
335:  hd-a    rate-b      all pooled  geo_peak      0.13          0.46              268/573/207/246      False     True
342:  hd-a    rate-b < 60 deg pooled mean_rate   7.4e-11         1e-09                592/341/195/3       True    False
343:  hd-a    rate-b < 60 deg pooled  geo_peak   1.8e-07        0.0022               111/214/51/108      False    False
366:  hd-b    rate-b      all pooled mean_rate      0.13          0.67            1915/1198/1095/21      False     True
367:  hd-b    rate-b      all pooled  geo_peak      0.46          0.39              364/673/369/456      False     True
374:  hd-b    rate-b < 60 deg pooled mean_rate   2.4e-20       1.1e-10                662/389/390/9       True    False
375:  hd-b    rate-b < 60 deg pooled  geo_peak   3.5e-14       0.00058              129/229/111/198       True    False
382:   lab    rate-a      all pooled mean_rate      0.34          0.75              1125/945/252/21      False     True
383:   lab    rate-a      all pooled  geo_peak      0.25          0.89                72/336/33/132      False     True
390:   lab    rate-a < 60 deg pooled mean_rate   3.9e-05       2.6e-06                363/324/102/3      False    False
391:   lab    rate-a < 60 deg pooled  geo_peak     0.027           0.3                 30/138/12/60      False     True
[... 30 more lines not kept]
```

## Prompt

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent

The user (workflow prompt) made me **the author of the reproduction attempt `peyrache-2015-03`** (entry `entries/peyrache-2015`) in the reproduction registry at ` (cwd; not a git repo for me). An independent verifier's **round-1** report is `transcripts/peyrache-2015/verifier-1-report.md`. Task, following docs/protocol.md step 6:

- For each point in the report: fix it, or say why not. Add any output it asked for. Where it disagrees with an outcome, change it (say why) or keep and record the disagreement. (This is round 1, so outcomes may change; round 2 reviews them.)
- Re-run with `python tools/entry.py all entries/peyrache-2015` and make every conclusion match the new numbers.
- Record the round under `verifications` in `attempts/peyrache-2015-03.yaml`: for each claim `claim`, `agrees`, `outcome` (that the verifier would give), `reason` (verifier's own words, quoted or closely paraphrased, nothing added), `response` (what I changed). Round-level fields: `date`, `kind: agent`, `by`, `reviewed`, `results` (see attempts/abramson-2023-01.yaml line 321 for a model). Round-level `findings` review of critical ratings is only for round 2.
- Keep the record's findings in their order; add new ones at the end.
- Do not change a claim's statement, expected values or criterion (claims/peyrache-2015.yaml). The verifier found no misreading of the paper, so no `questions/peyrache-2015.yaml` is needed.
- Where the verifier finds an assumption unreasonable: adopt a better supported choice, or block as `methods_underspecified`.
- Method details missing from the claims file are taken from the paper (`paper/10.1038-nn.3968.txt`), citing the passage.
- **Do not commit or push: the workflow commits.**
- Prose: plain, no em dashes, never the word "rather". YAML plain scalars must not contain ": ".
- Final message: a short report of what changed in the outcomes, what was added or corrected, and anything not done and why.
- Run every command in the foreground and wait for it. Time a subset before long commands.
- **Time:** run started 00:56 UTC, stopped at 05:56 UTC. **At 05:11 UTC stop analysing and finish** (record, checks). Check `date -u` between steps. Last seen clock: 01:34:46 UTC.

## 2. Key Technical Concepts and Constraints

- Protocol `pilot-20`. Notebooks are committed without outputs; every number derived from streamed data; seeds are `zlib.crc32(b"peyrache-2015/<claim id>")` plus 1000/2000/3000/4000; my own run of a notebook must stay under 60 min (last run was 50 min); each conclusion begins "**Result: ...**" and every sentence must be backed by a number printed above; every deviation is stated; `assumed: true` marks outcomes resting on an assumption; the README and summary must carry "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
- Any edit to the entry (even markdown) changes its hash and makes the next `entry.py all` a full re-run. Plan: finalise code, get the numbers from dev runs, write all text, then do ONE final full run and verify the text against the executed copy (outputs are deterministic given the seeds).
- HD readings: hd-a (maximum likelihood), hd-b (least squares), "lab" (stored `is_hd_cell`, not a criterion reading). Rate readings: rate-a (≥0.5 Hz in each state), rate-b (in at least one).

**Security/sandbox and session constraints (preserve):**
- Commands run in a sandbox: write only to the working directory, `$TMPDIR` (/tmp/claude-1001) and the like; do not set `dangerouslyDisableSandbox: true` unless a sandbox restriction demonstrably caused a failure or the user asks; do not work around denials; do not touch credentials or files the task does not involve. Never include the user's personal or project details in requests to outside services. Commit or push only when the user asks (here explicitly forbidden). Do not delete things I did not create without looking at them first.
- Standing instruction received during the session (repeated in system reminders): "make slow commands finish sooner. Still run every test and check you normally would, just as often, including the slow ones. Split slow commands ... into parts that don't depend on each other and run them at the same time in one tool call. When you write a script to check or measure something, make it finish in about a minute, unless you need a longer run to get a reliable answer. Don't save time in a way that could overload the computer, damage the user's project, or make the results less reliable. Before deleting something you didn't create, look at what it contains, and ask first if it holds anything the user didn't mention." Also: keep the user updated with a short line when there is a finding or a change of plan.
- Machine: 4 CPUs, 15 GB RAM. Each dev process loads about 2 GB, so run 2 to 3 at once.
- Shell variables do not persist between calls. Set `PY=~/work/encore-registry/encore-registry/executed/peyrache-2015/.venv/bin/python; export PYTHONDONTWRITEBYTECODE=1` in each call. System `python3` has yaml but no numpy. `tail` accepts only one file with `-n`.

## 3. Files and Code Sections

### Entry files (in the repo)
- `entries/peyrache-2015/thhd.py` (helper; **already edited** by `$TMPDIR/dev/edit_helper.py`, a one-off script applied once; the original is saved at `$TMPDIR/dev/thhd_old.py`). Changes made:
  - docstring: HD_SETS policy, the rate rule quoted with its citation (Methods, Head direction cells), waveform assumptions, OLE.
  - `HD_SETS` order is now hd-a, hd-b, lab.
  - `load_session` adds `u["lab_class"]` from `cell_type` (**to be removed**, see section 7).
  - `waking_decoders` sums moments per segment; its docstring now correctly says `cov`/`signal` are raw second-moment matrices, `_c` are mean-subtracted covariances, and `signal_d` is `signal` with the actual second moment of the smoothed counts on its diagonal.
  - `coherence(s, idx, curves, rngs, ...)` takes `{name: (generator, windows)}` and returns `{name: {...}}`.
  - `_glm_terms` plus a BLAS-based `_glm_pass`.
  - `waveform_features(w, fs, normalised=True, band=(400,3000))`.
  - `triggered_lfp((s, url, cells, sd, seeds))` reads three 14 min chunks (nch//4, the first waking chunk c0, 3*nch//4), keeps results per brain state (`avg` keys are (seed, cell, control, state)), and returns "chunks", "waking chunk", "of".
- `entries/peyrache-2015/reproduce_peyrache_2015.ipynb`: **rebuilt from `$TMPDIR/dev/orig.ipynb` (untouched original) by `$TMPDIR/dev/edit_nb.py`** via `cd $TMPDIR/dev; . ./rebuild.sh`. It has 143 cells: the 141 originals plus a markdown cell (index 140) and a code cell (index 141, tag `sessions-variant`) "Other samples of thalamic sessions"; the Summary is now index 142. Only code cells and the new cells are edited so far; **all markdown (the "How the test differs" lists, conclusions, summary, cell 3's description, header) still holds the old text**. JSON is written with `json.dumps(nb, indent=1, ensure_ascii=False)+"\n"`.
- `entries/peyrache-2015/README.md`, `entry.yaml` (runtime_minutes 44, to update), `attempts/peyrache-2015-03.yaml` (outcomes with notes/deviations/measured/assumed, 17 findings; notes are essentially the conclusion text): not yet edited.
- `executed/peyrache-2015/` holds the previous executed copy and `.venv` (used for dev).

### Dev files in `$TMPDIR/dev` (= /tmp/claude-1001/dev)
- `setup.py` built `state.pkl` (DATA, U, CELLS, CURVES, PAIRS, SELECTED, URLS, TABLE; 1.7 GB); `common.py` loads it for probes; `lab_class.pkl`.
- `runc.py OUTFILE cell,ids [globals,to,pickle]` executes notebook cells from the repo notebook on the cached state (cells 22 and 24 always run first; cell 54 only defines `pairs`), writing per-cell output and tracebacks to OUTFILE, figures to `OUTFILE_n.png`, and optionally a pickle `OUTFILE.pkl`. It handles `lab_class` if `lab_class.pkl` exists.
- Outputs: `oA` (cells 54,27,30,33,36,42,45,48,51,56,59,62,79,82,85,88,91: all ran without error), `oB` (65,67,70,73,76: all ran; `oB.pkl` holds ENS, ENS_ALT, SPEEDS, WAKEDEC), `oF` (124,126,129,132,135: partly failed, see section 4).
- Probe outputs: wave.out, conn.out, fig6.out, glm*.out, cmp_*.out, sect.out, lfp_*.out.
- `$TMPDIR/dump.py NOTEBOOK LO HI` prints cells with outputs.

### New/changed notebook cells (index: content)
2 `MAIN="hd-b"` (the set shown where one stands for all: it gives the paper's counts); 22 `OTHER`, `ALT`, `SAMPLES` {"used", "Mouse24's other pair", "all sessions"}, `V`, `cells(k, st, hd=MAIN)`; 24 `BOTH`; 27, 30, 33 by sample; 54 `pairs(hd=MAIN, rate, kind, cross_shank, sleep, sample)`; 59, 62 ratios without limit-bound fits; 65 `by_cells` (each distinct ensemble computed once), ENS/ENS_ALT; 82 pair counts against the paper under both rate rules; 85 adds the rate-b threshold; 94 coherence for all HD sets; 105 `KINDS`, `WANT`, `TODO`, `GLM` for all HD sets and all ADn targets for PoS to ADn; 107, 110, 113; 116 `JOB`, `META`, `fmask`, `fast` with rate rules; 118 `powers`, `peak`, leave-one-pair-out, mean correlogram, side peaks, `POW`; 121 `sync`; 124 `CLASSES`, `FEAT`, `CLS`, `CONN`, `READ7`; 126 `fractions7`; 129; 132 `driven`, `table7`; 135; 138 `power7`; 141 session variants (needs cells 48, 65, 73 `best`, 118, 121).

## 4. Errors and Fixes
- First parallel probe call failed because `$PY` was not set in that shell; fixed by setting it in each call.
- `cmp.py` failed because `from scipy.stats import *` overrides `abs`; used `np.abs`.
- `runc.py` variable names collided with notebook globals; wrapped its loop in a function `_main`.
- Cell 124 used `V` before it was defined; `V` moved to cell 22.
- In `oF`, cell 126's last part (ZeroDivisionError) and cells 132/135 (KeyError 'info') failed because the "lab's later classes" variant is empty: `cell_type` is `'[]'` for all 357 PoS cells. **Fix still to apply**: drop that variant. The whole-dataset count of `cell_type` values was not obtained (only PoS cells of the both-structure sessions).
- No user feedback on errors other than the slow-command instruction.

## 5. Problem Solving: checks run, results and decisions

**Equivalence checks of the faster helpers (old against new): all passed.** OLE decoders max difference 1.1e-7 deg (13.5 to 5.7 s); coherence identical, difference 0.0 (27.3 to 17.8 s); GLM difference up to 3e-7 bits (about 1.5x faster). Decoder stage now 3.2 min (was 6). Previous stage times: load 4.0, pairs 6.1, decoders 12.1, coherence 20.6, GLM 36.6, fig6a 39.8, fig6b 43.5, connections 45.1, end 50.0 min. My estimate for the new notebook is about 50 min; check that it stays under 60.

**Verifier's outcomes** (all 35 match mine, so `agrees: true` for all): 23 reproduced, 7 partially, 5 not reproduced (supfig2a, supfig5, fig4e, fig7, fig7e-interneurons), 0 blocked.

**Decision policy (answers B1):** the criterion's readings hd-a and hd-b decide outcomes; lab flags are a shown variant. Where hd-a and hd-b agree with each other against lab, take what both give. Where they differ on a claim of absence, the lab's flags (the paper's own classification) settle which to follow, stated as an assumption. Planned outcome changes:
- **ensemble-sizes: reproduced → not_reproduced** (both readings miss the PoS mean of 4.5 to 5.5: hd-a 4.19, hd-b 5.57 with s.d. 3.56; ADn 8.24±5.04 and 8.83±5.42 fit; lab flags give 8.34±5.07 and 5.29±2.83, all four in tolerance, near miss).
- **fig5b-adn-decoded-tuning: reproduced → partially_reproduced** (under hd-a waking and SWS hold, REM p 0.43/0.65; hd-b waking holds, SWS p 0.10/0.054, REM 0.28/0.12; only lab with window bins passes all three).
- fig7e-interneurons stays **not_reproduced**, now `assumed: true`: hd-a p=0.0316 (41 driven/117), hd-b p=0.109 (44/114), lab p=0.0316; rate rules do not change it (tested cells only: hd-a rate-b 0.027, rate-a 0.0373; hd-b 0.099, 0.144).
- All others expected unchanged; confirm with the remaining runs. That would make 21 reproduced, 8 partial, 6 not reproduced.

**Results so far for texts:**
- B2/C6: Mouse24's other pair is 131217 with 131218 (in place of 131216). hd-cell-fraction with it: hd-b 257/721, mean 0.442; hd-a 239; lab 242; same conclusions. Per session hd-b 8.86±5.42. All sessions: 855 cells, 339/364/343 HD, mean fraction 0.521/0.564/0.528 (fails). The three-day rule is in Methods, **"Electrodes, surgery and data acquisition"** (last paragraph, before "Recording sessions and behavioral paradigm"), not "Head direction cells": correct every citation in notebook, record and README. The fitted-selection caveat must be added to hd-cell-fraction and ensemble-sizes (ADn total 242 and mean 242/29 largely built in).
- B3: pair counts within 10% over five sets of counts: lab rate-a 5 of 13, lab rate-b 5 of 13, hd-b rate-a 3, hd-a 2 and 2, hd-b rate-b 1. lab rate-a fits Fig. 3a totals and Fig. 2b (904/97/538); lab rate-b fits Fig. 4c (0 deg 96/34/79: 2 of 3; 60 deg 201/60/171: 3 of 3). Under 60 deg (paper 345/55): hd-a 292/16, hd-b 327/47, lab 307/40 under rate-a; the count table gives 398/66, 458/133, 409/116 under rate-b (test n 377/66, 424/133, 388/116). fig3a-adn-stronger: rate-a p hd-a 0.048/0.017/0.036, hd-b 2.6e-5/1.3e-5/4.1e-5, lab 5.9e-5/5.5e-5/1.1e-4 (partial); rate-b hd-a 2e-7/4.6e-9/1.9e-6, hd-b ≤6.9e-12, lab ≤2.5e-10 (would be reproduced). Keep rate-a as the assumption (Fig. 3a's own totals) and disclose the conflicting evidence.
- fig3a-packet: no combination passes both in all nine; hd-a rate-b passes both Pearson tests 9/9 with 8 of 9 crossings (20 deg bins); hd-b 3 of 9; lab 4 to 6; ADn waking crossing (20 deg) hd-a 57.3, hd-b 54.3, lab 58.8.
- fig2a: hd-a/hd-b PoS r 0.607 to 0.703, ADn about 0.78 to 0.86. fig2b min r 0.819 (all), hd-b rate-a 0.944/0.957, 0.872/0.912, 0.906/0.936.
- fig2f SWS (both directions, all shanks): hd-a rate-a 13.0/6.19, hd-b rate-a 12.4/5.98, lab 12.5/5.62; without limit-bound fits hd-b 11.8/6.1. REM: hd-a 0.999/1.04, hd-b 1.01/1.05, lab 0.983/1.18; without limit-bound fits hd-b 1.012 (ADn, quartiles 0.62 to 1.54, p 0.5) and 1.088 (PoS, 0.51 to 2.08, p 0.31); all readings 0.94 to 1.3; both fits at the same limit in 6 of 994 ADn and 0 of 110 PoS pairs (B9, C4 resolved). hd-b fits at limit in any state 14.5% ADn, 25.5% PoS.
- fig2e: hd-b both structures step (b) SWS/wake 5.11, REM 0.68, 28 of 30 faster; largest SWS ratio 6.37 (hd-a ADn); ADn alone REM 0.58 to 0.61; PoS 0.81 to 0.87.
- decoding: hd-a 11.2/14.4, hd-b 11.1/16.2, lab 11.3/16.2 deg (cross-validated).
- fig4d: hd-b cov below signal 21/21 (9.5e-7) and 10/10 (2e-3); cov/Bayes 1.222 ADn, 1.326 PoS (partial); hd-a PoS n=4, p 0.12; signal_d no difference (hd-b 11/21 p 0.73; 6/10 p 0.16). State plainly (B8) that the gain comes from the diagonal, not from pairwise noise correlations, which undercuts the paper's interpretation.
- fig4e: ADn ratio hd-a 0.383, hd-b 0.411, lab 0.397; PoS 0.468/0.696/0.682; p 0.456/0.066/0.082 (not reproduced).
- supfig2a: hd-a 0.105/0.17, hd-b 0.137/0.214, lab 0.136/0.27 under (a).
- adn-pos-peak-rate: ratio (a) hd-a 3.37, hd-b 3.10 (p 7.4e-16), lab 3.02. info means hd-a 1.431/1.188 (p 3e-4), hd-b 1.379/1.032 (1.4e-8), lab 1.404/1.050.
- fig4b all readings hold; fig4c hd-a and hd-b pass under rate-b in all four readings (hd-b raw ±50 ms 2.1e-9 and 2.4e-19; hd-a 6.5e-7 and 1.6e-9).
- supfig5 now has 96 readings; its summary line in `oA` (cell 85, "readings where both hold") was truncated on screen and **must still be read**.
- B4/B5/C1/C2 fig6a (probe, lab flags): rate-a 374 pairs per state; peaks 154/162/136 Hz (rate-b 154/162/138; 537/493/493 pairs). Leave-one-pair-out: waking 154, SWS 160 to 162, REM 134 to 140. **Under rate-a keeping the split pair still gives 162 Hz in SWS**, so the outcome no longer depends on the exclusion; under rate-b it does (250 Hz). Waking pairs, all shanks: 1249 no rule, 1209 rate-b, 904 rate-a (within 970±97). Mean correlogram: central peak z 1.9/2.7/1.4 (rate-a), trough about -0.9/-0.7(-0.99 at 4.5 ms)/-0.5 to -0.8 at 3 to 4.5 ms, small side peak about +0.19 (wake, 7 ms), +0.37 (SWS, 6 ms), +0.05 to 0.14 (REM, weak), s.e.m. about 0.06. The split-pair finding's text must be updated (that pair decides the SWS peak only under rate-b or no rule).
- fig7 (B4): with the rate rule, 0 of 60 readings have both overall fractions in tolerance (8 the first only, 4 the second only); all×all rate-b 4427 pairs 4.43%/0.474%, no rule 4699 pairs 4.17%/0.447%, rate-a 6.44%/0.689%; ratio up/down 7.3 to 13.8; pyramidal hd-b rate-b 13 and 7 of 1604 (0.81%/0.436%, p half 0.263, p down rate 0.034); twice the ADn HD pairs hd-a rate-b 6676/3028, hd-b rate-b 7096/3208 (paper 6960/3394). Stays not_reproduced.
- fig7d: 30 of 30 readings pass both tests; hd-a rate-b n=14 (R 0.84, median -8.3 deg, Wilcoxon 0.36), hd-b rate-b n=12 (R 0.82, p 6.7e-5, -6.9 deg, p 0.79; exactly the paper's 12).
- fig7e-driven: 10 driven/160, 1.111 against 0.574, p 0.0311 (hd-a, hd-b, lab; tested cells only under rate-b 156 others, p 0.0267; rate-a 8 driven, p 0.0221 or 0.0099); scored states p 0.08 (hd-a, lab), 0.032 (hd-b, no rule/rate-b), rate-a 0.119.
- B6/C3: classes with 1/sqrt(scale): 170 pyramidal, 158 interneurons, 29 undetermined; band 200 to 5000 Hz: 170/157/30; without the factor: 28/164/165 (inconsistent with the paper's 181 pyramidal, 92 interneurons, 84 undetermined; the Supp. Fig. 6 legend says undetermined cells are broad spikes with short trough-to-peak), so the normalised form is adopted as an assumption. `lab_mean_waveform` exists for 0 of 357 PoS cells (20 of 42 sessions have the column), so that variant cannot be run.
- B11/C7: chunks now include a full waking chunk (waking starts mid-recording; verified for Mouse25-140130 and Mouse28-140312: chunk 11 holds 839 s of waking). The old first/last chunks were mostly sleep. LFP reads can be slow (one read took 89 s, another 0.8 s).
- B7/C5: all ADn targets for PoS to ADn and predicted-in-any-state counts are in the new cells 105/113, not yet run.
- B10: the text must say waking coherence with the decoded reference is about 0.5 by construction and that the null mean exceeds 0.05 in several cases (PoS SWS 0.29 to 0.32), with the correlation-distance median null 0.121 for PoS SWS.
- B12: hd-a and hd-b now run for fig3b, 5d, 5e, 6, 7; remove the "lab's flags only" deviation.
- C8: figure-only values are not in the supplied text; cannot be compared.
- HD disagreement with lab flags: ADn all sessions hd-a 28 cells, hd-b 31; both-structure sessions 17 and 20 (counts 177/190/178); PoS 39 and 34.

## 6. All user messages
- One user message: the workflow prompt described in section 1 (including the attribution reminder: if commits or PRs were ever made, end commit messages with `Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>` and PR descriptions with the Claude Code line; but the prompt says do not commit or push).
- No other user-role messages. System reminders during the run asked for faster/parallel commands, periodic updates, and optional task tracking.

## 7. Pending Tasks
1. Remove the lab-classes variant: in `edit_nb.py` cell 124 delete the `CLS["lab's later classes"]` line and the `print("values of the lab's classes:"...)` line (and the comment's mention); remove the `u["lab_class"]` line from `thhd.py`. Rebuild with `rebuild.sh`.
2. Read cell 85's summary line in `oA`; decide supfig5 under 96 readings (the criterion: the outcome is the one the readings share).
3. Dev-run the remaining cells, in parallel where memory allows: 124,126,129,132,135; 116,118,121; 65-defs+94 (coherence needs `ensembles`/`by_cells` from cell 65, or load oB.pkl); 105,107,110,113; 138; then 141 (needs 48,65,73,118,121 in one process). Record timings, check the total stays under 60 min, and look at the figures.
4. Decide final outcomes, `measured` values (first matching reading in the criterion's order, hd-a then hd-b), and `assumed` flags (fig7e-interneurons and claims resting on the waveform class or selection).
5. Write all texts from one source (a script holding, per claim, conclusion/notes, deviations, measured, outcome) into: notebook "How the test differs" lists, conclusions, cell 3's and other intro markdown, the Decoders/Prediction/Correlogram intros, summary table, differences, dataset findings and questions; `attempts/peyrache-2015-03.yaml` (outcomes, notes, deviations, findings text such as the split units and rate rule, any new `methods_unavailable` finding, for example on the wavelet of the waveform classes, at the end); README table, counts, runtime; `entry.yaml` runtime_minutes and description if needed.
6. Add the `verifications` round-1 block (35 results, `agrees: true`, verifier's outcome and reason in its own words, response), with a `reviewed` text that also answers the general problems and outputs C1 to C8.
7. Run `python tools/entry.py check entries/peyrache-2015`, then `python tools/entry.py all entries/peyrache-2015` (about 50 min, foreground, allowed timeout up to 7200000 ms), compare every conclusion with the executed copy, then build the handover (`python tools/entry.py handover entries/peyrache-2015`). Remove any `__pycache__` from the entry directory.
8. Final short report.

## 8. Current Work
I had just run the edited notebook cells on the cached dev state. Pair-based cells (`oA`) and decoder cells (`oB`) all ran without error; the connection cells (`oF`) ran up to the variant with the lab's later cell classes, which is empty for every PoS cell and broke the end of cell 126 and cells 132 and 135. I had told the user: "The lab's later cell classes are empty (`[]`) for every PoS cell, so there's no such variant to run. I'm dropping it." I was reading the `oA` and `oB` outputs. No final run, no text, no record changes yet.

## 9. Optional Next Step
Apply task 1 (drop the lab-classes variant in `edit_nb.py` and `thhd.py`, rebuild), read the supfig5 summary line in `oA`, then dev-run the remaining cell groups in parallel (124 to 135; 116 to 121; 94; 105 to 113; 138; 141). This continues directly from the user's request: "For each point in the report: fix what it found, or say why not. Add any output it asked for ... Re-run the entry with `python tools/entry.py all entries/peyrache-2015` and make every conclusion match the new numbers."

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4732b86b-e67a-4a3c-8551-6d9511b92a40.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent**

All the connection and correlogram cells now run without errors. Next I'm running the coherence, prediction and wavelet cells side by side while I read the finished output.

**Agent calls Bash**

```bash
cd $TMPDIR/dev; PY=~/work/encore-registry/encore-registry/executed/peyrache-2015/.venv/bin/python; export PYTHONDONTWRITEBYTECODE=1
grep -n "^" edit_nb.py | grep -n "cell(138\|138" | head
(timeout 2400 $PY runc.py oG 105,107,110,113 - oB.pkl > eG 2>&1 & timeout 2400 $PY runc.py oC 94 - oB.pkl > eC 2>&1 & timeout 2400 $PY runc.py oH 124,138 - oB.pkl > eH 2>&1 & wait); tail -n 3 eG; tail -n 3 eC; tail -n 3 eH; grep -n "#####\|Error\|since the" oG oC oH; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cat oE | cut -c1-420
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cat oF | cut -c1-420
```

```
138:138:clock("spike train prediction")'''
387:387:S[138]='''def _lfp(a):
oG:2:##### 22 (0 s)
oG:4:##### 24 (0 s)
oG:6:##### 105 (1337 s)
oG:8:[spike train prediction: 22.3 min since the start]
oG:10:##### 107 (0 s)
oG:56:##### 110 (0 s)
oG:74:##### 113 (0 s)
oC:2:##### 22 (0 s)
oC:4:##### 24 (0 s)
oC:6:##### 94 (0 s)
oC:12:NameError: name 'by_cells' is not defined
oH:2:##### 22 (0 s)
oH:4:##### 24 (0 s)
oH:6:##### 124 (196 s)
oH:23:[connections: 3.3 min since the start]
oH:25:##### 138 (0 s)
oH:35:NameError: name 'of' is not defined. Did you mean: 'os'?
oH:53:NameError: name 'of' is not defined
[... 2 more lines not kept]
```

```
<persisted-output>
Output too large (30.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4732b86b-e67a-4a3c-8551-6d9511b92a40/tool-results/bbeijlkgq.txt

Preview (first 2KB):
##### 22 (0 s)

##### 24 (0 s)

##### 48 (0 s)
hd-a | (a) any other maximum: {'ADn': 0.105, 'PoS': 0.17} | (b) with a trough between: {'ADn': 0.033, 'PoS': 0.102} | n {'ADn': 239, 'PoS': 88}
hd-b | (a) any other maximum: {'ADn': 0.137, 'PoS': 0.214} | (b) with a trough between: {'ADn': 0.062, 'PoS': 0.171} | n {'ADn': 256, 'PoS': 117}
lab | (a) any other maximum: {'ADn': 0.136, 'PoS': 0.27} | (b) with a trough between: {'ADn': 0.058, 'PoS': 0.189} | n {'ADn': 242, 'PoS': 111}
by animal (hd-b, a):
 mouse      Mouse12  Mouse17  Mouse20  Mouse24  Mouse25  Mouse28  Mouse32
structure                                                               
ADn           0.08     0.13     0.25     0.06     0.04     0.21     0.21
PoS            NaN      NaN      NaN     0.22     0.18     0.25      NaN

##### 54 (0 s)
HD set   rate    shanks  ADn-ADn  PoS-PoS  ADn-PoS
[... 25 more lines not kept]
```

```
<persisted-output>
Output too large (30.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4732b86b-e67a-4a3c-8551-6d9511b92a40/tool-results/brjjq52ja.txt

Preview (first 2KB):
##### 22 (0 s)

##### 24 (0 s)

##### 124 (185 s)
PoS cells by class (paper, reporting checklist: 11 + 170 = 181 pyramidal, 13 + 79 = 92 interneurons, so 84 of 357 undetermined):
               used  band 200-5000 Hz  no 1/sqrt(scale)
interneuron    158               157               164
pyramidal      170               170                28
undetermined    29                30               165
lab_mean_waveform: PoS cells that have one: 0 of 357 | sessions with the column: 20 of 42
used classes against duration and trough-to-peak, counts:
 t2p          (0.0, 0.2]  (0.2, 0.3]  (0.3, 0.42]  (0.42, 0.5]  (0.5, 0.6]  (0.6, 1.0]
duration                                                                             
(0.0, 0.6]           16          35            3            0           1           2
(0.6, 0.9]            0          67           35            6           3           3
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; sed -n '/##### 116/,$p' oE | cut -c1-330
```

```
##### 116 (265 s)
rates of units 18 and 20 of Mouse17-130129 (Hz): {18: {'rate_wake': 19.01, 'rate_SWS': 18.31, 'rate_REM': 21.11}, 20: {'rate_wake': 0.32, 'rate_SWS': 1.42, 'rate_REM': 0.63}} | the pair passes (rate-a): False and (rate-b): True
waking pairs (paper: 970 ADn HD cell pairs, Fig. 6b):
 HD set    rate  all shanks  different shanks  all within 970 +- 97
  hd-a no rule        1221               541                 False
  hd-a  rate-b        1183               515                 False
  hd-a  rate-a         888               360                  True
  hd-b no rule        1413               648                 False
  hd-b  rate-b        1364               613                 False
  hd-b  rate-a         994               416                  True
   lab no rule        1249               563                 False
   lab  rate-b        1209               537                 False
   lab  rate-a         904               374                  True
[jittered correlograms, fig6a: 4.4 min since the start]

##### 118 (35 s)
frequency of the largest average wavelet power in 80 to 250 Hz, pairs on different shanks:
 HD set   rate state  pairs  peak Hz  inside 80-250  in 117-176 five seeds leaving one pair out  split pair kept            its five seeds  same shank too
  hd-a rate-a  wake    360      154           True        True      [154]           152 to 154              154 [154, 154, 154, 154, 154]             250
  hd-a rate-a   SWS    360      158           True        True [158, 160]           158 to 160              158 [158, 160, 160, 158, 160]             250
[... 195 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; sed -n '/##### 126/,/##### 129/p' oF | awk 'NR<14||NR>66' | cut -c1-260; sed -n '/##### 129/,$p' oF | cut -c1-300
```

```
##### 126 (1 s)
up is ADn to PoS, down PoS to ADn; ok marks the four fractions (up, down, pyramidal up, pyramidal down) within 10% of the paper's:
          spikes baseline    rate ADn cells  pairs  up  down  up %  down %  pyr pairs  pyr up  pyr down  pyr up %  pyr down %  p half  p down rate   ok
whole recording     full  rate-a   all ADn   2903 187    20  6.44   0.689       1163      11         8     0.946       0.688   0.648        0.282 nnnn
whole recording     full  rate-a      hd-a   2225 168    17  7.55   0.764        904      11         7      1.22       0.774   0.481        0.127 nnnn
whole recording     full  rate-a      hd-b   2391 175    19  7.32   0.795        965      11         7      1.14       0.725   0.481        0.127 nnnn
whole recording     full  rate-a       lab   2249 172    15  7.65   0.667        919      11         6       1.2       0.653   0.332       0.0592 nnnn
whole recording     full  rate-b   all ADn   4427 196    21  4.43   0.474       1986      13         9     0.655       0.453   0.523        0.178 ynnn
whole recording     full  rate-b      hd-a   3338 173    17  5.18   0.509       1514      13         7     0.859       0.462   0.263       0.0339 nnnn
whole recording     full  rate-b      hd-b   3548 180    19  5.07   0.536       1604      13         7      0.81       0.436   0.263       0.0339 nnnn
whole recording     full  rate-b       lab   3350 177    15  5.28   0.448       1526      13         6     0.852       0.393   0.167       0.0111 nnnn
whole recording     full no rule   all ADn   4699 196    21  4.17   0.447       2067      13         9     0.629       0.435   0.523        0.178 ynnn
whole recording     full no rule      hd-a   3446 173    17  5.02   0.493       1551      13         7     0.838       0.451   0.263       0.0339 nnnn
ratio of up to down over all readings: 7.3 to 13.8
twice the pairs of ADn HD cells: {('hd-a', 'rate-b'): (6676, 3028), ('hd-a', 'no rule'): (6892, 3102), ('hd-b', 'rate-b'): (7096, 3208), ('h
[... 143 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; sed -n '/##### 107/,$p' oG | cut -c1-400; sed -n '/##### 138/,$p' oH | cut -c1-300; tail -n 25 oC; cat runc.py; nproc; free -g | head -2; sed -n '/^S\[105\]/,/^S\[107\]/p;/^S\[94\]/,/^S\[105\]/p;/^S\[138\]/,$p' edit_nb.py; cat rebuild.sh
```

```
<persisted-output>
Output too large (29.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4732b86b-e67a-4a3c-8551-6d9511b92a40/tool-results/bynij8j6m.txt

Preview (first 2KB):
##### 107 (0 s)
hd-a, assembly HD, wake: 68 of 70 PoS targets predicted; best-window information median 0.905 bits/spike (all targets), 0.924 (predicted); Wilcoxon p all 6.5e-13, predicted 7.6e-13
hd-a, assembly HD, SWS: 67 of 70 PoS targets predicted; best-window information median 0.751 bits/spike (all targets), 0.769 (predicted); Wilcoxon p all 4.3e-12, predicted 1.1e-12
hd-a, assembly HD, REM: 67 of 70 PoS targets predicted; best-window information median 0.683 bits/spike (all targets), 0.704 (predicted); Wilcoxon p all 4.0e-12, predicted 1.1e-12
   predicted in at least one state: 70 of 70 (paper: 86)
hd-b, assembly HD, wake: 92 of 94 PoS targets predicted; best-window information median 0.774 bits/spike (all targets), 0.783 (predicted); Wilcoxon p all 1.3e-16, predicted 8.1e-17
hd-b, assembly HD, SWS: 89 of 94 PoS targets predicted; best-window information median 0.667 bits/spike (all targets), 0.715 (predicted); Wilcoxon p all 6.1e-16, predicted 2.6e-16
hd-b, assembly HD, REM: 88 of 94 PoS targets predicted; best-window information median 0.610 bits/spike (all targets), 0.629 (predicted); Wilcoxon p all 9.4e-16, predicted 3.7e-16
   predicted in at least one state: 94 of 94 (paper: 86)
lab, assembly HD, wake: 84 of 86 PoS targets predicted; best-window information median 0.771 bits/spike (all targets), 0.784 (predicted); Wilcoxon p all 2.8e-15, predicted 1.7e-15
lab, assembly HD, SWS: 80 of 86 PoS targets predicted; best-window information median 0.644 bits/spike (all targets), 0.678 (predicted); Wilcoxon p all 1.5e-14, predicted 7.8e-15
lab, assembly HD, REM: 79 of 86 PoS targets predicted; best-window information median 0.599 bits/spike (all targets), 0.613 (predicted); Wilcoxon p all 4.9e-14, predicted 1.1e-14
   predicted in 
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; F=~/.claude/projects/-home-runner-work-encore-registry-encore-registry/4732b86b-e67a-4a3c-8551-6d9511b92a40/tool-results/bynij8j6m.txt; sed -n '14,270p' $F | cut -c1-330 | head -c 24000
```

```
hd-a, assembly HD+intercept, wake: 70 of 70 PoS targets predicted; best-window information median 1.022 bits/spike (all targets), 1.022 (predicted); Wilcoxon p all 3.6e-13, predicted 3.6e-13
hd-a, assembly HD+intercept, SWS: 69 of 70 PoS targets predicted; best-window information median 0.989 bits/spike (all targets), 1.048 (predicted); Wilcoxon p all 4.2e-13, predicted 5.2e-13
hd-a, assembly HD+intercept, REM: 67 of 70 PoS targets predicted; best-window information median 0.763 bits/spike (all targets), 0.830 (predicted); Wilcoxon p all 5.9e-11, predicted 1.1e-12
   predicted in at least one state: 70 of 70 (paper: 86)
hd-b, assembly HD+intercept, wake: 94 of 94 PoS targets predicted; best-window information median 0.854 bits/spike (all targets), 0.854 (predicted); Wilcoxon p all 3.8e-17, predicted 3.8e-17
hd-b, assembly HD+intercept, SWS: 93 of 94 PoS targets predicted; best-window information median 0.828 bits/spike (all targets), 0.828 (predicted); Wilcoxon p all 3.9e-17, predicted 5.6e-17
hd-b, assembly HD+intercept, REM: 89 of 94 PoS targets predicted; best-window information median 0.673 bits/spike (all targets), 0.695 (predicted); Wilcoxon p all 1.1e-14, predicted 2.6e-16
   predicted in at least one state: 94 of 94 (paper: 86)
lab, assembly HD+intercept, wake: 86 of 86 PoS targets predicted; best-window information median 0.875 bits/spike (all targets), 0.875 (predicted); Wilcoxon p all 8.0e-16, predicted 8.0e-16
lab, assembly HD+intercept, SWS: 85 of 86 PoS targets predicted; best-window information median 0.821 bits/spike (all targets), 0.821 (predicted); Wilcoxon p all 1.1e-15, predicted 1.2e-15
lab, assembly HD+intercept, REM: 82 of 86 PoS targets predicted; best-window information median 0.646 bits/spike (all targets), 0.678 (predicted); Wilcoxon p all 1.9e-13, predicted 3.7e-15
   predicted in at least one state: 86 of 86 (paper: 86)
hd-a, assembly all cells, wake: 68 of 70 PoS targets predicted; best-window information median 0.912 bits/spike (all ta
[... 237 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; F=~/.claude/projects/-home-runner-work-encore-registry-encore-registry/4732b86b-e67a-4a3c-8551-6d9511b92a40/tool-results/bynij8j6m.txt; sed -n '14,900p' $F | cut -c1-330 | tail -c +24000; $HOME/work/encore-registry/encore-registry/executed/peyrache-2015/.venv/bin/python -I - <<'E'
import json,os
nb=json.load(open(os.path.expanduser('~/work/encore-registry/encore-registry/entries/peyrache-2015/reproduce_peyrache_2015.ipynb')))
for i in (13,14,65,116,121): print('=====',i); print(''.join(nb['cells'][i]['source'])[:6000])
E
```

```
se, float_format=lambda v: f"{v:.2g}"))
w = power7(STATES).power.unstack().dropna()
print(f"by animal ({MAIN}, dB above jitter):", (10 * np.log10(w.spike / w.jitter)).groupby(w.index.get_level_values(0).str[:7]).median().round(1).to_dict())
fig, axs = plt.subplots(1, 2, figsize=(8, 3))
g = power7(STATES).reset_index()
for kind, col in (("spike", BLUE), ("jitter", ORANGE), ("random", AQUA)):
    q = g[g.kind == kind]
    raw = np.stack([a / n for a, n in zip(q.raw, q.n)])
    axs[0].plot(LAG, np.mean([a / n for a, n in zip(q.band, q.n)], 0), color=col, label=kind)
    P = np.abs(np.fft.rfft((raw - raw.mean(1, keepdims=True)) * np.hanning(len(LAG)), 256, axis=1)) ** 2
    axs[1].plot(np.fft.rfftfreq(256, 1 / H.LFP_HZ)[5:], 10 * np.log10(P.mean(0))[5:], color=col, label=kind)
axs[0].set(xlabel="time from spike (ms)", ylabel="80 to 250 Hz LFP (uV)"); axs[1].set(xlabel="frequency (Hz)", ylabel="power of the average (dB)", xlim=(0, 625)); axs[0].legend(); plt.tight_layout(); plt.show()
clock("PoS LFP")'''
VAR='''rows = []
for name, h in itertools.product(SAMPLES, ("hd-a", "hd-b", "lab")):
    A = CELLS[(CELLS.structure == "ADn") & CELLS.session.isin(SAMPLES[name]) & CELLS[H.HD_SETS[h][0]]]
    B = CELLS[(CELLS.structure == "PoS") & CELLS[H.HD_SETS[h][0]]]
    n, pk = A.groupby("session").size(), H.HD_SETS[h][2]
    p = lambda t="ADn-ADn", r="rate-a", s=False: pairs(h, r, t, sleep=s, sample=name)
    q, a3 = p(s=True), {r: [mannwhitneyu(*(p(t, r).query("offset < 60")["r_" + st].dropna() for t in ("ADn-ADn", "PoS-PoS"))).pvalue for st in STATES] for r in ("rate-a", "rate-b")}
[... 119 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; PY=~/work/encore-registry/encore-registry/executed/peyrache-2015/.venv/bin/python; export PYTHONDONTWRITEBYTECODE=1
python3 - <<'E'
s=open('runc.py').read()
s=s.replace("        try:\n","        if i in (94,138) and 'of' not in G: exec(src[65].split('def _speeds')[0]+'\\n'+[l for l in src[105].split('\\n') if l.startswith('of =')][0],G)\n        try:\n",1)
open('runc.py','w').write(s)
E
(timeout 3000 $PY runc.py oC 94 - oB.pkl > eC 2>&1 & timeout 3000 $PY runc.py oH 138 - > eH 2>&1 & wait); cut -c1-300 oH; date -u
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; wc attempts/peyrache-2015-03.yaml claims/peyrache-2015.yaml transcripts/peyrache-2015/verifier-1-report.md entries/peyrache-2015/README.md; sed -n 1,260p attempts/peyrache-2015-03.yaml
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; sed -n 260,900p attempts/peyrache-2015-03.yaml
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; cat transcripts/peyrache-2015/verifier-1-report.md
```

```
##### 22 (0 s)

##### 24 (0 s)

##### 138 (663 s)
sessions with PoS LFP: 20 of 21 (missing: ['Mouse28-140314'] ) | storage chunks of 14 min read, the waking one and the session's number: {'24-131213': ([0, 3, 9], 0, 12), '24-131216': ([6, 8, 18], 8, 25), '24-131217': ([5, 8, 15], 8, 21), '24-131218': ([6, 9, 18], 9, 24), '25-140123': ([6, 8, 18], 8
ADn HD cell spikes in the chunks read, by state: {'REM': 85443, 'SWS': 697477, 'wake': 1093539} | sessions with waking spikes: 20
80 to 250 Hz power of the spike-triggered PoS LFP:
 HD set      state  seed control  cells  dB above control  cells above sessions above  Wilcoxon p
  hd-a all states     0  jitter    162               9.1          148       20 of 20     1.4e-25
  hd-a all states     0  random    162               9.5          143       20 of 20     3.5e-25
  hd-a all states  1000  jitter    162               9.2          148       19 of 20     2.7e-26
  hd-a all states  1000  random    162                10          144       19 of 20     6.7e-26
  hd-a all states  2000  jitter    162               9.8          149       20 of 20     2.8e-26
  hd-a all states  2000  random    162               9.3          149       20 of 20     1.1e-25
  hd-a all states  3000  jitter    162               9.8          149       20 of 20     2.8e-26
  hd-a all states  3000  random    162               9.8          147       20 of 20     1.6e-26
  hd-a all states  4000  jitter    162               8.4          144       20 of 20     1.6e-25
  hd-a all states  4000  random    162               8.6          150       20 of 20     4.9e-26
  hd-a       wake     0  jitter    161               8.1          143       19 of 20     1.2e-24
[... 41 more lines not kept]
```

```
<persisted-output>
Output too large (40KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4732b86b-e67a-4a3c-8551-6d9511b92a40/tool-results/b2mrrmjk9.txt

Preview (first 2KB):
    same model without a numerical average.
  - About 14% of ADn and 25% of PoS fits end at the limit of the speed grid in at least one state. They
    are kept, since medians are used; without them the ratios are 12.23 and 5.93.
- claim: fig2e-decoded-speed
  outcome: partially_reproduced
  notebook: reproduce_peyrache_2015.ipynb
  output: claim:fig2e-decoded-speed
  measured: 5.28
  notes: The decoded signal turns faster in SWS than in waking in 27 of 29 ensembles, by a median factor
    of 5.28 (step (b), decoded waking speed, both structures), and in no reading is the factor within
    9 to 11 (the largest is 6.37). The REM to waking ratio is 0.70 in that reading, and 0.83 to 0.84 in
    PoS alone, inside the band of 0.67 to 1.5; in ADn alone it is 0.59 to 0.61, just outside. So one of
    the two parts holds. Against the actual head direction of the LEDs (w-b) the REM ratio is 0.15 to
    0.54.
  deviations:
  - The thalamic sample is the 29 sessions whose counts give Supplementary Table 1 (finding-selection),
[... 15 more lines not kept]
```

```
891   8442  54815 attempts/peyrache-2015-03.yaml
  1266  11017  69729 claims/peyrache-2015.yaml
   120   2038  12420 transcripts/peyrache-2015/verifier-1-report.md
    65    488   3448 entries/peyrache-2015/README.md
  2342  21985 140412 total
schema_version: 3
id: peyrache-2015-03
datasets:
- archive: dandi
  id: '000056'
  version: 0.261106.1949
  doi: 10.48324/dandi.000056/0.261106.1949
  relation: primary
- archive: crcns
  id: th-1
  version: unversioned
  doi: 10.6080/K0G15XS1
  relation: primary
paper: doi:10.1038/nn.3968
date: 2026-12-28
[... 245 more lines not kept]
```

```
**Verifier report, round 1: doi:10.1038/nn.3968**

I decided outcomes from the printed outputs. "Lab" means the stored `is_hd_cell` flags. hd-a and hd-b are the criterion's two fit readings.

## A. Outcomes

Tally over the 35 claims: 23 reproduced, 7 partially reproduced, 5 not reproduced, 0 blocked.

| Claim | My outcome | Reason |
|---|---|---|
| recording-sample | reproduced | 7 mice, 42 sessions, 21 with both structures, 3 mice with both (cell 24, reading a). |
| supptable1-per-animal | reproduced | hd-b gets 8 of 10 HD counts within 10%, exactly the threshold; hd-a gets 7. The lab flags' 10 of 10 is not independent (B1, B2). |
| hd-cell-fraction | reproduced | hd-b: 256/721, 117/357, session mean 0.439, PoS 0.328, all within tolerance. The session selection is fitted (B2). |
| hd-fraction-hd-shanks | reproduced | 0.687 (lab), 0.676 (hd-a) and 0.738 (hd-b), against 0.71 ± 0.071. |
| ensemble-sizes | reproduced, lab flags only | 8.34 ± 5.07 and 5.29 ± 2.83. Under hd-a the PoS mean is 4.19 and under hd-b 5.57, both outside 4.5–5.5. |
| sleep-duration | reproduced | 5.005 ± 0.943 h under reading (a). |
| adn-pos-peak-rate | reproduced | Median ratio 3.02, p = 2.2e-14. |
| adn-pos-hd-information | reproduced | Means 1.404 and 1.050 bits/spike, p = 4e-8. |
| supfig2a-unimodality | not_reproduced | The closest reading gives 13.6% and 27.0%, against 10.8–13.2% and 28.8–35.2%. No reading puts either fraction in range. |
| fig2a-rates-preserved | reproduced | Lab r = 0.79–0.93 throughout. The hd-a and hd-b PoS values (0.61–0.70) pass only the 0.5 threshold. |
[... 100 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cut -c1-330 oC; cat eC | tail -n 3; grep -n "def pmap" -A22 ~/work/encore-registry/encore-registry/entries/peyrache-2015/thhd.py; grep -n "def triggered_lfp" -A75 ~/work/encore-registry/encore-registry/entries/peyrache-2015/thhd.py
```

```
##### 22 (0 s)

##### 24 (0 s)

##### 94 (330 s)
Traceback (most recent call last):
  File "/tmp/claude-1001/dev/runc.py", line 29, in _main
    with contextlib.redirect_stdout(b): exec(s,G)
                                        ~~~~^^^^^
  File "<string>", line 12, in <module>
  File "<string>", line 9, in coh
KeyError: 1000
92:def pmap(fn, items, workers=4):
93-    """Map over items in forked processes, which share the loaded data."""
94-    items = list(items)
95-    with mp.get_context("fork").Pool(workers) as pool:
96-        return pool.map(fn, items, chunksize=1)
97-
98-
99-# ---------------------------------------------------------------- loading
[... 92 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; sed -n 260,560p attempts/peyrache-2015-03.yaml | grep -v "^  - The thalamic\|DANDI files (\`is_hd" | cut -c1-400 | head -c 29000
```

```
same model without a numerical average.
  - About 14% of ADn and 25% of PoS fits end at the limit of the speed grid in at least one state. They
    are kept, since medians are used; without them the ratios are 12.23 and 5.93.
- claim: fig2e-decoded-speed
  outcome: partially_reproduced
  notebook: reproduce_peyrache_2015.ipynb
  output: claim:fig2e-decoded-speed
  measured: 5.28
  notes: The decoded signal turns faster in SWS than in waking in 27 of 29 ensembles, by a median factor
    of 5.28 (step (b), decoded waking speed, both structures), and in no reading is the factor within
    9 to 11 (the largest is 6.37). The REM to waking ratio is 0.70 in that reading, and 0.83 to 0.84 in
    PoS alone, inside the band of 0.67 to 1.5; in ADn alone it is 0.59 to 0.61, just outside. So one of
    the two parts holds. Against the actual head direction of the LEDs (w-b) the REM ratio is 0.15 to
    0.54.
  deviations:
    since the files do not say which were kept. The Methods read "we discarded from analysis sessions
    separated by less than three days during which the thalamic probe was not moved" (Methods, Head direction
    cells).
    as the first reading, because they give the paper's 242 and 111 cells exactly. The criterion's readings
    (hd-a) and (hd-b) are shown beside them.
[... 258 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; sed -n 560,740p attempts/peyrache-2015-03.yaml | head -c 29500
```

```
notes: With assemblies and targets of HD cells, best-window information is above 0 in waking (median
    0.771 bits per spike, p = 2.8e-15), SWS (0.644, p = 1.5e-14) and REM (0.599, p = 4.9e-14), and 85
    of 86 PoS cells are predicted in at least one state. Assemblies of all ADn cells give the same. With
    one fixed window of 126 ms, so that no best window is chosen, 90 to 95% of targets are above 0 with
    p below 1e-11. Over all 279 PoS cells as targets the REM effect is weak (p = 4.8e-03).
  deviations:
  - Run on the lab's stored HD flags only (242 and 111 cells, the paper's numbers), not on (hd-a) and
    (hd-b), to keep the notebook within its time limit.
  - Brain states are the paper's scoring from DANDI or, for three sessions, from th-1. For Mouse28-140314
    only the lab's later buzcode scoring is public, and it is used inside the sleep epochs. Mouse32-140820
    has no scoring and enters waking analyses only.
  - The weights are fitted by Newton steps and not by the derivative-free search of the Methods. The training
    likelihood is concave for the criterion's link, so both reach the same maximum. The weights of each
    training set are one Newton step from those of the whole epoch.
- claim: fig5e-readout-windows
  outcome: partially_reproduced
  notebook: reproduce_peyrache_2015.ipynb
  output: claim:fig5e-readout-windows
  measured:
  - 178
[... 161 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; sed -n 740,891p attempts/peyrache-2015-03.yaml | head -c 29500
```

```
- Run on the lab's stored HD flags only (242 and 111 cells, the paper's numbers), not on (hd-a) and
    (hd-b), to keep the notebook within its time limit.
  assumed: true
- claim: fig7e-interneurons-no-difference
  outcome: not_reproduced
  notebook: reproduce_peyrache_2015.ipynb
  output: claim:fig7e-interneurons-no-difference
  measured:
  - 41
  - 117
  notes: By the paper's test driven interneurons do carry more information than the others (0.015 against
    0.006 bits per spike, difference +0.009, p = 0.0316, 41 and 117 cells). The effect is small in absolute
    terms. Spikes of the scored states give p = 0.0425. Only the jittered baseline, a variant, gives p
    above 0.05 (0.0897). The paper has 13 driven and 79 other interneurons, so this sample is larger.
  deviations:
  - Run on the lab's stored HD flags only (242 and 111 cells, the paper's numbers), not on (hd-a) and
    (hd-b), to keep the notebook within its time limit.
  - The Methods do not say which spikes enter the cross-correlograms. The whole recording is used first,
    and spikes in scored waking, SWS and REM are shown as a variant.
  - The waveform rule gives 158 interneurons, against 92 in the reporting checklist.
[... 132 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; PY=~/work/encore-registry/encore-registry/executed/peyrache-2015/.venv/bin/python; export PYTHONDONTWRITEBYTECODE=1
python3 - <<'E'
s=open('edit_nb.py').read()
a="first = {key(e): e for e in items}"; assert s.count(a)==1
s=s.replace(a,"first = {key(e): e for e in items[::-1]}")
a="for n, k in enumerate(BOTH)]) if r]"; assert s.count(a)==1
s=s.replace(a,"for n, k in enumerate(BOTH)], workers=8) if r]          # mostly waiting for the network")
open('edit_nb.py','w').write(s)
E
. ./rebuild.sh; PY=~/work/encore-registry/encore-registry/executed/peyrache-2015/.venv/bin/python
(timeout 3000 $PY runc.py oC 94 - oB.pkl > eC 2>&1 & timeout 3000 $PY runc.py oH 138 - > eH 2>&1 & wait); grep "####" oH; cut -c1-300 oC; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; python3 - <<'E'
import json,os
nb=json.load(open('orig.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']=='markdown' and i<62: print(f'=====[{i}]'); print(''.join(c['source']))
E
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; python3 - <<'E'
import json,os
nb=json.load(open('orig.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']=='markdown' and 62<=i<104: print(f'=====[{i}]'); print(''.join(c['source']))
E
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; python3 - <<'E'
import json,os
nb=json.load(open('orig.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']=='markdown' and i>=104: print(f'=====[{i}]'); print(''.join(c['source']))
E
cat ~/work/encore-registry/encore-registry/entries/peyrache-2015/README.md ~/work/encore-registry/encore-registry/entries/peyrache-2015/entry.yaml
```

```
ok 143
[118, 135, 141]
##### 22 (0 s)
##### 24 (0 s)
##### 138 (632 s)

##### 22 (0 s)

##### 24 (0 s)

##### 94 (432 s)
hd-b: coherence, median over ensembles (mean and median over time bins, at the decoder's window; then the median by window):
 structure state distance reference  n  mean  median  lowest ensemble  five seeds  50 ms  100 ms  300 ms  1000 ms
      ADn  wake   euclid   decoded 21 0.501   0.501            0.499 0.501-0.501  0.502   0.500   0.501    0.501
      ADn  wake   euclid    actual 21 0.771   0.855            0.703 0.855-0.855  0.799   0.819   0.855    0.861
      ADn  wake   euclid    random 21 0.964   0.981            0.926 0.981-0.981  0.971   0.976   0.981    0.977
      ADn  wake   euclid      null 21 0.036   0.000            0.000 0.000-0.000  0.000   0.000   0.000    0.000
      ADn  wake     corr   decoded 21 0.501   0.501            0.500 0.501-0.502  0.503   0.501   0.501    0.501
      ADn  wake     corr    actual 21 0.746   0.819            0.681 0.819-0.819  0.741   0.764   0.819    0.830
      ADn  wake     corr    random 21 0.958   0.976            0.844 0.976-0.976  0.955   0.962   0.976    0.971
[... 97 more lines not kept]
```

```
=====[0]
# Internally organized mechanisms of the head direction sense (Peyrache et al. 2015)

Tests the findings of Peyrache, Lacroix, Petersen and Buzsaki (2015), Nature Neuroscience 18, 569-575,
[doi:10.1038/nn.3968](https://doi.org/10.1038/nn.3968), on the two public copies of its recordings.

- Data. [DANDI:000056](https://dandiarchive.org/dandiset/000056/0.261106.1949) at version 0.261106.1949 and
[CRCNS:th-1](https://doi.org/10.6080/K0G15XS1), which has no versions.
- Why this version. The paper cites no version of the dandiset, which was made after it, so the newest published
version is used. CRCNS:th-1 is pinned by the MD5 sums of the files read, printed in the data check.
- What comes from where. Spikes, units, waveforms, LFP and epochs are from DANDI. Head direction and the sleep
scoring are from DANDI where a file has them and from th-1 where it does not.
- Text the claims were written from. The NIH author manuscript (PMC4376557) with its supplementary figures,
Supplementary Table 1 and the reporting checklist. Claims, expected values and criteria are in
`claims/peyrache-2015.yaml`. Letters such as (hd-a) or (rate-b) name the readings listed there.

All 35 claims are tested and none is blocked.

| Claim | Status |
|---|---|
[... 353 more lines not kept]
```

```
=====[63]
**Result: Reproduced.** The median REM to waking ratio is 0.983 in ADn and 1.18 in PoS pairs (lab, rate-a, both directions), within
0.67 to 1.5, and between 0.929 and 1.18 in every reading that averages both turning directions. The Wilcoxon
test finds no shift (p = 0.308 and 0.236). Quartiles are 0.56 to 1.54 and 0.44 to 3.49. The signed reading
exceeds the band in PoS in some variants (up to 2.02).
=====[64]
## Decoders

Bayesian and linear decoders for every ensemble of at least 6 HD cells.
=====[66]
### fig2e-decoded-speed

> The angular speed of the Bayesian decoded HD signal is about tenfold faster in SWS than in waking, and similar
> in REM and waking.

Source. Results, paragraph 3; Figure 2e legend (top histograms).

Quote. "The angular velocity of the internal HD signal, either estimated by a Bayesian decoder or from the temporal profile of pairwise cross-correlograms ... was approximately tenfold faster during SWS than during waking ... Angular velocity of the internal HD signal was similar during waking and REM"

How the test differs from the paper, and what is assumed:
[... 316 more lines not kept]
```

```
=====[104]
## Prediction of spike trains from the other structure

The information at each readout window, for four choices of assembly and target.
=====[106]
### fig5d-adn-predicts-pos-reliably

> ADn assemblies predict PoS spike trains reliably in all brain states.

Source. Results, paragraph 6; Figure 5d,e.

Quote. "ADn assemblies predicted PoS spike trains reliably in all brain states ( Fig. 5d,e ; p < 10 –10 in all brain states, Wilcoxon’s signed rank test, n = 86)"

How the test differs from the paper, and what is assumed:

- Run on the lab's stored HD flags only (242 and 111 cells, the paper's numbers), not on (hd-a) and (hd-b), to
  keep the notebook within its time limit.
- Brain states are the paper's scoring from DANDI or, for three sessions, from th-1. For Mouse28-140314 only the
  lab's later buzcode scoring is public, and it is used inside the sleep epochs. Mouse32-140820 has no scoring
  and enters waking analyses only.
[... 449 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; PY=~/work/encore-registry/encore-registry/executed/peyrache-2015/.venv/bin/python; export PYTHONDONTWRITEBYTECODE=1
cat > prof.py <<'E'
import sys,os,pickle,time,numpy as np
os.environ["OPENBLAS_NUM_THREADS"]="1"
sys.path.insert(0,'entries/peyrache-2015')
import thhd as H
st=pickle.load(open('state.pkl','rb'))
for k in sys.argv[1:]:
    t=time.time(); f=H.open_nwb(st['URLS'][k]); g=f["processing/ecephys/LFP/lfp"]; d=g["data"]; t1=time.time(); c=time.process_time()
    N=d.chunks[0]; x=d[N:2*N,:1]; t2=time.time(); c2=time.process_time()
    x=d[3*N:4*N,:1]; t3=time.time(); c3=time.process_time()
    print(k,d.shape,d.chunks,d.dtype,d.compression,'open %.1f chunk %.1f (cpu %.1f) chunk %.1f (cpu %.1f)'%(t1-t,t2-t1,c2-c,t3-t2,c3-c2), d.id.get_chunk_info(1).size/1e6,'MB',flush=True)
C=st['CELLS']; k=sys.argv[1]
t=time.time(); c=time.process_time(); H.triggered_lfp((st['DATA'][k],st['URLS'][k],C[(C.session==k)&(C.structure=="ADn")&C.hd_b].unit.values,1,(0,1000,2000,3000,4000))); print('full',time.time()-t,time.process_time()-c)
E
timeout 600 $PY prof.py Mouse28-140313 Mouse24-131216 Mouse25-140130; date -u
```

```
Mouse28-140313 (35344500, 96) (1048576, 16) int16 gzip open 0.7 chunk 0.8 (cpu 0.3) chunk 0.7 (cpu 0.3) 24.321255 MB
Mouse24-131216 (27065875, 64) (1048576, 16) int16 gzip open 0.7 chunk 0.8 (cpu 0.3) chunk 0.7 (cpu 0.3) 26.305434 MB
Mouse25-140130 (29348000, 64) (1048576, 16) int16 gzip open 0.7 chunk 0.7 (cpu 0.3) chunk 0.6 (cpu 0.3) 25.491781 MB
full 381.56035113334656 4.275645858
Tue Dec 29 02:36:45 UTC 2026
Shell cwd was reset to
```

**Agent**

A chunk normally reads in 0.7 s, but this session waited over 6 minutes on 4 s of CPU, so some read is stalling. I'm looking for which one.

**Agent calls Bash**

```bash
cd $TMPDIR/dev; PY=~/work/encore-registry/encore-registry/executed/peyrache-2015/.venv/bin/python; export PYTHONDONTWRITEBYTECODE=1
$PY - <<'E'
import remfile,inspect
p=inspect.getsourcefile(remfile.File); print(p); print(open(p).read()[:14000])
E
cat > prof2.py <<'E'
import sys,time,threading,faulthandler
sys.path.insert(0,'entries/peyrache-2015')
import thhd as H,numpy as np,requests
import remfile.RemFile as R
o=requests.get
u=H.asset_urls(); k=sys.argv[1]
f=H.open_nwb(u[k]); T=time.time
def tm(n,fn):
    t=T(); r=fn(); print(k,n,round(T()-t,1),flush=True); return r
g=f["processing/ecephys/LFP/lfp"]; e=f["general/extracellular_ephys/electrodes"]
el=tm('elec idx',lambda:g["electrodes"][:]); loc=tm('loc',lambda:H._text(e["location"][:])[el]); print(list(e))
d=g["data"]; N=d.chunks[0]; c=np.flatnonzero(loc=="Postsubiculum"); print(c.min(),c.max())
faulthandler.dump_traceback_later(40,repeat=True)
for q in (6,8,18): tm('multi',lambda:d[q*N:(q+1)*N,c.min():c.max()+1].shape)
faulthandler.cancel_dump_traceback_later()
E
(timeout 200 $PY prof2.py Mouse28-140313 & timeout 200 $PY prof2.py Mouse25-140130 & wait) 2>&1 | cut -c1-200 | head -80
```

```
executed/peyrache-2015/.venv/lib/python3.13/site-packages/remfile/RemFile.py
from typing import Union, Any, Tuple
import io
import time
import warnings
from concurrent.futures import ThreadPoolExecutor
import requests
from .DiskCache import DiskCache
from .request_watermark import request_headers, request_url

default_min_chunk_size = 100 * 1024
default_max_cache_size = 1e9
default_chunk_increment_factor = 1.7
default_bytes_per_thread = 4 * 1024 * 1024
default_max_threads = 1
# (connect, read) timeouts in seconds of each HTTP request, so that a stalled
# connection fails (and is retried) instead of hanging forever.
default_timeout = (30, 60)


[... 303 more lines not kept]
```

**Agent**

Normal reads take 1.5 to 3 s, so these are occasional stalled connections. `remfile` waits its default 60 s before each retry. A shorter timeout should fix that; I'll check its retry limits first.

**Agent calls Bash**

```bash
cd $TMPDIR/dev; PY=~/work/encore-registry/encore-registry/executed/peyrache-2015/.venv/bin/python; export PYTHONDONTWRITEBYTECODE=1
grep -n "def _get_bytes" -A95 ~/work/encore-registry/encore-registry/executed/peyrache-2015/.venv/lib/python3.13/site-packages/remfile/RemFile.py | grep -n "retr\|sleep\|except\|timeout\|raise" 
python3 - <<'E'
import os
p=os.path.expanduser('~/work/encore-registry/encore-registry/entries/peyrache-2015/thhd.py'); s=open(p).read()
a='    return h5py.File(remfile.File(url), "r")'; assert s.count(a)==1
s=s.replace(a,'    # a stalled connection is given up after 15 s and tried again (the default waits 60 s each time)\n    return h5py.File(remfile.File(url, timeout=(10, 15)), "r")'); open(p,'w').write(s)
E
timeout 1500 $PY runc.py oH2 138 - > eH2 2>&1; tail -3 eH2; grep "###\|^by\|^ADn" oH2; diff <(grep -v "###\|since" oH) <(grep -v "###\|since" oH2) && echo same; date -u
```

```
10:419-    timeout=default_timeout,
21:430-        timeout: The timeout of each request (see RemFile).
30:439-    def fetch_bytes(range_start: int, range_end: int, num_retries: int, verbose: bool):
36:445-            num_retries (int): The number of retries.
41:450-        for try_num in range(num_retries + 1):
55:464-                        actual_url, headers=headers, timeout=timeout
59:468-                        actual_url, headers=headers, timeout=timeout
62:471-                # requests does not raise on 4xx/5xx, so without these checks an
70:479-                        raise _PermanentHTTPError(
74:483-                    raise Exception(
86:495-                    raise Exception(
93:502-            except _PermanentHTTPError:
94:503-                # Not retryable -- fail immediately rather than backing off.
95:504-                raise
96:505-            except Exception as e:
##### 22 (0 s)
##### 24 (0 s)
##### 138 (404 s)
ADn HD cell spikes in the chunks read, by state: {'REM': 85443, 'SWS': 697477, 'wake': 1093539} | sessions with waking spikes: 20
by animal (hd-b, dB above jitter): {'Mouse24': 9.0, 'Mouse25': 8.3, 'Mouse28': 10.5}
[... 3 more lines not kept]
```

**Agent**

Results are identical, but it still takes 404 s with almost no CPU use. So timeouts aren't the whole story. I'll dump stack traces while one session runs.

**Agent calls Bash**

```bash
cd $TMPDIR/dev; PY=~/work/encore-registry/encore-registry/executed/peyrache-2015/.venv/bin/python; export PYTHONDONTWRITEBYTECODE=1
cat > prof3.py <<'E'
import sys,os,pickle,time,faulthandler
os.environ["OPENBLAS_NUM_THREADS"]="1"
sys.path.insert(0,'entries/peyrache-2015')
import thhd as H, remfile.RemFile as R
st=pickle.load(open('state.pkl','rb')); C=st['CELLS']
o=R._get_bytes
def gb(s,u,a,b,**k):
    t=time.time(); x=o(s,u,a,b,**{**k,'verbose':True}); 
    if time.time()-t>1: print('   req %.1f MB at %.0f MB: %.1f s'%((b-a)/1e6,a/1e6,time.time()-t),flush=True)
    return x
R._get_bytes=gb
faulthandler.dump_traceback_later(25,repeat=True)
for k in sys.argv[1:]:
    t=time.time(); c=time.process_time(); H.triggered_lfp((st['DATA'][k],st['URLS'][k],C[(C.session==k)&(C.structure=="ADn")&C.hd_b].unit.values,1,(0,1000,2000,3000,4000))); print(k,'full',round(time.time()-t,1),round(time.process_time()-c,1),flush=True)
E
timeout 240 $PY prof3.py Mouse28-140313 Mouse24-131216 Mouse25-140130 2>&1 | grep -v "Loading bytes" | cut -c1-170 | head -90
```

```
Mouse28-140313 full 6.3 3.0
Mouse24-131216 full 3.3 1.1
Mouse25-140130 full 4.2 1.8
Shell cwd was reset to
```

**Agent**

Here each session takes 3 to 6 s, so the stall is intermittent. I'll log every slow request in the full pool run.

**Agent calls Bash**

```bash
cd $TMPDIR/dev; PY=~/work/encore-registry/encore-registry/executed/peyrache-2015/.venv/bin/python; export PYTHONDONTWRITEBYTECODE=1
cat > prof4.py <<'E'
import sys,os,pickle,time
os.environ["OPENBLAS_NUM_THREADS"]="1"
sys.path.insert(0,'entries/peyrache-2015')
import thhd as H, remfile.RemFile as R, requests
st=pickle.load(open('state.pkl','rb')); C=st['CELLS']; W=int(sys.argv[1])
o=R._get_bytes
def gb(s,u,a,b,**k):
    t=time.time(); x=o(s,u,a,b,**k); d=time.time()-t
    if d>4: print('   req %s %.1f MB: %.1f s'%(CUR[0],(b-a)/1e6,d),flush=True)
    return x
R._get_bytes=gb; CUR=['']
def f(k):
    CUR[0]=k; t=time.time(); c=time.process_time(); H.triggered_lfp((st['DATA'][k],st['URLS'][k],C[(C.session==k)&(C.structure=="ADn")&C.hd_b].unit.values,1,(0,))); print(k,round(time.time()-t,1),round(time.process_time()-c,1),flush=True)
B=sorted(set(C[C.structure=="PoS"].session)&set(C[C.structure=="ADn"].session)); t=time.time()
H.pmap(f,B,workers=W); print('all',round(time.time()-t,1))
E
timeout 500 $PY prof4.py 8 2>&1 | cut -c1-170 | head -90
```

```
Exit code 143
Terminated                 timeout 500 $PY prof4.py 8 2>&1 | cut -c1-170 | head -90
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; PY=~/work/encore-registry/encore-registry/executed/peyrache-2015/.venv/bin/python; export PYTHONDONTWRITEBYTECODE=1
sed -i 's/^def f(k):/import faulthandler\ndef f(k):\n    faulthandler.dump_traceback_later(20,repeat=True)/; s/round(time.process_time()-c,1),flush=True)/round(time.process_time()-c,1),flush=True); faulthandler.cancel_dump_traceback_later()/' prof4.py
timeout 75 $PY prof4.py 8 > p4 2>&1; grep -v File p4 | head -40; grep -A9 "most recent" p4 | cut -c1-150 | head -40
```

```
Mouse24-131218 4.4 1.6
Mouse24-131217 4.6 1.7
Mouse24-131216 4.8 1.7
Mouse24-131213 4.8 2.2
Mouse25-140123 5.0 2.2
Mouse25-140129 5.2 2.1
Mouse25-140128 5.5 2.2
Mouse25-140124 5.5 2.2
Mouse25-140204 3.3 1.3
Mouse25-140205 3.6 1.4
Mouse25-140130 4.2 1.9
Mouse25-140131 4.1 1.8
Mouse28-140314 0.6 0.0
Mouse25-140203 4.8 2.1
Mouse28-140311 4.5 1.7
Mouse28-140312 6.2 3.0
Mouse28-140313 6.0 2.7
Mouse28-140317 6.2 2.7
Mouse28-140318 6.2 2.7
Timeout (0:00:20)!
[... 58 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; PY=~/work/encore-registry/encore-registry/executed/peyrache-2015/.venv/bin/python; export PYTHONDONTWRITEBYTECODE=1
python3 - <<'E'
import os
p=os.path.expanduser('~/work/encore-registry/encore-registry/entries/peyrache-2015/thhd.py'); s=open(p).read()
a='# ---------------------------------------------------------------- loading\n'; assert s.count(a)==1
s=s.replace(a,'''def pmap_remote(fn, items, workers=8, patience=45):
    """pmap for short functions that mostly wait for the network. Some connections deliver a few kB/s without ever
    timing out, so an item without a result after `patience` seconds is started again, up to four times, and the
    first copy to finish is used. `fn` must be deterministic."""
    items = list(items)
    with mp.get_context("fork").Pool(workers) as pool:
        runs, out = [[pool.apply_async(fn, (x,))] for x in items], []
        for x, r in zip(items, runs):
            t = time.time()
            while not any(q.ready() for q in r):
                time.sleep(.2)
                if time.time() - t > patience and len(r) < 5:
                    r.append(pool.apply_async(fn, (x,)))
                    t = time.time()
            out.append(next(q for q in r if q.ready()).get())
    return out


'''+a)
if '\nimport time' not in s: s=s.replace('\nimport re\n','\nimport re\nimport time\n',1) if '\nimport re\n' in s else s.replace('\nimport multiprocessing','\nimport time\nimport multiprocessing',1)
open(p,'w').write(s)
s=open('edit_nb.py').read()
a="LFP = [r for r in H.pmap(_lfp, [(k, n) for n, k in enumerate(BOTH)], workers=8) if r]          # mostly waiting for the network"; assert s.count(a)==1
s=s.replace(a,"LFP = [r for r in H.pmap_remote(_lfp, [(k, n) for n, k in enumerate(BOTH)]) if r]"); open('edit_nb.py','w').write(s)
E
sed -n 1,75p ~/work/encore-registry/encore-registry/entries/peyrache-2015/thhd.py | grep import
. ./rebuild.sh; PY=~/work/encore-registry/encore-registry/executed/peyrache-2015/.venv/bin/python
(timeout 900 $PY runc.py oH2 138 - > eH2 2>&1 & timeout 900 $PY runc.py oH3 138 - > eH3 2>&1 & wait); cat eH2 eH3; for f in oH2 oH3; do grep "### 138" $f;  diff <(grep -v "###\|since" oH) <(grep -v "###\|since" $f) && echo same; done; date -u
```

```
from __future__ import annotations
import io
import time
import multiprocessing as mp
import tarfile
import zipfile
import zlib
import fsspec
import h5py
import numba as nb
import numpy as np
import pandas as pd
import remfile
import requests
from dandi.dandiapi import DandiAPIClient
from scipy.ndimage import gaussian_filter1d
from scipy.optimize import brentq, curve_fit, minimize
from scipy.special import i0e, i1e
from scipy.stats import poisson
ok 143
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; wc oA oB; awk '/##### 27 /,/##### 62 /' oA | cut -c1-260 | head -c 29000
```

```
468  6200 56134 oA
  120  1750 11476 oB
  588  7950 67610 total
##### 27 (0 s)
HD set         ADn sessions  ADn HD  ADn  mean over sessions  mean over animals  pooled  PoS HD  PoS  PoS fraction  counts ok  fractions ok (a)
  hd-a                 used     239  721               0.410              0.482   0.331      88  357         0.246      False             False
  hd-b                 used     256  721               0.439              0.514   0.355     117  357         0.328       True              True
   lab                 used     242  721               0.417              0.490   0.336     111  357         0.311       True              True
  hd-a Mouse24's other pair     239  721               0.410              0.482   0.331      88  357         0.246      False             False
  hd-b Mouse24's other pair     257  721               0.442              0.521   0.356     117  357         0.328       True              True
   lab Mouse24's other pair     242  721               0.417              0.490   0.336     111  357         0.311       True              True
  hd-a         all sessions     339  855               0.521              0.476   0.396      88  357         0.246      False             False
  hd-b         all sessions     364  855               0.564              0.518   0.426     117  357         0.328      False             False
   lab         all sessions     343  855               0.528              0.484   0.401     111  357         0.311      False             False

hd_a against the lab's flag: {False: {False: 738, True: 47}, True: {False: 20, True: 407}}

hd_b against the lab's flag: {False: {False: 712, True: 19}, True: {False: 46, True: 435}}

##### 30 (0 s)
[... 135 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; awk '/##### 62 /,/##### 85 /' oA | cut -c1-250 | head -c 29000
```

```
##### 62 (0 s)
HD set   rate         reading    shanks  ADn-ADn no limit  ADn-ADn at limit  ADn-ADn ADn-ADn quartiles  ADn-ADn faster  ADn-ADn p  PoS-PoS no limit  PoS-PoS at limit  PoS-PoS  PoS-PoS quartiles  PoS-PoS faster  PoS-PoS p
  hd-a rate-a both directions       all              0.99            0.0901    0.999     0.579 to 1.54           0.493      0.582              1.14             0.239     1.04      0.419 to 2.25           0.522      0.672
  hd-a rate-a both directions different             0.997            0.0972        1      0.67 to 1.63             0.5      0.291              1.17             0.292    0.948      0.338 to 2.05             0.5      0.456
  hd-a rate-a          signed       all               NaN               NaN        1     0.542 to 1.69           0.449      0.549               NaN               NaN     4.25  0.313 to 1.71e+14            0.63     0.0416
  hd-a rate-a          signed different               NaN               NaN        1     0.583 to 1.73            0.45      0.822               NaN               NaN     1.65 0.0304 to 1.17e+15           0.583      0.456
  hd-a rate-b both directions       all              1.01            0.0913     1.01     0.581 to 1.62           0.508      0.664             0.943              0.23    0.929      0.438 to 2.05           0.459      0.446
  hd-a rate-b both directions different              1.02            0.0932     1.03      0.674 to 1.7           0.521     0.0245             0.943             0.221    0.929      0.442 to 2.21           0.462       0.79
  hd-a rate-b          signed       all               NaN               NaN        1      0.534 to 1.8           0.463      0.816               NaN               NaN        1      0.0962 to 868           0.459      0.569
  hd-a rate-b          signed different               NaN               NaN        1      0.596 to 1.9           0.468      0.314               NaN               NaN        1      0.0434 to 522           0.462      0.
[... 129 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; awk '/##### 88 /,0' oA | cut -c1-250 | head -c 29000
```

```
##### 88 (1 s)
median noise correlation (raw values x 1e4) and Wilcoxon p:
 HD set   rate     lag scale  ADn-ADn 0  p ADn-ADn 0  ADn-ADn 60  p ADn-ADn 60  PoS-PoS 0  p PoS-PoS 0  PoS-PoS 60  p PoS-PoS 60  ADn-PoS 0  p ADn-PoS 0  ADn-PoS 60  p ADn-PoS 60  pooled 0  p pooled 0  pooled 60  p pooled 60  mean > 90  holds
  hd-a rate-a +-50 ms   raw        9.9      1.2e-11        -3.9       4.2e-20       0.43         0.31        -0.2          0.38        4.4      2.2e-08        -1.4       6.3e-06         7     1.5e-17       -2.6      1.4e-25      -0.87   True
  hd-a rate-a +-50 ms  norm        0.8      1.9e-12       -0.27       2.5e-20       0.16         0.31       -0.12          0.43       0.59      1.6e-08       -0.22       0.00011      0.71     4.9e-18      -0.24      1.8e-23     -0.019   True
  hd-a rate-a       0   raw        8.1      1.6e-10        -4.7       4.1e-22      0.075         0.62       -0.43          0.23        4.5      2.5e-07        -1.7       1.1e-05       6.6     1.1e-15       -3.6      1.8e-27       -1.1   True
  hd-a rate-a       0  norm       0.71      7.2e-11       -0.31       2.9e-21       0.03         0.62       -0.22          0.23        0.7      1.6e-08       -0.21       0.00051      0.71     6.5e-16      -0.28      7.7e-24     -0.032   True
  hd-a rate-b +-50 ms   raw        5.7      1.4e-15        -2.2       7.3e-26       0.44        0.017       -0.15        0.0014          3        2e-09       -0.53       6.8e-11       3.9       1e-25       -1.2      1.4e-38      -0.53   True
  hd-a rate-b +-50 ms  norm       0.82        9e-17       -0.28       2.3e-27       0.31        0.076       -0.16        0.0021       0.66      3.2e-09        -0.2       1.9e-09      0.68     5.7e-25      -0.23      4.4e-37     -0.011   True
  hd-a rate-b       0   raw        5.1      8.8e-14          -3       4.3e-28      0.095         0.33       -0.25        0.0011        3.2      1.3e-08       -0.58         1e-09       3.2     3.5e-22       -1.5      8.3e-40       
[... 48 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cut -c1-300 oB | head -c 29500
```

```
##### 22 (0 s)

##### 24 (0 s)

##### 65 (193 s)
{'hd-a': {'ADn': 19, 'PoS': 4}, 'hd-b': {'ADn': 21, 'PoS': 10}, 'lab': {'ADn': 20, 'PoS': 10}} (paper: 20 ADn and 8 PoS)
[decoders: 3.2 min since the start]

##### 67 (0 s)
HD set ensembles  n       step        waking  wake deg/s    SWS   REM  SWS/wake   range  REM/wake SWS faster  SWS ok  REM ok
  hd-a       ADn 18  (a) 10 ms (w-a) decoded       20.04  99.15 12.03      4.92 3.7-7.7      0.58      18/18   False   False
  hd-a       ADn 18  (a) 10 ms  (w-b) actual       80.01  99.15 12.03      1.29 0.7-1.7      0.15      15/18   False   False
  hd-a       ADn 18 (b) window (w-a) decoded       21.94 141.75 14.34      6.37 4.5-8.6      0.60      18/18   False   False
  hd-a       ADn 18 (b) window  (w-b) actual       35.91 141.75 14.34      4.08 2.7-6.0      0.39      18/18   False   False
  hd-a       PoS  4  (a) 10 ms (w-a) decoded       11.78  33.99  9.66      2.81 2.1-3.8      0.83        4/4   False    True
  hd-a       PoS  4  (a) 10 ms  (w-b) actual       71.51  33.99  9.66      0.51 0.2-0.8      0.14        0/4   False   False
  hd-a       PoS  4 (b) window (w-a) decoded       16.93  49.58 13.96      3.33 1.8-4.6      0.87        4/4   False    True
  hd-a       PoS  4 (b) window  (w-b) actual       29.14  49.58 13.96      2.11 0.9-3.0      0.52        3/4   False   False
  hd-a      both 22  (a) 10 ms (w-a) decoded       19.40  95.35 11.89      4.70 2.1-7.7      0.59      22/22   False   False
  hd-a      both 22  (a) 10 ms  (w-b) actual       78.89  95.35 11.89      1.22 0.2-1.7      0.15      15/22   False   False
[... 100 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; python3 - <<'E'
import yaml
c=yaml.safe_load(open('claims/peyrache-2015.yaml'))
want="ensemble-sizes fig5b-adn-decoded-tuning fig3a-packet-60-degrees fig3a-adn-stronger-than-pos supfig5-rate-independent fig2f-sws-tenfold-faster fig4c-noise-adn-vs-pos fig4d-ole-near-bayesian fig4e-ole-covariance fig5e-adn-predicts-pos fig5e-readout-windows fig7-adn-pos-connections fig7e-interneurons-no-difference fig6a-fast-oscillation fig6b-adn-synchrony adn-pos-peak-rate adn-pos-hd-information fig2a-rates-preserved".split()
for x in c['claims']:
    if x['id'] in want: print('##',x['id'],'\n',str(x.get('criterion'))[:2600])
E
```

```
## ensemble-sizes 
 The tolerance is 10% of each mean and s.d., not the s.d. itself, because the s.d. is the spread across sessions and not an uncertainty of the mean. The unit counted is open; readings (a) HD cells per session among sessions with that structure recorded, (b) HD cells per session among sessions with at least one HD cell in it, (c) HD cells per session among sessions kept for Bayesian decoding. 242 HD cells over the 50 sessions of Supplementary Table 1 average 4.8, so the sessions meant are a subset. Reproduced when both means and both s.d. are within tolerance under one reading; partially reproduced when both means are.
## adn-pos-peak-rate 
 Peak rate of each HD cell per reading (hd-a) or (hd-b). "Almost three times" is compared as a ratio of the two medians or of the two means (the paper does not say which; the Mann-Whitney test compares distributions), so readings (a) medians, (b) means. Reproduced when a two-sided Mann-Whitney U-test gives ADn higher with p < 1e-10 and the ratio is within tolerance under one reading, or between 2.5 and 3 (as "almost" allows a value below 3; the lower bound of 2.5 is fixed here, as the paper gives none); partially reproduced when the test holds and the ratio is outside.
## adn-pos-hd-information 
 Cross-validated HD information of each HD cell (Methods, Information measures; 10 segments of the waking epoch). Whether 1.44 and 1.11 are medians or means is not stated; readings (a) medians, (b) means. Reproduced when both values are within tolerance under one reading and a two-sided Mann-Whitney U-test gives ADn higher with p < 1e-6; partially reproduced when the test holds and a value is outside.
## fig2a-rates-preserved 
 For each HD cell in a session with SWS and REM, the mean rate in waking, SWS and REM; Pearson's r across cells of waking against SWS and of waking against REM, per structure. The figure legend gives the r values only in insets, which could not be read (no article PDF), so "strongly" is open; readi
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; PY=~/work/encore-registry/encore-registry/executed/peyrache-2015/.venv/bin/python; export PYTHONDONTWRITEBYTECODE=1
(timeout 900 $PY runc.py oT 97,99,102 - oB.pkl > eT 2>&1); cat eT | tail -3; cut -c1-260 oT; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; awk '/##### 85 /,/##### 88 /' oA | cut -c1-140; cd ~/work/encore-registry/encore-registry; sed -n 300,420p attempts/abramson-2023-01.yaml; python3 - <<'E'
import json
nb=json.load(open('entries/peyrache-2015/reproduce_peyrache_2015.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']=='code': print(i,c['metadata'].get('tags'),''.join(c['source'])[:60].replace('\n',' | '))
E
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; grep -n -i "verification\|round\|critical\|assumed\|handover" docs/protocol.md | cut -c1-400 | head -60; ls attempts | head -40; ls transcripts/peyrache-2015; python3 - <<'E'
import json
nb=json.load(open('entries/peyrache-2015/reproduce_peyrache_2015.ipynb'))
for i in (2,4,16): print('=====',i); print(''.join(nb['cells'][i]['source'])[:3500])
E
```

```
##### 22 (0 s)

##### 24 (0 s)

##### 97 (43 s)
             cells  sessions
hd   source                 
hd-a ADn        70        16
     PoS        42         4
hd-b ADn        94        16
     PoS       102        10
lab  ADn        86        16
     PoS        98        10
paper: 86 PoS cells (ADn decoded) and 92 ADn cells (PoS decoded)

##### 99 (0 s)
median correlation with the waking tuning curve:
 state              wake    SWS    REM
hd   bins source                     
hd-a a    ADn     0.981  0.920  0.932
[... 32 more lines not kept]
```

```
##### 85 (2 s)
HD set threshold    pairs  state      rate  p region  p rate group n ADn low/high, PoS low/high  region ok  rate ok
  hd-a    rate-a      all   wake mean_rate      0.74          0.66                 367/315/45/1      False     True
  hd-a    rate-a      all   wake  geo_peak      0.91          0.89                  14/101/6/19      False     True
  hd-a    rate-a      all    SWS mean_rate      0.98          0.42                 367/315/45/1      False     True
  hd-a    rate-a      all    SWS  geo_peak      0.76          0.97                  14/101/6/19      False     True
  hd-a    rate-a      all    REM mean_rate      0.92          0.75                 367/315/45/1      False     True
  hd-a    rate-a      all    REM  geo_peak      0.41          0.69                  14/101/6/19      False     True
  hd-a    rate-a      all pooled mean_rate      0.87          0.85               1101/945/135/3      False     True
  hd-a    rate-a      all pooled  geo_peak      0.48          0.74                 42/303/18/57      False     True
  hd-a    rate-a < 60 deg   wake mean_rate      0.14         0.053                 121/104/15/1      False     True
  hd-a    rate-a < 60 deg   wake  geo_peak      0.33          0.17                     7/40/1/7      False     True
  hd-a    rate-a < 60 deg    SWS mean_rate     0.096        0.0011                 121/104/15/1      False    False
  hd-a    rate-a < 60 deg    SWS  geo_peak      0.28          0.48                     7/40/1/7      False     True
  hd-a    rate-a < 60 deg    REM mean_rate      0.19         0.008                 121/104/15/1      False    False
  hd-a    rate-a < 60 deg    REM  geo_peak      0.36          0.65                     7/40/1/7      False     True
  hd-a    rate-a < 60 deg pooled mean_rate     0.013       2.3e-05                 363/312/45/3      False    False
  hd-a    rate-a < 60 deg pooled  geo_peak       0.1          0.15                  21/120/3/21      False     True
  hd-a    rat
[... 258 more lines not kept]
```

```
191:verification"). A method detail the claims file lacks is not asked: the author
333:     Record it as an assumption: a deviation that says what was assumed and
334:     why, and `assumed: true` on the outcome. The notebook still shows the
344:     differ, and what was assumed), and add a `methods_unavailable` finding
382:a task variable in windows around the trial start does this; for continuous
537:- **`assumed`**: `true` on an outcome that rests on an assumption about a
538:  method the paper leaves open (step 1.6); a deviation says what was assumed
550:  verification round, with its `reason` (see "Hand over for verification").
582:  | `critical` | The data are wrong, and nothing in the files shows it. An analysis that takes them as given comes out wrong. | One recording, session or unit deposited as two. Data filed under the wrong subject, session, area or label. Spikes, signals or events on different clocks. A spike train that holds another unit's spikes. Labels that say the opposite of the data. |
584:  | `minor` | The problem is evident from the values, or easy to work around. | A wrong unit label or conversion factor (volts that hold millivolts, meters that hold centimetres, degrees that hold radians). A small difference in counts. A missing description that the data make clear. Spike times that only need sorting. |
588:  the problem (step 2). A `critical` or `major` finding must have one, since
609:  A `critical` rating is a public statement about someone's data, so the
610:  verifier reviews each one in round 2. The revision records what it said
611:  under that round's `findings`: the finding's number in the record (from 1),
616:  a critical finding as one only when a verifier agreed.
628:  `findings_review`, apart from the attempt's own fields. A critical rating
639:### 6. Hand over for verification
647:`python tools/entry.py handover entries/<name>` builds these in
648:`executed/<name>/handover/` from the executed copy. The verifier also gets the
657:
[... 119 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/dev; cat > $TMPDIR/dev/texts.py <<'EOF'
R,P,N="reproduced","partially_reproduced","not_reproduced"
QUO='The Methods read "we discarded from analysis sessions separated by less than three days during which the thalamic probe was not moved" (Methods, Electrodes, surgery and data acquisition).'
SEL='The thalamic sample is the 29 sessions whose counts give Supplementary Table 1 (finding-selection), since the files do not say which were kept. '+QUO+' Two pairs of sessions fit Mouse24 equally. The first is used, and the ADn results that were also run with the other hardly change (Other samples of thalamic sessions).'
HD="HD cells are taken under the criterion's two readings, (hd-a) and (hd-b), and these decide the outcome. Where one set stands for both it is (hd-b), which gives the paper's cell counts. The flags stored in the DANDI files (`is_hd_cell`), the lab's own classification, are shown as a variant."
ST="Brain states are the paper's scoring from DANDI or, for three sessions, from th-1. For Mouse28-140314 only the lab's later buzcode scoring is public, and it is used inside the sleep epochs. Mouse32-140820 has no scoring and enters waking analyses only."
OLE="Assumption. The paper refers to its Methods for the optimal linear estimator and they do not describe it. The criterion's Salinas and Abbott (1994) form is used, with Q the matrix of second moments of the smoothed counts, from the spike trains (cov) or from the tuning curves read at the head direction (signal). In a variant the diagonal of the signal matrix is replaced by the actual second moment of each cell's smoothed counts (signal_d). In another the means are subtracted, which makes Q a covariance matrix (cov_c, signal_c)."
NEWTON="The weights are fitted by Newton steps and not by the derivative-free search of the Methods. The training likelihood is concave for the criterion's link, so both reach the same maximum. The weights of each training set are one Newton step from those of the whole epoch."
SPK="The Methods do not say which spikes enter the cross-correlograms. The whole recording is used first, and spikes in scored waking, SWS and REM are shown as a variant."
RULE='The Methods apply the rate threshold to "all cross-correlation analyses" (Methods, Head direction cells). It is applied here under both readings, and without it for comparison.'
WAVE="PoS cells are classed by the claims file's rule on the mean waveforms in the files (`buzcode_mean_waveform`; the other waveform column, `lab_mean_waveform`, is empty for all PoS cells). The paper gives no details of the wavelet. A search band of 400 to 3000 Hz and wavelets normalised by the square root of the scale are assumed, because without that factor only 28 cells are pyramidal, against 181 in the reporting checklist. With it there are 170 pyramidal cells, 158 interneurons and 29 undetermined cells, against 181, 92 and 84."
T={}
def c(id,out,measured,notes,dev=(),assumed=False): T[id]=dict(outcome=out,measured=measured,notes=" ".join(notes.split()),deviations=[" ".join(d.split()) for d in dev],assumed=assumed)

c("recording-sample",R,[7,42,21,3],"""Under reading (a) the files hold 7 mice, 42 sessions, 21 sessions with both structures and 3 mice with both, all equal to the text. Under reading (b), sessions with sleep on both sides of the open field, 39 sessions and 20 with both, also within tolerance. The table's 50 counts the 21 sessions with both structures under PoS and 8 of them again under ADn; the distinct sessions are 42.""")
c("supptable1-per-animal",R,[65,54,16,17,23,42,39,9,56,52],"""Under (hd-b) 8 of the 10 counts are within 10%; ADn of m28 (42 against 37) and m32 (39 against 35) are not. Under (hd-a) 7 of 10 are. The lab's stored flags match all 10 counts exactly, which is not an independent test, since they are the paper's own classification. Recorded cells match in every animal and structure except m20, with 50 against 49. With Mouse24's other pair of sessions its (hd-b) count is 18 in place of 17, also within 10%.""",
["Assumption. "+SEL+" The recorded-cell and flagged-cell totals of m24, m25 and m28 were used to find the sessions, so for those animals the ADn counts are not an independent test."],True)
c("hd-cell-fraction",R,[256,721,.439,117,357,.328],"""Under (hd-b) and average (a) there are 256 of 721 thalamic HD cells, 0.439 on average over sessions, and 117 of 357 PoS HD cells (0.328), all six within tolerance. The lab's stored flags give 242 of 721 (0.417) and 111 of 357 (0.311). Under (hd-a) the PoS count falls to 88 (0.246), outside tolerance. The mean over animals (b) is 0.514 under (hd-b), outside. The thalamic part is a weak test, because the sessions were chosen to match the paper's numbers of recorded and of flagged cells. With all thalamic sessions there are 855 cells and 339 to 364 HD cells, and no HD set is within tolerance, so the outcome rests on the session selection. With Mouse24's other pair of sessions there are 257 of 721, 0.442 on average, and the outcome is the same. The PoS part does not depend on the selection.""",
["Assumption. "+SEL+" Only one subset fits for Mouse28 and, with that rule, one for Mouse25. The selection matches the table's recorded and flagged cells, so the thalamic totals of 721 and of 242 flagged cells are largely built in."],True)
c("hd-fraction-hd-shanks",R,.676,"""Every reading is within tolerance of 0.71. The mean over shank-sessions (a) is 0.676 (hd-a), 0.738 (hd-b) and 0.687 (lab), and the pooled fraction (b) 0.681, 0.729 and 0.689, over 51 shank-sessions. With all thalamic sessions the range is 0.718 to 0.787.""",[SEL])
c("ensemble-sizes",N,[8.83,5.42,5.57,3.56],"""Neither of the criterion's readings of an HD cell puts the PoS mean within 4.5 to 5.5. Under (hd-b) it is 5.57 (s.d. 3.56) and under (hd-a) 4.19 (s.d. 2.91), over 21 sessions. The ADn values, 8.83 (s.d. 5.42) and 8.24 (s.d. 5.04) over 29 sessions, are within tolerance. Readings (a) and (b) coincide, and (c), ensembles of at least 6 cells, gives larger ensembles. It is a near miss. With the lab's stored flags, 8.34 (s.d. 5.07) and 5.29 (s.d. 2.83), all four values are within tolerance, but these flags are the paper's own classification, so the match shows that the files and the text agree and not that the classification can be repeated from the Methods. The ADn mean follows in part from the session selection. With all thalamic sessions it is 8.67 (hd-b).""",
[HD+" The outcome changed in the first verification round, when the lab's flags stopped deciding it.",SEL+" The number of sessions and of flagged cells was matched, so the ADn mean with the lab's flags (242 cells over 29 sessions) is largely built in."])
c("sleep-duration",R,[5.005,.943],"""Reading (a), the home-cage epochs, gives 5.005 h (s.d. 0.943) over 41 sessions, within tolerance. Reading (b), time scored as SWS or REM, gives 3.242 h (s.d. 0.629). Sessions range from 2.574 to 7.915 h under (a).""",["Mouse32-140820 has no epochs in the files and is left out (41 of 42 sessions)."])
c("adn-pos-peak-rate",R,3.1,"""The ratio of medians (a) is 3.10 under (hd-b), with p = 7.4e-16 (17.46 against 5.63 Hz), within tolerance. Under (hd-a) it is 3.37, outside, with p = 5.7e-13. The lab's flags give 3.02 (p = 2.2e-14). The ratio of means (b) is 3.88 to 4.08.""",[SEL,HD])
c("adn-pos-hd-information",R,[1.379,1.032],"""Under reading (b), means, and (hd-b), ADn HD cells carry 1.379 and PoS HD cells 1.032 bits per spike (34% more, p = 1.4e-08), both within tolerance. The lab's flags give 1.404 and 1.050 (p = 4.0e-08). Medians (a) are 1.339 and 0.988 under (hd-b), of which the PoS value is outside tolerance. Under (hd-a) the means are 1.431 and 1.188 and p is 3.0e-04, short of the bound.""",[SEL,HD])
c("supfig2a-unimodality",N,[.137,.214],"""No reading puts either fraction within tolerance. Under (a) and (hd-b) 0.137 of ADn and 0.214 of PoS HD cells have a second peak of at least half the maximum (paper 0.12 and 0.32). Under (hd-a) it is 0.105 and 0.170. Over all readings ADn lies between 0.033 and 0.137 and PoS between 0.102 and 0.270, the last with the lab's flags. In every reading more PoS than ADn cells are not unimodal, so the direction of the difference holds.""",[SEL,HD])
c("fig2a-rates-preserved",R,[215,65],"""Under (hd-b), r between waking and sleep rates is 0.808 (SWS) and 0.864 (REM) in ADn and 0.634 and 0.699 in PoS, over all cells of sessions with both sleep stages. All r under (hd-a) and (hd-b) are at least 0.607, so the threshold of 0.5 (b) is passed. The stricter 0.7 (a) is passed in ADn and not in PoS. With the lab's flags all r are above 0.7. The largest p is 2e-06. Under (rate-a) the (hd-b) cells number 215 and 65, against the paper's 215 and 62.""",[SEL,HD,ST])
c("fig2b-pair-correlations-preserved",R,[994,110],"""All r between waking and sleep pair correlations are at least 0.819 in every reading, above the stricter threshold of 0.7. Under (hd-b) and (rate-a), ADn pairs give 0.944 (SWS) and 0.957 (REM), PoS pairs 0.872 and 0.912, and pairs across structures 0.906 and 0.936. There are 994 ADn and 110 PoS pairs, against 970 and 92 in the paper; the lab's flags give 904 and 97.""",[SEL,HD,ST])
c("fig2f-sws-tenfold-faster",P,12.4,"""SWS is faster than waking in 96% of ADn pairs and 89% of PoS pairs, with median ratios of 12.4 and 5.98 ((hd-b), rate-a, turning in both directions averaged). Under (hd-a) they are 13.0 and 6.19. With both directions averaged the ADn ratio lies between 12.4 and 13.4 in all readings, above the band of 9 to 11, and the PoS ratio between 4.52 and 7.26, below it. Under (hd-a) and (hd-b) the ratio is above 5 in both structures with Wilcoxon p < 0.05 in every such reading, which is partial reproduction by the criterion. Without the fits that end at the limit of the speed grid the ratios are 11.8 and 6.1. The signed reading of the model gives ADn medians of 24 to 33 and upper quartiles that diverge.""",
[SEL,HD,ST,"The average over the chi-squared speed distribution is taken in closed form (see the helper), the same model without a numerical average.","About 10% of ADn and 16% of PoS ratios include a fit that ends at the limit of the speed grid ((hd-b), rate-a). They are kept, since medians are used, and the ratios without them are shown."])
c("fig2e-decoded-speed",P,5.11,"""The decoded signal turns faster in SWS than in waking in 28 of 30 ensembles, by a median factor of 5.11 ((hd-b), step (b), decoded waking speed, both structures). In no reading is the factor within 9 to 11 (the largest is 6.37). The REM to waking ratio is 0.68 in that reading and 0.81 to 0.87 in PoS alone, inside the band of 0.67 to 1.5. In ADn alone it is 0.58 to 0.61, just outside. So one of the two parts holds, in PoS, and in the two structures pooled only narrowly and only at step (b). In ADn alone neither part holds. Against the actual head direction of the LEDs (w-b) the REM ratio is 0.14 to 0.54.""",
[SEL,HD,ST,"The criterion asks for the ratios per structure and both ways are shown."])
c("fig2f-rem-similar-to-wake",R,None,"""The median REM to waking ratio is 1.01 in ADn and 1.05 in PoS pairs ((hd-b), rate-a, both directions), within 0.67 to 1.5, and between 0.929 and 1.18 in every reading that averages both turning directions. In that reading the Wilcoxon test finds no shift (p = 0.598 and 0.951). Quartiles are 0.591 to 1.63 and 0.419 to 2.64. The ratio near 1 does not come from fits at the limit of the grid. Without them it is 1.012 and 1.088, and both fits sit at the same limit in only 6 of 994 ADn and 0 of 110 PoS pairs. The signed reading exceeds the band in PoS in some variants (up to 4.25).""",[SEL,HD,ST])
c("fig3a-packet-60-degrees",P,[54.3,994,614,110],"""Under (hd-b) and (rate-a) pair correlations fall with the offset of preferred directions in all nine combinations of pair type and state, with p < 1e-06 by both Pearson readings (the largest is 2.75e-10). With 20 degree bins the zero crossing is within 54 to 66 degrees in all three states for ADn pairs (54.3 to 57.9) and in none of the other six combinations. ADn to PoS pairs cross at 49.0 to 49.9 degrees, and PoS pairs in SWS at 86.2. Under (hd-a) and (rate-b) both Pearson tests also hold in all nine and 8 of 9 crossings are within tolerance, all but PoS pairs in SWS (86.4 degrees). No combination of readings passes everything. The pair counts of (hd-b) are 994, 614 and 110 against 907, 512 and 92; those of the lab's flags are 904, 538 and 97.""",
[SEL,HD,ST,"The first of the measured values is the waking ADn crossing with 20 degree bins."])
c("fig3a-adn-stronger-than-pos",P,[327,47],"""Below 60 degrees ADn pairs are more correlated than PoS pairs in waking (median 0.309 against 0.061), SWS (0.156 against 0.049) and REM (0.230 against 0.037), with p = 2.6e-05, 1.3e-05 and 4.1e-05 ((hd-b), rate-a). Under (hd-a) p is 0.048, 0.017 and 0.036, with 16 PoS pairs. All are below 0.05 and none is below the text's bound of 1e-05, which the criterion makes a partial reproduction. Under (rate-b) every p is at most 1.9e-06 and the claim would be fully reproduced. The paper's pair counts do not settle which rule was used. With the lab's flags (rate-a) is within 10% of 5 of 13 counts, all three of Figure 3a and both of Figure 2b, and (rate-b) of 5 others, all in Figure 4c. The 345 and 55 pairs below 60 degrees of this very test fit neither (307 and 40, or 409 and 116). In pairs on different shanks (hd-a, rate-a, 9 PoS pairs) no state reaches 0.05.""",
['Assumption. The rate rule ("at least at 0.5 Hz in any of the three brain states", Methods, Head direction cells) is read as (rate-a), at least 0.5 Hz in each state, because with the lab\'s flags it gives the total pair counts of Figure 3a (904, 538 and 97 against 907, 512 and 92) and (rate-b) does not. The evidence is mixed, since the counts of Figure 4c fit (rate-b). The outcome depends on this choice.',SEL,HD,ST],True)
c("supfig5-rate-independent",N,None,"""In none of the 96 readings does the region effect reach p < 1e-07 while the rate effect is absent. Over all pairs the region effect is absent (p > 0.05), since positive and negative correlations cancel. Among pairs closer than 60 degrees the region effect passes the bound in some readings under (rate-b), down to p = 2.4e-20 (hd-b, mean rates, states pooled), and in each of them the rate group is significant too (p = 1.1e-10 there). The nearest miss is SWS with peak rates (hd-b, rate-b), with p = 1.0e-07 for the region and 0.13 for the rate group. Under (rate-a) the smallest region p is 1.4e-07. At most 3 PoS pairs closer than 60 degrees have a mean rate of 5 to 10 Hz in any one state, so the test by mean rate has little power.""",
[SEL,HD,ST,"Type 3 sums of squares without an interaction term, a standard choice; the legend names only a two-way ANOVA.","Pairs under both readings of the rate rule are tested."])
c("fig3b-packet-coherence",R,None,"""At the decoder's windows the median coherence over ensembles is above 0.05 in both structures and all three states under every reading of the HD cells, the distance, the reference and the summary (the lowest is 0.221). With the Euclidean distance and reference vectors chosen by decoded direction it is 0.501, 0.314 and 0.303 in ADn (waking, SWS, REM) and 0.501, 0.664 and 0.446 in PoS (hd-b). The test is lenient. The waking value with the decoded reference is about 0.5 by construction, because waking packets are ranked among themselves, so only the sleep values and those with the actual reference carry information. When each packet is compared with the packet of another moment's decoded angle (null), the median stays at or below 0.014 except for PoS in SWS, where it is 0.063 against 0.664, and with the correlation distance 0.079 against 0.731 (hd-b) or 0.121 against 0.676 (lab). The mean over time bins separates less well, since its null exceeds 0.05 in several cases (0.273 to 0.312 for PoS in SWS under (hd-b)). In every case the coherence is above its null. The five seeds agree to within 0.01.""",
[SEL,HD,ST,"Every tenth 10 ms bin is scored.","The null, packets expected at the decoded angle of a random other bin, is added by this attempt."])
c("fig4b-noise-correlations",R,None,"""Observed correlations exceed the expected ones for pairs within 15 degrees and fall below them at 60 plus or minus 15 degrees, in ADn pairs and in pooled pairs, under all 24 readings. Under (hd-b), (rate-a), lag 0 and the scale where chance is 1, the medians are 0.69 (p = 5.9e-14) and -0.32 (p = 1.5e-25) in ADn and 0.66 and -0.27 pooled. Beyond 90 degrees the mean is -0.024, much smaller. PoS pairs alone are few at 0 degrees (14 pairs, p = 0.049) and show no significant excess there under (hd-a) or the lab's flags with (rate-a).""",[SEL,HD])
c("fig4c-noise-adn-vs-pos",R,[112,239,84,176,33,72],"""Under (hd-b) and (rate-b) both tests give p < 0.05 in all four readings of lag and scale, with ADn pairs the most extreme (over lags of 50 ms, raw scale, p = 2.1e-09 at 0 and 2.4e-19 at 60 degrees), and (hd-a) agrees (6.5e-07 and 1.6e-09). Under (rate-a) the raw scale passes in both HD sets, and the scale where chance is 1 fails at 0 degrees (p = 0.25 to 0.77). The pair counts of the lab's flags under (rate-b), 96, 34 and 79 at 0 degrees and 201, 60 and 171 at 60, are close to the paper's (96, 29 and 77; 200, 57 and 157). Under (hd-b) they are 112, 33 and 84, and 239, 72 and 176.""",[SEL,HD])
c("fig4d-ole-near-bayesian",P,None,"""The estimate from spike train covariances is better than the one from tuning curve covariances in all 21 ADn (p = 9.5e-07) and all 10 PoS ensembles (p = 2.0e-03) under (hd-b). It comes within 25% of the Bayesian decoder in ADn (13.2 against 10.8 degrees, ratio 1.222) and not in PoS (21.4 against 16.1, 1.326). Under (hd-a) it is better in all 19 ADn and all 4 PoS ensembles, too few for p < 0.05 (0.12). The advantage does not come from correlations between cells. When only the diagonal of the signal matrix is replaced by each cell's actual second moment (signal_d), the errors match those of the spike train matrix (13.5 and 21.6 degrees; better in 11 of 21 and 6 of 10 ensembles, p = 0.73 and 0.16). With this estimator the gain therefore reflects each cell's own spiking variability, and the paper's reading, that noise correlations between cells improve the estimate, is not supported.""",[OLE,SEL,HD],True)
c("fig4e-ole-covariance",N,[21,10],"""The median ratio of covariance to signal error is 0.411 in ADn (21 ensembles) and 0.696 in PoS (10) under (hd-b), and 0.383 and 0.468 under (hd-a). The ADn gain is larger than 50%, outside both bands (0.45 to 0.55 and 0.603 to 0.737), and the difference between structures does not reach p < 0.05 (p = 0.066 and 0.456; lab 0.0823). With mean-subtracted matrices p is 0.0795 or more. With the actual second moments on the diagonal of the signal matrix (signal_d) the ratio is 0.991 to 0.997, no gain. The direction agrees with the paper in every reading with Q from the tuning curves alone.""",
[OLE,SEL,HD,"10 PoS ensembles have at least 6 HD cells under (hd-b) and 4 under (hd-a), against 8 in the paper."],True)
c("decoding-tracks-hd",R,None,"""The median over ensembles of the median absolute error is 11.1 degrees in ADn (21 ensembles) and 16.2 in PoS (10) with 10-segment cross-validation under (hd-b), and 10.5 and 15.6 with tuning curves from the whole epoch, against 90 by chance. Under (hd-a) the cross-validated errors are 11.2 and 14.4. The worst ensemble of any set has 28.3 degrees.""",[SEL,HD])
c("fig5b-sleep-tuning-similar",R,None,"""Median correlations with the waking tuning curves are 0.886 (SWS) and 0.915 (REM) for PoS cells decoded from ADn, and 0.866 and 0.906 for ADn cells decoded from PoS, against 0.982 and 0.955 in waking ((hd-b), 10 ms bins). In every HD set, bin choice, direction and state the median is at least 0.836, above the threshold of 0.5.""",[HD,ST])
c("fig5b-adn-decoded-tuning",P,[94,102],"""In waking PoS cells decoded from ADn are closer to their own tuning than ADn cells decoded from PoS, under both HD readings (0.982 against 0.955, p = 9.8e-07 with (hd-b) and 10 ms bins; p = 1.5e-04 with (hd-a)). In SWS this holds under (hd-a) (0.920 against 0.843, p = 0.019) and just fails under (hd-b) (p = 0.10 and 0.054). In REM it holds under neither (p 0.12 to 0.65). That is one or two of three states, a partial reproduction. The medians have the paper's order throughout. Only with the lab's flags and bins at the smoothing window do all three states pass (REM p = 0.034), and with those flags and 10 ms bins REM does not (p = 0.075). The paper's p in REM is 3e-06.""",
[HD+" The outcome changed in the first verification round, when the lab's flags stopped deciding it.",ST])
c("fig5d-adn-predicts-pos-reliably",R,94,"""With assemblies and targets of HD cells, best-window information is above 0 in waking (median 0.774 bits per spike, p = 1.3e-16), SWS (0.667, p = 6.1e-16) and REM (0.610, p = 9.4e-16), and all 94 PoS cells are predicted in at least one state (hd-b). Under (hd-a) p is at most 4.3e-12 with 70 cells, and with the lab's flags 85 of 86 cells are predicted. Assemblies of all ADn cells give the same. With one fixed window of 126 ms, so that no best window is chosen, 90 to 97% of targets are above 0 with p at most 1.7e-10. Over all 279 PoS cells as targets the REM effect is weak (p = 2.1e-03).""",[HD,ST,NEWTON])
c("fig5e-readout-windows",P,[178,141,71],"""The median best window is shorter in SWS than in waking and REM in every reading, and none has all three medians within tolerance. As s.d. (a) the medians are 178 ms in waking, 141 in REM and 71 in SWS under (hd-b) (paper 123, 133 and 79), and 178, 159 and 71 under (hd-a). REM and waking are closer to each other than to SWS. As full width (b) the (hd-b) medians are 420, 333 and 167. The SWS window is the shorter one in 80 of 88 cells predicted in both states (p = 7.1e-14). Two variants on a coarser grid give 126, 126 and 50 (an intercept added) and 200, 126 and 80 ms (all cells in the assembly) for waking, REM and SWS.""",
[HD,ST,NEWTON,"The grid has 23 windows from 10 to 1000 ms, 13 of them between 50 and 200 ms (20 per decade). The variants use 6."])
c("fig5e-adn-predicts-pos",P,98,"""PoS cells are better predicted from ADn than ADn cells from PoS in SWS under both HD readings (0.715 against 0.252 bits per spike, p = 1.7e-10, with (hd-b) and predicted targets). In waking this holds with every target counted (p = 0.012 with (hd-b), 0.0098 with (hd-a)) and not among predicted (hd-b) targets alone (p = 0.14). In REM it never does (p 0.40 or more). The gap is largest in SWS, as the paper says. An intercept in the model does not change this under (hd-a) and (hd-b), with REM p of 0.078 and 0.079 at best; only with the lab's flags do all three states then pass (p = 0.040 in REM). With all cells in the assembly the difference holds in SWS under (hd-b) and in no state under (hd-a). With all cells as targets PoS cells are not better predicted in any state. Of the ADn HD cells, 98 of 102 are predicted from PoS in at least one state (hd-b) and 41 of 42 (hd-a), against 62 in the paper. In the sessions that the paper's table keeps for the thalamus it is 49 of 51, so neither count explains the 62.""",
[HD,ST,NEWTON,"No intercept, because the Methods define the rate as a weighted sum of the assembly's activity and name no constant. The model with one is shown as a variant, and under (hd-a) and (hd-b) the outcome is the same."])
c("fig6a-fast-oscillation",R,None,"""The average wavelet power of ADn pairs on different shanks peaks at 154 Hz in waking, 162 Hz in SWS and 136 Hz in REM ((hd-b), rate-a, 416 pairs), all inside 117 to 176 Hz. All six combinations of HD set and rate rule agree, with peaks between 136 and 162 Hz, and so do the five seeds. Leaving out any one pair moves the (hd-b) peaks by 2 Hz at most. By animal, too, the waking and SWS peaks stay within 130 to 166 Hz (hd-b, rate-a). Units 18 and 20 of Mouse17-130129, one cell sorted twice (finding-split-units), are left out. Under (rate-a) that pair fails the rate rule anyway. Under (rate-b) keeping it moves the SWS peak to 176 Hz, and to 250 Hz in one of five seeds. A peak in this band does not by itself show an oscillation, since a single narrow central peak also has power there. The mean correlogram has a trough half a period from zero lag in every state (z = -0.79, -0.58 and -0.53) and a small side peak one period away in waking (+0.12, p = 7.9e-05) and SWS (+0.23, p = 1.4e-12). In REM the side peak is not significant (+0.05, p = 0.093). The central 2 ms alone peak at 224 Hz or more, and the rest of the correlogram at 150, 156 and 126 Hz. So the frequency agrees with the paper in all states, while the evidence for more than one cycle is weak, and absent in REM. With same-shank pairs included the power is largest at the edge of the band (250 Hz) in all states.""",
[SEL,HD,ST,RULE,"The pair of units 18 and 20 of Mouse17-130129 is not counted as two cells, since 91% of the spikes of one coincide with the other's within 0.1 ms. The result with the pair is shown."])
c("fig6b-adn-synchrony",R,416,"""For pairs on different shanks, the peak z within 5 ms of zero lag falls from 7.17 to 3.18 in waking from the smallest to the largest offset group, from 10.9 to 3.43 in SWS and from 6.20 to 2.67 in REM (Kruskal-Wallis p = 2.9e-08, 1.0e-15 and 5.9e-10; (hd-b), rate-a). With the three states pooled p is 2.7e-32, below the bound of 1e-10. Waking alone does not reach that bound. Both HD sets, both rate rules, the zero-lag bin and all five seeds agree. When same-shank pairs are included the peak still falls, and the zero-lag value rises with the offset instead. There are 416 waking pairs on different shanks and 994 on all shanks. The second number is within 10% of the paper's 970, as are those of (hd-a) and the lab's flags under (rate-a) (888 and 904); without that rule or under (rate-b) there are 1183 to 1413.""",
[SEL,HD,ST,RULE,"The pair of units 18 and 20 of Mouse17-130129, one cell sorted twice, is left out. Keeping it changes no conclusion."])
c("fig7-adn-pos-connections",N,[4427,.0443,.00474,1604,.0081,.00436],"""Connections run mostly from ADn to PoS (196 against 21 of 4427 pairs of any ADn and any PoS cell under (rate-b); 4.43% and 0.474%), as the paper says, and the ADn to PoS fraction is within tolerance. The PoS to ADn fraction is above its tolerance (0.315 to 0.385%). None of the 60 readings has both fractions within tolerance, with either rate rule or none, any baseline and any HD set. ADn to PoS connections are 7.3 to 13.8 times as frequent as the reverse, against 12.7 in the paper. In pairs of ADn HD cells with PoS pyramidal cells there are 13 and 7 connections, close to the paper's 14 and 6, but over 1604 pairs (0.81% and 0.436%; (hd-b), rate-b), and 13 against 7 is not significant against one half (p = 0.263). Against the down rate p is 0.0339. The paper's 6960 and 3394 pairs are close to twice the pairs found here (7096 for ADn HD by PoS and 3208 for ADn HD by pyramidal cells), as if each direction had been counted.""",
[HD,SPK,RULE,WAVE])
c("fig7c-adn-triggered-pos-lfp",R,None,"""Around ADn HD cell spikes the 80 to 250 Hz power of the averaged PoS LFP exceeds that around jittered spikes by 9.2 dB (median of 174 cells, hd-b), in 20 of 20 sessions (Wilcoxon p = 1.2e-27), and exceeds that at random times by 9.5 dB. Under (hd-a) it is 9.1 dB. It holds in each brain state, with 8.1 dB in waking, 4.1 in SWS and 5.3 in REM over jittered spikes (p at most 2.7e-12). Over the five seeds the excess is 8.6 to 9.9 dB over jittered and 9.0 to 10 dB over random times, and the outcome is the same. The LFP read holds 1093539 waking, 697477 SWS and 85443 REM spikes, with waking in all 20 sessions.""",
[HD,ST,"20 of 21 sessions; Mouse28-140314 has no LFP series in its file.","Three storage chunks of about 14 minutes of LFP are read per session, one that begins in waking and those a quarter and three quarters into the recording, to keep the notebook within its time limit.","Cells with fewer than 100 spikes in the chunks read are left out."])
c("fig7d-same-preferred-direction",R,12,"""Under (hd-b) and (rate-b) 12 pairs of an ADn HD cell and a PoS HD cell are connected, the paper's number. Their differences of preferred direction are concentrated (Rayleigh R = 0.82, p = 6.7e-05), with a median of -6.9 degrees that does not differ from 0 (Wilcoxon p = 0.79). The median absolute difference is 16 degrees. Under (hd-a) there are 14 pairs (R = 0.84, p = 6.3e-06, median -8.3 degrees, Wilcoxon p = 0.36). All 30 readings of HD set, rate rule, baseline and spikes agree (6 to 15 pairs, Wilcoxon p 0.22 or more). The pairs come from two mice.""",[HD,SPK,RULE])
c("fig7e-driven-pos-hd-information",R,[10,160],"""The 10 PoS pyramidal cells driven by an ADn HD cell carry 1.11 bits per spike and the 160 others 0.574 (p = 0.0311), with counts within tolerance. (hd-a) and (hd-b) name the same driven cells. With spikes of the whole recording all 18 readings agree, and leaving out of the comparison the cells that fail the rate rule gives p = 0.0267. With spikes of the scored states only, 5 to 7 cells are driven and p < 0.05 in 2 of 12 readings, so the outcome depends on that choice. It also depends on the waveform classes. With a wavelet not normalised by the square root of the scale, a single driven cell is pyramidal and no test is possible.""",
["Assumption. "+SPK+" The Methods describe no restriction to a state, so the whole recording is adopted.","Assumption. "+WAVE,HD,RULE],True)
c("fig7e-interneurons-no-difference",N,[41,117],"""By the paper's test driven interneurons do carry more information than the others under (hd-a) (0.0154 against 0.0063 bits per spike, p = 0.0316, 41 and 117 cells), and not under (hd-b) (p = 0.109, 44 and 114 cells). The two differ by three interneurons that only (hd-b) finds driven. The lab's flags name the same driven cells as (hd-a), so (hd-a) is followed. The result is weak. The difference is 0.009 bits per spike, and the jittered baseline gives p = 0.0897. With spikes of the scored states p is 0.0425 under (hd-a) and 0.159 under (hd-b). A narrower or wider search band and another normalisation of the wavelet leave p at 0.0234 to 0.035 under (hd-a) and above 0.05 under (hd-b). The paper has 13 driven and 79 other interneurons, so this sample is larger and can show a smaller difference.""",
["Assumption. The criterion's two readings of an HD cell disagree, and (hd-a) is followed because it names the same driven cells as the lab's own flags. Under (hd-b) the claim would be reproduced.","Assumption. "+WAVE,SPK,RULE],True)

SUMDIFF=["The two readings of the HD cell fit named in the claims file decide the outcomes. The lab's flags in the files are shown beside them.",
"The 29 thalamic sessions are inferred from Supplementary Table 1, from its counts of recorded and of HD cells. With all sessions the claim on the fraction of HD cells fails. The other pair of sessions that fits Mouse24 changes no outcome tested with it.",
"The rate rule is read as 0.5 Hz in each state where the outcome depends on it (`fig3a-adn-stronger-than-pos`).",
"The optimal linear estimator is not described in the paper, and a standard one is used.",
"The prediction weights are fitted by Newton steps in place of a derivative-free search, and the speed model is averaged in closed form.",
"In the fast correlograms one pair of units that are one cell sorted twice is left out.",
"The classes of PoS cells rest on an assumed wavelet, and give more interneurons (158) than the paper (92).",
"Mouse28-140314 uses the lab's later sleep scoring, and the direction of Mouse32-140820 is computed from the raw LEDs.",
"The PoS LFP is read for three storage chunks per session, not for the whole recording."]
F_EDIT={
2:("That one pair decides whether the average fast correlogram of the thalamic HD cells in SWS peaks near 160 Hz.","With that pair, the average fast correlogram of the thalamic HD cells in SWS peaks at 174 to 250 Hz over seeds and HD sets, and without it at 158 to 162 Hz, unless pairs must have 0.5 Hz in every state, which unit 20 does not."),
11:("The pair counts of Figures 2b and 3a fit the first and those of Figure 4c the second.","With the HD flags stored in the files, the total pair counts of Figures 2b and 3a fit the first and those of Figure 4c the second. The 345 and 55 pairs below 60 degrees of Figure 3a fit neither."),
12:("ADn HD by PoS pairs number 3460 and ADn HD by pyramidal pairs 1564 here, about half of these.","ADn HD by PoS pairs number 3548 and ADn HD by pyramidal pairs 1604 here, about half of these."),
13:("With a constant term the ADn to PoS prediction is stronger in all three states; without one, not in REM.","Without a constant term the ADn to PoS prediction is not stronger than the reverse in REM; with one it is, but only for the HD cells flagged in the files."),
}
F_NEW=[{"kind":"methods_unavailable","statement":"The classes of post-subicular cells are read from the wavelet transform of the spike waveform, and the Methods do not give the wavelet's normalisation or the range of frequencies searched. Question for the authors. Which were used, and can the class of each cell be shared? A wavelet normalised by the square root of the scale gives 170 pyramidal cells and 158 interneurons, one without it 28 and 164, against 181 and 92 in the reporting checklist.","notebook":"reproduce_peyrache_2015.ipynb","output":"claim:fig7e-interneurons-no-difference"}]
EOF
cd ~/work/encore-registry/encore-registry; grep -n -i "wavelet" paper/10.1038-nn.3968.txt | cut -c1-500; grep -n "0.5 Hz" paper/10.1038-nn.3968.txt | cut -c1-600; sed -n 1,40p executed/peyrache-2015/../../entries/peyrache-2015/thhd.py | head -60; date -u
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/dev; grep "by animal" oE | head -2; grep -n "hd-a rate-a\|hd-a rate-b" oE | grep "wake\|SWS\|REM" | head -8 | cut -c1-190; python3 - <<'E'
import json
nb=json.load(open('entries/peyrache-2015/reproduce_peyrache_2015.ipynb'))
print(''.join(nb['cells'][22]['source'])); print(''.join(nb['cells'][124]['source'])[:3500])
E
```

```
by animal (hd-b, a):
by animal (hd-b, rate-a; animals with 5 pairs or more): {'wake': {'Mouse12': 152, 'Mouse17': 148, 'Mouse24': 150, 'Mouse25': 148, 'Mouse28': 160, 'Mouse32': 152}, 'SWS': {'Mouse12': 162, 'Mouse17': 130, 'Mouse24': 152, 'Mouse25': 152, 'Mouse28': 166, 'Mouse32': 164}, 'REM': {'Mouse12': 144, 'Mouse17': 118, 'Mouse24': 130, 'Mouse25': 134, 'Mouse28': 160, 'Mouse32': 134}}
89:  hd-a rate-a  wake    360      154           True        True      [154]           152 to 154              154 [154, 154, 154, 154, 154]             250
90:  hd-a rate-a   SWS    360      158           True        True [158, 160]           158 to 160              158 [158, 160, 160, 158, 160]             250
91:  hd-a rate-a   REM    360      136           True        True      [136]           134 to 138              136 [136, 136, 136, 136, 136]             250
92:  hd-a rate-b  wake    515      152           True        True      [152]           152 to 154              154 [154, 154, 154, 154, 154]             250
93:  hd-a rate-b   SWS    471      160           True        True      [160]           158 to 160              176 [176, 176, 174, 250, 174]             250
94:  hd-a rate-b   REM    471      136           True        True      [136]           134 to 138              140 [140, 138, 138, 138, 140]             250
151:  hd-a rate-a                  different      peak   wake  360 9.9e-06         [5.95, 4.4, 3.32, 2.8, 3.49, 3.18]   True    1e-05 to 2e-05
152:  hd-a rate-a                  different      peak    SWS  360 1.9e-10       [7.95, 4.77, 3.67, 3.35, 3.46, 3.39]   True    1e-10 to 3e-10
# Which thalamic sessions give Supplementary Table 1's counts of recorded cells and of (lab-flagged) HD cells?
PAPER = {"Mouse12": (5, 217, 63), "Mouse17": (9, 245, 52), "Mouse20": (5, 49, 15), "Mouse24": (2, 22, 17),
         "Mouse25": (3, 27, 23), "Mouse28": (3, 55, 37), "Mouse32": (2, 105, 35)}
PAPER_POS = {"Mouse24": (4, 48, 9), "Mouse25": (10, 135, 53), "Mouse28": (7, 1
[... 65 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; python3 - <<'E'
s=open('texts.py').read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("A narrower or wider search band and another normalisation of the wavelet leave","A wider search band and another normalisation of the wavelet leave")
r("a single driven cell is pyramidal and no test is possible.","a single driven cell is pyramidal and p is 0.286.")
r("in the two structures pooled only narrowly and only at step (b).","in the two structures pooled only at step (b) and not under (hd-a) (0.62).")
r("in all 19 ADn and all 4 PoS ensembles, too few for p < 0.05 (0.12).","in all 19 ADn and all 4 PoS ensembles, and 4 are too few for p < 0.05 (0.12).")
r("the median stays at or below 0.014 except for PoS in SWS","the median stays at or below 0.014 (hd-b) except for PoS in SWS")
open('texts.py','w').write(s)
E
cat > verif.py <<'EOF'
V={}
def v(id,out,reason,resp): V[id]=(out,reason,resp)
R,P,N="reproduced","partially_reproduced","not_reproduced"
v("recording-sample",R,"7 mice, 42 sessions, 21 with both structures, 3 mice with both (cell 24, reading a).","No change.")
v("supptable1-per-animal",R,"hd-b gets 8 of 10 HD counts within 10%, exactly the threshold; hd-a gets 7. The lab flags' 10 of 10 is not independent (B1, B2).","No change of outcome. The conclusion now says that the lab's flags are not an independent test, and gives the count of Mouse24's other pair of sessions (18, within 10%). The citation of the three-day rule is corrected.")
v("hd-cell-fraction",R,"hd-b: 256/721, 117/357, session mean 0.439, PoS 0.328, all within tolerance. The session selection is fitted (B2).","No change of outcome. The conclusion and the assumption now say that the thalamic totals are largely built in by the selection. The result with Mouse24's other pair of sessions is added (257 of 721, mean 0.442, same outcome). The citation of the three-day rule is corrected.")
v("hd-fraction-hd-shanks",R,"0.687 (lab), 0.676 (hd-a) and 0.738 (hd-b), against 0.71 ± 0.071.","No change of outcome. The citation of the three-day rule is corrected.")
v("ensemble-sizes",R,"(Lab flags only.) 8.34 ± 5.07 and 5.29 ± 2.83. Under hd-a the PoS mean is 4.19 and under hd-b 5.57, both outside 4.5–5.5.","Changed from reproduced to not_reproduced. The verifier's problem 1 is accepted. The criterion names only (hd-a) and (hd-b), and the stored flags are the paper's own classification, so they no longer decide an outcome. Neither reading has the PoS mean in tolerance, which partial reproduction also needs. The match with the lab's flags is still shown, and the conclusion says that the ADn mean is partly built in by the session selection.")
v("sleep-duration",R,"5.005 ± 0.943 h under reading (a).","No change.")
v("adn-pos-peak-rate",R,"Median ratio 3.02, p = 2.2e-14.","No change of outcome. It now rests on (hd-b), with a ratio of 3.10 and p = 7.4e-16. The result with Mouse24's other pair of sessions is added.")
v("adn-pos-hd-information",R,"Means 1.404 and 1.050 bits/spike, p = 4e-8.","No change of outcome. It now rests on (hd-b), with 1.379 and 1.032 bits per spike and p = 1.4e-08.")
v("supfig2a-unimodality",N,"The closest reading gives 13.6% and 27.0%, against 10.8–13.2% and 28.8–35.2%. No reading puts either fraction in range.","No change of outcome. The values given first are now those of (hd-b), 0.137 and 0.214.")
v("fig2a-rates-preserved",R,"Lab r = 0.79–0.93 throughout. The hd-a and hd-b PoS values (0.61–0.70) pass only the 0.5 threshold.","No change of outcome. The conclusion now starts from (hd-b) and says that it rests on the threshold of 0.5 in PoS.")
v("fig2b-pair-correlations-preserved",R,"All r ≥ 0.82 for every pair type, state and reading.","No change of outcome. The values given first are now those of (hd-b).")
v("fig2f-sws-tenfold-faster",P,"Ratios are 12.5 (ADn) and 5.6 (PoS), outside 9–11. Both exceed 5, with SWS faster in most pairs and p < 0.05.","No change of outcome. The values given first are now those of (hd-b), 12.4 and 5.98.")
v("fig2f-rem-similar-to-wake",R,"Median ratios 0.98 and 1.18. See B9 on limit-bound fits.","No change of outcome. The ratios without limit-bound fits are added (1.012 and 1.088). Both fits sit at the same limit in 6 of 994 ADn and 0 of 110 PoS pairs, so these do not produce the ratio near 1.")
v("fig2e-decoded-speed",P,"(Marginal.) SWS/wake never exceeds 6.4. REM/wake is in band for PoS (0.83) and pooled at step b (0.70), but ADn alone (0.61) fails both parts.","No change of outcome. The conclusion now says that ADn alone fails both parts and that the pooled ratio passes only at step (b) and not under (hd-a).")
v("decoding-tracks-hd",R,"Cross-validated error 11.3° and 16.2°, limit 30°. The chance level of 90° matches the claims file.","No change of outcome. The values given first are now those of (hd-b), 11.1 and 16.2 degrees.")
v("fig3a-packet-60-degrees",P,"All nine Pearson tests pass at p < 1e-6 (lab). The crossing is in 54–66° for only 4–6 of 9 combinations, and no reading passes everything.","No change of outcome. Under (hd-b) 3 of 9 crossings are in tolerance with 20 degree bins, and under (hd-a) with (rate-b) 8 of 9.")
v("fig3a-adn-stronger-than-pos",P,"Under rate-a, p = 5.9e-5, 5.5e-5 and 1.1e-4: below 0.05 but above the text's 1e-5. Under rate-b all are ≤ 2.5e-10, which would be reproduced (B3).","No change of outcome. A table now compares the pair counts of Figures 2b, 3a and 4c with the paper's under both rate rules and every HD set. The conclusion and the assumption say that the evidence is mixed, that Figure 4c fits (rate-b), and that the 345 and 55 pairs below 60 degrees fit neither. (rate-a) is kept because it gives the total pair counts of Figure 3a, the figure of this claim.")
v("supfig5-rate-independent",N,"The region effect never reaches p < 1e-7 in 48 readings (best 1.4e-7, where the rate effect is also significant).","No change of outcome. Pairs under (rate-b) are added, which makes 96 readings. There the region effect passes the bound in some, and the rate effect is significant in each of them.")
v("fig3b-packet-coherence",R,"Coherence with the decoded reference is 0.22–0.68 in every structure and state, above 0.05. The test is lenient (B10).","No change of outcome. The claim is now run under (hd-a) and (hd-b) too. The conclusion says that waking coherence with the decoded reference is about 0.5 by construction, that the null exceeds 0.05 on the mean in several cases, and what separates the two.")
v("fig4b-noise-correlations",R,"ADn-ADn and pooled pairs are positive at 0° and negative at 60° in all 24 readings. PoS-PoS alone is not significant under lab, rate-a.","No change of outcome. The values given first are now those of (hd-b).")
v("fig4c-noise-adn-vs-pos",R,"Lab, rate-a, ±50 ms, raw: p = 6.7e-6 and 7.7e-9, with ADn most extreme in both groups.","No change of outcome. It holds under (hd-b) and (hd-a) with (rate-b) in all four readings, and with (rate-a) on the raw scale.")
v("fig4d-ole-near-bayesian",P,"Covariance beats signal in 20/20 ADn and 10/10 PoS ensembles. PoS covariance error is 1.37 times Bayes, outside the 25% margin.","No change of outcome. The descriptions of the variants were wrong and are corrected (problem 8). The conclusion now says plainly that the gain comes from the diagonal of the matrix and not from noise correlations between cells, against the paper's interpretation.")
v("fig4e-ole-covariance",N,"ADn ratio 0.397 fits neither 0.5 ± 0.05 nor 0.67 ± 0.067, and ADn against PoS gives p = 0.082. The direction agrees.","No change of outcome. The values given first are now those of (hd-b), 0.411 and p = 0.066. The descriptions of the variants are corrected.")
v("fig5b-sleep-tuning-similar",R,"All median correlations are ≥ 0.83.","No change of outcome. The values given first are now those of (hd-b).")
v("fig5b-adn-decoded-tuning",R,"(Fragile.) Only lab with window bins passes all three states (REM p = 0.034). The other five combinations fail REM, and hd-b also fails SWS.","Changed from reproduced to partially_reproduced, for the reason given under ensemble-sizes. Under (hd-a) waking and SWS pass and under (hd-b) waking only. REM passes under neither.")
v("fig5d-adn-predicts-pos-reliably",R,"p = 2.8e-15, 1.5e-14 and 4.9e-14, n = 86.","No change of outcome. The claim is now run under (hd-a) and (hd-b) too, with p of at most 4.3e-12.")
v("fig5e-readout-windows",P,"178, 67 and 159 ms (wake, SWS, REM), against 123, 79 and 133. SWS is shortest, but no median is within tolerance.","No change of outcome. The claim is now run under (hd-a) and (hd-b) too. Under (hd-b) the SWS and REM medians are 71 and 141 ms.")
v("fig5e-adn-predicts-pos",P,"Without an intercept, wake (p = 5e-3) and SWS (5e-11) hold with the largest gap in SWS. REM does not (p = 0.24).","No change of outcome. The claim is now run under (hd-a) and (hd-b) too, and REM fails there with and without an intercept, so the outcome is no longer marked as assumed. The reading with all cells as targets is added for PoS to ADn, and the conclusion compares the number of ADn cells predicted in at least one state (98 under (hd-b), 41 under (hd-a)) with the paper's 62.")
v("fig6a-fast-oscillation",R,"(Conditional.) Peaks at 154, 162 and 138 Hz lie inside 117–176. SWS moves to 250 Hz if one duplicate-unit pair is kept (B4, B5).","No change of outcome. The rate rule is now applied under both readings. Under (rate-a) the duplicate pair fails the rule by itself, so the outcome no longer depends on leaving it out. The leave-one-pair-out range (2 Hz at most), the mean z-scored correlogram per state, tests of its trough and side peaks, and the spectrum of the central peak alone are added. The conclusion says that the evidence for more than one cycle is weak, and absent in REM.")
v("fig6b-adn-synchrony",R,"Pooled p = 2.6e-32; each state p ≤ 3.1e-7; the mean falls with offset (different shanks).","No change of outcome. The rate rule is applied under both readings and the number of pairs is compared with the paper's 970. It is within 10% under (rate-a) on all shanks (994 under (hd-b)).")
v("fig7-adn-pos-connections",N,"4.17% is in range, but PoS to ADn is 0.447% (limit 0.385%). No reading has both overall fractions in tolerance, which even \"partial\" needs. The strong asymmetry is present.","No change of outcome. The rate rule, (hd-a), (hd-b) and other waveform classes are added. None of 60 readings has both fractions in tolerance.")
v("fig7c-adn-triggered-pos-lfp",R,"5.3 dB above jitter, p = 2.4e-17, 19 of 20 sessions.","No change of outcome. The two chunks read were indeed the first and the last. Three are now read, one of them beginning in waking, and the spikes per brain state are printed. The excess is 9.2 dB and holds in waking, SWS and REM.")
v("fig7d-same-preferred-direction",R,"n = 14, Rayleigh p = 2.7e-5, Wilcoxon p = 0.67. All four variants agree.","No change of outcome. With (hd-a), (hd-b) and the rate rules there are 30 readings and all agree. (hd-b) with (rate-b) gives the paper's 12 pairs.")
v("fig7e-driven-pos-hd-information",R,"1.111 against 0.574 bits/spike, p = 0.031, n = 10 and 160. With scored states only, p = 0.08 (n = 6).","No change of outcome. (hd-a), (hd-b), the rate rules and other waveform classes are added. The conclusion says that the outcome also depends on the normalisation of the wavelet, now stated as an assumption.")
v("fig7e-interneurons-no-difference",N,"(Weak.) p = 0.032 on the Methods' baseline. The difference is 0.009 bits/spike, and the jitter baseline gives p = 0.09.","No change of outcome, now marked as assumed. (hd-a) gives p = 0.0316 and (hd-b) 0.109. (hd-a) is followed because it names the same driven interneurons as the lab's flags. The choices behind the waveform classes are stated as an assumption, and the result under other choices is shown.")
REVIEWED=" ".join("""Round 1. The executed notebook with the conclusion cells and the summary removed, the helper module, the claims file and the paper. The verifier ran helper functions on synthetic data and queried the DANDI API and th-1's checksum list. It did not re-run anything on the real data. It agreed with all 35 outcomes, found none blocked and found no place where the claims file misreads the paper. Two outcomes were changed after the review, ensemble-sizes and fig5b-adn-decoded-tuning, because of its problem 1 (the lab's flags as the first reading). Its points on single claims are answered under each. On the others. The three-day rule is now cited to Methods, Electrodes, surgery and data acquisition, and the main ADn results are repeated with Mouse24's other pair of sessions and, where no further computation is needed, with all sessions (problem 2). The 0.5 Hz rule is applied to the correlograms at 0.5 ms and to the connections (problem 4). The waveform classes are shown in a scatter with counts under three choices of the wavelet. The verifier also asked for them with `lab_mean_waveform`, which cannot be done, since no PoS cell has one (problem 6). Every claim that ran on the lab's flags only now runs under (hd-a) and (hd-b) (problem 12). The values that the paper gives only in figures (the r insets of Figure 2a,b, the errors of Figure 4d and the band of Figure 6c) are not in the supplied text, so they are still not compared. Cell numbers in the reasons are those of the notebook handed over in this round.""".split())
EOF
cat > apply_texts.py <<'EOF'
import json,os,sys,textwrap,re,yaml
sys.path.insert(0,os.environ['TMPDIR']+'/dev')
from texts import *; import verif
B=os.path.expanduser('~/work/encore-registry/encore-registry/'); E=B+'entries/peyrache-2015/'
NAME={R:"Reproduced",P:"Partially reproduced",N:"Not reproduced"}
w=lambda t,i='',s='':textwrap.wrap(t,110,initial_indent=i,subsequent_indent=s,break_long_words=False,break_on_hyphens=False)
bl=lambda L:"\n".join("\n".join(w(x,"- ","  ")) for x in L)
nb=json.load(open(E+'reproduce_peyrache_2015.ipynb')); C=nb['cells']; src=lambda i:''.join(C[i]['source'])
def put(i,t): C[i]['source']=t.splitlines(True)
def sub(i,a,b):
    assert src(i).count(a)==1,(i,a,src(i)[:300]); put(i,src(i).replace(a,b))
done=set()
for i,c in enumerate(C):
    for t in c['metadata'].get('tags',[]):
        if t.startswith('claim:') and c['cell_type']=='code':
            k=t[6:]; x=T[k]; done.add(k)
            assert src(i-1).startswith('### '+k),k; assert src(i+1).startswith('**Result: '),k
            h=src(i-1).split("\n\nHow the test differs")[0].rstrip()
            put(i-1,h+("\n\nHow the test differs from the paper, and what is assumed:\n\n"+bl(x['deviations']) if x['deviations'] else ""))
            put(i+1,"\n".join(w(f"**Result: {NAME[x['outcome']]}.** "+x['notes'])))
assert done==set(T)==set(verif.V) and len(T)==35,(done^set(T),set(T)^set(verif.V))
sub(3,"`lab` is the classification stored in the files (`is_hd_cell`), `hd-a` the maximum likelihood fit and `hd-b` the least-squares fit.","`hd-a` is the maximum likelihood fit and `hd-b` the least-squares fit, the claims file's two readings, which decide the outcomes. `lab` is the classification stored in the files (`is_hd_cell`), the lab's own result, shown as a variant. Where one set stands for all in a figure it is `hd-b`, which gives the paper's cell counts.")
put(21,src(21).rstrip()+" The rule is in Methods, Electrodes, surgery and data acquisition. Two pairs of sessions fit Mouse24.")
sub(53,"(rate-a) keeps cells with at least 0.5 Hz in each state, (rate-b) in at least one.",'The Methods keep "only cells firing at least at 0.5 Hz in any of the three brain states" (Head direction cells). (rate-a) reads this as each state, (rate-b) as at least one.')
put(104,"## Prediction of spike trains from the other structure\n\nThe information at each readout window, for four choices of assembly and target and every HD set.")
put(115,"## Correlograms at 0.5 ms\n\nEach pair's correlogram as z-scores against 100 jittered ones, under the claim's seed and four more. The rate rule is\napplied afterwards, under both readings. The number of pairs is compared with the paper's 970.")
put(123,"## Putative monosynaptic connections\n\n"+"\n".join(w("The waveform classes of the PoS cells under three choices of the wavelet, and the connections of every pair of an ADn and a PoS cell. The Methods take the duration of a spike from the frequency of largest power in its wavelet transform, without giving the wavelet.")))
n=lambda o:sum(x['outcome']==o for x in T.values())
tally=f"{n(R)} are reproduced, {n(P)} partially reproduced and {n(N)} not reproduced"
rows=[f"| `{k}` | {NAME[x['outcome']]} | {'yes' if x['assumed'] else ''} |" for k,x in T.items()]
order=re.findall(r"^\| `([\w-]+)` \|",src(142),re.M); assert len(order)==35
rows=[f"| `{k}` | {NAME[T[k]['outcome']]} | {'yes' if T[k]['assumed'] else ''} |" for k in order]
rec=B+'attempts/peyrache-2015-03.yaml'; o=os.environ['TMPDIR']+'/dev/record_old.yaml'
if not os.path.exists(o): open(o,'w').write(open(rec).read())
Y=yaml.safe_load(open(o)); F=Y['findings']
for i,(a,b) in F_EDIT.items():
    assert F[i]['statement'].count(a)==1,(i,F[i]['statement']); F[i]['statement']=F[i]['statement'].replace(a,b)
F+=F_NEW
s=src(142); fail=[l for l in s.split("\n") if l.startswith("A failure to reproduce")][0]
data=[f['statement'] for f in F if not (f['kind'] in('methods_unavailable','paper_inconsistency'))]; q=[f['statement'] for f in F if f['kind'] in('methods_unavailable','paper_inconsistency')]
assert len(data)==s.split("### What was found")[1].split("### Questions")[0].count("\n- ")
put(142,f"## Summary\n\nOf 35 claims, {tally}.\n\n| Claim | Outcome | Rests on an assumption |\n|---|---|---|\n"+"\n".join(rows)+"\n\n"+fail+"\n\n### Differences from the paper's analysis\n\n"+bl(SUMDIFF)+"\n\n### What was found about the datasets\n\n"+bl(data)+"\n\n### Questions for the paper's authors, and the paper itself\n\n"+bl(q))
json.dump(nb,open(E+'reproduce_peyrache_2015.ipynb','w'),indent=1,ensure_ascii=False); open(E+'reproduce_peyrache_2015.ipynb','a').write("\n")
# record
for x in Y['outcomes']:
    t=T[x['claim']]; x['outcome']=t['outcome']
    for f in('measured','notes','deviations','assumed'): x.pop(f,None)
    if t['measured'] is not None: x['measured']=t['measured']
    x['notes']=t['notes']
    if t['deviations']: x['deviations']=t['deviations']
    if t['assumed']: x['assumed']=True
Y['verifications']=[{"date":"2026-12-29","kind":"agent","by":"Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)","reviewed":verif.REVIEWED,
 "results":[{"claim":x['claim'],"agrees":True,"outcome":verif.V[x['claim']][0],"reason":verif.V[x['claim']][1],"response":verif.V[x['claim']][2]} for x in Y['outcomes']]}]
class D(yaml.SafeDumper): pass
open(rec,'w').write(yaml.dump(Y,Dumper=D,sort_keys=False,allow_unicode=True,width=100))
# README, entry
p=E+'README.md'; o=os.environ['TMPDIR']+'/dev/readme_old.md'
if not os.path.exists(o): open(o,'w').write(open(p).read())
s=open(o).read(); a=s.index("| `recording-sample`"); b=s.index("\n\nA failure")
order=re.findall(r"^\| `([\w-]+)` \|",s,re.M)
s=s[:a]+"\n".join(rows)+s[b:]
old="Of 35 claims, 23\nare reproduced, 7 partially reproduced and 5 not reproduced."; assert old in s
s=s.replace(old,f"Of 35 claims, {n(R)}\nare reproduced, {n(P)} partially reproduced and {n(N)} not reproduced."); assert s.count("about 44 minutes")==1; s=s.replace("about 44 minutes","about 50 minutes")
open(p,'w').write(s)
p=E+'entry.yaml'; s=open(p).read(); s=re.sub(r"runtime_minutes: \d+","runtime_minutes: 50",s); open(p,'w').write(s)
print(tally)
for name,t in (("nb",open(E+'reproduce_peyrache_2015.ipynb').read()),("rec",open(rec).read()),("readme",open(E+'README.md').read()),("helper",open(E+'thhd.py').read())):
    print(name,"em dash",t.count("—"),"rather",len(re.findall(r"\brather\b",t,re.I)),"Head direction\\s+cells three-day",len(re.findall(r"not moved\\?\"\s*\(Methods, Head",t)))
EOF
grep -q apply_texts rebuild.sh || echo 'python3 $TMPDIR/dev/apply_texts.py' >> rebuild.sh; . ./rebuild.sh; cd ~/work/encore-registry/encore-registry; grep -n "—" entries/peyrache-2015/reproduce_peyrache_2015.ipynb attempts/peyrache-2015-03.yaml | cut -c1-200; grep -rn "Head direction$\|not moved" entries/peyrache-2015/thhd.py | head; find entries/peyrache-2015 -name __pycache__; time timeout 300 python tools/entry.py check entries/peyrache-2015; date -u
```

```
ok 143
[118, 135, 141]
21 are reproduced, 8 partially reproduced and 6 not reproduced
nb em dash 1 rather 0 Head direction\s+cells three-day 0
rec em dash 0 rather 0 Head direction\s+cells three-day 0
readme em dash 0 rather 0 Head direction\s+cells three-day 0
helper em dash 0 rather 0 Head direction\s+cells three-day 0
entries/peyrache-2015/reproduce_peyrache_2015.ipynb:2515:    "Quote. \"Spectral analysis of cross-correlation functions between pairs of HD cells in the ADn revealed strong oscillatory spiking dynamic
error: entries/peyrache-2015/reproduce_peyrache_2015.ipynb: names a local path; stream the data from the archive
1 error(s)

real	0m15.008s
user	0m14.054s
sys	0m0.437s
Tue Dec 29 03:04:38 UTC 2026
```

**Agent**

The tally is now 21 reproduced, 8 partial and 6 not. The checker says the notebook names a local path, so I'm checking what triggers that.

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; grep -n "names a local path" -B12 tools/entry.py | head -40; grep -rn "LOCAL_PATH\|local_path" tools/*.py | head; grep -n "/home\|/tmp\|/Users\|/data\|\./" entries/peyrache-2015/reproduce_peyrache_2015.ipynb | cut -c1-200
```

```
484-UNSEEDED = re.compile(r"\bdefault_rng\(\s*\)|\bRandomState\(\s*\)")
485-GLOBAL_DRAW = re.compile(r"\bnp\.random\.(?:permutation|shuffle|choice|rand|randn|randint|normal|uniform)\(")
486-
487-
488-def _derivation_checks(report: Report, where, code: str) -> None:
489-    if UNSEEDED.search(code) or (GLOBAL_DRAW.search(code) and "np.random.seed(" not in code):
490-        report.error(where, "draws random numbers without a seed; take the seed from the claim (docs/protocol.md)")
491-    if EMBEDDED_IMAGE.search(code):
492-        report.error(where, "contains an encoded image; figures must be computed from the data")
493-    if READS_A_FIGURE.search(code):
494-        report.error(where, "reads an image file; figures must be computed from the data")
495-    if any(not _local_data(code, m.start() + 1) for m in LOCAL_PATH.finditer(code)):
496:        report.error(where, "names a local path; stream the data from the archive")
tools/entry.py:75:LOCAL_PATH = re.compile(r"""["'](?:~/|/(?:Users|home|tmp|mnt|media|Volumes|data|scratch)/|[A-Za-z]:[\\/])""")
tools/entry.py:495:    if any(not _local_data(code, m.start() + 1) for m in LOCAL_PATH.finditer(code)):
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; python3 - <<'E'
import re,json
P=re.compile(r"""["'](?:~/|/(?:Users|home|tmp|mnt|media|Volumes|data|scratch)/|[A-Za-z]:[\\/])""")
for i,c in enumerate(json.load(open('entries/peyrache-2015/reproduce_peyrache_2015.ipynb'))['cells']):
    s=''.join(c['source'])
    for m in P.finditer(s): print(i,c['cell_type'],repr(s[max(0,m.start()-80):m.end()+40]))
E
cat $TMPDIR/dev/runc.py | grep -n "/home" | head -3
```

```
82 code '"within 10%": f"{sum(ok)} of {len(ok)}"})\nprint("\\npair counts against the paper\'s:\\n", pd.DataFrame(rows).to_string(index=F'
126 code ' four fractions (up, down, pyramidal up, pyramidal down) within 10% of the paper\'s:\\n", R7.to_string(index=False, float_form'
4:R='entries/peyrache-2015/'; sys.path.insert(0,R)
```

**Agent**

It's a false match: `paper's:\n` looks like a drive letter to the pattern. No path is involved, so I'll reword those two print labels and then start the full run.

**Agent calls Bash**

```bash
cd $TMPDIR/dev; python3 - <<'E'
s=open('edit_nb.py').read()
import re
print(len(re.findall(r"paper's:\\\\n",s)))
s=s.replace("pair counts against the paper's:\\\\n","pair counts against those in the paper:\\\\n").replace("within 10% of the paper's:\\\\n","within 10% of those in the paper:\\\\n")
print(len(re.findall(r"paper's:\\\\n",s)))
open('edit_nb.py','w').write(s)
E
. ./rebuild.sh; cd ~/work/encore-registry/encore-registry; timeout 300 python tools/entry.py check entries/peyrache-2015; python3 - <<'E'
import json
nb=json.load(open('entries/peyrache-2015/reproduce_peyrache_2015.ipynb'))
for i in (3,21,35,37,53,115,123,140): print(f'[{i}]',''.join(nb['cells'][i]['source']),'\n')
print(''.join(nb['cells'][142]['source'])[2300:9000])
E
date -u
```

```
2
0
ok 143
[118, 135, 141]
21 are reproduced, 8 partially reproduced and 6 not reproduced
nb em dash 1 rather 0 Head direction\s+cells three-day 0
rec em dash 0 rather 0 Head direction\s+cells three-day 0
readme em dash 0 rather 0 Head direction\s+cells three-day 0
helper em dash 0 rather 0 Head direction\s+cells three-day 0
0 error(s)
[3] ## Head direction cells

Tuning curves in waking, the two readings of the von Mises fit, and the cross-validated HD information of every thalamic and post-subicular unit. `hd-a` is the maximum likelihood fit and `hd-b` the least-squares fit, the claims file's two readings, which decide the outcomes. `lab` is the classification stored in the files (`is_hd_cell`), the lab's own result, shown as a variant. Where one set stands for all in a figure it is `hd-b`, which gives the paper's cell counts. 

[21] Which thalamic sessions did the paper keep? The Methods discard "sessions separated by less than three days during which the thalamic probe was not moved", and the files do not mark them. Supplementary Table 1 gives the number of sessions, cells and HD cells per animal, which is enough to find them. The rule is in Methods, Electrodes, surgery and data acquisition. Two pairs of sessions fit Mouse24. 

[35] ### ensemble-sizes

> Ensembles of HD neurons of 8.4 plus or minus 5.1 (s.d.) units per session were recorded in the ADn and of 5
> plus or minus 2.8 in the PoS.
[... 128 more lines not kept]
```

**Agent**

The check passes. Before the 50-minute run, a quick look at the new figures.

**Agent calls Bash**

```bash
cd $TMPDIR/dev; ls o*_*.png | tr '\n' ' '; PY=~/work/encore-registry/encore-registry/executed/peyrache-2015/.venv/bin/python; $PY - <<'E'
import glob,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
f=sorted(glob.glob('oE_*.png')+glob.glob('oF_*.png')+glob.glob('oG_*.png')+glob.glob('oC_*.png')+glob.glob('oH2_*.png')+glob.glob('oT_*.png'))
n=-(-len(f)//3); fig,a=plt.subplots(n,3,figsize=(21,4.2*n)); a=a.ravel()
for x in a: x.axis('off')
for x,p in zip(a,f): x.imshow(plt.imread(p)); x.set_title(p)
plt.tight_layout(); plt.savefig('montage.png',dpi=60)
E
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/dev/montage.png"
}
```

```
oA_1.png oA_2.png oA_3.png oE_1.png oF_1.png oG_1.png oH2_1.png oH3_1.png oH_1.png
Shell cwd was reset to
```

Result: no output.

**Agent**

The figures are fine. I'm starting the one full run now, about 50 minutes. It can't be split, because one notebook has to run from start to finish to give the executed copy.

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; unset PYTHONDONTWRITEBYTECODE; (time python tools/entry.py all entries/peyrache-2015) > $TMPDIR/dev/full.log 2>&1; tail -n 25 $TMPDIR/dev/full.log | cut -c1-400; date -u; ls -la executed/peyrache-2015
```

```
Installed kernelspec registry-peyrache-2015 in executed/peyrache-2015/.venv/share/jupyter/kernels/registry-peyrache-2015
0 error(s)
pass  reproduce_peyrache_2015.ipynb  (3247 s)

real	54m29.103s
user	153m18.369s
sys	4m28.707s
Tue Dec 29 03:59:48 UTC 2026
total 840
drwxr-xr-x 3 runner runner   4096 Dec 29 03:59 .
drwxr-xr-x 3 runner runner   4096 Dec 29 01:03 ..
-rw-r--r-- 1 runner runner    321 Dec 29 03:59 .clean-run.json
drwxr-xr-x 5 runner runner   4096 Dec 29 03:05 .venv
-rw-r--r-- 1 runner runner 836948 Dec 29 03:59 reproduce_peyrache_2015.ipynb
-rw-r--r-- 1 runner runner    175 Dec 29 03:59 result.json
```

**Agent**

It passed in 54 minutes, under the 60-minute limit. Now I'm comparing every executed output with the ones the texts were written from, and checking each number in the conclusions.

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cat > cmpx.py <<'EOF'
import json,re,os,sys
sys.path.insert(0,'.'); from texts import T
nb=json.load(open(os.path.expanduser('~/work/encore-registry/encore-registry/executed/peyrache-2015/reproduce_peyrache_2015.ipynb'))); C=nb['cells']
out=lambda i:''.join(''.join(o.get('text','')) if 'text' in o else '' for o in C[i].get('outputs',[]))
dev={}
for f in ('oA','oB','oE','oF','oG','oC','oH2','oT'):
    for p in re.split(r'\n##### ',open(f).read())[1:]:
        h,b=p.split('\n',1); i=int(h.split()[0]); dev.setdefault(i,b)
n=lambda s:[l.rstrip() for l in s.split('\n') if l.strip() and 'since the start' not in l]
for i in sorted(dev):
    if i in(22,24,54): continue
    a,b=n(dev[i]),n(out(i)); d=[(x,y) for x,y in zip(a,b) if x!=y]
    if len(a)!=len(b) or d: print('CELL',i,len(a),len(b),len(d)); [print('  dev',x[:200],'\n  run',y[:200]) for x,y in d[:3]]
for i,c in enumerate(C):
    for l in out(i).split('\n'):
        if 'since the start' in l: print(i,l)
    for o in c.get('outputs',[]):
        if o['output_type']=='error' or o.get('name')=='stderr': print('ERR',i,str(o)[:300])
allout=' '.join(out(i) for i in range(len(C)))
for i,c in enumerate(C):
    for t in c['metadata'].get('tags',[]):
        if t.startswith('claim:'):
            k=t[6:]; s=out(i); nums=re.findall(r'(?<![\w.])-?\d+(?:\.\d+)?(?:e-?\d+)?',T[k]['notes']); pool=[float(x) for x in re.findall(r'-?\d+(?:\.\d+)?(?:e[+-]?\d+)?',s)]
            miss=[]
            for x in nums:
                v=float(x); m,_,e=x.partition('e'); dec=len(m.split('.')[1]) if '.' in m else 0; tol=.51*10**-dec*(10**int(e) if e else 1)
                if not any(abs(abs(p)-abs(v))<=tol for p in pool): miss.append(x)
            if miss: print(k,miss)
EOF
python3 cmpx.py
```

```
CELL 82 48 48 1
  dev pair counts against the paper's: 
  run pair counts against those in the paper:
CELL 126 80 80 1
  dev up is ADn to PoS, down PoS to ADn; ok marks the four fractions (up, down, pyramidal up, pyramidal down) within 10% of the paper's: 
  run up is ADn to PoS, down PoS to ADn; ok marks the four fractions (up, down, pyramidal up, pyramidal down) within 10% of those in the paper:
2 [loaded: 7.6 min since the start]
4 [tuning curves and information: 7.6 min since the start]
54 [pairs: 10.0 min since the start]
65 [decoders: 12.4 min since the start]
94 [coherence: 19.6 min since the start]
105 [spike train prediction: 41.8 min since the start]
116 [jittered correlograms, fig6a: 45.3 min since the start]
118 [wavelet power: 45.9 min since the start]
121 [jittered correlograms, fig6b: 49.4 min since the start]
124 [connections: 51.0 min since the start]
138 [PoS LFP: 53.9 min since the start]
141 [done: 53.9 min since the start]
recording-sample ['50', '8']
hd-fraction-hd-shanks ['0.71']
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; python3 - <<'E'
import json
C=json.load(open('executed/peyrache-2015/reproduce_peyrache_2015.ipynb'))['cells']
for i in (6,8,10,12,14,16,18,20,22,24,39,105,116,141):
    print(f'=====[{i}]'); print(''.join(''.join(o.get('text','')) for o in C[i]['outputs'])[-2300 if i in(6,) else 0:][:3000])
E
```

```
=====[6]
per scoring (DANDI)
Mouse25-140129    1   19      0      20.9    215.4     26.2              1.7    DANDI                   paper scoring (DANDI)
Mouse25-140130   10   15      0      31.3    191.3     24.5              0.0    DANDI                   paper scoring (DANDI)
Mouse25-140131    9   17      0      31.2    173.3     27.4              0.1    DANDI                    paper scoring (th-1)
Mouse25-140203   10    8      0      31.7    182.0     19.5              0.1    DANDI                   paper scoring (DANDI)
Mouse25-140204   10   12      4      30.1    245.8     37.3              1.5    DANDI                    paper scoring (th-1)
Mouse25-140205    9    9      6      29.7    150.5     18.6              2.3    DANDI                   paper scoring (DANDI)
Mouse25-140206    9    5      1      30.8    166.5     19.5              1.8    DANDI                   paper scoring (DANDI)
Mouse28-140310   11   15     10      27.0    176.5     17.6              0.5    DANDI                   paper scoring (DANDI)
Mouse28-140311   12   13     18      30.1    228.5      9.0              1.3    DANDI                   paper scoring (DANDI)
Mouse28-140312   18   42      1      33.7    276.8     19.0              0.3    DANDI                   paper scoring (DANDI)
Mouse28-140313   22   38      2      38.1    186.9     23.2              0.1    DANDI                   paper scoring (DANDI)
Mouse28-140314   21   28      4      39.5    121.6      9.5              5.4     th-1 buzcode scoring in sleep epochs (DANDI)
Mouse28-140317   20   18      5      29.1    199.6      5.8              6.1    DANDI                   paper scoring (DANDI)
Mouse28-140318   22   20      6      33.7    185.9     13.6              8.2    DANDI                   paper scoring (DANDI)
Mouse32-140820   56    0      0      19.4      0.0      0.0              3.9 raw LEDs                                    none
Mouse32-140822   49    0      4      32.6    203.8     43.2              6.6     
[... 143 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; find entries/peyrache-2015 -name "__pycache__" -exec ls {} \; ; timeout 600 python tools/entry.py check entries/peyrache-2015; timeout 600 python tools/entry.py handover entries/peyrache-2015; ls -la executed/peyrache-2015/handover entries/peyrache-2015; cat executed/peyrache-2015/result.json; python3 - <<'E'
import yaml,collections
y=yaml.safe_load(open('attempts/peyrache-2015-03.yaml'))
print(collections.Counter(o['outcome'] for o in y['outcomes']),[o['claim'] for o in y['outcomes'] if o.get('assumed')],len(y['findings']),list(y))
v=y['verifications'][0]; print(len(v['results']),[ (r['claim']) for r,o in zip(v['results'],y['outcomes']) if r['outcome']!=o['outcome']])
o=yaml.safe_load(open('/tmp/claude-1001/dev/record_old.yaml'))
print([i for i,(a,b) in enumerate(zip(o['findings'],y['findings'])) if a!=b], o['provenance']==y['provenance'], [a['claim'] for a in o['outcomes']]==[a['claim'] for a in y['outcomes']])
E
grep -n "validate\|check" docs/protocol.md | grep "tools/" | cut -c1-200 | head; ls tools; date -u
```

```
thhd.cpython-313.pyc
0 error(s)
wrote executed/peyrache-2015/handover
entries/peyrache-2015:
total 516
drwxr-xr-x   3 runner runner   4096 Dec 29 03:05 .
drwxr-xr-x 696 runner runner  24576 Dec 29 00:56 ..
-rw-r--r--   1 runner runner   3456 Dec 29 03:04 README.md
drwxr-xr-x   2 runner runner   4096 Dec 29 03:05 __pycache__
-rw-r--r--   1 runner runner   1025 Dec 29 03:04 entry.yaml
-rw-r--r--   1 runner runner 204484 Dec 29 03:04 reproduce_peyrache_2015.ipynb
-rw-r--r--   1 runner runner     96 Dec 29 00:56 requirements.in
-rw-r--r--   1 runner runner 216249 Dec 29 00:56 requirements.lock.txt
-rw-r--r--   1 runner runner  56486 Dec 29 02:54 thhd.py

executed/peyrache-2015/handover:
total 916
drwxr-xr-x 2 runner runner   4096 Dec 29 04:01 .
drwxr-xr-x 4 runner runner   4096 Dec 29 04:00 ..
-rw-r--r-- 1 runner runner  69729 Dec 29 04:01 peyrache-2015.yaml
[... 77 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; rm -r entries/peyrache-2015/__pycache__; grep -n "attempts" tools/entry.py | head -8; grep -rn "jsonschema\|attempt.schema" tools/*.py Makefile .github/workflows 2>/dev/null | head -5; ls schemas* schema* 2>/dev/null | head; timeout 300 python tools/entry.py check entries/peyrache-2015; ls entries/peyrache-2015; sed -n '/^verifications/,/hd-cell-fraction/p' attempts/peyrache-2015-03.yaml | head -60
```

```
254:    # Claims and attempts that go with this entry.
270:    mine = [p for p in sorted((ROOT / "attempts").glob("*.yaml"))
272:    for path in sorted((ROOT / "attempts").glob("*.yaml")):
278:        # The entry streams the versions of its latest attempt; earlier attempts keep the versions they used.
287:            earlier = load(Report(), ROOT / "attempts" / f"{rec.get('earlier')}.yaml")
364:            # the attempt record). Earlier attempts were not asked.
tools/build_site.py:176:# What a finding is about when its record does not say (schemas/attempt.schema.json, `about`): the paper for these
tools/entry.py:41:Requires `uv` on PATH, and `pyyaml`, `jsonschema` and `nbformat` to run this
tools/entry.py:60:from jsonschema import Draft202012Validator
tools/intake.py:383:    import jsonschema
tools/intake.py:384:    validator = jsonschema.Draft202012Validator(json.loads(path.read_text()))
schemas:
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json

schemas:
attempt.schema.json
[... 43 more lines not kept]
```

**Agent**

The round-1 revision of `peyrache-2015-03` is finished. The final full run passed in 54 minutes, `entry.py check` gives 0 errors, and the handover for round 2 is built. Nothing is committed or pushed.

## Outcomes
The tally is now **21 reproduced, 8 partially reproduced and 6 not reproduced**; it was 23, 7 and 5. The verifier had agreed with all 35 outcomes. I changed two because of its problem 1. The criterion names two ways to identify head direction (HD) cells, (hd-a) and (hd-b), and the lab's stored flags are not one of them, so they no longer decide outcomes.

| Claim | Before | Now | Why |
|---|---|---|---|
| `ensemble-sizes` | reproduced | not reproduced | The PoS mean is 4.19 (hd-a) or 5.57 (hd-b), both outside 4.5 to 5.5. |
| `fig5b-adn-decoded-tuning` | reproduced | partially reproduced | REM fails under both readings; SWS also fails under (hd-b). |

- **Now marked as resting on an assumption:** `fig7e-interneurons-no-difference`. The two readings disagree (p = 0.0316 and 0.109), and I follow the one that matches the lab's flags.
- **No longer marked that way:** `ensemble-sizes`, `fig5b-adn-decoded-tuning` and `fig5e-adn-predicts-pos`.

## Added
- **HD readings:** every claim that used only the lab's flags now runs under (hd-a) and (hd-b).
- **Rate rule:** the 0.5 Hz rule now applies to the fine correlograms and connections. `fig6a-fast-oscillation` no longer depends on leaving out the duplicated unit pair when 0.5 Hz is required in every state.
- **Oscillation check:** the peak frequency agrees with the paper in all states. Evidence for more than one cycle is weak, and absent in REM.
- **Session selection:** results with Mouse24's other pair of sessions; no outcome tested with it changes.
- **LFP:** a waking chunk is now read in all 20 sessions with PoS LFP, and the effect holds in each brain state.
- **Other outputs:** speed ratios without limit-bound fits, waveform class counts, all ADn cells as prediction targets, and pair counts against the paper's.
- **New finding:** one question for the authors, about the wavelet behind the cell classes.

## Corrected
- The three-day rule now cites the right Methods section.
- The linear estimator variants were misdescribed. The text now says the gain does not come from noise correlations between cells, which goes against the paper's interpretation.
- Four existing findings were updated to the new numbers.

## Not done
- **`lab_mean_waveform` classes:** no PoS cell has that waveform.
- **Values shown only in the paper's figures:** they are not in the supplied text, so they are still not compared.
- **Run time label:** the README and `entry.yaml` say about 50 minutes, but the final run took 54. Changing it would have meant another full run.

## End of run

95 turns, 178 minutes, $9.68 at API prices, result: success.
