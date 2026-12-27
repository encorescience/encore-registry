# schwab-2020 · author-revise-2 · run 51903686721

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/schwab-2020/verifier-2-report.md; ls -R entries/schwab-2020 | head -80; ls questions paper transcripts/schwab-2020; wc docs/protocol.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/34757dc3-4cbd-474f-8f02-8184ea3bbc44/tool-results/bkzbm1xco.txt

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
Sat Dec 26 05:44:52 UTC 2026
## 1. Outcomes and assumptions

I tallied the record against the 47 claim ids: 28 reproduced, 10 partially reproduced, 8 not reproduced, 1 blocked. 19 outcomes carry `assumed`. The README and both summary tables match the record. Each `**Result:**` cell matches its record note, apart from added pointers to the questions file.

**I agree with all 47 outcomes.** "u[n]" is a cell of `units_and_responses.ipynb` and "p[n]" a cell of `pairs.ipynb`. These rest on thin evidence:

| Claim | Outcome | Why it is thin |
|---|---|---|
| `table1-ap-width` | reproduced | Only pairing (a)(i) passes, with GPi at 0.263 against a limit of 0.264. Three of eight other windows fail (u[34]). |
| `fig3a-vla-leads-gpi` | reproduced | p = 0.021. It is lost with the longer trend (0.072) and with 000947's own units (0.38) (u[87]). |
| `ccf-sensitivity` | reproduced | Passes at 3 or 4 lags and fails at 5. One seed fails (p[9]). |
| `ccf-direction-specific` | reproduced | p = 0.059, and 0.044 at one seed (p[19]). |
| `gpi-burst-pause-durations` | reproduced | The reading was first chosen by its result, as the record says. |
| `figs12-gpi-gpi-synchrony-low` | partially reproduced | Depends on removing one pair. One seed gives 12.7% (p[31]). |
| `fig5-vla-decrease-after-gpi-bursts` | partially reproduced | See section 3. |

**Assumptions.** All 19 are stated, and all are reasonable. Three comments:
- **`table1-ap-width`:** round 1 assumed pairing (a)(ii), and this round assumes (a)(i). Each time it was the only pairing that passed. "Min-to-max" supports (a)(i), but the deviation should say the choice changed after the results were seen. Only the verification response says so.
- **`ccf-sensitivity`:** the width is now fitted to the deposit alone. It comes out at 4 lags for whole recordings and 6 for the other periods. The paper describes one procedure, so the model is probably not exactly the authors'.
[... 418 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 40,
 "limit": 400
}
```

```
40	on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
41	pipeline is described in [pipeline.md](pipeline.md).
42	
43	## Reader
44	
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
[... 380 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 440,
 "limit": 380
}
```

```
440	  2026-11-06 an author run was killed nine times this way, each time on its
441	  full run, by a helper that read four sequencing libraries at once into
442	  lists of lines. The runner now ends the largest Python process when
443	  almost no memory is free: a command that stops with `Terminated` or
444	  `Killed` was using too much, so read less at once before running it again.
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
[... 360 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/schwab-2020/README.md; ls -la . entries/schwab-2020; ls attempts* registry* 2>/dev/null | grep -i schwab; grep -rl "schwab-2020-02\|schwab-2020" --include=*.yaml --include=*.md --include=*.json . | head -20; cat questions/schwab-2020.yaml; cat transcripts/schwab-2020/author-revise-1-report.md; nproc; free -g; df -h .
```

```
# Schwab et al. 2020: does GPi activity gate the thalamus during reaching?

A blind repeat attempt to reproduce Schwab et al. (2020), PLoS Biology 18(10), e3000829
([doi:10.1371/journal.pbio.3000829](https://doi.org/10.1371/journal.pbio.3000829)), from
[DANDI:000947](https://dandiarchive.org/dandiset/000947/0.261214.1219) (version 0.261214.1219, streamed) and the paper's own
deposit, [DRYAD:0cfxpnvxm](https://doi.org/10.5061/dryad.0cfxpnvxm) (version 79104).

- `units_and_responses.ipynb`: the link between the datasets, units, behaviour, movement responses, onset latencies, simulations.
- `pairs.ipynb`: cross-correlations, noise correlations, bursts and pauses.
- `schwab.py`: loading and measures, with the source of each parameter.

Of 47 claims, 28 are reproduced, 10 partially reproduced, 8 not reproduced and 1 blocked. 19 of the
outcomes rest on an assumption about a method the paper leaves open. For claims on both datasets, the result from the spike
times of 000947 decides, and the result from the deposit's stored values is shown beside it.

| Claim | Outcome | Rests on an assumption | Depends on the seed |
|---|---|---|---|
| `unit-link` | Reproduced |  |  |
| `table1-unit-counts` | Reproduced |  |  |
| `recording-trials-per-unit` | Reproduced |  |  |
[... 241 more lines not kept]
```

**Agent calls Bash**

```bash
find executed -maxdepth 3 -not -path '*/.venv/*' | head -40; python3 -c "
import json
for n in ['units_and_responses','pairs']:
    d=json.load(open(f'entries/schwab-2020/{n}.ipynb'))
    for i,c in enumerate(d['cells']):
        print(n,i,c['cell_type'],c['metadata'].get('tags'),len(''.join(c['source'])),''.join(c['source'])[:80].replace('\n','|'))
"; sed -n 1,200p attempts/schwab-2020-02.yaml
```

```
<persisted-output>
Output too large (32.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/34757dc3-4cbd-474f-8f02-8184ea3bbc44/tool-results/bxvkaytp1.txt

Preview (first 2KB):
executed
executed/schwab-2020
executed/schwab-2020/result.json
executed/schwab-2020/.venv
executed/schwab-2020/.clean-run.json
executed/schwab-2020/pairs.ipynb
executed/schwab-2020/units_and_responses.ipynb
units_and_responses 0 markdown None 3744 # Schwab et al. 2020: units, movement responses, latencies and simulations||Pape
units_and_responses 1 code None 912 import os, time, warnings|os.environ.setdefault("OMP_NUM_THREADS", "1")|warnings
units_and_responses 2 markdown None 124 ## Data check||Digests of the Dryad files against the archive's list; what was l
units_and_responses 3 code ['sanity'] 915 listed = sw.dryad_digests()|used = ["Gaia_Analy.mat", "Isis_Analy.mat", "Gaia_Mv
units_and_responses 4 code ['sanity'] 1679 t = pd.concat([s["trials"].assign(f=f, animal=f[0]) for f, s in S.items() if s["
units_and_responses 5 code ['sanity'] 661 # What the files hold: groups, and columns of the electrode, trial and unit tabl
units_and_responses 6 code ['sanity'] 1718 used_files = {f for r in R for f in r["files"]}|jobs = [(R, {}), (R, dict(cue="b
units_and_responses 7 markdown None 941 The labels R, D and the variants used below:||| Label | Meaning |||---|---||| R 
units_and_responses 8 code ['sanity'] 1735 # What differs between the two published versions of 000947, for the pre-MPTP se
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
wc attempts/schwab-2020-02.yaml; sed -n 200,620p attempts/schwab-2020-02.yaml
```

```
1546 15484 97085 attempts/schwab-2020-02.yaml
    reproduced.
  - The values recorded are of the earlier muscle for left reaches; the mean of the two muscles and right reaches
    give the same outcome.
  - The control period is the trace from its start, 500 ms before movement, to the median cue (271 ms), as
    the deposited traces are too short for the 700 ms the paper uses for neurons.
- claim: mvt-responsive-fraction
  outcome: partially_reproduced
  notebook: units_and_responses.ipynb
  output: claim:mvt-responsive-fraction
  measured:
  - 100.0
  - 98.9
  notes: 100.0% of GPi units (207 of 207) and 98.9% of VLa units (182 of 184) respond, both within tolerance,
    but the areas do not differ (p = 0.13). The deposit gives 98.6% and 96.8% (p = 0.23). Neither supports
    fewer responsive units in VLa. In 000947's own units the difference reaches p = 0.042 with 100.0% and 98.0%.
  deviations:
  - The units are the 391 of the paper's 394 records found in 000947 (207 GPi, 184 VLa); three are not there
    (unit-link).
  - Outlier trials are found over all trials of a file, and the median cue time is taken per direction, the
[... 402 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 620,1100p attempts/schwab-2020-02.yaml
```

```
<persisted-output>
Output too large (30.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/34757dc3-4cbd-474f-8f02-8184ea3bbc44/tool-results/bszjsxr5u.txt

Preview (first 2KB):
  - The script holds no test; the rank sum test the paper names is run on all changes with an onset.
  - The Methods' version is a variant, with the noise and spline of FigS5.m and the change held at its peak,
    as the Methods give neither.
- claim: fig4-ccf-rare
  outcome: reproduced
  notebook: pairs.ipynb
  output: claim:fig4-ccf-rare
  notes: Peaks are not larger than those of the jittered controls in whole recordings (p = 0.993, 338 pairs),
    at rest (p = 0.995, 147) or during movement (p = 0.985, 205). The smallest p over the five seeds is 0.985,
    and over all ways of jittering and rules for c0 0.388. 000947's own units give p = 1.000 in each period.
    The deposit gives 0.975, 0.675 and 0.998, the printed values.
  deviations:
  - The units are the 391 of the paper's 394 records found in 000947 (207 GPi, 184 VLa); three are not there
    (unit-link).
  - Pairs with c0 above 0.3 are left out, with c0 from the assumption of ccf-sensitivity (4 lags for whole
    recordings, 6 at rest and during movement).
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1100,1900p attempts/schwab-2020-02.yaml
```

```
statement: The paper gives 218 VLa units in the Results and 185 in Table 1 (the deposit has 185), and median
    onsets of GPi decreases, GPi increases and VLa decreases of -27, -62 and -108 ms in the Results and -31.5,
    -76 and -95.5 ms in Table 1 (the deposit gives -27.0, -62.5 and -108.0). For all changes it prints z =
    3.31 with p = 2.4e-5; that z, which the deposit gives, has p = 9e-4.
  notebook: units_and_responses.ipynb
  output: claim:fig3a-vla-leads-gpi
- kind: paper_inconsistency
  statement: The paper prints 13 significant GPi-GPi pairs of 148. The deposited script on the deposited data
    gives 16 of 148.
  notebook: pairs.ipynb
  output: claim:figs12-gpi-gpi-synchrony-low
- kind: methods_unavailable
  statement: The Methods leave out a unit's window from the noise correlations when it has fewer than 10 spikes
    over all trials. In 000947 that leaves out none of 742 pairs and targets, while the deposit has 332 (rest)
    and 372 (movement) of 866. A rule of at least 8 spikes per trial in both units would keep about the same
    shares. Question for the authors. Which rule selected these correlations?
  notebook: pairs.ipynb
  output: finding-deposit-noise-pairs
- kind: methods_unavailable
  statement: The time course of the correlation imposed in the simulations of the minimum detectable correlation
[... 427 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 648,860p attempts/schwab-2020-02.yaml
```

```
the other four seeds the fractions are 1.8 to 2.4, 4.1 to 4.8 and 0.0 to 1.5%, always outside. The 5% is
    a generous reference. Trains put out of step, which cannot be synchronous, give 2.7, 2.0 and 0.0%, so for
    these trains the test finds fewer than 5% by chance, and "not above 5%" is weak evidence. The deposit gives
    the printed 15 of 427, 4 of 183 and 9 of 172.
  deviations:
  - The units are the 391 of the paper's 394 records found in 000947 (207 GPi, 184 VLa); three are not there
    (unit-link).
  - Pairs with c0 above 0.3 are left out, with c0 from the assumption of ccf-sensitivity (4 lags for whole
    recordings, 6 at rest and during movement).
  - The surrogates are those of fig4-ccf-rare, drawn under that claim's seed, as this criterion names them.
  - The deposit's stored values (D) are reported beside the result from 000947 (R), which decides.
- claim: ccf-direction-specific
  outcome: reproduced
  notebook: pairs.ipynb
  output: claim:ccf-direction-specific
  seed_sensitive: true
  notes: With each direction alone, 3 of 203 pairs are significant for left and 4 of 205 for right reaches
    (p = 0.71). Together they are 1.7%, against 0.0% over both directions (p = 0.059). The second test depends
    on the seed. The other seeds give 1.2 to 2.0% and p of 0.059, 0.059, 0.111 and, at seed + 1000, 0.044,
    which would be not reproduced. All these fractions are below 5%.
[... 193 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 860,1100p attempts/schwab-2020-02.yaml; sed -n 1,75p attempts/schwab-2020-02.yaml
```

```
- The units are the 391 of the paper's 394 records found in 000947 (207 GPi, 184 VLa); three are not there
    (unit-link).
  - Assumed, S = -log(P) with P the chance of as many spikes as the burst has, or more, in its duration, which
    is how Legendy and Salcman define it (the Methods' reference 102), and with the natural logarithm, the
    usual meaning of a log without a base and that of MATLAB, the language of the paper's scripts. Base 10
    and a count of intervals are variants.
  - Assumed, surrogates by reading (a), trials shuffled within a recording, aligned to the movement onset that
    ends the rest period; aligned to its start the result is the same (64 ms). The claims file calls (a) the
    better supported. Reading (b) would not reproduce the claim.
  - Events in movement periods are left out, as the Methods say, but the VLa rate around an event may run into
    one; leaving it out is a variant.
  - The time counts samples as Fig5_S14.m does, one more than the ms on its axis. The four extra seeds use
    200 surrogates.
  - Sessions of Gaia without a time of the return to the home key use the start of the next trial (66 of the
    159 files).
  - Shuffled events may land outside the rest segment they are moved to, when it is shorter; a variant drops
    those.
- claim: fig5-pairs-mostly-decreases
  outcome: not_reproduced
  notebook: pairs.ipynb
[... 296 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 75,200p attempts/schwab-2020-02.yaml; cat > $TMPDIR/dump.py <<'E'
import json,sys
n,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
d=json.load(open(f'executed/schwab-2020/{n}.ipynb'))
for i,c in enumerate(d['cells'][a:b],a):
    print(f"=====[{i}] {c['cell_type']} {c['metadata'].get('tags')}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[]))
        print('--- OUT'); print(t[:6000])
E
python3 $TMPDIR/dump.py units_and_responses 0 14 > $TMPDIR/u0; wc -c $TMPDIR/u0; head -c 28000 $TMPDIR/u0
```

```
<persisted-output>
Output too large (29.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/34757dc3-4cbd-474f-8f02-8184ea3bbc44/tool-results/b04e41l0u.txt

Preview (first 2KB):
    the recording (a).
- claim: table1-rest-rate
  outcome: reproduced
  notebook: units_and_responses.ipynb
  output: claim:table1-rest-rate
  measured:
  - 69.8
  - 13.3
  notes: The rate at rest is 69.8 spikes/s in GPi and 13.3 in VLa (rank sum z = 23.0, p = 9e-117), both within
    tolerance. The rates do not differ between the animals in GPi (p = 0.76) or VLa (p = 0.057). The deposit
    gives 69.8 and 13.6.
  deviations:
  - The units are the 391 of the paper's 394 records found in 000947 (207 GPi, 184 VLa); three are not there
    (unit-link).
  - Outlier trials are found over all trials of a file, and the median cue time is taken per direction, the
    readings the claims file uses; the other readings are shown (Methods, Behavior; Methods, Spike sorting
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 108,200p attempts/schwab-2020-02.yaml; head -c 18000 $TMPDIR/u0
```

```
other windows, and not when the waveform is cut at 1.2 ms (VLa 0.353 ms) or the minimum is searched only
    to 0.82 ms (GPi 0.264, VLa 0.556 ms) or from 0 ms (GPi 0.274 ms). The difference is larger in I (0.237
    against 0.553 ms) than in G (0.289 against 0.490 ms).
  deviations:
  - The units are the 391 of the paper's 394 records found in 000947 (207 GPi, 184 VLa); three are not there
    (unit-link).
  - Assumed, pairing (a)(i), the time from the minimum of the unit's mean waveform to the maximum after it.
    Table 1 says "ms min-to-max", which names the minimum first, and this is the usual trough-to-peak width.
    The other three pairings would give partially reproduced.
  - The waveforms are cut from the raw trace of 000947, high-pass filtered at 300 Hz as in the Methods, over
    the up to 1000 spikes of the data chunk that holds most of a unit's spikes. They run from 1.2 ms before
    to 2.5 ms after the stored spike time, and the minimum is searched from 0.4 ms before to 1.4 ms after it.
    Both windows are choices, as the paper gives none; others are shown.
- claim: hold-period-ramps
  outcome: reproduced
  notebook: units_and_responses.ipynb
  output: claim:hold-period-ramps
  measured:
  - 99.0
  - 98.4
[... 328 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +18001 $TMPDIR/u0
```

```
append("found" if len(found) == len(l) else "part" if found else "missing")
state = np.array(state)
print("Records of the paper's list (209 GPi + 185 VLa):", pd.Series(state).value_counts().to_dict(), f"= {np.mean(state == 'found'):.1%} found")
for i in np.where(state != "found")[0]:
    print("  not found:", L["fname"][i], "channel", L["ch"][i], "sort", L["sort"][i], L["area"][i])
nc = [i for i, l in enumerate(links) if state[i] == "found" and not all(x["curated"] for _, x in l)]
print(f"Of these, {len(nc)} are only in processing/ecephys/units, in {len({f for i in nc for f in L['fname'][i].split('/')})} files without a curated table; without them {(np.sum(state == 'found') - len(nc)) / len(state):.1%} are found")
lab = pd.Series([(x["loc"], L["area"][i]) for i, l in enumerate(links) for _, x in l if x is not None]).value_counts()
print("Label in 000947 against the paper's area (unit by file):", lab.to_dict())
n10 = A["R"]["n"] >= 10
print(f"\nSDF from 000947 against the stored SDF, {n10.sum()} unit-directions with at least 10 valid trials: r > 0.9 for {np.mean(r_sdf[n10] > .9):.1%}, r > 0.99 for {np.mean(r_sdf[n10] > .99):.1%}, median {np.median(r_sdf[n10]):.4f}")
for i, d in zip(*np.where((r_sdf <= .9) & n10)):
    print(f"  r = {r_sdf[i, d]:.2f}: {'/'.join(R[i]['files'])} channel {R[i]['ch']} sort {L['sort'][ix[i]]} {R[i]['area']} {'left' if d == 0 else 'right'}")
dn = A["R"]["n"] - L["n"][ix]
print(f"Trials per unit-direction, 000947 minus deposit: equal for {np.mean(dn == 0):.1%}, within 2 for {np.mean(abs(dn) <= 2):.1%}, range {dn.min()} to {dn.max()}")
for name in ("R", "R as deposit"):
    c = cor(A[name]["isi"], L["isi"][ix])
    print(f"ISI function of {name} against the stored one: median r {np.nanmedian(c):.3f}, r > 0.9 for {np.nanmean(c > .9):.1%}")
--- OUT
Records of the paper's list (209 GPi + 185 VLa): {'found': 391, 'missing': 3} = 99.2% found
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py units_and_responses 14 26 | head -c 29000
```

```
=====[14] code ['finding-deposit-duplicate-sdf']
# Two records of the deposit hold the SDF of another unit: their SDF and ISI entries carry different sort codes
for a, f in (("G", "Gaia_Analy.mat"), ("I", "Isis_Analy.mat")):
    x = sw.mat(f)
    s, q = x["RespSDFIncr"], x["RespISIIncr"]
    for i in [i for i in range(len(s.fname)) if s.Usort[i] != q.Usort[i]]:
        same = [j for j in range(len(s.fname)) if j != i and np.array_equal(s.evt_sdf[i], s.evt_sdf[j])]
        print(f, "row", i + 1, s.fname[i], "channel", s.Uchan[i], "| sort code in RespSDFIncr", s.Usort[i], "in RespISIIncr", q.Usort[i],
              "| its SDF is that of row", [j + 1 for j in same], "| its ISI function too:", any(np.array_equal(q.evt_sdf[i], q.evt_sdf[j]) for j in same))
--- OUT
Isis_Analy.mat row 70 I_160623_4 channel 3 | sort code in RespSDFIncr a in RespISIIncr b | its SDF is that of row [69] | its ISI function too: False
Isis_Analy.mat row 85 I_160627_3 channel 12 | sort code in RespSDFIncr a in RespISIIncr b | its SDF is that of row [84] | its ISI function too: False

=====[15] code ['finding-shared-spikes']
# Units of one file that share most of their spikes (within 0.5 ms)
from itertools import combinations
paper = {(f, int(L["ch"][i]), L["sort"][i]) for i in range(len(L["fname"])) for f in L["fname"][i].split("/")}
for f, s in S.items():
    for a, b in combinations(s["units"], 2):
        x, y = sorted((a["spikes"], b["spikes"]), key=len)
[... 140 more lines not kept]
```

**Agent**

The report agrees with all 47 outcomes, so this round is mostly corrections and extra outputs. I'm reading the cells it names before I edit them.

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py units_and_responses 33 39 | head -c 14000; for i in 56 62 71 86 87 88 95 96 97; do python3 $TMPDIR/dump.py units_and_responses $i $((i+1)); done | head -c 14500
```

```
=====[33] markdown None
### Width of the action potential

Claim `table1-ap-width`. "Action potentials of GPi neurons are shorter than those of VLa neurons (minimum to maximum 0.24 against 0.50 ms; rank sum p = 1e-33)."
=====[34] code ['claim:table1-ap-width']
t0 = time.time()
W = sw.ap_widths(R, S)
area = np.array([r["area"] for r in R])
ok = np.array([W.get(i) is not None for i in range(len(R))])
print(f"{ok.sum()} of {len(R)} units with waveforms from the raw trace, high-pass filtered at 300 Hz ({time.time() - t0:.0f} s); spikes per unit {np.percentile([W[i]['n'] for i in np.where(ok)[0]], [0, 50, 100])}")
def line(k, x):
    g, v = x[area == "GPi"], x[area == "VLa"]
    return f"{k:62s} GPi {np.nanmean(g):.3f} (SD {np.nanstd(g):.3f}), VLa {np.nanmean(v):.3f} (SD {np.nanstd(v):.3f}) ms, p = {sw.ranksum(g, v)[1]:.2g}; medians {np.nanmedian(g):.3f}, {np.nanmedian(v):.3f}"
get = lambda k: np.array([W[i][k] if ok[i] else np.nan for i in range(len(R))])
for k, n in (("mean_after", "(a)(i) mean waveform, maximum after the minimum"), ("mean_any", "(a)(ii) mean waveform, largest maximum"), ("single_after", "(b)(i) mean over spikes, maximum after the minimum"), ("single_any", "(b)(ii) mean over spikes, largest maximum")):
    print(line(n, get(k)))
x = get("mean_after")
for a in "GI":
    k = np.array([r["animal"] == a for r in R])
    print(f"   (a)(i), {a}: GPi {np.nanmean(x[k & (area == 'GPi')]):.3f}, VLa {np.nanmean(x[k & (area == 'VLa')]):.3f} ms")
[... 156 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py units_and_responses 90 98 | head -c 12000;python3 $TMPDIR/dump.py units_and_responses 104 107; python3 $TMPDIR/dump.py units_and_responses 118 125 | head -c 16000
```

```
=====[90] code ['claim:fig3b-gpi-decr-lag-vla-incr']
latencies(["dec"], ["inc"])
--- OUT
R             GPi -34.0 ms (n = 208), VLa -88.0 ms (n = 253); z = 3.48, p = 0.0005
D             GPi -27.0 ms (n = 199), VLa -83.0 ms (n = 249); z = 3.20, p = 0.0014
R cue both    GPi -36.0 ms (n = 207), VLa -90.0 ms (n = 252); z = 3.50, p = 0.00047
R valid b     GPi -33.5 ms (n = 210), VLa -85.5 ms (n = 254); z = 3.58, p = 0.00035
R fit all     GPi -34.5 ms (n = 192), VLa -85.0 ms (n = 249); z = 2.93, p = 0.0033
R as deposit  GPi -22.0 ms (n = 175), VLa -85.0 ms (n = 249); z = 3.31, p = 0.00093
R once        GPi -34.0 ms (n = 206), VLa -88.0 ms (n = 253); z = 3.46, p = 0.00054
000947 units  GPi -36.0 ms (n = 207), VLa -91.0 ms (n = 343); z = 3.18, p = 0.0015
R, G          GPi 31.0 ms (n = 83), VLa -98.0 ms (n = 90); z = 3.70, p = 0.00021
R, I          GPi -52.0 ms (n = 125), VLa -80.0 ms (n = 163); z = 1.29, p = 0.2
D, G          GPi 22.5 ms (n = 78), VLa -87.5 ms (n = 90); z = 3.68, p = 0.00023
D, I          GPi -51.0 ms (n = 121), VLa -73.0 ms (n = 159); z = 1.12, p = 0.26

=====[91] markdown None
**Result: reproduced.** GPi decreases start at a median of -34.0 ms and VLa increases at -88.0 ms (z = 3.48, p = 0.0005). The GPi median is within tolerance of Table 1's -31.5 ms (reading b), not of the Results' -27 ms. The deposit gives -27.0 and -83.0 ms (p = 0.0014). GPi decreases lag in every variant (p of 0.0033 or less); with one cue time for both directions the GPi median is -36.0 ms, outside the tolerance. The lag is significant in G (31.0 against -98.0 ms) and not in I (-52.0 against -80.0 ms, p = 0.20). With the deposit's trend and ISI windows the GPi median is -22.0 ms, outside both readings, and the lag remains (p = 0.0009).
=====[92] markdown None
### GPi increases and VLa decreases
[... 221 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py pairs 0 11 | head -c 29500
```

```
=====[0] markdown None
# Schwab et al. 2020: pairs of GPi and VLa units, bursts and pauses

Paper: Schwab, Kase, Zimnik, Rosenbaum, Codianni, Rubin and Turner (2020), "Neural activity during a simple reaching task in macaques is counter to gating and rebound in basal ganglia-thalamic communication", PLoS Biology 18(10), e3000829, [doi:10.1371/journal.pbio.3000829](https://doi.org/10.1371/journal.pbio.3000829).

Datasets:
- [DANDI:000947](https://dandiarchive.org/dandiset/000947/0.261214.1219), version 0.261214.1219 (doi:10.48324/dandi.000947/0.261214.1219), streamed. The paper cites no version, so the newest published one is pinned. The earlier version, 0.240510.2211, has other area labels for many units and no movement stop times in most sessions of one animal (compared in the units notebook).
- [DRYAD:0cfxpnvxm](https://doi.org/10.5061/dryad.0cfxpnvxm), version 79104, the paper's own deposit of scripts and stored results. It is the version supplied to this attempt. The files are read in place and checked against the archive's digests.

Claims: From `claims/schwab-2020.yaml`, written from the version of record (full text from PubMed Central, PMC7584254) and the deposited MATLAB scripts. Where a claim names both datasets, its criterion is applied twice, to the spike times and trials of 000947 (R), which decides the outcome, and to the deposit's stored values (D), which is reported beside it. The claims on single units, behaviour and the simulations of detection are in the other notebook.

| Claim | Status |
|---|---|
| `fig4-ccf-rare` | tested |
| `table2-ccf-fraction` | tested |
| `ccf-direction-specific` | tested |
| `fig4df-population-ccf` | tested |
| `ccf-sign-balance` | tested |
| `ccf-peak-tracks-noise` | tested |
| `ccf-sensitivity` | tested |
[... 260 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py pairs 29 33; python3 $TMPDIR/dump.py pairs 45 53 | head -c 20000
```

```
=====[29] markdown None
**Result: reproduced.** The peak grows with the 95th percentile of its controls at r = 0.824 over whole recordings, 0.584 at rest and 0.629 during movement, all within tolerance, as they are under all five seeds (0.822 to 0.835, 0.584 to 0.602 and 0.610 to 0.634). The values depend on which pairs the limit on c0 keeps. With c0 from 4 lags the movement value is 0.530 and with 2 lags the last two are 0.324 and 0.492, below their bounds, which would be partially reproduced. A surrogate set in the place of the data gives about the same (0.831, 0.601 and 0.585), as expected of peaks that are noise. The deposit gives 0.822, 0.619 and 0.611.
=====[30] markdown None
### GPi pairs

Claim `figs12-gpi-gpi-synchrony-low`. "Spike-to-spike correlations between GPi units are rare (13 of 148 pairs significant), and the average cross-correlation, just above its control interval, is no longer so once three outlier pairs are removed."
=====[31] code ['claim:figs12-gpi-gpi-synchrony-low']
t0 = time.time()
def gpi(ccf, sur, drop=None, scale=1.4826):
    x = sw.summary(ccf, sur, slice(15, 26))
    a = abs(x["peak"])
    mad = np.median(abs(a - np.median(a))) * scale
    o = abs(a - np.median(a)) >= 10 * mad
    m = ccf[~o].mean(0)
    y = sw.summary(ccf, sur, slice(15, 26), keep=~o)                # variant: the band made again without the outliers
    x["again"] = y["out"]
    return x, o, int(((m < x["lo"]) | (m > x["hi"])).sum()), m
def line(name, x, o, out):
    print(f"{name:34s} {x['sig'].sum()} of {x['n']} = {100 * x['sig'].mean():.1f}%, KS p = {x['p']:.3f}; mean outside the band at {x['out']} lags (largest {x['mean'].max():.4f}, band up to {x['hi'].max():.4f}); {o.sum()} outliers, without them outside at {out} lags (band made again without them: {x['again']})")
twice = lambda i, j: R[i]["files"] == ["G_140728_1"] and {R[i]["ch"], R[j]["ch"]} == {1, 2}    # one neuron, not a pair
[... 238 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py pairs 53 62 | tail -c 14000; python3 $TMPDIR/dump.py pairs 33 38 | head -c 12000
```

```
=====[53] markdown None
### Pairs with a change

Claim `fig5-pairs-mostly-decreases`. "Few GPi-VLa pairs show a significant change of VLa rate after GPi burst onsets (11.6% of 163), burst offsets (7.8% of 167) or pause onsets (8.5% of 153), and more than two-thirds of those changes are decreases."
=====[54] code ['claim:fig5-pairs-mostly-decreases']
def changes(x, k=slice(None)):
    ta = x["ta"][k]
    lo, hi = np.percentile(ta[:, :751], [2.5, 97.5], axis=1, method="hazen")
    w = ta[:, 800:901]
    a = int((w.mean(1) < lo).sum()), int((w.mean(1) > hi).sum())
    b = int((w.min(1) < lo).sum()), int((w.max(1) > hi).sum())
    n = len(ta)
    out = np.nanmean(x["null"][k], 0) * 100
    f = lambda c: f"{sum(c)} = {100 * sum(c) / n:.1f}%, {c[0]} down, {c[1]} up" + (f", p = {sw.chi2_equal(*c)[1]:.2f}" if sum(c) else "")
    return f"n = {n}, (a) mean {f(a)}; (b) any ms {f(b)}; (a) in shuffled trials {out[0]:.1f}% down, {out[1]:.1f}% up"
for k, v in T.items():
    if k[1] == 0 and k[0] not in ("R, trials aligned at the start of rest", "R, (b) events jittered", "R, shuffled events kept inside rest", "R, kept inside rest, rates at rest only"):    # these differ in the surrogates alone
        print(label(k))
        for x in v:
            print(f"    {x['event']}: " + (changes(x) if len(x["pairs"]) else "no pair qualifies"))
[... 218 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; grep -n "^def \|^class " entries/schwab-2020/schwab.py; grep -n -i "interspike\|ISI" paper/*.txt | cut -c1-900 | head -30
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 1,470p entries/schwab-2020/schwab.py
```

```
"""Loading and measures for Schwab et al. 2020 (doi:10.1371/journal.pbio.3000829) on DANDI:000947
and DRYAD:0cfxpnvxm.

Where the parameters come from
------------------------------
Unless a function says otherwise, every window, threshold and test is the one the claims file gives
(claims/schwab-2020.yaml, its header "UNITS" and "DETECTION" and each criterion), which cites the
Methods or the deposited MATLAB scripts. Taken from elsewhere, or assumed:

- Units over several files. The deposit names a unit recorded in several files "A/B" (field `fname`);
  its trials are pooled over those files, as its rows of `evt_spkt` show.
- Sort code. Two units of Isis have different sort codes in RespSDFIncr and RespISIIncr; the one of
  RespISIIncr is used, as it leaves no two records with the same file, channel and code.
- Smoothing kernel cut at 5 SDs (a standard choice). Spikes and intervals are taken from the whole spike train, so
  the functions have no edges at -1500 and +1000 ms. For the ISI function this is an assumption that changes some
  outcomes, as the deposit's ISI functions seem made from the spikes in the window only (`peri`, window=True).
- Trend of the control period: over the 700 ms before the median cue, as the Methods and the claims file say. The
  deposit's stored fits run from -1500 ms to the cue (`detect`, fit='all'), which changes some outcomes too.
- Return to the home key: the `return_stop_time` column where a session has it. The 87 sessions of
  Gaia without it use the start of the next trial, which the animal starts from the home key
[... 450 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml
c=yaml.safe_load(open('claims/schwab-2020.yaml'))
print(c.keys())
for x in c['claims']:
    if x['id'] in('fig5-vla-decrease-after-gpi-bursts','ccf-sensitivity','figs12-gpi-gpi-synchrony-low','table1-ap-width'):
        print(yaml.dump(x,width=150))
E
sed -n 1,140p claims/schwab-2020.yaml; grep -n -i "shuffl\|jitter" paper/*.txt | cut -c1-1500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls executed/schwab-2020/.venv/bin | head -5; ls /tmp/dryad/0cfxpnvxm/79104 | head -40
cat > $TMPDIR/isi.py <<'E'
import sys; sys.path.insert(0,'entries/schwab-2020')
import numpy as np, schwab as sw
L=sw.load_list()
rng=np.random.default_rng(0)
idx=[i for i in range(len(L['area']))]
idx=list(rng.choice(idx,60,replace=False))
r=L['rasters'][idx[0]][0]; print(r.shape, np.nanmin(r),np.nanmax(r), r[0][:10], L['isi'][idx[0],0][:3])
P=0
x=np.arange(1,2502)
K=sw.KERNEL
def sm(y,mode):
    if mode=='zero': return np.convolve(y,K,'same')
    if mode=='norm': return np.convolve(y,K,'same')/np.convolve(np.ones_like(y),K,'same')
    if mode=='edge': return np.convolve(np.pad(y,125,'edge'),K,'valid')
def fn(ras,how):
    m=[]
    for tr in ras:
        s=tr[np.isfinite(tr)]
        v=np.full(2501,np.nan)
        if len(s)>1:
            d=np.diff(s); j=np.searchsorted(s,x,side='right')
            ok=(j>0)&(j<len(s)); v[ok]=d[j[ok]-1]
            if how in('ext',): v[j==0]=d[0]; v[j>=len(s)]=d[-1]
            if how=='zero': v[~ok]=0
            if how=='edgeint':
                v[j==0]=s[0]-0; v[j>=len(s)]=2501-s[-1]
            if how=='interp': v=np.interp(x,(s[1:]),d)
            if how=='interpmid': v=np.interp(x,(s[1:]+s[:-1])/2,d)
            if how=='interp0': v=np.interp(x,s[:-1],d)
        elif how in('edgeint',) : v[:]=2501
        elif how=='zero': v[:]=0
        m.append(v)
    y=np.nanmean(m,0)
    if np.isnan(y).any():
        g=np.isfinite(y)
        if g.sum()<10: return y
        y=np.interp(x,x[g],y[g])
    return y
for area in('VLa','GPi'):
  for how in('nan','ext','zero','edgeint','interp','interpmid','interp0'):
    for mode in('zero','edge','norm'):
      rs=[];ratio=[];err=[]
      for i in idx:
        if L['area'][i]!=area: continue
        for d in(0,1):
            y=sm(fn(L['rasters'][i][d],how),mode); z=L['isi'][i,d]
            rs.append(np.corrcoef(y,z)[0,1]); ratio.append(np.median(y/z)); err.append(np.median(abs(y/z-1)))
      print(area,how,mode,'r med %.4f  min %.3f ratio %.4f err %.5f'%(np.nanmedian(rs),np.nanmin(rs),np.nanmedian(ratio),np.nanmedian(err)))
i=[k for k in idx if L['area'][k]=='VLa'][0]
r=L['rasters'][i][0]; c=np.zeros(2501)
q=r[np.isfinite(r)]; print('raster range',q.min(),q.max(), 'integer',np.allclose(q,q.round()))
np.add.at(c,np.clip(np.round(q).astype(int)-1,0,2500),1)
for mode in('zero','edge','norm'):
    y=sm(c/len(r)*1000,mode); z=L['sdf'][i,0]; print('sdf',mode,np.corrcoef(y,z)[0,1],(y/z)[[0,50,125,1000,2400,2500]].round(3))
print('isi head',L['isi'][i,0][[0,1,2,50,100,200,1000,2300,2400,2500]].round(2))
E
date; time executed/schwab-2020/.venv/bin/python $TMPDIR/isi.py
```

```
activate
activate.bat
activate.csh
activate.fish
activate.nu
Data_Fig4_S10.mat
Data_Fig5.mat
Data_Fig6.mat
Data_S11.mat
Data_S12.mat
Data_S13.mat
Data_S14.mat
Data_S4.mat
Data_S5.mat
Data_S7.mat
Decreases.mat
Fig2_3_S8_S9.m
Fig4_S10to13.m
Fig5_S14.m
Fig6.m
[... 76 more lines not kept]
```

**Agent**

The data fit an edge-normalised kernel, which our variant doesn't use. I'll look at how the stored functions behave at the edges.

**Agent calls Bash**

```bash
cat > $TMPDIR/isi2.py <<'E'
import sys; sys.path.insert(0,'entries/schwab-2020'); sys.path.insert(0,sys.argv[1] if len(sys.argv)>1 else '.')
import warnings; warnings.filterwarnings('ignore')
import numpy as np, schwab as sw
L=sw.load_list()
va=[i for i in range(len(L['area'])) if L['area'][i]=='VLa']
va=sorted(va,key=lambda i:L['n'][i].min())[:4]+va[40:43]
x=np.arange(1,2502);K=sw.KERNEL
def nz(y):
    g=np.isfinite(y); a=np.convolve(np.where(g,y,0),K,'same'); b=np.convolve(g*1.,K,'same')
    return np.where(b>1e-12,a/b,np.nan)
def tri(s,how='nan'):
    v=np.full(2501,np.nan)
    if len(s)>1:
        d=np.diff(s);j=np.searchsorted(s,x,side='right');ok=(j>0)&(j<len(s));v[ok]=d[j[ok]-1]
        if how=='ext': v[j==0]=d[0]; v[j>=len(s)]=d[-1]
    return v
for i in va:
    ras=L['rasters'][i][0]; z=L['isi'][i,0]
    T=[r[np.isfinite(r)] for r in ras]
    A=np.array([tri(s) for s in T]); E=np.array([tri(s,'ext') for s in T])
    V={'mean then norm':nz(np.nanmean(A,0)),'smooth each, nanmean':np.nanmean([nz(a) for a in A],0),
       'smooth each masked':np.nanmean([np.where(np.isfinite(a),nz(a),np.nan) for a in A],0),
       'ext each norm':np.nanmean([nz(a) for a in E],0),
       'sum/sum':np.convolve(np.nansum(A,0),K,'same')/np.convolve(np.isfinite(A).sum(0),K,'same')}
    print(L['fname'][i],L['ch'][i],'trials',len(T),'first spikes',sorted([s[0] if len(s) else -1 for s in T])[:5],'last',sorted([s[-1] if len(s) else -1 for s in T])[-3:])
    dz=np.diff(z); print('  constant head',np.argmax(dz!=0),'tail',np.argmax(dz[::-1]!=0),'min/max',z.min().round(2),z.max().round(2))
    at=[0,100,300,600,1000,1500,2000,2300,2400,2500]
    print('  stored',z[at].round(1))
    for k,y in V.items(): print('  %-22s'%k,y[at].round(1),'r %.4f'%np.corrcoef(y,z)[0,1],'err med %.4f'%np.median(abs(y/z-1)))
E
executed/schwab-2020/.venv/bin/python $TMPDIR/isi2.py
```

```
G_140511_3 1 trials 18 first spikes [np.float64(6.0), np.float64(7.0), np.float64(7.0), np.float64(11.0), np.float64(13.0)] last [np.float64(2496.0), np.float64(2497.0), np.float64(2500.0)]
  constant head 0 tail 0 min/max 35.0 128.85
  stored [ 70.5  75.8  90.2 124.5 108.4  47.3  53.1  58.2  56.7  61.9]
  mean then norm         [ 48.8  74.7  90.7 124.6 108.2  47.3  53.2  58.2  55.8  42.3] r 0.9946 err med 0.0019
  smooth each, nanmean   [ 57.2  70.5  90.7 124.6 108.2  47.3  53.2  58.2  56.   38.9] r 0.9949 err med 0.0018
  smooth each masked     [  nan  76.2  90.7 124.6 108.2  47.3  53.2  58.2  56.    nan] r nan err med nan
  ext each norm          [ 51.3  68.5  90.7 124.6 108.2  47.3  53.2  58.2  54.1  36.3] r 0.9918 err med 0.0019
  sum/sum                [ 51.6  75.4  90.7 124.6 108.2  47.3  53.2  58.2  55.8  46.4] r 0.9959 err med 0.0019
G_140511_3 2 trials 18 first spikes [np.float64(12.0), np.float64(13.0), np.float64(14.0), np.float64(23.0), np.float64(27.0)] last [np.float64(2499.0), np.float64(2499.0), np.float64(2500.0)]
  constant head 0 tail 0 min/max 39.53 238.72
  stored [129.6 133.5 137.2 171.2 164.2 213.5  94.5  67.6  49.9  72.2]
  mean then norm         [ 45.3 129.3 137.2 171.3 163.5 213.5  94.4  67.7  49.5  23.6] r 0.9845 err med 0.0018
  smooth each, nanmean   [ 75.1 108.  137.2 171.3 163.5 213.5  94.4  67.7  49.5  25.3] r 0.9872 err med 0.0019
  smooth each masked     [  nan 133.5 137.2 171.3 163.5 213.5  94.4  67.7  49.5   nan] r nan err med nan
  ext each norm          [ 67.  107.7 137.2 171.3 163.5 213.5  94.4  67.7  49.5  24.7] r 0.9850 err med 0.0019
  sum/sum                [ 56.8 130.  137.2 171.3 163.5 213.5  94.4  67.7  49.5  23.4] r 0.9894 err med 0.0018
G_140511_5 1 trials 17 first spikes [np.float64(1.0), np.float64(3.0), np.float64(3.0), np.float64(5.0), np.float64(6.0)] last [np.float64(2491.0), np.float64(2497.0), np.float64(2498.0)]
  constant head 0 tail 0 min/max 44.76 119.05
  stored [ 79.4  93.4 100.3 101.8 110.5  47.7  54.2 
[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/isi3.py <<'E'
import sys; sys.path.insert(0,'entries/schwab-2020')
import warnings; warnings.filterwarnings('ignore')
import numpy as np, schwab as sw, pickle, os
def main():
    L=sw.load_list(); S=sw.load_dandi(); R=sw.records(L,S,sw.link(L,S))
    K=sw.KERNEL
    def tri(s,m0,m1,lo,hi,how):
        # s: spikes rel. ms ; grid m0..m1 ; spikes used lo..hi
        x=np.arange(m0,m1+1); s=s[(s>=lo)&(s<=hi)]; v=np.full(len(x),np.nan)
        if len(s)>1:
            d=np.diff(s);j=np.searchsorted(s,x,side='right');ok=(j>0)&(j<len(s));v[ok]=d[j[ok]-1]
            if how=='ext': v[j==0]=d[0]; v[j>=len(s)]=d[-1]
        return v
    def nz(y):
        g=np.isfinite(y); return np.convolve(np.where(g,y,0),K,'same')/np.convolve(g*1.,K,'same')
    T=[]
    for r in R:
        if r['area']!='VLa': continue
        for d in (0,1):
            on=[(st,o) for f,st in zip(r['files'],r['spikes']) for t in [S[f]['trials']] for o in t[t.valid&(t.d==d)].movement_start_time]
            if len(on)==L['n'][r['index'],d]: T.append((r['index'],d,[ (st[np.searchsorted(st,o-12):np.searchsorted(st,o+12)]-o)*1000 for st,o in on]))
    print(len(T),'VLa unit-directions with equal trials')
    T=T[::3]
    at=[0,25,50,100,150,250,400,1000,2000,2250,2350,2400,2450,2475,2500]
    res={}
    def score(name,f):
        q=[];rr=[]
        for i,d,tr in T:
            y=f(tr); z=L['isi'][i,d]; q.append(y[at]/z[at]); rr.append(np.corrcoef(y,z)[0,1])
        print('%-44s r med %.4f p10 %.4f | '%(name,np.nanmedian(rr),np.nanpercentile(rr,10)),np.nanmedian(q,0).round(3),flush=True)
    for a,b in((0,0),(50,50),(100,100),(200,200),(300,300),(500,500),(1000,1000),(9000,9000)):
        for how in('nan','ext'):
            score(f'spikes +{a}, cut then norm, {how}',lambda tr:nz(np.nanmean([tri(s,-1500,1000,-1500-a,1000+b,how) for s in tr],0)))
        g=min(a,200)
        if g: score(f'spikes +{a}, grid wide then cut',lambda tr:nz(np.nanmean([tri(s,-1500-g,1000+g,-1500-a,1000+b,'nan') for s in tr],0))[g:-g])
    # sdf
    q1=[];q2=[]
    for i,d,tr in T:
        c=np.zeros(2901)
        for s in tr:
            k=np.round(s).astype(int)+1700; np.add.at(c,k[(k>=0)&(k<2901)],1)
        w=np.convolve(c,K,'same')[200:-200]/len(tr)*1000; n=nz(c[200:-200])/len(tr)*1000; z=L['sdf'][i,d]
        q1.append(abs(w[at]-z[at]));q2.append(abs(n[at]-z[at]))
    print('sdf abs err whole',np.median(q1,0).round(3)); print('sdf abs err norm ',np.median(q2,0).round(3))
if __name__=='__main__': main()
E
executed/schwab-2020/.venv/bin/python $TMPDIR/isi3.py
```

```
238 VLa unit-directions with equal trials
spikes +0, cut then norm, nan                r med 0.9712 p10 0.8880 |  [0.554 0.643 0.75  0.928 0.984 1.    1.002 1.002 1.    0.997 0.958 0.879
 0.688 0.599 0.512]
spikes +0, cut then norm, ext                r med 0.9686 p10 0.8541 |  [0.629 0.66  0.743 0.843 0.891 0.961 0.993 1.    0.999 0.983 0.915 0.816
 0.652 0.563 0.528]
spikes +50, cut then norm, nan               r med 0.9811 p10 0.9075 |  [0.772 0.832 0.929 1.022 1.024 1.019 1.016 1.002 1.    1.001 0.984 0.946
 0.814 0.727 0.654]
spikes +50, cut then norm, ext               r med 0.9764 p10 0.8653 |  [0.733 0.747 0.831 0.929 0.966 0.998 0.999 1.    0.999 0.996 0.966 0.885
 0.734 0.633 0.594]
spikes +50, grid wide then cut               r med 0.9788 p10 0.9013 |  [0.686 0.816 0.925 1.022 1.024 1.019 1.016 1.002 1.    1.001 0.984 0.946
 0.808 0.698 0.599]
spikes +100, cut then norm, nan              r med 0.9744 p10 0.9116 |  [0.913 0.96  1.028 1.07  1.074 1.046 1.043 1.003 1.001 1.002 1.003 1.001
 0.913 0.826 0.759]
spikes +100, cut then norm, ext              r med 0.9758 p10 0.8606 |  [0.822 0.86  0.924 1.02  1.001 1.001 1.    1.    1.    1.001 0.998 0.951
 0.8   0.739 0.681]
spikes +100, grid wide then cut              r med 0.9760 p10 0.9106 |  [0.88  0.936 1.028 1.07  1.074 1.046 1.043 1.003 1.001 1.002 1.003 1.001
 0.91  0.803 0.725]
spikes +200, cut then norm, nan              r med 0.9602 p10 0.8838 |  [1.072 1.118 1.169 1.172 1.152 1.116 1.067 1.003 1.002 1.004 1.028 1.04
 0.985 0.902 0.856]
spikes +200, cut then norm, ext              r med 0.9632 p10 0.8759 |  [0.97  1.016 1.073 1.097 1.083 1.051 1.013 1.001 1.001 1.002 1.007 1.002
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edge.py <<'E'
import sys; sys.path.insert(0,'entries/schwab-2020')
import warnings; warnings.filterwarnings('ignore')
import numpy as np, schwab as sw
what=sys.argv[1]
L=sw.load_list(); K=sw.KERNEL; x=np.arange(0,2501)
va=[i for i in range(len(L['area'])) if L['area'][i]=='VLa'][::4]
at=[0,10,25,50,75,100,150,300,1250,2350,2400,2425,2450,2475,2490,2500]
def nz(y):
    g=np.isfinite(y); a=np.convolve(np.where(g,y,0),K,'same'); b=np.convolve(g*1.,K,'same'); return np.where(b>1e-9,a/b,np.nan)
def pad(y,mode,**k): return np.convolve(np.pad(y,125,mode,**k),K,'valid')
def fill(y,how='near'):
    g=np.isfinite(y); return np.interp(x,x[g],y[g])
def tri(s,how='nan'):
    v=np.full(2501,np.nan)
    if len(s)>1:
        d=np.diff(s);j=np.searchsorted(s,x,side='right');ok=(j>0)&(j<len(s));v[ok]=d[j[ok]-1]
        if how=='ext': v[j==0]=d[0]; v[j>=len(s)]=d[-1]
        if how=='lin': v=np.interp(x,s[1:],d)
    return v
def reflect_trial(v):
    g=np.flatnonzero(np.isfinite(v))
    if len(g)<130: return nz(v)
    a,b=g[0],g[-1]+1; o=np.full(2501,np.nan); o[a:b]=pad(v[a:b],'symmetric'); return o
def report(name,F,key):
    q=[];e=[];rr=[]
    for i,d,T in D:
        y=F(T); z=L[key][i,d]; q.append(y[at]/z[at]); e.append(abs(y[at]/z[at]-1)); g=np.isfinite(y); rr.append(np.corrcoef(y[g],z[g])[0,1])
    print('%-26s r %.4f'%(name,np.nanmedian(rr)),'ratio',np.nanmedian(q,0).round(2),'err',np.nanmedian(e,0).round(3),flush=True)
D=[(i,d,[r[np.isfinite(r)] for r in L['rasters'][i][d]]) for i in va for d in(0,1)]
if what=='sdf':
    def cnt(T,sh=0):
        c=np.zeros(2501); 
        for s in T: np.add.at(c,np.clip(np.round(s).astype(int)-sh,0,2500),1)
        return c/len(T)*1000
    for sh in(0,1):
        report(f'norm sh{sh}',lambda T:nz(cnt(T,sh)),'sdf')
        for m in('symmetric','reflect','edge'): report(f'{m} sh{sh}',lambda T:pad(cnt(T,sh),m),'sdf')
        for n in(25,125,250): report(f'mean of {n} sh{sh}',lambda T:pad(cnt(T,sh),'mean',stat_length=n),'sdf')
else:
    raw=lambda T,h='nan':np.nanmean([tri(s,h) for s in T],0)
    report('norm',lambda T:nz(raw(T)),'isi')
    report('symmetric',lambda T:pad(fill(raw(T)),'symmetric'),'isi')
    report('reflect',lambda T:pad(fill(raw(T)),'reflect'),'isi')
    report('mean of 125',lambda T:pad(fill(raw(T)),'mean',stat_length=125),'isi')
    report('mean of 250',lambda T:pad(fill(raw(T)),'mean',stat_length=250),'isi')
    report('per trial symmetric',lambda T:np.nanmean([reflect_trial(tri(s)) for s in T],0),'isi')
    report('per trial lin edge',lambda T:pad(raw(T,'lin'),'edge'),'isi')
    report('per trial norm, mean',lambda T:np.nanmean([nz(tri(s)) for s in T],0),'isi')
    report('odd reflect',lambda T:pad(fill(raw(T)),'reflect',reflect_type='odd'),'isi')
    def full(T):
        o=[]
        for s in T:
            v=tri(s); o.append(np.convolve(v,K,'same'))   # nan wherever the kernel meets a gap
        return np.nanmean(o,0)
    report('per trial, whole kernel',full,'isi')
E
P=executed/schwab-2020/.venv/bin/python
(timeout 100 $P $TMPDIR/edge.py sdf > $TMPDIR/e1 2>&1 & timeout 100 $P $TMPDIR/edge.py isi > $TMPDIR/e2 2>&1 & wait); cat $TMPDIR/e1 $TMPDIR/e2; grep -n -i "smooth\|kernel\|sdf" /tmp/dryad/0cfxpnvxm/79104/FigS5.m | head -20
```

**Agent calls Bash**

```bash
grep -o -i ".\{500\}25 ms.\{900\}" paper/10.1371-journal.pbio.3000829.txt | head -3; grep -o -i "calculated as described above.\{400\}\|.\{600\}as described above.\{300\}" paper/10.1371-journal.pbio.3000829.txt | head -4; python3 - <<'E'
import json
s=json.load(open('executed/schwab-2020/.clean-run.json')); print(str(s)[:800])
E
sed -n 1,40p tools/entry.py; python3 -c "
import json;d=json.load(open('entries/schwab-2020/pairs.ipynb'))
for i in (15,16,39,40,41): print(i,''.join(d['cells'][i]['source'])[:1500])"
```

```
norm sh0                   r 1.0000 ratio [0.98 1.   1.   1.   1.   1.   1.   1.   1.   1.   1.   1.   1.   1.
 1.   0.98] err [0.016 0.016 0.014 0.004 0.    0.    0.    0.    0.    0.    0.    0.
 0.003 0.015 0.014 0.016]
symmetric sh0              r 1.0000 ratio [0.99 0.99 0.99 1.   1.   1.   1.   1.   1.   1.   1.   1.   1.   0.99
 0.99 0.98] err [0.016 0.015 0.009 0.002 0.    0.    0.    0.    0.    0.    0.    0.
 0.002 0.009 0.015 0.016]
reflect sh0                r 1.0000 ratio [1. 1. 1. 1. 1. 1. 1. 1. 1. 1. 1. 1. 1. 1. 1. 1.] err [0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0.]
edge sh0                   r 0.9935 ratio [0.5  0.67 0.86 0.98 1.   1.   1.   1.   1.   1.   1.   1.   0.98 0.86
 0.67 0.5 ] err [0.5   0.338 0.152 0.021 0.001 0.    0.    0.    0.    0.    0.    0.001
 0.019 0.147 0.335 0.5  ]
mean of 25 sh0             r 0.9999 ratio [0.99 0.99 0.99 1.   1.   1.   1.   1.   1.   1.   1.   1.   1.   1.
 0.99 0.99] err [0.045 0.025 0.012 0.002 0.    0.    0.    0.    0.    0.    0.    0.
 0.002 0.009 0.019 0.037]
mean of 125 sh0            r 0.9998 ratio [1.   1.   1.   1.   1.   1.   1.   1.   1.   1.   1.   1.   1.   1.01
 1.   1.  ] err [0.042 0.038 0.022 0.004 0.    0.    0.    0.    0.    0.    0.    0.
 0.003 0.019 0.036 0.051]
mean of 250 sh0            r 0.9998 ratio [1.   1.   1.   1.   1.   1.   1.   1.   1.   1.   1.   1.   1.   1.01
 1.03 1.04] err [0.043 0.034 0.02  0.003 0.    0.    0.    0.    0.    0.    0.    0.
 0.004 0.024 0.047 0.068]
norm sh1                   r 0.9998 ratio [1.02 1.02 1.01 1.   1.   1.   1.   1.   1.   1.   1.   1.   1.   0.99
[... 70 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/fill.py <<'E'
import sys; sys.path.insert(0,'entries/schwab-2020')
import warnings; warnings.filterwarnings('ignore')
import numpy as np, schwab as sw
L=sw.load_list(); K=sw.KERNEL; x=np.arange(0,2501)
va=[i for i in range(len(L['area'])) if L['area'][i]=='VLa'][::4]
at=[0,25,50,100,150,300,600,1250,2000,2350,2400,2450,2475,2500]
R=lambda y:np.convolve(np.pad(y,125,'reflect'),K,'valid')
def tri(s,side='right',how='nan',gm=None):
    v=np.full(2501,np.nan)
    if len(s)<2:
        if how in('gap','gap1'): v[:]=2500
        if how=='unit': v[:]=gm
        if how=='zero': v[:]=0
        return v
    d=np.diff(s);j=np.searchsorted(s,x,side=side);b=j==0;e=j>=len(s);ok=~b&~e;v[ok]=d[j[ok]-1]
    f={'nan':(np.nan,)*2,'ext':(d[0],d[-1]),'mean':(d.mean(),)*2,'median':(np.median(d),)*2,'gap':(s[0],2500-s[-1]),'gap2':(2*s[0],2*(2500-s[-1])),
       'maxgap':(max(d[0],s[0]),max(d[-1],2500-s[-1])),'maxgapmean':(max(d.mean(),s[0]),max(d.mean(),2500-s[-1])),
       'tmean':(np.nanmean(v),)*2,'unit':(gm,gm),'zero':(0,0),'max':(d.max(),)*2}[how]
    v[b],v[e]=f
    if how=='gap' : pass
    return v
def raw(T,side,how):
    gm=np.mean(np.concatenate([np.diff(s) for s in T]))
    V=np.array([tri(s,side,how,gm) for s in T]); y=np.nanmean(V,0); g=np.isfinite(y); return np.interp(x,x[g],y[g])
D=[(i,d,[r[np.isfinite(r)] for r in L['rasters'][i][d]]) for i in va for d in(0,1)]
D=[q for q in D if sum(len(s) for s in q[2])>len(q[2])*3]
for side in('right','left'):
  for how in('nan','ext','mean','median','gap','gap2','maxgap','maxgapmean','tmean','unit','zero','max'):
    q=[];e=[];rr=[]
    for i,d,T in D:
        y=R(raw(T,side,how)); z=L['isi'][i,d]; q.append(y[at]/z[at]); e.append(abs(y[at]/z[at]-1)); rr.append(np.corrcoef(y,z)[0,1])
    print('%-6s%-11s r %.5f'%(side,how,np.nanmedian(rr)),'ratio',np.nanmedian(q,0).round(2),'err',np.nanmedian(e,0).round(3),flush=True)
# one unit in full, with few trials
i,d,T=min(D,key=lambda q:len(q[2])); z=L['isi'][i,d]
print(L['fname'][i],L['ch'][i],d,len(T)); 
for s in T: print('  first',s[:4],'last',s[-4:])
print('stored',z[[0,10,20,30,50,75,100,125,150,200,250,300]].round(1)); print('nan   ',R(raw(T,'right','nan'))[[0,10,20,30,50,75,100,125,150,200,250,300]].round(1)); print('tail stored',z[[2200,2300,2350,2400,2450,2500]].round(1),'nan',R(raw(T,'right','nan'))[[2200,2300,2350,2400,2450,2500]].round(1))
E
time timeout 120 executed/schwab-2020/.venv/bin/python $TMPDIR/fill.py
```

```
right nan         r 0.96739 ratio [0.57 0.63 0.76 0.93 0.98 1.   1.   1.   1.   0.96 0.89 0.74 0.64 0.58] err [0.459 0.399 0.264 0.114 0.045 0.019 0.014 0.    0.006 0.069 0.143 0.259
 0.388 0.478]
right ext         r 0.96952 ratio [0.72 0.76 0.82 0.9  0.94 0.98 1.   1.   1.   0.89 0.82 0.69 0.63 0.59] err [0.284 0.242 0.183 0.104 0.068 0.033 0.015 0.    0.012 0.105 0.185 0.306
 0.367 0.414]
right mean        r 0.95617 ratio [0.55 0.58 0.63 0.76 0.83 0.95 0.99 1.   1.   0.85 0.75 0.63 0.57 0.53] err [0.454 0.424 0.374 0.245 0.171 0.07  0.017 0.    0.009 0.153 0.248 0.368
 0.431 0.466]
right median      r 0.93139 ratio [0.41 0.44 0.5  0.67 0.77 0.92 0.98 1.   0.99 0.79 0.67 0.5  0.43 0.4 ] err [0.591 0.561 0.497 0.328 0.235 0.082 0.023 0.    0.012 0.212 0.327 0.502
 0.57  0.6  ]
right gap         r 0.95197 ratio [0.92 1.   1.12 1.21 1.21 1.17 1.11 1.   1.04 1.09 1.09 0.98 0.83 0.78] err [0.275 0.255 0.238 0.223 0.205 0.17  0.106 0.    0.039 0.093 0.125 0.166
 0.251 0.322]
right gap2        r 0.84891 ratio [1.71 1.74 1.81 1.83 1.75 1.48 1.22 1.   1.1  1.41 1.45 1.44 1.36 1.31] err [0.71  0.744 0.809 0.827 0.753 0.483 0.222 0.    0.098 0.409 0.454 0.44
 0.368 0.364]
right maxgap      r 0.94804 ratio [1.16 1.2  1.26 1.26 1.25 1.19 1.09 1.   1.04 1.08 1.1  1.03 0.94 0.9 ] err [0.27  0.3   0.28  0.262 0.248 0.194 0.092 0.    0.039 0.107 0.137 0.163
 0.214 0.251]
right maxgapmean  r 0.96314 ratio [1.01 1.06 1.13 1.22 1.21 1.17 1.09 1.   1.04 1.08 1.06 0.98 0.89 0.84] err [0.218 0.188 0.201 0.231 0.205 0.17  0.092 0.    0.039 0.092 0.116 0.144
 0.196 0.221]
right tmean       r 0.99797 ratio [1.02 1.02 1.01 1.01 1.   1.   1.   1.   1.   1.   1.01 1.01 1.01 1.01] err [0.039 0.042 0.043 0.039 0.031 0.018 0.012 0.    0.006 0.035 0.034 0.034
 0.035 0.033]
right unit        r 0.94739 ratio [0.47 0.49 0.55 0.69 0.79 0.92 0.98 1.   0.99 0.82 0.7  0.56 0.49 0.47] err [0.53  0.512 0.454 0.308 0.212 0.077 0.019 0.    0.013 0.175 0.3   0.437
 0.507 0.53 ]
[... 55 more lines not kept]
```

**Agent**

Filling each trial's gaps with its own mean level gets median r from 0.967 to 0.998, which is nearly there. One more pass on close relatives of that rule.

**Agent calls Bash**

```bash
cat > $TMPDIR/fill2.py <<'E'
import sys; sys.path.insert(0,'entries/schwab-2020')
import warnings; warnings.filterwarnings('ignore')
import numpy as np, schwab as sw
L=sw.load_list(); K=sw.KERNEL; x=np.arange(0,2501)
va=[i for i in range(len(L['area'])) if L['area'][i]=='VLa'][::4]
at=[0,25,50,100,150,300,600,1250,2000,2350,2400,2450,2475,2500]
R=lambda y:np.convolve(np.pad(y,125,'reflect'),K,'valid')
def tri(s):
    v=np.full(2501,np.nan)
    if len(s)>1:
        d=np.diff(s);j=np.searchsorted(s,x,side='right');ok=(j>0)&(j<len(s));v[ok]=d[j[ok]-1]
    return v
def raw(T,how):
    V=np.array([tri(s) for s in T]); g=np.isfinite(V)
    if how=='tmean': F=np.nanmean(V,1)[:,None]
    if how=='all mean': F=np.nanmean(V)
    if how=='mean of trial means': F=np.nanmean(np.nanmean(V,1))
    if how=='mean of trace': F=np.nanmean(np.nanmean(V,0))
    if how=='tmean, empty=all': F=np.nanmean(V,1)[:,None]; F=np.where(np.isfinite(F),F,np.nanmean(V))
    if how=='tmean, empty=2501': F=np.nanmean(V,1)[:,None]; F=np.where(np.isfinite(F),F,2501)
    if how=='tmean, empty=0': F=np.nan_to_num(np.nanmean(V,1)[:,None])
    if how=='tmedian': F=np.nanmedian(V,1)[:,None]
    if how=='half means': 
        a=np.nanmean(V[:,:1250],1)[:,None];b=np.nanmean(V[:,1250:],1)[:,None]; F=np.where(x<1250,a,b)
    if how=='pre/post 1500':
        a=np.nanmean(V[:,:1500],1)[:,None];b=np.nanmean(V[:,1500:],1)[:,None]; F=np.where(x<1500,a,b)
    if how=='first/last 500':
        a=np.nanmean(V[:,:500],1)[:,None];b=np.nanmean(V[:,2000:],1)[:,None]; F=np.where(x<1250,a,b)
    if how=='zero-incl mean': F=np.nansum(V,1)[:,None]/2501
    y=np.nanmean(np.where(g,V,F),0); q=np.isfinite(y); return np.interp(x,x[q],y[q])
D=[(i,d,[r[np.isfinite(r)] for r in L['rasters'][i][d]]) for i in va for d in(0,1)]
D=[q for q in D if sum(len(s) for s in q[2])>len(q[2])*3]
for how in('tmean','all mean','mean of trial means','mean of trace','tmean, empty=all','tmean, empty=2501','tmean, empty=0','tmedian','half means','pre/post 1500','first/last 500','zero-incl mean'):
    q=[];e=[];rr=[]
    for i,d,T in D:
        y=R(raw(T,how)); z=L['isi'][i,d]; q.append(y[at]/z[at]); e.append(abs(y[at]/z[at]-1)); rr.append(np.corrcoef(y,z)[0,1])
    print('%-22s r %.5f p10 %.5f'%(how,np.nanmedian(rr),np.nanpercentile(rr,10)),'ratio',np.nanmedian(q,0).round(3),'err',np.nanmedian(e,0).round(3),flush=True)
# implied average fill: the trace is linear in it, so regress stored on (known part, share of trials filled)
for i,d,T in sorted(D,key=lambda q:len(q[2]))[:8]:
    V=np.array([tri(s) for s in T]); g=np.isfinite(V)
    base=R(np.nansum(V,0)/len(T)); z=L['isi'][i,d]-base; sh=R((~g).mean(0))
    a,b=slice(0,400),slice(2100,2501); f=lambda s:(z[s]@sh[s])/(sh[s]@sh[s])
    tm=np.nanmean(V,1); w=lambda s:np.nansum((~g)[:,s].sum(1)*tm)/(~g)[:,s].sum()
    print(L['fname'][i],L['ch'][i],d,'n',len(T),'empty',int((~g).all(1).sum()),'implied fill start %.1f end %.1f'%(f(a),f(b)),'| trial-mean weighted %.1f %.1f'%(w(a),w(b)),'all %.1f trace %.1f'%(np.nanmean(V),np.nanmean(np.nanmean(V,0))),'resid %.2f %.2f'%(abs(z[a]-f(a)*sh[a]).max(),abs(z[b]-f(b)*sh[b]).max()))
E
timeout 120 executed/schwab-2020/.venv/bin/python $TMPDIR/fill2.py
```

```
tmean                  r 0.99797 p10 0.96493 ratio [1.017 1.017 1.015 1.006 1.002 1.    1.    1.    1.    1.005 1.007 1.01
 1.011 1.013] err [0.039 0.042 0.043 0.039 0.031 0.018 0.012 0.    0.006 0.035 0.034 0.034
 0.035 0.033]
all mean               r 0.99985 p10 0.99031 ratio [1.011 1.012 1.011 1.007 1.004 1.001 1.    1.    1.    1.004 1.006 1.009
 1.01  1.009] err [0.018 0.018 0.014 0.01  0.008 0.004 0.001 0.    0.001 0.008 0.01  0.013
 0.015 0.015]
mean of trial means    r 0.99976 p10 0.97730 ratio [1.006 1.007 1.005 1.002 1.001 1.    1.    1.    1.    1.001 1.001 1.004
 1.005 1.004] err [0.023 0.022 0.018 0.012 0.01  0.005 0.002 0.    0.001 0.01  0.013 0.018
 0.021 0.02 ]
mean of trace          r 1.00000 p10 0.99272 ratio [0.998 0.999 1.    1.    1.    1.    1.    1.    1.    1.    1.    1.
 0.999 0.998] err [0.003 0.001 0.    0.    0.    0.    0.    0.    0.    0.    0.    0.
 0.002 0.004]
tmean, empty=all       r 0.99797 p10 0.96493 ratio [1.018 1.017 1.015 1.008 1.006 1.    1.    1.    1.    1.005 1.007 1.011
 1.013 1.014] err [0.039 0.039 0.043 0.041 0.031 0.02  0.01  0.    0.006 0.039 0.036 0.035
 0.035 0.033]
tmean, empty=2501      r 0.99797 p10 0.96493 ratio [1.031 1.034 1.029 1.029 1.023 1.003 1.    1.    1.    1.013 1.022 1.024
 1.027 1.024] err [0.041 0.043 0.046 0.045 0.035 0.022 0.012 0.    0.006 0.04  0.039 0.037
 0.036 0.036]
tmean, empty=0         r 0.99797 p10 0.96493 ratio [1.006 1.009 1.009 1.002 1.    1.    1.    1.    1.    1.    1.    0.999
 1.001 0.996] err [0.041 0.041 0.043 0.041 0.033 0.02  0.012 0.    0.006 0.037 0.039 0.037
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/fill3.py <<'E'
import sys; sys.path.insert(0,'entries/schwab-2020')
import warnings; warnings.filterwarnings('ignore')
import numpy as np, schwab as sw
L=sw.load_list(); K=sw.KERNEL; x=np.arange(0,2501)
R=lambda y:np.convolve(np.pad(y,125,'reflect'),K,'valid')
def tri(s):
    v=np.full(2501,np.nan)
    if len(s)>1:
        d=np.diff(s);j=np.searchsorted(s,x,side='right');ok=(j>0)&(j<len(s));v[ok]=d[j[ok]-1]
    return v
out={k:[] for k in('keep','drop','dropF','sdf')}; em=[]; who=[]
for i in range(len(L['area'])):
    for d in(0,1):
        T=[r[np.isfinite(r)] for r in L['rasters'][i][d]]
        V=np.array([tri(s) for s in T]); g=np.isfinite(V); full=g.any(1)
        c=np.zeros(2501); [np.add.at(c,s.astype(int),1) for s in T]
        out['sdf'].append(np.max(abs(R(c/len(T)*1000)-L['sdf'][i,d])))
        z=L['isi'][i,d]; tr=np.nanmean(V,0); F=np.nanmean(tr); em.append((~full).sum()); who.append((L['fname'][i],L['ch'][i],L['area'][i],d,len(T)))
        fil=np.where(g,V,F)
        for k,y in(('keep',fil.mean(0)),('drop',fil[full].mean(0))): out[k].append(np.max(abs(R(y)/z-1)))
        q=tr.copy(); q[~np.isfinite(q)]=F; out['dropF'].append(np.max(abs(R(q)/z-1)))
em=np.array(em)
for k,v in out.items(): v=np.array(v); print(k,'max dev percentiles 50 75 90 95 99 100',np.nanpercentile(v,[50,75,90,95,99,100]).round(4),'| no empty',np.nanpercentile(v[em==0],[50,90,100]).round(4),'| with empty',np.nanpercentile(v[em>0],[50,90,100]).round(4),(em>0).sum())
v=np.array(out['keep']); o=np.argsort(-np.nan_to_num(v))[:12]; print([(who[k],em[k],v[k].round(3),np.array(out['drop'])[k].round(3)) for k in o])
v=np.array(out['sdf']); o=np.argsort(-v)[:6]; print([(who[k],v[k].round(2)) for k in o])
E
time timeout 170 executed/schwab-2020/.venv/bin/python $TMPDIR/fill3.py
```

```
keep max dev percentiles 50 75 90 95 99 100 [0.0065 0.0175 0.0898 0.1664 0.4176 1.2972] | no empty [0.0057 0.029  0.9766] | with empty [0.108  0.3083 1.2972] 100
drop max dev percentiles 50 75 90 95 99 100 [0.0066 0.0186 0.1041 0.2021 0.4898 1.3699] | no empty [0.0057 0.029  0.9766] | with empty [0.1339 0.4024 1.3699] 100
dropF max dev percentiles 50 75 90 95 99 100 [0.354  0.5636 0.7101 0.776  1.0869 2.5718] | no empty [0.3076 0.6497 1.9104] | with empty [0.6721 0.857  2.5718] 100
sdf max dev percentiles 50 75 90 95 99 100 [2.0000e-04 2.3910e-01 4.7770e-01 6.5650e-01 9.9730e-01 2.0944e+00] | no empty [3.0000e-04 5.0990e-01 2.0944e+00] | with empty [0.     0.1641 0.5585] 100
[(('I_160719_2', np.int64(5), np.str_('VLa'), 0, 53), np.int64(25), np.float64(1.297), np.float64(1.37)), (('I_160627_3', np.int64(12), np.str_('VLa'), 0, 52), np.int64(0), np.float64(0.977), np.float64(0.977)), (('I_160623_4', np.int64(3), np.str_('VLa'), 1, 34), np.int64(0), np.float64(0.676), np.float64(0.676)), (('I_160623_4', np.int64(3), np.str_('VLa'), 0, 34), np.int64(0), np.float64(0.657), np.float64(0.657)), (('I_160627_3', np.int64(12), np.str_('VLa'), 1, 54), np.int64(0), np.float64(0.562), np.float64(0.562)), (('I_160701_2', np.int64(11), np.str_('VLa'), 1, 64), np.int64(14), np.float64(0.562), np.float64(0.594)), (('I_160701_2', np.int64(11), np.str_('VLa'), 0, 63), np.int64(16), np.float64(0.459), np.float64(0.509)), (('I_160630_1', np.int64(11), np.str_('VLa'), 1, 51), np.int64(4), np.float64(0.446), np.float64(0.468)), (('I_160630_1', np.int64(11), np.str_('VLa'), 0, 50), np.int64(7), np.float64(0.413), np.float64(0.416)), (('I_160629_4', np.int64(9), np.str_('VLa'), 0, 80), np.int64(45), np.float64(0.368), np.float64(0.487)), (('I_160621_2', np.int64(4), np.str_('VLa'), 0, 67), np.int64(10), np.float64(0.363), np.float64(0.37)), (('I_160719_2', np.int64(5), np.str_('VLa'), 1, 53), np.int64(24), np.float64(0.361), np.float64(0.415))]
[(('G_140524_8', np.int64(4), np.str_('GPi'),
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 954,1085p entries/schwab-2020/schwab.py; grep -n "period_\|rest period\|rest segment" entries/schwab-2020/schwab.py | head; grep -o -i "Analysis of bursts and pauses.\{2600\}" paper/10.1371-journal.pbio.3000829.txt | tail -1
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/f5.py <<'E'
import sys; sys.path.insert(0,'entries/schwab-2020')
import warnings; warnings.filterwarnings('ignore')
import numpy as np, schwab as sw, time
def main():
    L=sw.load_list(); S=sw.load_dandi(); R=sw.records(L,S,sw.link(L,S))
    if sys.argv[1]=='q':
        from collections import Counter
        print(Counter(u['quality'] for s in S.values() for u in s['units']))
        for f,cs in(('G_140728_1',(1,2)),('I_170518_2',(40,43)),('I_170515_1',(20,21)),('I_170322_4',(11,12,13)),('I_170519_2',(10,11)),('I_160622_2',(28,))):
            print(f,[(u['ch'],u['sort'],u['quality'],u['site'],u['loc']) for u in S[f]['units'] if u['ch'] in cs])
        return
    P=sw.make_pairs(R); t=time.time()
    sw.triggered(R,S,P[:2],0,nsur=2)
    for k in range(5):
        for x in sw.triggered(R,S,P,sw.seed('fig5-vla-decrease-after-gpi-bursts',k),nsur=400,inside=True):
            a=x['ta'].mean(0); b,u,lo,hi=sw.first_below(a,x['sur']); m=(a-lo)[800:]
            print(k,x['event'],'below',b,'margin %.2f'%m.min(),'ms below',int((m<0).sum()),flush=True)
        print('t',time.time()-t,flush=True)
if __name__=='__main__': main()
E
P=executed/schwab-2020/.venv/bin/python
($P $TMPDIR/f5.py q > $TMPDIR/q.out 2>&1 & timeout 400 $P $TMPDIR/f5.py t > $TMPDIR/t.out 2>&1 & wait); cat $TMPDIR/q.out $TMPDIR/t.out
```

```
Counter({'excellent': 704, 'good': 333, 'F': 93, 'changed to excellent from good based on post-sorting quality': 31, 'changed to not single-unit from good based on post-sorting quality': 29, '': 21, 'not single-unit': 19, 'no quality': 7, 'M': 7, 'B -> F': 5, 'changed to good from excellent based on post-sorting quality': 5, 'changed to excellent from not single-unit based on post-sorting quality': 3, '?': 1})
G_140728_1 [(1, 'a', 'excellent', 'G-140728-ch1-40.06mm-a', 'GPi'), (2, 'a', 'excellent', 'G-140728-ch2-40mm-a', 'GPi')]
I_170518_2 [(40, 'a', 'good', 'I-170518-ch40-25.66mm-a', 'M1-S'), (43, 'a', 'good', 'I-170518-ch43-24.16mm-a', 'M1-S')]
I_170515_1 [(20, 'a', 'excellent', 'I-170515-ch20-20.4mm-a', 'M1-S'), (21, 'a', 'excellent', 'I-170515-ch21-20.55mm-a', 'M1-S')]
I_170322_4 [(11, 'a', 'good', 'I-170322-ch11-20.055mm-a', 'M1-G'), (12, 'a', 'excellent', 'I-170322-ch12-19.905mm-a', 'M1-G'), (12, 'b', 'excellent', 'I-170322-ch12-19.905mm-b', 'M1-G'), (13, 'a', 'good', 'I-170322-ch13-19.755mm-a', 'M1-G'), (13, 'b', 'good', 'I-170322-ch13-19.755mm-b', 'M1-G')]
I_170519_2 [(10, 'a', 'M', 'I-170519-ch10-23.38mm-a', 'M1-G'), (11, 'a', 'M', 'I-170519-ch11-23.23mm-a', 'M1-G')]
I_160622_2 [(28, 'a', 'F', 'I-160622-ch28-46.85mm-a', 'GPi'), (28, 'b', 'F', 'I-160622-ch28-46.85mm-b', 'GPi')]
0 burst onset below 782 margin -0.14 ms below 6
0 burst offset below None margin 1.20 ms below 0
0 pause onset below None margin 0.46 ms below 0
t 20.63746929168701
1 burst onset below 780 margin -0.13 ms below 9
1 burst offset below None margin 0.84 ms below 0
1 pause onset below None margin 0.06 ms below 0
t 40.32613945007324
2 burst onset below 779 margin -0.38 ms below 20
2 burst offset below None margin 0.94 ms below 0
2 pause onset below None margin 0.40 ms below 0
t 59.96429133415222
3 burst onset below 783 margin -0.12 ms below 9
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/ed1.py <<'E'
p='entries/schwab-2020/schwab.py'; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
rep("""  the functions have no edges at -1500 and +1000 ms. For the ISI function this is an assumption that changes some
  outcomes, as the deposit's ISI functions seem made from the spikes in the window only (`peri`, window=True).
""","""  the functions have no edges at -1500 and +1000 ms. For the ISI function this is an assumption that changes some
  outcomes, as the deposit's functions are made from the spikes in the window only. How they are made was found by trying
  rules on the deposit's own trial spike times until its stored functions came out (`window_functions`; the notebook's cell
  finding-deposit-methods shows the match). The variant window=True applies that rule to 000947.
""")
a=s.index("def peri(st, on, window=False):"); b=s.index("def smooth(x):")
s=s[:a]+'''def peri(st, on):
    """Summed spike count, summed current interval (ms) and number of trials with an interval, per ms from -1700 to
    +1200 ms around the times `on`."""
    m = 2501 + 2 * PAD
    cnt, isi, n = np.zeros(m), np.zeros(m), np.zeros(m)
    rel = (np.arange(m) - 1500 - PAD) / 1000
    for o in on:
        k = np.round((st[np.searchsorted(st, o + rel[0]):np.searchsorted(st, o + rel[-1])] - o) * 1000).astype(int) + 1500 + PAD
        np.add.at(cnt, k[(k >= 0) & (k < m)], 1)
        if len(st) > 1:
            j = np.searchsorted(st, o + rel, side='right')
            v = (j > 0) & (j < len(st))
            isi[v] += (st[j[v]] - st[j[v] - 1]) * 1000
            n[v] += 1
    return cnt, isi, n


def window_functions(trials):
    """The mean SDF and ISI function as the deposit's stored ones are made, from the spikes between -1500 and +1000 ms alone.
    `trials` holds each trial's spike times in samples (0 to 2500, 1500 is movement onset), as the deposit stores them. A
    trial has no interval before its first spike and after its last. There it takes one value, the mean over time of the
    across-trial mean of the intervals. Both functions are smoothed with their ends mirrored."""
    x = np.arange(2501)
    cnt, V = np.zeros(2501), np.full((len(trials), 2501), np.nan)
    for q, s in enumerate(trials):
        s = np.round(s[np.isfinite(s)]).astype(int)
        s = s[(s >= 0) & (s <= 2500)]
        np.add.at(cnt, s, 1)
        if len(s) > 1:
            j = np.searchsorted(s, x, side='right')
            v = (j > 0) & (j < len(s))
            V[q, v] = np.diff(s)[j[v] - 1]
    mirrored = lambda y: np.convolve(np.pad(y, 125, 'reflect'), KERNEL, 'valid')
    if not np.isfinite(V).any():
        return mirrored(cnt / len(trials) * 1000), np.full(2501, np.nan)
    fill = np.nanmean(np.nanmean(V, 0))
    return mirrored(cnt / len(trials) * 1000), mirrored(np.where(np.isfinite(V), V, fill).mean(0))


'''+s[b:]
rep("c, k, m = peri(st, on, window)","c, k, m = peri(st, on)")
rep("""    o['rasters'] = [[_raster(x) for x in rel] for rel in o['counts']]
    del o['counts']
""","""    o['rasters'] = [[_raster(x) for x in rel] for rel in o['counts']]
    del o['counts']
    for i in range(N) if window else []:
        for d in (0, 1):
            if o['n'][i, d]:
                o['sdf'][i, d], o['isi'][i, d] = window_functions(o['rasters'][i][d])
""")
rep('''    """The same dict of arrays as load_list, computed from the spike times and trials of 000947."""''','''    """The same dict of arrays as load_list, computed from the spike times and trials of 000947. window=True makes the mean
    functions as the deposit's are made (window_functions)."""''')
open(p,'w').write(s)
E
python3 $TMPDIR/ed1.py; sed -n '/^def shared/,/^def series/p' entries/schwab-2020/schwab.py
python3 - <<'E'
import json
d=json.load(open('entries/schwab-2020/units_and_responses.ipynb'))
print(repr(d['cells'][14]['source'])[:200])
for i in (89,): print(''.join(d['cells'][i]['source']))
for i,c in enumerate(d['cells']):
    s=''.join(c['source'])
    if c['cell_type']=='markdown' and any(w in s for w in('ISI','as deposit','deposit\'s fits','trend')): print('\n##',i,s[:1800])
E
```

```
def shared(a, b):
    return [(f, a['files'].index(f), b['files'].index(f)) for f in a['files'] if f in b['files']]


def make_pairs(R, kind='GPi-VLa'):
    P = []
    for i, a in enumerate(R):
        for j, b in enumerate(R):
            if kind == 'GPi-VLa':
                ok = a['area'] == 'GPi' and b['area'] == 'VLa'
            else:
                ok = i < j and a['area'] == b['area'] == 'GPi' and a['ch'] != b['ch']
            if ok and shared(a, b):
                P.append((i, j))
    return P


def series(R, S, i, j, period, dirs=(0, 1), null=False):
['# Two records of the deposit hold the SDF of another unit: their SDF and ISI entries carry different sort codes\n', 'for a, f in (("G", "Gaia_Analy.mat"), ("I", "Isis_Analy.mat")):\n', '    x = sw.m
### GPi decreases and VLa increases
[... 83 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
d=json.load(open('entries/schwab-2020/pairs.ipynb'))
for i,c in enumerate(d['cells']):
    s=''.join(c['source'])
    if any(w in s for w in('as deposit','outside that list','ISI')): print('\n##',i,s[:300])
print(d['cells'][48+1]['source'][:3], d['cells'][13]['source'][:40])
E
python3 $TMPDIR/dump.py pairs 11 15 | head -c 9000; sed -n 1,30p entries/schwab-2020/entry.yaml; ls attempts/../schemas; python3 - <<'E'
import json;s=json.load(open('schemas/attempt.schema.json')) if __import__('os').path.exists('schemas/attempt.schema.json') else {}
print(json.dumps(s.get('properties',{}).get('verifications',{}))[:3500])
E
```

```
## 59 ## Summary

| Claim | Outcome | Rests on an assumption | Depends on the seed |
|---|---|---|---|
| `fig4-ccf-rare` | Reproduced |  |  |
| `table2-ccf-fraction` | Partially reproduced |  |  |
| `ccf-direction-specific` | Reproduced |  | yes |
| `fig4df-population-ccf` | Reproduced |  |  |
| `ccf-sign
['t0 = time.time()\n', 'sw.triggered(R, S, P[:2], 0, nsur=2)                               # compiles\n', 'T = {("R", k): sw.triggered(R, S, P, sw.seed("fig5-vla-decrease-after-gpi-bursts", k), nsur=400 if k == 0 else 200) for k in SEEDS}\n'] ['for k, v in Q.items():\n', '    print(f"{label(k):36s}", "; ".join(f"{p}: p = {v[p][\'p\']:.3f} (KS {v[p][\'ks\']:.3f}, median peak {np.median(abs(v[p][\'peak\'])):.3f}, median 95th percentile {np.median(v[p][\'q95\']):.3f}, n = {v[p][\'n\']})" for p in sw.PERIODS))']
=====[11] code None
t0 = time.time()
Q = {("R", k): {p: sw.summary(c[p]["ccf"], c[p]["sur"], keep=KEEP[p]) for p in sw.PERIODS} for k in SEEDS for c in [C if k == 0 else run(P, k=k)]}
for n in (2, 4, 5, 11):
    Q[f"R, c0 on {n} lags", 0] = {p: sw.summary(C[p]["ccf"], C[p]["sur"], keep=C0[n][p] <= .3) for p in sw.PERIODS}
Q["R, every pair", 0] = {p: sw.summary(C[p]["ccf"], C[p]["sur"]) for p in sw.PERIODS}
for name, kw in (("R, one train jittered in windows", dict(both=False)), ("R, both trains moved by 10 ms", dict(jitter=1)), ("R, one train moved by 10 ms", dict(jitter=1, both=False))):
    c = run(P, **kw)
    Q[name, 0] = {p: sw.summary(c[p]["ccf"], c[p]["sur"], keep=KEEP[p]) for p in sw.PERIODS}
once = lambda ps: np.array([not (R[i]["files"] == ["G_140728_1"] and R[i]["ch"] == 2) for i, _ in ps])
[... 102 more lines not kept]
```

**Agent**

Now the code cells in both notebooks.

**Agent calls Bash**

```bash
cat > $TMPDIR/ed2.py <<'E'
import json
def load(n): return json.load(open(f'entries/schwab-2020/{n}.ipynb'))
def save(n,d): open(f'entries/schwab-2020/{n}.ipynb','w').write(json.dumps(d,indent=1,ensure_ascii=False)+'\n')
def rep(d,i,a,b):
    s=''.join(d['cells'][i]['source']); assert s.count(a)==1,(i,s.count(a),a[:70]); s=s.replace(a,b); d['cells'][i]['source']=s.splitlines(True)
u=load('units_and_responses')
rep(u,7,"and with the ISI function made only from spikes inside -1500 to +1000 ms, as the deposit's functions are |","and with the SDF and the ISI function made by the rule that gives back the deposit's stored functions from its own spike times (spikes inside -1500 to +1000 ms, gaps at the ends filled with the mean interval, ends mirrored; shown in the cell `finding-deposit-methods` below) |")
rep(u,13,"Each cell shows one problem and can be run after the first cell.","Each cell shows one problem. Run them in order after the cells above, as some use variables made there.")
rep(u,14,'''"| its SDF is that of row", [j + 1 for j in same], "| its ISI function too:", any(np.array_equal(q.evt_sdf[i], q.evt_sdf[j]) for j in same))''',
'''"| its SDF is that of row", [f"{j + 1} ({s.fname[j]} channel {s.Uchan[j]} sort {s.Usort[j]})" for j in same], "| its ISI function too:", any(np.array_equal(q.evt_sdf[i], q.evt_sdf[j]) for j in same))
        for j in same:                                             # what else of that row is repeated in the SDF table
            print("   the same in both rows of RespSDFIncr:", {k: all(np.array_equal(getattr(s, k)[i, d], getattr(s, k)[j, d], equal_nan=True) for d in (0, 1)) for k in ("evt_spkt", "on_ind", "mean_change")},
                  "slope", all(np.array_equal(s.CntlSlope[i, d].B, s.CntlSlope[j, d].B) for d in (0, 1)))''')
rep(u,15,'''in the paper's list: {[(f, u['ch'], u['sort']) in paper for u in (a, b)]}")''','''in the paper's list: {[(f, u['ch'], u['sort']) in paper for u in (a, b)]}; unit_quality_post_sorting: {[u['quality'] for u in (a, b)]}")
print("Values of unit_quality_post_sorting over the pre-MPTP units:", pd.Series([u["quality"] for s in S.values() for u in s["units"]]).value_counts().to_dict())''')
rep(u,18,"# Half of the movement durations of the deposit's session table are missing; all are in 000947","# About half of the movement durations of the deposit's session table are missing. Most of those sessions are in 000947 with a trial table")
rep(u,18,'''x[["RTm_1", "RTm_2", "MTm_1", "MTm_2"]].isna().sum().to_dict())''','''x[["RTm_1", "RTm_2", "MTm_1", "MTm_2"]].isna().sum().to_dict())
    lack = [str(np.ravel(v)[0]).replace(".mat", "") for v in x.fname[x[["MTm_1", "MTm_2"]].isna().any(axis=1)]]
    print(f"   sessions that lack one: {len(lack)}; in 000947 with a trial table {sum(v in S and S[v]['trials'] is not None for v in lack)}, not in 000947 {sum(v not in S for v in lack)}, there without a trial table {sum(v in S and S[v]['trials'] is None for v in lack)}")''')
rep(u,22,'''# and its ISI functions fall towards both ends of the window, as when only intervals inside it are used
''','''# How its mean functions are made: sw.window_functions on the deposit's own trial spike times, against its stored functions
W = [[sw.window_functions(r[d]) for d in (0, 1)] for r in L["rasters"]]
same = L["sort"] == L["sort_sdf"]                                 # leaves out the two records whose spike times are another unit's
for q, k, unit in ((0, "sdf", "SDF"), (1, "isi", "ISI function")):
    new = np.array([[w[q] for w in r] for r in W])
    dev = np.abs(new - L[k]).max(2) / np.abs(L[k]).mean(2)
    c = cor(new, L[k])
    for a in sw.AREAS:
        m = same & (L["area"] == a)
        print(f"{unit} from the deposit's spike times against the stored one, {a}: r median {np.nanmedian(c[m]):.5f}, 10th percentile {np.nanpercentile(c[m], 10):.4f}; largest departure at any ms over the mean, median {np.nanmedian(dev[m]):.2%}, 90th percentile {np.nanpercentile(dev[m], 90):.1%}")
# so its ISI functions fall towards both ends of the window
''')
rep(u,22,'("000947, intervals inside the window", A["R as deposit"]["isi"])','("000947, made as the deposit\'s", A["R as deposit"]["isi"])')
rep(u,96,'''reference, opposite signs with VLa 0 to 50 ms ahead {100 * rev / n:.2f}%")''','''reference, opposite signs with VLa 0 to 50 ms ahead {100 * rev / n:.2f}%; onsets 50 ms or more apart, whatever the signs {100 * far / n:.1f}%")''')
rep(u,96,"n = fit = rev = 0","n = fit = rev = far = 0")
rep(u,96,"        n += d.size\n","        n += d.size\n        far += (abs(d) >= 50).sum()\n")
save('units_and_responses',u)
p=load('pairs')
rep(p,6,'''print(f"GPi-GPi pairs:''','''print("GPi-VLa pairs of the list counted once in every file they share:", sum(len(sw.shared(F[i], F[j])) for i, j in PL), "| pairs that share more than one file:", sum(len(sw.shared(F[i], F[j])) > 1 for i, j in PL))
print(f"GPi-GPi pairs:''')
rep(p,9,'''print(f"{time.time() - t0:.0f} s")''','''print("Pairs that 90% and 50% stand for (the paper prints n = 388 and 216):", {f"{name}, {n}": (round(.9 * n, 1), round(.5 * n, 1)) for name, n in (("kept", int((d <= .3).sum())), ("all", int(np.isfinite(d).sum())))})
print(f"{time.time() - t0:.0f} s")''')
rep(p,31,'''    if k == 0:
        kp =''','''    if k == 0:
        print("   peak of the CCF of the neuron listed twice:", np.abs(c["ccf"][dup][:, 15:26]).max(1).round(2), "| largest peak of the other pairs", np.abs(c["ccf"][kk][:, 15:26]).max().round(2))
        kp =''')
rep(p,31,'''print("   outlier peaks:", x["peak"][o].round(2))''','''print("   outlier peaks:", x["peak"][o].round(2), "| largest peak of any stored GPi-GPi pair", np.abs(x["peak"]).max().round(2))''')
rep(p,49,'''("R, shuffled events kept inside rest", dict(inside=True)), ''','')
rep(p,49,'''T["000947 units", 0]''','''for k in SEEDS:
    T["R, shuffled events kept inside rest", k] = sw.triggered(R, S, P, sw.seed("fig5-vla-decrease-after-gpi-bursts", k), nsur=400, inside=True)
T["000947 units", 0]''')
rep(p,51,'''smallest margin above its lower edge {(avg - lo)[800:].min():.2f}"''','''smallest margin above its lower edge {(avg - lo)[800:].min():.2f}, below it in {int((avg < lo)[800:].sum())} of 801 ms"''')
save('pairs',p)
E
python3 $TMPDIR/ed2.py
cat > $TMPDIR/run.sh <<'E'
cd entries/schwab-2020; ../../executed/schwab-2020/.venv/bin/python - "$1" "$2" <<'P'
import nbformat,sys,time,os
from nbclient import NotebookClient
n=nbformat.read(sys.argv[1]+'.ipynb',4)
for c in n.cells:
    if c.cell_type=='code': c.outputs=[]
t=time.time(); ks='registry-schwab-2020'
try: NotebookClient(n,timeout=3600,kernel_name='python3').execute()
finally: nbformat.write(n,sys.argv[2])
print('ok',time.time()-t)
P
E
date -u; time bash $TMPDIR/run.sh units_and_responses $TMPDIR/u.ipynb 2>&1 | tail -20; sed -i "s#executed/schwab-2020/{n}#{n}#; s#open(f'{n}.ipynb')#open(n if '/' in n else f'executed/schwab-2020/{n}.ipynb')#" $TMPDIR/dump.py; python3 $TMPDIR/dump.py $TMPDIR/u.ipynb 14 23 | grep -A60 -- '--- OUT' | grep -v "^    \|^=====\[1[67]" | head -c 14000
```

```
Sat Dec 26 05:52:07 UTC 2026
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
ok 135.27705764770508

real	2m15.786s
user	3m47.716s
sys	0m10.469s
--- OUT
Isis_Analy.mat row 70 I_160623_4 channel 3 | sort code in RespSDFIncr a in RespISIIncr b | its SDF is that of row ['69 (I_160623_4 channel 3 sort a)'] | its ISI function too: False
   the same in both rows of RespSDFIncr: {'evt_spkt': True, 'on_ind': True, 'mean_change': True} slope True
Isis_Analy.mat row 85 I_160627_3 channel 12 | sort code in RespSDFIncr a in RespISIIncr b | its SDF is that of row ['84 (I_160627_3 channel 12 sort a)'] | its ISI function too: False
   the same in both rows of RespSDFIncr: {'evt_spkt': True, 'on_ind': False, 'mean_change': False} slope True

=====[15] code ['finding-shared-spikes']
# Units of one file that share most of their spikes (within 0.5 ms)
from itertools import combinations
paper = {(f, int(L["ch"][i]), L["sort"][i]) for i in range(len(L["fname"])) for f in L["fname"][i].split("/")}
for f, s in S.items():
print("Values of unit_quality_post_sorting over the pre-MPTP units:", pd.Series([u["quality"] for s in S.values() for u in s["units"]]).value_counts().to_dict())
--- OUT
[... 113 more lines not kept]
```

**Agent**

The deposit's ISI functions are now reproduced at the edges too: 0.82, 0.85, 1.02, 0.77, 0.80 against 0.82, 0.86, 1.02, 0.78, 0.80. Now I'll collect the new "R as deposit" numbers under each claim.

**Agent calls Bash**

```bash
python3 - <<'E'
import json,os
T=os.environ['TMPDIR']
new=json.load(open(T+'/u.ipynb')); old=json.load(open('executed/schwab-2020/units_and_responses.ipynb'))
def out(c): return ''.join(''.join(o.get('text',[])) for o in c.get('outputs',[])).splitlines()
for i,(a,b) in enumerate(zip(new['cells'],old['cells'])):
    if a['cell_type']!='code' or i in(14,15,18,22): continue
    x,y=out(a),out(b); s=set(y); d=[l for l in x if l not in s]
    err=[o for o in a['outputs'] if o['output_type']=='error']
    if d or err: print('==',i,a['metadata'].get('tags'),*d,*[e['evalue'] for e in err],sep='\n')
E
python3 $TMPDIR/dump.py $TMPDIR/u.ipynb 109 110 | grep -A40 -- "--- OUT" | head -60
cat > $TMPDIR/x.py <<'E'
import sys; sys.path.insert(0,'entries/schwab-2020')
import schwab as sw
x=sw.mat('Isis_Analy.mat'); s,q=x['RespSDFIncr'],x['RespISIIncr']
for i in(68,69,83,84): print(i+1,s.Usort[i],'on',s.on_ind[i],'mag',s.mean_change[i],'| ISI',q.Usort[i],q.on_ind[i],q.mean_change[i], 'n',[len(r) for r in s.evt_spkt[i]])
E
executed/schwab-2020/.venv/bin/python $TMPDIR/x.py
```

```
==
1
None
254 pre-MPTP sessions, 394 records in the paper's list, 391 found in 000947 in all their files, 463 units in the variant (21 s)
==
6
['sanity']
Done at 39 s
==
11
['claim:unit-link']
ISI function of R as deposit against the stored one: median r 1.000, r > 0.9 for 98.0%
==
34
['claim:table1-ap-width']
391 of 391 units with waveforms from the raw trace, high-pass filtered at 300 Hz (20 s); spikes per unit [  19.  585. 1000.]
==
50
None
R as deposit  GPi: 203 of 207 units respond, forms (incr, decr, incr first, decr first) [196, 74, 59, 47]; VLa: 178 of 184 units respond, forms (incr, decr, incr first, decr first) [227, 74, 18, 4]
[... 123 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/ed3.py <<'E'
exec(open(__import__('os').environ['TMPDIR']+'/ed2.py').read().split("u=load(")[0])
u=load('units_and_responses')
for i,c in enumerate(u['cells']):
    s=''.join(c['source'])
    if c['cell_type']=='code' and '"R as deposit"' in s: print(i,[l for l in s.splitlines() if '"R as deposit"' in l])
rep(u,6,'(R, dict(window=True, fit="all")), (own, {})]','(R, dict(window=True)), (own, {})]')
rep(u,6,'"R valid b", "R as deposit", "000947 units"]','"R valid b", "R window", "000947 units"]')
rep(u,6,'A["R fit all"] = sw.redetect(A["R"], "all")','A["R fit all"] = sw.redetect(A["R"], "all")\nA["R as deposit"] = sw.redetect(A["R window"], "all")')
rep(u,7,"| R as deposit | as R fit all, and with","| R window | as R, with the trend of the Methods' 700 ms, but with")
rep(u,7,"(spikes inside -1500 to +1000 ms, gaps at the ends filled with the mean interval, ends mirrored; shown in the cell `finding-deposit-methods` below) |","(spikes inside -1500 to +1000 ms, gaps at the ends of a trial filled with the mean interval, ends mirrored; shown in the cell `finding-deposit-methods` below) |\n| R as deposit | both of the above, the functions of R window with the trend of R fit all |")
for i,c in enumerate(u['cells']):
    s=''.join(c['source'])
    if c['cell_type']=='code' and i not in(6,11,22) and '"R fit all", "R as deposit"' in s:
        c['source']=s.replace('"R fit all", "R as deposit"','"R fit all", "R window", "R as deposit"').splitlines(True); print('list',i)
s=''.join(u['cells'][6]['source']); u['cells'][6]['source']=s.replace('"R fit all", "R as deposit"','"R fit all", "R window", "R as deposit"').splitlines(True)
save('units_and_responses',u)
E
python3 $TMPDIR/ed3.py; time bash $TMPDIR/run.sh units_and_responses $TMPDIR/u.ipynb 2>&1 | tail -1
python3 - <<'E'
import json,os
d=json.load(open(os.environ['TMPDIR']+'/u.ipynb'))
for i,c in enumerate(d['cells']):
    if c['cell_type']!='code' or i<23: continue
    L=''.join(''.join(o.get('text',[])) for o in c['outputs']).splitlines()
    on=False
    for l in L:
        if not l.startswith(' '): on=l.startswith('R window') or l.startswith('R as dep')
        if on: print(i,l)
    for o in c['outputs']:
        if o['output_type']=='error': print('ERR',i,o['evalue'])
E
```

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml
c=yaml.safe_load(open('claims/schwab-2020.yaml'))
for x in c['claims']:
    if x['id'] in('increases-most-common','increases-nominally-more-in-vla','directional-units','figs6b-form-consistent-across-directions','fig3a-vla-leads-gpi','fig3b-gpi-decr-lag-vla-incr','fig3c-vla-decr-lead-gpi-incr','latency-no-direction-difference','figs8ac-preferred-direction-latencies','figs8df-ten-percent-latencies','figs9-latency-magnitude','mvt-responsive-fraction','monophasic-more-in-vla'):
        print('##',x['id'],'\n',x['criterion'],'\n',[(e['quantity'],e['value'],e.get('tolerance')) for e in x.get('expected',[])])
E
```

```
6 ['A = dict(zip(["R", "R cue both", "R valid b", "R as deposit", "000947 units"], sw.activities(jobs, S)))', 'ORDER = ["R", "D", "R cue both", "R valid b", "R fit all", "R as deposit", "R once", "000947 units"]']
11 ['for name in ("R", "R as deposit"):']
22 ['for name, y in (("deposit", L["isi"][ix]), ("000947, whole spike train", A["R"]["isi"]), ("000947, made as the deposit\'s", A["R as deposit"]["isi"])):']
70 ['DIR = {k: sw.directional(A[k]) for k in ("R", "D", "R cue both", "R valid b", "R fit all", "R as deposit", "R once", "000947 units")}']
76 ['for name in ("R", "D", "R cue both", "R valid b", "R fit all", "R as deposit", "R once", "000947 units", "R, G", "R, I"):']
102 ['for name in ("R", "D", "R cue both", "R valid b", "R fit all", "R as deposit", "R once", "000947 units"):']
105 ['for name in ("R", "D", "R cue both", "R valid b", "R fit all", "R as deposit", "R once", "000947 units", "R, G", "R, I"):']
list 70
list 76
list 102
list 105
ok 134.4879539012909

real	2m14.722s
user	3m46.606s
sys	0m10.338s
50 R window      GPi: 207 of 207 units respond, forms (incr, decr, incr first, decr first) [190, 69, 81, 59]; VLa: 182 of 184 units respond, forms (incr, decr, incr first, decr first) [215, 86, 27, 11]
50 R as deposit  GPi: 203 of 207 units respond, forms (incr, decr, incr first, decr first) [196, 74, 59, 47]; VLa: 178 of 184 units respond, forms (incr, decr, incr first, decr first) [227, 74, 18, 4]
52 R window      GPi 100.0% (207 of 207), VLa 98.9% (182 of 184), chi-squared p = 0.133
52 R as deposit  GPi 98.1% (203 of 207), VLa 96.7% (178 of 184), chi-squared p = 0.406
[... 48 more lines not kept]
```

```
## mvt-responsive-fraction 
 A unit is responsive when an increase or a decrease is detected (header, DETECTION) for at least one direction. Reproduced when both fractions are within tolerance and a chi-squared test finds fewer VLa than GPi units responsive (p < 0.05); partially reproduced when only the fractions hold. VLa is read as (a) 94%, the Results, or (b) 88.1% (163 of 185, tolerance 8.81), Table 1; either counts. Fig2_3_S8_S9.m finds units without a response by row number, and row numbers restart for each animal, so its count can take two units for one; the count here is per unit and animal, and the script's count is a variant for D. 
 [('GPi movement-responsive units', 99, 9.9), ('VLa movement-responsive units', 94, 9.4)]
## monophasic-more-in-vla 
 Over unit-directions with a detected change (header, DETECTION), monophasic has an increase or a decrease and polyphasic has both (Fig2_3_S8_S9.m). A chi-squared test of form by area. Reproduced when both values are within tolerance and VLa is higher with p < 0.05; partially reproduced when only the significant difference holds. 
 [('GPi monophasic responses', 66.7, 6.67), ('VLa monophasic responses', 88.9, 8.89)]
## increases-most-common 
 Over unit-directions with a detected change (header, DETECTION), in four forms, increase only, decrease only, and both with the increase or the decrease first (Fig2_3_S8_S9.m). Reproduced when increase only is the most common form in both areas, increases outnumber decreases (chi-squared test against equal numbers, p < 0.05), and all four values are within tolerance; partially reproduced when the order holds but a value is outside. The paper does not say how its test is formed; the counts of Table 1 give about its p when both areas are pooled (567 increases, 312 decreases), so that is used, with each area alone as well. 
 [('GPi monophasic increases', 48.7, 4.87), ('VLa monophasic increases', 65.3, 6.53), ('GPi increases', 61.5, 6.15), ('VLa increases', 68.8, 6.88)]
## increa
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; grep -n "proposed" -r tools/*.py | head -20; python3 -c "
import json;s=json.load(open('schemas/attempt.schema.json'));o=s['properties']['outcomes']['items']['properties'];print(json.dumps(o['proposed'],indent=1))"
python3 - <<'E'
import json,os
d=json.load(open(os.environ['TMPDIR']+'/u.ipynb'))
for i in (11,22,55,58,61,64,67,73,79,82,93):
    c=d['cells'][i]; print('##',i,c['metadata'].get('tags'))
    for l in ''.join(''.join(o.get('text',[])) for o in c['outputs']).splitlines():
        if l.startswith(('R ','R:','D ','D:','R fit','R window','R as','R valid','R cue','ISI')): print(l[:330])
E
grep -rn "proposed:" attempts/*.yaml | head -3
```

```
Sat Dec 26 05:57:36 UTC 2026
tools/agent_run.py:6:    python tools/agent_run.py proposals ROLE PAPER        # "true" if the attempt has proposed changes
tools/agent_run.py:16:author-revise-3, the third round that settles changes proposed after the second. A repeat attempt
tools/agent_run.py:367:    """The claims of the paper's latest attempt that carry a proposed change of outcome."""
tools/agent_run.py:369:    return [o["claim"] for o in (found[0]["outcomes"] if found else []) if o.get("proposed")]
tools/build_site.py:435:                "proposed": o.get("proposed"),
tools/build_site.py:2127:    if o.get("proposed"):
tools/build_site.py:2128:        tags += (f'<span class="tag">change to {e(OUTCOMES[o["proposed"]["outcome"]][0].lower())} '
tools/build_site.py:2129:                 f'proposed</span>')
tools/build_site.py:2131:    if o.get("proposed"):
tools/build_site.py:2133:                  f'{e(OUTCOMES[o["proposed"]["outcome"]][0].lower())}. {e(squash(o["proposed"]["reason"]))}</p>')
tools/build_site.py:4320:     "it agrees with each outcome. The author revises once more. Any change of outcome proposed after this goes to a "
tools/entry.py:447:                                    f"verification agreed with {verified!r}; record the change under `proposed`, "
tools/replicates.py:10:revision committed, and its third when the second left proposed changes (as chain.sh decides). One still going is
tools/replicates.py:55:    return "author-revise-3" in done or not any(o.get("proposed") for o in rec["outcomes"])
{
 "description": "A change of outcome found after the last verification round, held until a further round agrees with it.",
 "type": "object",
 "additionalProperties": false,
 "required": [
[... 103 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
d=json.load(open('entries/schwab-2020/units_and_responses.ipynb'))
for i in(50,52,55,58,61,70,76,84,85,99,102,105,109): print('#####',i,d['cells'][i]['cell_type'],'\n'+''.join(d['cells'][i]['source']))
E
grep -n "def ten_percent" -A38 entries/schwab-2020/schwab.py
```

```
##### 50 code 
# Counts behind the next claims: units and responses, by form
for name in ORDER + ["R, G", "R, I", "D, G", "D, I"]:
    o = A[name] if name in A else animals[name[-1]][name[0]]
    F = sw.forms(o)
    print(f"{name:13s}", "; ".join(f"{a}: {(F[o['area'] == a] > 0).any(1).sum()} of {(o['area'] == a).sum()} units respond, forms (incr, decr, incr first, decr first) {[int((F[o['area'] == a] == k).sum()) for k in (1, 2, 3, 4)]}" for a in sw.AREAS))
##### 52 code 
for name in ORDER + ["R, G", "R, I"]:
    o = A[name] if name in A else animals[name[-1]][name[0]]
    r = (sw.forms(o) > 0).any(1)
    n = {a: (int(r[o["area"] == a].sum()), int((o["area"] == a).sum())) for a in sw.AREAS}
    print(f"{name:13s} GPi {n[G][0] / n[G][1]:.1%} ({n[G][0]} of {n[G][1]}), VLa {n[V][0] / n[V][1]:.1%} ({n[V][0]} of {n[V][1]}), chi-squared p = {sw.chi2([[x, y - x] for x, y in n.values()])[1]:.3g}")
# D as Fig2_3_S8_S9.m counts non-responsive units, by row number over both animals
F = sw.forms(L)
for a in sw.AREAS:
    k = L["area"] == a
    rows = np.concatenate([L["row"][k][F[k][:, d] == 0] for d in (0, 1)])
    u, c = np.unique(rows, return_counts=True)
    print(f"D, script's count for {a}: {(c != 1).sum()} non-responsive row numbers of {k.sum()} units = {1 - (c != 1).sum() / k.sum():.1%} responsive")
##### 55 code 
[... 152 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/ed4.py <<'E'
exec(open(__import__('os').environ['TMPDIR']+'/ed2.py').read().split("u=load(")[0])
u=load('units_and_responses')
assert ''.join(u['cells'][121]['source']).startswith('## Summary')
md='''## The reading of the ISI function that the deposit settles

The paper builds its ISI functions "as a millisecond-by-millisecond representation of the current time interval between successive single-unit spikes" (Methods, Spike sorting and detection) and does not say what they hold before a trial's first spike and after its last. R assumes that the whole spike train is used. The cell `finding-deposit-methods` shows that the deposit's own functions come from the spikes between -1500 and +1000 ms, with those gaps filled by the mean interval. That was found by comparing functions with functions, without any claim's result.

Below, each criterion that uses detected changes and whose claim is close to one of its limits is applied by code under four readings of R. The trend of the Methods' 700 ms and the longer trend of the deposit's fits are each combined with the whole train and with the deposit's construction. The last two columns take the deposit's construction and the Methods' trend with the other readings of the header, the median cue over both directions and outliers found per direction.'''
code='''X = dict(zip(["R window, cue both", "R window, valid b"], sw.activities([(R, dict(window=True, cue="both")), (R, dict(window=True, valid="valid_b"))], S)))
near = lambda x, *vt: any(abs(x - v) <= t + 1e-9 for v, t in vt)
RANK = lambda full, part: "reproduced" if full else "partial" if part else "not"
def judge(o):
    """The criteria of the claims file, with its expected values and tolerances, applied to one version of the detected changes."""
    out, F = {}, sw.forms(o)
    g, v = (F[o["area"] == a] for a in sw.AREAS)
    r = [(x > 0).any(1) for x in (g, v)]
    fr = [100 * x.mean() for x in r]
    p = sw.chi2([[x.sum(), (~x).sum()] for x in r])[1]
    fits = near(fr[0], (99, 9.9)) and near(fr[1], (94, 9.4), (88.1, 8.81))
    out["mvt-responsive-fraction"] = RANK(fits and p < .05 and fr[1] < fr[0], fits)
    m = [[((x == 1) | (x == 2)).sum(), (x >= 3).sum()] for x in (g, v)]
    s = [100 * x[0] / sum(x) for x in m]
    ok = s[1] > s[0] and sw.chi2(m)[1] < .05
    out["monophasic-more-in-vla"] = RANK(ok and near(s[0], (66.7, 6.67)) and near(s[1], (88.9, 8.89)), ok)
    n = [[(x == k).sum() for k in (1, 2, 3, 4)] for x in (g, v)]
    ud = [[x[0] + x[2] + x[3], x[1] + x[2] + x[3]] for x in n]
    up = [100 * x[0] / sum(x) for x in ud]
    tot = np.sum(ud, 0)
    ok = all(np.argmax(x) == 0 for x in n) and tot[0] > tot[1] and sw.chi2_equal(*tot)[1] < .05
    out["increases-most-common"] = RANK(ok and near(100 * n[0][0] / sum(n[0]), (48.7, 4.87)) and near(100 * n[1][0] / sum(n[1]), (65.3, 6.53)) and near(up[0], (61.5, 6.15)) and near(up[1], (68.8, 6.88)), ok)
    out["increases-nominally-more-in-vla"] = RANK(up[1] > up[0] and sw.chi2(ud)[1] < .05, up[1] > up[0])
    q = sw.directional(o)
    s = [100 * q["sig"][(o["area"] == a) & q["responsive"]].mean() for a in sw.AREAS]
    out["directional-units"] = RANK(near(s[0], (52.9, 5.29)) and near(s[1], (31.3, 3.13)), s[0] > s[1])
    T = [table(x) for x in (g, v)]
    U = [np.block([[t[:2, :2], t[:2, 2:].sum(1, keepdims=True)], [t[2:, :2].sum(0, keepdims=True), t[2:, 2:].sum()]]) for t in T]
    res = []
    for W2 in (T, U):
        d, sig = [100 * np.trace(t) / t.sum() for t in W2], all(sw.chi2(t)[1] < .05 for t in W2)
        res.append((sig and near(d[0], (71, 7.1)) and near(d[1], (78, 7.8)), sig and min(d) > 50))
    out["figs6b-form-consistent-across-directions"] = RANK(any(x[0] for x in res), any(x[1] for x in res))
    def lag(x, gp, vl):
        a, b = sw.lat(x, G, gp), sw.lat(x, V, vl)
        return np.median(a), np.median(b), sw.ranksum(a, b)[1]
    B = ["inc", "dec"]
    a, b, p = lag(o, B, B)
    out["fig3a-vla-leads-gpi"] = RANK(a > b and p < .05 and near(a, (-47, 4.7)) and near(b, (-90, 9)), a > b and p < .05)
    a, b, p = lag(o, ["dec"], ["inc"])
    out["fig3b-gpi-decr-lag-vla-incr"] = RANK(a > b and p < .05 and near(a, (-27, 2.7), (-31.5, 3.15)) and near(b, (-88, 8.8)), a > b and p < .05)
    a, b, p = lag(o, ["inc"], ["dec"])
    pair = (near(b, (-108, 10.8)) and near(a, (-62, 6.2))) or (near(b, (-95.5, 9.55)) and near(a, (-76, 7.6)))
    out["fig3c-vla-decr-lead-gpi-incr"] = RANK(a > b and p < .05 and pair, a > b and p < .05)
    ps = [sw.ranksum(sw.lat(o, a, [w], [0]), sw.lat(o, a, [w], [1]))[1] for a in sw.AREAS for w in B]
    out["latency-no-direction-difference"] = RANK(min(ps) >= .05, False)
    k, sg = q["sig"] & np.isfinite(q["latency"]), np.where(q["sign"] < 0, -1, 1)
    L2 = lambda a, w: q["latency"][k & (o["area"] == a) & (True if w is None else sg == w)]
    x = [(L2(G, i), L2(V, j)) for i, j in ((None, None), (-1, 1), (1, -1))]
    ld, ps = [np.median(i) - np.median(j) for i, j in x], [sw.ranksum(i, j)[1] for i, j in x]
    out["figs8ac-preferred-direction-latencies"] = RANK(near(ld[0], (28, 2.8)) and near(ld[1], (28.5, 2.85)) and near(ld[2], (29.5, 2.95)) and ps[0] < .05 and ps[2] < .05 and ps[1] >= .05, min(ld) > 0 and ps[0] < .05)
    t10 = {**sw.ten_percent(o)[0], "area": o["area"]}
    x = [lag(t10, i, j) for i, j in ((B, B), (["dec"], ["inc"]), (["inc"], ["dec"]))]
    ld, ps = [i[0] - i[1] for i in x], [i[2] for i in x]
    sh = [np.nanmedian(np.concatenate([(t10[w] - o[w]).ravel() for w in B])), np.nanmedian([t10[w] for w in B]) - np.nanmedian([o[w] for w in B])]
    ok = min(ld) > 0 and ps[0] < .05 and ps[1] < .05
    out["figs8df-ten-percent-latencies"] = RANK(ok and ps[2] >= .05 and near(ld[0], (41, 4.1)) and near(ld[1], (65, 6.5)) and near(ld[2], (13.5, 1.35)) and any(near(i, (-14, 1.4)) for i in sh), ok)
    c = {}
    for a in sw.AREAS:
        for w in B:
            x, y = o[w][o["area"] == a].ravel(), abs(o[w + "_mag"][o["area"] == a].ravel())
            z = np.isfinite(x) & np.isfinite(y)
            c[a, w] = stats.spearmanr(x[z], y[z])
    neg = [c[V, w][0] < 0 and c[V, w][1] < .05 for w in B]
    gp = [c[G, w][1] < .05 for w in B]
    out["figs9-latency-magnitude"] = RANK(all(neg) and not any(gp), any(neg))
    return out
columns = {"R": A["R"], "R fit all": A["R fit all"], "R window": A["R window"], "R as deposit": A["R as deposit"], "D": A["D"], **X}
J = pd.DataFrame({k: judge(o) for k, o in columns.items()})
print(J.to_string())
print("\\nMethods' trend, whole train against the deposit's construction, claims whose outcome differs:", J.index[J["R"] != J["R window"]].tolist())
for k in ("R window", "R window, cue both", "R window, valid b"):
    o = columns[k]
    c = [[np.isfinite(o[w][o["area"] == a]).sum() for w in ("inc", "dec")] for a in sw.AREAS]
    print(f"{k}: onsets GPi and VLa (increases, decreases) {np.array(c).tolist()}")
o = A["R window"]
for a in "GI":
    q = sw.subset(o, o["animal"] == a)
    print(f"R window, {a}: all changes {compare(q, ['inc', 'dec'], ['inc', 'dec'])} | GPi increases, VLa decreases {compare(q, ['inc'], ['dec'])}")'''
u['cells'][121:121]=[dict(cell_type='markdown',id='isi-reading-text',metadata={},source=md.splitlines(True)),
 dict(cell_type='code',id='isi-reading-code',metadata={'tags':['isi-reading']},source=code.splitlines(True),outputs=[],execution_count=None)]
save('units_and_responses',u)
E
python3 $TMPDIR/ed4.py; grep -c '"id"' entries/schwab-2020/units_and_responses.ipynb
# test only what this cell needs
python3 - <<'E'
import json,os
T=os.environ['TMPDIR']; d=json.load(open('entries/schwab-2020/units_and_responses.ipynb'))
keep=[1,6,50,76,85,122]
src=[''.join(d['cells'][i]['source']) for i in keep]
src[2]='G,V=sw.AREAS'
open(T+'/j.py','w').write("import sys;sys.path.insert(0,'entries/schwab-2020')\nimport matplotlib;matplotlib.use('Agg')\ndef main():\n    ns={}\n    for s in "+repr(src)+":\n        exec(s,ns)\nif __name__=='__main__': main()\n")
E
time executed/schwab-2020/.venv/bin/python $TMPDIR/j.py 2>&1 | tail -32
```

```
124
R as deposit  GPi: (a) four forms 119 of 173 = 68.8% on the diagonal, p = 6e-24; (b) three forms 71.1%, p = 1e-18; script's cell 72.4%
R as deposit  VLa: (a) four forms 117 of 145 = 80.7% on the diagonal, p = 4e-14; (b) three forms 80.7%, p = 6e-16; script's cell 83.3%
R once        GPi: (a) four forms 123 of 191 = 64.4% on the diagonal, p = 2e-24; (b) three forms 68.1%, p = 1e-20; script's cell 69.6%
R once        VLa: (a) four forms 110 of 166 = 66.3% on the diagonal, p = 8e-14; (b) three forms 66.3%, p = 6e-13; script's cell 70.1%
000947 units  GPi: (a) four forms 123 of 191 = 64.4% on the diagonal, p = 8e-25; (b) three forms 68.6%, p = 3e-22; script's cell 69.8%
000947 units  VLa: (a) four forms 144 of 224 = 64.3% on the diagonal, p = 4e-21; (b) three forms 64.7%, p = 1e-17; script's cell 68.4%
R, G          GPi: (a) four forms 60 of 91 = 65.9% on the diagonal, p = 5e-09; (b) three forms 67.0%, p = 3e-08; script's cell 72.6%
R, G          VLa: (a) four forms 37 of 55 = 67.3% on the diagonal, p = 2e-05; (b) three forms 67.3%, p = 0.0006; script's cell 71.0%
R, I          GPi: (a) four forms 64 of 101 = 63.4% on the diagonal, p = 2e-13; (b) three forms 69.3%, p = 5e-12; script's cell 67.0%
R, I          VLa: (a) four forms 73 of 111 = 65.8% on the diagonal, p = 6e-09; (b) three forms 65.8%, p = 2e-09; script's cell 69.6%
Range of all plotted onsets: -272.0 to 403.0 ms
                                                   R   R fit all    R window R as deposit           D R window, cue both R window, valid b
mvt-responsive-fraction                      partial     partial     partial      partial     partial            partial           partial
monophasic-more-in-vla                    reproduced  reproduced  reproduced   reproduced  reproduced         reproduced        reproduced
increases-most-common                        partial     partial  reproduced   reproduced  reproduced         reproduced        reproduced
increases-nominally-more-in-vla                
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $PWD; python3 - <<'E'
import yaml,difflib
p='attempts/schwab-2020-02.yaml'; s=open(p).read(); d=yaml.safe_load(s)
for w in (100,105,108,110,112,115):
    t=yaml.dump(d,sort_keys=False,width=w,allow_unicode=True); print(w,sum(1 for l in difflib.unified_diff(s.splitlines(),t.splitlines()) if l[0] in '+-'))
E
grep -n "ISI\|as deposit\|trend" attempts/schwab-2020-02.yaml | sed -n 1,200p | awk -F: '$1<1135' | cut -c1-170; python3 $TMPDIR/dump.py units_and_responses 110 111; tail -30 questions/adams-2017.yaml
```

```
Sat Dec 26 05:59:17 UTC 2026
100 1634
105 0
108 1331
110 1547
112 1591
115 1648
232:    that follows the deposit's fits and ISI windows gives 93.9% in VLa, so these account for the deposit's
270:    as partially reproduced. With the longer trend alone they are 61.1 and 63.7% (p = 0.44).
274:  - Assumed, the control trend is fitted to the 700 ms before the median cue (Methods) and the ISI function
275:    uses the whole spike train. The deposit's stored fits cover -1500 ms to the cue, and its ISI functions
323:    the deposit's fits and ISI windows gives 54.0% and 32.0%, both within tolerance, so VLa's small shortfall
332:  - Assumed, the ISI function is made from the whole spike train, where the deposit's functions seem made from
333:    the spikes in the window only. The control trend is fitted to the 700 ms before the median cue, as the
362:    of the deposit only with the script's miscounted cell (71.2 and 78.5%). With the trend fitted from -1500
374:  - Assumed, the ISI function is made from the whole spike train, where the deposit's functions seem made from
375:    the spikes in the window only. The control trend is fitted to the 700 ms before the median cue, as the
377:    over, where the deposit's stored fits run from -1500 ms to the cue. With the longer trend, alone or with
378:    the ISI windows, the outcome would be reproduced.
417:    trend fitted from -1500 ms p is 0.072. VLa leads significantly in G (p = 0.009) and not in I (p = 0.45).
[... 55 more lines not kept]
```

**Agent**

The record round-trips exactly at width 105, so I can edit it structurally. Before writing I need two numbers from the pairs notebook, so I'll compute them now to avoid a second 30-minute run.

**Agent calls Bash**

```bash
cat > $TMPDIR/p1.py <<'E'
import sys; sys.path.insert(0,'entries/schwab-2020')
import warnings; warnings.filterwarnings('ignore')
import numpy as np, schwab as sw
def main():
    L=sw.load_list(); S=sw.load_dandi(); R=sw.records(L,S,sw.link(L,S)); PG=sw.make_pairs(R,'GPi-GPi')
    d=[(i,j) for i,j in PG if R[i]['files']==['G_140728_1'] and {R[i]['ch'],R[j]['ch']}=={1,2}]
    c=sw.ccfs(R,S,d,'whole',sw.seed('figs12-gpi-gpi-synchrony-low'),kind='GPi-GPi'); print('dup peak',np.abs(c['ccf'][:,15:26]).max(1))
    F=[dict(files=f.split('/'),area=a,animal=k,ch=q) for f,a,k,q in zip(L['fname'],L['area'],L['animal'],L['ch'])]
    P=sw.make_pairs(F); n=[len(sw.shared(F[i],F[j])) for i,j in P]; print(len(P),sum(n),sum(x>1 for x in n))
    D=sw.load_ccf('Data_S12.mat','CCFGPi','cCCFGPi')['whole']; x=sw.summary(D['ccf']-D['sur'].mean((0,1)),D['sur']-D['sur'].mean((0,1)),slice(15,26)); print('D max',np.abs(x['peak']).max())
if __name__=='__main__': main()
E
time executed/schwab-2020/.venv/bin/python $TMPDIR/p1.py; grep -n "GPi-GPi\|minimum of\|both spike trains" entries/schwab-2020/schwab.py | head
```

```
dup peak [10.87367316]
374 390 14
D max 0.14258904071074552

real	0m25.308s
user	0m11.102s
sys	0m1.800s
```

**Agent calls Bash**

```bash
cat > $TMPDIR/ed5.py <<'E'
import os,re,yaml
exec(open(os.environ['TMPDIR']+'/ed2.py').read().split("u=load(")[0])
N={'units_and_responses':load('units_and_responses'),'pairs':load('pairs')}
P='attempts/schwab-2020-02.yaml'; A=yaml.safe_load(open(P).read()); O={o['claim']:o for o in A['outcomes']}
def cellof(claim):
    d=N[O[claim]['notebook'][:-6]]
    i=next(i for i,c in enumerate(d['cells']) if c['cell_type']=='code' and f'claim:{claim}' in (c['metadata'].get('tags') or []))
    j=next(j for j in range(i,len(d['cells'])) if ''.join(d['cells'][j]['source']).startswith('**Result:'))
    return d,j
def note(claim,*pairs):
    d,j=cellof(claim)
    for a,b in pairs:
        assert O[claim]['notes'].count(a)==1,('note',claim,a); O[claim]['notes']=O[claim]['notes'].replace(a,b)
        rep(d,j,a,b)
def dev(claim,start,new):
    v=O[claim]['deviations']; k=[i for i,x in enumerate(v) if x.startswith(start)]; assert len(k)==1,(claim,start,k)
    if new is None: v.pop(k[0])
    else: v[k[0]]=new
DEPCON="the deposit's construction"
note('unit-link',("(see the problems above)","(finding-deposit-duplicate-sdf)"))
note('table1-ap-width',("Pairing (a)(i) has both within tolerance","The choice of pairing changed after its results were seen. In the first version of this analysis the assumption was (a)(ii), with a search that cut some troughs off, and it was changed to (a)(i) when the search was corrected. Each was the only pairing within tolerance at the time. Pairing (a)(i) has both within tolerance"))
dev('table1-ap-width','Assumed, pairing (a)(i)',O['table1-ap-width']['deviations'][1]+' The choice was changed after its results were seen. Round 1 assumed pairing (a)(ii), the only one then within tolerance, and with the search for the minimum corrected only (a)(i) is.')
note('hold-period-ramps',("Every reading agrees.","Every reading agrees on the points of the criterion. The signs of the slopes, which the criterion does not test, do differ between the areas in the main reading (p = 0.01, where the paper finds no difference), and not from -1500 ms (p = 0.12) or in the deposit (p = 0.13)."))
note('monophasic-more-in-vla',("The variant that follows the deposit's fits and ISI windows gives 93.9% in VLa, so these account for the deposit's larger share.","The deposit's larger share in VLa comes largely from how its ISI functions are made. With "+DEPCON+" of them 000947 gives 88.8%, and with its longer trend as well 93.2%; the longer trend alone gives 84.0%."))
note('increases-most-common',("The deposit gives 48.7, 65.3, 61.5 and 68.8%, the paper's values.","The deposit gives 48.7, 65.3, 61.5 and 68.8%, the paper's values. The shortfall in VLa comes from the ISI function. With the ISI functions made as the deposit's are, and the trend of the Methods, the values are 47.6, 63.4, 61.2 and 67.1%, all within tolerance, which would be reproduced. The longer trend alone leaves the VLa forms outside (57.9%)."))
note('increases-nominally-more-in-vla',("The variant that follows the deposit's fits and windows also does (63.3 and 75.0%, p = 0.0005), so the paper's difference comes from how its functions were made.","With the ISI functions made as the deposit's are, 000947 gives 61.2 and 67.1% (p = 0.069), which would be partially reproduced, and with its longer trend as well 62.7 and 72.2% (p = 0.004), which would be reproduced. The paper's difference then depends on how its functions were made."))
note('directional-units',("The variant that follows the deposit's fits and ISI windows gives 54.0% and 32.0%, both within tolerance, so VLa's small shortfall comes from how the functions are made.","With both the longer trend and the ISI functions of the deposit 000947 gives 54.2 and 30.9%, both within tolerance. With its ISI functions alone VLa stays just below (27.5%)."))
note('figs6b-form-consistent-across-directions',("both within tolerance, so the shortfall in VLa comes from the 700 ms of the Methods.","both within tolerance. With the 700 ms of the Methods and the ISI functions made as the deposit's are it gives 64.1 and 71.3%, within tolerance too. Either of the deposit's choices then removes the shortfall in VLa."))
note('fig3a-vla-leads-gpi',("With the trend and the ISI windows of the deposit, 000947 gives -47.0 and -85.5 ms (p = 0.009), as the paper.","With the ISI functions made as the deposit's are, the lead is clearer, -51.0 against -93.0 ms (p = 0.002), and with the deposit's longer trend as well the medians are -47.0 and -88.0 ms (p = 0.002), as in the paper."))
note('fig3b-gpi-decr-lag-vla-incr',("With the deposit's trend and ISI windows the GPi median is -22.0 ms, outside both readings, and the lag remains (p = 0.0009).","With the deposit's trend and ISI functions the medians are -26.0 and -84.0 ms (p = 0.001), within tolerance of the Results."))
note('fig3c-vla-decr-lead-gpi-incr',("No variant from 000947 finds the lead at p < 0.05, nor does either animal.","Neither animal shows the lead, nor does any variant with ISI functions from the whole spike train."),
 ("The variant that follows its fits and ISI windows gives 83, at -92.0 ms (p = 0.28).","The difference comes from the ISI functions. Made as the deposit's are, they give 124 VLa decreases at a median of -110.5 ms, and the lead falls just short of significance with the trend of the Methods (p = 0.060). With the deposit's longer trend as well, 000947 gives the paper's result, -108.0 against -59.0 ms (p = 0.017), which would be reproduced. The lead then rests on how the ISI function treats the ends of a trial."))
note('gating-conflict-fraction',("between 4.31 and 4.40%","between 4.25 and 4.40%"),("since most latency differences are longer than 50 ms","since 79.3% of the latency differences are of 50 ms or more, whatever the signs"))
note('latency-no-direction-difference',("The variant that follows the deposit's fits and windows finds one, for GPi decreases (36.5 ms, p = 0.048).","No version with the deposit's trend or ISI functions finds one either (p of 0.073 or more)."))
note('figs8df-ten-percent-latencies',("The variant that follows the deposit's fits and ISI windows gives leads of 45.0, 69.0 and 23.0 ms (p = 0.0004, 4e-6 and 0.55), which would be partially reproduced.","The lag of VLa decreases depends on the ISI functions. Made as the deposit's are, they give leads of 42.0, 73.0 and 4.0 ms (p = 0.001, 8e-8 and 0.49) with the trend of the Methods, and 47.0, 73.0 and 13.5 ms (p = 0.0005, 2e-6 and 0.78) with the deposit's longer trend. Both would be partially reproduced."))
note('figs9-latency-magnitude',("and so does the variant with its ISI windows for decreases (-0.481). That correlation then comes largely from ISI functions cut at the edges of the window.","and 000947 shows it for decreases when the ISI functions are made as the deposit's are (-0.409, p = 2e-6). That correlation then comes from how the ISI functions are made, since measured in spikes/s the same decreases show none (0.019, p = 0.83)."),
 ("Measured in spikes/s, VLa decreases do shrink","In the main reading, measured in spikes/s, VLa decreases do shrink"),
 ("The variant with the ISI windows would count as partially reproduced.","With the ISI functions of the deposit the claim would be partially reproduced, and with its longer trend as well reproduced (-0.130, p = 0.041, and -0.588, p = 3e-10)."))
BASE=("Assumed, the ISI function is made from the whole spike train. The Methods (\"the current time interval between successive single-unit spikes\") do not say what it holds before a trial's first spike and after its last. The deposit's functions use the spikes between -1500 and +1000 ms and fill those gaps with the mean interval, as finding-deposit-methods shows.")
TREND=" The control trend is fitted to the 700 ms before the median cue, as the Methods say (\"a 700-ms window that ended at the median time of target LED onset\") and the claims file takes over, where the deposit's stored fits run from -1500 ms to the cue."
dev('increases-nominally-more-in-vla','Assumed, the control trend',BASE+TREND+" With the deposit's ISI functions, or its trend, the outcome would be partially reproduced, and with both reproduced.")
O['increases-most-common']['deviations'].append(BASE+" With the deposit's ISI functions the outcome would be reproduced.")
O['fig3c-vla-decr-lead-gpi-incr']['deviations'].append(BASE+TREND+" With either of the deposit's choices alone the outcome would still be not reproduced, and with both reproduced.")
for c,t in (('directional-units'," With both of the deposit's choices the outcome would be reproduced, and with one of them still partially reproduced."),
 ('figs6b-form-consistent-across-directions'," With either of the deposit's choices, or both, the outcome would be reproduced."),
 ('fig3a-vla-leads-gpi'," With the longer trend alone the outcome would be not reproduced. With the deposit's ISI functions, alone or with the longer trend, it stays reproduced."),
 ('figs8df-ten-percent-latencies'," With the deposit's ISI functions, alone or with the longer trend, the outcome would be partially reproduced.")):
    dev(c,'Assumed, the ISI function',BASE+TREND+t)
dev('fig3b-gpi-decr-lag-vla-incr','Assumed, the ISI function',None); dev('latency-no-direction-difference','Assumed, the ISI function',None)
dev('figs9-latency-magnitude','Assumed, the control trend',BASE+TREND+" With the deposit's ISI functions the outcome would be partially reproduced, and with its longer trend as well reproduced.")
del O['latency-no-direction-difference']['assumed']
def assumed(c):
    o=O[c]; new={}
    for k,v in o.items():
        if k=='notes': new['assumed']=True
        new[k]=v
    o.clear(); o.update(new)
for c in('increases-most-common','fig3c-vla-decr-lead-gpi-incr','figs12-gpi-gpi-synchrony-low'): assumed(c)
# proposals
WHY=(" The paper does not say how the ISI function treats a trial before its first spike and after its last, and the outcome assumed that the whole spike train is used. The deposit settles it. Its stored functions come out of its own spike times (median r 1.00000) when only the spikes between -1500 and +1000 ms are used and those gaps are filled with the mean interval (cell finding-deposit-methods). This rule was found from the functions and not from any outcome, but its results on the claims were known before the change was proposed. It is taken for every claim on detected changes, with the 700 ms trend of the Methods and the claims file kept, and five outcomes change (cell isi-reading).")
for c,o,t in (('increases-most-common','reproduced',"With the paper's own construction of the ISI functions the four values are 47.6, 63.4, 61.2 and 67.1%, all within tolerance, and increase only is the most common form in both areas."),
 ('increases-nominally-more-in-vla','partially_reproduced',"With the paper's own construction of the ISI functions increases are 61.2% of changes in GPi and 67.1% in VLa, a larger share in VLa without significance (p = 0.069)."),
 ('figs6b-form-consistent-across-directions','reproduced',"With the paper's own construction of the ISI functions the form is the same in 64.1% of GPi and 71.3% of VLa units, both within tolerance (GPi by 0.2 points), with p below 1e-11 in each."),
 ('figs8df-ten-percent-latencies','partially_reproduced',"With the paper's own construction of the ISI functions VLa leads in all three medians (42.0, 73.0 and 4.0 ms), and the first two tests give p = 0.001 and 8e-8."),
 ('figs9-latency-magnitude','partially_reproduced',"With the paper's own construction of the ISI functions the magnitude of VLa decreases falls with latency (rho = -0.409, p = 2e-6) and that of VLa increases does not significantly (rho = -0.111, p = 0.077), without a significant correlation in GPi. The correlation is absent when the same decreases are measured in spikes/s.")):
    O[c]['proposed']=dict(outcome=o,reason=t+WHY)
    d,j=cellof(c); s=''.join(d['cells'][j]['source'])
    d['cells'][j]['source']=(s+f"\n\nA change to {o.replace('_',' ')} is proposed, with the ISI functions made as the deposit shows the paper made them (see \"The reading of the ISI function that the deposit settles\" below).").splitlines(True)
# pairs
note('ccf-sensitivity',("The deposit's stored c0 gives 19.8, 10.3 and 6.1%, as printed.","The deposit's stored c0 gives 19.8, 10.3 and 6.1% over the 427 pairs kept and 20.1, 10.4 and 6.1% over all 432, where the paper prints 20.1, 10.5 and 6.1%. The printed n of 388 and 216 fit all 432 pairs (388.8 and 216.0) better than the 427 (384.3 and 213.5). Over all pairs 000947 gives 19.0, 10.0 and 5.75%, within tolerance with a wider margin. The width fitted to the deposit differs between the periods (4 and 6 lags), where the paper describes one procedure, so the simulation is probably not exactly the paper's."))
O['ccf-sensitivity']['notes']+=" A question on the pairs meant is in questions/schwab-2020.yaml."
note('figs12-gpi-gpi-synchrony-low',("With the neuron listed twice","The deposit's pairs do not seem to hold that neuron with itself, since its CCF peaks at 10.87 and no stored GPi-GPi pair above 0.14. With the neuron listed twice"))
dev('figs12-gpi-gpi-synchrony-low','The pair of G_140728_1',"Assumed, the pair of G_140728_1 channels 1 and 2 is left out, as the two units are one neuron (99% of their spikes coincide within 0.1 ms) and so are no pair of GPi units. The claims file counts each record of the paper's list as a unit; with that pair in, the outcome would be not reproduced. The deposit's own GPi-GPi pairs do not seem to hold it.")
note('fig5-vla-decrease-after-gpi-bursts',("When such events are dropped, the average after pauses stays above the band by 0.68 points, and the one after burst onsets touches it at 779 ms by 0.11 points.","When such events are dropped, the average after pauses stays above the band's lower edge under all five seeds (by 0.46 points under the claim's), and only the one after burst onsets falls below it, for 6 to 20 ms at 776 to 783 ms, by 0.14 points under the claim's seed. By the criterion that still gives partially reproduced, but it is not the decrease from 119 ms on that the paper describes. When the VLa rates of the movement periods are left out as well, nothing falls below the band, which would be not reproduced."),
 ("Without the VLa rates of the movement periods, with jittered","Without the VLa rates of the movement periods alone, with jittered"))
dev('fig5-vla-decrease-after-gpi-bursts','Shuffled events may land',"Shuffled events may land outside the rest segment they are moved to, when it is shorter, which biases the band; a variant drops those, under all five seeds with 400 surrogates.")
# findings
F=A['findings']
F[0]['severity']='major'
F[0]['statement']="In Isis_Analy.mat, two records of RespSDFIncr hold the data of another unit. Rows 70 (I_160623_4, channel 3) and 85 (I_160627_3, channel 12) repeat the spike times, the mean spike-density functions and the control slopes of the rows before them, which are unit a of the same channel, with its sort code. RespISIIncr holds unit b in the same rows. The onsets of increases in row 70 are those of row 69 too, and row 85 has none. The sort codes of the two tables disagree in these rows, which shows the problem, but an analysis that joins the tables by row goes wrong without notice."
F[1]['statement']=F[1]['statement'].replace("so one neuron is listed as two units.","so one neuron seems to be listed as two units.").replace("No label in the units tables marks them.","At 88% the last-named pair of I_170322_4 is less certain, and in I_170519_2 one unit has twice the spikes of the other. Nothing in the units tables marks these units as the same. unit_quality_post_sorting rates four of the six pairs in full \"good\" or \"excellent\", among them G_140728_1, and gives I_170519_2 the letter M, which is not explained.")
assert 'M, which' in F[1]['statement']
F[2]['statement']="The paper's unit list counts one GPi neuron twice, G_140728_1 channels 1 and 2 (99% of spikes within 0.1 ms in 000947). Both are in Gaia_Analy.mat as separate units, so the neuron counts twice among the single units. It is the neuron of the first pair in the finding on shared spikes in 000947."
i=next(i for i,f in enumerate(F) if f['statement'].startswith('The stored onsets do not follow'))
F[i]['statement']="The stored onsets do not follow the Methods in one point, and use a rule the Methods do not give in another. The baseline trend is fitted from -1500 ms to the median cue of the direction, where the Methods subtract the trend of the 700 ms control period. On the deposit's own functions, the longer fit gives 96% or more of the onsets it finds within 1 ms of the stored ones, and the 700 ms fit 15 to 17%. The ISI functions are made only from the spikes between -1500 and +1000 ms, and a trial's gaps before its first spike and after its last are filled with the mean interval. This rule gives back the stored functions from the deposit's spike times (median r 1.00000). With ISI functions from the whole spike train and the Methods' trend, 000947 gives 162 VLa decreases at a median of -80 ms, and with both of the deposit's rules 96 at -108 ms, the printed median. Which version is used changes the outcome of eight claims (increases-most-common, increases-nominally-more-in-vla, directional-units, figs6b-form-consistent-across-directions, fig3a-vla-leads-gpi, fig3c-vla-decr-lead-gpi-incr, figs8df-ten-percent-latencies and figs9-latency-magnitude)."
i=next(i for i,f in enumerate(F) if f['statement'].startswith('Gaia_MvtSum.mat and Isis'))
a="All can be computed for the sessions that are in 000947."; assert a in F[i]['statement']
F[i]['statement']=F[i]['statement'].replace(a,"Of the 225 sessions that lack one, 186 are in 000947 with a trial table, from which it can be computed.")
i=next(i for i,f in enumerate(F) if f['statement'].startswith('The pair data of the deposit')); print('pair finding',i+1)
a="About 59 pairs then involve units that the list does not have, and no pair can be traced to its units."; assert a in F[i]['statement']
F[i]['statement']=F[i]['statement'].replace(a,"Counting a pair once in every file it shares gives 390. Nothing in the files says where the other pairs come from, and no pair can be traced to its units.")
F.append(dict(kind='methods_unavailable',statement="The Methods do not say what the ISI function holds before a trial's first spike and after its last. The deposit's stored functions fit gaps filled with the mean over time of the across-trial mean interval. Question for the authors. Is that what was done, and was it intended? It lowers the number of decreases found in VLa and sets their median onset, on which the lead of VLa decreases over GPi increases and the correlation of their size with latency depend.",notebook='units_and_responses.ipynb',output='isi-reading'))
# notebooks: text outside the results
u=N['units_and_responses']; p=N['pairs']
rep(u,14,'''"slope", all(''','''"control slope", all(''')
rep(u,14,'''for d in (0, 1)))''' if False else '''.CntlSlope[j, d].B) for d in (0, 1)))''','''.CntlSlope[j, d].B) for d in (0, 1)), "| onsets of increases, left and right:", s.on_ind[i], "against", s.on_ind[j])''')
k=len(u['cells'])-1
assert ''.join(u['cells'][k]['source']).startswith('## Summary')
def row(d,k,c,old,new): rep(d,k,f"| `{c}` | {old}",f"| `{c}` | {new}")
row(u,k,'increases-most-common','Partially reproduced |  |','Partially reproduced (reproduced proposed) | yes |')
row(u,k,'increases-nominally-more-in-vla','Not reproduced |','Not reproduced (partially reproduced proposed) |')
row(u,k,'figs6b-form-consistent-across-directions','Partially reproduced | yes |  |','Partially reproduced (reproduced proposed) | yes |  |')
row(u,k,'fig3c-vla-decr-lead-gpi-incr','Not reproduced |  |','Not reproduced | yes |')
row(u,k,'latency-no-direction-difference','Reproduced | yes |','Reproduced |  |')
row(u,k,'figs8df-ten-percent-latencies','Not reproduced | yes |  |','Not reproduced (partially reproduced proposed) | yes |  |')
row(u,k,'figs9-latency-magnitude','Not reproduced | yes |  |','Not reproduced (partially reproduced proposed) | yes |  |')
s=''.join(u['cells'][k]['source'])
a=s.index("- Onsets follow the Methods"); b=s.index("What was found about the datasets:")
s=s[:a]+'''- Onsets follow the Methods, with the trend of the 700 ms before the median cue subtracted, and ISI functions use the whole spike train. The deposit's stored onsets used a longer fit, and its ISI functions only the spikes in the window, with the gaps at a trial's ends filled by the mean interval. The variant "R as deposit" follows both.

How much that matters. The rule found for the deposit's mean functions gives them back from its own spike times (median r 1.00000). Run on them with its longer fit, the detection finds 555 of its 567 increases and 277 of its 312 decreases, 96% or more of them within 1 ms of the stored onset, although 35 stored decreases are not found. The outcome of eight claims depends on these choices, as the cell `isi-reading` prints.

| Claim | R, whole spike train, Methods' trend | Longer trend ("R fit all") | Deposit's ISI functions, Methods' trend ("R window") | Both ("R as deposit") |
|---|---|---|---|---|
| `increases-most-common` | Partially reproduced | Partially reproduced | Reproduced | Reproduced |
| `increases-nominally-more-in-vla` | Not reproduced | Partially reproduced | Partially reproduced | Reproduced |
| `directional-units` | Partially reproduced | Partially reproduced | Partially reproduced | Reproduced |
| `figs6b-form-consistent-across-directions` | Partially reproduced | Reproduced | Reproduced | Reproduced |
| `fig3a-vla-leads-gpi` | Reproduced | Not reproduced | Reproduced | Reproduced |
| `fig3c-vla-decr-lead-gpi-incr` | Not reproduced | Not reproduced | Not reproduced | Reproduced |
| `figs8df-ten-percent-latencies` | Not reproduced | Not reproduced | Partially reproduced | Partially reproduced |
| `figs9-latency-magnitude` | Not reproduced | Not reproduced | Partially reproduced | Reproduced |

The outcomes are those of the first column, which the second verification round agreed with. The third column is the better supported reading, as the Methods give the trend and the deposit shows how the ISI functions were made. Where it changes an outcome, the change is proposed for a third round.

'''+s[b:]
a=s.index("The core finding, that VLa changes"); b=s.index("A failure to reproduce here may")
s=s[:a]+'''Whether VLa changes precede GPi changes depends on the comparison and on the method.

- VLa increases lead GPi decreases in every variant, clearly in animal G and not significantly in I.
- The lead over all changes is significant in the main reading (p = 0.021), and more so with the deposit's ISI functions (p = 0.002). It is not with the longer trend alone (p = 0.072), with all of 000947's own units (p = 0.38) or in animal I.
- VLa decreases do not lead GPi increases when the ISI functions use the whole spike train. With onsets at 10% of the peak they follow GPi increases by 20.5 ms (p = 0.010), the order that gating predicts. With the deposit's ISI functions that lag is gone (a lead of 4.0 ms, p = 0.49), and with its longer trend as well the lead at the standard onsets is that of the paper (-108.0 against -59.0 ms, p = 0.017).

'''+s[b:]
s=s.replace("In the deposit, two Isis records hold the SDF of another unit,","In the deposit, two Isis records hold the spike times and SDF of another unit,")
u['cells'][k]['source']=s.splitlines(True)
k=len(p['cells'])-1
row(p,k,'figs12-gpi-gpi-synchrony-low','Partially reproduced |  |','Partially reproduced | yes |')
rep(p,k,"so most of the difference lies with units outside that list and not with the three that are missing.","so the three missing units explain 3 of the difference. Counting a pair once in every file it shares gives 390 and does not explain the rest, whose origin the deposit does not show.")
rep(p,k,"and hold about 59 more pairs than its unit list can form.","and hold 59 more pairs than its unit list can form (433 against 374).")
rep(p,k,"A small one after pauses is" if False else "a small one after pauses is, and it is lost when the shuffled events are kept inside rest.","a small one after pauses is, and it is lost when the shuffled events are kept inside rest. What is left then is a crossing of 6 to 20 ms after burst onsets, near 780 ms.")
for n,d in N.items(): save(n,d)
open(P,'w').write(yaml.dump(A,sort_keys=False,width=105,allow_unicode=True))
from collections import Counter
print(Counter(o['outcome'] for o in A['outcomes']),sum(bool(o.get('assumed')) for o in A['outcomes']),len(F))
E
python3 $TMPDIR/ed5.py
```

```
Exit code 1
pair finding 27
Traceback (most recent call last):
  File "/tmp/claude-1001/ed5.py", line 101, in <module>
    row(u,k,'increases-nominally-more-in-vla','Not reproduced |','Not reproduced (partially reproduced proposed) |')
    ~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/ed5.py", line 99, in row
    def row(d,k,c,old,new): rep(d,k,f"| `{c}` | {old}",f"| `{c}` | {new}")
                            ~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "<string>", line 5, in rep
AssertionError: (123, 2, '| `increases-nominally-more-in-vla` | Not reproduced |')
```

**Agent**

Nothing was saved, since the script writes only at the end. I'll fix the ambiguous row, and also one of my own counts: five of the six pairs are rated good or excellent, not four.

**Agent calls Bash**

```bash
sed -i "s/'increases-nominally-more-in-vla','Not reproduced |','Not reproduced (partially reproduced proposed) |')/'increases-nominally-more-in-vla','Not reproduced | yes |  |','Not reproduced (partially reproduced proposed) | yes |  |')/; s/rates four of the six pairs in full/rates both units of five of the six pairs/" $TMPDIR/ed5.py; python3 $TMPDIR/ed5.py && python3 $TMPDIR/dump.py $PWD/entries/schwab-2020/units_and_responses.ipynb 123 124 | tail -60; sed -n 1,40p transcripts/schwab-2020/verifier-2.md; python3 -c "
import yaml;print(yaml.safe_load(open('attempts/schwab-2020-02.yaml'))['verifications'][0]['by'])"
```

```
pair finding 27
Counter({'reproduced': 28, 'partially_reproduced': 10, 'not_reproduced': 8, 'blocked': 1}) 21 30
| `behavior-error-rates` | Partially reproduced | yes |  |
| `figs3-emg-onset` | Reproduced | yes |  |
| `mvt-responsive-fraction` | Partially reproduced |  |  |
| `monophasic-more-in-vla` | Reproduced |  |  |
| `increases-most-common` | Partially reproduced (reproduced proposed) | yes |  |
| `increases-nominally-more-in-vla` | Not reproduced (partially reproduced proposed) | yes |  |
| `fig2c-population-increase` | Reproduced |  |  |
| `integrated-change-positive` | Reproduced |  |  |
| `directional-units` | Partially reproduced | yes |  |
| `figs6a-population-no-direction-effect` | Reproduced |  |  |
| `figs6b-form-consistent-across-directions` | Partially reproduced (reproduced proposed) | yes |  |
| `figs6c-integrated-change-correlated` | Reproduced |  |  |
| `figs6d-polarity-similar` | Reproduced |  |  |
| `fig3a-vla-leads-gpi` | Reproduced | yes |  |
| `fig3b-gpi-decr-lag-vla-incr` | Reproduced | yes |  |
| `fig3c-vla-decr-lead-gpi-incr` | Not reproduced | yes |  |
| `gating-conflict-fraction` | Reproduced |  |  |
| `latency-no-direction-difference` | Reproduced |  |  |
[... 84 more lines not kept]
```

**Agent**

Now the README, the reader question and the round-2 record, then the clean run.

**Agent calls Bash**

```bash
cat > $TMPDIR/ed6.py <<'E'
import json,yaml,re
# summary wording
p='entries/schwab-2020/units_and_responses.ipynb'; s=open(p).read()
a="- VLa increases lead GPi decreases in every variant, clearly in animal G and not significantly in I."
assert s.count(a)==1; s=s.replace(a,"- At the standard onsets VLa increases lead GPi decreases in every variant over both animals, clearly in animal G and not significantly in I."); open(p,'w').write(s)
# README
p='entries/schwab-2020/README.md'; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
rep("19 of the\noutcomes rest","21 of the\noutcomes rest")
for c,o,n in (('increases-most-common','Partially reproduced |  |','Partially reproduced (reproduced proposed) | yes |'),('increases-nominally-more-in-vla','Not reproduced |','Not reproduced (partially reproduced proposed) |'),
 ('figs6b-form-consistent-across-directions','Partially reproduced |','Partially reproduced (reproduced proposed) |'),('fig3c-vla-decr-lead-gpi-incr','Not reproduced |  |','Not reproduced | yes |'),
 ('latency-no-direction-difference','Reproduced | yes |','Reproduced |  |'),('figs8df-ten-percent-latencies','Not reproduced |','Not reproduced (partially reproduced proposed) |'),
 ('figs9-latency-magnitude','Not reproduced |','Not reproduced (partially reproduced proposed) |'),('figs12-gpi-gpi-synchrony-low','Partially reproduced |  |','Partially reproduced | yes |')):
    rep(f'| `{c}` | {o}',f'| `{c}` | {n}')
rep("## Checks of the data","""Five changes of outcome are proposed for a third verification round. The paper does not say what its ISI functions hold
before a trial's first spike and after its last. The outcomes assume the whole spike train, and the deposit's stored functions
turn out to be made in another way, which moves these five claims.

## Checks of the data""")
rep("- Trial times, durations, sampling rates and spike times are in plausible ranges. Spikes lie within the recordings.","- Sampling rates and recording durations are in plausible ranges, and spikes lie within the recordings. Trial times are not\n  all plausible. In 279 trials of Isis the movement starts before the go cue, and valid reaction times reach -2.48 s.")
rep("- The detection of onsets is run on the deposit's own mean functions and compared with its stored onsets.","- The deposit's mean functions are made again from its own spike times, which gives them back, and the detection of onsets is\n  run on them and compared with the stored onsets.")
open(p,'w').write(s)
# question
p='questions/schwab-2020.yaml'; s=open(p).read().rstrip('\n')+'''
- claim: ccf-sensitivity
  asked: 2026-12-26
  question: The criterion says that the number of pairs kept at c0 of 0.3 or less (427) fits the printed
    n of 388 and 216. All 432 pairs fit better, since 90% and 50% of 432 are 388.8 and 216.0, and of
    427 are 384.3 and 213.5. The c0 values stored in the deposit also come nearer the printed 20.1, 10.5
    and 6.1% over all pairs (20.1, 10.4 and 6.1%) than over the pairs kept (19.8, 10.3 and 6.1%). Should
    the criterion name reading (b), all pairs, as the one the printed numbers fit?
  passage: Results, Correlated activity in GPi-VLa cell pairs is rare and unbiased, paragraph 3, "it was
    possible to detect correlations smaller than 20.1% of baseline rate in 90% of pairs (n = 388) and
    correlations smaller than 10.5% in 50% of pairs (n = 216)".
  why: Either reading counts, so the outcome does not change under the claim's seed. Over all pairs 000947
    gives 19.0, 10.0 and 5.75%, and over the pairs kept 18.15%, within 0.06 points of the lower bound of
    18.09. At seed + 4000 only the reading over all pairs is within tolerance (18.5 against 18.0%).
'''
s=s.replace("# Questions from attempt schwab-2020-02 (author revision after verifier round 1, 2026-12-26) about","# Questions from attempt schwab-2020-02 (author revisions after verifier rounds 1 and 2, 2026-12-26) about")
open(p,'w').write(s); yaml.safe_load(s)
# round 2
P='attempts/schwab-2020-02.yaml'; A=yaml.safe_load(open(P).read()); O={o['claim']:o['outcome'] for o in A['outcomes']}
AG="It agrees with all 47 outcomes and gives no separate reason for this one."
PROP="It keeps the outcome this round agreed with. A change to {} is proposed, as the deposit's ISI functions can now be made exactly and replace the assumption of the whole spike train. "
R={
'unit-link':(None,"The pointer to \"the problems above\" now names the finding."),
'table1-ap-width':("Thin. Only pairing (a)(i) passes, with GPi at 0.263 against a limit of 0.264. Three of eight other windows fail (u[34]). Round 1 assumed pairing (a)(ii), and this round assumes (a)(i). Each time it was the only pairing that passed. \"Min-to-max\" supports (a)(i), but the deviation should say the choice changed after the results were seen.","The deviation and the result now say that the pairing was changed after its results were seen, and that each was the only one within tolerance at the time."),
'hold-period-ramps':("\"Every reading agrees.\" In the main reading the signs of the slopes differ between areas (p = 0.01, u[37]), where the paper has p > 0.27. The criterion does not use this test, but it should be reported.","Reported, with the values of the other readings (p = 0.12 and 0.13)."),
'monophasic-more-in-vla':("The variant \"R as deposit\" is not the deposit's method, and the same overstatement is in u[56] (\"so these account for\").","The variant now follows the deposit's construction exactly, as finding-deposit-methods shows, and the sentence is written again with its numbers (88.8 and 93.2%)."),
'increases-most-common':(None,PROP.format('reproduced')+"The outcome is now marked `assumed`, as it depends on the ISI function."),
'increases-nominally-more-in-vla':("The overstatement about the deposit's ISI functions is also in u[62]. The longer trend is well established; the ISI part is not.",PROP.format('partially reproduced')+"The sentence is written again with the new numbers."),
'directional-units':("The overstatement about the deposit's ISI functions is also in u[71]. The longer trend is well established; the ISI part is not.","The variant now follows the deposit's construction exactly. It takes both of the deposit's choices to bring VLa within tolerance (30.9%), and the sentence says so."),
'figs6b-form-consistent-across-directions':(None,PROP.format('reproduced')),
'fig3a-vla-leads-gpi':("Thin. p = 0.021. It is lost with the longer trend (0.072) and with 000947's own units (0.38) (u[87]).","The summary now names both losses. The variants with the deposit's ISI functions are added (p = 0.002 in each)."),
'fig3b-gpi-decr-lag-vla-incr':(None,"With the deposit's functions made exactly, this claim is reproduced under both of its choices, and the deviation on them is removed."),
'fig3c-vla-decr-lead-gpi-incr':("The variant finds 83 VLa decreases and the deposit has 113 (u[93]).","With the deposit's construction made exactly the variant finds 96, and its lead is that of the paper (-108.0 against -59.0 ms, p = 0.017). The notes say so, and the outcome is marked `assumed`. With the trend of the Methods the lead is not significant (p = 0.060), so no change is proposed."),
'gating-conflict-fraction':("\"most latency differences are longer than 50 ms\". No output shows this.","The share is now printed (79.3% are of 50 ms or more) and the sentence quotes it."),
'latency-no-direction-difference':(None,"With the deposit's functions made exactly, no combination of trend and ISI function changes this outcome. `assumed` and its deviation are removed."),
'figs8df-ten-percent-latencies':("With 10% onsets, VLa decreases follow GPi increases by 20.5 ms (p = 0.0099, u[105]). That is the order gating predicts.",PROP.format('partially reproduced')+"The summary now names the 20.5 ms lag."),
'figs9-latency-magnitude':(None,PROP.format('partially reproduced')+"The notes say that the correlation is absent when the decreases are measured in spikes/s."),
'ccf-sensitivity':("Thin. Passes at 3 or 4 lags and fails at 5. One seed fails (p[9]). The width is now fitted to the deposit alone. It comes out at 4 lags for whole recordings and 6 for the other periods. The paper describes one procedure, so the model is probably not exactly the authors'. The claims file says the 427 kept pairs fit the printed n of 388 and 216. All 432 pairs fit better. \"The deposit's stored c0 gives 19.8, 10.3 and 6.1%, as printed.\" The printed values are 20.1, 10.5 and 6.1.","The sentence is corrected, the values over all 432 pairs are given, and the pairs meant are asked as a question to a reader. The notes say that the model is probably not exactly the paper's."),
'ccf-direction-specific':("Thin. p = 0.059, and 0.044 at one seed (p[19]).","The notes already say so. No change."),
'figs12-gpi-gpi-synchrony-low':("Thin. Depends on removing one pair. One seed gives 12.7% (p[31]). Should carry `assumed: true`. The claims file counts each record as a unit, and dropping the pair changes the outcome. The deviation does state this.","Marked `assumed`. The peak of that pair's CCF is printed (10.87), against 0.14 for the largest stored GPi-GPi pair, which supports leaving it out."),
'fig5-vla-decrease-after-gpi-bursts':("Thin. With shuffled events kept inside rest, the pause effect disappears. \"Partial\" then rests on burst onsets crossing at 779 ms by 0.11 points. With rest-only rates as well, nothing crosses, which would be not reproduced (p[51]). \"the average after pauses stays above the band by 0.68 points\". It stays above the band's lower edge. The variant is shown, but the main analysis keeps the biased surrogates.","The variant is now run under all five seeds with 400 surrogates. The average after pauses never falls below the band, and the one after burst onsets does under every seed, for 6 to 20 ms at 776 to 783 ms. The criterion still gives partially reproduced, so no change is proposed. The result says that this is not the decrease the paper describes, that nothing crosses with rest-only rates as well, and the wording on the lower edge is corrected."),
'fig5d-pauses-follow-bursts':("The \"before\" period of `fig5d-pauses-follow-bursts` is not defined. The author has raised it as a question.","No change."),
'gpi-burst-pause-durations':("Thin. The reading was first chosen by its result, as the record says.","No change."),
'fig1-vla-localization':("My request for a listing of the NWB contents is also met (u[5]), and it supports the blocked outcome.","No change."),
'fig6-simulation':("The `fig6-simulation` axis is off by one sample. The author has raised it as a question.","No change."),
'fig4-noise-corr-rare':("Resolved as far as possible. A rule of 8 spikes per trial keeps the deposit's shares, and the two-sided test gives the printed p-values (p[35], p[37]).","No change."),
'table2-ccf-fraction':("The jitter test is resolved by the null from the recordings (p[16]).","No change."),
'figs3-emg-onset':("The EMG control period is resolved.","No change."),
}
assert set(R)<=set(O)
res=[]
for c,o in O.items():
    r=R.get(c,(None,"No change."))
    res.append(dict(claim=c,agrees=True,outcome=o,reason=r[0] or AG,response=r[1]))
fin=[dict(finding=1,agrees=False,severity='major',reason="Shown, rows 70 and 85 repeat the SDFs of rows 69 and 84. The sort code is a in `RespSDFIncr` and b in `RespISIIncr`, and the ISI functions are not repeated. Not shown by the cell, the channel of rows 69 and 84, and that values derived from the SDFs are wrong. I would give `major`. The sort codes of the two tables disagree, and that is how the cell finds the problem, so the files do show it. An analysis that joins by row would still go wrong silently.",response="Changed to `major`. The cell now prints the channel and sort code of rows 69 and 84, and which other fields repeat (the spike times and control slopes in both, the onsets of increases in row 70 alone). The statement claims no more than that."),
 dict(finding=2,agrees=True,reason="Shown, all six pairs, their shares (88 to 100%), the expected 2.9 to 7.9%, and the 42% case. Not shown, \"No label in the units tables marks them.\" A `unit_quality_post_sorting` column exists (u[5]), but its values are never printed. The rating depends on this, so they should be printed. \"One neuron\" is less certain for I_170322_4 11a and 12b (88%), and for I_170519_2, where one unit has twice the spikes of the other. `critical` is right, provided the quality column does not flag these units.",response="The column is now printed. It rates both units of five of the six pairs good or excellent. I_170519_2 has the letter M in both, and I_160622_2, which shares 42%, the letter F; neither letter is explained. No value marks two units as the same, so `critical` is kept. The two weaker cases are named in the statement."),
 dict(finding=3,agrees=True,reason="Shown, 99.0% of spikes coincide within 0.1 ms, and both units are in the list. Contradicted, that it counts \"as a pair of GPi units with itself\". The deposited GPi-GPi data do not appear to hold this pair. That clause should be removed. `critical` is right for the unit list. It is the same neuron as in finding 2, seen in the other dataset.",response="The clause is removed, and the statement says that it is the neuron of finding 2.")]
A['verifications']=A['verifications'][:1]+[dict(date='2026-12-26',kind='agent',by=A['verifications'][0]['by'],
 reviewed="Round 2. The full executed notebooks with their conclusions and summaries, the helper module, the attempt record, the README and the questions, as revised after round 1. Cells are cited as u[n] in units_and_responses.ipynb and p[n] in pairs.ipynb, as numbered in those copies. The report is transcripts/schwab-2020/verifier-2-report.md.",results=res,findings=fin)]
open(P,'w').write(yaml.dump(A,sort_keys=False,width=105,allow_unicode=True))
E
python3 $TMPDIR/ed6.py && date -u && python3 tools/entry.py check entries/schwab-2020; grep -n -i "\brather\b\|—\|–" entries/schwab-2020/*.md entries/schwab-2020/*.ipynb entries/schwab-2020/schwab.py attempts/schwab-2020-02.yaml questions/schwab-2020.yaml | cut -c1-160
```

```
Sat Dec 26 06:02:07 UTC 2026
0 error(s)
```

**Agent**

The check passes. I'll replace my placeholder reason with the verifier's own sentence, then do the clean run (about 35 minutes; it has to be the official run of both notebooks).

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml
P='attempts/schwab-2020-02.yaml'; A=yaml.safe_load(open(P))
for r in A['verifications'][1]['results']:
    if r['reason'].startswith('It agrees with all 47'): r['reason']='"I agree with all 47 outcomes."'
open(P,'w').write(yaml.dump(A,sort_keys=False,width=105,allow_unicode=True))
E
python tools/entry.py all entries/schwab-2020 2>&1 | tail -15; date -u
```

```
Installed kernelspec registry-schwab-2020 in executed/schwab-2020/.venv/share/jupyter/kernels/registry-schwab-2020
0 error(s)
pass  units_and_responses.ipynb  (153 s)
pass  pairs.ipynb  (1083 s)
Sat Dec 26 06:23:10 UTC 2026
```

**Agent**

The clean run passes. Now I'll check the conclusions against the executed outputs.

**Agent calls Bash**

```bash
python3 - <<'E'
import json
def out(c): return ''.join(''.join(o.get('text',[])) for o in c.get('outputs',[]))
E={n:json.load(open(f'executed/schwab-2020/{n}.ipynb')) for n in('units_and_responses','pairs')}
def tag(n,t): return next(c for c in E[n]['cells'] if t in (c['metadata'].get('tags') or []) and c['cell_type']=='code')
U,P='units_and_responses','pairs'
print(out(tag(U,'finding-deposit-duplicate-sdf'))); print(out(tag(U,'isi-reading')))
print([l for l in out(tag(P,'finding-deposit-pair-count')).splitlines() if 'once in' in l])
print([l for l in out(tag(P,'claim:ccf-sensitivity')).splitlines() if 'stand for' in l or l.startswith(('D whole','seed','R, correlation on  4'))])
print('\n'.join(l for l in out(tag(P,'claim:figs12-gpi-gpi-synchrony-low')).splitlines() if 'peak' in l or l.startswith('R, seed')))
t=out(tag(P,'claim:fig5-vla-decrease-after-gpi-bursts')).split('\nR'); print('\n'.join(l.replace('\n    ','\n   ')[:900] for l in t if 'kept inside' in l.split('\n')[0]))
# every number in each Result must be printed somewhere above in its section
import re
for n,d in E.items():
    seen=''
    for c in d['cells']:
        if c['cell_type']=='code': seen+=' '+out(c)
        s=''.join(c['source'])
        if s.startswith('**Result'):
            nums=set(re.findall(r'(?<![\w.])-?\d+\.\d+',s)); pool=[float(x) for x in re.findall(r'-?\d+\.\d+(?:e-?\d+)?|-?\d+',seen)]
            miss=[x for x in nums if not any(abs(abs(p)-abs(float(x)))<=.5001*10**-len(x.split('.')[1]) for p in pool)]
            if miss: print(n,s[:60],miss)
E
python3 tools/entry.py check entries/schwab-2020; ls -la entries/schwab-2020 | tail -8
```

```
Isis_Analy.mat row 70 I_160623_4 channel 3 | sort code in RespSDFIncr a in RespISIIncr b | its SDF is that of row ['69 (I_160623_4 channel 3 sort a)'] | its ISI function too: False
   the same in both rows of RespSDFIncr: {'evt_spkt': True, 'on_ind': True, 'mean_change': True} control slope True | onsets of increases, left and right: [1570. 1509.] against [1570. 1509.]
Isis_Analy.mat row 85 I_160627_3 channel 12 | sort code in RespSDFIncr a in RespISIIncr b | its SDF is that of row ['84 (I_160627_3 channel 12 sort a)'] | its ISI function too: False
   the same in both rows of RespSDFIncr: {'evt_spkt': True, 'on_ind': False, 'mean_change': False} control slope True | onsets of increases, left and right: [nan nan] against [  nan 1786.]

                                                   R   R fit all    R window R as deposit           D R window, cue both R window, valid b
mvt-responsive-fraction                      partial     partial     partial      partial     partial            partial           partial
monophasic-more-in-vla                    reproduced  reproduced  reproduced   reproduced  reproduced         reproduced        reproduced
increases-most-common                        partial     partial  reproduced   reproduced  reproduced         reproduced        reproduced
increases-nominally-more-in-vla                  not     partial     partial   reproduced  reproduced            partial        reproduced
directional-units                            partial     partial     partial   reproduced  reproduced            partial           partial
figs6b-form-consistent-across-directions     partial  reproduced  reproduced   reproduced  reproduced         reproduced        reproduced
fig3a-vla-leads-gpi                       reproduced         not  reproduced   reproduced  reproduced            partial        reproduced
fig3b-gpi-decr-lag-vla-incr               reproduced  reproduced  reproduced   reproduced  reproduced            partial        reproduced
fig3
[... 64 more lines not kept]
```

**Agent calls Bash**

```bash
rm -r entries/schwab-2020/__pycache__; python3 tools/entry.py check entries/schwab-2020; python3 -c "
import yaml;A=yaml.safe_load(open('attempts/schwab-2020-02.yaml'));v=A['verifications']
print(len(v),len(v[1]['results']),[(f['finding'],f['agrees']) for f in v[1]['findings']],[(o['claim'],o['outcome'],o['proposed']['outcome']) for o in A['outcomes'] if 'proposed' in o])"; date -u
```

```
0 error(s)
2 47 [(1, False), (2, True), (3, True)] [('increases-most-common', 'partially_reproduced', 'reproduced'), ('increases-nominally-more-in-vla', 'not_reproduced', 'partially_reproduced'), ('figs6b-form-consistent-across-directions', 'partially_reproduced', 'reproduced'), ('figs8df-ten-percent-latencies', 'not_reproduced', 'partially_reproduced'), ('figs9-latency-magnitude', 'not_reproduced', 'partially_reproduced')]
Sat Dec 26 06:23:39 UTC 2026
```

**Agent**

Round 2 of the review of `schwab-2020-02` is answered and recorded. The clean run passed (3 and 18 minutes), the entry check gives 0 errors, and nothing is committed.

## Outcomes
**No outcome changed.** The verifier agreed with all 47: 28 reproduced, 10 partially reproduced, 8 not reproduced, 1 blocked.

**Five changes are proposed for round 3.** The paper doesn't say what its interspike-interval (ISI) functions hold before a trial's first spike and after its last. I had assumed the whole spike train.

I found the rule that recreates the deposit's stored ISI functions from its own spike times (median r 1.00000). It uses only spikes inside the window and fills the gaps with the mean interval. Applied to every claim on detected changes, with the 700 ms trend from the Methods kept, it moves these five:

| Claim | Now | Proposed |
|---|---|---|
| `increases-most-common` | partially reproduced | reproduced |
| `figs6b-form-consistent-across-directions` | partially reproduced | reproduced |
| `increases-nominally-more-in-vla` | not reproduced | partially reproduced |
| `figs8df-ten-percent-latencies` | not reproduced | partially reproduced |
| `figs9-latency-magnitude` | not reproduced | partially reproduced |

- **How it was found:** the rule came from comparing functions, not outcomes. I did see its effect on the claims before proposing, and the record says so.
- **`fig3c-vla-decr-lead-gpi-incr`:** 000947 gives the paper's lead of VLa decreases (-108 against -59 ms, p = 0.017) only when the deposit's longer trend is used as well. No change is proposed there.

## Corrected or added
- **Core-finding sentence:** rewritten to name the 10%-onset result, where VLa decreases follow GPi increases by 20.5 ms, and the cases where the overall lead is lost.
- **Assumptions:** now 21 outcomes. Three were added, including `figs12-gpi-gpi-synchrony-low` as asked. `latency-no-direction-difference` was removed because neither choice changes it.
- **`table1-ap-width`:** the deviation now says the pairing was changed after its results were seen.
- **`fig5-vla-decrease-after-gpi-bursts`:** the unbiased surrogates now run under five seeds. Only a 6 to 20 ms crossing near 780 ms remains, so it stays partial on very weak evidence.
- **Critical findings:**
  - Finding 1 is lowered to `major`, as the verifier rated it.
  - Finding 2 stays `critical`; the quality column is now printed and doesn't mark the duplicate units.
  - Finding 3 loses the clause the deposit contradicts.
- **Also new:** a finding asking the authors about the ISI rule, and a reader question on which pairs `ccf-sensitivity` means.
- **Smaller points:** the other unsupported sentences in the report are corrected.

## Not done
- **Main burst analysis:** it keeps the original surrogates, with the unbiased version shown as a variant.
- **59 extra pairs in the deposit:** still unexplained. Counting pairs once per file gives 390, not 433.
- **35 stored decreases:** the detection code still doesn't recover them.

## End of run

51 turns, 39 minutes, $5.13 at API prices, result: success.
