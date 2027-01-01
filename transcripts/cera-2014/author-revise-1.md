# cera-2014 · author-revise-1 · run 53085687774

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; git log --oneline | head; ls . entries/cera-2014 transcripts/cera-2014 paper questions docs; cat transcripts/cera-2014/verifier-1-report.md; wc docs/protocol.md entries/cera-2014/*
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/918eb87d-1de2-4ee8-8724-fcec3c44494a/tool-results/bscs2tsps.txt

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
Fri Jan  1 04:20:38 UTC 2027
2fbeb6c5 Agent run on cera-2014: verifier-1 (success)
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
[... 542 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 30,
 "limit": 400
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
[... 380 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 430,
 "limit": 390
}
```

```
430	  Aim for under ten minutes, and keep every notebook under sixty in your own
431	  run. The verifier's re-run and the pull request's checks allow eighty, as a
432	  download from the archive can be slower there; that margin is not for
433	  using. If the analysis
434	  runs many small model fits, limit linear-algebra threads to one.
435	- **Keep it within memory.** The runner has 16 GB of memory and 4 CPUs, shared
436	  with the agent itself. Read a large file as a stream (decompress and iterate
437	  over it, or read the slices needed), not whole into memory; hold one large
438	  file's contents at a time; and run in parallel only as many as fit. A run
439	  that exhausts the memory ends the whole job, with nothing saved: on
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
[... 370 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/cera-2014/insula_fc.py"
}
```

```
1	"""Streaming, preprocessing and group maps for OpenNeuro ds000133 (Cera, Tartaro & Sensi 2014).
2	
3	Where each parameter comes from is given in brackets.
4	
5	  [P] [S] [F] [W] [B] [R]  the shared details of claims/cera-2014.yaml, which cite the paper
6	  [paper: ...]             a passage of the paper, or of the original study it refers to for the
7	                           acquisition (Esposito et al. 2013, doi:10.1371/journal.pone.0069224)
8	  [assumption]             a choice the paper leaves open that could matter
9	  [deviation]              a step that differs from the paper's
10	  [standard choice]        a choice that is not expected to change an outcome
11	
12	The paper's analysis was made in BrainVoyager QX 2.3. This module does the same steps with ANTs
13	(registration, segmentation) and numpy/scipy (everything else).
14	"""
15	
16	import gzip
17	import hashlib
18	import io
19	import os
20	import re
[... 681 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/cera-2014/{README.md,entry.yaml}; ls -la attempts/*cera* claims/*cera* questions/*cera* targets/*cera* papers/*cera* executed/*cera* summaries/*cera*; nproc; free -g; df -h . $TMPDIR; cat transcripts/cera-2014/author-report.md
```

```
# Cera, Tartaro & Sensi (2014) from OpenNeuro ds000133

Tests the findings of [Cera et al. (2014)](https://doi.org/10.1371/journal.pone.0107145) on
[OpenNeuro ds000133](https://openneuro.org/datasets/ds000133/versions/00001), resting-state fMRI of 26 men
before and after modafinil (13) or placebo (13).

| Claim | Outcome |
|---|---|
| No group difference before treatment | Reproduced |
| Regions connected with the anterior insula seeds at T0 | Not reproduced |
| Regions connected with the posterior insula seeds at T0 | Not reproduced |
| Anterior and posterior seeds have distinct patterns | Partially reproduced |
| Anterior seeds' maps are similar at T1 | Reproduced |
| Anterior seeds are also connected with STG and dlPFC at T1 | Partially reproduced |
| Regions connected with the posterior insula seeds at T1 | Not reproduced |
| No drug effect for the other three seeds | Reproduced |
| Modafinil increases the connectivity of the right posterior insula | Not reproduced |
| The regions and clusters of that increase (six claims) | Not reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
[... 136 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('entries/cera-2014/reproduce_cera_2014.ipynb'))
for i,c in enumerate(nb['cells']): print(f'##### {i} {c["cell_type"]} {c.get("id")}'); print(''.join(c['source']))
E
```

```
<persisted-output>
Output too large (45KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/918eb87d-1de2-4ee8-8724-fcec3c44494a/tool-results/bekfxlh3z.txt

Preview (first 2KB):
##### 0 markdown cell000
# Reproducing Cera, Tartaro and Sensi (2014) from OpenNeuro ds000133

**Paper.** Cera N, Tartaro A, Sensi SL (2014). Modafinil Alters Intrinsic Functional Connectivity of the
Right Posterior Insula: A Pharmacological Resting State fMRI Study. *PLoS ONE* 9(9): e107145.
[doi:10.1371/journal.pone.0107145](https://doi.org/10.1371/journal.pone.0107145). The claims file was
written from the full text of the version of record and its two supplementary files.

**Dataset.** [OpenNeuro ds000133](https://openneuro.org/datasets/ds000133/versions/00001), snapshot
00001 ([doi:10.18112/openneuro.ds000133.v00001](https://doi.org/10.18112/openneuro.ds000133.v00001)).
The paper cites no version, and this is the only snapshot. Files are read into memory at the addresses
the archive pins to the snapshot. The `id` (checksum) of each file read is printed below.

**What it holds.** Resting-state fMRI of 26 men, 13 given modafinil and 13 placebo, in a session
before (`pre`, T0) and one after (`post`, T1) the pill, with three runs and a T1w image per session.

[... 20 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/918eb87d-1de2-4ee8-8724-fcec3c44494a/tool-results/bekfxlh3z.txt",
 "limit": 420
}
```

```
1	##### 0 markdown cell000
2	# Reproducing Cera, Tartaro and Sensi (2014) from OpenNeuro ds000133
3	
4	**Paper.** Cera N, Tartaro A, Sensi SL (2014). Modafinil Alters Intrinsic Functional Connectivity of the
5	Right Posterior Insula: A Pharmacological Resting State fMRI Study. *PLoS ONE* 9(9): e107145.
6	[doi:10.1371/journal.pone.0107145](https://doi.org/10.1371/journal.pone.0107145). The claims file was
7	written from the full text of the version of record and its two supplementary files.
8	
9	**Dataset.** [OpenNeuro ds000133](https://openneuro.org/datasets/ds000133/versions/00001), snapshot
10	00001 ([doi:10.18112/openneuro.ds000133.v00001](https://doi.org/10.18112/openneuro.ds000133.v00001)).
11	The paper cites no version, and this is the only snapshot. Files are read into memory at the addresses
12	the archive pins to the snapshot. The `id` (checksum) of each file read is printed below.
13	
14	**What it holds.** Resting-state fMRI of 26 men, 13 given modafinil and 13 placebo, in a session
15	before (`pre`, T0) and one after (`post`, T1) the pill, with three runs and a T1w image per session.
16	
17	**Outside inputs.** The Talairach Daemon label volume (talairach.org), which names the regions, as the
18	claims file asks; the MNI152NLin2009cAsym template and brain mask (TemplateFlow), the target of the
19	normalization; the MNI to Talairach matrix of Lancaster et al. (2007). None holds measurements of these
20	subjects. The first two are checked against their SHA-256.
[... 400 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/918eb87d-1de2-4ee8-8724-fcec3c44494a/tool-results/bekfxlh3z.txt",
 "offset": 421
}
```

```
421	
422	
423	def shares(fk, kw, ses):
424	    rows = []
425	    for h in ("lh", "rh"):
426	        for g in GROUPS:
427	            a, p = (within_map(g, ses, x + h, fk, **kw)[0] for x in ("AI", "PI"))
428	            rows.append({"hemisphere": h, "group": g, "frontal, anterior seed": a[FRONTAL].mean(), "frontal, posterior seed": p[FRONTAL].mean(),
429	                         "sensorimotor, anterior seed": a[SENSORIMOTOR].mean(), "sensorimotor, posterior seed": p[SENSORIMOTOR].mean()})
430	    return pd.DataFrame(rows)
431	
432	
433	def judge(fk, b, kw):
434	    d = {}
435	    for ses in fc.SESSIONS:
436	        t = shares(fk, kw, ses)
437	        d[ses + " frontal"] = int((t.iloc[:, 2] > t.iloc[:, 3]).sum())
438	        d[ses + " sensorimotor"] = int((t.iloc[:, 5] > t.iloc[:, 4]).sum())
439	    return graded(d["pre frontal"] + d["pre sensorimotor"], 8), d
440	
[... 369 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/cera-2014-01.yaml
```

```
schema_version: 3
id: cera-2014-01
datasets:
- archive: openneuro
  id: ds000133
  version: "00001"
  doi: 10.18112/openneuro.ds000133.v00001
  relation: primary
paper: doi:10.1371/journal.pone.0107145
date: 2026-12-31
entry: cera-2014
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 233 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/cera-2014.yaml"
}
```

```
1	# Claims for Cera, Tartaro & Sensi (2014), "Modafinil Alters Intrinsic Functional Connectivity of the
2	# Right Posterior Insula: A Pharmacological Resting State fMRI Study", PLoS ONE 9(9), e107145.
3	# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
4	# 2026-12-31, protocol as stated in docs/protocol.md.
5	#
6	# TEXT READ. The version of record as served by PubMed Central (PMC4169531, JATS flattened to text),
7	# main text, Methods, Tables 1 and 2, figure legends. Both supplementary files were read. S001 is the
8	# CONSORT checklist. S002 (Protocol S1, in Italian, scanned) is the 2009 study protocol and
9	# ethics approval. It has no seed analysis and fixes no detail left open below.
10	# No PDF of the article was supplied, so the figures were read from their legends only.
11	# The Methods send the reader to the original study (their reference 14, Esposito et al. 2013, PLoS
12	# ONE 8(7), e69224) for the study group, design and acquisition. Its Methods were read online for
13	# those details alone, and are cited below as "original study".
14	#
15	# CODE. The paper links none. The analysis was made in BrainVoyager QX 2.3.
16	#
17	# WHAT WAS SEEN OF THE DATASET. Title and description, and, from the registry's own index
18	# (targets/openneuro.json), its counts of subjects (26), sessions (pre, post) and files by type. No
19	# data, participants table, README or sidecar was opened. No criterion uses the counts.
20	#
[... 583 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('executed/cera-2014/reproduce_cera_2014.ipynb'))
for i,c in enumerate(nb['cells']):
  if c['cell_type']!='code': continue
  t=''
  for o in c['outputs']:
    t+=''.join(o.get('text',o.get('data',{}).get('text/plain','')))
  print(f'##### {i}'); print(t)
E
```

```
<persisted-output>
Output too large (89.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/918eb87d-1de2-4ee8-8724-fcec3c44494a/tool-results/b75p1lru0.txt

Preview (first 2KB):
##### 1
52 sessions of ds000133 snapshot 00001 preprocessed in 20 min

##### 3
Participants by group: {'MODAFINIL': 13, 'PLACEBO': 13} ; sex: ['Male'] ; handedness: ['Right']
Runs per session: [3] ; runs in all: 156
Image shapes: {(64, 64, 30, 145): 156}
TR in the headers: 1.6699 to 1.6726 s (original study: 1671 ms)
Runs with the same voxel data as another run: 0
All runs of a session share one affine: True
Mean signal of the first 5 volumes over the rest: 0.9922 to 1.0130
Every BOLD file matches the MD5 in its snapshot id: True

Preprocessing, per session:
sub  ses anat  r_template  brain_ml   csf    gm    wm  n_wm  n_wm_eroded  n_csf  covered  fd_mm  max_shift_mm     group
 01  pre  pre       0.669  1369.672 0.207 0.416 0.376  9397         3264    440    0.927  0.169         0.634 MODAFINIL
[... 11 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/918eb87d-1de2-4ee8-8724-fcec3c44494a/tool-results/b75p1lru0.txt",
 "offset": 60,
 "limit": 340
}
```

```
60	 23  pre  pre       0.621  1458.944 0.193 0.405 0.402 11070         4264    351    0.921  0.175         1.894   PLACEBO
61	 23 post post       0.632  1450.800 0.197 0.403 0.400 11052         4251    325    0.923  0.144         0.902   PLACEBO
62	 24  pre  pre       0.652  1402.072 0.217 0.410 0.373 10564         4238    523    0.928  0.135         0.476   PLACEBO
63	 24 post post       0.650  1409.800 0.215 0.414 0.371 10599         4283    502    0.932  0.168         1.085   PLACEBO
64	 25  pre  pre       0.649  1467.992 0.207 0.397 0.396 11635         4869    507    0.913  0.197         0.646 MODAFINIL
65	 25 post post       0.645  1469.464 0.209 0.397 0.394 11776         5035    486    0.906  0.190         0.564 MODAFINIL
66	 26  pre  pre       0.653  1366.872 0.201 0.429 0.370  9892         3761    223    0.923  0.187         0.703   PLACEBO
67	 26 post post       0.639  1374.664 0.208 0.426 0.365 10040         3879    263    0.933  0.160         0.867   PLACEBO
68	
69	Framewise displacement (mm), mean by group and session:
70	group      ses 
71	MODAFINIL  post    0.180
72	           pre     0.204
73	PLACEBO    post    0.191
74	           pre     0.205
75	
76	Voxels: 56467 in the template's brain mask, 44178 covered by every session and analysed
77	Sessions whose T1w image is most like the same subject's other session: 52 of 52 (sub-08 uses one image twice)
78	
79	##### 5
[... 320 more lines not kept]
```

**Agent calls Bash**

```bash
cat executed/cera-2014/result.json executed/cera-2014/.clean-run.json; git status --short | head; sed -n 1,80p docs/agents/author-revise*.md | head -120; ls docs/agents; python tools/entry.py --help | head -30; grep -n "fdr\|q_min" entries/cera-2014/insula_fc.py | head; tail -60 transcripts/cera-2014/verifier-1.md | cut -c1-1500
```

```
{
 "entry": "cera-2014",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_cera_2014.ipynb",
   "ok": true,
   "seconds": 1328,
   "error": null
  }
 ]
}
{
 "entry": "cera-2014",
 "hash": "fd2bca8f7749c9a7021941c14a813b8d64ad8e12d7f6cf896b18aa1b91b36b86",
 "finished": 1798774507,
 "results": [
  {
   "notebook": "reproduce_cera_2014.ipynb",
   "ok": true,
[... 139 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/918eb87d-1de2-4ee8-8724-fcec3c44494a/tool-results/b75p1lru0.txt",
 "offset": 400
}
```

```
400	  setting  F  K        outcome  PIlh MODA  PIlh PLAC  PIrh MODA  PIrh PLAC  pairs found  of
401	     main F1 K1 not_reproduced          2          2          2          2            8  28
402	     main F1 K2 not_reproduced          1          2          2          2            7  28
403	     main F2 K1 not_reproduced          1          0          2          0            3  28
404	     main F2 K2 not_reproduced          1          0          2          0            3  28
405	ascending F1 K1 not_reproduced          3          2          3          2           10  28
406	ascending F1 K2 not_reproduced          3          2          2          2            9  28
407	ascending F2 K1 not_reproduced          1          0          2          0            3  28
408	ascending F2 K2 not_reproduced          1          0          2          0            3  28
409	    drop5 F1 K1 not_reproduced          2          2          3          2            9  28
410	    drop5 F1 K2 not_reproduced          2          2          2          2            8  28
411	    drop5 F2 K1 not_reproduced          2          0          2          0            4  28
412	    drop5 F2 K2 not_reproduced          1          0          2          0            3  28
413	       N2 F1 K1 not_reproduced          4          3          3          2           12  28
414	       N2 F1 K2 not_reproduced          3          4          2          2           11  28
415	       N2 F2 K1 not_reproduced          4          1          2          0            7  28
416	       N2 F2 K2 not_reproduced          2          1          2          0            5  28
417	
418	Main reading: not_reproduced; outcomes over the claims file's readings: {'not_reproduced': 4} ; over all settings: {'not_reproduced': 16}
419	
[... 518 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "table 2\|table 1\|slice\|interleav" paper/*.txt | cut -c1-300; grep -n "Table 2" paper/*.txt | head; wc paper/*.txt; date -u
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json')) if __import__('os').path.exists('schemas/attempt.schema.json') else None
import os;print(os.listdir('schemas'))
E
grep -rn -A60 '"verifications"' schemas/*attempt* | head -120; grep -ln "^verifications" attempts/*.yaml | tail -3; f=$(grep -ln "^verifications" attempts/*.yaml | tail -1); grep -n -A45 "^verifications" $f
```

```
['paper-match.schema.json', 'attempt.schema.json', 'claims.schema.json', 'entry.schema.json', 'record.schema.json']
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
[... 91 more lines not kept]
```

**Agent**

Before editing, I'm checking the slice order on the real data. That is the verifier's main point, and its answer decides which settings to run.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/dev; echo $TMPDIR; cat > $TMPDIR/dev/slices.py <<'E'
import sys; sys.path.insert(0,'entries/cera-2014')
import insula_fc as fc, numpy as np
from concurrent.futures import ThreadPoolExecutor
import os
files=fc.list_files()
def one(j):
    s,e,r=j
    img,_=fc.read_nifti(files,fc.bold_name(s,e,r)); d=np.asarray(img.dataobj,np.float32)
    m=d.mean(3); mask=m>0.25*m.max()
    ts=np.zeros((30,145)); n=np.zeros(30)
    for z in range(30):
        n[z]=mask[:,:,z].sum()
        if n[z]: ts[z]=d[:,:,z][mask[:,:,z]].mean(0)/m[:,:,z][mask[:,:,z]].mean()
    return ts,n,float(img.header['pixdim'][4]), (int(img.header['slice_code']),float(img.header['slice_duration']),str(img.header['descrip']),str(img.header['dim_info']))
jobs=[(s,e,r) for s in fc.SUBJECTS for e in fc.SESSIONS for r in fc.RUNS]
with ThreadPoolExecutor(3) as p: out=list(p.map(one,jobs))
np.savez(os.environ['TMPDIR']+'/dev/slices.npz',ts=np.array([o[0] for o in out]),n=np.array([o[1] for o in out]),tr=[o[2] for o in out])
print(set(o[3] for o in out))
print(fc.read_text(files,'task-rest_bold.json')); print(fc.read_text(files, fc.bold_name("01","pre",1).replace('.nii.gz','.json')))
E
time executed/cera-2014/.venv/bin/python $TMPDIR/dev/slices.py
```

```
/tmp/claude-1001
{(0, 0.0, "np.bytes_(b'TE=35;Time=0.000')", '0')}
{
   "TaskName": "Resting State",
   "TaskInstructions": " Subjects were asked to relax while fixating the central point in the middle of a grey-background screen that was projected on a LCD screen and viewed through a mirror placed above the subject head.",
   "TaskDescription": "Resting state BOLD data were separated in three runs lasting four minutes each.",
   "CogAtlasID": "trm_4c8a834779883",
   "Manufacturer": "Philips",
   "ManufacturerModelName": "Achieva",
   "MagneticFieldStrength": 3.00,
   "EPIFactor": 39, 
   "EchoTime": 0.035, 
   "NumberOfEchoes": 1, 
   "NumberOfSlices": 30, 
   "FlipAngle": 75.0,
   "PatientPosition": "Head First Supine", 
   "PhaseEncodingDirection": "i", 
   "PreparationDirection": "Anterior-Posterior", 
   "ScanMode": "MS", 
   "ScanOptions": [
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/order.py <<'E'
import numpy as np, os
d=np.load(os.environ['TMPDIR']+'/dev/slices.npz'); ts=d['ts'];n=d['n'];tr=1.671
ns,nt=30,145
t=np.arange(nt)-72
x=ts-ts.mean(-1,keepdims=True); x=x-(x@t)[...,None]*t/(t@t); sd=x.std(-1,keepdims=True); x=np.where(n[...,None]>150,x/np.where(sd>0,sd,1),0)
F=np.fft.rfft(x*np.hanning(nt),axis=-1); f=np.fft.rfftfreq(nt,tr)
def csd(b): return np.einsum('rzf,rwf->rzw',F[:,:,b],F[:,:,b].conj())
def times(name):
    o={'asc':np.arange(30),'desc':np.arange(30)[::-1],
     'int asc odd first':np.r_[0:30:2,1:30:2],'int asc even first':np.r_[1:30:2,0:30:2],
     'int desc top first':np.r_[29:-1:-2,28:-1:-2],'int desc 2nd first':np.r_[28:-1:-2,29:-1:-2]}
    o['philips step6 asc']=np.concatenate([np.arange(k,30,6) for k in range(6)]);o['philips step5 asc']=np.concatenate([np.arange(k,30,5) for k in range(5)])
    o['philips step6 desc']=29-o['philips step6 asc'];o['philips step5 desc']=29-o['philips step5 asc']
    r=np.empty(30);r[o[name]]=np.arange(30);return r*tr/30
names=['asc','desc','int asc odd first','int asc even first','int desc top first','int desc 2nd first','philips step6 asc','philips step6 desc','philips step5 asc','philips step5 desc']
for lo,hi in ((.02,.1),(.1,.18),(.18,.29)):
    b=(f>lo)&(f<hi)
    S=csd(b).sum(0); P=np.sqrt(np.outer(S.diagonal().real,S.diagonal().real)); C=S/np.where(P>0,P,1)
    fc_=(f[b]*(np.abs(F[:,4:26][:,:,b])**2).sum((0,1))).sum()/(np.abs(F[:,4:26][:,:,b])**2).sum()
    print(f'band {lo}-{hi} mean f {fc_:.3f}')
    for lag in (1,2,3,5,6):
        for par in (0,1):
            z=np.arange(4,26-lag); z=z[z%2==par]; s=S[z+lag,z].sum(); co=C[z+lag,z]
            print(lag,'from even idx' if par==0 else 'from odd idx',f'{np.angle(s)/2/np.pi/fc_:+.3f} s coh {abs(co).mean():.3f}',end=' | ')
        print()
    # score: align phases
    zz=np.arange(4,26)
    FF=F[:,zz][:,:,b]; fb=f[b]
    for nm in names:
        tt=times(nm)[zz]
        # slice z read at tt: its series = s(t+tt) -> undo with exp(-i2pi f tt)
        A=FF*np.exp(-2j*np.pi*fb*tt[:,None]); 
        num=(np.abs(A.sum(1))**2).sum(-1); den=(np.abs(FF)**2).sum((1,2))*len(zz)
        # adjacent only
        adj=(A[:,1:]*A[:,:-1].conj()).real.sum((1,2))/np.sqrt((np.abs(A[:,1:])**2).sum((1,2))*(np.abs(A[:,:-1])**2).sum((1,2)))
        print(f'{nm:20} all {(num/den).mean():.4f} adj {adj.mean():.4f}')
    A=FF;print('none', (((np.abs(A.sum(1))**2).sum(-1))/((np.abs(FF)**2).sum((1,2))*len(zz))).mean(), ((A[:,1:]*A[:,:-1].conj()).real.sum((1,2))/np.sqrt((np.abs(A[:,1:])**2).sum((1,2))*(np.abs(A[:,:-1])**2).sum((1,2)))).mean())
E
executed/cera-2014/.venv/bin/python $TMPDIR/dev/order.py
```

```
band 0.02-0.1 mean f 0.048
1 from even idx +0.080 s coh 0.862 | 1 from odd idx +0.075 s coh 0.866 | 
2 from even idx +0.114 s coh 0.772 | 2 from odd idx +0.080 s coh 0.785 | 
3 from even idx +0.120 s coh 0.776 | 3 from odd idx +0.122 s coh 0.777 | 
5 from even idx +0.217 s coh 0.743 | 5 from odd idx +0.212 s coh 0.742 | 
6 from even idx +0.330 s coh 0.716 | 6 from odd idx +0.227 s coh 0.726 | 
asc                  all 0.6898 adj 0.8467
desc                 all 0.6651 adj 0.8458
int asc odd first    all 0.6774 adj 0.8165
int asc even first   all 0.6747 adj 0.8111
int desc top first   all 0.6632 adj 0.8149
int desc 2nd first   all 0.6649 adj 0.8120
philips step6 asc    all 0.6682 adj 0.8283
philips step6 desc   all 0.6688 adj 0.8279
philips step5 asc    all 0.6709 adj 0.8246
philips step5 desc   all 0.6658 adj 0.8252
none 0.6845830345763536 0.8464226270635765
band 0.1-0.18 mean f 0.132
1 from even idx +0.074 s coh 0.690 | 1 from odd idx +0.080 s coh 0.690 | 
2 from even idx +0.093 s coh 0.531 | 2 from odd idx +0.064 s coh 0.552 | 
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/motion.py <<'E'
import sys; sys.path.insert(0,'entries/cera-2014')
import insula_fc as fc, numpy as np, os
from scipy import ndimage
from concurrent.futures import ProcessPoolExecutor
def one(j):
    files,s,e,r=j
    img,_=fc.read_nifti(files,fc.bold_name(s,e,r)); d=np.asarray(img.dataobj,np.float32)
    m=d.mean(3); mask=m>0.25*m.max(); nt=d.shape[3]
    ms=ndimage.gaussian_filter(m,(1,1,0)); gx,gy=np.gradient(ms,axis=(0,1)); 
    out=np.full((30,nt,2),np.nan)
    for z in range(30):
        k=ndimage.binary_dilation(mask[:,:,z],iterations=2)
        if mask[:,:,z].sum()<150: continue
        D=ndimage.gaussian_filter(d[:,:,z],(1,1,0))[k]-ms[:,:,z][k][:,None]
        X=np.column_stack([gx[:,:,z][k],gy[:,:,z][k],ms[:,:,z][k],np.ones(k.sum())])
        out[z]=(-np.linalg.lstsq(X,D,rcond=None)[0][:2]*4).T
    return out
if __name__=='__main__':
    files=fc.list_files()
    jobs=[(files,s,e,r) for s in fc.SUBJECTS for e in fc.SESSIONS for r in fc.RUNS]
    with ProcessPoolExecutor(4) as p: o=np.array(list(p.map(one,jobs)))
    np.save(os.environ['TMPDIR']+'/dev/motion.npy',o)
E
time executed/cera-2014/.venv/bin/python $TMPDIR/dev/motion.py
cat > $TMPDIR/dev/motan.py <<'E'
import numpy as np, os
o=np.load(os.environ['TMPDIR']+'/dev/motion.npy'); tr=1.671; nt=145
o=np.nan_to_num(o); print('sd mm',o.std(2).mean((0,1)))
f=np.fft.rfftfreq(nt,tr); t=np.arange(nt)-72
for ax in (0,1):
    x=o[...,ax]; x=x-x.mean(-1,keepdims=True); x=x-(x@t)[...,None]*t/(t@t)
    F=np.fft.rfft(x*np.hanning(nt),axis=-1)
    for lo,hi in ((.01,.05),(.05,.1),(.1,.18),(.18,.29),(.03,.29)):
        b=(f>lo)&(f<hi); 
        row=[]
        for lag in (1,2,3,5,10,15):
            z=np.arange(4,26-lag); c=F[:,z+lag][:,:,b]*F[:,z][:,:,b].conj()
            # LS lag: maximise Re sum c exp(-i2pi f tau)
            tau=np.linspace(-1.2,1.2,961); 
            cc=c.sum(1) # run x f
            g=(cc[:,:,None]*np.exp(-2j*np.pi*f[b][:,None]*tau)).real.sum(1)
            pooled=tau[g.sum(0).argmax()]; 
            par=[tau[(c[:,z%2==p].sum((0,1))[:,None]*np.exp(-2j*np.pi*f[b][:,None]*tau)).real.sum(0).argmax()] for p in (0,1)]
            nrm=tau[(g/np.abs(cc).sum(1)[:,None]).sum(0).argmax()]
            sub=g.reshape(26,6,-1).sum(1); st=tau[sub.argmax(1)]
            coh=abs(c.sum((0,1)))/1
            row.append(f'{lag}: {pooled:+.3f} nrm {nrm:+.3f} par {par[0]:+.2f}/{par[1]:+.2f} exp {lag*tr/30:.3f} subj+ {(st>0).sum()} med {np.median(st):+.3f}')
        print('xy'[ax],lo,hi,*row,sep='\n   ')
E
executed/cera-2014/.venv/bin/python $TMPDIR/dev/motan.py; date -u
```

```
real	0m53.549s
user	1m12.745s
sys	0m15.389s
sd mm [0.06431641 0.12911285]
x
   0.01
   0.05
   1: -0.045 nrm -0.070 par +0.04/-0.13 exp 0.056 subj+ 9 med -0.049
   2: -0.115 nrm -0.172 par -0.13/-0.10 exp 0.111 subj+ 7 med -0.105
   3: -0.147 nrm -0.162 par -0.06/-0.24 exp 0.167 subj+ 7 med -0.152
   5: -0.265 nrm -0.160 par -0.17/-0.37 exp 0.279 subj+ 7 med -0.251
   10: -0.402 nrm +0.015 par -0.37/-0.43 exp 0.557 subj+ 11 med -0.042
   15: -0.622 nrm -0.037 par -0.64/-0.59 exp 0.836 subj+ 15 med +0.064
x
   0.05
   0.1
   1: -0.010 nrm -0.015 par -0.02/+0.00 exp 0.056 subj+ 11 med -0.034
   2: -0.012 nrm -0.032 par -0.01/-0.01 exp 0.111 subj+ 6 med -0.057
   3: -0.027 nrm -0.037 par -0.04/-0.01 exp 0.167 subj+ 8 med -0.074
   5: -0.020 nrm +0.018 par -0.03/-0.01 exp 0.279 subj+ 11 med -0.049
[... 75 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/ctrl.py <<'E'
import sys; sys.path.insert(0,'entries/cera-2014'); sys.path.insert(0,sys.argv[0].rsplit('/',1)[0])
import insula_fc as fc, numpy as np, os
from scipy import ndimage
from concurrent.futures import ProcessPoolExecutor
TR=1.671; f=np.fft.rfftfreq(145,TR); t=np.arange(145)-72
def est(d):
    m=d.mean(3); mask=m>0.25*m.max(); ms=ndimage.gaussian_filter(m,(1,1,0)); gx,gy=np.gradient(ms,axis=(0,1)); out=np.zeros((30,145,2))
    for z in range(30):
        if mask[:,:,z].sum()<150: continue
        k=ndimage.binary_dilation(mask[:,:,z],iterations=2); D=ndimage.gaussian_filter(d[:,:,z],(1,1,0))[k]-ms[:,:,z][k][:,None]
        X=np.column_stack([gx[:,:,z][k],gy[:,:,z][k],ms[:,:,z][k],np.ones(k.sum())]); out[z]=(-np.linalg.lstsq(X,D,rcond=None)[0][:2]*4).T
    return out
def spec(d):
    m=d.mean(3); mask=m>0.25*m.max(); r=np.full((30,4),np.nan)
    for z in range(30):
        k=mask[:,:,z]
        if k.sum()<150: continue
        x=d[:,:,z][k]; x=x-x.mean(1,keepdims=True); P=(np.abs(np.fft.rfft(x*np.hanning(145),axis=1))**2)
        r[z]=[np.median(P[:,(f>a)&(f<b)].mean(1)) for a,b in ((.12,.16),(.2,.24),(.26,.28),(.285,.3))]
    return r
def one(a):
    files,s=a
    img,_=fc.read_nifti(files,fc.bold_name(s,'pre',2)); d=np.asarray(img.dataobj,np.float32); dt=str(img.header.get_data_dtype()); sl=(float(img.header['scl_slope']),float(img.header['scl_inter']))
    res={'real':est(d)}
    # control: real noise (volumes shifted so lag-free part stays), plus imposed rigid motion seen at each slice's time
    from scipy.interpolate import CubicSpline
    p=res['real'][8:22].mean(0) # whole-head in-plane motion of this run
    m=d.mean(3); gx,gy=np.gradient(m,axis=(0,1)); rng=np.random.default_rng(0)
    for nm,rank in (('asc',np.arange(30)),('desc',np.arange(30)[::-1]),('none',np.zeros(30))):
        syn=np.empty_like(d)
        cs=CubicSpline(np.arange(145),p,axis=0)
        for z in range(30):
            q=cs(np.clip(np.arange(145)+rank[z]/30,0,144))/4
            syn[:,:,z]=m[:,:,z][...,None]-gx[:,:,z][...,None]*q[:,0]-gy[:,:,z][...,None]*q[:,1]
        sd=np.diff(d[20:44,20:44,10:20],axis=3).std()/2**.5
        syn+=rng.normal(0,sd,syn.shape).astype(np.float32); res[nm]=est(syn)
    return res,spec(d),dt,sl
if __name__=='__main__':
    files=fc.list_files()
    with ProcessPoolExecutor(4) as pl: o=list(pl.map(one,[(files,s) for s in fc.SUBJECTS[::2]]))
    print(set(x[2] for x in o),[x[3] for x in o][:4])
    tau=np.linspace(-1.2,1.2,961)
    for nm in o[0][0]:
        for ax in (0,1):
            x=np.array([r[0][nm][...,ax] for r in o]); x=x-x.mean(-1,keepdims=True); x=x-(x@t)[...,None]*t/(t@t); F=np.fft.rfft(x*np.hanning(145),axis=-1); b=(f>.05)&(f<.29)
            L=[]
            for lag in (1,3,5,8):
                z=np.arange(4,26-lag); c=(F[:,z+lag][:,:,b]*F[:,z][:,:,b].conj()).sum(1); g=(c[:,:,None]*np.exp(-2j*np.pi*f[b][:,None]*tau)).real.sum(1)
                coh=abs(c.sum())/np.sqrt((abs(F[:,z+lag][:,:,b])**2).sum()*(abs(F[:,z][:,:,b])**2).sum())
                L.append(f'{lag}: {tau[g.sum(0).argmax()]:+.3f} (coh {coh:.2f}) exp {lag*TR/30:.3f}')
            print(nm,'xy'[ax],L)
    S=np.array([x[1] for x in o]); print('ratio to .12-.16 by slice (.2-.24,.26-.28,.285-.3)'); R=np.nanmedian(S[...,1:]/S[...,:1],0); print(R.round(2).tolist())
E
time executed/cera-2014/.venv/bin/python $TMPDIR/dev/ctrl.py
```

```
/tmp/claude-1001/dev/ctrl.py:52: RuntimeWarning: All-NaN slice encountered
  S=np.array([x[1] for x in o]); print('ratio to .12-.16 by slice (.2-.24,.26-.28,.285-.3)'); R=np.nanmedian(S[...,1:]/S[...,:1],0); print(R.round(2).tolist())
{'int16'} [(nan, nan), (nan, nan), (nan, nan), (nan, nan)]
real x ['1: +0.000 (coh 0.62) exp 0.056', '3: -0.005 (coh 0.50) exp 0.167', '5: +0.038 (coh 0.38) exp 0.279', '8: +0.040 (coh 0.31) exp 0.446']
real y ['1: -0.005 (coh 0.84) exp 0.056', '3: -0.012 (coh 0.69) exp 0.167', '5: -0.012 (coh 0.59) exp 0.279', '8: +0.028 (coh 0.43) exp 0.446']
asc x ['1: +0.038 (coh 0.69) exp 0.056', '3: +0.165 (coh 0.68) exp 0.167', '5: +0.295 (coh 0.67) exp 0.279', '8: +0.558 (coh 0.61) exp 0.446']
asc y ['1: +0.050 (coh 0.92) exp 0.056', '3: +0.167 (coh 0.91) exp 0.167', '5: +0.310 (coh 0.89) exp 0.279', '8: +0.542 (coh 0.85) exp 0.446']
desc x ['1: -0.073 (coh 0.68) exp 0.056', '3: -0.182 (coh 0.67) exp 0.167', '5: -0.282 (coh 0.66) exp 0.279', '8: -0.555 (coh 0.64) exp 0.446']
desc y ['1: -0.050 (coh 0.92) exp 0.056', '3: -0.170 (coh 0.91) exp 0.167', '5: -0.305 (coh 0.89) exp 0.279', '8: -0.542 (coh 0.85) exp 0.446']
none x ['1: -0.002 (coh 0.76) exp 0.056', '3: +0.000 (coh 0.75) exp 0.167', '5: +0.013 (coh 0.74) exp 0.279', '8: -0.010 (coh 0.74) exp 0.446']
none y ['1: +0.000 (coh 0.94) exp 0.056', '3: +0.000 (coh 0.94) exp 0.167', '5: +0.003 (coh 0.94) exp 0.279', '8: +0.000 (coh 0.94) exp 0.446']
ratio to .12-.16 by slice (.2-.24,.26-.28,.285-.3)
[[1.14, 1.74, 1.41], [1.03, 1.55, 1.54], [1.01, 1.4, 1.21], [1.01, 1.51, 1.48], [1.0, 1.32, 1.1], [0.92, 1.21, 1.09], [0.94, 1.09, 0.91], [0.93, 1.08, 0.85], [0.9, 1.12, 0.85], [0.9, 1.28, 1.03], [0.92, 1.25, 0.98], [0.93, 1.1, 0.87], [0.92, 1.13, 0.81], [0.95, 1.23, 0.97], [0.95, 1.1, 1.02], [0.94, 1.14, 1.0], [0.89, 1.14, 0.98], [0.87, 1.1, 0.92], [0.86, 1.2, 1.03], [0.87, 1.03, 0.93], [0.93, 1.15, 0.99], [0.87, 1.1, 0.96], [0.9, 1.22, 0.96], [0.91, 1.22, 0.99], [0.93, 1.44, 1.1], [1.03, 1.43, 0.91
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/det.py <<'E'
import sys; sys.path.insert(0,'entries/cera-2014')
import insula_fc as fc, numpy as np, time, pickle
from concurrent.futures import ProcessPoolExecutor
import multiprocessing as mp
def go(a):
    files,tpl,s,e=a
    r=fc.session(files,s,e,tpl,orders=("descending","ascending")); return r
if __name__=='__main__':
    files=fc.list_files(); tpl=fc.load_template()
    jobs=[(files,tpl,'01','pre'),(files,tpl,'01','pre'),(files,tpl,'02','post'),(files,tpl,'02','post')]
    with ProcessPoolExecutor(4,mp_context=mp.get_context('spawn')) as p: o=list(p.map(go,jobs))
    for r in o: print(r['sub'],r['ses'],round(r['r_template'],6),r['brain_ml'],r['n_wm'],r['n_wm2'],r['n_csf'],r['inbrain'].mean().round(5),round(r['seconds']),round(r['seconds_anat']))
    k=("descending",0,"N1","F1","K1")
    for i in (0,2): print('max diff maps',np.abs(o[i]['maps'][k]-o[i+1]['maps'][k]).max(), 'params',np.abs(o[i]['params']-o[i+1]['params']).max())
E
time executed/cera-2014/.venv/bin/python $TMPDIR/dev/det.py 2>&1 | tail; lscpu | grep "Model name"; sed -n 30,34p "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/918eb87d-1de2-4ee8-8724-fcec3c44494a/tool-results/b75p1lru0.txt" ; grep -n "^ 01\|^ 02" /home/runner/.claude/projects/*/918eb87d*/tool-results/b75p1lru0.txt
```

```
01 pre 0.668621 1369.672 9397 3264 440 0.92705 106 28
01 pre 0.668621 1369.672 9397 3264 440 0.92705 106 28
02 post 0.626236 1398.808 8522 2926 67 0.89649 107 28
02 post 0.626236 1398.808 8522 2926 67 0.89649 107 28
max diff maps 0.0 params 0.0
max diff maps 0.0 params 0.0

real	1m53.514s
user	6m52.932s
sys	0m7.086s
Model name:                              AMD EPYC 9V74 80-Core Processor
 08  pre  pre       0.652  1367.264 0.216 0.423 0.361  9490         3652    283    0.926  0.114         0.489 MODAFINIL
 08 post  pre       0.652  1367.264 0.216 0.423 0.361  9450         3644    280    0.913  0.175         0.621 MODAFINIL
 09  pre  pre       0.635  1351.384 0.222 0.402 0.376 10325         4033    394    0.924  0.156         0.604   PLACEBO
 09 post post       0.639  1358.024 0.208 0.409 0.383 10623         4214    314    0.928  0.178         0.303   PLACEBO
 10  pre  pre       0.634  1350.792 0.234 0.392 0.373 10487         4263    536    0.925  0.199         0.584 MODAFINIL
16: 01  pre  pre       0.669  1369.672 0.207 0.416 0.376  9397         3264    440    0.927  0.169         0.634 MODAFINIL
17: 01 post post       0.662  1379.552 0.203 0.422 0.375  9293         3310    468    0.918  0.166         0.476 MODAFINIL
18: 02  pre  pre       0.618  1386.000 0.225 0.430 0.346  8285         2837    231    0.900  0.099         0.486 MODAFINIL
19: 02 post post       0.626  1398.808 0.182 0.458 0.360  8522         2926     67    0.896  0.111         0.653 MODAFINIL
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/prof.py <<'E'
import sys; sys.path.insert(0,'entries/cera-2014')
import insula_fc as fc, numpy as np, time
from scipy import ndimage
from scipy.interpolate import CubicSpline
d=np.random.default_rng(0).normal(100,5,(64,64,30,145)).astype(np.float32)
T=time.time; t=T(); a=fc.slice_time(d,1.67,'descending'); print('slice',T()-t)
n=90000; p=np.random.default_rng(1).uniform(3,27,(n,3))*[2,2,1]
t=T(); 
for k in range(20): ndimage.map_coordinates(d[...,k],p.T,order=3)
print('map',(T()-t)/20)
t=T(); 
for k in range(20): ndimage.spline_filter(d[...,k],order=3)
print('prefilter',(T()-t)/20)
v=np.zeros(fc.SHAPE,np.float32); t=T()
for k in range(20): ndimage.gaussian_filter(v,fc.FWHM/2.3548/3)
print('gauss',(T()-t)/20)
Y=np.random.default_rng(2).normal(size=(435,56467)).astype(np.float32); nu=np.random.default_rng(3).normal(size=(435,8)); S=Y[:,:4]; r=np.repeat([1,2,3],145)
t=T(); m=fc.seed_maps(Y,nu,S,r); print('seed_maps',T()-t)
# matrix form of the temporal spline
def W(shift,nt):
    return CubicSpline(np.arange(nt),np.eye(nt),axis=-1)(np.clip(np.arange(nt)+shift,0,nt-1))
t=T(); o=np.empty_like(d)
for z in range(30): o[:,:,z]=(d[:,:,z].reshape(-1,145)@W(0.5-((29-z)+.5)/30,145).astype(np.float32)).reshape(64,64,145)
print('slice mat',T()-t, np.abs(o-a).max())
E
OMP_NUM_THREADS=1 executed/cera-2014/.venv/bin/python $TMPDIR/dev/prof.py
```

```
slice 1.3629519939422607
map 0.020133841037750243
prefilter 0.0026628613471984864
gauss 0.0013208866119384765
seed_maps 0.2826683521270752
slice mat 0.0906832218170166 4.5776367e-05
```

**Agent calls Bash**

```bash
f=paper/10.1371-journal.pone.0107145.txt; sed -n 60,100p $f; sed -n 100,1852p $f | grep -v '^\s*$' | tr '\n' '|' | cut -c1-16000
```

Result: not kept, because it reads the paper's text.

**Agent**

Results are deterministic on one machine and match the verified copy here, so the 11 against 12 difference came from a different computer. Now I'm writing the helper changes.

**Agent calls Bash**

```bash
cp entries/cera-2014/insula_fc.py $TMPDIR/dev/old_insula_fc.py; cat > $TMPDIR/dev/edit_helper.py <<'E'
p='entries/cera-2014/insula_fc.py'; s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
i=s.index('def slice_time(d, tr, order):'); j=s.index('def _rot(rx, ry, rz):')
s=s[:i]+'''# The orders in which the slices could have been read. The paper names "slice scan time correction"
# (MRI/fMRI data analysis) without the order, and the files do not give it. Every claim is run with each of
# these [assumption]. Slice 1 is the lowest. Interleaved reading takes every other slice, then the rest.
#
# "none" leaves the data as they are. It is the main setting, because the slices of these files show no
# difference in time (see slice_series and the notebook's data check): the time to correct for, measured
# on the images, is zero.
ORDERS = ("none", "descending", "ascending", "interleaved descending", "interleaved ascending")


def slice_rank(n, order):
    """The place of each slice in the order of reading, 0 for the first."""
    up = np.arange(n)
    seq = np.r_[up[::2], up[1::2]] if order.startswith("interleaved") else up
    if order.endswith("descending"):
        seq = n - 1 - seq
    elif not order.endswith("ascending"):
        raise ValueError(order)
    return np.argsort(seq)


def slice_time(d, order):
    """Shift every slice to the middle of the volume, with a cubic spline in time (d: x, y, z, t)."""
    if order == "none":
        return d
    n, nt = d.shape[2], d.shape[3]
    rank, t, out = slice_rank(n, order), np.arange(nt), np.empty_like(d)
    for z in range(n):
        shift = 0.5 - (rank[z] + 0.5) / n  # in volumes; the slice was read at rank/n of the volume
        w = CubicSpline(t, np.eye(nt), axis=-1)(np.clip(t + shift, 0, nt - 1))  # the spline is linear in the data
        out[:, :, z] = (d[:, :, z].reshape(-1, nt) @ w.astype(d.dtype)).reshape(d[:, :, z].shape)
    return out


'''+s[j:]
i=s.index('def slice_spectrum(d, tr):'); j=s.index('def session(files, sub, ses, template')
s=s[:i]+'''SERIES = ("mean signal", "shift along i", "shift along j")


def slice_series(d):
    """Three time courses of every slice, to measure when each was read: slices x time x 3.

    The mean signal of the head, and the in-plane shift of the slice (mm) along each axis, from the
    linear fit of every image to the run's mean image, its two in-plane gradients and a constant. A
    movement of the head reaches all slices at the same moment, so in slices read at different times
    it appears with a lag equal to that difference. Slices with little head in them are zero.
    """
    m = d.mean(3)
    mask = m > 0.25 * m.max()
    ms = ndimage.gaussian_filter(m, (1, 1, 0))
    gx, gy = np.gradient(ms, axis=(0, 1))
    out = np.zeros((d.shape[2], d.shape[3], 3))
    for z in range(d.shape[2]):
        if mask[:, :, z].sum() <= 150:
            continue
        out[z, :, 0] = d[:, :, z][mask[:, :, z]].mean(0) / m[:, :, z][mask[:, :, z]].mean()
        k = ndimage.binary_dilation(mask[:, :, z], iterations=2)
        y = ndimage.gaussian_filter(d[:, :, z], (1, 1, 0))[k] - ms[:, :, z][k][:, None]
        X = np.column_stack([gx[:, :, z][k], gy[:, :, z][k], ms[:, :, z][k], np.ones(k.sum())])
        out[z, :, 1:] = -4 * np.linalg.lstsq(X, y, rcond=None)[0][:2].T  # 4 mm voxels
    return out


def slice_lag(series, tr, apart, parity=None, band=(0.05, 0.29), lowest=4, highest=26):
    """The time by which a slice trails the one `apart` slices below it, and their coherence.

    series is runs x slices x time. The lag is the one that best aligns the two slices' cross-spectrum
    over the band, pooled over runs and over pairs; parity keeps the pairs whose lower slice has an even
    (0) or odd (1) index, which interleaved reading would give lags of opposite sign.
    """
    nt = series.shape[-1]
    t = np.arange(nt) - (nt - 1) / 2
    x = series - series.mean(-1, keepdims=True)
    x = x - (x @ t)[..., None] * t / (t @ t)
    f = np.fft.rfftfreq(nt, tr)
    b = (f > band[0]) & (f < band[1])
    F = np.fft.rfft(x * np.hanning(nt), axis=-1)[..., b]
    z = np.arange(lowest, highest - apart)
    if parity is not None:
        z = z[z % 2 == parity]
    lo, hi = F[:, z], F[:, z + apart]
    c = (hi * lo.conj()).sum((0, 1))
    tau = np.linspace(-1.2, 1.2, 2401)
    best = tau[(c[:, None] * np.exp(-2j * np.pi * f[b][:, None] * tau)).real.sum(0).argmax()]
    coh = np.abs(c).sum() / np.sqrt((np.abs(lo) ** 2).sum((0, 1)) * (np.abs(hi) ** 2).sum((0, 1))).sum()
    return -best, coh


def order_lag(n, tr, order, apart, parity=None, lowest=4, highest=26):
    """The mean time by which a slice is read after the one `apart` slices below it, in a given order."""
    rank = slice_rank(n, order)
    z = np.arange(lowest, highest - apart)
    if parity is not None:
        z = z[z % 2 == parity]
    return (rank[z + apart] - rank[z]).mean() * tr / n


'''+s[j:]
rep('''    nuis holds the mean WM and CSF signals and the six motion parameters. The paper averages "voxel time
    courses in each subject whole brain WM/CSF masks" (FC analysis) and does not say whether before or
    after smoothing. N1 takes them from the preprocessed, smoothed data, as the seeds are (main
    reading); N2 takes them before smoothing, with the WM mask eroded by a voxel, so that they carry
    less grey matter signal. Both are run [assumption].
''','''    nuis holds the mean WM and CSF signals and the six motion parameters. The paper averages "voxel time
    courses in each subject whole brain WM/CSF masks" (FC analysis) and does not say whether before or
    after smoothing, or how the masks were drawn. N1 takes them from the preprocessed, smoothed data, as
    the seeds are (main reading). N2 takes them before smoothing, with the WM mask eroded by a voxel, so
    that they carry less grey matter signal. "unsmoothed" and "eroded" make one of these two changes
    each. All are run [assumption].
''')
rep('def session(files, sub, ses, template, orders=("descending", "ascending"), check=None):','def session(files, sub, ses, template, orders=ORDERS):')
rep('''"global": d.mean((0, 1, 2)), "spectrum": slice_spectrum(d, raw[-1][2])})''','''"slices": slice_series(d)})''')
rep('''    # motion and coregistration, estimated once, on the data corrected with the first order
    st = [slice_time(d, tr, orders[0]) for d, _, tr in raw]
''','''    # motion and coregistration, estimated once, on the data of the first (main) order
    st = [slice_time(d, orders[0]) for d, _, _ in raw]
''')
rep('''    if check is not None:
        check.update(epi=mean, affine=aff, t1=A["t1"], bmask=A["bmask"], coreg=out + "0GenericAffine.mat")
''','')
rep('''# N2, see seed_maps
''','''# see seed_maps
''')
rep('''            st = [slice_time(d, tr, order) for d, _, tr in raw]
        Y, raw_tissue = [], []
''','''            st = [slice_time(d, order) for d, _, _ in raw]
        # the lags left in run 1 after a correction for this order: near zero if the order is the true one
        info[0].setdefault("slices_after", {})[order] = slice_series(st[0])
        Y, raw_tissue = [], []
''')
rep('tis = np.empty((nt, 2))','tis = np.empty((nt, 3))')
rep('tis[k] = v[mw2].mean(), v[mc].mean()','tis[k] = v[mw].mean(), v[mw2].mean(), v[mc].mean()')
rep('''        nuis = {"N1": np.column_stack([Y[:, mw].mean(1), Y[:, mc].mean(1), par]),
                "N2": np.column_stack([np.concatenate(raw_tissue), par])}
''','''        tis = np.concatenate(raw_tissue)
        nuis = {"N1": np.column_stack([Y[:, mw].mean(1), Y[:, mc].mean(1), par]),
                "N2": np.column_stack([tis[:, 1:], par]),
                "unsmoothed": np.column_stack([tis[:, [0, 2]], par]),
                "eroded": np.column_stack([Y[:, mw2].mean(1), Y[:, mc].mean(1), par])}
''')
rep('''for drop, n in ((0, "N1"), (5, "N1"), (0, "N2")) if order''','''for drop, n in ((0, "N1"), (5, "N1"), (0, "N2"), (0, "unsmoothed"), (0, "eroded")) if order''')
rep('''        if check is not None:
            check[order] = {"Y": Yv, "nuis": nuis, "S": S, "runs": runs}
''','')
rep('''            "epi_norm": epi_n[vox].astype(np.float32), "inbrain": inbrain[vox], "seed_r": seed_r,
            "epi_seed": [float(epi_n @ W[s]) for s in SEEDS]}
''','''            "t1_grid": A["t1_norm"].astype(np.float32), "epi_grid": epi_n.astype(np.float32), "inbrain": inbrain[vox], "seed_r": seed_r,
            "epi_seed": [float(epi_n @ W[s] / np.median(epi_n[vox][inbrain[vox]])) for s in SEEDS],  # over the brain's median
            "gm_seed": [float(A["prob"]["gm"] @ W[s]) for s in SEEDS]}
''')
# Group
rep('''class Group:
    """The sessions' seed maps and the group tests on them, over the voxels every session covers."""

    def __init__(self, results, participants, atlas, vox):
        cover = np.all([r["inbrain"] for r in results], axis=0)
        self.keep = cover
        self.vox = vox[cover]
        self.xyz = GRID[self.vox]
        self.atlas = {k: v[self.vox] for k, v in atlas.items() if k != "sha256"}
        self.maps = {(r["sub"], r["ses"]): r["maps"] for r in results}
        g = participants.set_index("participant_id")["study_group"]
        self.groups = {n: [s for s in SUBJECTS if g[f"sub-{s}"] == n] for n in ("MODAFINIL", "PLACEBO")}
''','''class Region:
    """A set of grid voxels with their coordinates and atlas labels."""

    def __init__(self, atlas, vox):
        self.vox, self.xyz = vox, GRID[vox]
        self.atlas = {k: v[vox] for k, v in atlas.items() if k != "sha256"}


class Group(Region):
    """The sessions' seed maps and the group tests on them.

    Over the voxels every session covers, or, with `at_least`, over those covered in both sessions of at
    least that many subjects of each group. The tests then use the subjects each voxel has, and their t
    is turned into the t of the same p at the full number of subjects, so that one threshold serves.
    """

    def __init__(self, results, participants, atlas, vox, at_least=None):
        cover = {(r["sub"], r["ses"]): r["inbrain"] for r in results}
        g = participants.set_index("participant_id")["study_group"]
        self.groups = {n: [s for s in SUBJECTS if g[f"sub-{s}"] == n] for n in ("MODAFINIL", "PLACEBO")}
        self.cover = {s: cover[s, "pre"] & cover[s, "post"] for s in SUBJECTS}
        self.keep = np.all([np.sum([self.cover[s] for s in m], 0) >= (at_least or len(m)) for m in self.groups.values()], 0)
        self.partial = at_least is not None
        self.maps = {(r["sub"], r["ses"]): r["maps"] for r in results}
        super().__init__(atlas, vox[self.keep])
''')
rep('''order="descending", drop=0, nuis="N1", exclude=()):
        i = list(SEEDS).index(seed)
        return np.array([self.maps[s, ses][(order, drop, nuis) + fk][i][self.keep] for s in self.groups[group]
                         if s not in exclude], dtype=float)
''','''order=ORDERS[0], drop=0, nuis="N1"):
        i = list(SEEDS).index(seed)
        x = np.array([self.maps[s, ses][(order, drop, nuis) + fk][i][self.keep] for s in self.groups[group]], dtype=float)
        if self.partial:
            x[~np.array([self.cover[s][self.keep] for s in self.groups[group]])] = np.nan
        return x
''')
rep('''        ss = sum(((x - x.mean(0)) ** 2).sum(0) for x in (a, b, a1, b1))
        df = 2 * (len(a) + len(b) - 2)  # = the two error terms' df; in a balanced design their SS add to ss
        return (a.mean(0) - b.mean(0)) / np.sqrt(ss / df * (1 / len(a) + 1 / len(b))), df


def one_sample(x):
    n = len(x)
    return x.mean(0) / (x.std(0, ddof=1) / np.sqrt(n)), n - 1


def two_sample(a, b):
    na, nb = len(a), len(b)
    s2 = (((a - a.mean(0)) ** 2).sum(0) + ((b - b.mean(0)) ** 2).sum(0)) / (na + nb - 2)
    return (a.mean(0) - b.mean(0)) / np.sqrt(s2 * (1 / na + 1 / nb)), na + nb - 2
''','''        ss = sum(_ss(x) for x in (a, b, a1, b1))
        na, nb = _n(a), _n(b)
        df = 2 * (na + nb - 2)  # = the two error terms' df; in a balanced design their SS add to ss
        return _full((np.nanmean(a, 0) - np.nanmean(b, 0)) / np.sqrt(ss / df * (1 / na + 1 / nb)), df, 2 * (len(a) + len(b) - 2))


# In the tests a missing subject is nan.


def _n(x):
    return np.isfinite(x).sum(0)


def _ss(x):
    return ((x - np.nanmean(x, 0)) ** 2 * np.isfinite(x)).sum(0) if np.isfinite(x).all() else np.nansum((x - np.nanmean(x, 0)) ** 2, 0)


def _full(t, df, full):
    """t, and where subjects are missing (df < full) the t with the same p at the full df."""
    t, less = np.array(t), df < full
    t[less] = np.sign(t[less]) * stats.t.isf(stats.t.sf(np.abs(t[less]), df[less]), full)
    return t, full


def one_sample(x):
    n = _n(x)
    return _full(np.nanmean(x, 0) / np.sqrt(_ss(x) / (n - 1) / n), n - 1, len(x) - 1)


def two_sample(a, b):
    na, nb = _n(a), _n(b)
    s2 = (_ss(a) + _ss(b)) / (na + nb - 2)
    return _full((np.nanmean(a, 0) - np.nanmean(b, 0)) / np.sqrt(s2 * (1 / na + 1 / nb)), na + nb - 2, len(a) + len(b) - 2)
''')
rep('''    return ((x - np.nanmean(x, 0)) ** 2 * np.isfinite(x)).sum(0) if np.isfinite(x).all() else np.nansum((x - np.nanmean(x, 0)) ** 2, 0)
''','''    return np.nansum((x - np.nanmean(x, 0)) ** 2, 0)
''')
rep('''def _one(job):''','''def nearest(g, mask, point):
    """[R] the voxel in mask nearest to a coordinate, and its distance in mm; None when the mask is empty."""
    if not mask.any():
        return None
    d = np.linalg.norm(g.xyz[mask] - point, axis=1)
    return g.xyz[mask][d.argmin()].astype(int).tolist(), float(d.min())


def _one(job):''')
rep('as masks over a Group\'s voxels','as masks over the voxels of a Region or Group')
open(p,'w').write(s)
E
python3 $TMPDIR/dev/edit_helper.py && grep -n "check\b\|_lag\|spectrum" entries/cera-2014/insula_fc.py
cat > $TMPDIR/dev/t1.py <<'E'
import sys; sys.path.insert(0,'entries/cera-2014'); sys.path.insert(1,sys.argv[0].rsplit('/',1)[0])
import insula_fc as fc, old_insula_fc as old, numpy as np
d=np.random.default_rng(0).normal(100,5,(8,8,30,145)).astype(np.float32)
for o in ('ascending','descending'): print(o,np.abs(fc.slice_time(d,o)-old.slice_time(d,1.67,o)).max())
for o in fc.ORDERS[1:]: print(o,fc.slice_rank(30,o)[:5],fc.slice_rank(30,o)[-4:],[round(fc.order_lag(30,1.671,o,k,p),2) for k in (1,2) for p in (0,1)])
# known lag: series read at rank*tr/n
t=np.arange(145*30)/30; r=np.random.default_rng(1); from scipy.ndimage import gaussian_filter1d
for o in fc.ORDERS[1:]:
    rank=fc.slice_rank(30,o); S=[]
    for k in range(20):
        g=gaussian_filter1d(r.normal(size=145*30),20); S.append([g[rank[z]::30] for z in range(30)])
    S=np.array(S); print(o,[(round(float(fc.slice_lag(S,1.671,k,p)[0]),3),round(fc.order_lag(30,1.671,o,k,p),3)) for k in (1,3) for p in (0,1)])
a=r.normal(size=(13,500));b=r.normal(size=(13,500))
print(np.allclose(fc.one_sample(a)[0],old.one_sample(a)[0]),np.allclose(fc.two_sample(a,b)[0],old.two_sample(a,b)[0]))
from scipy import stats
a2=a.copy();a2[:2,:]=np.nan; T,df=fc.two_sample(a2,b); R=stats.ttest_ind(a[2:],b); print(np.allclose(2*stats.t.sf(abs(T),df),R.pvalue)); T,df=fc.one_sample(a2); print(np.allclose(2*stats.t.sf(abs(T),df),stats.ttest_1samp(a[2:],0).pvalue))
E
executed/cera-2014/.venv/bin/python $TMPDIR/dev/t1.py
```

```
304:# difference in time (see slice_series and the notebook's data check): the time to correct for, measured
481:def slice_lag(series, tr, apart, parity=None, band=(0.05, 0.29), lowest=4, highest=26):
484:    series is runs x slices x time. The lag is the one that best aligns the two slices' cross-spectrum
506:def order_lag(n, tr, order, apart, parity=None, lowest=4, highest=26):
ascending 3.8146973e-05
descending 3.8146973e-05
descending [29 28 27 26 25] [3 2 1 0] [np.float64(-0.06), np.float64(-0.06), np.float64(-0.11), np.float64(-0.11)]
ascending [0 1 2 3 4] [26 27 28 29] [np.float64(0.06), np.float64(0.06), np.float64(0.11), np.float64(0.11)]
interleaved descending [29 14 28 13 27] [16  1 15  0] [np.float64(-0.84), np.float64(0.78), np.float64(-0.06), np.float64(-0.06)]
interleaved ascending [ 0 15  1 16  2] [13 28 14 29] [np.float64(0.84), np.float64(-0.78), np.float64(0.06), np.float64(0.06)]
descending [(0.053, np.float64(-0.056)), (0.053, np.float64(-0.056)), (0.16, np.float64(-0.167)), (0.16, np.float64(-0.167))]
ascending [(-0.054, np.float64(0.056)), (-0.054, np.float64(0.056)), (-0.161, np.float64(0.167)), (-0.161, np.float64(0.167))]
interleaved descending [(0.83, np.float64(-0.836)), (-0.772, np.float64(0.78)), (0.888, np.float64(-0.891)), (-0.715, np.float64(0.724))]
interleaved ascending [(-0.836, np.float64(0.836)), (0.779, np.float64(-0.78)), (-0.894, np.float64(0.891)), (0.721, np.float64(-0.724))]
True True
True
True
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/cera-2014/insula_fc.py'; s=open(p).read()
s=s.replace("    return -best, coh\n","    return best, coh\n")
s=s.replace('''    """The time by which a slice trails the one `apart` slices below it, and their coherence.

    series is runs x slices x time. The lag is the one that best''','''    """The time by which a slice was read after the one `apart` slices below it, and their coherence.

    series is runs x slices x time. A slice read later shows an event earlier in its own series. The time is the one that best''')
s=s.replace("so in slices read at different times\n    it appears with a lag equal to that difference.","so the series of two\n    slices are offset by the time between their readings.")
s=s.replace("over the band, pooled over runs and over pairs; parity keeps the pairs whose lower slice has an even\n    (0) or odd (1) index, which interleaved reading would give lags of opposite sign.","over the band, pooled over runs and over pairs. parity keeps the pairs whose lower slice has an even (0)\n    or odd (1) index; in interleaved reading the two have times of opposite sign.")
open(p,'w').write(s)
E
sed -n 455,520p entries/cera-2014/insula_fc.py
executed/cera-2014/.venv/bin/python $TMPDIR/dev/t1.py | tail -8
cat > $TMPDIR/dev/s4.py <<'E'
import sys; sys.path.insert(0,'entries/cera-2014')
import insula_fc as fc, numpy as np, time, pickle, os, resource
from concurrent.futures import ProcessPoolExecutor
import multiprocessing as mp
def go(a):
    r=fc.session(*a); return r, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6
if __name__=='__main__':
    files=fc.list_files(); tpl=fc.load_template()
    with ProcessPoolExecutor(4,mp_context=mp.get_context('spawn')) as p: o=list(p.map(go,[(files,a,b,tpl) for a,b in (('01','pre'),('04','pre'),('01','post'),('04','post'))]))
    for r,m in o: print(r['sub'],r['ses'],round(r['seconds']),round(r['seconds_anat']),f'{m:.2f} GB',np.round(r['epi_seed'],2),np.round(r['gm_seed'],2),len(r['maps']),round(sum(v.nbytes for v in r['maps'].values())/1e6),'MB')
    pickle.dump([r for r,_ in o],open(os.environ['TMPDIR']+'/dev/four.pkl','wb'))
E
time executed/cera-2014/.venv/bin/python $TMPDIR/dev/s4.py
```

```
def slice_series(d):
    """Three time courses of every slice, to measure when each was read: slices x time x 3.

    The mean signal of the head, and the in-plane shift of the slice (mm) along each axis, from the
    linear fit of every image to the run's mean image, its two in-plane gradients and a constant. A
    movement of the head reaches all slices at the same moment, so the series of two
    slices are offset by the time between their readings. Slices with little head in them are zero.
    """
    m = d.mean(3)
    mask = m > 0.25 * m.max()
    ms = ndimage.gaussian_filter(m, (1, 1, 0))
    gx, gy = np.gradient(ms, axis=(0, 1))
    out = np.zeros((d.shape[2], d.shape[3], 3))
    for z in range(d.shape[2]):
        if mask[:, :, z].sum() <= 150:
            continue
        out[z, :, 0] = d[:, :, z][mask[:, :, z]].mean(0) / m[:, :, z][mask[:, :, z]].mean()
        k = ndimage.binary_dilation(mask[:, :, z], iterations=2)
        y = ndimage.gaussian_filter(d[:, :, z], (1, 1, 0))[k] - ms[:, :, z][k][:, None]
        X = np.column_stack([gx[:, :, z][k], gy[:, :, z][k], ms[:, :, z][k], np.ones(k.sum())])
[... 60 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/prof2.py <<'E'
import sys; sys.path.insert(0,'entries/cera-2014')
import insula_fc as fc, numpy as np, cProfile, pstats
files=fc.list_files(); tpl=fc.load_template()
import unittest.mock as m
p=cProfile.Profile(); p.enable(); fc.session(files,'01','pre',tpl,orders=("none","ascending")); p.disable()
pstats.Stats(p).sort_stats('tottime').print_stats(16)
E
executed/cera-2014/.venv/bin/python $TMPDIR/dev/prof2.py | tail -25
```

```
2517715 function calls (2486705 primitive calls) in 65.542 seconds

   Ordered by: internal time
   List reduced from 7023 to 16 due to restriction <16>

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
        2   22.498   11.249   22.510   11.255 entries/cera-2014/insula_fc.py:191(_register)
     2156   19.464    0.009   19.464    0.009 {built-in method scipy.ndimage._nd_image.geometric_transform}
        1    3.147    3.147    3.154    3.154 executed/cera-2014/.venv/lib/python3.13/site-packages/ants/ops/bias_correction.py:163(n4_bias_field_correction)
     3915    2.802    0.001    2.802    0.001 {built-in method scipy.ndimage._nd_image.spline_filter1d}
     7218    2.433    0.000    2.433    0.000 {method 'read' of '_ssl._SSLSocket' objects}
     4209    2.151    0.001    2.151    0.001 {built-in method scipy.ndimage._nd_image.correlate1d}
        1    1.793    1.793   65.543   65.543 entries/cera-2014/insula_fc.py:515(session)
       24    1.471    0.061    1.595    0.066 entries/cera-2014/insula_fc.py:434(fit)
      909    1.413    0.002    1.413    0.002 entries/cera-2014/insula_fc.py:554(moved)
     2160    0.825    0.000    0.830    0.000 executed/cera-2014/.venv/lib/python3.13/site-packages/nibabel/affines.py:18(apply_affine)
       11    0.666    0.061    0.666    0.061 {method 'tobytes' of 'numpy.ndarray' objects}
        1    0.552    0.552    0.616    0.616 executed/cera-2014/.venv/lib/python3.13/site-packages/ants/ops/resample_image.py:14(resample_image)
        4    0.441    0.110    0.441    0.110 {method 'decompress' of 'zlib.Decompress' objects}
      435    0.422    0.001    7.629    0.018 entries/cera-2014/insula_fc.py:379(fit)
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/cera-2014/insula_fc.py'; s=open(p).read()
a='''    series is runs x slices x time. A slice read later shows an event earlier in its own series. The time is the one that best aligns the two slices' cross-spectrum
    over the band, pooled over runs and over pairs. parity'''
assert a in s
s=s.replace(a,'''    series is runs x slices x time. A slice read later shows an event earlier in its own series. The time
    is the one that best aligns the two slices' cross-spectrum over the band, pooled over runs and over
    pairs. parity''')
s=s.replace('''so the series of two
    slices are offset by the time between their readings. Slices with little head in them are zero.''','''so the series
    of two slices are offset by the time between their readings. Slices with little head are zero.''')
open(p,'w').write(s)
E
cat > $TMPDIR/dev/cache.py <<'E'
import sys; sys.path.insert(0,'entries/cera-2014')
import insula_fc as fc, pickle, os, time
if __name__=='__main__':
    t=time.time(); files=fc.list_files(); r=fc.load_all(files,fc.load_template())
    pickle.dump(r,open(os.environ['TMPDIR']+'/dev/all.pkl','wb')); print((time.time()-t)/60)
E
time executed/cera-2014/.venv/bin/python $TMPDIR/dev/cache.py; ls -la $TMPDIR/dev; date -u
```

```
35.26184985637665

real	35m16.430s
user	133m47.900s
sys	1m57.457s
total 1924396
drwxr-xr-x   3 runner runner       4096 Jan  1 05:08 .
drwx------ 129 runner runner       4096 Jan  1 05:06 ..
drwxr-xr-x   2 runner runner       4096 Jan  1 04:28 __pycache__
-rw-r--r--   1 runner runner 1814557151 Jan  1 05:08 all.pkl
-rw-r--r--   1 runner runner        292 Jan  1 04:33 cache.py
-rw-r--r--   1 runner runner       3302 Jan  1 04:24 ctrl.py
-rw-r--r--   1 runner runner        935 Jan  1 04:25 det.py
-rw-r--r--   1 runner runner      13604 Jan  1 04:28 edit_helper.py
-rw-r--r--   1 runner runner  139580964 Jan  1 04:31 four.pkl
-rw-r--r--   1 runner runner       1307 Jan  1 04:24 motan.py
-rw-r--r--   1 runner runner   10857728 Jan  1 04:24 motion.npy
-rw-r--r--   1 runner runner       1076 Jan  1 04:23 motion.py
-rw-r--r--   1 runner runner      29640 Jan  1 04:28 old_insula_fc.py
-rw-r--r--   1 runner runner       2570 Jan  1 04:22 order.py
[... 7 more lines not kept]
```

**Agent**

Preprocessing finished and is cached. Next I'm transcribing Table 2 for the nearest-voxel report the verifier asked for, then rewriting the notebook cells.

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/t2.py <<'E'
import re
L=[l.strip() for l in open('paper/10.1371-journal.pone.0107145.txt') if l.strip()]
i=L.index('Insula subregional seed-based correlation.',L.index('Insula subregional seed-based correlation.'))
i=next(k for k,l in enumerate(L) if l.startswith('Seed: x')); j=next(k for k,l in enumerate(L) if l.startswith('Table indicates brain regions showing seed-based'))
seed='AIlh'; cur=None; buf=[]; out={}
num=lambda s: re.fullmatch(r'[−-]?\d+(\.\d+)?',s)
k=i
S=L[i:j]; k=0
while k<len(S):
    l=S[k]
    if l.lower().startswith('seed:'):
        n=[l]; 
        seed={'−38':'AIlh','37':'AIrh','−42':'PIlh','39':'PIrh'}[re.search(r'x = (−?\d+)',l)[1]]; buf=[]
    elif re.match(r'T[01] ?[-–] ?(Drug|Placebo)',l):
        cur=(seed,l[:2],'drug' if 'Drug' in l else 'placebo'); buf=[]
    elif l in('R','L') and all(num(x) for x in S[k+1:k+5]):
        v=[x.replace('−','-') for x in S[k+1:k+5]]; out.setdefault(cur,[]).append((' '.join(buf),l,*v)); buf=[]; k+=4
    else: buf.append(l)
    k+=1
print(sum(map(len,out.values())),len(out))
import collections
def lab(s):
    for a,b in (('Insula','insula cluster'),('Parahipp','parahippocampus'),('Retro','retrosplenial PCC'),('Ventral and','ACC'),('Dorsolat','dlPFC'),('SPL','SPL'),('PCC SPL','PCC/SPL'),('PCC ang','PCC/angular'),('PCC','PCC'),('MFG','MFG'),('Extra','extrastriate'),('Cud','caudate'),('Caud','caudate'),('Aug','angular'),('Ang','angular'),('SFG/MFG','SFG/MFG'),('SFG prem','SFG'),('SFG v','SFG/ACC'),('SFG ACC','SFG/ACC'),('ACC SFG','SFG/ACC'),('ACC','ACC'),('STG','STG'),('Prefr','prefrontal'),('Precun','precuneus')):
        if s.startswith(a): return b
    return 'insula cluster' if 'Insula' in s else 'angular' if s.startswith('39') else '??'+s
txt=''
for (s,t,g),r in out.items():
    txt+=f'{s} {t} {g}: '+'; '.join(f'{lab(x[0])} {x[1]} {x[2]} {x[3]} {x[4]}' for x in r)+'\n'
    print(s,t,g,len(r),sum(int(x[5]) for x in r))
open('/tmp/claude-1001/dev/t2.txt','w').write(txt); print(txt)
E
python3 $TMPDIR/dev/t2.py
grep -n "literal\|embed" tools/*.py | head -20; python3 - <<'E'
import json
nb=json.load(open('entries/cera-2014/reproduce_cera_2014.ipynb'))
for c in nb['cells']:
    if c['cell_type']=='code': print(c['id'],c['metadata'])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat >> $TMPDIR/dev/t2.py <<'E'
keep={'ACC','SFG/ACC','SFG','SFG/MFG','dlPFC','STG','SPL','PCC/SPL'}
rows=[]
for (s,t,g),r in out.items():
    for x in r:
        l=lab(x[0]); contra={'l':'R','r':'L'}[s[2]]
        if l in keep or (l=='insula cluster' and x[1]==contra):
            rows.append(f'("{s}", "{t}", "{g}", "{l.replace("insula cluster","contralateral insula")}", {float(x[2]):g}, {float(x[3]):g}, {float(x[4]):g})')
src='TABLE2 = [\n'
line='    '
for q in rows:
    if len(line)+len(q)+2>140: src+=line.rstrip()+'\n'; line='    '
    line+=q+', '
src+=line.rstrip()+'\n]\n'
open('/tmp/claude-1001/dev/table2.src','w').write(src); print(len(rows)); print(src)
E
python3 $TMPDIR/dev/t2.py | tail -40
cat > $TMPDIR/dev/nbedit.py <<'E'
import json,os
P='entries/cera-2014/reproduce_cera_2014.ipynb'
nb=json.load(open(P)); C={c['id']:c for c in nb['cells']}
def src(i): return ''.join(C[i]['source'])
def put(i,s): C[i]['source']=s.strip('\n').splitlines(True)
def rep(i,a,b,n=1):
    s=src(i); assert s.count(a)==n,(i,s.count(a),a[:70]); put(i,s.replace(a,b))
def new(after,i,kind,s,tags=None):
    if i in C: put(i,s); return
    c={'cell_type':kind,'id':i,'metadata':({'tags':tags} if tags else {}),'source':s.strip('\n').splitlines(True)}
    if kind=='code': c.update(execution_count=None,outputs=[])
    k=[x['id'] for x in nb['cells']].index(after); nb['cells'].insert(k+1,c); C[i]=c

# ---- loading
rep('cell001','G = fc.Group(results, participants, atlas, fc.brain_voxels(template))\nREG = fc.regions(G)\nNVOX = len(G.vox)\n',
'''vox = fc.brain_voxels(template)
# "covered": the voxels every session covers (main). "all brain": those covered in both sessions of at least 10 subjects of
# each group (a choice of this notebook), each voxel tested on the subjects it has.
COVERAGE = {"covered": fc.Group(results, participants, atlas, vox), "all brain": fc.Group(results, participants, atlas, vox, at_least=10)}
COVERAGE = {n: (g, fc.regions(g), len(g.vox)) for n, g in COVERAGE.items()}
G, REG, NVOX = COVERAGE["covered"]
''')
rep('cell003','("global", "spectrum")','("slices", "slices_after")')
rep('cell003','r["t1_norm"][G.keep]','r["t1_grid"][G.vox]')
new('cell004','cell004a','code','''
# What the coverage cut removes, by region. "all brain" is the variant that keeps the voxels at least 10 subjects per group cover.
whole = fc.regions(fc.Region(atlas, vox))
size = pd.DataFrame({"brain mask": {n: int(m.sum()) for n, m in whole.items()}} | {n: {k: int(m.sum()) for k, m in c[1].items()} for n, c in COVERAGE.items()})
size["covered %"] = (100 * size["covered"] / size["brain mask"]).round(0).astype(int)
size["all brain %"] = (100 * size["all brain"] / size["brain mask"]).round(0).astype(int)
print("Voxels in all:", {"brain mask": len(vox)} | {n: c[2] for n, c in COVERAGE.items()})
print(size.to_string())
''')
new('cell004a','cell004b','code','''
# Registration, session by session. Left: the session's T1w image on the Talairach grid (z = 3) with the edge of the template's
# brain mask and ventricles. Right: its mean EPI with the same lines. Dots: the seeds, which lie at z = -2, 3, 4 and 9.
from matplotlib.lines import Line2D

tal = fc.tal2mni(fc.GRID)
t_img = fc._sample(template[0][0], template[0][1], tal, 1).reshape(fc.SHAPE)
t_mask = fc._sample(template[1][0], template[1][1], tal, 1).reshape(fc.SHAPE)
SEED_COLORS = {"AIlh": "#2a78d6", "AIrh": "#1baf7a", "PIlh": "#eda100", "PIrh": "#e34948"}
box = [-76.5, 76.5, -112.5, 79.5]


def overlays(z0, per_row=8):
    k = int(np.argmin(np.abs(fc.GRID_Z - z0)))
    inner = np.where(t_mask[:, :, k] > 0.5, t_img[:, :, k], np.nan)
    csf = np.nanpercentile(inner, 8)
    rows = int(np.ceil(len(results) * 2 / per_row))
    fig, ax = plt.subplots(rows, per_row, figsize=(1.35 * per_row, 1.72 * rows), layout="constrained")
    for a in ax.ravel():
        a.axis("off")
    for n, r in enumerate(results):
        for j, name in enumerate(("t1_grid", "epi_grid")):
            a, v = ax.ravel()[2 * n + j], r[name].reshape(fc.SHAPE)[:, :, k]
            a.imshow(v.T, origin="lower", cmap="gray", vmin=0, vmax=np.percentile(v[t_mask[:, :, k] > 0.5], 98), extent=box)
            a.contour(fc.GRID_X, fc.GRID_Y, t_mask[:, :, k].T, [0.5], colors="#86b6ef", linewidths=0.7)
            a.contour(fc.GRID_X, fc.GRID_Y, np.nan_to_num(inner, nan=1e9).T, [csf], colors="#86b6ef", linewidths=0.5)
            for s, c in fc.SEEDS.items():
                a.plot(c[0], c[1], "o", ms=2.6, color=SEED_COLORS[s], mec="white", mew=0.3)
            a.set_title(f"{r['sub']} {r['ses']} {'T1w' if j == 0 else 'EPI'}", fontsize=6, color="#52514e", pad=1)
    fig.legend(handles=[Line2D([], [], marker="o", ls="", ms=4, color=c, label=s) for s, c in SEED_COLORS.items()], loc="outside lower center", ncols=4, fontsize=8, frameon=False)
    plt.show()


overlays(3)
''')
new('cell004b','cell004c','code','''
# The same in numbers. Each session's image against the mean of the other subjects' images, over the analysed voxels, and what
# lies under each seed: the share of grey matter and the EPI signal over the brain's median.
def to_others(name):
    x = np.array([r[name][G.vox] for r in results])
    who = np.array([r["sub"] for r in results])
    return np.array([np.corrcoef(x[i], x[who != who[i]].mean(0))[0, 1] for i in range(len(x))])


qa = pd.DataFrame({"sub": [r["sub"] for r in results], "ses": [r["ses"] for r in results], "T1w r": to_others("t1_grid"), "EPI r": to_others("epi_grid")})
for i, s in enumerate(fc.SEEDS):
    qa[f"{s} grey"], qa[f"{s} EPI"] = [r["gm_seed"][i] for r in results], [r["epi_seed"][i] for r in results]
print(qa.round(2).to_string(index=False))
print("\\nOver the sessions:")
print(qa.iloc[:, 2:].describe().loc[["min", "50%", "max"]].round(2).to_string())
''')
# ---- slice order
put('cell006','''
# When was each slice read? The files do not say, so it is measured. A movement of the head reaches all slices at the same moment,
# so between slices read at different times it is offset by that difference; so is any other signal the slices share. Pairs whose
# lower slice has an even or an odd index are kept apart, because interleaved reading gives them times of opposite sign.
TR, NS = 1.671, 30
raw = np.array([i["slices"] for r in results for i in r["info"]])  # runs x slices x time x series
run1 = [r["info"][0] for r in results]
rows = []
for apart in (1, 2, 3, 5):
    for parity in (0, 1):
        row = {"slices apart": apart, "lower slice": ("even", "odd")[parity]}
        for k, name in enumerate(fc.SERIES):
            lag, coh = fc.slice_lag(raw[..., k], TR, apart, parity)
            row |= {f"{name} (s)": lag, f"coh. {k}": coh}
        rows.append(row | {o: fc.order_lag(NS, TR, o, apart, parity) for o in fc.ORDERS[1:]})
print("Time by which a slice was read after the one below it, all 156 runs, 0.05 to 0.29 Hz, with the coherence; then what each order would give:")
print(pd.DataFrame(rows).round(3).to_string(index=False))
print("\\nThe mean signal in the breathing band alone, 0.18 to 0.29 Hz:")
print(pd.DataFrame([{"slices apart": a, "lower slice": ("even", "odd")[p]} | dict(zip(("time (s)", "coherence"), fc.slice_lag(raw[..., 0], TR, a, p, band=(0.18, 0.29))))
                    for a in (1, 2, 3, 5) for p in (0, 1)]).round(3).to_string(index=False))

print("\\nControl: run 1 of each session after a correction for each order. The true order would leave no lag. A correction that is not")
print("needed puts in the opposite of its own times, which shows that the measure finds a lag of this size. Shift along j, 3 slices apart:")
rows = []
for o in fc.ORDERS:
    x = np.array([i["slices_after"][o] for i in run1])[..., 2]
    row = {"corrected for": o}
    for p in (0, 1):
        row |= {f"{('even', 'odd')[p]}: left (s)": fc.slice_lag(x, TR, 3, p)[0], f"{('even', 'odd')[p]}: put in": 0 if o == "none" else -fc.order_lag(NS, TR, o, 3, p)}
    rows.append(row)
print(pd.DataFrame(rows).round(3).to_string(index=False))

one = np.array([[fc.slice_lag(np.array([i["slices"] for r in results if r["sub"] == s for i in r["info"]])[..., k], TR, 3)[0] for k in (1, 2)] for s in fc.SUBJECTS])
seq = fc.order_lag(NS, TR, "ascending", 3)
print(f"\\nBy subject, 3 slices apart (a sequential order gives +/-{seq:.3f} s): median {np.median(one[:, 0]):+.3f} s (along i) and {np.median(one[:, 1]):+.3f} s (along j);")
print("subjects nearest to no lag, ascending, descending:", {n: [int((np.abs(one[:, k][:, None] - [0, seq, -seq]).argmin(1) == j).sum()) for j in range(3)] for k, n in enumerate(("along i", "along j"))})
sidecar = json.loads(fc.read_text(files, fc.bold_name("01", "pre", 1).replace(".nii.gz", ".json")))
print("SliceTiming in the sidecar:", "SliceTiming" in sidecar, "; in task-rest_bold.json:", "SliceTiming" in fc.read_text(files, "task-rest_bold.json"))
''')
# ---- settings
rep('cell015','SETTINGS = {"main": {}, "ascending": {"order": "ascending"}, "drop5": {"drop": 5}, "N2": {"nuis": "N2"}}\n',
'''SETTINGS = {"main": {}, "descending": {"order": "descending"}, "ascending": {"order": "ascending"}, "interleaved desc.": {"order": "interleaved descending"},
            "interleaved asc.": {"order": "interleaved ascending"}, "drop5": {"drop": 5}, "N2": {"nuis": "N2"}, "unsmoothed": {"nuis": "unsmoothed"},
            "eroded": {"nuis": "eroded"}, "all brain": {"voxels": "all brain"}}
''')
rep('cell015','OUT = {}\n','OUT, TABLES = {}, {}\n')
s=src('cell015'); i=s.index('def run_readings'); j=s.index('def within_map')
put('cell015',s[:i]+'''def run_readings(claim, judge, between=True, counts=None):
    """judge(fk, b, kw) -> (outcome, detail); prints every reading and keeps the main one.

    With `counts`, readings in which all of these columns are zero are counted in one line and not printed.
    """
    global G, REG, NVOX
    rows = []
    for name, kw in SETTINGS.items():
        G, REG, NVOX = COVERAGE[kw.get("voxels", "covered")]
        kw = {k: v for k, v in kw.items() if k != "voxels"}
        for fk in fc.FK:
            for b in fc.B_READINGS if between else ("",):
                outcome, detail = judge(fk, b, kw)
                rows.append({"setting": name, "F": fk[0], "K": fk[1], **({"B": b} if between else {}), "outcome": outcome, **detail})
    G, REG, NVOX = COVERAGE["covered"]
    t = pd.DataFrame(rows)
    OUT[claim], TABLES[claim] = t.outcome[0], t
    some = t[counts].any(axis=1) if counts else np.ones(len(t), bool)
    print(t[some].to_string(index=False) if some.any() else "No reading finds a voxel.")
    if counts:
        print(f"Readings with no voxel in {', '.join(counts)}: {int((~some).sum())} of {len(t)}, all {t[~some].outcome.unique().tolist()}")
    print(f"\\nMain reading: {t.outcome[0]}; outcomes over the claims file's readings: {t[t.setting == 'main'].outcome.value_counts().to_dict()}"
          f"; over all settings: {t.outcome.value_counts().to_dict()}")
    return t


'''+s[j:])
rep('cell015','print("Voxels of each region in the analysed mask:")\nprint({n: int(m.sum()) for n, m in REG.items()})','print("The regions\' sizes are in the coverage table above.")')
rep('cell028','''"Bonferroni, one-sided"''','''f"Bonferroni, two-sided, whole brain mask ({len(vox)} voxels)": lambda t, df: fc.bonferroni_t(df, len(vox)),
        "Bonferroni, one-sided"''')
rep('cell031','''FRONTAL = REG["IFG"] | REG["SFG"]
SENSORIMOTOR = REG["putamen"] | REG["precentral"] | REG["postcentral"]


def shares(fk, kw, ses):
    rows = []
''','''def shares(fk, kw, ses):
    FRONTAL = REG["IFG"] | REG["SFG"]
    SENSORIMOTOR = REG["putamen"] | REG["precentral"] | REG["postcentral"]
    rows = []
''')
new('cell041','cell041a','markdown','''
### The nearest voxel to the coordinates of Table 2

The claims file asks for the nearest voxel above the threshold to each coordinate of the tables, and its
distance. It does not decide. These are the clusters of Table 2 in the regions the claims name: the
contralateral insula, the cingulate, SFG, dlPFC, STG and SPL.
''')
new('cell041a','cell041b','code','''
# seed, time, group, cluster, x, y, z: copied from Table 2
'''+open('/tmp/claude-1001/dev/table2.src').read()+'''rows = []
for s, when, g, name, *at in TABLE2:
    m, t = within_map({"drug": "MODAFINIL", "placebo": "PLACEBO"}[g], {"T0": "pre", "T1": "post"}[when], s, ("F1", "K1"))
    v, d = fc.nearest(G, m, at)
    rows.append({"seed": s, "time": when, "group": g, "cluster": name, "Table 2": at, "nearest voxel": v, "mm": round(d, 1),
                 "largest t within 6 mm": round(t[np.linalg.norm(G.xyz - at, axis=1) <= 6].max(), 1)})
near2 = pd.DataFrame(rows)
print(near2.to_string(index=False))
print("\\nDistance (mm) by cluster: number of clusters, median, smallest, largest")
print(near2.groupby("cluster").mm.agg(["size", "median", "min", "max"]).to_string())
''')
rep('cell046','_ = run_readings("drug-effect-pirh", judge)','''_ = run_readings("drug-effect-pirh", judge)
print("\\nWhere PIrh voxels pass FDR, in any reading:")
for name, kw in SETTINGS.items():
    g, reg, n = COVERAGE[kw.get("voxels", "covered")]
    for fk in fc.FK:
        t, df = g.drug_effect("PIrh", fk, **{k: v for k, v in kw.items() if k != "voxels"})
        c = fc.fdr_t(t, df)
        for i in np.flatnonzero(np.abs(t) >= c) if np.isfinite(c) else []:
            print(f"{name} {fk}: t = {t[i]:+.2f} at {g.xyz[i].astype(int).tolist()}, {g.atlas['hemisphere'][i]}, {g.atlas['gyrus'][i]}, {g.atlas['cell'][i]}")''')
rep('cell052','_ = run_readings("pirh-sfg-putamen-acc-bilateral", judge)','_ = run_readings("pirh-sfg-putamen-acc-bilateral", judge, counts=["SFG BA6 L", "SFG BA6 R", "putamen L", "putamen R", "dACC L", "dACC R"])')
rep('cell055','_ = run_readings("pirh-right-mtg", judge)','_ = run_readings("pirh-right-mtg", judge, counts=["MTG R", "MTG L", "BA22 R", "BA22 L"])')
rep('cell058','_ = run_readings("pirh-left-insula-temporal-pole", judge)','_ = run_readings("pirh-left-insula-temporal-pole", judge, counts=["post insula L", "temporal pole L", "PHG L"])')
rep('cell064','_ = run_readings("pirh-table1-only-regions", judge)','_ = run_readings("pirh-table1-only-regions", judge, counts=["precuneus R", "dPCC R", "aPFC L"])')
s=src('cell067'); i=s.index('def judge'); j=s.index('_ = run_readings')
put('cell067',s[:i]+'''def judge(fk, b, kw):
    d = {}
    pos = effect("PIrh", fk, b, kw)[1]
    for diagonal in (False, True):
        cl = fc.clusters(G, pos, diagonal)
        place = full = 0
        for r in TABLE1.itertuples():
            near = [c for c in cl if np.all(np.abs(c[0] - [r.x, r.y, r.z]) <= 6)]
            place += bool(near)
            full += any(abs(size - r.size) <= 0.1 * r.size for c in near for size in c[1:])
        key = "corners" if diagonal else "faces"
        d |= {f"{key}: left": sum(c[0][0] < 0 for c in cl), f"{key}: right": sum(c[0][0] > 0 for c in cl), f"{key}: in place": place, f"{key}: place+size": full}
    return ("reproduced" if d["faces: place+size"] == 11 else "partially_reproduced" if d["faces: in place"] >= 6 else "not_reproduced"), d


_ = run_readings("pirh-table1-clusters", judge, counts=["faces: left", "faces: right"])

print("\\nClusters of positive voxels at t > 3.93 (B2), F1 and K1: mean x, y, z and voxels of 3 mm:",
      [(c[0].round(1).tolist(), c[1]) for c in fc.clusters(G, effect("PIrh", ("F1", "K1"), "B2", {})[1])])
''')
new('cell067','cell067a','code','''
# The nearest positive voxel above the threshold to each coordinate of Table 1, and its distance in mm (F1, K1).
rows = []
for name, kw in SETTINGS.items():
    g = COVERAGE[kw.get("voxels", "covered")][0]
    t, df = g.drug_effect("PIrh", ("F1", "K1"), **{k: v for k, v in kw.items() if k != "voxels"})
    for b in fc.B_READINGS:
        pos = fc.above(t, fc.cut(t, df, b))[0]
        near = [fc.nearest(g, pos, [r.x, r.y, r.z]) for r in TABLE1.itertuples()]
        if pos.any():
            rows += [{"setting": name, "B": b, "voxels": int(pos.sum()), "cluster": r.cluster, "nearest": v[0], "mm": v[1]} for r, v in zip(TABLE1.itertuples(), near)]
        else:
            print(f"{name}, {b}: no positive voxel passes, so there is none to measure from")
near1 = pd.DataFrame(rows)
print("\\nMain setting, B2:")
print(near1[(near1.setting == "main") & (near1.B == "B2")].round(1).to_string(index=False))
print("\\nDistance (mm) in every setting that has a voxel:")
print(near1.pivot(index="cluster", columns=["setting", "B"], values="mm").round(0).astype(int).loc[TABLE1.cluster].to_string())
''')
rep('cell068','''allm = np.any''','''print("\\nPlaces of the eleven where the change is larger with the drug, and the smallest p of those, in each setting (F1, K1):")
for name, kw in SETTINGS.items():
    g = COVERAGE[kw.get("voxels", "covered")][0]
    kw = {k: v for k, v in kw.items() if k != "voxels"}
    d = [g.z(x, "post", "PIrh", ("F1", "K1"), **kw) - g.z(x, "pre", "PIrh", ("F1", "K1"), **kw) for x in GROUPS]
    res = [fc.two_sample(*(np.nanmean(x[:, np.linalg.norm(g.xyz - [r.x, r.y, r.z], axis=1) <= 6], 1)[:, None] for x in d)) for r in TABLE1.itertuples()]
    up = [2 * fc.stats.t.sf(tt[0], df) for tt, df in res if tt[0] > 0]
    print(f"{name}: {len(up)} of 11" + (f", smallest p {min(up):.2f}" if up else ""))
allm = np.any''')
put('cell073','''
print("Each claim under its main reading (F1, K1, and B1 where it applies), in every setting.")
print("R reproduced, P partially reproduced, n not reproduced:")
short = {"reproduced": "R", "partially_reproduced": "P", "not_reproduced": "n"}
main = {c: t[(t.F == "F1") & (t.K == "K1") & (t["B"] == "B1" if "B" in t else True)].set_index("setting").outcome.map(short) for c, t in TABLES.items()}
print(pd.DataFrame(main).T.to_string())
print()
print(pd.Series(OUT).to_string())
print(f"\\nWhole notebook: {(time.time() - started) / 60:.0f} min")
''')
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
E
git show HEAD:entries/cera-2014/reproduce_cera_2014.ipynb | head -c 300; git show HEAD:entries/cera-2014/reproduce_cera_2014.ipynb | tail -c 50 | xxd | tail -2
python3 $TMPDIR/dev/nbedit.py
cat > $TMPDIR/dev/run.py <<'E'
import sys,os,json,pickle; sys.path.insert(0,'entries/cera-2014')
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, traceback
D=os.environ['TMPDIR']+'/dev/'; nb=json.load(open('entries/cera-2014/reproduce_cera_2014.ipynb'))
skip=set(sys.argv[1:]); ns={}; n=[0]; cur=['']
def show():
    plt.savefig(D+f'fig_{cur[0]}.png',dpi=80); plt.close()
plt.show=show
import builtins
for c in nb['cells']:
    if c['cell_type']!='code' or c['id'] in skip: continue
    cur[0]=c['id']; s=''.join(c['source']); print('#####',c['id'])
    if c['id']=='cell001': s=s.replace('fc.load_all(files, template)','__import__("pickle").load(open(%r,"rb"))'%(D+'all.pkl'))
    if c['id']=='cell005': continue
    import ast
    t=ast.parse(s); last=t.body[-1] if isinstance(t.body[-1],ast.Expr) else None
    if last: t.body=t.body[:-1]
    exec(compile(t,c['id'],'exec'),ns)
    if last:
        v=eval(compile(ast.Expression(last.value),c['id'],'eval'),ns)
        if v is not None: print(v)
E
time executed/cera-2014/.venv/bin/python $TMPDIR/dev/run.py cell010 cell011 > $TMPDIR/dev/out.txt 2> $TMPDIR/dev/err.txt; tail -5 $TMPDIR/dev/err.txt; wc $TMPDIR/dev/out.txt; date -u
```

```
AIrh T0 drug: insula cluster R 39.8 -2.0 6.6; ACC R 3.2 0.3 40; PCC L -2.9 -52.5 12.3; SFG/MFG L -26.7 6.3 42.3; insula cluster L -43.4 -1.4 2; angular L -36.6 -66.9 25.4
AIrh T0 placebo: insula cluster R 41.1 -3.5 7.9; angular R 42.8 -65.7 18.7; ACC R 3.9 -2.9 40.5; retrosplenial PCC L -5.2 -51.2 11.2; SFG/MFG L -20.3 16.4 45; parahippocampus L -27.8 -17.2 -22.3; insula cluster L -40.9 2 -0.3; angular L -40.6 -66.9 20.1; SFG L -44.2 10.2 33.6; STG L -60.1 -32.7 16.3
AIrh T1 drug: insula cluster R 39.5 -0.9 7.7; ACC R 1.7 2.6 38.0; retrosplenial PCC L -5.4 -52.2 14.7; SFG L -21.9 16.8 44.7; insula cluster L -42 -1.5 1.7; angular L -40.5 -64.2 23.2
AIrh T1 placebo: insula cluster R 40 -2 5.3; ACC R 1.4 7.4 35.5; insula cluster L -38.0 3.7 -0.7; angular L -41.7 -63.4 20.6; STG L -59.4 -33.5 18.5
PIlh T0 drug: insula cluster R 43.9 -8.9 8.8; ACC L -0.5 -6.9 37.5; insula cluster L -44.7 -8 6.7
PIlh T0 placebo: insula cluster R 43.7 -7.6 9.3; PCC/SPL R 6 -52.4 18.9; MFG R 20 23.8 44.5; ACC L -1.4 -8.2 38.2; insula cluster L -43.6 -8.7 7.7
PIlh T1 drug: insula cluster R 44.7 -10.2 11; PCC/SPL L -0.4 -49.8 20.2; ACC R 0.1 -11.5 42.3; insula cluster L -46.5 -9.4 8.2; angular L -43.2 -63.7 22.3
PIlh T1 placebo: insula cluster R 45.2 -7.9 11.2; ACC R 0.5 -8.9 42.1; insula cluster L -45.5 -11.1 8.3
PIrh T0 drug: insula cluster R 43.4 -7.6 6.3; SPL R 18.3 -48.1 51.8; SFG/ACC R 4.8 -10.1 44.6; PCC L -3.9 -44.2 12.2; insula cluster L -44.9 -3.7 1.2; angular L -38.7 -65.1 25.5
PIrh T0 placebo: insula cluster R 40.8 -7.6 10.6; PCC/angular L -11.1 -46.8 15.4; prefrontal L -9.7 25.7 40.3; angular R -44.2 -59.6 22.6; insula cluster L -46.8 -6.5 0.8; SPL R 19.7 -52.7 4.8
PIrh T1 drug: insula cluster R 43.4 -9.1 10; SFG/ACC R 6.8 -19.2 46.2; PCC L -3.2 -51.4 18; dlPFC L -20.6 22.1 40.9; insula cluster L -47.6 -6.7 4.1; angular L -42 -63.7 24.1; angular R 45.4 -62.6 23.2
PIrh T1 placebo: insula cluster R 43.9 -8.9 9.7; SPL R 20.9 -47.1 51.9; caudate R 13.7 22.2 11.6; SFG/ACC R 4.8 -15.4 
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cat err.txt | head; awk '/^##### cell/{c=$2} {print > ("o_" c ".txt")}' out.txt; cat o_cell001.txt; head -12 o_cell003.txt; tail -12 o_cell003.txt; cat o_cell004a.txt o_cell004b.txt o_cell006.txt; tail -8 o_cell004c.txt; cat o_cell015.txt; cat o_cell073.txt
```

```
##### cell001
52 sessions of ds000133 snapshot 00001 preprocessed in 0 min
##### cell003
Participants by group: {'MODAFINIL': 13, 'PLACEBO': 13} ; sex: ['Male'] ; handedness: ['Right']
Runs per session: [3] ; runs in all: 156
Image shapes: {(64, 64, 30, 145): 156}
TR in the headers: 1.6699 to 1.6726 s (original study: 1671 ms)
Runs with the same voxel data as another run: 0
All runs of a session share one affine: True
Mean signal of the first 5 volumes over the rest: 0.9922 to 1.0130
Every BOLD file matches the MD5 in its snapshot id: True

Preprocessing, per session:
sub  ses anat  r_template  brain_ml   csf    gm    wm  n_wm  n_wm_eroded  n_csf  covered  fd_mm  max_shift_mm     group
 26  pre  pre       0.653  1366.872 0.201 0.429 0.370  9894         3759    223    0.924  0.214         0.620   PLACEBO
 26 post post       0.639  1374.664 0.208 0.426 0.365 10040         3879    262    0.933  0.179         1.019   PLACEBO

Framewise displacement (mm), mean by group and session:
group      ses 
MODAFINIL  post    0.211
[... 166 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cat o_cell017.txt | grep -v "N2\|unsm\|erod\|drop5" | cut -c1-230;  cat o_cell020.txt o_cell023.txt o_cell026.txt o_cell028.txt o_cell031.txt o_cell034.txt o_cell037.txt o_cell040.txt
```

```
<persisted-output>
Output too large (45.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/918eb87d-1de2-4ee8-8724-fcec3c44494a/tool-results/bap2srlt0.txt

Preview (first 2KB):
##### cell017
          setting  F  K  B        outcome  AIlh max|t|  AIlh n  AIlh n two-sample  AIrh max|t|  AIrh n  AIrh n two-sample  PIlh max|t|  PIlh n  PIlh n two-sample  PIrh max|t|  PIrh n  PIrh n two-sample
             main F1 K1 B1     reproduced         4.10       0                  0         5.07       0                  0         4.71       0                  0         4.06       0                  0
             main F1 K1 B2 not_reproduced         4.10       2                  9         5.07      31                 21         4.71       3                 19         4.06       3                 13
             main F1 K2 B1     reproduced         3.91       0                  0         5.39       0                  0         4.08       0                  0         4.62       0                  0
             main F1 K2 B2 not_reproduced         3.91       0                  2         5.39      31                 29         4.08       1                 15         4.62       7                 20
             main F2 K1 B1     reproduced         4.10       0                  0         4.78       0                  0         4.61       0                  0         4.02       0                  0
             main F2 K1 B2 not_reproduced         4.10       3                  4         4.78      14                 10         4.61       2                 19         4.02       2                  7
             main F2 K2 B1     reproduced         3.87       0                  0         5.28       0                  0         3.85       0                  0         3.95       0                  0
             main F2 K2 B2 not_reproduced         3.87       0                  1         5.28      27                 22         3.85  
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cat o_cell041b.txt; cat o_cell043.txt | sed 's/not_reproduced/nr/;s/reproduced/r/'; for i in 046 047 050 052 055 058; do cat o_cell$i.txt; done
```

```
##### cell041b
seed time   group              cluster              Table 2  nearest voxel   mm  largest t within 6 mm
AIlh   T0    drug contralateral insula    [43.2, -6.7, 5.9]     [51, 6, 6] 14.9                    5.3
AIlh   T0    drug                  ACC      [11, 0.2, 40.8]    [-15, 9, 6] 44.3                    2.6
AIlh   T0 placebo contralateral insula      [41.8, -1.9, 6]     [36, 3, 3]  8.2                    7.6
AIlh   T0 placebo                  ACC    [-0.1, 1.2, 39.4]   [-3, 18, 18] 27.4                    6.0
AIlh   T0 placebo                dlPFC  [-31.5, 36.2, 24.4]   [-36, 18, 6] 26.3                    8.7
AIlh   T1    drug contralateral insula    [43.9, -7.7, 7.9]     [48, 3, 3] 12.5                    4.7
AIlh   T1    drug                  ACC      [0, -2.7, 40.6]    [42, 0, 45] 42.3                    7.7
AIlh   T1 placebo contralateral insula    [43.1, -1.9, 6.2]    [42, 0, -3]  9.5                    6.7
AIlh   T1 placebo                  ACC     [0.5, 2.7, 38.8]   [-30, 12, 3] 47.9                    5.5
AIrh   T0    drug                  ACC       [3.2, 0.3, 40]    [6, 27, 21] 32.9                    5.0
AIrh   T0    drug              SFG/MFG   [-26.7, 6.3, 42.3]    [6, 27, 21] 44.2                   -0.3
AIrh   T0    drug contralateral insula     [-43.4, -1.4, 2]  [-63, -18, 3] 25.7                    7.0
AIrh   T0 placebo                  ACC    [3.9, -2.9, 40.5]   [42, 12, 30] 42.2                    5.1
AIrh   T0 placebo              SFG/MFG    [-20.3, 16.4, 45]   [-33, 15, 3] 43.9                   -0.7
AIrh   T0 placebo contralateral insula     [-40.9, 2, -0.3]    [-42, 0, 0]  2.3                   11.9
AIrh   T0 placebo                  SFG  [-44.2, 10.2, 33.6]    [-45, 0, 3] 32.3                    0.1
AIrh   T0 placebo                  STG [-60.1, -32.7, 16.3]   [-48, -9, 0] 31.2                    5.5
AIrh   T1    drug                  ACC       [1.7, 2.6, 38]     [3, 9, 24] 15.4                    6.7
[... 287 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; for i in 061 064 067 067a 068 071; do cat o_cell$i.txt; done
```

```
##### cell061
          setting  F  K  B        outcome  (a) contrast, MCC voxels  (b) paired, MCC voxels  (b) largest t in MCC  (b) voxels anywhere
             main F1 K1 B1 not_reproduced                         0                       0                  2.45                    0
             main F1 K1 B2 not_reproduced                         0                       0                  2.45                   43
             main F1 K2 B1 not_reproduced                         0                       0                  2.12                    0
             main F1 K2 B2 not_reproduced                         0                       0                  2.12                   92
             main F2 K1 B1 not_reproduced                         0                       0                  2.40                    0
             main F2 K1 B2 not_reproduced                         0                       0                  2.40                   30
             main F2 K2 B1 not_reproduced                         0                       0                  2.44                    0
             main F2 K2 B2 not_reproduced                         0                       0                  2.44                   73
       descending F1 K1 B1 not_reproduced                         0                       0                  2.37                    0
       descending F1 K1 B2 not_reproduced                         0                       0                  2.37                   58
       descending F1 K2 B1 not_reproduced                         0                       0                  2.35                    0
       descending F1 K2 B2 not_reproduced                         0                       0                  2.35                   87
       descending F2 K1 B1 not_reproduced                         0                       0                  2.05                    0
       descending F2 K1 B2 not_reproduced                         0                       0     
[... 193 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/dev/fig_cell004b.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/band.py <<'E'
import sys,os,pickle; sys.path.insert(0,'entries/cera-2014')
import insula_fc as fc, numpy as np
R=pickle.load(open(os.environ['TMPDIR']+'/dev/all.pkl','rb')); TR=1.671
raw=np.array([i['slices'] for r in R for i in r['info']])
for band in ((.05,.29),(.05,.2),(.05,.15),(.1,.2)):
    print(band,'raw',[[tuple(round(float(x),3) for x in fc.slice_lag(raw[...,k],TR,a,p,band)) for a in (1,3,5) for p in (0,1)] for k in (0,1,2)])
    for o in fc.ORDERS[1:]:
        x=np.array([r['info'][0]['slices_after'][o] for r in R]); r0=np.array([r['info'][0]['slices'] for r in R])
        print('  ',o,[(round(fc.slice_lag(x[...,2],TR,a,p,band)[0]-fc.slice_lag(r0[...,2],TR,a,p,band)[0],3),round(-fc.order_lag(30,TR,o,a,p),3)) for a in (1,3) for p in (0,1)])
# where/why of the PIlh voxel
E
executed/cera-2014/.venv/bin/python $TMPDIR/dev/band.py
python3 - <<'E'
p='entries/cera-2014/insula_fc.py'; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
rep('''    # motion and coregistration, estimated once, on the data of the first (main) order
    st = [slice_time(d, orders[0]) for d, _, _ in raw]
    ra = Realigner(st[0][..., 0], aff)
    Ms = []
    for d in st:
        M, L = Ms[-1][-1] if Ms else np.eye(4), []
        for k in range(d.shape[3]):
            M = ra.fit(d[..., k], M)
            L.append(M)
        Ms.append(L)
    par = np.array([_params(M) for L in Ms for M in L])
''','''
    def realign(st):
        ra, Ms = Realigner(st[0][..., 0], aff), []
        for d in st:
            M, L = Ms[-1][-1] if Ms else np.eye(4), []
            for k in range(d.shape[3]):
                M = ra.fit(d[..., k], M)
                L.append(M)
            Ms.append(L)
        return ra, Ms, np.array([_params(M) for L in Ms for M in L])

    # As in the paper, motion is estimated after the slice timing correction, so each order has its own
    # estimate. The coregistration and the tissue masks are those of the first (main) order.
    st = [slice_time(d, orders[0]) for d, _, _ in raw]
    ra, Ms, par = realign(st)
    par0 = par
''')
rep('''            st = [slice_time(d, order) for d, _, _ in raw]
''','''            st = [slice_time(d, order) for d, _, _ in raw]
            ra, Ms, par = realign(st)
''')
rep('"params": par, ','"params": par0, ')
open(p,'w').write(s)
E
sed -n '/^    def moved/,/^    shift = /p' entries/cera-2014/insula_fc.py
```

```
(0.05, 0.29) raw [[(0.016, 0.736), (0.016, 0.74), (-0.02, 0.572), (-0.015, 0.583), (-0.001, 0.478), (0.013, 0.479)], [(-0.005, 0.699), (0.001, 0.708), (-0.011, 0.591), (-0.009, 0.61), (-0.005, 0.494), (0.004, 0.511)], [(-0.006, 0.85), (0.001, 0.86), (-0.022, 0.694), (-0.009, 0.704), (-0.029, 0.579), (-0.021, 0.582)]]
   descending [(np.float64(0.042), np.float64(0.056)), (np.float64(0.041), np.float64(0.056)), (np.float64(0.12), np.float64(0.167)), (np.float64(0.118), np.float64(0.167))]
   ascending [(np.float64(-0.043), np.float64(-0.056)), (np.float64(-0.04), np.float64(-0.056)), (np.float64(-0.123), np.float64(-0.167)), (np.float64(-0.117), np.float64(-0.167))]
   interleaved descending [(np.float64(0.645), np.float64(0.836)), (np.float64(-0.576), np.float64(-0.78)), (np.float64(0.685), np.float64(0.891)), (np.float64(-0.51), np.float64(-0.724))]
   interleaved ascending [(np.float64(-0.649), np.float64(-0.836)), (np.float64(0.58), np.float64(0.78)), (np.float64(-0.698), np.float64(-0.891)), (np.float64(0.511), np.float64(0.724))]
(0.05, 0.2) raw [[(0.051, 0.769), (0.045, 0.779), (0.037, 0.632), (0.048, 0.642), (0.109, 0.563), (0.125, 0.566)], [(-0.009, 0.691), (0.006, 0.696), (-0.013, 0.586), (0.009, 0.611), (0.011, 0.516), (0.041, 0.545)], [(0.002, 0.84), (0.004, 0.852), (-0.015, 0.67), (0.011, 0.68), (0.003, 0.56), (0.038, 0.566)]]
   descending [(np.float64(0.056), np.float64(0.056)), (np.float64(0.055), np.float64(0.056)), (np.float64(0.167), np.float64(0.167)), (np.float64(0.166), np.float64(0.167))]
   ascending [(np.float64(-0.054), np.float64(-0.056)), (np.float64(-0.054), np.float64(-0.056)), (np.float64(-0.161), np.float64(-0.167)), (np.float64(-0.161), np.float64(-0.167))]
   interleaved descending [(np.float64(0.812), np.float64(0.836)), (np.float64(-0.753), np.float64(-0.78)), (np.float64(0.87), np.float64(0.891)), (np.float64(-0.694), np.float64(-0.724))]
   interleaved ascending [(np.float64(-0.81), np.float64(-0.836)), (np.float64(0.755), np.flo
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os
p='entries/cera-2014/insula_fc.py'; s=open(p).read()
a='parity=None, band=(0.05, 0.29), lowest=4'; assert s.count(a)==1
s=s.replace(a,'parity=None, band=(0.05, 0.2), lowest=4')
a='''    or odd (1) index; in interleaved reading the two have times of opposite sign.
'''; assert s.count(a)==1
s=s.replace(a,a+'''    The band stops short of the highest frequency (0.3 Hz), where a shift in time cannot be made or
    measured well; slower than 0.05 Hz, drift and noise weigh more than the lag.
''')
open(p,'w').write(s)
p=os.environ['TMPDIR']+'/dev/nbedit.py'; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
rep('all 156 runs, 0.05 to 0.29 Hz, with','all 156 runs, 0.05 to 0.2 Hz, with')
i=s.index('print("\\nThe mean signal in the breathing band alone'); j=s.index('print("\\nControl: run 1')
s=s[:i]+'''print("\\nThe same by frequency (s), all pairs 3 and 5 slices apart:")
bands = [(0.02, 0.05), (0.05, 0.1), (0.1, 0.15), (0.15, 0.2), (0.2, 0.29)]
print(pd.DataFrame([{"band (Hz)": f"{lo} to {hi}"} | {f"{name}, {a}": fc.slice_lag(raw[..., k], TR, a, band=(lo, hi))[0] for k, name in enumerate(fc.SERIES) for a in (3, 5)}
                    for lo, hi in bands]).round(3).to_string(index=False))
print(f"expected of a sequential order: +/-{fc.order_lag(NS, TR, 'ascending', 3):.3f} at 3, +/-{fc.order_lag(NS, TR, 'ascending', 5):.3f} at 5")

'''+s[j:]
# smallest q and location for other seeds
rep("rep('cell046','_ = run_readings(\"drug-effect-pirh\", judge)'","""rep('cell043','''        d[s + " +"], d[s + " -"] = int(pos.sum()), int(neg.sum())
''','''        d[s + " +"], d[s + " -"], d[s + " q"] = int(pos.sum()), int(neg.sum()), round(smallest_q(t), 3)
''')
rep('cell043','''def judge(fk, b, kw):''','''def smallest_q(t):
    p = np.sort(2 * fc.stats.t.sf(np.abs(t), 24))
    return float((p * len(p) / np.arange(1, len(p) + 1)).min())


def passing(seeds):
    \"\"\"Every voxel of the drug effect that passes FDR (B1), in any setting and reading.\"\"\"
    rows = []
    for name, kw in SETTINGS.items():
        g = COVERAGE[kw.get("voxels", "covered")][0]
        for s in seeds:
            for fk in fc.FK:
                t, df = g.drug_effect(s, fk, **{k: v for k, v in kw.items() if k != "voxels"})
                c = fc.fdr_t(t, df)
                for i in np.flatnonzero(np.abs(t) >= c) if np.isfinite(c) else []:
                    rows.append({"seed": s, "setting": name, "F": fk[0], "K": fk[1], "t": round(t[i], 2), "x, y, z": g.xyz[i].astype(int).tolist(),
                                 "place": f"{g.atlas['hemisphere'][i]}, {g.atlas['gyrus'][i]}, {g.atlas['cell'][i]}"})
    print(pd.DataFrame(rows).to_string(index=False) if rows else "none")


def judge(fk, b, kw):''')
rep('cell043','_ = run_readings("no-drug-effect-other-seeds", judge)','''_ = run_readings("no-drug-effect-other-seeds", judge)
print("\\\\nWhere voxels of these seeds pass FDR:")
passing(("AIlh", "AIrh", "PIlh"))''')
rep('cell046','''    p = 2 * fc.stats.t.sf(np.abs(t), 24)
    q_min = (np.sort(p) * len(p) / np.arange(1, len(p) + 1)).min()
''','')
rep('cell046','round(q_min, 3)','round(smallest_q(t), 3)')
rep('cell046','_ = run_readings(\"drug-effect-pirh\", judge)'""")
i=s.index('print("\\nWhere PIrh voxels pass FDR, in any reading:")'); j=s.index("rep('cell052'")
s=s[:i]+'''print("\\\\nWhere PIrh voxels pass FDR, in any setting:")
passing(("PIrh",))\'\'\')
'''+s[j:]
s=s.replace('''_ = run_readings("drug-effect-pirh", judge)
print("\\\\nWhere''','''_ = run_readings("drug-effect-pirh", judge)
print("\\nWhere''')
open(p,'w').write(s)
E
grep -n "Where" $TMPDIR/dev/nbedit.py
git checkout entries/cera-2014/reproduce_cera_2014.ipynb && python3 $TMPDIR/dev/nbedit.py && python3 - <<'E'
import json
nb=json.load(open('entries/cera-2014/reproduce_cera_2014.ipynb'))
for c in nb['cells']:
    if c['cell_type']=='code':
        try: compile(''.join(c['source']),c['id'],'exec')
        except SyntaxError as e: print(c['id'],e)
    if c['id'] in('cell043','cell046'): print(''.join(c['source']))
E
git checkout --help >/dev/null 2>&1; date -u
time executed/cera-2014/.venv/bin/python $TMPDIR/dev/cache.py; date -u
```

```
Traceback (most recent call last):
  File "<stdin>", line 16, in <module>
ValueError: substring not found
195:print("\\nWhere PIrh voxels pass FDR, in any reading:")
Updated 1 path from the index
def effect(seed, fk, b, kw):
    """The drug effect's t map, and its positive and negative voxels above the cut."""
    t, df = G.drug_effect(seed, fk, **kw)
    return (t, *fc.above(t, fc.cut(t, df, b)))


def judge(fk, b, kw):
    d, n = {}, 0
    for s in ("AIlh", "AIrh", "PIlh"):
        t, pos, neg = effect(s, fk, b, kw)
        d[s + " t range"] = f"{t.min():.2f}..{t.max():.2f}"
        d[s + " +"], d[s + " -"] = int(pos.sum()), int(neg.sum())
        n += pos.sum() + neg.sum()
    return ("reproduced" if n == 0 else "not_reproduced"), d

[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "band=(0.05" entries/cera-2014/insula_fc.py
cat > $TMPDIR/dev/nbedit2.py <<'E'
import json
P='entries/cera-2014/reproduce_cera_2014.ipynb'
nb=json.load(open(P)); C={c['id']:c for c in nb['cells']}
def src(i): return ''.join(C[i]['source'])
def put(i,s): C[i]['source']=s.strip('\n').splitlines(True)
def rep(i,a,b):
    s=src(i); assert s.count(a)==1,(i,s.count(a),a[:70]); put(i,s.replace(a,b))
rep('cell006','all 156 runs, 0.05 to 0.29 Hz, with','all 156 runs, 0.05 to 0.2 Hz, with')
s=src('cell006'); i=s.index('print("\\nThe mean signal in the breathing band alone'); j=s.index('print("\\nControl: run 1')
put('cell006',s[:i]+r'''print("\nThe same by frequency (s), all pairs 3 and 5 slices apart:")
bands = [(0.02, 0.05), (0.05, 0.1), (0.1, 0.15), (0.15, 0.2), (0.2, 0.29)]
print(pd.DataFrame([{"band (Hz)": f"{lo} to {hi}"} | {f"{name}, {a}": fc.slice_lag(raw[..., k], TR, a, band=(lo, hi))[0] for k, name in enumerate(fc.SERIES) for a in (3, 5)}
                    for lo, hi in bands]).round(3).to_string(index=False))
print(f"expected of a sequential order: +/-{fc.order_lag(NS, TR, 'ascending', 3):.3f} at 3, +/-{fc.order_lag(NS, TR, 'ascending', 5):.3f} at 5")

'''+s[j:])
rep('cell043','''        d[s + " +"], d[s + " -"] = int(pos.sum()), int(neg.sum())
''','''        d[s + " +"], d[s + " -"], d[s + " q"] = int(pos.sum()), int(neg.sum()), round(smallest_q(t), 3)
''')
rep('cell043','def judge(fk, b, kw):',r'''def smallest_q(t):
    p = np.sort(2 * fc.stats.t.sf(np.abs(t), 24))
    return float((p * len(p) / np.arange(1, len(p) + 1)).min())


def passing(seeds):
    """Every voxel of the drug effect that passes FDR (B1), in any setting and reading."""
    rows = []
    for name, kw in SETTINGS.items():
        g = COVERAGE[kw.get("voxels", "covered")][0]
        for s in seeds:
            for fk in fc.FK:
                t, df = g.drug_effect(s, fk, **{k: v for k, v in kw.items() if k != "voxels"})
                c = fc.fdr_t(t, df)
                for i in np.flatnonzero(np.abs(t) >= c) if np.isfinite(c) else []:
                    rows.append({"seed": s, "setting": name, "F": fk[0], "K": fk[1], "t": round(t[i], 2), "x, y, z": g.xyz[i].astype(int).tolist(),
                                 "place": f"{g.atlas['hemisphere'][i]}, {g.atlas['gyrus'][i]}, {g.atlas['cell'][i]}"})
    print(pd.DataFrame(rows).to_string(index=False) if rows else "none")


def judge(fk, b, kw):''')
rep('cell043','_ = run_readings("no-drug-effect-other-seeds", judge)',r'''_ = run_readings("no-drug-effect-other-seeds", judge)
print("\nWhere voxels of these seeds pass FDR, in any setting:")
passing(("AIlh", "AIrh", "PIlh"))''')
rep('cell046','''    p = 2 * fc.stats.t.sf(np.abs(t), 24)
    q_min = (np.sort(p) * len(p) / np.arange(1, len(p) + 1)).min()
''','')
rep('cell046','round(q_min, 3)','round(smallest_q(t), 3)')
s=src('cell046'); i=s.index('print("\\nWhere PIrh'); j=s.index('print(f"\\nWith 13')
put('cell046',s[:i]+r'''print("\nWhere PIrh voxels pass FDR, in any setting:")
passing(("PIrh",))
'''+s[j:])
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
E
python3 $TMPDIR/dev/nbedit2.py && executed/cera-2014/.venv/bin/python $TMPDIR/dev/run.py cell010 cell011 cell005 cell004b > $TMPDIR/dev/out.txt 2> $TMPDIR/dev/err.txt; tail -4 $TMPDIR/dev/err.txt
(cd $TMPDIR/dev; rm -f o_*; awk '/^##### cell/{c=$2} {print > ("o_" c ".txt")}' out.txt); cd $TMPDIR/dev; cat o_cell006.txt o_cell073.txt; tail -25 o_cell003.txt | head -12; sed -n '/Framewise/,$p' o_cell003.txt; cat o_cell067a.txt | grep -v "no positive" | head -60; cat o_cell068.txt; cat o_cell050.txt;cat o_cell071.txt; cat o_cell047.txt
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; sed 's/not_reproduced/n/;s/partially_reproduced/P/;s/ reproduced/ R/' o_cell043.txt | grep -v B2; grep -n "main.*B2\|scending.*B2" o_cell043.txt; cat o_cell046.txt o_cell052.txt o_cell055.txt o_cell058.txt o_cell064.txt; tail -4 o_cell061.txt; python3 - <<'E'
import re
t=[l.split() for l in open('o_cell061.txt') if 'reproduced' in l and 'F' in l]
print(max((l[-2],l) for l in t if len(l)>7))
E
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; for i in 020 023 026 028 031 034; do sed 's/not_reproduced/n/;s/partially_reproduced/P/;s/ reproduced/ R/' o_cell$i.txt; done
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; for i in 037 040 041b 067; do sed 's/not_reproduced/n/;s/partially_reproduced/P/;s/ reproduced/ R/' o_cell$i.txt; done; sed 's/not_reproduced/n/;s/ reproduced/ R/' o_cell017.txt | grep "main\|over\|Main"; grep B1 o_cell017.txt | grep -c not_
```

```
481:def slice_lag(series, tr, apart, parity=None, band=(0.05, 0.2), lowest=4, highest=26):
##### cell006
Time by which a slice was read after the one below it, all 156 runs, 0.05 to 0.2 Hz, with the coherence; then what each order would give:
 slices apart lower slice  mean signal (s)  coh. 0  shift along i (s)  coh. 1  shift along j (s)  coh. 2  descending  ascending  interleaved descending  interleaved ascending
            1        even            0.051   0.769             -0.009   0.691              0.002   0.840      -0.056      0.056                  -0.836                  0.836
            1         odd            0.045   0.779              0.006   0.696              0.004   0.852      -0.056      0.056                   0.780                 -0.780
            2        even            0.071   0.639             -0.011   0.635              0.000   0.742      -0.111      0.111                  -0.056                  0.056
            2         odd            0.019   0.655             -0.002   0.615             -0.007   0.749      -0.111      0.111                  -0.056                  0.056
            3        even            0.037   0.632             -0.013   0.586             -0.015   0.670      -0.167      0.167                  -0.891                  0.891
            3         odd            0.048   0.642              0.009   0.611              0.011   0.680      -0.167      0.167                   0.724                 -0.724
            5        even            0.109   0.563              0.011   0.516              0.003   0.560      -0.278      0.278                  -0.947                  0.947
            5         odd            0.125   0.566              0.041   0.545              0.038   0.566      -0.278      0.278                   0.668                 -0.668

The same by frequency (s), all pairs 3 and 5 slices apart:
   band (Hz)  mean signal, 3  mean signal, 5  shift along i, 3  shift along i, 5  shift along j, 3  shift along j, 5
0.02 
[... 168 more lines not kept]
```

```
##### cell043
          setting  F  K  B        outcome AIlh t range  AIlh +  AIlh -  AIlh q AIrh t range  AIrh +  AIrh -  AIrh q PIlh t range  PIlh +  PIlh -  PIlh q
             main F1 K1 B1 n  -5.51..5.75       0       0   0.253  -5.01..3.63       0       0   1.000  -6.92..4.73       0       1   0.016
             main F1 K2 B1     R  -6.03..4.72       0       0   0.139  -4.24..3.89       0       0   1.000  -5.07..5.50       0       0   0.412
             main F2 K1 B1     R  -5.65..4.65       0       0   0.358  -4.42..3.59       0       0   0.988  -5.71..4.68       0       0   0.267
             main F2 K2 B1     R  -5.20..4.68       0       0   0.869  -4.62..3.86       0       0   0.999  -4.56..5.18       0       0   0.586
       descending F1 K1 B1 n  -4.98..5.79       0       0   0.252  -4.70..3.70       0       0   0.999  -6.98..5.01       0       3   0.009
       descending F1 K2 B1     R  -4.86..4.44       0       0   0.705  -4.43..4.31       0       0   1.000  -4.94..5.49       0       0   0.463
       descending F2 K1 B1     R  -5.25..4.84       0       0   0.842  -4.35..3.62       0       0   0.987  -5.98..5.03       0       0   0.144
       descending F2 K2 B1     R  -4.59..4.11       0       0   0.817  -4.74..4.44       0       0   0.990  -4.53..5.10       0       0   0.581
        ascending F1 K1 B1     R  -5.70..5.06       0       0   0.220  -5.25..4.30       0       0   0.909  -6.76..4.02       0       0   0.024
        ascending F1 K2 B1     R  -6.27..5.50       0       0   0.060  -4.12..3.76       0       0   1.000  -5.34..4.52       0       0   0.322
        ascending F2 K1 B1     R  -5.76..4.17       0       0   0.272  -4.46..3.92       0       0   0.974  -5.68..4.34       0       0   0.213
        ascending F2 K2 B1     R  -5.84..4.95       0       0   0.226  -4.56..4.22       0       0   0.995  -4.56..4.67       0       0   0.368
interleaved desc. F1 K1 B1 n  -5.89..5.98       0       0   0.099  -4.89..4.14       0       0   0.996  -6.86..3.
[... 201 more lines not kept]
```

```
##### cell020
AIlh MODAFINIL pre: 244 voxels (6588 mm3); IFG L 56 (max t 58.5), post insula L 5 (max t 9.9), aMCC 0 (max t 6.0), ACC 0 (max t 6.0), SFG 0 (max t 6.2), ant insula R 7 (max t 10.4), post insula R 0 (max t 5.8)
AIlh PLACEBO   pre: 314 voxels (8478 mm3); IFG L 55 (max t 41.3), post insula L 16 (max t 11.5), aMCC 0 (max t 6.6), ACC 0 (max t 6.6), SFG 0 (max t 5.8), ant insula R 22 (max t 13.6), post insula R 0 (max t 7.6)
AIrh MODAFINIL pre: 270 voxels (7290 mm3); IFG R 48 (max t 25.6), post insula R 3 (max t 9.7), aMCC 0 (max t 5.6), ACC 0 (max t 7.8), SFG 0 (max t 6.7), ant insula L 0 (max t 8.5), post insula L 0 (max t 8.7)
AIrh PLACEBO   pre: 284 voxels (7668 mm3); IFG R 75 (max t 17.3), post insula R 0 (max t 8.5), aMCC 0 (max t 7.5), ACC 0 (max t 7.5), SFG 0 (max t 6.2), ant insula L 12 (max t 9.9), post insula L 22 (max t 11.9)

          setting  F  K              outcome  AIlh MODA  AIlh PLAC  AIrh MODA  AIrh PLAC  pairs found  of
             main F1 K1       n          3          3          2          3           11  28
             main F1 K2       n          3          3          2          3           11  28
             main F2 K1       n          2          2          3          2            9  28
             main F2 K2       n          2          2          2          2            8  28
       descending F1 K1       n          3          3          2          3           11  28
       descending F1 K2       n          3          3          2          3           11  28
       descending F2 K1       n          2          2          3          2            9  28
       descending F2 K2       n          2          2          2          1            7  28
        ascending F1 K1       n          3          3          3          3           12  28
        ascending F1 K2       n          3          3          3          3           12  28
        ascending F2 K1       n          2          2          3          3           10  28
        asce
[... 212 more lines not kept]
```

```
##### cell037
          setting  F  K              outcome AIlh MODA STG,dlPFC T0>T1 AIlh PLAC STG,dlPFC T0>T1 AIrh MODA STG,dlPFC T0>T1 AIrh PLAC STG,dlPFC T0>T1  (a) pairs  (b) pairs
             main F1 K1 P                 16,0>21,0                 14,0>11,0                  8,0>11,0                  14,0>5,0          4          0
             main F1 K2 P                 18,0>23,0                 20,0>14,0                  8,0>13,0                  15,0>9,0          4          0
             main F2 K1       n                  1,0>12,0                   0,0>2,0                   1,0>0,0                   1,0>2,0          3          1
             main F2 K2       n                  2,0>10,0                   0,0>3,0                   1,0>0,0                   1,0>0,0          2          1
       descending F1 K1 P                 16,0>20,0                 14,0>10,0                   8,0>9,0                  10,0>9,0          4          0
       descending F1 K2 P                 16,0>20,0                 19,0>12,0                  8,0>13,0                  12,0>9,0          4          0
       descending F2 K1       n                  3,0>12,0                   0,0>1,0                   2,0>0,0                   0,0>3,0          3          2
       descending F2 K2       n                  4,0>11,0                   0,0>3,0                   1,0>0,0                   0,0>0,0          2          1
        ascending F1 K1 P                 16,0>21,0                 15,0>13,0                  7,0>10,0                  13,0>8,0          4          0
        ascending F1 K2 P                 16,0>22,0                 18,0>16,0                  5,0>13,0                  15,0>6,0          4          0
        ascending F2 K1 P                  1,0>12,0                   0,0>3,0                   1,0>1,0                   0,0>3,0          4          2
        ascending F2 K2       n                  2,0>10,0                   0,0>4,0                   1,0>2,0          
[... 198 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/rigid.py <<'E'
import sys,os,pickle; sys.path.insert(0,'entries/cera-2014')
import insula_fc as fc, numpy as np
R=pickle.load(open(os.environ['TMPDIR']+'/dev/all.pkl','rb')); TR=1.671
def fitres(S,taus,band,zz=np.arange(4,26)):
    """S runs x slices x time x 2; taus: list of slice-time vectors (s). residual fraction per run x cand x axis"""
    nt=S.shape[2]; t=np.arange(nt)-(nt-1)/2; f=np.fft.rfftfreq(nt,TR); b=(f>band[0])&(f<band[1])
    x=np.moveaxis(S[:,zz],2,-1); x=x-x.mean(-1,keepdims=True); x=x-(x@t)[...,None]*t/(t@t)
    F=np.fft.rfft(x*np.hanning(nt),axis=-1)[...,b] # runs z ax f
    X=np.column_stack([np.ones(len(zz)),zz-zz.mean()]); q,_=np.linalg.qr(X); P=np.eye(len(zz))-q@q.T
    out=np.empty((len(S),len(taus),2)); tot=(abs(F)**2).sum((1,3))
    for i,tt in enumerate(taus):
        G=F*np.exp(-2j*np.pi*f[b]*tt[zz][:,None,None]) # undo
        r=np.einsum('zw,nwaf->nzaf',P,G); out[:,i]=(abs(r)**2).sum((1,3))
    return out,tot
who=np.repeat([r['sub'] for r in R],3); raw=np.array([i['slices'] for r in R for i in r['info']])[...,1:]
grid=np.linspace(-.12,.12,97); T=[g*np.arange(30) for g in grid]; ords=[np.zeros(30)]+[fc.slice_rank(30,o)*TR/30 for o in fc.ORDERS[1:]]
for band in ((.05,.2),(.05,.1),(.1,.2),(.05,.29),(.02,.2)):
    o,tot=fitres(raw,T,band); oo,_=fitres(raw,ords,band)
    for ax in (0,1):
        nr=o[...,ax]/tot[:,ax][:,None]
        best=grid[nr.sum(0).argmin()]; pooled=grid[o[...,ax].sum(0).argmin()]
        sub=np.array([grid[nr[who==s].sum(0).argmin()] for s in fc.SUBJECTS])
        print(band,'ij'[ax],f'run-equal {best:+.4f} power {pooled:+.4f} subj median {np.median(sub):+.4f} IQR {np.percentile(sub,[25,75]).round(3)} near none/asc/desc',[int((abs(sub[:,None]-[0,.0557,-.0557]).argmin(1)==k).sum()) for k in range(3)],'resid by order',(oo[...,ax]/tot[:,ax][:,None]).mean(0).round(4))
print('control, corrected run1 (expected + for desc)')
for od in fc.ORDERS:
    S=np.array([r['info'][0]['slices_after'][od] for r in R])[...,1:]; o,tot=fitres(S,T,(.05,.2)); print(od,[ (round(grid[(o[...,a]/tot[:,a][:,None]).sum(0).argmin()],4)) for a in (0,1)])
E
cat > $TMPDIR/dev/cmpold.py <<'E'
import sys,os,pickle; sys.path.insert(0,'entries/cera-2014'); sys.path.insert(1,os.environ['TMPDIR']+'/dev')
import old_insula_fc as old, insula_fc as fc, numpy as np
files=old.list_files(); tpl=old.load_template(); r=old.session(files,'01','pre',tpl)
n=[x for x in pickle.load(open(os.environ['TMPDIR']+'/dev/all.pkl','rb')) if x['sub']=='01' and x['ses']=='pre'][0]
ok=r['inbrain']&n['inbrain']; k=('F1','K1')
for a,b in (('descending','descending'),('ascending','ascending'),('descending','none')):
    for i in range(4):
        A=r['maps'][(a,0,'N1')+k][i][ok]; B=n['maps'][(b,0,'N1')+k][i][ok]; print(a,b,i,round(np.corrcoef(A,B)[0,1],4),'sd diff',round((A-B).std(),4),'sd',round(A.std(),3))
print('shift',r['shift'],n['shift'], r['n_wm'],n['n_wm'],r['n_csf'],n['n_csf'])
E
(executed/cera-2014/.venv/bin/python $TMPDIR/dev/rigid.py) & (executed/cera-2014/.venv/bin/python $TMPDIR/dev/cmpold.py > $TMPDIR/dev/cmp.txt 2>&1) & wait; cat $TMPDIR/dev/cmp.txt; date -u
```

```
(0.05, 0.2) i run-equal -0.0150 power -0.0100 subj median -0.0087 IQR [-0.027  0.006] near none/asc/desc [17, 3, 6] resid by order [0.4989 0.5009 0.5054 0.5359 0.5396]
(0.05, 0.2) j run-equal -0.0400 power -0.0200 subj median -0.0537 IQR [-0.088 -0.005] near none/asc/desc [9, 2, 15] resid by order [0.3859 0.3841 0.3961 0.4365 0.4432]
(0.05, 0.1) i run-equal -0.0175 power -0.0250 subj median -0.0250 IQR [-0.047  0.018] near none/asc/desc [8, 6, 12] resid by order [0.4474 0.4482 0.4504 0.4654 0.4668]
(0.05, 0.1) j run-equal -0.0275 power -0.0300 subj median -0.0137 IQR [-0.077  0.015] near none/asc/desc [11, 4, 11] resid by order [0.362  0.362  0.3656 0.3832 0.3854]
(0.1, 0.2) i run-equal -0.0175 power -0.0050 subj median -0.0050 IQR [-0.029  0.002] near none/asc/desc [16, 3, 7] resid by order [0.5506 0.5538 0.5605 0.6044 0.6108]
(0.1, 0.2) j run-equal -0.0450 power -0.0175 subj median -0.0425 IQR [-0.094 -0.007] near none/asc/desc [11, 1, 14] resid by order [0.416  0.4118 0.4318 0.4906 0.501 ]
(0.05, 0.29) i run-equal -0.0050 power -0.0025 subj median -0.0037 IQR [-0.01  0.  ] near none/asc/desc [22, 2, 2] resid by order [0.4911 0.5036 0.5113 0.5867 0.5925]
(0.05, 0.29) j run-equal -0.0075 power -0.0050 subj median -0.0062 IQR [-0.025  0.004] near none/asc/desc [18, 2, 6] resid by order [0.3202 0.3379 0.3521 0.476  0.4849]
(0.02, 0.2) i run-equal -0.0200 power -0.0150 subj median -0.0250 IQR [-0.037 -0.003] near none/asc/desc [15, 1, 10] resid by order [0.4241 0.4248 0.4281 0.4453 0.4473]
(0.02, 0.2) j run-equal -0.0325 power -0.0200 subj median -0.0425 IQR [-0.089 -0.005] near none/asc/desc [10, 2, 14] resid by order [0.3472 0.3467 0.3533 0.379  0.3829]
control, corrected run1 (expected + for desc)
none [np.float64(-0.015), np.float64(-0.0325)]
descending [np.float64(0.04), np.float64(0.0225)]
ascending [np.float64(-0.0675), np.float64(-0.0875)]
interleaved descending [np.float64(0.02), np.float64(0.01)]
interleaved ascending [np.float64(-0.0475), np.float64(-0.0725
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/edit3.py <<'E'
p='entries/cera-2014/insula_fc.py'; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
rep('''# "none" leaves the data as they are. It is the main setting, because the slices of these files show no
# difference in time (see slice_series and the notebook's data check): the time to correct for, measured
# on the images, is zero.
''','''# "none" leaves the data as they are. It is the main setting, because the time between slices, measured on
# the images, is nearer to zero than to that of any order (slice_series, rigid_lag and the notebook's data
# check). Descending order is the runner-up.
''')
rep('''def session(files, sub, ses, template''','''def rigid_lag(shifts, tr, times, band, lowest=4, highest=26):
    """How badly a set of slice times fits the in-plane shifts of one axis: a share per run and set.

    A turn of the head moves each slice by an amount that grows with its height, so a turn and a shift
    with different time courses can look like a lag between slices. Here each run's shifts (runs x slices
    x time) are put back by the slice times under test (sets x slices, seconds). At the true times, a
    rigid head gives every slice one common course plus its height times another. The share of the shifts'
    power that is not of this form is returned.
    """
    nt, z = shifts.shape[-1], np.arange(lowest, highest)
    t = np.arange(nt) - (nt - 1) / 2
    x = shifts[:, z] - shifts[:, z].mean(-1, keepdims=True)
    x = x - (x @ t)[..., None] * t / (t @ t)
    f = np.fft.rfftfreq(nt, tr)
    b = (f > band[0]) & (f < band[1])
    F = np.fft.rfft(x * np.hanning(nt), axis=-1)[..., b]
    q, _ = np.linalg.qr(np.column_stack([np.ones(len(z)), z - z.mean()]))
    rest = np.eye(len(z)) - q @ q.T
    out = [(np.abs(np.einsum("zw,nwf->nzf", rest, F * np.exp(-2j * np.pi * f[b] * s[z][:, None]))) ** 2).sum((1, 2)) for s in times]
    return np.array(out).T / (np.abs(F) ** 2).sum((1, 2))[:, None]


def session(files, sub, ses, template''')
open(p,'w').write(s)
import json
P='entries/cera-2014/reproduce_cera_2014.ipynb'
nb=json.load(open(P)); C={c['id']:c for c in nb['cells']}
def src(i): return ''.join(C[i]['source'])
def put(i,t): C[i]['source']=t.strip('\n').splitlines(True)
s=src('cell006'); i=s.index('one = np.array([[fc.slice_lag'); j=s.index('sidecar = json.loads')
put('cell006',s[:i]+r'''# A turn of the head together with a shift can look like a lag. The last test allows for both (see rigid_lag).
step = np.arange(-0.1, 0.1001, 0.005)
one_slice = fc.order_lag(NS, TR, "ascending", 1)
who = np.repeat([r["sub"] for r in results], 3)
orders = [np.zeros(NS)] + [fc.slice_rank(NS, o) * TR / NS for o in fc.ORDERS[1:]]
rows = []
for k, axis in ((1, "i"), (2, "j")):
    for band in ((0.05, 0.1), (0.1, 0.2), (0.2, 0.29)):
        m = fc.rigid_lag(raw[..., k], TR, [x * np.arange(NS) for x in step], band)
        best = np.array([step[m[who == s].mean(0).argmin()] for s in fc.SUBJECTS])
        near = np.abs(best[:, None] - [0, -one_slice, one_slice]).argmin(1)
        rows.append({"axis": axis, "band (Hz)": f"{band[0]} to {band[1]}", "best (s per slice)": step[m.mean(0).argmin()], "subjects nearest none/desc./asc.": "/".join(str((near == n).sum()) for n in range(3))}
                    | dict(zip(fc.ORDERS, fc.rigid_lag(raw[..., k], TR, orders, band).mean(0))))
print(f"\nRigid movement: the time per slice that fits best (descending {-one_slice:.3f}, ascending {one_slice:+.3f}), and the share of the movement each order leaves unexplained:")
print(pd.DataFrame(rows).round(3).to_string(index=False))
c = [step[fc.rigid_lag(np.array([i["slices_after"][o] for i in run1])[..., 2], TR, [x * np.arange(NS) for x in step], (0.05, 0.2)).mean(0).argmin()] for o in fc.ORDERS[:3]]
print("Control, run 1, along j, best after a correction for none, descending, ascending:", np.round(c, 3).tolist())
'''+s[j:])
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
E
python3 $TMPDIR/dev/edit3.py
cat > $TMPDIR/dev/run6.py <<'E'
import sys; src=open(sys.argv[0].replace('run6','run')).read()
E
python3 - <<'E'
import json
nb=json.load(open('entries/cera-2014/reproduce_cera_2014.ipynb'))
open('/tmp/claude-1001/dev/skip.txt','w').write(' '.join(c['id'] for c in nb['cells'] if c['cell_type']=='code' and c['id'] not in('cell001','cell006')))
E
executed/cera-2014/.venv/bin/python $TMPDIR/dev/run.py $(cat $TMPDIR/dev/skip.txt) 2>&1 | tail -32
awk '/B1/{print $8,$11,$14,$17, $7,$10,$13,$16}' $TMPDIR/dev/o_cell017.txt | sort | uniq -c | head
```

```
3         odd            0.048   0.642              0.009   0.611              0.011   0.680      -0.167      0.167                   0.724                 -0.724
            5        even            0.109   0.563              0.011   0.516              0.003   0.560      -0.278      0.278                  -0.947                  0.947
            5         odd            0.125   0.566              0.041   0.545              0.038   0.566      -0.278      0.278                   0.668                 -0.668

The same by frequency (s), all pairs 3 and 5 slices apart:
   band (Hz)  mean signal, 3  mean signal, 5  shift along i, 3  shift along i, 5  shift along j, 3  shift along j, 5
0.02 to 0.05           0.137           0.258            -0.129            -0.216            -0.036             0.031
 0.05 to 0.1           0.101           0.207            -0.027            -0.021             0.028             0.090
 0.1 to 0.15           0.077           0.147             0.031             0.058             0.062             0.130
 0.15 to 0.2          -0.070          -0.073            -0.015             0.026            -0.062            -0.102
 0.2 to 0.29          -0.066          -0.130            -0.013            -0.010            -0.020            -0.039
expected of a sequential order: +/-0.167 at 3, +/-0.279 at 5

Control: run 1 of each session after a correction for each order. The true order would leave no lag. A correction that is not
needed puts in the opposite of its own times, which shows that the measure finds a lag of this size. Shift along j, 3 slices apart:
         corrected for  even: left (s)  even: put in  odd: left (s)  odd: put in
                  none          -0.028         0.000          0.016        0.000
            descending           0.139         0.167          0.182        0.167
             ascending          -0.189        -0.167         -0.145       -0.167
interleaved descending           0.842         0.891         -0.678       -0.724
[... 22 more lines not kept]
```

**Agent**

The evidence is clear enough to write up honestly. Now I'm updating every conclusion, the README and the entry metadata.

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/text.py <<'E'
import json
P='entries/cera-2014/reproduce_cera_2014.ipynb'
nb=json.load(open(P)); C={c['id']:c for c in nb['cells']}
def src(i): return ''.join(C[i]['source'])
def put(i,t): C[i]['source']=t.strip('\n').splitlines(True)
def rep(i,a,b):
    s=src(i); assert s.count(a)==1,(i,s.count(a),a[:70]); put(i,s.replace(a,b))
def new(after,i,s):
    if i in C: return put(i,s)
    c={'cell_type':'markdown','id':i,'metadata':{},'source':s.strip('\n').splitlines(True)}
    k=[x['id'] for x in nb['cells']].index(after); nb['cells'].insert(k+1,c); C[i]=c
rep('cell000','''Nothing in this notebook is random: the
registrations sample every voxel and no seed is used.''','''Nothing in this notebook is random: the
registrations sample every voxel and no seed is used. Repeated on one computer it gives the same numbers.
On another computer the registrations can differ in the last digits, and results that rest on one voxel can
then change.''')
rep('cell004','0.18 to 0.21 mm','0.21 to 0.24 mm')
rep('cell004','''mostly in the lowest and the highest slices.''','''mostly in the lowest and the highest slices. The next table gives the loss by region.''')
new('cell004a','cell004t','''
The cut falls on the edges of the coverage. It removes nothing from the putamen, the insula and the MCC, and
5% of the ACC. It removes about half of the left temporal pole (93 of 169 voxels are kept) and of the left
anterior prefrontal cortex (163 of 338), two thirds of left BA 34 (11 of 35 kept) and a third of the SFG
(1657 of 2448 kept). An effect there could be missed. The setting `all brain` below keeps the voxels that
at least 10 subjects of each group have in both sessions (49176 voxels) and runs every claim on them.
''')
new('cell004c','cell004u','''
In every session the template's outline follows the brain in the T1w image and in the EPI, and the seeds lie in
the insula. The correlation with the template (0.60 to 0.68) is low because its contrast differs from that of
these T1w images. Against the other subjects' normalized images it is 0.82 to 0.88 for the T1w image and 0.69
to 0.85 for the EPI. The EPI signal at every seed is 0.91 to 1.32 of the brain's median, so no seed falls in a
region of signal loss. The share of grey matter at a seed varies between sessions, from 0.33 to 0.92.
''')
put('cell007','''
**Interleaved reading is ruled out.** It would put neighbouring slices about 0.8 s apart, with opposite sign for
pairs that start at an even and at an odd slice. Kept apart, both kinds of pair have a lag within 0.06 s of
zero in all three signals, with coherence of 0.69 to 0.86. An earlier version of this check pooled the two
kinds, which cancel, and could not show this.

**The sequential orders are not ruled out, and no shift fits best.** Three slices apart, a sequential order gives
0.167 s. The in-plane movement shows at most 0.015 s, and the control shows that the measure finds a lag of
0.167 s when there is one. The mean signal shows 0.04 to 0.05 s, in the direction of ascending order. When a
turn of the head is allowed for, the best time per slice is 0.000 to -0.045 s, where descending order
has -0.056 and ascending +0.056. No shift leaves the least movement unexplained in four of the six rows,
ties with descending order in one and is just behind it in one. Ascending order is behind both in all six.
Two cautions apply. Slow signals lag between slices for reasons of their own, and breathing faster than 0.3 Hz
is seen here with its lag reversed, which pulls the estimate to zero in the highest band. The files do not say
whether the images had been corrected for slice timing before they were deposited, which would explain a
lag near zero.

**Assumption.** The main setting applies no shift, the time between slices that the images support best.
Descending order was the main setting before this check was corrected, and its maps and those of
ascending order had been seen then. No shift was chosen from the lags, before any group map was computed
with it. The test that allows for a turn of the head was added after those maps were seen, and did not change
the choice. Every claim is also run with each of the four orders.
''')
put('cell014','''
## How the claims are tested

Each claim is a function that applies its criterion to one reading. Readings F (F1, F2), K (K1, K2)
and, for between-group maps, B (B1, B2) are those of the claims file; F1, K1, B1 is the main one.
Choices that the paper leaves open and the claims file does not list are varied one at a time,
each with every F, K and B reading:

- `descending`, `ascending`, `interleaved desc.`, `interleaved asc.`: slice timing correction for that order, with
  head motion estimated after it, as in the paper (the main setting applies no shift);
- `drop5`: the first five volumes of each run left out, for the 140 volumes the original study reports;
- `unsmoothed`: WM and CSF signals taken before smoothing; `eroded`: with the WM mask eroded by a voxel;
  `N2`: both together;
- `all brain`: the voxels covered in at least 10 subjects of each group, in place of those covered in all.
''')
put('cell018','''
**Result: reproduced.** No voxel passes FDR q < 0.02 for any seed, with the ANOVA's pooled error or with
the two-sample test, under any F and K reading or setting. The largest |t| are 4.10 (AIlh), 5.07 (AIrh), 4.71
(PIlh) and 4.06 (PIrh). With the fixed cut t > 3.93 in place of FDR (B2), 2, 31, 3 and 3 voxels pass under F1 and K1. The paper
states FDR for this test, and the criterion judges absence on it.
''')
put('cell021','''
**Result: not reproduced, resting on how the WM and CSF signals are taken.** At the Bonferroni threshold (t > 8.98)
11 of the 28 region and map pairs are found, below the 14 that would count as partial. The four readings of the
claims file give 8 to 11. The ipsilateral IFG is found in all four maps, the contralateral anterior insula in
three, and the posterior insula in some. The cingulate regions and the SFG are found in none, with largest t
from 5.6 to 7.8.

Over all 40 rows the count is 7 to 14, and one row reaches the bound for partial (`N2` with F2 and K2). Under F1
and K1, dropping five volumes gives 12, taking the signals before smoothing 13, eroding the mask 13, and both
13. In the first run of this notebook, with descending slice order, the same settings reached 15 and 16. The
count is close to the bound, and the outcome depends on details the paper does not give.

This does not show that the connections are absent. At FDR q < 0.05 all 28 pairs are found (see the
table of thresholds below).
''')
put('cell024','''
**Result: not reproduced.** 9 of the 28 pairs are found at the Bonferroni threshold, 3 to 10 over the claims file's
readings and 3 to 13 over all 40 rows. The precentral gyrus is found in all four maps and the right putamen for
PIrh. The dorsal ACC is found in none (largest t 6.8). At FDR q < 0.05, 26 of the 28 pairs are found, so this
too is a result about the threshold and not about absent connections.
''')
put('cell032','''
**Result: partially reproduced.** The anterior seed has the larger share of the frontal set (IFG and SFG) in
all four comparisons, in every row. The posterior seed has the larger share of the sensorimotor
set (putamen, precentral and postcentral gyri) in 2 of 4, both in the left hemisphere, under the main
reading, and in 0 to 3 in the others. In total 6 of 8 comparisons go the stated way. All 40 rows give a
partial outcome.
''')
put('cell035','''
**Result: reproduced, resting on the value taken to the group level and on the slice order.** All 11 region and map
pairs found at T0 are found again at T1, under K1 and K2. With the regression weight (F2) 7 of 9 (K1) or 6 of 8
(K2) are, which would be partial. Under F1 and K1, one pair is lost with descending order (10 of 11), ascending
order (11 of 12) and unsmoothed tissue signals (12 of 13), which would be partial too.

The support is weak. The test covers only the 11 of 28 expected pairs that were found at T0, which leave out the
ACC, aMCC and SFG. The Dice overlap of the thresholded maps is 0.48 to 0.61. The mean z maps
correlate at 0.92 to 0.94.
''')
put('cell038','''
**Result: partially reproduced, resting on the value taken to the group level.** The STG is found in all four maps at
T1 and the dlPFC in none (largest t 8.1), so 4 of 8 pairs are found under reading (a), exactly the
bound for partial. The STG is also found in all four maps at T0, so it is not an addition at T1, as
Table 2 also shows. With the regression weight (F2) 3 (K1) or 2 (K2) of 8 pairs are found, which would
not be reproduced.
''')
put('cell041','''
**Result: not reproduced.** 10 of the 28 pairs are found, 8 to 11 over the claims file's readings and 6 to 13 over
all 40 rows. Counting a region found in either group, 6 of 14 are found. The precentral gyrus is found in all
four maps and the putamen for PIrh. The parahippocampal gyrus is found in one map, by one voxel. The MCC and the
SPL are found in none; the largest t in the SPL is 4.2. At FDR q < 0.05 all 28 pairs are found.
''')
new('cell041b','cell041c','''
The contralateral insula has a voxel above the threshold 2 to 25 mm from Table 2's coordinate in 15 of its 16
clusters (median of all 16, 9 mm). For the cingulate, frontal, temporal and parietal clusters the nearest is 14 to 64 mm
away, so it belongs to another region. The coordinates are means over clusters that are far larger in the paper.
''')
put('cell044','''
**Result: not reproduced, by one voxel, resting on the slice timing and on how the WM and CSF signals are taken.** One voxel passes FDR q < 0.02 for
PIlh, a decrease with the drug in the right precuneus (t = -6.92 at 6, -69, 36; q = 0.016). By the letter of the
criterion, which asks that no voxel passes, the claim of absence does not hold. No voxel passes for AIlh
(largest |t| 5.75) or AIrh (5.01), and none for PIlh under F1 with K2 or under F2.

The evidence is thin. Under F1 and K1 one to three voxels at the same place pass with descending order,
both interleaved orders, 140 volumes and the wider mask. None passes with ascending order (q = 0.024), or when the
tissue signals are unsmoothed (q = 0.112), the mask is eroded (q = 0.041) or both (q = 0.167).
With the fixed cut t > 3.93 (B2) 20, 14 and 105 voxels pass, 95 of the 105 for PIlh as decreases.

In the first run of this notebook, with descending order, no voxel passed and the outcome was reproduced. That
run placed the EPI on the T1w image from an image corrected for descending order, here it is from the
uncorrected one, and the two placements differ by about 0.1 mm in the one session compared. A difference
that small decides whether this voxel passes.
''')
put('cell048','''
**Result: not reproduced.** No voxel passes FDR q < 0.02 for PIrh in any of the 40 rows with B1; under the
main setting the smallest q is 1.000. With the fixed cut t > 3.93 (B2), 2 voxels are positive and 18
negative under F1 and K1. Of the eight readings of the claims file, six have no net increase. Two (B2 with K2:
10 positive and 7 negative under F1, 7 and 2 under F2) would be partial, as the other seeds then have voxels too.
About 28 of the 44207 voxels are expected beyond that cut by chance.

The outcome rests on FDR (B1) as the reading of the paper's threshold. It no longer turns on the slice order:
none of the five gives a voxel that passes FDR. In the first run of this notebook one voxel in the left
parahippocampal gyrus did pass with ascending order under K1. Head motion had then been estimated on the images
corrected for descending order. Estimated after the correction for ascending order, as the paper's sequence
of steps has it, the smallest q of that reading is 0.308. One voxel of 27 mm3 is not evidence for the paper's pattern in either case.
''')
put('cell053','''
**Result: not reproduced.** No positive voxel passes in the SFG, the putamen or the dorsal ACC of either side,
under any of the claims file's readings, the uncorrected cut t > 3.93 included. Over all 80 rows there is one voxel,
in the left dorsal ACC (interleaved ascending order, F1, K2, B2).
''')
put('cell056','''
**Result: not reproduced.** No positive voxel passes in the right middle temporal gyrus or in right BA 22,
under any of the 80 rows.
''')
put('cell059','''
**Result: not reproduced, resting on FDR.** No voxel passes FDR in the three regions in any setting, with any slice
order. With the fixed cut t > 3.93 (B2), 1 or 2 voxels pass in the left parahippocampal gyrus under the
claims file's readings, which would be partial. They lie outside BA 34, the area Table 1 prints. None
passes in the left posterior insula or the left temporal pole in any of the 80 rows. 45% of the left temporal
pole is outside the common coverage; the wider mask (`all brain`) keeps 69% of it and finds no voxel there either.
''')
put('cell062','''
**Result: not reproduced.** No positive voxel passes in the MCC, neither in the contrast against placebo (a)
nor in the change within the modafinil group (b), in any of the 80 rows. The largest t of (b) in the MCC is
2.45 under F1 and K1, and 3.00 over all rows.
''')
put('cell065','''
**Result: not reproduced.** No positive voxel passes in the right precuneus, the right dorsal PCC or the left
anterior prefrontal cortex in any of the 80 rows. Half of the left anterior prefrontal cortex is outside the
common coverage; the wider mask keeps 68% of it and finds no voxel there either.
''')
put('cell069','''
**Result: not reproduced.** There is no cluster under FDR in any setting, so there is no voxel to measure a
distance from. No cluster lies within 6 mm of a Table 1 coordinate on each axis, in any of the 80 rows. With the
fixed cut t > 3.93 the nearest positive voxel is 20 to 85 mm from the eleven coordinates under the main
setting, and 18 to 86 mm over all settings.

Without a threshold, the change averaged within 6 mm of each coordinate does not favour the drug. At ten of
the eleven places it is smaller with modafinil than with placebo, and at the other it is larger by less than
0.01 (Fisher z). Over the settings the drug has the larger change at one to three places, with p of 0.60 or
more. The one difference with p < 0.05 (left anterior prefrontal, p = 0.018, not corrected) goes against the paper.
''')
s=src('cell074'); i=s.index('**The drug effect.**'); j=s.index('**What was found about the dataset.**')
s=s[:i]+'''**The drug effect.** No change of the right posterior insula's connectivity passes the paper's FDR
threshold in any setting, and at the places of Table 1 there is no increase without a threshold either. The
claim that the other three seeds show no effect fails by one voxel, for the left posterior insula. That
voxel passes in six of the ten settings under the main reading, and a shift of the images of 0.1 mm can decide it.

**The within-group maps.** The maps have the anatomy the paper describes, and are much smaller at its
threshold. With FDR q < 0.05 in place of Bonferroni, 28, 26 and 28 of the 28 pairs of the three region claims are
found. Maps as large as those of Table 2 would need t of about 3.2 to 3.6 (p about 0.004 to 0.007
uncorrected). These three outcomes say that the published threshold does not give the published maps
here. They do not say that the connections are absent.

**What the outcomes rest on.** The table above gives each claim's outcome in every setting. Under the main reading
the slice timing changes two outcomes: the similarity of the anterior seeds' maps (reproduced, or partial with a
sequential order) and the absence of an effect for the other seeds (not reproduced, or reproduced with ascending
order). How the tissue signals are taken changes the same two. F2 or B2 in place of F1 and B1 changes others, as
each section says.

**How the analysis differs from the paper's.** ANTs and numpy replace BrainVoyager. Normalization is an
affine and nonlinear warp to an MNI template, converted to Talairach, not a piecewise affine one. Images are
resampled once. No shift is applied for slice timing in the main setting, where the paper applied a correction
without giving the order. The use of 145 or 140 volumes, where the tissue signals are taken, the
value taken to the group level and how runs are combined are not given by the paper or the files, and
every one was varied. 22% of the template's brain voxels are left out, because not every session covers them; a
wider mask was run too. The regions, their borders and the bounds for a partial outcome are those of the claims file.

'''+s[j:]
s=s.replace('| no-drug-effect-other-seeds | reproduced |','| no-drug-effect-other-seeds | not reproduced |')
a='- There is no slice timing or slice order.'; assert a in s
s=s.replace(a,'- There is no slice timing or slice order. The images rule out interleaved reading and show little or no time between slices.')
put('cell074',s)
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')

p='entries/cera-2014/README.md'; s=open(p).read()
s=s.replace('| No drug effect for the other three seeds | Reproduced |','| No drug effect for the other three seeds | Not reproduced |')
i=s.index('Two points bear'); j=s.index('The data were checked for')
s=s[:i]+'''Three points bear on how to read these outcomes.

- No voxel of the right posterior insula's map passes the paper's threshold in any setting. The claim that the
  other three seeds show no effect fails by one voxel, a decrease for the left posterior insula. It passes in six
  of ten settings, so this outcome is fragile.
- The paper corrected for slice timing without giving the order, and the files do not give it. The images rule
  out interleaved reading and fit no time shift best, with descending order next. The main setting applies no
  shift, and every claim is also run with four orders.
- The regions connected with each seed are in the data. At FDR q < 0.05 nearly all are found. At the
  paper's Bonferroni threshold the maps are far smaller than the published ones.

'''+s[j:]
s=s.replace('steady signal, head motion, EPI coverage, and whether','steady signal, head motion, EPI coverage by region, registration of every session, and whether')
s=s.replace('about 30 minutes on four CPUs','about 50 minutes on four CPUs')
open(p,'w').write(s)
p='entries/cera-2014/entry.yaml'; s=open(p).read(); s=s.replace('runtime_minutes: 30','runtime_minutes: 50'); open(p,'w').write(s)
E
python3 $TMPDIR/dev/text.py; cat entries/cera-2014/README.md | head -45
grep -n "—\|rather" entries/cera-2014/*.{py,md,ipynb,yaml}; date -u
# check claims in text
cd $TMPDIR/dev; python3 - <<'E'
import re
d=[float(l.split()[-5]) if 0 else float(re.search(r'\]\s+([\d.]+)\s+-?[\d.]+$',l)[1]) for l in open('o_cell041b.txt') if 'contralateral insula' in l and '[' in l]
o=[float(re.search(r'\]\s+([\d.]+)\s+-?[\d.]+$',l)[1]) for l in open('o_cell041b.txt') if '[' in l and 'contralateral' not in l]
print(sorted(d),min(o),max(o))
E
grep "drop5 F1 K1 \|unsm.*F1 K1\|erod.*F1 K1\|N2 F1 K1" o_cell020.txt
```

```
# Cera, Tartaro & Sensi (2014) from OpenNeuro ds000133

Tests the findings of [Cera et al. (2014)](https://doi.org/10.1371/journal.pone.0107145) on
[OpenNeuro ds000133](https://openneuro.org/datasets/ds000133/versions/00001), resting-state fMRI of 26 men
before and after modafinil (13) or placebo (13).

| Claim | Outcome |
|---|---|
| No group difference before treatment | Reproduced |
| Regions connected with the anterior insula seeds at T0 | Not reproduced |
| Regions connected with the posterior insula seeds at T0 | Not reproduced |
| Anterior and posterior seeds have distinct patterns | Partially reproduced |
| Anterior seeds' maps are similar at T1 | Reproduced |
| Anterior seeds are also connected with STG and dlPFC at T1 | Partially reproduced |
| Regions connected with the posterior insula seeds at T1 | Not reproduced |
| No drug effect for the other three seeds | Not reproduced |
| Modafinil increases the connectivity of the right posterior insula | Not reproduced |
| The regions and clusters of that increase (six claims) | Not reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
P='entries/cera-2014/reproduce_cera_2014.ipynb'
nb=json.load(open(P)); C={c['id']:c for c in nb['cells']}
def rep(i,a,b):
    s=''.join(C[i]['source']); assert s.count(a)==1,(i,s.count(a),a[:70]); C[i]['source']=s.replace(a,b).splitlines(True)
rep('cell007','with coherence of 0.69 to 0.86','with coherence of 0.56 to 0.85')
rep('cell007','zero in all three signals','zero one slice apart, and within 0.13 s up to five slices apart, in all three signals')
rep('cell007','and the control shows that the measure finds a lag of\n0.167 s when there is one','and the control shows that the measure returns\n0.14 to 0.19 s when a lag of 0.167 s is put in')
rep('cell041c','2 to 25 mm','2 to 26 mm'); rep('cell041c','''the nearest is 14 to 64 mm
away, so it belongs to another region.''','''the nearest is 14 to 64 mm
away.''')
rep('cell044','differ by about 0.1 mm in the one session compared. A difference\nthat small decides whether this voxel passes.','differ by about 0.1 mm in the one session compared (outside this\nnotebook). A difference that small can decide whether this voxel passes.')
rep('cell048','the smallest q of that reading is 0.308.','the smallest q is 0.308 under F1 and 0.894 under F2.')
rep('cell074','a shift of the images of 0.1 mm can decide it','small changes in the preprocessing decide it')
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
E
sed -i 's/steady signal, head motion, EPI coverage by region, registration of every session, and whether each subject.s two T1w images are of the same/steady signal, head motion, EPI coverage by region, registration of every session, and whether each\nsubject'"'"'s two T1w images are of the same/' entries/cera-2014/README.md
git diff --stat; python tools/entry.py check entries/cera-2014 | tail -20; date -u
```

```
entries/cera-2014/README.md                 |  18 +-
 entries/cera-2014/entry.yaml                |   2 +-
 entries/cera-2014/insula_fc.py              | 280 ++++++++++----
 entries/cera-2014/reproduce_cera_2014.ipynb | 580 ++++++++++++++++++++++------
 4 files changed, 682 insertions(+), 198 deletions(-)
0 error(s)
Fri Jan  1 06:05:16 UTC 2027
```

**Agent**

The check passes. This is the real run, in a clean environment, about 50 minutes.

**Agent calls Bash**

```bash
python tools/entry.py all entries/cera-2014 2>&1 | tail -15; date -u
```

```
Installed kernelspec registry-cera-2014 in executed/cera-2014/.venv/share/jupyter/kernels/registry-cera-2014
0 error(s)
pass  reproduce_cera_2014.ipynb  (2993 s)
Fri Jan  1 06:55:34 UTC 2027
```

**Agent**

The clean run passed in 50 minutes. I'm comparing its output with the numbers the conclusions were written from, checking the table claims mechanically, and looking at the overlay figure.

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/cmp_final.py <<'E'
import json,re,os,base64
D=os.environ['TMPDIR']+'/dev/'
nb=json.load(open('executed/cera-2014/reproduce_cera_2014.ipynb'))
ex={}
for c in nb['cells']:
    if c['cell_type']!='code': continue
    t=''
    for o in c['outputs']:
        t+=''.join(o.get('text',''))
        if 'data' in o:
            if 'image/png' in o['data']: open(D+f"final_{c['id']}.png",'wb').write(base64.b64decode(o['data']['image/png']))
            else: t+=''.join(o['data'].get('text/plain',''))
        if o['output_type']=='error': print('ERROR',c['id'])
    ex[c['id']]=t
import glob
for f in sorted(glob.glob(D+'o_cell*.txt')):
    k=f[-11:-4] if f[-5]!='a' and f[-5]!='b' and f[-5]!='c' else f[-12:-4]
    a=[re.sub(r'\s+',' ',l).strip() for l in open(f).read().split('\n')[1:] if l.strip()]
    b=set(re.sub(r'\s+',' ',l).strip() for l in ex.get(k,'').split('\n'))
    miss=[l for l in a if l not in b]
    print(k,len(a),'missing',len(miss),miss[:3] if k not in('cell001','cell073') else '')
print(ex['cell010'][-420:]); print(ex['cell011'])
print(ex['cell006'][-1700:])
# claims across B1
L=[l for l in ex['cell017'].split('\n') if ' B1 ' in l]; print(len(L), all(re.search(r'(\d\.\d+\s+0\s+0\s*){4}$',l) for l in L))
v=[float(l.split()[-2]) for l in ex['cell061'].split('\n') if re.search(r' B[12] not_',l)]; print('mcc max',max(v),len(v))
E
python3 $TMPDIR/dev/cmp_final.py; ls -la $TMPDIR/dev/final_*
```

```
cell001 1 missing 1 
cell003 70 missing 0 []
cell004a 74 missing 0 []
cell004c 58 missing 0 []
cell006 29 missing 2 ['By subject, 3 slices apart (a sequential order gives +/-0.167 s): median -0.012 s (along i) and -0.089 s (along j);', "subjects nearest to no lag, ascending, descending: {'along i': [20, 0, 6], 'along j': [11, 1, 14]}"]
cell008 1 missing 0 []
cell009 2 missing 0 []
cell012 3 missing 0 []
cell015 2 missing 0 []
cell017 82 missing 0 []
cell020 46 missing 0 []
cell023 46 missing 0 []
cell026 9 missing 0 []
cell028 7 missing 0 []
cell029 8 missing 0 []
cell031 55 missing 0 []
cell034 51 missing 0 []
cell037 46 missing 0 []
cell040 46 missing 0 []
cell041b 58 missing 0 []
[... 47 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev && executed/cera-2014/.venv/bin/python -c "
from matplotlib import image as m; import matplotlib; a=m.imread('final_cell004b.png'); print(a.shape); m.imsave('crop.png',a[:int(a.shape[0]*.24)])"
```

```
(2246, 1087, 4)
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/dev/crop.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/rec.py <<'E'
import re
p='attempts/cera-2014-01.yaml'; s=open(p).read()
i=s.index('outcomes:\n'); j=s.index('findings:\n'); f=s[j:]
NB='reproduce_cera_2014.ipynb'
def wrap(t,ind):
    import textwrap
    return '\n'.join(textwrap.wrap(t,110,initial_indent=ind,subsequent_indent=ind,break_on_hyphens=False,break_long_words=False))
dev=['Preprocessing and statistics with ANTs and numpy in place of BrainVoyager QX 2.3.',
'Normalization by an affine and a nonlinear (SyN) warp to an MNI template, converted to Talairach with the matrix of Lancaster et al. 2007, where the paper used a "piecewise affine and continuous transformation" (MRI/fMRI data analysis). All spatial steps are made in one resampling.',
'Assumed, no shift for slice timing. The paper names "slice scan time correction" (MRI/fMRI data analysis) without the order, and the files do not give it. The time between slices, measured on the images, rules out interleaved reading and is nearer to zero than to a sequential order, with descending order next. Whether the images were corrected before deposit is not known. Every claim is also run with descending, ascending and both interleaved orders. Round 1 reviewed a version whose main setting was descending order.',
'Assumed, WM and CSF signals averaged from the smoothed data, as the seeds are. The paper averages "voxel time courses in each subject whole brain WM/CSF masks" (FC analysis) without saying at which step. Signals taken before smoothing, with an eroded WM mask, and with both changes are run for every claim.',
'All 145 volumes of each run are used, as the claims file says. The original study reports 140 (Rs-fMRI acquisition). Leaving out the first five is run for every claim.',
'Tests cover the 44207 voxels of 3 mm that every session\'s EPI covers, 78% of the template\'s brain mask, where the claims file names the whole mask. The putamen, insula and MCC lose nothing; about half of the left temporal pole and left anterior prefrontal cortex is left out. Every claim is also run on the 49176 voxels covered in both sessions of at least 10 subjects per group.',
'sub-08 has no T1w image after treatment, so the image from before is used.']
O=[
('t0-no-group-difference','reproduced',True,'''No voxel passes FDR q < 0.02 for any seed, under F1 or F2, K1 or K2 and all ten settings (five slice timings, 140 volumes, three other tissue signals, a wider mask). The largest |t| (48 df) are 4.10 (AIlh), 5.07 (AIrh), 4.71 (PIlh) and 4.06 (PIrh). The two-sample test on the T0 maps (24 df) also finds none. With the printed cut t > 3.93 in place of FDR (B2) 2, 31, 3 and 3 voxels pass. The criterion judges absence on FDR.'''),
('t0-anterior-insula-fc','not_reproduced',True,'''At the Bonferroni threshold, t(12) > 8.98, 11 of 28 region and map pairs are found (14 would be partial), and 8 to 11 under the four readings of the claims file. The ipsilateral IFG is found in all four maps and the contralateral anterior insula in three. The aMCC, ACC and SFG are found in none, with largest t from 5.6 to 7.8. Over all 40 rows the count is 7 to 14, and one row would be partial (tissue signals before smoothing with an eroded mask, F2, K2). With F1 and K1, 140 volumes give 12, and unsmoothed signals, an eroded mask and both give 13 each. In the version reviewed in round 1, with descending slice order, 140 volumes gave 15 and the changed tissue signals 16, so the outcome depends on details the paper leaves open. The outcome is about the threshold, not about absent connections. At FDR q < 0.05 all 28 pairs are found. Maps as large as those of Table 2 (T0, drug group) would need t > 3.41 (AIlh) and t > 3.36 (AIrh). Questions for the paper's authors, what number of voxels the Bonferroni correction used, whether the maps of Table 2 are from the random-effects test, and whether the WM and CSF signals were taken before or after smoothing.'''),
('t0-posterior-insula-fc','not_reproduced',False,'''At the Bonferroni threshold 9 of 28 pairs are found, and 3 to 13 over all 40 rows. The precentral gyrus is found in all four maps and the right putamen for PIrh. The dorsal ACC is found in none (largest t 6.8). At FDR q < 0.05 26 of 28 are found, so this outcome too is about the threshold, not about absent connections. See t0-anterior-insula-fc for the question to the authors.'''),
('anterior-posterior-patterns-differ','partially_reproduced',False,'''6 of 8 comparisons go the stated way at T0. The anterior seed has the larger share of the IFG and SFG in all four, in every row. The posterior seed has the larger share of the putamen and the precentral and postcentral gyri in 2 of 4 (left hemisphere, both groups), and in 0 to 3 in the other rows. All 40 rows give a partial outcome. At T1 it is also 4 and 2 of 4.'''),
('t1-anterior-insula-largely-similar','reproduced',True,'''All 11 region and map pairs found at T0 are found at T1 under F1, with K1 and K2. Under F2 it is 7 of 9 and 6 of 8, which would be partial. F1 is the claims file's main reading. Under F1 and K1 one pair is lost with descending order (10 of 11), ascending order (11 of 12) and unsmoothed tissue signals (12 of 13), which would be partial. The support is weak. The test covers only the 11 of 28 expected pairs found at T0, which leave out the ACC, aMCC and SFG. Dice overlap 0.48 to 0.61; spatial correlation of the mean z maps 0.92 to 0.94.'''),
('t1-anterior-insula-adds-stg-dlpfc','partially_reproduced',True,'''Under reading (a) 4 of 8 pairs are found, exactly the bound for partial, the STG in all four maps and the dlPFC in none (largest t 8.1). Under reading (b) none is, as the STG is found at T0 in all four maps too. With F2 3 (K1) and 2 (K2) of 8 are found, which would not be reproduced. F1 is the claims file's main reading.'''),
('t1-posterior-insula-fc','not_reproduced',False,'''10 of 28 pairs are found at the Bonferroni threshold, and 6 to 13 over all 40 rows. Counting regions found in either group, 6 of 14. The precentral gyrus is found in all four maps and the putamen for PIrh. The parahippocampal gyrus is found in one map, by one voxel, and the MCC and SPL in none. At FDR q < 0.05 all 28 are found. See t0-anterior-insula-fc for the question to the authors.'''),
('no-drug-effect-other-seeds','not_reproduced',True,'''One voxel passes FDR q < 0.02 for PIlh, a decrease with the drug in the right precuneus (t(24) = -6.92 at 6, -69, 36; q = 0.016), and the criterion asks for none. No voxel passes for AIlh (largest |t| 5.75) or AIrh (5.01), or for PIlh under F1 with K2 or under F2. The evidence is thin. Under F1 and K1 one to three voxels at this place pass in six of ten settings (no shift, descending, both interleaved orders, 140 volumes, wider mask). None passes with ascending order (q = 0.024), unsmoothed tissue signals (0.112), an eroded WM mask (0.041) or both (0.167). With the printed cut t > 3.93 (B2) 20, 14 and 105 voxels pass, 95 of the 105 for PIlh as decreases. The outcome was reproduced in round 1. It changed when the slice timing assumption was revised, which was decided before the new maps were computed. With descending order, the round 1 setting, three voxels now pass as well, because the placement of the EPI on the T1w image changed slightly. The question on slice order under drug-effect-pirh bears on this claim too.'''),
('drug-effect-pirh','not_reproduced',True,'''No voxel passes FDR q < 0.02 for PIrh in any of the 40 rows (main setting t from -5.15 to 4.66, smallest q 1.000). With t > 3.93 (B2) 2 voxels are positive and 18 negative; about 28 are expected by chance. Of the eight readings of the claims file six have no net increase, and two (B2 with K2, 10 positive and 7 negative under F1, 7 and 2 under F2) would be partial. FDR (B1) is adopted, as every result and legend states "p<0.02 FDR corrected". The outcome does not change with any of five slice timings. In round 1 one positive voxel (27 mm3, left parahippocampal gyrus) passed with ascending order, with head motion estimated on images corrected for descending order. With motion estimated after the ascending correction the smallest q is 0.308. At ten of the eleven places of Table 1 the change is smaller with the drug, without a threshold. With 13 per group, t = 3.93 is a difference of 1.54 standard deviations, so a smaller effect would be missed. Questions for the paper's authors, the order in which the slices were acquired and whether the deposited images are corrected for it, the value taken to the group level (correlation or regression weight), how the three runs were combined, and over which voxels the FDR was taken.'''),
('pirh-sfg-putamen-acc-bilateral','not_reproduced',False,'''No positive voxel in any of the six regions under any reading of the claims file, the cut t > 3.93 included. Over all 80 rows there is one, in the left dorsal ACC (interleaved ascending order, F1, K2, B2). The largest t over the four F and K readings of the main setting are 1.89 and 2.54 in the left and right SFG (BA 6), 1.92 and 2.73 in the left and right putamen, and 3.51 and 3.09 in the left and right BA 24.'''),
('pirh-right-mtg','not_reproduced',False,'''No positive voxel in the right MTG or in right BA 22 under any of the 80 rows. The largest t over the four F and K readings of the main setting are 2.74 and 2.78.'''),
('pirh-left-insula-temporal-pole','not_reproduced',True,'''No voxel passes FDR in the three regions in any setting, with any slice order. With t > 3.93 (B2) 1 or 2 voxels pass in the left parahippocampal gyrus, outside BA 34, which would be partial. FDR (B1) is adopted, as every result and legend states "p<0.02 FDR corrected". None passes in the left posterior insula or temporal pole in any of the 80 rows. 45% of the left temporal pole is outside the common coverage; a wider mask that keeps 69% of it finds no voxel there.'''),
('pirh-mcc-increase','not_reproduced',False,'''No positive voxel in the MCC, in the contrast against placebo (a) or in the paired test within the modafinil group (b), in any of the 80 rows. The largest t of (b) in the MCC is 2.45 in the main reading and 3.00 over all.'''),
('pirh-table1-only-regions','not_reproduced',False,'''No positive voxel in the three regions in any of the 80 rows. 52% of the left anterior prefrontal cortex is outside the common coverage; a wider mask that keeps 68% of it finds no voxel there.'''),
('pirh-table1-clusters','not_reproduced',False,'''No cluster passes FDR in any setting, so there are no coordinates or sizes to give under `measured`. In no reading does a cluster lie within 6 mm of a Table 1 coordinate on each axis, with voxels joined by faces or by edges and corners. With t > 3.93 (B2) the nearest positive voxel is 20 to 85 mm from the eleven coordinates. Averaged within 6 mm of each coordinate, the change is smaller with modafinil than with placebo at ten of the eleven places and larger by less than 0.01 (Fisher z) at the other. The one difference with p < 0.05 (left anterior prefrontal, t = -2.55, p = 0.018, uncorrected) goes against the paper.'''),
]
out='outcomes:\n'
for n,(c,o,a,t) in enumerate(O):
    out+=f'- claim: {c}\n  outcome: {o}\n'+('  assumed: true\n' if a else '')+f'  notebook: {NB}\n  output: claim:{c}\n  notes: >-\n{wrap(t,"    ")}\n'
    if n==0:
        out+='  deviations: &common\n'+''.join('  - >-\n'+wrap(d,'    ')+'\n' for d in dev)
    else: out+='  deviations: *common\n'
def rep(a,b):
    global f
    assert f.count(a)==1,(f.count(a),a); f=f.replace(a,b)
rep('11.2 mm along z','11.3 mm along z')
a=f.index('  statement: The BOLD sidecars have no SliceTiming'); b=f.index('  notebook:',a)
f=f[:a]+'  statement: >-\n'+wrap('''The BOLD sidecars have no SliceTiming, and nothing else gives the order of the slices or says whether the images were already corrected for it. The paper's slice timing correction needs this. The images rule out interleaved reading and fit no time between slices best, with descending order next, which would be expected of images corrected before deposit but does not show it. Under the paper's main reading the choice changes two outcomes here.''','    ')+'\n'+f[b:]
rep('The paper leaves open details that decide outcomes here. Questions for its authors are the order in which the slices\n    were acquired;','The paper leaves open details that decide outcomes here. Questions for its authors are the order in which the slices\n    were acquired, and whether the deposited images are already corrected for it;')
rep('whether WM and CSF signals were taken before or after smoothing;','whether WM and CSF signals were taken before or after smoothing, and from which masks;')
V=[
('t0-no-group-difference',True,'reproduced','''Cell 17, no voxel passes FDR q < 0.02 for any seed against the pooled error, and none in the two-sample variant. B2 gives 2 to 21 voxels per seed under F1/K1, but the criterion judges absence on B1.''','''Outcome unchanged. Re-run with the revised main setting and nine other settings; no voxel passes FDR in any.'''),
('t0-anterior-insula-fc',True,'not_reproduced','''Cell 19, 11 of 28 pairs, and 9 to 11 over the four F/K readings; 14 are needed for partial. This is not robust. `drop5` F1/K1 gives 15, and N2 F1 gives 16 and 15, all partial. (Problem 3) It depends on two details the paper leaves open, how the WM and CSF signals are sampled and whether five volumes are dropped. N2 also changes two things at once, so the cause cannot be separated. The conclusion must state the dependence. (Problem 6) At FDR q < 0.05 the three region claims reach 28, 26 and 28 of 28 pairs, so these outcomes should not be described as absent connectivity.''','''Outcome unchanged (11 of 28). The two changes in N2 are now also run one at a time (`unsmoothed` and `eroded`); under F1 and K1 each gives 13 and both give 13. The conclusion and the notes state the dependence, the counts of the reviewed version, and that the result is about the threshold and not about absent connections.'''),
('t0-posterior-insula-fc',True,'not_reproduced','''Cell 21, 8 of 28 pairs, and at most 12 under any setting. (Problem 6) Largely about the threshold.''','''Outcome unchanged (now 9 of 28, at most 13). The conclusion says it is about the threshold and not about absent connections.'''),
('anterior-posterior-patterns-differ',True,'partially_reproduced','''Cell 28, 6 of 8 comparisons go the stated way (4 of 4 frontal, 2 of 4 sensorimotor). All 16 readings are partial.''','''Outcome unchanged. All 40 rows are now partial.'''),
('t1-anterior-insula-largely-similar',True,'reproduced','''Cell 30, 11 of 11 regions are kept under F1/K1 and F1/K2. F2 gives 9/10 and 8/9, which is partial. The result is weak because only 11 of the 28 expected pairs existed at T0, and Dice is 0.51 to 0.61.''','''Outcome unchanged (11 of 11). The conclusion now says the support is weak, and why, and that one pair is lost with descending or ascending order or unsmoothed tissue signals, which would be partial.'''),
('t1-anterior-insula-adds-stg-dlpfc',True,'partially_reproduced','''Cell 32, 4 of 8 pairs under reading (a), exactly at the bound and all STG. dlPFC is never found in the main setting. F2 gives 3 of 8, which is not reproduced.''','''Outcome unchanged. The conclusion says the count is exactly at the bound. F2 now gives 3 (K1) and 2 (K2) of 8.'''),
('t1-posterior-insula-fc',True,'not_reproduced','''Cell 34, 8 of 28 pairs, and 5 of 14 under the one-group reading. Parahippocampal gyrus, MCC and SPL have no voxel in any map.''','''Outcome unchanged (now 10 of 28, and 6 of 14). The parahippocampal gyrus now has one voxel in one map. The conclusion says the result is about the threshold.'''),
('no-drug-effect-other-seeds',True,'reproduced','''Cell 36, no voxel passes B1 for AIlh, AIrh or PIlh in any setting. B2 gives 110 voxels across the three seeds, but it is a variant here.''','''Outcome changed to not_reproduced. In reply to problem 1 the main setting no longer corrects for descending order but applies no shift, chosen from the measured lags before any group map was computed with it. One voxel then passes B1 for PIlh, a decrease (t = -6.92, q = 0.016), and the criterion asks for none. Voxels at this place pass in six of ten settings, descending order included. The notes and the conclusion say that the outcome rests on one voxel.'''),
('drug-effect-pirh',True,'not_reproduced','''Cell 38, no PIrh voxel passes B1 (smallest q 0.482). B2 gives 2 positive and 20 negative voxels, when about 28 of 44178 are expected by chance. The outcome depends on slice order (problem 1). (Problem 2) Ascending order turns it from not reproduced to reproduced under F1/K1/B1 (q 0.015) and F2/K1/B1 (q 0.003). Each change rests on one 27 mm3 voxel in the left parahippocampal gyrus, so it is not evidence for the paper's pattern. Still, "not reproduced" rests on an unresolved assumption and must be reported that way.''','''Outcome unchanged. Cell 6 had the flaw the verifier describes. It now measures pairs that start at an even and at an odd slice apart, with coherence, in the mean signal and in the in-plane movement, with a control; interleaved reading is ruled out, and no shift fits best with descending order next. Every claim is run with no shift and with descending, ascending and both interleaved orders. Head motion is now estimated after each order's own correction, as in the paper; the reviewed version estimated it once, for descending order. With that, no PIrh voxel passes B1 in any setting, ascending order included (smallest q 0.308). The outcome stays marked as resting on an assumption.'''),
('pirh-sfg-putamen-acc-bilateral',True,'not_reproduced','''Cell 43, no voxel in any of the six regions in any of the 32 rows.''','''Outcome unchanged. Of 80 rows one now has one voxel, in the left dorsal ACC.'''),
('pirh-right-mtg',True,'not_reproduced','''Cell 45, no voxel in right MTG or right BA 22 in any row.''','''Outcome unchanged, over 80 rows.'''),
('pirh-left-insula-temporal-pole',True,'not_reproduced','''Cell 47, nothing passes B1. All four main-setting B2 readings are formally partial, from 2 parahippocampal voxels outside BA 34. The posterior insula and temporal pole are always empty. (Problem 2) Ascending order turns it to partial in the same readings as drug-effect-pirh, so "not reproduced" rests on an unresolved assumption and must be reported that way. (Problem 4) The left temporal pole keeps 87 of 169 voxels and left BA 34 10 of 35.''','''Outcome unchanged. With motion estimated after each order's own correction nothing passes B1 in any setting, ascending order included; the outcome now rests on FDR as the reading of the threshold, and stays marked as assumed. The loss of coverage is stated, and a wider mask (`all brain`) finds no voxel in the temporal pole either.'''),
('pirh-mcc-increase',True,'not_reproduced','''Cell 49, no MCC voxel under (a) the contrast or (b) the paired test in any row. The largest paired t in the main setting is 2.82.''','''Outcome unchanged, over 80 rows. The largest paired t under F1 and K1 is now 2.45.'''),
('pirh-table1-only-regions',True,'not_reproduced','''Cell 51, no voxel in the main setting. One precuneus voxel appears under ascending F2/K2/B2. (Problem 4) Left BA 10 keeps 163 of 338 voxels.''','''Outcome unchanged. No voxel is found in any of the 80 rows now, the wider mask included, so the outcome is no longer marked as assumed. The loss of coverage is stated.'''),
('pirh-table1-clusters',True,'not_reproduced','''Cell 53, no cluster matches in place in any row. Cell 54 shows no positive effect at the eleven coordinates. (Problem 5) [R] asks for the nearest suprathreshold voxel to each table coordinate and its distance, and the notebook never prints it.''','''Outcome unchanged. The nearest positive voxel to each Table 1 coordinate and its distance are now printed for every setting. The same is given for the clusters of Table 2 in the regions the claims name. Table 2's other clusters (such as the angular gyrus and the PCC), which no claim names, are not listed.'''),
]
rev='''The executed notebook with the conclusion cells and the summary removed, the helper module and the claims file, with the paper's full text. The verifier tested the slice timing, slice spectrum, realignment, seed, group test and threshold helpers on synthetic inputs, and recomputed the region sizes. It did not download the images or rerun the notebook. Its report is transcripts/cera-2014/verifier-1-report.md. Two of its points concern all claims. On the analysed mask (problem 4), the sizes of every region before and after the coverage cut are now printed and every claim is also run on a wider mask, each voxel with the subjects it has. On registration (problem 7), an overlay of T1w image, EPI, template outline and seeds is now shown for every session, with the signal and grey matter under each seed. That descending order was fixed before the first group maps (section C) cannot be shown by any output; it is no longer the main setting. The notebook states that the new main setting was chosen after the maps of round 1 had been seen and before its own were computed.'''
ver=f'''verifications:
- date: '2027-01-01'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: >-
{wrap(rev,"    ")}
  results:
'''
for c,a,o,r,resp in V:
    ver+=f'  - claim: {c}\n    agrees: {str(a).lower()}\n    outcome: {o}\n    reason: >-\n{wrap(r,"      ")}\n    response: >-\n{wrap(resp,"      ")}\n'
open(p,'w').write(s[:i]+out+f.rstrip('\n')+'\n'+ver)
E
git checkout attempts/cera-2014-01.yaml; python3 $TMPDIR/dev/rec.py; grep -n "—\|rather" attempts/cera-2014-01.yaml; python tools/entry.py check entries/cera-2014 | tail; grep -n "assumed\|agrees" docs/protocol.md | head -3; date -u; git log -1 --format=%ad; ls tests | head; grep -rn "agrees" tools/entry.py | head
```

```
Updated 0 paths from the index
0 error(s)
333:     Record it as an assumption: a deviation that says what was assumed and
334:     why, and `assumed: true` on the outcome. The notebook still shows the
344:     differ, and what was assumed), and add a `methods_unavailable` finding
Fri Jan  1 06:56:55 UTC 2027
Fri Jan 1 04:00:30 2027 +0000
conftest.py
test_build_site.py
test_build_targets.py
test_intake.py
test_notify.py
test_protocol_pin.py
test_publish_site.py
test_readme_row.py
test_replicates.py
test_reuse_targets.py
427:                agreed[r["claim"]] = r.get("outcome") if r.get("agrees") else None
```

**Agent**

The figure shows good registration and the record validates. As a last check, I'm confirming that the executed copy still counts as current and that the working tree holds only intended changes.

**Agent calls Bash**

```bash
python tools/entry.py all entries/cera-2014 2>&1 | tail -4; git status --short | grep -v "^??"; git status --short --ignored | grep -i cera; python3 - <<'E'
import yaml,json,re
r=yaml.safe_load(open('attempts/cera-2014-01.yaml')); c=yaml.safe_load(open('claims/cera-2014.yaml'))
o={x['claim']:x['outcome'] for x in r['outcomes']}
print(len(o),set(o)=={x['id'] for x in c['claims']},len(r['verifications'][0]['results']))
nb=json.load(open('executed/cera-2014/reproduce_cera_2014.ipynb'))
t=[''.join(x.get('text','')) for k in nb['cells'] if k['id']=='cell073' for x in k['outputs']]; t=''.join(t)
print(all(re.search(rf'^{k}\s+{v}$',t,re.M) for k,v in o.items()))
E
rm -rf $TMPDIR/dev; date -u
```

```
0 error(s)
pass  reproduce_cera_2014.ipynb  (2993 s, reused)
reused the executed copies of 2027-01-01 06:55 UTC: nothing the run reads has changed since (hash bea4f639749e). Nothing was executed and no environment was built; --fresh runs it again.
 M attempts/cera-2014-01.yaml
 M entries/cera-2014/README.md
 M entries/cera-2014/entry.yaml
 M entries/cera-2014/insula_fc.py
 M entries/cera-2014/reproduce_cera_2014.ipynb
 M attempts/cera-2014-01.yaml
 M entries/cera-2014/README.md
 M entries/cera-2014/entry.yaml
 M entries/cera-2014/insula_fc.py
 M entries/cera-2014/reproduce_cera_2014.ipynb
!! entries/cera-2014/__pycache__/
15 True 15
True
Fri Jan  1 06:57:17 UTC 2027
```

**Agent**

The round-1 revision of `cera-2014-01` is finished, and one outcome changed. The entry passes its check and a clean run (50 minutes), and all 15 recorded outcomes match the executed notebook. Nothing is committed.

## Outcome that changed
**`no-drug-effect-other-seeds`: reproduced → not reproduced.** One voxel now passes the paper's threshold for the left posterior insula: a decrease in the right precuneus, t = -6.92, q = 0.016. The criterion allows none. This is fragile: voxels there pass in only 6 of 10 settings, and the notebook and record say so.

The other 14 outcomes stand. `pirh-table1-only-regions` is no longer marked as resting on an assumption.

## Slice order (problems 1 and 2)
- **The flaw was real.** Odd-to-even and even-to-odd slice pairs are now measured separately, with a control that recovers known lags. Interleaved reading is ruled out.
- **The main setting is now no time shift,** in place of descending order. It fits the measured lags best, with descending close behind, so it stays an assumption. I chose it before computing any group map with it, but after seeing the round-1 maps.
- **All claims were rerun** with descending, ascending and both interleaved orders.
- **Head motion is now estimated separately for each order.** With that, the ascending-order voxel that had "reproduced" the main drug effect no longer passes. No right posterior insula voxel passes in any setting.

## Added or corrected
- **Tissue signals:** the two changes that were combined in one setting are now also run separately.
- **Coverage:** region sizes before and after the coverage cut are printed, and every claim is also run on a wider mask.
- **Table coordinates:** the nearest voxel above threshold and its distance are given for Table 1.
- **Registration:** there are overlays for all 52 sessions, with the signal under each seed.
- **Conclusions:** they now state what each outcome depends on, and that the within-group failures are about the threshold, not absent connections.

## Not done, and why
- **Table 2 distances** cover only clusters in regions the claims name.
- **The true slice order** can't be settled from the files. Whether the images were corrected before deposit is now a question for the paper's authors.
- **When descending order was originally chosen** can't be shown by any output.
- **No reader questions were added,** because the verifier found no misreading of the paper.

**For round 2:** results that rest on a single voxel can shift with tiny preprocessing differences, and possibly between computers. Repeat runs on this machine were identical.

## End of run

52 turns, 157 minutes, $5.74 at API prices, result: success.
