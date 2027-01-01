# poppenk-2017 · author-revise-1 · run 52932336082

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/poppenk-2017/verifier-1-report.md; ls -laR entries/poppenk-2017 | head -80; ls paper questions transcripts/poppenk-2017; wc docs/protocol.md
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
Thu Dec 31 08:42:48 UTC 2026
# Verifier report, round 1: Poppenk & Norman (2017), ds002311 v1.1.0

I counted 31 claims in the claims file. The notebook tests 20 and treats 11 as blocked. `docs/protocol.md` and `docs/archives/` were not in my directory, so I worked from your brief and the claims file.

## A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| staircase-dot-velocity | blocked (data_missing) | Phase 1 is not in the archive, and no velocity is stored. |
| trials-to-criterion | blocked (data_missing) | Phase 2 is not in the archive. |
| fig2a-localizer-accuracy-at-goal | reproduced | BSR 0.83, range 0.75 to 1.00, both equal to the paper [25]. |
| fig2b-phase5-accuracy-at-goal | reproduced | The main reading (pooled, no response = wrong) gives BSR 1.64. The two variants that leave out no-response trials are significant (2.27 and 2.11) [27]. |
| fig2a-localizer-one-target-more-accurate | reproduced | BSR 3.25; the target is 3.31 ± 0.331 [29]. |
| fig2b-phase5-one-target-more-accurate | reproduced | BSR 6.35 when the 5-target cue and lure accuracies are averaged as two conditions. The four readings that pool trials or use cues only give 7.05 to 8.45, which would be partial [31]. See B1. |
| phase5-one-target-faster | partially_reproduced | Only "all answered, cues only" passes 1.96 (−1.98). It is outside −2.41 ± 0.241 [33]. See B2. |
| localizer-rt-load-no-difference | reproduced | BSR −1.48 [35]. |
| fig2-cue-lure-accuracy-no-difference | reproduced | BSR −0.29, 1.27 and −0.30, almost identical to the paper [37]. |
| cue-lure-rt-no-difference | reproduced | BSR 0.41, 0.67 and −0.38 [39]. |
| classifier-above-chance | partially_reproduced | Accuracy is about 0.65 per volume and BSR about 7, under every reading. This is above chance but higher than 0.58 ± 0.045 and 3.18 ± 0.318. Shuffled labels give 0.485, against the paper's chance level of 0.5 [42]. |
[... 500 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; ls attempts | grep poppenk; ls -la executed/ executed/poppenk-2017 2>&1 | head -20; cat attempts/poppenk-2017-01.yaml; cat entries/poppenk-2017/{README.md,entry.yaml,requirements.in}; ls questions/poppenk*; nproc; free -g
```

```
<persisted-output>
Output too large (40.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0cc508f6-6f50-4baf-b94e-8d5b6a7b81d7/tool-results/b08afoc2m.txt

Preview (first 2KB):
Thu Dec 31 08:42:51 UTC 2026
poppenk-2017-01.yaml
executed/:
total 12
drwxr-xr-x  3 runner runner 4096 Dec 31 08:42 .
drwxr-xr-x 21 runner runner 4096 Dec 31 08:42 ..
drwxr-xr-x  3 runner runner 4096 Dec 31 08:22 poppenk-2017

executed/poppenk-2017:
total 1048
drwxr-xr-x 3 runner runner    4096 Dec 31 08:22 .
drwxr-xr-x 3 runner runner    4096 Dec 31 08:42 ..
-rw-r--r-- 1 runner runner     319 Dec 31 08:22 .clean-run.json
drwxr-xr-x 5 runner runner    4096 Dec 31 07:46 .venv
-rw-r--r-- 1 runner runner 1052638 Dec 31 08:22 reproduce_poppenk_2017.ipynb
-rw-r--r-- 1 runner runner     173 Dec 31 08:22 result.json
[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/poppenk-2017.yaml
```

```
<persisted-output>
Output too large (54.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0cc508f6-6f50-4baf-b94e-8d5b6a7b81d7/tool-results/b6ep4nutx.txt

Preview (first 2KB):
# Claims for Poppenk & Norman (2017), Journal of Cognitive Neuroscience, "Multiple-object
# Tracking as a Tool for Parametrically Modulating Memory Reactivation",
# doi:10.1162/jocn_a_01132, on OpenNeuro dataset ds002311.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md (Reader), version pilot-20.
#
# Text read: the full text as served by PubMed Central (PMC5502712, JATS XML flattened to text),
# in paper/10.1162-jocn_a_01132.txt, with Methods, Results, figure legends and Table 1. No PDF was
# supplied, so no figure image was read and no value is taken from a figure. The text cites no
# supplement. The figure numbers of the legends are not printed in the extracted text; they are
# assigned here from the citations in the Results.
#
# Code: the paper links no analysis code of its own, only the Princeton MVPA Toolbox
# (http://www.pni.princeton.edu/mvpa/). Read from github.com/PrincetonUniversity/
# princeton-mvpa-toolbox at commit 214b50db425aa5bbe3aeaa49bc088c9334787d0c (train_ridge.m,
# test_ridge.m, cross_validation.m, perfmet_maxclass.m, zscore_runs.m). It is a general library:
[... 13 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/poppenk-2017/motmem.py"
}
```

```
1	"""Loading and measures for OpenNeuro ds002311 (Poppenk & Norman 2017).
2	
3	Where each parameter comes from:
4	- "criterion": the claim's criterion in claims/poppenk-2017.yaml, which cites the paper or the toolbox;
5	- "paper": the passage named (doi:10.1162/jocn_a_01132);
6	- "substitute": a step the paper made with FreeSurfer v5.1 or AFNI, which cannot be installed from a
7	  locked Python environment, made here another way;
8	- "standard": a usual choice for a detail that is not expected to change a result.
9	
10	Files are read into memory from the address the archive pins to the snapshot; nothing is written to disk.
11	"""
12	import os
13	for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"):
14	    os.environ.setdefault(_v, "1")      # one thread per process; subjects run in four processes
15	
16	import gzip
17	import hashlib
18	import io
19	import re
20	import time
[... 620 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('entries/poppenk-2017/reproduce_poppenk_2017.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"\n##### [{i}] {c['cell_type']} id={c.get('id')} tags={c['metadata'].get('tags')}")
    print(''.join(c['source']))
E
```

```
<persisted-output>
Output too large (71.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0cc508f6-6f50-4baf-b94e-8d5b6a7b81d7/tool-results/brhiq003c.txt

Preview (first 2KB):
##### [0] markdown id=c000 tags=None
# Reproducing Poppenk & Norman (2017) from OpenNeuro ds002311

Paper: Poppenk J, Norman KA (2017). Multiple-object tracking as a tool for parametrically modulating memory
reactivation. *Journal of Cognitive Neuroscience*. [doi:10.1162/jocn_a_01132](https://doi.org/10.1162/jocn_a_01132).
The claims file was written from the full text in PubMed Central (PMC5502712).

Dataset: [OPENNEURO:ds002311](https://openneuro.org/datasets/ds002311/versions/1.1.0), snapshot 1.1.0
(doi:10.18112/openneuro.ds002311.v1.1.0). The paper cites no dataset version. 1.1.0 is the newest of two, and the only
one with the events files; the images are the same files in both (shown below). Every file is read into memory from the
address the archive pins to the snapshot. The identifier (checksum) of each file read is printed in the first cell.

Outside input: FreeSurfer's average subject `fsaverage` with its two cortical parcellations (Desikan-Killiany and
Destrieux), as MNE-Python distributes it (OSF file 3bxqt, version 2, MD5 checked). The paper made its mask with
FreeSurfer v5.1, which cannot be installed from a locked Python environment, so its parcellations are carried to each
participant by registration.
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0cc508f6-6f50-4baf-b94e-8d5b6a7b81d7/tool-results; wc -c $D/*; head -c 24000 $D/b08afoc2m.txt
```

```
41890 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0cc508f6-6f50-4baf-b94e-8d5b6a7b81d7/tool-results/b08afoc2m.txt
 55391 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0cc508f6-6f50-4baf-b94e-8d5b6a7b81d7/tool-results/b6ep4nutx.txt
 73322 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0cc508f6-6f50-4baf-b94e-8d5b6a7b81d7/tool-results/brhiq003c.txt
170603 total
Thu Dec 31 08:42:51 UTC 2026
poppenk-2017-01.yaml
executed/:
total 12
drwxr-xr-x  3 runner runner 4096 Dec 31 08:42 .
drwxr-xr-x 21 runner runner 4096 Dec 31 08:42 ..
drwxr-xr-x  3 runner runner 4096 Dec 31 08:22 poppenk-2017

executed/poppenk-2017:
total 1048
drwxr-xr-x 3 runner runner    4096 Dec 31 08:22 .
drwxr-xr-x 3 runner runner    4096 Dec 31 08:42 ..
-rw-r--r-- 1 runner runner     319 Dec 31 08:22 .clean-run.json
drwxr-xr-x 5 runner runner    4096 Dec 31 07:46 .venv
-rw-r--r-- 1 runner runner 1052638 Dec 31 08:22 reproduce_poppenk_2017.ipynb
-rw-r--r-- 1 runner runner     173 Dec 31 08:22 result.json
[... 368 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0cc508f6-6f50-4baf-b94e-8d5b6a7b81d7/tool-results; tail -c +24001 $D/b08afoc2m.txt
```

```
oseconds in the files and were converted to milliseconds.
- claim: fig4c-rt-load-no-difference
  outcome: reproduced
  notebook: reproduce_poppenk_2017.ipynb
  output: claim:fig4c-rt-load-no-difference
  notes: BSR 0.37, mean difference 20 ms (paper 0.38); with the mean RT 0.95.
  deviations:
  - Response times above 2.5 s are in microseconds in the files and were converted to milliseconds.
- claim: fig4d-classifier-five-targets-reduced
  outcome: not_reproduced
  notebook: reproduce_poppenk_2017.ipynb
  output: claim:fig4d-classifier-five-targets-reduced
  measured: -0.95
  notes: 'No combination of readings is below -1.96, under any seed. With DK labels BSR is -1.39 to -0.95
    (paper -2.58); with Destrieux labels -0.26 to 0.33. Measured value for DK labels, voxel means kept,
    window to TR 4: mean difference -0.048, 95% interval -0.147 to 0.052. The direction agrees with the
    paper with DK labels under the claim''s seed. The change from Phase 4 gives -0.14 (17 participants).
    With 20 participants in place of 23 the test has less power than the paper''s. Over five seeds the
    measured ratio is -0.95 to 0.24.'
  deviations:
[... 269 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0cc508f6-6f50-4baf-b94e-8d5b6a7b81d7/tool-results; head -c 27000 $D/brhiq003c.txt
```

```
##### [0] markdown id=c000 tags=None
# Reproducing Poppenk & Norman (2017) from OpenNeuro ds002311

Paper: Poppenk J, Norman KA (2017). Multiple-object tracking as a tool for parametrically modulating memory
reactivation. *Journal of Cognitive Neuroscience*. [doi:10.1162/jocn_a_01132](https://doi.org/10.1162/jocn_a_01132).
The claims file was written from the full text in PubMed Central (PMC5502712).

Dataset: [OPENNEURO:ds002311](https://openneuro.org/datasets/ds002311/versions/1.1.0), snapshot 1.1.0
(doi:10.18112/openneuro.ds002311.v1.1.0). The paper cites no dataset version. 1.1.0 is the newest of two, and the only
one with the events files; the images are the same files in both (shown below). Every file is read into memory from the
address the archive pins to the snapshot. The identifier (checksum) of each file read is printed in the first cell.

Outside input: FreeSurfer's average subject `fsaverage` with its two cortical parcellations (Desikan-Killiany and
Destrieux), as MNE-Python distributes it (OSF file 3bxqt, version 2, MD5 checked). The paper made its mask with
FreeSurfer v5.1, which cannot be installed from a locked Python environment, so its parcellations are carried to each
participant by registration.

What the dataset holds: 23 participants; T1w, fieldmap and BOLD of Phases 3 to 6; for each trial the word, the
condition, and the response to the dot probe or to the memory test. It holds no visualization ratings and nothing from
Phases 1 and 2.
[... 425 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0cc508f6-6f50-4baf-b94e-8d5b6a7b81d7/tool-results; tail -c +27001 $D/brhiq003c.txt | head -c 25000
```

```
a k: "reproduced" if any(v[k] > 1.96 and near(v[k], 3.31, 0.331) for v in b.values()) else "partially reproduced" if any(v[k] > 1.96 for v in b.values()) else "not reproduced")

##### [32] markdown id=c032 tags=None
**Result: reproduced.** Accuracy is 0.924 with 1 target and 0.864 with 5. BSR 3.25 with cues and lures together and no response counted as wrong (paper 3.31). Every reading is above 1.96.

##### [33] markdown id=c033 tags=None
### Phase 5: more accurate with 1 target

Claim `fig2b-phase5-one-target-more-accurate`. In Phase 5, dot tracking was more accurate with 1 target than with 5.

> Performance on 1 MOT target trials was superior to that of 5 MOT target trials ... and the Phase 5 memory reactivation ( Fig. 2b ), BSR = 6.28, P < 0.001
>
> Results, Validation of MOT as a scalable distractor task, paragraph 2; Figure 2b

The criterion takes the 5-target trials as "cues and familiar lures together" and does not say how they are put together. The paper's test is on "condition means" (Methods, Significance testing), and its Figure 2 shows cues and familiar lures as separate conditions, so both ways are run: all trials pooled (30 cue and 15 lure trials), and the mean of the two conditions' accuracies.

##### [34] code id=c034 tags=['claim:fig2b-phase5-one-target-more-accurate']
one, five = ph5[ph5.targets == 1], ph5[ph5.targets == 5]
two = lambda f: (f(five[five.cue]) + f(five[~five.cue])) / 2
b = table("fig2b-phase5-one-target-more-accurate", {
[... 299 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0cc508f6-6f50-4baf-b94e-8d5b6a7b81d7/tool-results; tail -c +52001 $D/brhiq003c.txt
```

```
ve the cutoff of 0.05 required to assert non-normality, M = 0.48, BSR = 7.53, P < 0.001. Normality was therefore upheld. This same pattern of high P- values was seen in the 1-MOT target condition, M = 0.37, BSR = 5.93, P < 0.001
>
> Results, Memory reactivation during MOT tasks, paragraph 5

##### [64] code id=c064 tags=['claim:classifier-trialwise-normality']
W = {m + (onset, f"TR {last}"): five_seeds(lambda k: phase5((k,) + m, onset, last, stat=lambda v: stats.shapiro(v).pvalue)) for m in MAIN for onset in ("word", "trial") for last in (9, 8)}
rows, res = [], {}
for name, v in W.items():
    m5, m1 = [x.cue5.mean() for x in v], [x.cue1.mean() for x in v]
    p5, p1 = ([mm.bsr(x[c] - 0.05, mm.seed("classifier-trialwise-normality", k)) for x, k in zip(v, SEEDS)] for c in ("cue5", "cue1"))
    res[name] = (m5, m1, p5, p1)
    rng5 = lambda q, f: f"{min(q):{f}} to {max(q):{f}}"
    rows.append(dict(reading=" / ".join(name), p_cue5=m5[0], seeds=rng5(m5, ".2f"), p_cue1=m1[0], seeds_=rng5(m1, ".2f"), BSR_cue5=p5[0], seeds__=rng5(p5, ".2f"),
                     BSR_cue1=p1[0], seeds___=rng5(p1, ".2f"), below_05=f"{int((v[0].cue5 < 0.05).sum())}, {int((v[0].cue1 < 0.05).sum())}"))
print(pd.DataFrame(rows).round(3).to_string(index=False))
print("paper: mean p 0.48 and 0.37 (tolerance 0.048, 0.037), BSR 7.53 and 5.93 (tolerance 0.753, 0.593)")
def rule(k):
    if any(p[k] > 1.96 and q[k] > 1.96 and near(a[k], 0.48, 0.048) and near(c[k], 0.37, 0.037) and near(p[k], 7.53, 0.753) and near(q[k], 5.93, 0.593) for a, c, p, q in res.values()):
        return "reproduced"
    return "partially reproduced" if any(p[k] > 1.96 or q[k] > 1.96 for _, _, p, q in res.values()) else "not reproduced"
[... 252 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0cc508f6-6f50-4baf-b94e-8d5b6a7b81d7/tool-results; grep -nE '^- id|^  id:' $D/b6ep4nutx.txt; head -c 28000 $D/b6ep4nutx.txt | tail -c 26000
```

```
68:- id: staircase-dot-velocity
93:- id: trials-to-criterion
114:- id: fig2a-localizer-accuracy-at-goal
136:- id: fig2b-phase5-accuracy-at-goal
156:- id: fig2a-localizer-one-target-more-accurate
178:- id: fig2b-phase5-one-target-more-accurate
199:- id: phase5-one-target-faster
222:- id: localizer-rt-load-no-difference
238:- id: fig2-cue-lure-accuracy-no-difference
272:- id: cue-lure-rt-no-difference
305:- id: classifier-above-chance
365:- id: classifier-insensitive-to-load-on-lures
404:- id: fig3a-visualization-load
428:- id: fig3a-visualization-above-null
448:- id: fig3a-visualization-lures-lower
479:- id: visualization-within-trial-variance
502:- id: visualization-upward-drift
547:- id: criterion-visualization-scores
585:- id: localizer-five-targets-below-full-recall
609:- id: localizer-one-target-at-full-recall
[... 465 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0cc508f6-6f50-4baf-b94e-8d5b6a7b81d7/tool-results; tail -c +28001 $D/b6ep4nutx.txt
```

```
2 for 1-target trials (SD 0.14 for both).
  source: Results, Memory reactivation during MOT tasks, paragraph 2
  quote: Participant responses to the four visualization prompts within each MOT trial had low
    within-trial variance in all types of trials; for 5 MOT target trials, average within-trial
    variance = 0.19, SD = 0.14; for 1 MOT target trials, average within-trial variance = 0.22, SD =
    0.14
  expected:
  - quantity: average within-trial variance of ratings, 5-target trials
    value: 0.19
    tolerance: 0.019
  - quantity: average within-trial variance of ratings, 1-target trials
    value: 0.22
    tolerance: 0.022
  criterion: The variance of the ratings within each trial (at least two ratings), averaged over
    trials within participant and then over participants. "Low" is judged by the two values. The
    paragraph follows the Phase 5 results and is read as Phase 5. Open in the paper, (1) the
    variance, either with n - 1 or with n in the denominator; (2) the 5-target trials, either cues
    and familiar lures together ("all types of trials") or cues only. The SD of 0.14 is reported
    beside the SD over participants; the paper does not say whether it is over participants or
    trials. Reproduced when, under one combination, both values are within tolerance. Partially
[... 470 more lines not kept]
```

**Agent calls Bash**

```bash
cat executed/poppenk-2017/result.json executed/poppenk-2017/.clean-run.json; python3 - <<'E'
import json
nb=json.load(open('executed/poppenk-2017/reproduce_poppenk_2017.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code': continue
    o=''
    for x in c['outputs']:
        o+=''.join(x.get('text',[])) if 'text' in x else ''.join(x.get('data',{}).get('text/plain',[]))
    print(f"\n##### [{i}] {c['metadata'].get('tags')}"); print(o[:6000])
E
```

```
<persisted-output>
Output too large (59.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0cc508f6-6f50-4baf-b94e-8d5b6a7b81d7/tool-results/b6xnjkv3t.txt

Preview (first 2KB):
{
 "entry": "poppenk-2017",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_poppenk_2017.ipynb",
   "ok": true,
   "seconds": 2172,
   "error": null
  }
 ]
}
{
 "entry": "poppenk-2017",
 "hash": "4b28046fae2d8a091c661016aff8defca452110f89c8a3a58cbe5b924eea3964",
 "finished": 1798705378,
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0cc508f6-6f50-4baf-b94e-8d5b6a7b81d7/tool-results; grep -n '^##### ' $D/b6xnjkv3t.txt; awk '/^##### \[3\]/{p=1} p' $D/b6xnjkv3t.txt | head -c 29000
```

```
<persisted-output>
Output too large (29.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0cc508f6-6f50-4baf-b94e-8d5b6a7b81d7/tool-results/b187uiwpj.txt

Preview (first 2KB):
27:##### [1] None
120:##### [3] ['sanity']
174:##### [6] ['finding-damaged-gzip']
204:##### [8] ['finding-missing-behaviour']
211:##### [9] ['finding-onset-undocumented']
218:##### [10] ['finding-rt-units']
225:##### [12] ['finding-repetition-time']
238:##### [13] ['finding-late-responses']
246:##### [15] ['sanity']
282:##### [16] ['finding-bold-processing']
293:##### [18] ['sanity']
307:##### [20] None
310:##### [22] None
313:##### [25] ['claim:fig2a-localizer-accuracy-at-goal']
327:##### [28] ['claim:fig2b-phase5-accuracy-at-goal']
341:##### [31] ['claim:fig2a-localizer-one-target-more-accurate']
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0cc508f6-6f50-4baf-b94e-8d5b6a7b81d7/tool-results; awk '/^##### \[3\]/{p=1} p' $D/b6xnjkv3t.txt | tail -c +29001 | head -c 29000; ls executed/poppenk-2017/.venv/bin | head -30; date -u
```

```
x / z-scored / word / TR 8 21 0.0394 0.1369 -0.2089 0.2630 1.36  0.59 to 1.85
    Destrieux / z-scored / trial / TR 9 21 0.0149 0.1211 -0.1855 0.2667 0.58 -0.01 to 1.16
    Destrieux / z-scored / trial / TR 8 21 0.0129 0.1188 -0.1769 0.2659 0.52 -0.02 to 1.05
paper: BSR 2.05 (tolerance 0.205)
criterion: ['not reproduced', 'not reproduced', 'reproduced', 'not reproduced', 'not reproduced']
combinations above 1.96 and within tolerance, by seed:
   0 [] | above 1.96: 0 of 24 | above 1.96 with DK labels: 0 | positive: 24
   0 [] | above 1.96: 0 of 24 | above 1.96 with DK labels: 0 | positive: 24
   1 ['DK / mean removed / word / TR 8'] | above 1.96: 5 of 24 | above 1.96 with DK labels: 5 | positive: 24
   0 [] | above 1.96: 0 of 24 | above 1.96 with DK labels: 0 | positive: 24
   0 [] | above 1.96: 0 of 24 | above 1.96 with DK labels: 0 | positive: 22
DK / mean kept / word / TR 9, ratio under each seed: [1.17 1.68 2.26 1.65 1.46]
mean evidence, ('DK', 'mean kept') word, TR 9: {'cue5': 0.007, 'cue1': 0.036, 'lure5': -0.199}
1 minus 5 targets, by participant: 0.11 0.02 -0.05 -0.01 -0.13 -0.20 -0.04 0.13 0.05 0.02 0.06 0.03 0.02 0.24 0.13 -0.15 -0.15 0.07 0.12 0.14 0.21

variants of the reading ('DK', 'mean kept')
                                       reading  n   mean     sd     min    max  BSR        seeds
               images as deposited, word, TR 9 21 0.0359 0.1242 -0.2709 0.1876 1.37 1.34 to 1.37
               images as deposited, word, TR 8 21 0.0367 0.1203 -0.2346 0.2029 1.45 1.42 to 1.45
              images as deposited, trial, TR 9 21 0.0218 0.1081 -0.2086 0.1674 0.96 0.93 to 0.96
[... 285 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/poppenk-2017/author-report.md; sed -n 1,80p questions/README.md; cat questions/kay-2008.yaml | head -30; f=$(grep -l "verifications:" attempts/*.yaml | head -400 | tail -1); echo $f; python3 - <<E
import yaml
d=yaml.safe_load(open("$f"));print(yaml.dump(d['verifications'],sort_keys=False,width=120)[:3500])
E
grep -n "verifications" -A60 tools/*.json schema/*.json 2>/dev/null | head -120; grep -nE "FreeSurfer|motion correct|distortion|first functional|median|resampl" paper/*.txt | cut -c1-900
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0cc508f6-6f50-4baf-b94e-8d5b6a7b81d7/tool-results; sed -n 246,306p $D/b6xnjkv3t.txt; sed -n 370,385p $D/b6xnjkv3t.txt; sed -n 421,464p $D/b6xnjkv3t.txt; cat .gitignore | head -30; ls executed/poppenk-2017/.venv/lib/python3.13/site-packages | grep -iE "ants|templateflow|nibabel"
```

```
##### [15] ['sanity']
2137 s
sub                   unreadable     DK  Destrieux  dropped                 volumes  within  between  slow  overlap  seeds
 01                            - 2789.0     2294.0      0.0 517/405/405/405/335/335    0.38     2.54  0.33     0.46   0.41
 02   T1w, fieldmap, prememory 1 5816.0     3755.0      0.0   517/405/405/405/-/334    0.27     2.05  0.15      NaN   0.75
 03                     fieldmap 2469.0     2060.0      2.0 517/405/405/405/335/335    0.48     2.00  0.64     0.40   0.41
 04       fieldmap, mot 1, mot 3 3395.0     2813.0      0.0     517/-/405/-/335/334    0.18     1.98  0.10     0.43   0.52
 05                            - 3218.0     2645.0     15.0 517/405/405/405/335/335    0.31     2.09  0.28     0.39   0.52
 06                            - 3259.0     2686.0      7.0 517/405/405/405/335/335    0.72     2.16  0.65     0.46   0.48
 07                            - 3271.0     2780.0      0.0 517/405/405/405/335/335    0.22     2.28  0.17     0.47   0.48
 08                            - 3223.0     2696.0      1.0 517/405/405/405/335/335    0.40     2.38  0.46     0.45   0.53
 09                            - 2668.0     2209.0      1.0 517/405/405/405/335/335    0.47     1.82  0.59     0.46   0.48
 10                            - 2893.0     2331.0      2.0 517/405/405/405/335/335    0.31     1.33  0.51     0.45   0.65
 11       fieldmap, postmemory 1 2951.0     2467.0      0.0   517/405/405/405/335/-    0.37     1.29  0.69     0.54   0.47
 12                        loc 1    NaN        NaN      NaN             -/-/-/-/-/-     NaN      NaN   NaN      NaN    NaN
 13                            - 2759.0     2170.0      0.0 517/405/405/405/335/335    0.49     1.93  0.73     0.44   0.63
 14                            - 2954.0     2424.0      0.0 517/405/405/405/335/335    0.23     2.07  0.48     0.43   0.36
 15                            - 2797.0     2305.0      0.0 517/405/405/405/335/335    0.41     1.92  0.64     0.46   0.56
 16
[... 137 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/dev; cat > $TMPDIR/dev/reg.py <<'E'
# per-stage stability of the current registration
import sys,time,pickle,os
sys.path.insert(0,'entries/poppenk-2017')
import motmem as mm, numpy as np, nibabel as nib
from concurrent.futures import ProcessPoolExecutor
files=mm.list_files(); fs=mm.load_fsaverage()
def one(s):
    try:
        t1,aff=mm.load_nii(files,f"sub-{s}/anat/sub-{s}_T1w.nii.gz"); t1=t1.astype(np.float32)
        d,ea=mm.load_nii(files,mm.func_name(s,"loc",1,"bold.nii.gz"))
    except Exception as e: return s,str(e)
    mean=d.mean(-1,dtype=np.float64).astype(np.float32); del d
    np.savez(os.environ['TMPDIR']+f'/dev/in_{s}.npz',t1=t1,aff=aff,mean=mean,ea=ea)
    out=[]
    for k in (0,1000,2000):
        t=time.time(); an=mm.anatomy(t1,aff,fs,k); ta=time.time()-t
        E=mm.epi_to_t1(mean,ea,t1,aff,an["brain"],k); te=time.time()-t-ta
        b=mm.sample_t1(an["brain"].astype(float),aff,E,ea,mean.shape)>.5
        mi=mm.mutual_information(mean[b],mm.sample_t1(t1,aff,E,ea,mean.shape,1)[b])
        out.append(dict(r=an["reg_r"],E=E,mi=mi,lab=an["labels"]["DK"],brain=an["brain"].sum(),ta=ta,te=te,tm=an["tissue_means"]))
    c=nib.affines.apply_affine(ea,np.array(mean.shape)/2)
    res=[]
    for o in out[1:]:
        a,b=out[0],o
        ma,mb=mm.recall_mask(a["lab"],"DK"),mm.recall_mask(b["lab"],"DK")
        pts=nib.affines.apply_affine(ea,np.array([[20,20,10],[44,20,10],[20,44,10],[44,44,10],[20,20,28],[44,44,28]]))
        disp=np.linalg.norm(nib.affines.apply_affine(a["E"],pts)-nib.affines.apply_affine(b["E"],pts),axis=1).max()
        res.append((round(mm.dice(ma,mb),3),round(float(disp),2)))
    return s,[(round(o["r"],3),round(o["mi"],3),int(o["brain"]),mm.recall_mask(o["lab"],"DK").sum()) for o in out],res,out[0]["ta"],out[0]["te"],out[0]["tm"]
if __name__=="__main__":
    with ProcessPoolExecutor(4) as ex:
        for r in ex.map(one,sys.argv[1:]): print(r,flush=True)
E
time executed/poppenk-2017/.venv/bin/python $TMPDIR/dev/reg.py 01 03 05 06 07 08 09 10; date -u
```

```
('01', [(0.727, 0.427, 1754635, np.int64(97944)), (0.721, 0.322, 1746281, np.int64(97890)), (0.71, 0.438, 1736052, np.int64(97203))], [(0.918, 5.81), (0.898, 1.38)], 50.12088084220886, 8.173476696014404, array([ 18.134554,  66.12845 , 104.02632 ], dtype=float32))
('03', [(0.607, 0.301, 1922880, np.int64(87225)), (0.604, 0.327, 1914282, np.int64(86874)), (0.61, 0.336, 1933473, np.int64(87611))], [(0.965, 3.77), (0.944, 4.62)], 52.8873245716095, 7.953582763671875, array([  8.741615,  58.73461 , 102.31626 ], dtype=float32))
('05', [(0.652, 0.343, 2140060, np.int64(113840)), (0.65, 0.388, 2139163, np.int64(113401)), (0.588, 0.334, 2072529, np.int64(110798))], [(0.967, 4.05), (0.84, 3.74)], 53.14090371131897, 7.726415157318115, array([ 17.691368,  67.276146, 103.51074 ], dtype=float32))
('06', [(0.586, 0.407, 1913643, np.int64(114670)), (0.598, 0.375, 1933103, np.int64(112895)), (0.614, 0.417, 1950277, np.int64(116126))], [(0.794, 2.59), (0.93, 2.2)], 51.01136827468872, 7.8835766315460205, array([ 18.952982,  67.63583 , 103.105736], dtype=float32))
('07', [(0.629, 0.376, 2186417, np.int64(114450)), (0.635, 0.392, 2194136, np.int64(115217)), (0.634, 0.407, 2190804, np.int64(115215))], [(0.966, 3.52), (0.933, 2.69)], 51.86187505722046, 7.810128688812256, array([ 16.601206,  64.08116 , 103.63178 ], dtype=float32))
('08', [(0.611, 0.472, 2368507, np.int64(113894)), (0.613, 0.472, 2369133, np.int64(113891)), (0.628, 0.392, 2382674, np.int64(114223))], [(0.985, 0.53), (0.919, 4.27)], 50.93227958679199, 7.980525016784668, array([ 17.88826,  66.06076, 102.4623 ], dtype=float32))
('09', [(0.713, 0.425, 1934476, np.int64(94590)), (0.717, 0.425, 1934450, np.int64(94699)), (0.716, 0.409, 1936417, np.int64(94791))], [(0.948, 4.4), (0.926, 5.6)], 46.422866344451904, 8.156691789627075, array([  8.716399,  57.994312, 102.33543 ], dtype=float32))
('10', [(0.705, 0.409, 1836844, np.int64(102126)), (0.708, 0.386, 1842931, np.int64(102118)), (0.711, 0.391, 1847974, np.int64(102585))], [(0.9
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/rig.py <<'E'
import sys,time,os
sys.path.insert(0,'entries/poppenk-2017')
import motmem as mm, numpy as np, nibabel as nib
from scipy import ndimage, optimize
from concurrent.futures import ProcessPoolExecutor
T=os.environ['TMPDIR']+'/dev/'
fs=None
def pmat(p,c):
    A=np.eye(4); R=mm._rot(np.asarray(p[:3])*np.pi/180); A[:3,:3]=R; A[:3,3]=np.asarray(p[3:])+c-R@c; return A
def smi(a,b,ea,eb,bins=32):
    h=np.histogram2d(a,b,bins=(ea,eb))[0]; h=ndimage.gaussian_filter(h,1.0,mode='constant'); p=h/h.sum()
    px,py=p.sum(1,keepdims=True),p.sum(0,keepdims=True); k=p>1e-12
    return float((p[k]*np.log(p[k]/(px@py)[k])).sum())
def one(s):
    z=np.load(T+f'in_{s}.npz'); t1,aff,mean,ea=z['t1'],z['aff'],z['mean'],z['ea']
    t=time.time(); an=mm.anatomy(t1,aff,fs,0); ta=time.time()-t
    brain=an['brain']; c=an['tissue_means']
    np.savez_compressed(T+f'an_{s}.npz',brain=brain,lab=an['labels']['DK'],c=c)
    img=ndimage.gaussian_filter(t1*ndimage.binary_dilation(brain,iterations=2),1.0)
    img=np.minimum(img,np.percentile(img[brain],99.5))
    head=ndimage.binary_dilation(ndimage.binary_opening(mean>.2*np.percentile(mean,98),iterations=2),iterations=2)
    v=np.argwhere(head); e=np.clip(mean[head],0,np.percentile(mean[head],99.5))
    w=nib.affines.apply_affine(ea,v); cen=w.mean(0); inv=np.linalg.inv(aff)
    be=np.linspace(e.min(),e.max()+1e-3,33); bt=np.linspace(0,img.max()+1e-3,33)
    def f(p,st=1):
        q=nib.affines.apply_affine(inv@pmat(p,cen),w[::st]).T
        return -smi(e[::st],ndimage.map_coordinates(img,q,order=1,mode='constant'),be,bt)
    # start 0: header; others: jittered
    rng=np.random.default_rng(0); res=[]
    cT=nib.affines.apply_affine(aff,np.argwhere(brain).mean(0)); 
    starts=[np.zeros(6),np.r_[0,0,0,cT-cen]]+[np.r_[rng.uniform(-8,8,3),rng.uniform(-8,8,3)] for _ in range(4)]
    t=time.time()
    for p0 in starts:
        r=optimize.minimize(f,p0,args=(4,),method='Powell',options=dict(xtol=.05,ftol=1e-5))
        r=optimize.minimize(f,r.x,method='Powell',options=dict(xtol=.02,ftol=1e-6))
        res.append((-r.fun,r.x))
    tr=time.time()-t
    best=max(res,key=lambda r:r[0])
    pts=nib.affines.apply_affine(ea,np.array([[20,20,10],[44,20,10],[20,44,10],[44,44,10],[20,20,28],[44,44,28]]))
    A=lambda p:nib.affines.apply_affine(pmat(p,cen),pts)
    d=[round(float(np.linalg.norm(A(r[1])-A(best[1]),axis=1).max()),2) for r in res]
    # tissue contrast: EPI in GM vs WM
    gm=ndimage.gaussian_filter((brain&(t1>c[:2].mean())&(t1<c[1:].mean())).astype(np.float32),1); wm=ndimage.gaussian_filter((brain&(t1>=c[1:].mean())).astype(np.float32),1)
    def con(E):
        g,h=(mm.sample_t1(x,aff,E,ea,mean.shape,1) for x in (gm,wm)); a,b=mean[g>.8],mean[h>.8]
        return round(float((a.mean()-b.mean())/np.sqrt((a.var()+b.var())/2)),3)
    ants=[mm.epi_to_t1(mean,ea,t1,aff,brain,k) for k in (0,1000)]
    def par(E): # mi of an ants matrix under same metric
        q=nib.affines.apply_affine(inv@E,w).T; return round(smi(e,ndimage.map_coordinates(img,q,order=1,mode='constant'),be,bt),4)
    return s,'mi',[round(r[0],4) for r in res],'dist mm',d,'best',best[1].round(2).tolist(),'contrast',con(pmat(best[1],cen)),'| ants mi',[par(E) for E in ants],[con(E) for E in ants],'header',round(-f(np.zeros(6)),4),f'{ta:.0f}s {tr:.0f}s'
if __name__=="__main__":
    fs=mm.load_fsaverage()
    with ProcessPoolExecutor(4) as ex:
        for r in ex.map(one,sys.argv[1:]): print(*r,flush=True)
E
time executed/poppenk-2017/.venv/bin/python $TMPDIR/dev/rig.py 01 03 05 09
```

```
01 mi [0.4268, 0.4266, 0.4266, 0.4264, 0.4262, 0.4262] dist mm [0.0, 0.13, 0.11, 0.33, 0.32, 0.38] best [-0.18, -0.02, -0.45, -0.04, 0.39, -1.19] contrast -0.114 | ants mi [0.4093, 0.4131] [-0.137, -0.133] header 0.3982 51s 73s
03 mi [0.3767, 0.3768, 0.3769, 0.3763, 0.3766, 0.3769] dist mm [0.22, 0.25, 0.0, 0.46, 0.25, 0.21] best [-2.02, 0.67, 0.38, -0.15, 0.67, -0.1] contrast 0.044 | ants mi [0.289, 0.3202] [-0.287, -0.23] header 0.3467 51s 65s
05 mi [0.389, 0.3891, 0.3886, 0.3887, 0.3884, 0.3886] dist mm [0.12, 0.0, 0.19, 0.22, 0.31, 0.2] best [-0.54, -0.1, -0.16, 0.1, 0.27, -1.09] contrast 0.008 | ants mi [0.3382, 0.3822] [-0.134, -0.01] header 0.37 52s 73s
09 mi [0.4089, 0.4089, 0.4088, 0.4088, 0.4089, 0.4091] dist mm [0.23, 0.18, 0.18, 0.28, 0.11, 0.0] best [1.26, -0.2, 0.34, -0.14, 0.82, -1.21] contrast 0.125 | ants mi [0.3867, 0.3768] [0.068, -0.015] header 0.3676 49s 58s

real	2m27.952s
user	8m46.713s
sys	0m15.410s
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/patch1.py <<'E'
p='entries/poppenk-2017/motmem.py'
s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
rep('from scipy import ndimage\n','from scipy import ndimage, optimize\n')
rep('''             "cingulate": [6, 7, 8, 9, 10], "inferior parietal": [25, 26], "superior parietal": [27]}
''','''             "cingulate": [6, 7, 8, 9, 10], "inferior parietal": [25, 26], "superior parietal": [27]}
# FreeSurfer's labels for no tissue, white matter, ventricles, CSF, vessels and choroid plexus. A grey-matter voxel that
# lands on one of these takes the nearest grey label; one on the hippocampus, thalamus or cerebellum keeps its own.
NOT_GREY = [0, 2, 4, 5, 7, 14, 15, 24, 30, 31, 41, 43, 44, 46, 62, 63, 72, 77, 80, 85, 251, 252, 253, 254, 255]
''')
rep('''    matter; each grey-matter voxel takes the nearest label of the parcellation within 3 mm."""''',
'''    matter; a grey-matter voxel on a label that is not grey (`NOT_GREY`) takes the nearest grey label within 3 mm.
    `labels_zero` holds the rule of this attempt's first version, which filled only voxels labelled 0."""''')
rep('''    labels = {}
    for name, (vol, _, lh, rh) in ATLASES.items():
        lab = carry(vol).round().astype(np.int32)[box]
        dist, ind = ndimage.distance_transform_edt(lab == 0, return_indices=True)
        labels[name] = np.zeros(t1.shape, np.int32)
        labels[name][box] = np.where((dist <= 3) & gm[box], lab[tuple(ind)], 0)
''','''    labels, labels_zero = {}, {}
    for name, (vol, _, lh, rh) in ATLASES.items():
        lab = carry(vol).round().astype(np.int32)[box]
        for out, empty in ((labels, np.isin(lab, NOT_GREY)), (labels_zero, lab == 0)):
            if out is labels_zero and k:
                continue
            dist, ind = ndimage.distance_transform_edt(empty, return_indices=True)
            out[name] = np.zeros(t1.shape, np.int32)
            out[name][box] = np.where((dist <= 3) & gm[box], lab[tuple(ind)], 0)
''')
rep('''    def carry(k):
        return ants.apply_transforms(fixed, _ants(*fsavg[k]), reg["fwdtransforms"],''','''    def carry(name):
        return ants.apply_transforms(fixed, _ants(*fsavg[name]), reg["fwdtransforms"],''')
rep('return dict(brain=brain, labels=labels, reg_r=score, tissue_means=c)',
'''return dict(brain=brain, labels=labels, labels_zero=labels_zero, reg_r=score, gm=gm, wm=brain & (t1 >= c[1:].mean()))''')
rep('''def epi_to_t1(mean_epi, epi_aff, t1, aff, brain, k=0):
    """Rigid EPI-to-T1 transform by mutual information. Returns a 4 x 4 matrix, EPI world to T1 world (RAS, mm)."""
''','''class Coregister:
    """Rigid EPI-to-T1 alignment by mutual information (standard), maximized with Powell's method from several starts.

    The images are compared at the EPI's voxels, over the head and its surroundings. The starts are the position the
    two headers give and `STARTS` displacements of it by up to 8 mm and 8 degrees; the best is refined with every
    voxel. The random displacements have the seed of classifier-above-chance. A transform is a 4 x 4 matrix, EPI
    world to T1 world (RAS, mm)."""
    STARTS = 4

    def __init__(self, t1, aff, brain, epi_aff, mean_epi):
        img = ndimage.gaussian_filter(t1 * ndimage.binary_dilation(brain, iterations=2), 1.0)
        self.img = np.minimum(img, np.percentile(img[brain], 99.5))
        self.inv = np.linalg.inv(aff)
        head = ndimage.binary_opening(mean_epi > 0.2 * np.percentile(mean_epi, 98), iterations=2)
        self.head = ndimage.binary_dilation(head, iterations=2)
        self.w = nib.affines.apply_affine(epi_aff, np.argwhere(self.head))
        self.c = self.w.mean(0)
        self.bt = np.linspace(0, self.img.max() * 1.001, 33)
        self.load(mean_epi)

    def load(self, mean_epi):
        e = mean_epi[self.head]
        self.e = np.clip(e, 0, np.percentile(e, 99.5))
        self.be = np.linspace(0, self.e.max() * 1.001, 33)

    def matrix(self, p):
        A = np.eye(4)
        A[:3, :3] = _rot(np.radians(p[:3]))
        A[:3, 3] = p[3:] + self.c - A[:3, :3] @ self.c
        return A

    def score(self, E2T, step=1):
        q = nib.affines.apply_affine(self.inv @ E2T, self.w[::step]).T
        h = np.histogram2d(self.e[::step], ndimage.map_coordinates(self.img, q, order=1, mode="constant"), bins=(self.be, self.bt))[0]
        return _mi(ndimage.gaussian_filter(h, 1.0, mode="constant"))

    def climb(self, p, step, xtol):
        r = optimize.minimize(lambda x: -self.score(self.matrix(x), step), p, method="Powell", options=dict(xtol=xtol, ftol=1e-5))
        return -r.fun, r.x

    def fit(self):
        """Returns the matrix, its parameters, and the largest distance (mm, at the head's voxels) between the
        best and the other starts' solutions."""
        rng = np.random.default_rng(seed("classifier-above-chance", 200))
        starts = [np.zeros(6)] + [rng.uniform(-8, 8, 6) for _ in range(self.STARTS)]
        ends = sorted((self.climb(p, 5, 0.05) for p in starts), key=lambda r: -r[0])
        at = [nib.affines.apply_affine(self.matrix(p), self.w[::50]) for _, p in ends]
        spread = [float(np.linalg.norm(a - at[0], axis=1).max()) for a in at[1:]]
        p = self.climb(ends[0][1], 1, 0.02)[1]
        return self.matrix(p), p, spread


def tissue_contrast(mean_epi, epi_aff, an, aff, E2T):
    """A check of the alignment that it does not optimize: grey minus white matter in the mean EPI, in units of their
    spread, at EPI voxels that lie well inside each tissue of the T1. T2*-weighted grey matter is the brighter."""
    g, w = (sample_t1(ndimage.gaussian_filter(an[k].astype(np.float32), 1), aff, E2T, epi_aff, mean_epi.shape, 1) > 0.8 for k in ("gm", "wm"))
    a, b = mean_epi[g], mean_epi[w]
    return float((a.mean() - b.mean()) / np.sqrt((a.var() + b.var()) / 2))


def ants_epi_to_t1(mean_epi, epi_aff, t1, aff, brain, k=0):
    """The rigid alignment of this attempt's first version (ANTs, Mattes mutual information from a random sample of
    voxels), kept only to show how it compares: its result moves by millimetres with the seed."""
''')
rep('''def mutual_information(a, b, bins=32):
    h = np.histogram2d(a, b, bins=bins)[0]
    p = h / h.sum()
''','''def _mi(h):
    p = h / h.sum()
''')
# distortion
i=s.index('def distortion_check('); j=s.index('def subject_series(')
s=s[:i]+'''def distortion_check(co, p, mean_epi, fmap):
    """Mutual information of the mean EPI with the T1 after shifting it along the phase-encoding axis (second axis) in
    proportion to the fieldmap, realigned each time from the solution `p`. A peak at 0 means that the deposited
    images need no further correction."""
    f = np.where(co.head, fmap - np.median(fmap[co.head]), 0)
    f = ndimage.gaussian_filter(f, 0.7)
    grid = np.indices(mean_epi.shape).astype(float)
    out = []
    for s in UNWARP:
        g = grid.copy()
        g[1] += s * f
        co.load(ndimage.map_coordinates(mean_epi, g, order=3))
        out.append(co.climb(p, 2, 0.05)[0])
    co.load(mean_epi)
    return out


'''+s[j:]
open(p,'w').write(s)
E
python3 $TMPDIR/dev/patch1.py
cat > $TMPDIR/dev/t2.py <<'E'
import sys,time,os
sys.path.insert(0,'entries/poppenk-2017')
import motmem as mm, numpy as np
from concurrent.futures import ProcessPoolExecutor
T=os.environ['TMPDIR']+'/dev/'
files=mm.list_files()
def one(s):
    z=np.load(T+f'in_{s}.npz'); t1,aff,mean,ea=z['t1'],z['aff'],z['mean'],z['ea']; brain=np.load(T+f'an_{s}.npz')['brain'] if os.path.exists(T+f'an_{s}.npz') else None
    if brain is None: return s,'no an'
    t=time.time(); co=mm.Coregister(t1,aff,brain,ea,mean); E,p,sp=co.fit(); t1_=time.time()-t
    r=[s,p.round(2).tolist(),'spread',np.round(sp,2).tolist(),'mi',round(co.score(E),4),'header',round(co.score(np.eye(4)),4),f'{t1_:.0f}s']
    try:
        f,fa=mm.load_nii(files,f"sub-{s}/fmap/sub-{s}_fieldmap.nii.gz"); r+=['fmap',f.shape,bool(np.allclose(fa,ea)),float(f.min()),float(f.max())]
        t=time.time(); r+=['unwarp',np.round(mm.distortion_check(co,p,mean,f.astype(np.float32)),4).tolist(),f'{time.time()-t:.0f}s']
    except Exception as e: r+=[repr(e)[:80]]
    return r
if __name__=="__main__":
    with ProcessPoolExecutor(4) as ex:
        for r in ex.map(one,sys.argv[1:]): print(*r,flush=True)
E
time executed/poppenk-2017/.venv/bin/python $TMPDIR/dev/t2.py 01 03 05 09
```

```
01 [-0.21, 0.0, -0.42, -0.05, 0.36, -1.27] spread [0.57, 0.74, 0.66, 0.74] mi 0.4265 header 0.3982 18s fmap (64, 64, 36) False -1277.069091796875 1275.8218994140625 unwarp [0.4115, 0.4234, 0.4263, 0.4222, 0.4104] 16s
03 [-2.17, 0.52, 0.35, -0.1, 0.7, -0.1] spread [0.25, 0.7, 0.34, 0.91] mi 0.3767 header 0.3467 24s error('Error -3 while decompressing data: invalid bit length repeat')
05 [-0.73, -0.13, -0.2, 0.12, 0.35, -1.15] spread [0.51, 0.4, 0.45, 0.55] mi 0.3883 header 0.37 23s fmap (64, 64, 36) True -1277.069091796875 1275.8218994140625 unwarp [0.3711, 0.3838, 0.3881, 0.3821, 0.3652] 9s
09 [1.34, -0.06, 0.28, -0.11, 0.84, -1.28] spread [0.48, 0.52, 0.45, 0.67] mi 0.4086 header 0.3676 16s fmap (64, 64, 36) False -1277.069091796875 1275.8218994140625 unwarp [0.3971, 0.406, 0.409, 0.4039, 0.3924] 13s

real	0m35.269s
user	1m59.571s
sys	0m0.458s
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/patch2.py <<'E'
p='entries/poppenk-2017/motmem.py'
s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
rep('def anatomy_from_epi(mean_epi, epi_aff, fsavg, k=0):','def anatomy_from_epi(mean_epi, epi_aff, fsavg, k=0, reach=EPI_REACH):')
rep('''        dist, ind = ndimage.distance_transform_edt(lab < 1000, return_indices=True,
                                                   sampling=nib.affines.voxel_sizes(epi_aff))
        labels[a] = np.where(dist <= 4, lab[tuple(ind)], 0)
''','''        dist, ind = ndimage.distance_transform_edt(np.isin(lab, NOT_GREY), return_indices=True,
                                                   sampling=nib.affines.voxel_sizes(epi_aff))
        labels[a] = np.where((dist <= reach) & head, lab[tuple(ind)], 0)
''')
rep('def anatomy_from_epi(','EPI_REACH = 0.0\n\n\ndef anatomy_from_epi(')
open(p,'w').write(s)
E
python3 $TMPDIR/dev/patch2.py
cat > $TMPDIR/dev/t3.py <<'E'
import sys,time,os
sys.path.insert(0,'entries/poppenk-2017')
import motmem as mm, numpy as np
from concurrent.futures import ProcessPoolExecutor
T=os.environ['TMPDIR']+'/dev/'
fs=mm.load_fsaverage()
from scipy import ndimage
def one(s):
    z=np.load(T+f'in_{s}.npz'); t1,aff,mean,ea=z['t1'],z['aff'],z['mean'],z['ea']
    an=mm.anatomy(t1,aff,fs,0); co=mm.Coregister(t1,aff,an['brain'],ea,mean); E,p,sp=co.fit()
    r=[s,'reg_r',round(an['reg_r'],3),'contrast',round(mm.tissue_contrast(mean,ea,an,aff,E),3),'gm/wm frac',round(an['gm'].sum()/an['brain'].sum(),2)]
    M={a:mm.recall_mask(mm.sample_t1(an['labels'][a],aff,E,ea,mean.shape),a) for a in mm.ATLASES}
    Z={a:mm.recall_mask(mm.sample_t1(an['labels_zero'][a],aff,E,ea,mean.shape),a) for a in mm.ATLASES}
    r+=['new/zero vox',{a:(int(M[a].sum()),int(Z[a].sum()),round(mm.dice(M[a],Z[a]),2)) for a in M}]
    t=time.time()
    for reach in (0.,3.,4.):
        e=mm.anatomy_from_epi(mean,ea,fs,0,reach); m=mm.recall_mask(e['DK'],'DK'); r+=[f'epi reach {reach}',int(m.sum()),round(mm.dice(m,M['DK']),3)]
    return r+[f'{(time.time()-t)/3:.0f}s']
if __name__=="__main__":
    with ProcessPoolExecutor(4) as ex:
        for r in ex.map(one,sys.argv[1:]): print(*r,flush=True)
E
time executed/poppenk-2017/.venv/bin/python $TMPDIR/dev/t3.py 01 03 05 09
```

```
01 reg_r 0.727 contrast -0.119 gm/wm frac 0.42 new/zero vox {'DK': (3365, 2773, 0.9), 'Destrieux': (2641, 2264, 0.92)} epi reach 0.0 1597 0.328 epi reach 3.0 3458 0.479 epi reach 4.0 4887 0.528 10s
03 reg_r 0.607 contrast 0.054 gm/wm frac 0.37 new/zero vox {'DK': (3034, 2501, 0.9), 'Destrieux': (2403, 2066, 0.92)} epi reach 0.0 1795 0.364 epi reach 3.0 1795 0.364 epi reach 4.0 5422 0.545 9s
05 reg_r 0.652 contrast 0.004 gm/wm frac 0.42 new/zero vox {'DK': (4077, 3259, 0.89), 'Destrieux': (3171, 2683, 0.92)} epi reach 0.0 1827 0.3 epi reach 3.0 3521 0.429 epi reach 4.0 5534 0.493 9s
09 reg_r 0.713 contrast 0.119 gm/wm frac 0.39 new/zero vox {'DK': (3299, 2710, 0.9), 'Destrieux': (2616, 2249, 0.92)} epi reach 0.0 1576 0.319 epi reach 3.0 3069 0.455 epi reach 4.0 4843 0.516 10s

real	1m51.781s
user	6m27.950s
sys	0m21.338s
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/rt.py <<'E'
import sys
sys.path.insert(0,'entries/poppenk-2017')
import motmem as mm, pandas as pd
ev=mm.load_events(mm.list_files()); ev.to_pickle(sys.argv[1])
p=ev[ev.task=='mot']; one,five=p[p.targets==1],p[p.targets==5]
R={'all':lambda t:t[t.answered],'correct':lambda t:t[t.acc==1]}
M={'pooled':lambda t:t.groupby('sub').rt.median(),'per run':lambda t:t.groupby(['sub','run']).rt.median().groupby('sub').mean()}
for r,sel in R.items():
  for m,f in M.items():
    g=lambda t:f(sel(t))
    c,l=g(five[five.cue]),g(five[~five.cue])
    for n,x in (('trials together',g(five)),('mean of cond',(c+l)/2),('cues',c)):
        d=(g(one)-x); print(r,m,n,len(d.dropna()),[round(b,2) for b in mm.bsr5(d.dropna(),'phase5-one-target-faster')])
l=ev[ev.task=='loc']
for n,f in M.items():
    o,v=[l[(l.targets==k)&l.answered] for k in (1,5)]
    print('loc',n,mm.bsr(f(o)-f(v),mm.seed('localizer-rt-load-no-difference')), 'mean cond', mm.bsr((f(o[o.cue])+f(o[~o.cue]))/2-(f(v[v.cue])+f(v[~v.cue]))/2,mm.seed('localizer-rt-load-no-difference')))
E
executed/poppenk-2017/.venv/bin/python $TMPDIR/dev/rt.py $TMPDIR/dev/ev.pkl; grep -nE "median|each run|per run|across runs|averag" paper/*.txt | cut -c1-500
grep -n "gmresample\|We resampled\|precuneus" paper/*.txt | cut -c900-1800
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/patch3.py <<'E'
p='entries/poppenk-2017/motmem.py'
s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
rep('EPI_REACH = 0.0\n\n\n','')
rep('k=0, reach=EPI_REACH):','k=0):'); rep('(dist <= reach)','(dist <= 4)')
rep('''cannot be read. No tissue split is possible, so a voxel takes the nearest cortical label within 4 mm; the mask
    is larger and coarser than one from the T1 (the notebook gives their overlap where both exist)."""''',
'''cannot be read. No tissue split is possible (grey and white matter are about as bright in the mean EPI), so a
    voxel of the head whose label is not grey takes the nearest grey label within 4 mm. The mask is larger and coarser
    than one from the T1, and covers white matter and fluid (the notebook gives their overlap where both exist)."""''')
i=s.index('    try:\n        t1, aff = load_nii('); j=s.index('        n = d.shape[-1]\n')
s=s[:i]+'''    try:
        t1, aff = load_nii(files, f"sub-{sub}/anat/sub-{sub}_T1w.nii.gz")
        t1 = t1.astype(np.float32)
        anats = [anatomy(t1, aff, fsavg, k) for k in OFFSETS]
        out["reg_r"] = [an["reg_r"] for an in anats]
    except zlib.error:
        t1 = None
        out["unreadable"].append("T1w")
    try:
        fmap, fa = load_nii(files, f"sub-{sub}/fmap/sub-{sub}_fieldmap.nii.gz")
        fmap = fmap.astype(np.float32)
        out["fmap_range"] = [float(fmap.min()), float(fmap.max())]
    except zlib.error:
        fmap = None
        out["unreadable"].append("fieldmap")
    runs, blank = {"aligned": {}, "deposited": {}}, None
    for task, run in RUNS:
        try:
            d, ea = load_nii(files, func_name(sub, task, run, "bold.nii.gz"))
        except zlib.error:
            out["unreadable"].append(f"{task} {run}")
            continue
        mean = d.mean(-1, dtype=np.float64).astype(np.float32)
        if task == "loc":                                   # the first functional run (Phase 3)
            out["epi_affine"] = ea
            masks = []
            for k in (OFFSETS if t1 is None else OFFSETS[:1]):
                epi = anatomy_from_epi(mean, ea, fsavg, k)
                masks.append({a: recall_mask(epi[a], a) for a in ATLASES})
            zero = masks[0]
            if t1 is not None:
                from_epi = masks[0]
                an = anats[0]
                co = Coregister(t1, aff, an["brain"], ea, mean)     # one alignment serves the masks of every seed
                E2T, p, spread = co.fit()
                first_version = [ants_epi_to_t1(mean, ea, t1, aff, anats[i]["brain"], OFFSETS[i]) for i in (0, 1)]
                w = co.w[::50]
                far = lambda A, B: float(np.linalg.norm(nib.affines.apply_affine(A, w) - nib.affines.apply_affine(B, w), axis=1).max())
                out["coreg"] = dict(mi=co.score(E2T), mi_header=co.score(np.eye(4)), mi_ants=[co.score(E) for E in first_version],
                                    contrast=tissue_contrast(mean, ea, an, aff, E2T),
                                    contrast_ants=[tissue_contrast(mean, ea, an, aff, E) for E in first_version],
                                    spread=max(spread), ants_apart=far(*first_version), from_header=far(E2T, np.eye(4)))
                to_epi = lambda labels: {a: recall_mask(sample_t1(labels[a], aff, E2T, ea, mean.shape), a) for a in ATLASES}
                masks = [to_epi(an["labels"]) for an in anats]
                zero = to_epi(anats[0]["labels_zero"])
                if fmap is not None:
                    out["unwarp_mi"] = distortion_check(co, p, mean, sample_t1(fmap, fa, np.eye(4), ea, mean.shape, 1))
                out["dice_epi_t1"] = dice(masks[0]["DK"], from_epi["DK"])
                del anats, an, co
            out["dice_seeds"] = [min(dice(masks[0][a], m[a]) for a in ATLASES) for m in masks[1:]]
            union = np.logical_or.reduce([m[a] for m in masks + [zero] for a in ATLASES])
            first = np.logical_or.reduce(list(masks[0].values()))[union]
            vox = np.argwhere(union).T.astype(float)
            rigid = Rigid(mean, nib.affines.voxel_sizes(ea))
            out["qc"] = dict(mean=mean, masks=[masks[0]["DK"], masks[1 + int(np.argmin(out["dice_seeds"]))]["DK"]])
'''+s[j:]
rep('    out["runs"] = {"aligned"','    out["zero"] = {a: zero[a][union][keep] for a in ATLASES}\n    out["runs"] = {"aligned"')
rep('sets = [(k, "aligned", m) for k, m in zip(OFFSETS, ser["masks"])]','''sets = [(k, "aligned", m) for k, m in zip(OFFSETS, ser["masks"])]
    sets.append(("zero", "aligned", ser["zero"]))''')
rep('or "deposited" (first seed)."""','''or, with the first seed,
    "deposited" for the images as in the files and "zero" for the mask of the first version's rule for labels."""''')
rep('not in ("runs", "masks", "first")','not in ("runs", "masks", "first", "zero")')
rep('''out["voxels"] = {a: int(m.sum()) for a, m in ser["masks"][0].items()}
''','''out["voxels"] = {a: int(m.sum()) for a, m in ser["masks"][0].items()}
        out["voxels_zero"] = {a: int(m.sum()) for a, m in ser["zero"].items()}
''')
open(p,'w').write(s)
E
python3 $TMPDIR/dev/patch3.py
cat > $TMPDIR/dev/t4.py <<'E'
import sys,time,os,pickle,resource
sys.path.insert(0,'entries/poppenk-2017')
import motmem as mm
if __name__=="__main__":
    f=mm.list_files(); ev=mm.load_events(f); t=time.time()
    R=mm.process_all(f,ev,sys.argv[1:]); print(time.time()-t,resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss/1e6)
    pickle.dump(R,open(os.environ['TMPDIR']+'/dev/R_test.pkl','wb'))
    for s in R:
        r=R[s]; print(s,round(r['seconds']),r['unreadable'],r.get('coreg'),r.get('unwarp_mi'),r.get('dice_epi_t1'),r.get('dice_seeds'),r.get('voxels'),r.get('voxels_zero'),r.get('dropped'),flush=True)
E
date -u; time executed/poppenk-2017/.venv/bin/python $TMPDIR/dev/t4.py 02 10 12 14
```

```
Thu Dec 31 08:56:39 UTC 2026
343.37034368515015 2.473812
02 188 ['T1w', 'fieldmap', 'prememory 1'] None None None [0.7874213836477988, 0.857461957280469, 0.7891328828828829, 0.7538591074936851] {'DK': 5592, 'Destrieux': 3538} {'DK': 5592, 'Destrieux': 3538} 0
10 339 [] {'mi': 0.40435338536662047, 'mi_header': 0.36172139294856476, 'mi_ants': [0.38815081340910745, 0.3808520506061205], 'contrast': -0.04042544960975647, 'contrast_ants': [-0.038717079907655716, -0.13422657549381256], 'spread': 24.445394051451828, 'ants_apart': 2.9793697276523923, 'from_header': 2.5988199997459986} [0.38658044102822076, 0.40215987769851513, 0.40643182165696556, 0.3981906964626595, 0.37936047809658113] 0.5110765177823016 [0.9586104951958611, 0.9523105360443623, 0.9519940915805022, 0.9204062788550323] {'DK': 3501, 'Destrieux': 2707} {'DK': 2895, 'Destrieux': 2326} 5
12 0 ['loc 1'] None None None None None None None
14 323 [] {'mi': 0.3359755853061948, 'mi_header': 0.2651844418210546, 'mi_ants': [0.31556980095349807, 0.2169102657575862], 'contrast': 0.2509979009628296, 'contrast_ants': [0.21003638207912445, -0.20493604242801666], 'spread': 0.6503472427807142, 'ants_apart': 11.62783300957934, 'from_header': 5.4149560957898215} [0.3278786564227075, 0.3363827868156021, 0.3388589123977932, 0.33454549403980777, 0.32659311388234147] 0.48711034408370185 [0.841819170139518, 0.8531367966924321, 0.8678286129266521, 0.8567288534685745] {'DK': 3460, 'Destrieux': 2725} {'DK': 2856, 'Destrieux': 2368} 0

real	5m47.813s
user	13m18.187s
sys	0m39.831s
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/poppenk-2017/motmem.py'
s=open(p).read()
a='spread=max(spread)'; assert s.count(a)==1
s=s.replace(a,'spread=spread')
open(p,'w').write(s)
E
date -u; executed/poppenk-2017/.venv/bin/python $TMPDIR/dev/t4.py 01 02 03 04 05 06 07 08 09 10 11 12 13 14 15 16 17 18 19 20 21 22 23 > $TMPDIR/dev/full.log 2>&1; mv $TMPDIR/dev/R_test.pkl $TMPDIR/dev/R_full.pkl; head -c 3000 $TMPDIR/dev/full.log; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/nb1.py <<'E'
import json
p='entries/poppenk-2017/reproduce_poppenk_2017.ipynb'
nb=json.load(open(p)); C={c['id']:c for c in nb['cells']}
src=lambda i:''.join(C[i]['source'])
def put(i,t): C[i]['source']=t.splitlines(True)
def rep(i,a,b):
    s=src(i); assert s.count(a)==1,(i,s.count(a),a[:70]); put(i,s.replace(a,b))
def after(i,new,kind,text,tags=None):
    k=[c['id'] for c in nb['cells']].index(i)
    c=dict(cell_type=kind,id=new,metadata={'tags':tags} if tags else {},source=text.splitlines(True))
    if kind=='code': c.update(execution_count=None,outputs=[])
    nb['cells'].insert(k+1,c); C[new]=c

# damaged files: size of the loss
rep('c006','bytes 0x20: {b.count(b\' \')} of {len(b)}; {e}")','bytes 0x20: {b.count(b\' \')} of {len(b)}, so about {len(b) / 255:.0f} bytes lost; {e}")')
# behaviour by participant
after('c004','c004a','code','''cell = ev.assign(cell=ev.task.map({"loc": "loc", "mot": "ph5", "prememory": "ph4", "postmemory": "ph6"}) + " " + ev.cond)
print("accuracy by participant and condition (no response = wrong)")
print(cell.groupby(["sub", "cell"]).acc.mean().unstack().round(3).to_string())
print("\\nmedian RT (ms) by participant and condition, answered trials")
print(cell[cell.answered].groupby(["sub", "cell"]).rt.median().unstack().round(1).to_string())
print("\\ntrials without a response, by participant and condition")
print((~cell.answered).groupby([cell["sub"], cell.cell]).sum().unstack().to_string())
print("\\nPhase 5, median RT (ms) within each run, answered trials")
m = cell[cell.answered & (cell.task == "mot")]
print(m.groupby(["sub", "cond", "run"]).rt.median().unstack(["cond", "run"]).round(1).to_string())
''',['sanity'])
rep('c015','overlap=r.get("dice_epi_t1"), seeds=r.get("dice_seeds")))','overlap=r.get("dice_epi_t1"), seeds=min(r["dice_seeds"]) if "dice_seeds" in r else np.nan))')
after('c015','c015a','code','''rows = []
for s in used:
    r = R[s]
    q = r.get("coreg")
    rows.append(dict(sub=s, reg_r=" ".join(f"{x:.2f}" for x in r["reg_r"]) if q else "-", dice=" ".join(f"{x:.2f}" for x in r["dice_seeds"]),
                     DK=r["voxels"]["DK"], DK_zero=r["voxels_zero"]["DK"], Destrieux=r["voxels"]["Destrieux"], Destr_zero=r["voxels_zero"]["Destrieux"],
                     **({} if q is None else dict(MI=q["mi"], MI_header=q["mi_header"], MI_ants=" ".join(f"{x:.3f}" for x in q["mi_ants"]),
                        contrast=q["contrast"], contrast_ants=" ".join(f"{x:.2f}" for x in q["contrast_ants"]), ants_apart=q["ants_apart"],
                        from_header=q["from_header"], starts=f"{sum(x < 1 for x in q['spread'])} of {len(q['spread'])}"))))
Q = pd.DataFrame(rows)
print(Q.round(3).to_string(index=False, na_rep="-"))
print("\\nreg_r: correlation of the T1w image with the registered fsaverage, under each seed; dice: overlap of the first seed's mask with those of the other four;")
print("DK, Destrieux: voxels in the mask; _zero: the same with labels filled only where the carried label is 0 (first version of this analysis);")
print("MI: mutual information of the mean EPI and the T1w image after the alignment used here, MI_header: with the positions the headers give,")
print("MI_ants: with the first version's alignment, under two seeds; contrast: grey minus white matter in the mean EPI, in SD (not optimized), same order;")
print("ants_apart: distance between the first version's two alignments (mm, largest over the head); from_header: distance of the alignment used from the headers' (mm);")
print("starts: how many of the other starting points end within 1 mm of the solution")
z = [R[s] for s in used if "coreg" in R[s]]
print("\\nparticipants with a T1w image:", len(z), "| alignment used has the higher MI than both of the first version's in", sum(r["coreg"]["mi"] > max(r["coreg"]["mi_ants"]) for r in z),
      "| the first version's were below the headers' in", sum(min(r["coreg"]["mi_ants"]) < r["coreg"]["mi_header"] for r in z), "| used, below the headers' in", sum(r["coreg"]["mi"] < r["coreg"]["mi_header"] for r in z))
print("higher grey-white contrast than the mean of the first version's two in", sum(r["coreg"]["contrast"] > np.mean(r["coreg"]["contrast_ants"]) for r in z), "of", len(z))
low = [min(r["dice_seeds"]) for r in z]
print("smallest Dice between seeds, T1w-based masks:", f"{min(low):.2f} to {max(low):.2f}, median {np.median(low):.2f}",
      "| first version's alignments apart by (mm):", f"{min(r['coreg']['ants_apart'] for r in z):.1f} to {max(r['coreg']['ants_apart'] for r in z):.1f}")
loss = {a: [1 - r["voxels_zero"][a] / r["voxels"][a] for r in z] for a in mm.ATLASES}
print("share of the mask lost with the first version's rule for labels:", {a: f"{min(v):.2f} to {max(v):.2f}" for a, v in loss.items()})
''',['sanity'])
rep('c016','(no unit given)")','(no unit given); a phase of pi over", round(1000 * np.pi / np.max(np.abs(fr)), 2), "ms gives that limit in rad/s")')
put('c020','''fig, ax = plt.subplots(7, 9, figsize=(13, 12.5))
for i, s in enumerate(used):
    q = R[s]["qc"]
    for j, z in enumerate((9, 17, 24)):
        a = ax[i % 7, 3 * (i // 7) + j]
        a.imshow(q["mean"][:, ::-1, z].T, cmap="gray")
        for m, c in zip(q["masks"], ("tab:orange", "tab:cyan")):
            if m[:, :, z].any():
                a.contour(m[:, ::-1, z].T, [0.5], colors=c, linewidths=0.6)
        a.set_axis_off()
        if j == 0:
            a.set_title(f"sub-{s}" + (" (EPI alone)" if "T1w" in R[s]["unreadable"] else ""), fontsize=8, loc="left")
fig.suptitle("Recall mask (Desikan-Killiany) on the localizer's mean image: orange, first seed; cyan, the seed least like it", fontsize=10)
plt.tight_layout()
plt.show()
''')
rep('c037','"BSR -2.41 (tolerance 0.241)")\njudged(','"BSR -2.41 (tolerance 0.241)")\njudged(') if False else None
s=src('c037'); k=s.index('print("\\nvariant, not among')
put('c037',s[:k]+'''print("\\nvariants, not among the criterion's readings: the mean of the two 5-target conditions' medians, and the median within each run averaged over the three runs")
per_run = lambda t, correct_only=False: (t[t.acc == 1] if correct_only else t[t.answered]).groupby(["sub", "run"]).rt.median().groupby("sub").mean()
two = lambda f: (f(five[five.cue]) + f(five[~five.cue])) / 2
v = {}
for part, only in (("all answered", False), ("correct only", True)):
    f, g = (lambda t: rt(t, only)), (lambda t: per_run(t, only))
    v[f"{part}, over the runs, mean of the two conditions"] = f(one) - two(f)
    v[f"{part}, per run, cues and lures"] = g(one) - g(five)
    v[f"{part}, per run, mean of the two conditions"] = g(one) - two(g)
    v[f"{part}, per run, cues only"] = g(one) - g(five[five.cue])
v = table("phase5-one-target-faster", v, "BSR -2.41 (tolerance 0.241)")
print("variants within tolerance under the claim's seed:", [n for n, x in v.items() if x[0] < -1.96 and near(x[0], -2.41, 0.241)])
''')
rep('c053','row("5 minus 1 target", gap(L))','''print("inside the paper's 95% intervals: 5 targets (-0.10 to 0.01)", bool(-0.10 <= L.lure_hard.mean() <= 0.01), "| 1 target (-0.15 to -0.02)", bool(-0.15 <= L.lure_easy.mean() <= -0.02))
row("5 minus 1 target", gap(L))''')
rep('c056','VARIANTS = {"images as deposited": ("deposited", used),','VARIANTS = {"images as deposited": ("deposited", used), "labels filled only where 0": ("zero", used),')
rep('c064','print("trials per participant and condition:", sorted({10 * n for n in runs_of.values()}))','print("trials per participant and condition, and number of participants:", {10 * n: sum(v == n for v in runs_of.values()) for n in (3, 2, 1)})')
rep('c086','show("variant: accuracy, answers after 2.5 s wrong", late, -1)','''show("variant: accuracy, answers after 2.5 s wrong", late, -1)
part = [greatest(late, -1) + any(greatest(t, 1) for t in T.values()) + any(greatest(v[k], -1) for v in P6.values()) for k in range(5)]
print("with that accuracy: measures, of 3, by registration seed:", part, "->", [{3: "reproduced", 0: "not reproduced"}.get(n, "partially reproduced") for n in part])''')
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
E
python3 $TMPDIR/dev/nb1.py; git diff --stat
```

```
Thu Dec 31 09:02:46 UTC 2026
2204.8619327545166 2.620872
01 447 [] {'mi': 0.42652387073970055, 'mi_header': 0.3982338565853114, 'mi_ants': [0.40940061560344887, 0.3212779778956689], 'contrast': -0.11949720233678818, 'contrast_ants': [-0.13724416494369507, -0.42588701844215393], 'spread': [0.5714624049563486, 0.7370687823674613, 0.662935380189728, 0.7361945061951547], 'ants_apart': 7.479752858040977, 'from_header': 1.7943960197629323} [0.41137667670853556, 0.4233925943309307, 0.42628951122450154, 0.4219570085848357, 0.4105326460474171] 0.5283567619970916 [0.9186838124054463, 0.9030660826509236, 0.9254070427868232, 0.9439606209769027] {'DK': 3365, 'Destrieux': 2641} {'DK': 2773, 'Destrieux': 2264} 0
02 197 ['T1w', 'fieldmap', 'prememory 1'] None None None [0.7874213836477988, 0.857461957280469, 0.7891328828828829, 0.7538591074936851] {'DK': 5592, 'Destrieux': 3538} {'DK': 5592, 'Destrieux': 3538} 0
03 421 ['fieldmap'] {'mi': 0.37673110467343973, 'mi_header': 0.34668433634931267, 'mi_ants': [0.28887244383547406, 0.3209366498892047], 'contrast': 0.05428600311279297, 'contrast_ants': [-0.2870939075946808, -0.19307062029838562], 'spread': [0.24690039482942863, 0.6967132951592061, 0.34084506164475437, 0.9123763110664915], 'ants_apart': 4.273857296572171, 'from_header': 4.007193345344755} None 0.5449385052034059 [0.9636894824707847, 0.9476961394769614, 0.8867420349434738, 0.8859088095729317] {'DK': 3033, 'Destrieux': 2402} {'DK': 2500, 'Destrieux': 2065} 1
04 400 ['fieldmap', 'mot 1', 'mot 3'] {'mi': 0.3612462629938694, 'mi_header': 0.3474155257143162, 'mi_ants': [0.35320547969180743, 0.3410019758921332], 'contrast': 0.13375112414360046, 'contrast_ants': [0.11560928076505661, 0.055192090570926666], 'spread': [0.2995430099185063, 0.47908266434018704, 0.6321682466228862, 0.6772259006743587], 'ants_apart': 3.834100494217467, 'from_header': 1.7591622482897067} None 0.49661266568483065 [0.9693174702567313, 0.9746895142273228, 0.9505443234836704, 0.8639670990192977] {'DK': 4108, 
[... 2 more lines not kept]
```

```
entries/poppenk-2017/motmem.py                    | 165 ++++++++++++++++------
 entries/poppenk-2017/reproduce_poppenk_2017.ipynb | 116 ++++++++++++---
 2 files changed, 220 insertions(+), 61 deletions(-)
```

**Agent**

The run took 37 minutes, which fits the limits. Now I'm running the notebook's cells on the cached images to see what the corrected masks do to the outcomes.

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/runnb.py <<'E'
import json,sys,os,io,contextlib,re
E='entries/poppenk-2017/'
sys.path.insert(0,E); T=os.environ['TMPDIR']+'/dev/'
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, pickle
nb=json.load(open(E+'reproduce_poppenk_2017.ipynb')); g={}
skip={'c006','c012'}
R=pickle.load(open(T+'R_full.pkl','rb'))
g['_R']=R
with open(T+'out.txt','w') as f:
    for i,c in enumerate(nb['cells']):
        if c['cell_type']!='code' or c['id'] in skip: continue
        s=''.join(c['source']).replace('R = mm.process_all(files, ev)','R = _R').replace('plt.show()',f'plt.savefig("{T}fig_{c["id"]}.png",dpi=80)')
        b=io.StringIO()
        with contextlib.redirect_stdout(b): exec(s,g)
        f.write(f"\n##### [{i}] {c['id']} {c['metadata'].get('tags')}\n"+b.getvalue())
E
time executed/poppenk-2017/.venv/bin/python $TMPDIR/dev/runnb.py; cd $TMPDIR/dev; grep -n '^#####' out.txt; awk '/ c015 /{p=1} / c022 /{p=0} p' out.txt; awk '/ c037 /{p=1} / c040 /{p=0} p' out.txt
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; awk '/ c050 /{p=1} / c064 /{p=0} p' out.txt | grep -v 'by participant'
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; awk '/ c064 /{p=1} / c068 /{p=0} p' out.txt | grep -v 'by participant';awk '/ c080 /{p=1} p' out.txt | grep -v 'by participant'
```

```
real	0m19.097s
user	0m17.622s
sys	0m1.129s
2:##### [1] c001 None
334:##### [3] c003 ['sanity']
387:##### [5] c004a ['sanity']
497:##### [9] c008 ['finding-missing-behaviour']
503:##### [10] c009 ['finding-onset-undocumented']
509:##### [11] c010 ['finding-rt-units']
515:##### [14] c013 ['finding-late-responses']
522:##### [16] c015 ['sanity']
557:##### [17] c015a ['sanity']
593:##### [18] c016 ['finding-bold-processing']
603:##### [20] c018 ['sanity']
616:##### [22] c020 None
618:##### [24] c022 None
620:##### [27] c025 ['claim:fig2a-localizer-accuracy-at-goal']
633:##### [30] c028 ['claim:fig2b-phase5-accuracy-at-goal']
646:##### [33] c031 ['claim:fig2a-localizer-one-target-more-accurate']
657:##### [36] c034 ['claim:fig2b-phase5-one-target-more-accurate']
[... 138 more lines not kept]
```

```
##### [52] c050 ['claim:classifier-above-chance']
                          reading  n   mean     sd     min    max  BSR        seeds
          DK / mean kept / volume 21 0.1452 0.1037 -0.0556 0.3507 6.57 6.57 to 7.52
           DK / mean kept / trial 21 0.2083 0.1208  0.0312 0.4375 8.04 7.61 to 8.15
       DK / mean removed / volume 21 0.1427 0.1016 -0.0521 0.3472 6.59 6.59 to 7.21
        DK / mean removed / trial 21 0.2113 0.1165  0.0312 0.4375 8.47 7.38 to 8.47
           DK / z-scored / volume 21 0.1536 0.1000 -0.0278 0.3438 7.20 7.20 to 7.76
            DK / z-scored / trial 21 0.2143 0.1305 -0.0312 0.4375 7.70 7.32 to 7.80
   Destrieux / mean kept / volume 21 0.1391 0.1027 -0.0208 0.3403 6.37 6.28 to 7.10
    Destrieux / mean kept / trial 21 0.2098 0.1391  0.0000 0.4688 7.07 6.46 to 7.18
Destrieux / mean removed / volume 21 0.1434 0.1030 -0.0347 0.3472 6.54 6.54 to 7.12
 Destrieux / mean removed / trial 21 0.2054 0.1514 -0.0625 0.4688 6.37 6.37 to 7.77
    Destrieux / z-scored / volume 21 0.1465 0.1009  0.0278 0.3646 6.82 6.82 to 7.85
     Destrieux / z-scored / trial 21 0.2217 0.1340  0.0312 0.4375 7.77 7.66 to 8.21
paper: accuracy 0.58, 95% CI 0.54 to 0.63 (tolerance 0.045), BSR 3.18 (tolerance 0.318); means above are accuracy minus 0.5
mean accuracy under the five registration seeds: {'DK / mean kept / volume': '0.645 0.644 0.643 0.647 0.646', 'DK / mean removed / volume': '0.643 0.646 0.643 0.646 0.645', 'DK / z-scored / volume': '0.654 0.655 0.655 0.656 0.653', 'Destrieux / mean kept / volume': '0.639 0.636 0.647 0.646 0.642', 'Destrieux / mean removed / volume': '0.643 0.644 0.646 0.646 0.643', 'Destrieux / z-scored / volume': '0.646 0.654 0.654 0.659 0.652'}
participants above 0.5: 20 of 21
95% interval of the mean, same reading: [0.603 0.689]
chance level of the procedure: labels shuffled among trials, mean over participants, 20 shuffles: 0.483 (0.462 to 0.506)
mean accuracy per volume with 20 random assignments of trials to folds: {'DK / mean kept': 
[... 149 more lines not kept]
```

```
##### [66] c064 ['claim:classifier-trialwise-normality']
                                reading  p_cue5        seeds  p_cue1       seeds_  BSR_cue5      seeds__  BSR_cue1      seeds___ below_05
           DK / mean kept / word / TR 9   0.333 0.33 to 0.40   0.586 0.48 to 0.60     4.514 4.36 to 5.61     9.204  8.03 to 9.20     4, 0
           DK / mean kept / word / TR 8   0.279 0.28 to 0.36   0.570 0.46 to 0.60     4.015 4.02 to 5.19     8.407  8.07 to 9.69     4, 1
          DK / mean kept / trial / TR 9   0.376 0.38 to 0.44   0.485 0.46 to 0.55     4.204 4.20 to 5.73     8.251  7.22 to 8.74     4, 0
          DK / mean kept / trial / TR 8   0.392 0.39 to 0.47   0.469 0.45 to 0.50     4.756 4.76 to 5.51     8.251  7.26 to 8.88     6, 0
        DK / mean removed / word / TR 9   0.372 0.37 to 0.46   0.599 0.53 to 0.65     5.121 5.05 to 6.71     8.808  8.77 to 9.37     2, 0
        DK / mean removed / word / TR 8   0.333 0.33 to 0.42   0.590 0.52 to 0.63     4.963 4.96 to 6.06     8.712  8.48 to 9.59     2, 0
       DK / mean removed / trial / TR 9   0.349 0.35 to 0.43   0.491 0.48 to 0.53     4.133 4.13 to 5.01     7.334  6.78 to 7.96     7, 0
       DK / mean removed / trial / TR 8   0.387 0.39 to 0.44   0.509 0.50 to 0.54     4.542 4.54 to 5.37     8.504  7.30 to 8.75     5, 0
            DK / z-scored / word / TR 9   0.470 0.41 to 0.51   0.550 0.55 to 0.61     6.245 5.91 to 8.41     7.826  7.77 to 9.18     0, 1
            DK / z-scored / word / TR 8   0.558 0.47 to 0.56   0.526 0.50 to 0.57     7.924 6.97 to 8.88     7.396  7.40 to 8.39     0, 1
           DK / z-scored / trial / TR 9   0.464 0.42 to 0.49   0.588 0.54 to 0.59     6.502 5.66 to 6.85     8.591  7.84 to 9.70     1, 1
           DK / z-scored / trial / TR 8   0.478 0.45 to 0.50   0.621 0.58 to 0.62     6.352 6.35 to 6.97    10.267 7.93 to 10.27     2, 1
    Destrieux / mean kept / word / TR 9   0.443 0.44 to 0.49   0.427 0.35 to 0.46     6.016 6.02 to 6.83     5.126  4.85 to 5.91     3, 4
    Destrie
[... 106 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude/dev/fig_c020.png"
}
```

```
File does not exist. Note: your current working directory is
```

**Agent calls Bash**

```bash
echo $TMPDIR; ls $TMPDIR/dev/*.png; awk '/ c013 /{p=1} / c015 /{p=0} p' $TMPDIR/dev/out.txt; python3 - <<'E'
import yaml,re,os
s=open(os.environ['TMPDIR']+'/dev/out.txt').read()
for c in re.split(r'\n##### ',s):
    if 'c004a' in c[:20]: print(c[:3000])
E
grep -n "Time\|runtime" -i docs/agents/*revise* 2>/dev/null | head; ls docs/agents; ls schemas; date -u
```

```
/tmp/claude-1001
/tmp/claude-1001/dev/fig_c020.png
/tmp/claude-1001/dev/fig_c056.png
##### [14] c013 ['finding-late-responses']
display duration in the memory tests: 2.515 s (the paper gives participants 3 s to choose)
Phase 6 answers after 2.5 s: 31 | scored correct in `acc`: 19
acc as in the file: 5 targets - omitted -0.42, 1 target - omitted -0.67, 5 - 1 targets 0.36
answers after 2.5 s counted wrong: 5 targets - omitted -1.45, 1 target - omitted -0.94, 5 - 1 targets -0.3
paper: -1.47, -0.95, -0.29

[5] c004a ['sanity']
accuracy by participant and condition (no response = wrong)
cell  loc lure_easy  loc lure_hard  loc targ_easy  loc targ_hard  ph4 easy  ph4 hard  ph4 omit  ph5 lure_hard  ph5 targ_easy  ph5 targ_hard  ph6 easy  ph6 hard  ph6 omit
sub                                                                                                                                                                      
01            0.625          0.750          0.875          0.750       0.7       0.8       0.7          0.800          1.000          0.800       0.8       0.8       0.7
02            0.875          0.750          0.875          0.750       0.5       0.7       0.6          0.800          0.867          0.800       0.6       0.8       0.5
03            1.000          1.000          1.000          0.750       0.2       0.4       0.5          1.000          1.000          0.867       0.4       0.4       0.6
04            1.000          0.875          1.000          1.000       0.9       1.0       0.9          0.933          1.000          0.933       1.0       0.9       1.0
05            0.875          1.000          1.000          0.875       0.8       0.7       0.9          0.933          0.967          0.933       0.6       0.8       0.9
06            0.875          0.750          1.000          1.000       0.7       0.3       0.6          0.933          0.967          0.800       0.8       0.7       0.7
[... 32 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/dev/fig_c020.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
python3 - <<'E'
import json
d=json.load(open('schemas/attempt.schema.json'))
def find(o,k):
    if isinstance(o,dict):
        for a,b in o.items():
            if a==k: print(json.dumps(b,indent=1)[:5000])
            find(b,k)
    elif isinstance(o,list):
        for x in o: find(x,k)
find(d,'verifications')
E
grep -n "Phase 5\|bounded\|gave$" /dev/null; grep -oE "stationary|cue onset[^.]*\." paper/*.txt | head
```

Result: not kept, because it reads the paper's text.

**Agent**

The masks follow the cortex in all 21 participants, and the two seeds mostly coincide. Now I'm updating the conclusions, summary, README and entry file, then starting the clean run.

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/nb2.py <<'E'
import json,re
B='entries/poppenk-2017/'
p=B+'reproduce_poppenk_2017.ipynb'
nb=json.load(open(p)); C={c['id']:c for c in nb['cells']}
src=lambda i:''.join(C[i]['source'])
def put(i,t): C[i]['source']=t.splitlines(True)
def rep(i,a,b):
    s=src(i); assert s.count(a)==1,(i,s.count(a),a[:70]); put(i,s.replace(a,b))
def after(i,new,text):
    k=[c['id'] for c in nb['cells']].index(i); c=dict(cell_type='markdown',id=new,metadata={},source=text.splitlines(True)); nb['cells'].insert(k+1,c); C[new]=c
after('c006','c006a','''No repair was attempted. Each file has lost thousands of bytes or more at unknown places, a gzip stream cannot be picked up
again after a lost byte, and the one checksum it holds covers the whole file, so it could not confirm a repair in part.''')
put('c014','''## Images

For each participant: fsaverage is registered to the T1w image and its parcellations give the recall mask, limited to the
T1w image's grey matter; the mean image of the localizer run (the first functional run) is aligned to the T1w image;
every volume of the six runs is realigned to that mean image; the mask's voxels are high-pass filtered (160 s) and
despiked. The classifier is then fitted under every reading the criteria name. `motmem.py` holds each step and says
where its parameters come from. The registration of fsaverage samples the images at random, so the masks are made under
five seeds, and the classifier is fitted with each. This cell takes most of the notebook's time.

Two steps were corrected after the first review of this analysis, on the quality of the alignment alone and before any
result was computed with them. The first version aligned the EPI to the T1w image with a routine whose result moved by
millimetres with the seed; it is replaced by one that starts from several positions and keeps the best match. The first
version also dropped grey-matter voxels that landed on fsaverage's white-matter or ventricle labels; they now take the
nearest grey label. The second table compares both versions.''')
after('c015a','c015b','''The alignment used matches the T1w image better than both of the first version's in every participant, also on the contrast
between grey and white matter, which it does not optimize. The first version's alignment was in some participants worse
than the position the headers give. Masks made under different seeds now overlap by a Dice of 0.65 to 0.95 (median 0.89).
The lowest are those of sub-06 and sub-21, where the registration of fsaverage is clearly poorer under some seeds
(`reg_r`). The first version's rule for labels made the masks 12 to 20% smaller. The two masks made from the EPI alone
are larger than the others and cover white matter and fluid as well as cortex.''')
put('c017','''The deposited BOLD files hold negative values, and in some participants fractional ones, which a scanner's magnitude
images do not have; so they have been resampled, which the dataset does not say. The match to the T1w image is on average best with no
further distortion correction, and falls on both sides of it: no further shift is better than the shifts next to it in 12
and in 14 of 14 participants. The fieldmap's limits are those of a phase of pi over 2.46 ms in rad/s, a usual echo time
difference at 3 T, so its unit is probably rad/s. This is consistent with images already corrected for motion and
distortion; it does not prove it. They are not high-pass filtered: much of their variance is slower than 1/160 Hz. No distortion correction is applied
here. The runs of one participant are 1 to 3 mm apart, so every volume is realigned to the localizer's mean image, as the
paper did; results without this step are shown as a variant (`deposited`).''')
rep('c019','the runs listed as "others" are those where it does not place the trials within one volume.','the runs listed as "others", 0 to 2 of each kind, are those where it does not place the trials within one volume, so for\nthem the shared clock rests on the check over participants.')
rep('c035','and the outcome would be partially reproduced.','so on those readings alone the claim would be only partially reproduced.')
put('c038','''**Result: partially reproduced.** Responses are faster with 1 target (by 43 ms), but the criterion's readings give a weaker ratio than the paper's -2.41: -1.98 at most (all answered trials, cues only), just beyond the threshold, and -1.95 with lures included. The mean of the two 5-target conditions' medians, the reading adopted for accuracy above, gives -1.89 when the medians are taken over the three runs, as the criterion has it. The outcome turns on a detail the paper does not state: with the median taken within each run and averaged over the runs, the ratio is -2.41 for cue trials and -2.40 for the mean of the two conditions, both within tolerance, and the claim would be reproduced. The criterion says "over the three runs", so these stay variants, and a reader is asked whether it should list them.''')
put('c051','''**Result: partially reproduced; the classifier is above chance, and more accurate than the paper reports.** Mean accuracy is 0.64 to 0.65 per volume and 0.71 to 0.72 per trial, with ratios of 6.4 to 8.5, against the paper's 0.58 and 3.18, so no reading is within tolerance. Shuffled labels give 0.483 on average, so the procedure is not biased upwards. Accuracy is above 0.5 in 20 of 21 participants. The registration seed, realignment, the assignment of trials to folds and the two EPI-based masks change mean accuracy by less than 0.05.''')
put('c054','''**Result: reproduced.** On lure trials held-out evidence is -0.194 with 5 targets and -0.190 with 1, BSR -0.09. No reading of scaling or labels exceeds 0.51 in size under any seed. Both means are further from zero than the paper's -0.04 and -0.08 and outside its 95% intervals. The absence depends on the measure: with evidence normalized to the word's onset, a variant, the ratio is 2.04 (1.74 to 2.08 over the seeds), more evidence with 5 targets.''')
put('c059','''**Result: not reproduced, and the outcome depends on the registration seed.** With the DK labels evidence is higher with 1 target than with 5 in all 12 combinations, as in the paper, and with the Destrieux labels in 8 of 12, but no ratio reaches 1.96: the largest is 1.66 (paper 2.05). Under two of the four other seeds one combination (DK labels, voxel means kept, TR 0 at the word, window to TR 8) exceeds 1.96 and is within tolerance, which would make the claim reproduced; under the remaining two none does. The first version's rule for labels gives 1.03 to 1.35. This is weak evidence against the paper: the direction agrees with DK labels, the mask is a substitute for FreeSurfer's, and two participants and five Phase 5 runs of others are missing.''')
put('c062','''**Result: partially reproduced; both effects are present, and one is stronger than the paper reports.** Evidence on lures is lower than on cues in all 24 combinations and under every seed, with ratios of -4.44 to -5.42 against cues with 5 targets (paper -3.95) and -3.91 to -4.68 against cues with 1 target (paper -4.48). The first is never within tolerance, under any seed. With only the 17 participants who have three readable runs the ratios are -3.70 and -3.29.''')
put('c065','''**Result: partially reproduced.** Mean Shapiro-Wilk p-values are 0.28 to 0.56 with 5 targets (paper 0.48) and 0.38 to 0.62 with 1 target (paper 0.37), and every ratio against 0.05 is above 4. So on average the values do not depart from normality, but no combination matches the four numbers, under any seed. The result does not support the paper's inference against all-or-none recall, because the test can hardly tell the two apart: 30 values drawn from a normal distribution give a mean p of 0.494, and an equal mixture of two normals two standard deviations apart gives 0.472. Four participants have only 10 or 20 trials per condition, which weakens the test further.''')
put('c081','''**Result: not reproduced.** Evidence is lower after 5 targets than for omitted cues in all 12 combinations and under every seed, the paper's direction, but never significantly: the ratio is -1.24 to -1.58 with the DK labels (paper -2.58) and -0.16 to -0.75 with the Destrieux labels, and -1.62 at most over all seeds. With DK labels and voxel means kept the difference is -0.059, with a 95% interval of -0.152 to 0.039. The first version's rule for labels gives -1.77. This is weak evidence against the paper: the mask is a substitute for FreeSurfer's, and three participants are missing, because their localizer or Phase 6 file cannot be read, so the test has less power than the paper's.''')
put('c084','''**Result: reproduced.** The ratios are -0.36 for 1 target against omitted cues (paper -1.47) and 0.26 for 5 against 1 target (paper -0.72). No reading exceeds 1.29 in size under any seed. With 20 participants the test has less power than the paper's, and as the 5-target difference is not significant here either, this absence says little about a difference between the conditions.''')
put('c087','''**Result: partially reproduced.** Weakening is greatest after 5 targets for RT (157 against 137 ms) and, in 6 of 12 readings, for classifier evidence, but not for accuracy, where the drop is 0.013 after 5 targets and 0.022 after 1. The evidence part is unstable: under the other registration seeds it holds in 5, 2, 4 and 8 of 12 readings. When the answers given after 2.5 s are counted as wrong, the drops in accuracy are 0.043 and 0.035, all three measures agree with the paper, and the claim would be reproduced under all five seeds. The authors probably scored accuracy that way, since it gives their three accuracy ratios (`finding-late-responses`) and the display lasted 2.5 s, but the criterion does not name it, so it stays a variant.''')
s=src('c088')
def r2(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
def common(r):
    r('Not reproduced (right direction, not significant; depends on the seed)','Not reproduced (right direction with one atlas, not significant; depends on the seed)')
    r('Partially reproduced (one ratio stronger than reported; depends on the seed)','Partially reproduced (one ratio stronger than reported)')
    r('| Phase 5: faster with 1 target | Partially reproduced |','| Phase 5: faster with 1 target | Partially reproduced (the paper\'s value with medians taken per run) |')
    r('| Phase 6: less classifier evidence after 5 targets | Not reproduced |','| Phase 6: less classifier evidence after 5 targets | Not reproduced (right direction, not significant) |')
    r('| Weakening numerically greatest after 5 targets | Partially reproduced |','| Weakening numerically greatest after 5 targets | Partially reproduced (all three measures if late answers count as wrong) |')
    r('''The registration draws samples at
  random, and masks made with different seeds overlap only in part (Dice down to 0.36), so every classifier result is
  given under five seeds.''','''The registration draws samples at
  random, and masks made with different seeds differ somewhat (smallest Dice 0.65 to 0.95 per participant), so every
  classifier result is given under five seeds. The two classifier effects not found here are therefore weak evidence
  against the paper.''')
    r('''The paper does not state the scaling of voxels, the labels behind the named gyri, the volume called TR 0 or how the
  5-target conditions are combined. Each was run under the readings shown.''','''The paper does not state the scaling of voxels, the labels behind the named gyri, the volume called TR 0, how the
  5-target conditions are combined, whether medians are taken per run, or how answers after 2.5 s are scored. Each was run
  under the readings shown.''')
common(r2); put('c088',s)
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
s=open(B+'README.md').read(); common(r2)
r2('- `motmem.py`: loading, the recall mask, realignment,','- `motmem.py`: loading, the recall mask, alignment and realignment,')
open(B+'README.md','w').write(s)
s=open(B+'entry.yaml').read(); r2('runtime_minutes: 42','runtime_minutes: 42') ; open(B+'entry.yaml','w').write(s)
E
python3 $TMPDIR/dev/nb2.py
grep -nE "—|\brather\b" entries/poppenk-2017/*.{md,py,ipynb,yaml}; grep -oE '"id": "[^"]*"' entries/poppenk-2017/*.ipynb | sort | uniq -d
sed -n 5,12p entries/poppenk-2017/motmem.py; executed/poppenk-2017/.venv/bin/python $TMPDIR/dev/runnb.py && echo ok; date -u; python tools/entry.py --help | tail -20
```

```
- "paper": the passage named (doi:10.1162/jocn_a_01132);
- "substitute": a step the paper made with FreeSurfer v5.1 or AFNI, which cannot be installed from a
  locked Python environment, made here another way;
- "standard": a usual choice for a detail that is not expected to change a result.

Files are read into memory from the address the archive pins to the snapshot; nothing is written to disk.
"""
import os
ok
Thu Dec 31 09:41:21 UTC 2026
script itself. The entry's own dependencies come only from its lock file.

positional arguments:
  {lock,check,run,all,handover,upgrade-python,hash}
  entry                 the entry directory, e.g.
                        entries/000582-sargolini-2006; `check` takes several

options:
  -h, --help            show this help message and exit
  --output-dir OUTPUT_DIR
[... 10 more lines not kept]
```

**Agent**

Before the 40-minute clean run, I'm updating the attempt record and the reader question, since the entry check reads them too.

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/rec.py <<'E'
import json,re,yaml,sys
B=''
p=B+'entries/poppenk-2017/reproduce_poppenk_2017.ipynb'
s=open(p).read()
for a,b in (("The first version's rule for labels gives 1.03 to 1.35.","The first version's rule for labels gives 1.03 to 1.35 (DK labels, voxel means kept)."),
            ("The first version's rule for labels gives -1.77.","The first version's rule for labels gives -1.77 for the same reading.")):
    assert s.count(a)==1; s=s.replace(a,b)
open(p,'w').write(s)
rp=B+'attempts/poppenk-2017-01.yaml'
raw=open(rp).read(); d=yaml.safe_load(raw)
O={o['claim']:o for o in d['outcomes']}
MASK=("The recall mask comes from fsaverage's Desikan-Killiany and Destrieux parcellations, registered to each participant's T1w image and limited to its grey matter, in place of a FreeSurfer v5.1 segmentation with manual checks. A grey-matter voxel that lands on a white-matter, ventricle or empty label takes the nearest grey label within 3 mm. For sub-02 and sub-16, whose T1w files cannot be decompressed, the mask was made from the mean EPI alone and is larger and coarser, covering some white matter and fluid.")
MOT=("The deposited images appear to be motion and distortion corrected already, and their match to the T1w image is on average best with no further distortion correction. Every volume was realigned once more to the localizer's mean image, and no distortion correction was applied. The high-pass filter and AFNI's despiking rule were applied in Python.")
SEED=("The registration of fsaverage draws image samples at random, so the masks were made under five seeds (the seed of classifier-above-chance plus 0, 1000, 2000, 3000 and 4000), at 3 mm, and each was paired with the bootstrap seed of the same offset. The masks of the first seed overlap those of the others by a Dice of 0.65 to 0.95 at the least, by participant (0.73 and 0.75 for the two made from the EPI).")
REV=("After verification round 1 the alignment of the EPI to the T1w image was replaced, because its result moved by up to 11.6 mm with the seed, and the rule that fills labels was corrected, because it dropped 12 to 20% of the mask. Both changes were chosen on the quality of the alignment and the masks, before any result was computed with them.")
for o in d['outcomes']:
    v=o.get('deviations')
    if not v: continue
    n=[]
    for x in v:
        if x.startswith('The recall mask comes'): x=MASK
        elif x.startswith('The deposited images appear'): x=MOT
        elif x.startswith('The registration draws'): n.append(SEED); x=REV
        n.append(x)
    o['deviations']=n
def note(c,t,**k): O[c]['notes']=t; O[c].update(k)
note('fig2b-phase5-one-target-more-accurate',O['fig2b-phase5-one-target-more-accurate']['notes'].replace('With the last two alone the outcome would be partially reproduced, as the effect is stronger than the tolerance allows.','Pooling the trials, or using cues only, gives only a partial result, as the effect is then stronger than the tolerance allows.'))
assert 'only a partial result' in O['fig2b-phase5-one-target-more-accurate']['notes']
note('phase5-one-target-faster',"Participants are 43 ms faster with 1 target. The criterion's readings give BSR -1.95 (all answered, cues and lures), -1.98 (all answered, cues only), -1.38 and -1.77 (correct only), against -2.41 (tolerance 0.241), so one reading is just beyond -1.96 and none within tolerance. The mean of the cue and lure medians, the reading adopted for Phase 5 accuracy, gives -1.89 with medians over the three runs. With the median taken within each run and averaged over the runs the ratio is -2.41 for cue trials, -2.40 for the mean of the two conditions and -2.04 for all 5-target trials, so the claim would be reproduced. The paper does not say which was done, and the criterion says \"over the three runs\", so these are variants. A reader is asked whether the criterion should list them (questions/poppenk-2017.yaml). Question for the paper's authors: was the median taken within each run? Over five seeds the cues-only ratio is -2.00 to -1.98.")
note('classifier-above-chance',"The classifier is above chance and more accurate than the paper reports, so no reading is within tolerance of 0.58 and 3.18. With DK labels, voxel means kept and each volume scored, mean accuracy is 0.645 (95% interval 0.603 to 0.689) and BSR 6.57; the 12 readings give 0.64 to 0.65 per volume and 0.71 to 0.72 per trial, with BSR 6.4 to 8.5. 20 of 21 participants are above 0.5. Shuffled labels give 0.483. Random assignment of trials to folds gives 0.66 to 0.69 per volume. Without the two masks made from the EPI, 0.656 and BSR 7.02. The outputs do not show why the accuracy is higher than the paper's. Over five seeds the measured accuracy is 0.643 to 0.647 and the ratio 6.57 to 7.52.",measured=[0.645,6.57])
note('classifier-insensitive-to-load-on-lures',"BSR -0.09 for 5 minus 1 target (paper 1.14), mean held-out evidence -0.194 with 5 targets and -0.190 with 1 (paper -0.04 and -0.08), both outside the paper's 95% intervals. The other readings of scaling and labels give -0.41 to -0.01. The absence depends on the measure. Evidence normalized to the word's onset, 4 to 18 s, a variant the criterion names, gives 2.04, significantly more evidence with 5 targets (1.74 to 2.08 over the seeds). Over five seeds the main ratio is -0.34 to -0.09.")
v=O['classifier-insensitive-to-load-on-lures']['deviations']; assert v[-1].startswith('The classifier reading is the one')
v[-1]="The classifier reading is the one whose accuracy is nearest the paper's, as the criterion says. It is Destrieux labels with voxel means kept under the claim's seed and two of the others, and DK labels with means kept or removed under the other two."
note('fig3b-classifier-load',"With DK labels evidence is higher with 1 target than with 5 in all 12 combinations, the paper's direction, and with Destrieux labels in 8 of 12, but no BSR is above 1.96; they are -0.48 to 1.66 (paper 2.05). The measured value is for the first reading listed (DK labels, voxel means kept, TR 0 at the word, window to TR 9). Under the five seeds it is 1.51, 1.51, 1.84, 1.56 and 1.76. Under the third and fifth seeds one combination (DK labels, means kept, TR 0 at the word, window to TR 8) is above 1.96 and within tolerance, which would give reproduced; under the other three none is above 1.96. The result therefore depends on small differences in the mask. It is weak evidence against the paper, because the mask is a substitute for FreeSurfer's and participants and runs are missing. With only the 17 participants with three readable runs, BSR is 0.99 to 1.21 (DK, means kept). With the first version's rule for labels it is 1.03 to 1.35. Questions for the paper's authors: how were voxels scaled, which FreeSurfer labels made the recall mask, and which volume is TR 0?",measured=1.51)
v=O['fig3b-classifier-load']['deviations']; assert v[-1].startswith('Two earlier full runs')
v[-1]="Two full runs made before verification, with the registration at 2 mm and its seed not fixed, gave reproduced for this claim, under Desikan-Killiany labels only. The registration was then seeded so that the results repeat, and made at 3 mm so that five seeds fit the running time. Both changes were decided before their results were seen."
note('fig3b-classifier-lures-lower',"Evidence on lures is lower than on cues in all 24 combinations and under all five seeds, with both BSRs below -1.96. Against cues with 5 targets the ratio is -4.44 to -5.42, stronger than the paper's -3.95 (tolerance 0.395) in every combination; against cues with 1 target it is -3.91 to -4.68 (paper -4.48, tolerance 0.448). The measured values are for DK labels, voxel means kept, TR 0 at the word, window to TR 9. Under the five seeds they are -4.76, -4.92, -5.14, -4.70 and -4.76 against 5 targets, and -4.33, -4.34, -4.68, -4.28 and -4.28 against 1 target. No combination has both ratios within tolerance under any seed. With the 17 participants with three readable runs they are -3.70 and -3.29.",measured=[-4.76,-4.33])
O['fig3b-classifier-lures-lower'].pop('seed_sensitive')
note('classifier-trialwise-normality',"Mean Shapiro-Wilk p-values are 0.28 to 0.56 (cue, 5 targets) and 0.38 to 0.62 (cue, 1 target) over the 24 combinations, and all BSRs against 0.05 are above 4, so both are well above the cutoff; no combination has all four values within tolerance, under any seed. Measured values are for DK labels, voxel means kept, TR 0 at the word, window to TR 9. Over five seeds they are 0.33 to 0.40, 0.48 to 0.60, 4.36 to 5.61 and 8.03 to 9.20. The result does not support the paper's inference against all-or-none recall. In a simulation, 30 normal values give a mean p of 0.494 and an equal mixture of two normals two standard deviations apart 0.472, so the test has almost no power against such a mixture.",measured=[0.333,0.586,4.51,9.2])
v=O['classifier-trialwise-normality']['deviations']; assert v[-1].startswith('Participants with unreadable')
v[-1]="Four participants with unreadable Phase 5 runs have 10 (one) or 20 (three) trials per condition in place of 30."
note('fig4d-classifier-five-targets-reduced',"No combination of readings is below -1.96, under any seed. The direction agrees with the paper in all 12 combinations under every seed. With DK labels BSR is -1.58 to -1.24 (paper -2.58); with Destrieux labels -0.75 to -0.16. Measured value for DK labels, voxel means kept, window to TR 4, with a mean difference of -0.059 and a 95% interval of -0.152 to 0.039. With the first version's rule for labels it is -1.77. The change from Phase 4 gives -0.32 (17 participants). This is weak evidence against the paper, because the mask is a substitute for FreeSurfer's and the test, with 20 participants in place of 23, has less power than the paper's. Over five seeds the measured ratio is -1.34 to -0.79.",measured=-1.24)
note('fig4d-classifier-other-no-difference',"BSR -0.36 for 1 target against omitted cues (paper -1.47) and 0.26 for 5 against 1 target (paper -0.72); mean differences -0.017 and 0.010. No other reading exceeds 1.29 in size under any seed. The test has less power than the paper's, and the 5-target difference is not significant here either, so the absence carries little weight.")
note('fig4-weakening-greatest-five-targets',"Weakening is greatest after 5 targets for RT (157 against 137 ms, median) and for classifier evidence in 6 of 12 readings, but not for accuracy (a drop of 0.013 after 5 targets and 0.022 after 1). Counting the answers given after 2.5 s as wrong, the drops in accuracy are 0.043 and 0.035, all three measures agree with the paper, and the claim would be reproduced under all five seeds. The authors probably scored accuracy so, but the criterion does not name it. Under the five seeds the evidence part holds in 6, 5, 2, 4 and 8 of the 12 readings, and the outcome is the same.")
F=d['findings']
def ff(i,a,b):
    assert F[i]['statement'].count(a)==1,(i,a); F[i]['statement']=F[i]['statement'].replace(a,b)
ff(0,'so bytes have been lost and the files cannot be repaired.','so bytes have been lost, thousands or more in each file, at places that are not known. No repair was attempted.')
ff(6,'They match the T1w images no better after a further fieldmap correction, which','They match the T1w images best, on average, without a further fieldmap correction, which')
ff(6,'The fieldmaps have no unit, echo times or phase-encoding polarity.','The fieldmaps have no unit, echo times or phase-encoding polarity; their limits of about 1277 fit rad/s and an echo time difference of 2.46 ms.')
ff(8,"has the paper's direction in all 24 combinations run here but is significant only for one of five registration seeds, and then only with Desikan-Killiany labels, so the exact mask matters.","has the paper's direction in 20 of 24 combinations run here but is significant only for two of five registration seeds, and then only with Desikan-Killiany labels, so the exact mask matters.")
ff(9,'and -2.41 against -2.41), while pooling the trials gives 7.05 and -1.98.','and -2.41 against -2.41), while pooling the trials gives 7.05, and medians over the three runs give -1.98.')

def tab():
    t={}
    for l in open(B+'transcripts/poppenk-2017/verifier-1-report.md'):
        m=re.match(r'\| ([a-z0-9-]+) \| (\w+)(?: \((\w+)\))? \| (.*) \|$',l.strip())
        if m and m[1] in O: t[m[1]]=(m[2],m[4])
    return t
T=tab(); assert set(T)==set(O),set(O)-set(T)
reason={c:re.sub(r' \[\d+\]','',x[1]) for c,x in T.items()}
prev=lambda c,t:reason.__setitem__(c,reason[c].rstrip()+' '+t)
for c in list(reason):
    if reason[c]=='As above.': reason[c]='No ratings are deposited.' if c.startswith(('fig3a','visual')) else 'No train-to-criterion data or ratings are deposited.'
prev('fig2b-phase5-one-target-more-accurate','B1: "I accept it." "The conclusion must say that pooling gives only a partial result."')
prev('phase5-one-target-faster','B2: "The RT claim is not treated the same way as the accuracy claim." "The paper does not say whether medians are taken per run, so this is an open detail that would change partial to reproduced. The claims file should have listed it."')
prev('fig3b-classifier-load','B3: "\'Not reproduced\' for these claims therefore partly reflects the substitute for FreeSurfer. It is weak evidence against the paper." B4: grey-matter voxels that land on fsaverage\'s white-matter or ventricle labels "keep those labels and drop out of the mask".')
prev('fig3b-classifier-lures-lower','B3: "the recall masks are unstable".')
prev('classifier-trialwise-normality','B8: "the normality test has almost no power here." "The result does not support the paper\'s inference against all-or-none recall."')
prev('classifier-insensitive-to-load-on-lures','B9: "the null result on lures depends on the measure."')
prev('fig4d-classifier-five-targets-reduced','B3: the DK / mean kept / TR 4 ratio "runs from -0.95 to 0.24". "It is weak evidence against the paper."')
prev('fig4d-classifier-other-no-difference','B5: "The two null classifier results have less power than the paper\'s."')
prev('fig4-weakening-greatest-five-targets','B6: with late answers counted as wrong, accuracy would "also be greatest after 5 targets, giving \'reproduced\' under four of the five seeds". "Keeping it as a variant follows the criterion, but the conclusion should state it."')
TAB='No change of outcome. A table of accuracy, median RT and trials without a response by participant and condition is added (request C4).'
CL="The alignment of the EPI to the T1w image, the main source of the instability, is replaced, and labels are filled from grey labels only. Tables of the registration's quality per seed, the mask sizes under both rules and overlays for all 21 participants are added (requests C1 and C2). "
resp={c:'No change.' for c in O}
for c in O:
    if c.startswith(('fig2','localizer-rt','cue-lure','fig4b','fig4c')): resp[c]=TAB
resp['fig2b-phase5-one-target-more-accurate']='No change of outcome. The conclusion and the notes now say that pooling, or cues only, gives only a partial result. '+TAB[len('No change of outcome. '):]
resp['phase5-one-target-faster']='Outcome kept, because the criterion takes the median "over the three runs". The mean of the cue and lure medians was run over the runs (-1.89) and per run (-2.40), and the per-run readings are now shown for all trials and for correct trials (request C3). The conclusion says that medians per run would give reproduced, and a reader is asked whether the criterion should list that reading.'
resp['classifier-above-chance']=CL+'Accuracy is now 0.645 and BSR 6.57. Outcome unchanged.'
resp['classifier-insensitive-to-load-on-lures']=CL+"BSR is now -0.09 and the onset-normalized variant 2.04. The conclusion says that the absence depends on the measure and that both means are outside the paper's intervals. Outcome unchanged."
resp['fig3b-classifier-load']=CL+"BSR is now 1.51, at most 1.66, and two of the five seeds would give reproduced. Outcome unchanged under the claim's seed. The conclusion says that this is weak evidence against the paper."
resp['fig3b-classifier-lures-lower']=CL+'The outcome is now the same under all five seeds, so it is no longer marked as depending on the seed.'
resp['classifier-trialwise-normality']=CL+"The conclusion says that the result does not support the paper's inference, and how many participants have fewer trials. Outcome unchanged."
resp['fig4d-classifier-five-targets-reduced']=CL+"BSR is now -1.24 (-1.34 to -0.79 over the seeds), always in the paper's direction. The conclusion says that this is weak evidence against the paper. Outcome unchanged."
resp['fig4d-classifier-other-no-difference']=CL+'The ratios are now -0.36 and 0.26. The conclusion states the lower power. Outcome unchanged.'
resp['fig4-weakening-greatest-five-targets']='Outcome kept, as the criterion does not name the scoring. The outcome with late answers counted as wrong is printed under each seed, and with the corrected masks it is reproduced under all five. The conclusion states it.'
d['verifications']=[dict(date='2026-12-31',kind='agent',by='Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
  reviewed='The first executed notebook with the conclusions and the summary removed, the helper module and the claims file, with the paper\'s full text. It had no attempt record. Its report is transcripts/poppenk-2017/verifier-1-report.md.',
  results=[dict(claim=c,agrees=T[c][0]==O[c]['outcome'],outcome=T[c][0],reason=reason[c],response=resp[c]) for c in O])]
print('disagree:',[c for c in O if T[c][0]!=O[c]['outcome']])
class D(yaml.SafeDumper): pass
i=raw.index('outcomes:\n')
rest=lambda d:yaml.dump(d,Dumper=D,sort_keys=False,width=105,allow_unicode=True)
open(rp,'w').write(raw[:i]+rest({k:d[k] for k in list(d)[list(d).index('outcomes'):]}))
q=dict(questions=[dict(claim='phase5-one-target-faster',question='The criterion takes each participant\'s median RT "over the three runs". The paper says "median reaction time; RT" and does not say whether the median is taken over the three runs together or within each run and then averaged. Should the criterion list the median within each run as a second reading?',
 passage='Results, Validation of MOT as a scalable distractor task, paragraph 2, "Likewise, during Phase 5 memory reactivation, participants were faster to respond (median reaction time; RT) on 1 MOT target trials than 5 MOT target trials, BSR = −2.41, P < 0.05"',
 why='The outcome depends on it. With the median over the three runs no reading is within tolerance of the paper\'s ratio, and the claim is partially reproduced. With the median within each run it would be reproduced. The verifier of round 1 reported it as an open detail that the claims file should have listed.')])
open(B+'questions/poppenk-2017.yaml','w').write(rest(q))
E
python3 $TMPDIR/dev/rec.py; git diff --stat; grep -nE "—|\brather\b" attempts/poppenk-2017-01.yaml questions/poppenk-2017.yaml; sed -n '/^verifications/,$p' attempts/poppenk-2017-01.yaml | head -150; python tools/entry.py check entries/poppenk-2017; ls tools; date -u
```

```
disagree: []
 attempts/poppenk-2017-01.yaml                     | 846 ++++++++++++++--------
 entries/poppenk-2017/README.md                    |  22 +-
 entries/poppenk-2017/motmem.py                    | 165 +++--
 entries/poppenk-2017/reproduce_poppenk_2017.ipynb | 199 +++--
 4 files changed, 852 insertions(+), 380 deletions(-)
verifications:
- date: '2026-12-31'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: The first executed notebook with the conclusions and the summary removed, the helper module and
    the claims file, with the paper's full text. It had no attempt record. Its report is transcripts/poppenk-2017/verifier-1-report.md.
  results:
  - claim: staircase-dot-velocity
    agrees: true
    outcome: blocked
    reason: Phase 1 is not in the archive, and no velocity is stored.
    response: No change.
  - claim: trials-to-criterion
    agrees: true
[... 193 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml,subprocess
raw=subprocess.check_output(['git','show','HEAD:attempts/poppenk-2017-01.yaml'],text=True); d=yaml.safe_load(raw)
b=[(w,yaml.safe_dump(d,sort_keys=False,width=w,allow_unicode=True)) for w in range(90,125)]
import difflib
s=min(b,key=lambda x:len(set(x[1].splitlines())^set(raw.splitlines()))); print(s[0],s[1]==raw)
p='attempts/poppenk-2017-01.yaml'; n=yaml.safe_load(open(p)); open(p,'w').write(yaml.safe_dump(n,sort_keys=False,width=s[0],allow_unicode=True))
E
git diff --stat attempts; date -u
python tools/entry.py all entries/poppenk-2017 2>&1 | tail -15; date -u
```

```
100 True
 attempts/poppenk-2017-01.yaml | 584 +++++++++++++++++++++++++++++++-----------
 1 file changed, 438 insertions(+), 146 deletions(-)
Thu Dec 31 09:42:42 UTC 2026
Installed kernelspec registry-poppenk-2017 in executed/poppenk-2017/.venv/share/jupyter/kernels/registry-poppenk-2017
0 error(s)
pass  reproduce_poppenk_2017.ipynb  (2731 s)
Thu Dec 31 10:28:36 UTC 2026
```

**Agent**

The clean run passes in 45.5 minutes. I'm comparing its numbers with the cached run I wrote the conclusions from, and checking that each number in the conclusions appears in the outputs.

**Agent calls Bash**

```bash
python3 - <<'E'
import json,os,re,difflib,yaml
nb=json.load(open('executed/poppenk-2017/reproduce_poppenk_2017.ipynb'))
dev=open(os.environ['TMPDIR']+'/dev/out.txt').read()
D={m[1]:m[2] for m in re.finditer(r'##### \[\d+\] (\S+) [^\n]*\n(.*?)(?=\n##### |\Z)',dev,re.S)}
for c in nb['cells']:
    if c['cell_type']!='code': continue
    o=''.join(''.join(x.get('text',[])) for x in c['outputs'] if 'text' in x)
    if c['id'] in ('c006',): print(o[:1800])
    if c['id'] not in D: continue
    a,b=[l.rstrip() for l in o.strip().splitlines()],[l.rstrip() for l in D[c['id']].strip().splitlines()]
    df=[l for l in difflib.unified_diff(b,a,lineterm='',n=0) if l[:2] not in('--','++','@@')]
    if df: print(c['id'],df[:6])
    if any(x.get('output_type')=='error' or x.get('name')=='stderr' for x in c['outputs']): print('ERR',c['id'])
# conclusion numbers against the preceding output
prev=''
for c in nb['cells']:
    t=''.join(c['source'])
    if c['cell_type']=='code': prev=''.join(''.join(x.get('text',[])) for x in c['outputs'] if 'text' in x)
    elif t.startswith('**Result'):
        vals=[float(x) for x in re.findall(r'-?\d+\.\d+',prev)]
        miss=[x for x in re.findall(r'(?<![\w.])-?\d+\.\d+',t) if not any(abs(abs(v)-abs(float(x)))<=.5*10**-len(x.split('.')[1])+1e-9 for v in vals)]
        print(c['id'],'not printed above:',miss)
E
cat executed/poppenk-2017/result.json; git status --short; python tools/entry.py check entries/poppenk-2017; python3 - <<'E'
import json,yaml,jsonschema
jsonschema.validate(yaml.safe_load(open('attempts/poppenk-2017-01.yaml')),json.load(open('schemas/attempt.schema.json')));print('schema ok')
E
```

```
Exit code 1
gzip files whose first 200 kB hold no byte 0x20 (about 800 expected): 23 of 184
sub-02/anat/sub-02_T1w.nii.gz: MD5 as the archive lists it: True; bytes 0x20: 0 of 4101087, so about 16083 bytes lost; Error -3 while decompressing data: invalid stored block lengths
sub-02/fmap/sub-02_fieldmap.nii.gz: MD5 as the archive lists it: True; bytes 0x20: 0 of 310685, so about 1218 bytes lost; Error -3 while decompressing data: invalid distance too far back
sub-03/fmap/sub-03_fieldmap.nii.gz: MD5 as the archive lists it: True; bytes 0x20: 0 of 315287, so about 1236 bytes lost; Error -3 while decompressing data: invalid bit length repeat
sub-04/fmap/sub-04_fieldmap.nii.gz: MD5 as the archive lists it: True; bytes 0x20: 0 of 309486, so about 1214 bytes lost; Error -3 while decompressing data: invalid bit length repeat
sub-11/fmap/sub-11_fieldmap.nii.gz: MD5 as the archive lists it: True; bytes 0x20: 0 of 314456, so about 1233 bytes lost; Error -3 while decompressing data: invalid distance too far back
sub-12/fmap/sub-12_fieldmap.nii.gz: MD5 as the archive lists it: True; bytes 0x20: 0 of 313037, so about 1228 bytes lost; Error -3 while decompressing data: invalid distance too far back
sub-16/anat/sub-16_T1w.nii.gz: MD5 as the archive lists it: True; bytes 0x20: 0 of 3066058, so about 12024 bytes lost; Error -3 while decompressing data: invalid distance code
sub-16/fmap/sub-16_fieldmap.nii.gz: MD5 as the archive lists it: True; bytes 0x20: 0 of 314072, so about 1232 bytes lost; Error -3 while decompressing data: invalid distance too far back
sub-17/fmap/sub-17_fieldmap.nii.gz: MD5 as the archive lists it: True; bytes 0x20: 0 of 310678, so about 1218 bytes lost; Error -3 while decompressing data: invalid bit length repeat
sub-19/fmap/sub-19_fieldmap.nii.gz: MD5 as the archive lists it:
c015 ['-0 s', '+2692 s']
c089 ['-notebook time: 0 min', '+notebook time: 45 min']
c026 not printed above: ['0.85', '1.96']
c029 not printed above: []
c032 not printed above: ['1.96']
c035
[... 56 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
def r(p,ab):
    s=open(p).read()
    for a,b in ab:
        assert s.count(a)==1,(p,s.count(a),a); s=s.replace(a,b)
    open(p,'w').write(s)
E='entries/poppenk-2017/'
r(E+'reproduce_poppenk_2017.ipynb',[
 ("The alignment used matches the T1w image better than both of the first version's in every participant, also on the contrast\\n","The alignment used has higher mutual information with the T1w image than both of the first version's in every participant. On the contrast\\n"),
 ("between grey and white matter, which it does not optimize. The first","between grey and white matter, which it does not optimize, it is above the mean of those two in every participant. The first"),
 ("Each file has lost thousands of bytes or more at unknown places","Each file has lost more than a thousand bytes at unknown places")])
r(E+'entry.yaml',[('runtime_minutes: 42','runtime_minutes: 46')])
import yaml
p='attempts/poppenk-2017-01.yaml'; d=yaml.safe_load(open(p)); f=d['findings'][0]
assert 'thousands or more in each file' in f['statement']
f['statement']=f['statement'].replace('thousands or more in each file','more than a thousand in each file')
open(p,'w').write(yaml.safe_dump(d,sort_keys=False,width=100,allow_unicode=True))
E
cp executed/poppenk-2017/reproduce_poppenk_2017.ipynb $TMPDIR/dev/prev.ipynb
python tools/entry.py all entries/poppenk-2017 2>&1 | tail -4; date -u
python3 - <<'E'
import json,os
f=lambda p:{c['id']:''.join(''.join(x.get('text',[])) for x in c['outputs'] if 'text' in x) for c in json.load(open(p))['cells'] if c['cell_type']=='code'}
a,b=f(os.environ['TMPDIR']+'/dev/prev.ipynb'),f('executed/poppenk-2017/reproduce_poppenk_2017.ipynb')
print('cells whose output differs:',[k for k in b if a.get(k)!=b[k]]); print(b['c089'])
E
python tools/entry.py check entries/poppenk-2017; python tools/entry.py handover entries/poppenk-2017 | tail -3; git diff --stat; git status --short entries attempts questions claims
```

```
Installed kernelspec registry-poppenk-2017 in executed/poppenk-2017/.venv/share/jupyter/kernels/registry-poppenk-2017
0 error(s)
pass  reproduce_poppenk_2017.ipynb  (2694 s)
Thu Dec 31 11:14:39 UTC 2026
cells whose output differs: ['c015']
notebook time: 45 min

0 error(s)
wrote executed/poppenk-2017/handover
 attempts/poppenk-2017-01.yaml                     | 584 ++++++++++++++++------
 entries/poppenk-2017/README.md                    |  22 +-
 entries/poppenk-2017/entry.yaml                   |   2 +-
 entries/poppenk-2017/motmem.py                    | 165 ++++--
 entries/poppenk-2017/reproduce_poppenk_2017.ipynb | 199 ++++++--
 5 files changed, 729 insertions(+), 243 deletions(-)
 M attempts/poppenk-2017-01.yaml
 M entries/poppenk-2017/README.md
 M entries/poppenk-2017/entry.yaml
 M entries/poppenk-2017/motmem.py
 M entries/poppenk-2017/reproduce_poppenk_2017.ipynb
[... 1 more lines not kept]
```

**Agent**

No outcome changed in the round 1 revision of `poppenk-2017-01`, and the verifier agreed with all 31. The count is still 13 reproduced, 5 partially reproduced, 2 not reproduced and 11 blocked. The final clean run passed in 45 minutes and `entry.py check` gives 0 errors. Nothing is committed.

## What I corrected
- **Unstable masks (B3):** the cause was an error in my image alignment, which moved by up to 11.6 mm depending on the seed. The replacement matches the anatomy better in all 19 participants who have a T1w image. The lowest overlap between seeds is now 0.65 to 0.95 by participant (median 0.89), up from 0.36 to 0.67.
- **Mask labels (B4):** the verifier was right. The old rule dropped 12 to 20% of the mask, and this is fixed.
- I chose both fixes on alignment and mask quality alone, before seeing any results from them.

| Claim | Main ratio before | Main ratio now | Paper |
|---|---|---|---|
| `fig3b-classifier-load` | 1.17 | 1.51 | 2.05 |
| `fig3b-classifier-lures-lower` | -4.72, -4.14 | -4.76, -4.33 | -3.95, -4.48 |
| `fig4d-classifier-five-targets-reduced` | -0.95 | -1.24 | -2.58 |

- **`fig3b-classifier-load`** is still borderline: two of the five seeds would now give "reproduced", up from one.
- **`fig3b-classifier-lures-lower`** now gives the same outcome under every seed, so I removed its `seed_sensitive` mark.

## What I added
- **Outputs the verifier asked for:**
  - registration quality for each seed
  - mask sizes and results under both label rules
  - mask overlays for all 21 participants
  - a behaviour table by participant
  - the missing response-time readings
- **Conclusions:** they now state the limits raised in B1 to B3, B5, B6 and B8 to B10. For example, the two results not reproduced are weak evidence against the paper.
- **Distortion (B7):** the evidence that the images were already corrected is now stronger, though still not proof.

## Kept as they were, with reasons
- **`phase5-one-target-faster` stays partial.** Taking the median within each run gives -2.41, the paper's value, but the criterion says "over the three runs". I added this as a question for a reader in `questions/poppenk-2017.yaml`.
- **`fig4-weakening-greatest-five-targets` stays partial.** Counting late answers as wrong would reproduce it under all five seeds, but the criterion doesn't name that scoring.

## Not done
- **The 23 damaged files were not repaired.** Each lost more than a thousand bytes at unknown places, and a repair could not be confirmed. The classifier therefore still covers 21 participants, and 20 in Phase 6.
- **The masks for sub-02 and sub-16 are still coarse.** Their T1w images can't be read, so results without them are shown as well.

## End of run

39 turns, 153 minutes, $3.59 at API prices, result: success.
