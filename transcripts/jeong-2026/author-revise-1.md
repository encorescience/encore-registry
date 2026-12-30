# jeong-2026 · author-revise-1 · run 52478310395

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/jeong-2026/verifier-1-report.md; git ls-files | grep jeong; wc docs/protocol.md; ls -la entries/jeong-2026 paper
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2500a5f4-67aa-49d7-b7fb-09ff4b162892/tool-results/b3ji3mfmi.txt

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
Tue Dec 29 08:29:18 UTC 2026
**Verifier report, round 1: doi:10.7554/elife.93994 on DRYAD:v9s4mw78c (version 418976)**

The claims file holds 43 claims. The notebooks test 33 and block 10. My outcomes for the 33 are 20 reproduced, 10 partially_reproduced and 3 not_reproduced. I agree with all 10 blocks.

Cell indices are 0-based. BE = `behaviour_and_events`, DR = `distance_regressor`, EQ = `equalised_data_and_other_decoders`. "Code" is the paper's linked repository at commit 2b74d2c.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| fig1s1-withdrawal-times-no-3s-peak | reproduced | No bin from 2.6 to 3.4 s passes the limit: (a) maximum 57 against 71.8, (b) 36 against 68.9 (BE 21). The rule is weak (B9). |
| fig1s2-behavior-changes-with-lobsterbot | blocked, data_missing | There are no pre-surgery sessions (BE 11–12). |
| fig1s2-licks-drop-and-recover | blocked, data_missing | Same reason. |
| aw-ew-trial-proportions | blocked, data_missing | The pre-surgery readings cannot be run. The readings that can be run all miss: avoidance 49.63% and 47.96% against 65.11 ± 6.51; control sessions 74.37% and 73.43% against 88.96 ± 8.90 (BE 23). |
| recorded-units-pl-il | reproduced | Exact match: 632 units, 379 PL, 253 IL, 57 to 198 per rat, 15.8 per session (BE 25). |
| fig2b-few-units-spatial | blocked, methods_underspecified | No measure is named. Maps are shown, but the unit numbering is an assumption (BE 27). |
| fig2d-distance-decoded-above-shuffle | reproduced | 16.85 against 22.60 cm, t(39) = −10.2. It also holds with contiguous folds (19.62 cm) and last-step weights (16.84 cm) (DR 11–12). |
| fig2d-no-pl-il-difference-distance | reproduced | Region p = 0.935, interaction p = 0.747, stable over seeds (DR 14). |
| fig2s1-ann-against-other-decoders | reproduced | Network 16.86 and forest 13.62 cm; the other algorithms 18.32 to 19.86 cm. One fold of five only (EQ 8). |
[... 164 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 40,330p docs/protocol.md
```

```
on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
pipeline is described in [pipeline.md](pipeline.md).

## Reader

### 1. Get the paper

The workflow puts the paper's full text, and its PDF where there is one, under
`paper/`: the main text, the Methods, and the supplement. Read the text; open
the PDF only to read a figure or a table the text garbles. If the full text is
not there, or lacks the Methods or a supplement the results rest on, stop:
write no claims, and end with a report that names what is missing, so that it
can be supplied. Never write claims from the abstract. Do not copy figures.
Do not look at the dataset's data: its title and description on the archive
are enough to know which paper and which experiments it is meant to hold. A
data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
documentation) is a longer description, to be read for that alone; it is not
the paper, and no claim comes from it.

### 2. Read the paper's code
[... 271 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 330,600p docs/protocol.md
```

```
- When the readings give different outcomes, or the paper does not settle
     the detail, you may adopt the choice best supported by the paper, the
     methods it cites, the code it links and the field's standard practice.
     Record it as an assumption: a deviation that says what was assumed and
     why, and `assumed: true` on the outcome. The notebook still shows the
     result under every plausible reading, so that the outcome's dependence
     on the choice can be seen. The outcome stands, marked as resting on the
     assumption.
   - Only when there is no defensible basis for a choice, so that any choice
     would be arbitrary, is the claim blocked as `methods_underspecified`,
     with the result of every reading that was run.
   - In either case the question is for the paper's authors, not a reader,
     so that they can confirm or correct the choice: state it in the claim's
     notes (what is open, the passages that bear on it, how the readings
     differ, and what was assumed), and add a `methods_unavailable` finding
     to the attempt that asks it. A detail that cannot change the outcome (a
     plotting bin, a random seed) takes a standard choice, said to be one.
   - When you believe the claims file misreads the paper (a wrong expected
     value, the wrong panel, a claim that does not say what the paper says),
     do not change the claim. Add a question to `questions/<paper>.yaml`
[... 251 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 600,819p docs/protocol.md
```

```
passed in the newer version is not a finding of its own; it is the
  `fixed_in` of the finding it settles. With several datasets, give such a
  finding the one dataset its versions are of.

  A wrong unit is `minor` however large the factor, because the values show
  it. When a finding lists several problems, rate the worst. When the data
  could not settle whether something is wrong (a clock that could not be
  established, say), rate what was shown, at most `major`.

  A `critical` rating is a public statement about someone's data, so the
  verifier reviews each one in round 2. The revision records what it said
  under that round's `findings`: the finding's number in the record (from 1),
  `agrees`, the `severity` the verifier would give where it differs, and its
  `reason`. Where the verifier did not agree, the revision changes the rating
  to the verifier's, or keeps it and says why under `response`. Findings keep
  their order from then on, and a new one goes at the end. The site presents
  a critical finding as one only when a verifier agreed.

  Attempts made before `pilot-20` could also record a check that passed, as
  a finding rated `none`. Such a finding stays in its record and is not
[... 200 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/jeong-2026-01.yaml | head -c 60000 | head -420
```

```
schema_version: 3
id: jeong-2026-01
datasets:
- archive: dryad
  id: v9s4mw78c
  version: '418976'
  doi: 10.5061/dryad.v9s4mw78c
  relation: primary
paper: doi:10.7554/elife.93994
date: 2026-12-29
entry: jeong-2026
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 400 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/jeong-2026/README.md entries/jeong-2026/ann.py entries/jeong-2026/entry.yaml entries/jeong-2026/prism.py; nproc; free -g; ls ~/.cache data* 2>/dev/null; cat tools/entry.py | head -80
```

```
# Jeong & Choi, prefrontal ensembles during foraging under threat, from DRYAD:v9s4mw78c

Tests the findings of [Jeong and Choi](https://doi.org/10.7554/elife.93994) on
[DRYAD:v9s4mw78c](https://doi.org/10.5061/dryad.v9s4mw78c), version 418976, which holds 632 units of the prelimbic and
infralimbic cortex from five rats in 40 sessions with a robotic predator, their head tracking and their behaviour. The control
rats have behaviour only, and the sessions before surgery are absent.

| Claim | Outcome |
|---|---|
| No rise in withdrawals around 3 s in 6 s trials | Reproduced |
| Behaviour changed from shuttling to Lobsterbot sessions | Blocked, data missing |
| Licks fell in Lob1 and recovered by Lob3 | Blocked, data missing |
| 89% licking to closure in shuttling, 65% avoidance with the robot | Blocked, data missing |
| 632 units, 379 PL and 253 IL | Reproduced |
| Few units have place fields, patchy or broad | Blocked, methods underspecified |
| Distance decoded with 16.6 cm error, below shuffled | Reproduced |
| No PL and IL difference in distance decoding | Reproduced |
| Network and random forest beat other regressors | Reproduced |
| Outbound and inbound errors do not differ | Reproduced |
| Door-closed data decoded with 12.1 cm error | Reproduced |
[... 398 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/jeong-2026/lobster.py
```

```
"""Loading and measures for DRYAD:v9s4mw78c, the recordings of Jeong & Choi (eLife, doi:10.7554/elife.93994).

The files are read in place from /tmp/dryad/v9s4mw78c/418976/ (docs/archives/dryad.md), into memory;
nothing is copied or written.

Where the parameters come from. "Methods" is the paper's; "code" is https://github.com/knowblesse/Lobster
at commit 2b74d2c, and three functions deleted from it, read at the parent of commit aae953e. Every one is
in the header of claims/jeong-2026.yaml, which cites the same places.

- Valid beam release (head withdrawal), beam break leading to the first lick, avoidance and escape:
  getTimepointFromParsedData.m and analyticValueExtractor.m.
- Zones: LocationRegressionHelper.py (loadData). N-zone, column below 225 px; E-zone, inside a beam block;
  F-zone, the rest. As in that code, the class is (not N) + (in a beam block), so a bin that is both in a
  beam block and below 225 px gets class 1.
- Centre of the E-zone at row 280, column 640 px (LocationRegressor.py); 0.169 cm per px
  (AnalyzeFineDistanceData.m).
- Gaussian kernel, SD 100 ms, length 1000 ms, on spikes at 1000 Hz (Methods, Spatial decoding data
  preparation); MATLAB's gausswin(999, 4.995), as generateWholeSessionUnitdata.m calls it.
- Event vectors: 80 bins of 50 ms, 2 s either side (Methods, Behavior-responsive unit analysis; AlignEvent.m).
"""
[... 362 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 420,1000p attempts/jeong-2026-01.yaml
```

```
- 32.5
  notes: By the Methods' text with the first lick, Type 1 has 330 units (79.71% of HW1) and Type 2 has
    39 (32.50% of HW2), fewer than the 45 HW2 units in the third head-entry cluster, so Type 2 is not
    the largest overlap. The outcome rests on the reading. Unweighted, 182 (63.19%) and 58 (40.56%),
    both the largest overlaps, would be partial, as would the beam break with weighting, 316 (76.33%)
    and 80 (66.67%). The code's linkage gives exactly 299 (78.68%) and 94 (63.95%) and would make the
    claim reproduced. This is a difference between the Methods' text and the code, not evidence against
    the figure. Question for the paper's authors. The Methods say merged units take the average response,
    and groupUnits.m uses average linkage on correlation distance; which one gave the figure? The printed
    counts come exactly from the code.
  deviations:
  - Assumed the weighted average, since a pseudo-unit's average response is then that of its units and
    the code's linkage also weights by number of units, and the first lick as head entry.
  - The Methods' clustering is followed, with the pseudo-unit's response averaged over its units (weighted);
    the average over the two merged members (unweighted) and the code's average linkage (groupUnits.m)
    are shown.
  - Head entry is the first lick, the claims file's main reading; the beam break is shown.
  assumed: true
- claim: fig5s2-type1-type2-dynamics
  outcome: partially_reproduced
[... 355 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la /tmp/dryad/v9s4mw78c/418976/ executed executed/* 2>&1 | head -40; ls questions | grep jeong; ls ~/work/encore-registry | head; cat > $TMPDIR/dump.py <<'E'
import nbformat,sys
nb=nbformat.read(sys.argv[1],4)
out=len(sys.argv)>2
for i,c in enumerate(nb.cells):
    print(f"\n=== [{i}] {c.cell_type} {c.metadata.get('tags','')}")
    print(c.source)
    if out and c.cell_type=='code':
        for o in c.outputs: print('>>>', o.get('text') or o.get('data',{}).get('text/plain','')) 
E
python $TMPDIR/dump.py entries/jeong-2026/behaviour_and_events.ipynb > $TMPDIR/be.txt; python $TMPDIR/dump.py entries/jeong-2026/distance_regressor.ipynb > $TMPDIR/dr.txt; python $TMPDIR/dump.py entries/jeong-2026/equalised_data_and_other_decoders.ipynb >$TMPDIR/eq.txt; wc $TMPDIR/*.txt
```

```
/tmp/dryad/v9s4mw78c/418976/:
total 1354084
drwxr-xr-x 2 runner runner       4096 Dec 29 01:59 .
drwxr-xr-x 3 runner runner       4096 Dec 29 08:07 ..
-rw-r--r-- 1 runner runner    3491935 Dec 29 01:57 BehaviorData.zip
-rw-r--r-- 1 runner runner   15089711 Dec 29 01:57 EventClassificationData_4C.zip
-rw-r--r-- 1 runner runner  151461370 Dec 29 01:57 FineDistanceDataset.zip
-rw-r--r-- 1 runner runner       3048 Dec 29 01:59 README.md
-rw-r--r-- 1 runner runner 1216513295 Dec 29 01:59 raw.zip

executed:
total 12
drwxr-xr-x  3 runner runner 4096 Dec 29 08:29 .
drwxr-xr-x 21 runner runner 4096 Dec 29 08:29 ..
drwxr-xr-x  3 runner runner 4096 Dec 29 07:52 jeong-2026

executed/jeong-2026:
total 584
drwxr-xr-x 3 runner runner   4096 Dec 29 07:52 .
drwxr-xr-x 3 runner runner   4096 Dec 29 08:29 ..
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/jeong-2026.yaml | wc; sed -n 1,140p claims/jeong-2026.yaml
```

```
1362   11800   78264
# Claims for Jeong & Choi, "Population analyses reveal heterogenous encoding in the medial prefrontal
# cortex during naturalistic foraging", eLife, doi:10.7554/elife.93994, tested on DRYAD:v9s4mw78c.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
# protocol as stated in docs/protocol.md (version pilot-20, Reader).
#
# Text read. The version of record, JATS XML from PubMed Central (PMC12768408), in
# paper/10.7554-elife.93994.txt: Results, all figure and figure supplement legends, Discussion,
# Materials and methods. Supplementary file 1 (a Word table of the tests of Figure 6C) was read too.
# No PDF or image was supplied, so values that only a figure shows were not read. The dataset is known
# here by its title and its entry in the paper alone; no data file and no archive file list was opened.
#
# Code read. github.com/knowblesse/Lobster at commit 2b74d2c (2025-12-31), the repository the paper
# links. It holds the ANN regressor (PythonCode/LocationRegression), the naive Bayes classifier
# (PythonCode/EventClassification), the PCA distances (PythonCode/Switching) and the MATLAB scripts for
# events, event vectors, clustering and feature importance (MatlabCode). Three functions that these
# scripts call were deleted from the repository in commit aae953e and were read from its parent
# (analyticValueExtractor.m, getTimepointFromParsedData.m, generateWholeSessionUnitdata.m);
# ConcatAllBehaviors.m was also read at 2e792ed. Statistics were run in Prism and are not in the code.
# The repository also holds derived data (MatlabCode/AllUnitData.mat, is6SecAttackData.mat), not opened.
[... 121 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/dr.txt
```

```
<persisted-output>
Output too large (31.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2500a5f4-67aa-49d7-b7fb-09ff4b162892/tool-results/bxhglzr4s.txt

Preview (first 2KB):
=== [0] markdown 
# Jeong & Choi: decoding distance from prefrontal ensembles
Paper. Jeong JH, Choi JS. Population analyses reveal heterogenous encoding in the medial prefrontal cortex
during naturalistic foraging. *eLife*. [doi:10.7554/elife.93994](https://doi.org/10.7554/elife.93994). The claims
file was written from the version of record (PubMed Central, PMC12768408) and Supplementary file 1.

Dataset. [DRYAD:v9s4mw78c](https://doi.org/10.5061/dryad.v9s4mw78c), version id 418976. The paper cites the
DOI without a version. This is the only version the archive lists as published (its `versionNumber` is 4), so it is
the one pinned. SHA-256 of the files read, from Dryad's file list:

- `BehaviorData.zip` 7b87df5f92304ebc6c453ab2c8f4ee44c0bd511665471cd6e8ed8c3f26a1b81c
- `EventClassificationData_4C.zip` ed1e4551cc96acff35b895da5c608857c36c448e7b997f6f8fb4f7fefd462f2a
- `FineDistanceDataset.zip` be7cf486bda0d3510333d7de4349b932b1514a06b5100370bee4c14878488d48
- `raw.zip` ef5d21db304f17483dce2a4cf2053cd334ea7d5f4ec92ed76645b7afb7f38024
- `README.md` baeb34644d086d2d9318248750068b063940e04d263f5ef1763ddcc5262d5cc2

[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cd executed/jeong-2026; for n in behaviour_and_events:bex distance_regressor:drx equalised_data_and_other_decoders:eqx; do python $TMPDIR/dump.py ${n%%:*}.ipynb out > $TMPDIR/${n##*:}.txt; done; cat .clean-run.json; wc $TMPDIR/*x.txt; head -c 29000 $TMPDIR/drx.txt
```

**Agent calls Bash**

```bash
tail -c +29000 $TMPDIR/drx.txt | head -c 29000
```

```
{
 "entry": "jeong-2026",
 "hash": "7d4cdc085a85b80718cc27bb9c2e06ff8b1c081df4bd011a304d5b295bddeb04",
 "finished": 1798530728,
 "results": [
  {
   "notebook": "behaviour_and_events.ipynb",
   "ok": true,
   "seconds": 168,
   "sha256": "d870cbf814c1238cf29c2e0ac32070395bbc06c8d14a206aa86743d2d81f19ae"
  },
  {
   "notebook": "distance_regressor.ipynb",
   "ok": true,
   "seconds": 3056,
   "sha256": "f7e3466369b22035811cc9f6c8c7a33d2bfec0b669c661587aead2b99b012d7a"
  },
  {
   "notebook": "equalised_data_and_other_decoders.ipynb",
   "ok": true,
[... 475 more lines not kept]
```

```
N-F diff 8.764, t 10.31, df 39, p 1.069e-12, p_sidak 3.206e-12
      N-E diff 2.364, t 1.918, df 39, p 0.06248, p_sidak 0.176
      F-E diff -6.4, t -6.59, df 39, p 7.876e-08, p_sidak 2.363e-07

>>> shuffled control, N, F, E: [31.93 17.02 32.05]


=== [25] markdown 
**Result: reproduced.** N 22.88, F 14.09 and E 20.42 cm, with F below both others. The shuffled regressor also errs least in the F-zone (17.02 against 31.92 and 32.05), as it holds the middle distances.

=== [26] markdown 
### fig3b-n-and-e-zones-equal

> Decoding error did not differ significantly between the N-zone and the E-zone.

A claim of absence, on the N against E comparison printed above, Sidak's correction over three pairs.

=== [27] markdown 
**Result: reproduced.** N and E differ by 2.46 cm, corrected p = 0.145.

[... 340 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 28000 $TMPDIR/bex.txt
```

```
=== [0] markdown 
# Jeong & Choi: behaviour, event responses and the avoidance classifier
Paper. Jeong JH, Choi JS. Population analyses reveal heterogenous encoding in the medial prefrontal cortex
during naturalistic foraging. *eLife*. [doi:10.7554/elife.93994](https://doi.org/10.7554/elife.93994). The claims
file was written from the version of record (PubMed Central, PMC12768408) and Supplementary file 1.

Dataset. [DRYAD:v9s4mw78c](https://doi.org/10.5061/dryad.v9s4mw78c), version id 418976. The paper cites the
DOI without a version. This is the only version the archive lists as published (its `versionNumber` is 4), so it is
the one pinned. SHA-256 of the files read, from Dryad's file list:

- `BehaviorData.zip` 7b87df5f92304ebc6c453ab2c8f4ee44c0bd511665471cd6e8ed8c3f26a1b81c
- `EventClassificationData_4C.zip` ed1e4551cc96acff35b895da5c608857c36c448e7b997f6f8fb4f7fefd462f2a
- `FineDistanceDataset.zip` be7cf486bda0d3510333d7de4349b932b1514a06b5100370bee4c14878488d48
- `raw.zip` ef5d21db304f17483dce2a4cf2053cd334ea7d5f4ec92ed76645b7afb7f38024
- `README.md` baeb34644d086d2d9318248750068b063940e04d263f5ef1763ddcc5262d5cc2

This notebook holds the full data check, the problems found in the files, and the claims on behaviour, zones in the space of principal
components, event responses, clusters and the avoidance classifier. `distance_regressor.ipynb` and `equalised_data_and_other_decoders.ipynb`
hold the claims on decoded distance.

[... 347 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28000 $TMPDIR/bex.txt | head -c 29000
```

```
]["Trials"]) if round(r[0], 3) not in kept])
>>> sessions where ParsedData has fewer rows than Trials: 31 of 49; trials left out 58
for example #21JAN5-210803-182450_IL : rows of Trials without a row in ParsedData: [18, 19, 30, 31, 70]


=== [17] code ['finding-coincident-units']
big = [p for p in pairs if p[0] > 0.5]
print(f"unit pairs within a session: {len(pairs)}; pairs in which over half of the smaller unit's spikes fall within 0.1 ms of the other's: {len(big)}, in {len({p[1] for p in big})} sessions, {len({(p[1], k) for p in big for k in p[2:]})} units")
print("over 20%:", sum(p[0] > 0.2 for p in pairs), "; median share over all pairs:", f"{np.median([p[0] for p in pairs]):.2g}")
for q, n, i, j in sorted(big)[-5:]:
    print(f"    {n}, files {j + 1} and {i + 1}: {100 * q:.0f}% shared, spikes {len(spikes[n][j][1])} and {len(spikes[n][i][1])}")
>>> unit pairs within a session: 5168; pairs in which over half of the smaller unit's spikes fall within 0.1 ms of the other's: 37, in 20 sessions, 62 units
over 20%: 146 ; median share over all pairs: 0.0016
    #21JAN2-210503-180009_IL, files 6 and 14: 86% shared, spikes 1526 and 2063
    #21JAN2-210406-190737_IL, files 2 and 9: 86% shared, spikes 5579 and 4753
    #20JUN1-200917-113440_PL, files 12 and 17: 88% shared, spikes 22096 and 15656
    #21JAN2-210503-180009_IL, files 2 and 10: 89% shared, spikes 9285 and 2385
    #21JAN5-210629-183643_PL, files 3 and 12: 93% shared, spikes 2257 and 2745


[... 441 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +57000 $TMPDIR/bex.txt | head -c 29000
```

```
d-withdrawal-clusters

> Clustering units by their activity around head withdrawal gave three sub-populations, HW1 (380 units, low before and peaking at withdrawal), HW2
> (147 units, raised until withdrawal and back to baseline after) and HW3 (62 units, inhibited at withdrawal).

=== [55] markdown 
**Result: partially reproduced.** By the Methods' text the HW1 shape is found in 414 units and the HW2 shape in 120; the third cluster has 49, one below the cutoff. The code's average
linkage gives the printed 380, 147 and 62 exactly.

=== [56] markdown 
## fig5s1-run-and-stop-no-modulation

> Stopping after a run outside the E-zone did not change the activity of the head-entry sub-populations, so their responses are not simply motor.

A run is at least 2 s at 7.5 cm/s or more, a stop at least 1 s at 5 cm/s or less, the event the start of the stop, outside the E-zone. Speed is taken
over 50 ms steps and over centred 1 s windows, and the stop may follow the run at once, or within 0.5 or 1 s. The variant follows DrawStopInN.m.
The rule is the claims file's: the mean vectors of HE1 and HE2 within 3 sigma in all 80 bins, with a largest deviation below that around head entry.

=== [57] code ['claim:fig5s1-run-and-stop-no-modulation']
def lengths(ok):
[... 469 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +86000 $TMPDIR/bex.txt; cat $TMPDIR/eqx.txt
```

```
e 1 units and the others did not.

Window -2 to 0 s. The index is the log odds ratio of the Methods, avoidance over escape. It has no random part.

=== [83] code ['claim:fig6d-type2-discriminates-aw']
def odds(data, w, code=False):
    return np.concatenate([L.log_odds(L.classify(*data[n][w], np.random.default_rng(L.seed("fig6d-type2-discriminates-aw")))["logp"], code) for n in lob])
def tests(x, ty):
    return "; ".join(f"{name} (n {(ty == g).sum()}) mean {x[ty == g].mean():.2f}, t {stats.ttest_1samp(x[ty == g], 0).statistic:.2f}, p {stats.ttest_1samp(x[ty == g], 0).pvalue:.3g}" for name, g in (("Type 1", 1), ("Type 2", 2), ("others", 0)))
x = odds(XY, 8)
for (method, he), ty in types.items():
    print(f"{method} | {LABEL[he]}: {tests(x, ty)}")
print("\nVariants, on the types of the main reading and of the code (first lick):")
wide = L.classifier_vectors(spikes, lob_events, [(-2, 0)], whole=True)
for label, v in (("the code's formula", odds(XY, 8, True)), ("window -1 to +1 s", odds(XY, 9)), ("smoothed over the session, as the deposited vectors", odds(wide, 0))):
    for method in ("methods, weighted", "code"):
        print(f"{label} | {method}: {tests(v, types[method, 'lick'])}")
>>> methods, weighted | head entry, first lick: Type 1 (n 330) mean 1.04, t 1.44, p 0.152; Type 2 (n 39) mean 6.23, t 3.18, p 0.00294; others (n 263) mean 0.83, t 1.32, p 0.19
methods, weighted | head entry, beam break: Type 1 (n 316) mean 1.31, t 1.76, p 0.0793; Type 2 (n 80) mean 3.14, t 2.92, p 0.00451; others (n 236) mean 0.60, t 0.83, p 0.408
methods, unweighted | head entry, first lick: Type 1 (n 182) mean 1.94, t 1.79, p 0.075; Type 2 (n 58) mean 1.37, t 0.78, p 0.437; others (n 392) mean 0.95, t 1.81, p 0.0717
[... 495 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u; cat > $TMPDIR/cl.py <<'E'
import yaml,sys
c={x['id']:x for x in yaml.safe_load(open('claims/jeong-2026.yaml'))['claims']}
for k in sys.argv[1:]:
    x=c[k]; print('##',k); print(yaml.dump({a:x.get(a) for a in ('statement','quote','expected','criterion')},width=150,sort_keys=False,allow_unicode=True))
E
python $TMPDIR/cl.py fig5b-head-entry-clusters fig5d-head-withdrawal-clusters fig5s2-type1-type2-overlap fig5s2-type1-type2-dynamics type-proportions-pl-il fig5s4-clusters-robust-to-hyperparameters fig5s1-run-and-stop-no-modulation fig6d-type2-discriminates-aw fig7b-distance-importance-small fig7c-distance-without-top-units fig7d-event-importance-small fig7f-importance-scores-uncorrelated type-no-difference-distance-importance distance-units-modulated-in-e-zone fig3d-non-navigational-behavior-higher-error fig3e-excluding-non-navigational-improves
```

```
Tue Dec 29 08:29:55 UTC 2026
## fig5b-head-entry-clusters
statement: Clustering units by their activity around head entry gave two sub-populations, HE1 (366 units, 57.91%), which rose about 350 ms before entry
  and then stayed suppressed, and HE2 (189 units, 29.91%), with a concentrated increase around entry.
quote: 'The first sub-population (HE1: n=366, 57.91%) showed an anticipatory increase with a peak located at 350 ms before and a negative modulation after
  entry ... The other sub-population (HE2: n=189, 29.91%) showed a more concentrated positive modulation at around the time of entry'
expected:
- quantity: HE1 units
  value: 366
  tolerance: 36.6
- quantity: HE2 units
  value: 189
  tolerance: 18.9
- quantity: HE1 peak time from head entry
  value: -350
  tolerance: 50
  unit: ms
criterion: Hierarchical clustering of the head-entry vectors of all 632 units (header, Clustering). Reproduced when exactly two clusters have 50 units or
  more, both sizes are within tolerance, the HE1 mean peaks within 50 ms (one bin) of -350 ms and is below zero on average over 0 to 2 s, and the HE2 mean
  is positive at entry. Partially reproduced when two clusters with these shapes are found but the sizes do not match. Head entry is read as the first lick
[... 227 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json')) if __import__('os').path.exists('schemas/attempt.schema.json') else None
print(json.dumps((s or {}).get('properties',{}).get('verifications'),indent=1))
E
ls schemas* tools | head -60; python - <<'E'
import re
s=open('attempts/jeong-2022-01.yaml').read(); i=s.index('verifications:'); print(s[i:i+7000])
E
cat questions/*.yaml | head -30; cat docs/agents/author-revise.md 2>/dev/null | head -60; python -c "
import os;print(os.cpu_count())"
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
[... 304 more lines not kept]
```

**Agent calls Bash**

```bash
cat /tmp/dryad/v9s4mw78c/418976/README.md; grep -n -i "non-navigational\|distracted\|nnb\|hand-lab\|manually" paper/*.txt | cut -c1-900 | head -30
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
lscpu | grep -i "model name\|flags" | cut -c1-60; grep -o "avx512[a-z_0-9]*" /proc/cpuinfo | sort -u | tr '\n' ' '; ls executed/jeong-2026/.venv/bin | head; grep -n "def cmd_run\|venv\|stamp\|max.minutes" tools/entry.py | head -50
cat > $TMPDIR/rep.py <<'E'
import os,sys
os.environ["OPENBLAS_NUM_THREADS"]="1"
sys.path.insert(0,'entries/jeong-2026')
import time,numpy as np, lobster as L, ann
from concurrent.futures import ProcessPoolExecutor
lob,_=L.session_names()
some=[lob[i] for i in np.linspace(0,len(lob)-1,3).astype(int)]
fine=L.load_fine(some)
def f(a):
    n,k=a
    X,y=np.clip(fine[n]["X"],-5,5).astype(np.float32),(fine[n]["dist"]/ann.PX2CM).astype(np.float32)
    tr,te=ann.make_folds(fine[n]["zone"])[0]
    t=time.time()
    net,_=ann.train(X[tr],y[tr],np.random.default_rng(L.seed("fig2d-distance-decoded-above-shuffle")),k,watch=(X[te],y[te]))
    return round(float(np.abs(net.predict(X[te])-y[te]).mean()*ann.PX2CM),4), round(time.time()-t,1)
with ProcessPoolExecutor(3) as ex:
    print(list(ex.map(f,[(n,k) for k in (800,2000,4500) for n in some])))
import threadpoolctl
E
V=executed/jeong-2026/.venv/bin/python; $V -c "import numpy;numpy.show_config()" | grep -i -A3 "blas" | head; time $V $TMPDIR/rep.py
```

**Agent calls Bash**

```bash
sed -n '/^def run/,/^def [a-qs-z]/p' tools/entry.py | head -220
```

```
Model name:                              Intel(R) Xeon(R) 69
Flags:                                   fpu vme de pse tsc 
avx512_bf16 avx512_bitalg avx512_fp16 avx512_vbmi2 avx512_vnni avx512_vpopcntdq avx512bw avx512cd avx512dq avx512f avx512ifma avx512vbmi avx512vl activate
activate.bat
activate.csh
activate.fish
activate.nu
activate.ps1
activate.xsh
activate_this.py
deactivate.bat
debugpy
29:that takes longer than --max-minutes fails, even if it ran without error.
30:A run that passes leaves a stamp beside the executed copies (.clean-run.json):
562:                   max_minutes: float) -> int:
568:    if lock(entry_dir, version) or run(entry_dir, output_dir, timeout, max_minutes, fresh=True):
609:        if any(part in ("__pycache__", ".ipynb_checkpoints", ".venv") or part.endswith(".pyc") for part in rel.parts):
615:def reusable(entry_dir: Path, output_dir: Path, max_minutes: float) -> dict | None:
616:    """The stamp of executed copies that a run now would only make again: made from this hash, each copy still as
619:        stamp = json.loads((output_dir / STAMP).read_text())
[... 38 more lines not kept]
```

```
def run(entry_dir: Path, output_dir: Path, timeout: int, max_minutes: float, fresh: bool = False) -> int:
    entry = yaml.safe_load((entry_dir / "entry.yaml").read_text())
    stamp = None if fresh else reusable(entry_dir, output_dir, max_minutes)
    if stamp:
        when = time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime(stamp["finished"]))
        for r in stamp["results"]:
            print(f"pass  {r['notebook']}  ({r['seconds']} s, reused)")
        print(f"reused the executed copies of {when}: nothing the run reads has changed since (hash "
              f"{stamp['hash'][:12]}). Nothing was executed and no environment was built; --fresh runs it again.")
        return 0
    (output_dir / STAMP).unlink(missing_ok=True)   # whatever is there is no longer what a run left
    output_dir.mkdir(parents=True, exist_ok=True)
    venv = (output_dir / ".venv").resolve()
    python = venv / "bin" / "python"
    # A kernel of the entry's own environment, under a name no other kernel on the machine has, so
    # nbconvert cannot pick up some other "python3" kernel (a user's or a conda install's).
    kernel = f"registry-{entry_dir.name}"
    for cmd in (["uv", "venv", "--quiet", "--clear", "--python", python_of(entry_dir), str(venv)],
                ["uv", "pip", "install", "--quiet", "--python", str(python),
                 "-r", str(entry_dir / "requirements.lock.txt"), *HARNESS],
[... 39 more lines not kept]
```

**Agent calls Bash**

```bash
V=executed/jeong-2026/.venv/bin/python; $V - <<'E' 2>/dev/null
import numpy, numpy._core._multiarray_umath as m
print(numpy.__version__, m.__cpu_baseline__, m.__cpu_dispatch__, [k for k,v in m.__cpu_features__.items() if v])
E
echo; for ct in Haswell SkylakeX; do echo "== $ct + v3"; OPENBLAS_CORETYPE=$ct NPY_DISABLE_CPU_FEATURES="X86_V4 AVX512_ICL AVX512_SPR" $V $TMPDIR/rep.py; done
OPENBLAS_CORETYPE=Haswell NPY_DISABLE_CPU_FEATURES="AVX512F AVX512_SKX AVX512_ICL AVX512_SPR" $V $TMPDIR/rep.py; uptime
```

```
2.6.0 ['X86_V2'] ['X86_V3', 'X86_V4', 'AVX512_ICL', 'AVX512_SPR'] ['MMX', 'SSE', 'SSE2', 'SSE3', 'SSSE3', 'SSE41', 'POPCNT', 'SSE42', 'X86_V2', 'AVX', 'F16C', 'FMA3', 'AVX2', 'LAHF', 'CX16', 'MOVBE', 'BMI', 'BMI2', 'LZCNT', 'GFNI', 'VPCLMULQDQ', 'VAES', 'X86_V3', 'AVX512F', 'AVX512CD', 'AVX512VPOPCNTDQ', 'AVX512VL', 'AVX512BW', 'AVX512DQ', 'AVX512VNNI', 'AVX512IFMA', 'AVX512VBMI', 'AVX512VBMI2', 'AVX512BITALG', 'AVX512FP16', 'AVX512BF16', 'AVX512_SKX', 'X86_V4', 'AVX512_CLX', 'AVX512_CNL', 'AVX512_ICL', 'AVX512_SPR']

== Haswell + v3
[(17.3132, 0.6), (22.7301, 1.1), (20.7759, 1.0), (16.779, 1.3), (22.411, 2.2), (20.5406, 2.2), (16.4507, 2.9), (21.9158, 3.6), (20.0094, 3.5)]
== SkylakeX + v3
[(17.2907, 0.9), (22.733, 0.6), (20.8164, 1.0), (16.8565, 1.1), (22.3957, 1.9), (20.5552, 1.9), (16.4859, 2.6), (21.952, 3.1), (19.9134, 3.1)]
<frozen importlib._bootstrap>:488: UserWarning: During parsing environment variable: 'NPY_DISABLE_CPU_FEATURES':
You cannot disable CPU features (AVX512F AVX512_SKX), since they are not part of the dispatched optimizations
(X86_V3 X86_V4 AVX512_ICL AVX512_SPR).
[(17.3132, 1.0), (22.7301, 0.6), (20.7759, 1.0), (16.779, 1.2), (22.411, 2.2), (20.5406, 2.2), (16.4507, 2.8), (21.9158, 3.3), (20.0094, 3.2)]
 08:31:04 up 26 min,  0 users,  load average: 0.99, 0.32, 0.16
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/code; cd $TMPDIR/code; B=https://raw.githubusercontent.com/knowblesse/Lobster/2b74d2c; for f in LocationRegressor LocationRegressor_FI LocationRegressionHelper; do curl -sS -m 30 -o $f.py -w "%{http_code} $f\n" $B/PythonCode/LocationRegression/$f.py; done; curl -sS -m 30 "https://api.github.com/repos/knowblesse/Lobster/git/trees/2b74d2c?recursive=1" -o tree.json -w "%{http_code}\n"; python -I -c "
import json;print([t['path'] for t in json.load(open('tree.json')).get('tree',[]) if 'istract' in t['path'] or 'nnb' in t['path'].lower() or 'Location' in t['path'] or 'ander' in t['path']])"; wc *.py
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/repo && cd $TMPDIR/repo && timeout 120 git clone -q --filter=blob:none https://github.com/knowblesse/Lobster.git lob 2>&1 | tail -3; cd lob && git checkout -q 2b74d2c 2>&1|tail -2; git ls-files | grep -i "locationreg\|istract\|nnb\|ander"; git grep -n "nnb\|distracted" -- '*.py' '*.m' | cut -c1-200 | head -30
```

```
MatlabCode/ML/DistractedDataScript.m
MatlabCode/ML/NNBtankList.mat
PythonCode/LocationRegression/GenerateVideo/GeneratePredictionVideo.py
PythonCode/LocationRegression/LocationRegressor/AutoEncoder.py
PythonCode/LocationRegression/LocationRegressor/AutoEncoderHelper.py
PythonCode/LocationRegression/LocationRegressor/LocationRegressionHelper.py
PythonCode/LocationRegression/LocationRegressor/LocationRegressor.py
PythonCode/LocationRegression/LocationRegressor/LocationRegressor_FI.py
PythonCode/LocationRegression/LocationRegressor/LocationRegressor_first_half.py
PythonCode/LocationRegression/LocationRegressor/TryOtherDecoders.py
PythonCode/Switching/DrawCumDistracted.py
PythonCode/Switching/GenerateDistractedLabeledVideo.py
MatlabCode/ML/DistractedDataScript.m:2:% Script for analyzing hand-labeled distracted data
MatlabCode/ML/DistractedDataScript.m:3:% Warning : the bool_distracted only contains values inside the nest zone.
MatlabCode/ML/DistractedDataScript.m:19:    distracted = readmatrix("D:\Data\Lobster\NonNavigationalBehaviorData\" + tank_name + "_nnb.csv");
MatlabCode/ML/DistractedDataScript.m:28:    neuralData_isDistracted = logical(distracted(round(interp1(frameTime, frameNumber, midPointTimes))));
PythonCode/LocationRegression/LocationRegressor/AutoEncoder.py:152:        # check if the session has the nnb data
PythonCode/LocationRegression/LocationRegressor/AutoEncoder.py:154:        if not ((NNBFolder / (tank.name + '_nnb.csv')).is_file()):
PythonCode/LocationRegression/LocationRegressor/LocationRegressionHelper.py:211:    # If removeWanderData is set True, load nnb.csv and delete data during non-navigational behaviors
PythonCode/LocationRegression/LocationRegressor/LocationRegressionHelper.py:217:            nnbDataBasePath = Path(r"D:\Data\Lobster\NonNavigationalBehaviorData")
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/repo/lob; sed -n 1,30p MatlabCode/ML/DistractedDataScript.m; head -45 PythonCode/Switching/GenerateDistractedLabeledVideo.py; grep -n "bool_distracted\|savetxt\|outputBool" -r PythonCode/Switching; cat MatlabCode/ML/NNBtankList.mat | strings | head; sed -n 95,255p PythonCode/LocationRegression/LocationRegressor/LocationRegressor.py; diff PythonCode/LocationRegression/LocationRegressor/LocationRegressor.py PythonCode/LocationRegression/LocationRegressor/LocationRegressor_FI.py | head -150
```

```
%% DistractedDataScript
% Script for analyzing hand-labeled distracted data
% Warning : the bool_distracted only contains values inside the nest zone.

px2cm = 0.169;
truncatedTimes_s = 10;
neural_data_rate = 20;

numTank = 21;
load('NNBtankList.mat');
output_table = table(strings(numTank, 1), zeros(numTank, 1), zeros(numTank, 1), zeros(numTank, 2), zeros(numTank, 1), ...
    'VariableNames', {'Tank', 'Error_Distracted', 'Error_Engaged', 'NumData', 'DataRatio'});

%% 
for i = 1 : numTank
    tank_name = tank_list(i);
    load("D:\Data\Lobster\FineDistanceDataset\" + tank_name + "\" + tank_name + "_frameInfo.mat");
    load("D:\Data\Lobster\FineDistanceResult_syncFixed_June\" + tank_name + "result_distance.mat");
    distracted = readmatrix("D:\Data\Lobster\NonNavigationalBehaviorData\" + tank_name + "_nnb.csv");
    
[... 384 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/repo/lob/PythonCode/LocationRegression/LocationRegressor; sed -n 225,285p LocationRegressor_FI.py; grep -n "class EarlyStopping" -A45 LocationRegressionHelper.py; grep -n "class dANN" -A40 LocationRegressionHelper.py; grep -rn "no_ace\|noace\|_FI\b" ../../../MatlabCode --include=*.m | head -20; sed -n 1,25p LocationRegressor.py; sed -n 285,330p LocationRegressor.py
```

```
loss_test_control = F.mse_loss(net_control.forward(X_control_test), y_test)

                train_log[current_cv, e, :] = np.array([
                    loss_train_fake.to('cpu'),
                    loss_train_control.to('cpu'),
                    loss_train_noace.to('cpu'),
                    loss_test_fake.to('cpu'),
                    loss_test_control.to('cpu'),
                    loss_test_noace.to('cpu')])


            pbar.set_postfix_str(\
                    f'lr:{lr[0]:.0e} ' +
                    f'fake:{torch.mean(loss_train_fake).item():.2f} ' +
                    f'ctl:{torch.mean(loss_train_control).item():.2f} ' +
                    f'ace:{torch.mean(loss_train_noace).item():.2f} ' +
                    f'ctl(Test):{torch.mean(loss_test_control).item():.2f} ' +
                    f'ace(Test):{torch.mean(loss_test_noace).item():.2f} ')
            scheduler_fake.step(loss_fake)
            scheduler_noace.step(loss_noace)
[... 158 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/repo/lob; cat MatlabCode/FeatureImportance/review_program.m; git log --format='%h %ad %s' --date=short -- PythonCode/LocationRegression/LocationRegressor/LocationRegressor_FI.py MatlabCode/FeatureImportance/review_program.m; git grep -n "WholeTestResult(:,6)\|WholeTestResult(:, 6)\|WholeTestResult(:,5)" -- '*.m' | head -20; git log --all --format=%h -S"no_ace, control" | head; grep -n "17.35\|remain.*decoding error\|removing the top\|top 20%" paper/*.txt | cut -c1-1500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
p='entries/jeong-2026/ann.py'; s=open(p).read()
new='''
def train_code(X, y, watch, rng, epochs=20000, tolerance=1000, lr=0.005):
    """One network by the code's own schedule (LocationRegressor.py): every step on the whole training set, learning rate
    0.005 cut tenfold by ReduceLROnPlateau(patience=300, cooldown=100) on the step's training loss, at most 20000
    steps, stopped when the loss on the test fold (`watch`) has not improved for 1000 steps, best weights restored.
    Returns the network, the step of the best weights and the number of steps taken."""
    m1, m2 = _masks()
    net, n, y = Net(X.shape[1], rng), len(X), y[:, None]
    low, keep, best, wait = np.inf, None, 0, 0
    plateau, bad, cool = np.inf, 0, 0                          # PyTorch's scheduler, relative threshold 1e-4
    for s in range(epochs):
        a, b = rng.integers(0, POOL - n, 2)
        loss = net.step(X, y, m1[a:a + n], m2[b:b + n], lr)
        if loss < plateau * (1 - 1e-4):
            plateau, bad = loss, 0
        else:
            bad += 1
        if cool > 0:
            cool, bad = cool - 1, 0
        if bad > 300:
            lr, cool, bad = lr * 0.1, 100, 0
        test = float(((net.predict(watch[0]) - watch[1]) ** 2).mean())
        if test < low:
            low, keep, best, wait = test, net.copy(), s + 1, 0
        else:
            wait += 1
            if wait > tolerance:
                break
    net.restore(keep)
    return net, best, s + 1

'''
s=s.replace("\ndef make_folds(", new+"\ndef make_folds(",1)
s=s.replace("            p -= np.float32(lr) * v\n","            p -= np.float32(lr) * v\n        return float(((out - y) ** 2).mean())\n",1)
s=s.replace("# The notebook compares the two on whole-set training.\n","# training_schedule_and_unit_checks.ipynb runs the code's schedule (`train_code`) to its own stopping point and compares the two.\n",1)
s=s.replace('''    """cross_validate over jobs in parallel. Set OPENBLAS_NUM_THREADS=1 before numpy is imported."""''','''    """cross_validate over jobs in parallel. Set OPENBLAS_NUM_THREADS=1 before numpy is imported, and OPENBLAS_CORETYPE and
    NPY_DISABLE_CPU_FEATURES as the notebooks do, so that every machine takes the same code path and gives the same digits."""''')
open(p,'w').write(s)
E
cat > $TMPDIR/bench.py <<'E'
import os,sys,time
os.environ.update(OPENBLAS_NUM_THREADS="1",OPENBLAS_CORETYPE="Haswell",NPY_DISABLE_CPU_FEATURES="X86_V4 AVX512_ICL AVX512_SPR")
sys.path.insert(0,'entries/jeong-2026')
import numpy as np, lobster as L, ann
from concurrent.futures import ProcessPoolExecutor
lob,_=L.session_names(); some=[lob[i] for i in np.linspace(0,39,4).astype(int)]
fine=L.load_fine(some)
def f(a):
    n,k=a
    X,y=np.clip(fine[n]["X"],-5,5).astype(np.float32),(fine[n]["dist"]/ann.PX2CM).astype(np.float32)
    tr,te=ann.make_folds(fine[n]["zone"])[0]; X,Xe,y,ye=X[tr],X[te],y[tr],y[te]; ann._masks()
    t=time.time(); _,b,s=ann.train_code(X,y,(Xe,ye),np.random.default_rng(1),epochs=k)
    return round((time.time()-t)/s*1000,1)
for w in (1,2,4):
    with ProcessPoolExecutor(w) as ex: print(w,"workers, ms per step",list(ex.map(f,[(n,150) for n in some[:w]])))
E
V=executed/jeong-2026/.venv/bin/python; $V $TMPDIR/bench.py; $V $TMPDIR/bench.py >/dev/null; date -u
```

```
1 workers, ms per step [41.1]
2 workers, ms per step [43.5, 50.1]
4 workers, ms per step [68.9, 78.8, 76.0, 77.2]
Tue Dec 29 08:34:52 UTC 2026
```

**Agent**

Four parallel fits are limited by memory bandwidth. Summing the whole-set gradient over cache-sized chunks gives the same gradient and should run much faster.

**Agent calls Bash**

```bash
python - <<'E'
p='entries/jeong-2026/ann.py'; s=open(p).read()
old=s[s.index("    def step(self"):s.index("    def copy(self)")]
new='''    def gradient(self, X, y, m1, m2):
        """Summed squared error and its gradient, over the rows given, by weights and biases."""
        W, b = self.W, self.b
        a1 = X @ W[0] + b[0]; h1 = np.maximum(a1, 0) * m1
        a2 = h1 @ W[1] + b[1]; h2 = np.maximum(a2, 0) * m2
        h3 = np.tanh(h2 @ W[2] + b[2])
        out = h3 @ W[3] + b[3]
        d4 = 2 * (out - y)
        d3 = (d4 @ W[3].T) * (1 - h3 * h3)
        d2 = (d3 @ W[2].T) * m2 * (a2 > 0)
        d1 = (d2 @ W[1].T) * m1 * (a1 > 0)
        return float(((out - y) ** 2).sum()), [X.T @ d1, h1.T @ d2, h2.T @ d3, h3.T @ d4, d1.sum(0), d2.sum(0), d3.sum(0), d4.sum(0)]

    def step_whole(self, X, y, m1, m2, lr, chunk=1024):
        """As `step`, on many rows: the gradient is summed over chunks that fit the cache. Returns the loss before the step."""
        loss, g = 0.0, None
        for i in range(0, len(X), chunk):
            j = slice(i, i + chunk)
            l, k = self.gradient(X[j], y[j], m1[j], m2[j])
            loss, g = loss + l, k if g is None else [p + q for p, q in zip(g, k)]
        self.update([p / np.float32(len(X)) for p in g], lr)
        return loss / len(X)

    def update(self, g, lr, momentum=0.3, clip=5.0):
        norm = np.sqrt(sum(float(np.vdot(x, x)) for x in g))
        c = np.float32(min(1.0, clip / (norm + 1e-6)))
        for p, v, x in zip(self.W + self.b, self.v, g):
            v *= np.float32(momentum); v += c * x
            p -= np.float32(lr) * v

'''
import subprocess
orig=subprocess.run(['git','show','HEAD:'+p],capture_output=True,text=True).stdout
oldstep=orig[orig.index("    def step(self"):orig.index("    def copy(self)")]
s=s.replace(old,oldstep+new)
s=s.replace("loss = net.step(X, y, m1[a:a + n], m2[b:b + n], lr)","loss = net.step_whole(X, y, m1[a:a + n], m2[b:b + n], lr)")
s=s.replace("test = float(((net.predict(watch[0]) - watch[1]) ** 2).mean())","test = float(np.mean([((net.predict(watch[0][i:i + 1024]) - watch[1][i:i + 1024]) ** 2).sum() for i in range(0, len(watch[1]), 1024)]) * -(-len(watch[1]) // 1024) / len(watch[1]))")
open(p,'w').write(s)
E
cat > $TMPDIR/eq.py <<'E'
import sys; sys.path.insert(0,'entries/jeong-2026')
import numpy as np, ann
r=np.random.default_rng(0); X=r.normal(size=(5000,15)).astype('f4'); y=(X[:,:1]*50+300).astype('f4')
A,B=ann.Net(15,np.random.default_rng(1)),ann.Net(15,np.random.default_rng(1)); m1,m2=ann._masks()
for s in range(50): A.step(X,y,m1[:5000],m2[:5000],.005); B.step_whole(X,y,m1[:5000],m2[:5000],.005)
print("max weight diff after 50 steps",max(np.abs(p-q).max() for p,q in zip(A.W+A.b,B.W+B.b)))
E
V=executed/jeong-2026/.venv/bin/python; $V $TMPDIR/eq.py; $V $TMPDIR/bench.py; $V $TMPDIR/rep.py >/dev/null
```

```
max weight diff after 50 steps 8.940697e-08
1 workers, ms per step [31.2]
2 workers, ms per step [31.1, 36.0]
4 workers, ms per step [49.4, 56.2, 56.4, 54.1]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/mknew.py <<'E'
import nbformat
from nbformat.v4 import new_notebook,new_markdown_cell as M,new_code_cell as C
eq=nbformat.read('entries/jeong-2026/equalised_data_and_other_decoders.ipynb',4)
head=eq.cells[0].source
pre=head[head.index("Paper. Jeong"):head.index("This notebook tests two claims")]
PIN='''import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"     # many small fits run in parallel
# One code path in the numerical libraries on every x86 machine, so that the digits do not depend on the processor.
os.environ["OPENBLAS_CORETYPE"] = "Haswell"
os.environ["NPY_DISABLE_CPU_FEATURES"] = "X86_V4 AVX512_ICL AVX512_SPR"
'''
cells=[]
cells.append(M("# Jeong & Choi: checks of the training schedule, one session's clock and doubtful units\n"+pre+'''This notebook decides no claim. It holds checks an independent verifier asked for on claims of `distance_regressor.ipynb` and
`behaviour_and_events.ipynb`: whether the shorter training schedule gives the errors of the code's own, whether the spikes and the tracking of
#21JAN5-210723-180401_IL share a clock, and whether units that share spikes or fire below 0.5 Hz change what is found.

| Claim | Status |
|---|---|
| fig2d-distance-decoded-above-shuffle, fig7c-distance-without-top-units | tested in `distance_regressor.ipynb`; the schedule is checked here |
| fig7b-distance-importance-small, fig7f-importance-scores-uncorrelated | tested in `distance_regressor.ipynb`; repeated here without doubtful units |
| fig5b-head-entry-clusters, fig5d-head-withdrawal-clusters, fig5s2-type1-type2-overlap | tested in `behaviour_and_events.ipynb`; repeated here without doubtful units |'''))
cells.append(C(PIN+'''import time

import numpy as np
import pandas as pd
from concurrent.futures import ProcessPoolExecutor
from scipy import stats

import ann
import lobster as L
import prism

pd.set_option("display.width", 200)
pd.set_option("display.max_columns", 40)
started = time.time()
lob, _ = L.session_names()
fine = L.load_fine(lob)
spikes = L.load_spikes(lob)
events = {n: L.event_times(L.load_behavior(n)) for n in lob}
dist = {n: fine[n]["dist"] for n in lob}
zone = {n: fine[n]["zone"] for n in lob}
session = np.repeat(np.arange(len(lob)), [len(spikes[n]) for n in lob])'''))
cells.append(M("## Data check"))
s=C('''print("sessions", len(lob), "; units", len(session), "; 50 ms bins", sum(map(len, dist.values())), "; trials", sum(map(len, events.values())))
print("distance (cm), smallest and largest:", round(min(d.min() for d in dist.values()), 1), round(max(d.max() for d in dist.values()), 1))
print("columns of the deposited vectors equal the sorted units in every session:", all(fine[n]["X"].shape[1] == len(spikes[n]) for n in lob))'''); s.metadata['tags']=['sanity']; cells.append(s)
cells.append(M('''## The code's training schedule against the one used

The code (LocationRegressor.py) trains on the whole training set at a learning rate of 0.005, cut tenfold when the training loss stalls for 300 steps, for at most
20000 steps, and stops when the loss on the test fold has not improved for 1000. `ann.train_code` does the same. The entry uses 4500 steps on batches of 512
bins. Both are run here on the first fold of four sessions, evenly spaced in the list, with all units and without the top 20%. The top units
are the last ones of the deposited `FI_rank.csv`, as LocationRegressor_FI.py takes them.'''))
cells.append(C('''MAIN = "fig2d-distance-decoded-above-shuffle"
some = [lob[i] for i in np.linspace(0, len(lob) - 1, 4).astype(int)]

def units_kept(n, which):
    order = fine[n]["rank"] - 1
    return np.arange(len(order)) if which == "all" else np.sort(order[: -int(np.round(len(order) * 0.2))])

def one_fold(args):
    n, which, schedule = args
    X, y = np.clip(fine[n]["X"][:, units_kept(n, which)], -5, 5).astype(np.float32), (dist[n] / ann.PX2CM).astype(np.float32)
    train, test = ann.make_folds(zone[n])[0]
    rng, watch = np.random.default_rng(L.seed(MAIN)), (X[test], y[test])
    if schedule == "code":
        net, best, steps = ann.train_code(X[train], y[train], watch, rng)
    else:
        net, best, steps = ann.train(X[train], y[train], rng, watch=watch)[0], np.nan, ann.STEPS
    return dict(session=n, units=which, schedule=schedule, error=float(np.abs(net.predict(watch[0]) - y[test]).mean() * ann.PX2CM), best=best, steps=steps)

t0 = time.time()
with ProcessPoolExecutor(4) as ex:
    fits = pd.DataFrame(ex.map(one_fold, [(n, w, s) for s in ("code", "batches") for w in ("all", "without top 20%") for n in some]))
print(f"{time.time() - t0:.0f} s")
print("the code's schedule, step of the best weights and steps taken:")
print(fits[fits.schedule == "code"].drop(columns="schedule").round(2).to_string(index=False))'''))
cells.append(C('''wide = fits.pivot(index=["units", "session"], columns="schedule", values="error")
wide["batches minus code"] = wide.batches - wide.code
print("error (cm) on one fold:")
print(wide.round(2).to_string())
for w, g in wide.groupby(level=0):
    d = g["batches minus code"]
    print(f"{w}: code {g.code.mean():.2f}, batches {g.batches.mean():.2f}, difference {d.mean():.2f} (SD {d.std(ddof=1):.2f}, largest {d.abs().max():.2f}) cm")
rise = wide.xs("without top 20%")[["batches", "code"]] - wide.xs("all")[["batches", "code"]]
print("rise in error without the top 20%, mean over the four sessions:", rise.mean().round(2).to_dict(), "cm")'''))
cells.append(M("SCHED"))
cells.append(M('''## The clock of #21JAN5-210723-180401_IL

In this session the linear decoder of `distance_regressor.ipynb` found nothing at any shift, and the ensemble's response around withdrawal was largest 5 s after it. The network
is run here with the tracking shifted by -10 to 10 s in steps of 1 s. The folds are five contiguous blocks, since single test bins with neighbours in training can be decoded at any
shift from slow changes in the activity. The session before it in the list is shown for comparison.'''))
cells.append(C('''odd = "#21JAN5-210723-180401_IL"
pair = [odd, lob[lob.index(odd) - 1]]
shifts = np.arange(-10, 11)

def shifted(args):
    n, s = args
    k, X, y, z = s * L.RATE, fine[n]["X"], dist[n], zone[n]
    if k > 0:                                    # bin i of the activity with the position k bins earlier
        X, y, z = X[k:], y[:-k], z[:-k]
    elif k < 0:
        X, y, z = X[:k], y[-k:], z[-k:]
    r = ann.cross_validate(dict(X=X, dist=y, strata=z, seed=L.seed(MAIN), folds="blocks", control=False))
    return ann.mae(r, y, key="last"), np.corrcoef(r["last"], y)[0, 1], np.abs(y - np.median(y)).mean()

with ProcessPoolExecutor(4) as ex:
    res = np.array(list(ex.map(shifted, [(n, s) for n in pair for s in shifts]))).reshape(2, len(shifts), 3)
print("network, contiguous blocks, weights of the last step: error (cm) and correlation of decoded with true distance, by shift of the tracking (s)")
print(pd.DataFrame(np.c_[res[0, :, :2], res[1, :, :2]], index=shifts, columns=pd.MultiIndex.from_product([pair, ["error", "r"]])).round(3).to_string())
for n, v in zip(pair, res):
    print(f"{n}: lowest error {v[:, 0].min():.2f} cm at {shifts[v[:, 0].argmin()]} s, highest r {v[:, 1].max():.3f} at {shifts[v[:, 1].argmax()]} s; at zero shift {v[10, 0]:.2f} cm, r {v[10, 1]:.3f}; guessing the median {v[10, 2]:.2f} cm")
r = ann.cross_validate(dict(X=fine[odd]["X"], dist=dist[odd], strata=zone[odd], seed=L.seed(MAIN) + lob.index(odd)))
print(f"{odd}, the main analysis (shuffled folds): error {ann.mae(r, dist[odd]):.2f} cm, shuffled regressor {ann.mae(r, dist[odd], key='fake'):.2f} cm")'''))
cells.append(C('''# The trials' clock: the ensemble's response to the first lick and the gate's opening as well as withdrawal, shifts of 1 s.
def response(units, times):
    """Mean squared z of the trial-averaged activity within 0.5 s of the times, times the number of trials (1 for no response)."""
    score = []
    for u in units:
        c = np.histogram(u[1], np.arange(0, 2200, 0.1))[0].astype(float)
        c = (c - c.mean()) / c.std()
        i = (times / 0.1).astype(int)
        i = i[(i > 5) & (i < len(c) - 5)]
        score.append((c[i[:, None] + np.arange(-5, 5)].mean(0) ** 2).mean() * len(i))
    return np.mean(score)
e = events[odd]
print(odd, ": response within 0.5 s of each event, with the event's time shifted (s)")
print(pd.DataFrame({k: [response(spikes[odd], e[k].to_numpy() + s) for s in shifts] for k in ("on", "lick", "hw", "off")}, index=shifts).round(2).T.to_string())
print("time from first lick to withdrawal, median", round(float((e.hw - e.lick).median()), 1), "s; from withdrawal to gate closing", round(float((e.off - e.hw).median()), 1), "s")'''))
cells.append(M("CLOCK"))
cells.append(M('''## Without units that share spikes, and without units below 0.5 Hz

`behaviour_and_events.ipynb` lists 37 pairs of units in which over half of the smaller unit's spikes fall within 0.1 ms of the other's, and 47 units below 0.5 Hz. Here the smaller unit
of each such pair is left out, then the units below 0.5 Hz, then both. The regressor is trained again without them on one fold of five in every session, with 10 repeats of
the shuffling, and the classifier and the clusterings are repeated.'''))
cells.append(C('''def shared(a, b):
    a, b = (a, b) if len(a) <= len(b) else (b, a)
    j = np.clip(np.searchsorted(b, a), 1, len(b) - 1)
    return (np.minimum(abs(a - b[j - 1]), abs(a - b[j])) < 1e-4).mean()

start = np.r_[0, np.cumsum([len(spikes[n]) for n in lob])]
double, low = np.zeros(len(session), bool), np.zeros(len(session), bool)
for k, n in enumerate(lob):
    t = [u[1] for u in spikes[n]]
    lo, hi = events[n].on.iloc[0], events[n].off.iloc[-1]
    low[start[k]:start[k + 1]] = [((x >= lo) & (x <= hi)).sum() / (hi - lo) < 0.5 for x in t]
    for i in range(len(t)):
        for j in range(i):
            if shared(t[i], t[j]) > 0.5:
                double[start[k] + (i if len(t[i]) <= len(t[j]) else j)] = True
sets = {"all units": np.ones(len(session), bool), "without shared": ~double, "without low-rate": ~low, "without both": ~(double | low)}
print("units kept:", {k: int(v.sum()) for k, v in sets.items()}, "; fewest left in a session:", {k: int(np.bincount(session[v]).min()) for k, v in sets.items()})

XY = {n: v[0] for n, v in L.classifier_vectors(spikes, events, [(-1, 1)]).items()}
dist_fi, event_fi = {}, {}
for name, keep in sets.items():
    in_session = [keep[session == k] for k in range(len(lob))]
    run = ann.run_all([dict(X=fine[n]["X"][:, m], dist=dist[n], strata=zone[n], zone=zone[n], seed=L.seed("fig7b-distance-importance-small") + k, control=False, repeats=10, n_folds=1)
                       for k, (n, m) in enumerate(zip(lob, in_session))])
    dist_fi[name] = np.concatenate([r["importance"][:, 0] for r in run])
    rng = np.random.default_rng(L.seed("fig7d-event-importance-small"))
    event_fi[name] = np.concatenate([L.classify(X.reshape(len(y), -1, 40)[:, m].reshape(len(y), -1), y, rng, 10)["pfi"] for (X, y), m in ((XY[n], m) for n, m in zip(lob, in_session))])
    x, e = dist_fi[name], event_fi[name]
    inside = ~(L.rout(x) | L.rout(e))
    c = stats.pearsonr(x[inside], e[inside])
    print(f"{name}: error {np.mean([ann.mae(r, dist[n]) for r, n in zip(run, lob)]):.2f} cm; distance importance median {np.median(x):.3f}, 95th percentile {np.percentile(x, 95):.3f} cm; "
          f"event importance median {np.median(e):.4f}, 95th percentile {np.percentile(e, 95):.4f}; correlation after ROUT n {inside.sum()}, r {c.statistic:.3f}, p {c.pvalue:.2g}")'''))
cells.append(C('''V, name_of, _ = L.unit_vectors(spikes, events)
region = np.array([L.region(n) for n in name_of])
for name, keep in sets.items():
    for method in ("methods, weighted", "code"):
        lab = {k: L.METHODS[method](V[k][keep]) for k in ("lick", "hw")}
        he, hw = (L.valid_groups(lab[k]) for k in ("lick", "hw"))
        ty = L.unit_types(he, hw)
        share = [100 * (he[hw == g] == g).mean() for g in (1, 2)]
        largest = [np.bincount(he[hw == g])[1:].argmax() + 1 == g for g in (1, 2)]
        pl = region[keep] == "PL"
        print(f"{name} | {method}: head-entry groups {np.bincount(he)[1:].tolist()}, head-withdrawal groups {np.bincount(hw)[1:].tolist()}; Type 1 {(ty == 1).sum()} ({share[0]:.1f}% of HW1), "
              f"Type 2 {(ty == 2).sum()} ({share[1]:.1f}% of HW2), largest overlap {largest}; PL and IL: Type 1 {100 * (ty[pl] == 1).mean():.1f} and {100 * (ty[~pl] == 1).mean():.1f}%, Type 2 {100 * (ty[pl] == 2).mean():.1f} and {100 * (ty[~pl] == 2).mean():.1f}%")
print(f"\\nnotebook {(time.time() - started) / 60:.0f} min")'''))
cells.append(M("UNITS"))
cells.append(M("SUMMARY"))
nb=new_notebook(cells=cells,metadata=eq.metadata)
nbformat.write(nb,'entries/jeong-2026/training_schedule_and_unit_checks.ipynb')

# pins and changes in the other notebooks
for f in ('behaviour_and_events','distance_regressor','equalised_data_and_other_decoders'):
    p=f'entries/jeong-2026/{f}.ipynb'; nb=nbformat.read(p,4); c=nb.cells[1]
    a='import os\nos.environ["OPENBLAS_NUM_THREADS"] = "1"     # many small fits run in parallel\n'
    if 'CORETYPE' not in c.source:
        assert a in c.source; c.source=c.source.replace(a,PIN)
    nbformat.write(nb,p)
E
python $TMPDIR/mknew.py
cat > $TMPDIR/runnb.py <<'E'
# run code cells of a notebook as a script: runnb.py nb cell cell ...
import sys,nbformat,os,time
sys.path.insert(0,'entries/jeong-2026')
nb=nbformat.read('entries/jeong-2026/'+sys.argv[1],4)
import matplotlib; matplotlib.use('Agg')
for i in map(int,sys.argv[2:]):
    print(f'--- [{i}]',flush=True); t=time.time(); exec(compile(nb.cells[i].source,f'c{i}','exec'),globals()); print(f'   ({time.time()-t:.0f} s)',flush=True)
E
V=executed/jeong-2026/.venv/bin/python; python $TMPDIR/dump.py entries/jeong-2026/training_schedule_and_unit_checks.ipynb | grep "^=== "; time $V $TMPDIR/runnb.py training_schedule_and_unit_checks.ipynb 1 3 9 10 11; date -u
```

```
=== [0] markdown 
=== [1] code 
=== [2] markdown 
=== [3] code ['sanity']
=== [4] markdown 
=== [5] code 
=== [6] code 
=== [7] markdown 
=== [8] markdown 
=== [9] code 
=== [10] code 
=== [11] markdown 
=== [12] markdown 
=== [13] code 
=== [14] code 
=== [15] markdown 
=== [16] markdown 
--- [1]
   (6 s)
--- [3]
[... 44 more lines not kept]
```

**Agent**

Small scoping bug, easy to fix. I'll also make the code changes to the other notebooks now, so the development runs cover everything.

**Agent calls Bash**

```bash
sed -i "s/^cells.append(C('''MAIN = \"fig2d-distance-decoded-above-shuffle\"\$/cells.append(C('''/; s/^session = np.repeat(np.arange(len(lob)), \[len(spikes\[n\]) for n in lob\])'''))/session = np.repeat(np.arange(len(lob)), [len(spikes[n]) for n in lob])\nMAIN = \"fig2d-distance-decoded-above-shuffle\"'''))/" $TMPDIR/mknew.py
sed -i "s/^cells.append(C('''\$/cells.append(C('''# Four sessions, first fold./" $TMPDIR/mknew.py
python $TMPDIR/mknew.py
cat > $TMPDIR/mkedit.py <<'E'
import nbformat
from nbformat.v4 import new_code_cell as C, new_markdown_cell as M
R='entries/jeong-2026/'
def load(f): return nbformat.read(R+f,4)
def find(nb,t): 
    r=[i for i,c in enumerate(nb.cells) if t in c.source]; assert len(r)==1,(t,r); return r[0]
def rep(nb,a,b):
    i=find(nb,a); assert nb.cells[i].source.count(a)==1; nb.cells[i].source=nb.cells[i].source.replace(a,b)
# ---- distance regressor
nb=load('distance_regressor.ipynb')
i=find(nb,'### The two training schedules'); del nb.cells[i:i+2]
rep(nb,'random_removed = reduced(0, keep_rand, n_folds=1)','random_removed = reduced(0, keep_rand)')
rep(nb,'''rand = per_session(random_removed)
first = [~np.isnan(r["pred"]) for r in random_removed]          # the fold scored for the random removal
a1 = np.array([np.abs(r["pred"] - dist[n])[f].mean() for r, n, f in zip(noace[0], lob, first)])
''','''rand = per_session(random_removed)
''')
rep(nb,'''print(f"  against (b), as many random others removed, one fold: {a1.mean():.2f} against {rand.mean():.2f} cm;", prism.show(prism.paired(a1, rand)), f"; Wilcoxon p {stats.wilcoxon(a1, rand).pvalue:.3g}")''',
'''print(f"  against (b), as many random others removed: {rand.mean():.2f} (SD {rand.std(ddof=1):.2f}) cm;", prism.show(prism.paired(a, rand)), f"; Wilcoxon p {stats.wilcoxon(a, rand).pvalue:.3g}")
print(f"  (b) against all units:", prism.show(prism.paired(rand, mae)), "; (b) against shuffled:", prism.show(prism.paired(rand, fake)))''')
i=find(nb,'the baseline event:"')
nb.cells[i].source+='''
rng = np.random.default_rng(L.seed("distance-units-modulated-in-e-zone", 1))
by_chance = []
for n in lob:
    e = events[n]
    sets = [np.sort(rng.uniform(e.on.iloc[0], e.off.iloc[-1], len(e))) for _ in range(2)]
    by_chance += [[(np.abs(L.event_vector(u[1], t, base[n])) > 3).any() for t in sets] for u in spikes[n]]
by_chance = np.array(by_chance)
print(f"around as many random times of the session: {100 * by_chance[:, 0].mean():.1f}%; around at least one of two such sets, as for two events: {100 * by_chance.any(1).mean():.1f}%")'''
i=find(nb,'label values {np.unique(lab)}')
nb.cells[i].source=nb.cells[i].source.replace('''    e, nest = np.abs(''','''    print(n, "labelled bins by zone, N, F, E:", np.bincount(zone[n][flag], minlength=3).tolist(), "of", np.bincount(zone[n], minlength=3).tolist())
    e, nest = np.abs(''')
nbformat.write(nb,R+'distance_regressor.ipynb')
# ---- behaviour
nb=load('behaviour_and_events.ipynb')
i=find(nb,'names = [{f.split("/")[0]')
c=C('''# Everything the deposit holds: per zip, its folders and its files by kind.
import re
for name in ("BehaviorData.zip", "raw.zip", "FineDistanceDataset.zip", "EventClassificationData_4C.zip"):
    with L._zip(name) as z:
        files = [f for f in z.namelist() if not f.endswith("/")]
    folder = {f.split("/")[0] for f in files if "/" in f}
    kind = pd.Series([re.sub(r"\\d+(?=\\.mat$)", "N", re.sub(r".*(?:_eTe1|_Vid1)", "*", re.sub(r"#?[^/]*\\d{6}-\\d{6}(?:_[PI]L)?", "SESSION", f))) for f in files])
    kind = kind.where(~kind.str.contains("/recording/"), "SESSION/recording/*" + kind.str[-4:])
    print(f"{name}: {len(files)} files, {len(folder)} session folders")
    print("    " + "\\n    ".join(f"{k}  x {v}" for k, v in kind.value_counts().items()))
print("\\nREADME.md of the deposit:\\n")
print(open(L.ROOT + "README.md").read())''')
nb.cells.insert(i,c)
nbformat.write(nb,R+'behaviour_and_events.ipynb')
E
python $TMPDIR/mkedit.py
V=executed/jeong-2026/.venv/bin/python
cat > $TMPDIR/runzip.py <<'E'
import sys; sys.argv=['x','behaviour_and_events.ipynb']; 
E
(cd $TMPDIR && cat > zip.py <<'E'
import sys,nbformat; sys.path.insert(0,'entries/jeong-2026')
import pandas as pd, lobster as L
nb=nbformat.read('entries/jeong-2026/behaviour_and_events.ipynb',4)
exec(next(c.source for c in nb.cells if 'Everything the deposit' in c.source))
E
)
$V $TMPDIR/zip.py | head -70 & $V $TMPDIR/runnb.py training_schedule_and_unit_checks.ipynb 1 9 10 13 14 > $TMPDIR/new1.txt 2>&1; wait; cat $TMPDIR/new1.txt; date -u
```

```
Exit code 143
Command timed out after 1h 0m 0s
BehaviorData.zip: 49 files, 0 session folders
    SESSION.mat  x 49
raw.zip: 912 files, 40 session folders
    *_1_N.mat  x 284
    *_1-03_DONE_N.mat  x 87
    *_1_DONE_N.mat  x 64
    *_1-01_DONE_N.mat  x 57
    *_1-02_DONE_N.mat  x 46
    SESSION/FPS.txt  x 40
    SESSION/SESSION.Tbk  x 40
    SESSION/SESSION.Tdx  x 40
    SESSION/SESSION.tin  x 40
    SESSION/SESSION.tnt  x 40
    SESSION/SESSION.tsq  x 40
    *_buttered.csv  x 40
    *_1-04_DONE_N.mat  x 39
    *_1-09_DONE_N.mat  x 22
    *_1-01_N.mat  x 22
[... 52 more lines not kept]
```

**Agent**

Something hung and used up the hour's limit. I'll find out where, and put a `timeout` on every command from here on.

**Agent calls Bash**

```bash
date -u; cat $TMPDIR/new1.txt | cut -c1-600; ps aux | grep -v grep | grep -E "runnb|zip.py" | head; free -g | head -2
```

```
Tue Dec 29 09:37:30 UTC 2026
--- [1]
   (6 s)
--- [9]
               total        used        free      shared  buff/cache   available
Mem:              15           1           8           0           5          14
```

**Agent calls Bash**

```bash
export OPENBLAS_NUM_THREADS=1 OPENBLAS_CORETYPE=Haswell NPY_DISABLE_CPU_FEATURES="X86_V4 AVX512_ICL AVX512_SPR"
V=executed/jeong-2026/.venv/bin/python
sed 's/np.arange(-10, 11)/np.arange(-1, 2)/; s/v\[10,/v[1,/g' $TMPDIR/runnb.py >/dev/null
cat > $TMPDIR/small.py <<'E'
import sys,re; src=open(sys.argv[1]).read()
E
time timeout 60 $V - <<'E'
import sys,time; sys.path.insert(0,'entries/jeong-2026')
import nbformat
nb=nbformat.read('entries/jeong-2026/training_schedule_and_unit_checks.ipynb',4)
exec(nb.cells[1].source)
t=time.time(); exec(nb.cells[9].source.replace('np.arange(-10, 11)','np.arange(-1, 2)').replace('v[10,','v[1,')); print(time.time()-t)
E
```

```
Exit code 124

real	1m0.022s
user	2m52.181s
sys	0m1.924s
```

**Agent**

Not a deadlock this time, since the CPU was busy. I'll profile one job.

**Agent calls Bash**

```bash
export OPENBLAS_NUM_THREADS=1 OPENBLAS_CORETYPE=Haswell NPY_DISABLE_CPU_FEATURES="X86_V4 AVX512_ICL AVX512_SPR"
V=executed/jeong-2026/.venv/bin/python
timeout 50 $V - <<'E'
import sys,time; sys.path.insert(0,'entries/jeong-2026')
import numpy as np, ann, lobster as L
n="#21JAN5-210723-180401_IL"; d=L.load_fine([n])[n]
for folds in ("shuffled","blocks"):
    X=np.clip(d["X"],-5,5).astype('f4'); y=(d["dist"]/ann.PX2CM).astype('f4')
    tr,te=ann.make_folds(d["zone"],folds)[0]
    for w in (None,(X[te],y[te])):
        t=time.time(); ann.train(X[tr],y[tr],np.random.default_rng(1),500,watch=w); print(folds,w is not None,round(time.time()-t,2),flush=True)
for k,name in ((0,'zero'),(20,'shift')):
    XX,yy=(d["X"],d["dist"]) if not k else (d["X"][k:],d["dist"][:-k])
    x=np.clip(XX,-5,5).astype('f4'); y=(yy/ann.PX2CM).astype('f4'); print(name,x.flags['C_CONTIGUOUS'],y.flags['C_CONTIGUOUS'],flush=True)
    tr=np.arange(7000,len(x)); t=time.time(); ann.train(x[tr],y[tr],np.random.default_rng(1),500); print(round(time.time()-t,2),flush=True)
E
```

```
shuffled False 0.45
shuffled True 0.34
blocks False 0.34
blocks True 0.35
zero False True
0.34
shift False True
0.34
```

**Agent calls Bash**

```bash
export OPENBLAS_NUM_THREADS=1 OPENBLAS_CORETYPE=Haswell NPY_DISABLE_CPU_FEATURES="X86_V4 AVX512_ICL AVX512_SPR"
V=executed/jeong-2026/.venv/bin/python
python - <<'E'
import os
p=os.environ['TMPDIR']+'/mknew.py'; s=open(p).read()
def r(a,b):
    global s; assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r("Both are run here on the first fold of four sessions, evenly spaced in the list, with all units","Both are run here on the first fold of two sessions, a third and two thirds down the list, with all units")
r("# Four sessions, first fold.","# Two sessions, first fold.")
r("some = [lob[i] for i in np.linspace(0, len(lob) - 1, 4).astype(int)]","some = [lob[len(lob) // 3], lob[2 * len(lob) // 3]]")
r("(SD {d.std(ddof=1):.2f}, largest {d.abs().max():.2f}) ","(by session {d.round(2).tolist()}) ")
r("mean over the four sessions","mean over the two sessions")
r(" The session before it in the list is shown for comparison.","")
i=s.index("pair = [odd"); j=s.index("cells.append(C('''# The trials' clock")
s=s[:i]+'''shifts = np.arange(-10, 11)

def shifted(s):
    k, X, y, z = s * L.RATE, fine[odd]["X"], dist[odd], zone[odd]
    if k > 0:                                    # bin i of the position with the activity k bins later
        X, y, z = X[k:], y[:-k], z[:-k]
    elif k < 0:
        X, y, z = X[:k], y[-k:], z[-k:]
    r = ann.cross_validate(dict(X=X, dist=y, strata=z, seed=L.seed(MAIN), folds="blocks", control=False))
    return ann.mae(r, y, key="last"), np.corrcoef(r["last"], y)[0, 1]

with ProcessPoolExecutor(4) as ex:
    res = np.array(list(ex.map(shifted, shifts)))
print("network, contiguous blocks, weights of the last step: error (cm) and correlation of decoded with true distance, by shift of the tracking (s)")
print(pd.DataFrame(res, index=shifts, columns=["error", "r"]).round(3).T.to_string())
print(f"lowest error {res[:, 0].min():.2f} cm at {shifts[res[:, 0].argmin()]} s, highest r {res[:, 1].max():.3f} at {shifts[res[:, 1].argmax()]} s; guessing the median {np.abs(dist[odd] - np.median(dist[odd])).mean():.2f} cm")
r = ann.cross_validate(dict(X=fine[odd]["X"], dist=dist[odd], strata=zone[odd], seed=L.seed(MAIN) + lob.index(odd)))
print(f"the main analysis (shuffled folds): error {ann.mae(r, dist[odd]):.2f} cm, shuffled regressor {ann.mae(r, dist[odd], key='fake'):.2f} cm")\'\'\'))
'''+s[j:]
r(", then the units below 0.5 Hz, then both. The",", then the units below 0.5 Hz. The")
r(', "without both": ~(double | low)}','}')
open(p,'w').write(s)
import nbformat
q='entries/jeong-2026/behaviour_and_events.ipynb'; nb=nbformat.read(q,4)
c=next(c for c in nb.cells if 'Everything the deposit' in c.source); i=c.source.index('    kind = pd.Series'); k=c.source.index('    print(f"{name}: {len(files)} files')
c.source=c.source[:i]+'''    kind = pd.Series([re.sub(r"[^/]*/recording/.*\\.", "SESSION/recording/*.", f) if "/recording/" in f else re.sub(r"[^/]*\\d{6}-\\d{6}(_[PI]L)?(_Vid1)?", "SESSION", f) for f in files])
'''+c.source[k:]
nbformat.write(nb,q)
E
python $TMPDIR/mknew.py
timeout 60 $V $TMPDIR/zip.py | head -32
date -u
cat > $TMPDIR/run2.py <<'E'
import sys,time; sys.path.insert(0,'entries/jeong-2026')
import nbformat
nb=nbformat.read('entries/jeong-2026/training_schedule_and_unit_checks.ipynb',4)
for i in map(int,sys.argv[1:]):
    t=time.time(); print(f'--- [{i}]',flush=True); exec(nb.cells[i].source); print(f'   ({time.time()-t:.0f} s)',flush=True)
E
timeout 170 $V $TMPDIR/run2.py 1 10 14
```

```
Exit code 1
BehaviorData.zip: 49 files, 0 session folders
    SESSION.mat  x 49
raw.zip: 912 files, 40 session folders
    SESSION/recording/*.mat  x 632
    SESSION/FPS.txt  x 40
    SESSION/SESSION.Tbk  x 40
    SESSION/SESSION.Tdx  x 40
    SESSION/SESSION.tin  x 40
    SESSION/SESSION.tnt  x 40
    SESSION/SESSION.tsq  x 40
    SESSION/SESSION_buttered.csv  x 40
FineDistanceDataset.zip: 201 files, 40 session folders
    SESSION/SESSION_frameInfo.mat  x 40
    SESSION/SESSION_wholeSessionUnitData.csv  x 40
    SESSION/FI_rank.csv  x 40
    SESSION/FPS.txt  x 40
    SESSION/SESSION_buttered.csv  x 40
    SESSION/bool_distracted.csv  x 1
EventClassificationData_4C.zip: 40 files, 0 session folders
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
export OPENBLAS_NUM_THREADS=1 OPENBLAS_CORETYPE=Haswell NPY_DISABLE_CPU_FEATURES="X86_V4 AVX512_ICL AVX512_SPR"
V=executed/jeong-2026/.venv/bin/python
cat > $TMPDIR/run2.py <<'E'
import sys,time,traceback; sys.path.insert(0,'entries/jeong-2026')
import nbformat
nb=nbformat.read('entries/jeong-2026/training_schedule_and_unit_checks.ipynb',4)
def go(src,label):
    t=time.time(); print(f'--- [{label}]',flush=True)
    try: exec(src,globals())
    except Exception: traceback.print_exc()
    print(f'   ({time.time()-t:.0f} s)',flush=True)
go(nb.cells[1].source,1)
d=nbformat.read('entries/jeong-2026/distance_regressor.ipynb',4)
s=next(c.source for c in d.cells if 'around as many random' in c.source)
go(s[s.index('base = {n'):],'DR')
for i in map(int,sys.argv[1:]): go(nb.cells[i].source,i)
E
timeout 2700 $V $TMPDIR/run2.py 9 10 13 14 5 6 2>&1 | tee $TMPDIR/new2.txt; date -u
```

```
--- [1]
   (6 s)
--- [DR]

For reference, the share of units that pass 3 sigma around gate opening itself, the baseline event: 41.8%
around as many random times of the session: 32.0%; around at least one of two such sets, as for two events: 41.3%
   (0 s)
--- [9]
network, contiguous blocks, weights of the last step: error (cm) and correlation of decoded with true distance, by shift of the tracking (s)
          -10     -9      -8      -7      -6      -5      -4      -3      -2      -1       0       1       2       3       4       5       6       7       8       9       10
error  22.570  22.503  22.020  21.204  20.459  20.491  21.042  21.468  21.624  21.729  21.895  22.887  23.200  22.270  20.997  20.130  19.761  19.958  20.911  21.939  22.829
r       0.008   0.014   0.069   0.148   0.201   0.198   0.147   0.131   0.137   0.141   0.142   0.014  -0.035   0.063   0.169   0.234   0.265   0.258   0.173   0.086  -0.017
lowest error 19.76 cm at 6 s, highest r 0.265 at 6 s; guessing the median 21.00 cm
the main analysis (shuffled folds): error 17.35 cm, shuffled regressor 21.94 cm
   (169 s)
--- [10]
#21JAN5-210723-180401_IL : response within 0.5 s of each event, with the event's time shifted (s)
        -10   -9     -8    -7     -6    -5    -4     -3     -2     -1      0     1      2      3      4      5     6      7      8     9      10
on     2.96  1.52   1.06  1.09   1.23  2.59  2.25   4.20   6.88  18.00  20.47  6.31   7.00   1.66   1.61   1.09  1.26   1.69   3.36  9.95  10.17
lick   0.97  1.03   1.69  2.57   2.60  5.00  5.55  14.81  20.27   7.00  12.35  2.05   1.90   1.17   1.33   1.49  5.10  12.98  11.49  6.27   6.82
[... 42 more lines not kept]
```

**Agent calls Bash**

```bash
export OPENBLAS_NUM_THREADS=1 OPENBLAS_CORETYPE=Haswell NPY_DISABLE_CPU_FEATURES="X86_V4 AVX512_ICL AVX512_SPR"
V=executed/jeong-2026/.venv/bin/python
cat > $TMPDIR/clock.py <<'E'
import sys,time; sys.path.insert(0,'entries/jeong-2026')
import numpy as np, pandas as pd, lobster as L
from concurrent.futures import ProcessPoolExecutor
lob,_=L.session_names(); fine=L.load_fine(lob); spikes=L.load_spikes(lob); ev={n:L.event_times(L.load_behavior(n)) for n in lob}
odd="#21JAN5-210723-180401_IL"; shifts=np.arange(-10,11)
def lin(n):
    out=[]
    for s in shifts:
        k=s*20; X,y=np.clip(fine[n]["X"],-5,5),fine[n]["dist"]
        if k>0: X,y=X[k:],y[:-k]
        elif k<0: X,y=X[:k],y[-k:]
        A=np.c_[X,np.ones(len(X))]; p=np.zeros(len(y))
        for te in np.array_split(np.arange(len(y)),5):
            tr=np.r_[0:te[0],te[-1]+1:len(y)]; p[te]=A[te]@np.linalg.solve(A[tr].T@A[tr],A[tr].T@y[tr])
        out.append(np.corrcoef(p,y)[0,1])
    return out
def psth(n):
    out=[]
    for k in ("on","lick","hw","off"):
        t=ev[n][k].to_numpy(); e=np.arange(-15,15.01,.5); c=[]
        for u in spikes[n]:
            h=np.diff(np.searchsorted(u[1],t[:,None]+e),axis=1).mean(0); r=np.histogram(u[1],np.arange(ev[n].on.iloc[0],ev[n].off.iloc[-1],.5))[0]
            c.append((h-r.mean())/r.std())
        out.append((np.array(c)**2).mean(0))
    return out
with ProcessPoolExecutor(4) as ex: R=np.array(list(ex.map(lin,lob))); P=np.array(list(ex.map(psth,lob)))
print("linear best shift counts",dict(zip(*np.unique(shifts[R.argmax(1)],return_counts=True)))); 
for i,n in enumerate(lob):
    if abs(shifts[R[i].argmax()])>1: print(n,"best",shifts[R[i].argmax()],R[i].max().round(3),"zero",R[i,10].round(3))
i=lob.index(odd); print(odd,R[i].round(2))
# tracking against the beam
for n in lob:
    d=fine[n]; ir=np.vstack([x["ir"] for x in L.load_behavior(n)["trials"]]); best=[]
    for s in np.arange(-10,11):
        m=np.zeros(len(d["t"]),bool)
        for a,b in ir: m|=(a+s<d["t"])&(d["t"]<b+s)
        best.append(d["dist"][m].mean())
    if n==odd or np.argmin(best)!=10: print("tracking vs beam",n,"closest to the robot at shift",np.arange(-10,11)[np.argmin(best)],round(min(best),1),round(best[10],1))
# profile lag, leave one out
lags=np.arange(-20,21); res=[]
Z=np.sqrt(P); Z=(Z-Z.mean(2,keepdims=True))/Z.std(2,keepdims=True)
for j in range(len(lob)):
    T=np.delete(Z,j,0).mean(0); c=[np.corrcoef(Z[j][:,20+l if 0 else 20+l:40+l].ravel(),T[:,20:40].ravel())[0,1] for l in lags]
    res.append((lags[np.argmax(c)]*.5,max(c),c[20]))
res=np.array(res); print("profile best lag (s) counts",dict(zip(*np.unique(res[:,0],return_counts=True)))); print(odd,res[i].round(2)); print([ (lob[j][:14],*res[j].round(2)) for j in range(32,40)])
E
date -u; time timeout 170 $V $TMPDIR/clock.py
```

```
Tue Dec 29 09:56:10 UTC 2026
linear best shift counts {np.int64(-10): np.int64(1), np.int64(-1): np.int64(9), np.int64(0): np.int64(19), np.int64(1): np.int64(8), np.int64(6): np.int64(1), np.int64(7): np.int64(2)}
#20JUN1-200827-171419_PL best -10 0.386 zero 0.337
#21JAN2-210423-194013_IL best 7 0.275 zero 0.175
#21JAN5-210723-180401_IL best 7 0.257 zero -0.002
#21JAN5-210730-181651_IL best 6 -0.079 zero -0.091
#21JAN5-210723-180401_IL [-0.09 -0.06  0.04  0.15  0.2   0.18  0.15  0.12  0.1   0.04 -0.   -0.1
 -0.16  0.04  0.16  0.22  0.26  0.26  0.2   0.06 -0.07]
tracking vs beam #21JAN5-210723-180401_IL closest to the robot at shift 0 15.6 15.6
profile best lag (s) counts {np.float64(-2.5): np.int64(1), np.float64(-1.5): np.int64(2), np.float64(-0.5): np.int64(6), np.float64(0.0): np.int64(18), np.float64(0.5): np.int64(8), np.float64(1.0): np.int64(1), np.float64(6.5): np.int64(1), np.float64(7.0): np.int64(2), np.float64(7.5): np.int64(1)}
#21JAN5-210723-180401_IL [7.   0.41 0.31]
[('#21JAN5-210622', np.float64(0.0), np.float64(0.67), np.float64(0.67)), ('#21JAN5-210629', np.float64(0.0), np.float64(0.73), np.float64(0.73)), ('#21JAN5-210702', np.float64(0.0), np.float64(0.67), np.float64(0.67)), ('#21JAN5-210716', np.float64(0.0), np.float64(0.63), np.float64(0.63)), ('#21JAN5-210723', np.float64(7.0), np.float64(0.41), np.float64(0.31)), ('#21JAN5-210730', np.float64(0.0), np.float64(0.44), np.float64(0.44)), ('#21JAN5-210803', np.float64(0.0), np.float64(0.63), np.float64(0.63)), ('#21JAN5-210813', np.float64(0.0), np.float64(0.54), np.float64(0.54))]

real	0m12.241s
user	0m39.868s
sys	0m1.566s
```

**Agent calls Bash**

```bash
export OPENBLAS_NUM_THREADS=1
V=executed/jeong-2026/.venv/bin/python
cat > $TMPDIR/tsq.py <<'E'
import sys; sys.path.insert(0,'entries/jeong-2026')
import numpy as np, lobster as L
lob,_=L.session_names()
dt=np.dtype([('size','<i4'),('type','<i4'),('code','S4'),('chan','<u2'),('sort','<u2'),('ts','<f8'),('off','<i8'),('fmt','<i4'),('fs','<f4')])
names=["#21JAN5-210723-180401_IL","#21JAN5-210716-170133_PL","#21JAN5-210730-181651_IL"]
with L._zip("raw.zip") as z:
    for n in names:
        fs=[f for f in z.namelist() if f.startswith(n+"/") and '/recording/' not in f]
        for f in fs: print(f.split('/')[-1], z.getinfo(f).file_size)
        q=np.frombuffer(z.read(next(f for f in fs if f.endswith('.tsq'))),dt)
        print(n,len(q),"start",q['ts'][:3], "end",q['ts'][-1]-q['ts'][1])
        t0=q['ts'][1]
        for c in np.unique(q['code'][2:]):
            m=q['code']==c; s=q[m]; print("  ",c,m.sum(),"type",np.unique(s['type'])[:3],"chan",np.unique(s['chan'])[:8],"t",(s['ts'][:3]-t0).round(3),"...",round(s['ts'][-1]-t0,2),"fs",s['fs'][0])
        b=L.load_behavior(n); print("   Trials",b['Trials'][:3].round(3).tolist(),"IRs",b['IRs'][:2].round(3).tolist(),"Licks",b['Licks'][:2].round(3).tolist())
E
timeout 100 $V $TMPDIR/tsq.py
```

```
0
FPS.txt 2
Lobster_Recording-210330-101307_21JAN5-210723-180401.Tbk 294409
Lobster_Recording-210330-101307_21JAN5-210723-180401.Tdx 2219960
Lobster_Recording-210330-101307_21JAN5-210723-180401.tin 796888
Lobster_Recording-210330-101307_21JAN5-210723-180401.tnt 23
Lobster_Recording-210330-101307_21JAN5-210723-180401.tsq 24450280
Lobster_Recording-210330-101307_21JAN5-210723-180401_Vid1_buttered.csv 189301
#21JAN5-210723-180401_IL 611257 start [0.00000000e+00 1.62703104e+09 1.62703104e+09] end 1827.9395503997803
   b'\x02' 1 type [34817] chan [0] t [1827.94] ... 1827.94 fs 0.0
   b'ATOF' 81 type [257] chan [0] t [18.97  50.845 65.446] ... 1671.19 fs 0.0
   b'ATTK' 81 type [257] chan [0] t [18.118 49.994 64.594] ... 1670.34 fs 0.0
   b'BLOF' 1 type [257] chan [0] t [1825.066] ... 1825.07 fs 0.0
   b'BLON' 1 type [257] chan [0] t [7.488] ... 7.49 fs 0.0
   b'IROF' 99 type [257] chan [0] t [15.488 46.884 60.419] ... 1665.52 fs 0.0
   b'IRON' 99 type [257] chan [0] t [11.014 42.666 57.839] ... 1663.69 fs 0.0
   b'LICK' 1977 type [257] chan [0] t [12.128 12.177 12.277] ... 1665.25 fs 0.0
   b'LOFF' 1977 type [257] chan [0] t [12.158 12.182 12.32 ] ... 1665.27 fs 0.0
   b'RVn1' 219552 type [513] chan [1 2 3 4] t [0.068 0.068 0.068] ... 1827.83 fs 0.0
   b'TROF' 82 type [257] chan [0] t [20.04  51.787 66.522] ... 1820.62 fs 0.0
[... 55 more lines not kept]
```

**Agent calls Bash**

```bash
export OPENBLAS_NUM_THREADS=1 OPENBLAS_CORETYPE=Haswell NPY_DISABLE_CPU_FEATURES="X86_V4 AVX512_ICL AVX512_SPR"
V=executed/jeong-2026/.venv/bin/python
cat > $TMPDIR/clock2.py <<'E'
import sys; sys.path.insert(0,'entries/jeong-2026')
import numpy as np, lobster as L
lob,_=L.session_names(); odd="#21JAN5-210723-180401_IL"; names=[odd,"#21JAN5-210716-170133_PL","#21JAN5-210803-182450_IL"]
fine=L.load_fine(names)
def r_at(X,y,k):
    if k>0: X,y=X[k:],y[:-k]
    elif k<0: X,y=X[:k],y[-k:]
    A=np.c_[np.clip(X,-5,5),np.ones(len(X))]; p=np.zeros(len(y))
    for te in np.array_split(np.arange(len(y)),5):
        tr=np.r_[0:te[0],te[-1]+1:len(y)]; p[te]=A[te]@np.linalg.solve(A[tr].T@A[tr]+np.eye(A.shape[1]),A[tr].T@y[tr])
    return np.corrcoef(p,y)[0,1]
for n in names:
    X,y=fine[n]["X"],fine[n]["dist"]
    s=np.arange(-20,21,2.); print(n,"wide -20..20 by 2:",[round(r_at(X,y,int(a*20)),2) for a in s])
    s=np.arange(4,9.1,.5) if n==odd else np.arange(-2.5,2.6,.5); print("   fine",dict(zip(s.tolist(),[round(r_at(X,y,int(a*20)),3) for a in s])))
    for i,q in enumerate(np.array_split(np.arange(len(y)),3)):
        s=np.arange(-10,11); print("   third",i+1,[round(r_at(X[q],y[q],int(a*20)),2) for a in s])
E
timeout 100 $V $TMPDIR/clock2.py; date -u
```

```
#21JAN5-210723-180401_IL wide -20..20 by 2: [np.float64(0.06), np.float64(0.06), np.float64(0.02), np.float64(-0.17), np.float64(-0.13), np.float64(-0.09), np.float64(0.04), np.float64(0.2), np.float64(0.15), np.float64(0.1), np.float64(-0.0), np.float64(-0.16), np.float64(0.16), np.float64(0.26), np.float64(0.2), np.float64(-0.07), np.float64(-0.14), np.float64(-0.12), np.float64(-0.06), np.float64(0.1), np.float64(0.07)]
   fine {4.0: np.float64(0.157), 4.5: np.float64(0.189), 5.0: np.float64(0.218), 5.5: np.float64(0.237), 6.0: np.float64(0.257), 6.5: np.float64(0.266), 7.0: np.float64(0.257), 7.5: np.float64(0.234), 8.0: np.float64(0.198), 8.5: np.float64(0.14), 9.0: np.float64(0.057)}
   third 1 [np.float64(0.03), np.float64(-0.05), np.float64(0.02), np.float64(0.15), np.float64(0.2), np.float64(0.17), np.float64(0.13), np.float64(0.1), np.float64(0.09), np.float64(0.2), np.float64(0.45), np.float64(0.45), np.float64(0.21), np.float64(0.07), np.float64(0.13), np.float64(0.22), np.float64(0.28), np.float64(0.27), np.float64(0.15), np.float64(-0.13), np.float64(-0.11)]
   third 2 [np.float64(-0.15), np.float64(-0.15), np.float64(-0.09), np.float64(-0.06), np.float64(-0.01), np.float64(-0.05), np.float64(-0.05), np.float64(0.03), np.float64(0.1), np.float64(0.17), np.float64(0.21), np.float64(0.09), np.float64(0.02), np.float64(0.03), np.float64(0.11), np.float64(0.11), np.float64(0.1), np.float64(0.08), np.float64(0.02), np.float64(-0.06), np.float64(-0.09)]
   third 3 [np.float64(-0.18), np.float64(-0.18), np.float64(-0.18), np.float64(-0.18), np.float64(-0.22), np.float64(-0.26), np.float64(-0.19), np.float64(-0.11), np.float64(-0.09), np.float64(-0.03), np.float64(0.01), np.float64(-0.07), np.float64(-0.12), np.float64(-0.13), np.float64(-0.14), np.float64(-0.15), np.float64(-0.18), np.float64(-0.22), np.float64(-0.25), np.float64(-0.28), np.float64(-0.26)]
#21JAN5-210716-170133_PL wide -20..20 by 2: [np.float64(-0.36), np.float64(-0.34), np.float64(-0.32), np
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
export OPENBLAS_NUM_THREADS=1
V=executed/jeong-2026/.venv/bin/python
cat > $TMPDIR/hw.py <<'E'
import sys,time; sys.path.insert(0,'entries/jeong-2026')
import numpy as np, pandas as pd, lobster as L
from concurrent.futures import ProcessPoolExecutor
lob,_=L.session_names(); fine=L.load_fine(lob); spikes=L.load_spikes(lob); started=time.time()
src=open(sys.argv[1]).read(); exec(src)
print(time.time()-started)
E
cat > $TMPDIR/hwcell.py <<'E'
# The clock at its source: raw.zip holds each session's TDT index (.tsq), in which the recording system stamped spikes, events and video frames.
TSQ = np.dtype([("size", "<i4"), ("type", "<i4"), ("code", "S4"), ("chan", "<u2"), ("sort", "<u2"), ("time", "<f8"), ("offset", "<i8"), ("format", "<i4"), ("rate", "<f4")])

def hardware(n):
    with L._zip("raw.zip") as z:
        q = np.frombuffer(z.read(next(f for f in z.namelist() if f.startswith(n + "/") and f.endswith(".tsq"))), TSQ)
    t = q["time"] - q["time"][1]                                       # record 1 is the start of the block
    at = {k: np.sort(t[q["code"] == k.encode()]) for k in ("eTe1", "TRON", "LICK", "Vid1")}
    def off(x, ref):                                                   # distance to the nearest stamp, ms
        j = np.clip(np.searchsorted(ref, x), 1, len(ref) - 1)
        return 1000 * np.minimum(abs(x - ref[j - 1]), abs(x - ref[j]))
    b, s = L.load_behavior(n), np.concatenate([u[1] for u in spikes[n]])
    chance = (off(s + 6.0, at["eTe1"]) < 0.1).mean()
    return dict(session=n, spikes=len(s), within_01ms=(off(s, at["eTe1"]) < 0.1).mean(), shifted_6s=chance, gate_ms=off(b["Trials"][:, 0], at["TRON"]).max(),
                lick_ms=off(b["Licks"][:, 0], at["LICK"]).max(), frame_ms=off(fine[n]["ftime"], at["Vid1"]).max())

with ProcessPoolExecutor(2) as ex:
    H = pd.DataFrame(ex.map(hardware, lob)).set_index("session")
print("share of sorted spikes within 0.1 ms of a spike stamped by the recording system, lowest over sessions:", round(H.within_01ms.min(), 4), "; with the spikes shifted by 6 s, highest:", round(H.shifted_6s.max(), 4))
print("largest distance over all sessions from a stamp of the same kind (ms): gate opening", round(H.gate_ms.max(), 3), "; licks", round(H.lick_ms.max(), 3), "; video frames", round(H.frame_ms.max(), 3))
print(H.loc[["#21JAN5-210723-180401_IL"]].round(4).to_string())
E
timeout 170 $V $TMPDIR/hw.py $TMPDIR/hwcell.py; date -u
```

```
share of sorted spikes within 0.1 ms of a spike stamped by the recording system, lowest over sessions: 0.0368 ; with the spikes shifted by 6 s, highest: 0.0616
largest distance over all sessions from a stamp of the same kind (ms): gate opening 0.001 ; licks 0.001 ; video frames 0.001
                          spikes  within_01ms  shifted_6s  gate_ms  lick_ms  frame_ms
session                                                                              
#21JAN5-210723-180401_IL   99675       0.1014      0.0256   0.0011   0.0011    0.0011
1.7757391929626465
Tue Dec 29 09:57:15 UTC 2026
```

**Agent calls Bash**

```bash
export OPENBLAS_NUM_THREADS=1
V=executed/jeong-2026/.venv/bin/python
python - <<'E'
import os
p=os.environ['TMPDIR']+'/hwcell.py'; s=open(p).read()
a=s.index("    b, s = L.load_behavior(n)"); b=s.index("with ProcessPoolExecutor(2)")
s=s[:a]+'''    b, s = L.load_behavior(n), np.concatenate([u[1] for u in spikes[n]])
    # sorted spikes against the spikes the system stamped: coincidences in 1 ms bins at every lag up to 10 s
    size = 2 ** 22
    c = [np.bincount(np.round(1000 * x[(x > 0) & (x < 2300)]).astype(int), minlength=size).astype(float) for x in (s, at["eTe1"])]
    cc = np.fft.irfft(np.fft.rfft(c[0]) * np.conj(np.fft.rfft(c[1])), size)
    lag = np.r_[-10000:10001]
    cc = cc[lag]
    far = cc[abs(lag) > 100]
    return dict(session=n, spikes=len(s), lag_ms=lag[cc.argmax()], peak=cc.max(), far_mean=far.mean(), z=(cc.max() - far.mean()) / far.std(),
                gate_ms=off(b["Trials"][:, 0], at["TRON"]).max(), lick_ms=off(b["Licks"][:, 0], at["LICK"]).max(), frame_ms=off(fine[n]["ftime"], at["Vid1"]).max())

'''+s[b:]
a=s.index('print("share of sorted')
s=s[:a]+'''print("lag of the sorted spikes behind the spikes stamped by the recording system (ms), sessions:", H.lag_ms.value_counts().to_dict(), f"; the peak is at least {H.z.min():.0f} SD above the coincidences at lags of 0.1 to 10 s")
print("largest distance over all sessions from a stamp of the same kind (ms): gate opening", round(H.gate_ms.max(), 3), "; licks", round(H.lick_ms.max(), 3), "; video frames", round(H.frame_ms.max(), 3))
print(H.loc[["#21JAN5-210723-180401_IL"]].round(3).to_string())
'''
open(p,'w').write(s)
E
timeout 170 $V $TMPDIR/hw.py $TMPDIR/hwcell.py; date -u
```

```
lag of the sorted spikes behind the spikes stamped by the recording system (ms), sessions: {1: 24, 2: 11, 3: 5} ; the peak is at least 19 SD above the coincidences at lags of 0.1 to 10 s
largest distance over all sessions from a stamp of the same kind (ms): gate opening 0.001 ; licks 0.001 ; video frames 0.001
                          spikes  lag_ms     peak   far_mean       z  gate_ms  lick_ms  frame_ms
session                                                                                         
#21JAN5-210723-180401_IL   99675       1  80298.0  17660.379  28.166    0.001    0.001     0.001
7.171864986419678
Tue Dec 29 09:57:40 UTC 2026
```

**Agent calls Bash**

```bash
export OPENBLAS_NUM_THREADS=1 OPENBLAS_CORETYPE=Haswell NPY_DISABLE_CPU_FEATURES="X86_V4 AVX512_ICL AVX512_SPR"
V=executed/jeong-2026/.venv/bin/python
python - <<'E'
import os
T=os.environ['TMPDIR']; p=T+'/mknew.py'; s=open(p).read()
def r(a,b):
    global s; assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r("Both are run here on the first fold of two sessions, a third and two thirds down the list, with all units and without the top 20%. The top units","Both are run here on the first fold: without the top 20% of units in every fourth session (ten), where the tolerance of fig7c-distance-without-top-units is close, and\nwith all units in two of them. The entry's schedule is also run on that fold of all 40 sessions, so that the difference between the schedules can be carried to the mean over sessions. The top units")
r("# Two sessions, first fold.some = [lob[len(lob) // 3], lob[2 * len(lob) // 3]]" if "# Two sessions, first fold.some" in s else "# Two sessions, first fold.\nsome = [lob[len(lob) // 3], lob[2 * len(lob) // 3]]","some = lob[::4]")
a=s.index("t0 = time.time()\nwith ProcessPoolExecutor(4) as ex:\n    fits"); b=s.index('cells.append(M("SCHED"))')
s=s[:a]+'''t0 = time.time()
todo = [(n, "without top 20%") for n in some] + [(n, "all") for n in (some[3], some[6])]
with ProcessPoolExecutor(4) as ex:
    code = pd.DataFrame(ex.map(one_fold, [(*x, "code") for x in todo]))
    mine = pd.DataFrame(ex.map(one_fold, [(n, w, "batches") for w in ("without top 20%", "all") for n in lob]))
print(f"{time.time() - t0:.0f} s")
fits = code.drop(columns="schedule").merge(mine[["session", "units", "error"]], on=["session", "units"], suffixes=(" code", " batches"))
fits["batches minus code"] = fits["error batches"] - fits["error code"]
print("error (cm) on one fold; step of the best weights and steps taken by the code's schedule:")
print(fits.round(2).to_string(index=False))\'\'\'))
cells.append(C(\'\'\'top = fits[fits.units == "without top 20%"]
d = top["batches minus code"]
half = stats.t.ppf(0.975, len(d) - 1) * d.std(ddof=1) / np.sqrt(len(d))
print(f"without the top 20%, {len(d)} sessions: code {top['error code'].mean():.2f}, batches {top['error batches'].mean():.2f}; batches minus code {d.mean():.2f} cm (95% interval {d.mean() - half:.2f} to {d.mean() + half:.2f}), t-test p {stats.ttest_1samp(d, 0).pvalue:.2g}")
m = mine[mine.units == "without top 20%"].error.mean()
print(f"batches over all 40 sessions, this fold: {m:.2f} cm without the top 20%, {mine[mine.units == 'all'].error.mean():.2f} with all units")
print(f"so the code's schedule would give about {m - d.mean():.2f} cm without the top 20% ({m - d.mean() - half:.2f} to {m - d.mean() + half:.2f}); the claim allows 15.615 to 19.085")\'\'\'))
'''+s[b:]
# clock cells
a=s.index("cells.append(C('''# The trials' clock"); b=s.index('cells.append(M("CLOCK"))')
s=s[:a]+'''cells.append(C(\'\'\'# The session in three parts, linear decoder with contiguous folds inside each part.
def linear_r(X, y, s):
    k = s * L.RATE
    X, y = (X[k:], y[:len(y) - k]) if k >= 0 else (X[:k], y[-k:])
    A, p = np.c_[np.clip(X, -5, 5), np.ones(len(X))], np.zeros(len(y))
    for test in np.array_split(np.arange(len(y)), 5):
        train = np.setdiff1d(np.arange(len(y)), test)
        p[test] = A[test] @ np.linalg.lstsq(A[train], y[train], rcond=None)[0]
    return np.corrcoef(p, y)[0, 1]
parts = np.array_split(np.arange(len(dist[odd])), 3)
print("correlation of decoded with true distance, by shift (s):")
print(pd.DataFrame([[linear_r(fine[odd]["X"][q], dist[odd][q], s) for s in shifts] for q in parts] + [[linear_r(fine[odd]["X"], dist[odd], s) for s in shifts]],
                   index=["first third", "second third", "last third", "whole session"], columns=shifts).round(2).to_string())\'\'\'))
cells.append(C(open(__import__("os").environ["TMPDIR"] + "/hwcell.py").read().rstrip()))
'''+s[b:]
r("shift from slow changes in the activity.","shift from slow changes in the activity. The session is then decoded in three parts, and the deposited spike times, events and video frames of every session are compared with the\nstamps of the recording system.")
open(p,'w').write(s)
E
python $TMPDIR/mknew.py; python $TMPDIR/dump.py entries/jeong-2026/training_schedule_and_unit_checks.ipynb | grep "^=== "
cat > $TMPDIR/smoke.py <<'E'
import sys; sys.path.insert(0,'entries/jeong-2026')
import nbformat
nb=nbformat.read('entries/jeong-2026/training_schedule_and_unit_checks.ipynb',4)
exec(nb.cells[1].source); import ann
real=ann.train_code; ann.train_code=lambda X,y,w,r: real(X,y,w,r,epochs=20)
rt=ann.train; ann.train=lambda X,y,r,steps=30,watch=None: rt(X,y,r,220,watch)
exec(nb.cells[5].source); exec(nb.cells[6].source)
E
timeout 100 $V $TMPDIR/smoke.py; date -u
```

```
=== [0] markdown 
=== [1] code 
=== [2] markdown 
=== [3] code ['sanity']
=== [4] markdown 
=== [5] code 
=== [6] code 
=== [7] markdown 
=== [8] markdown 
=== [9] code 
=== [10] code 
=== [11] code 
=== [12] markdown 
=== [13] markdown 
=== [14] code 
=== [15] code 
=== [16] markdown 
=== [17] markdown 
9 s
error (cm) on one fold; step of the best weights and steps taken by the code's schedule:
[... 17 more lines not kept]
```

**Agent**

Smoke test passes. This is the real run of the two schedule cells and the three-part clock cell, about 30 minutes. It can't be shortened without giving up the code's own stopping point.

**Agent calls Bash**

```bash
export OPENBLAS_NUM_THREADS=1 OPENBLAS_CORETYPE=Haswell NPY_DISABLE_CPU_FEATURES="X86_V4 AVX512_ICL AVX512_SPR"
V=executed/jeong-2026/.venv/bin/python
sed -i "s/^go(s\[s.index.*$//" $TMPDIR/run2.py
timeout 2700 $V $TMPDIR/run2.py 10 11 5 6 2>&1 | tee $TMPDIR/new3.txt; date -u
```

```
--- [1]
   (6 s)
--- [10]
Traceback (most recent call last):
  File "/tmp/claude-1001/run2.py", line 6, in go
    try: exec(src,globals())
         ~~~~^^^^^^^^^^^^^^^
  File "<string>", line 10, in <module>
NameError: name 'odd' is not defined. Did you mean: 'ord'?
   (0 s)
--- [11]
lag of the sorted spikes behind the spikes stamped by the recording system (ms), sessions: {1: 24, 2: 11, 3: 5} ; the peak is at least 19 SD above the coincidences at lags of 0.1 to 10 s
largest distance over all sessions from a stamp of the same kind (ms): gate opening 0.001 ; licks 0.001 ; video frames 0.001
                          spikes  lag_ms     peak   far_mean       z  gate_ms  lick_ms  frame_ms
session                                                                                         
#21JAN5-210723-180401_IL   99675       1  80298.0  17660.379  28.166    0.001    0.001     0.001
   (7 s)
--- [5]
1721 s
error (cm) on one fold; step of the best weights and steps taken by the code's schedule:
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 89,97p paper/10.7554-elife.93994.txt | cut -c1-200
cat > $TMPDIR/text.py <<'E'
import nbformat,re,os
R='entries/jeong-2026/'
def load(f): return nbformat.read(R+f,4)
def setc(nb,start,new,after=None):
    r=[i for i,c in enumerate(nb.cells) if c.cell_type=='markdown' and start in c.source]; assert len(r)==1,(start,r); nb.cells[r[0]].source=new
def rep(nb,a,b):
    r=[c for c in nb.cells if a in c.source]; assert len(r)==1 and r[0].source.count(a)==1,(a,len(r)); r[0].source=r[0].source.replace(a,b)
def res(nb,anchor,new):
    """the Result cell that follows the code cell tagged claim:anchor (or heading)"""
    k=next(i for i,c in enumerate(nb.cells) if c.cell_type=='markdown' and re.match(r'#+ '+anchor,c.source))
    j=next(i for i in range(k,len(nb.cells)) if nb.cells[i].source.startswith('**Result')); nb.cells[j].source=new
# ------------ DR
f='distance_regressor.ipynb'; nb=load(f)
a=nb.cells[0].source; i=a.index("That takes about 13 minutes per fit"); j=a.index("Seeds. The main")
nb.cells[0].source=a[:i]+'''Such a fit takes several minutes on this runner and there are 200
fits per pass, so each fit here takes 4500 steps on random batches of 512 bins with a falling learning rate. `training_schedule_and_unit_checks.ipynb` runs the
code's schedule to its own stopping point on ten sessions and compares the two. There the code's schedule has the lower error by 0.23 cm on average.

'''+a[j:]
rep(nb,"this linear decoder finds nothing; `behaviour_and_events.ipynb` shows its\nspikes locked to the trials.","this linear decoder finds nothing over the whole session.\n`training_schedule_and_unit_checks.ipynb` shows that its spikes, events and video frames carry the stamps of one clock, and that distance is decoded best at zero shift within the first and the second third of it.")
res(nb,'fig2d-distance-decoded-above-shuffle','''**Result: reproduced.** The error is 16.85 cm against 22.60 for the shuffled regressor and 21.93 for guessing the median, and lower than shuffled in all 40 sessions. Test bins have neighbours in training; with
contiguous blocks the error is 19.62 cm and still below shuffled.''')
res(nb,'fig2d-no-pl-il','''**Result: reproduced.** PL 16.76 and IL 17.00 cm; region p = 0.94 and interaction p = 0.75.''')
res(nb,'fig2e-','''**Result: reproduced.** Outbound 13.74 and inbound 14.75 cm, p = 0.118. If the outbound path ends at the first beam break the difference is 1.52 cm with p = 0.026, so the absence depends on that choice.''')
res(nb,'door-closed','''**Result: reproduced.** 11.93 cm with door-closed data, below shuffled (17.81) and below the full data (16.85). Part of the gain comes from the narrower range of distances, but the subset's regressor also beats the full-data
regressor on the same bins (15.41).''')
res(nb,'fig3b-error','''**Result: reproduced.** N 22.90, F 14.07 and E 20.41 cm, with F below both others. The shuffled regressor also errs least in the F-zone (17.02 against 31.93 and 32.05), as it holds the middle distances.''')
res(nb,'fig3b-n-and-e','''**Result: reproduced.** N and E differ by 2.50 cm, corrected p = 0.138. Without the correction p is 0.048.''')
res(nb,'fig7b-','''**Result: partially reproduced.** The 95th percentile (1.887 cm) matches and the median (0.626 cm) is below the 0.657 the claim allows, under every seed. Leaving out units that share spikes or fire below 0.5 Hz does not bring the median into
range (`training_schedule_and_unit_checks.ipynb`).''')
res(nb,'fig7c-','''**Result: partially reproduced, at the edge.** Without the top units the error is 19.20 cm, below shuffled and above both comparisons in every test, but 0.12 cm outside the tolerance around 17.35. The miss is not settled. In
`training_schedule_and_unit_checks.ipynb` the code's own training schedule gives errors lower by 0.23 cm on average, and the mean it would give (about 18.95 cm, 95% interval 18.72 to 19.18) spans the limit of 19.085.

The printed 17.35 cm may belong to the control. LocationRegressor_FI.py writes the network with random units removed to column 5 of `WholeTestResult` and the network without the top units to column 6, while
review_program.m reads column 5 as `err_noace` and column 6 as `err_control`. Here the removal of random units gives about 17.5 cm, close to the printed value. This is consistent with an exchange and does not prove it.''')
res(nb,'fig7f-','''**Result: not reproduced, on an assumption about the outliers.** With ROUT the correlation is weak but significant (r = 0.130, p = 0.0016), under all five seeds. With the most extreme 1% left out it is not (r = 0.070,
p = 0.079) under the claim's seed. The correlation is positive, so it does not speak for two separate dedicated groups, the point the paper draws from its absence.''')
res(nb,'type-no-difference','''**Result: reproduced by the Methods' clustering, and not by the code's.** With the Methods' clusters no test finds a difference between the types (ANOVA p = 0.87; Type 1 p = 0.70, Type 2 p = 0.64). With the clusters of the code, which match the paper's
unit counts exactly and so are very likely the authors' own, the result reverses: Type 1 units have lower importance than the others (ANOVA p = 0.022, Type 1 against the rest p = 0.014).''')
res(nb,'distance-units','''**Result: not reproduced.** 69.1% of units respond to head entry or withdrawal, 71.5% with the beam break, under every reading of a distance unit. The paper says over 80%. The rule passes many units by chance: 41.3% pass around at least one of two sets of random
times, so 69% is not the share of units that are truly modulated.''')
rep(nb,"One session cannot carry" if any("One session cannot carry" in c.source for c in nb.cells) else "That session is shown, and one session cannot carry the paper's paired test.",'''That session is shown, and one session cannot carry the paper's paired test.

Whether this file is one of the paper's 21 is open. The code for these claims reads files named `_nnb.csv` from another folder (LocationRegressionHelper.py, DistractedDataScript.m), and a comment in DistractedDataScript.m says the labels only hold values inside
the nest zone. The deposited file is named `bool_distracted.csv`, the name BehaviorLabeler.py writes, and it marks many bins outside the N-zone too.''')
c=[c for c in nb.cells if c.source.startswith('## Summary')][0]
c.source=c.source.replace("The regressor is trained on batches with a shorter schedule than the code's, and","The regressor is trained on batches with a shorter schedule than the code's, which costs about 0.2 cm, and").replace("| fig7c-distance-without-top-units | Partially reproduced |","| fig7c-distance-without-top-units | Partially reproduced (at the edge of the tolerance) |")
nbformat.write(nb,R+f)
# ------------ EQ
f='equalised_data_and_other_decoders.ipynb'; nb=load(f)
res(nb,'zone-error','''**Result: reproduced.** N 19.74, F 14.89 and E 27.02 cm, with F lowest and both comparisons significant, with or without replacement and under every seed. With equal counts per zone the E-zone's
error falls to 15.74 cm and no longer differs from the F-zone's.''')
res(nb,'fig2s1','''**Result: reproduced.** On one fold of five, the forest (13.62 cm) and the network (16.86) are below every other algorithm (18.32 to 19.86) in paired tests. The forest is better than the network.''')
nbformat.write(nb,R+f)
# ------------ BE
f='behaviour_and_events.ipynb'; nb=load(f)
rep(nb,"hold the claims on decoded distance.","hold the claims on decoded distance, and\n`training_schedule_and_unit_checks.ipynb` holds checks that decide no claim.")
r=[c for c in nb.cells if c.source.startswith("The deposited 50 ms vectors follow")][0]
i=r.source.index("In every session either")
r.source=r.source[:i]+'''In 39 of 40 sessions the ensemble's activity around withdrawal is stronger within 10 s of the true time than at any shift of 30 s or more. The shifts of a few seconds that score best here are other moments of the same
trial, so this check alone does not rule out an offset of seconds. `training_schedule_and_unit_checks.ipynb` settles it: in every session the spikes, gate openings, licks and video frames agree with the recording system's own stamps, to within 3 ms.'''
rep(nb,"Each cell above shows one problem.","The first cell lists every file of the deposit and its README. Each later cell shows one problem.")
CODE="The code's average linkage"
res(nb,'fig1s1','''**Result: reproduced.** In 6 s trials none of the four bins between 2.6 and 3.4 s passes the limit, from the first lick (at most 57 against 71.8) or from the first
beam break (36 against 68.9). One bin of one rat passes its own limit. The rule is weak: from the first lick all four bins are above the mean of the others (35.5), and the limit is twice that mean, so only a large rise would be found.''')
res(nb,'fig5b','''**Result: partially reproduced, for a mismatch between the Methods and the code.** By the Methods' text the HE1 shape is found in 397 units and the HE2 shape in 100, with a third cluster of 94. The code's average linkage
gives the printed 366 and 189 exactly, with the claimed shapes, so it is almost certainly what the authors ran. The data agree with the figure; the Methods describe another algorithm.''')
res(nb,'fig5d','''**Result: partially reproduced, for the same mismatch.** By the Methods' text the HW1 shape is found in 414 units and the HW2 shape in 120; the third cluster has 49, one below the cutoff. The code's average
linkage gives the printed 380, 147 and 62 exactly.''')
res(nb,'fig5s1','''**Result: reproduced, on an assumption about the gap between run and stop.** With 1 s speed windows and a gap of up to 0.5 s the means of HE1 and HE2 stay within 0.63 and 0.88 sigma over 833 events. The
code's rule and a gap of 1 s agree. The Methods give no gap. With none, the closest to their words, there are 2 or 11 events, HE2 passes 3 sigma, and the claim would not be reproduced. So few events make a unit's mean too noisy to count as evidence of
modulation, but the outcome depends on allowing a gap, and its length is this attempt's choice.''')
res(nb,'fig5s2-type1-type2-overlap','''**Result: not reproduced, on an assumption about the clustering.** By the Methods' text with the first lick, Type 1 has 330 units but Type 2 only 39, and HW2 overlaps more with the third head-entry cluster (45). The outcome is fragile. The
unweighted average, or the beam break as head entry, gives a partial match, and so does leaving out the units below 0.5 Hz (`training_schedule_and_unit_checks.ipynb`). The code's linkage gives the printed 299 and 94 exactly, so the shortfall is a mismatch between the Methods'
text and the code, not a failure of the data.''')
res(nb,'type-proportions','''**Result: partially reproduced, for a mismatch between the Methods and the code.** By the Methods' text both differences between PL and IL are significant in the claimed direction, with other percentages. The code's clusters give the printed percentages
exactly, with chi2 34.85 for Type 1 and 18.07 for Type 2, which the paper prints the other way round. Type 2 units come mostly from some rats.''')
res(nb,'fig5s4','''**Result: not reproduced by the Methods' clustering.** By the Methods' text the second head-entry group changes shape with 10 or 12 clusters, under either average. Head-withdrawal groups are stable. With the code's
linkage, very likely the one behind the figure, every setting passes, so this too is a mismatch between the Methods and the code.''')
res(nb,'fig6d','''**Result: reproduced, on an assumption about the clustering.** Type 2 units have an index above zero (6.23, p = 0.0029) and the others do not. The Methods allow two averages, and they give different outcomes: with the unweighted one
Type 2 is not above zero (p = 0.44). The weighted one is followed by this attempt's own rule (section Clustering). The code's clusters, which match the paper's unit counts, agree with it (5.06, p = 5.7e-06).''')
res(nb,'fig7d','''**Result: reproduced, but only under the claim's own seed.** Median 0.0053 and 95th percentile 0.0643 are at the edge of what the claim allows. Under the four further seeds the median passes twice (0.0057 and 0.0050) and the 95th percentile never does (0.0693 to 0.0717), so each of them would give a
partial match or none. The importance is small in every case.''')
c=[c for c in nb.cells if c.source.startswith('## Summary')][0]
c.source=c.source.replace("| fig7d-event-importance-small | Reproduced |","| fig7d-event-importance-small | Reproduced (under the claim's seed only) |").replace("| fig7c-distance-without-top-units | Partially reproduced |","| fig7c-distance-without-top-units | Partially reproduced (at the edge of the tolerance) |")
i=c.source.index("How the analysis differs"); j=c.source.index("About the dataset.")
c.source=c.source[:i]+'''How the analysis differs from the paper's. The regressor is trained on batches with a shorter schedule. Clustering follows the Methods' text, while the paper's numbers come from its code, which
clusters differently; the code's result is shown beside every clustering claim. The shortfalls in fig5b, fig5d, fig5s2-type1-type2-overlap, type-proportions-pl-il and fig5s4 are that mismatch, not a failure of the data. With the code's clusters
type-no-difference-distance-importance would not be reproduced. Run-and-stop events need choices the paper does not state.

'''+c.source[j:]
nbformat.write(nb,R+f)
# ------------ new
p=os.environ['TMPDIR']+'/mknew.py'; s=open(p).read()
s=s.replace('M("SCHED")',"""M('''The code's schedule stops after 6046 to 12712 steps here. Without the top 20% it gives an error lower than the entry's by 0.23 cm on average over ten sessions (95% interval 0.00 to 0.46, p = 0.054), and in the two sessions with all units by 0.42 and
0.35 cm. The entry's errors are therefore slightly too high. Against differences of several centimetres between conditions this changes nothing, but fig7c-distance-without-top-units misses its tolerance by less: with the code's schedule the mean over
sessions would be about 18.95 cm (18.72 to 19.18), on either side of the limit of 19.085. That claim's miss is not settled by this data.''')""")
s=s.replace('M("CLOCK")',"""M('''The spikes, the trials and the tracking of #21JAN5-210723-180401_IL share a clock. The sorted spikes follow the spikes stamped by the recording system by 1 to 3 ms in every session (1 ms in this one), with no second peak as high at any lag up to 10 s, and gate openings, licks
and video frames carry the system's stamps to 0.001 ms. Over the whole session the network decodes best with a shift of 6 s (19.76 against 21.90 cm at zero), but within the first and the second third the linear decoder is best at zero or within 1 s of it (r = 0.45 and 0.21 at zero),
and within the last third it finds nothing. The optimum at 6 s comes from pooling a session in which the relation between activity and distance changes, not from an offset. With contiguous blocks the network does not beat guessing the median (21.00 cm) in this session at
zero shift; its error of 17.35 cm in the main analysis rests on test bins with neighbours in training.''')""")
s=s.replace('M("UNITS")',"""M('''No outcome of the importance claims changes. The median importance for distance stays below the 0.657 cm of fig7b-distance-importance-small (0.602 and 0.638 cm), so shared spikes do not explain the low median. The correlation of fig7f-importance-scores-uncorrelated stays
significant and is stronger without the units that share spikes (r = 0.229 against 0.100). With the Methods' clustering the group sizes move by up to about 100 units, and without the low-rate units HE2 becomes the largest overlap of HW2 (43 units), which would make fig5s2-type1-type2-overlap
a partial match. With the code's linkage the two or three groups and both overlaps remain in every set.''')""")
s=s.replace('M("SUMMARY")',"""M('''## Summary

| Check | Result |
|---|---|
| Training schedule | The entry's errors are about 0.2 cm above the code's; only the tolerance of fig7c-distance-without-top-units is that close |
| Clock of #21JAN5-210723-180401_IL | Shared by spikes, events and tracking, as in every session |
| Units that share spikes, or below 0.5 Hz | No outcome changes but fig5s2-type1-type2-overlap, which would be a partial match without the low-rate units |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method. The table of all claims is in `behaviour_and_events.ipynb`.''')""")
open(p,'w').write(s)
E
python $TMPDIR/text.py && python $TMPDIR/mknew.py && grep -c "rather\|—" entries/jeong-2026/*.ipynb; date -u
sed -i 's/^for i in map.*$/go(nb.cells[9].source.split("def shifted")[0],"odd")\nfor i in map(int,sys.argv[1:]): go(nb.cells[i].source,i)/' $TMPDIR/run2.py
export OPENBLAS_NUM_THREADS=1 OPENBLAS_CORETYPE=Haswell NPY_DISABLE_CPU_FEATURES="X86_V4 AVX512_ICL AVX512_SPR"
timeout 60 executed/jeong-2026/.venv/bin/python $TMPDIR/run2.py 10 | cut -c1-260
```

Result: not kept, because it reads the paper's text.

**Agent**

The numbers match the text. I'll tighten one sentence on `fig7d`, update `README.md` and `entry.yaml`, run the checks, then start the final run.

**Agent calls Bash**

```bash
python - <<'E'
import nbformat
p='entries/jeong-2026/behaviour_and_events.ipynb'; nb=nbformat.read(p,4)
c=next(c for c in nb.cells if "only under the claim's own seed" in c.source)
i=c.source.index("Under the four further"); j=c.source.index("The importance is small")
c.source=c.source[:i]+"Under the four further seeds the median is 0.0046 to 0.0057 and the 95th percentile 0.0693 to 0.0717, always\nabove the 0.065 allowed, so none of them matches both values. "+c.source[j:]
nbformat.write(nb,p)
p='entries/jeong-2026/entry.yaml'; s=open(p).read()
s=s.replace("runtime_minutes: 36","runtime_minutes: 45").replace("  runtime_minutes: 28\n","  runtime_minutes: 36\n- path: training_schedule_and_unit_checks.ipynb\n  title: Checks of the training schedule, the clock and doubtful units\n  runtime_minutes: 38\n")
open(p,'w').write(s)
p='entries/jeong-2026/README.md'; s=open(p).read()
def r(a,b):
    global s; assert s.count(a)==1,a; s=s.replace(a,b)
r("""The clustering claims need care. The Methods describe one way of merging units and the paper's code uses another. The entry follows the
Methods, as the claims file asks, and shows the code's result beside it. The code gives every printed cluster count exactly.
""","""The clustering claims need care. The Methods describe one way of merging units and the paper's code uses another. The entry follows the
Methods, as the claims file asks, and shows the code's result beside it. The code gives every printed cluster count exactly, so the
shortfalls in the cluster sizes, the overlap, the PL and IL percentages and the robustness to hyperparameters are a mismatch between the
Methods and the code, not a failure of the data. With the code's clusters the claim that the types do not differ in importance for
distance would not be reproduced.

Two more outcomes are close calls. The importance for the event classifier matches under the claim's seed and under none of four others.
The error without the top 20% of units misses its tolerance by 0.12 cm, and the entry's shorter training schedule could account for that.
""")
r("| Unit importance for the event classifier is small | Reproduced |","| Unit importance for the event classifier is small | Reproduced (under the claim's seed only) |")
r("the deposited activity vectors against the spikes, and the clock of the spikes against the trials and the tracking.","the deposited activity vectors against the spikes, and the clock of the spikes, the trials and the tracking against the recording system's\nown stamps.")
r("About 36 minutes.","About 45 minutes."); r("About 28 minutes.","About 36 minutes.\n- `training_schedule_and_unit_checks.ipynb`: the code's own training schedule against the one used, the clock of one session, and the\n  results without doubtful units. Decides no claim. About 38 minutes.")
open(p,'w').write(s)
E
awk 'length>140' entries/jeong-2026/README.md | head -3
timeout 100 python tools/entry.py check entries/jeong-2026; date -u
```

```
A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.
attacks and gates, the deposited activity vectors against the spikes, and the clock of the spikes, the trials and the tracking against the recording system's
0 error(s)
Tue Dec 29 10:28:52 UTC 2026
```

**Agent**

Checks pass. Starting the full run from a clean environment, which I estimate at about 95 minutes. The notebooks run one after another in the entry tool, and each already uses all four CPUs.

**Agent calls Bash**

```bash
grep -n '"--timeout"' -A3 tools/entry.py; unset OPENBLAS_NUM_THREADS OPENBLAS_CORETYPE NPY_DISABLE_CPU_FEATURES; cp -r executed/jeong-2026 $TMPDIR/old_exec 2>/dev/null; python tools/entry.py all entries/jeong-2026 2>&1 | tail -20; date -u
```

```
739:    parser.add_argument("--timeout", type=int, default=3600, help="seconds allowed per cell")
740-    parser.add_argument("--max-minutes", type=float, default=60,
741-                        help="a notebook that takes longer than this fails")
742-    parser.add_argument("--fresh", action="store_true",
Installed kernelspec registry-jeong-2026 in executed/jeong-2026/.venv/share/jupyter/kernels/registry-jeong-2026
0 error(s)
pass  behaviour_and_events.ipynb  (130 s)
pass  distance_regressor.ipynb  (2505 s)
pass  equalised_data_and_other_decoders.ipynb  (1715 s)
pass  training_schedule_and_unit_checks.ipynb  (2105 s)
Tue Dec 29 12:16:46 UTC 2026
```

**Agent**

All four notebooks passed. Now I'll compare the outputs with the previous copy and read the new cells.

**Agent calls Bash**

```bash
cd executed/jeong-2026; for n in behaviour_and_events distance_regressor equalised_data_and_other_decoders; do python $TMPDIR/dump.py $n.ipynb out > $TMPDIR/n_$n.txt; python $TMPDIR/dump.py $TMPDIR/old_exec/$n.ipynb out > $TMPDIR/o_$n.txt; echo "##### $n"; diff <(grep -v "^=== \|^$" $TMPDIR/o_$n.txt | sed 's/^>>> //') <(grep -v "^=== \|^$" $TMPDIR/n_$n.txt| sed 's/^>>> //') | grep "^[<>]" | grep -v "Result\|^> \*\*" | grep "[0-9]" | cut -c1-330 | grep -v "x [0-9]*$" | tail -45; done; python $TMPDIR/dump.py training_schedule_and_unit_checks.ipynb out > $TMPDIR/n_new.txt; grep -A75 "^=== \[5\]" $TMPDIR/n_new.txt | grep -A60 ">>>"; grep -A200 "^=== \[9\]" $TMPDIR/n_new.txt | grep "lowest\|main analysis\|largest dis\|lag of\|third\|units: \|shared: \|low-rate: \| | \|notebook"
```

```
##### behaviour_and_events
> In 39 of 40 sessions the ensemble's activity around withdrawal is stronger within 10 s of the true time than at any shift of 30 s or more. The shifts of a few seconds that score best here are other moments of the same
> trial, so this check alone does not rule out an offset of seconds. `training_schedule_and_unit_checks.ipynb` settles it: in every session the spikes, gate openings, licks and video frames agree with the recording system's own stamps, to within 3 ms.
> for name in ("BehaviorData.zip", "raw.zip", "FineDistanceDataset.zip", "EventClassificationData_4C.zip"):
>     folder = {f.split("/")[0] for f in files if "/" in f}
>     kind = pd.Series([re.sub(r"[^/]*/recording/.*\.", "SESSION/recording/*.", f) if "/recording/" in f else re.sub(r"[^/]*\d{6}-\d{6}(_[PI]L)?(_Vid1)?", "SESSION", f) for f in files])
> BehaviorData.zip: 49 files, 0 session folders
> raw.zip: 912 files, 40 session folders
> FineDistanceDataset.zip: 201 files, 40 session folders
> EventClassificationData_4C.zip: 40 files, 0 session folders
> [https://doi.org/10.5061/dryad.v9s4mw78c](https://doi.org/10.5061/dryad.v9s4mw78c)
> 1. **raw.zip**: Raw session data
> 2. **FineDistanceDataset.zip**: Data for training and evaluating the ANN regressor for distance decoding and PCA analysis
> 3. **EventClassificationData_4C.zip**: Data for training and evaluating the Naive Bayesian classifier
> 4. **BehaviorData.zip**: Raw behavior data
>     * Col1: Fired time\
>       Col2: Tetrode ID\
>       Col3: Cell ID\
>       Col4–Col120: waveform
> ## EventClassificationData_4C
[... 167 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u
python - <<'E'
import nbformat
p='entries/jeong-2026/training_schedule_and_unit_checks.ipynb'; nb=nbformat.read(p,4)
c=next(c for c in nb.cells if c.source.startswith("No outcome of the importance"))
i=c.source.index("With the Methods' clustering the group")
c.source='''The outcomes of the claims on importance for distance do not change. The median stays below the 0.657 cm of fig7b-distance-importance-small (0.602 and 0.638 cm), so shared spikes do not explain the low median. The correlation of fig7f-importance-scores-uncorrelated stays
significant and is stronger without the units that share spikes (r = 0.229 against 0.100). Importance for the event classifier does depend on them: against the 0.005 to 0.015 and 0.055 to 0.065 of fig7d-event-importance-small, only the median matches without the
shared units (0.0062 and 0.0751) and neither value without the low-rate units (0.0009 and 0.0677). '''+c.source[i:]
c=next(c for c in nb.cells if c.source.startswith("## Summary"))
a="No outcome changes but fig5s2-type1-type2-overlap, which would be a partial match without the low-rate units |"
assert a in c.source
c.source=c.source.replace(a,"fig7b-distance-importance-small and fig7f-importance-scores-uncorrelated keep their outcomes. fig5s2-type1-type2-overlap would be a partial match without the low-rate units, and fig7d-event-importance-small would not match both values without either set |")
c=nb.cells[0]; c.source=c.source.replace("| fig5b-head-entry-clusters, fig5d","| fig7d-event-importance-small, fig5b-head-entry-clusters, fig5d")
nbformat.write(nb,p)
E
grep -n "Count\|counts" /dev/null; sed -n '/^| Claim/,/^\*\*Archive/p' transcripts/jeong-2026/verifier-1-report.md | grep -c "^| [a-z]"; grep -c "—" transcripts/jeong-2026/verifier-1-report.md; grep -n "verifications\|agrees" tools/entry.py | head -20
```

```
Tue Dec 29 12:17:40 UTC 2026
43
0
417:        for r, rnd in enumerate(attempt.get("verifications") or [], 1):
425:        for rnd in (attempt.get("verifications") or [])[1:]:
427:                agreed[r["claim"]] = r.get("outcome") if r.get("agrees") else None
```

**Agent calls Bash**

```bash
cat > $TMPDIR/rec.py <<'E'
import yaml,re
p='attempts/jeong-2026-01.yaml'; import subprocess
d=yaml.safe_load(subprocess.run(['git','show','HEAD:'+p],capture_output=True,text=True).stdout)
O={o['claim']:o for o in d['outcomes']}
NET="The network is trained for 4500 steps on random batches of 512 bins with a falling learning rate, where the code trains on the whole training set for up to 20000 steps and stops on the test loss (LocationRegressor.py). Run to its own stopping point on one fold of ten sessions without the top 20% of units, the code's schedule gives an error lower by 0.23 cm (95% interval 0.00 to 0.46; training_schedule_and_unit_checks.ipynb)."
for o in d['outcomes']:
    o['deviations']=[NET if x.startswith("The network is trained for 4500") else x for x in o.get('deviations',[])] or None
    if o['deviations'] is None: del o['deviations']
def N(k,notes=None,measured=None,sub=()):
    o=O[k]
    if notes: o['notes']=notes
    if measured is not None: o['measured']=measured
    for a,b in sub:
        assert o['notes'].count(a)==1,(k,a); o['notes']=o['notes'].replace(a,b)
N('fig1s1-withdrawal-times-no-3s-peak',sub=[("In 3 s trials","The rule is weak. From the first lick all four bins are above the mean of the others, and the limit is twice that mean, so only a large rise would pass it. In 3 s trials")])
N('fig2d-distance-decoded-above-shuffle',"Error 16.85 cm (SD 3.63) against 22.60 (SD 1.46) for the shuffled regressor, paired t(39) = -10.20, p = 1.5e-12, lower in all 40 sessions. Over the five seeds 16.84 to 16.87 cm. Guessing each session's median distance gives 21.93 cm. Folds are of single 50 ms bins, so a test bin's neighbours are in training. With folds of contiguous blocks the error is 19.62 cm, or 19.87 with the last step's weights, still below shuffled (p = 8.3e-07) and below the median guess (p = 0.00024 for the last step). By rat 12.36 to 20.00 cm.",16.85)
N('fig2d-no-pl-il-difference-distance',"PL 16.76 cm (25 sessions), IL 17.00 cm (15). Region F(1, 38) = 0.007, p = 0.94; interaction F(1, 38) = 0.106, p = 0.75. Over the five seeds region p 0.90 to 0.94 and interaction p 0.73 to 0.78.")
N('fig2s1-ann-against-other-decoders',sub=[("p = 1.3e-07 or less","p = 1.2e-07 or less")])
N('fig2e-outbound-inbound-equal',"F-zone error 13.74 cm outbound and 14.75 inbound, difference -1.01 cm, t(39) = -1.60, p = 0.118; over the five seeds p 0.102 to 0.134. The absence depends on where the outbound path ends. With the first beam break in place of the first lick, outbound is lower by 1.52 cm (p = 0.026, and below 0.05 under every seed).")
N('door-closed-decoding',"Error 11.93 cm (SD 3.07), shuffled 17.81 (p = 8.0e-15), full data 16.85 (p = 9.8e-13); over the five seeds 11.91 to 11.94. The gain over the full data is in part a narrower range of distances. Guessing the subset's median gives 17.19 cm, against 21.93 for the full data. The full-data regressor scored on the same bins gives 15.41 cm, and the subset's regressor is still better (p = 1.5e-12).",11.93)
N('glm-decoding-error',sub=[("-0.449 (SE 0.095, p = 3.4e-05","-0.450 (SE 0.095, p = 3.3e-05"),("1.03 (p = 0.30), with R2 0.376","1.02 (p = 0.30), with R2 0.377")])
N('fig3b-error-lowest-in-f-zone',"N 22.90 cm (SD 6.31), F 14.07 (2.54), E 20.41 (7.35). Zone F(1.66, 64.67) = 39.5, p = 8.3e-11; F below N (p = 1.2e-12) and below E (p = 3.7e-07), Sidak corrected. F is lowest in 30 of 40 sessions. Over the five seeds N 22.84 to 22.90, F 14.07 to 14.12, E 20.41 to 20.50. The shuffled regressor has the same order between F and the others (31.93, 17.02, 32.05), as the F-zone holds the middle distances.",[14.07,22.9,20.41])
N('fig3b-n-and-e-zones-equal',"N minus E 2.50 cm, Sidak-corrected p = 0.138 (0.138 to 0.176 over the five seeds). Uncorrected, p = 0.048, so the absence rests on the correction the paper used.")
N('zone-error-equalized-visits',"Drawn without replacement, N 19.74 cm (SD 4.77), F 14.89 (1.58), E 27.02 (7.70); F(1.18, 45.94) = 113.7, p = 4.9e-15, F below N (p = 1.3e-09) and E (p = 4.0e-13) and lowest in 36 of 40 sessions. Over the five seeds N 19.57 to 19.82, F 14.77 to 14.89, E 26.61 to 27.33. With replacement 18.45, 14.10 and 26.02, the same outcome. With equal counts per zone in place of distance (the code's other option) E falls to 15.74 cm and does not differ from F (16.22, p = 0.94), so the E-zone's higher error depends on how the data are equalised.",[14.89,19.74,27.02])
OPEN="Whether the deposited file is one of the paper's 21 is open. The code reads files named _nnb.csv from another folder, and a comment in DistractedDataScript.m says the labels only hold values inside the nest zone, while the deposited bool_distracted.csv marks 9401 bins outside the N-zone and 7179 inside."
N('fig3d-non-navigational-behavior-higher-error',sub=[("25.00 cm in labelled bins and 18.58","24.99 cm in labelled bins and 18.39")]); O['fig3d-non-navigational-behavior-higher-error']['notes']+=" "+OPEN
N('fig3e-excluding-non-navigational-improves',sub=[("16.59 cm","16.56 cm"),("19.24 with all data and 17.78","19.18 with all data and 17.71")]); O['fig3e-excluding-non-navigational-improves']['notes']+=" See fig3d-non-navigational-behavior-higher-error for whether this file is one of the paper's 21."
MM=" The code's groups match the paper's exactly, so the shortfall is a mismatch between the Methods and the code, not a failure of the data."
Q="Question for the paper's authors. The Methods say merged"
for k in ('fig5b-head-entry-clusters','fig5d-head-withdrawal-clusters','type-proportions-pl-il'):
    N(k,sub=[(" "+Q,MM+" "+Q)])
N('fig5s4-clusters-robust-to-hyperparameters',sub=[(" "+Q," The code's groups are very likely the authors' own, so this is a mismatch between the Methods and the code, not a failure of the data. "+Q)])
N('fig5s1-run-and-stop-no-modulation',sub=[("Question for","The Methods give no gap. With none, the closest to their words, there are 2 or 11 events and the claim would not be reproduced. Those settings are too noisy to count as evidence of modulation. Question for")])
N('fig5s2-type1-type2-overlap',sub=[("This is a difference between the Methods' text and the code, not evidence against the figure.","Without the 47 units below 0.5 Hz the main reading would be partial too (288 and 43, both the largest overlaps); without the units that share spikes it would not (265 and 48). This is a mismatch between the Methods' text and the code, not a failure of the data. The verifier would give partially reproduced.")])
N('fig6d-type2-discriminates-aw',sub=[("which would be not reproduced.","which would be not reproduced, so the tie-break between the two averages, this attempt's own, decides the outcome.")])
N('fig7b-distance-importance-small',"Median 0.626 cm, outside 0.73 with its tolerance of 0.073; 95th percentile 1.887 cm, within 1.998 and its tolerance of 0.2. Over the five seeds the median is 0.603 to 0.628 and the 95th percentile 1.834 to 1.930. No unit is at or below zero. The order of units within a session agrees with the deposited FI_rank.csv, which lists them from least to most important (median rank correlation 0.98 in size). On one fold, leaving out units that share spikes gives a median of 0.602 cm and leaving out units below 0.5 Hz 0.638, against 0.618 with all.",[0.626,1.887])
N('fig7c-distance-without-top-units',"Error 19.20 cm (SD 2.22) without the top 20% (127 units), below shuffled (22.60, paired t p = 3.3e-13, Wilcoxon p = 1.8e-12), above all units (16.85, p = 1.5e-09) and above the removal of as many random others (17.50, p = 9.9e-07). Both tests hold; the mean is 0.12 cm outside the tolerance around 17.35. Over the five seeds 19.20 to 19.21. The miss is not settled. With the code's own training schedule, run on ten sessions, the mean over sessions would be about 18.95 cm (95% interval 18.72 to 19.18), and the limit is 19.085. The printed 17.35 is close to the removal of random units. LocationRegressor_FI.py writes that network to column 5 of its result and the one without the top units to column 6, and review_program.m reads them the other way round, so the printed value may be the control's. Question for the paper's authors. Which network does 17.35 cm belong to?",19.2)
o=O['fig7c-distance-without-top-units']; o['deviations']=["The units removed are chosen by importance on the same folds that score the reduced network, as in the code." if x.startswith("The comparison with random units") else x for x in o['deviations']]
N('fig7d-event-importance-small',sub=[("With each bin shuffled","Leaving out units that share spikes gives 0.0062 and 0.0751, and leaving out units below 0.5 Hz 0.0009 and 0.0677. With each bin shuffled")]); O['fig7d-event-importance-small']['notes']+=" The verifier would give partially reproduced; the protocol takes the outcome under the claim's own seed."
N('fig7f-importance-scores-uncorrelated',"With outliers left out by ROUT at Q = 1% (585 units kept) r = 0.130, p = 0.0016; with the most extreme 1% left out (626) r = 0.070, p = 0.079; with none left out r = 0.069, p = 0.084. The readings differ and the first is followed, as the criterion says. It gives p below 0.05 under all five seeds (r 0.107 to 0.144). The second gives p 0.018 to 0.17 under the further seeds, below 0.05 in three of four. The correlation is weak, under 2% of variance. It is positive, so it does not speak for two separate dedicated groups, the point the paper draws from its absence. On one fold it is stronger without the units that share spikes (r = 0.229 against 0.100). Question for the paper's authors. How were the 1% of outliers found, and was the test over units or by session?")
N('type-no-difference-distance-importance',"Means 0.827 cm (Type 1), 0.750 (Type 2), 0.807 (others). ANOVA p = 0.87, every Sidak comparison p at least 0.94; t-tests of each type against the rest p = 0.70 and 0.64. The same under five seeds and with the unweighted average. The outcome rests on the clustering of the Methods. With the code's clusters, which give the paper's unit counts exactly and are very likely the authors' own, it reverses. Type 1 is lower (0.723 against 0.935 in the others, ANOVA p = 0.022, Sidak p = 0.017, t-test p = 0.014), which would be not reproduced.")
O['distance-units-modulated-in-e-zone']['notes']+=" Around at least one of two sets of random times 41.3% pass, so the 69% is not the share of units that are truly modulated."

F=d['findings']
assert 'hand labels' in F[2]['statement']; F[2]['statement']+=" It may not be one of the 21. The code reads files named _nnb.csv and notes that they only hold values inside the nest zone, while this file marks 9401 bins outside the N-zone and 7179 inside."
assert '37 pairs' in F[3]['statement']; F[3]['statement']+=" Leaving out the smaller unit of each pair raises the correlation of the two importance scores from r = 0.100 to 0.229."
x=[f for f in F if 'last step' in f['statement']][0]; assert "16.85 cm against 16.85" in x['statement']; x['statement']=x['statement'].replace("16.85 cm against 16.85","16.84 cm against 16.85")
F.append(dict(kind='code_mismatch',about='paper',statement="The error of 17.35 cm printed for the regressor without its top 20% of units may be that of its control. LocationRegressor_FI.py saves the network with random other units removed in column 5 of WholeTestResult and the network without the top units in column 6. review_program.m reads column 5 as err_noace and column 6 as err_control. Here removing random units gives 17.50 cm and removing the top units 19.20. This fits an exchange and does not prove it."))
F.append(dict(kind='code_mismatch',about='paper',statement="LocationRegressor_FI.py stops training, and picks the weights of the network without the top units, by the test loss of the control network with random units removed. The Methods do not mention this."))

# --- verification
rep=open('transcripts/jeong-2026/verifier-1-report.md').read()
rows=re.findall(r'^\| ([a-z0-9-]+) \| ([^|]+) \| (.+) \|$',rep,re.M); rows=[r for r in rows if r[0] in O]; assert len(rows)==43
extra={
 'fig1s1-withdrawal-times-no-3s-peak':"Under (a), all four bins exceed the mean of the others (35.5), but the limit is twice that mean. The rule is the claims file's.",
 'fig2d-distance-decoded-above-shuffle':"The schedule's validation is not in the outputs. The errors quoted for the code's own stopping point are typed in as \"not run here\".",
 'type-no-difference-distance-importance':"With the authors' actual groups it reverses: ANOVA p = 0.022, Type 1 p = 0.014. The conclusion must say so.",
 'fig6d-type2-discriminates-aw':"The tie-break between the two averages is the author's own. The reason given is sensible, but it decides fig6d.",
 'fig7d-event-importance-small':"Only one of five seeds passes both values under reading (a). A verdict of \"reproduced\" would need that stated.",
 'fig5s1-run-and-stop-no-modulation':"The 0.5 and 1 s gaps are the author's values, though the criterion leaves the gap open.",
 'fig7c-distance-without-top-units':"It misses its tolerance by 0.12 cm under a substitute training schedule, which was not compared with the code's on reduced inputs. The paper's 17.35 cm is close to the notebook's random-removal control (17.52 cm). That is worth noting, but it proves nothing.",
 'distance-units-modulated-in-e-zone':"The 3 sigma rule has a high false-positive rate. The 69% is therefore not evidence that 69% of units are modulated.",
 'fig3d-non-navigational-behavior-higher-error':"The one label file may not be the paper's label set.",
 'fig7b-distance-importance-small':"Shared spikes would lower permutation importance (fig7b, fig7f).",
}
for k in ('fig5b-head-entry-clusters','fig5d-head-withdrawal-clusters','fig5s2-type1-type2-overlap','type-proportions-pl-il','fig5s4-clusters-robust-to-hyperparameters'):
    extra[k]="The shortfall should be reported as a mismatch between the Methods and the code, not as a failure of the data."
KEEP="Outcome kept."
MIS="The conclusion, the notes and the summary now say that the shortfall is a mismatch between the Methods and the code, not a failure of the data. The clustering was also repeated without the units that share spikes and without those below 0.5 Hz. "
resp={
 'fig1s1-withdrawal-times-no-3s-peak':"The conclusion and notes now say that the rule is weak and why. "+KEEP,
 'fig2d-distance-decoded-above-shuffle':"The typed-in errors are removed. A new notebook, training_schedule_and_unit_checks.ipynb, runs the code's schedule to its own stopping point on ten sessions without the top units and two with all units. The entry's errors are higher by 0.23 cm on average, and by 0.42 and 0.35 cm in the two. It also settles the clock of #21JAN5-210723-180401_IL, with the network's error at shifts of -10 to 10 s, the session in thirds, and every session's spikes, events and frames against the recording system's stamps. "+KEEP,
 'fig2s1-ann-against-other-decoders':"One fold of five is kept, for the time limit, and the conclusion now says so. "+KEEP,
 'fig5b-head-entry-clusters':MIS+KEEP,'fig5d-head-withdrawal-clusters':MIS+KEEP,'type-proportions-pl-il':MIS+KEEP,
 'fig5s4-clusters-robust-to-hyperparameters':"The conclusion, the notes and the summary now say that this is a mismatch between the Methods and the code. "+KEEP,
 'fig5s1-run-and-stop-no-modulation':"The conclusion and notes now say that the Methods give no gap, that with none the claim would not be reproduced, that so few events are too noisy to count as evidence, and that the gap's length is this attempt's choice. The outcome stays marked as resting on an assumption.",
 'fig5s2-type1-type2-overlap':"Outcome kept as not reproduced, and the disagreement stands. The attempt follows one reading for every clustering claim, the first lick (the claims file's main reading) and the weighted average, and the verifier notes that this reading fails even the partial rule. Taking the beam break for this claim alone would choose the reading by its result. The conclusion and notes now say that the outcome is fragile, that other readings and leaving out the units below 0.5 Hz would give a partial match, and that the shortfall is a mismatch between the Methods and the code.",
 'fig6d-type2-discriminates-aw':"The conclusion and notes now say that the tie-break is this attempt's own and decides the outcome. The outcome stays marked as resting on an assumption.",
 'fig7b-distance-importance-small':"Repeated without the units that share spikes and without those below 0.5 Hz. The median stays below the range (0.602 and 0.638 cm). "+KEEP,
 'fig7c-distance-without-top-units':"The code's schedule was run without the top units on ten sessions. It would bring the mean to about 18.95 cm (95% interval 18.72 to 19.18), on either side of the limit of 19.085, so the miss is not settled, and the conclusion says so. The random-removal control now uses all five folds (17.50 cm). The code was read again, and its scripts exchange the columns of the two networks, which is recorded as a finding about the paper. "+KEEP,
 'fig7d-event-importance-small':"Outcome kept as reproduced, and the disagreement stands. The protocol takes the outcome under the claim's own seed and marks it seed_sensitive when the others differ, which it is. The conclusion, the summary and the README now say that it holds under that seed only. The result without doubtful units was added.",
 'fig7f-importance-scores-uncorrelated':"The conclusion and notes now say that the correlation is positive and does not contradict the paper's argument. Repeated without doubtful units, it stays significant (r = 0.229 and 0.158). "+KEEP,
 'type-no-difference-distance-importance':"The conclusion, the notes, the summary and the README now say that the result reverses with the code's clusters, which are very likely the authors' own. "+KEEP,
 'distance-units-modulated-in-e-zone':"Added the share of units that pass around random times (32.0% for one set, 41.3% for at least one of two). The conclusion now says that 69% is not the share of units truly modulated. "+KEEP,
 'fig3d-non-navigational-behavior-higher-error':"The notebook now discusses which file this is and prints the labelled bins by zone, and the notes and the finding say that it may not be the paper's. "+KEEP,
 'zone-error-equalized-visits':"Drawing with replacement stays on one fold, for the time limit, as the notebook says. "+KEEP,
}
LIST="behaviour_and_events.ipynb now lists the files of every zip by kind and prints the README. "
for k in ('fig1s2-behavior-changes-with-lobsterbot','fig1s2-licks-drop-and-recover','control-decoding-above-shuffle','fig2f-control-less-accurate','travel-distance-equal','aw-ew-trial-proportions','fig3e-excluding-non-navigational-improves','glm-decoding-error'): resp[k]=LIST+KEEP
results=[]
for k,out,why in rows:
    oc=out.split(',')[0].strip(); mine=O[k]['outcome']
    if why.strip()=="Same reason.": why="Same reason as for the claim before it in the report. "+{'fig1s2-licks-drop-and-recover':"There are no pre-surgery sessions (BE 11–12).",'fig2f-control-less-accurate':"The nine control sessions have behaviour only (BE 11).",'fig3e-excluding-non-navigational-improves':"Labels exist for 1 of 21 sessions (DR 37)."}[k]
    results.append(dict(claim=k,agrees=oc==mine,outcome=oc,reason=(why+(" "+extra[k] if k in extra else "")),response=resp.get(k,"No change needed.")))
print("disagree:",[(r['claim'],r['outcome'],O[r['claim']]['outcome']) for r in results if not r['agrees']])
d['verifications']=[dict(date='2026-12-29',kind='agent',by='Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebooks)',
 reviewed="Round 1. The executed notebooks with the conclusion cells and the summaries removed, the helper modules and the claims file, with the paper. The verifier checked the archive's file list and tested helper functions on synthetic inputs. It gave its own outcome for each claim; 41 of 43 agree with the record. Cell numbers in its reasons are those of the notebooks it was given (BE is behaviour_and_events, DR distance_regressor, EQ equalised_data_and_other_decoders).",results=results)]
class D(yaml.SafeDumper): pass
s=yaml.dump(d,Dumper=D,sort_keys=False,allow_unicode=True,width=100)
open(p,'w').write(s)
bad=[l for l in s.split('verifications:')[0].splitlines() if '—' in l or re.search(r'\brather\b',l)]; print("style:",bad)
E
python $TMPDIR/rec.py && timeout 100 python tools/entry.py check entries/jeong-2026; git status --short; git diff --stat; python -c "
import yaml;from collections import Counter
d=yaml.safe_load(open('attempts/jeong-2026-01.yaml'));print(Counter(o['outcome'] for o in d['outcomes']),len(d['findings']),sum(r['agrees'] for r in d['verifications'][0]['results']))"; date -u
```

```
disagree: [('fig5s2-type1-type2-overlap', 'partially_reproduced', 'not_reproduced'), ('fig7d-event-importance-small', 'partially_reproduced', 'reproduced')]
style: []
0 error(s)
 M attempts/jeong-2026-01.yaml
 M entries/jeong-2026/README.md
 M entries/jeong-2026/ann.py
 M entries/jeong-2026/behaviour_and_events.ipynb
 M entries/jeong-2026/distance_regressor.ipynb
 M entries/jeong-2026/entry.yaml
 M entries/jeong-2026/equalised_data_and_other_decoders.ipynb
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
[... 12 more lines not kept]
```

**Agent**

The round-1 revision is written and no outcome changed. The final full run passed on all four notebooks, and `tools/entry.py check` gives 0 errors. The record holds 21 reproduced, 8 partially reproduced, 4 not reproduced and 10 blocked. The verifier agrees with 41 of the 43.

**One loose end:** after the full run I corrected a wrong sentence and its summary line in `training_schedule_and_unit_checks.ipynb`, about `fig7d-event-importance-small`. Only text changed, no code. The executed copy of that notebook still has the old wording, and the next `run` or `all` will execute everything again (about 1 h 50 min); there wasn't time for a second full run.

**Disagreements kept and recorded**
- **`fig5s2-type1-type2-overlap`** stays not reproduced; the verifier would say partially. I use the same reading for every clustering claim, and by that reading it fails. The text now says the result is fragile and that other readings would give a partial match.
- **`fig7d-event-importance-small`** stays reproduced; the verifier would say partially. The protocol goes by the claim's own seed, and none of the four other seeds passes, which is now stated everywhere.

**Added**
- **Training schedule:** I ran the code's own schedule to its stopping point on ten sessions. My errors are about 0.2 cm too high. For `fig7c-distance-without-top-units` the code's schedule would give about 18.95 cm (18.72 to 19.18) against a limit of 19.085, so that narrow miss is not settled.
- **Clock:** in all 40 sessions the spikes, events and video frames agree with the recording system's own stamps to within 3 ms. That includes the session the verifier doubted.
- **Other outputs:**
  - results without units that share spikes or fire below 0.5 Hz
  - a file listing of the deposit with its README
  - a chance level for the 3 sigma rule (41%)
- **New finding about the paper's code:** two scripts swap the columns for "top units removed" and "random units removed". The printed 17.35 cm may therefore belong to the random control, which gives 17.50 cm here.

**Corrected**
- The clustering shortfalls are now described as a mismatch between the Methods and the code, not a failure of the data.
- `type-no-difference-distance-importance` now says that it reverses with the code's clusters.
- The notebooks now give the same digits on different processors, and the notes and conclusions match the final run.

**Not done**
- The other-decoder comparison, the draws with replacement and the extra seeds still use one fold of five, for time.
- The code's schedule was not run on all 40 sessions.
- I added no question for a reader, since the verifier found no misreading that changes an outcome.

## End of run

52 turns, 230 minutes, $9.07 at API prices, result: success.
