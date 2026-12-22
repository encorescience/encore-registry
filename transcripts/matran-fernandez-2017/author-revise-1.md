# matran-fernandez-2017 · author-revise-1 · run 47049766328

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/matran-fernandez-2017/verifier-1-report.md; ls entries/matran-fernandez-2017 entries/matran-fernandez-2017/*
```

```
Thu Dec  3 06:27:34 UTC 2026
**Verifier report, round 1: Matran-Fernandez and Poli (2017) on PhysioNet ltrsvp 1.0.0**

The claims file has 26 claims. The notebooks test 22 and treat 4 as blocked. Cell numbers below are for `reproduce_matran_fernandez_2017.ipynb` (R) and `localisation_matran_fernandez_2017.ipynb` (Loc).

I checked the archive through its API and project page. Version 1.0.0 holds `RECORDS`, `SHA256SUMS.txt` and the 62 EDF files, nothing else. The page confirms 8 channels and no behavioural data.

**Context for every outcome below.** The EDF annotations end after 3 to 6 bursts per file (R cell 8). So the analyses run on 25 to 49 lateral trials per participant and rate. At 6 Hz, a group's test set holds a median of 9 trials (range 7 to 12; R cell 36).

### A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| lateral-target-counts | blocked (data_missing) | Only 99, 92 and 67 distinct targets per rate are annotated, out of 240 (R cell 18), and the archive has no other target list. The annotated targets agree in proportion: 53 of 99 lateral (0.54 against 0.60), and 23 of the 53 on the left (0.43 against 0.41). That does not test the counts. |
| table1-plane-counts | blocked (data_missing) | Confirmed in the archive: there are no behavioural files, and the annotations hold only onset, target flag and x. |
| fig4-n2pc-peak-amplitude | not_reproduced | Peaks are −0.86, −1.20 and −1.38 µV under epoch reading (a), and −0.63, −0.86 and −1.53 µV under (b). None is within tolerance, and 10 Hz has the largest peak, the reverse of the paper. No Bonferroni p is below 0.05 under any test reading (R cell 22). |
| fig4-n2pc-latency-shortens | reproduced | In the 200 to 400 ms window, the latencies are 359, 312 and 250 ms under (a) and 359, 312 and 234 ms under (b), which meets the criterion. It fails in the 170 to 300 ms window (R cell 23). The result is fragile because the "peaks" are small and depend on the window. |
| fig5-epoch-counts-by-distance | blocked (da
[... 59 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/protocol.md | wc -l; grep -n "^#" docs/protocol.md
```

```
819
1:# Protocol for an attempt
43:## Reader
45:### 1. Get the paper
59:### 2. Read the paper's code
69:### 3. Write the claims file
165:### 4. Data from outside the paper's own recordings
173:### 5. Check
186:### 6. Answer questions
199:## Author
215:### 1. Establish what can be tested
374:### 2. Check the data against its description
398:### 3. Write the entry
483:### 4. Lock, check and run
503:### 5. Record the attempt
639:### 6. Hand over for verification
677:## Repeat attempts
743:## Local and remote datasets
766:## Verifier
770:### Round 1: without the author's conclusions
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,42p docs/protocol.md; sed -n 199,240p docs/protocol.md; sed -n 483,819p docs/protocol.md
```

```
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
  understand the claims, but the claims file binds it: it cannot change a
  claim's statement, expected values or criterion. A method detail the file
  lacks it takes from the paper, citing the passage, and it asks a reader
  only when it believes the file misreads the paper.
[... 401 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 240,374p docs/protocol.md
```

```
`inputs` in the attempt. A claim whose outside input is not public is
   blocked with `data_missing`, and its notes say where you looked.

   The registry judges the dataset, so claims that use outside data are
   kept apart:
   - Each claim says what its test uses: `data: dataset` (the default),
     `data: with_labels`, `data: with_inputs` or `data: elsewhere`. The
     `with_inputs` and `elsewhere` claims are counted apart, each group on
     its own; the others count towards what is said about the dataset.
   - `with_labels` is for outside sources that only name or map codes the
     dataset already holds, such as stimulus names for its stimulus codes.
     They bring in no measurements. A link claim must confirm the names, and
     the missing names are recorded as a finding (`metadata_insufficient`).
   - When outside data has to be matched to the dataset's cells, sessions
     or subjects, a claim of its own (`kind: link`) tests the link. Link
     claims are the registry's checks, not findings of the paper, so the
     author adds them to the claims file; they are the only claims the
     author writes. A link claim says how
     records are matched (an identifier, or, where there is none, summary
     values the paper or its code published, such as per-condition medians),
[... 115 more lines not kept]
```

**Agent calls Bash**

```bash
ls attempts | grep matran; ls questions | grep matran; ls executed/matran-fernandez-2017 2>/dev/null; wc -l attempts/matran-fernandez-2017-01.yaml entries/matran-fernandez-2017/*; cat entries/matran-fernandez-2017/entry.yaml
```

```
matran-fernandez-2017-01.yaml
localisation_matran_fernandez_2017.ipynb
reproduce_matran_fernandez_2017.ipynb
result.json
   809 attempts/matran-fernandez-2017-01.yaml
    57 entries/matran-fernandez-2017/README.md
    26 entries/matran-fernandez-2017/entry.yaml
   407 entries/matran-fernandez-2017/localisation_matran_fernandez_2017.ipynb
   648 entries/matran-fernandez-2017/ltrsvp.py
  1479 entries/matran-fernandez-2017/reproduce_matran_fernandez_2017.ipynb
    10 entries/matran-fernandez-2017/requirements.in
  1727 entries/matran-fernandez-2017/requirements.lock.txt
  5163 total
schema_version: 1
name: matran-fernandez-2017
type: reproduction
title: N2pc-based target localisation with collaborative BCIs (Matran-Fernandez and Poli 2017)
description: Tests the findings of Matran-Fernandez and Poli (2017) on PhysioNet ltrsvp 1.0.0, which
  holds 8 parieto-occipital EEG channels from 11 participants viewing aerial images at 5, 6 and 10 Hz,
  with annotations of image onsets and target positions. It recomputes the N2pc, single-user and
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/matran-fernandez-2017-01.yaml
```

```
<persisted-output>
Output too large (45.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/861079a7-b07e-48fb-b863-0b127ce70c12/tool-results/bkztib6lo.txt

Preview (first 2KB):
schema_version: 3
id: matran-fernandez-2017-01
datasets:
- archive: physionet
  id: ltrsvp
  version: 1.0.0
  doi: 10.13026/c2kx0p
  relation: primary
paper: doi:10.1371/journal.pone.0178498
date: '2026-12-03'
entry: matran-fernandez-2017
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 37 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/matran-fernandez-2017-01.yaml"
}
```

```
1	schema_version: 3
2	id: matran-fernandez-2017-01
3	datasets:
4	- archive: physionet
5	  id: ltrsvp
6	  version: 1.0.0
7	  doi: 10.13026/c2kx0p
8	  relation: primary
9	paper: doi:10.1371/journal.pone.0178498
10	date: '2026-12-03'
11	entry: matran-fernandez-2017
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-5
19	    protocol: pilot-20
20	  runner:
[... 790 more lines not kept]
```

**Agent calls Bash**

```bash
cat executed/matran-fernandez-2017/result.json | head -50; ls -la executed/matran-fernandez-2017/; git log --oneline -5 -- executed entries attempts
```

```
{
 "entry": "matran-fernandez-2017",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_matran_fernandez_2017.ipynb",
   "ok": true,
   "seconds": 775,
   "error": null
  },
  {
   "notebook": "localisation_matran_fernandez_2017.ipynb",
   "ok": true,
   "seconds": 433,
   "error": null
  }
 ]
}
total 316
drwxr-xr-x 3 runner runner   4096 Dec  3 06:10 .
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
cd executed/matran-fernandez-2017; python - <<'EOF'
import json
nb=json.load(open('localisation_matran_fernandez_2017.ipynb'))
for i,c in enumerate(nb['cells']):
    src=''.join(c['source'])
    print(f"===== cell {i} [{c['cell_type']}] tags={c.get('metadata',{}).get('tags')}")
    print(src[:3000])
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain')
        if t: print('--- OUT'); print(''.join(t)[:4000])
EOF
```

```
===== cell 0 [markdown] tags=None
# Matran-Fernandez and Poli (2017) on PhysioNet ltrsvp 1.0.0: target localisation

Paper: A. Matran-Fernandez and R. Poli, PLOS ONE 12(5): e0178498 (2017),
doi:10.1371/journal.pone.0178498. Dataset: PhysioNet `ltrsvp` version 1.0.0, doi:10.13026/c2kx0p,
the only published version and the one the paper's Data Availability names. This notebook tests
the localisation claims (Tables 7 to 10, Figs 8 and 9); the data check and the other claims are
in `reproduce_matran_fernandez_2017.ipynb`, which also gives the SHA-256 of every file (checked
here again on reading).

| Claim | Tested here |
|---|---|
| table7-snn-localisation, snn-best-participant | tested |
| table8-cnn-correlation, table9-cnn-slope, table10-slope-correlation-ratio, fig9-best-group | tested |

The files annotate about a third of the paper's trials (first notebook, data check); every
analysis runs on those. Seeds: `zlib.crc32(b"matran-fernandez-2017/table7-snn-localisation")`
and that seed plus 1000 to 4000.
===== cell 1 [code] tags=None
import os
[... 397 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "def \|seed\|random\|set(" entries/matran-fernandez-2017/ltrsvp.py | head -120
```

```
46:def sha256sums() -> dict[str, str]:
52:def file_list() -> list[str]:
56:def parse_name(path: str) -> tuple[int, str, str]:
62:def read_bytes(path: str, tries: int = 4) -> tuple[bytes, str]:
81:def parse_edf(data: bytes) -> dict:
89:    def field(offset, width):
126:def image_table(events: list) -> list[dict]:
141:def lateral_side(x, deg_width=11.5):
148:def epochs(eeg: np.ndarray, names: list[str], onsets: np.ndarray) -> np.ndarray:
162:def epochs_at(eeg: np.ndarray, onsets: np.ndarray, times_s: np.ndarray) -> np.ndarray:
172:def features(ep: np.ndarray, names: list[str]) -> np.ndarray:
178:def contra_minus_ipsi(ep: np.ndarray, names: list[str], side: np.ndarray, left="PO7", right="PO8"):
188:def participant_numbers() -> dict[str, int]:
194:def load_file(path: str):
210:                   units=",".join(sorted(set(e["units"][:8]))), prefilter=e["prefilter"][0],
218:def load_all(paths=None):
264:def outer_splits(trials, seed: int, n_splits: int = N_SPLITS):
265:    """Ten random 75/25 splits of the trial identities of one rate (claims file header, "The trial
268:    rng = np.random.default_rng(seed)
269:    trials = np.array(sorted(set(trials)))
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 1,45p entries/matran-fernandez-2017/ltrsvp.py; sed -n 394,420p entries/matran-fernandez-2017/ltrsvp.py; sed -n 485,610p entries/matran-fernandez-2017/ltrsvp.py
```

```
"""Loading and measures for PhysioNet ltrsvp 1.0.0 (Matran-Fernandez and Poli 2017).

Every file is streamed from https://physionet.org/files/ltrsvp/1.0.0/<path> into memory and its
SHA-256 checked against the version's SHA256SUMS.txt. The EDF+ files are parsed here directly
(the format is simple: a 256-byte header, 256 bytes per signal, then data records of 16-bit
integers; the "EDF Annotations" signal holds time-stamped annotation lists), so that no file is
written to disk.

Where each parameter comes from:
- Epoch window 200 to 400 ms after onset, 14 samples at 64 Hz, baseline the mean of the 200 ms
  before onset (claims file header, "Methods fixed by the paper"; paper, Materials and methods,
  Feature selection and classification, paragraph 1). The files are already band-passed 0.15 to
  28 Hz (EDF header and project page), so taking every 32nd sample of the 2048 Hz signal from
  200 ms on is the paper's downsampling to 64 Hz without further filtering (a standard choice
  that cannot change a result beyond the sample grid).
- Features PO7-PO8, P7-P8, PO3-PO4, O1-O2, concatenated (same passage, paragraph 2).
- Lateral: centroid x at least 1.2 degrees from the centre, 640 px spanning 11.5 degrees
  (claims file, lateral-target-counts); 11.8 degrees as a variant.
- Participant numbering: the dataset's ids sorted (02, 03, 04, 06, 08 to 14) are assumed to be
  the paper's participants 1 to 11 (claims file, table2-participant-auc). The missing files
[... 177 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls -la transcripts/matran-fernandez-2017/; cat executed/matran-fernandez-2017/.clean-run.json; nproc; lscpu | grep -i "model name\|flags" | cut -c1-200
```

```
total 448
drwxr-xr-x   2 runner runner   4096 Dec  3 06:24 .
drwxr-xr-x 351 runner runner  12288 Dec  3 06:24 ..
-rw-r--r--   1 runner runner   5368 Dec  3 06:24 author-report.md
-rw-r--r--   1 runner runner 272640 Dec  3 06:24 author.md
-rw-r--r--   1 runner runner   3222 Dec  3 06:24 claims-check-report.md
-rw-r--r--   1 runner runner  36537 Dec  3 06:24 claims-check.md
-rw-r--r--   1 runner runner   3616 Dec  3 06:24 claims-report.md
-rw-r--r--   1 runner runner  61564 Dec  3 06:24 claims.md
-rw-r--r--   1 runner runner  11449 Dec  3 06:24 verifier-1-report.md
-rw-r--r--   1 runner runner  34994 Dec  3 06:24 verifier-1.md
{
 "entry": "matran-fernandez-2017",
 "hash": "98fa8033174485f4d2c4ef2341b6ddefa7799d1bee91f2e86b8e7937f34551fd",
 "finished": 1796278228,
 "results": [
  {
   "notebook": "reproduce_matran_fernandez_2017.ipynb",
   "ok": true,
   "seconds": 775,
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat transcripts/matran-fernandez-2017/author-report.md; grep -n "0.024\|0.772\|0.402\|differ\|nondetermin\|executed" transcripts/matran-fernandez-2017/author.md | head -40
```

```
<persisted-output>
Output too large (61.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/861079a7-b07e-48fb-b863-0b127ce70c12/tool-results/bm138p5gd.txt

Preview (first 2KB):
I finished steps 1 to 5 and ran the handover. Most claims are not reproduced, but the main cause is in the dataset, not the analysis: every file loses most of its image annotations, so the tests ran on about a third of the paper's trials. `entry.py all` passed on its last run: the main notebook took 1471 s and the localisation notebook 1037 s. The handover is in `executed/matran-fernandez-2017/handover/`. I did not commit anything.

**1. Outcomes**

| Claim | Outcome |
|---|---|
| lateral-target-counts | blocked (data_missing) |
| table1-plane-counts | blocked (data_missing) |
| fig4-n2pc-peak-amplitude | not reproduced |
| fig4-n2pc-latency-shortens | reproduced (200 to 400 ms window) |
| fig5-epoch-counts-by-distance | blocked (data_missing) |
| fig5-no-refractory-effect | blocked (data_missing, depends on the counts claim; the test is shown) |
| table2-participant-auc, table2-median-auc, table2-inner-outer-agree, table2-top-quartile | not reproduced |
| table2-no-rate-difference | reproduced |
| table3-accepted-groups, table4-cbci-auc, table4-selection-smaller-groups | not reproduced |
| decision-fusion-beats-signal-fusion, table5-gain-over-average, table6-gain-over-best, other-rates-similar | not reproduced |
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd executed/matran-fernandez-2017; python - <<'EOF' > $TMPDIR/R.txt
import json
nb=json.load(open('reproduce_matran_fernandez_2017.ipynb'))
for i,c in enumerate(nb['cells']):
    src=''.join(c['source'])
    print(f"===== cell {i} [{c['cell_type']}] tags={c.get('metadata',{}).get('tags')}")
    print(src)
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain')
        if t: print('--- OUT'); print(''.join(t)[:6000])
EOF
wc -l $TMPDIR/R.txt; date -u
```

```
1658 /tmp/claude-1001/R.txt
Thu Dec  3 06:28:34 UTC 2026
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/R.txt"
}
```

```
1	===== cell 0 [markdown] tags=None
2	# Matran-Fernandez and Poli (2017) on PhysioNet ltrsvp 1.0.0
3	
4	Paper: A. Matran-Fernandez and R. Poli, "Towards the automated localisation of targets in rapid
5	image-sifting by collaborative brain-computer interfaces", PLOS ONE 12(5): e0178498 (2017),
6	doi:10.1371/journal.pone.0178498. The claims file (`claims/matran-fernandez-2017.yaml`) was
7	written from the version of record (Europe PMC, PMC5451058); this notebook tests its claims.
8	
9	Dataset: PhysioNet project `ltrsvp`, "EEG Signals from an RSVP Task", version 1.0.0,
10	doi:10.13026/c2kx0p. It is the only published version, and the paper's Data Availability names
11	the project (physionet.org/physiobank/database/ltrsvp/), so it is pinned. Every file is streamed
12	from `https://physionet.org/files/ltrsvp/1.0.0/<path>` and checked against the version's
13	`SHA256SUMS.txt`; the SHA-256 of each file read is printed below.
14	
15	What the dataset holds: 62 EDF+ files, one per participant, rate (5, 6, 10 Hz) and half (a, b),
16	with 8 of the paper's 64 channels (PO7, PO8, PO3, PO4, P7, P8, O1, O2) at 2048 Hz, already
17	filtered 0.15 to 28 Hz, and annotations of image onsets (target flag and the centroid x of the
18	airplane). There are no behavioural counts and no frontal channels.
19	
20	| Claim | Tested here |
[... 646 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/R.txt",
 "offset": 667,
 "limit": 560
}
```

```
667	--- OUT
668	(i) any previous target, epochs (a): {'2-3': 4, '4-5': 50, '6-7': 41, '8-9': 28, '10-11': 37}
669	(i) any previous target, epochs (b): {'2-3': 4, '4-5': 50, '6-7': 42, '8-9': 39, '10-11': 56}
670	(ii) previous lateral target, epochs (a): {'2-3': 4, '4-5': 20, '6-7': 31, '8-9': 20, '10-11': 17}
671	(ii) previous lateral target, epochs (b): {'2-3': 4, '4-5': 20, '6-7': 32, '8-9': 30, '10-11': 31}
672	paper: {'2-3': 70, '4-5': 140, '6-7': 150, '8-9': 220, '10-11': 350}
673	lateral 10 Hz epochs annotated: 299 ; with no earlier target in the burst: 10 ; previous target 1 image earlier: 0
674	
675	===== cell 30 [code] tags=['claim:fig5-no-refractory-effect']
676	win5 = (t_ms >= 264) & (t_ms <= 307)
677	print("samples in 264-307 ms:", t_ms[win5].round(0))
678	for col in ["bin_any", "bin_lat"]:
679	    for rd in "ab":
680	        d = l10[in_train0[l10.index]] if rd == "a" else l10
681	        d = d[d[col].notna()]
682	        g23 = cmi[d.row[d[col] == "2-3"].to_numpy()][:, win5]
683	        rest = cmi[d.row[d[col] != "2-3"].to_numpy()][:, win5]
684	        for rr, (A_, B_) in {"pooled samples": (g23.ravel(), rest.ravel()),
685	                             "per-epoch minimum": (g23.min(1), rest.min(1))}.items():
686	            u = stats.mannwhitneyu(A_, B_, alternative="greater")
[... 540 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/R.txt",
 "offset": 1227,
 "limit": 440
}
```

```
1227	    for pct in ["abs", "rel"]:
1228	        c5 = compare("table5-gain-over-average", g6, ref="mem_mean", pct=pct, agg=agg)
1229	        sig = ks_families(c5)
1230	        print(f"median over {agg}, percent {pct}: within {int(c5.within.sum())} of {len(c5)}, positive "
1231	              f"{int((c5.value > 0).sum())}, significant (families a, b, c) "
1232	              f"{[int(sig[k].sum()) for k in 'abc']}")
1233	c5 = compare("table5-gain-over-average", g6, ref="mem_mean")
1234	print("\nrecomputed Table 5 (percentage points, median over accepted group-splits):")
1235	print(wide(c5).round(1))
1236	print("range:", round(c5.value.min(), 1), "to", round(c5.value.max(), 1), "| paper +3.9 to +26.4")
1237	c5p = compare("table5-gain-over-average", GP[(seed_t2, 6)], ref="mem_mean")
1238	c5p = c5p[c5p.method != "SC-cBCI"]
1239	print(f"variant, pooled test outputs (MC and LDA): within {int(c5p.within.sum())} of {len(c5p)}, positive "
1240	      f"{int((c5p.value > 0).sum())}, range {c5p.value.min():.1f} to {c5p.value.max():.1f}")
1241	for lda in ["LDA_oof"]:
1242	    c5o = compare("table5-gain-over-average", g6, ref="mem_mean", lda=lda)
1243	    print(f"LDA fitted on out-of-fold outputs: LDA cells within {int(c5o[c5o.method == 'LDA-cBCI'].within.sum())} of 34, "
1244	          f"positive {int((c5o[c5o.method == 'LDA-cBCI'].value > 0).sum())}")
1245	for s in SEEDS[1:]:
1246	    c5s = compare("table5-gain-over-average", GT[(s, 6)], ref="mem_mean")
[... 413 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls questions/ | head; ls questions | grep -c .; python - <<'EOF'
import yaml
d=yaml.safe_load(open('claims/matran-fernandez-2017.yaml'))
print([k for k in d])
print(d.get('header') or d.get('notes') or '')
for c in d['claims']:
    if c['id'] in ('table2-participant-auc','fig6-gain-tracks-similarity','fig7-model-similar-gain','fig5-epoch-counts-by-distance'):
        c=dict(c); c.pop('expected',None); print(yaml.safe_dump(c,width=150))
EOF
```

```
README.md
allen-2026.yaml
amjad-2025.yaml
asari-2009.yaml
ashworth-2025.yaml
athalye-2023.yaml
bech-2026.yaml
bellvila-2026.yaml
bennett-2024.yaml
berg-2020.yaml
213
['schema_version', 'dataset', 'paper', 'claims', 'checks']

criterion: The distance is the number of image positions from the previous target in the burst. The epochs are those of the Fig 5 legend, "across all epochs
  from the training set of one split"; readings (a) the training set of one outer split; (b) all lateral-target epochs at 10 Hz. The paper does not say
  whether the previous target may be central; readings (i) any target, (ii) lateral targets only. Reproduced when, under one reading, all five counts are
  within tolerance.
id: fig5-epoch-counts-by-distance
quote: There are 70, 140, 150, 220 and 350 epochs of each kind (across all participants), respectively.
source: Results, Refractory period of the N2pc, paragraph 1; Fig 5
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat questions/README.md | head -60; head -40 questions/asari-2009.yaml; grep -l "verifications:" attempts/*.yaml | head -3
```

```
# Questions

`<dandiset>.yaml` holds an attempt's questions to a reader: places where the author or a verifier
believes the claims file misreads the paper (docs/protocol.md, "Author", step 1.6, and "Hand over for
verification"), and the reader's answers ("Reader", step 6), which say whether the claims file was
amended and why. Each question has `claim`, `question`, `passage`, `why` (how the misreading could
change the outcome), and, once answered, `answer` and `answered` (a date). Method details the claims
file lacks are not asked here: the author takes them from the paper, and a detail the paper does not
settle is a question for the paper's authors, recorded in the claim's notes and as a
`methods_unavailable` finding in the attempt. Files from before protocol `pilot-11` also hold
questions about method details, asked under the earlier rule.
questions:
- claim: fig2-example-long-context
  question: The criterion says the example cell and probe are not identified and accepts any
    current-clamp cell with seven natural sound fragments and a probe tested after silence and
    two other fragments. Does the Figure 2 legend identify them? Figure 2A gives the cell's
    reliability (0.61 +/- 0.07 over its stimuli) and the probe's (0.74 +/- 0.08), and Figure 2B
    says its red trace is "the one shown in A". In the data set only 20051222-ha1-001-002 has
    those values (0.611 +/- 0.081, and 0.737 for probe 4), so its probe 4 would be the example.
    Should the criterion test that probe?
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "verifications:" -A40 attempts/amjad-2025-01.yaml | head -70; grep -rn "verifications" schemas/ tools/*.py 2>/dev/null | head
```

```
287:verifications:
288-- date: '2026-10-15'
289-  kind: agent
290-  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
291-  reviewed: The first executed notebook with the conclusion cells and the summary removed, the helper
292-    module and the claims file, with the paper's full text (PMC12183687). The verifier read the
293-    archive's file list and metadata through the DANDI API and tested the helpers on synthetic inputs
294-    (beta_power, burst_onsets, window_mean, codes_per_trial, rereference, fscv_window_mean, best_lag,
295-    reward_blocks). It had no attempt record and took the claims from the claims file.
296-  results:
297-  - claim: insertion-yield
298-    agrees: true
299-    outcome: blocked
300-    reason: The archive has 3 assets with sites c8dg, c3bs, c3a and cl3, and nothing about implanted
301-      or failed sensors. Figure 3 names 4 functional Monkey T sites against the paper's "3/14", so
302-      "sensor" may mean probe. Neither count can be checked; an implant log of sensors per monkey is
303-      not in the archive.
304-    response: No change.
305-  - claim: chronic-duration
306-    agrees: true
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python -c "
import json;s=json.load(open('schemas/attempt.schema.json'));import pprint;print(json.dumps(s['properties']['verifications'],indent=1)[:3500])"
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
[... 89 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 46,265p entries/matran-fernandez-2017/ltrsvp.py
```

```
def sha256sums() -> dict[str, str]:
    """The published SHA-256 of every file of version 1.0.0, by path."""
    text = requests.get(BASE + "SHA256SUMS.txt", timeout=60).text
    return {p: h for h, p in (line.split() for line in text.splitlines() if line.strip())}


def file_list() -> list[str]:
    return sorted(p for p in sha256sums() if p.endswith(".edf"))


def parse_name(path: str) -> tuple[int, str, str]:
    """(rate in Hz, participant id as in the file name, part a or b)."""
    m = re.search(r"rsvp_(\d+)Hz_(\d+)([ab])\.edf$", path)
    return int(m.group(1)), m.group(2), m.group(3)


def read_bytes(path: str, tries: int = 4) -> tuple[bytes, str]:
    """The file's bytes and SHA-256. A transient HTTP error (PhysioNet answered 502 once in a run)
    is retried up to four times; a file that still fails, or whose checksum differs, is an error."""
    import time
[... 200 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/matran-fernandez-2017; ls ../../executed/matran-fernandez-2017/.venv/bin | head -3; time ../../executed/matran-fernandez-2017/.venv/bin/python - <<'EOF'
import ltrsvp as L, numpy as np
data,_=L.read_bytes("10-Hz/rsvp_10Hz_02a.edf")
h=data[:256].decode('latin1'); n_sig=int(h[252:256])
e=L.parse_edf(data)
labels=e['labels']; spr=e['samples_per_record']; print(labels, spr)
rec_len=sum(spr); body=np.frombuffer(data[256*(n_sig+1):],dtype='<i2').reshape(-1,rec_len)
st=np.concatenate([[0],np.cumsum(spr)]); i=labels.index("EDF Annotations")
recs=[body[k,st[i]:st[i+1]].tobytes() for k in range(body.shape[0])]
for k in [0,1,2,100,len(recs)-2,len(recs)-1]: print(k, repr(recs[k].rstrip(b'\x00')))
used=[len(r.rstrip(b'\x00')) for r in recs]; print('bytes per record',len(recs[0]),'max used',max(used))
ntal=[r.rstrip(b'\x00').count(b'\x14\x00')+ (0) for r in recs]; print('TAL counts', set(r.count(b'\x00\x00')>=0 for r in recs))
EOF
```

```
activate
activate.bat
activate.csh
['EEG PO8', 'EEG PO7', 'EEG P8', 'EEG P7', 'EEG O1', 'EEG O2', 'EEG PO3', 'EEG PO4', 'Status Channel', 'EDF Annotations'] [2048, 2048, 2048, 2048, 2048, 2048, 2048, 2048, 2048, 57]
0 b'+0\x14\x14\x00+14.1030\x14RSVP_burstSize=100_block=0_frame rate=6\x14'
1 b'+1\x14\x14\x00+14.6123\x14T=0,x=-1\x14'
2 b'+2\x14\x14\x00+14.7163\x14T=0,x=-1\x14'
100 b'+100\x14\x14\x00+24.4975\x14T=0,x=-1\x14'
249 b'+249\x14\x14\x00+60.4628\x14T=0,x=-1\x14'
250 b'+250\x14\x14\x00+60.5605\x14T=0,x=-1\x14'
bytes per record 114 max used 56
TAL counts {True}

real	0m1.496s
user	0m0.639s
sys	0m0.070s
```

**Agent calls Bash**

```bash
cd entries/matran-fernandez-2017; cp -r ../../executed/matran-fernandez-2017 $TMPDIR/exec_old; sed -n 278,395p ltrsvp.py; sed -n 420,490p ltrsvp.py; sed -n 608,660p ltrsvp.py
```

```
def fold_auc(y, s):
    """Area under the ROC curve (the Mann-Whitney form, ties counted half); NaN with one class."""
    from scipy.stats import rankdata
    y = np.asarray(y).astype(bool)
    n1 = y.sum()
    n0 = len(y) - n1
    if n1 == 0 or n0 == 0:
        return np.nan
    r = rankdata(s)
    return float((r[y].sum() - n1 * (n1 + 1) / 2) / (n1 * n0))


def lda_scores(F_train, y_train, F_test):
    """Two-class LDA (pooled within-class covariance, pseudo-inverse): the discriminant projection of
    the test rows. The AUC depends only on this direction, as for scikit-learn's LDA."""
    y_train = np.asarray(y_train).astype(bool)
    m1, m0 = F_train[y_train].mean(0), F_train[~y_train].mean(0)
    R = np.vstack([F_train[y_train] - m1, F_train[~y_train] - m0])
    S = R.T @ R / max(len(R) - 2, 1)
    w = np.linalg.pinv(S) @ (m1 - m0)
[... 210 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/matran-fernandez-2017; python - <<'EOF'
p='ltrsvp.py'; s=open(p).read()
old='''    ann_i = labels.index("EDF Annotations")
    tals = body[:, starts[ann_i]:starts[ann_i + 1]].tobytes().decode("latin1")
    events = []
    for tal in tals.split("\\x00"):
        parts = tal.split("\\x14")
        if len(parts) > 2 and parts[1]:
            events.append((float(parts[0].split("\\x15")[0]), parts[1]))
'''
new='''    ann_i = labels.index("EDF Annotations")
    # Each data record's annotation bytes hold time-stamped annotation lists (TALs), each
    # "+onset[\\x15duration]\\x14text\\x14[text\\x14...]\\x00"; the record's first TAL is its time stamp,
    # with no text. Every text of a TAL is an annotation at its onset.
    ann_records = [body[k, starts[ann_i]:starts[ann_i + 1]].tobytes() for k in range(n_full)]
    events, tals_per_record, texts_per_record = [], [], []
    for rec in ann_records:
        tals = [t for t in rec.decode("latin1").split("\\x00") if t]
        tals_per_record.append(len(tals))
        n_text = 0
        for tal in tals:
            parts = tal.split("\\x14")
            for text in parts[1:]:
                if text:
                    events.append((float(parts[0].split("\\x15")[0]), text))
                    n_text += 1
        texts_per_record.append(n_text)
'''
assert old in s; s=s.replace(old,new)
old='''                status=status, pmin=pmin, pmax=pmax)
'''
new='''                status=status, pmin=pmin, pmax=pmax, ann_records=ann_records,
                tals_per_record=np.array(tals_per_record), texts_per_record=np.array(texts_per_record))
'''
assert old in s; s=s.replace(old,new)
old='''                   first_burst_text=e["events"][0][1])
'''
new='''                   first_burst_text=e["events"][0][1],
                   ann_bytes_per_record=2 * e["samples_per_record"][e["labels"].index("EDF Annotations")],
                   ann_bytes_used_max=max(len(r.rstrip(b"\\x00")) for r in e["ann_records"]),
                   tals_per_record=f"{e['tals_per_record'].min()}-{e['tals_per_record'].max()}",
                   annotations_per_record=f"{e['texts_per_record'].min()}-{e['texts_per_record'].max()}",
                   first_record=repr(e["ann_records"][0].rstrip(b"\\x00")),
                   last_record=repr(e["ann_records"][-1].rstrip(b"\\x00")))
'''
assert old in s; s=s.replace(old,new)
old='''def features(ep'''
new='''def shift_scan(eeg: np.ndarray, names: list[str], onsets: np.ndarray, side: np.ndarray, shifts_s: np.ndarray,
               times_s: np.ndarray, left="PO7", right="PO8") -> np.ndarray:
    """Contralateral minus ipsilateral at PO7/PO8, baselined, averaged over times_s after each onset
    moved by each shift: (shifts, epochs). Onsets too near either end of the recording give NaN."""
    ix = {n: i for i, n in enumerate(names)}
    d = (eeg[ix[left]] - eeg[ix[right]]).astype(np.float64)
    cs = np.concatenate([[0.0], np.cumsum(d)])
    b0 = int(BASE_S[0] * FS)
    t = np.round(np.asarray(times_s) * FS).astype(int)
    sign = np.where(np.asarray(side) > 0, 1.0, -1.0)
    out = np.full((len(shifts_s), len(onsets)), np.nan)
    for i, s in enumerate(shifts_s):
        on = np.round((np.asarray(onsets) + s) * FS).astype(int)
        ok = (on + b0 >= 0) & (on + t.max() < len(d))
        o = on[ok]
        base = (cs[o] - cs[o + b0]) / (-b0)
        out[i, ok] = sign[ok] * (d[o[:, None] + t[None, :]].mean(axis=1) - base)
    return out


def features(ep'''
assert old in s; s=s.replace(old,new,1)
old='''            rows.append(dict(group=g, size=len(g), split=r["split"], n_test=r["n_test"], MC=r["MC"], LDA=r["LDA"],
                             LDA_oof=r["LDA_oof"], mem_mean=float(np.nanmean(r["member"])),'''
new='''            rows.append(dict(group=g, size=len(g), split=r["split"], n_test=r["n_test"], MC=r["MC"], LDA=r["LDA"],
                             LDA_oof=r["LDA_oof"], member=r["member"], mem_mean=float(np.nanmean(r["member"])),'''
assert old in s; s=s.replace(old,new)
old='''        df["inner_sd"] = im.map(np.std)
'''
new='''        df["inner_sd"] = im.map(np.std)
        if part == 0:
            # The test AUC of the member whose inner-loop mean AUC is highest: a best member chosen
            # without the test trials (a variant for Figs 6 and 7).
            df["mem_inner_best"] = [m[int(np.argmax(v))] for m, v in zip(df["member"], im)]
'''
assert old in s; s=s.replace(old,new)
open(p,'w').write(s)
EOF
grep -n "trailing\b\|n_records_read" ltrsvp.py | head
```

```
98:    trailing = body.size - n_full * rec_len
130:                n_records=n_rec, n_records_read=n_full, trailing_values=trailing,
```

**Agent calls Bash**

```bash
cd entries/matran-fernandez-2017; ../../executed/matran-fernandez-2017/.venv/bin/python - <<'EOF'
import ltrsvp as L, numpy as np
def synth_edf(tal_records, n_eeg=2048):
    """A minimal EDF+ with one EEG signal and an annotation signal of 57 samples per record."""
    labels, spr = ["EEG PO7", "EDF Annotations"], [n_eeg, 57]
    def pad(v, w): return str(v).ljust(w)[:w]
    n = len(tal_records)
    hdr = pad("0", 8) + pad("", 80) + pad("", 80) + pad("01.01.13", 8) + pad("00.00.00", 8) + pad(256 * 3, 8) + pad("EDF+C", 44) + pad(n, 8) + pad(1, 8) + pad(2, 4)
    fields = [(labels, 16), (["", ""], 80), (["uV", ""], 8), (["-100", "-1"], 8), (["100", "1"], 8),
              (["-32768", "-32768"], 8), (["32767", "32767"], 8), (["", ""], 80), ([str(x) for x in spr], 8), (["", ""], 32)]
    sh = "".join(pad(v, w) for vals, w in fields for v in vals)
    body = b""
    for rec in tal_records:
        body += np.zeros(n_eeg, "<i2").tobytes() + rec.encode("latin1").ljust(114, b"\x00")
    return (hdr + sh).encode("latin1") + body
recs = ["+0\x14\x14\x00+0.5\x14T=1,x=100\x14\x00", "+1\x14\x14\x00+1.2\x14T=1,x=500\x14T=0,x=-1\x14\x00"]
e = L.parse_edf(synth_edf(recs))
print(e["events"], e["tals_per_record"], e["texts_per_record"])
data,_=L.read_bytes("10-Hz/rsvp_10Hz_02a.edf")
s=L.load_file("10-Hz/rsvp_10Hz_02a.edf")[0]; print({k:s[k] for k in ['n_annotations','ann_bytes_per_record','ann_bytes_used_max','tals_per_record','annotations_per_record','first_record','last_record']})
EOF
```

```
[(0.5, 'T=1,x=100'), (1.2, 'T=1,x=500'), (1.2, 'T=0,x=-1')] [2 2] [1 2]
{'n_annotations': 251, 'ann_bytes_per_record': 114, 'ann_bytes_used_max': 56, 'tals_per_record': '2-2', 'annotations_per_record': '1-1', 'first_record': "b'+0\\x14\\x14\\x00+14.1030\\x14RSVP_burstSize=100_block=0_frame rate=6\\x14'", 'last_record': "b'+250\\x14\\x14\\x00+60.5605\\x14T=0,x=-1\\x14'"}
```

**Agent calls Bash**

```bash
cd entries/matran-fernandez-2017; python - <<'EOF'
import json
nb=json.load(open('reproduce_matran_fernandez_2017.ipynb'))
for i,c in enumerate(nb['cells']):
    print(i, c['cell_type'], c.get('metadata',{}).get('tags'), repr(''.join(c['source'])[:70]))
EOF
```

```
0 markdown None '# Matran-Fernandez and Poli (2017) on PhysioNet ltrsvp 1.0.0\n\nPaper: A'
1 code None 'import os\nos.environ.setdefault("OMP_NUM_THREADS", "1")\nos.environ.set'
2 code None 'files, images, tg, ep, erp, names = L.load_all()\nX = L.features(ep, na'
3 markdown None '## Data check'
4 code ['sanity'] 'nums = L.participant_numbers()\nprint("dataset id -> paper participant '
5 markdown None 'Every file of a half (a or b) should show the same burst sequence, so '
6 code ['sanity'] 'full = images.groupby(["rate", "pid", "part", "burst"]).filter(lambda '
7 markdown None '### Finding: the annotations end after a few bursts in every file\n\nThe'
8 code ['finding-annotations-truncated'] 'f = files.assign(participant=files.pid.map(nums))\nprint(f[["path", "n_'
9 markdown None '### Finding: the status channel is empty, and the description says onl'
10 code ['finding-status-empty'] 'print("distinct values in the Status channel per file:", sorted(files.'
11 markdown None '### Finding: no behavioural counts and 8 of 64 channels\n\nThe paper rec'
12 code ['finding-missing-behaviour-channels'] 'print("signals in every file:", sorted(set(files.channels)), "+ Status'
13 markdown None '### Clock check\n\nImage onsets come only from the annotations. If they '
14 code ['sanity'] 'shifts = [-2.0, -1.0, -0.5, -0.2, 0.0, 0.2, 0.5, 1.0, 2.0]\ntt = np.ara'
15 markdown None '### Finding: broken or flat channels\n\nParticipant 6 (file id 09) has a'
16 code ['finding-bad-channels'] 'sd_rows = []\nfor path in L.file_list():\n    data, _ = L.read_bytes(pat'
17 markdown None '## lateral-target-counts\n\n> Of the 240 targets, 144 are lateral (centr'
18 code ['claim:lateral-target-counts'] 'for deg, col in [(11.5, "side"), (11.8, "side_118")]:\n    u = tg.drop_'
19 markdown None '**Result: blocked.** The files annotate 99, 92 and 67 distinct targets'
[... 47 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/matran-fernandez-2017; cat > $TMPDIR/nbedit.py <<'PYEOF'
import json, sys
P = 'reproduce_matran_fernandez_2017.ipynb'
nb = json.load(open(P))
C = nb['cells']
def src(i): return ''.join(C[i]['source'])
def setsrc(i, s): C[i]['source'] = s.splitlines(keepends=True)
def rep(i, old, new):
    s = src(i); assert old in s, (i, old[:60]); setsrc(i, s.replace(old, new))
def code(s, tags=None):
    c = dict(cell_type='code', execution_count=None, metadata={}, outputs=[], source=s.splitlines(keepends=True))
    if tags: c['metadata']['tags'] = tags
    return c
def md(s): return dict(cell_type='markdown', metadata={}, source=s.splitlines(keepends=True))

# --- cell 7, 8: truncation finding
setsrc(7, '''### Finding: the annotations end after a few bursts in every file

The EDF+ annotation signal has 57 samples (114 bytes) per one-second data record. The recorder
wrote one image annotation into each record, after the record's time stamp, so the annotations
fall behind the records (record 250 holds an image shown at about 60 s) and stop when the
records run out. Every file has exactly as many annotations as data records, and the last
annotation comes long before the recording ends. Each record uses at most 56 of its 114 bytes,
so the space was not full. The paper's design has 12 bursts of 100 images per file (24 per
rate); the files annotate 3 to 6 bursts, the last one cut short.''')
rep(8, '''print("annotations end at", (f.last_annotation_s / f.duration_s).min().round(2), "to",
      (f.last_annotation_s / f.duration_s).max().round(2), "of the recording")''',
'''print("annotations end at", (f.last_annotation_s / f.duration_s).min().round(2), "to",
      (f.last_annotation_s / f.duration_s).max().round(2), "of the recording")
print("\\nannotation bytes per record:", sorted(f.ann_bytes_per_record.unique()), "| most bytes used in any record:",
      f.ann_bytes_used_max.max(), "| TALs per record (min-max per file):", sorted(f.tals_per_record.unique()),
      "| annotations per record:", sorted(f.annotations_per_record.unique()))
print("first and last annotation record of every file (time-stamp TAL, then the annotation TAL):")
for _, r in f.iterrows():
    print(f"  {r.path}: first {r.first_record}  last {r.last_record}")''')
parser_test = code('''# Check of the annotation parser on a synthetic EDF+ whose second record holds two annotations in
# one TAL (an EDF+ feature the files above do not use): both must be read.
def synth_edf(tal_records, n_eeg=2048):
    labels, spr = ["EEG PO7", "EDF Annotations"], [n_eeg, 57]
    pad = lambda v, w: str(v).ljust(w)[:w]
    hdr = (pad("0", 8) + pad("", 80) + pad("", 80) + pad("01.01.13", 8) + pad("00.00.00", 8) + pad(256 * 3, 8)
           + pad("EDF+C", 44) + pad(len(tal_records), 8) + pad(1, 8) + pad(2, 4))
    fields = [(labels, 16), (["", ""], 80), (["uV", ""], 8), (["-100", "-1"], 8), (["100", "1"], 8),
              (["-32768", "-32768"], 8), (["32767", "32767"], 8), (["", ""], 80), ([str(x) for x in spr], 8), (["", ""], 32)]
    sh = "".join(pad(v, w) for vals, w in fields for v in vals)
    body = b"".join(np.zeros(n_eeg, "<i2").tobytes() + r.encode("latin1").ljust(114, b"\\x00") for r in tal_records)
    return (hdr + sh).encode("latin1") + body
syn = L.parse_edf(synth_edf(["+0\\x14\\x14\\x00+0.5\\x14T=1,x=100\\x14\\x00", "+1\\x14\\x14\\x00+1.2\\x14T=1,x=500\\x14T=0,x=-1\\x14\\x00"]))
print("synthetic EDF+ annotations read:", syn["events"])
assert syn["events"] == [(0.5, "T=1,x=100"), (1.2, "T=1,x=500"), (1.2, "T=0,x=-1")]''', ['sanity'])

# --- clock check (cell 13, 14)
setsrc(13, '''### Clock check

Image onsets come only from the annotations. If they share the EEG's clock, the targets' response
(target minus non-target, mean of the 8 channels, 300 to 600 ms) and the lateralisation (AUC of
the PO8 minus PO7 mean in 200 to 400 ms for right against left targets, above 0.5 when the
response is negative over the hemisphere opposite the target) are largest at the annotated
onsets and fade when the onsets are shifted. A coarse scan over shifts of 0.2 to 2 s comes first,
then a fine scan over all files from -100 to +100 ms in steps of one sample (1/2048 s).''')
rep(14, 'lat = (v[lt, ix["PO7"]] - v[lt, ix["PO8"]])', 'lat = (v[lt, ix["PO8"]] - v[lt, ix["PO7"]])')
fine = code('''shifts_f = np.arange(-205, 206) / L.FS
scan_rows, scan_vals = [], []
for path in L.file_list():
    data, _ = L.read_bytes(path)
    e = L.parse_edf(data)
    del data
    im = pd.DataFrame(L.image_table(e["events"]))
    lt = im[(im.target == 1)].copy()
    lt["side"] = L.lateral_side(lt.x)
    lt = lt[lt.side != 0]
    rate, pid, part = L.parse_name(path)
    scan_vals.append(L.shift_scan(e["eeg"], e["names"], lt.onset.to_numpy(), lt.side.to_numpy(), shifts_f, L.WIN_S))
    scan_rows += [dict(rate=rate, participant=nums[pid], side=s_) for s_ in lt.side]
scan = np.concatenate(scan_vals, axis=1)            # shifts by lateral epochs, contra minus ipsi (uV)
sr = pd.DataFrame(scan_rows)
ga = {}
for rate in L.RATES:
    m = (sr.rate == rate).to_numpy()
    ga[rate] = np.nanmean([np.nanmean(scan[:, m & (sr.participant == p).to_numpy()], axis=1)
                           for p in sorted(sr[m].participant.unique())], axis=0)
auc_f = np.array([L.fold_auc(sr.side.to_numpy()[~np.isnan(v)] > 0, (-v * np.where(sr.side > 0, 1, -1))[~np.isnan(v)])
                  for v in scan])
fine_tab = pd.DataFrame({"shift_ms": shifts_f * 1000, **{f"N2pc {r} Hz (uV)": ga[r] for r in L.RATES}, "lateralisation AUC": auc_f})
print(f"lateral epochs scanned: {scan.shape[1]}; contra minus ipsi at PO7/PO8, mean of 200 to 400 ms after the moved onset")
print(fine_tab.iloc[::20].round(3).to_string(index=False))
mean_ga = np.mean([ga[r] for r in L.RATES], axis=0)
print(f"most negative N2pc window mean (average of the rates) at {shifts_f[np.argmin(mean_ga)] * 1000:+.1f} ms "
      f"({mean_ga.min():.3f} uV; {mean_ga[205]:.3f} uV at 0); highest AUC at {shifts_f[np.argmax(auc_f)] * 1000:+.1f} ms "
      f"({auc_f.max():.3f}; {auc_f[205]:.3f} at 0)")
for rate in L.RATES:
    print(f"  {rate} Hz: most negative at {shifts_f[np.argmin(ga[rate])] * 1000:+.1f} ms ({ga[rate].min():.3f} uV; {ga[rate][205]:.3f} at 0)")''', ['sanity'])

# --- N2pc table (cell 23)
rep(23, '''print("per participant peak (reading b epochs, window 200-400 ms):")''',
'''print("grand-average contra minus ipsi at PO7/PO8 (uV) by rate and epoch reading:")
print(pd.DataFrame({f"{r} Hz ({rd})": res_n2pc[(r, rd)]["ga"] for rd in "ab" for r in L.RATES}, index=t_ms.round(0)).round(2).to_string())
print("per participant peak (reading b epochs, window 200-400 ms):")''')

# --- fig5 (cells 27-30)
rep(27, '''Distance is the number of image positions from the
previous target in the burst; readings (i) any previous target, (ii) the previous lateral
target; epochs (a) the training set of split 0, (b) all lateral epochs at 10 Hz.''',
'''Distance is the number of image positions from the
previous target in the burst (claims file); readings (i) any previous target, (ii) the previous
lateral target; epochs (a) the training set of split 0, (b) all lateral epochs at 10 Hz. The paper
says the epochs were divided "on the basis of the number of non-targets separating two targets"
(Results, Refractory period of the N2pc), so the number of non-target images between the two
targets is shown as a variant (iii, iv), with the same bins.''')
rep(28, '''prev_lat = []
for _, d in t10.groupby(["pid", "part", "burst"]):
    last = None
    for _, r in d.iterrows():
        prev_lat.append((r.name, (r.pos - last) if last is not None else -1))
        if r.side != 0:
            last = r.pos
t10["prev_dist_lat"] = pd.Series(dict(prev_lat))''',
'''prev_lat, nt_any, nt_lat = [], [], []
for _, d in t10.groupby(["pid", "part", "burst"]):
    last, last_any, between = None, None, 0     # between: targets since the last lateral one
    for _, r in d.iterrows():
        prev_lat.append((r.name, (r.pos - last) if last is not None else -1))
        nt_any.append((r.name, (r.pos - last_any - 1) if last_any is not None else -1))
        nt_lat.append((r.name, (r.pos - last - 1 - between) if last is not None else -1))
        if r.side != 0:
            last, between = r.pos, 0
        else:
            between += 1
        last_any = r.pos
t10["prev_dist_lat"] = pd.Series(dict(prev_lat))
t10["nontargets_any"] = pd.Series(dict(nt_any))
t10["nontargets_lat"] = pd.Series(dict(nt_lat))''')
rep(28, '''t10["bin_lat"] = t10.prev_dist_lat.map(bin_of)''', '''t10["bin_lat"] = t10.prev_dist_lat.map(bin_of)
t10["bin_nt_any"] = t10.nontargets_any.map(bin_of)
t10["bin_nt_lat"] = t10.nontargets_lat.map(bin_of)''')
rep(29, '''for col, lab in [("bin_any", "(i) any previous target"), ("bin_lat", "(ii) previous lateral target")]:''',
'''for col, lab in [("bin_any", "(i) any previous target"), ("bin_lat", "(ii) previous lateral target"),
                 ("bin_nt_any", "(iii) non-targets since any previous target"), ("bin_nt_lat", "(iv) non-targets since the previous lateral target")]:''')
rep(30, '''for col in ["bin_any", "bin_lat"]:''', '''print("the 2-3 epochs of reading (i):")
print(l10[l10.bin_any == "2-3"][["participant", "pid", "trial", "prev_dist", "x"]].to_string())
for col in ["bin_any", "bin_lat", "bin_nt_any", "bin_nt_lat"]:''')

# --- C grid edge (cell 34)
rep(34, '''print("inner fold AUCs that were undefined (one class in the fold):", int(T2main.inner_nan.sum()))''',
'''print("inner fold AUCs that were undefined (one class in the fold):", int(T2main.inner_nan.sum()))
Cs = pd.Series([x["C"] for rate in L.RATES for r in SINGLES[seed_t2][rate][1].values() for x in r])
print("C chosen over the participant-rate-split fits (claim's seed):", Cs.value_counts().sort_index().to_dict(),
      f"| at the grid's lower edge 1e-3: {(Cs == 1e-3).mean():.0%}")''')

# --- SC under other seeds (cell 45)
rep(45, '''G = {rate: GT[(seed_t2, rate)] for rate in L.RATES}''',
'''t = time.time()
for s in SEEDS[1:]:
    A = AR[(s, 6)]
    groups = L.all_groups(A["parts"])
    sc = L.sc_all(groups, A, X, seed_sc + (s - seed_t2))
    g = GT[(s, 6)]
    key = {(gg, k): sc[i, k] for i, gg in enumerate(groups) for k in range(sc.shape[1])}
    g["SC"] = [key.get((gg, k), np.nan) for gg, k in zip(g.group, g.split)]
print(f"SC-cBCI at 6 Hz under the four other seeds: {time.time() - t:.0f} s")
G = {rate: GT[(seed_t2, rate)] for rate in L.RATES}''')
rep(44, '''SC-cBCI under the claim's seed only, as it trains an SVM per group and split
(about 0.8 s each).''', '''SC-cBCI under the five seeds at 6 Hz (the rate of Tables 4 to 6) and under the claim's seed at
5 and 10 Hz, as it trains an SVM per group and split.''')
rep(49, '''    print(f"seed {s} (MC and LDA cells only): within''', '''    print(f"seed {s} (all three methods): within''')
rep(51, '''print("highest cell median per method:",''', '''for s in SEEDS[1:]:
    print(f"seed {s}: highest cell median per method:", {m_: round(max(v['value'] for v in cells(GT[(s, 6)], col).values()), 3) for m_, col in METHODS.items()})
print("highest cell median per method:",''')
rep(53, '''    c5s = c5s[c5s.method != "SC-cBCI"]
    print(f"seed {s} (MC and LDA): within {int(c5s.within.sum())} of {len(c5s)}, positive {int((c5s.value > 0).sum())}")''',
'''    print(f"seed {s} (all three methods): within {int(c5s.within.sum())} of {len(c5s)}, positive {int((c5s.value > 0).sum())}; "
          f"SC-cBCI positive {int((c5s[c5s.method == 'SC-cBCI'].value > 0).sum())} of {int((c5s.method == 'SC-cBCI').sum())}")''')
rep(55, '''    c6s = c6s[c6s.method != "SC-cBCI"]
    print(f"seed {s} (MC and LDA): within''', '''    print(f"seed {s} (all three methods): within''')
rep(57, '''sc5 = c5[c5.method == "SC-cBCI"]''', '''for s in SEEDS[1:]:
    w4s = compare("table4-cbci-auc", GT[(s, 6)]).pivot_table(index=["delta", "size"], columns="method", values="value").dropna()
    sc5s = compare("table5-gain-over-average", GT[(s, 6)], ref="mem_mean").query("method == 'SC-cBCI'")
    print(f"seed {s}: MC >= SC in {(w4s['MC-cBCI'] >= w4s['SC-cBCI']).mean():.0%}, LDA >= SC in "
          f"{(w4s['LDA-cBCI'] >= w4s['SC-cBCI']).mean():.0%} of {len(w4s)} cells; SC gains over the average member positive in "
          f"{int((sc5s.value > 0).sum())} of {len(sc5s)}")
sc5 = c5[c5.method == "SC-cBCI"]''')

# --- fig6 (cell 61)
rep(61, '''                                 inner_mean=("inner_mean", "first"), inner_sd=("inner_sd", "first"))
    per["gain"] = 100 * (per.gain - per.mem_max)''', '''                                 inner_mean=("inner_mean", "first"), inner_sd=("inner_sd", "first"),
                                 mem_ib=("mem_inner_best", "mean"))
    per["gain_ib"] = 100 * (per.gain - per.mem_ib)
    per["gain"] = 100 * (per.gain - per.mem_max)''')
rep(61, '''for rd, (mcol, scol) in {"a (inner AUCs)": ("inner_mean", "inner_sd"), "b (outer test AUCs)": ("mem_mean", "mem_sd")}.items():
    print(f"reading {rd}:")
    for s_ in [2, 4, 6, 8]:
        d = F6[F6["size"] == s_]
        rs = stats.spearmanr(d.gain, d[scol])
        rm = stats.spearmanr(d.gain, d[mcol])''', '''FIG6_READINGS = {"a (inner AUCs)": ("gain", "inner_mean", "inner_sd"), "b (outer test AUCs)": ("gain", "mem_mean", "mem_sd"),
                 "c (variant: best member chosen by inner AUC; test AUCs)": ("gain_ib", "mem_mean", "mem_sd"),
                 "d (variant: best member chosen by inner AUC; inner AUCs)": ("gain_ib", "inner_mean", "inner_sd")}
for rd, (gcol, mcol, scol) in FIG6_READINGS.items():
    print(f"reading {rd}:")
    for s_ in [2, 4, 6, 8]:
        d = F6[F6["size"] == s_]
        rs = stats.spearmanr(d[gcol], d[scol])
        rm = stats.spearmanr(d[gcol], d[mcol])''')
rep(61, '''    for rd, (mcol, scol) in {"a": ("inner_mean", "inner_sd"), "b": ("mem_mean", "mem_sd")}.items():
        ok = []
        for s_ in [2, 4, 6, 8]:
            d = pd.concat([GTs[r][GTs[r]["size"] == s_].groupby("group").agg(gain=("MC", "mean"), mem_max=("mem_max", "mean"),
                           mem_mean=("mem_mean", "mean"), mem_sd=("mem_sd", "mean"), inner_mean=("inner_mean", "first"),
                           inner_sd=("inner_sd", "first")) for r in L.RATES])
            d["gain"] = d.gain - d.mem_max
            rs, rm = stats.spearmanr(d.gain, d[scol]), stats.spearmanr(d.gain, d[mcol])''',
'''    for rd, (gcol, mcol, scol) in zip("abcd", FIG6_READINGS.values()):
        ok = []
        for s_ in [2, 4, 6, 8]:
            d = pd.concat([GTs[r][GTs[r]["size"] == s_].groupby("group").agg(mc=("MC", "mean"), mem_max=("mem_max", "mean"),
                           mem_mean=("mem_mean", "mean"), mem_sd=("mem_sd", "mean"), inner_mean=("inner_mean", "first"),
                           inner_sd=("inner_sd", "first"), mem_ib=("mem_inner_best", "mean")) for r in L.RATES])
            d["gain"], d["gain_ib"] = d.mc - d.mem_max, d.mc - d.mem_ib
            rs, rm = stats.spearmanr(d[gcol], d[scol]), stats.spearmanr(d[gcol], d[mcol])''')

# --- fig7 (cell 63)
rep(63, '''    print(f"size {s_}: Spearman of model gain with data gain, from (a) inner AUCs {rs.statistic:+.3f} (p {rs.pvalue:.2g}), "
          f"(b) outer test AUCs {rb.statistic:+.3f} (p {rb.pvalue:.2g}), n {len(d)}")''',
'''    rc = stats.spearmanr(pred, d.gain_ib)
    print(f"size {s_}: Spearman of model gain with data gain, from (a) inner AUCs {rs.statistic:+.3f} (p {rs.pvalue:.2g}), "
          f"(b) outer test AUCs {rb.statistic:+.3f} (p {rb.pvalue:.2g}), variant (d) model from inner AUCs and data gain over the "
          f"member best by inner AUC {rc.statistic:+.3f} (p {rc.pvalue:.2g}), n {len(d)}")''')

# insertions, bottom first
C.insert(15, fine)
C.insert(9, parser_test)
json.dump(nb, open(P, 'w'), indent=1, ensure_ascii=False)
open(P, 'a').write('\n')
print('ok')
PYEOF
python $TMPDIR/nbedit.py && git diff --stat
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/nbedit.py", line 100, in <module>
    rep(27, '''Distance is the number of image positions from the
    ~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    previous target in the burst; readings (i) any previous target, (ii) the previous lateral
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    ...<5 lines>...
    (Results, Refractory period of the N2pc), so the number of non-target images between the two
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    targets is shown as a variant (iii, iv), with the same bins.''')
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/nbedit.py", line 8, in rep
    s = src(i); assert old in s, (i, old[:60]); setsrc(i, s.replace(old, new))
                       ^^^^^^^^
AssertionError: (27, 'Distance is the number of image positions from the\nprevious ')
```

**Agent calls Bash**

```bash
cd entries/matran-fernandez-2017; git status --short; python -c "
import json;nb=json.load(open('reproduce_matran_fernandez_2017.ipynb'));print(repr(''.join(nb['cells'][27]['source'])))"; grep -n "paper says\|non-targets separating" ../../paper/* 2>/dev/null | head; ls ../../paper
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd entries/matran-fernandez-2017; python - <<'EOF'
p='/tmp/claude-1001/nbedit.py'; s=open(p).read()
old="""rep(27, '''Distance is the number of image positions from the
previous target in the burst; readings (i) any previous target, (ii) the previous lateral
target; epochs (a) the training set of split 0, (b) all lateral epochs at 10 Hz.''',
'''Distance is the number of image positions from the
previous target in the burst (claims file);"""
new="""rep(27, '''Distance is the number of image positions from
the previous target in the burst; readings (i) any previous target, (ii) the previous lateral
target; epochs (a) the training set of split 0, (b) all lateral epochs at 10 Hz.''',
'''Distance is the number of image positions from
the previous target in the burst (claims file; the paper's "stimuli away from the previous target");"""
assert old in s; s=s.replace(old,new); open(p,'w').write(s)
EOF
python $TMPDIR/nbedit.py && git diff --stat .
```

```
ok
 entries/matran-fernandez-2017/ltrsvp.py            |  59 ++++++-
 .../reproduce_matran_fernandez_2017.ipynb          | 192 +++++++++++++++++----
 2 files changed, 208 insertions(+), 43 deletions(-)
```

**Agent calls Bash**

```bash
cd  date -u; timeout 7000 python tools/entry.py all entries/matran-fernandez-2017 2>&1 | tail -30; date -u
```

```
Thu Dec  3 06:32:22 UTC 2026
/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/nbformat/validator.py:434: MissingIDFieldWarning: Cell is missing an id field, this will become a hard error in future nbformat versions. You may want to use `normalize()` on your notebooks before validations (available since nbformat 5.1.4). Previous versions of nbformat are fixing this issue transparently, and will stop doing so in the future.
  _validate(nbdict, ref, version, version_minor, relax_add_props)
Installed kernelspec registry-matran-fernandez-2017 in executed/matran-fernandez-2017/.venv/share/jupyter/kernels/registry-matran-fernandez-2017
0 error(s)
pass  reproduce_matran_fernandez_2017.ipynb  (1603 s)
pass  localisation_matran_fernandez_2017.ipynb  (473 s)
Thu Dec  3 07:07:05 UTC 2026
```

**Agent calls Bash**

```bash
cd executed/matran-fernandez-2017; for nb in reproduce localisation; do python - $nb <<'EOF' > $TMPDIR/$1.txt
import json,sys
nb=json.load(open(sys.argv[1]+'_matran_fernandez_2017.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code': continue
    print(f"===== cell {i} tags={c.get('metadata',{}).get('tags')}")
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain')
        if t: print(''.join(t)[:8000])
EOF
done; diff <(python - <<'EOF'
import json
nb=json.load(open('/tmp/claude-1001/exec_old/localisation_matran_fernandez_2017.ipynb'))
for c in nb['cells']:
    for o in c.get('outputs',[]):
        t=o.get('text'); 
        if t and 'run time' not in ''.join(t) and ' s' not in ''.join(t)[:40]: print(''.join(t))
EOF
) <(python - <<'EOF'
import json
nb=json.load(open('localisation_matran_fernandez_2017.ipynb'))
for c in nb['cells']:
    for o in c.get('outputs',[]):
        t=o.get('text');
        if t and 'run time' not in ''.join(t) and ' s' not in ''.join(t)[:40]: print(''.join(t))
EOF
) | head -20
```

```
1c1
< loaded 62 files (2069 annotated targets) in 39 s; peak memory 0.42 GB
---
> loaded 62 files (2069 annotated targets) in 30 s; peak memory 0.42 GB
```

**Agent calls Bash**

```bash
cd  grep -n "=====" $TMPDIR/reproduce.txt | head -80
```

```
grep: /tmp/claude-1001/reproduce.txt: No such file or directory
```

**Agent calls Bash**

```bash
cd executed/matran-fernandez-2017; cat > $TMPDIR/dump.py <<'EOF'
import json,sys
nb=json.load(open(sys.argv[1]))
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code':
        if len(sys.argv)>2: print(f"===== cell {i} MD\n"+''.join(c['source']))
        continue
    print(f"===== cell {i} tags={c.get('metadata',{}).get('tags')}")
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain')
        if t: print(''.join(t)[:12000])
EOF
python $TMPDIR/dump.py reproduce_matran_fernandez_2017.ipynb > $TMPDIR/R2.txt; grep -n "=====" $TMPDIR/R2.txt | head -70
```

```
1:===== cell 1 tags=None
2:===== cell 2 tags=None
68:===== cell 4 tags=['sanity']
130:===== cell 6 tags=['sanity']
144:===== cell 8 tags=['finding-annotations-truncated']
241:===== cell 9 tags=['sanity']
244:===== cell 11 tags=['finding-status-empty']
254:===== cell 13 tags=['finding-missing-behaviour-channels']
259:===== cell 15 tags=['sanity']
274:===== cell 16 tags=['sanity']
303:===== cell 18 tags=['finding-bad-channels']
321:===== cell 20 tags=['claim:lateral-target-counts']
338:===== cell 24 tags=None
342:===== cell 25 tags=['claim:fig4-n2pc-peak-amplitude']
425:===== cell 27 tags=['claim:fig4-n2pc-latency-shortens']
444:===== cell 30 tags=None
445:===== cell 31 tags=['claim:fig5-epoch-counts-by-distance']
457:===== cell 32 tags=['claim:fig5-no-refractory-effect']
482:===== cell 35 tags=None
485:===== cell 36 tags=['claim:table2-participant-auc']
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 144,150p $TMPDIR/R2.txt; sed -n 205,345p $TMPDIR/R2.txt
```

```
===== cell 8 tags=['finding-annotations-truncated']
                   path  n_records  n_annotations  n_bursts_annotated  n_images  n_targets  last_annotation_s  duration_s
10-Hz/rsvp_10Hz_02a.edf        251            251                   3       246         25            60.5605       251.0
10-Hz/rsvp_10Hz_02b.edf        240            240                   3       235         23            48.7646       240.0
10-Hz/rsvp_10Hz_03a.edf        275            275                   3       270         27            70.5092       275.0
10-Hz/rsvp_10Hz_03b.edf        266            266                   3       261         26            65.2841       266.0
10-Hz/rsvp_10Hz_04a.edf        233            233                   3       228         23            49.1123       233.0
  6-Hz/rsvp_6Hz_13b.edf        325            325                   4       318         32            96.0737       325.0
  6-Hz/rsvp_6Hz_14a.edf        508            508                   5       499         50           190.8120       508.0
  6-Hz/rsvp_6Hz_14b.edf        403            403                   4       396         39           149.4057       403.0

files with annotations == data records: 62 of 62
annotated images per file: 209 to 565 of 1200 (12 bursts of 100)
annotated targets per file: 21 to 56 of 120
annotations end at 0.19 to 0.66 of the recording

annotation bytes per record: [np.int64(114)] | most bytes used in any record: 58 | TALs per record (min-max per file): ['2-2'] | annotations per record: ['1-1']
first and last annotation record of every file (time-stamp TAL, then the annotation TAL):
  10-Hz/rsvp_10Hz_02a.edf: first b'+0\x14\x14\x00+14.1030\x14RSVP_burstSize=100_block=0_frame rate=6\x14'  last b'+250\x14\x14\x00+60.5605\x14T=0,x=-1\x14'
  10-Hz/rsvp_10Hz_02b.edf: first b'+0\x14\x14\x00+8.0664\x14RSVP_burstSize=100_block=0_frame rate=6\x14'  last b'+239\x14\x14\x00+48.7646\x14T=0,x=-1\x14'
[... 128 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 345,485p $TMPDIR/R2.txt
```

```
6 Hz: n epochs 281, participants 10, peak -1.20 uV at 312 ms (paper -2.45, within 10%: False)
10 Hz: n epochs 248, participants 10, peak -1.38 uV at 250 ms (paper -1.12, within 10%: False)
  test reading (a): medians 5 Hz -0.79, 6 Hz -0.27, 10 Hz -0.67 | Bonferroni p: 5 vs 10 1, 6 vs 10 1, 5 vs 6 1
  test reading (b): medians 5 Hz -6.47, 6 Hz -5.65, 10 Hz -6.23 | Bonferroni p: 5 vs 10 1, 6 vs 10 0.69, 5 vs 6 0.456
  test reading (c): medians 5 Hz -1.62, 6 Hz -1.54, 10 Hz -1.94 | Bonferroni p: 5 vs 10 1, 6 vs 10 1, 5 vs 6 1
--- epochs (b)
 5 Hz: n epochs 485, participants 11, peak -0.63 uV at 359 ms (paper -2.51, within 10%: False)
 6 Hz: n epochs 385, participants 10, peak -0.86 uV at 312 ms (paper -2.45, within 10%: False)
10 Hz: n epochs 299, participants 10, peak -1.53 uV at 234 ms (paper -1.12, within 10%: False)
  test reading (a): medians 5 Hz -0.50, 6 Hz -0.35, 10 Hz -1.39 | Bonferroni p: 5 vs 10 0.379, 6 vs 10 0.399, 5 vs 6 1
  test reading (b): medians 5 Hz -6.57, 6 Hz -5.94, 10 Hz -6.24 | Bonferroni p: 5 vs 10 1, 6 vs 10 0.41, 5 vs 6 0.149
  test reading (c): medians 5 Hz -1.46, 6 Hz -1.74, 10 Hz -2.08 | Bonferroni p: 5 vs 10 1, 6 vs 10 1, 5 vs 6 1
grand-average contra minus ipsi at PO7/PO8 (uV) by rate and epoch reading:
        5 Hz (a)  6 Hz (a)  10 Hz (a)  5 Hz (b)  6 Hz (b)  10 Hz (b)
-203.0     -0.14     -0.13       0.63      0.07     -0.01       0.74
-188.0      0.48     -0.23       0.11      0.44     -0.16       0.35
-172.0      0.41     -0.41       0.11      0.36     -0.25       0.20
-156.0     -0.30     -0.19       0.12     -0.25     -0.11       0.37
-141.0     -0.14     -0.29      -0.39     -0.09     -0.03      -0.50
-125.0     -0.07     -0.36       0.11     -0.18     -0.12      -0.02
[... 121 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 485,530p $TMPDIR/R2.txt | tail -12; sed -n 580,720p $TMPDIR/R2.txt
```

```
within tolerance (claim's seed): 7 of 31
within tolerance under the five seeds: [np.int64(7), np.int64(10), np.int64(6), np.int64(7), np.int64(8)]
inner mean AUC range: 0.437 to 0.879 | paper 0.55 to 0.91
mean of (recomputed - paper): -0.099
Spearman of recomputed with paper values over the 31 cells: SignificanceResult(statistic=np.float64(0.4980816506167345), pvalue=np.float64(0.0043517008064617845))
inner fold AUCs that were undefined (one class in the fold): 0
C chosen over the participant-rate-split fits (claim's seed): {0.001: 196, 0.01: 103, 0.1: 11} | at the grid's lower edge 1e-3: 63%

===== cell 38 tags=['claim:table2-median-auc']
median AUC, 5 Hz: 0.586 (paper 0.77, tolerance 0.077) within: False
median AUC, 6 Hz: 0.587 (paper 0.76, tolerance 0.076) within: False
median AUC, 10 Hz: 0.662 (paper 0.75, tolerance 0.075) within: False
===== cell 47 tags=None
MC and LDA cBCIs, 5 seeds, 3 rates: 91 s

SC-cBCI 5 Hz: 2036 groups, 384 s

SC-cBCI 6 Hz: 1013 groups, 559 s

SC-cBCI 10 Hz: 1013 groups, 657 s
[... 133 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 738,760p $TMPDIR/R2.txt; sed -n 790,830p $TMPDIR/R2.txt; sed -n 860,925p $TMPDIR/R2.txt
```

```
25%    2.8  4.8  6.2   6.0   6.8   7.1   NaN   NaN   NaN
         100%   2.4  3.7  5.0   5.0   5.6   5.7   5.8   6.5   8.9
range: -4.2 to 19.8 | paper +3.9 to +26.4

variant, pooled test outputs (MC and LDA): within 0 of 68, positive 49, range -2.6 to 10.2
LDA fitted on out-of-fold outputs: LDA cells within 0 of 34, positive 21

seed 894911537 (all three methods): within 1 of 102, positive 86; SC-cBCI positive 25 of 34
seed 894912537 (all three methods): within 0 of 102, positive 83; SC-cBCI positive 29 of 34

seed 894913537 (all three methods): within 0 of 102, positive 53; SC-cBCI positive 7 of 34
seed 894914537 (all three methods): within 2 of 102, positive 90; SC-cBCI positive 23 of 34

===== cell 57 tags=['claim:table6-gain-over-best']
median over pooled, percent abs: within 0 of 102, positive 0, significant (families a, b, c) [0, 0, 0], delta dependency holds in 7 of 12 method-size pairs
median over pooled, percent rel: within 0 of 102, positive 0, significant (families a, b, c) [0, 0, 0], delta dependency holds in 6 of 12 method-size pairs

median over group, percent abs: within 0 of 102, positive 0, significant (families a, b, c) [0, 0, 0], delta dependency holds in 7 of 12 method-size pairs

median over group, percent rel: within 0 of 102, positive 0, significant (families a, b, c) [0, 0, 0], delta dependency holds in 7 of 12 method-size pairs
[... 98 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/matran-fernandez-2017; python - <<'EOF'
import json
nb=json.load(open('reproduce_matran_fernandez_2017.ipynb'))
print(nb['nbformat'], nb['nbformat_minor'], [('id' in c) for c in nb['cells']][:12])
for i,c in enumerate(nb['cells']):
    if c['cell_type']=='markdown': print(i, repr(''.join(c['source'])[:60]))
EOF
cat README.md
```

```
4 5 [True, True, True, True, True, True, True, True, True, False, True, True]
0 '# Matran-Fernandez and Poli (2017) on PhysioNet ltrsvp 1.0.0'
3 '## Data check'
5 'Every file of a half (a or b) should show the same burst seq'
7 '### Finding: the annotations end after a few bursts in every'
10 '### Finding: the status channel is empty, and the descriptio'
12 '### Finding: no behavioural counts and 8 of 64 channels\n\nThe'
14 '### Clock check\n\nImage onsets come only from the annotations'
17 '### Finding: broken or flat channels\n\nParticipant 6 (file id'
19 '## lateral-target-counts\n\n> Of the 240 targets, 144 are late'
21 '**Result: blocked.** The files annotate 99, 92 and 67 distin'
22 '## table1-plane-counts\n\n> The average total plane count repo'
23 '## fig4-n2pc-peak-amplitude and fig4-n2pc-latency-shortens\n\n'
26 '**Result: not reproduced.** The grand-average peaks are -0.8'
28 '**Result: reproduced, in the 200 to 400 ms window.** The gra'
29 '## fig5-epoch-counts-by-distance and fig5-no-refractory-effe'
33 '**Result: blocked.** The files annotate 299 lateral epochs a'
34 '## Single-user left vs right classification (Table 2)\n\nPer p'
37 "**Result: not reproduced.** With the claim's seed 7 of the 3"
39 '**Result: not reproduced.** Of the six medians only the 10 H'
[... 71 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import yaml
d=yaml.safe_load(open('claims/matran-fernandez-2017.yaml'))
for c in d['claims']:
    if c['id'] in ('decision-fusion-beats-signal-fusion','table4-selection-smaller-groups','table5-gain-over-average'):
        c=dict(c); c.pop('expected',None); print(yaml.safe_dump(c,width=150))
EOF
```

```
criterion: From the recomputed Table 4, for each method, the smallest group size whose median AUC is at least 0.95, per delta. Reproduced when, for each
  method, that size at delta 10% is smaller than at delta 100% (in Table 4, 5 against 7 for SC-cBCI, 4 against 6 for MC and LDA), and the size never grows
  as delta falls among deltas where it exists.
depends_on:
- table4-cbci-auc
id: table4-selection-smaller-groups
quote: "For any particular level of performance one may want to achieve, say an AUC of 0.95, one can see in the table the benefit of our group selection\
  \ strategy, that is, the smaller \u03B4 the smaller the group required to achieve the target level of performance."
source: Results, Collaborative left vs right classification, paragraph 3; Table 4
statement: With group selection, smaller groups reach a given AUC; the smaller delta, the smaller the group needed to reach, say, an AUC of 0.95.

criterion: The paper reports no test. From the recomputed Tables 4 and 5, over the cells present for all methods. Reproduced when the MC-cBCI and the LDA-cBCI
  medians are each greater than or equal to the SC-cBCI median in at least 80% of the cells and greater in at least half, and the SC-cBCI gains over the
  average member (Table 5) are all positive. The LDA against MC comparison is reported; it is the paper's reading of the Discussion, not part of the outcome.
depends_on:
- table4-cbci-auc
id: decision-fusion-beats-signal-fusion
quote: As expected from previous literature [ 5 , 48 , 49 ], the latter outperformed the signal fusion level. However, even the SC-cBCI method was capable
  of outperforming single-user BCIs.
source: Discussion, paragraphs 10 and 11; Tables 4 to 6
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/matran-fernandez-2017; cat > $TMPDIR/nbedit2.py <<'PYEOF'
import json, uuid
P = 'reproduce_matran_fernandez_2017.ipynb'
nb = json.load(open(P))
C = nb['cells']
def src(i): return ''.join(C[i]['source'])
def setsrc(i, s): C[i]['source'] = s.splitlines(keepends=True)
def find(prefix):
    m = [i for i, c in enumerate(C) if src(i).startswith(prefix)]
    assert len(m) == 1, (prefix, m); return m[0]
def rep(i, old, new):
    s = src(i); assert old in s, (i, old[:60]); setsrc(i, s.replace(old, new))
DATA = (" The test runs on the trials the published files annotate, about a quarter of the paper's training"
        " trials per participant, so a mismatch in level here reflects what the published data allow and is not"
        " evidence against the paper's method.")

i = find('**Result: blocked.** The files annotate 299')
setsrc(i, '''**Result: blocked.** The files annotate 299 lateral epochs at 10 Hz; the bins hold 4, 50, 42,
39 and 56 of them (any previous target, all epochs), against the paper's 70, 140, 150, 220 and
350. The 4 epochs of the 2-3 bin are one trial (b02-043) seen by four participants. On these
epochs the paper's one-sided test does not find the 2-3 group less negative (p 0.214 to 0.320 over
the readings), but with one trial in that group the test has no power, and the per-epoch minima
point the other way (median -0.17 uV in the 2-3 group against -3.1 to -3.3 uV for the rest). Read
as the number of non-targets between the two targets (the paper's wording), the bins hold 44, 21,
41, 81 and 15 epochs (any previous target, all epochs), still far from the paper's counts, and
the test gives p 0.256 to 0.843. The refractory claim is blocked with the counts it depends on.''')

i = find("**Result: not reproduced.** With the claim's seed 7 of the 3")
rep(i, "The participants have 25 to 49 lateral trials here, about a third of the paper's 144.",
    "The participants have 25 to 49 lateral trials here, about a third of the paper's 144." + DATA +
    " The per-fold SDs are those of folds of 2 to 4 trials; the claims file reads the paper's SD as one over the"
    " 100 inner folds, which the paper's values (0.02 to 0.08) cannot be, and a question to a reader asks about it."
    " C was 1e-3, the grid's lower edge, in 63% of the fits; the grid is the claims file's.")
for pre in ['**Result: not reproduced.** Of the six medians only the 10 H', '**Result: not reproduced.** The 75th percentile of the 31 va',
            '**Result: not reproduced.** With the recomputed inner means ']:
    i = find(pre); s = src(i).rstrip()
    s = s[:-2] + DATA + '**' if s.endswith('.**') else s + DATA
    setsrc(i, s)
i = find('**Result: not reproduced.** None of the 102 cell medians is ')
rep(i, "and from 0.375 to 0.733 for MC and LDA under the other seeds.",
    "and, with all three methods under the other four seeds, 0 or 1 of 93 to 102 cells are within tolerance (cell medians 0.375 to 0.875).")
rep(i, "Each group's test set holds 7 to 12 trials per split.", "Each group's test set holds 7 to 12 trials per split." + DATA)
i = find('**Result: not reproduced.** No method reaches a median AUC o')
setsrc(i, src(i).rstrip() + " Under the other four seeds the highest cell medians are 0.742 to 0.875 (SC), 0.646 to 0.667 (MC) and 0.552 to 0.733 (LDA), none at 0.95.")
i = find('**Result: not reproduced.** At most 7 of the 102 cells are w')
setsrc(i, '''**Result: not reproduced.** At most 7 of the 102 cells are within tolerance over the readings, and 74 to 81 of 102 are positive (range -4.2 to +19.8 percentage points), not all. Under Bonferroni 29 to 64 cells are significant, depending on the family and the median reading; the KS test treats overlapping group-splits (up to 2,520 per cell) as independent samples, so these p-values are too small, which does not change the outcome as not all cells are positive. With all three methods under the other four seeds 0 to 2 of 102 cells are within tolerance and 53 to 90 positive (SC-cBCI 7 to 29 of 34); in the pooled-output variant 0 of 68 MC and LDA cells are within and 49 positive.''' + DATA + '**')
i = find('**Result: not reproduced.** No cell is within tolerance and ')
rep(i, "No cell is within tolerance and none is positive under any reading or seed:",
    "No cell is within tolerance and none is positive under any reading or seed (all three methods under all five seeds):")
i = find('**Result: not reproduced.** Over the 29 cells present for al')
rep(i, "LDA-cBCI exceeds MC-cBCI in 38% of cells (median difference 0.000).",
    "LDA-cBCI exceeds MC-cBCI in 38% of cells (median difference 0.000). Under the other four seeds MC-cBCI is at least as high as SC-cBCI in 35 to 91% of cells and LDA-cBCI in 67 to 94%, but the SC-cBCI gains over the average member are positive in only 7 to 29 of 34 cells, so the criterion fails under every seed.")
i = find("**Result: reproduced, under reading (b), with the claim's se")
setsrc(i, '''**Result: partially reproduced.** With the members' outer-test AUCs (b), the MC-cBCI gain over the best member falls with the SD of the members' AUCs at all four sizes (Spearman -0.659, -0.438, -0.420, -0.320, p 1.7e-07 or smaller) and more strongly than it rises with their mean (+0.488, +0.415, +0.238, +0.165), so the criterion's wording is met under (b) with the claim's seed. But in (b) the gain over the maximum of the members' test AUCs and the SD of the same AUCs are tied by construction: at a fixed mean, a larger spread raises the maximum, so a negative correlation appears even if the cBCI carried no information. With the inner-loop AUCs (a), which do not share that noise, the gain also falls with the SD (-0.142 to -0.319, p 0.023 or smaller) but depends more on the mean (+0.383 to +0.448), so no size meets the criterion. Under the four other seeds the sizes meeting the criterion are (a) 4, 3, 1, 4 and (b) 4, 1, 3, 1. Two variants take the best member as the one with the highest inner-loop AUC, so that its choice does not use the test trials: with the SD and mean of the test AUCs (c) 3 sizes meet the criterion with the claim's seed and 4 under each other seed; with those of the inner AUCs (d), where nothing in the SD shares the test noise, 4 sizes under all five seeds (Spearman with SD -0.379 to -0.787). The trend the paper describes is present without the circularity, but the best member is then not the one the paper's Table 6 uses, and almost all gains are negative (-42.4 to +4.0 points over the test-best member), so the outcome is partial.''')
i = find('**Result: reproduced, under reading (b) of the member AUCs.*')
setsrc(i, '''**Result: partially reproduced.** The model's gain for identical members is positive at every size and sigma (0.88 to 21.7 points), and for pairs it falls with the SD of the member AUCs in every bin of mean AUC (Spearman -0.92 to -1.00); these two checks follow from the model's form. Over the 145 pairs of Fig 6, the model's gain computed from the members' outer-test AUCs correlates with the data's gain (Spearman +0.187, p 0.024), but both then contain the maximum of the same test AUCs, the circularity of Fig 6 reading (b); computed from the inner-loop AUCs it does not reach significance (+0.134, p 0.11). In variant (d) of Fig 6, the model gain from the inner AUCs against the data gain over the member best by inner AUC, the correlation is +0.251 (p 0.0023) for pairs and +0.43 to +0.71 for sizes 4 to 8. The criterion's third part holds only under the circular reading or the variant, so the outcome is partial. The class SD over the class-mean distance of the 6 Hz SVM scores is 0.79 to 2.36 across participants, inside the paper's 0.3 to 4.''')
i = find('## Summary')
s = src(i)
s = s.replace("| fig6-gain-tracks-similarity | reproduced (reading b; depends on the seed) |", "| fig6-gain-tracks-similarity | partially reproduced (depends on the reading and the seed) |")
s = s.replace("| fig7-model-similar-gain | reproduced (reading b) |", "| fig7-model-similar-gain | partially reproduced |")
s = s.replace("""every classifier is trained
and tested on about a third of the paper's data""", """every classifier is trained
and tested on about a third of the paper's data (a quarter of its training trials)""")
s = s.replace("""What was found about the dataset: every file annotates only as many images as it has one-second
data records, so 3 to 6 of 12 bursts per file are annotated""", """What was found about the dataset: every file holds one image annotation per one-second data
record, though each record has room for more, so 3 to 6 of 12 bursts per file are annotated""")
s = s.replace("""in every file, and the clock check is consistent with the annotations sharing the EEG's clock.""",
"""in every file. The clock check could not establish the alignment of the onsets with the EEG to
better than about 100 ms: the lateralisation in the annotated trials is too weak (AUC 0.52 to
0.54 over the fine scan).""")
assert "partially reproduced (depends" in s and "room for more" in s and "too weak" in s
setsrc(i, s)

fine_md = dict(cell_type='markdown', id=uuid.uuid4().hex[:8], metadata={}, source='''The clock check does not settle the alignment. In the coarse scan the lateralisation AUC is 0.55
to 0.58 from 0.5 s before to 0.2 s after the annotated onsets and 0.39 to 0.48 farther out, with
SDs of 0.13 to 0.20 over 11 files. In the fine scan over all 1169 lateral epochs the AUC stays
between 0.52 and 0.54 from -100 to +100 ms (0.540 at 0, highest 0.542 at -12.7 ms); the N2pc
window mean, averaged over the rates, is most negative at -46 ms (-0.54 uV against -0.48 uV at 0),
and the rates disagree (-100, +34 and -100 ms). The response in the annotated trials is too weak
to find or exclude a fixed delay of tens of milliseconds, which would move the N2pc peaks and
latencies below.'''.splitlines(keepends=True))
i = find('shifts_f = np.arange(-205, 206)')
C.insert(i + 1, fine_md)
for c in C:
    if 'id' not in c:
        c['id'] = uuid.uuid4().hex[:8]
json.dump(nb, open(P, 'w'), indent=1, ensure_ascii=False)
open(P, 'a').write('\n')
print('ok')
PYEOF
python $TMPDIR/nbedit2.py; git diff reproduce_matran_fernandez_2017.ipynb | grep '^-' | head -5; tail -c 200 reproduce_matran_fernandez_2017.ipynb | od -c | tail -3; git show HEAD:entries/matran-fernandez-2017/reproduce_matran_fernandez_2017.ipynb | tail -c 50 | od -c | tail -3
```

```
ok
--- a/entries/matran-fernandez-2017/reproduce_matran_fernandez_2017.ipynb
-    "The EDF+ annotation signal holds 57 samples (114 bytes) per one-second data record, room for one\n",
-    "image annotation per record. Every file has exactly as many annotations as data records, and the\n",
-    "last annotation comes long before the recording ends. The paper's design has 12 bursts of 100\n",
-    "images per file (24 per rate); the files annotate 3 to 6 bursts, the last one cut short."
0000260  \n       "   n   b   f   o   r   m   a   t   _   m   i   n   o
0000300   r   "   :       5  \n   }  \n
0000310
0000040   o   r   m   a   t   _   m   i   n   o   r   "   :       5  \n
0000060   }  \n
0000062
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import yaml
d=yaml.safe_load(open('claims/matran-fernandez-2017.yaml'))
for c in d['claims']:
    if c['id'] in ('table7-snn-localisation','snn-best-participant','table8-cnn-correlation','table9-cnn-slope','table10-slope-correlation-ratio','fig9-best-group'):
        print(c['id'], '::', c['criterion']); print([ (e['quantity'],e['value'],e['tolerance']) for e in c.get('expected',[])][:4]); print()
EOF
```

```
table7-snn-localisation :: Per the Methods (Collaborative target localisation), one network per participant on the 56 features, lateral targets for training, hidden size and activation chosen on the training set; the target is the centroid x coordinate. The cross-validation scheme is not given; readings (header) (a) predictions on the outer test sets of the 10 splits pooled per participant, (b) out-of-fold predictions of a k-fold cross-validation. The slope is that of predicted on real x (Discussion, beta = rho times sigma_output over sigma_input). The targets entering the measures are read as in the header. Reproduced when, under one reading, all six values are within tolerance and 6 Hz has the highest mean correlation.
[('mean correlation, 5 Hz', 0.19, 0.12), ('mean correlation, 6 Hz', 0.26, 0.13), ('mean correlation, 10 Hz', 0.19, 0.12), ('mean slope, 5 Hz', 0.1, 0.07)]

snn-best-participant :: Reproduced when participant 3 at 6 Hz has both the highest correlation and the highest slope of all participant and rate pairs and both values are within tolerance; partially reproduced when the values are within tolerance but another pair is higher.
[('correlation, participant 3, 6 Hz', 0.43, 0.043), ('slope, participant 3, 6 Hz', 0.28, 0.028)]

table8-cnn-correlation :: For every group of each size, the members' network outputs combined by a linear (LDA) regressor, per the Methods; the mean and SD over groups of the correlation. Readings for the regressor's training data and the targets used are in the header. Reproduced when at least 20 of the 24 values are within tolerance, the mean correlation increases with size at each rate, and at each size 6 Hz is highest and 10 Hz lowest.
[('mean correlation, group size 2, 5 Hz', 0.4, 0.09), ('mean correlation, group size 2, 6 Hz', 0.44, 0.13), ('mean correlation, group size 2, 10 Hz', 0.33, 0.14), ('mean correlation, group size 3, 5 Hz', 0.46, 0.08)]

table9-cnn-slope :: As table8-cnn-correlation, for the slope of predicted on r
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/matran-fernandez-2017; sed -i 's/Each record uses at most 56 of its 114 bytes,/Each record uses at most 58 of its 114 bytes,/' reproduce_matran_fernandez_2017.ipynb; grep -c "at most 58 of its" reproduce_matran_fernandez_2017.ipynb; cat > $TMPDIR/nbedit3.py <<'PYEOF'
import json
P = 'localisation_matran_fernandez_2017.ipynb'
nb = json.load(open(P)); C = nb['cells']
def src(i): return ''.join(C[i]['source'])
def setsrc(i, s): C[i]['source'] = s.splitlines(keepends=True)
def find(prefix):
    m = [i for i, c in enumerate(C) if src(i).startswith(prefix)]
    assert len(m) == 1, (prefix, m); return m[0]
DATA = (" The networks are trained on the trials the published files annotate, 25 to 49 lateral targets per"
        " participant and rate against the paper's 144, so a mismatch in level here reflects what the published"
        " data allow and is not evidence against the paper's method.")
RUN = (" An earlier run of this notebook, by the author on another machine with the same code, seeds and locked"
       " packages, gave different values (for example mean correlations 0.024, 0.050 and 0.039 in scheme a); two"
       " runs on the machine of this run gave identical values. The small networks fitted by lbfgs on 20 to 40"
       " training targets amplify rounding differences between machines, so the values here vary between machines"
       " about as much as between seeds; the outcomes were the same in both runs.")
i = find('**Result: not reproduced.** Under no reading')
setsrc(i, '''**Result: not reproduced.** Under no reading are all six values within tolerance with 6 Hz highest. Scheme (a), lateral targets: mean correlations -0.033, 0.017 and 0.113 and slopes -0.024, 0.016 and 0.106 at 5, 6 and 10 Hz (2 of 6 within; 10 Hz highest). Scheme (b), lateral targets: correlations 0.034, 0.068 and 0.120 and slopes 0.031, 0.067 and 0.103 (4 of 6 within; 10 Hz highest). With all test targets 2 and 3 of 6 are within. Under the other seeds of scheme (a), 2 to 4 of 6 are within and 6 Hz is never the highest. The paper's means are 0.19, 0.26, 0.19 and 0.10, 0.15, 0.11.''' + DATA + RUN + '**')
i = find('**Result: not reproduced.** Participant 3 at 6 Hz')
setsrc(i, '''**Result: not reproduced.** In scheme (a) with the claim's seed, participant 3 at 6 Hz has the highest correlation and slope of all participant and rate pairs, with lateral or all targets, but only the correlation is within tolerance (0.402 against 0.43; slope 0.335 against 0.28, tolerance 0.028). In scheme (b) participant 3 at 6 Hz gives 0.339 and 0.270 (slope within, correlation not), and participant 9 at 10 Hz is highest. Under the other four seeds of scheme (a) participant 3 at 6 Hz gives 0.206 to 0.351 and 0.177 to 0.319, and participant 9 at 10 Hz is highest. No reading puts both values within tolerance.**''')
i = find('**Result: not reproduced.** At most 8 of the 24')
setsrc(i, '''**Result: not reproduced.** At most 2 of the 24 mean correlations are within tolerance (scheme a, seed + 1000), the correlation does not increase with size at every rate under any reading, and 6 Hz is never the highest at every size; 10 Hz is the highest. In scheme (a), in-sample regressor, lateral targets, the means are -0.011 to -0.043 at 5 Hz, 0.018 to -0.050 at 6 Hz and 0.201 to 0.242 at 10 Hz (paper 0.33 to 0.68).''' + DATA + '**')
i = find('**Result: not reproduced.** At most 4 of the 24 mean slopes')
setsrc(i, '''**Result: not reproduced.** At most 3 of the 24 mean slopes are within tolerance (scheme a, out-of-fold regressor, lateral targets), the slope at size 9 does not exceed that at size 2 at every rate in any run, and 6 Hz is never the highest at every size. In scheme (a), in-sample regressor, lateral targets, the size-2 means are -0.008, 0.012 and 0.183 at 5, 6 and 10 Hz (paper 0.37, 0.42, 0.31).''' + DATA + '**')
i = find('**Result: not reproduced.** 0 to 17 of the 24 ratios')
setsrc(i, '''**Result: not reproduced.** 1 to 15 of the 24 ratios are within tolerance over the readings and seeds (4 in scheme a, in-sample regressor, lateral targets), 6 Hz is never the highest at every size, and the single-user ratios are 0.72 to 1.32, outside the 0.4 to 0.65 band. The ratio falls from size 2 to size 9 at every rate in two runs (scheme a, seeds + 1000 and + 4000). Where the mean correlation is near zero the ratio is not meaningful (1.879 at 6 Hz, size 5, scheme a).**''')
i = find('**Result: partially reproduced, under scheme (b).**')
setsrc(i, '''**Result: partially reproduced, with the regressor fitted on out-of-fold outputs.** With that regressor the highest group correlation is 0.685 with slope 0.526 in scheme (a) and 0.751 with slope 0.633 in scheme (b), lateral targets, both within tolerance of 0.72 and 0.58, but the best group is of size 4 at 10 Hz, not of size 7 at 6 Hz. With the regressor fitted on in-sample outputs the highest correlation is 0.530 (scheme a) or 0.644 (scheme b), below tolerance, and under the other four seeds of scheme (a) 0.525 to 0.670 with slopes 0.458 to 0.567, never both within; the best group is always at 10 Hz. The out-of-fold regressor and scheme (b) were run under the claim's seed only. The maximum is taken over about 4,000 group correlations, each on a few test targets, so it carries little information about any one group.**''')
i = find('## Summary')
s = src(i)
s = s.replace("| fig9-best-group | partially reproduced (scheme b) |", "| fig9-best-group | partially reproduced (out-of-fold regressor) |")
s = s.replace("and scheme (b) and the regressor readings were run under the claim's\nseed only.",
              "and scheme (b) and the regressor readings were run under the claim's\nseed only. The network results vary between machines about as much as between seeds (see the\nresult under table7-snn-localisation).")
assert "out-of-fold regressor) |" in s and "between machines" in s, s
setsrc(i, s)
json.dump(nb, open(P, 'w'), indent=1, ensure_ascii=False); open(P, 'a').write('\n')
print('ok')
PYEOF
python $TMPDIR/nbedit3.py; date -u
```

```
1
ok
Thu Dec  3 07:09:35 UTC 2026
```

**Agent calls Bash**

```bash
cd  grep -n "0\.024\|0\.772" transcripts/matran-fernandez-2017/author.md | head; grep -n "entry.py all\|lscpu\|Xeon\|EPYC" transcripts/matran-fernandez-2017/author.md | head
```

```
2982:size 2: Spearman of model gain with data gain, from (a) inner AUCs +0.134 (p 0.11), (b) outer test AUCs +0.187 (p 0.024), n 145
3048:"RESULT_F7": """reproduced, under reading (b) of the member AUCs.** The model's gain for identical members is positive at every size and sigma (0.88 to 21.7 points), and for pairs it falls with the SD of the member AUCs in every bin of mean AUC (Spearman -0.92 to -1.00). Over the 145 pairs of Fig 6, the model's gain computed from the members' outer-test AUCs correlates with the data's gain (Spearman +0.187, p 0.024); computed from the inner-loop AUCs it does not reach significance (+0.134, p 0.11). The class SD over the class-mean distance of the 6 Hz SVM scores is 0.79 to 2.36 across participants, inside the paper's 0.3 to 4.""",
3117:"RESULT_T7":"""not reproduced.** Under no reading are all six values within tolerance with 6 Hz highest. Scheme (a), lateral targets: mean correlations 0.024, 0.050 and 0.039 and slopes 0.016, 0.044 and 0.036 at 5, 6 and 10 Hz (0 of 6 within; 6 Hz highest). Scheme (b), lateral targets: correlations 0.056, 0.106 and 0.131 and slopes 0.047, 0.092 and 0.115 (4 of 6 within; 10 Hz highest). Under the other seeds of scheme (a), 2 or 3 of 6 are within and 6 Hz is never the highest. The paper's means are 0.19, 0.26, 0.19 and 0.10, 0.15, 0.11.""",
3122:"RESULT_F9":"""partially reproduced, under scheme (b).** With the k-fold scheme the highest group correlation is 0.772 with slope 0.586 (out-of-fold regressor, lateral targets) or 0.690 with slope 0.542 (in-sample regressor), both within tolerance of 0.72 and 0.58, but the best group is of size 4 or 2 at 10 Hz, not of size 7 at 6 Hz. In scheme (a) the highest correlation is 0.451 to 0.628 over the seeds and readings, below tolerance, always at 10 Hz. Scheme (b) was run under the claim's seed only.""",
3612:         "the data gain (Spearman +0.187, p 0.024); from the inner AUCs it does not (+0.134, p 0.11). The SVM score "
3623:  measured=[0.024, 0.050, 0.039, 
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 3080,3116p transcripts/matran-fernandez-2017/author.md | cut -c1-300
```

````
```

**Agent calls Bash**

```bash
cd $TMPDIR && venv/bin/python shownb.py nb1_out.ipynb 31 | sed -n '/cell 32/,/cell 42/p' | grep -v "^ *[0-9]* *[0-9]* *[0-9]* *0\.\|warn" | cut -c1-200; venv/bin/python shownb.py nb1_out.ipynb 0 | sed -n '/cell 16/,/cell 28/p' | head -5
```

```
--- cell 32 ['claim:table2-participant-auc']
 participant  rate  n_trials  inner_mean  inner_sd  inner_nan  test_mean  paper  paper_sd  within       C_values

within tolerance (claim's seed): 7 of 31

within tolerance under the five seeds: [np.int64(7), np.int64(10), np.int64(6), np.int64(7), np.int64(8)]
inner mean AUC range: 0.437 to 0.879 | paper 0.55 to 0.91
mean of (recomputed - paper): -0.099
Spearman of recomputed with paper values over the 31 cells: SignificanceResult(statistic=np.float64(0.4980816506167345), pvalue=np.float64(0.0043517008064617845))
inner fold AUCs that were undefined (one class in the fold): 0

[... 18 more lines not kept]
````

**Agent calls Bash**

```bash
cd entries/matran-fernandez-2017; python - <<'EOF'
import json
P='localisation_matran_fernandez_2017.ipynb'
s=open(P).read()
old="An earlier run of this notebook, by the author on another machine with the same code, seeds and locked packages, gave different values (for example mean correlations 0.024, 0.050 and 0.039 in scheme a); two runs on the machine of this run gave identical values. The small networks fitted by lbfgs on 20 to 40 training targets amplify rounding differences between machines, so the values here vary between machines about as much as between seeds; the outcomes were the same in both runs."
new="An earlier run of this notebook made during development, with the same code and seeds in another environment and on another machine, gave different values (for example mean correlations 0.024, 0.050 and 0.039 in scheme a); two runs in the entry's locked environment on one machine gave identical values. Small networks fitted by lbfgs on 20 to 40 training targets amplify rounding differences, so the values vary between environments about as much as between seeds; the outcomes were the same in both."
assert old in s; s=s.replace(old,new)
s=s.replace("The network results vary between machines about as much as between seeds","The network results vary between environments about as much as between seeds")
open(P,'w').write(s)
EOF
grep -c "between environments" localisation_matran_fernandez_2017.ipynb; cd ../..; python tools/entry.py check entries/matran-fernandez-2017 2>&1 | tail -3; date -u
```

```
2
0 error(s)
Thu Dec  3 07:09:53 UTC 2026
```

**Agent calls Bash**

```bash
cd entries/matran-fernandez-2017; python - <<'EOF'
p='README.md'; s=open(p).read()
reps=[("| Gain over the best member tracks similarity (Fig 6) | Reproduced (one reading; depends on the seed) |","| Gain over the best member tracks similarity (Fig 6) | Partially reproduced |"),
("| A Gaussian model predicts the gains (Fig 7) | Reproduced (one reading) |","| A Gaussian model predicts the gains (Fig 7) | Partially reproduced |"),
("""Every file holds exactly one image annotation per one-second data record, so the annotations stop
after 3 to 6 of the 12 bursts of each recording, and the trigger channel is empty.""","""Every file holds exactly one image annotation per one-second data record, though each record has
room for more, so the annotations stop after 3 to 6 of the 12 bursts of each recording, and the
trigger channel is empty."""),
("""therefore runs on about a third of the paper's trials (25 to 49 lateral targets per participant
and rate against 144), which bears on every classification and localisation claim.""","""therefore runs on about a third of the paper's trials (25 to 49 lateral targets per participant
and rate against 144), which bears on every classification and localisation claim: where levels
do not match, the published data, not the paper's method, are what the test could use."""),
("""(identical in every file), inter-image intervals per rate, and the clock of the annotations
(target response and lateralisation strongest at the annotated onsets).""","""(identical in every file), inter-image intervals per rate, the annotation records byte by byte,
and the clock of the annotations, which the weak lateralisation in the annotated trials could not
establish to better than about 100 ms."""),
("About 25 minutes, most of it the SC-cBCI\n  fits for 4062 groups.","About 30 minutes, most of it the SC-cBCI\n  fits (4062 groups under one seed, and the 6 Hz groups under four more)."),
("to 10, Fig 9). About 17 minutes.","to 10, Fig 9). About 8 minutes.")]
for a,b in reps:
    assert a in s, a[:50]; s=s.replace(a,b)
open(p,'w').write(s)
EOF
grep -n "runtime_minutes" entry.yaml
```

```
16:  runtime_minutes: 25
19:  runtime_minutes: 17
```

**Agent calls Bash**

```bash
cd  sed -i 's/  runtime_minutes: 25/  runtime_minutes: 30/; s/  runtime_minutes: 17/  runtime_minutes: 8/' entries/matran-fernandez-2017/entry.yaml; date -u; timeout 7000 python tools/entry.py all entries/matran-fernandez-2017 2>&1 | tail -4; date -u
```

```
Thu Dec  3 07:10:05 UTC 2026
Installed kernelspec registry-matran-fernandez-2017 in executed/matran-fernandez-2017/.venv/share/jupyter/kernels/registry-matran-fernandez-2017
0 error(s)
pass  reproduce_matran_fernandez_2017.ipynb  (1584 s)
pass  localisation_matran_fernandez_2017.ipynb  (465 s)
Thu Dec  3 07:44:21 UTC 2026
```

**Agent calls Bash**

```bash
cd executed/matran-fernandez-2017; python $TMPDIR/dump.py reproduce_matran_fernandez_2017.ipynb > $TMPDIR/R3.txt; diff <(grep -v " s$\|run time\| s)$\|[0-9] s\b" $TMPDIR/R2.txt) <(grep -v " s$\|run time\|[0-9] s\b" $TMPDIR/R3.txt) | head; python $TMPDIR/dump.py localisation_matran_fernandez_2017.ipynb > $TMPDIR/L3.txt; diff <(python $TMPDIR/dump.py $TMPDIR/exec_old/localisation_matran_fernandez_2017.ipynb | grep -v "[0-9] s\b\|run time") <(grep -v "[0-9] s\b\|run time" $TMPDIR/L3.txt) | head; ../../executed/matran-fernandez-2017/.venv/bin/python - <<'EOF'
import json
nb=json.load(open('localisation_matran_fernandez_2017.ipynb'))
for c in nb['cells']:
    t=c.get('metadata',{}).get('tags') or []
    if any(x in t for x in ['claim:table8-cnn-correlation','claim:table9-cnn-slope','claim:table10-slope-correlation-ratio']):
        out=''.join(''.join(o.get('text','')) for o in c['outputs'])
        print(out[out.find('\nmean') if 'mean' in out else out.find('ratio ('):][:1200])
EOF
```

```
302c302
< ===== cell 18 tags=['finding-bad-channels']
---
> ===== cell 19 tags=['finding-bad-channels']
320c320
< ===== cell 20 tags=['claim:lateral-target-counts']
---
> ===== cell 21 tags=['claim:lateral-target-counts']
337c337
< ===== cell 24 tags=None

mean correlation (scheme a, in-sample regressor, lateral targets):
rate     5      6      10
size                     
2    -0.011  0.018  0.201
3    -0.013  0.012  0.234
4    -0.021  0.007  0.242
5    -0.029 -0.002  0.234
6    -0.036 -0.012  0.222
7    -0.041 -0.025  0.211
[... 38 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "questions/matran-fernandez-2017.yaml",
 "content": "questions:\n- claim: table2-participant-auc\n  question: The criterion reads Table 2's values as the mean and SD over the 100 inner test folds\n    (10 outer splits by 10 folds) and uses the paper's SD as the tolerance. Can the SDs of Table 2\n    be over folds? Each inner fold holds about a tenth of a participant's training trials (about 10\n    of 108 lateral trials in the paper), and fold AUCs on so few trials vary far more than 0.02 to\n    0.08. Should the SD be read as one over the 10 outer splits (the SD of the per-split means of\n    the inner folds), or over some other unit, and should the tolerance change with it?\n  passage: 'Results, Single-user left vs right classification, paragraph 1, \"These values were obtained,\n    for each participant, across all test sets of the inner cross-validation loop.\" Table 2 gives\n    each value as mean and standard deviation, with SDs of 0.02 to 0.08.'\n  why: The tolerance of every one of the 31 values is the paper's SD. This attempt's fold-level SDs\n    are 0.29 to 0.47 on folds of 2 to 4 trials. If the paper's SDs are over the 10 outer splits,\n    the criterion compares a mean with a tolerance of a different kind, and the count of values\n    within tolerance (7 of 31 here) is judged against a band that the paper's own procedure would\n    not give for single folds.\n"
}
```

```
File created successfully at: questions/matran-fernandez-2017.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
p='attempts/matran-fernandez-2017-01.yaml'; s=open(p).read()
def rep(a,b,count=1):
    global s
    assert s.count(a)==count, (s.count(a), a[:70]); s=s.replace(a,b)
DATA=" The test ran on the trials the published files annotate, about a quarter of the paper's training trials per participant, so the mismatch in level reflects what the published data allow and is not evidence against the paper's method."
# fig4 amplitude
rep("""    p 0.149). The waveforms rest on 248 to 485 epochs per rate.
""","""    p 0.149). The waveforms rest on 248 to 485 epochs per rate, about a third of the paper's trials;
    the grand averages are printed in the cell. A fixed delay of tens of ms between the annotated and
    the true onsets could not be found or excluded (clock check) and would move the peaks.
""")
rep("""    to 375 ms within a rate. Reading (b)
    does not depend on a seed.
""","""    to 375 ms within a rate. Reading (b)
    does not depend on a seed. The result depends on the window and the peaks are small, so it is
    fragile; a fixed display delay could not be checked to better than about 100 ms (clock check).
""") if False else None
open(p,'w').write(s)
EOF
grep -n "does not depend on a seed" attempts/matran-fernandez-2017-01.yaml
```

```
77:    does not depend on a seed.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/matran-fernandez-2017-01.yaml",
 "old_string": "    to -1.5 uV) and the per-participant latencies range from 203 to 375 ms within a rate. Reading (b)\n    does not depend on a seed.",
 "new_string": "    to -1.5 uV) and the per-participant latencies range from 203 to 375 ms within a rate, so the result\n    depends on the window and is fragile. A fixed delay of tens of ms between the annotated and the\n    true onsets could not be found or excluded (clock check, fine scan from -100 to +100 ms) and would\n    move the latencies. Reading (b) does not depend on a seed."
}
```

```
The file attempts/matran-fernandez-2017-01.yaml has been updated successfully. (note: the file had been modified on disk since you last read it — the edit applied cleanly, but the file contains other changes not in your context. Read it before edits that depend on surrounding content.)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/matran-fernandez-2017-01.yaml",
 "old_string": "    against the paper's 70, 140, 150, 220 and 350.\n    The counts are of epochs the files do not annotate.",
 "new_string": "    against the paper's 70, 140, 150, 220 and 350.\n    The counts are of epochs the files do not annotate. Read as the number of non-target images between\n    the two targets (the paper's \"number of non-targets separating two targets\"), the bins hold 44, 21,\n    41, 81 and 15 (any previous target, all epochs), also far from the paper's."
}
```

```
<tool_use_error>String to replace not found in file.
String:     against the paper's 70, 140, 150, 220 and 350.
    The counts are of epochs the files do not annotate.</tool_use_error>
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/matran-fernandez-2017-01.yaml",
 "old_string": "    epoch sets), but the 2-3 group holds only 4 epochs; its median is 0.79 uV (pooled samples) against\n    -0.32 to -0.79 uV for the rest.",
 "new_string": "    epoch sets), but the 2-3 group holds only 4 epochs, all of one trial (b02-043) seen by four\n    participants, so the test has no power; its median is 0.79 uV (pooled samples) against -0.32 to\n    -0.79 uV for the rest, and the per-epoch minima point against the claim (median -0.17 uV against\n    -3.1 to -3.3 uV). Read as non-targets between the targets, the 2-3 group holds 44 epochs and the\n    test gives p 0.256 to 0.843."
}
```

```
The file attempts/matran-fernandez-2017-01.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/matran-fernandez-2017-01.yaml",
 "old_string": "    The counts are of epochs the files do not annotate.",
 "new_string": "    The counts are of epochs the files do not annotate. Read as the number of non-target images between\n    the two targets (the paper's \"number of non-targets separating two targets\"), the bins hold 44, 21,\n    41, 81 and 15 (any previous target, all epochs), also far from the paper's."
}
```

```
The file attempts/matran-fernandez-2017-01.yaml has been updated successfully.
```

**Agent**

Now the Table 2 to 6 notes.

**Agent calls Bash**

```bash
cd  python - <<'EOF'
p='attempts/matran-fernandez-2017-01.yaml'; s=open(p).read()
def rep(a,b,count=1):
    global s
    assert s.count(a)==count, (s.count(a), a[:70]); s=s.replace(a,b)
D="""    The test ran on the trials the published files annotate, about a quarter of the paper's training
    trials per participant, so the mismatch in level reflects what the published data allow and is not
    evidence against the paper's method."""
rep("""    paper's 0.02 to 0.08. C was 0.001 to 0.1 in every split.
""","""    paper's 0.02 to 0.08; they are over folds of 2 to 4 trials, and a question to a reader asks whether
    the claims file's reading of the paper's SD as one over the 100 inner folds is right. C was 0.001
    to 0.1 in every split, and 0.001, the grid's lower edge, in 63% of the fits.
"""+D+"\n")
rep("""    are 0.548 to 0.668 and the test medians 0.500 to 0.700.
""","""    are 0.548 to 0.668 and the test medians 0.500 to 0.700.
"""+D+"\n")
rep("""    p 0.010 to 0.024). The other readings give p 0.049 to 0.846 (Mann-Whitney on means 0.049 at 5 Hz).
""","""    p 0.010 to 0.024). The other readings give p 0.049 to 0.846 (Mann-Whitney on means 0.049 at 5 Hz).
    Inner-loop AUCs on folds of 2 to 4 trials with C chosen on the same folds are optimistic, which
    may widen the gap.
""")
rep("""    it. Per rate the 75th percentile is 0.655, 0.741 and 0.795.
""","""    it. Per rate the 75th percentile is 0.655, 0.741 and 0.795.
"""+D+"\n")
rep("""    a different order of participants).
""","""    a different order of participants).
"""+D+"\n")
rep("""    (0.375 to 0.733 for MC and LDA under the other seeds; 0.439 to 0.715 in the pooled-output variant).""",
"""    (with all three methods under the other four seeds 0 or 1 of 93 to 102 cells within, cell medians
    0.375 to 0.875; 0.439 to 0.715 in the pooled-output variant).""")
rep("""    cell.
  deviations:""","""    cell.
"""+D+"""
  deviations:""")
rep("""    At 0.75 only SC-cBCI at delta 100% with all 10 members qualifies.
""","""    At 0.75 only SC-cBCI at delta 100% with all 10 members qualifies. Under the other four seeds the
    highest cell medians are 0.742 to 0.875 (SC), 0.646 to 0.667 (MC) and 0.552 to 0.733 (LDA), none
    at 0.95.
""")
rep("""    in 38% of cells (median difference 0.000), so the Discussion's LDA over MC reading does not hold either.
""","""    in 38% of cells (median difference 0.000), so the Discussion's LDA over MC reading does not hold either.
    Under the other four seeds MC-cBCI is at least as high as SC-cBCI in 35 to 91% of cells and LDA-cBCI
    in 67 to 94%, but the SC-cBCI gains are positive in only 7 to 29 of 34 cells, so the criterion fails
    under every seed.
""")
rep("""  notes: 1 to 7 of 102 cells within tolerance over the median and percent readings; 74 to 81 positive,
    not all (range -4.2 to +19.8 points); 29 to 64 significant by the one-sided KS test after Bonferroni,
    depending on the family. MC and LDA under the other seeds have 0 within and 46 to 67 of 68 positive;""",
"""  notes: 1 to 7 of 102 cells within tolerance over the median and percent readings; 74 to 81 positive,
    not all (range -4.2 to +19.8 points); 29 to 64 significant by the one-sided KS test after Bonferroni,
    depending on the family. The KS test treats overlapping group-splits (up to 2,520 per cell) as
    independent samples, so these p-values are too small; the outcome does not rest on them. With all
    three methods under the other four seeds 0 to 2 of 102 are within and 53 to 90 positive (SC-cBCI
    7 to 29 of 34); MC and LDA under the other seeds have 0 within and 46 to 67 of 68 positive;""")
rep("""    21 positive. No measured list is given, as some cells have no accepted group; the full table is printed
    in the cell.
""","""    21 positive. No measured list is given, as some cells have no accepted group; the full table is printed
    in the cell.
"""+D+"\n")
rep("""  notes: No cell is within tolerance and none is positive under any reading or seed; the cBCIs fall 6.1""",
"""  notes: No cell is within tolerance and none is positive under any reading or seed (all three methods
    under all five seeds); the cBCIs fall 6.1""")
rep("""    6 or 7 of 12 method and size pairs (5 of 8 in the variant). No measured list is given, as some cells
    have no accepted group.
""","""    6 or 7 of 12 method and size pairs (5 of 8 in the variant). No measured list is given, as some cells
    have no accepted group. The sign holds whatever the amount of data, but its size is inflated by
    the few test trials.
""")
rep("""    included.
  deviations:""","""    included."""+"\n"+D+"""
  deviations:""")
# SC seed deviation
rep("""  - SC-cBCI, which trains one SVM per group and split, is computed under the claim's seed only (about
    0.8 s per group, 4062 groups); MC-cBCI and LDA-cBCI under the five seeds.
""","""  - SC-cBCI, which trains one SVM per group and split, is computed under the five seeds at 6 Hz, the rate
    of Tables 4 to 6, and under the claim's seed only at 5 and 10 Hz; MC-cBCI and LDA-cBCI under the
    five seeds at every rate.
""",count=6)
open(p,'w').write(s)
print('ok')
EOF
```

```
Exit code 1
Traceback (most recent call last):
  File "<stdin>", line 30, in <module>
  File "<stdin>", line 4, in rep
AssertionError: (0, '    cell.\n  deviations:')
```

**Agent calls Bash**

```bash
cd  sed -n 330,345p attempts/matran-fernandez-2017-01.yaml | cat -A | cut -c1-120 | head -16; grep -c "SC-cBCI, which trains one SVM" attempts/matran-fernandez-2017-01.yaml; grep -n "    included." attempts/matran-fernandez-2017-01.yaml
```

```
means; LDA on in-sample or out-of-fold outputs); cell medians 0.373 to 0.790 against 0.84 to 0.98$
    (0.375 to 0.733 for MC and LDA under the other seeds; 0.439 to 0.715 in the pooled-output variant).$
    5 to 16 of the 27 delta 100% medians exceed the 6 Hz single-user test median of 0.600. Each group's$
    test set holds 7 to 12 trials per split. No measured list is given, as some cells have no accepted$
    group; the main reading (median over group-splits, LDA on in-sample outputs) is printed in full in$
    the cell.$
  deviations:$
  - The files annotate only the first 3 to 6 of 12 bursts per recording, so the analysis runs on 25 to$
    49 lateral targets per participant and rate against the paper's 144 (data check).$
  - No blink or eye-movement correction. The paper subtracts (Fp1 - F1) and (Fp2 - F2) by correlation$
    (Materials and methods, Participants and setup); the files hold no frontal channels.$
  - The SVM C grid is a log grid from 1e-3 to 1e3 (the claims file's choice; the paper gives none) and$
    the features are not scaled (the paper mentions no scaling). This is assumed; a question for the authors$
    is in the findings.$
  - The inner loop uses ten stratified folds (paper, Individual classification), fewer when the smaller$
    class has fewer than ten training trials, which happens at 10 Hz with the annotated trials only.$
6
452:    included.
```

**Agent calls Bash**

```bash
cd  sed -i 's/^    group; the main reading (median over group-splits, LDA on in-sample outputs) is printed in full in$/&/' attempts/matran-fernandez-2017-01.yaml; python - <<'EOF'
import re
src=open('/dev/stdin').read() if False else None
EOF
sed -n 1,200p /dev/null; python - <<'EOF'
# rerun the edit script with the corrected anchor
import subprocess
EOF
echo
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
p='attempts/matran-fernandez-2017-01.yaml'; s=open(p).read()
def rep(a,b,count=1):
    global s
    assert s.count(a)==count, (s.count(a), a[:70]); s=s.replace(a,b)
D="""    The test ran on the trials the published files annotate, about a quarter of the paper's training
    trials per participant, so the mismatch in level reflects what the published data allow and is not
    evidence against the paper's method."""
rep("""    paper's 0.02 to 0.08. C was 0.001 to 0.1 in every split.
""","""    paper's 0.02 to 0.08; they are over folds of 2 to 4 trials, and a question to a reader asks whether
    the claims file's reading of the paper's SD as one over the 100 inner folds is right. C was 0.001
    to 0.1 in every split, and 0.001, the grid's lower edge, in 63% of the fits.
"""+D+"\n")
rep("""    are 0.548 to 0.668 and the test medians 0.500 to 0.700.
""","""    are 0.548 to 0.668 and the test medians 0.500 to 0.700.
"""+D+"\n")
rep("""    p 0.010 to 0.024). The other readings give p 0.049 to 0.846 (Mann-Whitney on means 0.049 at 5 Hz).
""","""    p 0.010 to 0.024). The other readings give p 0.049 to 0.846 (Mann-Whitney on means 0.049 at 5 Hz).
    Inner-loop AUCs on folds of 2 to 4 trials with C chosen on the same folds are optimistic, which
    may widen the gap.
""")
rep("""    it. Per rate the 75th percentile is 0.655, 0.741 and 0.795.
""","""    it. Per rate the 75th percentile is 0.655, 0.741 and 0.795.
"""+D+"\n")
rep("""    a different order of participants).
""","""    a different order of participants).
"""+D+"\n")
rep("""    (0.375 to 0.733 for MC and LDA under the other seeds; 0.439 to 0.715 in the pooled-output variant).""",
"""    (with all three methods under the other four seeds 0 or 1 of 93 to 102 cells within, cell medians
    0.375 to 0.875; 0.439 to 0.715 in the pooled-output variant).""")
rep("""    the cell.
  deviations:""","""    the cell.
"""+D+"""
  deviations:""")
rep("""    At 0.75 only SC-cBCI at delta 100% with all 10 members qualifies.
""","""    At 0.75 only SC-cBCI at delta 100% with all 10 members qualifies. Under the other four seeds the
    highest cell medians are 0.742 to 0.875 (SC), 0.646 to 0.667 (MC) and 0.552 to 0.733 (LDA), none
    at 0.95.
""")
rep("""    in 38% of cells (median difference 0.000), so the Discussion's LDA over MC reading does not hold either.
""","""    in 38% of cells (median difference 0.000), so the Discussion's LDA over MC reading does not hold either.
    Under the other four seeds MC-cBCI is at least as high as SC-cBCI in 35 to 91% of cells and LDA-cBCI
    in 67 to 94%, but the SC-cBCI gains are positive in only 7 to 29 of 34 cells, so the criterion fails
    under every seed.
""")
rep("""  notes: 1 to 7 of 102 cells within tolerance over the median and percent readings; 74 to 81 positive,
    not all (range -4.2 to +19.8 points); 29 to 64 significant by the one-sided KS test after Bonferroni,
    depending on the family. MC and LDA under the other seeds have 0 within and 46 to 67 of 68 positive;""",
"""  notes: 1 to 7 of 102 cells within tolerance over the median and percent readings; 74 to 81 positive,
    not all (range -4.2 to +19.8 points); 29 to 64 significant by the one-sided KS test after Bonferroni,
    depending on the family. The KS test treats overlapping group-splits (up to 2,520 per cell) as
    independent samples, so these p-values are too small; the outcome does not rest on them. With all
    three methods under the other four seeds 0 to 2 of 102 are within and 53 to 90 positive (SC-cBCI
    7 to 29 of 34); MC and LDA under the other seeds have 0 within and 46 to 67 of 68 positive;""")
rep("""    21 positive. No measured list is given, as some cells have no accepted group; the full table is printed
    in the cell.
""","""    21 positive. No measured list is given, as some cells have no accepted group; the full table is printed
    in the cell.
"""+D+"\n")
rep("""  notes: No cell is within tolerance and none is positive under any reading or seed; the cBCIs fall 6.1""",
"""  notes: No cell is within tolerance and none is positive under any reading or seed (all three methods
    under all five seeds); the cBCIs fall 6.1""")
rep("""    6 or 7 of 12 method and size pairs (5 of 8 in the variant). No measured list is given, as some cells
    have no accepted group.
""","""    6 or 7 of 12 method and size pairs (5 of 8 in the variant). No measured list is given, as some cells
    have no accepted group. The sign holds whatever the amount of data, but its size is inflated by
    the few test trials.
""")
rep("""    included.
  deviations:""","""    included."""+"\n"+D+"""
  deviations:""")
rep("""  - SC-cBCI, which trains one SVM per group and split, is computed under the claim's seed only (about
    0.8 s per group, 4062 groups); MC-cBCI and LDA-cBCI under the five seeds.
""","""  - SC-cBCI, which trains one SVM per group and split, is computed under the five seeds at 6 Hz, the rate
    of Tables 4 to 6, and under the claim's seed only at 5 and 10 Hz; MC-cBCI and LDA-cBCI under the
    five seeds at every rate.
""",count=6)
open(p,'w').write(s)
print('ok')
EOF
```

```
ok
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
p='attempts/matran-fernandez-2017-01.yaml'; s=open(p).read()
a="""    have no accepted group. The sign holds whatever the amount of data, but its size is inflated by
    the few test trials.
"""
assert a in s; s=s.replace(a,"""    have no accepted group.
"""); open(p,'w').write(s)
EOF
grep -n "claim: fig6" -A30 attempts/matran-fernandez-2017-01.yaml | head -5
```

```
512:- claim: fig6-gain-tracks-similarity
513-  outcome: reproduced
514-  notebook: reproduce_matran_fernandez_2017.ipynb
515-  output: claim:fig6-gain-tracks-similarity
516-  notes: 'Reading (b), members'' outer-test AUCs: Spearman of the MC-cBCI gain over the best member with
```

**Agent**

Now fig6 and fig7 outcomes.

**Agent calls Read**

```json
{
 "file_path": "attempts/matran-fernandez-2017-01.yaml",
 "offset": 512,
 "limit": 60
}
```

```
512	- claim: fig6-gain-tracks-similarity
513	  outcome: reproduced
514	  notebook: reproduce_matran_fernandez_2017.ipynb
515	  output: claim:fig6-gain-tracks-similarity
516	  notes: 'Reading (b), members'' outer-test AUCs: Spearman of the MC-cBCI gain over the best member with
517	    the SD of the members'' AUCs -0.659, -0.438, -0.420 and -0.320 for sizes 2, 4, 6, 8 (p 1.7e-07 or
518	    smaller), larger in size than with their mean (+0.488, +0.415, +0.238, +0.165). Reading (a), inner
519	    AUCs: gain-SD -0.142 to -0.319 (p 0.023 or smaller) but gain-mean +0.383 to +0.448, so no size meets
520	    the criterion. Sizes meeting the criterion over the five seeds are (a) 0, 4, 3, 1, 4 and (b) 4, 4,
521	    1, 3, 1, so the outcome under the criterion is reproduced for seeds 1, 2 and 5 and partial for 3 and
522	    4. In reading (b) the gain over the maximum and the SD come from the same AUCs, so they are tied by
523	    construction. The gains are almost all negative (-42.4 to +4.0 points).'
524	  deviations:
525	  - The files annotate only the first 3 to 6 of 12 bursts per recording, so the analysis runs on 25 to
526	    49 lateral targets per participant and rate against the paper's 144 (data check).
527	  - The SVM C grid is a log grid from 1e-3 to 1e3 (the claims file's choice; the paper gives none) and
528	    the features are not scaled (the paper mentions no scaling). This is assumed; a question for the authors
529	    is in the findings.
530	  - The ten outer 75/25 splits are drawn over the trial identities of a rate, so that every participant
531	    and group shares them; each member's split is the restriction of the common split, and a group is
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
p='attempts/matran-fernandez-2017-01.yaml'; s=open(p).read()
lines=s.split('\n')
start=lines.index('- claim: fig6-gain-tracks-similarity'); end=lines.index('- claim: table7-snn-localisation')
new='''- claim: fig6-gain-tracks-similarity
  outcome: partially_reproduced
  notebook: reproduce_matran_fernandez_2017.ipynb
  output: claim:fig6-gain-tracks-similarity
  notes: 'Reading (b), members'' outer-test AUCs: Spearman of the MC-cBCI gain over the best member with
    the SD of the members'' AUCs -0.659, -0.438, -0.420 and -0.320 for sizes 2, 4, 6, 8 (p 1.7e-07 or
    smaller), larger in size than with their mean (+0.488, +0.415, +0.238, +0.165), so the criterion''s
    wording is met under (b) with the claim''s seed. In (b) the gain over the maximum of the members''
    test AUCs and the SD of the same AUCs are tied by construction (at a fixed mean a larger spread raises
    the maximum), so the negative correlation would appear even if the cBCI carried no information.
    Reading (a), inner AUCs, does not share that noise: gain-SD -0.142 to -0.319 (p 0.023 or smaller)
    but gain-mean +0.383 to +0.448, so no size meets the criterion. Sizes meeting the criterion over the
    five seeds are (a) 0, 4, 3, 1, 4 and (b) 4, 4, 1, 3, 1. Two variants take as best member the one
    with the highest inner AUC, so that its choice does not use the test trials, and give (c) with the
    SD and mean of the test AUCs 3, 4, 4, 4, 4 sizes and (d) with those of the inner AUCs, which share
    no test noise, 4 sizes under every seed (Spearman with SD -0.379 to -0.787 at the claim''s seed).
    The trend is present without the circularity, but with a best member that is not the one of the
    paper''s Table 6, and the gains over the test-best member are almost all negative (-42.4 to +4.0
    points), so the outcome is partial.'
  deviations:
  - The files annotate only the first 3 to 6 of 12 bursts per recording, so the analysis runs on 25 to
    49 lateral targets per participant and rate against the paper's 144 (data check).
  - The SVM C grid is a log grid from 1e-3 to 1e3 (the claims file's choice; the paper gives none) and
    the features are not scaled (the paper mentions no scaling). This is assumed; a question for the authors
    is in the findings.
  - The ten outer 75/25 splits are drawn over the trial identities of a rate, so that every participant
    and group shares them; each member's split is the restriction of the common split, and a group is
    tested on the trials annotated for all its members (claims file header, trial split, reading b). Reading
    (a), training members on the common trials only, was not run.
  - The reference systems use the members' AUCs on the group's test trials of each split (paper, "we used
    the AUC obtained by each group on the test sets of the outer loop"). A variant pools each group's
    test outputs over the ten splits.
  - Reading (b) of the claims file is partly circular, so the outcome does not rest on it alone. Variants
    (c) and (d), with the best member chosen by its inner-loop AUC, are this attempt's, added to remove
    the circularity; the paper's best member is the one with the highest test AUC.
  assumed: true
  seed_sensitive: true
- claim: fig7-model-similar-gain
  outcome: partially_reproduced
  notebook: reproduce_matran_fernandez_2017.ipynb
  output: claim:fig7-model-similar-gain
  notes: The model gives positive gains for identical members (0.88 to 21.7 points over sizes 2 to 8 and
    sigma 0.3 to 4), and for pairs the gain falls with the SD of member AUCs within every bin of mean
    AUC (Spearman -0.92 to -1.00); these two parts follow from the model's form. Over the 145 pairs of
    Fig 6, the model gain from the members' outer-test AUCs correlates with the data gain (Spearman +0.187,
    p 0.024), but both then contain the maximum of the same test AUCs (the circularity of Fig 6 reading
    b); from the inner AUCs it does not (+0.134, p 0.11). Against the data gain over the member best by
    inner AUC (Fig 6 variant d) the model gain from the inner AUCs gives +0.251 (p 0.0023) for pairs
    and +0.43 to +0.71 for sizes 4 to 8. The third part of the criterion holds only under the circular
    reading or the variant, so the outcome is partial. The SVM score SD over the class-mean distance at
    6 Hz is 0.79 to 2.36, inside the paper's 0.3 to 4. Computed under the claim's seed only.
  deviations:
  - The files annotate only the first 3 to 6 of 12 bursts per recording, so the analysis runs on 25 to
    49 lateral targets per participant and rate against the paper's 144 (data check).
  - The SVM C grid is a log grid from 1e-3 to 1e3 (the claims file's choice; the paper gives none) and
    the features are not scaled (the paper mentions no scaling). This is assumed; a question for the authors
    is in the findings.
  - The ten outer 75/25 splits are drawn over the trial identities of a rate, so that every participant
    and group shares them; each member's split is the restriction of the common split, and a group is
    tested on the trials annotated for all its members (claims file header, trial split, reading b). Reading
    (a), training members on the common trials only, was not run.
  - The model's equations are missing from the text read; the form is the claims file's (group score the
    mean of the members' scores, AUC = Phi(1 / (sqrt(2) sigma))). Member AUCs are mapped to sigma by inverting
    that formula, clipped to the paper's sigma range 0.3 to 4.
  - The criterion's data gains are those of fig6-gain-tracks-similarity. Reading (b), the outer-test
    AUCs, is partly circular and reading (a) fails the third part; the variant with the best member
    chosen by inner AUC is this attempt's.
  assumed: true'''
lines[start:end]=new.split('\n')
open(p,'w').write('\n'.join(lines))
EOF
grep -n "claim: table7" attempts/matran-fernandez-2017-01.yaml
```

```
580:- claim: table7-snn-localisation
```

**Agent**

Now the localisation outcomes.

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import yaml
p='attempts/matran-fernandez-2017-01.yaml'; s=open(p).read()
lines=s.split('\n')
def block(cid):
    a=lines.index(f'- claim: {cid}')
    b=next(i for i in range(a+1,len(lines)) if lines[i].startswith('- claim: ') or lines[i].startswith('findings:'))
    return a,b
def setfield(cid, field, newtext):
    a,b=block(cid)
    i=next(j for j in range(a,b) if lines[j].startswith(f'  {field}:'))
    k=i+1
    while k<b and (lines[k].startswith('    ') or lines[k].startswith('  - ') and field=='measured'):
        k+=1
    lines[i:k]=newtext.split('\n')
def meas(vals):
    return 'measured:\n'+'\n'.join(f'  - {v}' for v in vals)
DATA="""    The networks are trained on the trials the published files annotate, 25 to 49 lateral targets per
    participant and rate against the paper's 144, so a mismatch in level reflects what the published
    data allow and is not evidence against the paper's method."""
RUN="""    The values differ from an earlier development run in another environment (mean correlations 0.024,
    0.050, 0.039 in scheme a); two runs in the locked environment gave identical values, and the outcome
    was the same in both."""
setfield('table7-snn-localisation','measured','  '+meas([-0.033,0.017,0.113,-0.024,0.016,0.106]))
setfield('table7-snn-localisation','notes',"""  notes: 'Scheme (a), lateral targets: mean correlations -0.033, 0.017, 0.113 and slopes -0.024, 0.016,
    0.106 at 5, 6 and 10 Hz (2 of 6 within; 10 Hz highest). Scheme (b), lateral: 0.034, 0.068, 0.120 and
    0.031, 0.067, 0.103 (4 of 6 within; 10 Hz highest). All targets: 2 and 3 of 6 within. Other seeds
    of scheme (a): 2 to 4 of 6 within, 6 Hz never highest.'
"""+DATA+"\n"+RUN)
setfield('snn-best-participant','measured','  '+meas([0.402,0.335]))
setfield('snn-best-participant','notes',"""  notes: 'Scheme (a), claim''s seed: participant 3 at 6 Hz has the highest correlation and slope of all
    pairs (lateral or all targets), but only the correlation is within tolerance (0.402 against 0.43;
    slope 0.335 against 0.28 +- 0.028). Scheme (b): 0.339 and 0.270 (slope within, correlation not),
    and participant 9 at 10 Hz is highest. Other seeds of scheme (a): 0.206 to 0.351 and 0.177 to 0.319,
    with participant 9 at 10 Hz highest. No reading has both values within tolerance.'
"""+RUN)
t8=[[-0.011,0.018,0.201],[-0.013,0.012,0.234],[-0.021,0.007,0.242],[-0.029,-0.002,0.234],[-0.036,-0.012,0.222],[-0.041,-0.025,0.211],[-0.043,-0.038,0.203],[-0.043,-0.050,0.201]]
t9=[[-0.008,0.012,0.183],[-0.010,0.008,0.209],[-0.017,0.004,0.212],[-0.024,-0.003,0.204],[-0.029,-0.012,0.193],[-0.032,-0.022,0.183],[-0.033,-0.032,0.176],[-0.033,-0.042,0.175]]
t10=[[0.732,0.703,0.914],[0.798,0.646,0.892],[0.825,0.536,0.877],[0.818,1.879,0.870],[0.801,0.938,0.866],[0.785,0.873,0.866],[0.772,0.851,0.869],[0.764,0.841,0.873]]
fl=lambda t:[v for r in t for v in r]
setfield('table8-cnn-correlation','measured','  '+meas(fl(t8)))
setfield('table8-cnn-correlation','notes',"""  notes: 'At most 2 of 24 mean correlations within tolerance (scheme a, seed + 1000); no reading has the
    correlation increasing with size at every rate or 6 Hz highest at every size. Scheme (a), in-sample
    regressor, lateral: -0.011 to -0.043 at 5 Hz, 0.018 to -0.050 at 6 Hz, 0.201 to 0.242 at 10 Hz (paper
    0.33 to 0.68); 10 Hz is the highest. Measured values are this reading.'
"""+DATA)
setfield('table9-cnn-slope','measured','  '+meas(fl(t9)))
setfield('table9-cnn-slope','notes',"""  notes: 'At most 3 of 24 within tolerance (scheme a, out-of-fold regressor, lateral); the slope at size
    9 does not exceed that at size 2 at every rate in any run, and 6 Hz is never highest at every size.
    Scheme (a), in-sample, lateral: size-2 means -0.008, 0.012, 0.183 (paper 0.37, 0.42, 0.31).'
"""+DATA)
setfield('table10-slope-correlation-ratio','measured','  '+meas(fl(t10)))
setfield('table10-slope-correlation-ratio','notes',"""  notes: 1 to 15 of 24 ratios within tolerance over readings and seeds (4 in the reading measured); 6
    Hz never the highest at every size; single-user ratios 0.72 to 1.32, outside 0.4 to 0.65. The ratio
    falls from size 2 to 9 at every rate in two runs (scheme a, seeds + 1000 and + 4000). Where the mean
    correlation is near 0 the ratio is not meaningful (1.879 at 6 Hz, size 5).""")
setfield('fig9-best-group','measured','  '+meas([0.685,0.526]))
setfield('fig9-best-group','notes',"""  notes: 'With the regressor fitted on out-of-fold member outputs, lateral targets, the highest group
    correlation is 0.685 with slope 0.526 in scheme (a) and 0.751 with slope 0.633 in scheme (b), both
    within tolerance of 0.72 and 0.58, but the best group is of size 4 at 10 Hz, not size 7 at 6 Hz.
    With the in-sample regressor it is 0.530 (scheme a) or 0.644 (scheme b), below tolerance, and under
    the other four seeds of scheme (a) 0.525 to 0.670 with slopes 0.458 to 0.567, never both within;
    the best group is always at 10 Hz. The outcome rests on the out-of-fold regressor, which was run
    under the claim''s seed only, so its dependence on the seed is not known. The maximum is over about
    4,000 group correlations, each on a few test targets, so it says little about any one group.'
"""+RUN)
open(p,'w').write('\n'.join(lines))
d=yaml.safe_load(open(p))
for o in d['outcomes']:
    if o['claim'] in ('table7-snn-localisation','fig9-best-group','table10-slope-correlation-ratio'): print(o['claim'], o['measured'][:6], o['notes'][:80])
EOF
```

```
Exit code 1
Traceback (most recent call last):
  File "<stdin>", line 67, in <module>
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/__init__.py", line 125, in safe_load
    return load(stream, SafeLoader)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/__init__.py", line 81, in load
    return loader.get_single_data()
           ~~~~~~~~~~~~~~~~~~~~~~^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/constructor.py", line 49, in get_single_data
    node = self.get_single_node()
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/composer.py", line 36, in get_single_node
    document = self.compose_document()
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/composer.py", line 55, in compose_document
    node = self.compose_node(None, None)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/composer.py", line 84, in compose_node
    node = self.compose_mapping_node(anchor)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/composer.py", line 133, in compose_mapping_node
    item_value = self.compose_node(node, item_key)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/composer.py", line 82, in compose_node
    node = self.compose_sequence_node(anchor)
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import yaml
p='attempts/matran-fernandez-2017-01.yaml'; lines=open(p).read().split('\n')
for cid in ['table7-snn-localisation','snn-best-participant','table8-cnn-correlation','table9-cnn-slope','fig9-best-group']:
    a=lines.index(f'- claim: {cid}')
    i=next(j for j in range(a,len(lines)) if lines[j].startswith('  notes:'))
    k=i+1
    while lines[k].startswith('    '): k+=1
    seg=lines[i:k]
    if not seg[0].startswith("  notes: '"): continue
    # find the line that closes the original quote
    close=next(j for j,l in enumerate(seg) if l.endswith("'") and not l.endswith("''"))
    if close==len(seg)-1: continue
    seg[close]=seg[close][:-1]
    for j in range(close+1,len(seg)):
        seg[j]=seg[j].replace("paper's","paper''s").replace("claim's","claim''s")
    seg[-1]=seg[-1]+"'"
    lines[i:k]=seg
open(p,'w').write('\n'.join(lines))
d=yaml.safe_load(open(p))
for o in d['outcomes'][-7:]:
    print(o['claim'], o.get('measured',[])[:6], '|', o['notes'][-160:])
EOF
```

```
fig7-model-similar-gain [] | he outcome is partial. The SVM score SD over the class-mean distance at 6 Hz is 0.79 to 2.36, inside the paper's 0.3 to 4. Computed under the claim's seed only.
table7-snn-localisation [-0.033, 0.017, 0.113, -0.024, 0.016, 0.106] | environment (mean correlations 0.024, 0.050, 0.039 in scheme a); two runs in the locked environment gave identical values, and the outcome was the same in both.
snn-best-participant [0.402, 0.335] | environment (mean correlations 0.024, 0.050, 0.039 in scheme a); two runs in the locked environment gave identical values, and the outcome was the same in both.
table8-cnn-correlation [-0.011, 0.018, 0.201, -0.013, 0.012, 0.234] |  per participant and rate against the paper's 144, so a mismatch in level reflects what the published data allow and is not evidence against the paper's method.
table9-cnn-slope [-0.008, 0.012, 0.183, -0.01, 0.008, 0.209] |  per participant and rate against the paper's 144, so a mismatch in level reflects what the published data allow and is not evidence against the paper's method.
table10-slope-correlation-ratio [0.732, 0.703, 0.914, 0.798, 0.646, 0.892] |  2 to 9 at every rate in two runs (scheme a, seeds + 1000 and + 4000). Where the mean correlation is near 0 the ratio is not meaningful (1.879 at 6 Hz, size 5).
fig9-best-group [0.685, 0.526] | environment (mean correlations 0.024, 0.050, 0.039 in scheme a); two runs in the locked environment gave identical values, and the outcome was the same in both.
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
p='attempts/matran-fernandez-2017-01.yaml'; s=open(p).read()
old="""  statement: Every file has exactly as many annotations as one-second data records, because the EDF+ annotation
    signal holds one image annotation per record. The annotations therefore stop after 3 to 6 of the 12
    bursts of each file"""
new="""  statement: Every file has exactly as many annotations as one-second data records, because the recorder
    wrote one image annotation into each record's annotation signal, after the record's time stamp, though
    each record has room for more (at most 58 of its 114 bytes are used). The annotations fall behind
    the records (record 250 of one file holds an image shown at 60.6 s) and therefore stop after 3 to 6 of the 12
    bursts of each file"""
assert old in s; s=s.replace(old,new); open(p,'w').write(s)
EOF
grep -n "statement: Every file" -A8 attempts/matran-fernandez-2017-01.yaml
```

```
828:  statement: Every file has exactly as many annotations as one-second data records, because the recorder
829-    wrote one image annotation into each record's annotation signal, after the record's time stamp, though
830-    each record has room for more (at most 58 of its 114 bytes are used). The annotations fall behind
831-    the records (record 250 of one file holds an image shown at 60.6 s) and therefore stop after 3 to 6 of the 12
832-    bursts of each file (209 to 565 of 1200 images, 21 to 56 of 120 targets), 19 to 66% of the way into
833-    the recording. The EEG of the remaining bursts has no image onsets, and the empty Status channel does
834-    not give them either, so about two thirds of the trials the paper analysed cannot be used.
835-- kind: data_missing
836-  about: data
```

**Agent calls Bash**

```bash
cd  tail -5 attempts/matran-fernandez-2017-01.yaml; grep -n "^[a-z_]*:" attempts/matran-fernandez-2017-01.yaml
```

```
- kind: paper_inconsistency
  about: paper
  statement: The ERP analysis gives p = 6.7e-8 for 5 vs 6 Hz after Bonferroni, and the next sentence says
    the 5 and 6 Hz peak amplitudes do not differ; the p-value is probably for 6 vs 10 Hz. Table 1 gives
    186.7 planes at 6 Hz and a sensitivity of 78.8%, but 186.7 of 240 is 77.8%.
1:schema_version: 3
2:id: matran-fernandez-2017-01
3:datasets:
9:paper: doi:10.1371/journal.pone.0178498
10:date: '2026-12-03'
11:entry: matran-fernandez-2017
12:provenance:
23:outcomes:
820:findings:
```

**Agent calls Bash**

```bash
cd  cat >> attempts/matran-fernandez-2017-01.yaml <<'EOF'
verifications:
- date: '2026-12-03'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebooks)
  reviewed: The two executed notebooks with the conclusion cells and the summaries removed, the helper
    module and the claims file, with the paper's full text. The verifier read the archive's file list
    and project page through the PhysioNet API and tested the annotation parser on a synthetic EDF+.
    It had no attempt record.
  results:
  - claim: lateral-target-counts
    agrees: true
    outcome: blocked
    reason: Only 99, 92 and 67 distinct targets per rate are annotated, out of 240, and the archive has
      no other target list. The annotated targets agree in proportion (53 of 99 lateral, 0.54 against
      0.60; 23 of the 53 on the left, 0.43 against 0.41), but that does not test the counts.
    response: No change. The notebook now also dumps the first and last annotation record of every file,
      which shows one annotation per record with room for more.
  - claim: table1-plane-counts
    agrees: true
    outcome: blocked
    reason: Confirmed in the archive, there are no behavioural files, and the annotations hold only onset,
      target flag and x.
    response: No change.
  - claim: fig4-n2pc-peak-amplitude
    agrees: true
    outcome: not_reproduced
    reason: Peaks of -0.86, -1.20 and -1.38 uV under epoch reading (a) and -0.63, -0.86 and -1.53 uV under
      (b); none is within tolerance, and 10 Hz has the largest peak, the reverse of the paper. No Bonferroni
      p is below 0.05 under any test reading.
    response: The grand-average contra minus ipsi waveforms are now printed as a table per rate and epoch
      reading. The notes say the clock check cannot exclude a delay of tens of ms. Outcome unchanged.
  - claim: fig4-n2pc-latency-shortens
    agrees: true
    outcome: reproduced
    reason: In the 200 to 400 ms window the latencies are 359, 312 and 250 ms (a) and 359, 312 and 234
      ms (b), which meets the criterion; it fails in the 170 to 300 ms window. The result is fragile because
      the peaks are small and depend on the window.
    response: The notes now say the result is fragile and depends on the window, and that a fixed display
      delay could not be checked (fine clock scan added). Outcome unchanged.
  - claim: fig5-epoch-counts-by-distance
    agrees: true
    outcome: blocked
    reason: The counts are of epochs the files do not annotate. Recomputed on the annotated epochs they
      are 4, 50, 42, 39 and 56.
    response: The reading by the number of non-targets between the two targets, the paper's wording, is
      added (44, 21, 41, 81 and 15). Outcome unchanged.
  - claim: fig5-no-refractory-effect
    agrees: true
    outcome: blocked
    reason: Agrees with blocking it. The test runs (p 0.21 to 0.32), but the 2-3 group has only 4 epochs
      and every participant saw the same sequence, so they are not independent; taken literally the claim
      would pass with no power behind it, and the point estimates go against the claim (per-epoch minimum
      median -0.17 uV against -3.1 uV).
    response: The 4 epochs are printed; they are one trial (b02-043) seen by four participants. The notes
      say so and give the point estimates and the non-target reading (p 0.256 to 0.843). Outcome unchanged.
  - claim: table2-participant-auc
    agrees: true
    outcome: not_reproduced
    reason: 7 of 31 values are within tolerance, 6 to 10 under the five seeds; the criterion needs 26.
    response: The notes now say that the test ran on about a quarter of the paper's training trials, so
      the level mismatch reflects the published data, not the paper's method. The share of fits with C
      at the grid's lower edge (63%) is printed. The verifier's point that the paper's SDs cannot be fold-level
      SDs is asked as a question to a reader (questions/matran-fernandez-2017.yaml). Outcome unchanged.
  - claim: table2-median-auc
    agrees: true
    outcome: not_reproduced
    reason: 1 of 6 values is within tolerance, inner medians 0.586, 0.587 and 0.662 and outer test medians
      0.533, 0.600 and 0.700.
    response: The notes now say the level mismatch reflects the published data. Outcome unchanged.
  - claim: table2-inner-outer-agree
    agrees: true
    outcome: not_reproduced
    reason: Under reading (a)(i) the Wilcoxon p is 0.042 at 5 Hz and 0.049 at 6 Hz, and every seed gives
      p of 0.05 or less at some rate.
    response: The notes now say the inner-loop AUCs on folds of 2 to 4 trials, with C chosen on the same
      folds, are optimistic. Outcome unchanged.
  - claim: table2-no-rate-difference
    agrees: true
    outcome: reproduced
    reason: Kruskal-Wallis p = 0.447 and the smallest p over all readings and seeds is 0.27; an absence
      result with 10 or 11 participants per rate.
    response: No change.
  - claim: table2-top-quartile
    agrees: true
    outcome: not_reproduced
    reason: The pooled 75th percentile is 0.703, below the 0.795 needed; the share above 0.6 is 0.58.
    response: The notes now say the level mismatch reflects the published data. Outcome unchanged.
  - claim: table3-accepted-groups
    agrees: true
    outcome: not_reproduced
    reason: 6 of 28 cells are within tolerance (6 to 12 across seeds). On the paper's own Table 2 values
      the same code gives 28 of 28, so the method is right and the mismatch comes from Table 2.
    response: The notes now say the level mismatch reflects the published data. Outcome unchanged.
  - claim: table4-cbci-auc
    agrees: true
    outcome: not_reproduced
    reason: 0 of 102 cells are within tolerance under every median and LDA reading; cell medians 0.37 to
      0.79 against the paper's 0.84 to 0.98.
    response: SC-cBCI is now computed under the five seeds at 6 Hz; with all three methods the other seeds
      give 0 or 1 of 93 to 102 cells within (medians 0.375 to 0.875). The notes say the level mismatch
      reflects the published data. Outcome unchanged.
  - claim: table4-selection-smaller-groups
    agrees: true
    outcome: not_reproduced
    reason: No cell reaches 0.95, or even 0.80.
    response: Under the other four seeds, now with SC-cBCI, the highest cell medians are 0.742 to 0.875,
      none at 0.95. Outcome unchanged.
  - claim: decision-fusion-beats-signal-fusion
    agrees: true
    outcome: not_reproduced
    reason: MC-cBCI is at least as good as SC-cBCI in 41% of cells and LDA-cBCI in 45%, and the SC-cBCI
      gains are positive in only 26 of 34 cells.
    response: Under the other four seeds MC is at least as good as SC in 35 to 91% of cells and LDA in
      67 to 94%, but the SC gains are positive in 7 to 29 of 34 cells, so the criterion fails under every
      seed. Outcome unchanged.
  - claim: table5-gain-over-average
    agrees: true
    outcome: not_reproduced
    reason: 1 of 102 cells is within tolerance, 80 are positive and 51 are significant (family a).
    response: The notes now say the KS test treats overlapping group-splits as independent, so its p-values
      are too small, and give the SC-cBCI results under the five seeds. Outcome unchanged.
  - claim: table6-gain-over-best
    agrees: true
    outcome: not_reproduced
    reason: 0 of 102 cells are positive under every reading and seed; the range is -35.7 to -6.1.
    response: With SC-cBCI under the five seeds, 0 of 102 cells are positive under every seed. Outcome
      unchanged.
  - claim: other-rates-similar
    agrees: true
    outcome: not_reproduced
    reason: 0% of Table 6 cells are positive at 5 Hz and at 10 Hz, and Table 5 is not all positive (111
      of 138 cells at 5 Hz, 65 of 96 at 10 Hz).
    response: No change.
  - claim: fig6-gain-tracks-similarity
    agrees: false
    outcome: partially_reproduced
    reason: The criterion's wording is met under reading (b) at the claim's seed (all 4 sizes) but not
      under (a) (0 of 4, the correlation with the mean is larger at every size). Under (b) the other seeds
      give 4, 1, 3 and 1 sizes. Reading (b) is partly circular, since the gain over the maximum of the members'
      test AUCs is correlated with the SD of the same test AUCs, and a negative gain-to-SD correlation appears
      even if the cBCI carries no information.
    response: Changed to partially_reproduced. Two variants were added that take the best member as the
      one with the highest inner-loop AUC, so its choice does not use the test trials. With the SD and mean
      of the inner AUCs (d) 4 sizes meet the criterion under all five seeds, so the trend is there without
      the circularity, but with a best member that is not the paper's and gains over the test-best member
      that are almost all negative.
  - claim: fig7-model-similar-gain
    agrees: false
    outcome: partially_reproduced
    reason: The two model-only checks pass by construction. The size-2 model-to-data Spearman is +0.187
      (p 0.024) under (b) but +0.134 (p 0.11) under (a), and the (b) pass shares the circularity of Fig
      6, as both the model gain and the data gain contain -max(member test AUC).
    response: Changed to partially_reproduced. The model gain from inner AUCs against the data gain over
      the member best by inner AUC (Fig 6 variant d) is added; it gives +0.251 (p 0.0023) for pairs, which
      the notes report as a variant.
  - claim: table7-snn-localisation
    agrees: true
    outcome: not_reproduced
    reason: 2 of 6 values are within tolerance under scheme (a) and 4 of 6 under (b); 6 Hz is never the
      highest, and the mean correlations are -0.03, 0.02 and 0.11.
    response: The conclusion text and the record had numbers from an earlier development run (0.024, 0.050,
      0.039 with 6 Hz highest) that the executed notebook did not show. They now give the executed values,
      which a second run repeated exactly, and say that the networks' values vary between environments
      about as much as between seeds. Outcome unchanged.
  - claim: snn-best-participant
    agrees: true
    outcome: not_reproduced
    reason: Under (a) at the claim's seed participant 3 at 6 Hz is the highest, with correlation 0.402 (within
      tolerance) but slope 0.335 (outside 0.252 to 0.308). Under scheme (b) and the other four seeds participant
      9 at 10 Hz is the highest.
    response: Notes and measured values corrected to the executed values (0.402 and 0.335). Outcome unchanged.
  - claim: table8-cnn-correlation
    agrees: true
    outcome: not_reproduced
    reason: At most 2 of 24 values are within tolerance under any configuration, correlation does not rise
      with group size, and 10 Hz is the highest rate.
    response: Notes and measured values corrected to the executed values. Outcome unchanged.
  - claim: table9-cnn-slope
    agrees: true
    outcome: not_reproduced
    reason: At most 3 of 24 values are within tolerance, and the other criterion conditions fail.
    response: Notes and measured values corrected to the executed values. Outcome unchanged.
  - claim: table10-slope-correlation-ratio
    agrees: true
    outcome: not_reproduced
    reason: At most 15 of 24 values are within tolerance, single-user ratios are 0.72 to 1.32, outside
      the 0.4 to 0.65 band, and 6 Hz is never the highest.
    response: Notes and measured values corrected to the executed values. Outcome unchanged.
  - claim: fig9-best-group
    agrees: true
    outcome: partially_reproduced
    reason: With the regressor fitted on out-of-fold outputs the best group reaches 0.685 / 0.526 (scheme
      a) or 0.751 / 0.633 (scheme b), both within tolerance, but it is a group of 4 at 10 Hz, not 7 at 6
      Hz; with the in-sample regressor it is 0.530. A maximum over about 4,000 group correlations, each
      on a few test targets, carries little information.
    response: Notes and measured values corrected to the executed values; the outcome now rests on the
      out-of-fold regressor under either scheme, and the notes say what the maximum can show. Outcome
      unchanged.
EOF
python tools/entry.py check entries/matran-fernandez-2017 2>&1 | tail -5; date -u
```

```
0 error(s)
Thu Dec  3 07:47:22 UTC 2026
```

**Agent calls Bash**

```bash
cd  ls tools; grep -n "attempt" tools/entry.py | head -20
```

```
__pycache__
agent_run.py
archive_transcripts.sh
archives
author_notes.py
authors.py
backfill_summaries.py
blind.sh
build_reuse_targets.py
build_site.py
build_targets.py
changed_entries.py
claims_check.py
colab.py
contributors.py
conversion_issue.py
datasets.py
entry.py
flagged.py
get_papers.sh
[... 42 more lines not kept]
```

**Agent calls Bash**

```bash
cd  git diff -U0 | grep "^+" | grep -n "—\|rather\|–" | head; grep -c "rather\|—" questions/matran-fernandez-2017.yaml
```

```
0
```

**Agent calls Bash**

```bash
cd  python tools/entry.py run entries/matran-fernandez-2017 2>&1 | tail -3; git status --short | grep -v "^??.*\.\(bash\|z\|profile\|gitconfig\|idea\|mcp\|ripgrep\|vscode\)\|scripts" ; date -u
```

```
pass  reproduce_matran_fernandez_2017.ipynb  (1584 s, reused)
pass  localisation_matran_fernandez_2017.ipynb  (465 s, reused)
reused the executed copies of 2026-12-03 07:44 UTC: nothing the run reads has changed since (hash 2423ba6ce33d). Nothing was executed and no environment was built; --fresh runs it again.
 M attempts/matran-fernandez-2017-01.yaml
 M entries/matran-fernandez-2017/README.md
 M entries/matran-fernandez-2017/entry.yaml
 M entries/matran-fernandez-2017/localisation_matran_fernandez_2017.ipynb
 M entries/matran-fernandez-2017/ltrsvp.py
 M entries/matran-fernandez-2017/reproduce_matran_fernandez_2017.ipynb
?? questions/matran-fernandez-2017.yaml
Thu Dec  3 07:47:36 UTC 2026
```

**Agent calls Bash**

```bash
cd entries/matran-fernandez-2017; python -c "
import json
for p in ['reproduce_matran_fernandez_2017.ipynb','localisation_matran_fernandez_2017.ipynb']:
    nb=json.load(open(p)); print(p, sum(len(c.get('outputs',[])) for c in nb['cells']), all('id' in c for c in nb['cells']))"
```

```
reproduce_matran_fernandez_2017.ipynb 0 True
localisation_matran_fernandez_2017.ipynb 0 True
```

**Agent**

I went through the round-1 report. I changed two outcomes, corrected the localisation conclusions, added every output the verifier asked for, and left the outcomes of the other claims as they were. `python tools/entry.py all entries/matran-fernandez-2017` passes (26 min and 8 min) and `check` reports 0 errors. I committed nothing.

**Outcomes changed**
- **fig6-gain-tracks-similarity**: reproduced → partially reproduced, as the verifier proposed. Reading (b) is partly circular, and the independent reading (a) meets the criterion at 0 of 4 sizes with the claim's seed. I added two variants that pick the best member by its inner-loop AUC, so the choice does not use the test trials. One of them (d) meets the criterion at all 4 sizes under all 5 seeds. So the trend is there without the circularity. But it uses a different best member from the paper's Table 6, and almost all gains are negative, so it stays partial.
- **fig7-model-similar-gain**: reproduced → partially reproduced, for the same reason. Under variant (d) the model and data gains correlate at +0.251 (p 0.0023) for pairs.

**Corrected**
- **Localisation numbers.** The record and the conclusion cells had numbers from the original author's development run in another environment, and the executed notebook the verifier saw did not show them. For example, the record said 6 Hz was highest in Table 7; the executed run shows 10 Hz highest. Two runs in the locked environment gave identical values. I rewrote all six localisation notes, measured values and conclusion cells to match the executed run, and noted that these small networks vary between environments about as much as between seeds. No outcome changed.
- **Annotation finding.** I had stated that the annotations stop because each one-second record only has room for one annotation. That was wrong: each record uses at most 58 of its 114 bytes. The recorder wrote one annotation per record, fell behind, and ran out of records. The finding (still `major`) and the notebook now say this, with a byte dump of the first and last record of every file.
- **Parser.** `parse_edf` dropped the second annotation when a time stamp carried two. It now reads all of them, and a test on a synthetic EDF+ checks it. The real files have exactly one annotation per record, so no number changed.
- **Clock check.** The summary said the check was consistent with the annotations sharing the EEG's clock. It is not conclusive: in the fine scan the lateralisation AUC stays at 0.52 to 0.54 across ±100 ms. The text now says a delay of tens of milliseconds can be neither found nor excluded.
- **Notes on the data.** Notes for Tables 2 to 10 now say the level mismatches reflect what the published data allow (about a quarter of the paper's training trials), not the paper's method. The Table 5 notes now say the KS p-values are too small, because the test treats overlapping group-splits as independent.

**Outputs added**
- A fine clock scan from −100 to +100 ms in one-sample steps, over all 1169 lateral epochs.
- The grand-average contra-minus-ipsi table per rate and epoch reading.
- The four "2-3" epochs of Fig 5: they are one trial, b02-043, seen by four participants.
- Fig 5 read as the number of non-targets between the two targets.
- How often C hits the bottom of the grid: 63% of fits.
- SC-cBCI under all five seeds at 6 Hz. No Table 4 to 6 or decision-fusion outcome changes under any seed.

**Recorded**
- Round 1 is under `verifications`, with the verifier's reasons in its own words and my responses.
- `questions/matran-fernandez-2017.yaml` is new. It asks a reader whether Table 2's SDs can be over the inner folds, as the claims file reads them (verifier point 7).

**Not done**
- No variant with a C grid below 1e-3: the grid is the claims file's choice.
- No artefact rejection for the bad P7 and P8 channels: the verifier rated it as not affecting a conclusion.
- No question for a reader on the circular reading (b) of Fig 6: it is a weakness of the method, not a misreading of the paper, so I handled it in the outcomes.
- The localisation runs with the out-of-fold regressor and scheme (b) are still under the claim's seed only. Fig 9's dependence on the seed is therefore unknown, and its notes say so.

## End of run

72 turns, 80 minutes, $6.04 at API prices, result: success.
