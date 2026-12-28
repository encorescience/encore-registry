# okubo-2015 · author-revise-2 · run 52200142439

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/okubo-2015/verifier-2-report.md; ls -la entries/okubo-2015 entries/okubo-2015/* paper transcripts/okubo-2015 questions | head -80; wc docs/protocol.md; git status --short entries questions | head
```

```
Mon Dec 28 01:42:03 UTC 2026
# Verifier report, round 2: Okubo et al. 2015 on CRCNS am-3

I read the notebook outputs, `hvc.py`, the claims file, the record, the README and the relevant Methods passages. I did not re-run anything. Cell numbers are 0-based notebook indices, markdown cells included.

The record holds 42 outcomes for the 42 claims: 23 reproduced, 9 partially reproduced, 6 not reproduced, 4 blocked.

## 1. Outcomes

**I agree with 41 of the 42 stated outcomes.** I disagree with one outcome and with one blocked reason.

- **ed2qr-pairs-independent: I still say not_reproduced; the record says partially_reproduced.**
  - Both quantities that carry the claim miss tolerance by a wide margin: r² is 0.119 against 0.072, and MI is 0.083 against 0.056 bits. With 10 ms bins they are 0.139 and 0.098 (cell 43).
  - Only the pair count fits, and it says nothing about independence.
  - The criterion defines no partial band. The disagreement is recorded fairly.
- **ed5-shared-acoustic-difference: I agree it is blocked, but not with the reason `not_runnable`.**
  - The criterion does not require the Sound Analysis Pro program. It says "the author uses an implementation of the SAP features and states its parameters".
  - The record says a reimplementation "was not attempted in this run". That means the work was not done, not that it could not be run.

**Outcomes changed since round 1**
[... 180 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (37.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/747cf5b6-2d43-4f3a-8f67-cc1c3386479a/tool-results/bo7rky0jo.txt

Preview (first 2KB):
# Protocol for an attempt

Version: `pilot-14`. Record this version in the attempt's provenance.

This is what agents, or people, do to attempt a target and deposit the
result. A target is a dataset in a public archive and a paper it names. How
each archive's datasets are named, versioned and read is in
[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
([pilot notes](pilot-notes.md)); the reasons for the rules are there.

An attempt has three roles, each a separate run with a separate context:

- The **reader** reads the paper and writes the claims file: every finding,
  and how each is to be tested, taken from the paper. A second reader checks
  it against the paper. Readers never see the dataset's data.
- The **author** tests the claims on the dataset. It reads the paper to
[... 19 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 45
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
[... 584 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/okubo-2015/README.md entries/okubo-2015/entry.yaml; grep -rl "okubo-2015" --include=* . --exclude-dir=.git --exclude-dir=transcripts | head -20; ls transcripts/okubo-2015; ls data* ~/data 2>/dev/null | head
```

```
# Okubo, Mackevicius, Payne, Lynch & Fee (2015) from CRCNS am-3

Tests the findings of [Okubo et al. (2015)](https://doi.org/10.1038/nature15741), "Growth and splitting of neural
sequences in songbird vocal development", on [CRCNS am-3](https://doi.org/10.6080/K01N7Z2Z), which holds the spike
times and syllable segments of 1,125 HVC projection neurons recorded in 32 juvenile zebra finches during singing.
The adult neurons the paper adds from earlier recordings are not in it. The model claims run a Python port of the
paper's own model code.

| Claims | Outcome |
|---|---|
| Neuron counts, stages and ages; protosyllable participation; latency shift from subsong to later stages; bird 1's protosequence; HVCRA and HVCX alike | Reproduced (7) |
| Shared and specific neurons of bird 1 early and late; shared fraction falling across birds and in bird 2; B/D sharing in bird 1; bias; shared proportions of HVCRA and HVCX; the IBI of shared and specific neurons; bird 2 before beta | Reproduced, resting on a rule standing in for the paper's visual window adjustment or on another stated assumption (9) |
| Locking and rhythm rising through development; protosequence latencies; coverage; simultaneous pairs; latency correlations of bird 1; totals over all pairs; skipping cycles; bird 2 after beta | Partially reproduced (9) |
| Subsong locking (19 of 39); rhythmic neurons in subsong and the protosyllable stage; bout-related counts; latency correlations of the other pairs; bird 4's protosyllable-stage rhythms | Not reproduced (5) |
| Burst width against adults (adult neurons missing); bird 3's phase analysis and the motif strategy (bird 3's labels missing); acoustic differences (Sound Analysis Pro) | Blocked (4) |
| Model (8 claims) | 7 reproduced, 1 not reproduced (three-group motif strategy) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

[... 70 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/okubo-2015/hvc.py"
}
```

```
1	"""Loading and measures for CRCNS am-3 (Okubo, Mackevicius, Payne, Lynch & Fee 2015, Nature 528,
2	352-357, doi:10.1038/nature15741).
3	
4	Data. `Analysis_files.tar.gz` holds one MATLAB `dbase` structure per neuron (electro_gui format):
5	per song file the syllable segments (`SegmentTimes`, samples at `Fs` = 40 kHz), their labels
6	(`SegmentTitles`), whether each segment is selected for analysis (`SegmentIsSelected`; calls,
7	noise and introductory notes are unselected, data descriptor), the spike times (`EventTimes`) and
8	whether each spike is selected (`EventIsSelected`). `EventTimes` has two rows that hold the same
9	spikes, about 0.1 ms apart (two parts of one spike detector); row 0 is used. The spreadsheet
10	`docs/List_of_HVC_neurons.xls` gives per neuron its bird, date, age (dph), song stage and cell
11	type. Everything is streamed from the public bucket into memory; nothing is written to disk.
12	
13	Where parameters come from is said at each constant below.
14	"""
15	from __future__ import annotations
16	
17	import collections
18	import io
19	import re
20	import tarfile
[... 872 more lines not kept]
```

**Agent**

Now the notebook and record.

**Agent calls Bash**

```bash
python3 - <<'E' > $TMPDIR/nb.txt
import json
nb=json.load(open('executed/okubo-2015/reproduce_okubo_2015.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"\n#### CELL {i} {c['cell_type']} {c['metadata'].get('tags','')}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[]))
        if t: print('---- OUT'); print(t)
E
wc $TMPDIR/nb.txt; echo $TMPDIR; wc attempts/okubo-2015-01.yaml; ls executed/okubo-2015; ls questions/okubo* claims/okubo*; which python; python --version; nproc; free -g|head -2
```

```
2542  27555 200216 /tmp/claude-1001/nb.txt
/tmp/claude-1001
 1124 11447 75063 attempts/okubo-2015-01.yaml
reproduce_okubo_2015.ipynb
result.json
ls: cannot access 'questions/okubo*': No such file or directory
claims/okubo-2015.yaml
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python
Python 3.13.18
4
               total        used        free      shared  buff/cache   available
Mem:              15           1          11           0           3          14
```

**Agent calls Read**

```json
{
 "file_path": "attempts/okubo-2015-01.yaml",
 "limit": 620
}
```

```
1	schema_version: 3
2	id: okubo-2015-01
3	datasets:
4	- archive: crcns
5	  id: am-3
6	  version: unversioned
7	  doi: 10.6080/K01N7Z2Z
8	  relation: primary
9	paper: doi:10.1038/nature15741
10	date: '2026-11-09'
11	entry: okubo-2015
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-5
19	    protocol: pilot-14
20	  runner:
[... 600 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/okubo-2015-01.yaml",
 "offset": 605
}
```

```
605	- claim: ed5-shared-acoustic-difference
606	  outcome: blocked
607	  blocked_by: not_runnable
608	  notes: 'The acoustic test computes eight Sound Analysis Pro features (refs 51 and 55) in 1 ms steps after each
609	    burst of every shared neuron, from the sound files in the per-bird raw archives (birds 1 to 6, about 30 GB compressed;
610	    to3965 alone 12.5 GB, streamed at about 30 MB/s here, so 15 to 20 min for all six before decompression). Sound Analysis
611	    Pro is Windows software that cannot be installed in the locked environment, the paper names no other implementation
612	    of its features, and a reimplementation was not attempted in this run. The part without sound was tested: the
613	    pairs hold 16 shared HVCRA and 116 shared HVCX neurons (24 and 120 in the paper); counting a neuron as obscured
614	    when the 10 to 40 ms window after its burst leaves the syllable in either syllable, 2 and 53 are obscured, leaving
615	    14 and 63 (15 and 61 in the paper); in both syllables, 2 and 34.'
616	  deviations: []
617	  output: claim:ed5-shared-acoustic-difference
618	  notebook: reproduce_okubo_2015.ipynb
619	- claim: ed5-shared-ra-x-proportion
620	  outcome: reproduced
621	  notebook: reproduce_okubo_2015.ipynb
622	  output: claim:ed5-shared-ra-x-proportion
623	  measured:
624	  - 22
[... 501 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,700p $TMPDIR/nb.txt
```

```
<persisted-output>
Output too large (50.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/747cf5b6-2d43-4f3a-8f67-cc1c3386479a/tool-results/bgv46oqah.txt

Preview (first 2KB):
#### CELL 0 markdown 
# Okubo et al. (2015), Growth and splitting of neural sequences in songbird vocal development, on CRCNS am-3

**Paper.** Okubo TS, Mackevicius EL, Payne HL, Lynch GF, Fee MS (2015). Nature 528, 352-357, doi:10.1038/nature15741. The claims file (`claims/okubo-2015.yaml`) was written from the version of record (main text, legends, Methods, Extended Data legends) and the model code of its Supplementary Information.

**Dataset.** CRCNS am-3, "Single-unit extracellular recordings of projection neurons in the premotor cortical area HVC of juvenile male zebra finches during singing", doi:10.6080/K01N7Z2Z, read anonymously from the public bucket `crcnsarchive` under `am-3/live/`. CRCNS data sets are not versioned, so the version is recorded as `unversioned` (docs/archives.md, CRCNS): there is one published state, the `live` folder, and it is the one the data descriptor (version 0.8, 26 Sept 2016) describes. The MD5 sums of the files read, from the data set's `checksums.md5`, are printed below so a later change can be detected. Only `Analysis_files.tar.gz` (per-neuron spike times and syllable segments), `docs/List_of_HVC_neurons.xls` and `docs/List_of_birds.xls` are read; the per-bird raw data archives (sound and voltage, 25 MB to 12.5 GB each) are not needed by any claim that is tested here; 200 MB of bird 1's archive is streamed once, to time it (ed5-shared-acoustic-difference).

**Model.** The model claims run a Python port (`hvcmodel.py`) of the MATLAB model code of the paper's Supplementary Information (`HVCModelCode`), supplied with the paper. For the motif strategy, which that code does not hold, the GitHub repository the code names (github.com/emackev/HVCModelCode) is read at commit 05dc96b and its script `RunHVC_sp
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "agrees\|proposed\|verif" tools/entry.py | head -60; grep -n "ed5-shared-acoustic" -A60 claims/okubo-2015.yaml | head -110
```

```
8:    python tools/entry.py handover entries/<name> # the verifier's package, from the executed copies
35:`handover` builds what a verifier is given in its first round
416:        # A verification round's review of a finding points at the finding by its number in the record.
417:        for r, rnd in enumerate(attempt.get("verifications") or [], 1):
420:                    report.error(where, f"verification round {r} reviews finding {item['finding']}, and the record "
425:        for rnd in (attempt.get("verifications") or [])[1:]:
427:                agreed[r["claim"]] = r.get("outcome") if r.get("agrees") else None
444:            verified = agreed.get(outcome.get("claim"))
445:            if verified and outcome.get("outcome") != verified:
447:                                    f"verification agreed with {verified!r}; record the change under `proposed`, "
448:                                    "and verify it in another round")
692:    """The notebook without the author's conclusions, for a verifier's first round."""
921:- id: ed5-shared-acoustic-difference
922-  statement: Shared neurons burst at times when the two emerging syllables differ significantly in
923-    their acoustics (11 HVCRA and 36 HVCX shared neurons with a significant difference), with no
924-    difference in its size between cell types (P = 0.1).
925-  source: Results, Sequence splitting during syllable formation, paragraph 4; Extended Data Fig. 5;
926-    Methods, Analysis of acoustic features associated with bursts of shared neurons
927-  quote: This shared sequence occurred even at times when there was a significant acoustic
928-    difference between the shared syllables (Extended Data Fig. 5) ... (9 of 24 HVCRA neurons and
[... 53 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 20,
 "limit": 560
}
```

```
20	import matplotlib
21	import matplotlib.pyplot as plt
22	import hvc
23	T0 = time.time()
24	pd.set_option("display.width", 200)
25	pd.set_option("display.max_columns", 40)
26	
27	CLAIMS = [
28	    ("counts-neurons-birds", "tested (juvenile part; adult neurons not public)"),
29	    ("ed1a-stage-age", "tested"),
30	    ("fig1-subsong-locking", "tested"),
31	    ("fig1f-locking-increases", "tested (juvenile stages only)"),
32	    ("fig1f-rhythmic-protosyllable", "tested"),
33	    ("fig1fg-rhythm-increases", "tested (juvenile stages only)"),
34	    ("ed1c-burst-width-rate", "blocked: needs the adult neurons (data_missing); juvenile medians shown"),
35	    ("fig1de-bout-related", "tested"),
36	    ("fig2b-protosequence", "tested"),
37	    ("ed2st-coverage", "tested"),
38	    ("ed2p-probabilistic", "tested"),
39	    ("ed2qr-pairs-independent", "tested"),
[... 540 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 580,
 "limit": 560
}
```

```
580	#### CELL 26 markdown 
581	## fig1fg-rhythm-increases
582	
583	> Both the fraction of rhythmic neurons and the period of the HVC burst rhythm increase through development (correlation with song stage r = 0.28 and r = 0.57, both P < 10^-10).
584	
585	#### CELL 27 code ['claim:fig1fg-rhythm-increases']
586	for rb in "ab":
587	    for rc in "ab":
588	        col = f"rhythmic_{rb}{rc}"
589	        r1, p1 = stats.pearsonr(J[col], J.code)
590	        R = J[J[col] == 1]
591	        r2, p2 = stats.pearsonr(R[f"period_{rb}"], R.code)
592	        print(f"bins {rb}, cepstrum {rc}: rhythmic per stage {J.groupby('code')[col].sum().to_dict()} (total {J[col].sum()}); "
593	              f"r(rhythmic, stage) = {r1:.3f} P = {p1:.1e}; r(period, stage) = {r2:.3f} P = {p2:.1e} (n = {len(R)})")
594	print("expected: r = 0.28 +/- 0.028 and 0.57 +/- 0.057 (with adults), total rhythmic juvenile 727 +/- 72.7")
595	R = J[J.rhythmic_aa == 1]
596	print("mean period (ms) by stage, bins a:", (R.groupby("code").period_a.mean() * 1000).round(1).to_dict(),
597	      "s.e.m.", (R.groupby("code").period_a.sem() * 1000).round(1).to_dict())
598	print("Kruskal-Wallis across juvenile stages, period: H = %.1f, P = %.1e" % stats.kruskal(*[g.period_a for _, g in R.groupby("code")]))
599	print("correlation with age instead of stage: rhythmic r = %.3f, period r = %.3f" % (stats.pearsonr(J.rhythmic_aa, J.age)[0], stats.pearsonr(R.period_a, R.age)[0]))
[... 540 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 1140,
 "limit": 560
}
```

```
1140	           b6_ag      5         2      1      0         0      0                   NaN
1141	           b6_bc      3         2      1      5         3      3                   NaN
1142	           b6_bd      3         2      1      4         3      0                   NaN
1143	           b6_be      3         2      1      5         1      1                   NaN
1144	           b6_bf      3         2      1      3         1      0                   NaN
1145	           b6_bg      3         2      1      0         0      0                   NaN
1146	           b6_cd      5         3      3      4         3      0                   NaN
1147	           b6_ce      5         3      3      5         1      1                   NaN
1148	           b6_cf      5         3      3      3         1      0                   NaN
1149	           b6_cg      5         3      3      0         0      0                   NaN
1150	           b6_de      4         3      0      5         1      1                   NaN
1151	           b6_df      4         3      0      3         1      0                   NaN
1152	           b6_dg      4         3      0      0         0      0                   NaN
1153	           b6_ef      5         1      1      3         1      0                   NaN
1154	           b6_eg      5         1      1      0         0      0                   NaN
1155	           b6_fg      3         1      0      0         0      0                   NaN
1156	
1157	
1158	#### CELL 53 markdown 
1159	## fig3g-bird1-shared-specific
[... 540 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 1700,
 "limit": 850
}
```

```
1700	**Result: partially reproduced, resting on the window adjustment.** Offset-aligned, as Fig. 4h, bird 2 at 65 to 72 dph has 22 shared (22 +/- 2.2) and 19 specific neurons (21 +/- 2.1); onset-aligned, 22 and 21. But the shared neurons' latencies in alpha and beta correlate with r = 0.842 (P = 8.9e-07; 0.844 offset-aligned), below 0.891. Six shared neurons, not one, have a second significant peak in alpha (P < 0.001 for each); leaving all six out gives r = 0.703, leaving out the most significant one 0.832. Leaving out any single neuron gives r from 0.818 to 0.995, so one neuron (to3779_2013-07-07_HVCp-3, alpha 114 ms, beta 29 ms) holds r below the bound; which neuron the paper left out cannot be told. Without the adjustment, 25 shared and r = -0.144; with the margin rule, 20 shared and r = 0.787.
1701	
1702	#### CELL 83 markdown 
1703	## fig4i-bird2-shared-decrease
1704	
1705	> Later in bird 2's development (73 to 84 dph) shared neurons are fewer (4 shared, 28 specific; P = 5 x 10^-4).
1706	
1707	#### CELL 84 code ['claim:fig4i-bird2-shared-decrease']
1708	for e, l in (("b2_ab_early_off", "b2_ab_late_off"), ("b2_ab_early", "b2_ab_late"), ("b2_ab_early_raw", "b2_ab_late_raw"), ("b2_ab_early_margin", "b2_ab_late_margin"), ("b2_ab_early_circ", "b2_ab_late_circ")):
1709	    cl = counts(PT[l])
1710	    print(f"{l}: shared {cl['shared']} (exp 4 +/- 0.4), specific {cl['spec_A'] + cl['spec_B']} (exp 28 +/- 2.8)")
1711	    chi2_2x2(counts(PT[e]), cl, f"{e} vs {l}")
1712	print("paper's counts (22, 21) vs (4, 28): P = %.1e" % stats.chi2_contingency(np.array([[22, 21], [4, 28]]), correction=False)[1])
1713	---- OUT
1714	b2_ab_late_off: shared 4 (exp 4 +/- 0.4), specific 26 (exp 28 +/- 2.8)
1715	b2_ab_early_off vs b2_ab_late_off: early [22, 19] (0.54 shared), late [4, 26] (0.13 shared); chi-square P = 0.00049 (Yates 0.0012)
1716	b2_ab_late: shared 4 (exp 4 +/- 0.4), specific 26 (exp 28 +/- 2.8)
1717	b2_ab_early vs b2_ab_late: early [22, 21] (0.51 shared), late [4, 26] (0.13 sh
[... 826 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; for c in ed2qr-pairs-independent fig4-bird2-before-beta ed2st-coverage fig2b-protosequence ed4j-bias fig1de-bout-related; do awk "/^- id: $c\$/{p=1;print;next} /^- id:/{p=0} p" claims/okubo-2015.yaml; done; grep -n -i "adjust\|visual insp" claims/okubo-2015.yaml | head -30; grep -n -i "4 birds\|four birds\|20 syllables\|bout onsets\|bout-onset neurons" paper/*.txt | head -20; ls executed/okubo-2015 -a; sed -n 1,60p docs/archives.md | head -5; tail -60 questions/README.md; sed -n 395,460p tools/entry.py
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/edit_hvc.py <<'E'
p='entries/okubo-2015/hvc.py'
s=open(p).read()
def r(a,b,c=1):
    global s
    assert s.count(a)==c,(s.count(a),a)
    s=s.replace(a,b)
r('''EDGE = 0.003   # s; a peak this close to the window's edge is the tail of a burst outside it (standard choice)


def _double(n, X, rX, label_sets, align, reading, cache):
''','''EDGE = 0.003   # s; a peak this close to the window's edge is the tail of a burst outside it (the author's setting)
# Settings of the double-detection rule. The paper gives none of them for this step, so each is part of the
# assumption: `match` and `cut` take the Methods' 25 ms "similar latency" of the bout-related analysis, `edge` is
# EDGE, `owner` "far" leaves the burst to the syllable whose window holds it furthest from an edge, and `both`
# False asks only the neighbour's test to be significant. The notebook varies each of them.
DOUBLE_SETTINGS = dict(match=SAME_LATENCY, cut=SAME_LATENCY, edge=EDGE, owner="far", both=False)

_TYPE_TESTS = {}


def _type_test(n, labels, align, reading, exclude=None):
    """`type_test`, remembered: each test has its own seeded generator, so a repeated call gives the
    same result, and tables that share a neuron and a syllable type need not compute it twice."""
    k = (n["key"], "".join(sorted(labels)), align, reading, exclude)
    if k not in _TYPE_TESTS:
        _TYPE_TESTS[k] = type_test(n, labels, align, reading, exclude=exclude)
    return _TYPE_TESTS[k]


def _double(n, X, rX, label_sets, align, reading, cache, st=DOUBLE_SETTINGS):
''')
r('''    again. Returns dict(dbl, owner''','''    again. `st` holds the settings (DOUBLE_SETTINGS); its variants are `owner` "earlier" or "later"
    (the burst always left to the first or the second of the two syllables) and `both` True (X's own
    test must be significant too). Returns dict(dbl, owner''')
r('''    if rX is None:
        return None
    md, L''','''    if rX is None or (st["both"] and not rX["p"] < ALPHA):
        return None
    md, L''')
r('''        cache[key] = type_test(n, Y, align, reading)''','''        cache[key] = _type_test(n, Y, align, reading)''')
r('''- (L + shift)) > SAME_LATENCY:''','''- (L + shift)) > st["match"]:''')
r('''m + POST_OFFSET - lat) < EDGE''','''m + POST_OFFSET - lat) < st["edge"]''')
r('''    return dict(owner="X" if dX >= dY else "Y", Y=Y''','''    if st["owner"] == "far":
        keep = dX >= dY
    else:
        keep = (side == "after") == (st["owner"] == "earlier")
    return dict(owner="X" if keep else "Y", Y=Y''')
r('''def pair_table(neurons, A, B, align="onset", reading="wide", adjust=False):''','''def pair_table(neurons, A, B, align="onset", reading="wide", adjust=False, **settings):''')
r('''    lat0_X and p0_X are the unadjusted peak latency and P."""
    rows = []''','''    lat0_X and p0_X are the unadjusted peak latency and P. `settings` changes the settings of the
    double-detection rule (DOUBLE_SETTINGS), for the sensitivity check."""
    st = {**DOUBLE_SETTINGS, **settings}
    rows = []''')
r('''        res = {"A": type_test(n, A, align, reading), "B": type_test(n, B, align, reading)}''','''        res = {"A": _type_test(n, A, align, reading), "B": _type_test(n, B, align, reading)}''')
r('''align, reading, cache)
                if d''','''align, reading, cache, st)
                if d''')
r('''type_test(n, sets[tgt], align, reading, exclude=(t - SAME_LATENCY, t + SAME_LATENCY))''','''_type_test(n, sets[tgt], align, reading, exclude=(t - st["cut"], t + st["cut"]))''')
open(p,'w').write(s)
E
python3 $TMPDIR/edit_hvc.py && git diff --stat entries
cat > $TMPDIR/dev.py <<'E'
import json,sys,os,pickle,time
sys.path.insert(0,'entries/okubo-2015')
import matplotlib; matplotlib.use('Agg')
nb=json.load(open('executed/okubo-2015/reproduce_okubo_2015.ipynb'))['cells']
T=os.environ['TMPDIR']
def run(i,quiet=True):
    src=''.join(nb[i]['source'])
    exec(compile(src,f'cell{i}','exec'),globals())
import io,contextlib
for i in [1,3,4]:
    with contextlib.redirect_stdout(io.StringIO()): run(i)
if os.path.exists(T+'/S.pkl'): S=pd.read_pickle(T+'/S.pkl')
else:
    run(8); S.to_pickle(T+'/S.pkl')
for i in [9,32,35,43]:
    with contextlib.redirect_stdout(io.StringIO()): run(i)
Ji=J.set_index('key')
E
cat > $TMPDIR/d1.py <<'E'
import os
exec(open(os.environ['TMPDIR']+'/dev.py').read())
print('loaded',time.time()-T0)
# pairs independence
rng=np.random.default_rng([hvc.SEED,11])
ra=P2.set_index('key')
for a,b,nf in pairs:
    if a not in ra.index or b not in ra.index or ra.loc[a,'rhythmic_aa']!=1 or ra.loc[b,'rhythmic_aa']!=1: continue
    na,nb_=NK[a],NK[b]
    fi,on,off=proto_syll(a); common=[i for i,s in enumerate(na['sound']) if s in nb_['sound']]
    k=np.isin(fi,common); fib=np.array([nb_['sound'].index(na['sound'][i]) for i in fi[k]],dtype=int)
    xa=hvc.participation(na,fi[k],on[k],off[k]); xb=hvc.participation(nb_,fib,on[k],off[k])
    r2=np.corrcoef(xa,xb)[0,1]**2
    s=np.array([np.corrcoef(xa,rng.permutation(xb))[0,1]**2 for _ in range(1000)])
    sa=np.concatenate([na['files'][i]['spikes']+1000*j for j,i in enumerate(common)])
    sb=np.concatenate([nb_['files'][nb_['sound'].index(na['sound'][i])]['spikes']+1000*j for j,i in enumerate(common)])
    d=np.abs(sa[:,None]-sb[None]).min(1)
    print(a,b,k.sum(),round(xa.mean(),2),round(xb.mean(),2),'r',round(np.corrcoef(xa,xb)[0,1],2),'r2',round(r2,3),'null med',round(np.median(s),4),'P',(s>=r2).mean(),'coinc<1ms',round((d<.001).mean(),3),len(sa),len(sb))
dup=[]
for a,b,nf in hvc.simultaneous_pairs(N):
    na,nb_=NK[a],NK[b]; common=[i for i,s in enumerate(na['sound']) if s in nb_['sound']]
    sa=np.concatenate([na['files'][i]['spikes']+1000*j for j,i in enumerate(common)])
    sb=np.concatenate([nb_['files'][nb_['sound'].index(na['sound'][i])]['spikes']+1000*j for j,i in enumerate(common)])
    if len(sa) and len(sb):
        c1=(np.abs(sa[:,None]-sb[None]).min(1)<.001).mean(); c2=(np.abs(sb[:,None]-sa[None]).min(1)<.001).mean()
        dup.append((min(c1,c2),c1,c2,a,b,len(sa),len(sb)))
for x in sorted(dup,reverse=True)[:12]: print(x)
E
PY=$PWD/executed/okubo-2015/.venv/bin/python; time $PY -W ignore $TMPDIR/d1.py; date -u
```

```
entries/okubo-2015/hvc.py | 50 +++++++++++++++++++++++++++++++++++------------
 1 file changed, 37 insertions(+), 13 deletions(-)
1125 neurons in 344 s; peak memory of a worker 1.03 GB
loaded 381.13188076019287
to3779_2013-06-26_HVC-RA-2 to3779_2013-06-26_HVC-X-2 233 0.38 0.02 r 0.13 r2 0.016 null med 0.0031 P 0.064 coinc<1ms 0.19 1260 1014
to3779_2013-06-30_HVC-RA-1 to3779_2013-06-30_HVC-X-2 268 0.82 0.54 r 0.34 r2 0.118 null med 0.0023 P 0.0 coinc<1ms 0.109 634 788
to3779_2013-07-01_HVC-X-2 to3779_2013-07-01_HVC-X-3 50 0.7 0.7 r 0.33 r2 0.111 null med 0.0204 P 0.04 coinc<1ms 0.047 211 194
to3779_2013-07-03_HVC-X-3 to3779_2013-07-03_HVC-X-2 114 0.31 0.38 r 0.42 r2 0.18 null med 0.005 P 0.0 coinc<1ms 0.066 213 224
to3965_2013-09-11_HVC-RA-1 to3965_2013-09-11_HVC-X-1 185 0.83 0.34 r 0.02 r2 0.0 null med 0.0027 P 0.788 coinc<1ms 0.048 484 193
to5640_2015-03-13_HVC-RA-1 to5640_2015-03-13_HVC-X-6 53 0.72 0.79 r 0.4 r2 0.161 null med 0.0084 P 0.003 coinc<1ms 0.176 415 649
to5640_2015-03-13_HVC-RA-5 to5640_2015-03-13_HVC-X-11 32 0.91 0.81 r 0.67 r2 0.448 null med 0.0239 P 0.001 coinc<1ms 0.0 124 218
to3759_2013-06-14_HVC-X-3 to3759_2013-06-14_HVC-X-4 301 0.8 0.64 r 0.11 r2 0.011 null med 0.0013 P 0.071 coinc<1ms 0.004 1006 737
to3965_2013-09-13_HVC-X-1 to3965_2013-09-13_HVCp-1 193 0.54 0.56 r 0.79 r2 0.626 null med 0.0023 P 0.0 coinc<1ms 0.015 412 323
to5640_2015-03-12_HVC-X-4 to5640_2015-03-12_HVC-X-3 26 0.08 0.88 r -0.35 r2 0.121 null med 0.0109 P 0.033 coinc<1ms 0.0 148 246
(np.float64(0.2994652406417112), np.float64(0.2994652406417112), np.float64(0.30939226519337015), 'to5640_2015-03-17_HVC-X-7', 'to5640_2015-03-17_HVC-X-5', 187, 181)
(np.float64(0.2), np.float64(0.2), np.float64(0.23076923076923078), 'to5640_2015-03-18_HVC-X-4', 'to5640_2015-03-18_HVC-X-3', 45, 39)
(np.float64(0.18968253968253967), np.float64(0.18968253968253967), np.float64(0.2357001972386588), 'to3779_2013-06-26_HVC-RA-2', 'to3779_2013-06-26_HVC-X-2', 1260, 1014)
(np.float64(0.1492329149232915), n
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/e2.py <<'E'
p='entries/okubo-2015/hvc.py'
s=open(p).read()
a='''    return _TYPE_TESTS[k]


'''
assert s.count(a)==1
s=s.replace(a,a+'''def _one_type_test(task):
    n, labels, align, reading = task
    return type_test(n, labels, align, reading)


def fill_type_tests(tasks, processes=4):
    """Run the unadjusted type tests of `tasks` (neuron, labels, align, reading) in worker processes
    and remember them for `pair_table`; results do not depend on the order or the number of processes."""
    import multiprocessing as mp
    todo = {(n["key"], "".join(sorted(l)), al, rd, None): (n, l, al, rd) for n, l, al, rd in tasks}
    todo = {k: t for k, t in todo.items() if k not in _TYPE_TESTS}
    with mp.get_context("fork").Pool(processes) as pool:
        for k, r in zip(todo, pool.map(_one_type_test, list(todo.values()), chunksize=8)):
            _TYPE_TESTS[k] = r
    return len(todo)


def pair_tables_with(settings, specs, processes=4):
    """For each dict of rule settings, the double-detection pair tables of `specs` (name: (neurons, A, B,
    align)); one worker per setting. Returns a list of dicts of tables, in the order of `settings`."""
    import multiprocessing as mp
    global _SPECS
    _SPECS = specs
    with mp.get_context("fork").Pool(processes) as pool:
        return pool.map(_tables_for, settings, chunksize=1)


_SPECS = None


def _tables_for(st):
    return {k: pair_table(ns, A, B, al, adjust="double", **st) for k, (ns, A, B, al) in _SPECS.items()}


''')
open(p,'w').write(s)
E
python3 $TMPDIR/e2.py
cat > $TMPDIR/cellsens.py <<'E'
t = time.time()
SPEC = {"b1_bg_early": ("to3965", 62, 72, {"b", "B"}, {"c", "C"}, "onset"), "b1_BC_late": ("to3965", 81, 112, {"B"}, {"C"}, "onset"),
        "b1_BD_early_a": ("to3965", 70, 79, {"B"}, {"D"}, "onset"), "b1_BD_late_a": ("to3965", 80, 112, {"B"}, {"D"}, "onset"),
        "b2_ab_early": ("to3779", 65, 72, {"a"}, {"b"}, "onset"), "b2_ab_late": ("to3779", 73, 84, {"a"}, {"b"}, "onset"),
        "b2_ab_early_off": ("to3779", 65, 72, {"a"}, {"b"}, "offset"), "b2_ab_late_off": ("to3779", 73, 84, {"a"}, {"b"}, "offset"),
        "b4_bd_early_a": ("to5640", 51, 58, {"b"}, {"d"}, "onset"), "b4_bd_late_a": ("to5640", 59, 67, {"b"}, {"d"}, "onset"),
        "b4_cd_early_a": ("to5640", 51, 58, {"c"}, {"d"}, "onset"), "b4_cd_late_a": ("to5640", 59, 67, {"c"}, {"d"}, "onset"),
        "b5_ab": ("to3396", 0, 200, {"a"}, {"b"}, "onset"), b6s[-1]: ("to2309", 0, 200, {b6s[-1][3]}, {b6s[-1][4]}, "onset")}
specs = {k: ([NK[x] for x in keys_of(b, a0, a1)], A_s, B_s, al) for k, (b, a0, a1, A_s, B_s, al) in SPEC.items()}
SETS = [("as used", {})]
SETS += [(f"match {m} ms", dict(match=m / 1000)) for m in (10, 15, 20, 30, 40)]
SETS += [(f"cut-out {m} ms", dict(cut=m / 1000)) for m in (10, 15, 20, 30, 40)]
SETS += [(f"match and cut-out {m} ms", dict(match=m / 1000, cut=m / 1000)) for m in (15, 20, 30, 40)]
SETS += [(f"EDGE {m} ms", dict(edge=m / 1000)) for m in (0, 1, 2, 5, 10)]
SETS += [("burst to the earlier syllable", dict(owner="earlier")), ("burst to the later syllable", dict(owner="later")),
         ("both tests significant", dict(both=True))]
RES = hvc.pair_tables_with([st for _, st in SETS], specs, processes=4)
print("the first setting gives the tables used above:", all((RES[0][k].cls.values == PT[k].cls.values).all() for k in SPEC))
def sens_row(lab, X):
    c = {k: counts(v) for k, v in X.items()}
    sp_ = lambda k: c[k]["spec_A"] + c[k]["spec_B"]
    chi = lambda e, l: stats.chi2_contingency(np.array([[c[e]["shared"], sp_(e)], [c[l]["shared"], sp_(l)]]), correction=False)[1]
    def r_of(k):
        s = X[k][X[k].cls == "shared"]
        return stats.pearsonr(s.lat_A, s.lat_B) if len(s) > 2 else (np.nan, np.nan)
    e, l = c["b1_bg_early"], c["b1_BC_late"]
    p1 = chi("b1_bg_early", "b1_BC_late"); p2 = chi("b2_ab_early_off", "b2_ab_late_off")
    ok_g = abs(e["active"] - 105) <= 10.5 and abs(e["spec_A"] - 41) <= 4.1 and abs(e["spec_B"] - 42) <= 4.2 and abs(e["shared"] - 22) <= 2.2
    down = lambda a, b: c[b]["shared"] / c[b]["active"] < c[a]["shared"] / c[a]["active"]
    ok_h = abs(l["shared"] - 10) <= 1 and abs(sp_("b1_BC_late") - 90) <= 9 and p1 < 0.05 and down("b1_bg_early", "b1_BC_late")
    l2 = c["b2_ab_late_off"]
    ok_i = l2["shared"] == 4 and abs(sp_("b2_ab_late_off") - 28) <= 2.8 and p2 < 0.05 and down("b2_ab_early_off", "b2_ab_late_off")
    Z = pd.concat([X[k] for k in read_a + [b6s[-1]]]); Z = Z[Z.cls != "none"].dropna(subset=["peak_A", "peak_B"])
    Z = Z[np.maximum(Z.peak_A, Z.peak_B) > 0]; bi = hvc.bias(Z.peak_A.values, Z.peak_B.values)
    b_sp, b_sh = bi[Z.cls.str.startswith("specific")].mean(), bi[Z.cls == "shared"].mean()
    ok_j = abs(b_sp - 0.96) <= 0.011 and abs(b_sh - 0.28) <= 0.22
    tabs5 = [np.array([[c[a]["shared"], sp_(a)], [c[b]["shared"], sp_(b)]], float) for a, b in
             (("b1_bg_early", "b1_BC_late"), ("b1_BD_early_a", "b1_BD_late_a"), ("b2_ab_early", "b2_ab_late"), ("b4_bd_early_a", "b4_bd_late_a"), ("b4_cd_early_a", "b4_cd_late_a"))]
    pn = Z.groupby("key").cls.agg(lambda x: (x == "shared").any()); ct = pn.index.map(U.tab)
    t2 = np.array([[pn[ct == y].sum(), (~pn[ct == y]).sum()] for y in ("HVC-RA", "HVC-X")])
    T_ = X["b1_bg_early"]; ib = lambda g: Ji.loc[g, "ibi_lag_b"].median()
    base = ib(g_pr); r_sp, r_sh = ib(T_[T_.cls.str.startswith("specific")].key) / base, ib(T_[T_.cls == "shared"].key) / base
    b4 = X["b4_bd_early_a"]; b4 = b4[(b4.cls == "shared") & (b4.lat_A >= b4.mean_dur_A / 2)]
    rb4 = stats.pearsonr(b4.lat_A, b4.lat_B) if len(b4) > 2 else (np.nan, np.nan)
    f_ = lambda ok: "yes" if ok else "NO"
    one = dict(setting=lab, fig3g=f"{e['active']}/{e['spec_A']}/{e['spec_B']}/{e['shared']}", g_in=f_(ok_g),
               fig3h=f"{l['shared']}/{sp_('b1_BC_late')} P {p1:.3f}", h_in=f_(ok_h), fig4i=f"{l2['shared']}/{sp_('b2_ab_late_off')} P {p2:.4f}", i_in=f_(ok_i),
               ed4j=f"{b_sp:.3f}/{b_sh:.3f}", j_in=f_(ok_j))
    r1, r2, r3 = r_of("b1_bg_early"), r_of("b1_BC_late"), r_of("b2_ab_early")
    two = dict(setting=lab, fig4h=f"{c['b2_ab_early_off']['shared']}/{sp_('b2_ab_early_off')} r {r3[0]:.3f}", ed4a=f"{r1[0]:.3f}/{r2[0]:.3f} (P {r2[1]:.3f})",
               all_birds=f"{sum(c[k]['shared'] for k in read_a + [b6s[-1]])}/{sum(sp_(k) for k in read_a + [b6s[-1]])}",
               CMH_P=f"{StratifiedTable(tabs5).test_null_odds(correction=False).pvalue:.1e}", ed5_P=f"{stats.chi2_contingency(t2, correction=False)[1]:.3f}",
               ed3j=f"{r_sp:.2f}/{r_sh:.2f}", ed7=f"{c['b1_BD_late_a']['shared']}/{c['b1_BD_late_a']['active']} vs {l['shared']}/{l['active']}", b2d1=f"{rb4[0]:.2f} (P {rb4[1]:.2f}, n {len(b4)})")
    return one, two
R1, R2 = zip(*[sens_row(lab, X) for (lab, _), X in zip(SETS, RES)])
print("\nper setting, whether each claim's criterion is met: fig3g active/beta/gamma/shared (105/41/42/22), fig3h and fig4i late shared/specific and chi-square P, ed4j bias specific/shared")
print(pd.DataFrame(R1).to_string(index=False))
n_ = len(R1) - 1
print(f"\nof the {n_} changed settings, criterion met in: " + ", ".join(f"{nm} {sum(r[c_] == 'yes' for r in R1[1:])}" for nm, c_ in (("fig3g", "g_in"), ("fig3h", "h_in"), ("fig4i", "i_in"), ("ed4j", "j_in"))))
print("\nthe other claims that use the rule: fig4h shared/specific and latency r; ed4a r early/late; all pairs shared/specific; CMH P; HVCRA against HVCX P; IBI ratios specific/shared (10 ms bins); late B/D against B/C shared; bird 4 b2/d1 r")
print(pd.DataFrame(R2).to_string(index=False))
print(f"sensitivity tables in {time.time()-t:.0f} s")
E
cat > $TMPDIR/d2.py <<'E'
import os
exec(open(os.environ['TMPDIR']+'/dev.py').read())
print('loaded',time.time()-T0)
from statsmodels.stats.contingency_tables import StratifiedTable
def g_src(i): return ''.join(nb[i]['source'])
src=g_src(52)
import re
# prefill
B={"to3965":[{"b","B"},{"c","C"},{"B"},{"C"},{"D"},{"b","B","D"}],"to3779":[{"a"},{"b"}],"to5640":[{"b"},{"c"},{"d"}],"to3396":[{"a"},{"b"}],"to2309":[{x} for x in "abcdefg"]}
t=time.time()
tasks=[(NK[k],l,"onset","wide") for k in J.key for l in B.get(NK[k]["bird"],[])]
tasks+=[(NK[k],l,"offset","wide") for k in J.key if NK[k]["bird"]=="to3779" for l in ({"a"},{"b"})]
tasks+=[(NK[k],l,"onset","circular") for k in J.key if NK[k]["bird"] in("to3965","to3779") for l in B[NK[k]["bird"]][:5]]
print(hvc.fill_type_tests(tasks),'tests',time.time()-t)
buf=io.StringIO()
with contextlib.redirect_stdout(buf): run(52)
new=buf.getvalue(); old=''.join(''.join(o.get('text',[])) for o in nb[52]['outputs'])
strip=lambda x:x[x.index('\n'):]
print('cell 52 identical to verified run:',strip(new)==strip(old),new.split('\n')[0],time.time()-t)
with contextlib.redirect_stdout(io.StringIO()):
    for i in (54,57,63,66): run(i)
exec(open(os.environ['TMPDIR']+'/cellsens.py').read())
E
time $PWD/executed/okubo-2015/.venv/bin/python -W ignore $TMPDIR/d2.py
```

**Agent calls Bash**

```bash
python - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json')) if __import__('os').path.exists('schemas/attempt.schema.json') else None
t=json.dumps(s)
o=s
def find(o,k,path=''):
    if isinstance(o,dict):
        for a,b in o.items():
            if a==k: print(path+'/'+a,json.dumps(b)[:1200])
            find(b,k,path+'/'+a)
    elif isinstance(o,list):
        for i,x in enumerate(o): find(x,k,path+f'/{i}')
for k in('proposed','verifications','blocked_by'): find(s,k)
E
ls schemas; grep -rn "proposed:" -A6 attempts/*.yaml | head -30; grep -n "blocked_by: other" -A4 attempts/*.yaml | head -20
```

```
Exit code 1
loaded 36.09478950500488
Traceback (most recent call last):
  File "/tmp/claude-1001/d2.py", line 6, in <module>
    src=g_src(52)
  File "/tmp/claude-1001/d2.py", line 5, in g_src
    def g_src(i): return ''.join(nb[i]['source'])
                                 ~~^^^
KeyError: 52

real	0m37.213s
user	0m30.948s
sys	0m6.167s
```

```
/properties/outcomes/items/properties/proposed {"description": "A change of outcome found after the last verification round, held until a further round agrees with it.", "type": "object", "additionalProperties": false, "required": ["outcome", "reason"], "properties": {"outcome": {"enum": ["reproduced", "partially_reproduced", "not_reproduced", "blocked"]}, "blocked_by": {"description": "Required when outcome is blocked.", "enum": ["data_missing", "metadata_insufficient", "methods_underspecified", "data_unreadable", "dataset_missing", "too_large", "not_runnable", "other"]}, "reason": {"type": "string", "minLength": 1}}}
/properties/verifications {"type": "array", "items": {"type": "object", "additionalProperties": false, "required": ["date", "kind", "by", "results"], "properties": {"date": {"type": "string", "format": "date"}, "kind": {"enum": ["agent", "person", "paper_author"]}, "by": {"type": "string"}, "results": {"type": "array", "items": {"type": "object", "additionalProperties": false, "required": ["claim", "agrees"], "properties": {"claim": {"type": "string"}, "agrees": {"type": "boolean"}, "reason": {"description": "The verifier's reason, in its own words.", "type": "string"}, "response": {"description": "What the author changed or replied, kept apart from the verifier's reason.", "type": "string"}, "outcome": {"description": "The outcome the verifier would give.", "enum": ["reproduced", "partially_reproduced", "not_reproduced", "blocked"]}}}}, "reviewed": {"description": "What was reviewed, e.g. a commit, when the attempt changed afterwards.", "type": "string"}}}}
/properties/outcomes/items/properties/blocked_by {"description": "Required when outcome is blocked.", "enum": ["data_missing", "metadata_insufficient", "methods_underspecified", "data_unreadable", "dataset_missing", "too_large", "not_runnable", "other"]}
/properties/outcomes/items/properties/proposed/properties/blocked_by {"description": "Required when outcome is blocked.", "enum": ["data_missing"
[... 55 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python3 - <<'E'
s=open('dev.py').read().replace("nb=json","CELLS=json").replace("''.join(nb[i]['source'])","''.join(CELLS[i]['source'])").replace("for i in [9,32,35,43]:","for i in eval(os.environ.get('CL','[9,32,35,43]')):")
open('dev.py','w').write(s)
s=open('d2.py').read().replace("def g_src(i): return ''.join(nb[i]['source'])\nsrc=g_src(52)\n","").replace("nb[52]","CELLS[52]")
open('d2.py','w').write(s)
E
cd - >/dev/null; time CL='[9]' $PWD/executed/okubo-2015/.venv/bin/python -W ignore $TMPDIR/d2.py
```

```
loaded 1.7735867500305176
5716 tests 26.550225019454956
cell 52 identical to verified run: True pair tables in 48 s 48.20235848426819
the first setting gives the tables used above: True

per setting, whether each claim's criterion is met: fig3g active/beta/gamma/shared (105/41/42/22), fig3h and fig4i late shared/specific and chi-square P, ed4j bias specific/shared
                      setting        fig3g g_in         fig3h h_in         fig4i i_in        ed4j j_in
                      as used 107/41/44/22  yes 10/93 P 0.029  yes 4/26 P 0.0005  yes 0.961/0.280  yes
                  match 10 ms 107/39/42/26   NO 10/94 P 0.005  yes 4/27 P 0.0002  yes 0.960/0.309  yes
                  match 15 ms 107/40/42/25   NO 10/94 P 0.007  yes 4/26 P 0.0005  yes 0.962/0.298  yes
                  match 20 ms 107/40/44/23  yes 10/94 P 0.018  yes 4/26 P 0.0005  yes 0.962/0.282  yes
                  match 30 ms 107/41/44/22  yes 10/92 P 0.031  yes 4/26 P 0.0005  yes 0.961/0.280  yes
                  match 40 ms 107/41/44/22  yes 10/92 P 0.031  yes 4/26 P 0.0005  yes 0.961/0.280  yes
                cut-out 10 ms 107/37/39/31   NO 12/92 P 0.002   NO 8/25 P 0.0031   NO 0.960/0.329  yes
                cut-out 15 ms 107/37/41/29   NO 12/92 P 0.004   NO 5/26 P 0.0020   NO 0.955/0.314  yes
                cut-out 20 ms 107/40/43/24  yes 11/93 P 0.021  yes 4/26 P 0.0007  yes 0.962/0.291  yes
                cut-out 30 ms 106/41/43/22  yes 10/92 P 0.029  yes 4/26 P 0.0005  yes 0.966/0.280  yes
                cut-out 40 ms 106/41/43/22  yes 10/92 P 0.029  yes 4/26 P 0.0005  yes 0.967/0.280  yes
      match and cut-out 15 ms 107/37/41/29   NO 12/92 P 0.004   NO 5/26 P 0.0020   NO 0.956/0.318  yes
      match and cut-out 20 ms 107/40/43/24  yes 11/93 P 0.021  yes 4/26 P 0.0007  yes 0.962/0.291  yes
[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/ednb.py <<'E'
import json,os
T=os.environ['TMPDIR']
p='entries/okubo-2015/reproduce_okubo_2015.ipynb'
import subprocess
nb=json.loads(subprocess.check_output(['git','show','HEAD:'+p]))
C=nb['cells']
def sub(i,a,b):
    s=''.join(C[i]['source']); assert s.count(a)==1,(i,s.count(a),a); C[i]['source']=s.replace(a,b).splitlines(keepends=True)
def add(i,t): C[i]['source']=(''.join(C[i]['source'])+'\n'+t).splitlines(keepends=True)
sub(1,"blocked: Sound Analysis Pro features (not_runnable); the part without sound shown","blocked: the acoustic features were not computed in this attempt (other); the part without sound shown")
# fig1de totals
sub(32,'''    bout-related''' if False else '''f"bout-related {int((pre_x | post).sum())} of {len(J)}; pre''','''f"bout-related {int((pre_x | post).sum())} of {len(J)}; all pre-bout {int(pre_x.sum())} (paper 187), all post-bout {int(post.sum())} (paper 149); pre''')
# ed2qr
sub(43,'''        rows.append(dict(a=a, b=b, bird=na["bird"], n_proto=int(k.sum()), r2=r ** 2, mi=mi_bits(xa, xb)))''',
'''        rng_p = hvc.neuron_rng(a + b, "pairshuffle")   # null: the second neuron's string shuffled over protosyllables, 1,000 times
        sh_ = [rng_p.permutation(xb) for _ in range(1000)]
        r2s = np.array([np.corrcoef(xa, x)[0, 1] ** 2 for x in sh_]); mis = np.array([mi_bits(xa, x) for x in sh_])
        rows.append(dict(a=a, b=b, bird=na["bird"], n_proto=int(k.sum()), r2=r ** 2, mi=mi_bits(xa, xb),
                         r2_null=np.median(r2s), mi_null=np.median(mis), p_shuffle=np.mean(r2s >= r ** 2 - 1e-12)))''')
sub(43,'''    print(T.round(3).to_string(index=False))''','''    print(T.round(3).to_string(index=False))
    print(f"   shuffled participation: median over pairs of the null r^2 {T.r2_null.median():.3f} and null MI {T.mi_null.median():.3f} bits; pairs more dependent than shuffled (P < 0.05): {int((T.p_shuffle < 0.05).sum())} of {len(T)}")''')
# prefill
sub(52,'''t = time.time()
PT = {}''','''t = time.time()
# the unadjusted type tests that the tables below share, run once in 4 processes (each has its own seeded generator)
TYPES = {"to3965": [{"b", "B"}, {"c", "C"}, {"B"}, {"C"}, {"D"}, {"b", "B", "D"}], "to3779": [{"a"}, {"b"}], "to5640": [{"b"}, {"c"}, {"d"}],
         "to3396": [{"a"}, {"b"}], "to2309": [{x} for x in "abcdefg"]}
tasks = [(NK[k], l, "onset", "wide") for k in J.key for l in TYPES.get(NK[k]["bird"], [])]
tasks += [(NK[k], l, "onset", "circular") for k in J.key if NK[k]["bird"] in ("to3965", "to3779") for l in TYPES[NK[k]["bird"]]]
tasks += [(NK[k], l, "offset", "wide") for k in J.key if NK[k]["bird"] == "to3779" for l in TYPES["to3779"]]
hvc.fill_type_tests(tasks, processes=4)
PT = {}''')
C[52]['source']=(''.join(C[52]['source'])+'''
print("\\nevery adjusted window of the other tables behind the claims (bird 1 beta/gamma early is listed under fig3g-bird1-shared-specific): type adjusted, "
      "latency (ms from onset) and P before and after, and the neuron's class before and after")
for k_ in ("b1_BC_late", "b1_BD_early_a", "b1_BD_late_a", "b2_ab_early_off", "b2_ab_late_off", "b4_bd_early_a", "b4_bd_late_a", "b4_cd_early_a", "b4_cd_late_a", "b5_ab", "b6_dg"):
    T = PT[k_]; print(f"{k_}: {int((T.adj_A | T.adj_B).sum())} neurons")
    for _, r in T[T.adj_A | T.adj_B].iterrows():
        a0, b0 = r.p0_A < hvc.ALPHA, r.p0_B < hvc.ALPHA
        c0 = "shared" if a0 and b0 else "specific_A" if a0 else "specific_B" if b0 else "none"
        print(f"   {r.key}: " + ", ".join(f"{x} {r['lat0_' + x] * 1000:.0f} (P {r['p0_' + x]:.3f}) to {r['lat_' + x] * 1000:.0f} (P {r['p_' + x]:.3f})" for x in "AB" if r["adj_" + x])
              + f"; {c0} to {r.cls}")''').splitlines(keepends=True)
sub(54,'''for thr in (0.05, 0.01, 0.001):''','''one_ = A_[(A_.p0_A >= hvc.ALPHA) | (A_.p0_B >= hvc.ALPHA)]
cls0 = np.where((A_.p0_A < hvc.ALPHA) & (A_.p0_B < hvc.ALPHA), "shared", np.where(A_.p0_A < hvc.ALPHA, "specific_A", np.where(A_.p0_B < hvc.ALPHA, "specific_B", "none")))
print(f"of these, both unadjusted tests significant: {len(A_) - len(one_)}; one of the two not significant: {len(one_)} ({', '.join(one_.key)}), of which changed class: "
      f"{int((cls0 != A_.cls.values)[A_.key.isin(one_.key).values].sum())}; changed class among all: {int((cls0 != A_.cls.values).sum())}")
for thr in (0.05, 0.01, 0.001):''')
sub(60,'''"; mean beta duration"''','''"; at the end of beta and just before gamma:", int((far.lat_A > far.lat_B).sum()), ", just before beta and at the end of gamma:", int((far.lat_A < far.lat_B).sum()), "; mean beta duration"''')
add(75,'''print("\\nthe pre-bout neurons under exclusion (ii), and whether each takes part in the protosequence:")
for rd in ("wide", "circular"):
    pre_x2 = bout_classes(Ji.loc[G.index].reset_index(), rd, f"pre_syll_p_{rd}")[0].values
    g4 = G[pre_x2]
    print(f"shift {rd}:"); print(pd.DataFrame({"pre_lat_ms": (Ji.loc[g4.index, f"pre_lat_{rd}"] * 1000).round(0), "pre_p": Ji.loc[g4.index, f"pre_p_{rd}"],
          "locked (a)": g4.plocked, "rhythmic (b)": g4.rhythmic_aa, "both (c)": g4.plocked * g4.rhythmic_aa}).to_string())
    print(f"  outside the protosequence: (a) {int((g4.plocked == 0).sum())}, (b) {int((g4.rhythmic_aa == 0).sum())}, (c) {int((g4.plocked * g4.rhythmic_aa == 0).sum())} of {len(g4)}")''')
sub(81,'''def second_peak(''','''on_, of_ = PT["b2_ab_early"].set_index("key"), PT["b2_ab_early_off"].set_index("key")
print("neurons whose class differs between onset and offset alignment (latencies ms from onset; P):")
for k in on_.index[(on_.cls != of_.cls).values]:
    for nm, r in (("onset", on_.loc[k]), ("offset", of_.loc[k])):
        print(f"  {k} {nm}: {r.cls}; " + "; ".join(f"{s_} unadjusted {r['lat0_' + x] * 1000:.0f} (P {r['p0_' + x]:.3f}), final {r['lat_' + x] * 1000:.0f} (P {r['p_' + x]:.3f}), adjusted {bool(r['adj_' + x])}" for x, s_ in (("A", "alpha"), ("B", "beta"))))
def second_peak(''')
sub(107,'''K = C[C.neurons > hvc.COV_MIN_NEURONS]''','''K = C[C.neurons > hvc.COV_MIN_NEURONS]
print(f"birds analysed: {len({b for _, b, *_ in cov_list})} (birds 1, 2 and 4); the paper's 20 syllables come from 4 birds")''')
s=open(T+'/cellsens.py').read()
s=s.replace('''Z = pd.concat([X[k] for k in read_a + [b6s[-1]]]); Z = Z[Z.cls != "none"].dropna''','''Z0 = pd.concat([X[k] for k in read_a + [b6s[-1]]]); Z0 = Z0[Z0.cls != "none"]; Z = Z0.dropna''')
s=s.replace('pn = Z.groupby','pn = Z0.groupby')
s=s.replace('stats.pearsonr(b4.lat_A, b4.lat_B)','stats.pearsonr(b4.lat_A - b4.mean_dur_A / 2, b4.lat_B)')
assert 'Z0.groupby' in s and 'b4.mean_dur_A / 2, b4.lat_B' in s
new=[dict(cell_type='markdown',id='rulesensmd',metadata={},source='SENSMD'),
     dict(cell_type='code',id='rulesenscode',metadata={'tags':['sensitivity']},execution_count=None,outputs=[],source=s.rstrip('\n').splitlines(keepends=True)),
     dict(cell_type='markdown',id='rulesensres',metadata={},source='SENSRES')]
exec(open(T+'/text.py').read()) if os.path.exists(T+'/text.py') else None
C[103:103]=new
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
E
python3 $TMPDIR/ednb.py; git show HEAD:entries/okubo-2015/reproduce_okubo_2015.ipynb | head -12; git diff --stat entries
sed -i "s#CELLS=json.load(open('.*'))\['cells'\]#CELLS=json.load(open('entries/okubo-2015/reproduce_okubo_2015.ipynb'))['cells']#" $TMPDIR/dev.py
cat > $TMPDIR/d3a.py <<'E'
import os
exec(open(os.environ['TMPDIR']+'/dev.py').read()); print(time.time()-T0)
run(43); run(75)
E
cat > $TMPDIR/d3b.py <<'E'
import os
exec(open(os.environ['TMPDIR']+'/dev.py').read())
for i in (52,54,57,60,63,66): run(i)
run(81); run(98)
from statsmodels.stats.contingency_tables import StratifiedTable
run(104); print(time.time()-T0)
E
PY=$PWD/executed/okubo-2015/.venv/bin/python
(CL='[9,32,35]' $PY -W ignore $TMPDIR/d3a.py > $TMPDIR/a.out 2>&1 &  CL='[9]' $PY -W ignore $TMPDIR/d3b.py > $TMPDIR/b.out 2>&1 & wait)
cat $TMPDIR/a.out; grep -v "^b[0-9]_.*  \|^ *b[0-9]_" $TMPDIR/b.out
```

```
<persisted-output>
Output too large (37KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/747cf5b6-2d43-4f3a-8f67-cc1c3386479a/tool-results/bqcl78a1l.txt

Preview (first 2KB):
{
 "cells": [
  {
   "cell_type": "markdown",
   "id": "c000",
   "metadata": {},
   "source": [
    "# Okubo et al. (2015), Growth and splitting of neural sequences in songbird vocal development, on CRCNS am-3\n",
    "\n",
    "**Paper.** Okubo TS, Mackevicius EL, Payne HL, Lynch GF, Fee MS (2015). Nature 528, 352-357, doi:10.1038/nature15741. The claims file (`claims/okubo-2015.yaml`) was written from the version of record (main text, legends, Methods, Extended Data legends) and the model code of its Supplementary Information.\n",
    "\n",
    "**Dataset.** CRCNS am-3, \"Single-unit extracellular recordings of projection neurons in the premotor cortical area HVC of juvenile male zebra finches during singing\", doi:10.6080/K01N7Z2Z, read anonymously from the public bucket `crcnsarchive` under `am-3/live/`. CRCNS data sets are not versioned, so the version is recorded as `unversioned` (docs/archives.md, CRCNS): there is one published state, the `live` folder, and it is the one the data descriptor (version 0.8, 26 Sept 2016) describes. The MD5 sums of the files read, from the data set's `checksums.md5`, are printed below so a later change can be detected. Only `Analysis_files.tar.gz` (per-neuron spike times and syllable segments), `docs/List_of_HVC_neurons.xls` and `docs/List_of_birds.xls` are read; the per-bird raw data archives (sound and voltage, 25 MB to 12.5 GB each) are not needed by any claim that is tested here; 200 MB of bird 1's archive is streamed once, to time it (ed5-shared-acoustic-difference).\n",
 entries/okubo-2015/hvc.py                     |  84 +++++++++++++---
 entries/okubo-2015/reproduce_okubo_2015.ipynb | 139 ++++++++++++++++++++++++--
 2 files changed, 203 insertions(+), 20 deletions(-)
56.835644006729126
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cut -c1-260 $TMPDIR/a.out; head -c 100 /dev/null; grep -n "Traceback\|Error" $TMPDIR/*.out; grep -A12 "neurons whose class differs" $TMPDIR/b.out; grep "of these, both\|raw reading: shared" $TMPDIR/b.out; sed -n '/^every adj/,/^b1_bg_early: neurons/p' $TMPDIR/b.out | head -60
```

```
56.835644006729126
simultaneous pairs in the dataset: 173
rhythmic_aa: pairs both rhythmic in the protosyllable stage: 10 in 4 birds (expected 11, 3 birds); median r^2 = 0.119 (expected 0.072 +/- 0.0072); median MI = 0.083 bits (expected 0.056 +/- 0.0056)
                         a                          b   bird  n_proto    r2    mi  r2_null  mi_null  p_shuffle
to3779_2013-06-26_HVC-RA-2  to3779_2013-06-26_HVC-X-2 to3779      233 0.016 0.012    0.003    0.002      0.074
to3779_2013-06-30_HVC-RA-1  to3779_2013-06-30_HVC-X-2 to3779      268 0.118 0.090    0.001    0.001      0.000
 to3779_2013-07-01_HVC-X-2  to3779_2013-07-01_HVC-X-3 to3779       50 0.111 0.077    0.011    0.008      0.031
 to3779_2013-07-03_HVC-X-3  to3779_2013-07-03_HVC-X-2 to3779      114 0.180 0.129    0.005    0.004      0.000
to3965_2013-09-11_HVC-RA-1  to3965_2013-09-11_HVC-X-1 to3965      185 0.000 0.000    0.003    0.002      0.847
to5640_2015-03-13_HVC-RA-1  to5640_2015-03-13_HVC-X-6 to5640       53 0.161 0.107    0.008    0.006      0.003
to5640_2015-03-13_HVC-RA-5 to5640_2015-03-13_HVC-X-11 to5640       32 0.448 0.261    0.024    0.030      0.007
 to3759_2013-06-14_HVC-X-3  to3759_2013-06-14_HVC-X-4 to3759      301 0.011 0.008    0.001    0.001      0.072
 to3965_2013-09-13_HVC-X-1   to3965_2013-09-13_HVCp-1 to3965      193 0.626 0.514    0.002    0.002      0.000
 to5640_2015-03-12_HVC-X-4  to5640_2015-03-12_HVC-X-3 to5640       26 0.121 0.057    0.011    0.014      0.218
   shuffled participation: median over pairs of the null r^2 0.004 and null MI 0.003 bits; pairs more dependent than shuffled (P < 0.05): 6 of 10
rhythmic_bb: pairs both rhythmic in the protosyllable stage: 8 in 4 birds (expected 11, 3 birds); median r^2 = 0.139 (expected 0.072 +/- 0.0072); median MI = 0.098 bits (expected 0.056 +/- 0.0056)
                         a                          b   bird  n_proto    r2    mi  r2_null  mi_null  p_shuffle
to3779_2013-06-26_HVC-RA-2  to3779_2013-06-26_HVC-X-2 to3779      233
[... 111 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/^the first setting/,$p' $TMPDIR/b.out
```

```
the first setting gives the tables used above: True

per setting, whether each claim's criterion is met: fig3g active/beta/gamma/shared (105/41/42/22), fig3h and fig4i late shared/specific and chi-square P, ed4j bias specific/shared
                      setting        fig3g g_in         fig3h h_in         fig4i i_in        ed4j j_in
                      as used 107/41/44/22  yes 10/93 P 0.029  yes 4/26 P 0.0005  yes 0.961/0.280  yes
                  match 10 ms 107/39/42/26   NO 10/94 P 0.005  yes 4/27 P 0.0002  yes 0.960/0.309  yes
                  match 15 ms 107/40/42/25   NO 10/94 P 0.007  yes 4/26 P 0.0005  yes 0.962/0.298  yes
                  match 20 ms 107/40/44/23  yes 10/94 P 0.018  yes 4/26 P 0.0005  yes 0.962/0.282  yes
                  match 30 ms 107/41/44/22  yes 10/92 P 0.031  yes 4/26 P 0.0005  yes 0.961/0.280  yes
                  match 40 ms 107/41/44/22  yes 10/92 P 0.031  yes 4/26 P 0.0005  yes 0.961/0.280  yes
                cut-out 10 ms 107/37/39/31   NO 12/92 P 0.002   NO 8/25 P 0.0031   NO 0.960/0.329  yes
                cut-out 15 ms 107/37/41/29   NO 12/92 P 0.004   NO 5/26 P 0.0020   NO 0.955/0.314  yes
                cut-out 20 ms 107/40/43/24  yes 11/93 P 0.021  yes 4/26 P 0.0007  yes 0.962/0.291  yes
                cut-out 30 ms 106/41/43/22  yes 10/92 P 0.029  yes 4/26 P 0.0005  yes 0.966/0.280  yes
                cut-out 40 ms 106/41/43/22  yes 10/92 P 0.029  yes 4/26 P 0.0005  yes 0.967/0.280  yes
      match and cut-out 15 ms 107/37/41/29   NO 12/92 P 0.004   NO 5/26 P 0.0020   NO 0.956/0.318  yes
      match and cut-out 20 ms 107/40/43/24  yes 11/93 P 0.021  yes 4/26 P 0.0007  yes 0.962/0.291  yes
      match and cut-out 30 ms 106/41/43/22  yes 10/90 P 0.033  yes 4/26 P 0.0005  yes 0.966/0.280  yes
      match and cut-out 40 ms 106/41/43/22  yes 10/90 P 0.033  yes 4/26 P 0.0005  yes 0.967/0.280  yes
                    EDGE 0 ms 107/40/40/27   NO 11/93 P 0.006  yes 4/26 P 0.0005  yes 0.961/0.295  yes
[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/cellsens.py'; s=open(p).read()
a='''print(f"sensitivity tables in'''
b='''OK3 = []
for (lab, _), X in zip(SETS[1:], RES[1:]):
    t_ = {k: counts(X[k]) for k in read_a + [b6s[-1]]}
    sh_t = sum(c["shared"] for c in t_.values()); sp_t = sum(c["spec_A"] + c["spec_B"] for c in t_.values())
    z = X["b1_bg_early"]; z = z[z.cls == "shared"]; r_e1 = stats.pearsonr(z.lat_A, z.lat_B)[0]
    z = X["b1_BC_late"]; z = z[z.cls == "shared"]; r_l1 = stats.pearsonr(z.lat_A, z.lat_B)[0]
    z = X["b2_ab_early"]; z = z[z.cls == "shared"]; r_2 = stats.pearsonr(z.lat_A, z.lat_B)[0]
    b4 = X["b4_bd_early_a"]; b4 = b4[(b4.cls == "shared") & (b4.lat_A >= b4.mean_dur_A / 2)]; r_4, p_4 = stats.pearsonr(b4.lat_A - b4.mean_dur_A / 2, b4.lat_B)
    OK3.append(dict(totals=abs(sh_t - 185) <= 18.5 and abs(sp_t - 496) <= 49.6, ed4a_early=abs(r_e1 - 0.91) <= 0.091, ed4a_late=abs(r_l1 - 0.87) <= 0.087,
                    fig4h_r=r_2 > 0.891, b2d1=r_4 > 0 and p_4 < 0.05))
OK3 = pd.DataFrame(OK3)
ed5p = [float(r["ed5_P"]) for r in R2]
print(f"\\nof the {n_} changed settings: all-pairs totals both within tolerance {int(OK3.totals.sum())}; ed4a early r within tolerance {int(OK3.ed4a_early.sum())}, late {int(OK3.ed4a_late.sum())}; "
      f"fig4h r above 0.891 {int(OK3.fig4h_r.sum())}; b2/d1 positive and significant {int(OK3.b2d1.sum())}; HVCRA against HVCX not different (P >= 0.05) {sum(p >= 0.05 for p in ed5p[1:])}, "
      f"P range {min(ed5p):.4f} to {max(ed5p):.4f}; CMH P below 0.05 {sum(float(r['CMH_P']) < 0.05 for r in R2[1:])}")
'''
assert s.count(a)==1
s=s.replace(a,b+a).replace("correction=False)[1]:.3f}\",\n               ed3j","correction=False)[1]:.4f}\",\n               ed3j")
assert "[1]:.4f}\",\n               ed3j" in s
open(p,'w').write(s)
E
cat > $TMPDIR/text.py <<'E'
sub(7,"about 7 minutes with 4 processes","about 6 minutes with 4 processes")
sub(33,"The total fits but none of the three classes does.","The total fits but none of the three classes does. Reading (ii) also moves the pre-bout total away from the paper: 91 neurons (61 + 30) against 187, where reading (i) gives 184. It is adopted because it is the more literal reading of the passage, not because it fits better.")
sub(38,"the protosyllable coverage is 99.4%, 92.7% and 97.8% (ed2st-coverage)","the protosyllable coverage is 100.0%, 91.6% and 97.3% (ed2st-coverage), above 90% in all three")
add(38,"\nThe criterion asks for peak latencies past the mean offset; the paper's sentence supports \"spanning\" with burst coverage above 90%, which holds here in all three birds. The partial outcome rests on the stricter condition of the criterion.")
sub(44,"With 10 ms bins, 8 pairs, 0.139 and 0.098 bits.","With 10 ms bins, 8 pairs, 0.139 and 0.098 bits. Against participation shuffled over protosyllables (median r^2 0.004, MI 0.003 bits), 6 of the 10 pairs are more dependent than chance (P < 0.05).\n\n**Proposed change: not reproduced.** The verifier gives not reproduced in both rounds, and the shuffle test, added after round 2, supports it. The criterion asks for both medians within tolerance and has no partial condition; both are about one and a half times the paper's values or more, and the pair count, the only part that fits, says nothing about independence. The outcome of round 2 is kept here and the change is recorded as proposed, for a third round.")
sub(51,"With linear time-warping, offset alignment gives the same histogram shifted by the mean duration, so onset- and offset-aligned classes are the same (shown for bird 2 below).","With linear time-warping, onset and offset alignment search the same interval of the syllable, but the classes can still differ in a few neurons, as peak positions move by a millisecond or two and each alignment has its own surrogates; both are shown for bird 2 below. The rule has settings the paper does not give: the 25 ms match, the 25 ms cut-out, the 3 ms `EDGE` within which a peak counts as the tail of a burst outside the window, and which syllable keeps the burst. They are varied in \"How firm is the double-detection rule\", after ed5-shared-ra-x-proportion. The rule was written after the first version's results were known. It requires only the neighbour's test to be significant, not the test of the type itself.")
sub(55,"The rule adjusted a window in 15 neurons (table above); in each, a burst in the gap between the two syllables was detected for both, and in 10 of them the class changed against the unadjusted table.","The rule adjusted a window in 15 neurons (table above). In 11 of them both unadjusted tests were significant, so a burst near the gap between two neighbouring syllables was detected for both; in the other 4 one of the two unadjusted tests was not significant (the rule asks only for the neighbour's), and none of these 4 changed class. In 10 neurons the class changed against the unadjusted table.")
sub(58,"with shift reading (a), 10 and 95 (P = 0.04).","with shift reading (a), 10 and 95 (P = 0.04). The outcome also depends on the rule's settings (sensitivity check below).")
sub(61,"because 11 early shared neurons have one peak at the end of beta and the other just before gamma.","because 11 early shared neurons have peaks more than 100 ms apart: 9 have one at the end of beta and the other just before gamma, and 2 have one just before beta and the other at the end of gamma.")
sub(64,"With 1 ms bins the ratios are 2.24, just outside, and 1.10.","With 1 ms bins the ratios are 2.24 and 1.10 (194 against 176 ms, 1.102), both marginally outside tolerance.")
add(76,"\nThe paper says that a *different* subset of neurons was active at bout onsets. That part does not hold here: all 4 neurons of exclusion reading (ii) take part in the protosequence, under each of its three readings (locked, rhythmic, both) and both shift readings. The criterion tests only the counts, so the outcome stands on them. The reading that makes the count fit also gives the whole population 91 pre-bout neurons against the paper's 187 (fig1de-bout-related).")
sub(80,"Offset-aligned as Fig. 4h (identical to onset-aligned under linear warping; both shown).","Offset-aligned as Fig. 4h; onset-aligned is shown too. The two search the same interval, and the neurons whose class differs are printed.")
sub(82,"onset-aligned, 22 and 21.","onset-aligned, 22 and 21. The difference is two alpha-specific neurons that are not significant offset-aligned: in one (to3779_2013-07-10_HVC-RA-1) the peak lies 2 ms later and only then is its window adjusted, in the other (to3779_2013-07-10_HVC-RA-2) the window is adjusted in both and P is 0.042 onset-aligned and 0.094 offset-aligned.")
sub(85,"outside the band of 3 to 5 shared.","outside the band of 3 to 5 shared. The outcome also depends on the rule's settings (sensitivity check below).")
sub(99,"with the margin rule, reading (a) gives 0.973 and 0.283.","with the margin rule, reading (a) gives 0.973 and 0.283. Every setting of the rule tried in the sensitivity check below keeps both means within tolerance.")
sub(102,"The readings differ, and reading (a)","The readings differ, so the outcome is fragile, and reading (a)")
sub(108,"(the paper's list of 20 is not given)","(the paper's list of 20 is not given, and comes from 4 birds where 3, birds 1, 2 and 4, are analysed here; the paper does not name the fourth in the legend, and the criterion leaves out bird 3)")
sub(137,"and Sound Analysis Pro is Windows software that cannot be installed in the locked environment. No public implementation pinned by the paper reproduces its feature definitions, and a reimplementation of the eight features was not attempted in this run.","and Sound Analysis Pro is Windows software that cannot be installed in the locked environment. The criterion does not require that program: it lets the author use an implementation of the features and state its parameters. This attempt did not write or run one, so the claim is blocked because the work was not done, not because it could not be run; a new attempt could test it.")
sub(139,"**Result: blocked (not_runnable).** The acoustic test needs the eight Sound Analysis Pro features, which were not computed.","**Result: blocked (other: not attempted).** The acoustic test needs the eight features of Sound Analysis Pro, for which this attempt wrote no implementation; the verifier disputed the earlier reason, not_runnable, and it is corrected here.")
sub(142,"| ed2qr-pairs-independent | partially reproduced |","| ed2qr-pairs-independent | partially reproduced (change to not reproduced proposed) |")
sub(142,"| ed5-shared-acoustic-difference | blocked: not runnable (the part without sound shown) |","| ed5-shared-acoustic-difference | blocked: other, the acoustic features were not computed in this attempt (the part without sound shown) |")
sub(142,"| model claims (8) | 7 reproduced, 1 not reproduced (motif strategy) |","| model claims (8) | 7 reproduced (model-ed10ik-new-chain assumed), 1 not reproduced (model-ed10eh-motif, assumed) |")
sub(142,"| fig4-bird2-before-beta | reproduced (assumed) |","| fig4-bird2-before-beta | reproduced on the counts (assumed); the \"different\" subset does not hold |")
sub(142,"The unadjusted result and the first version's broader rule are shown as well.","The unadjusted result and the first version's broader rule are shown as well, and the rule's settings are varied (SENS_SUMMARY).")
sub(142,"that the paper counts as motif.","that the paper does not define; counted as motif, it gives the paper's number of motif neurons (378).")
new[0]['source']="""## How firm is the double-detection rule

The rule that stands in for the paper's visual adjustment has settings the paper does not give. Here each is changed in turn and the claims that rest on the rule are computed again: the distance within which two peaks count as the same burst (match, 25 ms), the part of the window left out either side of the burst (cut-out, 25 ms), `EDGE` (3 ms), which syllable keeps the burst (the one whose window holds it furthest from an edge, or always the earlier or the later one), and whether both unadjusted tests must be significant. The settings used above are not changed by this check.""".splitlines(keepends=True)
new[2]['source']="SENSRES"
E
sed -i 's/^for i in (52,54,57,60,63,66): run(i)$/for i in (52,54,57,60,63,66): run(i)\nprint(PT["b1_bg_early"].set_index("key").loc["to3965_2013-09-25_HVC-X-3",["nb_A","nb_B","dbl_A","dbl_B"]].to_dict())/' $TMPDIR/d3b.py
python3 $TMPDIR/ednb.py && (CL='[9]' executed/okubo-2015/.venv/bin/python -W ignore $TMPDIR/d3b.py > $TMPDIR/b.out 2>&1); grep "^{'nb_A\|of the 22\|Error\|as used" $TMPDIR/b.out; tail -3 $TMPDIR/b.out; date -u
```

```
{'nb_A': np.str_('C'), 'nb_B': '', 'dbl_A': True, 'dbl_B': True}
                      as used 107/41/44/22  yes 10/93 P 0.029  yes 4/26 P 0.0005  yes 0.961/0.280  yes
of the 22 changed settings, criterion met in: fig3g 15, fig3h 19, fig4i 17, ed4j 22
                      as used 22/19 r 0.842  0.888/0.765 (P 0.010)   181/482 5.2e-05 0.0617 2.19/1.03 42/69 vs 10/103  0.34 (P 0.37, n 9)
of the 22 changed settings: all-pairs totals both within tolerance 20; ed4a early r within tolerance 13, late 0; fig4h r above 0.891 0; b2/d1 positive and significant 3; HVCRA against HVCX not different (P >= 0.05) 16, P range 0.0200 to 0.1881; CMH P below 0.05 22
of the 22 changed settings: all-pairs totals both within tolerance 20; ed4a early r within tolerance 13, late 0; fig4h r above 0.891 0; b2/d1 positive and significant 3; HVCRA against HVCX not different (P >= 0.05) 16, P range 0.0200 to 0.1881; CMH P below 0.05 22
sensitivity tables in 13 s
92.59307622909546
Mon Dec 28 01:57:56 UTC 2026
```

**Agent calls Bash**

```bash
cat > $TMPDIR/text2.py <<'E'
sub(44,"both are about one and a half times the paper's values or more,","r^2 is 1.65 times and the mutual information 1.48 times the paper's value,")
s_="".join(C[142]['source']).replace("(SENS_SUMMARY)","(of 22 changed settings, fig3g keeps its outcome in 15, fig3h in 19, fig4i in 17 and ed4j in all)")
C[142]['source']=s_.splitlines(keepends=True)
new[2]['source']="""**What the check shows.** The settings used are not on a knife edge towards larger values, but they matter towards smaller ones. Of 22 changed settings, the criterion stays met in 15 for fig3g-bird1-shared-specific, 19 for fig3h-bird1-shared-decrease, 17 for fig4i-bird2-shared-decrease and all 22 for ed4j-bias.

- **Match and cut-out from 20 to 40 ms:** all four claims stay met. With a cut-out of 10 or 15 ms, fig3g, fig3h and fig4i fail (29 to 31 shared neurons early in bird 1, 12 late, 5 or 8 late in bird 2). There the latency correlation of bird 1's early shared neurons also falls to near zero (r = -0.088 and 0.026), as without any adjustment, which suggests that the flank of the same burst, in a histogram smoothed over 20 ms, is still counted for both syllables. With a match of 10 or 15 ms, fig3g fails (26 and 25 shared).
- **`EDGE`:** from 1 to 10 ms nothing changes outcome; at 0 ms fig3g fails (27 shared).
- **Which syllable keeps the burst:** always the earlier one, fig4i fails (5 shared late); always the later one, fig3g (47 gamma-specific) and fig4i (3 shared late) fail.
- **Both unadjusted tests significant:** no outcome changes.

So fig3g and fig4i rest on the whole rule, fig3h mainly on the cut-out, and ed4j does not depend on the settings. Among the other claims, the fig4h latency correlation stays below 0.891 and the late one of ed4a below its bound in every setting; the all-pairs totals are both within tolerance in 20 of 22; the CMH P is below 0.05 in all; the early ed4a correlation is within tolerance in 13; bird 4's b2/d1 correlation is significant in 3. The HVCRA against HVCX comparison finds no difference in 16 of 22 (P from 0.020 to 0.188 over all settings), so that outcome depends on the rule as well as on the denominator.""".splitlines(keepends=True)
E
cat $TMPDIR/text2.py >> $TMPDIR/text.py; python3 $TMPDIR/ednb.py; grep -c "SENSRES\|SENSMD\|SENS_SUMMARY" entries/okubo-2015/reproduce_okubo_2015.ipynb
grep -c "—\|–" entries/okubo-2015/reproduce_okubo_2015.ipynb; grep -no "rather" entries/okubo-2015/*.ipynb entries/okubo-2015/*.py attempts/okubo-2015-01.yaml | head
python3 - <<'E'
import yaml
p='attempts/okubo-2015-01.yaml'; s=open(p).read(); d=yaml.safe_load(s)
for w in (100,110,115,120):
    for ind in (True,):
        t=yaml.dump(d,sort_keys=False,allow_unicode=True,width=w)
        import difflib
        print(w,t==s,sum(1 for _ in difflib.unified_diff(s.splitlines(),t.splitlines(),n=0)))
E
python3 - <<'E'
p='entries/okubo-2015/README.md'; s=open(p).read()
def r(a,b):
    global s; assert s.count(a)==1,a; s=s.replace(a,b)
r("| Locking and rhythm rising through development; protosequence latencies; coverage; simultaneous pairs; latency correlations of bird 1; totals over all pairs; skipping cycles; bird 2 after beta | Partially reproduced (9) |",
"| Locking and rhythm rising through development; protosequence latencies; simultaneous pairs (a change to not reproduced is proposed); skipping cycles | Partially reproduced (5) |\n| Coverage; latency correlations of bird 1; totals over all pairs; bird 2 after beta | Partially reproduced, resting on a stated assumption (4) |")
r("| Subsong locking (19 of 39); rhythmic neurons in subsong and the protosyllable stage; bout-related counts; latency correlations of the other pairs; bird 4's protosyllable-stage rhythms | Not reproduced (5) |",
"| Subsong locking (19 of 39); rhythmic neurons in subsong and the protosyllable stage; bird 4's protosyllable-stage rhythms | Not reproduced (3) |\n| Bout-related counts; latency correlations of the other pairs | Not reproduced, resting on a stated assumption (2) |")
r("acoustic differences (Sound Analysis Pro) | Blocked (4)","acoustic differences (the acoustic features were not computed in this attempt) | Blocked (4)")
r("7 reproduced, 1 not reproduced (three-group motif strategy) |","7 reproduced (one, the new chain at bout onset, on an assumption), 1 not reproduced (three-group motif strategy, on an assumption) |")
r("\nA failure to reproduce here","\nThe rule for the window adjustment has settings the paper does not give. The notebook varies them: the counts of shared\nand specific neurons in birds 1 and 2 hold for most settings, not for all.\nIn bird 2 before beta the counts match, but the 4 bout-onset neurons are part of the protosequence, where the paper\ncalls them a different subset.\n\nA failure to reproduce here")
r("the analysis, about 16 minutes; most of it is the surrogate tests of rhythmicity\n  for every neuron, run in 4 processes.","the analysis, under 20 minutes; the longest single step, about a third of it, is the\n  per-neuron measures with their surrogate tests (locking, bouts, rhythmicity), run in 4 processes.")
open(p,'w').write(s)
E
cat entries/okubo-2015/README.md | head -34
(time python tools/entry.py all entries/okubo-2015) > $TMPDIR/all.log 2>&1; tail -15 $TMPDIR/all.log; date -u
```

```
0
0
100 False 1392
110 False 15
115 False 1180
120 False 1286
# Okubo, Mackevicius, Payne, Lynch & Fee (2015) from CRCNS am-3

Tests the findings of [Okubo et al. (2015)](https://doi.org/10.1038/nature15741), "Growth and splitting of neural
sequences in songbird vocal development", on [CRCNS am-3](https://doi.org/10.6080/K01N7Z2Z), which holds the spike
times and syllable segments of 1,125 HVC projection neurons recorded in 32 juvenile zebra finches during singing.
The adult neurons the paper adds from earlier recordings are not in it. The model claims run a Python port of the
paper's own model code.

| Claims | Outcome |
|---|---|
| Neuron counts, stages and ages; protosyllable participation; latency shift from subsong to later stages; bird 1's protosequence; HVCRA and HVCX alike | Reproduced (7) |
| Shared and specific neurons of bird 1 early and late; shared fraction falling across birds and in bird 2; B/D sharing in bird 1; bias; shared proportions of HVCRA and HVCX; the IBI of shared and specific neurons; bird 2 before beta | Reproduced, resting on a rule standing in for the paper's visual window adjustment or on another stated assumption (9) |
| Locking and rhythm rising through development; protosequence latencies; simultaneous pairs (a change to not reproduced is proposed); skipping cycles | Partially reproduced (5) |
| Coverage; latency correlations of bird 1; totals over all pairs; bird 2 after beta | Partially reproduced, resting on a stated assumption (4) |
[... 28 more lines not kept]
```

**Agent**

The clean run passed in 1,005 s. Next I'm diffing every printed output against the version the verifier reviewed, to confirm that only the additions changed.

**Agent calls Bash**

```bash
cat > $TMPDIR/cmp.py <<'E'
import json,subprocess,difflib,os
new=json.load(open('executed/okubo-2015/reproduce_okubo_2015.ipynb'))['cells']
old=[]
s=open(os.environ['TMPDIR']+'/nb.txt').read()
import re
parts=re.split(r'\n#### CELL (\d+) (\w+) .*\n',s)[1:]
od={int(parts[i]):parts[i+2] for i in range(0,len(parts),3)}
for i,c in enumerate(new):
    j=i if i<103 else i-3
    if c['cell_type']!='code' or 103<=i<=105: continue
    o=[l for x in c['outputs'] for l in (''.join(x.get('text',[])) or ''.join(x.get('data',{}).get('text/plain',[]))).splitlines()]
    prev=od[j]; prev=prev[prev.index('---- OUT'):].splitlines() if '---- OUT' in prev else []
    f=lambda L:[l for l in L if l.strip() and l!='---- OUT']
    d=[l for l in difflib.unified_diff(f(prev),f(o),n=0,lineterm='') if not l.startswith(('@@','---','+++'))]
    if d:
        print('## cell',i,len(d)); [print('  ',l[:330]) for l in d[:14]]
E
python3 $TMPDIR/cmp.py
python3 - <<'E'
import json
c=json.load(open('executed/okubo-2015/reproduce_okubo_2015.ipynb'))['cells']
print(''.join(''.join(o.get('text',[])) for o in c[104]['outputs'])[-900:]); print(c[144]['outputs'][0]['text'] if c[144].get('outputs') else '')
E
```

```
## cell 1 86
   -                           claim                                                                                  status
   -            counts-neurons-birds                                        tested (juvenile part; adult neurons not public)
   -                  ed1a-stage-age                                                                                  tested
   -            fig1-subsong-locking                                                                                  tested
   -         fig1f-locking-increases                                                           tested (juvenile stages only)
   -    fig1f-rhythmic-protosyllable                                                                                  tested
   -         fig1fg-rhythm-increases                                                           tested (juvenile stages only)
   -           ed1c-burst-width-rate                 blocked: needs the adult neurons (data_missing); juvenile medians shown
   -             fig1de-bout-related                                                                                  tested
   -             fig2b-protosequence                                                                                  tested
   -                  ed2st-coverage                                                                                  tested
   -              ed2p-probabilistic                                                                                  tested
   -         ed2qr-pairs-independent                                                                                  tested
   -   fig2c-latency-subsong-earlier                                                                                  tested
## cell 8 2
   -1125 neurons in 355 s; peak memory of a worker 1.07 GB
   +1125 neurons in 345 s; peak memory of a worker 1.06 GB
## cell 20 2
   -per-type locking in 59 s; neurons with labelled types: 846
[... 96 more lines not kept]
```

**Agent calls Bash**

```bash
cat executed/okubo-2015/.clean-run.json | head -c 600; echo; grep -n "clean-run\|clean_run\|CLEAN" tools/entry.py | head -20; git check-ignore executed && echo ignored
```

```
{
 "entry": "okubo-2015",
 "hash": "1dedce49e68ed0a518aad83bbe771f4d3125778f2d2b929eeba91aafa8224f07",
 "finished": 1798424115,
 "results": [
  {
   "notebook": "reproduce_okubo_2015.ipynb",
   "ok": true,
   "seconds": 1005,
   "sha256": "84f1877171e1330b1929aef13c1e0fbb54315e0a955aae65ccd477584157e364"
  }
 ]
}

30:A run that passes leaves a stamp beside the executed copies (.clean-run.json):
68:STAMP = ".clean-run.json"                 # beside the executed copies: what they were made from (entry_hash)
executed
ignored
```

**Agent calls Bash**

```bash
cat >> $TMPDIR/text.py <<'E'
s_="".join(C[139]['source']); a_="Streaming the raw archives of birds 1 to 6 (about 30 GB) would take 15 to 20 minutes at the measured rate (about 30 MB/s), before decompression and feature extraction."
assert a_ in s_
C[139]['source']=s_.replace(a_,"Streaming the raw archives of birds 1 to 6 (about 30 GB) would take well under an hour at the rate printed above, which varies from run to run, before decompression and feature extraction; so the size of the data is not what blocks the claim.").splitlines(keepends=True)
sub(82,"two alpha-specific neurons that are not significant offset-aligned:","two alpha-specific neurons whose alpha test is no longer significant once the window is adjusted offset-aligned:")
E
python3 $TMPDIR/ednb.py
cat > $TMPDIR/rec.py <<'E'
import yaml,subprocess
p='attempts/okubo-2015-01.yaml'
s=subprocess.check_output(['git','show','HEAD:'+p]).decode()
d=yaml.safe_load(s)
O={o['claim']:o for o in d['outcomes']}
def n(c,a,b):
    t=O[c]['notes']; assert t.count(a)==1,(c,a); O[c]['notes']=t.replace(a,b)
def app(c,b): O[c]['notes']=O[c]['notes'].rstrip()+' '+b
# deviations: the rule's settings
RULE='The paper adjusted the shared/specific test interval'
SET=("Settings of the double-detection rule that the paper does not give for this step (assumption; hvc.DOUBLE_SETTINGS), the 25 ms match, the 25 ms cut-out, "
     "EDGE = 3 ms (a peak this close to the edge of its window is taken as the tail of a burst outside it, so the burst's time is read from the other syllable's peak), "
     "and the burst left to the syllable whose window holds it furthest from an edge. Only the neighbour's test has to be significant. The rule was written after "
     "the first rule's results were known. The notebook changes each setting in turn (section How firm is the double-detection rule).")
used=[]
for o in d['outcomes']:
    dv=o.get('deviations') or []
    for i,x in enumerate(dv):
        if x.startswith(RULE):
            dv.insert(i+1,SET); used.append(o['claim']); break
print(len(used),used)
S={
'fig3g-bird1-shared-specific':"Of 22 changed settings of the rule the criterion stays met in 15; it fails with a match or cut-out of 10 or 15 ms (25 to 31 shared), EDGE 0 (27) and the burst always left to the later syllable (47 gamma-specific).",
'fig3h-bird1-shared-decrease':"Of 22 changed settings of the rule the criterion stays met in 19; it fails with a cut-out of 10 or 15 ms (12 shared). It also fails under the margin rule.",
'fig4i-bird2-shared-decrease':"Of 22 changed settings of the rule the criterion stays met in 17; it fails with a cut-out of 10 or 15 ms (8 or 5 shared) and when the burst is always left to the earlier (5 shared) or the later syllable (3 shared).",
'ed4j-bias':"All 22 changed settings of the rule keep both means within tolerance.",
'ed4a-shared-latency-bird1':"Over 22 changed settings of the rule the early r is within tolerance in 13 (near zero with a cut-out of 10 or 15 ms) and the late r in none.",
'all-birds-shared-specific':"Both totals are within tolerance in 20 of 22 changed settings of the rule.",
'all-birds-shared-decrease':"The CMH P is below 0.05 in all 22 changed settings of the rule.",
'fig4h-bird2-shared-early':"The latency r stays below 0.891 in all 22 changed settings of the rule.",
'ed4bd-shared-latency-other':"Bird 4's b2/d1 correlation is positive and significant in 3 of 22 changed settings of the rule.",
'ed5-shared-ra-x-proportion':"Over 22 changed settings of the rule, reading (a) finds no difference in 16 (P from 0.020 to 0.188), so the outcome is fragile to the rule as well as to the denominator.",
'ed3j-shared-ibi-specific-doubled':"With bins (b) both ratios stay within tolerance in all 22 changed settings of the rule (2.19, and 1.03 to 1.08).",
'ed7-bird1-bd-shared-persist':"The late B/D shared fraction stays far above the late B/C one in all 22 changed settings of the rule.",
}
for c,t in S.items(): app(c,t)
n('ed3j-shared-ibi-specific-doubled',"185 ms (20 shared), 395 ms (76 specific)","185 ms (22 shared), 395 ms (85 specific)")
n('ed3j-shared-ibi-specific-doubled',"Bins (a), 176, 189 and 396 ms, ratios 2.25 and 1.07 (specific ratio just outside)","Bins (a), 176, 194 and 394 ms, ratios 2.24 and 1.10 (194/176 = 1.102), both marginally outside")
n('fig2b-protosequence',"is 99.4%, 92.7% and 97.8%.","is 100.0%, 91.6% and 97.3% in birds 2, 1 and 4. The criterion's condition on peak latencies is stricter than the paper's sentence, which supports the span with burst coverage above 90%; that part holds in all three birds.")
n('fig3g-bird1-shared-specific',"The rule adjusted a window in 15 neurons, each with a burst in the gap between the syllables detected for both; 10 changed class.","The rule adjusted a window in 15 neurons; 10 changed class. In 11 of the 15 both unadjusted tests were significant; in the other 4 one was not (the rule asks only for the neighbour's), and none of these 4 changed class.")
app('fig4h-bird2-shared-early',"The two neurons that are alpha-specific only onset-aligned are printed.")
x=O['fig4h-bird2-shared-early']['deviations']; i=[k for k,v in enumerate(x) if v.startswith('Offset- and onset-aligned classes can differ')][0]
x[i]="Offset- and onset-aligned classes can differ although both search the same interval of the syllable. Two neurons differ here, one whose peak lies 2 ms later offset-aligned and only then has its window adjusted, and one whose P after the adjustment is 0.042 onset-aligned and 0.094 offset-aligned, each alignment having its own surrogates; both alignments are shown."
n('motif-strategy-shared',"(a 31, b 53, c 26, d 48, e 15)","(a 31, b 53, c 26, d 48, e 15, f 48)")
app('fig1de-bout-related',"Exclusion reading (ii) moves the pre-bout total away from the paper, 91 neurons (61 + 30) against 187, where reading (i) gives 184; it is adopted as the more literal reading of the passage, and it is also the reading under which fig4-bird2-before-beta passes.")
n('fig4-bird2-before-beta',"Whether the 4 are a different set from the protosequence ('a different 4') is not tested.","The paper calls the bout-onset neurons a different subset; that part does not hold. All 4 neurons take part in the protosequence, under each of its three readings and both shift readings. The criterion tests only the counts, which decide the outcome. The exclusion reading that makes this count fit moves the pre-bout total of the whole population to 91, against the paper's 187 (184 under reading i).")
app('ed2st-coverage',"The paper's 20 syllables come from 4 birds; the 19 here come from 3 (birds 1, 2 and 4).")
O['ed2st-coverage']['deviations'].insert(1,"The paper's 20 syllables come from 4 birds (Extended Data Fig. 2s legend, 'n = 20 syllables, 4 birds'), and this analysis uses 3, birds 1, 2 and 4. The legend does not name the fourth bird, and the criterion leaves out bird 3.")
app('ed2qr-pairs-independent',"Added after round 2, participation shuffled over protosyllables gives a median r^2 of 0.004 and MI of 0.003 bits, and 6 of the 10 pairs are more dependent than shuffled (P < 0.05). A change to not_reproduced is proposed.")
q=O['ed2qr-pairs-independent']; q['proposed']=dict(outcome='not_reproduced',reason="The criterion asks for the pair count and both medians within tolerance and gives no partial condition. Both medians, which carry the claim, are outside under both bin readings (r^2 0.119 and 0.139 against 0.072 +/- 0.0072; MI 0.083 and 0.098 bits against 0.056 +/- 0.0056), and the pair count says nothing about independence, as the verifier argued in both rounds. A shuffle test added after round 2 shows that 6 of the 10 pairs participate more dependently than chance.")
O['ed2qr-pairs-independent']={**q}
a=O['ed5-shared-acoustic-difference']; a['blocked_by']='other'
n('ed5-shared-acoustic-difference',"to3965 alone 12.5 GB, streamed at about 30 MB/s here, so 15 to 20 min for all six before decompression). Sound Analysis Pro is Windows software that cannot be installed in the locked environment, the paper names no other implementation of its features, and a reimplementation was not attempted in this run.","to3965 alone 12.5 GB). Blocked because the work was not done, not because it could not be run. The criterion lets the author use any implementation of the features and state its parameters, and this attempt did not write one; Sound Analysis Pro itself is Windows software that cannot be installed in the locked environment. The size does not block it, as the notebook times the stream and all six archives would take well under an hour before decompression. A new attempt could test the claim.")
for o in d['outcomes']:
    if o['claim']=='ed2qr-pairs-independent': assert 'proposed' in o
for f in d['findings']:
    if f['kind']=='methods_unavailable' and "adjusted if necessary" in f['statement'].replace("''","'"):
        f['statement']=f['statement'].replace("Was this how","The counts depend on the rule's settings (with a cut-out of 10 or 15 ms either side of the burst, not 25 ms, bird 1 has 29 to 31 shared neurons early). Was this how"); print('finding ok', "The counts depend" in f['statement'])
# verification round 2
R1={r['claim']:r for r in d['verifications'][0]['results']}
GEN='"I agree with 41 of the 42 stated outcomes." The report gives no further reason for this claim.'
RULEV='Double-detection rule: "It is stated and reasonable, and closer to the Methods passage than the first rule." "It was written after the first rule\'s results were known, and fig3h, fig4i and ed4j became reproduced because of it." "No sensitivity check is shown, and EDGE appears only in hvc.py, not in the record."'
RR='No change of outcome. The notebook now varies the match, the cut-out, EDGE, who keeps the burst and whether both tests must be significant (22 changed settings), and the record gives EDGE and the other settings as part of the assumption. '
V={
'fig1f-rhythmic-protosyllable':('Changed since round 1; "agree".',None),
'model-ed10eh-motif':('Changed since round 1; "agree; reading (b) also leaves 18 neurons in two groups". The motif readings are "stated and reasonable". The summary did not mark this claim as assumed.','No change of outcome. The summary and the README now mark it as assumed.'),
'model-ed10ik-new-chain':('New-chain parameters are "stated and reasonable". The summary did not mark this claim as assumed.','No change of outcome. The summary and the README now mark it as assumed.'),
'ed1a-stage-age':('Agrees. The summary\'s "a stage, \'young adult\' ..., that the paper counts as motif" is "an inference from matching counts. The record says correctly that the paper does not define the stage."','No change of outcome. The summary now says the paper does not define the stage and that counting it as motif gives the paper\'s number.'),
'fig1de-bout-related':('Exclusion reading (ii) "is stated and is the more literal reading of the Methods. It fits the whole population worse. It gives 91 pre-bout neurons (61 + 30) against the paper\'s 187, where reading (i) gives 184. The record should say that the reading that makes fig4-bird2 pass moves fig1de\'s pre-bout total away from the paper."','No change of outcome. The notebook prints the pre-bout totals under every reading, and the notes of both claims say this.'),
'fig2b-protosequence':('The coverage in the notes (99.4%, 92.7% and 97.8%) is not what cell 107 prints, "100.0, 91.6 and 97.3%. All are still above 90%." The criterion requires peak latencies past the mean offset, while the paper supports "spanning" with coverage above 90%. "The partial outcome therefore rests on a condition stricter than the paper\'s sentence."','No change of outcome. The coverage is corrected in the notebook and the notes, which now also say that the criterion is stricter than the sentence. The verifier found no misreading that changes an outcome, so no question was added for a reader.'),
'ed2st-coverage':('The common warped window is "stated and reasonable". "The paper\'s 20 syllables come from 4 birds, and the claims file quotes this. The analysis uses 3 birds (1, 2 and 4), and neither the notebook nor the record mentions the difference."','No change of outcome. The notebook, the notes and a deviation now say so.'),
'ed2qr-pairs-independent':('"I still say not_reproduced; the record says partially_reproduced." "Both quantities that carry the claim miss tolerance by a wide margin: r² is 0.119 against 0.072, and MI is 0.083 against 0.056 bits. With 10 ms bins they are 0.139 and 0.098." "Only the pair count fits, and it says nothing about independence." "The criterion defines no partial band. The disagreement is recorded fairly."','The verifier\'s argument is accepted. No outcome may change in this round, so partially_reproduced is kept and not_reproduced is written under proposed, for a third round. A shuffle test was added; 6 of the 10 pairs are more dependent than chance.'),
'fig3g-bird1-shared-specific':(RULEV+' The notes said the 15 adjusted neurons each had a burst detected for both syllables; "in 4 of the 15 rows of cell 54, one of the two unadjusted tests is not significant". "None of these four changes class, so the counts stand." "fig3g and fig4i fail with no adjustment."',RR+'The criterion stays met in 15 of 22. The sentence on the 15 neurons is corrected in the notebook and the notes, and the adjustments of the other tables are now printed per neuron.'),
'fig3h-bird1-shared-decrease':('"agree, only under the new window rule (10 / 93, P = 0.029)". '+RULEV,RR+'The criterion stays met in 19 of 22, and fails with a cut-out of 10 or 15 ms.'),
'fig4i-bird2-shared-decrease':('"agree, only under the new rule (4 / 26, P = 0.00049)". '+RULEV,RR+'The criterion stays met in 17 of 22, and fails with a cut-out of 10 or 15 ms and under both other choices of who keeps the burst.'),
'ed4j-bias':('"agree, only under the new rule (0.961 / 0.280); the specific s.d. is 0.104 against 0.011". '+RULEV,RR+'The criterion stays met in all 22.'),
'fig4-bird2-before-beta':('"agree on the criterion, only under exclusion reading (ii)". "The paper says a different subset of 4 neurons bursts at bout onset. The record admits this was not tested. Listing the 4 neurons with their protosequence membership would settle it".','No change of outcome, as the criterion tests only the counts. The 4 neurons are now listed; all 4 take part in the protosequence under every reading, so the paper\'s "different subset" does not hold here, and the notes, the notebook and the README say so.'),
'ed3j-shared-ibi-specific-doubled':(RULEV+' The notes "are left over from the first version"; cell 63 prints 22 shared and 85 specific, and for bins (a) 176, 194 and 394 ms with ratios 2.24 and 1.10. The second ratio is 1.102, "so it is also marginally outside". "The outcome, under bins (b), is unaffected."',RR+'The notes and the notebook are corrected; both ratios with bins (a) are now said to be marginally outside.'),
'fig4h-bird2-shared-early':(RULEV+' The deviation said the offset- and onset-aligned windows\' margins differ, but "in type_test the two windows are the same interval". "The difference must come from something else".',RR+'The latency r stays below its bound in all 22. The two neurons whose class differs are printed. In one the peak lies 2 ms later offset-aligned and only then is the window adjusted; in the other P is 0.042 against 0.094. The deviation and the notebook are corrected.'),
'ed4a-shared-latency-bird1':(RULEV+' The notebook said 11 early shared neurons have one peak at the end of beta and the other just before gamma. "This holds for 9. The other two are reversed".',RR+'The late r is within tolerance in none, the early in 13. The sentence is corrected and the two counts are printed.'),
'all-birds-shared-specific':(RULEV+' The syllable pairs are "stated and reasonable".',RR+'Both totals stay within tolerance in 20 of 22.'),
'all-birds-shared-decrease':(RULEV+' The B/D and bird 4 boundaries are "stated and reasonable".',RR+'The CMH P is below 0.05 in all 22.'),
'ed4bd-shared-latency-other':(RULEV+' "It does not favour every claim: bird 4\'s b2/d1 correlation is now 0.339, against 0.76 in round 1."',RR+'The b2/d1 correlation is significant in 3 of 22.'),
'ed7-bird1-bd-shared-persist':(RULEV+' The B/D boundary is "stated and reasonable".',RR+'The late B/D shared fraction stays far above the late B/C one in all 22.'),
'ed5-shared-ra-x-proportion':('Denominator (a) "is stated, and the argument is sound: it counts only neurons tested for sharing. It was adopted after the readings split (P = 0.062 and 0.018), so the outcome is fragile. The record discloses the split." '+RULEV,RR+'Reading (a) finds no difference in 16 of 22, so the notes say the outcome is fragile to the rule too.'),
'motif-strategy-shared':('Agrees that it is blocked. The notes\' list of shared neurons per syllable "leaves out f, which is 48".','No change of outcome. f is added.'),
'ed5-shared-acoustic-difference':('"I agree it is blocked, but not with the reason not_runnable." "The criterion does not require the Sound Analysis Pro program." The record says a reimplementation was not attempted. "That means the work was not done, not that it could not be run."','Kept blocked; the reason is changed from not_runnable to other, and the notes say the work was not done and that a new attempt could do it. The features were not computed in this round, as the protocol leaves a change that needs an analysis not yet run to a new attempt.'),
}
res=[]
for o in d['outcomes']:
    c=o['claim']; rs,rp=V.get(c,(GEN,None))
    ag=c!='ed2qr-pairs-independent'
    res.append(dict(claim=c,agrees=ag,outcome='not_reproduced' if not ag else o['outcome'],reason=rs,response=rp or 'No change of outcome.'))
assert set(V)<=set(O)
d['verifications'].append(dict(date='2026-12-28',kind='agent',by=d['verifications'][0]['by'],
 reviewed='Round 2. The full executed notebook with its conclusions and summary, hvc.py, the claims file, the attempt record, the README and the relevant Methods passages. Nothing was re-run. The verifier agrees with 41 of the 42 outcomes and disagrees with ed2qr-pairs-independent; it also disputes the blocked reason of ed5-shared-acoustic-difference. It found no misreading of the paper in the claims file that changes an outcome, so no question was added for a reader. In reply, its text corrections were made, the sensitivity check of the double-detection rule and the listings it asked for were added, and the notebook was re-run; every number it reviewed is unchanged. Report in transcripts/okubo-2015/verifier-2-report.md.',results=res))
import re
t=yaml.dump(d,sort_keys=False,allow_unicode=True,width=110)
assert not re.search(r'—|\brather\b',t[t.index('verifications:'):]),'style'
open(p,'w').write(t)
assert yaml.safe_load(t)==d
E
python3 $TMPDIR/rec.py && git diff --stat && python tools/entry.py check entries/okubo-2015 | tail -5
```

```
12 ['fig3g-bird1-shared-specific', 'ed4a-shared-latency-bird1', 'ed3j-shared-ibi-specific-doubled', 'fig3h-bird1-shared-decrease', 'all-birds-shared-specific', 'all-birds-shared-decrease', 'fig4h-bird2-shared-early', 'fig4i-bird2-shared-decrease', 'ed4bd-shared-latency-other', 'ed7-bird1-bd-shared-persist', 'ed4j-bias', 'ed5-shared-ra-x-proportion']
finding ok True
 attempts/okubo-2015-01.yaml                   |  507 ++-
 entries/okubo-2015/README.md                  |   19 +-
 entries/okubo-2015/hvc.py                     |   84 +-
 entries/okubo-2015/reproduce_okubo_2015.ipynb |  221 +-
 tools/agent_run.py                            |   81 +-
 tools/archives/__init__.py                    |   49 +-
 tools/archives/crcns.py                       |    4 +-
 tools/archives/dandi.py                       |    7 +-
 tools/archives/dryad.py                       |   85 +-
 tools/archives/ebrains.py                     |    6 +-
 tools/archives/figshare.py                    |    6 +-
 tools/archives/openneuro.py                   |    9 +-
 tools/backfill_summaries.py                   |   21 +-
 tools/blind.sh                                |    2 +-
 tools/build_dryad_targets.py                  |    7 +-
 tools/build_figshare_targets.py               |    7 +-
 tools/build_openneuro_targets.py              |    7 +-
 tools/build_site.py                           | 5282 +++++++++++++++++++++++--
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/runtime_minutes: 20/runtime_minutes: 17/' entries/okubo-2015/entry.yaml
cp executed/okubo-2015/reproduce_okubo_2015.ipynb $TMPDIR/run1.ipynb
python tools/entry.py all entries/okubo-2015 > $TMPDIR/all.log 2>&1; tail -3 $TMPDIR/all.log
python3 - <<'E'
import json,os
a=json.load(open(os.environ['TMPDIR']+'/run1.ipynb'))['cells'];b=json.load(open('executed/okubo-2015/reproduce_okubo_2015.ipynb'))['cells']
g=lambda c:''.join(''.join(o.get('text',[])) for o in c.get('outputs',[])).splitlines()
for i,(x,y) in enumerate(zip(a,b)):
    for l,m in zip(g(x),g(y)):
        if l!=m: print(i,'|',l[:150],'|',m[:150])
    assert len(g(x))==len(g(y)),i
s=json.load(open('entries/okubo-2015/reproduce_okubo_2015.ipynb'))['cells']
print('sources match:',[c['source'] for c in s]==[c['source'] for c in b] or [''.join(c['source']) for c in s]==[''.join(c['source']) for c in b],'outputs in entry:',sum(bool(c.get('outputs')) for c in s))
E
python tools/entry.py check entries/okubo-2015 | tail -2; git status --short entries attempts questions claims; date -u
```

```
Installed kernelspec registry-okubo-2015 in executed/okubo-2015/.venv/share/jupyter/kernels/registry-okubo-2015
0 error(s)
pass  reproduce_okubo_2015.ipynb  (1019 s)
8 | 1125 neurons in 345 s; peak memory of a worker 1.06 GB | 1125 neurons in 355 s; peak memory of a worker 1.07 GB
20 | per-type locking in 58 s; neurons with labelled types: 846 | per-type locking in 62 s; neurons with labelled types: 846
52 | pair tables in 75 s | pair tables in 83 s
130 | bout-onset run (seed 1009): 20 s | bout-onset run (seed 1009): 19 s
141 | raw archive of bird 1: 12.5 GB; streamed 201 MB at 67 MB/s; birds 1 to 6 (about 30 GB) would take about 7 min to stream, before decompression and feat | raw archive of bird 1: 12.5 GB; streamed 201 MB at 66 MB/s; birds 1 to 6 (about 30 GB) would take about 8 min to stream, before decompression and feat
144 | notebook run time 16.7 min; peak memory of this process 1.13 GB | notebook run time 16.9 min; peak memory of this process 1.14 GB
sources match: True outputs in entry: 0
0 error(s)
 M attempts/okubo-2015-01.yaml
 M entries/okubo-2015/README.md
 M entries/okubo-2015/entry.yaml
 M entries/okubo-2015/hvc.py
 M entries/okubo-2015/reproduce_okubo_2015.ipynb
Mon Dec 28 02:33:50 UTC 2026
```

**Agent**

The round-2 revision of `okubo-2015-01` is finished: no outcome changed, and one change is proposed for a third round. The final clean run passed in 1,019 s with 0 check errors. Every number the verifier reviewed is unchanged; only added outputs, timings and warning line numbers differ. Nothing is committed.

## Outcomes
- **Totals:** still 23 reproduced, 9 partially reproduced, 6 not reproduced and 4 blocked.
- **Proposed change:** `ed2qr-pairs-independent`, from partially reproduced to not reproduced. The verifier's argument holds: both medians miss tolerance and the criterion has no partial condition. A new shuffle test also finds 6 of the 10 pairs more dependent than chance.
- **Blocked reason corrected:** `ed5-shared-acoustic-difference` is now `other` instead of `not_runnable`, because the acoustic features were never computed.

## Added
- **Sensitivity of the double-detection rule:** I changed its settings 22 ways and counted how often each criterion stays met.

| Claim | Criterion met (of 22) |
|---|---|
| `ed4j-bias` | 22 |
| `fig3h-bird1-shared-decrease` | 19 |
| `fig4i-bird2-shared-decrease` | 17 |
| `fig3g-bird1-shared-specific` | 15 |

- **Where the rule fails:** `fig3g`, `fig3h` and `fig4i` all fail when only 10 or 15 ms either side of the burst is cut out. `ed5-shared-ra-x-proportion` is also fragile to the rule.
- **Bird 2 before beta:** all 4 bout-onset neurons belong to the protosequence, so the paper's "different subset" does not hold here. The criterion tests only counts, so `fig4-bird2-before-beta` stays reproduced, and the notes, notebook and README say this.
- **Other listings:**
  - every adjusted window behind the claims
  - the two neurons whose class depends on alignment
  - pre-bout totals under each reading
  - the paper's 4 birds against 3 here for coverage

## Corrected
All ten text errors in the report are fixed, along with its points on the summary and README. The record now lists the rule's settings as part of the assumption, including the 3 ms `EDGE`.

## Not done
- **Acoustic features:** not computed, because the protocol leaves an analysis not yet run to a new attempt.
- **Reader question:** none added, because the verifier found no misreading that changes an outcome.
- **Model name:** the record's provenance still says `claude-opus-5-5`, but this revision ran on `claude-opus-5-6`. I left it for you to decide.

## End of run

29 turns, 52 minutes, $3.64 at API prices, result: success.
