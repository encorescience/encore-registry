# nwakamma-2024 · author-revise-1 · run 52977908564

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls . entries/nwakamma-2024 paper transcripts/nwakamma-2024 questions; wc docs/protocol.md transcripts/nwakamma-2024/* entries/nwakamma-2024/*; cat transcripts/nwakamma-2024/verifier-1-report.md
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
Thu Dec 31 14:15:45 UTC 2026
.:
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
[... 528 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/nwakamma-2024/{README.md,entry.yaml,requirements.in,restmtbi.py}; ls attempts | grep nwak; ls -R executed/ | head -30; ls questions | grep nwak; cat questions/README.md | head -60
```

```
<persisted-output>
Output too large (35KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/385dddf6-2754-4c0d-99f3-a87cec67dbba/tool-results/bcyex7ix4.txt

Preview (first 2KB):
# Nwakamma et al. (2024) from OPENNEURO:ds003522

Tests the findings of [Nwakamma et al. (2024)](https://doi.org/10.1089/neur.2024.0004) on
[OPENNEURO:ds003522](https://openneuro.org/datasets/ds003522/versions/1.1.0), snapshot 1.1.0: resting EEG
with eyes closed in 44 people with a recent mild traumatic brain injury (mTBI) and 26 controls, and
executive function scores of 58 and 32. The paper has 56 and 32 for both.

| Claim | Outcome |
|---|---|
| table1-cohort-matched | reproduced |
| table1-education-differs | reproduced |
| supptable1-preprocessing-quality | reproduced |
| suppfig1-model-fit | reproduced (assumption) |
| aperiodic-whole-brain-no-difference | reproduced |
| aperiodic-fp-no-difference | reproduced |
| peak-counts | not reproduced (assumption) |
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/nwakamma-2024*.yaml
```

```
<persisted-output>
Output too large (43KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/385dddf6-2754-4c0d-99f3-a87cec67dbba/tool-results/bd02gnc5d.txt

Preview (first 2KB):
schema_version: 3
id: nwakamma-2024-01
datasets:
- archive: openneuro
  id: ds003522
  version: 1.1.0
  doi: 10.18112/openneuro.ds003522.v1.1.0
  relation: primary
paper: doi:10.1089/neur.2024.0004
date: 2026-12-31
entry: nwakamma-2024
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('entries/nwakamma-2024/reproduce_nwakamma_2024.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"\n##### {i} {c['cell_type']} {c.get('id')} {c['metadata'].get('tags')}")
    print(''.join(c['source']))
E
```

```
<persisted-output>
Output too large (54.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/385dddf6-2754-4c0d-99f3-a87cec67dbba/tool-results/bvti9nzfu.txt

Preview (first 2KB):
##### 0 markdown c000 None
# Reproducing Nwakamma et al. (2024) from OPENNEURO:ds003522

**Paper.** Nwakamma MC, Stillman AM, Gabard-Durnam LJ, Cavanagh JF, Hillman CH, Morris TP (2024). Slowing of parameterized resting-state electroencephalography after mild traumatic brain injury. *Neurotrauma Reports* 5(1):448-461. [doi:10.1089/neur.2024.0004](https://doi.org/10.1089/neur.2024.0004). The claims file was written from the version of record (PubMed Central, PMC11044859) and its supplement.

**Dataset.** [OPENNEURO:ds003522](https://openneuro.org/datasets/ds003522/versions/1.1.0), snapshot 1.1.0, DOI 10.18112/openneuro.ds003522.v1.1.0. The paper gives the accession number and no version. 1.1.0 is the most recent of the two snapshots; 1.0.0 differs only in `CHANGES` and `dataset_description.json` (first cell). The identifier of each file read is printed at the end.

**What the dataset holds.** Auditory oddball recordings with rest, for 44 mTBI and 26 control participants at session 1, one of the controls filed twice, and 25 people with chronic TBI, whom the paper does not use. Demographics and the EXAMINER scores of all three sessions are in `code/BigAgg_4BIDS.xlsx`, for 58 mTBI and 32 control participants. EEG claims are tested on the 70 participants with a recording, and claims on demographics and cognition on the sheet.

**Method.** HAPPE is a MATLAB pipeline. The steps the paper lists are written again in Python in `restmtbi.py` from HAPPE's code at commit 80a389a, the one the claims file read. FOOOF 1.0.0 is used itself. No data from outside the dataset are used.

...
</persisted-output>
```

**Agent calls Bash**

```bash
cat claims/nwakamma-2024.yaml
```

```
<persisted-output>
Output too large (53.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/385dddf6-2754-4c0d-99f3-a87cec67dbba/tool-results/b1vfgj3ul.txt

Preview (first 2KB):
# Claims for Nwakamma, Stillman, Gabard-Durnam, Cavanagh, Hillman & Morris (2024), "Slowing of
# Parameterized Resting-State Electroencephalography After Mild Traumatic Brain Injury",
# Neurotrauma Reports 5(1):448-461, doi:10.1089/neur.2024.0004, on OPENNEURO:ds003522.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md.
#
# Text read. paper/10.1089-neur.2024.0004.txt, the version of record as served by PubMed Central
# (PMC11044859, JATS flattened), with main text, Methods, figure legends and Tables 1 to 3, and
# paper/10.1089-neur.2024.0004.supp-Suppl_Data.pdf, the supplement (3 pages, with Supplementary
# Table 1, Supplementary Figures 1 to 3, the text of S2, and a relative power table headed "Table 2",
# which the main text calls Supplementary Table S2). No PDF of the main article was supplied, so
# Figures 1 to 4 were read from their legends only; their numbers are in the text and tables. The
# supplement is not in the .txt file, so tools/claims_check.py run on the .txt alone cannot find
# values printed only there (Supplementary Tables 1 and 2, Supplementary Figure 3). They were read
# from the PDF. Findings that only the supplement states carry `inferred` and not `quote`.
# The Discussion sends the reader to the supplement for the loss of participants at month 4; the
[... 12 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/385dddf6-2754-4c0d-99f3-a87cec67dbba/tool-results/bvti9nzfu.txt",
 "allow_large": true
}
```

```
1	
2	##### 0 markdown c000 None
3	# Reproducing Nwakamma et al. (2024) from OPENNEURO:ds003522
4	
5	**Paper.** Nwakamma MC, Stillman AM, Gabard-Durnam LJ, Cavanagh JF, Hillman CH, Morris TP (2024). Slowing of parameterized resting-state electroencephalography after mild traumatic brain injury. *Neurotrauma Reports* 5(1):448-461. [doi:10.1089/neur.2024.0004](https://doi.org/10.1089/neur.2024.0004). The claims file was written from the version of record (PubMed Central, PMC11044859) and its supplement.
6	
7	**Dataset.** [OPENNEURO:ds003522](https://openneuro.org/datasets/ds003522/versions/1.1.0), snapshot 1.1.0, DOI 10.18112/openneuro.ds003522.v1.1.0. The paper gives the accession number and no version. 1.1.0 is the most recent of the two snapshots; 1.0.0 differs only in `CHANGES` and `dataset_description.json` (first cell). The identifier of each file read is printed at the end.
8	
9	**What the dataset holds.** Auditory oddball recordings with rest, for 44 mTBI and 26 control participants at session 1, one of the controls filed twice, and 25 people with chronic TBI, whom the paper does not use. Demographics and the EXAMINER scores of all three sessions are in `code/BigAgg_4BIDS.xlsx`, for 58 mTBI and 32 control participants. EEG claims are tested on the 70 participants with a recording, and claims on demographics and cognition on the sheet.
10	
11	**Method.** HAPPE is a MATLAB pipeline. The steps the paper lists are written again in Python in `restmtbi.py` from HAPPE's code at commit 80a389a, the one the claims file read. FOOOF 1.0.0 is used itself. No data from outside the dataset are used.
12	
13	**Random numbers.** One step draws them: HAPPE's bad channel detection picks random subsets of channels after resetting MATLAB's generator to its default. That fixed stream is used for the main result, as numpy gives the same one. The whole analysis is repeated with the claim's seed (`zlib.crc32(b"nwakamma-2024/fig2-fp-alpha-frequency-slower")`) and that plus 1000, 2000, 3
[... 839 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/nwakamma-2024/restmtbi.py",
 "allow_large": true
}
```

```
1	"""Loading OPENNEURO:ds003522 and the resting EEG measures of Nwakamma et al. (2024).
2	
3	Where the parameters come from:
4	- "claims A" to "claims F": the parts of the header of claims/nwakamma-2024.yaml, which cite the
5	  paper (doi:10.1089/neur.2024.0004) and the code of the packages it names.
6	- HAPPE: github.com/PINE-Lab/HAPPE at commit 80a389a31a81a5446067df59542a7dddf3d17388 (version 3.3),
7	  including the EEGLAB 2022.0 functions it bundles. HAPPE is MATLAB; the steps the paper lists are
8	  written again here in Python from that code. Each function names the file it follows.
9	- FOOOF 1.0.0, the version the paper names, is used itself.
10	
11	What could not be read from code, as MATLAB's own `wdenoise` is closed: its Bayes method is taken as
12	the empirical Bayes thresholding of Johnstone and Silverman (2004) that its documentation cites, with
13	the Cauchy prior and the noise of each level from the median absolute deviation; the signal extension
14	at the edges is symmetric, MATLAB's default. These are standard choices.
15	"""
16	import io
17	import json
18	import os
19	import time
20	import warnings
[... 626 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/385dddf6-2754-4c0d-99f3-a87cec67dbba/tool-results/bd02gnc5d.txt",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: nwakamma-2024-01
3	datasets:
4	- archive: openneuro
5	  id: ds003522
6	  version: 1.1.0
7	  doi: 10.18112/openneuro.ds003522.v1.1.0
8	  relation: primary
9	paper: doi:10.1089/neur.2024.0004
10	date: 2026-12-31
11	entry: nwakamma-2024
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 667 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la executed executed/* | head -40; tail -35 entries/nwakamma-2024/README.md; cat entries/nwakamma-2024/entry.yaml; grep -l verifications attempts/*.yaml | head -3; ls schemas; nproc; free -g | head -2
```

```
executed:
total 12
drwxr-xr-x  3 runner runner 4096 Dec 31 14:15 .
drwxr-xr-x 21 runner runner 4096 Dec 31 14:15 ..
drwxr-xr-x  3 runner runner 4096 Dec 31 13:25 nwakamma-2024

executed/nwakamma-2024:
total 288
drwxr-xr-x 3 runner runner   4096 Dec 31 13:25 .
drwxr-xr-x 3 runner runner   4096 Dec 31 14:15 ..
-rw-r--r-- 1 runner runner    321 Dec 31 13:25 .clean-run.json
drwxr-xr-x 5 runner runner   4096 Dec 31 13:03 .venv
-rw-r--r-- 1 runner runner 270487 Dec 31 13:25 reproduce_nwakamma_2024.ipynb
-rw-r--r-- 1 runner runner    175 Dec 31 13:25 result.json
| table2-fp-other-periodic-no-difference | reproduced |
| suppfig3-frontal-electrodes-drive | not reproduced (assumption) |
| alpha-slowing-outside-canonical-band | reproduced |
| supp-theta-power-increased | reproduced |
| supp-fp-beta1-power-decreased | partially reproduced |
| supp-other-relative-power-no-difference | reproduced |
[... 61 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/385dddf6-2754-4c0d-99f3-a87cec67dbba/tool-results/b1vfgj3ul.txt",
 "allow_large": true
}
```

```
1	# Claims for Nwakamma, Stillman, Gabard-Durnam, Cavanagh, Hillman & Morris (2024), "Slowing of
2	# Parameterized Resting-State Electroencephalography After Mild Traumatic Brain Injury",
3	# Neurotrauma Reports 5(1):448-461, doi:10.1089/neur.2024.0004, on OPENNEURO:ds003522.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
5	# protocol as stated in docs/protocol.md.
6	#
7	# Text read. paper/10.1089-neur.2024.0004.txt, the version of record as served by PubMed Central
8	# (PMC11044859, JATS flattened), with main text, Methods, figure legends and Tables 1 to 3, and
9	# paper/10.1089-neur.2024.0004.supp-Suppl_Data.pdf, the supplement (3 pages, with Supplementary
10	# Table 1, Supplementary Figures 1 to 3, the text of S2, and a relative power table headed "Table 2",
11	# which the main text calls Supplementary Table S2). No PDF of the main article was supplied, so
12	# Figures 1 to 4 were read from their legends only; their numbers are in the text and tables. The
13	# supplement is not in the .txt file, so tools/claims_check.py run on the .txt alone cannot find
14	# values printed only there (Supplementary Tables 1 and 2, Supplementary Figure 3). They were read
15	# from the PDF. Findings that only the supplement states carry `inferred` and not `quote`.
16	# The Discussion sends the reader to the supplement for the loss of participants at month 4; the
17	# supplement supplied has no such table.
18	#
19	# Code read. The paper links no analysis code ("custom-written scripts within MATLAB 2020b" and a
20	# JupyterLab notebook are not shared). The two public packages it names were read for defaults.
[... 969 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dump.py <<'E'
import json,sys
nb=json.load(open('executed/nwakamma-2024/reproduce_nwakamma_2024.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code': continue
    t=''
    for o in c['outputs']:
        t+=''.join(o.get('text',[])) if 'text' in o else ('<IMG>' if 'image/png' in o.get('data',{}) else ''.join(o.get('data',{}).get('text/plain',[]))) if o['output_type']!='error' else str(o)
    print(f"\n##### {i} {c['metadata'].get('tags')}\n{t}")
E
python3 $TMPDIR/dump.py > $TMPDIR/out1.txt; wc $TMPDIR/out1.txt; cat executed/nwakamma-2024/result.json executed/nwakamma-2024/.clean-run.json
```

```
1224  10805 100055 /tmp/claude-1001/out1.txt
{
 "entry": "nwakamma-2024",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_nwakamma_2024.ipynb",
   "ok": true,
   "seconds": 1336,
   "error": null
  }
 ]
}
{
 "entry": "nwakamma-2024",
 "hash": "035e6727608d5ae384a9998bef1161f2c9e297f510bb51980adca56e42fad44e",
 "finished": 1798723534,
 "results": [
  {
   "notebook": "reproduce_nwakamma_2024.ipynb",
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -A40 '"verifications"' schemas/attempt.schema.json | head -120; python3 - <<'E'
import glob,re
c=0
for f in sorted(glob.glob('attempts/*.yaml'),reverse=True):
    s=open(f).read()
    if 'pilot-20' in s and '\nverifications:' in s:
        i=s.index('\nverifications:'); print(f); print(s[i:i+3500]); c+=1
        if c==1: break
E
```

```
400:    "verifications": {
401-      "type": "array",
402-      "items": {
403-        "type": "object",
404-        "additionalProperties": false,
405-        "required": [
406-          "date",
407-          "kind",
408-          "by",
409-          "results"
410-        ],
411-        "properties": {
412-          "date": {
413-            "type": "string",
414-            "format": "date"
415-          },
416-          "kind": {
417-            "enum": [
418-              "agent",
419-              "person",
[... 72 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/out1.txt",
 "limit": 420,
 "allow_large": true
}
```

```
1	
2	##### 1 None
3	files in 1.1.0: 1670 ; names whose content differs from 1.0.0: ['CHANGES', 'dataset_description.json']
4	
5	
6	##### 3 ['sanity']
7	participants.tsv, Group 0 mTBI, 1 control, 2 chronic TBI: {0: 44, 1: 27, 2: 25}
8	rows of code/BigAgg_4BIDS.xlsx: 93 ; without age or scores: [3008, 3022]
9	
10	The sheet's own list of excluded participants (URSI):
11	   22988 = [3053]  Control with history of multiple TBIs. Assessment was discontinued part way through and participant was disenrolled. Completed all of COINS except handedness. Completed EEG. Did not complete MRI or neuropsych.
12	   29316 = [3022]  Participant came to assessment in neckbrace, which prevented MRI and completion of EEG. Participant was disenrolled. Completed all of COINS and neuropsych and part of EEG, but data was not scored or entered in COINS. 
13	   48884 = [3008]  Participant was sent home 1 hour into assessment due to leg pain. New tattoo upon return prevented MRI. Participant was disenrolled. Only has partial EEG data.
14	   69117 = [3004]  No LOC
15	   89125 = [3056]  No LOC
16	   71657 = [3024]  Pre-existing TBI
17	    8749 = [3034]  Intervening TBI between S2 and S3
18	   65271 = [3072]  >14 days post-injury
19	   96019 = [3082]  >14 days post-injury
20	   92041 = [3084]  >14 days post-injury
[... 400 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 420,1130p $TMPDIR/out1.txt | cut -c1-260
```

```
<persisted-output>
Output too large (58.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/385dddf6-2754-4c0d-99f3-a87cec67dbba/tool-results/byo2zuvn1.txt

Preview (first 2KB):
 first block only      38     22      3.153     3.443     0.052 -0.304 0.406 0.770     0.255
  last block only      41     24      3.426     3.996     0.333 -0.010 0.711 0.067     0.274
      0.5 Hz grid      41     26      3.031     3.519     0.230 -0.094 0.572 0.172     0.228
mean of log power      41     24      3.963     4.391     0.155 -0.181 0.511 0.375     0.239
  fit per channel      43     25      3.352     3.601     0.523 -0.217 1.343 0.183     0.305
           seed 1      40     22      3.170     4.158     0.482  0.111 0.900 0.015     0.316
           seed 2      40     22      3.193     4.169     0.492  0.112 0.918 0.015     0.312
           seed 3      40     22      3.234     4.195     0.479  0.106 0.900 0.017     0.300
           seed 4      40     22      3.254     4.156     0.455  0.085 0.869 0.021     0.295
           seed 5      40     22      3.268     4.161     0.446  0.080 0.855 0.022     0.294

significant (p < 0.05) under each reading: {'main': ['beta_sd'], 'within segments': ['alpha_cf'], 'line noise first': ['beta_sd'], '63 scalp channels': ['alpha_cf', 'beta_sd'], 'CPz restored': ['alpha_cf', 'beta_sd'], 'first block only': [], 'last block only':
VEOG counted in the whole brain, p: {'alpha_cf': np.float64(0.062), 'alpha_pw': np.float64(0.429), 'alpha_sd': np.float64(0.498), 'beta_cf': np.float64(0.679), 'beta_pw': np.float64(0.238), 'beta_sd': np.float64(0.022)}
Gaussian height for the power, p: {'alpha_gpw': np.float64(0.405), 'beta_gpw': np.float64(0.183)}
FOOOF's bandwidth (twice the SD), means of alpha and beta: [[3.26, 6.53], [2.97, 8.36]]

[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
which Rscript octave matlab; python3 - <<'E'
import re
s=open('paper/10.1089-neur.2024.0004.txt').read()
for k in ['Cook','overlap','1 Hz','influential','new head','subsequent','loss of consc','Relative','relative','resolution','frontal elec','history of']:
    for m in re.finditer(k,s): print(k,'::',s[max(0,m.start()-250):m.end()+250].replace('\n',' '),'\n')
E
```

Result: not kept, because it reads the paper's text.

**Agent**

The verifier's 25 outcomes match mine, so this round is mostly added checks and caveats. I'll read the remaining outputs, then add its sensitivity runs.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/out1.txt",
 "offset": 436,
 "limit": 420,
 "allow_large": true
}
```

```
436	
437	##### 54 ['claim:fig2-fp-alpha-frequency-slower']
438	
439	FP, alpha_cf   paper: 9.760, 10.476, log odds 0.592 (0.131 to 1.136), p 0.020
440	          reading  mTBI n  ctl n  mTBI mean  ctl mean  log odds    low  high     p  max Cook
441	             main      44     25      9.837    10.476     0.699  0.158 1.374 0.023     0.302
442	  within segments      44     26      9.861    10.547     0.694  0.171 1.352 0.020     0.302
443	 line noise first      44     25      9.838    10.483     0.700  0.159 1.375 0.023     0.303
444	63 scalp channels      44     25      9.837    10.476     0.698  0.158 1.373 0.023     0.302
445	     CPz restored      44     25      9.837    10.474     0.697  0.157 1.370 0.023     0.302
446	 first block only      43     26      9.834    10.509     0.595  0.070 1.235 0.043     0.315
447	  last block only      44     25      9.958    10.327     0.259 -0.139 0.714 0.223     0.239
448	      0.5 Hz grid      44     26      9.823    10.651     0.723  0.211 1.380 0.015     0.300
449	mean of log power      44     25      9.890    10.435     0.556  0.074 1.134 0.037     0.306
450	  fit per channel      44     26      9.891    10.521     0.811  0.204 1.535 0.016     0.272
451	           seed 1      44     25      9.838    10.474     0.696  0.156 1.371 0.023     0.302
452	           seed 2      44     25      9.837    10.475     0.698  0.157 1.373 0.023     0.302
453	           seed 3      44     25      9.844    10.478     0.686  0.151 1.351 0.024     0.304
454	           seed 4      44     25      9.838    10.474     0.694  0.155 1.367 0.024     0.302
455	           seed 5      44     25      9.839    10.475     0.692  0.154 1.364 0.024     0.302
[... 400 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/out1.txt",
 "offset": 856,
 "limit": 160,
 "allow_large": true
}
```

```
856	seed 4             canonical, control minus mTBI: iaf8 0.367 Hz p 0.081, iaf9 0.247 Hz p 0.218; parameterized 0.431 Hz p 0.059
857	seed 5             canonical, control minus mTBI: iaf8 0.367 Hz p 0.081, iaf9 0.247 Hz p 0.218; parameterized 0.421 Hz p 0.063
858	
859	
860	##### 83 ['claim:fp-alpha-slowing-more-pronounced']
861	FP (paper: 0.716 against 0.420 Hz, 0.592 against 0.529)
862	  main               parameterized 0.640 Hz, log odds 0.699; canonical iaf8 0.322 Hz, 0.399, iaf9 0.201 Hz, 0.351
863	  within segments    parameterized 0.686 Hz, log odds 0.694; canonical iaf8 0.414 Hz, 0.509, iaf9 0.271 Hz, 0.455
864	  line noise first   parameterized 0.646 Hz, log odds 0.700; canonical iaf8 0.360 Hz, 0.402, iaf9 0.240 Hz, 0.357
865	  63 scalp channels  parameterized 0.639 Hz, log odds 0.698; canonical iaf8 0.322 Hz, 0.399, iaf9 0.201 Hz, 0.351
866	  CPz restored       parameterized 0.637 Hz, log odds 0.697; canonical iaf8 0.322 Hz, 0.399, iaf9 0.201 Hz, 0.351
867	  first block only   parameterized 0.675 Hz, log odds 0.595; canonical iaf8 0.551 Hz, 0.647, iaf9 0.453 Hz, 0.696
868	  last block only    parameterized 0.369 Hz, log odds 0.259; canonical iaf8 0.107 Hz, 0.202, iaf9 0.156 Hz, 0.216
869	  0.5 Hz grid        parameterized 0.828 Hz, log odds 0.723; canonical iaf8 0.506 Hz, 0.616, iaf9 0.385 Hz, 0.655
870	  seed 1             parameterized 0.636 Hz, log odds 0.696; canonical iaf8 0.322 Hz, 0.399, iaf9 0.201 Hz, 0.351
871	  seed 2             parameterized 0.637 Hz, log odds 0.698; canonical iaf8 0.322 Hz, 0.399, iaf9 0.201 Hz, 0.351
872	  seed 3             parameterized 0.634 Hz, log odds 0.686; canonical iaf8 0.322 Hz, 0.399, iaf9 0.201 Hz, 0.351
873	  seed 4             parameterized 0.636 Hz, log odds 0.694; canonical iaf8 0.322 Hz, 0.399, iaf9 0.201 Hz, 0.351
874	  seed 5             parameterized 0.636 Hz, log odds 0.692; canonical iaf8 0.322 Hz, 0.399, iaf9 0.201 Hz, 0.351
875	whole (paper: 0.374 against 0.406 Hz, 0.407 against 0.556)
[... 140 more lines not kept]
```

**Agent calls Bash**

```bash
ls executed/nwakamma-2024/.venv/bin | head -30; python3 - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json'))
v=s['properties']['verifications']['items']['properties']
print(json.dumps(v,indent=1)[:4500])
E
grep -n "len\|max_len\|chars" tools/entry.py | head -40
```

```
activate
activate.bat
activate.csh
activate.fish
activate.nu
activate.ps1
activate.xsh
activate_this.py
deactivate.bat
debugpy
debugpy-adapter
f2py
fonttools
idna
ipython
ipython3
jsonschema
jupyter
jupyter-dejavu
jupyter-execute
[... 121 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/patch1.py <<'E'
p='entries/nwakamma-2024/restmtbi.py'
s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a)
    s=s.replace(a,b)
r('''at the edges is symmetric, MATLAB's default. These are standard choices.
"""''','''at the edges is symmetric, MATLAB's default. These are standard choices. This step has not been compared
with MATLAB's or HAPPE's output. Two runs, "universal" (a higher, fixed threshold in its place) and
"no_wavelet" (the step left out), show how far the results depend on it; neither is a reading of the paper.
"""''')
r('''def wavelet_clean(x):
    """happe_wavThresh.m: wdenoise with bior4.4, level 9, Bayes, Hard, LevelDependent gives the artifact, which is
    subtracted. The approximation (below about 0.5 Hz) is part of the artifact."""''','''def wavelet_clean(x, rule="bayes"):
    """happe_wavThresh.m: wdenoise with bior4.4, level 9, Bayes, Hard, LevelDependent gives the artifact, which is
    subtracted. The approximation (below about 0.5 Hz) is part of the artifact. rule "universal" puts the threshold
    sqrt(2 log n) of Donoho and Johnstone in place of the Bayes one, as a test of how much the threshold matters."""''')
r('''                coef[j] = np.where(abs(d) > _bayes_threshold(d / sd) * sd, d, 0)''','''                limit = _bayes_threshold(d / sd) if rule == "bayes" else np.sqrt(2 * np.log(x.shape[1]))
                coef[j] = np.where(abs(d) > limit * sd, d, 0)''')
r('''cpz=False, key="both"):''','''cpz=False, key="both", wavelet="bayes"):''')
r('''        y, clean = y[:channels], clean[:channels]
''','''        if wavelet != "bayes":
            clean = y if wavelet == "none" else wavelet_clean(y, wavelet)
        y, clean = y[:channels], clean[:channels]
''')
r('''        run("last", raw[-1:], 64, key="last")
''','''        run("last", raw[-1:], 64, key="last")
        run("universal", raw, 64, wavelet="universal")
        run("no_wavelet", raw, 64, wavelet="none")
''')
r('''grid=1.0, form="sum", by_channel=False):''','''grid=1.0, form="sum", by_channel=False,
              how="mean"):''')
r('''    9 to 12 Hz (iaf9) (claims E). form: 'sum' or 'trapz'."""
    p = region_power(person, run, region, welch)
''','''    9 to 12 Hz (iaf9) (claims E). form: 'sum' or 'trapz'. how: 'mean' of linear power over the channels or 'log', the
    mean of log power (claims B3)."""
    p = region_power(person, run, region, welch)
    if how == "log":
        p = 10 ** np.log10(p).mean(0, keepdims=True)
''')
r('''def fooof_fit(freqs, power):
''','''def peaks(freqs, power):
    """Every peak of the same fit, as (centre frequency, height above the aperiodic fit)."""
    from fooof import FOOOF
    fm = FOOOF((2, 12), 8, 0, 2, "fixed", verbose=False)
    fm.fit(freqs, power, [1, 50])
    return [(round(float(c), 2), round(float(h), 2)) for c, h, _ in fm.peak_params_]


def fooof_fit(freqs, power):
''')
open(p,'w').write(s)
E
python3 $TMPDIR/patch1.py
cat > $TMPDIR/cache.py <<'E'
import sys,time,zlib,pickle,os
sys.path.insert(0,'entries/nwakamma-2024')
import restmtbi as R
t=time.time()
if __name__=='__main__':
    files=R.list_files(); part,people,notes=R.load_people(files)
    subs=[s for s,g in zip(part.participant_id,part.Group) if g<2 and s!='sub-027']
    n=int(sys.argv[1]); subs=subs[:n] if n else subs
    S=zlib.crc32(b"nwakamma-2024/fig2-fp-alpha-frequency-slower")
    d=R.process_all(files,subs,seeds=[S+1000*k for k in range(5)])
    pickle.dump((files,part,people,notes,subs,d),open(os.environ['TMPDIR']+f'/data{n}.pkl','wb'))
    print(len(d),time.time()-t)
E
date -u; executed/nwakamma-2024/.venv/bin/python $TMPDIR/cache.py 4; ls -la $TMPDIR
```

```
Thu Dec 31 14:16:52 UTC 2026
4 80.1121392250061
total 5824
drwx------  3 runner runner     4096 Dec 31 14:15 -home-runner-work--temp
drwx------  3 runner runner     4096 Dec 31 14:15 -home-runner-work-encore-registry-encore-registry
drwx------  6 runner runner     4096 Dec 31 14:18 .
drwxrwxrwt 17 nobody nogroup    4096 Dec 31 14:16 ..
drwxr-xr-x  2 runner runner       40 Dec 31 14:16 bash-edit-diff
-rw-r--r--  1 runner runner      599 Dec 31 14:16 cache.py
-rw-r--r--  1 runner runner  5825987 Dec 31 14:18 data4.pkl
-rw-r--r--  1 runner runner      456 Dec 31 14:16 dump.py
-rw-r--r--  1 runner runner   100055 Dec 31 14:16 out1.txt
-rw-r--r--  1 runner runner     2902 Dec 31 14:16 patch1.py
drwx------  2 runner runner     4096 Dec 31 14:15 plugin-tool-staging
```

**Agent**

At this rate all 70 participants would take over 20 minutes. I'll profile one participant first, since a safe speed-up would also shorten the entry itself.

**Agent calls Bash**

```bash
cat > $TMPDIR/prof.py <<'E'
import sys,os,pickle,cProfile,pstats
sys.path.insert(0,'entries/nwakamma-2024')
import restmtbi as R
files,part,people,notes,subs,d=pickle.load(open(os.environ['TMPDIR']+'/data4.pkl','rb'))
p=cProfile.Profile(); p.enable()
R.process(files,subs[0],seeds=[1,2])
p.disable(); pstats.Stats(p).sort_stats('tottime').print_stats(14)
E
timeout 170 executed/nwakamma-2024/.venv/bin/python $TMPDIR/prof.py | tail -25
```

```
3535162 function calls (3534836 primitive calls) in 39.675 seconds

   Ordered by: internal time
   List reduced from 1434 to 14 due to restriction <14>

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
     3455    9.532    0.003    9.532    0.003 {method 'partition' of 'numpy.ndarray' objects}
       92    7.095    0.077    7.212    0.078 entries/nwakamma-2024/restmtbi.py:159(project)
       20    6.325    0.316   19.387    0.969 entries/nwakamma-2024/restmtbi.py:244(_bad_by_neighbours)
        4    2.570    0.643    9.879    2.470 entries/nwakamma-2024/restmtbi.py:141(clean_line)
      600    1.899    0.003    1.920    0.003 entries/nwakamma-2024/restmtbi.py:204(g)
      583    1.497    0.003    1.497    0.003 {method 'copy' of 'numpy.ndarray' objects}
     1276    1.358    0.001    1.358    0.001 {built-in method numpy._core._multiarray_umath.correlate}
    39982    1.068    0.000    3.418    0.000 executed/nwakamma-2024/.venv/lib/python3.13/site-packages/scipy/stats/_distn_infrastructure.py:2135(cdf)
     5064    0.793    0.000    0.793    0.000 {method 'read' of '_ssl._SSLSocket' objects}
   131748    0.530    0.000    0.530    0.000 {method 'reduce' of 'numpy.ufunc' objects}
     1151    0.510    0.000    0.601    0.001 entries/nwakamma-2024/restmtbi.py:324(_surprise)
     2851    0.452    0.000    0.452    0.000 {built-in method scipy.fft._duccfft.pyduccfft.r2c}
       34    0.379    0.011    0.988    0.029 executed/nwakamma-2024/.venv/lib/python3.13/site-packages/scipy/signal/_short_time_fft.py:1173(stft_detrend)
    40038    0.354    0.000    0.456    0.000 executed/nwakamma-2024/.venv/lib/python3.13/site-packages/numpy/lib/_stride_tricks_impl.py:447(_broadcast_to)
```

**Agent calls Bash**

```bash
cat > $TMPDIR/patch2.py <<'E'
p='entries/nwakamma-2024/restmtbi.py'
s=open(p).read()
a='''        bad = bad_channels(y, xyz[:channels], seed)
        r = _finish(clean, xyz[:channels], bad, lengths, cpz)
'''
assert s.count(a)==1
s=s.replace(a,'''        if (key, channels, seed) not in found:         # the same data and random subsets give the same channels
            found[key, channels, seed] = bad_channels(y, xyz[:channels], seed)
        bad = found[key, channels, seed]
        r = _finish(clean, xyz[:channels], bad, lengths, cpz)
''')
s=s.replace('''    done = {}

    def run(''','''    done, found = {}, {}

    def run(''')
s=s.replace('''def process(files, sub, seeds=(), variants=True):''','''def process(files, sub, seeds=(), variants=True):''')
a='''        run("universal", raw, 64, wavelet="universal")
        run("no_wavelet", raw, 64, wavelet="none")
'''
assert s.count(a)==1
s=s.replace(a,'').replace('''    run("main", raw, 64)
''','''    run("main", raw, 64)
    run("universal", raw, 64, wavelet="universal")
    run("no_wavelet", raw, 64, wavelet="none")
''')
open(p,'w').write(s)
E
python3 $TMPDIR/patch2.py
cat > $TMPDIR/cachemain.py <<'E'
import sys,time,pickle,os
sys.path.insert(0,'entries/nwakamma-2024')
import restmtbi as R
from concurrent.futures import ProcessPoolExecutor
if __name__=='__main__':
    t=time.time(); T=os.environ['TMPDIR']
    files,part,people,notes,_,d4=pickle.load(open(T+'/data4.pkl','rb'))
    subs=[s for s,g in zip(part.participant_id,part.Group) if g<2 and s!='sub-027']
    with ProcessPoolExecutor(4) as ex:
        js=[ex.submit(R.process,{k:v for k,v in files.items() if k.startswith(s+'/ses-01')},s,(),False) for s in subs]
        d={j.result()['sub']:j.result() for j in js}
    import numpy as np
    print('same as before the cache:',all(np.array_equal(d[s]['runs']['main']['spectra'][w],d4[s]['runs']['main']['spectra'][w]) for s in d4 for w in ('joined','within')))
    pickle.dump((files,part,people,notes,subs,d),open(T+'/main70.pkl','wb'))
    print(len(d),time.time()-t)
E
executed/nwakamma-2024/.venv/bin/python $TMPDIR/cachemain.py
```

```
same as before the cache: True
70 226.1920759677887
```

**Agent**

The cached version gives identical spectra. Now I'll write the new analyses against that cached data.

**Agent calls Bash**

```bash
grep -n "tags\|claim:" tools/entry.py | head -30
cat > $TMPDIR/edit1.py <<'E'
import json
P='entries/nwakamma-2024/reproduce_nwakamma_2024.ipynb'
nb=json.load(open(P)); C={c['id']:c for c in nb['cells']}
src=lambda i:''.join(C[i]['source'])
def put(i,s): C[i]['source']=s.splitlines(True)
def rep(i,a,b,n=1):
    s=src(i); assert s.count(a)==n,(i,s.count(a),a); put(i,s.replace(a,b))
def after(i,new,kind,s,tags=None):
    k=[c['id'] for c in nb['cells']].index(i)
    c={'cell_type':kind,'id':new,'metadata':({'tags':tags} if tags else {}),'source':s.strip('\n').splitlines(True)}
    if kind=='code': c.update(execution_count=None,outputs=[])
    nb['cells'].insert(k+1,c); C[new]=c

rep('c023','''SEEDS = {''','''WAVELET = {"universal threshold": {"run": "universal"}, "no wavelet step": {"run": "no_wavelet"}}     # not readings, see the last section
SEEDS = {''')
rep('c023','''**{**READ, **SEEDS}[name])''','''**{**READ, **SEEDS, **WAVELET}[name])''')
rep('c023','''def usable(name, region):
    f = fits(name, region)
    return who.join(f)[f.r2 >= 0.95]
''','''def usable(name, region, omit=()):
    f = fits(name, region)
    return who.join(f)[f.r2 >= 0.95].drop(list(omit), errors="ignore")


# people the paper's stated criteria would exclude: no loss of consciousness, an earlier TBI, or seen outside 3 to 14 days
STRICT = cohort.id[cohort.id.isin([3004, 3056, 3024]) | (cohort.days < 3) | (cohort.days > 14)].tolist()
STRICT_EEG = who.index[who.id.isin(STRICT)].tolist()
print("outside the paper's stated criteria:", STRICT, "; with EEG:", STRICT_EEG)
''')
rep('c025','''demographics(who, "participants with EEG in the snapshot")''','''demographics(who, "participants with EEG in the snapshot")
demographics(cohort.drop(STRICT), "the paper's stated criteria applied")
demographics(people[people.id.isin([*cohort.id, 3053])], "with 3053, the control with earlier TBIs, kept")''')
rep('c030','''demographics(who, "participants with EEG in the snapshot")''','''demographics(who, "participants with EEG in the snapshot")
demographics(cohort.drop(STRICT), "the paper's stated criteria applied")
demographics(people[people.id.isin([*cohort.id, 3053])], "with 3053, the control with earlier TBIs, kept")''')
after('c051','c112','code','''
def left_out(measures, region):
    """The same models in the main reading, with participants left out."""
    for lab, omit in (("without sub-024", ["sub-024"]), ("stated criteria", STRICT_EEG)):
        for m in measures:
            r = R.logistic(usable("main", region, omit), m)
            print(f"{region:8s} {lab:16s} {m:8s} n {r['n_mtbi']}, {r['n_control']}; means {r['mtbi']:.3f}, {r['control']:.3f}; "
                  f"log odds {r['logodds']:.3f} ({r['low']:.3f} to {r['high']:.3f}), p {r['p']:.3f}")


left_out(SIX, "whole")
u = usable("main", "whole")
print("\\nno beta peak:", {g: u.index[(group[u.index] == g) & u.beta_sd.isna()].tolist() for g in (0, 1)}, "(0 mTBI, 1 control)")
p = [R.logistic(u, m)["p"] for m in SIX]
print("the six p, uncorrected and Benjamini-Hochberg:", dict(zip(SIX, zip(np.round(p, 3).tolist(), multipletests(p, method="fdr_bh")[1].round(3).tolist()))))
s = u.beta_sd.dropna().index
q = pd.Series({k: R.logistic(u.drop(k), "beta_sd")["p"] for k in s})
print("beta bandwidth with each participant left out in turn: p", round(q.min(), 3), "to", round(q.max(), 3), "; 0.05 or more in", int((q >= .05).sum()), "of", len(q))
''')
rep('c054','''print("without sub-024 (38 bad channels): p =", round(R.logistic(u.drop("sub-024"), "alpha_cf")["p"], 3))
''','''left_out(["alpha_cf"], "FP")
''')
after('c060','c113','code','''
left_out(["alpha_cf"], "frontal"); left_out(["alpha_cf"], "parietal")
both_ways = pd.DataFrame({(w, r): fits(n, r).alpha_cf for w, n in (("joined", "main"), ("within", "within segments")) for r in ("frontal", "parietal")})
both_ways.insert(0, "group", group.map({0: "mTBI", 1: "control"}))
print("\\nalpha centre frequency (Hz) of each participant, Welch over the joined segments and within segments")
print(both_ways.sort_values("group", kind="stable").round(2).to_string())
d = {r: (both_ways["within", r] - both_ways["joined", r]) for r in ("frontal", "parietal")}
for r in d:
    moved = [s for s in subs if not abs(d[r][s]) <= 1 and not (np.isnan(both_ways["joined", r][s]) and np.isnan(both_ways["within", r][s]))]
    print(f"\\n{r}: moved by more than 1 Hz, or a peak in one only: {len(moved)}; median change of the others {d[r].drop(moved).abs().median():.3f} Hz")
    for s in moved:
        pk = {w: [p for p in R.peaks(R.FREQS[::2], R.region_power(data[s], "main", r, w).mean(0)[::2]) if 5 <= p[0] <= 15] for w in ("joined", "within")}
        print(f"  {s} {both_ways.group[s]:8s} peaks in 5 to 15 Hz (Hz, height): joined {pk['joined']}; within {pk['within']}")
print("\\neach participant left out in turn, Welch over the joined segments:")
for r in ("frontal", "parietal"):
    v = usable("main", r)
    q = pd.Series({s: R.logistic(v.drop(s), "alpha_cf")["p"] for s in v.alpha_cf.dropna().index})
    print(f"  {r}: p {q.min():.3f} ({q.idxmin()}) to {q.max():.3f} ({q.idxmax()}); below 0.05 in {int((q < .05).sum())} of {len(q)}")
''')
rep('c066','''("per channel", {"by_channel": True}),''','''("per channel", {"by_channel": True}), ("mean of log power", {"how": "log"}),''')
rep('c066','''print("sum of the six bands, whole brain:", {f: K[f"{f}, main", "whole"][list(R.BANDS)].sum(axis=1).groupby(group).mean().round(3).tolist() for f in ("sum", "trapz")}, "(paper 0.962, 0.941)")''','''def canon_left_out(measures, region):
    for lab, omit in (("without sub-024", ["sub-024"]), ("stated criteria", STRICT_EEG)):
        for m in measures:
            r = R.logistic(K["sum, main", region].drop(omit), m)
            print(f"{region:6s} {lab:16s} {m:6s} means {r['mtbi']:.3f}, {r['control']:.3f}; log odds {r['logodds']:.3f} ({r['low']:.3f} to {r['high']:.3f}), p {r['p']:.3f}")


print("sum of the six bands, whole brain, mTBI and control (paper 0.962, 0.941):")
for n in CANON:
    if "seed" not in n:
        print(f"  {n:26s}", K[n, "whole"][list(R.BANDS)].sum(axis=1).groupby(group).mean().round(3).tolist())''')
rep('c068','''canon("theta", "FP", "0.170, 0.135, log odds -10.635, p 0.016")''','''canon("theta", "FP", "0.170, 0.135, log odds -10.635, p 0.016")
print(); canon_left_out(["theta"], "whole"); canon_left_out(["theta"], "FP")''')
rep('c071','''p 0.035")''','''p 0.035")
print(); canon_left_out(["beta1"], "FP")''')
put('c077',src('c077')+'''
print(); canon_left_out(["iaf8", "iaf9"], "whole"); canon_left_out(["iaf8", "iaf9"], "FP")''')
rep('c080','''def both(n):
    c = {k: R.logistic(K[f"sum, {n}", "whole"], k) for k in ("iaf8", "iaf9")}
    return c, R.logistic(usable(n, "whole"), "alpha_cf")
''','''PAIRS = {n: n for n in READ if n != "fit per channel"} | {"fit per channel": "per channel"} | {n: n for n in SEEDS}     # canonical name of each reading


def both(n):
    c = {k: R.logistic(K[f"sum, {PAIRS[n]}", "whole"], k) for k in ("iaf8", "iaf9")}
    return c, R.logistic(usable(n, "whole"), "alpha_cf")
''')
L='''("main", "within segments", "line noise first", "63 scalp channels", "CPz restored", "first block only", "last block only", "0.5 Hz grid", *SEEDS)'''
rep('c080',L,'PAIRS'); rep('c083',L,'PAIRS')
rep('c083','K[f"sum, {n}", region]','K[f"sum, {PAIRS[n]}", region]')
rep('c086','''"with EEG in the snapshot": who}''','''"with EEG in the snapshot": who,
            "the paper's stated criteria applied": cohort.drop(STRICT)}''')
# longitudinal
rep('c097','''def long(name, score, omit=()):
    d = usable(name, "FP")
    d = d[(d.control == 0) & d.alpha_cf.notna()].drop(list(omit))
''','''def long(name, score, omit=(), late=()):
    """One row a session. omit: participants left out; late: participants whose session 3 is left out."""
    d = usable(name, "FP", omit)
    d = d[(d.control == 0) & d.alpha_cf.notna()]
''')
rep('c097','''.dropna(subset=["y"]).reset_index(drop=True)
    return L, d.alpha_cf
''','''.dropna(subset=["y"])
    return L[~(L.person.isin(late) & (L.t == 2))].reset_index(drop=True), d.alpha_cf
''')
rep('c097','''def model(name, score, slope=True, omit=(), months=False):
    L, a = long(name, score, omit)''','''def model(name, score, slope=True, omit=(), months=False, late=()):
    L, a = long(name, score, omit, late)''')
rep('c097''','''        for slope in (True, False) if n in ("main", "first block only") else (True,):
''','''        for slope in (True, False):
''')
rep('c097','''        print(f"  without them: b = {r['b']:.3f} ({r['low']:.3f} to {r['high']:.3f}), p = {r['p']:.3f}, {m2['groups']} people, max Cook {max(ck2['person'].values()):.2f}")
''','''        print(f"  without them: b = {r['b']:.3f} ({r['low']:.3f} to {r['high']:.3f}), p = {r['p']:.3f}, {m2['groups']} people, max Cook {max(ck2['person'].values()):.2f}")
    for lab, kw in LONG_SETS.items():
        m2, ck2, L2, a2 = model("main", score, **kw)
        r = m2["test"](np.eye(7)[3])
        print(f"  {lab}: b = {r['b']:.3f} ({r['low']:.3f} to {r['high']:.3f}), p = {r['p']:.3f}, {m2['groups']} people, {m2['n']} sessions, max Cook {max(ck2['person'].values()):.2f}")
''')
rep('c097','''def interactions(score):''','''NEW_TBI = who.index[who.id == 3034].tolist()        # the sheet: "Intervening TBI between S2 and S3"
LONG_SETS = {"without session 3 of 3034": {"late": NEW_TBI}, "stated criteria": {"omit": STRICT_EEG}, "both": {"omit": STRICT_EEG, "late": NEW_TBI}}


def interactions(score):''')
put('c098',src('c098')+'''

# The degrees of freedom. With every person seen three times and a random slope that is not singular, the interaction with a
# person-level covariate has an exact test, the regression of each person's slope on the covariate. Made-up data.
rng = np.random.default_rng(zlib.crc32(b"nwakamma-2024/fig4-alpha-by-time-composite"))
for k in range(3):
    n = 40
    x, t3 = rng.normal(10, 1, n), np.arange(3.0)
    y = .5 + rng.normal(0, .5, n)[:, None] + (.1 + .05 * (x - 10) + rng.normal(0, .3, n))[:, None] * t3 + rng.normal(0, .2, (n, 3))
    X = np.column_stack([np.ones(3 * n), np.repeat(x, 3), np.tile(t3, n), np.repeat(x, 3) * np.tile(t3, n)])
    fit = R.mixed(y.ravel(), X, np.repeat(np.arange(n), 3), np.tile(t3, n))
    m, e = fit["test"]([0, 0, 0, 1]), stats.linregress(x, (y[:, 2] - y[:, 0]) / 2)
    print(f"made-up data {k + 1}: b {m['b']:.4f}, SE {m['se']:.4f}, df {m['df']:.2f}, p {m['p']:.4f}; exact b {e.slope:.4f}, SE {e.stderr:.4f}, df {n - 2}, p {e.pvalue:.4f}; singular {fit['singular']}")''')
put('c100',src('c100')+'''
print("\\npeaks of sub-009 in the FP-ROI (Hz, height):", {w: R.peaks(R.FREQS[::2], R.region_power(data["sub-009"], "main", "FP", w).mean(0)[::2]) for w in ("joined", "within")})''')
rep('c103','''def slopes(name, omit=(), rows_sd=False, slope=True):
    m, ck, L, a = model(name, "composite", slope, omit)''','''def slopes(name, omit=(), rows_sd=False, slope=True, late=()):
    m, ck, L, a = model(name, "composite", slope, omit, late=late)''')
rep('c103','''    print(f"{n:18s}", slopes(n))
''','''    print(f"{n:18s}", slopes(n))
    print(f"{'  intercept only':18s}", slopes(n, slope=False))
''')
rep('c103','''print("main, random intercept only  ", slopes("main", slope=False))
''','')
put('c103',src('c103')+'''
for lab, kw in LONG_SETS.items():
    print(f"main, {lab:23s}", slopes("main", **kw))''')
# dependence table
after('c107','c114','markdown','''
## How far the outcomes depend on the readings and on who is included

Each criterion applied to the EEG claims under every reading, with canonical measures from summed power and the alpha peak over 8 to 12 Hz. R is reproduced, P partially reproduced, N not reproduced. The second table keeps the main reading and leaves people out, or changes the wavelet step. A fixed, higher threshold and no wavelet step at all are not readings of the paper: they show how much could hang on the replacement of MATLAB's `wdenoise`, which was not compared with MATLAB.
''')
after('c114','c115','code','''
def near(v, target, tol):
    return abs(v - target) <= tol


def outcomes(n, omit=(), late=(), canonical=None):
    """The outcome of each EEG claim, by its criterion."""
    U = {r: usable(n, r, omit) for r in ("whole", "FP", "frontal", "parietal")}
    raw_r2 = {r: fits(n, r).r2.drop(list(omit), errors="ignore") for r in ("whole", "FP")}
    C = {r: (K[f"sum, {PAIRS[n]}", r] if canonical is None else canonical[r]).drop(list(omit), errors="ignore") for r in ("whole", "FP")}
    A = {r: R.logistic(U[r], "alpha_cf") for r in U}
    sig = lambda r: r["p"] < .05
    slower = lambda r: r["logodds"] > 0
    o = {}
    means = [raw_r2[r][group == g].mean() for r in raw_r2 for g in (0, 1)]
    fit, high = all(near(v, t, .005) for v, t in zip(means, (.993, .991, .991, .990))), min(v.min() for v in raw_r2.values()) >= .95
    o["suppfig1-model-fit"] = "R" if fit and high else "P" if fit or high else "N"
    for c, r in (("aperiodic-whole-brain-no-difference", "whole"), ("aperiodic-fp-no-difference", "FP")):
        o[c] = "N" if any(sig(R.logistic(U[r], m)) for m in ("offset", "exponent")) else "R"
    k = sum(near(U[r].peaks[group == g].mean(), *t) for (r, g), t in tol.items())
    o["peak-counts"] = "R" if k == 4 else "P" if k > 1 else "N"
    good = [all(lo <= U["whole"][m][group == g].mean() <= hi for m, lo, hi in (("alpha_cf", 8, 12), ("beta_cf", 13, 21))) for g in (0, 1)]
    o["group-peaks-alpha-beta1"] = "NPR"[sum(good)]
    o["table2-whole-brain-periodic-no-difference"] = "N" if any(sig(R.logistic(U["whole"], m)) for m in SIX) else "R"
    a = A["FP"]
    o["fig2-fp-alpha-frequency-slower"] = "R" if slower(a) and sig(a) and a["mtbi"] < a["control"] else "P" if slower(a) and near(a["logodds"], .592, .5) else "N"
    o["table2-fp-other-periodic-no-difference"] = "N" if any(sig(R.logistic(U["FP"], m)) for m in SIX[1:]) else "R"
    f, p = A["frontal"], A["parietal"]
    o["suppfig3-frontal-electrodes-drive"] = ("R" if sig(f) and slower(f) and not sig(p) else
                                              "P" if sig(f) == sig(p) and f["control"] - f["mtbi"] > p["control"] - p["mtbi"] else "N")
    k = max(int((U[r].alpha_cf[group == 0] < 8).sum()) for r in ("FP", "whole", "frontal"))
    o["alpha-slowing-outside-canonical-band"] = "R" if k >= 3 else "P" if k else "N"
    k = sum(sig(r) and r["logodds"] < 0 for r in (R.logistic(C[x], "theta") for x in C))
    o["supp-theta-power-increased"] = "NPR"[k]
    r = R.logistic(C["FP"], "beta1")
    o["supp-fp-beta1-power-decreased"] = "R" if slower(r) and sig(r) else "P" if slower(r) and near(r["logodds"], 9.183, 8.68) else "N"
    o["supp-other-relative-power-no-difference"] = "N" if any(sig(R.logistic(C[r], b)) for r, b in NINE) else "R"
    I = {r: R.logistic(C[r], "iaf8") for r in C}
    o["supp-canonical-alpha-peak-slower"] = "NPR"[sum(slower(r) and sig(r) for r in I.values())]
    o["whole-brain-alpha-difference-disappears"] = "R" if sig(I["whole"]) and slower(I["whole"]) and not sig(A["whole"]) else "N"
    larger = a["control"] - a["mtbi"] > I["FP"]["control"] - I["FP"]["mtbi"] or a["logodds"] > I["FP"]["logodds"]
    o["fp-alpha-slowing-more-pronounced"] = "R" if larger and slower(a) and slower(I["FP"]) else "N"
    m, ck, L, al = model(n, "composite", omit=omit, late=late)
    r = m["test"](np.eye(7)[3])
    o["fig4-alpha-by-time-composite"] = "N" if r["b"] <= 0 else "R" if r["p"] < .05 else "P" if near(r["b"], .049, .047) or near(r["b"] / 2, .049, .047) else "N"
    s = [m["test"]([0, 0, 1, al.mean() + k * al.std(), 0, 0, 0]) for k in (-1, 0, 1)]
    q = multipletests([x["p"] for x in s], method="fdr_bh")[1]
    up = [x["b"] > 0 and v < .05 for x, v in zip(s, q)]
    o["fig4-simple-slopes"] = "R" if up == [False, True, True] else "P" if up in ([True, True, True], [False, False, True]) else "N"
    o["fluency-no-interaction"] = "N" if model(n, "fluency", omit=omit, late=late)[0]["test"](np.eye(7)[3])["p"] < .05 else "R"
    return o


pd.set_option("display.max_colwidth", 60)
T1 = pd.DataFrame({n: outcomes(n) for n in [*READ, *SEEDS]})
T1.columns = ["main", "within", "line 1st", "63 ch", "CPz", "first", "last", "0.5 Hz", "log", "per ch", *[f"s{k}" for k in range(1, 6)]]
print(T1.to_string())
wave = {n: {r: who.join(pd.DataFrame({s: R.canonical(data[s], region=r, **kw) for s in subs}).T) for r in ("whole", "FP")} for n, kw in WAVELET.items()}
T2 = pd.DataFrame({"main": outcomes("main"), "no sub-024": outcomes("main", ["sub-024"]), "no sub-009": outcomes("main", ["sub-009"]),
                   "criteria": outcomes("main", STRICT_EEG), "no 3034 s3": outcomes("main", late=NEW_TBI), "criteria, no 3034 s3": outcomes("main", STRICT_EEG, NEW_TBI),
                   "universal": outcomes("universal threshold", canonical=wave["universal threshold"]), "no wavelet": outcomes("no wavelet step", canonical=wave["no wavelet step"])})
print(); print(T2.to_string())
''')
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
E
cp entries/nwakamma-2024/reproduce_nwakamma_2024.ipynb $TMPDIR/orig.ipynb
head -c 300 $TMPDIR/orig.ipynb; tail -c 50 $TMPDIR/orig.ipynb | xxd | tail -2
python3 $TMPDIR/edit1.py && git diff --stat
```

```
239:        if not any("sanity" in c.metadata.get("tags", []) for c in nb.cells if c.cell_type == "code"):
403:                    if not any(tag in c.metadata.get("tags", []) for c in cells):
470:                if not any(tag in c.metadata.get("tags", []) for c in nb.cells):
552:        for tag in cell.get("metadata", {}).get("tags", []):
553:            if tag.startswith("claim:"):
{
 "cells": [
  {
   "cell_type": "markdown",
   "id": "c000",
   "metadata": {},
   "source": [
    "# Reproducing Nwakamma et al. (2024) from OPENNEURO:ds003522\n",
    "\n",
    "**Paper.** Nwakamma MC, Stillman AM, Gabard-Durnam LJ, Cavanagh JF, Hillman CH, Morris TP (2024). Slowing of parameter00000020: 6f72 6d61 745f 6d69 6e6f 7222 3a20 350a  ormat_minor": 5.
00000030: 7d0a                                     }.
 .../nwakamma-2024/reproduce_nwakamma_2024.ipynb    | 244 ++++++++++++++++++---
 entries/nwakamma-2024/restmtbi.py                  |  40 +++-
 2 files changed, 245 insertions(+), 39 deletions(-)
```

**Agent calls Bash**

```bash
sed -n 545,565p tools/entry.py
cat > $TMPDIR/dev.py <<'E'
import sys,os,json,pickle,time,copy
os.environ.update(OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',MPLBACKEND='Agg')
sys.path.insert(0,'entries/nwakamma-2024')
import restmtbi as R
files,part,people,notes,subs,d=pickle.load(open(os.environ['TMPDIR']+'/main70.pkl','rb'))
for v in d.values():
    for k in ['line_first','scalp63','cpz','first','last',*[f'seed{i}' for i in range(1,6)]]: v['runs'][k]=v['runs']['main']
R.list_files=lambda tag=None:files
R.load_people=lambda f:(part,people,notes)
R.process_all=lambda *a,**k:d
par=R.parameterize
R.parameterize=lambda p,run='main',region='FP',welch='joined',grid=1.0,how='mean':par(p,run,region,welch,grid,'mean' if how=='channels' else how)
o=R.table
R.table=lambda data,subs,workers=4,**kw:o(data,subs,**{**kw,'how':'mean' if kw.get('how')=='channels' else kw.get('how','mean')})
nb=json.load(open('entries/nwakamma-2024/reproduce_nwakamma_2024.ipynb'))
base={'c001','c003','c012','c023','c025','c028','c086','c066','c097','c045','c051','c074','c080'}
want=set(sys.argv[1:])
import io,contextlib
g={'__name__':'nb'}
for c in nb['cells']:
    if c['cell_type']!='code' or not (c['id'] in base|want): continue
    t=time.time(); b=io.StringIO()
    with contextlib.redirect_stdout(b): exec(compile(''.join(c['source']),c['id'],'exec'),g)
    print(f"## {c['id']} {time.time()-t:.1f}s", file=sys.stderr)
    if c['id'] in want: print(f"##### {c['id']}\n"+b.getvalue())
E
PY=executed/nwakamma-2024/.venv/bin/python
($PY $TMPDIR/dev.py c023 c025 c112 c113 c054 >$TMPDIR/a.txt 2>&1 & $PY $TMPDIR/dev.py c066 c077 c083 c088 c091 c094 c098 >$TMPDIR/b.txt 2>&1 & $PY $TMPDIR/dev.py c100 c103 c106 >$TMPDIR/c.txt 2>&1 & timeout 600 $PY $TMPDIR/dev.py c115 >$TMPDIR/d.txt 2>&1 & wait); date -u; grep -h "^## \|Error" $TMPDIR/[abcd].txt; cat $TMPDIR/a.txt
```

```
def tagged_outputs(notebook: Path) -> dict[str, str]:
    """The text each claim-tagged cell of an executed notebook printed, by tag."""
    import nbformat
    nb = nbformat.read(notebook, as_version=4)
    out = {}
    for cell in nb.cells:
        for tag in cell.get("metadata", {}).get("tags", []):
            if tag.startswith("claim:"):
                text = []
                for o in cell.get("outputs", []):
                    text.append(o.get("text") or (o.get("data") or {}).get("text/plain") or "")
                out[tag] = "".join(t if isinstance(t, str) else "".join(t) for t in text)
    return out


def upgrade_python(entry_dir: Path, version: str, before: Path, output_dir: Path, timeout: int,
                   max_minutes: float) -> int:
    """Lock the entry for another Python version, run it, and compare what each claim's cells print with the run in
    `before` (its executed notebooks). The entry moves to the new version only when nothing differs; otherwise
    entry.yaml and the lock are put back and the differences are printed, for the attempt to record."""
[... 252 more lines not kept]
```

**Agent**

The suppfig3 instability comes down to single peak choices. In control sub-041, a 5.83 Hz peak beats an 11.79 Hz one by 0.25 to 0.24 in height, and without that participant frontal p is 0.025.

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n '/^#####/,$p' b.txt | grep -v "seed" ; sed -n '/^#####/,$p' c.txt | grep -v seed; sed -n '/^#####/,$p' d.txt
```

```
##### c066
sum of the six bands, whole brain, mTBI and control (paper 0.962, 0.941):
  sum, main                  [1.0, 1.0]
  sum, within segments       [1.0, 1.0]
  sum, per channel           [1.0, 1.0]
  sum, mean of log power     [1.0, 1.0]
  sum, line noise first      [1.0, 1.0]
  sum, 63 scalp channels     [1.0, 1.0]
  sum, CPz restored          [1.0, 1.0]
  sum, first block only      [1.0, 1.0]
  sum, last block only       [1.0, 1.0]
  sum, 0.5 Hz grid           [0.929, 0.935]
  trapz, main                [0.846, 0.855]
  trapz, within segments     [0.846, 0.856]
  trapz, per channel         [0.845, 0.852]
  trapz, mean of log power   [0.842, 0.849]
  trapz, line noise first    [0.846, 0.855]
  trapz, 63 scalp channels   [0.846, 0.855]
  trapz, CPz restored        [0.846, 0.855]
  trapz, first block only    [0.846, 0.855]
[... 272 more lines not kept]
```

**Agent calls Bash**

```bash
pdftotext -layout paper/10.1089-neur.2024.0004.supp-Suppl_Data.pdf - | head -60
cat > $TMPDIR/q.py <<'E'
import sys,os,pickle,json
os.environ.update(OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1')
sys.path.insert(0,'entries/nwakamma-2024')
import restmtbi as R, pandas as pd, numpy as np
files,part,people,notes,subs,d=pickle.load(open(os.environ['TMPDIR']+'/main70.pkl','rb'))
key=part.set_index('participant_id').Original_ID
who=people.set_index('id',drop=False).loc[key[subs]].set_axis(subs)
T={}
for r in ('FP','frontal','parietal','whole'):
    for n in ('main','universal','no_wavelet'):
        f=R.table(d,subs,region=r,run=n); T[r,n]=f.alpha_cf
        u=who.join(f)[f.r2>=.95]; q=R.logistic(u,'alpha_cf')
        print(r,n,'n',q['n_mtbi'],q['n_control'],'means',round(q['mtbi'],3),round(q['control'],3),'OR',round(q['logodds'],3),round(q['low'],3),round(q['high'],3),'p',round(q['p'],4),'minR2',round(f.r2.min(),4),'cook',round(q['max_cook'],2),q['influential'])
    x=pd.DataFrame({n:T[r,n] for n in ('main','universal','no_wavelet')}); x['g']=who.control
    print(x[((x.universal-x.main).abs()>.7)|(x.universal.isna()!=x.main.isna())].round(2))
u=who.join(R.table(d,subs,region='FP',run='universal'))
print({s:round(R.logistic(u.drop(s),'alpha_cf')['p'],3) for s in subs if R.logistic(u.drop(s),'alpha_cf')['p']<.05})
for n in ('main','universal','no_wavelet'): print(n,'median 1-50 Hz power',np.median([v['runs'][n]['spectra']['joined'][:63].sum(1).mean() for v in d.values()]).round(2), 'kept',np.mean([v['runs'][n]['kept'] for v in d.values()]).round(1))
E
executed/nwakamma-2024/.venv/bin/python $TMPDIR/q.py
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1089-neur.2024.0004.supp-Suppl_Data.pdf",
 "pages": "1"
}
```

Result: not kept, because it reads the paper's text.

**Agent**

The fig2 flip under the higher threshold comes from sub-024 as well: without it, p = 0.045. I'll show that openly, cache the repeated mixed-model fits to save time, and write the conclusions.

**Agent calls Bash**

```bash
cat > $TMPDIR/edit2.py <<'E'
exec(open(__import__('os').environ['TMPDIR']+'/edit1.py').read().split("rep('c023'")[0])
rep('c097','''def model(name, score, slope=True, omit=(), months=False, late=()):
''','''MODELS = {}


def model(name, score, slope=True, omit=(), months=False, late=()):
    key = (name, score, slope, tuple(omit), months, tuple(late))
    if key not in MODELS:
        MODELS[key] = fit_model(*key)
    return MODELS[key]


def fit_model(name, score, slope, omit, months, late):
''')
put('c033',src('c033')+'''
bad = data["sub-024"]["runs"]["main"]["bad"]
sd = 1.39 * np.sqrt(32) / 1.96                 # the paper's SD in controls, from the claim's tolerance, 1.96 SD / sqrt(32)
print(f"\\nsub-024 has {64 - len(bad)} good channels. With the paper's mean of 59.81 and SD of {sd:.2f} in 32 controls, no control can have fewer than {59.81 - 31 / np.sqrt(32) * sd:.1f}")''')
rep('c115','''"universal": outcomes("universal threshold", canonical=wave["universal threshold"]), ''','''"universal": outcomes("universal threshold", canonical=wave["universal threshold"]),
                   "universal, no sub-024": outcomes("universal threshold", ["sub-024"], canonical=wave["universal threshold"]),
                   ''')
put('c115',src('c115').rstrip('\n')+'''
print("\\nalpha centre frequency with the wavelet step changed:")
for region in ("FP", "whole", "frontal", "parietal"):
    compare(["alpha_cf"], region, ["main", *WAVELET])
r = R.logistic(usable("universal threshold", "FP", ["sub-024"]), "alpha_cf")
print(f"\\nFP, universal threshold, without sub-024: log odds {r['logodds']:.3f} ({r['low']:.3f} to {r['high']:.3f}), p {r['p']:.3f}")
print("sub-024 in the FP-ROI, peaks (Hz, height):", {n: R.peaks(R.FREQS[::2], R.region_power(data["sub-024"], n, "FP").mean(0)[::2]) for n in ("main", "universal", "no_wavelet")})
''')
# ---- text
rep('c022','''Each open detail is varied alone from the main reading: both rest periods, the Methods' order, 64 channels, Welch over the joined segments, the 1 Hz grid, and one fit to the mean linear power.''','''Each open detail is varied alone from the main reading: both rest periods, the Methods' order, 64 channels, Welch over the joined segments, the 1 Hz grid, and one fit to the mean linear power.

The claims file names no main reading for Welch (B2), so the choice is an assumption of this attempt. The Methods give "a 2-sec Hamming window and 50% window overlap" (Electroencephalography analysis: spectral parameterization), and the segments are 2 s long. An overlap means something only when the window moves over data longer than itself, so Welch over the joined segments is the main reading. The price is that some windows span a join. The single-segment reading is shown beside it for every claim, and the choice decides suppfig3-frontal-electrodes-drive and suppfig1-model-fit, and which measure fails in table2-whole-brain-periodic-no-difference.
''')
rep('c004','They are left out here.','''They are left out here.

Leaving out 3053 and keeping others outside the criteria is uneven. 3004 and 3056 (no loss of consciousness), 3024 (an earlier TBI) and five people seen outside 3 to 14 days stay in, because the means the paper prints need them (the cell on which participants the paper used, below). Participant 3034 had a new TBI between sessions 2 and 3 and also stays in. The results with the paper's stated criteria applied, and without session 3 of 3034, are shown with the claims.''')
rep('c018','One control has more than half of the channels found bad.','One control has more than half of the channels found bad, among them all six of the FP-ROI, so that its FP spectrum is interpolated from other channels. It has no alpha peak and so is not in the alpha models of the main reading, but it is in the canonical ones.')
C['c026']['source']=(src('c026')+" With the paper's stated criteria applied (50 and 32) p = 0.751 and 0.399, and with control 3053 kept 0.790 and 0.299.").splitlines(True)
C['c031']['source']=(src('c031')+" With the paper's stated criteria applied p = 0.031, and with control 3053 kept 0.037.").splitlines(True)
C['c034']['source']=(src('c034')+" The spread in controls (SD 7.28 channels) comes from sub-024, with 26 good channels. The paper's mean and SD allow no control below about 38, so its own run either found fewer bad channels in this recording or did not include it.").splitlines(True)
put('c052','''**Result: not reproduced, on an assumption.** Five of the six measures do not differ, but the beta bandwidth does (Gaussian SD 3.26 against 4.18 Hz, log odds 0.444, p = 0.022), and the criterion fails when any does. This is weak evidence against the paper. It is one of six tests, uncorrected as in the paper, and with a Benjamini-Hochberg correction p is 0.133. It rests on 40 and 22 participants, because eight have no beta peak, though no single one of them decides it (p from 0.010 to 0.042 with each left out in turn). The paper's direction is the same (3.05 against 3.66). With single segments the beta bandwidth is not significant (p = 0.088) but the alpha frequency is (p = 0.048). None of the six is significant with either rest period alone, on the 0.5 Hz grid or with the mean of log power. Without sub-024 nothing changes; with the paper's stated criteria applied the alpha frequency is significant too (p = 0.011).''')
put('c055',src('c055')+" With the paper's stated criteria applied p = 0.009. The noisy recording sub-024 has no alpha peak in the main reading and so does not enter. The result does depend on how the wavelet step treats that recording: see the section on readings below.")
put('c061','''**Result: not reproduced, on an assumption.** In the main reading the group difference is significant in the parietal ROI (9.97 against 10.49 Hz, p = 0.044) and not in the frontal one (9.73 against 10.11 Hz, p = 0.161), the reverse of the claim. This is not a firm failure, because the outcome changes with small choices. With single segments the pattern is the paper's (frontal p = 0.017, parietal p = 0.180), and so it is with the first rest period alone (0.032 and 0.075). With 63 channels, CPz restored or the second rest period alone neither is significant and the frontal difference is the larger, which would be partially reproduced.

Two participants with two alpha peaks of nearly equal height decide it. In control sub-041 the frontal peaks are at 5.83 Hz (height 0.25) and 11.79 Hz (0.24); the rule takes the higher, and with single segments that is the one at 11.75 Hz. Without this participant the frontal difference is significant (p = 0.025). In mTBI participant sub-009 the parietal peaks are at 5.94 Hz (0.11) and 12.46 Hz (0.10), and without this participant the parietal difference is not (p = 0.088). mTBI participants are slower in both ROIs under every reading, so the data do not settle which ROI drives the difference.''')
put('c069',src('c069')+" Without sub-024, and with the paper's stated criteria applied, theta is still higher in both regions (p below 0.05). The paper's six bands add to 0.962 and 0.941 of the total. Here they add to 1 with summed power and about 0.85 with integrals on the 1 Hz grid, so the paper's exact definition of relative power is not recovered; the claim holds under both forms.")
put('c072',src('c072')+" The interval (-7.6 to 17.0) includes the paper's value, so the decrease is not confirmed here, and not contradicted.")
put('c078','''**Result: not reproduced, on an assumption.** The canonical alpha peak is slower in mTBI, by nearly as much as in the paper (whole brain 9.864 against 10.231 Hz, FP 9.909 against 10.231 Hz over 8 to 12 Hz), but not significantly (p = 0.081 and 0.143; over 9 to 12 Hz p = 0.218 and 0.274). The log odds (0.485 and 0.399) lie inside the paper's intervals and theirs include the paper's values, so the finding is not confirmed here, and not contradicted; there are 70 participants where the paper has 88. The outcome is close to the line. On the 0.5 Hz grid over 8 to 12 Hz both regions are significant (p = 0.032 and 0.030). The 1 Hz grid is adopted, because the paper states a resolution of 1 Hz and its printed means are whole-number sums. Without the noisy recording sub-024 the whole brain is significant (p = 0.048) and the FP-ROI is not (0.088), which would be partially reproduced, and so it would with the paper's stated criteria applied (0.029 and 0.075). sub-024 is kept, because the paper gives no rule that excludes a recording for bad channels.''')
put('c081',src('c081')+" Without the noisy recording sub-024 the canonical difference is significant over 8 to 12 Hz (p = 0.048) and the parameterized one is not (p = 0.062), which would be reproduced. The two frequencies then still differ between groups by nearly the same amount, so a change of p-value across 0.05 says little about a change of effect.")
put('c089',src('c089')+" With the paper's stated criteria applied p = 0.039.")
put('c092',src('c092')+" With the paper's stated criteria applied p = 0.041.")
rep('c095','any of the four samples','any of the five samples')
rep('c096','The second cell checks the model code against statsmodels.','''The second cell checks the model code against statsmodels, and its degrees of freedom on made-up data where an exact test exists. Every fit with a random slope is singular, so the fit with a random intercept only is shown beside each. Participant 3034 had a new TBI before session 3 and is also shown without that session.''')
put('c101','''**Result: partially reproduced, on an assumption.** The interaction is positive, 0.023 per session (-0.036 to 0.082) or 0.0115 per month, within tolerance of 0.049 under both codings, but p = 0.436, in 44 participants and 100 sessions. The interval includes the paper's value, so the interaction is not confirmed here, and not contradicted. Conditional R2 is 0.807 (paper 0.777).

The size rests on one participant. sub-009 has its highest FP peak at 5.16 Hz, near the lower end of the search range, and it is a low one (height 0.11); Cook's distance is 1.14. Without this participant the interaction is 0.087 (0.000 to 0.173) with p = 0.050, still partially reproduced. The participant is kept because the paper says influential outliers were "checked", not removed. With the first rest period alone the interaction is 0.078 with p = 0.038, which would be reproduced, but the fit with a random intercept only gives p = 0.072 there. In the main reading that fit gives 0.020 (p = 0.502). Leaving out session 3 of 3034 (p = 0.438) or applying the paper's stated criteria (p = 0.634) does not change the outcome.''')
put('c104','''**Result: partially reproduced, on an assumption.** The composite score rises at the mean alpha frequency (0.131 per session, corrected p = 0.0012) and at 1 SD above it (0.158, p = 0.0037), as in the paper, but also at 1 SD below it (0.104, p = 0.034). The slopes at the mean and 1 SD below are close to the paper's 0.12 and 0.10, and the one at 1 SD above is smaller than its 0.20. The outcome rests on sub-009: without this participant the slope at 1 SD below is 0.048 (p = 0.376) and the pattern is the paper's. It is also the paper's with the first rest period alone, on the 0.5 Hz grid and with one fit per channel. With the paper's stated criteria applied only the slope at the mean is significant (p = 0.032; 0.057 at 1 SD above), which would be not reproduced, and with session 3 of 3034 left out as well the pattern is the paper's again.''')
put('c107',src('c107')+" Leaving out session 3 of 3034 (p = 0.941) or applying the paper's stated criteria (p = 0.760) changes nothing.")
after('c115','c116','markdown','''
**What the tables show.** No outcome changes with the seed. Most hold under every reading. suppfig3-frontal-electrodes-drive is the least stable: reproduced under two readings, partially under four and not under four. Welch within segments changes two outcomes, suppfig1-model-fit and suppfig3-frontal-electrodes-drive.

Leaving out the noisy recording sub-024 moves supp-canonical-alpha-peak-slower to partially reproduced and whole-brain-alpha-difference-disappears to reproduced. Leaving out sub-009 moves fig4-simple-slopes to reproduced.

The wavelet step matters more than expected. With the higher threshold the FP alpha difference is smaller (log odds 0.406, p = 0.098), which would be partially reproduced. This comes from sub-024, which then gets a peak at 6.51 Hz and enters the model as a slow control; without that recording p = 0.045. With no wavelet step at all the difference is significant (p = 0.035). So the main finding holds under each of the three treatments once this one recording is left out or has no peak, but MATLAB's own `wdenoise` could give a different result for it, and that was not checked. suppfig3-frontal-electrodes-drive is reproduced with either change.
''')
rep('c111','HAPPE\'s steps are rewritten in Python, and MATLAB\'s closed wavelet denoising is replaced by the published method it cites.','The non-significant results for canonical alpha, FP beta1 power and the interaction with time have intervals that include the paper\'s values: they do not confirm the paper, and do not contradict it. HAPPE\'s steps are rewritten in Python and were not compared with HAPPE\'s output. MATLAB\'s closed wavelet denoising is replaced by the published method it cites, and a different threshold there changes three outcomes, the main finding among them, through one noisy recording.')
rep('c111','where that changes an outcome, the choice is an assumption and every reading is shown.','where that changes an outcome, the choice is an assumption and every reading is shown. The frontal against parietal result is the most dependent on such choices.')
rep('c111','One recording has 38 of 64 channels found bad,','One recording (sub-024) has 38 of 64 channels found bad and decides two borderline outcomes,')
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
E
python3 $TMPDIR/edit2.py
PY=executed/nwakamma-2024/.venv/bin/python
(for c in c033 "c100 c103 c106"; do $PY $TMPDIR/dev.py $c >$TMPDIR/e_${c%% *}.txt 2>&1 & done; $PY $TMPDIR/dev.py c115 >$TMPDIR/e_115.txt 2>&1 & wait); grep -h "Error\|c1..\b.*s$" $TMPDIR/e_*.txt; grep "sub-024 has" $TMPDIR/e_c033.txt; sed -n '/main no sub/,$p' $TMPDIR/e_115.txt; date -u
```

```
## c115 143.0s
## c100 62.5s
## c103 0.0s
## c106 53.0s
sub-024 has 26 good channels. With the paper's mean of 59.81 and SD of 4.01 in 32 controls, no control can have fewer than 37.8
                                          main no sub-024 no sub-009 criteria no 3034 s3 criteria, no 3034 s3 universal universal, no sub-024 no wavelet
suppfig1-model-fit                           R          R          R        R          R                    R         R                     R          N
aperiodic-whole-brain-no-difference          R          R          R        R          R                    R         R                     R          R
aperiodic-fp-no-difference                   R          R          R        R          R                    R         R                     R          R
peak-counts                                  N          N          N        N          N                    N         N                     N          N
group-peaks-alpha-beta1                      R          R          R        R          R                    R         R                     R          P
table2-whole-brain-periodic-no-difference    N          N          N        N          N                    N         N                     N          N
fig2-fp-alpha-frequency-slower               R          R          R        R          R                    R         P                     R          R
table2-fp-other-periodic-no-difference       R          R          R        R          R                    R         R                     N          R
suppfig3-frontal-electrodes-drive            N          N          N        N          N                    N         R                     R          R
alpha-slowing-outside-canonical-band         R          R          R        R          R                    R         R                     R          R
supp-theta-power-increased                   R          R          R        R          R                    R         R              
[... 39 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit3.py <<'E'
exec(open(__import__('os').environ['TMPDIR']+'/edit1.py').read().split("rep('c023'")[0])
rep('c111','changes three outcomes, the main finding among them, through one noisy recording','changes two outcomes, the main finding among them, there through one noisy recording')
rep('c115','''r = R.logistic(usable("universal threshold", "FP", ["sub-024"]), "alpha_cf")
print(f"\\nFP, universal threshold, without sub-024: log odds {r['logodds']:.3f} ({r['low']:.3f} to {r['high']:.3f}), p {r['p']:.3f}")
''','''print()
for n in WAVELET:
    r = R.logistic(usable(n, "FP", ["sub-024"]), "alpha_cf")
    print(f"FP, {n}, without sub-024: log odds {r['logodds']:.3f} ({r['low']:.3f} to {r['high']:.3f}), p {r['p']:.3f}")
''')
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
p='entries/nwakamma-2024/restmtbi.py'; s=open(p).read()
a=s.index('def table(data'); b=s.index('def canonical(')
s=s[:a]+'''def table(data, subs, workers=4, **kw):
    """`parameterize` for every participant, as a table indexed by participant."""
    run = kw.get("run", "main")
    slim = [{"names": data[s]["names"], "runs": {run: data[s]["runs"][run]}} for s in subs]
    with ProcessPoolExecutor(workers) as ex:
        rows = list(ex.map(_table_job, [(p, kw) for p in slim]))
    return pd.DataFrame(rows, index=subs)


'''+s[b:]
open(p,'w').write(s)
E
python3 $TMPDIR/edit3.py
cat > $TMPDIR/t.py <<'E'
import sys,os,pickle,time
os.environ.update(OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1')
sys.path.insert(0,'entries/nwakamma-2024')
import restmtbi as R, pandas as pd
files,part,people,notes,subs,d=pickle.load(open(os.environ['TMPDIR']+'/main70.pkl','rb'))
if __name__=='__main__':
    t=time.time(); f=R.table(d,subs,region='FP',run='no_wavelet'); print(round(time.time()-t,1),'s, same as serial:',f.equals(pd.DataFrame([R.parameterize(d[s],region='FP',run='no_wavelet') for s in subs],index=subs)))
    key=part.set_index('participant_id').Original_ID
    who=people.set_index('id',drop=False).loc[key[subs]].set_axis(subs)
    print('no wavelet, no sub-024: p',R.logistic(who.join(f).drop('sub-024'),'alpha_cf')['p'])
E
executed/nwakamma-2024/.venv/bin/python $TMPDIR/t.py
grep -n "runtime_minutes\|timeout" tools/entry.py | head; date -u
```

```
1.3 s, same as serial: True
no wavelet, no sub-024: p 0.04633879551159232
561:def upgrade_python(entry_dir: Path, version: str, before: Path, output_dir: Path, timeout: int,
568:    if lock(entry_dir, version) or run(entry_dir, output_dir, timeout, max_minutes, fresh=True):
633:def run(entry_dir: Path, output_dir: Path, timeout: int, max_minutes: float, fresh: bool = False) -> int:
664:             f"--ExecutePreprocessor.timeout={timeout}", f"--ExecutePreprocessor.kernel_name={kernel}",
739:    parser.add_argument("--timeout", type=int, default=3600, help="seconds allowed per cell")
781:                              args.timeout, args.max_minutes)
791:    return run(entry_dir, output_dir, args.timeout, args.max_minutes, args.fresh)
Thu Dec 31 14:36:25 UTC 2026
```

**Agent calls Bash**

```bash
cat > $TMPDIR/rec.py <<'E'
import json,os,yaml
exec(open(os.environ['TMPDIR']+'/edit1.py').read().split("rep('c023'")[0])
rep('c116','''So the main finding holds under each of the three treatments once this one recording is left out or has no peak, but MATLAB's own `wdenoise` could give a different result for it, and that was not checked.''','''Without sub-024 the main finding holds under all three treatments (p = 0.023, 0.045 and 0.046). With it, MATLAB's own `wdenoise` could give a different result, and that was not checked.''')
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
A='attempts/nwakamma-2024-01.yaml'
t=open(A).read(); d=yaml.safe_load(t)
dump=lambda x:yaml.safe_dump(x,sort_keys=False,allow_unicode=True,width=105)
print('round trip identical:',dump(d)==t)
O={o['claim']:o for o in d['outcomes']}
def add(c,s): O[c]['notes']=O[c]['notes'].rstrip()+' '+s
def sub(c,a,b): assert a in O[c]['notes'],(c,a); O[c]['notes']=O[c]['notes'].replace(a,b)
for o in d['outcomes']:
    o['deviations']=[x+" The result was not compared with HAPPE's or MATLAB's output." if x.startswith("HAPPE's steps") else x for x in o['deviations']]
for c in ('table1-cohort-matched','table1-education-differs','fig3-composite-lower','fig3-fluency-lower','table3-control-memory-no-difference'):
    O[c]['deviations'].append("Eight mTBI participants outside the paper's stated criteria are kept (3004, 3056, 3024, 3072, 3082, 3084, 3088, 3092), because the means it prints need them. The result without them is shown.")
add('table1-cohort-matched',"Without the eight participants outside the paper's stated criteria (50 and 32) p = 0.751 and 0.399; with control 3053 kept, 0.790 and 0.299.")
add('table1-education-differs',"With the paper's stated criteria applied p = 0.031; with control 3053 kept, 0.037.")
add('supptable1-preprocessing-quality',"The paper's control mean and SD allow no control with fewer than about 38 good channels, so its run found fewer bad channels in sub-024 or did not include it.")
add('table2-whole-brain-periodic-no-difference',"With a Benjamini-Hochberg correction over the six, which the paper does not make, the bandwidth p is 0.133. With each participant left out in turn it is 0.010 to 0.042. Without sub-024 nothing changes; with the paper's stated criteria applied the alpha frequency is significant too (p = 0.011).")
B2=next(x for x in O['suppfig1-model-fit']['deviations'] if x.startswith('Assumed that Welch'))
O['table2-whole-brain-periodic-no-difference']['deviations'].append(B2+' Both readings give this outcome, through different measures.')
add('fig2-fp-alpha-frequency-slower',"With the paper's stated criteria applied p = 0.009. The wavelet step matters: with a higher fixed threshold in place of the Bayes one the log odds are 0.406, p = 0.097, which would be partially reproduced, because sub-024 then gets a peak at 6.51 Hz; without that recording p = 0.045. With no wavelet step p = 0.035, and 0.046 without sub-024.")
sub('suppfig3-frontal-electrodes-drive','(0.017 and 0.160)','(0.017 and 0.180)')
sub('suppfig3-frontal-electrodes-drive','with 63 channels, CPz restored or the 0.5 Hz grid neither is significant.','with 63 channels, CPz restored or the second rest period alone neither is significant and the frontal difference is the larger, and with the mean of log power both are, which would each be partially reproduced.')
sub('suppfig3-frontal-electrodes-drive','so the data do not settle which ROI drives the difference.','so the data do not settle which ROI drives the difference. Two participants with two alpha peaks of nearly equal height decide the outcome. Without control sub-041 (5.83 Hz, height 0.25, and 11.79 Hz, 0.24) the frontal p is 0.025, and without mTBI participant sub-009 (5.94 Hz, 0.11, and 12.46 Hz, 0.10) the parietal p is 0.088. With a higher wavelet threshold or no wavelet step it would be reproduced.')
add('supp-theta-power-increased',"The paper's six bands add to 0.962 and 0.941 of the total; here they add to 1 (summed) or about 0.85 (integrals), so its exact definition is not recovered.")
add('supp-fp-beta1-power-decreased',"The interval includes the paper's value, so the decrease is not confirmed and not contradicted.")
add('supp-canonical-alpha-peak-slower',"Without the noisy recording sub-024 the whole brain is significant (p = 0.048) and the FP-ROI is not (0.088), which would be partially reproduced; so it would with the paper's stated criteria applied (0.029 and 0.075). sub-024 is kept, as the paper gives no rule that excludes it. The finding is not confirmed here, and not contradicted.")
add('whole-brain-alpha-difference-disappears','Without sub-024 the canonical p is 0.048 and the parameterized one 0.062, which would be reproduced.')
add('fig3-composite-lower',"With the paper's stated criteria applied p = 0.039.")
add('fig3-fluency-lower',"With the paper's stated criteria applied p = 0.041.")
sub('table3-control-memory-no-difference','any of the four samples','any of the five samples')
add('fig4-alpha-by-time-composite',"With the first rest period alone and a random intercept only p = 0.072. Without session 3 of participant 3034, who had a new TBI before it, p = 0.438; with the paper's stated criteria applied, 0.634. The interval includes the paper's value, so the interaction is not confirmed and not contradicted.")
add('fig4-simple-slopes',"The outcome rests on sub-009. With the paper's stated criteria applied only the slope at the mean is significant (p = 0.032, and 0.057 at +1 SD), which would be not reproduced; with session 3 of 3034 left out as well the paper's pattern returns.")
add('fluency-no-interaction',"Without session 3 of 3034 p = 0.941; with the paper's stated criteria applied, 0.760.")
F=d['findings']
F[5]['statement']+=' All six electrodes of the FP-ROI are among the bad ones. Leaving the recording out changes two borderline outcomes here, those of the canonical alpha peak.'
F+= [{'kind':'methods_unavailable','statement':"The paper gives no rule for a recording with many bad channels. Was sub-024 (control 3011 in the sheet) used? Its 26 good channels of 64 do not fit the paper's control mean of 59.81 and SD of about 4, and the canonical alpha result, and the main one under another wavelet threshold, depend on it."},
 {'kind':'selection_undocumented','about':'paper','statement':'The sheet lists mTBI participant 3034 as having had a new TBI between sessions 2 and 3. The paper does not say whether session 3 of this participant was used in the longitudinal models. The interaction outcomes here are the same without it.'}]
R='''table1-cohort-matched|T|reproduced|Cell 25: n 58/32, age 29.60/29.59 (p 0.997), female 22/16 (p 0.375), days 10.21. All are within tolerance and neither test is significant. (Problem 5) Exclusion is uneven. Control 3053 is dropped for earlier TBIs, while 3024 (pre-existing TBI), 3004 and 3056 (no loss of consciousness) and five people outside 3 to 14 days are kept. No sensitivity run applies the paper's stated criteria.|The notebook now says the exclusion is uneven and why the eight are kept, and shows the comparison with the stated criteria applied and with 3053 kept. The outcome stands.
table1-education-differs|T|reproduced|Cell 29: 13.48 against 14.78 years, Welch p 0.023. It also holds for the 56/32 set and the EEG subset.|Shown also with the paper's stated criteria applied (p = 0.031) and with 3053 kept (p = 0.037).
supptable1-preprocessing-quality|T|reproduced|Cell 31: p 0.338, 0.169 and 0.169. The control good-channel SD (7.28 against 4.01 in the paper) is inflated by sub-024.|Added the lowest number of good channels the paper's mean and SD allow, about 38, where sub-024 has 26.
suppfig1-model-fit|T|reproduced|Cell 33: mean R2 0.9920/0.9912 (whole brain) and 0.9916/0.9899 (FP), lowest 0.9576. It would be partial with Welch within segments, where one participant is at 0.925. (Problem 1) The notebook makes "joined" the main reading without giving a reason. "Joined" is defensible, because 50% overlap of 2 s windows has no meaning inside a 2 s segment. This should be stated as an assumption, with the dependence shown.|The assumption and its reason are now stated where the readings are set out, and a new table gives the outcome of every EEG claim under every reading.
aperiodic-whole-brain-no-difference|T|reproduced|Cell 35: p 0.334 and 0.304, and not significant under any reading. The log odds are positive where the paper's are negative.|No change.
aperiodic-fp-no-difference|T|reproduced|Cell 37: p 0.477 and 0.591, and not significant under any reading. The sign is again opposite to the paper's.|No change.
peak-counts|T|not_reproduced|Cell 39: 2.86/2.65 (whole brain) and 3.23/3.04 (FP). Only one of four means is within tolerance; the 0.5 Hz grid gives two (partial).|No change.
group-peaks-alpha-beta1|T|reproduced|Cell 41, reading (a): 9.97 and 20.72 Hz (mTBI), 10.39 and 20.13 Hz (control). Reading (b) fails for mTBI, but the criterion accepts either.|No change.
table2-whole-brain-periodic-no-difference|T|not_reproduced|Cell 43: beta bandwidth p 0.022. With Welch within segments, alpha frequency is significant instead (p 0.048). Four other readings give no significant measure. (Problem 3) The failure rests on beta bandwidth in 40 mTBI and 22 control participants, because eight have no beta peak. It is one of six uncorrected tests and disappears under four readings. The criterion still gives not reproduced, but it is weak evidence against the paper.|The conclusion now calls it weak evidence and says why. Added the participants without a beta peak, a corrected p (0.133), each participant left out in turn, and the six models without sub-024 and with the paper's stated criteria.
fig2-fp-alpha-frequency-slower|T|reproduced|Cell 45: 9.837 against 10.476 Hz, log odds 0.699 (0.158 to 1.374), p 0.023. Only "last block only" loses significance (p 0.223). (Problem 10) MATLAB's wdenoise is replaced by a reimplementation, and the helper module says so. It has not been compared with MATLAB or HAPPE output.|Neither MATLAB nor HAPPE's output is available here, so the step was varied. With a higher fixed threshold p = 0.097, which would be partially reproduced, through the noisy recording sub-024 (p = 0.045 without it); with no wavelet step p = 0.035. The report marked this as not affecting a conclusion, but it can, and the conclusion now says so. Added the result with the paper's stated criteria (p = 0.009).
table2-fp-other-periodic-no-difference|T|reproduced|Cell 47: the smallest p under any reading is 0.22.|No change.
suppfig3-frontal-electrodes-drive|T|not_reproduced|Cell 49: frontal p 0.161, parietal p 0.044, with the larger difference in the parietal ROI. This is the reverse of the claim. It depends on the reading. (Problem 2) The result is unstable under small changes. One control's peak selection may drive this. A firm "not reproduced" needs that caveat. A per-participant table of frontal and parietal alpha frequency under both Welch readings would show which participants drive it.|Added the table, the competing peaks of each participant who moves, and each participant left out in turn. The suspicion was right. Without control sub-041 the frontal p is 0.025, and without mTBI participant sub-009 the parietal p is 0.088. The conclusion now says this is not a firm failure. Corrected the parietal p with single segments, given as 0.160, to 0.180.
alpha-slowing-outside-canonical-band|T|reproduced|Cell 51: three mTBI participants are below 8 Hz in FP (5.16, 7.77, 7.98) and four in the frontal ROI.|No change.
supp-theta-power-increased|T|reproduced|Cell 55: whole brain p 0.023, FP p 0.023, log odds negative. It is significant under every reading. (Problem 8) Neither form of relative power gives the paper's six-band sum (1.0 and about 0.85, against 0.962/0.941), so the paper's definition is not recovered.|The sum is now printed for every reading, and the conclusion says the definition is not recovered.
supp-fp-beta1-power-decreased|T|partially_reproduced|Cell 57: log odds 4.34, positive and within 9.183 ± 8.68, but p 0.480. (Problem 12) The non-significant results have intervals that include the paper's estimates. They should be described as not confirmed, not as contradicted.|Now described so.
supp-other-relative-power-no-difference|T|reproduced|Cell 59: smallest p 0.295 in the main reading and 0.078 across all readings.|No change.
supp-canonical-alpha-peak-slower|T|not_reproduced|Cell 61: over 8 to 12 Hz p is 0.081 (whole) and 0.143 (FP); over 9 to 12 Hz, 0.218 and 0.274. The direction holds. Both regions are significant only on the 0.5 Hz grid over 8 to 12 Hz. (Problem 7) The mean-of-log-power variant is not run for the canonical measures.|Added that variant (it changes nothing) and the models without sub-024 and with the stated criteria, which would each be partially reproduced. The outcome stays, because the paper gives no rule that excludes sub-024. It is now described as not confirmed.
whole-brain-alpha-difference-disappears|T|not_reproduced|Cell 63: the canonical difference is not significant (p 0.081 or 0.218), so there is none to disappear. The parameterized difference (0.421 Hz) is no smaller than the canonical one (0.367 or 0.247 Hz). (Problem 7) Cells 63 and 65 leave out the per-channel reading.|Added the per-channel and mean-of-log readings. Without sub-024 it would be reproduced (p = 0.048 and 0.062), which the conclusion now says.
fp-alpha-slowing-more-pronounced|T|reproduced|Cell 65: 0.640 Hz against 0.322 or 0.201 Hz. The Hz comparison holds under every reading shown.|Added the per-channel and mean-of-log readings.
fig3-composite-lower|T|reproduced|Cell 69: log odds 1.068, p 0.040, means 0.608/0.968.|Added the paper's stated criteria (p = 0.039).
fig3-fluency-lower|T|reproduced|Cell 71: log odds 0.851, p 0.037, means 0.455/0.867.|Added the paper's stated criteria (p = 0.041).
table3-control-memory-no-difference|T|reproduced|Cell 73: p 0.234 and 0.292.|Added the paper's stated criteria; no change.
fig4-alpha-by-time-composite|T|partially_reproduced|Cell 78: b 0.023 per session, p 0.436, positive and within 0.049 ± 0.047. Without the one influential participant b is 0.087, p 0.050, which is still partial. "First block only" is significant (p 0.038). (Problem 4) Keeping sub-009 follows header D, but the conclusion must say so. (Problem 5) Participant 3034 (new TBI between sessions 2 and 3) is not discussed for the longitudinal models. (Problem 6) Every random-slope fit is singular, and the intercept-only fit is shown only for "main" and "first block only".|The conclusion says the size rests on sub-009 and why the participant is kept, and the peaks are printed. The intercept-only fit is now beside every reading. Added the fits without session 3 of 3034 and with the stated criteria. The degrees of freedom could not be compared with lmerTest, as R is not available here; they match an exact test on made-up data.
fig4-simple-slopes|T|partially_reproduced|Cell 80: the mean and +1 SD slopes are significant (0.0012, 0.0037), but so is -1 SD (0.0337). The paper's pattern appears in three other readings and without sub-009.|The conclusion says the outcome rests on sub-009. Added the intercept-only fits, the slopes without session 3 of 3034 and those with the stated criteria, which would be not reproduced.
fluency-no-interaction|T|reproduced|Cell 82: b -0.002, p 0.957, and not significant under any reading.|Intercept-only fits, 3034 and the stated criteria added; no change.'''
res=[]
for l in R.split('\n'):
    c,a,o,why,resp=l.split('|'); assert O[c]['outcome']==o
    res.append({'claim':c,'agrees':True,'outcome':o,'reason':why,'response':resp})
assert [r['claim'] for r in res]==[o['claim'] for o in d['outcomes']]
d['verifications']=[{'date':'2026-12-31','kind':'agent','by':'Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
 'reviewed':"The first executed notebook with the conclusion cells and the summary removed, the helper module and the claims file, with the paper under paper/. The verifier tested the helper's functions on synthetic data. Cell numbers in its reasons are those of that notebook. Its report is transcripts/nwakamma-2024/verifier-1-report.md.",'results':res}]
open(A,'w').write(dump(d))
p='entries/nwakamma-2024/README.md'; s=open(p).read()
a='nearly the paper\'s values (9.84 against 10.48 Hz, p = 0.023).\n'; assert a in s
s=s.replace(a,a+'''
How firm the outcomes are: the notebook applies each criterion under every reading, and with single
participants or groups left out. The frontal against parietal result changes with small choices and rests
on two participants with two alpha peaks of nearly equal height. One noisy recording (sub-024) decides
both outcomes on the canonical alpha peak, and the main finding too if the wavelet threshold is set
higher. MATLAB's `wdenoise` is replaced by a published method and was not compared with MATLAB.
''').replace('periods; amplitudes; repeated recordings and repeated scores; the model code against statsmodels.','periods; amplitudes; repeated recordings and repeated scores; the model code against statsmodels, and its\ndegrees of freedom against an exact test on made-up data.')
open(p,'w').write(s)
E
python3 -c "import yaml" && python3 $TMPDIR/rec.py; grep -n "sub-024" -r $TMPDIR/out1.txt | head -3; $PWD/executed/nwakamma-2024/.venv/bin/python - <<'E'
import pickle,os
f,part,p,n,s,d=pickle.load(open(os.environ['TMPDIR']+'/main70.pkl','rb'))
print(part[part.participant_id.isin(['sub-024','sub-009','sub-041'])]); print(part[part.Original_ID==3034])
E
python tools/entry.py check entries/nwakamma-2024; grep -nP "—|\brather\b" entries/nwakamma-2024/{README.md,restmtbi.py,*.ipynb} attempts/nwakamma-2024-01.yaml | cut -c1-160
```

Result: not kept, because it reads the paper's text.

**Agent**

I'd guessed a participant number for sub-024 in the record. It is 3043, so I'm correcting that. Then comes the one full run, which can't be split because it is what the entry gets checked against.

**Agent calls Bash**

```bash
sed -i 's/(control 3011 in the/(control 3043 in the/' attempts/nwakamma-2024-01.yaml; grep -c 3043 attempts/nwakamma-2024-01.yaml
python3 - <<'E'
import yaml,subprocess
A='attempts/nwakamma-2024-01.yaml'
t=subprocess.check_output(['git','show','HEAD:'+A],text=True); o=yaml.safe_load(t)
for w in range(90,121):
    if yaml.safe_dump(o,sort_keys=False,allow_unicode=True,width=w)==t:
        d=yaml.safe_load(open(A)); open(A,'w').write(yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=w)); print('width',w); break
E
git diff --stat; date -u
python tools/entry.py all entries/nwakamma-2024 2>&1 | tail -15; date -u
python3 $TMPDIR/dump.py > $TMPDIR/out2.txt; grep -n "Error" $TMPDIR/out2.txt | head
```

```
1
width 100
 attempts/nwakamma-2024-01.yaml                     | 324 +++++++++++++++++---
 entries/nwakamma-2024/README.md                    |   9 +-
 .../nwakamma-2024/reproduce_nwakamma_2024.ipynb    | 334 +++++++++++++++++----
 entries/nwakamma-2024/restmtbi.py                  |  49 ++-
 4 files changed, 610 insertions(+), 106 deletions(-)
Thu Dec 31 14:37:46 UTC 2026
Installed kernelspec registry-nwakamma-2024 in executed/nwakamma-2024/.venv/share/jupyter/kernels/registry-nwakamma-2024
0 error(s)
pass  reproduce_nwakamma_2024.ipynb  (1290 s)
Thu Dec 31 14:59:37 UTC 2026
```

**Agent**

The run passed. Now I'll compare the unchanged numbers with the previous run and check the new ones against what I wrote.

**Agent calls Bash**

```bash
cd $TMPDIR; grep -c . out1.txt out2.txt; diff <(grep -v "^#####" out1.txt | sort) <(grep -v "^#####" out2.txt | sort) | grep "^<"; echo ======; grep -n "^##### " out2.txt | tail -32 | head -40
grep -n "stated criteria\|without sub-024\|without them\|3034\|Benjamini\|left out in turn\|sub-041\|frontal: \|parietal: \|made-up" out2.txt | cut -c1-230
```

```
out1.txt:1098
out2.txt:1396
< 1326 s
< 70 participants, {0: 44, 1: 26} (0 mTBI, 1 control); 1076 s
< main, random intercept only   mean 9.84, SD 1.17; -1 SD b 0.101, corrected p 0.0394; mean b 0.125, corrected p 0.0025; +1 SD b 0.148, corrected p 0.0073
< sum of the six bands, whole brain: {'sum': [1.0, 1.0], 'trapz': [0.846, 0.855]} (paper 0.962, 0.941)
< without sub-024 (38 bad channels): p = 0.023
======
173:##### 33 ['claim:supptable1-preprocessing-quality']
192:##### 36 ['claim:suppfig1-model-fit']
228:##### 39 ['claim:aperiodic-whole-brain-no-difference']
267:##### 42 ['claim:aperiodic-fp-no-difference']
306:##### 45 ['claim:peak-counts']
327:##### 48 ['claim:group-peaks-alpha-beta1']
340:##### 51 ['claim:table2-whole-brain-periodic-no-difference']
456:##### 52 None
475:##### 55 ['claim:fig2-fp-alpha-frequency-slower']
501:##### 58 ['claim:table2-fp-other-periodic-no-difference']
597:##### 61 ['claim:suppfig3-frontal-electrodes-drive']
636:##### 62 None
[... 87 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; awk '/^##### .*fig4-alpha/{p=1} /^##### .*fig4-simple/{p=0} p' out2.txt; awk '/^##### .*fig4-simple/{p=1} /^##### .*fluency/{p=0} p' out2.txt|grep -v seed; awk '/within line 1st/{p=1} /^##### /{p=0} p' out2.txt; awk '/sum of the six/{p=1} /^##### /{p=0} p' out2.txt; awk '/^##### .*disappears/{p=1} /^##### 9[0-9]/{p=0} p' out2.txt | grep -v seed | cut -c1-200; tail -3 out2.txt
```

```
##### 102 ['claim:fig4-alpha-by-time-composite']
paper: b = 0.049 (0.002 to 0.096), p 0.039, conditional R2 0.777
          reading         random  rows  people  b per session    low  high     df     p  p normal   R2c  singular  max Cook
             main          slope   100      44          0.023 -0.036 0.082 56.189 0.436     0.433 0.807      True     1.136
             main intercept only   100      44          0.020 -0.039 0.079 56.883 0.502     0.499 0.797     False     0.719
  within segments          slope   100      44          0.023 -0.035 0.081 56.403 0.434     0.431 0.806      True     0.907
  within segments intercept only   100      44          0.020 -0.039 0.078 56.880 0.506     0.503 0.796     False     0.573
 line noise first          slope   100      44          0.023 -0.036 0.082 56.259 0.435     0.432 0.807      True     1.134
 line noise first intercept only   100      44          0.020 -0.039 0.079 56.912 0.501     0.498 0.797     False     0.718
63 scalp channels          slope   100      44          0.023 -0.036 0.082 56.165 0.435     0.432 0.807      True     1.149
63 scalp channels intercept only   100      44          0.020 -0.039 0.079 56.877 0.502     0.499 0.797     False     0.727
     CPz restored          slope   100      44          0.023 -0.036 0.081 56.183 0.439     0.436 0.807      True     1.151
     CPz restored intercept only   100      44          0.020 -0.039 0.078 56.891 0.505     0.502 0.797     False     0.727
 first block only          slope    97      43          0.078  0.004 0.152 58.466 0.038     0.034 0.820      True     0.123
 first block only intercept only    97      43          0.069 -0.006 0.144 55.525 0.072     0.066 0.807     False     0.106
  last block only          slope   100      44          0.021 -0.028 0.070 57.285 0.399     0.396 0.806      True     0.264
  last block only intercept only   100      44          0.020 -0.030 0.069 56.759 0.429     0.425 0.799     False     0.221
      0.5 Hz grid         
[... 200 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/fin.py <<'E'
import json,os,yaml
exec(open(os.environ['TMPDIR']+'/edit1.py').read().split("rep('c023'")[0])
rep('c116','p = 0.098','p = 0.097')
rep('c061','which would be partially reproduced.','which would be partially reproduced, as it would with the mean of log power, where both are significant.')
rep('c037','those readings would lower the outcome.','those readings would lower the outcome, to partially reproduced with single segments or the second rest period and to not reproduced with the first or with one fit per channel, where a mean is out of tolerance too.')
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
p='entries/nwakamma-2024/entry.yaml'; s=open(p).read(); assert 'runtime_minutes: 17' in s; open(p,'w').write(s.replace('runtime_minutes: 17','runtime_minutes: 22'))
A='attempts/nwakamma-2024-01.yaml'; d=yaml.safe_load(open(A)); O={o['claim']:o for o in d['outcomes']}
def sub(o,k,a,b): assert a in o[k],a; o[k]=o[k].replace(a,b)
sub(O['suppfig1-model-fit'],'notes','one is with either rest period alone, and two with one fit per channel.','one is with either rest period alone, and two with one fit per channel. With the first period or one fit per channel a mean is out of tolerance too, which would be not reproduced.')
V={r['claim']:r for r in d['verifications'][0]['results']}
sub(V['supp-canonical-alpha-peak-slower'],'reason','for the canonical measures.',"for the canonical measures. (Problem 11) sub-024 has 38 of 64 channels bad, including all six FP electrodes, so its FP spectrum is entirely interpolated. Only fig2 is repeated without it.")
sub(V['suppfig3-frontal-electrodes-drive'],'reason','would show which participants drive it.','would show which participants drive it. (Problem 9) VEOG is submitted as a 64th EEG channel. This is argued from the paper\'s text, and the 63-channel variant is shown. That variant does change suppfig3.')
open(A,'w').write(yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=100))
E
python3 $TMPDIR/fin.py
python tools/entry.py check entries/nwakamma-2024 && python tools/entry.py all entries/nwakamma-2024 2>&1 | tail -3; date -u
python3 $TMPDIR/dump.py > $TMPDIR/out3.txt; diff $TMPDIR/out2.txt $TMPDIR/out3.txt
python tools/entry.py check entries/nwakamma-2024; git status --short; grep -nP "—|\b[Rr]ather\b" entries/nwakamma-2024/{README.md,restmtbi.py,*.ipynb} attempts/nwakamma-2024-01.yaml | cut -c1-160
```

```
0 error(s)
Installed kernelspec registry-nwakamma-2024 in executed/nwakamma-2024/.venv/share/jupyter/kernels/registry-nwakamma-2024
0 error(s)
pass  reproduce_nwakamma_2024.ipynb  (1294 s)
Thu Dec 31 15:22:17 UTC 2026
62c62
< 70 participants, {0: 44, 1: 26} (0 mTBI, 1 control); 1035 s
---
> 70 participants, {0: 44, 1: 26} (0 mTBI, 1 control); 1044 s
719c719
< /tmp/claude-1001/ipykernel_105/3076782684.py:3: Pandas4Warning: Setting a new column on a DataFrame with a MultiIndex using a key that is not a full-length tuple is deprecated and will raise in a future version. Use a full-length tuple key instead.
---
> /tmp/claude-1001/ipykernel_56/3076782684.py:3: Pandas4Warning: Setting a new column on a DataFrame with a MultiIndex using a key that is not a full-length tuple is deprecated and will raise in a future version. Use a full-length tuple key instead.
1544c1544
< 1281 s
---
> 1286 s
0 error(s)
 M attempts/nwakamma-2024-01.yaml
 M entries/nwakamma-2024/README.md
[... 14 more lines not kept]
```

**Agent**

All 25 outcomes stay as they were: 17 reproduced, 3 partially reproduced, 5 not reproduced, 0 blocked. The verifier agreed with each one. The entry re-ran cleanly in 22 minutes with no check errors. The numbers from the first run are unchanged, and I checked the conclusions against the new output.

**Corrected**
- **Wrong p-value:** in `suppfig3-frontal-electrodes-drive`, the parietal p with single-segment Welch is 0.180; I had written 0.160.
- **Welch choice:** running Welch over the joined segments is now stated as an assumption, with its reason.
- **Wording:** non-significant results whose intervals include the paper's values are now called "not confirmed", not contradicted. The whole-brain Table 2 failure is called weak evidence.

**Added**
- **Outcome tables:** the outcome of each of the 19 claims that use the EEG analysis, under every reading and with key participants left out.
- **Models and variants the verifier asked for:**
  - the paper's stated inclusion criteria
  - participant 3034 without session 3
  - fits with a random intercept only
  - the missing canonical-measure variants
- **Degrees of freedom:** these match an exact test on made-up data.
- **Record:** the round is recorded under `verifications`, with two new findings about the paper at the end of the list.

**What the new checks showed**
- **Frontal against parietal:** this result rests on two participants, sub-041 and sub-009, who each have two alpha peaks of nearly equal height. It is not a firm failure.
- **sub-024:** without this noisy recording, `supp-canonical-alpha-peak-slower` would be partially reproduced and `whole-brain-alpha-difference-disappears` reproduced. I kept it because the paper gives no rule that excludes it.
- **Wavelet step:** the verifier marked this as not affecting a conclusion, but it can. With a higher threshold the main finding falls to p = 0.097, which would be partially reproduced. That comes from sub-024; without it p = 0.045.
- **sub-009:** `fig4-simple-slopes` depends on this participant, and its conclusion now says so.

**Not done**
- **HAPPE or MATLAB comparison:** neither program's output was available, so I varied the wavelet step instead.
- **lmerTest comparison:** R is not installed here.
- **Reader questions:** none added, as the verifier found no misreading in the claims file.

Nothing is committed or pushed.

## End of run

35 turns, 67 minutes, $3.77 at API prices, result: success.
