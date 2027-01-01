# poppenk-2017 · author-revise-2 · run 53042196441

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/poppenk-2017/verifier-2-report.md; ls -la entries/poppenk-2017 transcripts/poppenk-2017 paper questions attempts* 2>/dev/null; wc docs/protocol.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/735bf881-5fc5-491c-8775-758ba79500bb/tool-results/b40377wtk.txt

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
Output too large (92.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/735bf881-5fc5-491c-8775-758ba79500bb/tool-results/bj8uths5w.txt

Preview (first 2KB):
Thu Dec 31 21:55:55 UTC 2026
# Verifier report, round 2: Poppenk & Norman (2017), ds002311 v1.1.0

I worked from the printed outputs, the two stored figures and the code, and re-ran nothing. `docs/protocol.md` was not in my directory. Cell numbers are notebook indices from 0.

## 1. Outcomes and assumptions

The claims file has 31 claims and the attempt record has 31 outcomes with matching ids: 13 reproduced, 5 partially reproduced, 2 not reproduced, 11 blocked. **I agree with all 31.**

| Claim(s) | Stated outcome | Agree | Basis |
|---|---|---|---|
| `staircase-dot-velocity`, `trials-to-criterion` | blocked | yes | Nothing from Phases 1 and 2 is in the archive [10] |
| Nine claims on visualization ratings | blocked | yes | No ratings in the events columns or in other files [10] |
| `fig2a-localizer-accuracy-at-goal` | reproduced | yes | BSR 0.83 [29] |
| `fig2b-phase5-accuracy-at-goal` | reproduced | yes | 1.64 on the main reading; 2.27 and 2.11 without no-response trials [32] |
| `fig2a-localizer-one-target-more-accurate` | reproduced | yes | 3.25 [35] |
[... 9 more lines not kept]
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

**Agent calls Read**

```json
{
 "file_path": "transcripts/poppenk-2017/verifier-2-report.md"
}
```

```
1	# Verifier report, round 2: Poppenk & Norman (2017), ds002311 v1.1.0
2	
3	I worked from the printed outputs, the two stored figures and the code, and re-ran nothing. `docs/protocol.md` was not in my directory. Cell numbers are notebook indices from 0.
4	
5	## 1. Outcomes and assumptions
6	
7	The claims file has 31 claims and the attempt record has 31 outcomes with matching ids: 13 reproduced, 5 partially reproduced, 2 not reproduced, 11 blocked. **I agree with all 31.**
8	
9	| Claim(s) | Stated outcome | Agree | Basis |
10	|---|---|---|---|
11	| `staircase-dot-velocity`, `trials-to-criterion` | blocked | yes | Nothing from Phases 1 and 2 is in the archive [10] |
12	| Nine claims on visualization ratings | blocked | yes | No ratings in the events columns or in other files [10] |
13	| `fig2a-localizer-accuracy-at-goal` | reproduced | yes | BSR 0.83 [29] |
14	| `fig2b-phase5-accuracy-at-goal` | reproduced | yes | 1.64 on the main reading; 2.27 and 2.11 without no-response trials [32] |
15	| `fig2a-localizer-one-target-more-accurate` | reproduced | yes | 3.25 [35] |
16	| `fig2b-phase5-one-target-more-accurate` | reproduced (`assumed: true`) | yes | 6.35 with the mean of the two conditions; pooled gives only partial [38] |
17	| `phase5-one-target-faster` | partially reproduced | yes | −1.98 is the only criterion reading below −1.96, and it is outside tolerance [41] |
18	| `localizer-rt-load-no-difference` | reproduced | yes | −1.48 [44] |
19	| `fig2-cue-lure-accuracy-no-difference` | reproduced | yes | −0.29, 1.27, −0.30 [47] |
20	| `cue-lure-rt-no-difference` | reproduced | yes | 0.41, 0.67, −0.38 [50] |
[... 82 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la entries/poppenk-2017 entries/poppenk-2017/* transcripts/poppenk-2017 paper questions; git log --stat -3 | head -60; ls tools
```

```
<persisted-output>
Output too large (31KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/735bf881-5fc5-491c-8775-758ba79500bb/tool-results/b2s0v9d5g.txt

Preview (first 2KB):
-rw-r--r-- 1 runner runner   4866 Dec 31 21:36 entries/poppenk-2017/README.md
-rw-r--r-- 1 runner runner   1007 Dec 31 21:36 entries/poppenk-2017/entry.yaml
-rw-r--r-- 1 runner runner  35574 Dec 31 21:36 entries/poppenk-2017/motmem.py
-rw-r--r-- 1 runner runner  99643 Dec 31 21:36 entries/poppenk-2017/reproduce_poppenk_2017.ipynb
-rw-r--r-- 1 runner runner     65 Dec 31 21:36 entries/poppenk-2017/requirements.in
-rw-r--r-- 1 runner runner 116969 Dec 31 21:36 entries/poppenk-2017/requirements.lock.txt

entries/poppenk-2017:
total 304
drwxr-xr-x   2 runner runner   4096 Dec 31 21:36 .
drwxr-xr-x 756 runner runner  28672 Dec 31 21:36 ..
-rw-r--r--   1 runner runner   4866 Dec 31 21:36 README.md
-rw-r--r--   1 runner runner   1007 Dec 31 21:36 entry.yaml
-rw-r--r--   1 runner runner  35574 Dec 31 21:36 motmem.py
-rw-r--r--   1 runner runner  99643 Dec 31 21:36 reproduce_poppenk_2017.ipynb
-rw-r--r--   1 runner runner     65 Dec 31 21:36 requirements.in
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/poppenk-2017-01.yaml | head -c 60000; ls -la executed/poppenk-2017 questions/poppenk*
```

```
<persisted-output>
Output too large (54.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/735bf881-5fc5-491c-8775-758ba79500bb/tool-results/bt230h1jp.txt

Preview (first 2KB):
schema_version: 3
id: poppenk-2017-01
datasets:
- archive: openneuro
  id: ds002311
  version: 1.1.0
  doi: 10.18112/openneuro.ds002311.v1.1.0
  relation: primary
paper: doi:10.1162/jocn_a_01132
date: 2026-12-31
entry: poppenk-2017
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/poppenk-2017/README.md entries/poppenk-2017/entry.yaml; cat claims/poppenk-2017.yaml | wc; python tools/entry.py --help | head -40; ls transcripts/poppenk-2017
```

```
# Poppenk & Norman (2017) from OpenNeuro ds002311

Tests the findings of [Poppenk and Norman (2017)](https://doi.org/10.1162/jocn_a_01132) on
[OPENNEURO:ds002311](https://openneuro.org/datasets/ds002311/versions/1.1.0), which holds fMRI and behaviour of 23
participants who recalled scenes from word cues while tracking 1 or 5 moving dots.

| Claim | Outcome |
|---|---|
| Localizer and Phase 5: 5-target accuracy at the 85% goal (two claims) | Reproduced |
| Localizer: more accurate with 1 target | Reproduced |
| Phase 5: more accurate with 1 target | Reproduced, on an assumption |
| Phase 5: faster with 1 target | Partially reproduced (the paper's value with medians taken per run) |
| Localizer: no RT difference with the number of targets | Reproduced |
| Accuracy and RT do not differ between cues and lures (two claims) | Reproduced |
| The classifier tells cues from lures above chance | Partially reproduced (more accurate than reported) |
| Evidence on lures does not depend on the number of targets | Reproduced |
| Phase 5: more evidence with 1 target than with 5 | Not reproduced (right direction with one atlas, not significant; depends on the seed) |
| Phase 5: less evidence on lures than on cues | Partially reproduced (one ratio stronger than reported) |
| Trial-wise evidence is not far from normal | Partially reproduced |
| Phase 6 accuracy: no significant differences (two claims) | Reproduced |
[... 120 more lines not kept]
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
[... 703 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
n=json.load(open('entries/poppenk-2017/reproduce_poppenk_2017.ipynb'))
for i,c in enumerate(n['cells']):
    print(f"\n=== [{i}] {c['cell_type']} id={c.get('id')} tags={c['metadata'].get('tags')}")
    print(''.join(c['source']))
E
```

```
<persisted-output>
Output too large (79.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/735bf881-5fc5-491c-8775-758ba79500bb/tool-results/b7ud91j1u.txt

Preview (first 2KB):
=== [0] markdown id=c000 tags=None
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

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/735bf881-5fc5-491c-8775-758ba79500bb/tool-results/b7ud91j1u.txt",
 "limit": 760,
 "allow_large": true
}
```

```
1	
2	=== [0] markdown id=c000 tags=None
3	# Reproducing Poppenk & Norman (2017) from OpenNeuro ds002311
4	
5	Paper: Poppenk J, Norman KA (2017). Multiple-object tracking as a tool for parametrically modulating memory
6	reactivation. *Journal of Cognitive Neuroscience*. [doi:10.1162/jocn_a_01132](https://doi.org/10.1162/jocn_a_01132).
7	The claims file was written from the full text in PubMed Central (PMC5502712).
8	
9	Dataset: [OPENNEURO:ds002311](https://openneuro.org/datasets/ds002311/versions/1.1.0), snapshot 1.1.0
10	(doi:10.18112/openneuro.ds002311.v1.1.0). The paper cites no dataset version. 1.1.0 is the newest of two, and the only
11	one with the events files; the images are the same files in both (shown below). Every file is read into memory from the
12	address the archive pins to the snapshot. The identifier (checksum) of each file read is printed in the first cell.
13	
14	Outside input: FreeSurfer's average subject `fsaverage` with its two cortical parcellations (Desikan-Killiany and
15	Destrieux), as MNE-Python distributes it (OSF file 3bxqt, version 2, MD5 checked). The paper made its mask with
16	FreeSurfer v5.1, which cannot be installed from a locked Python environment, so its parcellations are carried to each
17	participant by registration.
18	
19	What the dataset holds: 23 participants; T1w, fieldmap and BOLD of Phases 3 to 6; for each trial the word, the
20	condition, and the response to the dot probe or to the memory test. It holds no visualization ratings and nothing from
[... 740 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/735bf881-5fc5-491c-8775-758ba79500bb/tool-results/bt230h1jp.txt",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: poppenk-2017-01
3	datasets:
4	- archive: openneuro
5	  id: ds002311
6	  version: 1.1.0
7	  doi: 10.18112/openneuro.ds002311.v1.1.0
8	  relation: primary
9	paper: doi:10.1162/jocn_a_01132
10	date: 2026-12-31
11	entry: poppenk-2017
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 841 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la executed executed/poppenk-2017 questions/poppenk* 2>&1 | tail; cat questions/README.md; ls questions | head -3; grep -n "phase5-one-target-faster" -A45 claims/poppenk-2017.yaml
```

```
drwxr-xr-x  3 runner runner 4096 Dec 31 21:10 poppenk-2017

executed/poppenk-2017:
total 1676
drwxr-xr-x 3 runner runner    4096 Dec 31 21:10 .
drwxr-xr-x 3 runner runner    4096 Dec 31 21:55 ..
-rw-r--r-- 1 runner runner     319 Dec 31 21:10 .clean-run.json
drwxr-xr-x 5 runner runner    4096 Dec 31 20:36 .venv
-rw-r--r-- 1 runner runner 1692289 Dec 31 21:10 reproduce_poppenk_2017.ipynb
-rw-r--r-- 1 runner runner     173 Dec 31 21:10 result.json
# Questions

`<dandiset>.yaml` holds an attempt's questions to a reader: places where the author or a verifier
believes the claims file misreads the paper (docs/protocol.md, "Author", step 1.6, and "Hand over for
verification"), and the reader's answers ("Reader", step 6), which say whether the claims file was
amended and why. Each question has `claim`, `question`, `passage`, `why` (how the misreading could
change the outcome), and, once answered, `answer` and `answered` (a date). Method details the claims
file lacks are not asked here: the author takes them from the paper, and a detail the paper does not
settle is a question for the paper's authors, recorded in the claim's notes and as a
`methods_unavailable` finding in the attempt. Files from before protocol `pilot-11` also hold
[... 84 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/735bf881-5fc5-491c-8775-758ba79500bb/tool-results/b7ud91j1u.txt",
 "offset": 757,
 "allow_large": true
}
```

```
757	for a, keys, base, task in ((ax[0], [("mot", 1), ("mot", 2), ("mot", 3)], 3, "mot"), (ax[1], [("postmemory", 1)], 1, "postmemory")):
758	    t = np.arange(*mm.SPAN[task])
759	    who = [s for s in used if any(q in R[s]["readings"][(0,) + SHOW] for q in keys)]
760	    for c in (("targ_easy", "targ_hard", "lure_hard") if task == "mot" else ("easy", "hard", "omit")):
761	        m = []
762	        for s in who:
763	            x = [R[s]["readings"][(0,) + SHOW][q] for q in keys if q in R[s]["readings"][(0,) + SHOW]]
764	            tc = np.concatenate([q[2][q[0] == c] for q in x])
765	            z = -mm.SPAN[task][0]
766	            m.append(np.nanmean(tc - tc[:, z - base + 1:z + 1].mean(1, keepdims=True), 0))
767	        m = np.array(m)
768	        se = m.std(0, ddof=1) / np.sqrt(len(m))
769	        a.plot(t, m.mean(0), color=colors[c], label=names[c])
770	        a.fill_between(t, m.mean(0) - se, m.mean(0) + se, color=colors[c], alpha=0.2, lw=0)
771	        span += [m.mean(0).min(), m.mean(0).max()]
772	    a.axvspan(2, 9 if task == "mot" else 4, color="0.93", zorder=0)
773	    a.axhline(0, color="0.7", lw=0.7)
774	    a.set(xlabel="volumes from the word's onset (2 s each)", title=("Phase 5" if task == "mot" else "Phase 6") + f", {len(who)} participants")
775	    a.legend(frameon=False, fontsize=8)
776	ax[0].set_ylabel("evidence for associative recall\n(from baseline)")
[... 341 more lines not kept]
```

**Agent calls Bash**

```bash
cat questions/poppenk-2017.yaml; cat executed/poppenk-2017/.clean-run.json executed/poppenk-2017/result.json; date -u
python - <<'E'
import json
n=json.load(open('executed/poppenk-2017/reproduce_poppenk_2017.ipynb'))
for i in (1,3,7,14,17,18,20,22,62):
    c=n['cells'][i]
    s=''.join(''.join(o.get('text',o.get('data',{}).get('text/plain',''))) for o in c['outputs'])
    print(f"\n=== [{i}]"); print(s[:700]+'\n...\n'+s[-600:] if i==1 else s)
E
```

```
questions:
- claim: phase5-one-target-faster
  question: The criterion takes each participant's median RT "over the three runs". The paper says "median
    reaction time; RT" and does not say whether the median is taken over the three runs together or within
    each run and then averaged. Should the criterion list the median within each run as a second reading?
  passage: Results, Validation of MOT as a scalable distractor task, paragraph 2, "Likewise, during Phase 5
    memory reactivation, participants were faster to respond (median reaction time; RT) on 1 MOT target trials
    than 5 MOT target trials, BSR = −2.41, P < 0.05"
  why: The outcome depends on it. With the median over the three runs no reading is within tolerance of the
    paper's ratio, and the claim is partially reproduced. With the median within each run it would be reproduced.
    The verifier of round 1 reported it as an open detail that the claims file should have listed.
{
 "entry": "poppenk-2017",
 "hash": "eeabd7afab0f77b0da6ec49acd9056079ef340271c46c9b47956b50f4c995543",
 "finished": 1798751430,
 "results": [
  {
   "notebook": "reproduce_poppenk_2017.ipynb",
   "ok": true,
   "seconds": 2022,
[... 294 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "2 mm\|reproduced under\|full run\|3 mm\|seed" transcripts/poppenk-2017/author.md | cut -c1-420 | head -120; wc transcripts/poppenk-2017/*.md
```

```
757:def bsr(d,seed=0,n=10000):
758:    d=np.asarray(d,float);r=np.random.default_rng(seed);return d.mean()/d[r.integers(0,len(d),(n,len(d)))].mean(1).std()
956:def seed(claim, k=0):
957:    """The protocol's seed for a claim; k = 1000, 2000, ... for the check of the seeds."""
970:    """The ratio under the claim's seed and the four further seeds the protocol asks for."""
971:    return [bsr(d, seed(claim, k)) for k in (0, 1000, 2000, 3000, 4000)]
1059:    takes the nearest cortical label within 3 mm."""
1064:    reg = ants.registration(low, mov, type_of_transform="SyN", reg_iterations=(40, 20, 10), random_seed=1)
1094:    reg = ants.registration(mov, fixed, type_of_transform="Rigid", random_seed=1, aff_metric="mattes")
1268:r=ants.registration(low,mv,type_of_transform=typ,reg_iterations=it,random_seed=1); tr=time.time()-t
1405:    fsaverage is registered to the T1 (affine, then symmetric diffeomorphic, at 2 mm); its brain mask and labels
1407:    matter; each grey-matter voxel takes the nearest label of the parcellation within 3 mm."""
1411:    reg = ants.registration(low, mov, type_of_transform="SyN", reg_iterations=(40, 20, 10), random_seed=1)
1772:    reg = ants.registration(fixed_b, mov, type_of_transform="SyN", reg_iterations=(40, 20, 10), random_seed=1)
1995:        r=ants.registration(m._ants(fx,ea),mv,type_of_transform=typ,random_seed=1)
2051:    reg = ants.registration(fixed_b, mov, type_of_transform="SyN", reg_iterations=(40, 20, 10), random_seed=1)
2055:''','''    reg = ants.registration(_ants(mean_epi * head, epi_aff), mov, type_of_transform="SyNBold", random_seed=1)
2169:                rng = np.random.default_rng(seed("classifier-above-chance", int(ser["sub"])))
2470:                    rng = np.random.default_rng(seed("classifier-above-chance", 100 + int(ser["sub"])))
2670:ratio = lambda d: round(mm.bsr(d, mm.seed("fig4b-accuracy-reactivated-not-lower")), 2)
[... 113 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 3590,3700p transcripts/poppenk-2017/author.md | cut -c1-900; echo ------------; sed -n 4215,4285p transcripts/poppenk-2017/author.md | cut -c1-2500
```

````
participants who recalled scenes from word cues while tracking 1 or 5 moving dots.

{tab}A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/poppenk-2017-01.yaml`](../../attempts/poppenk-2017-01.yaml).

{find}
Checks made: trial counts per condition, the constancy of each word's condition across phases, `acc` against the
responses, the trial grid, volume counts, distinct image checksums, residual motion, and whether the events and the
images share a clock (the localizer's labels are decoded best at the paper's 4 s delay).

- `reproduce_poppenk_2017.ipynb`: the analysis. Most of its time goes to streaming and filtering the images.
- `motmem.py`: loading, the recall mask, realignment, filtering, the ridge classifier and the bootstrap ratio.
""")
E
date -u; python tools/entry.py check entries/poppenk-2017
```

[... 164 more lines not kept]
````

**Agent calls Bash**

```bash
sed -n 3220,3262p transcripts/poppenk-2017/author.md | cut -c1-500; sed -n 3530,3540p transcripts/poppenk-2017/author.md; echo; cat transcripts/poppenk-2017/author-revise-1-report.md; grep -n -i "contrast\|mutual\|dice\|BSR\|accuracy\|pickle\|before any\|outcome" transcripts/poppenk-2017/author-revise-1.md | cut -c1-330 | head -230
```

````
<persisted-output>
Output too large (31.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/735bf881-5fc5-491c-8775-758ba79500bb/tool-results/by5v5petd.txt

Preview (first 2KB):
```bash
tail -c +28001 $TMPDIR/out2.txt | head -c 29000
```

```
reading  n   mean     sd     min    max  BSR        seeds
               images as deposited, word, TR 9 21 0.0608 0.1311 -0.2542 0.3037 2.20 2.16 to 2.20
               images as deposited, word, TR 8 21 0.0616 0.1282 -0.2316 0.2886 2.27 2.23 to 2.27
              images as deposited, trial, TR 9 21 0.0476 0.1199 -0.2218 0.2597 1.89 1.85 to 1.89
              images as deposited, trial, TR 8 21 0.0478 0.1122 -0.1926 0.2316 2.02 1.98 to 2.02
 only participants with three runs, word, TR 9 17 0.0434 0.1142 -0.1474 0.2500 1.61 1.59 to 1.62
 only participants with three runs, word, TR 8 17 0.0453 0.1128 -0.1308 0.2540 1.70 1.68 to 1.71
only participants with three runs, trial, TR 9 17 0.0404 0.1140 -0.1850 0.1844 1.51 1.49 to 1.51
only participants with three runs, trial, TR 8 17 0.0443 0.1120 -0.1892 0.1989 1.68 1.66 to 1.69
           without EPI-based masks, word, TR 9 19 0.0535 0.1136 -0.1474 0.2500 2.10 2.10 to 2.13
           without EPI-based masks, word, TR 8 19 0.0544 0.1126 -0.1308 0.2540 2.16 2.15 to 2.18
[... 22 more lines not kept]
````

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/735bf881-5fc5-491c-8775-758ba79500bb/tool-results/by5v5petd.txt",
 "offset": 20
}
```

````
20	##### ['claim:fig3b-classifier-lures-lower']
21	                                              reading  n    mean     sd     min    max   BSR          seeds
22	           DK / mean kept / word / TR 9: lure - cue 5 21 -0.1889 0.1884 -0.7107 0.1022 -4.69 -4.69 to -4.63
23	           DK / mean kept / word / TR 8: lure - cue 5 21 -0.1961 0.1862 -0.6794 0.1008 -4.93 -4.93 to -4.86
24	          DK / mean kept / trial / TR 9: lure - cue 5 21 -0.1865 0.1728 -0.6110 0.0755 -5.03 -5.05 to -4.98
25	          DK / mean kept / trial / TR 8: lure - cue 5 21 -0.1968 0.1704 -0.5798 0.0839 -5.39 -5.40 to -5.32
26	[... 231 more lines not kept]
27	```
28	
29	**Agent calls Read**
30	
31	```json
32	{
33	 "file_path": "/tmp/claude-1001/fig0.png"
34	}
35	```
36	
37	Result: no output.
38	
39	**Agent calls Read**
[... 195 more lines not kept]
````

**Agent calls Bash**

```bash
sed -n 4020,4035p transcripts/poppenk-2017/author.md | cut -c1-300; sed -n 3735,3760p transcripts/poppenk-2017/author.md; grep -n "Two full runs\|before their results\|criterion: \[\|^criterion" transcripts/poppenk-2017/*.md | cut -c1-300 | head -60; sed -n 3940,3965p transcripts/poppenk-2017/author.md|cut -c1-800
```

```
''','''        # a list holds the differences under each of the five registration seeds, each tested with the matching bootstrap seed
        each = [pd.Series(x).dropna() for x in (d if isinstance(d, list) else [d] * 5)]
        b = [mm.bsr(x, mm.seed(claim, k)) for x, k in zip(each, SEEDS)]
        d = each[0]
''')
rep('''    """BSR of each named set of participant differences; returns the ratios under the five seeds."""''','''    """BSR of each named set of participant differences; returns the ratios under the five seeds.
    Mean, SD, minimum and maximum are those under the first seed."""''')
rep('SEEDS = (0, 1000, 2000, 3000, 4000)\n','SEEDS = mm.OFFSETS\nfive_seeds = lambda f: [f(k) for k in SEEDS]\n')
rep('''                     overlap=r.get("dice_epi_t1", {}).get("DK")))''','''                     overlap=r.get("dice_epi_t1"), seeds=r.get("dice_seeds")))''')
rep('''print("slow: share of the deposited signal's variance below 1/160 Hz; overlap: Dice of the T1w-based mask with the one made from the EPI alone")''','''print("slow: share of the deposited signal's variance below 1/160 Hz; overlap: Dice of the T1w-based DK mask with the one made from the EPI al
print("seeds: smallest Dice between the first registration seed's mask and those of the four other seeds, over both parcellations")''')
rep('''lag = np.array([R[s]["readings"]["aligned", "DK", "mean kept"]["lag"]''','''lag = np.array([R[s]["readings"][0, "DK", "mean kept"]["lag"]''')
rep('''their parameters come from. This cell''' if 'their parameters come from. This cell' in s else '''where its parameters come from. This cell''','''where its parameters come from. The registration samples the images at random, so the masks are made under five
seeds, and the classifier is fitted with each. This cell''')
# above chance
i=s.index('main = [k for k in R[used[0]]["readings"] if k[0] == "aligned"]\nget ='); j=s.index("''')",i)
"--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_samplin
[... 73 more lines not kept]
```

**Agent**

The transcript confirms both earlier runs gave "reproduced" for the load claim. Next I'm checking the wording "before any result was computed" for the changes made after round 1.

**Agent calls Bash**

```bash
sed -n 1008,1070p transcripts/poppenk-2017/author-revise-1.md | cut -c1-900; echo =======; sed -n 1150,1182p transcripts/poppenk-2017/author-revise-1.md | cut -c1-300; grep -n "^\*\*Agent\*\*" -A2 transcripts/poppenk-2017/author-revise-1.md | grep -v "Agent\|^--\|-$" | cut -c1-500; echo; echo ==== author; sed -n 4285,4420p transcripts/poppenk-2017/author.md | cut -c1-400; sed -n 4805,4812p transcripts/poppenk-2017/author.md | cut -c1-900
```

````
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
[... 228 more lines not kept]
````

**Agent calls Bash**

```bash
export PY=executed/poppenk-2017/.venv/bin/python; cd entries/poppenk-2017 && time ../../$PY - <<'E'
import motmem as mm
f=mm.list_files(); o=mm.list_files("1.0.0")
b=[n for n in f if n.endswith("bold.nii.gz")]
from concurrent.futures import ThreadPoolExecutor
bad=[n for n,x in zip(b,ThreadPoolExecutor(12).map(lambda n:mm.damaged(f,n),b)) if x]
print(len(bad),sum(f[n]["size"] for n in bad)/1e6,[f[n]["size"] for n in bad])
for n in sorted(o):
    if n.endswith(".json"): print(n,mm.fetch(o[n]["urls"][0]).decode()[:300], n in f and f[n]["id"]==o[n]["id"])
E
```

**Agent calls Bash**

```bash
python - <<'E'
import re
s=open('tools/entry.py').read()
print(len(s))
E
ls tools schemas 2>/dev/null; grep -rn "verifications" -A60 schemas/attempt*.json | head -150
```

```
12 1176.537327 [70326354, 58393505, 61731502, 52902266, 89965319, 68337860, 87790165, 54053720, 54564496, 204680654, 204662840, 169128646]
dataset_description.json {
    "Name": "Multiple-object tracking as atool for parametrically modulating memory reactivation",
    "BIDSVersion": "1.2.0",
    "Authors": [
        "Poppenk, J.",
        "Norman, K.A."
    ],
    "ReferencesAndLinks": [
        "http://compmem.princeton.edu/wp/wp-content/uploads/2017/07/multi False
task-loc_bold.json {
"TaskName":"Category Localizer",
"RepetitionTime":2,
"FlipAngle":71,
"MagneticFieldStrength":3,
"InPlanePhaseEncodingDirectionDICOM":"ROW",
"ConversionSoftware":"dcm2niix"
	} True
task-mot_bold.json {
"TaskName":"MOT task",
[... 26 more lines not kept]
```

```
Traceback (most recent call last):
  File "<stdin>", line 2, in <module>
FileNotFoundError: [Errno 2] No such file or directory: 'tools/entry.py'
grep: schemas/attempt*.json: No such file or directory
```

**Agent calls Bash**

```bash
cd  ls; ls tools schema* | head -60; grep -n -i "slices\|gap\|repetition\|motion correct\|first functional\|fieldmap\|field map" paper/*.txt | cut -c1-900
cat > $TMPDIR/h.py <<'E'
import sys; sys.path.insert(0,'entries/poppenk-2017')
import motmem as mm, requests, zlib, numpy as np, hashlib, time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
f=mm.list_files()
def header(n):
    r=requests.get(f[n]["urls"][0],headers={"Range":"bytes=0-19999"},timeout=120)
    try: b=zlib.decompressobj(31).decompress(r.content,400)
    except zlib.error as e: return n,'ERR',str(e)
    return n,tuple(np.frombuffer(b[40:56],"<i2")[1:5].tolist()),tuple(np.frombuffer(b[76:108],"<f4")[1:5].round(3).tolist())
b=[mm.func_name(s,t,r,"bold.nii.gz") for t,r in mm.RUNS for s in mm.SUBJECTS]
H=list(ThreadPoolExecutor(12).map(header,b))
for k,v in sorted(Counter((n.split('task-')[1],)+tuple(x) for n,*x in H).items(),key=str): print(k,v)
bad=[n for n,x in zip(b,ThreadPoolExecutor(12).map(lambda n:mm.damaged(f,n),b)) if x]
print([h for h in H if h[0] in bad])
t=time.time()
def whole(n):
    m,c,k=hashlib.md5(),0,0
    with requests.get(f[n]["urls"][0],stream=True,timeout=300) as r:
        for x in r.iter_content(1<<20): m.update(x);c+=x.count(b" ");k+=len(x)
    return n,m.hexdigest() in f[n]["id"],c,k,f[n]["size"]
for x in ThreadPoolExecutor(4).map(whole,bad+["sub-05/func/sub-05_task-loc_bold.nii.gz","sub-01/anat/sub-01_T1w.nii.gz","sub-01/fmap/sub-01_fieldmap.nii.gz"]): print(x, x[3]/max(x[2],1))
print(time.time()-t)
E
time executed/poppenk-2017/.venv/bin/python $TMPDIR/h.py
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/p1.py <<'E'
p='entries/poppenk-2017/motmem.py'; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
rep('''    """True when the byte 0x20 is absent from the first 200 kB of a gzip file, where about 800 are expected."""
''','''    """True when the byte 0x20 is absent from the first 200 kB of a gzip file, where hundreds are expected (the
    notebook's `finding-damaged-gzip` gives the rate in readable files)."""
''')
rep('''# ---------------------------------------------------------------- statistics
''','''def scan(files, name):
    """Reads a whole file as a stream: its size, how many bytes are 0x20, and whether its MD5 is the one the archive lists."""
    md5, spaces, size = hashlib.md5(), 0, 0
    with requests.get(files[name]["urls"][0], stream=True, timeout=300) as r:
        r.raise_for_status()
        for x in r.iter_content(1 << 20):
            md5.update(x)
            spaces += x.count(b" ")
            size += len(x)
    return dict(size=size, spaces=spaces, md5_ok=md5.hexdigest() in files[name]["id"])


def header(files, name):
    """Shape and grid spacing (mm, and the time step in s) from the NIfTI header, which starts the file and can be
    read in the damaged files too."""
    r = requests.get(files[name]["urls"][0], headers={"Range": "bytes=0-19999"}, timeout=120)
    r.raise_for_status()
    b = zlib.decompressobj(31).decompress(r.content, 400)
    return tuple(np.frombuffer(b[42:50], "<i2").tolist()), tuple(np.frombuffer(b[80:96], "<f4").round(2).tolist())


# ---------------------------------------------------------------- statistics
''')
rep('''    spread, at EPI voxels that lie well inside each tissue of the T1. T2*-weighted grey matter is the brighter."""
''','''    spread, at EPI voxels that lie well inside each tissue of the T1. Grey matter is expected to be the brighter in
    T2*-weighted images, but the two are close, and the difference is negative in some participants even with the
    alignment used. So it serves to compare alignments of one participant, not to show that one is right."""
''')
rep('''contrast=tissue_contrast(mean, ea, an, aff, E2T),
''','''contrast=tissue_contrast(mean, ea, an, aff, E2T), contrast_header=tissue_contrast(mean, ea, an, aff, np.eye(4)),
''')
rep('''            union = np.logical_or.reduce(''','''            out["dice_pairs"] = [min(dice(a[k], b[k]) for k in ATLASES) for a, b in itertools.combinations(masks, 2)]
            union = np.logical_or.reduce(''')
rep('import io\n','import io\nimport itertools\n')
rep("# one alignment serves the masks of every seed","# one alignment serves the masks of every seed, so its error is not in their range")
open(p,'w').write(s)
E
python3 $TMPDIR/p1.py
cat > $TMPDIR/masks.py <<'E'
import sys,time,os,pickle; sys.path.insert(0,'entries/poppenk-2017')
import motmem as mm, numpy as np
from concurrent.futures import ProcessPoolExecutor
import multiprocessing as mp
class Dummy:
    def __init__(s,*a): pass
    def fit(s,v,iters=0): return np.zeros(6)
    def sample(s,v,p,x): return np.ones(x.shape[1])
mm.Rigid=Dummy; mm.RUNS=[("loc",1)]; mm.ants_epi_to_t1=lambda *a:np.eye(4)
mm.distortion_check=lambda *a:[]; mm.highpass=lambda X:X; mm.despike=lambda X:(X,0.)
def one(s):
    t=time.time(); r=mm.subject_series(s,F,fs)
    return s,{k:r.get(k) for k in ("dice_seeds","dice_pairs","coreg","reg_r")},round(time.time()-t)
if __name__=="__main__":
    F=mm.list_files(); fs=mm.load_fsaverage(); D={}; t=time.time()
    with ProcessPoolExecutor(4,mp_context=mp.get_context("fork")) as ex:
        for s,r,dt in ex.map(one,sys.argv[1:]): D[s]=r; print(s,dt,flush=True)
    pickle.dump(D,open(os.environ["TMPDIR"]+"/masks.pkl","wb")); print(time.time()-t)
E
date -u; time executed/poppenk-2017/.venv/bin/python $TMPDIR/masks.py 02 06 10 21
```

**Agent calls Bash**

```bash
python - <<'E'
import json; d=json.load(open('schemas/attempt.schema.json'))
print(json.dumps(d['properties']['verifications'],indent=0)[:5000])
E
sed -n 1,400p tools/entry.py | grep -n "verif" ; git status --short | head
```

```
Thu Dec 31 21:58:08 UTC 2026
02 63
06 259
10 261
21 256
261.32326459884644

real	4m28.357s
user	12m51.051s
sys	0m46.473s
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
[... 101 more lines not kept]
```

**Agent**

The mask statistics take about a minute per participant, so I'll run the remaining 17 while I edit the notebook's code cells.

**Agent calls Bash**

```bash
cp $TMPDIR/masks.pkl $TMPDIR/masks_a.pkl; time executed/poppenk-2017/.venv/bin/python $TMPDIR/masks.py 16 01 03 04 05 07 08 09 11 13 14 15 18 19 20 22 23; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nbedit.py <<'E'
import json
P='entries/poppenk-2017/reproduce_poppenk_2017.ipynb'
nb=json.load(open(P)); C={c['id']:c for c in nb['cells']}
src=lambda i:''.join(C[i]['source'])
def put(i,t): C[i]['source']=t.splitlines(True)
def rep(i,a,b):
    s=src(i); assert s.count(a)==1,(i,s.count(a),a[:80]); put(i,s.replace(a,b))
def after(i,new,kind,text,tags=None):
    k=[c['id'] for c in nb['cells']].index(i)
    c=dict(cell_type=kind,id=new,metadata={'tags':tags} if tags else {},source=text.splitlines(True))
    if kind=='code': c.update(execution_count=None,outputs=[])
    nb['cells'].insert(k+1,c); C[new]=c
def save():
    json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
E
cat > $TMPDIR/code.py <<'E'
import os,sys; exec(open(os.environ['TMPDIR']+'/nbedit.py').read())
put('c006','''from concurrent.futures import ThreadPoolExecutor
import zlib, requests
import motmem as mm
files = mm.list_files()
images = sorted(n for n in files if n.endswith(".nii.gz"))
kind = lambda n: n.split("_")[-1][:-7]
with ThreadPoolExecutor(12) as ex:
    no_0x20 = [n for n, bad in zip(images, ex.map(lambda n: mm.damaged(files, n), images)) if bad]
print("gzip files whose first 200 kB hold no byte 0x20:", len(no_0x20), "of", len(images))

# Read whole: the damaged files, and for the usual rate the readable T1w and fieldmap files and three readable BOLD files.
fine = [n for n in images if n not in no_0x20 and kind(n) != "bold"] + [mm.func_name(s, "loc", 1, "bold.nii.gz") for s in ("01", "05", "13")]
with ThreadPoolExecutor(4) as ex:
    S = dict(zip(no_0x20 + fine, ex.map(lambda n: mm.scan(files, n), no_0x20 + fine)))
rate = {}
for k in ("T1w", "fieldmap", "bold"):
    each = [S[n]["size"] / S[n]["spaces"] for n in fine if kind(n) == k]
    rate[k] = sum(S[n]["size"] for n in fine if kind(n) == k) / sum(S[n]["spaces"] for n in fine if kind(n) == k)
    print(f"readable {k} files read whole: {len(each)}; one byte in {rate[k]:.0f} is 0x20 (by file, one in {min(each):.0f} to {max(each):.0f})")

def start(n):                                      # decompress the first megabyte
    r = requests.get(files[n]["urls"][0], headers={"Range": "bytes=0-999999"}, timeout=120)
    try:
        return f"{len(zlib.decompressobj(31).decompress(r.content))} bytes decompressed"
    except zlib.error as e:
        return str(e)
print("\\ndamaged files, read whole: size, bytes 0x20, MD5 as the archive lists it, bytes lost at the usual rate, and what decompressing the first megabyte gives")
for n in no_0x20:
    s = S[n]
    print(f"  {n.split('/')[-1]}: {s['size']}, {s['spaces']}, {s['md5_ok']}, about {s['size'] / rate[kind(n)]:.0f}; {start(n)}")
print("damaged files with no byte 0x20 at all:", sum(S[n]["spaces"] == 0 for n in no_0x20), "of", len(no_0x20), "| MD5 as listed:", sum(S[n]["md5_ok"] for n in no_0x20))
print("a readable BOLD file, for comparison:", start("sub-05/func/sub-05_task-loc_bold.nii.gz"))
''')
put('c012','''from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import json
import motmem as mm
files, old = mm.list_files(), mm.list_files("1.0.0")
ev = mm.load_events(files)
for n in sorted(f for f in files if f.endswith("bold.json")):
    task = n.split("_")[0][5:]
    print(n, "RepetitionTime", json.loads(mm.fetch(files[n]["urls"][0]))["RepetitionTime"], "s in 1.1.0,", json.loads(mm.fetch(old[n]["urls"][0]))["RepetitionTime"],
          "s in 1.0.0 | last onset in the events", ev.onset[ev.task == task].max(), "s | volumes in the paper", {"loc": 517, "mot": 405}.get(task, 335), "| paper: TR 2 s")
bold = [(s, t, r) for t, r in mm.RUNS for s in mm.SUBJECTS]
with ThreadPoolExecutor(12) as ex:
    head = dict(zip(bold, ex.map(lambda k: mm.header(files, mm.func_name(*k, "bold.nii.gz")), bold)))
for t, r in mm.RUNS:
    print("time step in the image headers,", t, r, ":", dict(Counter(head[s, t, r][1][3] for s in mm.SUBJECTS)), "(s: participants)")
''')
after('c012','c012a','code','''from concurrent.futures import ThreadPoolExecutor
import motmem as mm
files = mm.list_files()
bold = [(s, t, r) for t, r in mm.RUNS for s in mm.SUBJECTS]
with ThreadPoolExecutor(12) as ex:                 # from the headers, which can be read in the damaged files too
    volumes = dict(zip(bold, ex.map(lambda k: mm.header(files, mm.func_name(*k, "bold.nii.gz"))[0][3], bold)))
for t, r in mm.RUNS:
    paper = {"loc": 517, "mot": 405}.get(t, 335)
    print(t, r, ": paper", paper, "| participants with that many volumes:", sum(volumes[s, t, r] == paper for s in mm.SUBJECTS),
          "| others:", {f"sub-{s}": volumes[s, t, r] for s in mm.SUBJECTS if volumes[s, t, r] != paper})
''',['finding-volume-count'])
# image cells
rep('c016','import nibabel as nib\n','from collections import Counter\nfrom concurrent.futures import ThreadPoolExecutor\n')
rep('c016','''A = R["01"]["epi_affine"]
print("EPI grid, sub-01:", R["01"]["qc"]["mean"].shape, "spacing", nib.affines.voxel_sizes(A).round(2).tolist(), "mm | paper: 34 slices, 3 mm thick, 64 x 64")
''','''bold = [(s, t, q) for t, q in mm.RUNS for s in mm.SUBJECTS]
with ThreadPoolExecutor(12) as ex:
    grid = Counter((h[0][:3], h[1][:3]) for h in ex.map(lambda k: mm.header(files, mm.func_name(*k, "bold.nii.gz")), bold))
print("BOLD grid in the headers (matrix and slices, spacing in mm: number of runs):", dict(grid), "| paper: 34 slices, 3 mm thick, 64 x 64")
''')
rep('c015a','contrast=q["contrast"], contrast_ants','contrast=q["contrast"], contrast_header=q["contrast_header"], contrast_ants')
rep('c015a','dice=" ".join(f"{x:.2f}" for x in r["dice_seeds"]),','dice=" ".join(f"{x:.2f}" for x in r["dice_seeds"]), pairs=min(r["dice_pairs"]),')
rep('c015a','dice: overlap of the first seed\'s mask with those of the other four;")','dice: overlap of the first seed\'s mask with those of the other four;")\nprint("pairs: the smallest overlap over all ten pairs of seeds;")')
rep('c015a','in SD (not optimized), same order;")','in SD (not optimized), with the alignment used, the headers\' and the first version\'s;")')
rep('c015a','low = [min(r["dice_seeds"]) for r in z]','''neg = [s for s in used if "coreg" in R[s] and R[s]["coreg"]["contrast"] < 0]
print("grey-white contrast below zero with the alignment used:", len(neg), "of", len(z), neg, "| higher than with the headers' positions in", sum(r["coreg"]["contrast"] > r["coreg"]["contrast_header"] for r in z))
low = [min(r["dice_seeds"]) for r in z]''')
rep('c015a','loss = {a:','''pairs = [min(r["dice_pairs"]) for r in z]
print("smallest Dice over all pairs of seeds, T1w-based masks:", f"{min(pairs):.2f} to {max(pairs):.2f}, median {np.median(pairs):.2f}",
      "| masks made from the EPI alone:", {s: round(min(R[s]["dice_pairs"]), 2) for s in used if "coreg" not in R[s]})
loss = {a:''')
save()
E
python3 $TMPDIR/code.py
mkdir -p $TMPDIR/t; cat > $TMPDIR/t/run.py <<'E'
import json,sys; sys.path.insert(0,'entries/poppenk-2017')
C={c['id']:''.join(c['source']) for c in json.load(open('entries/poppenk-2017/reproduce_poppenk_2017.ipynb'))['cells']}
for i in sys.argv[1:]: print('#####',i); exec(compile(C[i],i,'exec'),{})
E
time executed/poppenk-2017/.venv/bin/python $TMPDIR/t/run.py c006 c012 c012a
```

```
16 60
01 292
03 296
04 293
05 288
07 298
08 288
09 276
11 275
13 275
14 289
15 280
18 291
19 273
20 281
22 287
23 257
1171.089597940445

real	19m37.272s
[... 3 more lines not kept]
```

```
##### c006
gzip files whose first 200 kB hold no byte 0x20: 23 of 184
readable T1w files read whole: 21; one byte in 213 is 0x20 (by file, one in 189 to 234)
readable fieldmap files read whole: 14; one byte in 567 is 0x20 (by file, one in 528 to 622)
readable bold files read whole: 3; one byte in 338 is 0x20 (by file, one in 337 to 340)

damaged files, read whole: size, bytes 0x20, MD5 as the archive lists it, bytes lost at the usual rate, and what decompressing the first megabyte gives
  sub-02_T1w.nii.gz: 4101087, 0, True, about 19240; Error -3 while decompressing data: invalid stored block lengths
  sub-02_fieldmap.nii.gz: 310685, 0, True, about 548; Error -3 while decompressing data: invalid distance too far back
  sub-02_task-prememory_bold.nii.gz: 169128646, 0, True, about 500422; Error -3 while decompressing data: invalid distance too far back
  sub-03_fieldmap.nii.gz: 315287, 0, True, about 556; Error -3 while decompressing data: invalid bit length repeat
  sub-04_fieldmap.nii.gz: 309486, 0, True, about 546; Error -3 while decompressing data: invalid bit length repeat
  sub-04_task-mot_run-01_bold.nii.gz: 204680654, 0, True, about 605615; Error -3 while decompressing data: invalid distance too far back
  sub-04_task-mot_run-03_bold.nii.gz: 204662840, 0, True, about 605562; Error -3 while decompressing data: invalid distance too far back
  sub-11_fieldmap.nii.gz: 314456, 0, True, about 555; Error -3 while decompressing data: invalid distance too far back
  sub-11_task-postmemory_bold.nii.gz: 54564496, 0, True, about 161447; Error -3 while decompressing data: invalid distance too far back
  sub-12_fieldmap.nii.gz: 313037, 0, True, about 552; Error -3 while decompressing data: invalid distance too far back
  sub-12_task-loc_bold.nii.gz: 87790165, 0, True, about 259756; Error -3 while decompressing data: invalid distance too far back
  sub-12_task-postmemory_bold.nii.gz: 54053720, 0, True, about 159936; Error -3 while decompressing data: invalid distance too far
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
executed/poppenk-2017/.venv/bin/python - <<'E'
import pickle,os,numpy as np,json
T=os.environ['TMPDIR']; D=pickle.load(open(T+'/masks_a.pkl','rb')); D.update(pickle.load(open(T+'/masks.pkl','rb')))
z={s:r for s,r in sorted(D.items()) if r['coreg']}
for s,r in sorted(D.items()): print(s,round(min(r['dice_seeds']),2),round(min(r['dice_pairs']),2),r['coreg'] and [round(r['coreg'][k],3) for k in('contrast','contrast_header','from_header')])
for k in('dice_seeds','dice_pairs'):
    v=[min(r[k]) for r in z.values()]; print(k,min(v),max(v),np.median(v))
print(sum(r['coreg']['contrast']>r['coreg']['contrast_header'] for r in z.values()),len(z))
E
grep -rn "Dice\|0x20\|thousand\|3.9 mm\|main source\|before any" entries/poppenk-2017/README.md attempts/poppenk-2017-01.yaml | cut -c1-160 | sort | uniq | head -60
```

```
01 0.9 0.86 [-0.119, -0.119, 1.794]
02 0.75 0.75 None
03 0.89 0.88 [0.054, -0.06, 4.007]
04 0.86 0.85 [0.134, 0.091, 1.759]
05 0.85 0.84 [0.004, 0.005, 2.45]
06 0.65 0.64 [-0.158, -0.347, 10.11]
07 0.79 0.76 [0.145, 0.031, 3.788]
08 0.84 0.83 [0.222, 0.122, 3.06]
09 0.93 0.92 [0.119, 0.086, 3.563]
10 0.92 0.91 [-0.04, -0.08, 2.599]
11 0.89 0.86 [0.057, -0.018, 4.564]
13 0.93 0.93 [0.249, 0.185, 2.563]
14 0.84 0.84 [0.251, 0.019, 5.415]
15 0.89 0.86 [0.054, -0.047, 2.279]
16 0.73 0.73 None
18 0.95 0.93 [0.056, -0.031, 3.456]
19 0.92 0.89 [-0.008, -0.044, 1.864]
20 0.93 0.92 [-0.057, -0.202, 4.39]
21 0.71 0.62 [0.176, 0.136, 2.525]
22 0.88 0.88 [0.117, 0.085, 1.655]
[... 25 more lines not kept]
```

**Agent**

The statistics are in. Over all pairs of seeds the smallest Dice is 0.62 to 0.93 (median 0.86), a little worse than the figure we quoted. Now I'll edit the text in the notebook, README and record.

**Agent calls Bash**

```bash
cat > $TMPDIR/text.py <<'E'
import os; exec(open(os.environ['TMPDIR']+'/nbedit.py').read())
put('c006a','''No byte 0x20 is left in any of the 23 files, and their MD5s are those the archive lists. At the rate in readable files of the
same kind, each fieldmap has lost about 550 bytes, each T1w image 14,000 or more, and each BOLD file 150,000 or more, at unknown
places. No repair was attempted: a gzip stream cannot be picked up again after a lost byte, and the one checksum it holds covers
the whole file, so it could not confirm a repair in part.
''')
rep('c014','''Two steps were corrected after the first review of this analysis, on the quality of the alignment alone and before any
result was computed with them. The first version''','''Two steps were corrected after the first review of this analysis. Both were chosen on the quality of the alignment and the
size of the masks, and their effect on the claims was looked at afterwards; this is the author's account, which no output here can
confirm, and the first version's results were known by then. The first version''')
put('c015b','''The alignment used has higher mutual information with the T1w image than both of the first version's in every participant.
On the contrast between grey and white matter, which it does not optimize, it is above the mean of those two in every
participant and above the headers' positions in 17 of 19. This shows a better alignment than before, not a correct one: grey
matter is expected to be the brighter in these images, and the contrast is still below zero in 6 of 19 participants (sub-01, 06,
10, 19, 20 and 23). It is close to zero in most, so it is a weak check. Sub-06 deserves the most caution: its contrast is negative, its
alignment ends 10.1 mm from the headers' position, and it has the lowest Dice between the first seed's mask and the others.
The first version's alignment was in 5 participants worse than the position the headers give.

Masks made under the four other seeds overlap the first seed's by a Dice of at least 0.65 to 0.95 by participant (median 0.89). Over all
ten pairs of seeds the smallest is 0.62 to 0.93 (median 0.86). The lowest are those of sub-06 and sub-21, where the registration of
fsaverage is clearly poorer under some seeds (`reg_r`). The five seeds vary only the registration of fsaverage and the bootstrap. For
participants with a T1w image, one alignment of the EPI to the T1w image serves the masks of all five, so an error in that alignment
is not in any range over seeds given below, and those ranges understate how uncertain the masks are.

The first version's rule for labels made the masks 12 to 20% smaller. The two masks made from the EPI alone
are larger than the others and cover white matter and fluid as well as cortex.
''')
rep('c021','with its range over the claim\'s five seeds.','''with its range over the claim's five seeds.
For the classifier each seed also has its own registration of fsaverage, and so its own mask. The range does not include the error
of the alignment of the EPI to the T1w image, which the five masks share.''')
rep('c035','The mean of the conditions is adopted because','The mean of the conditions was adopted after the pooled result had been seen, because')
rep('c059','This is weak evidence against the paper:','''Earlier versions of this analysis, not run here, also bear on it. Two full runs made before the first review, with fsaverage registered at 2 mm and the seed of the registration not fixed, gave reproduced, with Desikan-Killiany labels only. The registration was then seeded, so that results repeat, and made at 3 mm, so that five seeds fit the running time. Those changes were made knowing the results of the two runs, but before the new ones were seen, which no output here can confirm. The version reviewed first, with those changes, gave not reproduced under the claim's seed and reproduced under one of the other four. The range over seeds also leaves out the error of the alignment of the EPI to the T1w image. So this is weak evidence against the paper:''')
rep('c088','(smallest Dice 0.65 to 0.95 per participant), so every\n  classifier result is given under five seeds. The two','''(smallest Dice over all pairs of seeds 0.62 to 0.93 per
  participant), so every classifier result is given under five seeds. The ranges over seeds do not include the error of the
  alignment of the EPI to the T1w image, which is the same for all five, so they understate the masks' uncertainty.
- Two runs of an earlier version, with an unseeded registration at 2 mm, gave reproduced for the effect of the number of targets
  on the classifier in Phase 5, which is not reproduced here. The two''')
rep('c088','- 23 of 184 image files are damaged: every byte 0x20 is gone and they cannot be decompressed.','- 23 of 184 image files are damaged: read whole, they hold no byte 0x20, and they cannot be decompressed.')
rep('c088','and hold 36 slices 3.9 mm apart where','and all 138 hold 36 slices 3.9 mm apart where')
save()

p='entries/poppenk-2017/README.md'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
r('(smallest Dice 0.65 to 0.95 per participant), so every\n  classifier result is given under five seeds. The two','''(smallest Dice over all pairs of seeds 0.62 to 0.93 per
  participant), so every classifier result is given under five seeds. The ranges over seeds do not include the error of the
  alignment of the EPI to the T1w image, which is the same for all five, so they understate the masks' uncertainty.
- Two runs of an earlier version, with an unseeded registration at 2 mm, gave reproduced for the effect of the number of targets
  on the classifier in Phase 5, which is not reproduced here. The two''')
r('every byte 0x20 is gone and they cannot be decompressed.','read whole, they hold no byte 0x20, and they cannot be decompressed.')
r('and hold 36 slices 3.9 mm apart where the paper gives 34 slices of 3 mm.','and all 138 hold 36 slices 3.9 mm apart\n  where the paper gives 34 slices of 3 mm.')
r('Not reproduced (right direction with one atlas, not significant; depends on the seed)','Not reproduced (right direction with one atlas, not significant; depends on the seed; two earlier runs gave reproduced)')
r('- Two Phase 6 runs hold 334 volumes in place of 335.','- Two Phase 6 runs hold 334 volumes in place of 335; the other 21 hold 335.')
open(p,'w').write(s)
exec(open(os.environ['TMPDIR']+'/nbedit.py').read())
rep('c088','not significant; depends on the seed)','not significant; depends on the seed; two earlier runs gave reproduced)')
rep('c088','- Two Phase 6 runs hold 334 volumes in place of 335.','- Two Phase 6 runs hold 334 volumes in place of 335; the other 21 hold 335.')
save()
E
python3 $TMPDIR/text.py; git diff entries/poppenk-2017/README.md
head -c 1500 attempts/$(ls attempts | head -1); grep -c "width" /dev/null; sed -n 36,46p entries/poppenk-2017/README.md
```

```
diff --git a/entries/poppenk-2017/README.md b/entries/poppenk-2017/README.md
index a9eb8c07..21789327 100644
--- a/entries/poppenk-2017/README.md
+++ b/entries/poppenk-2017/README.md
@@ -14,7 +14,7 @@ participants who recalled scenes from word cues while tracking 1 or 5 moving dot
 | Accuracy and RT do not differ between cues and lures (two claims) | Reproduced |
 | The classifier tells cues from lures above chance | Partially reproduced (more accurate than reported) |
 | Evidence on lures does not depend on the number of targets | Reproduced |
-| Phase 5: more evidence with 1 target than with 5 | Not reproduced (right direction with one atlas, not significant; depends on the seed) |
+| Phase 5: more evidence with 1 target than with 5 | Not reproduced (right direction with one atlas, not significant; depends on the seed; two earlier runs gave reproduced) |
 | Phase 5: less evidence on lures than on cues | Partially reproduced (one ratio stronger than reported) |
 | Trial-wise evidence is not far from normal | Partially reproduced |
 | Phase 6 accuracy: no significant differences (two claims) | Reproduced |
@@ -36,8 +36,11 @@ The attempt record, with the reasons and all the differences from the paper's me
   because 23 image files cannot be decompressed.
 - The recall mask comes from fsaverage's parcellations carried to each participant by registration, not from FreeSurfer
   v5.1. For two participants with an unreadable T1w file it was made from the EPI alone. The registration draws samples at
-  random, and masks made with different seeds differ somewhat (smallest Dice 0.65 to 0.95 per participant), so every
-  classifier result is given under five seeds. The two classifier effects not found here are therefore weak evidence
+  random, and masks made with different seeds differ somewhat (smallest Dice over all pairs of seeds 0.62 to 0.93 per
[... 73 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/rec.py <<'E'
import yaml,re,os
P='attempts/poppenk-2017-01.yaml'; raw=open(P).read(); d=yaml.safe_load(raw)
i=raw.index('outcomes:\n')
dump=lambda x: yaml.dump(x,sort_keys=False,allow_unicode=True,width=100)
tail=lambda: dump({k:d[k] for k in list(d)[list(d).index('outcomes'):]})
print('roundtrip same:',tail()==raw[i:])
O={o['claim']:o for o in d['outcomes']}
OLD_SEED='The masks of the first seed overlap those of the others by a Dice of 0.65 to 0.95 at the least, by participant (0.73 and 0.75 for the two made from the EPI).'
NEW_SEED=('The smallest Dice between any two of the five masks is 0.62 to 0.93 by participant (0.73 and 0.75 for the two made from the EPI). '
 'For participants with a T1w image, one alignment of the EPI to the T1w image serves the masks of all five seeds, so its error is not in any range over seeds given here.')
OLD_REV='Both changes were chosen on the quality of the alignment and the masks, before any result was computed with them.'
NEW_REV=("Both changes were chosen on the quality of the alignment and the size of the masks, and their effect on the claims was looked at afterwards. This is the author's account, which no output "
 "confirms, and the first version's results were known by then. The new alignment gives a higher grey-white contrast than the mean of the two old ones in 19 of 19 participants, but the contrast is still below zero in 6.")
n=0
for o in d['outcomes']:
    for j,x in enumerate(o.get('deviations',[])):
        y=x.replace(OLD_SEED,NEW_SEED).replace(OLD_REV,NEW_REV); n+=y!=x; o['deviations'][j]=y
print('deviations changed',n)
dv=O['fig3b-classifier-load']['deviations']
k=[j for j,x in enumerate(dv) if x.startswith('Two full runs')]; assert len(k)==1
dv[k[0]]=("Two full runs made before verification, with the registration at 2 mm and its seed not fixed, gave reproduced for this claim, under Desikan-Killiany labels only. The registration was then "
 "seeded so that the results repeat, and made at 3 mm so that five seeds fit the running time. Those changes were made knowing the results of the two runs but before the new results were seen, which no "
 "output confirms. The version reviewed in round 1, with those changes, gave not reproduced under the claim's seed and reproduced under one of the other four.")
o=O['fig3b-classifier-load']; a='It is weak evidence against the paper, because the mask'; assert a in o['notes']
o['notes']=o['notes'].replace(a,'Two earlier runs, before the registration was seeded, gave reproduced (see the deviations). It is weak evidence against the paper, because the mask')
# findings
F=d['findings']
def fr(k,a,b):
    assert F[k-1]['statement'].count(a)==1,(k,a); F[k-1]['statement']=F[k-1]['statement'].replace(a,b)
s=F[0]['statement']; a=s.index('The byte 0x20'); b=s.index('They are the localizer')
F[0]['statement']=s[:a]+("Read whole, none of them holds a byte 0x20, which is about 1 byte in 213 in the readable T1w files, 1 in 338 in three readable BOLD files and 1 in 567 in the readable fieldmaps. So bytes have been "
 "lost at places that are not known, about 550 in each fieldmap, 14,000 or more in each T1w image and 150,000 or more in each BOLD file. No repair was attempted. The MD5 of every one of the 23 is the one the "
 "archive lists, so the files were damaged before the archive computed it. ")+s[b:]
F[2]['severity']='minor'
fr(3,'(74 of 1,245 response times, 2,535,566 to 2,897,008).','(74 of 1,245 response times, 2,535,566 to 2,897,008, with no other above 2,496), so the change is evident from the values.')
fr(4,'and so do the headers of those runs.','and so do the headers of those runs in all 23 participants. The sidecars are the same in both versions.')
fr(7,'The BOLD grid has 36 slices 3.9 mm apart','By their headers all 138 BOLD files have 36 slices 3.9 mm apart')
fr(8,'where the others and the paper have 335.','where the other 21 participants, by their headers, and the paper have 335.')
F[7]['output']='finding-volume-count'
# round 1: a response that said more than the outputs show
A='The alignment of the EPI to the T1w image, the main source of the instability, is replaced,'
B='The alignment of the EPI to the T1w image, whose result moved by 0.6 to 11.6 mm with the seed, is replaced,'
m=0
for r in d['verifications'][0]['results']:
    if A in r.get('response',''): r['response']=r['response'].replace(A,B); m+=1
print('round-1 responses',m)
# round 2
BLOCK='No change.'
CLS=('The deviations and the notebook now say that the range over the five seeds leaves out the error of the alignment of the EPI to the T1w image, and give the Dice over all pairs of seeds. ')
P12='Nothing from Phases 1 and 2 is in the archive.'; RAT='No ratings in the events columns or in other files.'
rest='What remains: all classifier results "rest on a substitute mask, 21 or 20 participants, and an alignment whose error is not in the seed ranges."'
W={
'staircase-dot-velocity':(P12,BLOCK),'trials-to-criterion':(P12,BLOCK),
'fig2a-localizer-accuracy-at-goal':('BSR 0.83.','No change.'),
'fig2b-phase5-accuracy-at-goal':('1.64 on the main reading; 2.27 and 2.11 without no-response trials.','No change.'),
'fig2a-localizer-one-target-more-accurate':('3.25.','No change.'),
'fig2b-phase5-one-target-more-accurate':('6.35 with the mean of the two conditions; pooled gives only partial. The assumption is stated and "It is reasonable. The paper tests \'condition means\', and the same reading gives the paper\'s 1.51 and 0.70 to 1.00 range." The record says it was adopted after the pooled result had been seen; "Cell 39 does not say so and should."',
  'The conclusion in the notebook now says that the assumption was adopted after the pooled result had been seen. Outcome unchanged.'),
'phase5-one-target-faster':('−1.98 is the only criterion reading below −1.96, and it is outside tolerance. The claims file "does not list \'median within each run\' as an open detail". "The paper leaves this open, and it decides that outcome." It becomes "reproduced" if the criterion admits medians per run. "That is for the claims file\'s reader to decide."',
  'No change of outcome. The question to a reader (questions/poppenk-2017.yaml) stands, and now gives the view of this round too.'),
'localizer-rt-load-no-difference':('−1.48.','No change.'),
'fig2-cue-lure-accuracy-no-difference':('−0.29, 1.27, −0.30.','No change.'),
'cue-lure-rt-no-difference':('0.41, 0.67, −0.38.','No change.'),
'classifier-above-chance':('Accuracy 0.645, BSR 6.57; no reading within tolerance. '+rest,CLS+'Outcome unchanged.'),
'classifier-insensitive-to-load-on-lures':('−0.09; the onset-normalized variant gives 2.04. '+rest,CLS+'Outcome unchanged.'),
'fig3b-classifier-load':('Largest BSR 1.66 under the claim\'s seed; two of the five seeds give "reproduced". "\'Not reproduced\' is correct under the rule but is weak evidence, as cell 63 says. The earlier runs should be added there." The notebook and the README omit the two full runs that gave reproduced, and no output lets the verifier check them or the statement that the changes "were decided before their results were seen". '+rest,
  'The conclusion, the summary and the README now give the two earlier runs and the result of the version reviewed in round 1, and say that no output here confirms when the changes were decided. '+CLS+'Outcome unchanged.'),
'fig3b-classifier-lures-lower':('Both below −1.96 in 24 of 24; never both within tolerance. '+rest,CLS+'Outcome unchanged.'),
'classifier-trialwise-normality':('All BSRs above 4; no combination matches all four values. '+rest,CLS+'Outcome unchanged.'),
'fig4b-accuracy-reactivated-not-lower':('−0.42, −0.67, both differences negative.','No change.'),
'fig4b-accuracy-load-no-difference':('0.35.','No change.'),
'fig4c-reactivated-slower':('2.50, 2.60.','No change.'),
'fig4c-rt-load-no-difference':('0.37.','No change.'),
'fig4d-classifier-five-targets-reduced':('−1.58 to −0.16; no seed passes −1.96. '+rest,CLS+'Outcome unchanged.'),
'fig4d-classifier-other-no-difference':('−0.36, 0.26. '+rest,CLS+'Outcome unchanged.'),
'fig4-weakening-greatest-five-targets':('2 of 3 measures under every seed. It becomes "reproduced" if late answers count as wrong. "This is stated." '+rest,CLS+'Outcome unchanged.'),
}
d['verifications']=d['verifications'][:1]+[dict(date='2026-12-31',kind='agent',by=d['verifications'][0]['by'],
 reviewed=('The full executed notebook of the round 1 revision, with its conclusions and summary, the helper module, the README, this record and the claims file. It worked from the printed outputs, the two stored figures and the '
  'code, and re-ran nothing. Its report is transcripts/poppenk-2017/verifier-2-report.md. No finding was rated critical, and it would raise none to critical. It would rate finding 3 (response times that '
  'change unit) minor, and the rating was changed to that. Its points on the wording of findings 1, 4, 7 and 8 were settled by new outputs, which read every damaged file whole and the header of every BOLD file.'),
 results=[dict(claim=c,agrees=True,outcome=O[c]['outcome'],reason=W.get(c,(RAT,BLOCK))[0],response=W.get(c,(RAT,BLOCK))[1]) for c in O])]
# the verifier's table, checked against the record's outcomes
rep=open('transcripts/poppenk-2017/verifier-2-report.md').read()
print('ratings only for blocked:',all(O[c]['outcome']=='blocked' for c in O if c not in W), sum(c not in W for c in O))
open(P,'w').write(raw[:i]+tail())
q='questions/poppenk-2017.yaml'; Q=yaml.safe_load(open(q)); Q['questions'][0]['why']+=' The verifier of round 2 found no misreading, but said that the paper leaves this open and that whether to admit medians per run is for a reader to decide.'
open(q,'w').write(dump(Q))
E
grep -n "reviewed\|README\|record" transcripts/poppenk-2017/verifier-2.md | head -12 | cut -c1-300
executed/poppenk-2017/.venv/bin/python -c "import yaml" 2>&1; python $TMPDIR/rec.py && git diff --stat && git diff questions
python - <<'E'
import re
p='entries/poppenk-2017/reproduce_poppenk_2017.ipynb'; s=open(p).read()
a="It is close to zero in most, so it is a weak check."
assert s.count(a)==1; open(p,'w').write(s.replace(a,"It is at most 0.25 SD in size, so it is a weak check."))
E
python tools/entry.py check entries/poppenk-2017; date -u
```

```
8:find . -type f -size +0 | grep -v '^./\.' | xargs ls -la; cat round-1-report.md; cat README.md; find . -name '*.yaml' -o -name '*.yml' | xargs wc
12:-rw-r--r-- 1 runner runner    4866 Dec 31 21:11 ./README.md
177:sidecars that describe the events columns: [] | README: []
436:grep -n -i -E "two full runs|reproduced for this claim|2 mm" reproduce_poppenk_2017.ipynb README.md | cut -c1-200; ls $TMPDIR/*.png
451:The numbers check out so far, and all 31 claim IDs line up between the claims file and the attempt record. I'm now looking at the mask overlays and the timecourse figure.
481:The claims file has 31 claims and the attempt record has 31 outcomes with matching ids: 13 reproduced, 5 partially reproduced, 2 not reproduced, 11 blocked. **I agree with all 31.**
509:- It is stated in the record, in cells 37 and 39, and in the README table ("on an assumption").
511:- The record says it was adopted after the pooled result had been seen. Cell 39 does not say so and should.
517:Every number in the "**Result:**" conclusions, the Summary and the README agrees with the outputs. The points below are overstatements or omissions.
521:1. **Cell 63 and the README omit two earlier runs.** The record says that "Two full runs made before verification, with the registration at 2 mm and its seed not fixed, gave reproduced for this claim". Neither the notebook nor the README mentions this. It belongs in the conclusion for `fig3b-cla
527:   - The notebook, README and record should say so wherever they quote seed ranges.
533:4. **"every byte 0x20 is gone"** (Summary [92], README) and **"The byte 0x20 does not occur in them"** (finding 1). Whole files were checked only for the 11 T1w and fieldmap files. For the 12 BOLD files, only the first 200 kB were searched [7].
roundtrip same: True
deviations changed 16
round-1 responses 7
ratings only for blocked: True 9
 attempts/poppenk-2017-01.yaml                     | 432 +++++++++++++++++-----
 entries/poppenk-2017/README.md                   
[... 28 more lines not kept]
```

**Agent**

The check passes with 0 errors. Now the one full clean run, which takes about 35 to 45 minutes and can't be split because the protocol wants the whole notebook run in one go.

**Agent calls Bash**

```bash
cp executed/poppenk-2017/reproduce_poppenk_2017.ipynb $TMPDIR/prev.ipynb; date -u; timeout 5400 python tools/entry.py all entries/poppenk-2017 2>&1 | tail -8; date -u
```

```
Thu Dec 31 22:24:40 UTC 2026
Installed kernelspec registry-poppenk-2017 in executed/poppenk-2017/.venv/share/jupyter/kernels/registry-poppenk-2017
0 error(s)
pass  reproduce_poppenk_2017.ipynb  (2762 s)
Thu Dec 31 23:11:05 UTC 2026
```

**Agent calls Bash**

```bash
cat > $TMPDIR/cmp.py <<'E'
import json,os,difflib
f=lambda p:{c['id']:''.join(''.join(o.get('text','')) for o in c.get('outputs',[])) for c in json.load(open(p))['cells']}
a=f(os.environ['TMPDIR']+'/prev.ipynb'); b=f('executed/poppenk-2017/reproduce_poppenk_2017.ipynb')
for i in b:
    if a.get(i)!=b[i]:
        print('#####',i)
        if i=='c015a': print(b[i]); continue
        print('\n'.join(x for x in difflib.unified_diff((a.get(i) or '').splitlines(),b[i].splitlines(),lineterm='',n=0) if i not in('c006','c012') )[:2500])
print('identical claim cells:',sum(a.get(i)==b[i] for i in b),'of',len(b), [i for i in a if i not in b])
E
python3 $TMPDIR/cmp.py; git status --short | grep -v '^??'; cat executed/poppenk-2017/result.json
```

```
##### c006

##### c012

##### c012a
--- 
+++ 
@@ -0,0 +1,6 @@
+loc 1 : paper 517 | participants with that many volumes: 23 | others: {}
+mot 1 : paper 405 | participants with that many volumes: 23 | others: {}
+mot 2 : paper 405 | participants with that many volumes: 23 | others: {}
+mot 3 : paper 405 | participants with that many volumes: 23 | others: {}
+prememory 1 : paper 335 | participants with that many volumes: 23 | others: {}
+postmemory 1 : paper 335 | participants with that many volumes: 21 | others: {'sub-02': 334, 'sub-04': 334}
##### c015
--- 
+++ 
@@ -1 +1 @@
-1951 s
+2686 s
[... 75 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import yaml,re
d=yaml.safe_load(open('attempts/poppenk-2017-01.yaml'))
from collections import Counter
print(Counter(o['outcome'] for o in d['outcomes'])); v=d['verifications'][1]['results']; print(len(v),all(x['agrees'] for x in v),any('proposed' in o for o in d['outcomes']))
for k in (0,2,3,6,7): print(k+1,d['findings'][k]['severity'],d['findings'][k]['statement'],'\n')
E
git diff entries/ | grep '^+' | grep -n "—\|rather" ; grep -n "rather\|—" attempts/poppenk-2017-01.yaml questions/poppenk-2017.yaml | head
```

```
Counter({'reproduced': 13, 'blocked': 11, 'partially_reproduced': 5, 'not_reproduced': 2})
31 True False
1 major 23 of the 184 image files cannot be decompressed. Read whole, none of them holds a byte 0x20, which is about 1 byte in 213 in the readable T1w files, 1 in 338 in three readable BOLD files and 1 in 567 in the readable fieldmaps. So bytes have been lost at places that are not known, about 550 in each fieldmap, 14,000 or more in each T1w image and 150,000 or more in each BOLD file. No repair was attempted. The MD5 of every one of the 23 is the one the archive lists, so the files were damaged before the archive computed it. They are the localizer runs of sub-12 and sub-17; Phase 5 run 1 of sub-04, sub-19 and sub-20 and run 3 of sub-04 and sub-16; the pre-reactivation test of sub-02, sub-19 and sub-20; the post-reactivation test of sub-11 and sub-12; the T1w images of sub-02 and sub-16; and the fieldmaps of sub-02, 03, 04, 11, 12, 16, 17, 19 and 20. 

3 minor In the memory-test events files, `rt` is in milliseconds up to 2.5 s and in microseconds above it (74 of 1,245 response times, 2,535,566 to 2,897,008, with no other above 2,496), so the change is evident from the values. A mean over trials taken from the column as it is comes out wrong by orders of magnitude. 

4 major The sidecars of three of the four tasks (mot, prememory, postmemory) give a RepetitionTime of 1 s, and so do the headers of those runs in all 23 participants. The sidecars are the same in both versions. The paper gives 2 s, and the onsets in the events files run to 794 s in runs of 405 volumes. 

7 minor The BOLD files have been resampled, which the dataset does not say. They hold negative values in all readable runs used and fractional values in four participants. They match the T1w images best, on average, without a further fieldmap correction, which is consistent with images already corrected for motion and distortion. The fieldmaps have no unit, echo times or phase-encoding polarity; th
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
for c in json.load(open('executed/poppenk-2017/reproduce_poppenk_2017.ipynb'))['cells']:
    if c['id'] in('c006','c012'):
        t=''.join(''.join(o.get('text','')) for o in c['outputs']); print('\n'.join(l for l in t.splitlines() if not l.startswith('  '))) 
E
python tools/entry.py all entries/poppenk-2017 | tail -4; date -u
```

```
gzip files whose first 200 kB hold no byte 0x20: 23 of 184
readable T1w files read whole: 21; one byte in 213 is 0x20 (by file, one in 189 to 234)
readable fieldmap files read whole: 14; one byte in 567 is 0x20 (by file, one in 528 to 622)
readable bold files read whole: 3; one byte in 338 is 0x20 (by file, one in 337 to 340)

damaged files, read whole: size, bytes 0x20, MD5 as the archive lists it, bytes lost at the usual rate, and what decompressing the first megabyte gives
damaged files with no byte 0x20 at all: 23 of 23 | MD5 as listed: 23
a readable BOLD file, for comparison: 1678516 bytes decompressed
task-loc_bold.json RepetitionTime 2 s in 1.1.0, 2 s in 1.0.0 | last onset in the events 1018.0 s | volumes in the paper 517 | paper: TR 2 s
task-mot_bold.json RepetitionTime 1 s in 1.1.0, 1 s in 1.0.0 | last onset in the events 794.1 s | volumes in the paper 405 | paper: TR 2 s
task-postmemory_bold.json RepetitionTime 1 s in 1.1.0, 1 s in 1.0.0 | last onset in the events 651.5 s | volumes in the paper 335 | paper: TR 2 s
task-prememory_bold.json RepetitionTime 1 s in 1.1.0, 1 s in 1.0.0 | last onset in the events 651.5 s | volumes in the paper 335 | paper: TR 2 s
time step in the image headers, loc 1 : {2.0: 23} (s: participants)
time step in the image headers, mot 1 : {1.0: 23} (s: participants)
time step in the image headers, mot 2 : {1.0: 23} (s: participants)
time step in the image headers, mot 3 : {1.0: 23} (s: participants)
time step in the image headers, prememory 1 : {1.0: 23} (s: participants)
time step in the image headers, postmemory 1 : {1.0: 23} (s: participants)
0 error(s)
pass  reproduce_poppenk_2017.ipynb  (2762 s, reused)
[... 2 more lines not kept]
```

**Agent**

No outcome changed in round 2 of `poppenk-2017-01`. The verifier agreed with all 31, and I propose no changes, so a third round is not needed. The count stays at 13 reproduced, 5 partially reproduced, 2 not reproduced and 11 blocked.

The final clean run passed in 46 minutes, and the entry check gives 0 errors. Every claim's results are the same as before, apart from one fourth-decimal rounding.

## Corrected
- **`fig3b-classifier-load`:** the notebook and README now say that two earlier runs gave "reproduced" for this claim. They also say no output can confirm when the later changes were decided.
- **Seed ranges:** the notebook, README and record now say these ranges leave out errors in aligning the functional (EPI) images to the T1w image.
- **Alignment check:** the text now says grey-white contrast is still negative in 6 of 19 participants, and that sub-06 needs the most caution.
- **`fig2b-phase5-one-target-more-accurate`:** the conclusion now says the assumption was adopted after the pooled result had been seen.
- **An error of ours:** we had said each damaged file lost more than a thousand bytes. The fieldmaps lost only about 550 each; the T1w and BOLD files lost far more.
- **Finding 3 (response-time units):** I lowered it from `major` to `minor`, as the verifier suggested. No finding is rated `critical`.
- **Round 1 replies:** I removed the claim that the old alignment was "the main source of the instability", which the outputs do not show.

## Added outputs
- **Damaged files:** all 23 were read whole. None contains the byte 0x20, and all match the archive's checksums.
- **BOLD headers:** all 138 were read for grid, time step and volume count, including those of the damaged files. The sidecars of version 1.0.0 were read too.
- **Mask overlap:** the smallest overlap (Dice) over all pairs of seeds is 0.62 to 0.93 by participant.
- **Contrast at the header positions:** this is now shown for comparison with the alignment used.

## Not done
- **Alignment error is stated, not measured.** Measuring it would need a new analysis, which belongs in a new attempt.
- **`phase5-one-target-faster` stays partial.** Taking medians within each run would make it "reproduced". That question is still open for a reader, and I added the verifier's view to it.
- **No new reader questions.** The verifier found no misreading of the paper that changes a test.
- **The damaged files were not repaired,** because a repair could not be confirmed.

Nothing is committed or pushed.

## End of run

35 turns, 76 minutes, $2.84 at API prices, result: success.
