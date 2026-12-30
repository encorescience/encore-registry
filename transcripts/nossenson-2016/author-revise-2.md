# nossenson-2016 · author-revise-2 · run 51736160554

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; git log --oneline | head -5; cat transcripts/nossenson-2016/verifier-2-report.md; ls -R entries/nossenson-2016 transcripts/nossenson-2016 paper questions | head -80; git diff --stat
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
Fri Dec 25 06:07:11 UTC 2026
8fff24ed Agent run on nossenson-2016: verifier-2 (success)
Cell numbers are 0-based positions in the re-executed notebook, counting markdown cells. By the claims file and the attempt record there are 25 claims, with 16 stated as reproduced, 6 partially reproduced and 3 not reproduced. 10 outcomes are marked `assumed: true`.

**Main result: the text and the outputs come from different runs.** The conclusions, Summary, README and record quote detector numbers that the re-executed outputs do not show, and three stated outcomes fail on the printed numbers.
- The clearest case is the file 5 fit. The text says the other start's log likelihood is 35 lower. Cell 12 prints a difference of -0.00, with all four searches at the same value.
- That shared solution behaves like the one the text calls inferior: its PD at 1.178E-4 is 0.
- The likely cause is that the search ends in a different local maximum from run to run. The outputs cannot prove this. The record's response says the old search "differed between runs"; the new one appears to as well.

## 1. Outcomes and assumptions

| Claim | Stated | Agree? | Reason |
|---|---|---|---|
| outliers-in-13-of-20-files | not reproduced | yes | 19 of 20 (cell 15) |
| fig4-wider-histogram-during-stimulus | reproduced | yes | 20 of 20, four readings (cell 18) |
| fig4-gaussian-shape | reproduced, assumed | yes | Overlap at least 0.912 (cell 21). The 90% limit is stated and lenient, and now described so. |
| mean-response-near-zero | reproduced | yes | 20 of 20 by SD (cell 24) |
| fig5-variance-peak-and-plateau | reproduced | yes | 20 of 20 (cell 27) |
| fig5-variance-undershoot-after-offset | partial | yes | 12 of 20 in the data (cell 30) |
| fig5-model-fits-variance | partial | yes | The same 12 of 20 (cell 33) |
[... 194 more lines not kept]
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8baf79c7-2603-4468-b349-2055c3abcc79/tool-results/b5p8gef3x.txt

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

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 30,
 "limit": 420
}
```

```
30	write the claims file. The other runs are made with the
31	[Agent run](../.github/workflows/attempt.yml) workflow, one role at a time:
32	`author`, `author-answers` when a reader answered a question on the claims
33	file, `verifier-1`, `author-revise-1`, `verifier-2`, `author-revise-2`, and,
34	when the last of these proposes changes of outcome, `verifier-3` and `author-revise-3`. Each run's
35	transcript and final report are kept in
36	[`transcripts/<paper>/`](https://github.com/encorescience/encore-registry/tree/main/transcripts). Records are filed under the paper's
37	key, its first author's surname and year (`tingley-2021`; papers/keys.yaml),
38	and the datasets it is tested on are listed in `papers/datasets/<paper>.yaml`
39	([paper-first.md](paper-first.md)). A dataset's folder name is its identifier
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
[... 400 more lines not kept]
```

**Agent calls Bash**

```bash
wc -l docs/protocol.md; ls -la entries/nossenson-2016 transcripts/nossenson-2016 questions/nossenson-2016* claims 2>/dev/null | head -40; git ls-files | grep -i nossenson; cat entries/nossenson-2016/entry.yaml entries/nossenson-2016/README.md; nproc; free -g; wc entries/nossenson-2016/*; df -h . | tail -1; ls ~/.cache data 2>/dev/null | head
```

```
819 docs/protocol.md
claims:
total 26628
drwxr-xr-x 23 runner runner 24576 Dec 25 06:01 .
drwxr-xr-x 21 runner runner  4096 Dec 25 06:07 ..
-rw-r--r--  1 runner runner 26653 Dec 25 06:01 adams-2017.yaml
-rw-r--r--  1 runner runner 42705 Dec 25 06:01 aimon-2019.yaml
-rw-r--r--  1 runner runner 38944 Dec 25 06:01 aksenov-2026.yaml
-rw-r--r--  1 runner runner 45146 Dec 25 06:01 alasfour-2024.yaml
-rw-r--r--  1 runner runner 55287 Dec 25 06:01 allen-2026.yaml
-rw-r--r--  1 runner runner 43264 Dec 25 06:01 alonso-2020.yaml
-rw-r--r--  1 runner runner 42266 Dec 25 06:01 alvarez-estevez-2022.yaml
-rw-r--r--  1 runner runner 16607 Dec 25 06:01 amjad-2025.yaml
-rw-r--r--  1 runner runner 48198 Dec 25 06:01 andreassen-2022.yaml
-rw-r--r--  1 runner runner 53941 Dec 25 06:01 andrews-2024.yaml
-rw-r--r--  1 runner runner 55931 Dec 25 06:01 arbabi-2023.yaml
-rw-r--r--  1 runner runner 67821 Dec 25 06:01 armstrong-2026.yaml
-rw-r--r--  1 runner runner 38381 Dec 25 06:01 arsenault-2019.yaml
-rw-r--r--  1 runner runner 44553 Dec 25 06:01 asari-2009.yaml
-rw-r--r--  1 runner runner 66358 Dec 25 06:01 ashworth-2025.yaml
[... 150 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 449,
 "limit": 371
}
```

```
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
460	   by subject, session and condition, and the ranges and units of every
461	   variable used. State each check of the metadata against the data.
462	3. **One section per tested claim.** Quote the claim. The cells that show the
463	   result carry the tag `claim:<id>`.
464	   - Print the numbers the conclusion rests on; a figure alone is not enough.
465	   - Give the range of every plotted quantity, or say how many points fall
466	     outside the axes.
467	   - When cells or trials come from several animals, break the result down by
468	     animal, or by session when there is one subject.
[... 351 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/nossenson-2016/mua.py
```

**Agent calls Bash**

```bash
cat attempts/nossenson-2016-01.yaml
```

**Agent calls Bash**

```bash
cat claims/nossenson-2016.yaml; cat transcripts/nossenson-2016/author-revise-1-report.md
```

```
<persisted-output>
Output too large (37.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8baf79c7-2603-4468-b349-2055c3abcc79/tool-results/by2y1cjwj.txt

Preview (first 2KB):
"""Loading and detectors for CRCNS bst-1, after Nossenson, Magal & Messer (2016).

Data: crcns:bst-1/unversioned (doi:10.6080/K0HT2M77), streamed from the public bucket.

Where each choice comes from ("paper" is doi:10.1016/j.neucom.2015.10.007; "supplement" is its
supplementary material; "code" is MUA_detector_code.zip, distributed with the data set; M1 to M6 are
the shared methods at the head of claims/nossenson-2016.yaml):

- Channel: third column of the code's pn_files2_with_line_numbers_win.csv, read from the zip.
- Stimulus durations Ts: supplement, Table 1. Energy memories: legends of supplement Figure 5 (M4).
- M1: paper 2.3.5. Stop bands of +-10 Hz, one pole pair: code, mua_signal_generation.m.
- Constant offset: the digitized traces sit on a constant of up to 170 counts. The model takes the mean
  to be zero (paper 2.2.1, equation 2), and the code high-pass filters every trace. ASSUMPTION: the
  recording's mean is subtracted. `prep="code"` runs the code's own filtering as a variant.
- M2: paper 3.2.2 (six standard deviations). The code uses five, on the first 10 stimuli.
- Fit windows (steady response from 150 ms after the response onset; no response from 300 ms after
[... 11 more lines not kept]
```

```
<persisted-output>
Output too large (49.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8baf79c7-2603-4468-b349-2055c3abcc79/tool-results/bzl2ias4p.txt

Preview (first 2KB):
schema_version: 3
id: nossenson-2016-01
datasets:
- archive: crcns
  id: bst-1
  version: unversioned
  doi: 10.6080/K0HT2M77
  relation: primary
paper: doi:10.1016/j.neucom.2015.10.007
date: 2026-12-22
entry: nossenson-2016
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 30 more lines not kept]
```

```
Exit code 1
bwrap: Can't find source path .git/config.worktree.lock: No such file or directory
```

**Agent calls Read**

```json
{
 "file_path": "entries/nossenson-2016/mua.py"
}
```

```
1	"""Loading and detectors for CRCNS bst-1, after Nossenson, Magal & Messer (2016).
2	
3	Data: crcns:bst-1/unversioned (doi:10.6080/K0HT2M77), streamed from the public bucket.
4	
5	Where each choice comes from ("paper" is doi:10.1016/j.neucom.2015.10.007; "supplement" is its
6	supplementary material; "code" is MUA_detector_code.zip, distributed with the data set; M1 to M6 are
7	the shared methods at the head of claims/nossenson-2016.yaml):
8	
9	- Channel: third column of the code's pn_files2_with_line_numbers_win.csv, read from the zip.
10	- Stimulus durations Ts: supplement, Table 1. Energy memories: legends of supplement Figure 5 (M4).
11	- M1: paper 2.3.5. Stop bands of +-10 Hz, one pole pair: code, mua_signal_generation.m.
12	- Constant offset: the digitized traces sit on a constant of up to 170 counts. The model takes the mean
13	  to be zero (paper 2.2.1, equation 2), and the code high-pass filters every trace. ASSUMPTION: the
14	  recording's mean is subtracted. `prep="code"` runs the code's own filtering as a variant.
15	- M2: paper 3.2.2 (six standard deviations). The code uses five, on the first 10 stimuli.
16	- Fit windows (steady response from 150 ms after the response onset; no response from 300 ms after
17	  its end), orders of the two spectra (6), 1% white noise added: code,
18	  MUA_parameter_estimation_carmen.m.
19	- Ramp of the stimulus intensity: 10 ms, paper 2.3.3 (the code has 5 ms).
20	- Registers: 1.5 Ts of offsets, one filter per sample; "stimulus present" is offsets 60 to Ns + 64;
[... 830 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/nossenson-2016-01.yaml",
 "limit": 420
}
```

**Agent calls Bash**

```bash
cat transcripts/nossenson-2016/author-revise-1-report.md
```

```
1	schema_version: 3
2	id: nossenson-2016-01
3	datasets:
4	- archive: crcns
5	  id: bst-1
6	  version: unversioned
7	  doi: 10.6080/K0HT2M77
8	  relation: primary
9	paper: doi:10.1016/j.neucom.2015.10.007
10	date: 2026-12-22
11	entry: nossenson-2016
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 400 more lines not kept]
```

```
The revision of `nossenson-2016-01` is finished: 16 claims are now reproduced, 6 partially and 3 not, with none blocked. Before it was 16, 7 and 2. The entry's checks give 0 errors, the final run passed in 47 minutes, and the conclusions match its output. Nothing is committed.

## What changed the numbers
- **Fits:** The old likelihood search stopped early in many files, and in file 20 at its first step. I replaced it with one that starts from two points and keeps the highest likelihood. All 65 fits now converge.
- **Detector gains:** The main analysis now uses the gains of the paper's own covariance model, for every claim. The criterion asks for this, and the protocol puts the Methods before the code. The authors' code drops one term; its gains are shown beside the main results.

## Outcomes that changed

| Claim | Before | Now | Verifier (round 1) | With the code's gains |
|---|---|---|---|---|
| `fig7a-model-detector-90-percent` | not reproduced | reproduced (no false alarms) | not reproduced | not reproduced |
| `fig9b-model-better-after-removal` | partially | reproduced | reproduced | reproduced |
| `fig7-energy-near-optimal-from-one-percent` | reproduced | partially (0.0441, limit 0.044) | reproduced | reproduced |
| `fig9b-detection-at-low-false-alarm` | reproduced | not reproduced (0.596, paper 0.955) | reproduced | reproduced |
| `outlier-removal-restores-roc` | partially | not reproduced (9 of 19) | partially | 11 of 16; all are needed |

**Recorded disagreement:** `gap-large-only-at-low-false-alarm` stays partially reproduced (10 of 20), where the verifier has reproduced. With the code's gains it holds in 16 of 17 recordings, and would be reproduced only if files 10 to 12 also held.

**For round 2:** the choice of gains matters most. The code's gains come closer to the paper in file 5 and across recordings; the paper's model does in file 15. Neither set reproduces every claim.

[... 11 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/nossenson-2016.yaml"
}
```

```
1	# Claims for Nossenson, Magal & Messer (2016), "Detection of stimuli from multi-neuron activity:
2	# Empirical study and theoretical implications", Neurocomputing; data in CRCNS:bst-1.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
4	# protocol as stated in docs/protocol.md.
5	#
6	# Text read: the version of record (main text with Methods, from the PDF supplied under paper/;
7	# Figures 3, 5, 6, 7, 8 and 9 were read on the PDF pages). The supplement is not a file of its own
8	# under paper/. Its text (preprint dated 2015-11-07) is reproduced in the archive's documentation,
9	# paper/bst-1.data-description.txt, and was read there, as the paper's supplement: its legends and
10	# its Table 1. Its figures were not available as images, so no value or curve was read from them.
11	# Every quote is from the main text. The main text cites "Appendix B.5" (ROC curves) and "Appendix C"
12	# (stimulus timing); in the supplement as read these are its Figure 5 and its Table 1.
13	#
14	# Code: the main text links none. The archive's documentation says that the detector code is
15	# distributed with the data (MUA_detector_code.zip, top script
16	# MUA_real_data_detection_carmen_test_bench.m). It was NOT read, because it is one of the dataset's
17	# files, which a reader does not open. A detail called open below is open in the paper; that code
18	# may settle it, and the protocol then says to follow it where the Methods are silent.
19	#
20	# The data the paper used: 20 multi-unit recordings from the inferior colliculus and pontine
[... 485 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/nossenson-2016-01.yaml",
 "offset": 420
}
```

```
420	    10 stimuli) are run.
421	- claim: recording-1-lower-performance
422	  outcome: reproduced
423	  notebook: reproduce_nossenson_2016.ipynb
424	  output: claim:recording-1-lower-performance
425	  notes: Recording 1 is below the median of the others for both detectors at both values of PFA. At 0.01 it
426	    is the lowest of the 20, with 0.002 (model) and 0.07 (energy) against medians of 0.98 and 0.93. At 1.178E-4
427	    neither detector finds anything in it, against medians of 0.43 and 0.18; two other recordings share the
428	    zero for the model based detector. The code's gains agree.
429	  deviations:
430	  - The detector's register range and onset prior are taken from the authors' code, as the paper does not give
431	    them. The gains of the paper's covariance model and those of the authors' code give this outcome.
432	  - The part of the recording scored is open in the paper; both readings (all of it, and all after the first
433	    10 stimuli) are run.
434	findings:
435	- kind: metadata_insufficient
436	  about: data
437	  severity: major
438	  statement: The headers give the unit of every electrode channel as volt with scale 1, but the values are
439	    16 bit integers with a constant offset of up to 172 counts. The conversion (10 V range, gain 10,000) is
[... 312 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('entries/nossenson-2016/reproduce_nossenson_2016.ipynb'))
for i,c in enumerate(nb['cells'][:50]):
    print(f"=== {i} {c['cell_type']} {c.get('id')} {c['metadata'].get('tags','')}"); print(''.join(c['source']))
E
```

```
<persisted-output>
Output too large (41.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8baf79c7-2603-4468-b349-2055c3abcc79/tool-results/bboxfsm3r.txt

Preview (first 2KB):
=== 0 markdown c000 
# Detecting stimuli from multi-neuron activity: Nossenson, Magal & Messer (2016) on CRCNS bst-1

**Paper.** Nossenson N, Magal A, Messer H (2016). Detection of stimuli from multi-neuron activity: Empirical study and theoretical implications. *Neurocomputing*. [doi:10.1016/j.neucom.2015.10.007](https://doi.org/10.1016/j.neucom.2015.10.007)

**Dataset.** [CRCNS bst-1](https://crcns.org/data-sets/brainstem/bst-1), [doi:10.6080/K0HT2M77](https://doi.org/10.6080/K0HT2M77), recorded as `crcns:bst-1/unversioned`. It holds 20 recordings of multi-unit activity from the inferior colliculus and pontine nucleus of anesthetized rats that heard bursts of white noise.

**Why this version.** CRCNS publishes one copy of this dataset and gives it no version number, and the paper cites none. The copy is identified by the MD5 of each file in the archive's `checksums.md5`; the data check computes the MD5 of every recording it reads, compares it with that list and prints it. The files are streamed from the archive's public bucket and nothing is saved to disk.

**Text the claims were read from.** The version of record with its Methods, and the supplement as reproduced in the dataset's documentation (`claims/nossenson-2016.yaml`). Where both are silent on a method, this notebook follows the authors' code, which is one of the dataset's files (`MUA_detector_code.zip`). M1 to M6 below are the shared methods at the head of the claims file; `mua.py` gives the source of each choice.

**What is compared.** A *model based detector* (a bank of Kalman filters giving the log likelihood ratio of a response to the stimulus) and three *energy detectors* (the squared voltage through a leaky integrator with memory Tmemory, a fraction of the stimulus durat
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('entries/nossenson-2016/reproduce_nossenson_2016.ipynb'))
for i,c in enumerate(nb['cells']):
    if i<50: continue
    print(f"=== {i} {c['cell_type']} {c.get('id')} {c['metadata'].get('tags','')}"); print(''.join(c['source']))
E
ls executed 2>/dev/null; lscpu | head -20; date -u
```

```
<persisted-output>
Output too large (37.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8baf79c7-2603-4468-b349-2055c3abcc79/tool-results/bia4ue1jo.txt

Preview (first 2KB):
=== 50 markdown c049 
**Result: reproduced, on an assumption.** With the gains of the paper's covariance model, the model based detector reaches 90% detection in file 15 with no false alarm among 998,873 stimulus-free samples, and with none after the first 10 stimuli, from both starts of the fit. The outcome rests on two choices. With the gains of the authors' code, which drop a term of that model, the PFA is 0.0015 (1506 samples, all but 10 of them in one event at 126.4 s), 5 times lower than the best energy detector, and the claim would not be reproduced. Counting "stimulus present" from the first register, and not from the 60th as the code does, gives 10 false alarm samples, a PFA of 1.0E-5. The authors' full pipeline gives 2.2E-5 (22 samples).
=== 51 markdown c050 
## Energy detector Ts/8: 90% detection at PFA 0.007

`fig7a-energy-detector-90-percent`

> In file 15 the first energy detector to reach 90% detection is the one with the intermediate integration time (Ts/8), at a false alarm probability of 0.007.
>
> "to cross this detection probability is the detector with the intermediate integration time (Tmemory = Ts/8), and it reaches 90% detection probability at a false alarm probabil ity of 0.007"
>
> (Results 3.2.1, paragraph 2; Figure 7a (file 15))
=== 52 code c051 ['claim:fig7a-energy-detector-90-percent']
for run in ("raw", "clean", "code"):
    for part in ("a", "b", "code"):
        r = D[15, run]["pfa90"][part]
[... 10 more lines not kept]
```

**Agent**

The main round-2 problem is that the fit isn't repeatable across runs. I'm reading the notebook and the check rules first, then I'll track down the cause.

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8baf79c7-2603-4468-b349-2055c3abcc79/tool-results/bboxfsm3r.txt"
}
```

```
1	=== 0 markdown c000 
2	# Detecting stimuli from multi-neuron activity: Nossenson, Magal & Messer (2016) on CRCNS bst-1
3	
4	**Paper.** Nossenson N, Magal A, Messer H (2016). Detection of stimuli from multi-neuron activity: Empirical study and theoretical implications. *Neurocomputing*. [doi:10.1016/j.neucom.2015.10.007](https://doi.org/10.1016/j.neucom.2015.10.007)
5	
6	**Dataset.** [CRCNS bst-1](https://crcns.org/data-sets/brainstem/bst-1), [doi:10.6080/K0HT2M77](https://doi.org/10.6080/K0HT2M77), recorded as `crcns:bst-1/unversioned`. It holds 20 recordings of multi-unit activity from the inferior colliculus and pontine nucleus of anesthetized rats that heard bursts of white noise.
7	
8	**Why this version.** CRCNS publishes one copy of this dataset and gives it no version number, and the paper cites none. The copy is identified by the MD5 of each file in the archive's `checksums.md5`; the data check computes the MD5 of every recording it reads, compares it with that list and prints it. The files are streamed from the archive's public bucket and nothing is saved to disk.
9	
10	**Text the claims were read from.** The version of record with its Methods, and the supplement as reproduced in the dataset's documentation (`claims/nossenson-2016.yaml`). Where both are silent on a method, this notebook follows the authors' code, which is one of the dataset's files (`MUA_detector_code.zip`). M1 to M6 below are the shared methods at the head of the claims file; `mua.py` gives the source of each choice.
11	
12	**What is compared.** A *model based detector* (a bank of Kalman filters giving the log likelihood ratio of a response to the stimulus) and three *energy detectors* (the squared voltage through a leaky integrator with memory Tmemory, a fraction of the stimulus duration Ts). Each is thresholded. PD is the share of stimulus time it flags and PFA the share of stimulus-free time.
13	
14	MD5 of the recordings read, from `checksums.md5`:
15	
16	| File | MD5 |
17	|---|---|
18
[... 493 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8baf79c7-2603-4468-b349-2055c3abcc79/tool-results/bia4ue1jo.txt"
}
```

```
1	=== 50 markdown c049 
2	**Result: reproduced, on an assumption.** With the gains of the paper's covariance model, the model based detector reaches 90% detection in file 15 with no false alarm among 998,873 stimulus-free samples, and with none after the first 10 stimuli, from both starts of the fit. The outcome rests on two choices. With the gains of the authors' code, which drop a term of that model, the PFA is 0.0015 (1506 samples, all but 10 of them in one event at 126.4 s), 5 times lower than the best energy detector, and the claim would not be reproduced. Counting "stimulus present" from the first register, and not from the 60th as the code does, gives 10 false alarm samples, a PFA of 1.0E-5. The authors' full pipeline gives 2.2E-5 (22 samples).
3	=== 51 markdown c050 
4	## Energy detector Ts/8: 90% detection at PFA 0.007
5	
6	`fig7a-energy-detector-90-percent`
7	
8	> In file 15 the first energy detector to reach 90% detection is the one with the intermediate integration time (Ts/8), at a false alarm probability of 0.007.
9	>
10	> "to cross this detection probability is the detector with the intermediate integration time (Tmemory = Ts/8), and it reaches 90% detection probability at a false alarm probabil ity of 0.007"
11	>
12	> (Results 3.2.1, paragraph 2; Figure 7a (file 15))
13	=== 52 code c051 ['claim:fig7a-energy-detector-90-percent']
14	for run in ("raw", "clean", "code"):
15	    for part in ("a", "b", "code"):
16	        r = D[15, run]["pfa90"][part]
17	        print(f"  {run:5s} part {part:4s}:", {q: round(r[q][0], 5) for q in D[15, run]["names"]}, "first:", min(D[15, run]["names"], key=lambda q: r[q][0]))
18	=== 53 markdown c052 
19	**Result: reproduced.** Among the energy detectors Ts/8 is the first to reach 90% detection, at a PFA of 0.0075 over the whole recording and 0.0077 after the first 10 stimuli (paper 0.007, tolerance 0.0007). Ts/32 needs 0.022 and Ts/2 0.081.
20	=== 54 markdown c053 
[... 393 more lines not kept]
```

**Agent calls Bash**

```bash
ls executed 2>/dev/null; lscpu | grep -E "Model name|Flags" | cut -c1-2000 | grep -oE "Model name.*|avx[^ ]*" | sort -u; date -u; grep -n "proposed\|agrees" tools/entry.py tools/*.py | head -60; ls tools; which uv python; python --version
```

```
nossenson-2016
Model name:                              Intel(R) Xeon(R) 6975P-C
avx
avx2
avx512_bf16
avx512_bitalg
avx512_fp16
avx512_vbmi2
avx512_vnni
avx512_vpopcntdq
avx512bw
avx512cd
avx512dq
avx512f
avx512ifma
avx512vbmi
avx512vl
avx_vnni
Fri Dec 25 06:07:34 UTC 2026
tools/entry.py:427:                agreed[r["claim"]] = r.get("outcome") if r.get("agrees") else None
[... 84 more lines not kept]
```

**Agent calls Bash**

```bash
grep -c . transcripts/nossenson-2016/author-revise-1.md; grep -n -i "differ\|repeat\|local max\|other start\|thread\|BLAS\|machine" transcripts/nossenson-2016/author-revise-1.md | cut -c1-300 | tail -90
```

```
2266
624:import os; os.environ["OPENBLAS_NUM_THREADS"]="1"
683:import os; os.environ["OPENBLAS_NUM_THREADS"]="1"
923:import os; os.environ["OPENBLAS_NUM_THREADS"]="1"
1081:    choices that are this entry's own (segments of 512, floors of 0.01 and 0.2, other starting rates)."""
1117:    from other starting choices."""''')
1146:import os; os.environ["OPENBLAS_NUM_THREADS"]="1"
1232:    from other starting choices."""''','''run: clean, clean10 or raw; approx and approx_raw, the
1234:    to zero; restart and approx_restart use the fit from other starting choices."""''')
1248:import os; os.environ["OPENBLAS_NUM_THREADS"]="1"
1289:import os; os.environ["OPENBLAS_NUM_THREADS"]="1"
1310: "content": "\"\"\"Code cell edits of the notebook, by cell id. Run once on the committed notebook.\"\"\"\nimport json\nP = \"entries/nossenson-2016/reproduce_nossenson_2016.ipynb\"\nnb = json.load(open(P))\nC = {c[\"id\"]: c for c in nb[\"cells\"]}\n\n\ndef get(i): return \"\".join(C[i][\"sour
1508:rep('to zero; restart and approx_restart use the fit from other starting choices."""','to zero; other and approx_other use the fit from the start with the lower likelihood."""')
1526:import os; os.environ["OPENBLAS_NUM_THREADS"]="1"
1570:import os; os.environ["OPENBLAS_NUM_THREADS"]="1"
1624:rep("- STARTS: every fit is made twice,","- STARTS: the likelihood has local maxima, so every fit is made from two starts,")
1629:    log likelihood from each start and box, and `other` the best fit from the other start."""''')
1658:rep('''"gain, box 3": f["gain_by_box"][3.0], "gain, box 6": f["gain_by_box"][6.0], "steps"''','''"log lik. gain": f["L1"] - f["L0"], "start kept": f["start"], "other start": f["other"]["L1"] - f["L1"], "steps"''')
1662:s=s.replace('"restart": "exact gains, other starting choices", "approx_restart": "code\'s gains, other starting choices"','"other": "exact gains, other start", "approx_other": "code\'s gains, other start"')
1984:file 5 clean          part a PFA 0 to 1    : higher at
[... 33 more lines not kept]
```

**Agent**

Each run landed on a different CPU type, so the differences may come from the hardware. The last executed copy is still here, so I'll check what it printed.

**Agent calls Bash**

```bash
sed -n 395,470p tools/entry.py; ls -laR executed/nossenson-2016 | head -30; cat executed/nossenson-2016/*stamp* 2>/dev/null | head -c 1500; git status --short | head
python3 - <<'E'
import json,glob
nb=json.load(open(glob.glob('executed/nossenson-2016/*.ipynb')[0]))
for i in (11,12,49,71,74,77,80,83,86):
    print('=====',i)
    for o in nb['cells'][i].get('outputs',[]): print(''.join(o.get('text',''))[:9000])
E
```

**Agent calls Bash**

```bash
sed -n 1900,2090p transcripts/nossenson-2016/author-revise-1.md | cut -c1-900
```

```
<persisted-output>
Output too large (43.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8baf79c7-2603-4468-b349-2055c3abcc79/tool-results/b6ww9ugyg.txt

Preview (first 2KB):
                report.error(where, f"finding {n}: it is {f['severity']}; name the notebook and the tagged cell whose "
                                    f"output shows it (`notebook`, `output`)")
            # As for an outcome, only the latest attempt's cells are checked against the entry as it is now.
            if shown and path == mine[-1]:
                if shown not in listed:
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
[... 11 more lines not kept]
```

````
19 r_on_ss=r_on_ss-mean(r_on_ss,2)*ones(1,Non);
20 r_off_ss=r_off_ss-mean(r_off_ss,2)*ones(1,Noff);
21 r_on_reshape=reshape(r_on_ss',1,Non*Navg);
22 r_off_reshape=reshape(r_off_ss',1,Noff*Navg);
25 [Pr_on_LF,Fr_on_LF] = pwelch(r_on_reshape,boxcar(Non),0,Non,fs);
26 [Pr_off_LF,Fr_off_LF] = pwelch(r_off_reshape,boxcar(Noff),0,Noff,fs); 
28  Noff_IF=round(Noff/2);
29  Nspectrum_off_IF=Noff_IF*floor(Navg*Noff/Noff_IF)
30  Non_IF=round(Non/2);
31  Nspectrum_on_IF=Non_IF*floor(Navg*Non/Non_IF);
33 Noff_HF=round(Noff/10);
[... 60 more lines not kept]
```

```
Permission for this tool use was denied. It requires approval, and this session has no approval surface — nobody can answer a permission prompt here — so it was denied automatically. The action was NOT performed; do not claim it succeeded, and do not retry it: this action, and anything else that requires approval, will be denied the same way for the rest of this session. Tell the user what was blocked and why you needed it, then continue with the parts of the task that do not require approval. What required approval: Claude requested permissions to edit /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bf6502bd-c6cb-4b44-b138-e375a3230430/tool-results/b3vggysra.txt which is a sensitive file.
```

```
Permission for this tool use was denied. It requires approval, and this session has no approval surface — nobody can answer a permission prompt here — so it was denied automatically. The action was NOT performed; do not claim it succeeded, and do not retry it: this action, and anything else that requires approval, will be denied the same way for the rest of this session. Tell the user what was blocked and why you needed it, then continue with the parts of the task that do not require approval. What required approval: This Bash command contains multiple operations. The following part requires approval: sed -n '/c060/,$p' /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-re
[... 171 more lines not kept]
````

**Agent calls Bash**

```bash
sed -n 1,60p /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8baf79c7-2603-4468-b349-2055c3abcc79/tool-results/b6ww9ugyg.txt | cut -c1-400
```

```
report.error(where, f"finding {n}: it is {f['severity']}; name the notebook and the tagged cell whose "
                                    f"output shows it (`notebook`, `output`)")
            # As for an outcome, only the latest attempt's cells are checked against the entry as it is now.
            if shown and path == mine[-1]:
                if shown not in listed:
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
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json,glob
nb=json.load(open(glob.glob('executed/nossenson-2016/*.ipynb')[0]))
for i in (11,12,49,71,74):
    print('=====',i)
    for o in nb['cells'][i].get('outputs',[]): print(''.join(o.get('text',''))[:9000])
E
```

```
===== 11
87 detector passes, 31 minutes since the start

===== 12
Fits after outlier removal
      toffset ms  var on/off   ggain    R0     R1  ggain 1st  R0 1st  R1 1st  log lik. start  log lik. gain start kept  other start  steps  last gain  |gradient| start         end  converged  at box  residual/off  outliers in fit
file                                                                                                                                                                                                                                 
1          15.12        1.11   66.11  4.25   1.62      69.79    0.05    1.82      -499122.78         510.44     second        -0.08     87       0.00           2895.97       25.02       True       0          0.18             True
2          12.46        1.11   34.25  0.31   1.98      32.22    0.49    1.78      -489099.51         497.29      first      -176.14     16       0.01           2891.83     5088.10       True       0          0.16             True
3           9.80        1.37   17.63  4.95   7.79      28.10    4.17    9.71      -514984.73         315.38      first        -0.00     24       0.00           7414.85       11.56       True       1          0.16            False
4           9.80        1.63   37.08  4.61  11.37      54.59    1.22   10.10      -528282.70         422.24      first       -15.79     64       0.00           1472.37       71.68       True       1          0.20            False
5           8.96        1.54   33.69  0.01   9.15      42.78    0.05   10.46      -515600.54         202.45     second        -0.00     22       0.00           3944.99       10.30       True       1          0.19            False
6          10.36        1.59   30.11  6.19  13.08      55.58    2.01   10.80      -516467.71         388.49     second      -222.58     27       0.00          13342.91   180113.80       True       0          0.18            False
7           9.63        1.37  112.55  1.26   7.92     102.14    1.7
[... 118 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json,glob
nb=json.load(open(glob.glob('executed/nossenson-2016/*.ipynb')[0]))
print(nb['metadata'])
for i in (77,80,83,86):
    print('=====',i)
    for o in nb['cells'][i].get('outputs',[]): print(''.join(o.get('text',''))[:7000])
E
ls -la executed/nossenson-2016; grep -n "stamp\|fresh\|TIMEOUT\|timeout" tools/entry.py | head -30
```

```
{'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}, 'language_info': {'codemirror_mode': {'name': 'ipython', 'version': 3}, 'file_extension': '.py', 'mimetype': 'text/x-python', 'name': 'python', 'nbconvert_exporter': 'python', 'pygments_lexer': 'ipython3', 'version': '3.13.18'}}
===== 77
   after removal                                  without removal                                 
          better least difference share not above          better least difference share not above
1          False        -0.076706        0.962559           False        -0.087669             1.0
2           True         0.289874             0.0            True          0.31325             0.0
3          False        -0.145846        0.064331           False        -0.137038        0.073895
4          False        -0.651936         0.10857           False        -0.447874        0.110981
5          False        -0.519092        0.174377           False          -0.6229        0.403733
7           True         0.078498             0.0           False        -0.650931        0.628441
8           True         0.208988             0.0            True         0.203618             0.0
9           True         0.093396             0.0            True         0.095308             0.0
10         False         -0.58067        0.994175           False        -0.535797             1.0
11         False        -0.067808        0.031258           False        -0.297917        0.067617
12         False        -0.183319        0.013967            True         0.005627             0.0
13         False        -0.740813        0.233568           False        -0.780865        0.207772
14         False        -0.092492        0.050327           False        -0.641681        0.408859
15          True         0.019449             0.0            True         0.019509             0.0
16          True         0.021582             0.0            True         0.021601          
[... 172 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w && cd $TMPDIR/w && cp $OLDPWD/entries/nossenson-2016/mua.py . 2>/dev/null; R= cp $R/entries/nossenson-2016/mua.py .; cp -r $R/executed/nossenson-2016/reproduce_nossenson_2016.ipynb old_exec.ipynb; cp -r $R/executed/nossenson-2016/.venv venv_keep 2>/dev/null; echo $TMPDIR
cat > land.py <<'E'
import os,sys,time
os.environ["OPENBLAS_NUM_THREADS"]="1"
import numpy as np, mua
from concurrent.futures import ProcessPoolExecutor
def go(k):
    t=time.time(); ch=mua.channel_table()[k][0]; d,_=mua.load(k,ch); t1=time.time()
    r=mua.clean(d["r"],mua.outlier_threshold(d))
    f=mua.fit_model(d,r); return k,f["all"],f["L1"],t1-t,time.time()-t1,{q:round(v,2) for q,v in zip("gR",f["gR"])}
if __name__=="__main__":
    with ProcessPoolExecutor(4) as p:
        for k,a,L,t,u,g in p.map(go,[5,6,15,17]): print(k,round(L,2),{q[0]+str(int(q[1])):round(v-L,1) for q,v in a.items()},round(t),round(u),g,flush=True)
E
P=$R/executed/nossenson-2016/.venv/bin/python; ls $P
for e in "A=1" "NUMBA_CPU_NAME=haswell NUMBA_CPU_FEATURES= OPENBLAS_CORETYPE=Haswell" "OPENBLAS_CORETYPE=Haswell" "NUMBA_CPU_NAME=generic OPENBLAS_CORETYPE=Prescott"; do echo "## $e"; rm -rf __pycache__; env $e NUMBA_CACHE_DIR=$TMPDIR/nc$RANDOM $P land.py; done; date -u
```

```
/tmp/claude-1001
executed/nossenson-2016/.venv/bin/python
## A=1
5 -515362.78 {'first3': np.float64(0.0), 'first5': np.float64(-0.0), 'second3': np.float64(-35.3), 'second5': np.float64(-35.3)} 2 29 {'g': np.float64(34.61), 'R': np.float64(0.84)}
6 -516079.1 {'first3': np.float64(-222.7), 'first5': np.float64(-222.7), 'second3': np.float64(0.0), 'second5': np.float64(-0.1)} 2 20 {'g': np.float64(30.17), 'R': np.float64(6.2)}
15 -711921.21 {'first3': np.float64(-327.3), 'first5': np.float64(-327.3), 'second3': np.float64(0.0), 'second5': np.float64(-344.6)} 2 24 {'g': np.float64(118.13), 'R': np.float64(1.0)}
17 -711141.64 {'first3': np.float64(-0.0), 'first5': np.float64(0.0), 'second3': np.float64(-4.0), 'second5': np.float64(-4.0)} 2 20 {'g': np.float64(194.04), 'R': np.float64(0.01)}
## NUMBA_CPU_NAME=haswell NUMBA_CPU_FEATURES= OPENBLAS_CORETYPE=Haswell
5 -515362.78 {'first3': np.float64(0.0), 'first5': np.float64(-0.0), 'second3': np.float64(-34.4), 'second5': np.float64(-34.4)} 1 29 {'g': np.float64(34.62), 'R': np.float64(0.84)}
6 -516081.43 {'first3': np.float64(-220.2), 'first5': np.float64(-220.2), 'second3': np.float64(0.0), 'second5': np.float64(-2.3)} 2 20 {'g': np.float64(29.74), 'R': np.float64(6.25)}
15 -712245.62 {'first3': np.float64(-2.9), 'first5': np.float64(-2.9), 'second3': np.float64(0.0), 'second5': np.float64(-4.8)} 2 17 {'g': np.float64(128.69), 'R': np.float64(0.79)}
17 -710771.49 {'first3': np.float64(-1.3), 'first5': np.float64(0.0), 'second3': np.float64(-52.8), 'second5': np.float64(-52.8)} 2 18 {'g': np.float64(188.42), 'R': np.float64(0.36)}
## OPENBLAS_CORETYPE=Haswell
5 -515362.78 {'first3': np.float64(0.0), 'first5': np.float64(-0.0), 'second3': np.float64(-34.4), 'second5': np.float64(-34.4)} 2 29 {'g': np.float64(34.62), 'R': np.float64(0.84)}
6 -516081.43 {'first3': np.float64(-220.2), 'first5': np.float64(-220.2), 'second3': np.float64(0.0), 'second5': np.float64(-2.3)} 2 20 {'g': np.float64(29.74), 'R': np.float64(6.25)}
15 
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > prep.py <<'E'
import os; os.environ["OPENBLAS_NUM_THREADS"]="1"
import pickle,mua,time
from concurrent.futures import ProcessPoolExecutor
T=mua.channel_table()
def go(k):
    d,_=mua.load(k,T[k][0]); r=mua.clean(d["r"],mua.outlier_threshold(d))
    fs,Ns=d["fs"],d["Ns"]; pre=int(round(.1*fs)); n=pre+Ns+int(round(.5*fs))
    return k,dict(R=mua.raster(r,d["on"][:10],pre,n),fs=fs,Ns=Ns,pre=pre)
if __name__=="__main__":
    with ProcessPoolExecutor(4) as p: pickle.dump(dict(p.map(go,mua.FILES)),open("win.pkl","wb"))
E
cat > multi.py <<'E'
import os,sys; os.environ["OPENBLAS_NUM_THREADS"]="1"
import pickle,time,itertools,numpy as np,mua
from scipy.optimize import least_squares
from concurrent.futures import ProcessPoolExecutor
W=pickle.load(open("win.pkl","rb"))
G=[(ns,fx,fn,p0) for ns in (256,512) for fx,fn in ((1e-3,.05),(1e-2,.2)) for p0 in (((30,1,10),(100,5,20)),((60,10,5),(300,20,50)))]
def ff(freq,psd,fs,r):
    e=np.exp(-2j*np.pi*np.outer(freq/fs,np.arange(7))); tgt=.5*np.log(np.maximum(psd,psd.max()*1e-4)); w=np.sqrt(np.maximum(psd/psd.max(),1e-3))**.5
    def res(u):
        b,a=mua.biquads(u); return w*(np.log(np.abs(e@b)+1e-12)-np.log(np.abs(e@a)+1e-12)-tgt)
    th=2*np.pi*np.array([400,1200,2500])/fs; c2=np.full(3,r**2); c1=np.clip(-2*r*np.cos(th)/(1+c2),-.98,.98)
    s=least_squares(res,np.r_[np.ravel(np.column_stack([np.arctanh(c1),np.arctanh(c2)])),np.arctanh(np.array([-.9,.0,0.,.0,.5,.0])),tgt.mean()],max_nfev=200)
    return s.x
def go(a):
    k,(ns,fx,fn),r=a; w=W[k]; t=time.time()
    f=mua.fit_variance(w["R"],w["fs"],w["Ns"],w["pre"]); tv=time.time()-t
    g,R0,R1=np.exp(f["p"]); ron,roff=R1*(R0+g)/(g+R0+R1),R1*R0/(R0+R1)
    fr,Pon=mua.periodogram(w["R"][:,f["on"]],w["fs"],ns); _,Poff=mua.periodogram(w["R"][:,f["off"]],w["fs"],ns)
    diff=Pon-Poff
    if not f["usable"] or f["von"]/f["voff"]<1.32: diff=Poff*max(f["von"]/f["voff"]-1,.02)
    diff=np.maximum(diff,diff.max()*fx); Gx=diff/(ron-roff); Gn=np.maximum(Poff-roff*Gx,Poff*fn)
    u0=np.r_[ff(fr,Gx,w["fs"],r),ff(fr,Gn,w["fs"],r),f["p"]]
    q=mua.search(u0,w["R"],mua.shift(f["s2"],f["k0"]),w["fs"],5.0)
    return k,(ns,fx,r),f["k0"],q,tv,time.time()-t
if __name__=="__main__":
    ks=[int(x) for x in sys.argv[1].split(",")]
    jobs=[(k,(ns,fx,fn),r) for k in ks for ns in (256,512) for fx,fn in ((1e-3,.05),(1e-2,.2)) for r in (.5,.7,.85)]
    out=[]
    with ProcessPoolExecutor(4) as p: out=list(p.map(go,jobs))
    pickle.dump(out,open(f"multi_{sys.argv[1]}_{sys.argv[2]}.pkl","wb"))
    for k in ks:
        o=[x for x in out if x[0]==k]; L=np.array([x[3]["L1"] for x in o]); print(k,round(L.max(),1),np.sort(np.round(L-L.max(),1))[::-1], "k0",{x[2] for x in o},"s/search",round(np.mean([x[5] for x in o]),1),"tv",round(o[0][4],1),"steps",[x[3]["nit"] for x in o])
E
P=executed/nossenson-2016/.venv/bin/python
time $P prep.py; time $P multi.py 5,17 sky; time OPENBLAS_CORETYPE=Prescott $P multi.py 5,17 pre; date -u
```

```
real	0m17.350s
user	0m10.155s
sys	0m1.812s
5 -515362.7 [ 0.000e+00 -1.000e-01 -3.130e+01 -3.540e+01 -3.540e+01 -3.540e+01
 -3.540e+01 -3.540e+01 -3.540e+01 -3.560e+01 -2.818e+02 -2.820e+02] k0 {64} s/search 6.3 tv 1.1 steps [60, 57, 27, 45, 23, 11, 13, 15, 17, 18, 22, 19]
17 -710771.5 [   0.    -0.   -52.8  -52.8  -54.7  -55.2 -370.2 -370.2 -372.  -383.
 -383.  -383.1] k0 {80} s/search 6.3 tv 0.9 steps [36, 19, 21, 37, 22, 36, 22, 76, 21, 15, 14, 12]

real	0m41.944s
user	2m29.894s
sys	0m0.670s
5 -515394.0 [   0.    -4.1   -4.1   -4.1   -4.1   -4.1   -4.1 -250.2 -250.4 -250.4
 -250.5 -250.6] k0 {64} s/search 4.8 tv 1.0 steps [36, 30, 37, 41, 23, 8, 16, 8, 8, 18, 18, 22]
17 -710771.5 [  -0.     0.   -51.6  -52.8  -55.2 -371.9 -372.  -383.  -383.  -383.2
 -383.2 -391.5] k0 {80} s/search 7.9 tv 0.9 steps [38, 22, 43, 40, 40, 35, 56, 20, 75, 18, 15, 19]

real	0m41.913s
user	2m31.824s
sys	0m0.584s
Fri Dec 25 06:12:16 UTC 2026
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > hop.py <<'E'
import os,sys; os.environ["OPENBLAS_NUM_THREADS"]="1"
import pickle,time,zlib,numpy as np,mua
from concurrent.futures import ProcessPoolExecutor
W=pickle.load(open("win.pkl","rb"))
def go(a):
    k,k0,u,seed,sc=a; w=W[k]; rng=np.random.default_rng(seed); s2=mua.intensity(w["fs"],w["Ns"],w["pre"],w["R"].shape[1])
    u0=u.copy(); 
    if sc: u0[:26]+=sc*rng.standard_normal(26); u0[26:]+=.3*rng.standard_normal(3); u0=np.clip(u0,-8,20)
    try: q=mua.search(u0,w["R"],mua.shift(s2,k0),w["fs"],5.0)
    except Exception as e: return None
    return q
if __name__=="__main__":
    ks=[int(x) for x in sys.argv[1].split(",")]; tag=sys.argv[2]; rounds=int(sys.argv[3]); t=time.time()
    st={}
    for f in sys.argv[4:]:
        for x in pickle.load(open(f,"rb")):
            if x[0] in ks and (x[0] not in st or x[3]["L1"]>st[x[0]][1]): st[x[0]]=(x[2],x[3]["L1"],x[3]["u"])
    with ProcessPoolExecutor(4) as p:
        for r in range(rounds):
            jobs=[(k,st[k][0],st[k][2],zlib.crc32(f"{k}/{r}/{j}".encode()),sc) for k in ks for j,sc in enumerate((.2,.5,.5,1.))]
            res=list(p.map(go,jobs))
            for i,k in enumerate(ks):
                qs=res[4*i:4*i+4]; print(k,r,round(st[k][1],1),[None if q is None else round(q["L1"]-st[k][1],1) for q in qs],round(time.time()-t),flush=True)
                for q in qs:
                    if q and q["L1"]>st[k][1]: st[k]=(st[k][0],q["L1"],q["u"])
    pickle.dump(st,open(f"hop_{sys.argv[1]}_{tag}.pkl","wb"))
E
P=executed/nossenson-2016/.venv/bin/python
$P hop.py 5,17 sky 6 multi_5,17_sky.pkl; echo; OPENBLAS_CORETYPE=Prescott $P hop.py 5,17 pre 6 multi_5,17_pre.pkl
```

```
5 0 -515362.7 [np.float64(146.0), np.float64(-333.6), np.float64(-115.8), np.float64(-365.5)] 11
17 0 -710771.5 [np.float64(-35.5), np.float64(-21.5), np.float64(-2368.5), np.float64(-2185.1)] 11
5 1 -515216.7 [np.float64(9.1), np.float64(-26.2), np.float64(-346.4), np.float64(-54.0)] 25
17 1 -710771.5 [np.float64(-4.5), np.float64(-371.3), np.float64(-1554.1), np.float64(-266605.0)] 25
5 2 -515207.6 [np.float64(170.5), np.float64(-9.2), np.float64(-56.5), np.float64(-123704.4)] 41
17 2 -710771.5 [np.float64(0.0), np.float64(-11.8), np.float64(-1175.7), np.float64(-11.7)] 41
5 3 -515037.1 [np.float64(0.1), np.float64(-341.7), np.float64(-198.3), np.float64(-424.6)] 65
17 3 -710771.5 [np.float64(-6.3), np.float64(7.3), np.float64(-524.9), np.float64(-514.9)] 65
5 4 -515036.9 [np.float64(-3.8), np.float64(-476.1), np.float64(-248.8), np.float64(-382.9)] 74
17 4 -710764.2 [np.float64(-402.1), np.float64(-34.8), np.float64(7.6), np.float64(-22417.4)] 74
5 5 -515036.9 [np.float64(-650.7), np.float64(-631.1), np.float64(-464.6), np.float64(-225.2)] 91
17 5 -710756.6 [np.float64(-9.1), np.float64(-10452.8), np.float64(4.7), np.float64(-424.3)] 91

5 0 -515394.0 [np.float64(-3.3), np.float64(-229307.8), np.float64(-62.1), np.float64(-6314.9)] 17
17 0 -710771.5 [np.float64(-16.6), np.float64(-52.2), np.float64(-2296.6), np.float64(-0.3)] 17
5 1 -515394.0 [np.float64(-60.6), np.float64(-6.3), np.float64(-258.9), np.float64(-142.3)] 56
17 1 -710771.5 [np.float64(-63.7), np.float64(3.8), np.float64(-432.1), np.float64(-1217.7)] 56
5 2 -515394.0 [np.float64(-239.2), np.float64(-111.9), np.float64(54.8), np.float64(-35097.7)] 74
17 2 -710767.7 [np.float64(-0.3), np.float64(-399.5), np.float64(-1223.7), np.float64(-771.1)] 74
5 3 -515339.1 [np.float64(-301.9), np.float64(-303.4), np.float64(-624.4), np.float64(-6614.6)] 95
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > look.py <<'E'
import os; os.environ["OPENBLAS_NUM_THREADS"]="1"
import pickle,numpy as np,mua
W=pickle.load(open("win.pkl","rb"))
def show(k,L,u,n):
    fs=W[k]["fs"]; (bx,ax),(bn,an)=mua.biquads(u[:13]),mua.biquads(u[13:26])
    g=lambda c:[f"{abs(np.angle(z))*fs/2/np.pi:.0f}Hz r{abs(z):.3f}" for z in np.roots(c) if z.imag>=0]
    print(k,n,round(L,1),"rates",np.exp(u[26:]).round(2)); print("   spike poles",g(ax),"zeros",g(bx)); print("   bg    poles",g(an),"zeros",g(bn))
m=[x for f in ("multi_5,17_sky.pkl","multi_5,17_pre.pkl") for x in pickle.load(open(f,"rb"))]
for k in (5,17):
    for x in sorted([x for x in m if x[0]==k],key=lambda x:-x[3]["L1"])[:12:3]: show(k,x[3]["L1"],x[3]["u"],x[1])
    for t in ("sky","pre"): s=pickle.load(open(f"hop_5,17_{t}.pkl","rb"))[k]; show(k,s[1],s[2],"hop "+t)
u=m[0][3]["u"]; w=W[5]; import time; s2=mua.shift(mua.intensity(w["fs"],w["Ns"],w["pre"],w["R"].shape[1]),64)
mua.innovations(u,w["R"],s2,w["fs"]); t=time.time(); [mua.innovations(u,w["R"],s2,w["fs"]) for _ in range(20)]; print("ms per eval",(time.time()-t)*50, w["R"].shape)
E
executed/nossenson-2016/.venv/bin/python look.py
```

```
5 (256, 0.001, 0.7) -515362.7 rates [34.59  0.85  9.65]
   spike poles ['1899Hz r0.989', '267Hz r0.956', '0Hz r0.610', '3571Hz r0.014'] zeros ['1895Hz r0.991', '3571Hz r0.658', '246Hz r0.997', '0Hz r0.998']
   bg    poles ['249Hz r0.990', '2537Hz r0.395', '563Hz r0.608'] zeros ['249Hz r0.999', '0Hz r0.893', '3571Hz r0.558', '0Hz r0.425', '3571Hz r0.206']
5 (256, 0.01, 0.5) -515394.0 rates [3.321e+01 1.000e-02 9.100e+00]
   spike poles ['2879Hz r0.999', '473Hz r0.808', '2743Hz r0.240'] zeros ['0Hz r0.956', '0Hz r0.874', '2878Hz r0.999', '3571Hz r0.712', '3571Hz r0.099']
   bg    poles ['250Hz r0.985', '2657Hz r0.434', '528Hz r0.476'] zeros ['249Hz r0.998', '0Hz r0.911', '3571Hz r0.442', '3571Hz r0.438', '0Hz r0.164']
5 (512, 0.01, 0.7) -515398.1 rates [3.368e+01 1.000e-02 9.150e+00]
   spike poles ['1911Hz r0.986', '469Hz r0.806', '3571Hz r0.235', '0Hz r0.326'] zeros ['1906Hz r0.985', '3571Hz r0.725', '0Hz r0.947', '0Hz r0.888', '0Hz r0.351']
   bg    poles ['250Hz r0.985', '2675Hz r0.431', '523Hz r0.471'] zeros ['249Hz r0.998', '0Hz r0.911', '3571Hz r0.449', '3571Hz r0.442', '0Hz r0.163']
5 (512, 0.001, 0.85) -515398.1 rates [3.368e+01 1.000e-02 9.150e+00]
   spike poles ['1911Hz r0.986', '470Hz r0.805', '3571Hz r0.227', '0Hz r0.143'] zeros ['1907Hz r0.985', '3571Hz r0.724', '0Hz r0.945', '0Hz r0.892', '0Hz r0.172']
   bg    poles ['250Hz r0.985', '2675Hz r0.431', '523Hz r0.470'] zeros ['249Hz r0.998', '0Hz r0.911', '3571Hz r0.456', '3571Hz r0.434', '0Hz r0.161']
5 hop sky -515036.9 rates [30.39  1.89  9.3 ]
   spike poles ['150Hz r1.000', '514Hz r0.811', '2926Hz r0.439'] zeros ['3571Hz r0.623', '3571Hz r0.537', '150Hz r0.998', '0Hz r0.860', '0Hz r0.860']
   bg    poles ['255Hz r0.984', '0Hz r0.981', '3571Hz r0.140', '0Hz r0.304', '0Hz r0.196'] zeros ['3571Hz r0.606', '250Hz r1.000', '0Hz r0.997', '0Hz r0.872', '0Hz r0.065']
5 hop pre -515339.1 rates [33.46  0.88  9.1 ]
   spike poles ['3571Hz r0.996', '150Hz r1.000', '388Hz r0.807', '3571Hz r0.234'] zeros ['3571Hz 
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > ident.py <<'E'
import os; os.environ["OPENBLAS_NUM_THREADS"]="1"
import pickle,numpy as np,mua,sys
W=pickle.load(open("win.pkl","rb")); out=[]
for k in (5,15):
    w=W[k]; fits=[mua.first_stage(w["R"],w["fs"],w["Ns"],w["pre"],q) for q in ("first","second")]
    L={(f["start"],b):round(mua.search(f["u0"],w["R"],mua.shift(f["s2"],f["k0"]),w["fs"],b)["L1"],1) for f in fits for b in mua.BOXES}
    out.append((k,*[float(v) for v in L.values()]))
print(sys.argv[1],out)
E
P=executed/nossenson-2016/.venv/bin/python
echo "target 5: all -515398.1; 15: -712248.5 -712248.5 -711922.8 -712265.9"
run(){ OPENBLAS_CORETYPE=$1 NUMBA_CPU_NAME=$2 NUMBA_CACHE_DIR=$TMPDIR/nc_$2 $P ident.py "$1/$2"; }
export P; export -f run
printf '%s\n' "Zen znver3" "Haswell znver4" "SkylakeX znver4" "Cooperlake skylake-avx512" "SkylakeX icelake-server" "Zen znver4" "Sandybridge haswell" "SkylakeX skylake-avx512" | xargs -P4 -L1 bash -c 'run $0 $1' 2>&1 | tail -20
```

**Agent calls Bash**

```bash
grep -rn "runs-on" .github/workflows/attempt.yml .github/workflows/*.yml | sort -u -k2 | head; python3 -c "
import json;print(open('executed/nossenson-2016/.clean-run.json').read(),open('executed/nossenson-2016/result.json').read())"
```

```
target 5: all -515398.1; 15: -712248.5 -712248.5 -711922.8 -712265.9
Zen/znver3 [(5, -515362.8, -515362.8, -515397.2, -515397.2), (15, -712248.5, -712248.5, -712245.6, -712250.4)]
Haswell/znver4 [(5, -515362.8, -515362.8, -515397.2, -515397.2), (15, -712248.5, -712248.5, -712245.6, -712250.4)]
Cooperlake/skylake-avx512 [(5, -515362.8, -515362.8, -515398.1, -515398.1), (15, -712248.5, -712248.5, -711921.2, -712265.8)]
SkylakeX/znver4 [(5, -515362.8, -515362.8, -515398.1, -515398.1), (15, -712248.5, -712248.5, -711921.2, -712265.8)]
Zen/znver4 [(5, -515362.8, -515362.8, -515397.2, -515397.2), (15, -712248.5, -712248.5, -712245.6, -712250.4)]
SkylakeX/icelake-server [(5, -515362.8, -515362.8, -515398.1, -515398.1), (15, -712248.5, -712248.5, -711921.2, -712265.8)]
SkylakeX/skylake-avx512 [(5, -515362.8, -515362.8, -515398.1, -515398.1), (15, -712248.5, -712248.5, -711921.2, -712265.8)]
Sandybridge/haswell [(5, -515363.0, -515362.7, -515398.1, -515398.1), (15, -711921.7, -712266.2, -711921.4, -712266.1)]
Shell cwd was reset to
```

```
.github/workflows/attempt-sequence.yml:49:    runs-on: ubuntu-latest
{
 "entry": "nossenson-2016",
 "hash": "a40df9f944f1d02c69421a1e2e9ad9d500b2f40c63ae40c5bc499e99684cb600",
 "finished": 1798177230,
 "results": [
  {
   "notebook": "reproduce_nossenson_2016.ipynb",
   "ok": true,
   "seconds": 1893,
   "sha256": "10270f68bd66053c4540783228622c9840a2ebaf10a29044e1d7064bf88ef6ab"
  }
 ]
}
 {
 "entry": "nossenson-2016",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_nossenson_2016.ipynb",
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; P=executed/nossenson-2016/.venv/bin/python; export P
$P -c "import numpy as np; np.show_config()" 2>/dev/null | grep -A40 -i simd
D="AVX512F AVX512CD AVX512_SKX AVX512_CLX AVX512_CNL AVX512_ICL AVX512_SPR X86_V4"; for x in $D; do NPY_DISABLE_CPU_FEATURES=$x $P -W error -c "import numpy" >/dev/null 2>&1 && ok="$ok $x"; done; echo "ok: $ok"; export ok
run(){ NPY_DISABLE_CPU_FEATURES="$3" GLIBC_TUNABLES="$4" OPENBLAS_CORETYPE=$1 NUMBA_CPU_NAME=$2 NUMBA_CACHE_DIR=$TMPDIR/nc_$2 $P ident.py "$1/$2/np:$3/gl:$4" 2>&1 | tail -1; }
G="glibc.cpu.hwcaps=-AVX512F,-AVX512VL"
run Zen znver3 "$ok" "" & run Haswell haswell "$ok" "" & run Haswell haswell "$ok" "$G" & run SkylakeX skylake-avx512 "$ok" "" & wait
echo "target 5: all -515398.1; 15: -712248.5 -712248.5 -711922.8 -712265.9"
```

```
"SIMD Extensions": {
    "baseline": [
      "X86_V2"
    ],
    "found": [
      "X86_V3",
      "X86_V4",
      "AVX512_ICL",
      "AVX512_SPR"
    ]
  }
}
ok:  AVX512_ICL AVX512_SPR X86_V4
Haswell/haswell/np: AVX512_ICL AVX512_SPR X86_V4/gl: [(5, -515398.1, -515398.1, -515398.1, -515398.1), (15, -712248.5, -712248.5, -712248.2, -712249.2)]
Zen/znver3/np: AVX512_ICL AVX512_SPR X86_V4/gl: [(5, -515398.1, -515398.1, -515398.1, -515398.1), (15, -712248.5, -712248.5, -712248.2, -712249.2)]
Haswell/haswell/np: AVX512_ICL AVX512_SPR X86_V4/gl:glibc.cpu.hwcaps=-AVX512F,-AVX512VL [(5, -515398.1, -515398.1, -515398.1, -515398.1), (15, -712248.5, -712248.5, -712248.2, -712249.2)]
SkylakeX/skylake-avx512/np: AVX512_ICL AVX512_SPR X86_V4/gl: [(5, -515398.1, -515398.1, -515398.1, -515398.1), (15, -711922.0, -712266.2, -712249.7, -712249.9)]
target 5: all -515398.1; 15: -712248.5 -712248.5 -711922.8 -712265.9
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > pin.sh <<'E'
export OPENBLAS_NUM_THREADS=1 OPENBLAS_CORETYPE=Haswell NPY_DISABLE_CPU_FEATURES="X86_V4 AVX512_ICL AVX512_SPR" NUMBA_CPU_NAME=haswell NUMBA_CPU_FEATURES="+sse4.2,+popcnt,+avx,+avx2,+fma,+bmi,+bmi2,+lzcnt,+f16c"
E
cat > bank.py <<'E'
import pickle,time,numpy as np,mua
T=mua.channel_table(); m=[x for x in pickle.load(open("multi_5,17_pre.pkl","rb")) if x[0]==5][0]
d,_=mua.load(5,T[5][0]); u=m[3]["u"]; f=dict(u=u,gR=np.exp(u[26:]),toff=m[2]); n=100000
mua.model_statistic(d,f,d["r"][:100]); t=time.time(); v=mua.model_statistic(d,f,d["r"][:n]); print("s per file-5 pass",round((time.time()-t)*len(d["r"])/n,1),repr(v[0,-1]))
E
P=executed/nossenson-2016/.venv/bin/python
NUMBA_CACHE_DIR=$TMPDIR/n1 $P bank.py; (. ./pin.sh; NUMBA_CACHE_DIR=$TMPDIR/n2 $P bank.py; $P ident.py pin2)
cat paper 2>/dev/null; date -u
```

```
s per file-5 pass 19.4 np.float64(-14.0229536472581)
s per file-5 pass 18.9 np.float64(-14.0229536472581)
pin2 [(5, -515398.1, -515398.1, -515398.1, -515398.1), (15, -712248.5, -712248.5, -712248.2, -712249.2)]
Fri Dec 25 06:21:43 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/edit1.py <<'E'
p="entries/nossenson-2016/mua.py"; s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
rep('''- STARTS: the likelihood has local maxima, so every fit is made from two starts, with segments of 256 or 512 samples, with floors under the spike
  spectrum (0.001 or 0.01 of its peak) and the background (0.05 or 0.2 of the measured one), and from
  other rates, and twice from each (next item). The fit with the highest likelihood is kept, as the paper asks for the maximum. The code's
  pipeline uses the first start only.
- Second stage: within +-3 or +-5 of the first stage in the search's own units (log rates and gains, inverse
  hyperbolic tangents of the pole and zero coefficients).
''','''- STARTS: the likelihood has many local maxima, so every fit is made from twelve starts. They are all the
  combinations of spectra from segments of 256 or 512 samples, low or high floors under the spike spectrum
  (0.001 or 0.01 of its peak) and the background (0.05 or 0.2 of the measured one), and three first guesses
  of the pole radius (0.5, 0.7, 0.85). The fit with the highest likelihood is kept, as the paper asks for the
  maximum; it is the highest found, and not shown to be the highest there is. The code's pipeline uses one start.
- Rates: the first stage starts from four sets of (ggain, R0, R1) and keeps the least squares optimum.
- Second stage: within +-5 of the first stage in the search's own units (log rates and gains, inverse
  hyperbolic tangents of the pole and zero coefficients), and with ggain in 0.1 to 5000, R0 in 0.01 to 1000 and
  R1 in 0.1 to 1000 per second.
- PINNED: which local maximum a search ends in can turn on the last bits of the arithmetic, and those depend
  on the processor, through the kernels that numpy, OpenBLAS and numba choose for it. PINNED holds all three to
  the instructions of 2013 (AVX2), so that any later x86 processor gives the same fits. It must be in the
  environment before numpy is imported.
''')
rep('''import csv
import hashlib
import io
import zipfile
''','''import csv
import hashlib
import io
import os
import pickle
import subprocess
import sys
import zipfile

PINNED = {"OPENBLAS_NUM_THREADS": "1", "OPENBLAS_CORETYPE": "Haswell", "NPY_DISABLE_CPU_FEATURES": "X86_V4 AVX512_ICL AVX512_SPR",
          "NUMBA_CPU_NAME": "haswell", "NUMBA_CPU_FEATURES": "+sse4.2,+popcnt,+avx,+avx2,+fma,+bmi,+bmi2,+lzcnt,+f16c"}
if "numpy" not in sys.modules:
    for _k, _v in PINNED.items():
        os.environ.setdefault(_k, _v)
''')
rep("BOXES = (3.0, 5.0)","BOX = 5.0")
rep("def fit_variance(R, fs, Ns, pre, starts=((30, 1, 10), (100, 5, 20))):","def fit_variance(R, fs, Ns, pre, starts=((30, 1, 10), (100, 5, 20), (60, 10, 5), (300, 20, 50))):")
rep('''def fit_filter(freq, psd, fs):
    """Magnitude fit of an order 6 filter to a two sided density psd(freq) (variance per sample)."""''','''def fit_filter(freq, psd, fs, radii):
    """Magnitude fit of an order 6 filter to a two sided density psd(freq) (variance per sample); the best of
    the fits that start from poles of these radii."""''')
rep("    for r in (.5, .8):","    for r in radii:")
a=s.index("# segments, floors under the spike"); b=s.index("def first_stage(")
s=s[:a]+'''# name: segments, floors under the spike and background spectra, radii of the first poles
STARTS = {f"{n}/{name}/{r}": (n, fx, fn, (r,)) for n in (256, 512) for name, fx, fn in (("low", 1e-3, .05), ("high", 1e-2, .2))
          for r in (.5, .7, .85)}
ONE_START = {"one": (256, 1e-3, .05, (.5, .8))}


'''+s[b:]
rep('''def first_stage(R, fs, Ns, pre, start):
    """M5, first stage: least squares fit of the variance, spike spectrum by equation 9, order 6 filters."""
    nseg, fx, fn, p0 = STARTS[start]
    f = fit_variance(R, fs, Ns, pre, p0)
''','''def first_stage(R, fs, f, start, setting):
    """M5, first stage, after the least squares fit f of the variance: spike spectrum by equation 9, order 6 filters."""
    nseg, fx, fn, radii = setting
''')
rep("    u0 = np.r_[fit_filter(fr, Gx, fs), fit_filter(fr, Gn, fs), f[\"p\"]]\n    return dict(f, u0=u0, u=u0, toff=f[\"k0\"], pre=pre, R=R, start=start, gR=np.exp(u0[26:]))",
    "    u0 = np.r_[fit_filter(fr, Gx, fs, radii), fit_filter(fr, Gn, fs, radii), f[\"p\"]]\n    return dict(start=start, u0=u0, u=u0, gR=np.exp(u0[26:]))")
a=s.index("def fit_model(d, r=None"); b=s.index("def model_variance(")
s=s[:a]+'''def fit_model(d, r=None, ml=True, starts=STARTS):
    """M5. r: the signal to fit on (cleaned or not). Returns the fit of highest likelihood. `all` holds the log
    likelihood from each start, and `maxima` the best fit of each distinct maximum (over 1 apart), highest first."""
    r = d["r"] if r is None else r
    fs, Ns = d["fs"], d["Ns"]
    pre, n = int(round(.1 * fs)), int(round(.1 * fs)) + Ns + int(round(.5 * fs))
    R = raster(r, d["on"][:NAVG], pre, n)
    f = fit_variance(R, fs, Ns, pre)
    fits = [first_stage(R, fs, f, q, v) for q, v in starts.items()]
    shared = dict(f, toff=f["k0"], pre=pre, R=R)
    if not ml:
        return dict(shared, **fits[0])
    for g in fits:
        g.update(search(g["u0"], R, shift(f["s2"], f["k0"]), fs, BOX))
        g.update(gR=np.exp(g["u"][26:]), toff=f["k0"])
    fits.sort(key=lambda g: -g["L1"])
    maxima = []
    for g in fits:
        if not maxima or maxima[-1]["L1"] - g["L1"] > 1:
            maxima.append(g)
    return dict(shared, **fits[0], maxima=maxima, all={g["start"]: g["L1"] for g in fits})


def _refit(k):
    channel = channel_table()[k][0]
    d, _ = load(k, channel)
    m = fit_model(d, clean(d["r"], outlier_threshold(d)))
    return {q: m[q] for q in ("u", "gR", "toff", "start", "L1", "all")}


def refit_with(kernel, files):
    """The fits after outlier removal of some files, made in a new process with another OpenBLAS kernel: a test of
    how far the fits depend on rounding."""
    code = ("import sys, pickle, mua; from concurrent.futures import ProcessPoolExecutor as P\\n"
            f"with P({len(files)}) as p: sys.stdout.buffer.write(pickle.dumps(list(p.map(mua._refit, {list(files)}))))")
    run = subprocess.run([sys.executable, "-c", code], env={**os.environ, **PINNED, "OPENBLAS_CORETYPE": kernel},
                         cwd=os.path.dirname(os.path.abspath(__file__)), stdout=subprocess.PIPE, check=True)
    return dict(zip(files, pickle.loads(run.stdout)))


'''+s[b:]
rep('''    if k in (5, 15):
        fits["other"] = fits["clean"]["other"]
''','')
rep('fit_model(c, ml=False, starts=("first",))','fit_model(c, ml=False, starts=ONE_START)')
rep('starts=("first",)) if k in (1, 5, 15)','starts=ONE_START) if k in (1, 5, 15)')
rep('''to zero; other and approx_other use the fit from the start with the lower likelihood."""''','''to zero; maximum 1, 2, ... use the fits of lower local maxima; kernel, the fit made with another rounding."""''')
rep('''            runs += [("wide", "clean", s["thr"]["all"]), ("other", "other", s["thr"]["all"]),
                     ("approx_other", "other", s["thr"]["all"])]
''','''            runs.append(("wide", "clean", s["thr"]["all"]))
            others = {f"maximum {i}": m for i, m in enumerate(s["fits"]["clean"]["maxima"]) if i}
            others["kernel"] = s["fits"]["kernel"]
            jobs += [(k, *table[k], run, m, s["thr"]["all"], False) for run, m in others.items()]
''')
rep('''    with ProcessPoolExecutor(workers) as pool:
        S =''','''    other = refit_with("Prescott", (5, 15))
    with ProcessPoolExecutor(workers) as pool:
        S =''')
rep('''for k in order])}
        D =''','''for k in order])}
        for k, m in other.items():
            S[k]["fits"]["kernel"] = m
        D =''')
open(p,"w").write(s)
E
python3 $TMPDIR/w/edit1.py && cp entries/nossenson-2016/mua.py $TMPDIR/w/mua.py && cat > $TMPDIR/w/s1.py <<'E'
import sys,mua,pickle,time
from concurrent.futures import ProcessPoolExecutor
T=mua.channel_table()
def go(k):
    t=time.time(); m=mua._refit(k); return k,m,time.time()-t
if __name__=="__main__":
    ks=[int(x) for x in sys.argv[1].split(",")]
    with ProcessPoolExecutor(4) as p:
        o=list(p.map(go,ks))
    pickle.dump(o,open(f"s1_{sys.argv[1]}.pkl","wb"))
    for k,m,t in o:
        import numpy as np
        print(k,round(m["L1"],1),(np.sort(list(m["all"].values()))[::-1]-m["L1"]).round(1).tolist(),m["start"],m["gR"].round(2),round(t))
E
cd $TMPDIR/w; P=executed/nossenson-2016/.venv/bin/python
time $P s1.py 5,15,20,10
```

```
5 -515362.8 [0.0, -31.2, -35.3, -35.3, -35.3, -35.3, -35.3, -35.3, -35.3, -136.9, -280.3, -281.6] 256/low/0.5 [34.58  0.84  9.65] 77
15 -711918.5 [0.0, -0.0, -9.4, -329.7, -330.0, -330.0, -331.3, -346.8, -346.8, -346.8, -347.7, -376.5] 256/low/0.85 [121.79   1.06  13.61] 92
20 -483949.1 [0.0, -315.7, -318.0, -320.0, -320.6, -320.8, -320.8, -321.7, -326.8, -355.5, -355.5, -357.2] 512/high/0.85 [13.16  2.97  9.21] 84
10 -723469.2 [0.0, -411.3, -412.5, -414.4, -415.9, -417.8, -418.7, -419.5, -420.2, -423.0, -429.3, -430.7] 512/low/0.85 [99.97  0.14  7.28] 115

real	1m56.161s
user	5m45.811s
sys	0m2.148s
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > st1.py <<'E'
import sys,mua,pickle,time,os
from concurrent.futures import ProcessPoolExecutor
T=mua.channel_table()
def go(k):
    t=time.time(); s=mua.stage1((k,*T[k])); pickle.dump(s,open(f"S{k}.pkl","wb")); return k,time.time()-t
if __name__=="__main__":
    t=time.time(); ks=[k for k in sorted(mua.FILES,key=lambda k:-mua.cost(k)) if not os.path.exists(f"S{k}.pkl")]
    with ProcessPoolExecutor(4) as p:
        for k,u in p.map(go,ks): print(k,round(u),end="; ",flush=True)
    o=mua.refit_with("Prescott",(5,15)); pickle.dump(o,open("kernel.pkl","wb")); print({k:(round(m["L1"],1),m["start"]) for k,m in o.items()}); print("wall",time.time()-t)
E
P=executed/nossenson-2016/.venv/bin/python; $P st1.py; date -u
```

**Agent calls Bash**

```bash
cd  sed -n 1,60p docs/author-responses.md | head -5; python3 - <<'E'
import json
s=json.load(open('tools/api_schemas/common.schema.json')); print(list(s)[:10])
E
ls schemas* 2>/dev/null; grep -rn "\"proposed\"" --include=*.json . | head; git diff tools/api_schemas/common.schema.json | head -40; ls questions/n* 2>/dev/null; python3 - <<'E'
import yaml,glob
n=0
for f in sorted(glob.glob('attempts/*.yaml')):
    t=open(f).read()
    if '  proposed:' in t:
        i=t.index('  proposed:'); print(f, t[i-100:i+700]); n+=1
        if n>1: break
E
```

```
12 233; 10 343; 11 297; 20 234; 1 541; 2 138; 3 86; 4 138; 5 84; 6 71; 7 276; 8 239; 9 130; 13 218; 14 203; 15 117; 16 102; 17 80; 18 111; 19 106; {5: (np.float64(-515362.8), '256/low/0.5'), 15: (np.float64(-711920.9), '512/high/0.85')}
wall 1037.6513931751251
Fri Dec 25 06:41:50 UTC 2026
Shell cwd was reset to
```

```
# Author responses

Authors of a paper can respond to a reproduction attempt with the
[Respond to an attempt](https://github.com/encorescience/encore-registry/issues/new?template=author-response.yml)
issue form. Each submission opens a GitHub issue with the label `author-response`.
['$schema', '$id', 'title', 'description', '$defs']
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
grep: ./.mcp.json: Permission denied
./tools/api_schemas/common.schema.json:572:        "proposed": {
./tools/api_schemas/common.schema.json:609:        "proposed"
./schemas/attempt.schema.json:317:          "proposed": {
diff --git a/tools/api_schemas/common.schema.json b/tools/api_schemas/common.schema.json
index 2d6956bc..6c5b665c 100644
--- a/tools/api_schemas/common.schema.json
+++ b/tools/api_schemas/common.schema.json
@@ -204,7 +204,7 @@
[... 55 more lines not kept]
```

**Agent**

Repeatability is now good. A different kernel lands on the same maximum for file 5, and within 2.4 log units for file 15. Next I'm running the detector passes, saving each one.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > st2.py <<'E'
import sys,mua,pickle,time,os
from concurrent.futures import ProcessPoolExecutor
def go(j):
    f=f"D{j[0]}_{j[3].replace(' ','')}.pkl"
    if os.path.exists(f): return
    t=time.time(); o=mua.stage2(j); o["sec"]=time.time()-t; pickle.dump(o,open(f+".t","wb")); os.rename(f+".t",f); return j[0],j[3],round(o["sec"])
if __name__=="__main__":
    t=time.time(); S={k:pickle.load(open(f"S{k}.pkl","rb")) for k in mua.FILES}
    for k,m in pickle.load(open("kernel.pkl","rb")).items(): S[k]["fits"]["kernel"]=m
    jobs=mua.plan(S,mua.channel_table()); jobs=[j for j in jobs if eval(sys.argv[1])(j[0])]
    print(len(jobs))
    with ProcessPoolExecutor(4) as p: r=list(p.map(go,jobs))
    print("wall",round(time.time()-t),"cpu",sum(x[2] for x in r if x)); print(r[:12])
E
cat > fits.py <<'E'
import pickle,mua,numpy as np
for k in mua.FILES:
    s=pickle.load(open(f"S{k}.pkl","rb")); f=s["fits"]["clean"]; print(k,round(f["L1"],1),"old",{1:-498612.34,2:-488592.22,3:-514669.35,4:-527860.46,5:-515398.09,6:-516079.22,7:-605667.87,8:-607030.56,9:-662038.0,10:-723884.8,11:-726486.65,12:-711877.88,13:-524069.67,14:-511504.65,15:-711922.79,16:-711507.0,17:-711141.64,18:-714577.43,19:-705287.54,20:-484143.15}[k],[round(m["L1"]-f["L1"],1) for m in f["maxima"]],f["start"],f["gR"].round(2),"conv",f["converged"],"g",round(f["g1"]), {q:round(v["L1"],1) for q,v in s["fits"].items() if v})
E
P=executed/nossenson-2016/.venv/bin/python; $P fits.py; $P st2.py "lambda k:k in (5,15,1)"; date -u
```

```
1 -498544.8 old -498612.34 [np.float64(0.0), np.float64(-67.5), np.float64(-72.2), np.float64(-75.1)] 256/low/0.7 [60.55  7.42  1.71] conv False g 661 {'clean': np.float64(-498544.8), 'clean10': np.float64(-498544.8), 'raw': np.float64(-498592.5), 'code': np.float64(-482433.6)}
2 -488730.4 old -488592.22 [np.float64(0.0), np.float64(-45.4), np.float64(-47.1), np.float64(-463.9)] 256/low/0.7 [19.38 11.03  3.69] conv True g 3412 {'clean': np.float64(-488730.4), 'clean10': np.float64(-488730.4), 'raw': np.float64(-488711.8)}
3 -514406.4 old -514669.35 [np.float64(0.0), np.float64(-43.5), np.float64(-261.9), np.float64(-262.9), np.float64(-275.5), np.float64(-277.9)] 512/high/0.5 [10.12  7.62  9.21] conv True g 57526728 {'clean': np.float64(-514406.4), 'clean10': np.float64(-514406.4), 'raw': np.float64(-514406.4)}
4 -527807.7 old -527860.46 [np.float64(0.0), np.float64(-29.4), np.float64(-41.1), np.float64(-53.1), np.float64(-54.7), np.float64(-55.9), np.float64(-61.4), np.float64(-136.3), np.float64(-211.7), np.float64(-247.4)] 512/high/0.5 [29.53  5.9  12.18] conv True g 10024 {'clean': np.float64(-527807.7), 'clean10': np.float64(-527807.7), 'raw': np.float64(-527807.7)}
5 -515362.8 old -515398.09 [np.float64(0.0), np.float64(-31.2), np.float64(-35.3), np.float64(-136.9), np.float64(-280.3), np.float64(-281.6)] 256/low/0.5 [34.58  0.84  9.65] conv True g 14 {'clean': np.float64(-515362.8), 'clean10': np.float64(-515362.8), 'raw': np.float64(-515362.8), 'code': np.float64(-502110.7)}
6 -516083.3 old -516079.22 [np.float64(0.0), np.float64(-2.2), np.float64(-5.4), np.float64(-88.0), np.float64(-90.9), np.float64(-92.7), np.float64(-95.6), np.float64(-218.5)] 512/high/0.7 [30.2   6.24 13.29] conv True g 62 {'clean': np.float64(-516083.3), 'clean10': np.float64(-516083.3), 'raw': np.float64(-516083.3)}
7 -605667.9 old -605667.87 [np.float64(0.0), np.float64(-5.1), np.float64(-25.6), np.float64(-77.7), np.float64(-78.9), np.float64(-124.6)] 512/high/0.7 [112.59   1.28   
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > whit.py <<'E'
import sys,mua,pickle,time,itertools,numpy as np
from concurrent.futures import ProcessPoolExecutor
W=pickle.load(open("win.pkl","rb"))
def biq(U,e):
    # U (m,13) -> log|H|^2 at freqs, and via products of quadratics
    def q(w): 
        out=0
        for i in range(3):
            c1,c2=np.tanh(w[:,2*i]),np.tanh(w[:,2*i+1]); out=out+np.log(np.abs(1+(c1*(1+c2))[:,None]*e[1]+c2[:,None]*e[2])**2+1e-12)
        return out
    return 2*U[:,12:13]+q(U[:,6:12])-q(U[:,:6])
class Whittle:
    def __init__(s,R,fs,s2,n):
        w=np.hanning(n); s.fs,s.s2=fs,s2; idx=np.arange(0,R.shape[1]-n+1,n//2); s.idx=idx
        P=np.stack([(np.abs(np.fft.rfft(w*R[:,i:i+n],axis=1))**2).mean(0) for i in idx])/(w**2).sum()
        f=np.fft.rfftfreq(n,1/fs)[1:-1]; s.P=P[:,1:-1]; e=np.exp(-2j*np.pi*f/fs); s.e=[None,e,e**2]; s.w2=w**2/(w**2).sum(); s.n=n; s.ntr=R.shape[0]
        s.c=s.ntr*.5*2/2*1.0   # half overlap counts each sample twice; two sided density
    def S(s,U):
        X,N=np.exp(biq(U[:,:13],s.e)),np.exp(biq(U[:,13:26],s.e)); q=np.empty((len(U),len(s.idx)))
        cache={}
        for i,u in enumerate(U):
            key=tuple(u[26:])
            if key not in cache:
                r=mua.firing(*np.exp(u[26:]),s.s2,1/s.fs); cache[key]=np.array([s.w2@r[a:a+s.n] for a in s.idx])
            q[i]=cache[key]
        return q[:,:,None]*X[:,None,:]+N[:,None,:]
    def f(s,u): S=s.S(u[None])[0]; return s.c*(np.log(S)+s.P/S).sum()
    def fit(s,u,lo,hi,steps=60):
        m=len(u); h=1e-5; lam=1e-2; u=np.clip(u,lo,hi); small=0; f=s.f(u)
        for it in range(steps):
            S=s.S(np.vstack([u,u+h*np.eye(m)])); S0=S[0]; J=((S[1:]-S0)/h/S0).reshape(m,-1); g=s.c*J@(1-s.P/S0).ravel(); H=s.c*J@J.T
            D=np.diag(np.maximum(np.diag(H),1e-6*np.diag(H).max())); free=~(((u<=lo)&(g>0))|((u>=hi)&(g<0))); gain=0
            for _ in range(8):
                st=np.zeros(m); st[free]=np.linalg.solve((H+lam*D)[np.ix_(free,free)],-g[free]); v=np.clip(u+st,lo,hi); fv=s.f(v)
                if fv<f: gain=f-fv; u,f,lam=v,fv,max(lam/5,1e-8); break
                lam*=5
            small=small+1 if gain<.05 else 0
            if gain==0 or small>=2: break
        return f,u
def starts(fs,var,p):
    def filt(freqs,r,lev):
        th=2*np.pi*np.array(freqs)/fs; c2=np.full(3,r*r); c1=np.clip(-2*r*np.cos(th)/(1+c2),-.98,.98)
        return np.r_[np.ravel(np.column_stack([np.arctanh(c1),np.arctanh(c2)])),np.arctanh([-.9,0,0,0,.5,0]),0]
    sets=((400,1200,2500),(150,700,2000),(250,500,1500),(600,1800,3000))
    for a,b,r in itertools.product(sets,sets,(.6,.85,.95)): yield np.r_[filt(a,r,0),filt(b,r,0),p]
def screen(k,n=512,top=5):
    w=W[k]; t=time.time(); f=mua.fit_variance(w["R"],w["fs"],w["Ns"],w["pre"]); s2=mua.shift(f["s2"],f["k0"]); wh=Whittle(w["R"],w["fs"],s2,n)
    g,R0,R1=np.exp(f["p"]); roff=R1*R0/(R0+R1); ron=R1*(R0+g)/(g+R0+R1); out=[]
    h0=lambda v: np.exp(biq(v[None],wh.e)).mean()
    for u in starts(w["fs"],None,f["p"]):
        u[12]=.5*np.log(max(f["von"]-f["voff"],.02*f["voff"])/(ron-roff)/h0(u[:13])); u[25]=.5*np.log(f["voff"]/h0(u[13:26]))
        lo,hi=u-8,u+8; lo[:12]=lo[13:25]=-6; hi[:12]=hi[13:25]=6; lo[26:]=np.log([.1,.01,.1]); hi[26:]=np.log([5000,1000,1000])
        out.append(wh.fit(u,lo,hi))
    out.sort(key=lambda x:x[0]); tw=time.time()-t; d=[]
    for q in out:
        if not d or q[0]-d[-1][0]>1: d.append(q)
    return f,s2,out,d,tw
def job(a):
    k,i,u=a; w=W[k]; f=mua.fit_variance(w["R"],w["fs"],w["Ns"],w["pre"]); t=time.time()
    q=mua.search(u,w["R"],mua.shift(f["s2"],f["k0"]),w["fs"],5.); return k,i,q["L1"],q["nit"],time.time()-t,q["L0"]
def sc(a): k,n=a; f,s2,out,d,tw=screen(k,n); return k,n,[x[0] for x in out],d,tw
if __name__=="__main__":
    ks=[int(x) for x in sys.argv[1].split(",")]; best={int(k):v for k,v in eval(open("best.txt").read()).items()}
    with ProcessPoolExecutor(4) as p:
        r=list(p.map(sc,[(k,n) for k in ks for n in (256,512)]))
        js=[((k,(n,i),d[i][1])) for k,n,o,d,tw in r for i in range(min(3,len(d)))]
        res=list(p.map(job,js))
    for k,n,o,d,tw in r:
        o=np.array(o); print(k,n,"whittle",round(tw),"s; within 1 of best",int((o-o[0]<1).sum()),"distinct",[round(x[0]-d[0][0],1) for x in d[:5]],"| exact minus best known",[(round(L-best[k],1),nit,round(t)) for kk,(nn,i),L,nit,t,L0 in res if kk==k and nn==n])
E
python3 - > best.txt <<'E'
old={1:-498612.34,2:-488592.22,3:-514669.35,4:-527860.46,5:-515398.09,6:-516079.22,7:-605667.87,8:-607030.56,9:-662038.0,10:-723884.8,11:-726486.65,12:-711877.88,13:-524069.67,14:-511504.65,15:-711922.79,16:-711507.0,17:-711141.64,18:-714577.43,19:-705287.54,20:-484143.15}
new={1:-498544.8,2:-488730.4,3:-514406.4,4:-527807.7,5:-515362.8,6:-516083.3,7:-605667.9,8:-607265.4,9:-662038.3,10:-723469.2,11:-726208.7,12:-711678.5,13:-524015.3,14:-511498.6,15:-711918.5,16:-711503.8,17:-710771.5,18:-714536.8,19:-705501.6,20:-483949.1}
print({k:max(old[k],new[k]) for k in old})
E
P=executed/nossenson-2016/.venv/bin/python; time $P whit.py 5,8,2
```

```
5 256 whittle 9 s; within 1 of best 5 distinct [np.float64(0.0), np.float64(5.0), np.float64(13.8), np.float64(27.2), np.float64(29.4)] | exact minus best known [(np.float64(-37.0), 19, 3), (np.float64(-41.2), 29, 5), (np.float64(-98.0), 15, 3)]
5 512 whittle 10 s; within 1 of best 2 distinct [np.float64(0.0), np.float64(2.5), np.float64(5.7), np.float64(7.2), np.float64(29.9)] | exact minus best known [(np.float64(-84.0), 177, 30), (np.float64(-91.9), 88, 15), (np.float64(-36.1), 25, 5)]
8 256 whittle 9 s; within 1 of best 1 distinct [np.float64(0.0), np.float64(32.7), np.float64(81.1), np.float64(85.1), np.float64(86.2)] | exact minus best known [(np.float64(-82.4), 40, 8), (np.float64(-50.2), 28, 6), (np.float64(-187.6), 112, 26)]
8 512 whittle 10 s; within 1 of best 2 distinct [np.float64(0.0), np.float64(32.5), np.float64(118.7), np.float64(121.5), np.float64(127.4)] | exact minus best known [(np.float64(-82.6), 36, 8), (np.float64(0.4), 46, 10), (np.float64(-95.3), 79, 16)]
2 256 whittle 6 s; within 1 of best 2 distinct [np.float64(0.0), np.float64(49.2), np.float64(52.9), np.float64(56.0), np.float64(178.8)] | exact minus best known [(np.float64(-180.0), 3, 1), (np.float64(-152.6), 16, 3), (np.float64(-255.4), 15, 3)]
2 512 whittle 7 s; within 1 of best 1 distinct [np.float64(0.0), np.float64(11.6), np.float64(18.7), np.float64(21.9), np.float64(147.7)] | exact minus best known [(np.float64(-264.2), 4, 1), (np.float64(-256.2), 4, 1), (np.float64(-227.8), 67, 7)]

real	1m3.928s
user	3m42.601s
sys	0m3.690s
Shell cwd was reset to
```

**Agent calls Bash**

```bash
python3 - <<'E'
p="entries/nossenson-2016/mua.py"; s=open(p).read()
a='''            others = {f"maximum {i}": m for i, m in enumerate(s["fits"]["clean"]["maxima"]) if i}
            others["kernel"] = s["fits"]["kernel"]
            jobs += [(k, *table[k], run, m, s["thr"]["all"], False) for run, m in others.items()]
'''
assert a in s
s=s.replace(a,'''            jobs.append((k, *table[k], "kernel", s["fits"]["kernel"], s["thr"]["all"], False))
        if k not in HEAVY:                      # lower maxima: the second for every file, all of them for 5 and 15
            jobs += [(k, *table[k], f"maximum {i}", m, s["thr"]["all"], False)
                     for i, m in enumerate(s["fits"]["clean"]["maxima"]) if i == 1 or (i and k in (5, 15))]
''')
open(p,"w").write(s)
E
cp entries/nossenson-2016/mua.py $TMPDIR/w/; cd $TMPDIR/w; P=executed/nossenson-2016/.venv/bin/python; $P st2.py "lambda k:k not in (10,11,12)"; date -u; ls D*.pkl | wc -l; du -sh .
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; P=executed/nossenson-2016/.venv/bin/python; $P st2.py "lambda k:k in (10,11,12)"; date -u; ls D*.pkl | wc -l
```

```
102
wall 961 cpu 3823
[(20, 'maximum 1', 173), (20, 'clean', 174), (20, 'clean10', 175), (20, 'raw', 173), (20, 'approx', 162), (20, 'approx_raw', 161), (1, 'maximum 1', 25), None, None, None, None, None]
Fri Dec 25 07:04:59 UTC 2026
102
1.5G	.
Shell cwd was reset to
```

```
8
wall 955 cpu 3767
[(12, 'clean', 519), (12, 'raw', 516), (10, 'clean', 483), (10, 'clean10', 457), (10, 'raw', 469), (11, 'clean', 450), (11, 'clean10', 438), (11, 'raw', 435)]
Fri Dec 25 07:20:55 UTC 2026
110
Shell cwd was reset to
```

**Agent**

The detector and fits together would take about 56 minutes here, too close to the 60-minute limit. I'll profile the detector's inner loop before cutting any analysis.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > prof.py <<'E'
import pickle,time,numpy as np,mua,numba as nb
T=mua.channel_table(); S=pickle.load(open("S10.pkl","rb")); d,_=mua.load(10,T[10][0]); m=S["fits"]["clean"]; r=mua.clean(d["r"],S["thr"]["all"])[:12000]
ax,an,Ks,lS,iS,loga=mua.detector_setup(d,m); Ns=d["Ns"]; regs=np.array([[60,Ns+64],[1,Ns+5]]); print("N",len(lS),"T",len(d["r"]))
mua._bank(r[:10],ax,an,Ks,lS,iS,loga,regs); t=time.time(); o=mua._bank(r,ax,an,Ks,lS,iS,loga,regs); t0=time.time()-t; print("bank",t0, "full pass s",t0*len(d["r"])/12000)
@nb.njit(cache=False,fastmath=True)
def se(d,n):
    s=0.
    for _ in range(n): s+=mua._sumexp(d,1,len(d),0.0)+_*1e-9; d[5]-=1e-9
    return s
x=-np.random.default_rng(0).random(len(lS))*20; se(x,1); t=time.time(); se(x,12000); print("sumexp",time.time()-t)
@nb.njit(cache=False,fastmath=True)
def mxx(d,n):
    s=0.
    for _ in range(n):
        m=-1e300
        for i in range(len(d)): m=max(m,d[i])
        s+=m; d[5]-=1e-9
    return s
mxx(x,1); t=time.time(); mxx(x,12000); print("max",time.time()-t)
np.save("bank_ref.npy",o)
E
P=executed/nossenson-2016/.venv/bin/python; $P prof.py
```

```
N 6902 T 10153403
bank 0.34023547172546387 full pass s 287.87898827697836
sumexp 0.04683232307434082
max 0.08510804176330566
Shell cwd was reset to
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os
for p in ("entries/nossenson-2016/mua.py",):
    s=open(p).read()
    a='''            mx[q] = -1e300
            for n in range(cuts[q], cuts[q + 1]):
                mx[q] = max(mx[q], d[n])
'''
    assert a in s
    s=s.replace(a,"            mx[q] = _maximum(d, cuts[q], cuts[q + 1])\n")
    b='''@nb.njit(cache=True, fastmath=True, inline="always")
def _sumexp('''
    assert b in s
    s=s.replace(b,'''@nb.njit(cache=True, fastmath=True)
def _maximum(d, a, b):
    """Largest of d[a:b], in lanes of 16 so that it compiles to vector instructions."""
    lanes = np.full(16, -1e300)
    whole = a + (b - a) // 16 * 16
    for i in range(a, whole, 16):
        for j in range(16):
            v = d[i + j]
            lanes[j] = v if v > lanes[j] else lanes[j]
    top = lanes.max()
    for i in range(whole, b):
        top = max(top, d[i])
    return top


'''+b)
    open(p,"w").write(s)
E
cd $TMPDIR/w; cp bank_ref.npy ref0.npy; cp $OLDPWD/entries/nossenson-2016/mua.py .; P=executed/nossenson-2016/.venv/bin/python; $P prof.py; $P -c "
import numpy as np; a,b=np.load('ref0.npy'),np.load('bank_ref.npy'); print('max diff',abs(a-b).max())"
```

```
N 6902 T 10153403
bank 0.2813735008239746 full pass s 238.07487894888718
sumexp 0.04676175117492676
max 0.08496594429016113
max diff 0.0
Shell cwd was reset to
```

**Agent calls Bash**

```bash
python3 - <<'E'
p="entries/nossenson-2016/mua.py"; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
rep('''    fits["clean10"] = fits["clean"] if out["same"] else fit_model(d, clean(r, thr["first10"]))
''','''    top = {q: STARTS[q] for q in list(fits["clean"]["all"])[:3]}  # the few samples at stake leave the landscape alike
    fits["clean10"] = fits["clean"] if out["same"] else fit_model(d, clean(r, thr["first10"]), starts=top)
''')
rep('fits["raw"] = fit_model(d, r) if','fits["raw"] = fit_model(d, r, starts=top) if')
rep('''maximum; it is the highest found, and not shown to be the highest there is. The code's pipeline uses one start.
''','''maximum; it is the highest found, and not shown to be the highest there is. The code's pipeline uses one start,
  and the fits under another outlier rule (raw, clean10) the three starts that did best after outlier removal.
''')
open(p,"w").write(s)
E
cd $TMPDIR/w; mkdir -p old && mv S*.pkl old/; cp $OLDPWD/entries/nossenson-2016/mua.py .; P=executed/nossenson-2016/.venv/bin/python; $P st1.py; $P - <<'E'
import pickle,numpy as np,os
for k in range(1,21):
    a,b=[pickle.load(open(f"{q}S{k}.pkl","rb"))["fits"] for q in ("old/","")]
    print(k,{q:(bool(np.array_equal(a[q]["u"],b[q]["u"])),round(b[q]["L1"]-a[q]["L1"],1)) for q in a if a[q]})
    for q,runs in (("clean10",("clean10",)),("raw",("raw","approx_raw"))):
        if not np.array_equal(a[q]["u"],b[q]["u"]):
            for r in runs:
                if os.path.exists(f"D{k}_{r}.pkl"): os.rename(f"D{k}_{r}.pkl",f"old/D{k}_{r}.pkl"); print("  redo",k,r)
E
date -u
```

```
12 163; 10 175; 11 173; 20 133; 1 319; 2 86; 3 88; 4 140; 5 83; 6 71; 7 134; 8 130; 9 127; 13 150; 14 119; 15 120; 16 103; 17 66; 18 111; 19 115; {5: (np.float64(-515362.8), '256/low/0.5'), 15: (np.float64(-711920.9), '512/high/0.85')}
wall 748.6092355251312
1 {'clean': (True, np.float64(0.0)), 'clean10': (True, np.float64(0.0)), 'raw': (False, np.float64(-8.8)), 'code': (True, np.float64(0.0))}
  redo 1 raw
  redo 1 approx_raw
2 {'clean': (True, np.float64(0.0)), 'clean10': (True, np.float64(0.0)), 'raw': (False, np.float64(-124.6))}
  redo 2 raw
  redo 2 approx_raw
3 {'clean': (True, np.float64(0.0)), 'clean10': (True, np.float64(0.0)), 'raw': (True, np.float64(0.0))}
4 {'clean': (True, np.float64(0.0)), 'clean10': (True, np.float64(0.0)), 'raw': (True, np.float64(0.0))}
5 {'clean': (True, np.float64(0.0)), 'clean10': (True, np.float64(0.0)), 'raw': (True, np.float64(0.0)), 'code': (True, np.float64(0.0))}
6 {'clean': (True, np.float64(0.0)), 'clean10': (True, np.float64(0.0)), 'raw': (True, np.float64(0.0))}
7 {'clean': (True, np.float64(0.0)), 'clean10': (True, np.float64(0.0)), 'raw': (True, np.float64(0.0))}
8 {'clean': (True, np.float64(0.0)), 'clean10': (True, np.float64(0.0)), 'raw': (True, np.float64(0.0))}
9 {'clean': (True, np.float64(0.0)), 'clean10': (True, np.float64(0.0)), 'raw': (True, np.float64(0.0))}
10 {'clean': (True, np.float64(0.0)), 'clean10': (True, np.float64(0.0)), 'raw': (False, np.float64(-70.6))}
  redo 10 raw
11 {'clean': (True, np.float64(0.0)), 'clean10': (True, np.float64(0.0)), 'raw': (True, np.float64(0.0))}
12 {'clean': (True, np.float64(0.0)), 'clean10': (True, np.float64(0.0)), 'raw': (True, np.float64(0.0))}
13 {'clean': (True, np.float64(0.0)), 'clean10': (True, np.float64(0.0)), 'raw': (True, np.float64(0.0))}
[... 9 more lines not kept]
```

**Agent**

The fits repeat bit for bit. I'm redoing the five affected passes, updating the notebook cells that refer to the old starts, and running all the notebook code on the saved passes.

**Agent calls Bash**

```bash
cd $TMPDIR/w; P=executed/nossenson-2016/.venv/bin/python; $P st2.py "lambda k:k in (1,2,10)"; date -u
$P - <<'E'
import re,mua,pickle
from glob import glob
print(sorted(glob("D*_max*"))[:60])
E
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/nb1.py <<'E'
import json
P="entries/nossenson-2016/reproduce_nossenson_2016.ipynb"; nb=json.load(open(P)); C={c["id"]:c for c in nb["cells"]}
def rep(i,*prs):
    s="".join(C[i]["source"])
    for a,b in prs:
        assert s.count(a)==1,(i,s.count(a),a); s=s.replace(a,b)
    C[i]["source"]=s.splitlines(True)
rep("c001",('import os\n\nos.environ["OPENBLAS_NUM_THREADS"] = "1"\nimport time\n','import mua  # first, as it pins the arithmetic before numpy is imported (mua.PINNED)\nimport time\n'),("\nimport mua\n\npd.set","\npd.set"))
rep("c010",('print(f"{len(D)}','print("Arithmetic pinned:", {k: os.environ.get(k) for k in mua.PINNED})\nprint(f"{len(D)}'),("S, D =","import os\nS, D ="))
rep("c011",
 ('"start kept": f["start"], "other start": f["other"]["L1"] - f["L1"],','"start kept": f["start"], "maxima found": len(f["maxima"]), "second maximum": f["maxima"][1]["L1"] - f["L1"], "starts at best": sum(v > f["L1"] - 1 for v in f["all"].values()),'),
 ('print("\\nLog likelihood of each search (start, box) below the best one of its file"); print(pd.DataFrame({k: {f"{q}, {b:.0f}": v - S[k]["fits"]["clean"]["L1"] for (q, b), v in S[k]["fits"]["clean"]["all"].items()} for k in mua.FILES}).round(1).to_string())',
  'print("\\nLog likelihood of each search, by its start (segment / floors / pole radius), below the best one of its file"); print(pd.DataFrame({k: {q: S[k]["fits"]["clean"]["all"][q] - S[k]["fits"]["clean"]["L1"] for q in mua.STARTS} for k in mua.FILES}).round(1).to_string())\n'
  'for k in (5, 15):\n    f, g = S[k]["fits"]["clean"], S[k]["fits"]["kernel"]\n    print(f"File {k}, the same twelve searches with another OpenBLAS kernel (Prescott): highest {g[\'L1\'] - f[\'L1\']:+.2f} against the fit used, from start {g[\'start\']} (used: {f[\'start\']}); largest change of any one start {max(abs(g[\'all\'][q] - f[\'all\'][q]) for q in f[\'all\']):.1f}")\n'
  'def lines(u, fs):\n    """Poles of the two filters within 0.002 of the unit circle: narrow lines, in Hz."""\n    return {n: sorted({round(abs(np.angle(z)) * fs / 2 / np.pi) for z in np.roots(mua.biquads(w)[1]) if abs(z) > .998}) for n, w in (("spike", u[:13]), ("background", u[13:26]))}\n'
  'print("Narrow lines in the fitted spectra, Hz:", {k: q for k in mua.FILES for q in [{n: v for n, v in lines(S[k]["fits"]["clean"]["u"], S[k]["fs"]).items() if v}] if q})'),
 ('print("First stage R0','print("Fits whose gradient at the end is still over 100:", [(k, q, round(f["g1"])) for k, q, f in every if f["g1"] > 100])\nprint("First stage R0'),
 ('; after the second stage R0 below 0.05:", [k for k in mua.FILES if fits.R0[k] < .05])','; after the second stage R0 below 0.05:", [k for k in mua.FILES if fits.R0[k] < .05], "at its lower bound of 0.01:", [k for k in mua.FILES if fits.R0[k] < .0101])'))
rep("c048",('"other": "exact gains, other start", "approx_other": "code\'s gains, other start"}','**{r: "exact gains, " + (r if r != "kernel" else "fit with other rounding") for r in LOWER[15]}}'),('RUNS15 = {','LOWER = {k: sorted(r for q, r in D if q == k and r.startswith("maximum")) + (["kernel"] if (k, "kernel") in D else []) for k in mua.FILES}\nRUNS15 = {'))
rep("c054",('("raw", "clean", "approx", "other", "approx_other")','("raw", "clean", "approx", *LOWER[15])'),('{run:5s} part {part}: at','{run:9s} part {part}: at'))
rep("c070",('for run in ("clean", "approx", "code", "wide", "other", "approx_other"):','for run in ("clean", "approx", "code", "wide", *LOWER[5]):'))
rep("c073",('for run in ("clean", "approx", "code", "wide", "other", "approx_other"):','for run in ("clean", "approx", "code", "wide", *LOWER[5]):'))
json.dump(nb,open(P,"w"),indent=1,ensure_ascii=False); open(P,"a").write("\n")
E
python3 $TMPDIR/w/nb1.py
cat > $TMPDIR/w/dev.py <<'E'
import sys,json,glob,pickle,time,io,contextlib
sys.path.insert(0,"."); import mua,os
import matplotlib; matplotlib.use("Agg")
S={k:pickle.load(open(f"S{k}.pkl","rb")) for k in sorted(mua.FILES,key=lambda k:-mua.cost(k))}
for k,m in pickle.load(open("kernel.pkl","rb")).items(): S[k]["fits"]["kernel"]=m
D={}
for f in glob.glob("D*.pkl"):
    o=pickle.load(open(f,"rb")); D[o["k"],o["run"]]=o
assert set(D)=={(j[0],j[3]) for j in mua.plan(S,mua.channel_table())}, set(D)^{(j[0],j[3]) for j in mua.plan(S,mua.channel_table())}
mua.run_all=lambda:(S,D)
nb=json.load(open("nb.ipynb")); g={}; old=json.load(open("old_exec.ipynb"))
for i,c in enumerate(nb["cells"]):
    if c["cell_type"]!="code": continue
    if i in (3,5,6,7,8,10): 
        if i==3: exec("import mua\nsums=mua.checksums();table=mua.channel_table()",g)
        continue
    b=io.StringIO()
    with contextlib.redirect_stdout(b): exec("".join(c["source"]).replace("plt.show()","plt.close('all')"),g)
    t=b.getvalue(); o="".join("".join(x.get("text","")) for x in old["cells"][i].get("outputs",[]) if x.get("name")=="stdout")
    print(f"##### [{i}] {c['id']} {'SAME AS OLD' if t==o else ''}"); 
    if t!=o: print(t)
E
sed -i 's/^S, D = mua/S, D = mua/' $TMPDIR/w/dev.py; cp entries/nossenson-2016/reproduce_nossenson_2016.ipynb $TMPDIR/w/nb.ipynb; cd $TMPDIR/w; P=executed/nossenson-2016/.venv/bin/python; time $P dev.py > dev.txt 2>&1; tail -3 dev.txt | cut -c1-300; awk '/^##### /{p=0} /c010|c011/{p=1} p' dev.txt
```

```
15
wall 265 cpu 384
[None, None, (10, 'raw', 264), None, None, None, (1, 'raw', 37), None, (1, 'approx_raw', 37), None, None, None]
Fri Dec 25 07:39:07 UTC 2026
['D13_maximum1.pkl', 'D14_maximum1.pkl', 'D15_maximum1.pkl', 'D15_maximum2.pkl', 'D15_maximum3.pkl', 'D15_maximum4.pkl', 'D15_maximum5.pkl', 'D16_maximum1.pkl', 'D17_maximum1.pkl', 'D18_maximum1.pkl', 'D19_maximum1.pkl', 'D1_maximum1.pkl', 'D20_maximum1.pkl', 'D2_maximum1.pkl', 'D3_maximum1.pkl', 'D4_maximum1.pkl', 'D5_maximum1.pkl', 'D5_maximum2.pkl', 'D5_maximum3.pkl', 'D5_maximum4.pkl', 'D5_maximum5.pkl', 'D6_maximum1.pkl', 'D7_maximum1.pkl', 'D8_maximum1.pkl', 'D9_maximum1.pkl']
Shell cwd was reset to
```

```
real	0m4.177s
user	0m1.451s
sys	0m0.526s
                                        ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "<string>", line 22, in <module>
KeyError: 'converged'
##### [11] c010 
Arithmetic pinned: {'OPENBLAS_NUM_THREADS': '1', 'OPENBLAS_CORETYPE': 'Haswell', 'NPY_DISABLE_CPU_FEATURES': 'X86_V4 AVX512_ICL AVX512_SPR', 'NUMBA_CPU_NAME': 'haswell', 'NUMBA_CPU_FEATURES': '+sse4.2,+popcnt,+avx,+avx2,+fma,+bmi,+bmi2,+lzcnt,+f16c'}
110 detector passes, 0 minutes since the start

Traceback (most recent call last):
  File "/tmp/claude-1001/w/dev.py", line 18, in <module>
    with contextlib.redirect_stdout(b): exec("".join(c["source"]).replace("plt.show()","plt.close('all')"),g)
                                        ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "<string>", line 22, in <module>
KeyError: 'converged'
Shell cwd was reset to
```

**Agent calls Bash**

```bash
python3 - <<'E'
P="entries/nossenson-2016/reproduce_nossenson_2016.ipynb"; s=open(P).read()
a='for q, f in s[\\"fits\\"].items() if f]'; assert s.count(a)==1
open(P,"w").write(s.replace(a,'for q, f in s[\\"fits\\"].items() if f and q != \\"kernel\\"]'))
E
cp entries/nossenson-2016/reproduce_nossenson_2016.ipynb $TMPDIR/w/nb.ipynb; cd $TMPDIR/w; P=executed/nossenson-2016/.venv/bin/python; time $P dev.py > dev.txt 2>&1; tail -1 dev.txt | cut -c1-300; awk '/^##### \[(1[2-9]|2|3|4)/{p=1} /^##### \[49/{p=0} p' dev.txt | cut -c1-420
```

**Agent calls Bash**

```bash
cd $TMPDIR/w;  awk '/^##### \[(49|52|55|58|61|64|67|71)/{p=1} /^##### \[74/{p=0} p' dev.txt | cut -c1-600
```

**Agent calls Bash**

```bash
cd $TMPDIR/w;  awk '/^##### \[(74|77|80|83|86|89)/{p=1} p' dev.txt | cut -c1-600
```

```
real	0m3.769s
user	0m2.048s
sys	0m0.567s

##### [12] c011 
Fits after outlier removal
      toffset ms  var on/off   ggain     R0     R1  ggain 1st  R0 1st  R1 1st  log lik. start  log lik. gain     start kept  maxima found  second maximum  starts at best  steps  last gain  |gradient| start          end  converged  at box  residual/off  outliers in fit
file                                                                                                                                                                                                                                                                        
1          15.12        1.11   60.55   7.42   1.71      69.79    0.05    1.82      -499176.53         631.72    256/low/0.7             4          -67.50               2    200       0.56           3173.39       661.04      False       3          0.18             True
2          12.46        1.11   19.38  11.03   3.69      32.22    0.49    1.78      -489377.86         647.42    256/low/0.7             4          -45.41               2     36       0.00           9461.60      3411.52       True       0          0.16             True
3           9.80        1.37   10.12   7.62   9.21      28.10    4.17    9.71      -515099.90         693.45   512/high/0.5             6          -43.49               1     55       0.00          12538.45  57526727.95       True       0          0.16            False
4           9.80        1.63   29.53   5.90  12.18      54.59    1.22   10.10      -528321.73         514.04   512/high/0.5            10          -29.43               1     49       0.00           1394.27     10024.13       True       0          0.20            False
5           8.96        1.54   34.58   0.84   9.65      42.78    0.05   10.46      -515642.99         280.20    256/low/0.5             6          -31.18               1     62       0.00           3637.56        13.79       True       0          0.19            False
6          10.36        1.59   
[... 113 more lines not kept]
```

```
##### [49] c048 
File 15: smallest PFA at 90% detection, and the number of false alarm samples there
  exact gains, no removal              part a    (998873 stimulus-free samples): model 0.00e+00 (0 samples), registers from the first sample 0.00e+00 (0); first energy detector 0.0075, ratio 7509
  exact gains, no removal              part b    (816048 stimulus-free samples): model 1.23e-06 (1 samples), registers from the first sample 0.00e+00 (0); first energy detector 0.0077, ratio 6265
  exact gains, no removal              part code (995341 stimulus-free samples): model 0.00e+00 (0 samples), registers from the first sample 0.00e+00 (0); first energy detector 0.0075, ratio 7509
  exact gains                          part a    (998873 stimulus-free samples): model 0.00e+00 (0 samples), registers from the first sample 3.00e-06 (3); first energy detector 0.0075, ratio 7509
  exact gains                          part b    (816048 stimulus-free samples): model 1.23e-06 (1 samples), registers from the first sample 9.80e-06 (8); first energy detector 0.0077, ratio 6265
  exact gains                          part code (995341 stimulus-free samples): model 0.00e+00 (0 samples), registers from the first sample 3.01e-06 (3); first energy detector 0.0075, ratio 7509
  code's gains                         part a    (998873 stimulus-free samples): model 1.36e-03 (1363 samples), registers from the first sample 1.67e-03 (1672); first energy detector 0.0075, ratio 6
  code's gains                         part b    (816048 stimulus-free samples): model 1.72e-03 (1402 samples), registers from the first sample 2.14e-03 (1749); first energy detector 0.0077, ratio 4
  code's gains                         part code (995341 stimulus-free samples): model 1.37e-03 (1363 samples), registers from the first sample 1.68e-03 (1672); first energy detector 0.0075, ratio 6
  authors' pipeline                    part a    (998873 stimulus-free samples): model 3.50e-05 (35 samples), registers from t
[... 167 more lines not kept]
```

```
##### [74] c073 
file 5, PD at PFA 1.178E-4. Accepted: model 0.8595 to 1.0505, energy 0.1644 to 0.2010
  clean          part a   : {'model': 0.6183, 'model_nd1': 0.5714, 'Ts/32': 0.1573, 'Ts/8': 0.1531, 'Ts/2': 0.0083} | both within:  {'Ts/32': False, 'Ts/8': False}
  clean          part b   : {'model': 0.5962, 'model_nd1': 0.5475, 'Ts/32': 0.1975, 'Ts/8': 0.1472, 'Ts/2': 0.0091} | both within:  {'Ts/32': False, 'Ts/8': False}
  clean          part code: {'model': 0.6181, 'model_nd1': 0.5708, 'Ts/32': 0.1568, 'Ts/8': 0.153, 'Ts/2': 0.0082} | both within:  {'Ts/32': False, 'Ts/8': False}
  approx         part a   : {'model': 0.9288, 'model_nd1': 0.9676, 'Ts/32': 0.1573, 'Ts/8': 0.1531, 'Ts/2': 0.0083} | both within:  {'Ts/32': False, 'Ts/8': False}
  approx         part b   : {'model': 0.9245, 'model_nd1': 0.9671, 'Ts/32': 0.1975, 'Ts/8': 0.1472, 'Ts/2': 0.0091} | both within:  {'Ts/32': True, 'Ts/8': False}
  approx         part code: {'model': 0.9286, 'model_nd1': 0.9675, 'Ts/32': 0.1568, 'Ts/8': 0.153, 'Ts/2': 0.0082} | both within:  {'Ts/32': False, 'Ts/8': False}
  code           part a   : {'model': 0.7615, 'model_nd1': 0.9295, 'Ts/32': 0.1774, 'Ts/8': 0.155, 'Ts/2': 0.0082} | both within:  {'Ts/32': False, 'Ts/8': False}
  code           part b   : {'model': 0.7444, 'model_nd1': 0.9202, 'Ts/32': 0.1886, 'Ts/8': 0.1447, 'Ts/2': 0.0087} | both within:  {'Ts/32': False, 'Ts/8': False}
  code           part code: {'model': 0.7606, 'model_nd1': 0.929, 'Ts/32': 0.1756, 'Ts/8': 0.154, 'Ts/2': 0.0081} | both within:  {'Ts/32': False, 'Ts/8': False}
  wide           part a   : {'model': 0.8984, 'model_nd1': 0.9584, 'Ts/32': 0.1691, 'Ts/8': 0.151, 'Ts/2': 0.0082} | both within:  {'Ts/32': True, 'Ts/8': False}
  wide           part b   : {'model': 0.8829, 'model_nd1': 0.9544, 'Ts/32': 0.196, 'Ts/8': 0.1447, 'Ts/2': 0.0091} | both within:  {'Ts/32': True, 'Ts/8': False}
  wide           part code: {'model': 0.8976, 'model_nd1': 0.9584, 'Ts/32': 0.1687, 'Ts/8': 0.1509, 'Ts
[... 211 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > higher.py <<'E'
import pickle,mua,numpy as np
from concurrent.futures import ProcessPoolExecutor
T=mua.channel_table(); S=pickle.load(open("S5.pkl","rb"))
def go(a):
    n,u,k0=a; m=dict(u=u,gR=np.exp(u[26:]),toff=k0); o=mua.stage2((5,*T[5],"clean",m,S["thr"]["all"],False))
    j=int(mua.LOW*o["M"]["b"]); return n,round(float(o["low"]["b"]["model"][j]),3),{(p,r):(all(v["ok"] for v in o["cmp"][p,"model",r].values()),round(min(v["min"] for v in o["cmp"][p,"model",r].values()),4)) for p in "ab" for r in ("low","all")}, [(round(e["from s"],2),e["samples"],round(e["ms after outlier"],1)) for e in o["alarms"][1]][:5]
if __name__=="__main__":
    js=[]
    for t in ("sky","pre"): s=pickle.load(open(f"hop_5,17_{t}.pkl","rb"))[5]; js.append((f"{t} {s[1]:.1f}",s[2],s[0]))
    with ProcessPoolExecutor(2) as p:
        for r in p.map(go,js): print(r)
E
P=executed/nossenson-2016/.venv/bin/python; $P higher.py
grep -n "maximum 1" dev.txt | head -2; $P - <<'E'
import pickle,glob
import mua
n={"a":[],"b":[]}
for part in "ab":
  for rng in ("all","low"):
    ok=[];g=[]
    for k in mua.FILES:
        r="maximum1" if k not in (10,11,12) else "clean"
        o=pickle.load(open(f"D{k}_{r}.pkl","rb")); 
        if all(v["ok"] for v in o["cmp"][part,"model",rng].values()): ok.append(k)
    print(part,rng,len(ok),ok)
E
date -u
```

```
('sky -515036.9', 0.0, {('a', 'low'): (False, -0.4856), ('a', 'all'): (False, -0.4856), ('b', 'low'): (False, -0.5764), ('b', 'all'): (False, -0.5764)}, [(np.float64(26.66), 804, np.float64(5.6)), (np.float64(77.39), 2742, np.float64(5.3)), (np.float64(108.56), 16, np.float64(31183.0)), (np.float64(113.46), 13, np.float64(36083.0))])
('pre -515339.1', 0.883, {('a', 'low'): (True, 0.0125), ('a', 'all'): (True, 0.0), ('b', 'low'): (True, 0.0124), ('b', 'all'): (True, 0.0)}, [(np.float64(26.66), 56, np.float64(6.6)), (np.float64(77.39), 130, np.float64(7.6)), (np.float64(108.56), 15, np.float64(31183.0)), (np.float64(113.46), 9, np.float64(36083.0))])
143:  exact gains, maximum 1               part a    (998873 stimulus-free samples): model 0.00e+00 (0 samples), registers from the first sample 0.00e+00 (0); first energy detector 0.0075, ratio 7509
144:  exact gains, maximum 1               part b    (816048 stimulus-free samples): model 2.45e-06 (2 samples), registers from the first sample 0.00e+00 (0); first energy detector 0.0077, ratio 3132
a all 9 [2, 3, 6, 7, 8, 9, 15, 16, 19]
a low 9 [2, 3, 6, 7, 8, 9, 15, 16, 19]
b all 10 [2, 3, 6, 7, 8, 9, 15, 16, 18, 19]
b low 10 [2, 3, 6, 7, 8, 9, 15, 16, 18, 19]
Fri Dec 25 07:39:56 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
python3 - <<'E'
p="entries/nossenson-2016/mua.py"; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
rep('''def _refit(k):''','''RESTARTS = 16


def restart(d, m, seed):
    """Checks a fit for higher maxima: RESTARTS times, moves the best fit so far by random steps (SD 0.2 and 0.5 in
    turn in the filters' units, 0.3 in the log rates), searches from there, and keeps the result if it is higher."""
    rng = np.random.default_rng(seed)
    s2, best, path = shift(m["s2"], m["toff"]), dict(u=m["u"], L1=m["L1"]), []
    for i in range(RESTARTS):
        u = best["u"] + rng.standard_normal(29) * np.r_[np.full(26, (.2, .5)[i % 2]), np.full(3, .3)]
        try:
            new = search(np.clip(u, -8, 20), m["R"], s2, d["fs"], BOX)
        except np.linalg.LinAlgError:
            continue
        path.append(new["L1"] - m["L1"])
        if new["L1"] > best["L1"]:
            best = new
    return dict(u=best["u"], gR=np.exp(best["u"][26:]), toff=m["toff"], L1=best["L1"], path=path)


def _refit(k):''')
rep('''def cost(k):''','''def stage2_restart(a):
    """Restarts from the fit of one recording under one seed, and a detector pass with the best fit they reach."""
    k, channel, csv_ts, m, thr, seed = a
    fit = restart(load(k, channel)[0], m, seed)
    return dict(stage2((k, channel, csv_ts, f"restart {seed}", fit, thr, False)), fit=fit)


def cost(k):''')
rep('''        D = {(o["k"], o["run"]): o for o in pool.map(stage2, plan(S, table))}
''','''        base = zlib.crc32(b"nossenson-2016/fig9b-model-better-after-removal")
        seeds = [(5, *table[5], S[5]["fits"]["clean"], S[5]["thr"]["all"], base + i) for i in (0, 1000, 2000, 3000, 4000)]
        extra = pool.map(stage2_restart, seeds)
        D = {(o["k"], o["run"]): o for o in pool.map(stage2, plan(S, table))}
        D.update({(5, o["run"]): o for o in extra})
''')
rep("import sys\nimport zipfile\n","import sys\nimport zipfile\nimport zlib\n")
open(p,"w").write(s)
E
cp entries/nossenson-2016/mua.py $TMPDIR/w/; cd $TMPDIR/w; cat > rs.py <<'E'
import pickle,mua,zlib,time
from concurrent.futures import ProcessPoolExecutor
T=mua.channel_table(); S=pickle.load(open("S5.pkl","rb"))
if __name__=="__main__":
    t=time.time(); b=zlib.crc32(b"nossenson-2016/fig9b-model-better-after-removal")
    with ProcessPoolExecutor(4) as p:
        for o in p.map(mua.stage2_restart,[(5,*T[5],S["fits"]["clean"],S["thr"]["all"],b+i) for i in (0,1000,2000,3000,4000)]):
            pickle.dump(o,open(f"D5_{o['run'].replace(' ','')}.pkl","wb"))
            print(o["run"],round(o["fit"]["L1"]-S["fits"]["clean"]["L1"],1),[round(x,1) for x in o["fit"]["path"]],{(q,r):round(min(v["min"] for v in o["cmp"][q,"model",r].values()),4) for q in "ab" for r in ("low","all")},[round(float(o["low"][q]["model"][int(mua.LOW*o["M"][q])]),3) for q in "ab"])
    print(time.time()-t)
E
executed/nossenson-2016/.venv/bin/python rs.py; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > codelook.py <<'E'
import mua,re
for n in ("MUA_real_data_detection_carmen_test_bench.m","mua_signal_generation.m","MUA_parameter_estimation_carmen.m"):
    L=mua.code_text(n).splitlines(); print("-----",n,len(L))
    for i,l in enumerate(L,1):
        if not l.strip().startswith("%") and re.search(r"butter|stop|T_?mem|Nint|integration|alpha|file_?n|150|250|350|450|std|sigma2_on_est|5\*|case|/32|/8",l,re.I): print(i,l.strip()[:170])
E
executed/nossenson-2016/.venv/bin/python codelook.py | head -120; cd - >/dev/null; sed -n 1,140p transcripts/nossenson-2016/verifier-1-report.md; python3 - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json'))
print(json.dumps(s['properties']['verifications'],indent=1)[:5000])
E
```

```
restart 3427532436 174.7 [np.float64(125.5), np.float64(95.7), np.float64(154.0), np.float64(-118.0), np.float64(101.4), np.float64(163.7), np.float64(-1171.8), np.float64(-280.9), np.float64(170.2), np.float64(99.2), np.float64(174.7), np.float64(-3292.6), np.float64(-48.1), np.float64(36.3), np.float64(-130.7), np.float64(169.6)] {('a', 'low'): 0.012, ('a', 'all'): 0.0, ('b', 'low'): 0.0119, ('b', 'all'): 0.0} [0.39, 0.355]
restart 3427533436 221.6 [np.float64(138.6), np.float64(114.9), np.float64(150.5), np.float64(-1274.7), np.float64(-242.7), np.float64(11.5), np.float64(90.0), np.float64(100.4), np.float64(92.5), np.float64(-1108.2), np.float64(151.5), np.float64(-16.4), np.float64(5.0), np.float64(150.1), np.float64(221.6), np.float64(140.7)] {('a', 'low'): -0.2245, ('a', 'all'): -0.2245, ('b', 'low'): -0.3275, ('b', 'all'): -0.3275} [0.103, 0.077]
restart 3427534436 167.8 [np.float64(110.3), np.float64(-124.7), np.float64(109.7), np.float64(-4915.3), np.float64(93.2), np.float64(141.2), np.float64(-146.7), np.float64(-343.9), np.float64(167.8), np.float64(83.7), np.float64(79.5), np.float64(6.9), np.float64(99.2), np.float64(-199.4), np.float64(-204.2), np.float64(127.0)] {('a', 'low'): -0.654, ('a', 'all'): -0.654, ('b', 'low'): -0.733, ('b', 'all'): -0.733} [0.0, 0.0]
restart 3427535436 150.8 [np.float64(24.8), np.float64(96.9), np.float64(96.2), np.float64(96.5), np.float64(98.6), np.float64(96.3), np.float64(100.9), np.float64(92.2), np.float64(150.8), np.float64(88.4), np.float64(79.2), np.float64(111.0), np.float64(139.5), np.float64(93.6), np.float64(145.3), np.float64(-171.3)] {('a', 'low'): -0.5595, ('a', 'all'): -0.5595, ('b', 'low'): -0.6417, ('b', 'all'): -0.6417} [0.0, 0.0]
restart 3427536436 119.0 [np.float64(-30.5), np.float64(114.9), np.float64(117.1), np.float64(33.0), np.float64(27.1), np.float64(-313.8), np.float64(99.3), np.float64(93.1), np.float64(116.7), np.float64(-48556.7), np.float64(99.9), np.float64(60.0), np.float64(110.4), np.fl
[... 3 more lines not kept]
```

```
----- MUA_real_data_detection_carmen_test_bench.m 165
32 fullfilename=strtrim(strrep(my_file_list.textdata{file_itr,2},'''',''));
54 my_alpha=1/(Nisi_mean);
81 dt*my_alpha/10,60,round(Ns+5),Nrise,Ndecay);
89 save ([filename_tex_bare,'.mat'])
99 stop_test=0;
104 Nint_vec  = Nint_vec_gen( file_itr-1,Ns );
105 Nint1=Nint_vec(1);Nint2=Nint_vec(2);Nint3=Nint_vec(3);
107 detector_basic_LR_out1=weber_detector(r_flat_in_orig,Nint1);
108 detector_basic_LR_out2=weber_detector(r_flat_in_orig,Nint2);
109 detector_basic_LR_out3=weber_detector(r_flat_in_orig,Nint3);
152 LR_cell,stimuli_times2,Nint_vec,...
153 Trise,Ts,Ta,Tdelay,dt,filename_tex_bare,fid_report) ;
----- mua_signal_generation.m 560
21 case (1)
27 case (2)
35 case (3)
44 case (11)
52 case (15)
60 case (16)
[... 283 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; executed/nossenson-2016/.venv/bin/python - <<'E'
import mua
L=mua.code_text("Nint_vec_gen.m").splitlines()
for i,l in enumerate(L,1): 
    if l.strip(): print(i,l[:140])
L=mua.code_text("mua_signal_generation.m").splitlines()
for a,b in ((56,76),(140,172),(216,262)):
    for i in range(a,b): 
        if L[i-1].strip(): print(i,L[i-1][:140])
L=mua.code_text("MUA_real_data_detection_carmen_test_bench.m").splitlines()
for i in range(20,62): print(i,L[i-1][:150])
E
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cp entries/nossenson-2016/mua.py .; sed -i "s/^assert set(D)==.*$/print('missing', {(j[0],j[3]) for j in mua.plan(S,mua.channel_table())}-set(D))/" dev.py; date -u; grep -n "schema_version\|author_notes" schemas/attempt.schema.json | head -4; grep -n "seed_sensitive" -A6 schemas/attempt.schema.json | head -20; ls papers/author-notes 2>/dev/null | grep -i noss
```

```
1 function [ Nint_vec ] = Nint_vec_gen( file_number,Ns )
3 Nint_table=[...
4     Ns/16,Ns/2,Ns*2; ...%1
5     Ns/16,Ns/2,Ns*2; ... %2
6     Ns/32,Ns/8,Ns/2; ...%3
7     Ns/32,Ns/8,Ns/2; ...%4
8     Ns/32,Ns/8,Ns/2; ...%5
9     Ns/32,Ns/8,Ns/2; ...%6
10     Ns/32,Ns/8,Ns/2; ...%7
11     Ns/32,Ns/8,Ns/2; ...%8
12     Ns/32,Ns/8,Ns/2; ...%9
13     Ns/32,Ns/8,Ns/2; ...%10
14     Ns/32,Ns/8,Ns/2; ...%11
15     Ns/32,Ns/8,Ns/2; ...%12
16     Ns/128,Ns/32,Ns/8; ...%13
17     Ns/32,Ns/8,Ns/2; ...%14
18     Ns/32,Ns/8,Ns/2; ...%15
19     Ns/64,Ns/32,Ns/8; ...%16
20     Ns/32,Ns/8,Ns/2; ...%17
21     Ns/32,Ns/8,Ns/2; ...%18
[... 143 more lines not kept]
```

```
Fri Dec 25 07:44:54 UTC 2026
8:    "schema_version",
17:    "schema_version": {
224:        "author_notes": {
313:          "seed_sensitive": {
314-            "type": "boolean",
315-            "description": "True when the outcome is not the same under all five seeds the protocol asks for (docs/protocol.md, Author, step 3)."
316-          },
317-          "proposed": {
318-            "description": "A change of outcome found after the last verification round, held until a further round agrees with it.",
319-            "type": "object",
```

**Agent**

Finding 12 checks out against the authors' code. I'm adding those lines and the remaining outputs: the restart table for file 5, counts at the second-best maxima, and total runtime.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/nb2.py <<'E'
import json
P="entries/nossenson-2016/reproduce_nossenson_2016.ipynb"; nb=json.load(open(P)); C={c["id"]:c for c in nb["cells"]}
def rep(i,*prs):
    s="".join(C[i]["source"])
    for a,b in prs:
        assert s.count(a)==1,(i,s.count(a),a); s=s.replace(a,b)
    C[i]["source"]=s.splitlines(True)
rep("c009a",('"my_spectrum_estimation_real_data3.m": [(249, 249), (326, 326), (340, 341)]}','"my_spectrum_estimation_real_data3.m": [(249, 249), (326, 326), (340, 341)],\n         "mua_signal_generation.m": [(68, 68), (73, 73), (243, 246)], "Nint_vec_gen.m": [(1, 1), (13, 13), (19, 19)]}'),
 ('print("--- pn_files2','print("Cases of mua_signal_generation.m are file number + 1, so case 21 is file 20. Cases up to 21 with stop bands:",\n      [c for c, body in re.findall(r"case \\((\\d+)\\)(.*?)(?=case \\(|\\Z)", mua.code_text("mua_signal_generation.m")[:9000], re.S) if int(c) <= 21 and re.search(r"^block_harmonics", body, re.M)])\nprint("Energy memories used here (supplement Figure 5), as fractions of Ts: file 10", mua.MEM[10], "; file 16", mua.MEM[16])\nprint("--- pn_files2'))
s="".join(C["c009a"]["source"]); C["c009a"]["source"]=("import re\n\n"+s).splitlines(True)
rep("c048",('sorted(r for q, r in D if q == k and r.startswith("maximum"))','sorted(r for q, r in D if q == k and r.startswith(("maximum", "restart")))'))
rep("c070",('print(f"file 5 {run:14s} part','print(f"file 5 {run:18s} part'),
 ('raw_e = {','print("\\nFile 5, all fits after outlier removal, by log likelihood above the fit used; PD at PFA 1.178E-4; least lead over the three energy detectors up to PFA 0.015")\n'
  'five = {"clean": S[5]["fits"]["clean"], "kernel": S[5]["fits"]["kernel"], **{f"maximum {i}": m for i, m in enumerate(S[5]["fits"]["clean"]["maxima"]) if i}, **{r: D[5, r]["fit"] for r in LOWER[5] if r.startswith("restart")}}\n'
  'print(pd.DataFrame([{"run": r, "log lik.": m["L1"] - five["clean"]["L1"], **{f"PD, part {p}": float(D[5, r]["low"][p]["model"][int(mua.LOW * D[5, r]["M"][p])]) for p in "ab"},\n'
  '                     **{f"least lead, part {p}": min(v["min"] for v in better(5, r, p, "low")[1].values()) for p in "ab"}, "higher at every PFA": f"{better(5, r, \'a\', \'low\')[0]} / {better(5, r, \'b\', \'low\')[0]}",\n'
  '                     "lines, Hz": lines(m["u"], S[5]["fs"]), "R0": m["gR"][1]} for r, m in five.items()]).sort_values("log lik.", ascending=False).round(3).to_string(index=False))\n'
  'print("Searches per restart that ended higher than the fit used, of", mua.RESTARTS, ":", {r: sum(x > 0 for x in D[5, r]["fit"]["path"]) for r in LOWER[5] if r.startswith("restart")}, "\\n")\nraw_e = {'))
rep("c073",('print(f"  {run:14s} part','print(f"  {run:18s} part'))
rep("c076",('def after_outlier(','for part in ("a", "b"):\n    t, u = low_table("maximum 1", part), low_table("clean", part)\n    print(f"at the second maximum of each fit, part {part}: above in {int(t.better.sum())} of {len(t)} (at the best {int(u.better[t.index].sum())} of the same); order changes in {[k for k in t.index if t.better[k] != u.better[k]]}")\ndef after_outlier('))
rep("c079",('for run in ("clean", "clean10", "approx"):','for run in ("clean", "clean10", "maximum 1", "approx"):'),(' or run == "clean10"}',' or run in ("clean10", "maximum 1")}'),
 ('print("\\nWhere the order','print("clean10 falls back on clean where the two outlier rules agree, and maximum 1 (the second maximum of each fit) in files 10 to 12.")\nprint("\\nWhere the order'))
rep("c082",('for run in ("clean", "approx"):','for run in ("clean", "maximum 1", "approx"):'),('print(f"{run:5s} part','print(f"{run:9s} part'))
s="".join(C["c088"]["source"]).rstrip("\n")+'\nprint(f"\\nThe notebook took {(time.time() - started) / 60:.0f} minutes up to here.")'
C["c088"]["source"]=s.splitlines(True)
json.dump(nb,open(P,"w"),indent=1,ensure_ascii=False); open(P,"a").write("\n")
E
python3 $TMPDIR/w/nb2.py; cp entries/nossenson-2016/reproduce_nossenson_2016.ipynb $TMPDIR/w/nb.ipynb; cd $TMPDIR/w; sed -i 's/if i in (3,5,6,7,8,10)/if i in (3,5,6,7,8)/' dev.py; P=executed/nossenson-2016/.venv/bin/python; $P dev.py > dev.txt 2>&1; tail -1 dev.txt | cut -c1-300; grep -n "missing" dev.txt; awk '/^##### \[10/{p=1} /^##### \[11/{p=0} p' dev.txt | tail -34; grep -A18 "File 5, all fits" dev.txt; grep -n "second maximum of\|^maximum 1\|clean10 falls" dev.txt | cut -c1-420; grep "^ *maximum 1  *from\|^maximum 1 from" dev.txt; grep -A1 "Fits whose" dev.txt
```

```
1:missing set()
  80                       real(SIGMA_r_log_array),...
  81                       dt*my_alpha/10,60,round(Ns+5),Nrise,Ndecay);
--- MUA_detector.m
 221  Lx=q_x+log(1-my_alpha+exp(d_vec(N-1)));
 222  d_vec(2:(N-1))=d_vec(1:(N-2))+q_out(2:(N-1))-Lx;
 223  d_vec(1)=log(my_alpha)+q_out(1)-Lx;
 232  d_vec_num=d_vec(Nd:(Ns+Nd-1));
 233  d_vec_den=[d_vec(1:(Nd-1));d_vec((Ns+Nd):(N-1));0];
 234  d_vec_max=max([d_vec;0]);
 235  d_vec_num_tilde=d_vec_num-d_vec_max;
 236  d_vec_den_tilde=d_vec_den-d_vec_max;
 241  my_LR=log(sum(exp(d_vec_num_tilde)))-...
 242          log(sum(exp(d_vec_den_tilde)));
--- my_spectrum_estimation_real_data3.m
 249  snr_index=(sigma2_on_est-sigma2_off_est)/sigma2_off_est;
 326  if (snr_index>0.32)
 340  else
 341  Hdiff_est=sqrt((sigma2_on_est-sigma2_off_est)/sigma2_off_est)*Hoff_est;
--- mua_signal_generation.m
[... 60 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
p="entries/nossenson-2016/mua.py"; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
rep('''    """Restarts from the fit of one recording under one seed, and a detector pass with the best fit they reach."""
    k, channel, csv_ts, m, thr, seed = a
    fit = restart(load(k, channel)[0], m, seed)
    return dict(stage2((k, channel, csv_ts, f"restart {seed}", fit, thr, False)), fit=fit)
''','''    """Restarts from the fit of one recording under one seed, and detector passes with the best fit they reach, with
    and without outlier removal (in file 5 the first 10 responses hold no outlier, so the fit is the same)."""
    k, channel, csv_ts, m, thr, seed = a
    fit = restart(load(k, channel)[0], m, seed)
    return [dict(stage2((k, channel, csv_ts, f"{name}restart {seed}", fit, t, False)), fit=fit) for name, t in (("", thr), ("raw ", np.inf))]
''')
rep('''        D.update({(5, o["run"]): o for o in extra})''','''        D.update({(5, o["run"]): o for pair in extra for o in pair})''')
open(p,"w").write(s)
P="entries/nossenson-2016/reproduce_nossenson_2016.ipynb"; nb=json.load(open(P)); C={c["id"]:c for c in nb["cells"]}
def r2(i,a,b):
    t="".join(C[i]["source"]); assert t.count(a)==1,(i,a); C[i]["source"]=t.replace(a,b).splitlines(True)
r2("c070","{r: sum(x > 0 for","{r: int(sum(x > 0 for"); r2("c070",'["fit"]["path"]) for r in','["fit"]["path"])) for r in')
r2("c063",'for run, part in ((r, p) for r in ("raw", "approx_raw") for p in ("a", "b")):','RESTART5 = sorted(r for q, r in D if q == 5 and r.startswith("raw restart"))\nfor r in RESTART5:\n    print(f"file 5, {r} (a fit of higher likelihood):", {f"part {p}": f"both energy detectors higher on {((D[5, r][\'low\'][p][\'Ts/32\'] > D[5, r][\'low\'][p][\'model\']) & (D[5, r][\'low\'][p][\'Ts/8\'] > D[5, r][\'low\'][p][\'model\']))[:int(.005 * D[5, r][\'M\'][p])].mean():.0%} of PFA 0 to 0.005" for p in "ab"})\nfor run, part in ((r, p) for r in ("raw", "approx_raw") for p in ("a", "b")):')
r2("c066",'for gains, pair in','for r in RESTART5:\n    for p in ("a", "b"):\n        print(f"file 5, {r}, part {p}: largest loss", {q: round(float((D[5, r[4:]]["grid"][p][q] - D[5, r]["grid"][p][q])[g].max()), 3) for q in ("model", *D[5, r]["names"])})\nfor gains, pair in')
json.dump(nb,open(P,"w"),indent=1,ensure_ascii=False); open(P,"a").write("\n")
E
cp entries/nossenson-2016/mua.py $TMPDIR/w/; cp entries/nossenson-2016/reproduce_nossenson_2016.ipynb $TMPDIR/w/nb.ipynb; cd $TMPDIR/w; cat > rs2.py <<'E'
import pickle,mua,glob,numpy as np
from concurrent.futures import ProcessPoolExecutor
T=mua.channel_table(); O=[pickle.load(open(f,"rb")) for f in sorted(glob.glob("D5_restart*.pkl"))]
if __name__=="__main__":
    with ProcessPoolExecutor(4) as p:
        for o,q in zip(O,p.map(mua.stage2,[(5,*T[5],"raw "+o["run"],o["fit"],np.inf,False) for o in O])):
            q["fit"]=o["fit"]; pickle.dump(q,open("D5_raw"+o["run"].replace(" ","")+".pkl","wb"))
E
P=executed/nossenson-2016/.venv/bin/python; $P rs2.py; $P dev.py > dev.txt 2>&1; tail -1 dev.txt | cut -c1-200; grep "raw restart" dev.txt; date -u
```

```
file 5, raw restart 3427532436 (a fit of higher likelihood): {'part a': 'both energy detectors higher on 72% of PFA 0 to 0.005', 'part b': 'both energy detectors higher on 46% of PFA 0 to 0.005'}
file 5, raw restart 3427533436 (a fit of higher likelihood): {'part a': 'both energy detectors higher on 72% of PFA 0 to 0.005', 'part b': 'both energy detectors higher on 46% of PFA 0 to 0.005'}
file 5, raw restart 3427534436 (a fit of higher likelihood): {'part a': 'both energy detectors higher on 72% of PFA 0 to 0.005', 'part b': 'both energy detectors higher on 47% of PFA 0 to 0.005'}
file 5, raw restart 3427535436 (a fit of higher likelihood): {'part a': 'both energy detectors higher on 72% of PFA 0 to 0.005', 'part b': 'both energy detectors higher on 46% of PFA 0 to 0.005'}
file 5, raw restart 3427536436 (a fit of higher likelihood): {'part a': 'both energy detectors higher on 72% of PFA 0 to 0.005', 'part b': 'both energy detectors higher on 46% of PFA 0 to 0.005'}
file 5, raw restart 3427532436, part a: largest loss {'model': 0.944, 'Ts/32': 0.317, 'Ts/8': 0.578, 'Ts/2': 0.19}
file 5, raw restart 3427532436, part b: largest loss {'model': 0.958, 'Ts/32': 0.337, 'Ts/8': 0.604, 'Ts/2': 0.232}
file 5, raw restart 3427533436, part a: largest loss {'model': 0.882, 'Ts/32': 0.317, 'Ts/8': 0.578, 'Ts/2': 0.19}
file 5, raw restart 3427533436, part b: largest loss {'model': 0.919, 'Ts/32': 0.337, 'Ts/8': 0.604, 'Ts/2': 0.232}
file 5, raw restart 3427534436, part a: largest loss {'model': 0.895, 'Ts/32': 0.317, 'Ts/8': 0.578, 'Ts/2': 0.19}
file 5, raw restart 3427534436, part b: largest loss {'model': 0.912, 'Ts/32': 0.337, 'Ts/8': 0.604, 'Ts/2': 0.232}
file 5, raw restart 3427535436, part a: largest loss {'model': 0.859, 'Ts/32': 0.317, 'Ts/8': 0.578, 'Ts/2': 0.19}
file 5, raw restart 3427535436, part b: largest loss {'model': 0.899, 'Ts/32': 0.337, 'Ts/8': 0.604, 'Ts/2': 0.232}
file 5, raw restart 3427536436, part a: largest loss {'model': 0.942, 'Ts/32': 0.317, 'Ts/8': 0.
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w && cat > $TMPDIR/w/texts.py <<'E'
Q=" Question for the paper's authors, see the findings of kind methods_unavailable."
# claim: (cell, outcome, assumed, conclusion text)
R={
"fig6-likelihood-ratio-flat-baseline":("c040","reproduced",False,"Relative to the rise of its mean trace, the noise before onset over the 60 responses (b) is 0.026 for the likelihood ratio and 0.071 to 0.096 for the energy detectors; with the code's gains it is 0.044. Over all stimulus-free time (a) the likelihood ratio (0.20) is noisier than Ts/32 and Ts/8 (0.10 and 0.13), because it swings far below baseline after each stimulus. The criterion asks for one reading."),
"fig6b-likelihood-ratio-drops-at-offset":("c046","reproduced",False,"After offset the average likelihood ratio falls from 17 to -110, below its baseline of -17. The half fall takes 8.6 ms for the likelihood ratio and 10.8, 37.5 and 147 ms for Ts/32, Ts/8 and Ts/2, and the steepest slope gives the same order. The code's gains agree."),
"fig7a-model-detector-90-percent":("c049","reproduced",True,"With the gains of the paper's covariance model, the model based detector reaches 90% detection in file 15 with no false alarm among 998,873 stimulus-free samples, and with one (a PFA of 1.2E-6) after the first 10 stimuli. The outcome rests on two choices. With the gains of the authors' code, which drop a term of that model, the PFA is 0.0014 (1363 samples, all but 8 of them in one event at 126.4 s), 6 times lower than the best energy detector, and the claim would not be reproduced. Counting \"stimulus present\" from the first register, and not from the 60th as the code does, gives 3 false alarm samples, a PFA of 3.0E-6, and 9.8E-6 after the first 10 stimuli. The outcome is less sensitive to the fit: three of the five lower maxima of the likelihood, 9 to 331 below the best, also stay under 5E-6, and the two lowest, 347 and 376 below, do not (7.0E-6 and 1.2E-4). The authors' full pipeline gives 3.5E-5 (35 samples)."),
"fig7-energy-near-optimal-from-one-percent":("c055","partially_reproduced",True,"The two parts of the recording that can be scored give different answers, on either side of the limit of 0.044. At PFA 0.01 the model based detector is ahead of Ts/8 by 0.04399 over the whole recording, just inside the limit, and by 0.04415 after the first 10 stimuli, just outside it. From PFA 0.0101 upward both are inside. So the claim holds over nearly all of its range and is undecided at the edge. With the code's gains the largest difference is 0.033 (0.031 after the first 10 stimuli), and at the lower maxima of the fit it runs from 0.039 to 0.0444. The limit itself comes from a value read off Figure 7a, so differences of 0.0002 carry little weight."),
"fig8-outlier-saturates-model-detector":("c061","reproduced",False,"The pulse at 77.38 s in file 5 (50 SD) drives the log likelihood ratio to 2666, 14 times its maximum during any stimulus. At PFA 0.035 it holds the model based flag on for 410 ms, about one stimulus length, and the Ts/8 flag for 257 ms. At 0.0035 the durations are 399 and 203 ms. The ratio is large, not infinite. The energy statistic also exceeds its maximum during stimuli, by 12.7 times. The code's gains agree."),
"fig9a-energy-better-with-outliers":("c064","reproduced",False,"With the outliers in file 5, both Ts/32 and Ts/8 detect more than the model based detector from PFA 0.0014 to 0.0060 (0.0016 to 0.0039 after the first 10 stimuli), by up to 0.62 and 0.63 (0.64 for both after the first 10 stimuli). The code's gains give nearly the same range, and five other fits of higher likelihood agree."),
"energy-detector-less-affected-by-outliers":("c067","reproduced",True,"In file 5 the outliers cost the model based detector up to 0.94 of detection probability at equal PFA, and the energy detectors 0.32, 0.58 and 0.19. This holds with both sets of gains, both parts scored, and five other fits of higher likelihood (0.86 to 0.96 for the model based detector). It rests on reading the claim on file 5 (reading a), the recording whose curves the paper prints. The median over the 19 recordings with outliers (reading b) does not agree: 0.14 for the model against 0.05, 0.18 and 0.02, and the model based detector loses most in 10 of them. With the code's gains the median agrees (0.59 against at most 0.07, with the model based detector losing most in 11 of 16 recordings)."),
"fig9b-model-better-after-removal":("c071","not_reproduced",True,"The answer changes with the maximum of the likelihood that the fit reaches, and the fit of highest likelihood fails. Every fit of file 5 is listed above. The fit used elsewhere in this notebook, the best of twelve starts, passes: its model based detector is above all three energy detectors at every PFA up to 0.015, the range of Figure 9b, by at least 0.012. But restarts from it under five seeds each find a likelihood 119 to 222 higher. The highest of them is up to 0.22 below an energy detector (0.33 after the first 10 stimuli), three more also fail, by up to 0.65 (0.73), and one passes. Among the lower maxima, those 31, 35 and 137 below fail by up to 0.52 (0.61) and two others pass. The paper asks for the maximum of the likelihood, and the best one found does not give the claim. The reversals are at low PFA. With the code's gains, on the fit used elsewhere, the detector is above up to PFA 0.015; those gains were not run on the other fits."),
"fig9b-detection-at-low-false-alarm":("c074","not_reproduced",True,"At PFA 1.178E-4 the model based detector finds 0.596 (paper 0.955) and Ts/32 0.198 (paper 0.183) after the first 10 stimuli; over the whole recording they are 0.618 and 0.157. The model based value is outside the tolerance. It also depends on the fit: over all fits of file 5 with these gains it runs from 0 to 0.77, and no fit reaches the tolerance. The cause is what is left of two removed outliers: 2105 of the 2125 false alarm samples at 90% detection are in two stretches that begin 6 ms after the removed samples at 26.65 and 77.38 s. Setting 5 ms on each side of an outlier to zero as well, which the paper does not describe, gives 0.883 and 0.196, both within tolerance. The gains of the authors' code give 0.924 and 0.198 after the first 10 stimuli, also both within tolerance, so the outcome rests on the gains. The authors' full pipeline gives only 0.74 to 0.76, outside it."),
"outlier-removal-restores-roc":("c077","not_reproduced",True,"After removal the model based detector is above all three energy detectors at every PFA up to 0.015 in 9 of the 19 recordings with outliers (10 after the first 10 stimuli), against 8 (6) without removal. Over the whole recording, removal restores the order in files 5, 7 and 17, and spoils it in 12 and 18; file 5 depends on the fit, as shown for the claim on Figure 9b. In 8 of the 19 at least 60% of the false alarm samples at 90% detection begin within 20 ms after a removed outlier, so setting the outliers alone to zero is not sufficient with these gains. At the second maximum of each fit the count is one lower. With the code's gains, which are less sensitive to these remains, removal takes the count from 6 to 12 of 16; files 1, 9, 13 and 17 fail. The criterion asks for all of them, so the claim is not reproduced with either."),
"model-better-in-19-of-20":("c080","not_reproduced",True,"The highest count under any combination of readings is 11 of 20, after the first 10 stimuli, both over all PFA and up to 0.015, against 19 in the paper. Files 1, 4, 10, 11, 12, 13, 14, 18 and 20 fail. Over the whole recording the counts are 9 and 10. One of the 11 is file 5, which fails at the fit of highest likelihood found for it; without it the count is 10, and at the second maximum of each fit it is also at most 10. That is half of the recordings and not most of them, which a partial outcome would need. The reversals are at low PFA and are large, up to 0.75 (file 13). In files 4, 10, 11, 13, 14 and 20 at least 60% of the false alarms follow a removed outlier. With the code's gains 13 of 17 recordings count up to PFA 0.015, and at most 8 of 17 over all PFA."),
"gap-large-only-at-low-false-alarm":("c083","not_reproduced",True,"The lead over the best energy detector is larger at PFA 1.178E-4 than anywhere from 0.01 up in 10 of 20 recordings (12 after the first 10 stimuli); the claim needs 19, and its criterion defines no partial outcome. Some of what the paper describes is there: the median lead is 0.119 at 1.178E-4 (0.247 after the first 10 stimuli), 0.041 at 0.01 and 0.006 at 0.1, and over the whole recording no lead is above 0.07 at 0.1. But in 9 recordings an energy detector is ahead at 1.178E-4. At the second maximum of each fit the order holds in 8 of 17 (10 of 17). With the code's gains it holds in 16 of 17 recordings, all but file 1. That would reproduce the claim if it also held in files 10 to 12, which this variant leaves out, so the outcome rests on the gains."),
"recording-1-mixed-result":("c086","partially_reproduced",False,"In recording 1 the model based detector leads and then loses its lead, but the crossing is later than 0.5. Against Ts/2, the best energy detector, it is above from PFA 0.012 to 0.70 and below after that; scored after the first 10 stimuli the last crossing is at 0.69, with a stretch below between 0.04 and 0.10. Below 0.012 both detect little (0.002 and 0.016 at PFA 0.01). Against 2Ts the crossing is at 0.79 and against Ts/16 at 0.96. The code's gains put the last crossing with Ts/2 at 0.62 and 0.59. No reading puts it within 0.45 to 0.55."),
"recording-1-lower-performance":("c089","reproduced",False,"Recording 1 is below the median of the others for both detectors at both values of PFA. At 0.01 it is the lowest of the 20, with 0.002 (model) and 0.07 (energy) against medians of 0.98 and 0.93. At 1.178E-4 neither detector finds anything in it, against medians of 0.42 and 0.18; four other recordings share the zero for the model based detector (three after the first 10 stimuli). The code's gains agree."),
}
LABEL={"reproduced":"reproduced","partially_reproduced":"partially reproduced","not_reproduced":"not reproduced"}
C009='''## Fits and detectors

Every recording goes through two stages (`mua.stage1`, `mua.stage2`), in parallel. The runs are:

- `clean`: outliers removed at six SD taken over all stimuli (M2, reading a). `clean10`: six SD over the first 10 stimuli (reading b), where that selects other samples.
- `raw`: no removal anywhere, the fit included.
- `approx` and `approx_raw`: as `clean` and `raw`, with the Kalman gains of the authors' code. They leave out files 10 to 12, which hold much of the computation.
- `code`: the authors' own pipeline (their filters, durations, gains, and five SD of the steady response), on files 1, 5 and 15.
- `wide`, on files 5 and 15: also sets 5 ms on each side of an outlier to zero.
- `maximum 1`, `maximum 2` and so on: as `clean`, with the fits of lower maxima of the likelihood. The first of them is run on every recording but files 10 to 12, and all of them on files 5 and 15.
- `kernel`, on files 5 and 15: as `clean`, with fits made under another rounding of the arithmetic.
- `restart`, on file 5: as `clean`, with the best fit reached by 16 searches from randomly moved copies of the fit, under the seed of `fig9b-model-better-after-removal` and four more. `raw restart`: the same fits without outlier removal.

**The gains.** The criterion asks for Kalman filters "with the covariance of the fitted model", and the paper says that the model's parameters completely determine them (section 2.2.1). In that model one noise drives both the filter's state and the sample. The authors' code drops the covariance between the two (`MUA_parameter_estimation_carmen.m`, lines 511 to 536, printed below: the state noise `B_k` and the sample noise `D_k` enter apart). Where the Methods and the code disagree, the Methods come first, so the main runs keep that covariance, for every claim, and the code's gains are a variant shown beside them. The fit maximizes the likelihood of the full model in both, so in the variant the fit and the detector do not hold quite the same model.

**The register range and the onset prior.** The paper does not give them. M6 says to take such details from the cited article or from the code distributed with the data, so those of the authors' code are used, for every claim on the model based detector (`MUA_detector.m`, `MUA_real_data_detection_carmen_test_bench.m`, printed below).

**Assumption, the fit.** The paper asks for the maximum of the likelihood by a gradient search, and gives no bounds, starts or spectral settings. The likelihood has many local maxima, so each fit is searched from twelve fixed starts and the highest likelihood is kept. `mua.py` lists these choices. Which maximum a search ends in can turn on rounding, which differs between processors, so the arithmetic is pinned to one set of instructions (`mua.PINNED`). Pinning makes the result repeatable. It does not show that the highest maximum was found, and in file 5 it was not.'''
C012='''The least squares fit gives a response delay of 1.7 to 15.1 ms in every recording, so the stimulus times and the voltage share a clock.

**The fits are the best of twelve searches, not proven maxima.** All raised the likelihood. All but the fit of file 1 met the stopping rule, that two steps in a row gain less than 0.01; file 1 stopped at 200 steps while still gaining 0.56 per step. The rule only says that steps stopped gaining: in files 1, 2, 3, 4, 9, 15 and 20 the gradient at the end is still over 100. The searches of one file end in 3 to 10 different maxima, and in 10 of the 20 files only one start reached the best one. With another rounding of the arithmetic a single search can end more than 200 lower or higher, but the best of the twelve moves by 0.05 in file 5 and 2.4 in file 15.

Part of the reason is that a spare pair of poles can settle on a narrow line in the spectrum, as in files 7, 9 and 20. The first stage puts R0 at its lower bound in files 1, 5, 11, 15 and 16. After the second stage R0 is at that stage's lower bound of 0.01 in file 11 only. In 10 recordings the first 10 responses contain outliers, so for those the fit is repeated without outlier removal in the `raw` runs.'''
E
echo ok; grep -n "15 .*61\|minutes" $TMPDIR/w/dev.txt | head -3; awk '/^##### \[40/{p=1} /^##### \[43/{p=0} p' $TMPDIR/w/dev.txt | grep -c .; grep -A3 "gap first\|clean part b, best" $TMPDIR/w/dev.txt | head -3; sed -n '/later:/p' $TMPDIR/w/dev.txt | head -2
```

```
ok
77:120 detector passes, 0 minutes since the start
93:11          7.60        1.61   86.15   0.01   5.59      84.23    0.05    6.93      -726561.33         352.67   256/low/0.85             5         -273.82               1     46       0.00           2516.27        23.75       True       1          0.24             True
97:15          9.34        1.46  121.79   1.06  13.61     123.20    0.05   11.61      -713048.56        1130.09   256/low/0.85             6           -9.45               2    109       0.00           5179.83      4880.49       True       1          0.17            False
28
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/apply_nb.py <<'E'
import json,sys,os
sys.path.insert(0,os.environ["TMPDIR"]+"/w")
from texts import *
C012=C012.replace("file 1 stopped at 200 steps while still gaining 0.56 per step","file 1 stopped at 200 steps, the last of which gained 0.56")
P="entries/nossenson-2016/reproduce_nossenson_2016.ipynb"; nb=json.load(open(P)); C={c["id"]:c for c in nb["cells"]}
def put(i,t): C[i]["source"]=t.splitlines(True)
def rep(i,a,b):
    s="".join(C[i]["source"]); assert s.count(a)==1,(i,a,s.count(a)); put(i,s.replace(a,b))
for k,(cell,o,a,t) in R.items():
    assert "".join(C[cell]["source"]).startswith("**Result"),cell
    put(cell,f"**Result: {LABEL[o]}{', on an assumption' if a else ''}.** {t}")
put("c009",C009); put("c012",C012)
rep("c000","No step draws random numbers, so there are no seeds.","The only step that draws random numbers is the check of the fit of file 5 by restarts, which takes the seed of `fig9b-model-better-after-removal`, `zlib.crc32(b\"nossenson-2016/fig9b-model-better-after-removal\")`, and that seed plus 1000, 2000, 3000 and 4000.")
s="".join(C["c090"]["source"])
def rs(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
rs("16 claims are reproduced, 6 partially and 3 are not.","15 claims are reproduced, 4 partially and 6 are not.")
rs("(`fig9b-model-better-after-removal`) | Reproduced |","(`fig9b-model-better-after-removal`) | Not reproduced |")
rs("(`model-better-in-19-of-20`) | Partially reproduced |","(`model-better-in-19-of-20`) | Not reproduced |")
rs("(`gap-large-only-at-low-false-alarm`) | Partially reproduced |","(`gap-large-only-at-low-false-alarm`) | Not reproduced |")
rs("In the recordings with outliers its advantage there depends on the detector's Kalman gains.","In the recordings with outliers its advantage there depends on the detector's Kalman gains and, in file 5, on which maximum of the likelihood the fit reaches.")
a=s.index("| Claim | Gains of the paper's model (used)"); b=s.index("The code's gains come closer")
s=s[:a]+'''| Claim | Gains of the paper's model (used) | Gains of the authors' code |
|---|---|---|
| `fig7a-model-detector-90-percent` | PFA 0 (1.2E-6 after the first 10 stimuli), reproduced | PFA 0.0014, would not be |
| `fig7-energy-near-optimal-from-one-percent` | 0.04399 and 0.04415 against a limit of 0.044, partially | 0.033, would be reproduced |
| `fig9b-model-better-after-removal` | holds at the fit used, fails at the highest likelihood found, not reproduced | holds up to PFA 0.015 at the fit used, not run at the others |
| `fig9b-detection-at-low-false-alarm` | 0.596 and 0.198, not reproduced | 0.924 and 0.198, would be reproduced |
| `outlier-removal-restores-roc` | 9 of 19, or 10 after the first 10 stimuli, not reproduced | 12 of 16, also short of all |
| `model-better-in-19-of-20` | at most 11 of 20, not reproduced | at most 13 of 17, also short of 19 of 20 |
| `gap-large-only-at-low-false-alarm` | 10 or 12 of 20, not reproduced | 16 of 17, would be reproduced if files 10 to 12 agree |

'''+s[b:]
rs("The code's gains come closer to the paper in file 5 and across recordings, and the paper's own model in file 15. Neither set reproduces all of the claims.","The code's gains come closer to the paper in file 5 and across recordings, and the paper's own model in file 15. Neither set reproduces all of the claims.\n\n**How the outcomes depend on the fit.** The likelihood has many local maxima, and the highest was not shown to be found. In file 5 restarts reach fits 119 to 222 higher than the best of twelve searches, and these fits disagree about the claims of Figure 9b. The claims on Figures 8 and 9a were not sensitive to this where it was tested. In the counts over recordings, the second maximum of each fit gives counts lower by at most two.")
rs("- The register range and the onset prior of the model based detector come from the authors' code, as the paper does not give them (assumption).","- The register range and the onset prior of the model based detector come from the authors' code, as the paper does not give them and M6 points there.")
rs("- The maximum likelihood search is Fisher scoring from two starts, and the fit with the highest likelihood is kept. The bounds, spectral settings and starts are this notebook's own (assumptions, listed in `mua.py`). In file 5 they matter: the fit from the other start gives a worse detector.","- The maximum likelihood search is Fisher scoring from twelve starts, and the fit with the highest likelihood is kept. The bounds, spectral settings and starts are this notebook's own (assumptions, listed in `mua.py`).")
put("c090",s)
json.dump(nb,open(P,"w"),indent=1,ensure_ascii=False); open(P,"a").write("\n")
p="entries/nossenson-2016/README.md"; s=open(p).read()
rs("| After removal, model detector better at every PFA | Reproduced (assumption) |","| After removal, model detector better at every PFA | Not reproduced (assumption) |")
rs("| Model detector better in 19 of 20 recordings | Partially reproduced (assumption) |","| Model detector better in 19 of 20 recordings | Not reproduced (assumption) |")
rs("| The gap is large only at very low PFA | Partially reproduced (assumption) |","| The gap is large only at very low PFA | Not reproduced (assumption) |")
a=s.index("(assumption) marks an outcome"); b=s.index("Checks made on the data")
s=s[:a]+'''(assumption) marks an outcome that rests on a choice the paper leaves open, or on one where the
paper and the authors' code differ. Two matter most.

- **The Kalman gains of the model based detector.** The analysis uses the gains of the paper's
  covariance model, for every claim. The authors' code, distributed with the data, drops one term of
  that model. With the code's gains, file 15 would not reach 90% detection at the paper's false alarm
  probability, while two other claims would be reproduced: 95.5% against 18.27% in file 5, and Ts/8
  close to the model detector. The gap at very low PFA would be too, if files 10 to 12, left out of
  that variant, agree with the rest.
- **The fit of the model.** The paper asks for the maximum of a likelihood that has many local maxima.
  Each fit is the best of twelve searches and is not shown to be the highest. In file 5 the claim that
  the model detector is better at every PFA holds at that fit and fails at the highest likelihood
  found, so it is not reproduced.

The notebook shows both. The record, with the reasons and every difference from the paper, is
[`attempts/nossenson-2016-01.yaml`](../../attempts/nossenson-2016-01.yaml).

'''+s[b:]
rs("the analysis. It takes about 47 minutes on four cores, nearly all of it\n  in the model based detector.","the analysis. It takes about 50 minutes on four cores, nearly all of it in\n  the fits and the model based detector. The arithmetic is pinned (`mua.PINNED`), because the end\n  point of a fit can turn on rounding, which differs between processors.")
open(p,"w").write(s)
p="entries/nossenson-2016/entry.yaml"; s=open(p).read(); rs("runtime_minutes: 47","runtime_minutes: 50"); open(p,"w").write(s)
E
python3 $TMPDIR/w/apply_nb.py && grep -nE "—|\brather\b" entries/nossenson-2016/*.{py,md,yaml,ipynb}; python tools/entry.py check entries/nossenson-2016 2>&1 | tail -15; grep -n "Differences\|other start\|two starts" entries/nossenson-2016/reproduce_nossenson_2016.ipynb; date -u
```

```
0 error(s)
1667:    "**Differences from the paper's method**\n",
Fri Dec 25 07:48:41 UTC 2026
```

**Agent**

Before the run, I'm fixing two sentences that say slightly more than the outputs do. Then I'll start the full clean run and write the attempt record alongside it.

**Agent calls Bash**

```bash
python3 - <<'E'
p="entries/nossenson-2016/reproduce_nossenson_2016.ipynb"; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
rep("The claims on Figures 8 and 9a were not sensitive to this where it was tested. In the counts over recordings, the second maximum of each fit gives counts lower by at most two.","The claim on Figure 9a and the one on the effect of outliers hold with all of them; the claim on Figure 8 was not run with them. The counts over recordings change by at most two when the second maximum of each fit is used.")
open(p,"w").write(s)
p="entries/nossenson-2016/README.md"; s=open(p).read()
rep("  close to the model detector. The gap at very low PFA would be too,","  close to the model detector. In file 5 the model detector would also be better up to PFA 0.015 at the\n  one fit tried. The gap at very low PFA would be reproduced too,")
open(p,"w").write(s)
E
sed -n 44,72p entries/nossenson-2016/README.md; free -g | sed -n 2p; date -u
(time python tools/entry.py all entries/nossenson-2016) > $TMPDIR/w/run.log 2>&1; tail -20 $TMPDIR/w/run.log; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/record.py <<'E'
import yaml,sys,os,re
sys.path.insert(0,os.environ["TMPDIR"]+"/w")
from texts import *
P="attempts/nossenson-2016-01.yaml"; raw=open(P).read(); rec=yaml.safe_load(raw)
O={o["claim"]:o for o in rec["outcomes"]}
flat=lambda t: re.sub(r": ",", ",t)
for k,(cell,out,a,t) in R.items():
    o=O[k]; q=Q if "Question for the paper" in o["notes"] else ""
    o["outcome"]=out; o["notes"]=flat(t).replace("listed above","listed in the notebook")+q
O["fig9b-detection-at-low-false-alarm"]["measured"]=[0.5962,0.1975]
O["model-better-in-19-of-20"]["measured"]=11
O["recording-1-mixed-result"]["measured"]=0.696
O["fig7a-model-detector-90-percent"]["measured"]=0.0
fb=O["fig9b-model-better-after-removal"]
fb["seed_sensitive"]=True
fb["notes"]=fb["notes"].replace(Q," Least lead over the energy detectors up to PFA 0.015 with the best fit of each seed, over the whole recording, is 0.012, -0.225, -0.654, -0.559 and -0.313, for the claim's seed and that seed plus 1000 to 4000. The outcome is not taken from one seed but from the fit of highest likelihood over all of them, the one of the seed plus 1000."+Q)
O["fig9b-detection-at-low-false-alarm"]["notes"]=O["fig9b-detection-at-low-false-alarm"]["notes"].replace(Q," With the best fits of the five restart seeds the detection after the first 10 stimuli is 0.355, 0.077, 0, 0 and 0.009, so the outcome is the same under all of them."+Q)
FIT="ASSUMPTION, the bounds, spectral settings and starts of the fit are this attempt's own, listed in mua.py. The likelihood has many local maxima, so each fit is searched from twelve starts and the highest likelihood is kept, as section 2.2.1 asks for the maximum. The highest maximum is not shown to be found."
REG="The detector's register range and onset prior are not in the paper; those of the authors' code are used, as M6 directs (MUA_detector.m, MUA_real_data_detection_carmen_test_bench.m)."
for o in rec["outcomes"]:
    d=[]
    for x in o.get("deviations") or []:
        if x.startswith("ASSUMPTION, the bounds, spectral settings"): x=FIT
        elif x.startswith("ASSUMPTION, the detector's register range"): x=REG
        elif x.startswith("The detector's register range and onset prior are taken"):
            x=REG+(" The gains of the paper's covariance model and those of the authors' code give this outcome." if o["claim"]!="fig9b-model-better-after-removal" else "")
        d.append(x)
    if d: o["deviations"]=d
fb["deviations"].insert(0,O["fig7a-model-detector-90-percent"]["deviations"][0])
fb["deviations"].append("The fit of file 5 is also searched again from randomly moved copies of itself, 16 times under each of five seeds. The paper does not describe this; it asks for the maximum and gives no way to find it.")
F=rec["findings"]
F[1]["severity"]="minor"
F[6]["statement"]="Question for the authors. Which Kalman gains did the detector behind the figures use? The distributed MUA_parameter_estimation_carmen.m drops the covariance between the noise of the state and of the sample, which the paper's covariance model has. With the full gains file 15 reaches 90% detection with no false alarm, as the paper says (PFA below 5E-6), but file 5 detects 0.60 at PFA 1.178E-4, where the paper reports 95.5%. With the code's gains file 5 gives 0.92, and file 15 needs a PFA of 0.0014. The full gains were used, and the register range and prior were taken from the code."
F[7]["statement"]=F[7]["statement"].replace("over all PFA the claim fig9b-model-better-after-removal holds for one of the two parts scored.","at the best of twelve fits the claim fig9b-model-better-after-removal holds over that range, and over all PFA for only one of the two parts scored.")
assert "best of twelve" in F[7]["statement"]
assert "begin 6 ms after" in F[15]["statement"] and "0.883" in F[15]["statement"]
F.append(dict(kind="methods_unavailable",about="paper",statement="Question for the authors. How was the gradient search for the maximum likelihood started and stopped, and what were the fitted parameters? The likelihood has many local maxima, and the detector depends on which one is reached. In file 5, fits whose log likelihoods differ by 31 (of about 515,000) detect 0.60 and 0 of the stimulus time at PFA 1.178E-4, and fits up to 222 higher than the best of twelve searches detect between 0 and 0.36, where the paper reports 95.5%. The parameters behind Figures 7 and 9 would settle it."))
# round 1: restore the dropped text, correct superseded numbers
V1={r["claim"]:r for r in rec["verifications"][0]["results"]}
def fix(c,f,*prs):
    s=" ".join(V1[c][f].split())
    for a,b in prs:
        assert s.count(a)==1,(c,a,s); s=s.replace(a,b)
    V1[c][f]=s
fix("fig7a-model-detector-90-percent","reason",("which drops a covariance term. Neither choice reproduces all of them. Picking","which drops a covariance term. Exact gains reproduce fig7a-model but break both fig9b claims and the gap claim. Neither choice reproduces all of them. I scored every claim on the code's gains. Picking"))
fix("fig7a-model-detector-90-percent","response",("Fisher scoring from two starts without the cap of 150 iterations, converges in all 65 fits; the notebook prints","Fisher scoring without the cap of 150 iterations, was still sensitive to rounding, as round 2 found, and was widened again there. The notebook prints"),("and a fit from other choices is run on files 5 and 15","and fits of other maxima are run on files 5 and 15"))
fix("fig6-likelihood-ratio-flat-baseline","response",("is now 0.025, and 0.050 with","is now 0.026, and 0.044 with"))
fix("fig6b-likelihood-ratio-drops-at-offset","response",("-111","-110"))
fix("fig7-energy-near-optimal-from-one-percent","response",("With the exact gains and the converged fit the difference at PFA 0.01 is 0.0441 (0.0443 after the first 10 stimuli), just over the limit of 0.044, and within it from 0.0101 upward. The code's gains (0.031) and the fit from the other start (0.043) would reproduce it.","With the exact gains and the new fit the difference at PFA 0.01 is on the limit of 0.044, at 0.0440 over the whole recording and 0.0442 after the first 10 stimuli, and within it from 0.0101 upward. The code's gains (0.033) would reproduce it."))
V1["fig9b-model-better-after-removal"]["response"]="Changed to reproduced in round 1, as the verifier has it, on the range of PFA 0 to 0.015. The attempt had judged the claim over all PFA. The paper's sentence begins \"The figure shows that\", and Figure 9b ends at PFA 0.015, so that range is the assumed reading. Round 2 found that the text rested on a fit the outputs did not show, and the outcome was changed again there."
fix("fig9b-detection-at-low-false-alarm","response",("The best fit gives 0.596, though a converged fit from the other start, with a lower likelihood, also gives 0.","The best of twelve fits gives 0.596, though other maxima of the likelihood also give 0."))
fix("outlier-removal-restores-roc","response",("With the exact gains and converged fits 9 of 19 recordings pass after removal and 8 without it, and in 9 of the 19 most false alarms","With the exact gains and the new fits 9 of 19 recordings pass after removal and 8 without it, and in 8 of the 19 most false alarms"),("With the code's gains 11 of 16 pass.","With the code's gains 12 of 16 pass."),("File 20's fit now converges, with a gain of 5977 in log likelihood; the file still fails.","File 20's search no longer stops at its first step; the file still fails."))
fix("model-better-in-19-of-20","response",("No change of outcome. With the exact gains and converged fits the best count is 11 of 20.","No change of outcome in round 1; round 2 changed it. With the exact gains the best count is 11 of 20."))
fix("gap-large-only-at-low-false-alarm","response",("The outcome stays partially reproduced, for another reason, and the disagreement is recorded. With the exact gains, now the main analysis, the claim's order holds in 10 of 20 recordings under both parts scored.","In round 1 the outcome stayed partially reproduced, for another reason, and the disagreement was recorded; round 2 changed it. With the exact gains, now the main analysis, the claim's order holds in 10 of 20 recordings, and 12 after the first 10 stimuli."))
fix("recording-1-mixed-result","response",("With the converged fit the crossing with Ts/2 is at 0.63, or 0.58 after the first 10 stimuli, closer to the paper's 0.5 and still outside the tolerance.","With the new fit the last crossing with Ts/2 is at 0.70, or 0.69 after the first 10 stimuli, still outside the tolerance."))
fix("recording-1-lower-performance","response",("two other recordings now share","four other recordings now share"))
# round 2
rep=open("transcripts/nossenson-2016/verifier-2-report.md").read()
rows=re.findall(r"^\| \**([a-z0-9-]+)\** \| ([^|]+) \| ([^|]+) \| (.+) \|$",rep,re.M)
assert len(rows)==25,len(rows)
NEWFIT="No change of outcome. The fits were redone from twelve starts with the arithmetic pinned (see fig9b-model-better-after-removal)."
RESP={
"fig4-gaussian-shape":"No change.",
"fig6-likelihood-ratio-flat-baseline":NEWFIT+" The text had 0.050 for the code's gains where the output printed 0.047. The values are now 0.026, and 0.044 with the code's gains. The register range and prior are now labelled the same way for every claim, as details M6 takes from the code.",
"fig6b-shapes-after-onset":NEWFIT+" The numbers are the same.",
"fig6b-likelihood-ratio-drops-at-offset":NEWFIT+" The lowest value is now -110.",
"fig7a-model-detector-90-percent":NEWFIT+" The numbers the report found wrong (code's gains, register variant, authors' pipeline) are corrected to the new outputs. There is now one false alarm sample after the first 10 stimuli, a PFA of 1.2E-6, still under 5E-6. The two lowest of the six maxima found would fail, and the notes say so. The round-1 reason is restored in full.",
"fig7-energy-near-optimal-from-one-percent":NEWFIT+" The difference at PFA 0.01 is now 0.04399 over the whole recording, inside the limit, and 0.04415 after the first 10 stimuli, outside it. The two parts disagree by less than the limit can resolve, so the verified outcome is kept and no change is proposed. The notes say that the limit is a value read off Figure 7a.",
"fig8-outlier-saturates-model-detector":NEWFIT+" The outputs now print the 2666, 410 ms and 399 ms that the text gave.",
"fig9a-energy-better-with-outliers":NEWFIT+" The largest leads are given for both parts scored. Added, the same test with five fits of higher likelihood, which agree.",
"energy-detector-less-affected-by-outliers":NEWFIT+" The numbers are corrected to the new outputs. Added, the same test with five fits of higher likelihood, which agree for file 5.",
"fig9b-model-better-after-removal":"Changed to not reproduced. The cause the report suspected is right. The text came from one run and the outputs from another, and the search ended in different maxima because rounding differs between processors; with the arithmetic held to AVX2 the old search gives the report's fit for file 5, and with other kernels the one of the text. Every fit is now the best of twelve starts and the arithmetic is pinned, so a run repeats exactly on the same machine. No run on a second machine was made. At that fit the claim holds up to PFA 0.015 in both parts, unlike in the outputs the verifier read. But restarts, added to the notebook, find fits of file 5 that are 119 to 222 higher in log likelihood, and four of the five, the highest among them, reverse the order. The paper asks for the maximum of the likelihood, so the verifier's outcome stands and no change is proposed. A table lists every fit of file 5 with its result.",
"fig9b-detection-at-low-false-alarm":NEWFIT+" The model based detector finds 0.596 at the fit now used, where the reviewed outputs had 0; over all fits it runs from 0 to 0.77, none within tolerance. The notes now give the 0.74 to 0.76 of the authors' full pipeline. The measured value now matches the output.",
"outlier-removal-restores-roc":NEWFIT+" The counts are now 9 (a) and 10 (b) of 19, and the notes name the files. Added, the counts at the second maximum of each fit, which are one lower.",
"model-better-in-19-of-20":"Changed to not reproduced. The best count in the new outputs is 11 of 20, one more than the verifier read. The extra recording is file 5, which fails at the highest likelihood found for it. Without it the count is 10, which is not most, as the report says. At the second maximum of each fit the best count is also 10.",
"gap-large-only-at-low-false-alarm":"Changed to not reproduced. The criterion defines no partial outcome, and the order holds in 10 (a) or 12 (b) of 20 recordings where 19 are needed. The median lead at 1.178E-4 in the new outputs is 0.119 and 0.247, so the median no longer speaks against the claim, but in 9 recordings an energy detector is ahead there. The limit of the note on the lead at 0.1 to the whole recording is added. The variant with the code's gains still leaves out files 10 to 12, for computing time.",
"recording-1-mixed-result":NEWFIT+" The last crossing with Ts/2 is now at 0.70 (a) and 0.69 (b), still outside the tolerance.",
"recording-1-lower-performance":NEWFIT+" The median is corrected to 0.42, and four other recordings share the zero.",
}
MAP={"yes":True}
res=[]
for c,stated,ag,why in rows:
    agrees=ag.startswith("yes"); why=why.strip()
    out={"reproduced":"reproduced","partial":"partially_reproduced","not reproduced":"not_reproduced"}[stated.split(",")[0].strip()] if agrees else "not_reproduced"
    res.append(dict(claim=c,agrees=agrees,outcome=out,reason=why.replace("`",""),response=RESP.get(c,"No change.")))
rec["verifications"].append(dict(date="2026-12-25",kind="agent",by=rec["verifications"][0]["by"],
 reviewed="The full executed notebook of the first revision with its conclusions and summary, the README and this record. The verifier checked every sentence of the conclusions against the outputs and found that the two came from different runs. Its report is transcripts/nossenson-2016/verifier-2-report.md. The fits and the detector passes were run again after this round, so the numbers in the reasons are those of the notebook it read. In that notebook the fits of files 2, 6, 8 and 19 had a log likelihood 138, 4, 235 and 214 higher than now, and those of the other files the same or a lower one.",
 results=res,
 findings=[dict(finding=2,agrees=False,severity="minor",reason="I would rate finding 2 (missing electrode channels) minor. It is evident from the files, and the paper's analysis uses one channel per recording.",response="The finding was rated major, not critical. Its severity is changed to minor.")]))
class D(yaml.SafeDumper): pass
D.ignore_aliases=lambda *a:True
s=yaml.dump(rec,Dumper=D,sort_keys=False,allow_unicode=True,width=110)
open(P,"w").write(s)
E
cp attempts/nossenson-2016-01.yaml $TMPDIR/w/rec_before.yaml; python3 $TMPDIR/w/record.py && git diff --stat attempts; python3 - <<'E'
import yaml,collections
r=yaml.safe_load(open("attempts/nossenson-2016-01.yaml")); print(collections.Counter(o["outcome"] for o in r["outcomes"]),sum(bool(o.get("assumed")) for o in r["outcomes"]),len(r["findings"]),[ (x["claim"],x["outcome"]) for x in r["verifications"][1]["results"] if not x["agrees"]])
E
grep -nE "—|\brather\b" attempts/nossenson-2016-01.yaml
```

```
covariance model, for every claim. The authors' code, distributed with the data, drops one term of
  that model. With the code's gains, file 15 would not reach 90% detection at the paper's false alarm
  probability, while two other claims would be reproduced: 95.5% against 18.27% in file 5, and Ts/8
  close to the model detector. In file 5 the model detector would also be better up to PFA 0.015 at the
  one fit tried. The gap at very low PFA would be reproduced too, if files 10 to 12, left out of
  that variant, agree with the rest.
- **The fit of the model.** The paper asks for the maximum of a likelihood that has many local maxima.
  Each fit is the best of twelve searches and is not shown to be the highest. In file 5 the claim that
  the model detector is better at every PFA holds at that fit and fails at the highest likelihood
  found, so it is not reproduced.

The notebook shows both. The record, with the reasons and every difference from the paper, is
[`attempts/nossenson-2016-01.yaml`](../../attempts/nossenson-2016-01.yaml).

Checks made on the data, and what they showed:

- In files 1 to 9 the stimulus times are in channel 9, titled `CS`, not in channel 2 as
  documented. In files 1 to 6 channel 2 is an electrode channel.
- Files 7 to 12 hold one electrode channel and files 13 and 14 hold three, where the documentation
  gives four.
[... 19 more lines not kept]
```

```
Exit code 1
 attempts/nossenson-2016-01.yaml | 995 ++++++++++++++++++++++++----------------
 1 file changed, 606 insertions(+), 389 deletions(-)
Counter({'reproduced': 15, 'not_reproduced': 6, 'partially_reproduced': 4}) 10 17 [('fig9b-model-better-after-removal', 'not_reproduced'), ('model-better-in-19-of-20', 'not_reproduced'), ('gap-large-only-at-low-false-alarm', 'not_reproduced')]
```

**Agent**

The clean run passed in 50 minutes. Now I'll check that its outputs match the numbers I wrote from.

**Agent calls Bash**

```bash
python3 - <<'E'
import json,os,re
W=os.environ["TMPDIR"]+"/w/"
ex=json.load(open("executed/nossenson-2016/reproduce_nossenson_2016.ipynb")); src=json.load(open("entries/nossenson-2016/reproduce_nossenson_2016.ipynb"))
dev=open(W+"dev.txt").read(); blocks={int(m[1]):m[2] for m in re.finditer(r"##### \[(\d+)\] \S+ ?(?:SAME AS OLD)?\n(.*?)(?=##### |\Z)",dev,re.S)}
old=json.load(open(W+"old_exec.ipynb"))
out=lambda nb,i:"".join("".join(o.get("text","")) for o in nb["cells"][i].get("outputs",[]) if o.get("name")=="stdout")
for i in blocks:
    a=out(ex,i).rstrip().splitlines(); b=(blocks[i].rstrip() or out(old,i).rstrip()).splitlines()
    d=[(x,y) for x,y in zip(a,b) if x.rstrip()!=y.rstrip()]
    if d or len(a)!=len(b): print(i,len(a),len(b),d[:3])
print([o for i in range(len(ex["cells"])) for o in ex["cells"][i].get("outputs",[]) if o.get("output_type")=="error" or o.get("name")=="stderr"][:3])
print(out(ex,89)[-80:],"same text:",["".join(c["source"]) for c in ex["cells"]]==["".join(c["source"]) for c in src["cells"]])
print(out(ex,3).splitlines()[:3])
E
python3 - <<'E'
P="attempts/nossenson-2016-01.yaml"
import yaml,re
r=yaml.safe_load(open(P)); v=r["verifications"][1]
v["findings"][0]["reason"]="I would rate finding 2 (missing electrode channels) minor: it is evident from the files, and the paper's analysis uses one channel per recording."
assert "same or a lower one" in v["reviewed"]
v["reviewed"]=v["reviewed"].replace("the same or a lower one","one lower than now, or the same to within 1")
class D(yaml.SafeDumper): pass
D.ignore_aliases=lambda *a:True
open(P,"w").write(yaml.dump(r,Dumper=D,sort_keys=False,allow_unicode=True,width=110))
b=yaml.safe_load(open(__import__('os').environ["TMPDIR"]+"/w/rec_before.yaml"))
for o,q in zip(r["outcomes"],b["outcomes"]): 
    if o["claim"] in ("fig4-gaussian-shape","outliers-in-13-of-20-files"): assert o==q
# reasons verbatim
t=open("transcripts/nossenson-2016/verifier-2-report.md").read().replace("`","")
print([x["claim"] for x in v["results"] if x["reason"] not in t])
o={x["claim"]:x for x in r["outcomes"]}; print(yaml.dump(o["fig9b-model-better-after-removal"],width=110,sort_keys=False))
E
python tools/entry.py check entries/nossenson-2016; git status --short; date -u; git diff attempts | head -60
```

```
11 2 2 [('120 detector passes, 50 minutes since the start', '120 detector passes, 0 minutes since the start')]
89 10 10 [('The notebook took 50 minutes up to here.', 'The notebook took 0 minutes up to here.')]
[]
ding 1 {'model': 1, 'best energy': 1}

The notebook took 50 minutes up to here.
 same text: True
['      md5 as listed  electrode channels  stimulus channel  used    kHz  minutes  stimuli  ISI mean s  ISI min  ISI max  offset    SD    min    max  power % < 250 Hz  power % > 3500 Hz  Ts Table 1  Ts code', 'file                                                                                                                                                                                                        ', '1              True                   4                 9     1  14.29      2.3       56      2.4500    2.450    2.450     132   282 -13591  16581            2.2458             2.0996       0.405    0.395']
[]
claim: fig9b-model-better-after-removal
outcome: not_reproduced
notebook: reproduce_nossenson_2016.ipynb
output: claim:fig9b-model-better-after-removal
notes: The answer changes with the maximum of the likelihood that the fit reaches, and the fit of highest likelihood
  fails. Every fit of file 5 is listed in the notebook. The fit used elsewhere in this notebook, the best of twelve
  starts, passes, its model based detector is above all three energy detectors at every PFA up to 0.015, the range
  of Figure 9b, by at least 0.012. But restarts from it under five seeds each find a likelihood 119 to 222 higher.
  The highest of them is up to 0.22 below an energy detector (0.33 after the first 10 stimuli), three more also
  fail, by up to 0.65 (0.73), and one passes. Among the lower maxima, those 31, 35 and 137 below fail by up to 0.52
  (0.61) and two others pass. The paper asks for the maximum of the likelihood, and the best one found does not
[... 106 more lines not kept]
```

**Agent**

Every printed number in the clean run equals the one I wrote from. Last tidy-up: restore the record's original line width so the diff stays small, fix two phrases, and see what `scripts` is.

**Agent calls Bash**

```bash
ls -la scripts .bashrc 2>&1 | head; python3 - <<'E'
import yaml,difflib,os
P="attempts/nossenson-2016-01.yaml"; old=open(os.environ["TMPDIR"]+"/w/rec_before.yaml").read(); s=open(P).read(); r=yaml.safe_load(s)
class D(yaml.SafeDumper): pass
D.ignore_aliases=lambda *a:True
o=yaml.safe_load(old)
w=[w for w in range(90,125) if yaml.dump(o,Dumper=D,sort_keys=False,allow_unicode=True,width=w)==old]; print("width",w)
f={x["claim"]:x for x in r["outcomes"]}["fig9b-model-better-after-removal"]
for a,b in (("The fit used elsewhere in this notebook, the best of twelve starts, passes, its model based detector is","The fit used elsewhere in the notebook, the best of twelve starts, passes. Its model based detector is"),):
    assert a in f["notes"]; f["notes"]=f["notes"].replace(a,b)
open(P,"w").write(yaml.dump(r,Dumper=D,sort_keys=False,allow_unicode=True,width=w[0] if w else 105))
E
git diff --stat; python tools/entry.py check entries/nossenson-2016; python tools/entry.py run entries/nossenson-2016 | tail -3; git diff claims questions | wc -l; date -u
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 25 06:01 .bashrc
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 25 06:01 scripts
width [105]
 attempts/nossenson-2016-01.yaml                    | 540 +++++++++++++++------
 entries/nossenson-2016/README.md                   |  34 +-
 entries/nossenson-2016/entry.yaml                  |   2 +-
 entries/nossenson-2016/mua.py                      | 182 +++++--
 .../nossenson-2016/reproduce_nossenson_2016.ipynb  | 145 ++++--
 tools/api_schemas/common.schema.json               |   6 +-
 tools/build_site.py                                | 151 +++---
 tools/site_assets/app.css                          |   9 +-
 8 files changed, 717 insertions(+), 352 deletions(-)
0 error(s)
pass  reproduce_nossenson_2016.ipynb  (3022 s, reused)
reused the executed copies of 2026-12-25 08:39 UTC: nothing the run reads has changed since (hash 996ecc208bee). Nothing was executed and no environment was built; --fresh runs it again.
0
Fri Dec 25 08:39:59 UTC 2026
```

**Agent**

The round-2 revision of `nossenson-2016-01` is finished: 15 claims are now reproduced, 4 partially and 6 not, with none blocked. Before, it was 16, 6 and 3. The clean run passed in 50 minutes, the entry check gives 0 errors, and the conclusions were written from numbers identical to that run's output. Nothing is committed.

## What was wrong
The verifier was right that the text and the outputs came from different runs. The likelihood has many local maxima, and which one a search reached depended on rounding, which differs between processors.
- **Fits:** each main fit is now the best of twelve starts instead of two.
- **Repeatability:** the arithmetic is pinned to one instruction set. The main fits repeated exactly here, but I could not test a second machine.

## Outcomes that changed
All three were the verifier's disagreements, and I adopted its outcome each time.

| Claim | Before | Now | Why |
|---|---|---|---|
| `fig9b-model-better-after-removal` | reproduced | not reproduced | It holds at the best of the twelve fits. Added restarts found fits 119 to 222 higher in log likelihood, and four of the five, including the highest, reverse it. |
| `model-better-in-19-of-20` | partially | not reproduced | The best count is 11 of 20, and 10 without file 5, which fails at its highest-likelihood fit. |
| `gap-large-only-at-low-false-alarm` | partially | not reproduced | It holds in 10 or 12 of 20 recordings where 19 are needed, and the criterion has no partial outcome. |

The other 22 outcomes stand, and I proposed no changes, so no third round is needed. `fig7-energy-near-optimal-from-one-percent` stays partially reproduced: it is now just inside the limit over the whole recording (0.04399 against 0.044) and just outside after the first 10 stimuli (0.04415).

## Added or corrected
- **New output:** a table of every file 5 fit with its result, counts at each recording's second-best fit, and the authors' code lines behind finding 12.
- **Text:** conclusions, summary, README, notes and measured values now match the outputs. The dropped round-1 sentences are restored, and round-1 responses with outdated numbers are corrected.
- **Findings:** finding 2 is now `minor`, as the verifier suggested. A new finding 17 asks the authors how they ran the likelihood search and what parameters they got.

## Not done
- **Highest maximum not proven:** in files 2, 6, 8 and 19 the run the verifier read had reached fits 4 to 235 higher than now. The record says so. File 1's search also stopped at its step limit.
- **Code's gains on files 10 to 12:** still left out to stay under 60 minutes, so what those gains would give for the gap claim remains conditional.
- **Reader questions:** none added, because the verifier found no misreading that changes an outcome.

## End of run

61 turns, 153 minutes, $5.73 at API prices, result: success.
