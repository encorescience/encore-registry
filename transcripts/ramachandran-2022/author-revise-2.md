# ramachandran-2022 · author-revise-2 · run 48472942344

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/ramachandran-2022/verifier-2-report.md; ls entries/ramachandran-2022 transcripts/ramachandran-2022 questions/ 2>/dev/null | head -50
```

```
Thu Dec 10 04:39:00 UTC 2026
**Round 2 verifier report: ramachandran-2022-02 (DANDI:000173 version 0.220927.0404)**

The claims file has 23 claims and the attempt record has 23 outcomes: 8 reproduced, 4 partially reproduced, 4 not reproduced and 7 blocked.

**1. Outcomes and assumptions**

| claim | agree? | comment |
|---|---|---|
| fig3a-psth-shape | yes | The lowest bin after the burst is 2.7 to 3.4 baseline SDs above baseline (cell 21). The assumption is stated. |
| fig3b-ultrasound-increase-vs-sham | yes | 5 of 5 SRFs hold under both B1 and B2 (cell 26). The pooled-units assumption is stated, and the session-level p values (0.11 to 0.50, cell 24) are disclosed. |
| fig3b-sham-no-increase | yes | Cell 29. |
| fig3b-10hz-highest | yes | Cell 32. |
| fig3b-75hz-least | yes | Cell 35. |
| 7 blocked claims | yes | Cells 4, 7 and 10. |
| fig3c-increase-duration | yes | It holds in the variant without short post blocks too (E1 median 15 min, cell 38). One weakness in the claims file's criterion, reported and not corrected: the median is taken over all sessions with an elevated first bin, so it mixes the "generally" and "occasionally" groups. Under E1, 9 of 21 sessions last 5 min and 9 last to the end, so only 3 actually fall in 10 to 20 min, and the median over the sessions that end is 5 min (cell 38). "Occasionally" sits poorly with 9 of 21. |
| fig4a-correlation-vs-sham | yes, but fragile | Under the main selection the outcome is not_reproduced (cell 43). The 10 Hz difference that decides it comes from BH256_10sham, which the record does not flag. That session fails G2 (ratio 1.46, cell 14), has a single 10-min baseline bin (cell 17) and an 18.2-min post block (cell 38). Under G2 the outcome would be partial (cell 19). So the outcome rests on choosing G1 over G2 as well as on the length rule. |
| fig4a-100hz-highest | yes | Cell 46. |
| fig4a-50hz-lowest | yes | Cell 49. |
| fig4a-direction-by-srf | yes | Cell 52. |
[... 97 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "" docs/protocol.md | sed -n '1,40p'; grep -n "^#" docs/protocol.md
```

```
1:# Protocol for an attempt
2:
3:Version: `pilot-20`. Record this version in the attempt's provenance.
4:
5:This is what agents, or people, do to attempt a target and deposit the
6:result. A target is a dataset in a public archive and a paper it names. How
7:each archive's datasets are named, versioned and read is in
8:[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
9:([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
10:
11:An attempt has three roles, each a separate run with a separate context:
12:
13:- The **reader** reads the paper and writes the claims file: every finding,
14:  and how each is to be tested, taken from the paper. A second reader checks
15:  it against the paper. Readers never see the dataset's data.
16:- The **author** tests the claims on the dataset. It reads the paper to
17:  understand the claims, but the claims file binds it: it cannot change a
18:  claim's statement, expected values or criterion. A method detail the file
19:  lacks it takes from the paper, citing the passage, and it asks a reader
20:  only when it believes the file misreads the paper.
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 199,215p docs/protocol.md; sed -n 483,680p docs/protocol.md; sed -n 795,830p docs/protocol.md
```

````
## Author

The workflow puts the paper under `paper/`, as for the reader. Read it to
understand the claims, their data and their figures. The claims file still
decides what is tested: do not change a claim's statement, expected values or
criterion. A method detail the claims file lacks is taken from the paper
(step 6).

**Time.** An author run is stopped five hours after it starts, and whatever
is not recorded by then is lost. The prompt says when the run started and the
time by which to finish. Check the clock (`date -u`) between steps. When that
time comes, stop analysing and finish: record each claim not yet tested as
blocked, `too_large` where the computation is what stopped it, saying how far
it got, then write the attempt record and run the entry's checks. A record
with some claims blocked for time is worth more than a run that is cut off.

### 1. Establish what can be tested
### 4. Lock, check and run

```bash
[... 220 more lines not kept]
````

**Agent calls Bash**

```bash
ls attempts | grep ramach; ls executed/ramachandran-2022 2>/dev/null; wc -l attempts/ramachandran-2022-02.yaml; cat entries/ramachandran-2022/entry.yaml; wc -l entries/ramachandran-2022/*
```

```
ramachandran-2022-02.yaml
ramachandran-2025-01.yaml
reproduce_ramachandran_2022.ipynb
result.json
727 attempts/ramachandran-2022-02.yaml
schema_version: 1
name: ramachandran-2022
type: reproduction
title: Ultrasound neuromodulation and neuronal correlation in rat S1 (Ramachandran et al. 2022)
description: Tests the findings of Ramachandran, Niu, Yu and He (2022) on dandiset 000173, which holds
  spike times of S1HL units in 30 anaesthetised rats before and after transcranial focused ultrasound
  at five sonication repetition frequencies and sham. The files hold spike times only, so the
  session layout, the end of ultrasound and the peripheral stimulus times are recovered from the
  spikes. It compares the change in elicited spikes and in pairwise STTC across conditions. The
  control sessions and unit depths are not in the dandiset.
license: Apache-2.0
python: "3.13"
notebooks:
- path: reproduce_ramachandran_2022.ipynb
  title: Reproducing Ramachandran et al. (2022) from dandiset 000173
[... 15 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/ramachandran-2022-02.yaml"
}
```

```
1	schema_version: 3
2	id: ramachandran-2022-02
3	datasets:
4	- archive: dandi
5	  id: '000173'
6	  version: 0.220927.0404
7	  doi: 10.48324/dandi.000173/0.220927.0404
8	  relation: primary
9	paper: doi:10.1088/1741-2552/ac889f
10	date: '2026-12-10'
11	entry: ramachandran-2022
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-5
19	    protocol: pilot-20
20	  runner:
[... 708 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/ramachandran-2022/README.md"
}
```

```
1	# Ramachandran et al. (2022) on dandiset 000173
2	
3	Tests the findings of Ramachandran, Niu, Yu and He (2022), "Transcranial ultrasound neuromodulation induces neuronal correlation change in the rat somatosensory cortex" (doi:10.1088/1741-2552/ac889f), on DANDI:000173 at version 0.220927.0404, against the claims in `claims/ramachandran-2022.yaml`.
4	
5	- `reproduce_ramachandran_2022.ipynb` streams the 118 NWB files, finds the 59 distinct recordings, recovers each file's session layout and the stimulus times from the spikes, and tests each claim.
6	- `tfus.py` holds the loading, the layout recovery, the elicited-spike measure, the STTC and the group tests, with the source of each parameter.
7	
8	The files hold spike times only. Each holds an ultrasound session followed by the rat's sham session, which is also in the rat's other files. The 30 min before and the 60 min after ultrasound were recorded as separate blocks and joined, and the join is found from the change of phase of the 5 s stimulus train. Every tested outcome rests on that recovery.
9	
10	Checks made in the notebook: the two published versions list the same assets; spike times are whole samples at 24414.0625 Hz and sorted within each unit; the population response around the recovered stimulus times is far above that half a period later (median 19.8 against 3.0 spikes per trial); the join separates two stimulus trains (96 and 99 of 99 sessions); the fitted stimulus period is 5 s within 0.2 ms. Sessions that fail this lock check (5 of 99; 4 that would otherwise be analysed) are left out, and the group claims are also shown without the check, with a stricter one, and with every session length.
11	
12	Outcomes: 8 reproduced, 4 partially reproduced, 4 not reproduced, 7 blocked (no control sessions and no unit depth in the dataset). A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.
13
```

**Agent**

Reviewing the notebook cells the verifier named.

**Agent calls Bash**

```bash
cd entries/ramachandran-2022; python -c "
import json
nb=json.load(open('reproduce_ramachandran_2022.ipynb'))
for i,c in enumerate(nb['cells']):
    print(i, c['cell_type'], c.get('metadata',{}).get('tags'), len(''.join(c['source'])), repr(''.join(c['source'])[:100]))
"
```

```
0 markdown None 2830 '# Reproducing Ramachandran, Niu, Yu & He (2022) from dandiset 000173\n\n**Paper.** S. Ramachandran, X.'
1 code None 777 'import collections, time, resource, warnings\nimport numpy as np\nimport pandas as pd\nimport requests\n'
2 code ['version-compare'] 729 '# The two published versions list the same assets (paths and sizes).\ndef asset_table(v):\n    url, ro'
3 markdown None 108 '## Data check\n\nWhat every file holds, the counts by subject and condition, and the units of the spik'
4 code ['sanity'] 1574 'f0 = files[0]\nprint("units table columns:", f0["unit_columns"], "| groups:", f0["groups"], "| electr'
5 markdown None 101 '### Findings about the files\n\nEach problem below has a cell of its own that loads only what it needs'
6 code ['finding-duplicate-assets'] 514 '# Every recording is deposited two or three times under different asset paths, with identical spike '
7 code ['finding-no-timing-or-depth'] 470 '# The files hold no stimulus times, no ultrasound times, no electrode table and no trial or epoch ta'
8 code ['finding-sham-shared'] 632 '# The same sham recording is in every file of an animal, sorted separately: spikes fall on exactly t'
9 code ['finding-path-dates'] 586 "# The asset paths carry a session date that is not the file's session_start_time: one of the two cop"
10 code ['finding-condition-counts'] 595 "# The dataset's condition counts differ from the paper's, and it holds no control session.\nlab = col"
11 markdown None 1148 "## Session layout and stimulus times\n\nThe paper's protocol (Methods, Setup and Experimental Design):"
12 code None 2176 'by_subject = collections.defaultdict(list)\nfor r in recs:\n    by_subject[r["subject"]].append(r)\nlay'
13 markdown None 1275 '### Clock check\n\nThe stimulus times are recovered from the spikes, so the check is that they mark a '
14 code None 2716 'def phase_counts(t, t0, t1, phase, w=0.05):\n    k0, k1 = int(t0 // 5), int(t1 // 5)\n    c = 0\n    fo'
15 markdown None 728 '### Pe
[... 59 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python -c "
import json
nb=json.load(open('executed/ramachandran-2022/reproduce_ramachandran_2022.ipynb'))
for i in [0,4,6,8,9,10,11,12]:
    c=nb['cells'][i]
    print('=====',i); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain','')
        print('--- OUT'); print(''.join(t)[:4000])
"
```

```
===== 0
# Reproducing Ramachandran, Niu, Yu & He (2022) from dandiset 000173

**Paper.** S. Ramachandran, X. Niu, K. Yu, B. He, "Transcranial ultrasound neuromodulation induces neuronal correlation change in the rat somatosensory cortex", *Journal of Neural Engineering* 19 (2022), doi:10.1088/1741-2552/ac889f.

**Text read.** The claims file (`claims/ramachandran-2022.yaml`) was written from the author manuscript served by PubMed Central (PMC9514023): main text, Methods, figure legends; no supplement. The paper links no code.

**Dataset.** DANDI:000173, "Neural Spiking Data in Primary Somatosensory Cortex before and after Transcranial Focused Ultrasound Stimulation in Rats", pinned at version **0.220927.0404** (doi:10.48324/dandi.000173/0.220927.0404). The paper cites no version (its Data availability statement says only that the data will be made public). The archive has two published versions, 0.220820.1811 and 0.220927.0404; their asset lists have the same 118 paths and sizes (checked in the cell `version-compare` below), so the most recent published version is pinned, as docs/protocol.md asks when the paper cites none.

**What the files hold.** Each NWB file holds only a units table of spike times. There are no stimulus times, no ultrasound times, no electrode positions and no condition labels other than the file identifier (`BH249_100sham`). This notebook recovers the session layout and the stimulus times from the spikes (see the helper `tfus.py` and the sections below); every result rests on that recovery, which is stated as an assumption.

| claim | tested here | reason if blocked |
|---|---|---|
| fig3a-psth-shape | yes | |
| fig3b-ultrasound-increase-vs-sham | yes | |
| fig3b-sham-no-increase | yes | |
| fig3b-10hz-highest | yes | |
| fig3b-75hz-least | yes | |
| fig3b-control | no | no control sessions in the dataset (data_missing) |
| control-vs-sham-firing | no | no control sessions (data_missing) |
[... 207 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/show.py <<'EOF'
import json,sys
nb=json.load(open('executed/ramachandran-2022/reproduce_ramachandran_2022.ipynb'))
for i in map(int,sys.argv[1:]):
    c=nb['cells'][i]
    print('=====',i); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain','')
        print('--- OUT'); print(''.join(t)[:6000])
EOF
python $TMPDIR/show.py 12 | sed -n '/OUT/,$p' | tail -60
```

```
--- OUT
       identifier  T_min  shared_from_min  shared_frac  chance  us_end_min  sham_start_min  sham_us_end_min                                                                                                                                                                      joins_min
0   BH243_100sham  177.4            123.0        0.022  0.0003        33.3           122.6            152.8                                                                                                                                        [33.3, 33.3, 33.3, 122.6, 152.8, 172.9]
1    BH243_50sham  177.4             97.0        0.023  0.0002        30.4            97.3            127.5                                                                                                                                                            [30.4, 97.3, 127.5]
2    BH245_50sham  183.0             92.0        0.122  0.0016        33.4            92.5            122.2                                                                                                                                         [26.5, 33.4, 33.4, 92.5, 122.2, 177.8]
3   BH245_100sham  185.0             94.0        0.144  0.0019        33.7            94.3            124.1                                                                                                                       [7.8, 24.7, 24.8, 33.7, 34.4, 94.3, 124.1, 179.6, 179.6]
4    BH246_50sham  190.6             90.0        0.083  0.0007        29.8            90.3            123.5                                                                                                                                                      [29.8, 74.9, 90.3, 123.5]
5   BH246_100sham  191.3             91.0        0.097  0.0007        30.4            91.2            124.1                                                                                                                                                [14.8, 15.9, 30.4, 91.2, 124.1]
6    BH247_
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python $TMPDIR/show.py 12 | sed -n '/OUT/,$p' | tail -45 | cut -c1-200
```

```
--- OUT
       identifier  T_min  shared_from_min  shared_frac  chance  us_end_min  sham_start_min  sham_us_end_min                                                                                             
0   BH243_100sham  177.4            123.0        0.022  0.0003        33.3           122.6            152.8                                                                                             
1    BH243_50sham  177.4             97.0        0.023  0.0002        30.4            97.3            127.5                                                                                             
2    BH245_50sham  183.0             92.0        0.122  0.0016        33.4            92.5            122.2                                                                                             
3   BH245_100sham  185.0             94.0        0.144  0.0019        33.7            94.3            124.1                                                                                             
4    BH246_50sham  190.6             90.0        0.083  0.0007        29.8            90.3            123.5                                                                                             
5   BH246_100sham  191.3             91.0        0.097  0.0007        30.4            91.2            124.1                                                                                             
6    BH247_50sham  195.3            101.0        0.104  0.0036         NaN             NaN              NaN                                                                                             
7   BH247_100sham  228.8            102.0        0.075  0.0024        30.6           102.0              NaN                                                                                             
8   BH248_100sham  193.4             90.0        0.071  0.0018        34.2            90.5            120.9                                                                            
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -i 's/\[:6000\]/[:int(__import__("os").environ.get("LIM","6000"))]/' $TMPDIR/show.py; LIM=100000 python $TMPDIR/show.py 12 | sed -n '/OUT/,$p' | cut -c1-120 | tail -50
```

```
17   BH251_50sham  166.7             92.0        0.143  0.0011        31.7            92.5            122.8             
18  BH252_100sham  158.4              NaN        0.010  0.0002        30.2            90.5            120.8             
19   BH252_50sham  150.0             91.0        0.030  0.0006        30.2            90.6            121.0             
20  BH253_100sham  197.1             93.0        0.023  0.0003        30.5            91.8            123.3             
21   BH253_10sham  195.8             94.0        0.022  0.0001        30.2            90.4            122.2             
22   BH254_10sham  183.1             92.0        0.178  0.0002        31.7            92.1            122.5             
23  BH254_100sham  182.6             91.0        0.127  0.0001        30.8            91.2            122.0             
24   BH255_75sham  155.3             90.0        0.088  0.0002        31.2            90.0            124.5             
25   BH255_10sham  155.7             91.0        0.049  0.0002        30.1            90.6            124.8             
26   BH256_75sham  136.7             91.0        0.063  0.0003        30.2            90.8            121.3             
27   BH256_10sham  184.1             91.0        0.051  0.0003        30.2            91.3            122.2             
28   BH264_75sham  150.0             90.0        0.096  0.0012        30.4            89.8              NaN             
29  BH264_125sham  150.1             91.0        0.130  0.0015        28.4            91.8              NaN             
30   BH265_75sham  149.9              NaN          NaN     NaN         NaN             NaN              NaN             
31   BH266_75sham  186.3             91.0        0.052  0.0014        30.7            91.0            121.5             
32   BH266_50sham  193.3             98.0        0.048  0.0012        30.1            97.9            127.9             
33   BH267_75sham  181.4             91.0        0.055  0.0007  
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
cd  LIM=8000 python $TMPDIR/show.py 14 15 16 17 18 19 | cut -c1-250
```

```
===== 14
def phase_counts(t, t0, t1, phase, w=0.05):
    k0, k1 = int(t0 // 5), int(t1 // 5)
    c = 0
    for k in range(k0, k1):
        s = k * 5 + phase
        c += np.searchsorted(t, s + w) - np.searchsorted(t, s - w)
    return c / max(k1 - k0, 1)
chk = []
for r in recs:
    L = layouts[r["path"]]
    t = np.sort(np.concatenate(r["units"]))
    for kind, s in L["sessions"].items():
        if s["offset"] is None:
            continue
        tr = tfus.session_trials(t, s["start"], s["end"], s["offset"], L["change_points"])
        pre = tr["pre"][tr["pre"] < s["offset"]][-120:]
        resp = np.mean([np.searchsorted(t, x + 0.5) - np.searchsorted(t, x) for x in pre])
        shifted = np.mean([np.searchsorted(t, x + 3.0) - np.searchsorted(t, x + 2.5) for x in pre])
        j = [c for c in L["change_points"] if c["t"] == s["offset"]][0]
[... 272 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import yaml
d=yaml.safe_load(open('claims/ramachandran-2022.yaml'))
print(d.keys())
for c in d['claims']:
    if c['id'] in ('fig4a-correlation-vs-sham','fig4ce-correlation-duration','fig4fh-few-neurons-drive-changes','fig3c-increase-duration','fig4a-100hz-highest'):
        print(yaml.safe_dump(c, width=150))
EOF
cat questions/ramachandran-2022.yaml 2>/dev/null; ls questions | grep ramach
```

```
dict_keys(['schema_version', 'dataset', 'paper', 'claims', 'checks'])
criterion: The range 10 to 20 min widened by 10% of each bound gives 9 to 22 min, written as 15.5 plus or minus 6.5. Per ultrasound session, the session
  mean over neurons of the elicited spikes in 5-min bins (Figure 3C legend). The paper does not say when an increase has ended. E1, the session mean is
  above the mean of the six pre-ultrasound bins plus their SD; E2, it is above the mean of the pre-ultrasound bins. The duration is the time from ultrasound
  offset to the first post-ultrasound bin that is not elevated. Reproduced when, under one reading, the median duration over the ultrasound sessions with
  an elevated first bin falls in 9 to 22 min and at least one session stays elevated to the end of the recording.
expected:
- quantity: typical duration of the increase
  tolerance: 6.5
  unit: min
  value: 15.5
id: fig3c-increase-duration
quote: Increased firing rates generally lasted for 10-20 minutes in true ultrasound conditions, although occasionally it lasted for the remainder of the
  session
source: Results, Spiking Response, paragraph 1; Figure 3C
statement: The increase in response after ultrasound generally lasts 10 to 20 minutes, and occasionally for the rest of the session.

criterion: The header's correlation and group tests on pair STTC changes. Reproduced when, under one reading, 50, 75, 100 and 125 Hz each differ from sham
  at corrected p < 0.05 and 10 Hz does not. Partially reproduced when three of the four differ and 10 Hz does not.
id: fig4a-correlation-vs-sham
[... 59 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls schema* tools 2>/dev/null; grep -rln "proposed:" attempts | head -5; grep -rl "verifications" schema*/ 2>/dev/null | head
```

```
schemas:
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json

tools:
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
[... 48 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
s=json.load(open('schemas/attempt.schema.json'))
def find(o,key,path=''):
    if isinstance(o,dict):
        for k,v in o.items():
            if k==key: print(path+'/'+k, json.dumps(v)[:2500]); print()
            find(v,key,path+'/'+k)
    elif isinstance(o,list):
        for i,v in enumerate(o): find(v,key,path+f'[{i}]')
find(s,'proposed'); find(s,'verifications')
EOF
```

```
/properties/outcomes/items/properties/proposed {"description": "A change of outcome found after the last verification round, held until a further round agrees with it.", "type": "object", "additionalProperties": false, "required": ["outcome", "reason"], "properties": {"outcome": {"enum": ["reproduced", "partially_reproduced", "not_reproduced", "blocked"]}, "blocked_by": {"description": "Required when outcome is blocked.", "enum": ["data_missing", "metadata_insufficient", "methods_underspecified", "data_unreadable", "dataset_missing", "too_large", "not_runnable", "other"]}, "reason": {"type": "string", "minLength": 1}}}

/properties/verifications {"type": "array", "items": {"type": "object", "additionalProperties": false, "required": ["date", "kind", "by", "results"], "properties": {"date": {"type": "string", "format": "date"}, "kind": {"enum": ["agent", "person", "paper_author"]}, "by": {"type": "string"}, "results": {"type": "array", "items": {"type": "object", "additionalProperties": false, "required": ["claim", "agrees"], "properties": {"claim": {"type": "string"}, "agrees": {"type": "boolean"}, "reason": {"description": "The verifier's reason, in its own words.", "type": "string"}, "response": {"description": "What the author changed or replied, kept apart from the verifier's reason.", "type": "string"}, "outcome": {"description": "The outcome the verifier would give.", "enum": ["reproduced", "partially_reproduced", "not_reproduced", "blocked"]}}}}, "reviewed": {"description": "What was reviewed, e.g. a commit, when the attempt changed afterwards.", "type": "string"}, "findings": {"description": "From protocol pilot-18, in round 2: what the verifier said of each finding the record rates `critical` (docs/protocol.md, the attempt record).", "type": "array", "items": {"type": "object", "additionalProperties": false, "required": ["finding", "agrees"], "properties": {"finding": {"description": "The finding's number in this record's `findings`, from 1.", "type": "inte
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd  LIM=6000 python $TMPDIR/show.py 1 2 21 22 | cut -c1-260
```

```
===== 1
import collections, time, resource, warnings
import numpy as np
import pandas as pd
import requests
import matplotlib.pyplot as plt
from scipy import stats
import tfus

warnings.filterwarnings("ignore", message="Mean of empty slice")
warnings.filterwarnings("ignore", message="Degrees of freedom <= 0")
pd.set_option("display.width", 200); pd.set_option("display.max_columns", 40); pd.set_option("display.max_rows", 200)
T0 = time.time()
print("dandiset", tfus.DANDISET, "version", tfus.VERSION)
assets = tfus.list_assets()
files = tfus.read_all(assets)          # streams every NWB file (spike times only; about 240 MB in all)
recs, copies = tfus.distinct_recordings(files)
print(len(assets), "assets;", len(recs), "distinct recordings; read in", round(time.time() - T0), "s")
--- OUT
dandiset 000173 version 0.220927.0404
[... 151 more lines not kept]
```

**Agent calls Bash**

```bash
cd  LIM=9000 python $TMPDIR/show.py 37 38 39 | cut -c1-220
```

```
===== 37
## fig3c-increase-duration

> The increase in response after ultrasound generally lasts 10 to 20 minutes, and occasionally for the rest of the session.

Per ultrasound session, the session mean over units of the elicited spikes in 5-min bins. E1: a bin is elevated when above the mean of the six pre-ultrasound bins plus their SD; E2: above their mean. Duration: from the e
===== 38
def durations(series_list, rule):
    rows = []
    for name, y in series_list:
        pre, post = y[:6], y[6:]
        miss = ~np.isfinite(post)
        post = post[:int(np.argmax(miss))] if miss.any() else post     # the series ends at the first bin outside the block
        if np.isfinite(pre).sum() < 3 or len(post) == 0:
            rows.append(dict(name=name, usable=False)); continue
        thr = np.nanmean(pre) + (np.nanstd(pre, ddof=1) if rule == "E1" else 0)
        up = post > thr
        if not up[0]:
            rows.append(dict(name=name, usable=True, first=False, bins=len(post))); continue
        k = int(np.argmin(up)) if not up.all() else len(up)
[... 78 more lines not kept]
```

**Agent calls Bash**

```bash
cd  LIM=9000 python $TMPDIR/show.py 39 43 44 46 47 | cut -c1-250
```

```
===== 39
**Result: reproduced.** Of 34 usable ultrasound sessions (of 38), 21 have an elevated first post-ultrasound bin under E1; their median duration is 10 min and 9 stay elevated to the last bin (3 of them in post blocks shorter than 55 min). Under E2, 26
===== 43
for label, g in (("main", gC), ("every sham copy", gC_all)):
    for fam_name, fam in (("B1 x21", 21), ("B2 x5", 5)):
        t = test_rows(g, [(c, "sham") for c in SRF], fam)
        t["significant"] = t.p_corr < 0.05
        print(label, fam_name); print(t[["a", "b", "n_a", "n_b", "mean_a", "mean_b", "p", "p_corr", "significant"]].to_string(index=False))
ident = {s["sid"]: s["identifier"] for s in sessions_all}
sm_sham = ps[ps.condition == "sham"].change
print("\nsession-level variant (one mean pair change per session), rank-sum against sham, uncorrected p:",
      {c: f"{stats.mannwhitneyu(ps[ps.condition == c].change, sm_sham).pvalue:.3g}" for c in SRF})
loo = []
for sid in sorted(P[P.condition == "10"].sid.unique()):
    g = dict(gC); g["10"] = P[(P.condition == "10") & (P.sid != sid)].change.to_numpy(float)
    p_ = mw(g, "10", "sham")
    loo.append(dict(left_out=ident[sid], pairs_left=int(np.isfinite(g["10"]).sum()), p=p_, B1=min(1, 21 * p_), B2=min(1, 5 * p_)))
loo = pd.DataFrame(loo)
print("10 Hz against sham leaving out one 10 Hz session at a time (pairs pooled):")
print(loo.to_string(index=False))
[... 74 more lines not kept]
```

**Agent calls Bash**

```bash
cd  LIM=12000 python $TMPDIR/show.py 60 61 62 64 65 | cut -c1-250
```

```
===== 60
## fig4ce-correlation-duration

> Correlation changes last for the rest of the session in about half of the cases and for only 10 to 20 minutes in the others.

A case is a session's group of significantly increased, or of significantly decreased, pairs (readings S1 to S3 with 10- or 5-min baseline bins), followed by the group's mean STTC in 5-min bins (10-min bins as a variant). It has ended at the first po
===== 61
def case_series(s, rd, width):
    sig = tfus.significant(s, rd[:2], rd[3:])
    p = tfus.pair_values(s)
    ser = p["sttc5"] if width == 5 else p["sttc10"]
    out = []
    for sign in (1, -1):
        sel = sig == sign
        if sel.sum():
            out.append((sign, np.nanmean(ser[sel], axis=0)))
    return out
def case_duration(sign, y, width, rule):
    npre = int(30 / width)
    pre, post = y[:npre], y[npre:]
[... 226 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import requests
API="https://api.dandiarchive.org/api"
def t(v):
    url=f"{API}/dandisets/000173/versions/{v}/assets/?page_size=400"; rows=[]
    while url:
        p=requests.get(url,timeout=60).json(); rows+= [(a["path"],a["asset_id"],a.get("blob")) for a in p["results"]]; url=p.get("next")
    return sorted(rows)
a=t("0.220820.1811"); b=t("0.220927.0404"); d=t("draft")
print(len(a),len(b),len(d))
print("same asset ids old/new:", [x[:2] for x in a]==[x[:2] for x in b], "draft:", [x[:2] for x in d]==[x[:2] for x in b])
print(a[0])
EOF
```

```
Exit code 1
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ModuleNotFoundError: No module named 'requests'
```

**Agent calls Bash**

```bash
cd  ls -a; ls .venv* 2>/dev/null | head; which python; ls ~/.cache 2>/dev/null | head; grep -n "venv\|def cmd_run\|uv " tools/entry.py | head -30
```

```
.
..
.bash_profile
.bashrc
.claude
.env
.env.development
.env.development.local
.env.local
.env.production
.env.production.local
.env.test
.env.test.local
.git
.gitconfig
.github
.gitignore
.gitmodules
.idea
.mcp.json
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls executed/ramachandran-2022/ -a; ls -d executed/*/.venv 2>/dev/null | head -3
```

```
.
..
.clean-run.json
.venv
reproduce_ramachandran_2022.ipynb
result.json
executed/ramachandran-2022/.venv
```

**Agent calls Bash**

```bash
cd  executed/ramachandran-2022/.venv/bin/python - <<'EOF'
import requests
API="https://api.dandiarchive.org/api"
def t(v):
    url=f"{API}/dandisets/000173/versions/{v}/assets/?page_size=400"; rows=[]
    while url:
        p=requests.get(url,timeout=60).json(); rows+= [(a["path"],a["asset_id"]) for a in p["results"]]; url=p.get("next")
    return sorted(rows)
a=t("0.220820.1811"); b=t("0.220927.0404"); d=t("draft")
print(len(a),len(b),len(d))
print("same asset ids old/new:", a==b, "draft:", d==b)
EOF
```

```
118 118 118
same asset ids old/new: True draft: True
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
s=json.load(open('schemas/attempt.schema.json'))
f=s['properties']['findings']['items']['properties']
print(json.dumps({k:f[k] for k in ('versions','fixed_in') if k in f})[:1500])
EOF
grep -rn -B2 -A6 "versions:" attempts/*.yaml | grep -A6 "^attempts.*- kind\|versions:" | head -20; cat questions/README.md | head -60
```

```
{"versions": {"description": "For a finding about the data: the versions of the dataset the finding was seen in, as the archive names them (0.240503.0152). Unset: the version the attempt read. Give it when the finding was seen in another version, such as the one the paper cites, and list the version the attempt read too if the finding is there as well. With several `datasets`, the versions are of the one dataset the finding names.", "type": "array", "minItems": 1, "uniqueItems": true, "items": {"type": "string", "minLength": 1}}, "fixed_in": {"description": "For a finding about the data: the first version of the dataset in which the attempt looked for the problem and it was gone. Unset: not known to be fixed. A fixed finding is kept in the record: it still matters for a paper that used the earlier version.", "type": "string", "minLength": 1}}
attempts/andreassen-2022-01.yaml-378-- kind: data_missing
attempts/andreassen-2022-01.yaml-379-  severity: major
attempts/andreassen-2022-01.yaml:380:  versions:
attempts/andreassen-2022-01.yaml-381-  - '3'
attempts/andreassen-2022-01.yaml-382-  - '4'
attempts/andreassen-2022-01.yaml-383-  notebook: reproduce_andreassen_2022.ipynb
attempts/andreassen-2022-01.yaml-384-  output: finding-missing-measures
attempts/andreassen-2022-01.yaml-385-  statement: The item holds part of the paper's data. Not deposited are the experiment-2 temperatures
attempts/andreassen-2022-01.yaml-386-    and onset temperatures (CalciumPeaksLong.csv gives frequencies against time to depolarization
--
attempts/andreassen-2022-01.yaml-391-- kind: metadata_error
attempts/andreassen-2022-01.yaml-392-  severity: minor
attempts/andreassen-2022-01.yaml:393:  versions:
attempts/andreassen-2022-01.yaml-394-  - '3'
attempts/andreassen-2022-01.yaml-395-  - '4'
attempts/andreassen-2022-01.yaml-396-  notebook: reproduce_andreassen_2022.ipynb
attempts/andreassen-2022-01.yaml-397-  output: finding-fish-ids
attempts/andreassen-2022-01.yaml-398-  statement: The Readme say
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd  head -30 questions/adams-2017.yaml; grep -n "10-20\|remainder" paper/* 2>/dev/null | head; ls paper
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  LIM=0 python $TMPDIR/show.py 22 39 44 47 62 65 72 74
```

```
===== 22
**Result: not reproduced.** The average PSTH over the 1,119 units of the main sessions shows a burst in the first 20 ms (0.16 spikes per trial in the 10-20 ms bin), a trough at 20-60 ms and a second, lower and longer wave peaking at 80-90 ms (0.025), but the trough stays above baseline: its lowest bin is 0.0052 at 50 ms with 10 ms bins, 3.2 SDs of the average's baseline bins (2.7 SDs with 5 ms bins, 3.4 with 20 ms bins), and the average is still 0.0099 above baseline at 0.5 s. So the criterion's bins at or below baseline are not there with 5, 10 or 20 ms bins. The full shape holds for 44.5%, 40.4% and 33.0% of single units (5, 10 and 20 ms bins), for the average of 28 of 60 sessions (10 ms bins), and for the 10 Hz sessions' average. In 45 of the 60 sessions the lowest bin after the burst is at or below baseline within 0.1 s of the stimulus, so single sessions do fall quiet; the criterion is judged on the average over units, where they do not line up.
===== 39
**Result: reproduced.** Of 34 usable ultrasound sessions (of 38), 21 have an elevated first post-ultrasound bin under E1; their median duration is 10 min and 9 stay elevated to the last bin (3 of them in post blocks shorter than 55 min). Under E2, 26 sessions, median 17.5 min, 13 to the last bin. Both medians fall in 9 to 22 min. Keeping only sessions whose post block is 55 min or more, the medians are 15 min (E1, 6 to the end) and 22.5 min (E2, just outside). For reference, 4 of 22 sham sessions have an elevated first bin under E1 (none to the end) and 9 of 22 under E2 (median 25 min), so E2 is not specific to ultrasound.
===== 44
**Result: not reproduced.** 50, 100 and 125 Hz differ from sham after correction (corrected p 4.6e-12, 3.5e-41 and 2.5e-13 under B1), but 75 Hz does not (mean 0.0068 against 0.0010, uncorrected p 0.71), and 10 Hz does (corrected p 0.025 under B1, 0.006 under B2). The 10 Hz difference rests on one session: leaving out BH256_10sham gives uncorrected p 0.86, while leaving out a
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
cd  LIM=0 python $TMPDIR/show.py 15 18 37 60
```

```
===== 15
### Per-session measures

For every session with an end of ultrasound (the main analysis keeps those that pass the lock check G1 and have 120 trials and 10 min on each side): elicited spikes per unit in the 120 trials before and after (Methods, paragraph 1), elicited spikes in 5-min bins, the PSTH before, and the STTC of every pair in the 10 min before and after and in 5- and 10-min bins (Methods, paragraph 2).

The sham recording of each animal is in two or three files, sorted separately. The main analysis counts it once per animal, from the first of the animal's files (in path order) where its end of ultrasound is found; a variant pools every copy, which is what an analysis that takes each file as a session would do.
===== 18
### Variants: session selection

The main analysis keeps sessions that pass the lock check G1 and have the paper's 120 trials and 10 min of recording on each side. The variants are: every session with an end of ultrasound that passes G1 (windows as long as the blocks allow; the STTC windows are clipped to the session's blocks); the full-length sessions without the lock check; and the full-length sessions under the stricter G2. For each, the table gives the numbers each group claim's criterion is judged on, under B1 (x21) and B2 (the claim's own tests).
===== 37
## fig3c-increase-duration

> The increase in response after ultrasound generally lasts 10 to 20 minutes, and occasionally for the rest of the session.

Per ultrasound session, the session mean over units of the elicited spikes in 5-min bins. E1: a bin is elevated when above the mean of the six pre-ultrasound bins plus their SD; E2: above their mean. Duration: from the end of ultrasound to the first post bin that is not elevated (a session elevated in every available post bin lasts to the end, counted at its last bin). Median over the sessions with an elevated first bin; expected 9 to 22 min.
===== 60
## fig4ce-correlation-duration

> Correlation changes last for the rest of t
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/ramachandran-2022; grep -n "^def \|^[A-Z_]* = " tfus.py; sed -n "$(grep -n 'def shared_region' tfus.py | cut -d: -f1),+70p" tfus.py
```

```
47:DANDISET = "000173"
48:VERSION = "0.220927.0404"
49:API = "https://api.dandiarchive.org/api"
50:FS = 24414.0625          # the spike times are whole samples at this rate (checked in the notebook)
51:PERIOD = 5.0             # peripheral stimulation every 5 s (Methods, Setup and Experimental Design)
52:TRIALS = 120             # 120 trials = 10 min before and after ultrasound (Methods, paragraph 1)
53:WIN = 0.5                # 0.5 s baseline and response windows (Methods, paragraph 1)
54:DT_STTC = 0.05           # STTC delta t (Methods, paragraph 2)
59:def list_assets() -> list[dict]:
69:def _s3_url(asset_id: str) -> str:
74:def read_file(asset: dict) -> dict:
94:def read_all(assets: list[dict], workers: int = 8) -> list[dict]:
99:def distinct_recordings(files: list[dict]) -> tuple[list[dict], dict]:
108:def condition_of(identifier: str) -> str:
115:def _samples(rec: dict) -> np.ndarray:
119:def shared_region(a: dict, b: dict, bw: float = 0.01, minute: float = 60.0) -> dict:
151:def fold(t: np.ndarray, t0: float, t1: float, bw: float = 0.01, period: float = PERIOD) -> np.ndarray:
158:def _peak(h: np.ndarray, bw: float) -> tuple[float, float]:
164:def phase_of(t: np.ndarray, t0: float, t1: float, bw: float = 0.01) -> tuple[float, float]:
169:def _circ(d: float) -> float:
[... 87 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/ramachandran-2022; date -u; time ../../executed/ramachandran-2022/.venv/bin/python - <<'EOF'
import tfus, numpy as np, collections
assets = tfus.list_assets()
sel = [a for a in assets if a["path"].startswith(("sub-BH252/","sub-BH265/","sub-BH279/","sub-BH280/"))]
files = tfus.read_all(sel)
recs, copies = tfus.distinct_recordings(files)
print([r["identifier"] for r in recs])
by = {r["identifier"]: r for r in recs}
a, b = by["BH252_100sham"], by["BH252_50sham"]
for x, y in ((a, b), (b, a)):
    m = tfus.shared_region(x, y)
    print(x["identifier"], "vs", y["identifier"], "lag", round(m["lag"],3), "overall", round(m["overall"],4), "chance", round(m["overall_chance"],5))
    print("  per-minute frac 80-160:", np.round(m["frac"][80:160:5],3).tolist())
    print("  chance           :", np.round(m["chance"][80:160:5],4).tolist())
import inspect; print(inspect.getsource(tfus.shared_start))
EOF
```

```
Thu Dec 10 04:41:11 UTC 2026
['BH252_100sham', 'BH252_50sham', 'BH265_75sham', 'BH279_100sham', 'BH280_100sham']
BH252_100sham vs BH252_50sham lag 15.183 overall 0.0097 chance 0.00018
  per-minute frac 80-160: [0.0, 0.0, 0.017, 0.03, 0.034, 0.049, 0.032, 0.04, 0.03, 0.031, 0.017, 0.019, 0.031, 0.027, 0.0, 0.0]
  chance           : [0.0013, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]
BH252_50sham vs BH252_100sham lag -15.183 overall 0.03 chance 0.00061
  per-minute frac 80-160: [0.0, 0.0, 0.035, 0.116, 0.095, 0.155, 0.133, 0.135, 0.092, 0.124, 0.081, 0.077, 0.105, 0.083, 0.2]
  chance           : [0.0032, 0.0, 0.0, 0.0, 0.0, 0.0, 0.006, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]
def shared_start(rec: dict, siblings: list[dict], run: int = 10) -> tuple[float | None, list]:
    """Start (s) of the part of rec that another file of the same animal also holds: the first
    minute, in the first 10-minute stretch where the mean fraction of rec's spikes that fall
    exactly on a sibling's spike exceeds 0.04 and three times its chance level (the same
    fraction at a lag 1 s away), whose own fraction does. None when no sibling shares spikes
    this way. The 0.04 and the 10 minutes are standard choices of this module."""
    starts, maps = [], []
    for sib in siblings:
        m = shared_region(rec, sib)
        maps.append((sib["identifier"], m))
        f = np.convolve(m["frac"], np.ones(run) / run, "valid")
        c = np.convolve(m["chance"], np.ones(run) / run, "valid")
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/ramachandran-2022; cat > $TMPDIR/edit1.py <<'EOF'
import json
P = "reproduce_ramachandran_2022.ipynb"
nb = json.load(open(P))
C = nb["cells"]
def src(i): return "".join(C[i]["source"])
def setsrc(i, s): C[i]["source"] = s.splitlines(keepends=True)
def rep(i, old, new):
    s = src(i); assert s.count(old) == 1, (i, old[:60]); setsrc(i, s.replace(old, new))

# cell 2: compare asset ids as well, and the draft
rep(2, "# The two published versions list the same assets (paths and sizes).",
    "# The two published versions and the draft list the same assets: the same paths, sizes and asset ids, so the same files.\n"
    "# What this notebook finds about the files therefore holds for both published versions.")
rep(2, 'rows += [(a["path"], a["size"]) for a in page["results"]]', 'rows += [(a["path"], a["size"], a["asset_id"]) for a in page["results"]]')
rep(2, 'print("0.220820.1811:", len(a_old), "assets; 0.220927.0404:", len(a_new), "assets; identical paths and sizes:", a_old == a_new)',
    'print("0.220820.1811:", len(a_old), "assets; 0.220927.0404:", len(a_new), "assets; identical paths and sizes:",\n'
    '      [x[:2] for x in a_old] == [x[:2] for x in a_new], "| identical asset ids:", a_old == a_new)\n'
    'a_draft = asset_table("draft")\n'
    'print("draft:", len(a_draft), "assets; asset ids identical to", tfus.VERSION, ":", a_draft == a_new)')

# cell 8: the general statement over every file
rep(8, "# The same sham recording is in every file of an animal, sorted separately: spikes fall on exactly the same\n# samples at a fixed lag. Example, rat BH249 (three files, labelled 100sham, 125sham and 50sham).",
    "# The same sham recording is in every file of an animal, sorted separately: spikes fall on exactly the same\n# samples at a fixed lag. Example, rat BH249 (three files, labelled 100sham, 125sham and 50sham), then every file.")
setsrc(8, src(8) + '''
# Every file: the highest 10-min mean fraction of its spikes that fall exactly on a spike of another file of the same rat
# (at the best lag), against the same fraction at a lag 1 s away (chance).
subj_recs = collections.defaultdict(list)
for r in recs:
    subj_recs[r["subject"]].append(r)
sh_rows = []
for r in recs:
    sibs = [x for x in subj_recs[r["subject"]] if x is not r]
    row = dict(identifier=r["identifier"], other_files=len(sibs))
    for x in sibs:
        m = tfus.shared_region(r, x)
        f = np.convolve(m["frac"], np.ones(10) / 10, "valid"); c = np.convolve(m["chance"], np.ones(10) / 10, "valid")
        k = int(np.argmax(f))
        if f[k] > row.get("shared_10min", -1):
            row.update(other=x["identifier"], shared_10min=round(f[k], 3), chance=round(c[k], 4), from_min=int(m["edges"][k] / 60))
    sh_rows.append(row)
sh_tab = pd.DataFrame(sh_rows)
with_sib = sh_tab[sh_tab.other_files > 0]
shared = with_sib[(with_sib.shared_10min > 0.01) & (with_sib.shared_10min > 10 * with_sib.chance)]
print(f"\\nfiles whose rat has another file: {len(with_sib)} of {len(sh_tab)}; rats with a single file: {sh_tab[sh_tab.other_files == 0].identifier.tolist()}")
print(f"of these, files with a 10-min stretch where more than 1% of spikes, and more than 10 times chance, fall on another file's spikes: {len(shared)};"
      f" lowest such fraction {shared.shared_10min.min()} ({shared.loc[shared.shared_10min.idxmin(), 'identifier']}); highest chance {with_sib.chance.max()}")
print(with_sib.sort_values("shared_10min").head(5).to_string(index=False))
''')

# cell 21: say how many units the average covers
rep(21, '    print(f"bin {bw*1000:.0f} ms: average shape holds: {ok}; {info}")',
    '    print(f"bin {bw*1000:.0f} ms: average over {len(H)} units ({sum(h.sum() > 0 for h in H)} with a spike in the window); shape holds: {ok}; {info}")')
rep(21, '    print(f"   units with the shape: {sum(per_unit)} of {len(per_unit)} ({np.mean(per_unit):.1%})")',
    '    print(f"   units with the shape: {sum(per_unit)} of the {len(per_unit)} with a spike in the window ({np.mean(per_unit):.1%})")')

# cell 43: the session the 10 Hz difference rests on
setsrc(43, src(43) + '''
b256 = [s for s in us_s if s["identifier"] == "BH256_10sham"][0]
print("BH256_10sham (ultrasound session): lock ratio", round(float(chk[(chk.identifier == "BH256_10sham") & (chk.kind == "us")].ratio.iloc[0]), 2),
      "| passes G1:", b256["G1"], "G2:", b256["G2"], "| 10-min baseline bins:", sum(m is not None for m in b256["sttc10"][:3]),
      "| post block:", round((b256["post_block"][1] - b256["offset"]) / 60, 1), "min | pairs:", int(np.isfinite(P[P.sid == b256["sid"]].change).sum()))''')

# cell 46: 100 Hz against 125 Hz without the lock check
setsrc(46, src(46) + '''
ids_nl = selection(gate=None)
g_nl = {c: pairs_df[pairs_df.sid.isin(ids_nl) & (pairs_df.condition == c)].change.to_numpy(float) for c in COND}
p_nl = mw(g_nl, "100", "125")
print("without the lock check: 100 Hz against 125 Hz, means", round(np.nanmean(g_nl["100"]), 4), "and", round(np.nanmean(g_nl["125"]), 4),
      f"| uncorrected p {p_nl:.3g}; corrected {min(1, 21 * p_nl):.2g} (B1), {min(1, 6 * p_nl):.2g} (B2)")''')
json.dump(nb, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n")
EOF
python $TMPDIR/edit1.py && git -C ../.. diff --stat 2>/dev/null | tail -2; tail -c 300 reproduce_ramachandran_2022.ipynb | cat -A | tail -3
```

```
"nbformat": 4,$
 "nbformat_minor": 5$
}$
```

**Agent calls Bash**

```bash
cd entries/ramachandran-2022; head -5 reproduce_ramachandran_2022.ipynb; head -5 ../../executed/ramachandran-2022/reproduce_ramachandran_2022.ipynb
```

```
{
 "cells": [
  {
   "cell_type": "markdown",
   "id": "b8ceb072",
{
 "cells": [
  {
   "cell_type": "markdown",
   "id": "b8ceb072",
```

**Agent calls Bash**

```bash
cd entries/ramachandran-2022; cat > $TMPDIR/edit2.py <<'EOF'
import json
P = "reproduce_ramachandran_2022.ipynb"
nb = json.load(open(P))
C = nb["cells"]
def src(i): return "".join(C[i]["source"])
def setsrc(i, s): C[i]["source"] = s.splitlines(keepends=True)
def rep(i, old, new):
    s = src(i); assert s.count(old) == 1, (i, old[:60]); setsrc(i, s.replace(old, new))

# cell 38: main analysis on sessions with a post block of 55 min or more; every length as a variant
old38 = src(38)
start = old38.index('series = [(f"{s')
end = old38.index('tab = per["E1"]')
new_mid = '''series = [(f"{s['identifier']}", np.nanmean(s["el5"], axis=0)) for s in us_s]
block = {s["identifier"]: round((s["post_block"][1] - s["offset"]) / 60, 1) for s in us_s}
# A post block much shorter than the protocol's 60 min cannot show whether an increase lasts to the end of the
# session, so the main analysis keeps the sessions whose post block is 55 min or more; every length is a variant.
LONG = 55
per, per_all = {}, {}
for label, ser, store in ((f"main, post block {LONG} min or more", [x for x in series if block[x[0]] >= LONG], per),
                          ("variant, every post-block length", series, per_all)):
    print(label)
    for rule in ("E1", "E2"):
        d = durations(ser, rule)
        store[rule] = d
        f = d[d["first"].fillna(False).astype(bool)] if "first" in d else d.iloc[:0]
        ends = f[~f.to_end.astype(bool)]
        print(f"  {rule}: sessions usable {int(d.usable.sum())} of {len(d)}; elevated first bin {len(f)}; "
              f"median duration {f.duration.median()} min; to the end {int(f.to_end.astype(bool).sum())}; durations: {sorted(f.duration.tolist())}")
        print(f"     sessions that end before the last bin: {len(ends)}, median {ends.duration.median()} min, {int(ends.duration.between(10, 20).sum())} of them in 10 to 20 min"
              f" | sessions lasting to the end whose post block is shorter than {LONG} min: {int((f.to_end.astype(bool) & (f['name'].map(block) < LONG)).sum())}")
sham_series = [(s["identifier"], np.nanmean(s["el5"], axis=0)) for s in sham_main]
for rule in ("E1", "E2"):
    f = durations(sham_series, rule); f = f[f["first"].fillna(False).astype(bool)]
    print(f"reference, sham sessions under {rule}: elevated first bin {len(f)} of {len(sham_series)}; median {f.duration.median()}; to the end {int(f.to_end.astype(bool).sum())}")
'''
setsrc(38, old38[:start] + new_mid + old38[end:].replace('tab = per["E1"]', 'tab = per_all["E1"]').replace('per["E2"]', 'per_all["E2"]'))

# cell 61: the same rule for the correlation cases
old61 = src(61)
start = old61.index("rows = []\nfor rd in READINGS:")
end = old61.index("cases = []")
new61 = '''post_len = {s["sid"]: (s["post_block"][1] - s["offset"]) / 60 for s in us_s}
def duration_table(us_list):
    rows = []
    for rd in READINGS:
        for width in (5, 10):
            for rule in ("E1", "E2"):
                for case_set, ss in (("a 50 Hz", [s for s in us_list if s["condition"] == "50"]), ("b all ultrasound", us_list)):
                    ds = [case_duration(sign, y, width, rule) for s in ss for sign, y in case_series(s, rd, width)]
                    ds = [d for d in ds if d is not None]
                    if not ds:
                        continue
                    last = np.mean([d["last"] for d in ds])
                    others = [d["duration"] for d in ds if not d["last"]]
                    rows.append(dict(reading=rd, bins=width, rule=rule, cases=case_set, n=len(ds), frac_last=round(last, 3),
                                     median_others=np.median(others) if others else np.nan,
                                     full=bool(0.45 <= last <= 0.55 and others and 9 <= np.median(others) <= 22),
                                     partial=bool(0.35 <= last <= 0.65)))
    return pd.DataFrame(rows)
# Main analysis: sessions whose post block is 55 min or more (as for fig3c); every post-block length is a variant.
dur = duration_table([s for s in us_s if post_len[s["sid"]] >= LONG])
dur_all = duration_table(us_s)
print(f"main, sessions with a post block of {LONG} min or more:")
print(dur.to_string(index=False))
print("readings meeting the full criterion:", int(dur.full.sum()), "of", len(dur), "| fraction within 0.35-0.65:", int(dur.partial.sum()),
      "| fraction within 0.45-0.55 whatever the median:", int(dur.frac_last.between(0.45, 0.55).sum()))
print("main reading S1_10, 5-min bins, E1:"); print(dur[(dur.reading == "S1_10") & (dur.bins == 5) & (dur.rule == "E1")].to_string(index=False))
print("\\nvariant, every post-block length:")
print(dur_all.to_string(index=False))
print("readings meeting the full criterion:", int(dur_all.full.sum()), "of", len(dur_all), "| fraction within 0.35-0.65:", int(dur_all.partial.sum()))
print("S1_10, 5-min bins, E1:"); print(dur_all[(dur_all.reading == "S1_10") & (dur_all.bins == 5) & (dur_all.rule == "E1")].to_string(index=False))
'''
setsrc(61, old61[:start] + new61 + old61[end:])
json.dump(nb, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n")
EOF
python $TMPDIR/edit2.py && python -c "
import json;nb=json.load(open('reproduce_ramachandran_2022.ipynb'));print(''.join(nb['cells'][38]['source']));print('=====');print(''.join(nb['cells'][61]['source'])[-1600:])"
```

```
def durations(series_list, rule):
    rows = []
    for name, y in series_list:
        pre, post = y[:6], y[6:]
        miss = ~np.isfinite(post)
        post = post[:int(np.argmax(miss))] if miss.any() else post     # the series ends at the first bin outside the block
        if np.isfinite(pre).sum() < 3 or len(post) == 0:
            rows.append(dict(name=name, usable=False)); continue
        thr = np.nanmean(pre) + (np.nanstd(pre, ddof=1) if rule == "E1" else 0)
        up = post > thr
        if not up[0]:
            rows.append(dict(name=name, usable=True, first=False, bins=len(post))); continue
        k = int(np.argmin(up)) if not up.all() else len(up)
        rows.append(dict(name=name, usable=True, first=True, duration=5 * k, to_end=bool(up.all()), bins=len(post)))
    return pd.DataFrame(rows)
series = [(f"{s['identifier']}", np.nanmean(s["el5"], axis=0)) for s in us_s]
block = {s["identifier"]: round((s["post_block"][1] - s["offset"]) / 60, 1) for s in us_s}
# A post block much shorter than the protocol's 60 min cannot show whether an increase lasts to the end of the
# session, so the main analysis keeps the sessions whose post block is 55 min or more; every length is a variant.
LONG = 55
[... 42 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/ramachandran-2022; python - <<'EOF'
import json,re
P="reproduce_ramachandran_2022.ipynb"
nb=json.load(open(P))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    if c['cell_type']=='code' and i not in (38,61) and re.search(r'\b(dur|per|block|full_|cases)\b', s): print(i)
s=''.join(nb['cells'][61]['source'])
s=s.replace('print("variant, cases of sessions with a post block of 55 min or more:"','print("check, cases of sessions with a post block of 55 min or more (the main analysis):"')
nb['cells'][61]['source']=s.splitlines(keepends=True)
json.dump(nb, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n")
EOF
```

```
4
14
16
17
21
24
26
41
43
52
55
64
67
```

**Agent calls Bash**

```bash
cd entries/ramachandran-2022; python - <<'EOF'
import json,re
nb=json.load(open("reproduce_ramachandran_2022.ipynb"))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    if c['cell_type']=='code' and i not in (38,61):
        for m in re.finditer(r'\b(dur|per|block|full_|cases|LONG)\s*[\[\.=]', s): print(i, s[max(0,m.start()-30):m.end()+20].replace('\n',' '))
EOF
```

```
(Bash completed with no output)
```

**Agent**

Now updating the markdown cells (method descriptions) before running.

**Agent calls Bash**

```bash
cd entries/ramachandran-2022; cat > $TMPDIR/edit3.py <<'EOF'
import json
P = "reproduce_ramachandran_2022.ipynb"
nb = json.load(open(P))
C = nb["cells"]
def src(i): return "".join(C[i]["source"])
def setsrc(i, s): C[i]["source"] = s.splitlines(keepends=True)
def rep(i, old, new):
    s = src(i); assert s.count(old) == 1, (i, old[:60]); setsrc(i, s.replace(old, new))
rep(11, "- Each file is its own ultrasound session followed by the animal's sham session; the sham part is shared, spike for spike, with the animal's other files (`shared_start`).",
    "- Each file is its own ultrasound session followed by the animal's sham session; the sham part is shared, spike for spike, with the animal's other files (`shared_start`). Three rats have a single file, and in BH252_100sham the shared part is below this helper's threshold (cell `finding-sham-shared` shows it at a lower fraction).")
rep(37, "Median over the sessions with an elevated first bin; expected 9 to 22 min.",
    "Median over the sessions with an elevated first bin; expected 9 to 22 min. A post block much shorter than the protocol's 60 min cannot show whether an increase lasts to the end of the session, so the main analysis keeps the sessions whose post block is 55 min or more (changed in the second revision, after the verifier found counting such blocks as lasting to the end unreasonable); every post-block length is shown as a variant.")
rep(60, "Cases: (a) 50 Hz sessions, (b) all ultrasound sessions.",
    "Cases: (a) 50 Hz sessions, (b) all ultrasound sessions. As for fig3c, the main analysis keeps the sessions whose post block is 55 min or more (changed in the second revision); every post-block length is shown as a variant.")
json.dump(nb, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n")
EOF
python $TMPDIR/edit3.py; date -u
```

```
Thu Dec 10 04:42:26 UTC 2026
```

**Agent calls Bash**

```bash
cd  time python tools/entry.py all entries/ramachandran-2022 2>&1 | tail -30
```

```
Installed kernelspec registry-ramachandran-2022 in executed/ramachandran-2022/.venv/share/jupyter/kernels/registry-ramachandran-2022
0 error(s)
pass  reproduce_ramachandran_2022.ipynb  (149 s)

real	2m42.125s
user	2m7.691s
sys	0m7.367s
```

**Agent calls Bash**

```bash
cd  LIM=5000 python $TMPDIR/show.py 2 8 | grep -v "^#\|^def\|^    \|^ *url\|^for\|^bh\|^sh_\|^with\|^shared\|^print\|^subj\|^a_\|^versions\|^ *f\"" | cut -c1-250; LIM=1500 python $TMPDIR/show.py 21 | sed -n '/OUT/,$p' | head -12 | cut -c1-200
```

```
===== 2
--- OUT

--- OUT
0.220820.1811: 118 assets; 0.220927.0404: 118 assets; identical paths and sizes: True | identical asset ids: True
draft: 118 assets; asset ids identical to 0.220927.0404 : True

===== 8

--- OUT
BH249_100sham vs BH249_125sham: lag -73.7362 s; fraction of spikes on the same sample: min 0-80 0.002, min 95-175 0.275; chance (lag + 1 s) 0.002

--- OUT
BH249_100sham vs BH249_50sham: lag -1967.8916 s; fraction of spikes on the same sample: min 0-80 0.001, min 95-175 0.290; chance (lag + 1 s) 0.002

--- OUT

files whose rat has another file: 56 of 59; rats with a single file: ['BH265_75sham', 'BH279_100sham', 'BH280_100sham']
of these, files with a 10-min stretch where more than 1% of spikes, and more than 10 times chance, fall on another file's spikes: 56; lowest such fraction 0.04 (BH252_100sham); highest chance 0.0028
   identifier  other_files         other  shared_10min  chance  from_min
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cd  LIM=2200 python $TMPDIR/show.py 38 | sed -n '/OUT/,$p' | cut -c1-260; LIM=800 python $TMPDIR/show.py 43 46 | sed -n '/OUT/,$p' | grep -i "BH256\|without the lock"
```

```
--- OUT
main, post block 55 min or more
  E1: sessions usable 27 of 30; elevated first bin 15; median duration 15.0 min; to the end 6; durations: [5.0, 5.0, 5.0, 5.0, 5.0, 5.0, 5.0, 15.0, 15.0, 60.0, 60.0, 60.0, 60.0, 60.0, 60.0]
     sessions that end before the last bin: 9, median 5.0 min, 2 of them in 10 to 20 min | sessions lasting to the end whose post block is shorter than 55 min: 0
  E2: sessions usable 27 of 30; elevated first bin 20; median duration 22.5 min; to the end 9; durations: [5.0, 5.0, 5.0, 10.0, 10.0, 15.0, 15.0, 15.0, 20.0, 20.0, 25.0, 60.0, 60.0, 60.0, 60.0, 60.0, 60.0, 60.0, 60.0, 60.0]
     sessions that end before the last bin: 11, median 15.0 min, 7 of them in 10 to 20 min | sessions lasting to the end whose post block is shorter than 55 min: 0
variant, every post-block length
  E1: sessions usable 34 of 38; elevated first bin 21; median duration 10.0 min; to the end 9; durations: [5.0, 5.0, 5.0, 5.0, 5.0, 5.0, 5.0, 5.0, 5.0, 10.0, 10.0, 10.0, 15.0, 15.0, 15.0, 60.0, 60.0, 60.0, 60.0, 60.0, 60.0]
     sessions that end before the last bin: 12, median 5.0 min, 3 of them in 10 to 20 min | sessions lasting to the end whose post block is shorter than 55 min: 3
  E2: sessions usable 34 of 38; elevated first bin 26; median duration 17.5 min; to the end 13; durations: [5.0, 5.0, 5.0, 5.0, 10.0, 10.0, 10.0, 10.0, 10.0, 15.0, 15.0, 15.0, 15.0, 20.0, 20.0, 25.0, 45.0, 60.0, 60.0, 60.0, 60.0, 60.0, 60.0, 60.0, 60.0, 60.0]
     sessions that end before the last bin: 13, median 10.0 min, 8 of them in 10 to 20 min | sessions lasting to the end whose post block is shorter than 55 min: 4
reference, sham sessions under E1: elevated first bin 4 of 22; median 7.5; to the end 0
reference, sham sessions under E2: elevated first bin 9 of 22; median 25.0; to the end 2

per ultrasound session (bins: post-ultrasound 5-min bins available):
         name  post_block_min first_E1  duration_E1 to_end_E1  bins first_E2  duration_E2 to_end_E2
 BH243_50sham            66.9
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd  LIM=100000 python $TMPDIR/show.py 46 | grep "^without"; LIM=100000 python $TMPDIR/show.py 61 | sed -n '/OUT/,$p' | sed -n '1,70p'; LIM=100000 python $TMPDIR/show.py 61 | grep -A3 "readings meeting\|check, cases\|S1_10, 5-min"
```

```
without the lock check: 100 Hz against 125 Hz, means 0.0297 and 0.0228 | uncorrected p 0.0416; corrected 0.87 (B1), 0.25 (B2)
--- OUT
main, sessions with a post block of 55 min or more:
reading  bins rule            cases  n  frac_last  median_others  full  partial
  S1_10     5   E1          a 50 Hz  9      0.444           10.0 False     True
  S1_10     5   E1 b all ultrasound 45      0.444           10.0 False     True
  S1_10     5   E2          a 50 Hz  9      0.556           17.5 False     True
  S1_10     5   E2 b all ultrasound 45      0.556           15.0 False     True
  S1_10    10   E1          a 50 Hz  9      0.667           10.0 False    False
  S1_10    10   E1 b all ultrasound 45      0.578           10.0 False     True
  S1_10    10   E2          a 50 Hz  9      0.667           10.0 False    False
  S1_10    10   E2 b all ultrasound 45      0.689           10.0 False    False
   S1_5     5   E1          a 50 Hz  9      0.444           10.0 False     True
   S1_5     5   E1 b all ultrasound 50      0.460           10.0  True     True
   S1_5     5   E2          a 50 Hz  9      0.556           17.5 False     True
   S1_5     5   E2 b all ultrasound 50      0.580           15.0 False     True
   S1_5    10   E1          a 50 Hz  9      0.556           10.0 False     True
   S1_5    10   E1 b all ultrasound 45      0.578           10.0 False     True
   S1_5    10   E2          a 50 Hz  9      0.778           15.0 False    False
   S1_5    10   E2 b all ultrasound 45      0.711           10.0 False    False
[... 87 more lines not kept]
```

**Agent calls Bash**

```bash
cd  LIM=100000 python $TMPDIR/show.py 16 26 55 64 70 | grep -i "sessions, rats\|^10 \|^sham\|sham copies\|sessions with a hub\|S3_10: hub\|F1" | head -20
```

```
print("sessions, rats, units and pairs per condition (main analysis):")
print("sham copies in all:", len(sham_all), "from", len({s['subject'] for s in sham_all}), "rats")
sessions, rats, units and pairs per condition (main analysis):
10                8     8     83    594
sham             22    22    415   5114
sham copies in all: 40 from 22 rats
print("sessions with a hub, per condition:", hub[hub.hubs > 0].groupby("condition").size().reindex(COND).fillna(0).astype(int).to_dict(),
print("hubs' share of the units in sessions with a hub: median", round((hub[hub.hubs > 0].hubs / hub[hub.hubs > 0].units).median(), 3))
    print(f"{rd}: sessions with a hub whose pairs are more than half of the significant pairs: 100 Hz {int((ok.condition == '100').sum())}, 50 Hz {int((ok.condition == '50').sum())}, all ultrasound {len(ok)}")
sessions with a hub, per condition: {'10': 1, '50': 3, '75': 1, '100': 3, '125': 4, 'sham': 3} of {'10': 8, '50': 8, '75': 5, '100': 10, '125': 7, 'sham': 22}
hubs' share of the units in sessions with a hub: median 0.125
S1_10: sessions with a hub whose pairs are more than half of the significant pairs: 100 Hz 2, 50 Hz 0, all ultrasound 5
S1_5: sessions with a hub whose pairs are more than half of the significant pairs: 100 Hz 2, 50 Hz 0, all ultrasound 5
S2_10: sessions with a hub whose pairs are more than half of the significant pairs: 100 Hz 2, 50 Hz 0, all ultrasound 5
S2_5: sessions with a hub whose pairs are more than half of the significant pairs: 100 Hz 2, 50 Hz 0, all ultrasound 5
S3_10: sessions with a hub whose pairs are more than half of the significant pairs: 100 Hz 3, 50 Hz 1, all ultrasound 9
S3_5: sessions with a hub whose pairs are more than half of the significant pairs: 100 Hz 3, 50 Hz 1, all ultrasound 9
   S3_10: hub sessions with a share above 0.5, 100 Hz 3 of 3, 50 Hz 1 of 3
sham_v = U[U.condition == "sham"].change
Uu["F1"] = Uu.change.abs() > Uu.pre_sd
```

**Agent calls Bash**

```bash
cd entries/ramachandran-2022; cat > $TMPDIR/edit4.py <<'EOF'
import json
P = "reproduce_ramachandran_2022.ipynb"
nb = json.load(open(P))
C = nb["cells"]
def src(i): return "".join(C[i]["source"])
def setsrc(i, s): C[i]["source"] = s.splitlines(keepends=True)
def rep(i, old, new):
    s = src(i); assert s.count(old) == 1, (i, old[:60]); setsrc(i, s.replace(old, new))
rep(22, "The average PSTH over the 1,119 units of the main sessions shows",
    "The average PSTH over all 1,119 units of the main sessions (1,114 of them with a spike in the window) shows")
rep(22, "The full shape holds for 44.5%, 40.4% and 33.0% of single units (5, 10 and 20 ms bins)",
    "The full shape holds for 44.5%, 40.4% and 33.0% of the 1,114 single units with a spike (5, 10 and 20 ms bins)")
setsrc(39, "**Result: reproduced.** In the main analysis, the 30 ultrasound sessions whose post block is 55 min or more (27 usable), 15 have an elevated first post-ultrasound bin under E1; their median duration is 15 min and 6 stay elevated to the last bin. Under E2, 20 sessions, median 22.5 min (just outside 9 to 22), 9 to the last bin. The E1 median falls in 9 to 22 min and sessions last to the end, which meets the criterion. The median mixes the two groups the claim names: under E1, 7 of the 15 sessions last 5 min, 2 last 15 min and 6 last to the end, and the median over the 9 that end is 5 min, so few sessions show the 10 to 20 min the claim calls general, and 6 of 15 is more than \"occasionally\". With every post-block length (the analysis before the second revision), E1 gives 21 sessions, median 10 min, 9 to the end (3 of them in post blocks shorter than 55 min), and E2 26, median 17.5 min, 13 to the end. For reference, 4 of 22 sham sessions have an elevated first bin under E1 (none to the end) and 9 of 22 under E2 (median 25 min), so E2 is not specific to ultrasound.\n")
rep(44, "The 10 Hz difference rests on one session: leaving out BH256_10sham gives uncorrected p 0.86,",
    "The 10 Hz difference rests on one session: leaving out BH256_10sham gives uncorrected p 0.86,")
rep(44, "with one mean per session no SRF differs from sham (uncorrected p 0.059 at 100 Hz to 0.95).",
    "with one mean per session no SRF differs from sham (uncorrected p 0.059 at 100 Hz to 0.95). BH256_10sham is weakly locked: it passes G1 but fails G2 (lock ratio 1.46), has a single 10-min baseline bin and an 18.2-min post block.")
rep(44, "give three of four with 10 Hz not differing, which is the partial outcome.",
    "give three of four with 10 Hz not differing, which is the partial outcome. So the outcome rests on the length rule and on choosing G1 over G2.")
rep(47, "Without the lock check (cell `variant-selection`) it differs from four of five, not from 125 Hz.",
    "Without the lock check (cell `variant-selection`) it differs from four of five, not from 125 Hz (corrected p 0.87 under B1, 0.25 under B2).")
setsrc(62, "**Result: reproduced.** In the main analysis, the ultrasound sessions whose post block is 55 min or more, 8 of the 48 readings meet the full criterion: with all ultrasound sessions (b), 5-min bins and rule E1, the fraction of significant-pair groups lasting to the last bin is 0.460 (S1, 5-min baseline, 50 cases) and 0.451 (S2, 5-min), with a median duration of the others of 10 min; under S3 with E2 it is 0.489 (b) and 0.500 for the 50 Hz sessions (a), medians 15 and 17.5 min. The first reading the criterion lists, S1 with a 10-min baseline, gives 0.444 (45 cases), inside the partial band only, as do 35 of the 48 readings. The pass therefore holds for a minority of readings and is narrow. With every post-block length (the analysis before the second revision), 6 of 48 readings meet the criterion (S1, 10-min baseline, 0.509 of 55 cases), and 8 of the cases lasting to the end are in post blocks shorter than 55 min.\n")
rep(65, "Under S1 and S2 no 50 Hz session holds.",
    "Under S1 and S2 no 50 Hz session holds. So the outcome rests on reading S3, on R1, and at 50 Hz on the single session BH246_50sham. Sham sessions have hubs at a similar rate (3 of 22).")
rep(72, "In eight files the time from the end of ultrasound to the start of the sham part is 66 to 89 min where the protocol gives 60 (layout cell): 6 to 29 min of recording that no session accounts for,",
    "In eight files the time from the end of ultrasound to the start of the sham part is 66 to 89 min where the protocol gives 60 (layout cell). The layout finds no join between them, so the extra 6 to 29 min run on from the ultrasound session's post block as one block, which nothing labels,")
s = src(74)
s = s.replace("| fig3c-increase-duration | reproduced | median 10 min (E1) or 17.5 min (E2); 9 or 13 sessions to the end |",
              "| fig3c-increase-duration | reproduced | post blocks of 55 min or more: median 15 min (E1), 6 of 15 sessions to the end; only 2 last 10 to 20 min |")
s = s.replace("| fig4a-correlation-vs-sham | not reproduced | 75 Hz does not differ, 10 Hz does (one session drives it); reproduced with all session lengths |",
              "| fig4a-correlation-vs-sham | not reproduced | 75 Hz does not differ, 10 Hz does (one weakly locked session drives it); reproduced with all session lengths, partial under G2 |")
s = s.replace("| fig4ce-correlation-duration | reproduced | fraction lasting 0.50 to 0.55, others median 10 min (all ultrasound sessions, E1); 0.44 without short post blocks |",
              "| fig4ce-correlation-duration | reproduced | 8 of 48 readings: fraction lasting 0.45 to 0.50, others median 10 to 17.5 min; 0.44 under the first reading |")
s = s.replace("| fig4fh-few-neurons-drive-changes | reproduced | hubs in 3 of 10 100 Hz and 3 of 8 50 Hz sessions; one session of each meets the criterion under S3 |",
              "| fig4fh-few-neurons-drive-changes | reproduced | hubs in 3 of 10 100 Hz and 3 of 8 50 Hz sessions (3 of 22 sham); one session of each meets the criterion, under S3 only |")
s = s.replace("Sessions without a join near 30 min, with fewer than 120 trials or 10 min on either side, or failing the lock check G1 are left out (main analysis: 38 ultrasound sessions of 59 and the sham sessions of 22 of 30 rats); variants keep every session length, drop the lock check, or use the stricter G2.",
              "Sessions without a join near 30 min, with fewer than 120 trials or 10 min on either side, or failing the lock check G1 are left out (main analysis: 38 ultrasound sessions of 59 and the sham sessions of 22 of 30 rats); variants keep every session length, drop the lock check, or use the stricter G2. The two duration claims use only the sessions whose post block is 55 min or more.")
s = s.replace("The 118 assets are 59 recordings, each deposited two or three times under different paths. Each file holds an ultrasound session followed by the rat's sham session, and the sham session is in every file of the rat, sorted separately; nothing in the files says so.",
              "The 118 assets are 59 recordings; 58 are deposited two or three times under different paths and BH274_75sham once. Each file holds an ultrasound session followed by the rat's sham session, and the sham session is in every file of the rat, sorted separately (all 56 files of the 27 rats with more than one file; three rats have one file); nothing in the files says so.")
s = s.replace("One copy of every recording is filed under the session date 2021-11-03 whatever the rat.",
              "One copy of almost every recording (55 of 59) is filed under the session date 2021-11-03 whatever the rat.")
s = s.replace("The dataset holds 16 recordings at 100 Hz", "The two published versions hold the same files (same asset ids). The dataset holds 16 recordings at 100 Hz")
setsrc(74, s)
json.dump(nb, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n")
EOF
python $TMPDIR/edit4.py && python -c "
import json;nb=json.load(open('reproduce_ramachandran_2022.ipynb'));s=''.join(nb['cells'][74]['source']);print(s.count('fig3c-increase-duration | reproduced | post'), s.count('8 of 48'), s.count('BH274_75sham once'), s.count('55 of 59'), s.count('same asset ids'), s.count('55 min or more'), s.count('weakly'), s.count('3 of 22 sham'))"
```

```
1 1 1 1 1 2 1 1
```

**Agent calls Bash**

```bash
cd entries/ramachandran-2022; python - <<'EOF'
import json
P = "reproduce_ramachandran_2022.ipynb"
nb = json.load(open(P))
nb["cells"][62]["source"] = ("**Result: reproduced.** In the main analysis, the ultrasound sessions whose post block is 55 min or more, 8 of the 48 readings meet the full criterion. "
 "With all ultrasound sessions (b), 5-min bins and E1, S1 and S2 with 5-min baselines give fractions lasting to the last bin of 0.460 (50 cases) and 0.451 (51), with a median duration of the others of 10 min. "
 "Under S3, with either baseline, 5-min bins and E2 give 0.489 (b) and 0.500 for the 50 Hz sessions (a), medians 15 and 17.5 min, and 10-min bins and E1 give 0.488 (b), median 10 min. "
 "The first reading the criterion lists, S1 with a 10-min baseline, 5-min bins and E1, gives 0.444 (45 cases), inside the partial band only, as do 27 of the other readings (35 of 48 are within 0.35 to 0.65). "
 "So the pass holds for a minority of readings and is narrow. With every post-block length (the analysis before the second revision), 6 of 48 readings meet the criterion (S1, 10-min baseline, 0.509 of 55 cases), and 8 of the cases lasting to the end are in post blocks shorter than 55 min.\n").splitlines(keepends=True)
json.dump(nb, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n")
EOF
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
cd entries/ramachandran-2022; python - <<'EOF'
import json
P = "reproduce_ramachandran_2022.ipynb"
nb = json.load(open(P))
s = "".join(nb["cells"][62]["source"])
old = "inside the partial band only, as do 27 of the other readings (35 of 48 are within 0.35 to 0.65)."
assert old in s
s = s.replace(old, "inside the partial band only; 27 of the 48 readings fall in the partial band only and 13 outside it.")
nb["cells"][62]["source"] = s.splitlines(keepends=True)
json.dump(nb, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n")
EOF
```

```
(Bash completed with no output)
```

**Agent**

Now the README.

**Agent calls Bash**

```bash
cd entries/ramachandran-2022; python - <<'EOF'
p = "README.md"
s = open(p).read()
old = "Each holds an ultrasound session followed by the rat's sham session, which is also in the rat's other files."
assert old in s
s = s.replace(old, "Each holds an ultrasound session followed by the rat's sham session, which is also in the rat's other files (all 56 files of the 27 rats with more than one file).")
old2 = "and the group claims are also shown without the check, with a stricter one, and with every session length."
assert old2 in s
s = s.replace(old2, old2 + " The two duration claims use only the sessions whose post block is 55 min or more, with every length as a variant.")
open(p, "w").write(s)
EOF
grep -c "56 files" README.md
```

```
1
```

**Agent calls Write**

```json
{
 "file_path": "questions/ramachandran-2022.yaml",
 "content": "# Questions from attempt ramachandran-2022-02 (author revision after verifier round 2, 2026-12-10)\n# about the claims file claims/ramachandran-2022.yaml. Each is asked under docs/protocol.md, \"Hand\n# over for verification\", on a point the verifier reported. The attempt applied the criteria as\n# written.\ndataset: '000173'\npaper: doi:10.1088/1741-2552/ac889f\nquestions:\n- claim: fig3c-increase-duration\n  asked: 2026-12-10\n  question: The criterion takes the median duration over all ultrasound sessions with an elevated\n    first bin, so it pools the sessions the paper says \"generally\" last 10 to 20 min with those\n    that \"occasionally\" last for the rest of the session. Should the 9 to 22 min range be tested on\n    the sessions whose increase ends before the last bin, with the sessions lasting to the end\n    required to be a minority?\n  passage: Results, Spiking Response, paragraph 1, \"Increased firing rates generally lasted for\n    10-20 minutes in true ultrasound conditions, although occasionally it lasted for the remainder\n    of the session\"; Figure 3C.\n  why: Under rule E1 in the main analysis, 15 sessions have an elevated first bin; 7 last 5 min, 2\n    last 15 min and 6 last to the end. The pooled median is 15 min, which meets the criterion, but\n    the median over the 9 sessions that end is 5 min and 6 of 15 lasting to the end is more than\n    \"occasionally\". Tested that way, the claim would not be reproduced under E1; under E2 the\n    median over the sessions that end is 15 min with 9 of 20 lasting to the end.\n"
}
```

```
File created successfully at: questions/ramachandran-2022.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  grep -h "^dataset:" questions/*.yaml | sort | uniq -c | sort -rn | head -5; grep -n "dataset" claims/ramachandran-2022.yaml | head -3
```

```
1 dataset: zenodo:3924718
      1 dataset: physionet:tappy
      1 dataset: physionet:culm
      1 dataset: crcns:pvc-9
      1 dataset: crcns:pvc-12
35:#    or quality selection. U1, all units the dataset holds; U2, if the dataset marks units as
75:dataset:
```

**Agent calls Bash**

```bash
cd  sed -n 75,80p claims/ramachandran-2022.yaml; grep -h -A1 "^dataset:" questions/*.yaml | grep -v "^--" | head -8; grep -l "^dataset: '0" questions/*.yaml | head -3
```

```
dataset:
  archive: dandi
  id: "000173"
paper: doi:10.1088/1741-2552/ac889f
claims:
- id: fig3a-psth-shape
dataset: physionet:tappy
paper: doi:10.1371/journal.pone.0188226
dataset: DRYAD:rjdfn2zqz
paper: doi:10.1038/s42003-025-09506-6
dataset: PHYSIONET:psg-ipa
paper: doi:10.1371/journal.pone.0275530
dataset: crcns:cb-1
paper: doi:10.7554/elife.28132
questions/ramachandran-2022.yaml
```

**Agent calls Bash**

```bash
cd  grep -h "^dataset:" questions/*.yaml | grep -i dandi | head -3; sed -i "s/^dataset: '000173'/dataset: dandi:000173/" questions/ramachandran-2022.yaml; head -6 questions/ramachandran-2022.yaml | tail -2
```

```
dataset: DANDI:001636
dataset: DANDI:001371
dataset: DANDI:000070
dataset: dandi:000173
paper: doi:10.1088/1741-2552/ac889f
```

**Agent calls Bash**

```bash
cd  sed -i "s/^dataset: dandi:000173/dataset: DANDI:000173/" questions/ramachandran-2022.yaml; time python tools/entry.py all entries/ramachandran-2022 2>&1 | tail -4
```

```
Installed kernelspec registry-ramachandran-2022 in executed/ramachandran-2022/.venv/share/jupyter/kernels/registry-ramachandran-2022
0 error(s)
pass  reproduce_ramachandran_2022.ipynb  (173 s)

real	3m4.659s
user	2m12.048s
sys	0m6.095s
```

**Agent calls Bash**

```bash
cd  LIM=100000 python $TMPDIR/show.py 38 61 8 | grep "E1: sessions usable\|readings meeting\|files whose rat\|of these, files"
```

```
E1: sessions usable 27 of 30; elevated first bin 15; median duration 15.0 min; to the end 6; durations: [5.0, 5.0, 5.0, 5.0, 5.0, 5.0, 5.0, 15.0, 15.0, 60.0, 60.0, 60.0, 60.0, 60.0, 60.0]
  E1: sessions usable 34 of 38; elevated first bin 21; median duration 10.0 min; to the end 9; durations: [5.0, 5.0, 5.0, 5.0, 5.0, 5.0, 5.0, 5.0, 5.0, 10.0, 10.0, 10.0, 15.0, 15.0, 15.0, 60.0, 60.0, 60.0, 60.0, 60.0, 60.0]
print("readings meeting the full criterion:", int(dur.full.sum()), "of", len(dur), "| fraction within 0.35-0.65:", int(dur.partial.sum()),
print("readings meeting the full criterion:", int(dur_all.full.sum()), "of", len(dur_all), "| fraction within 0.35-0.65:", int(dur_all.partial.sum()))
readings meeting the full criterion: 8 of 48 | fraction within 0.35-0.65: 35 | fraction within 0.45-0.55 whatever the median: 10
readings meeting the full criterion: 6 of 48 | fraction within 0.35-0.65: 16
print(f"\nfiles whose rat has another file: {len(with_sib)} of {len(sh_tab)}; rats with a single file: {sh_tab[sh_tab.other_files == 0].identifier.tolist()}")
print(f"of these, files with a 10-min stretch where more than 1% of spikes, and more than 10 times chance, fall on another file's spikes: {len(shared)};"
files whose rat has another file: 56 of 59; rats with a single file: ['BH265_75sham', 'BH279_100sham', 'BH280_100sham']
of these, files with a 10-min stretch where more than 1% of spikes, and more than 10 times chance, fall on another file's spikes: 56; lowest such fraction 0.04 (BH252_100sham); highest chance 0.0028
```

**Agent calls Bash**

```bash
cd  sed -n 1,20p transcripts/ramachandran-2022/verifier-1-report.md; grep -n "^\*\*\|^- \|^7\|point 7\|^[0-9]\." transcripts/ramachandran-2022/verifier-1-report.md | head -40
```

```
**A. Outcomes** (23 claims in the claims file)

| claim id | outcome | reason |
|---|---|---|
| fig3a-psth-shape | not_reproduced | At 5, 10 and 20 ms bins the baseline-subtracted average never drops to or below baseline within 0.5 s (cell 21: at 10 ms the minimum is 0.005 after a 0.15 peak, then about 0.01 to 0.024 up to 0.5 s). So there is no quiet period and no return to baseline as the criterion defines them. 39.5% of units have the shape at 10 ms. |
| fig3b-ultrasound-increase-vs-sham | reproduced | Main analysis (cell 25): all five SRF means are above 0 and above sham (−0.092), with corrected p < 0.05 under both B1 and B2. Only 100 Hz has p < 1e-13. |
| fig3b-sham-no-increase | reproduced | Sham mean is −0.092 and median −0.058. Outliers with a decrease come from 3 sessions under O1 and 4 under O2 (cell 27). F1 flags 54% of sham units as changed, F2 flags 1.8%. |
| fig3b-10hz-highest | not_reproduced | 10 Hz has the highest mean (0.299), but 10 vs 75 Hz has p = 0.47 uncorrected. 10 vs 125 Hz has corrected p = 0.52 (B1) and 0.049 (B2) (cell 29). Neither branch of the criterion holds. |
| fig3b-75hz-least | not_reproduced | The lowest SRF mean is 50 Hz (0.032), not 75 Hz (0.178). 75 Hz differs from 50 Hz and not from 10 Hz (cell 31). In the all-sessions variant 75 Hz is not lowest either (cell 19). |
| fig3b-control | blocked (data_missing) | No session is labelled control (cell 10). Archive metadata gives `variableMeasured` = Units for all 118 assets and no control label. |
| control-vs-sham-firing | blocked (data_missing) | Same reason. |
| fig3c-increase-duration | reproduced | Median duration over sessions with an elevated first bin is 10 min (E1, 22 sessions) or 20 min (E2, 29). Both fall within 9 to 22 min, and 10 (E1) or 15 (E2) sessions stay elevated to the end (cell 33). Under E2, sham also has an elevated first bin in 9/22 sessions (median 25 min), so E2 is not specific. |
| fig4a-correlation-vs-sham | not_reproduced | In the main analysis 10 Hz differ
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python -c "
import yaml
d=yaml.safe_load(open('attempts/ramachandran-2022-02.yaml'))
open('$TMPDIR/rt.yaml','w').write(yaml.safe_dump(d, sort_keys=False, width=120, allow_unicode=True))
"; diff attempts/ramachandran-2022-02.yaml $TMPDIR/rt.yaml | head; echo rc=$?
```

```
28,34c28,34
<   notes: The average PSTH over the 1,119 units of the main sessions in the 120 trials before ultrasound shows a burst
<     at 0-20 ms (0.16 spikes per trial in the 10-20 ms bin), a trough at 20-60 ms and a lower, longer second wave peaking
<     at 80-90 ms (0.025), but the trough stays above baseline (lowest bin 0.0052 at 50 ms with 10 ms bins, 3.2 SDs of
<     the average's baseline bins; 2.7 SDs with 5 ms and 3.4 with 20 ms bins), and the average is 0.0099 above baseline
<     at 0.5 s. So the criterion's bins at or below baseline are absent with 5, 10 and 20 ms bins. The full shape holds
<     for 44.5%, 40.4% and 33.0% of single units, for the average of 28 of 60 sessions (10 ms bins) and for the average
<     of the 10 Hz sessions; in 45 of 60 sessions the lowest bin after the burst is at or below baseline within 0.1 s.
---
>   notes: The average PSTH over the 1,119 units of the main sessions in the 120 trials before ultrasound shows a burst at 0-20
rc=0
```

**Agent calls Bash**

```bash
cd  for w in 110 112 114 115 116 117 118 119; do python -c "
import yaml,sys
d=yaml.safe_load(open('attempts/ramachandran-2022-02.yaml'))
sys.stdout.write(yaml.safe_dump(d, sort_keys=False, width=$w, allow_unicode=True))
" > $TMPDIR/rt.yaml; echo $w $(diff attempts/ramachandran-2022-02.yaml $TMPDIR/rt.yaml | wc -l); done
```

```
110 1059
112 844
114 251
115 0
116 317
117 764
118 853
119 911
```

**Agent calls Bash**

```bash
cd  date -u; cat > $TMPDIR/rec.py <<'EOF'
import yaml
P = "attempts/ramachandran-2022-02.yaml"
d = yaml.safe_load(open(P))
O = {o["claim"]: o for o in d["outcomes"]}
def rep(o, key, old, new):
    assert old in o[key], (o["claim"], key, old[:50]); o[key] = o[key].replace(old, new)

rep(O["fig3a-psth-shape"], "notes", "The average PSTH over the 1,119 units of the main sessions", "The average PSTH over all 1,119 units of the main sessions (1,114 with a spike in the window)")
rep(O["fig3a-psth-shape"], "notes", "of single units,", "of the 1,114 single units with a spike,")

O["fig3b-control"]["notes"] = ("No file or session in the dataset is labelled as a control or baseline session; every identifier names an SRF "
    "and sham (cell finding-condition-counts). The five control sessions in three rats the paper reports cannot be identified. "
    "In eight files 66 to 89 min pass between the end of ultrasound and the start of the sham part, where the protocol gives 60 "
    "(layout cell). No join is found between them, so the extra 6 to 29 min run on from the ultrasound session's post block; "
    "they are unlabelled and far shorter than a 95 min session, so they cannot be taken as control sessions.")

SHORT_DEV = ("A post block much shorter than the protocol's 60 min cannot show whether a change lasts to the end of the session, "
    "so the duration claims use only the sessions whose post block is 55 min or more (assumed). Before the second revision such "
    "sessions counted as lasting to the end when elevated through their last bin; the verifier found that unreasonable for blocks far "
    "shorter than 60 min, and that analysis is shown as a variant.")
o = O["fig3c-increase-duration"]
o["measured"] = 15.0
o["notes"] = ("In the main analysis, the 30 ultrasound sessions of 38 whose post block is 55 min or more (27 usable), 15 have an "
    "elevated first post bin under E1; median duration 15 min, 6 to the last bin. Under E2, 20 sessions, median 22.5 min (just "
    "outside 9 to 22), 9 to the last bin. The E1 median meets the criterion. The median pools the two groups the claim names: under "
    "E1, 7 of the 15 last 5 min, 2 last 15 min and 6 last to the end, so the median over the 9 that end is 5 min and only 2 fall in "
    "10 to 20 min, and 6 of 15 lasting to the end is more than occasionally; this is asked of a reader in "
    "questions/ramachandran-2022.yaml. With every post-block length, E1 gives 21 sessions, median 10 min, 9 to the end, and E2 26, "
    "median 17.5 min, 13 to the end. For reference 4 of 22 sham sessions have an elevated first bin under E1 (none to the end) and 9 "
    "under E2 (median 25 min). A session's series ends at its first bin outside the block (a standard choice; before the first "
    "verification missing bins were dropped wherever they fell).")
o["deviations"][-1] = SHORT_DEV

o = O["fig4a-correlation-vs-sham"]
rep(o, "notes", "leaving out any other gives corrected p 0.007 to 0.022 under B1.",
    "leaving out any other gives corrected p 0.007 to 0.022 under B1. BH256_10sham is weakly locked; it passes G1 but fails G2 "
    "(lock ratio 1.46), has a single 10-min baseline bin and an 18.2-min post block.")
rep(o, "notes", "give three of four with 10 Hz not differing, the partial outcome.'",
    "give three of four with 10 Hz not differing, the partial outcome. So the outcome rests on the length rule and on choosing G1 over G2.'")

rep(O["fig4a-100hz-highest"], "notes", "Without the lock check it differs from four (not 125\nHz, corrected p 0.87 under B1).".replace("\n", " "),
    "Without the lock check it differs from four (not 125 Hz, corrected p 0.87 under B1, 0.25 under B2).")

o = O["fig4ce-correlation-duration"]
o["measured"] = [0.46, 10.0]
o["notes"] = ("In the main analysis, the ultrasound sessions whose post block is 55 min or more, 8 of 48 readings meet the full "
    "criterion. With all ultrasound sessions (b), 5-min bins and E1, S1 and S2 with 5-min baselines give fractions lasting to the "
    "last bin of 0.460 (50 cases) and 0.451 (51), median of the others 10 min; under S3 with either baseline, 5-min bins and E2 give "
    "0.489 (b) and 0.500 (a, 50 Hz sessions), medians 15 and 17.5 min, and 10-min bins and E1 give 0.488 (b), median 10 min. The first "
    "reading, S1 with a 10-min baseline, 5-min bins and E1, gives 0.444 (45 cases), in the partial band only; 27 of the 48 readings "
    "are in the partial band only and 13 outside it, so the pass is narrow. With every post-block length (the analysis before the "
    "second revision) 6 of 48 readings meet the criterion (S1, 10-min baseline, 0.509 of 55 cases) and 8 of the cases lasting to the "
    "end are in post blocks shorter than 55 min. A case's series ends at its first bin outside the block (a standard choice, changed "
    "after the first verification). Measured values are for the first matching reading in the notebook's order, (b) S1 with 5-min "
    "baseline, 5-min bins, E1.")
o["deviations"][-1] = SHORT_DEV

o = O["fig4fh-few-neurons-drive-changes"]
rep(o, "notes", "so the\n    outcome rests on reading S3 and on R1.".replace("\n    ", " "),
    "so the outcome rests on reading S3, on R1, and at 50 Hz on the single session BH246_50sham. Sham sessions have hubs at a similar "
    "rate (3 of 22).")

VERS = ["0.220820.1811", "0.220927.0404"]
F = d["findings"]
F[0]["statement"] = ("Each rat's sham session is deposited in every file of that rat (two or three files), each copy sorted separately. "
    "Every file holds its own ultrasound session followed by the rat's sham session. In all 56 files of the 27 rats with more than one "
    "file (three rats have a single file), a stretch of the file holds spikes that fall on the same samples as another file's spikes at "
    "a fixed lag, at least 4% of spikes in the best 10 min against at most 0.3% at chance; for BH249, 27 to 29% against 0.2%. Nothing in "
    "the files or the identifiers (BH249_100sham, BH249_125sham, BH249_50sham) says that the sham part is the same recording, so an "
    "analysis that takes each file's sham part as a session counts most sham recordings two or three times.")
F[8]["statement"] = F[8]["statement"].replace("6 to 29 min of recording that nothing in the files labels or explains.",
    "6 to 29 min of recording, continuous with the ultrasound session's post block, that nothing in the files labels or explains.")
assert "continuous" in F[8]["statement"]
for i in (0, 1, 2, 3, 4, 5, 8):
    f = F[i]
    new = {}
    for k, v in f.items():
        new[k] = v
        if k == "severity":
            new["versions"] = VERS
    F[i] = new
    assert "versions" in F[i]

R1 = d["verifications"][0]
rep(R1, "reviewed", "pooling pairs as independent observations follows the paper but makes the paper''s p bounds not comparable".replace("''", "'"),
    "pooling pairs as independent observations follows the paper but makes the paper's p bounds not comparable, and BH249 has three ultrasound files and the kept session counts differ from the paper's, which it said does not bear on a conclusion")

def res(claim, agrees, outcome, reason, response):
    return dict(claim=claim, agrees=agrees, outcome=outcome, reason=reason, response=response)
NOCH = "No change of outcome."
results = [
 res("fig3a-psth-shape", True, "not_reproduced", "The lowest bin after the burst is 2.7 to 3.4 baseline SDs above baseline. The assumption is stated. Separately, the text says the average PSTH is over the 1,119 units while the cell counts shapes of 1114 units, and the outputs do not show which units the average uses.",
     "The cell now prints that the average is over all 1,119 units, 1,114 of them with a spike in the window, and that the per-unit shape counts use those 1,114; the conclusion and notes say so. " + NOCH),
 res("fig3b-ultrasound-increase-vs-sham", True, "reproduced", "5 of 5 SRFs hold under both B1 and B2. The pooled-units assumption is stated, and the session-level p values (0.11 to 0.50) are disclosed.", NOCH),
 res("fig3b-sham-no-increase", True, "reproduced", "Agreed (cell 29).", NOCH),
 res("fig3b-10hz-highest", True, "not_reproduced", "Agreed (cell 32).", NOCH),
 res("fig3b-75hz-least", True, "not_reproduced", "Agreed (cell 35).", NOCH),
 res("fig3b-control", True, "blocked", "Agreed, shown in cells 4, 7 and 10. The notes and cell 72 say the extra minutes lie between the end of an ultrasound session's 60 min block and the start of the sham part, but cell 12 shows no join near 60 min in these files (BH243_50sham has joins at 30.4, 97.3 and 127.5) and the post blocks run 66.9 to 71.4 min; the extra minutes are continuous with the post block, not a separate segment.",
     "The notes, the section on claims not tested and finding 9 now say the extra minutes run on from the post block with no join between. " + NOCH),
 res("control-vs-sham-firing", True, "blocked", "Agreed, shown in cells 4, 7 and 10.", NOCH),
 res("fig3c-increase-duration", True, "reproduced", "It holds in the variant without short post blocks too (E1 median 15 min). The claims file's criterion takes the median over all sessions with an elevated first bin, so it mixes the generally and occasionally groups: under E1, 9 of 21 sessions last 5 min and 9 last to the end, only 3 fall in 10 to 20 min, and the median over the sessions that end is 5 min. Occasionally sits poorly with 9 of 21.",
     "The analysis now uses only sessions whose post block is 55 min or more (see fig4ce-correlation-duration): E1 median 15 min, 6 of 15 to the end, measured 15. The cell now prints the median over the sessions that end (5 min under E1) and how many fall in 10 to 20 min (2); the notes and conclusion state the weakness, and it is asked of a reader in questions/ramachandran-2022.yaml. The criterion is applied as written. " + NOCH),
 res("fig4a-correlation-vs-sham", True, "not_reproduced", "Agreed, but fragile. The 10 Hz difference that decides it comes from BH256_10sham, which the record does not flag. That session fails G2 (ratio 1.46), has a single 10-min baseline bin and an 18.2-min post block. Under G2 the outcome would be partial, so the outcome rests on choosing G1 over G2 as well as on the length rule.",
     "The notes and the conclusion now flag BH256_10sham, its G2 failure, single baseline bin and short post block (printed in the claim cell), and say the outcome rests on the length rule and on G1 over G2. " + NOCH),
 res("fig4a-control-only-100hz", True, "blocked", "Agreed, shown in cells 4, 7 and 10.", NOCH),
 res("fig4a-100hz-highest", True, "partially_reproduced", "Agreed (cell 46). The notes cite corrected p 0.87 under B1 without the lock check, which the current outputs do not print; cell 19 gives only the count 4.",
     "The claim cell now prints 100 against 125 Hz without the lock check (uncorrected p 0.042, corrected 0.87 under B1 and 0.25 under B2). " + NOCH),
 res("fig4a-50hz-lowest", True, "partially_reproduced", "Agreed (cell 49).", NOCH),
 res("fig4a-direction-by-srf", True, "reproduced", "Agreed (cell 52).", NOCH),
 res("fig4b-significant-change-ratio", True, "reproduced", "Agreed (cell 55).", NOCH),
 res("fig4-mixed-changes", True, "partially_reproduced", "Agreed (cell 58).", NOCH),
 res("fig4ce-correlation-duration", False, "partially_reproduced", "The main reading gives 0.509, but it depends on the assumption that a case lasting through a short post block lasts to the end. That assumption is stated but not reasonable for blocks far shorter than 60 min: BH269_10sham (11.5 min), BH301_50sham (25.2) and BH249_50sham (28.5) count as lasting the session. Without the post blocks under 55 min the fraction is 0.444, inside the partial band only, and that variant is shown for one reading only. Unless some reading reaches 0.45 to 0.55 without those blocks, it rates this partially_reproduced. The pass also comes from 6 of 48 readings.",
     "The assumption is revised: both duration claims now use only the sessions whose post block is 55 min or more, and the cell runs all 48 readings that way. 8 of 48 meet the full criterion, among them (b) S1 and S2 with 5-min baselines, 5-min bins, E1 (0.460 and 0.451, median of the others 10 min) and S3 with E2 (0.489 for (b), 0.500 for (a)). As a reading reaches 0.45 to 0.55 without the short blocks, the condition the verifier set is met, and the verified outcome is kept, reproduced, with measured 0.46 and 10 min. The disagreement is recorded here; the notes say the first reading (S1, 10-min baseline) gives 0.444 and the pass is narrow."),
 res("fig4fh-few-neurons-drive-changes", True, "reproduced", "Agreed, with reservations. Reading R1 is stated. It rests on S3 and on a single 50 Hz session, BH246_50sham at 0.80; under S1 and S2 no 50 Hz session holds. Sham has hubs at a similar rate (3 of 22 sessions).",
     "The notes and the conclusion now say the outcome rests on S3, R1 and the single 50 Hz session BH246_50sham, and that sham has hubs at a similar rate. " + NOCH),
 res("correlation-75hz-least", True, "partially_reproduced", "Agreed (cell 67).", NOCH),
 res("large-correlation-change-with-firing-change", True, "reproduced", "Agreed, under F1, which is the claims file's own reading (cell 70).", NOCH),
]
for c in ("fig5-condition-levels-kept", "fig5b-100hz-l3-above-l5", "fig5c-50hz-no-layer-difference", "fig5d-sham-l5-not-significant"):
    results.append(res(c, True, "blocked", "Agreed, shown in cells 4, 7 and 10.", NOCH))
order = [o["claim"] for o in d["outcomes"]]
results.sort(key=lambda r: order.index(r["claim"]))
assert len(results) == 23 and len({r["claim"] for r in results}) == 23

d["verifications"].append(dict(
    date="2026-12-10", kind="agent",
    by=R1["by"],
    reviewed=("The full executed notebook of the first revision, the helper module tfus.py, the claims file and the attempt record, "
        "with the paper's full text. Besides the outcomes it found sentences the outputs did not support: the summary said every "
        "recording is deposited two or three times (BH274_75sham is deposited once) and that one copy of every recording is filed "
        "under 2021-11-03 (55 of 59), and the summary, README and finding 1 said the sham session is in every file of the rat where "
        "cell 12 finds a shared part in 55 of 59 files (none for BH252_100sham, BH265_75sham, BH279_100sham, BH280_100sham). In reply "
        "the finding cell now tests every file: three of those four files are their rat's only file, and BH252_100sham shares its sham "
        "part with BH252_50sham at a fraction (4%) below the layout helper's threshold, so all 56 files of rats with more than one file "
        "share it; the summary and README now give these counts. Its report is transcripts/ramachandran-2022/verifier-2-report.md."),
    results=results,
    findings=[dict(finding=1, agrees=True,
        reason=("Cell 8 shows BH249_100sham against BH249_125sham and BH249_50sham: at fixed lags of -73.7 s and -1967.9 s, 0.275 and "
            "0.290 of spikes fall on the same sample, against 0.002 at chance, exactly what the finding states for BH249. Cell 8 does not "
            "show the general statement (every file); cell 12 supports it for 55 of 59 files, and the statement should say 55 of 59 or "
            "name the exceptions. The finding gives no versions or fixed_in. Critical is right: one sham recording is deposited as two or "
            "three sessions inside files whose identifiers name different SRFs, nothing in the files says so, and an analysis that takes "
            "each file's sham part as a session counts sham recordings two or three times."),
        response=("Severity kept at critical. Cell finding-sham-shared now tests every file: all 56 files of the 27 rats with more than "
            "one file share a stretch with another file of the rat (at least 4% of spikes in the best 10 min against at most 0.3% at "
            "chance); the other three are their rat's only file. The statement now says so. The version cell now shows that both "
            "published versions and the draft hold the same asset ids, so the finding, and the other findings about the data, give "
            "versions 0.220820.1811 and 0.220927.0404."))]))
open(P, "w").write(yaml.safe_dump(d, sort_keys=False, width=115, allow_unicode=True))
EOF
python $TMPDIR/rec.py && python tools/entry.py check entries/ramachandran-2022 2>&1 | tail -5
```

```
Exit code 1
Thu Dec 10 04:50:48 UTC 2026
Traceback (most recent call last):
  File "/tmp/claude-1001/rec.py", line 38, in <module>
    rep(o, "notes", "give three of four with 10 Hz not differing, the partial outcome.'",
    ~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
        "give three of four with 10 Hz not differing, the partial outcome. So the outcome rests on the length rule and on choosing G1 over G2.'")
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/rec.py", line 6, in rep
    assert old in o[key], (o["claim"], key, old[:50]); o[key] = o[key].replace(old, new)
           ^^^^^^^^^^^^^
AssertionError: ('fig4a-correlation-vs-sham', 'notes', 'give three of four with 10 Hz not differing, the p')
```

**Agent calls Bash**

```bash
cd  sed -i "s/the partial outcome.'\",/the partial outcome.\",/; s/choosing G1 over G2.'\")/choosing G1 over G2.\")/" $TMPDIR/rec.py; python $TMPDIR/rec.py && python tools/entry.py check entries/ramachandran-2022 2>&1 | tail -5
```

```
0 error(s)
```

**Agent calls Bash**

```bash
cd  git diff --stat; grep -n "—\|rather" attempts/ramachandran-2022-02.yaml questions/ramachandran-2022.yaml entries/ramachandran-2022/README.md | head; python - <<'EOF'
import json, yaml, jsonschema
s = json.load(open("schemas/attempt.schema.json"))
d = yaml.safe_load(open("attempts/ramachandran-2022-02.yaml"))
jsonschema.validate(d, s); print("schema ok")
EOF
grep -n "attempt\|validate" tools/entry.py | grep -i "def \|schema" | head
```

```
warning: Not a git repository. Use --no-index to compare two paths outside a working tree
usage: git diff --no-index [<options>] <path> <path> [<pathspec>...]

Diff output format options
    -p, --patch           generate patch
    -s, --no-patch        suppress diff output
    -u                    generate patch
    -U, --unified[=<n>]   generate diffs with <n> lines context
    -W, --[no-]function-context
                          generate diffs with <n> lines context
    --raw                 generate the diff in raw format
    --patch-with-raw      synonym for '-p --raw'
    --patch-with-stat     synonym for '-p --stat'
    --numstat             machine friendly --stat
    --shortstat           output only the last line of --stat
    -X, --dirstat[=<param1>,<param2>...]
                          output the distribution of relative amount of changes for each sub-directory
    --cumulative          synonym for --dirstat=cumulative
    --dirstat-by-file[=<param1>,<param2>...]
                          synonym for --dirstat=files,<param1>,<param2>...
[... 114 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "verifications\|agrees" tools/entry.py | head; grep -c "—" entries/ramachandran-2022/reproduce_ramachandran_2022.ipynb; grep -o "rather[^\"]\{0,20\}" entries/ramachandran-2022/reproduce_ramachandran_2022.ipynb | head
```

```
417:        for r, rnd in enumerate(attempt.get("verifications") or [], 1):
425:        for rnd in (attempt.get("verifications") or [])[1:]:
427:                agreed[r["claim"]] = r.get("outcome") if r.get("agrees") else None
0
```

**Agent calls Bash**

```bash
cd  sed -n 405,450p tools/entry.py
```

```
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
                    report.error(where, f"verification round {r} reviews finding {item['finding']}, and the record "
                                        f"has {len(attempt.get('findings') or [])} findings")
        # The latest round that reviewed a claim decides it; a third round may review only some. Round 1
        # does not bind: the revision after it may change outcomes, and round 2 reviews them.
        agreed = {}
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python tools/entry.py all entries/ramachandran-2022 2>&1 | tail -3; date -u
```

```
0 error(s)
pass  reproduce_ramachandran_2022.ipynb  (173 s, reused)
reused the executed copies of 2026-12-10 04:49 UTC: nothing the run reads has changed since (hash 7a86bc2aed22). Nothing was executed and no environment was built; --fresh runs it again.
Thu Dec 10 04:51:22 UTC 2026
```

**Agent**

I've worked through every point in the round-2 report and re-run the entry, which passes `tools/entry.py check` and `all`. No outcome changed, and none needed a `proposed` change: 8 reproduced, 4 partially reproduced, 4 not reproduced, 7 blocked.

**fig4ce-correlation-duration, where the verifier disagreed (it would give partially reproduced).** I accepted that the assumption was unreasonable and revised it. Both duration claims (fig3c and fig4ce) now use only sessions whose post block is 55 min or more; the old analysis is shown as a variant. The verifier said it would rate the claim partial unless some reading reaches 0.45 to 0.55 without the short blocks. All 48 readings now run that way, and 8 of them meet the full criterion. For example, all ultrasound sessions with S1 and a 5-min baseline give 0.460, with a median of 10 min for the others. So I kept "reproduced", recorded the disagreement, and changed `measured` to 0.46 and 10 min. The notes say the pass is narrow: the first reading the criterion lists gives 0.444, which is only in the partial band.

**fig3c-increase-duration.** Under the revised rule it is still reproduced, with a median of 15 min (E1) and 6 of 15 sessions lasting to the end; `measured` is now 15. The notebook now prints the verifier's point about the criterion: the median over the sessions that end is 5 min, and only 2 fall in 10 to 20 min. The verifier called this a weakness of the claims file's criterion, so I left the claim unchanged and added it as a question for a reader in the new `questions/ramachandran-2022.yaml`.

**Notes, outputs and text corrected:**
- **fig4a-correlation-vs-sham:** the notes now say the 10 Hz difference rests on BH256_10sham. That session fails the stricter lock check G2, has one 10-min baseline bin and an 18.2-min post block, so the outcome depends on choosing G1 over G2. The claim cell prints these numbers.
- **fig4a-100hz-highest:** the claim cell now prints the "corrected p 0.87 (B1), 0.25 (B2)" that the notes quoted for 100 against 125 Hz without the lock check.
- **fig4fh:** the notes say the outcome rests on reading S3, reading R1 and the single 50 Hz session BH246_50sham, and that sham sessions have hubs at a similar rate (3 of 22).
- **fig3a:** the notebook now prints that the average PSTH covers all 1,119 units, 1,114 of them with a spike in the window. The per-unit counts use those 1,114.
- **Summary, README and finding 1:**
  - Duplicates: 58 recordings are deposited two or three times and BH274_75sham once.
  - Date: one copy of 55 of 59 recordings is filed under 2021-11-03.
  - Shared sham part: the finding cell now tests every file. All 56 files of the 27 rats with more than one file share the sham part; the other three files are their rat's only file. BH252_100sham does share it, at 4% of spikes, which is below the layout step's threshold.
- **fig3b-control notes, the notebook section on claims not tested, and finding 9:** the extra 6 to 29 min run on from the ultrasound session's post block with no join in between.

**Finding 1 (critical).** The verifier agreed it is critical. I kept the rating, made the statement precise as above, and recorded the review under the round's `findings`. The notebook now shows that both published versions and the draft hold identical asset IDs, so every finding about the data gives `versions` 0.220820.1811 and 0.220927.0404.

**Record.** Round 2 is under `verifications`, with the verifier's reasons in its words and my responses. I also added the verifier's round-1 point 7, which the round-1 entry had left out.

**Not done:** I did not change any claim's statement, expected values or criterion. Nothing is committed.

## End of run

60 turns, 13 minutes, $3.64 at API prices, result: success.
