# meshulam-2021 · author-revise-2 · run 53037211999

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls . entries/meshulam-2021 paper transcripts/meshulam-2021 questions attempts 2>/dev/null | head -80; cat transcripts/meshulam-2021/verifier-2-report.md; wc docs/protocol.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c9ac0767-fdec-4f75-b241-c4026e78324b/tool-results/b1xijd2jg.txt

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
Thu Dec 31 21:13:27 UTC 2026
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
[... 179 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 40,440p docs/protocol.md
```

**Agent calls Bash**

```bash
sed -n 440,819p docs/protocol.md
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
[... 381 more lines not kept]
```

```
2026-11-06 an author run was killed nine times this way, each time on its
  full run, by a helper that read four sequencing libraries at once into
  lists of lines. The runner now ends the largest Python process when
  almost no memory is free: a command that stops with `Terminated` or
  `Killed` was using too much, so read less at once before running it again.
- **Develop on a subset.** Build and debug each analysis on one or two
  sessions, or a few units, and run it on the whole dataset once, when it
  works; do not re-run whole notebooks to test a change. Time the subset and
  measure its peak memory (`resource.getrusage(resource.RUSAGE_SELF).ru_maxrss`,
  in kilobytes on Linux), and estimate the whole. If the estimate is over the
  notebook limit, over the time left (see "Time" above), or over 12 GB of
  memory, record the claim as blocked, `too_large`, with the estimate, and do
  not run it. To survey the dataset, read each file's
  metadata and array shapes, not its data.

The notebook has these parts, in this order:

1. **Header.** The paper, the dataset and version, the text the claims file
   was written from, and a table of the claims saying which are tested and which blocked.
2. **Data check.** A cell tagged `sanity` that prints what was loaded: counts
[... 360 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la entries/meshulam-2021 executed | head -40; find . -path ./node_modules -prune -o -name '*meshulam*' -print; cat entries/meshulam-2021/README.md; wc attempts/meshulam-2021-01.yaml entries/meshulam-2021/*
```

```
entries/meshulam-2021:
total 304
drwxr-xr-x   2 runner runner   4096 Dec 31 20:58 .
drwxr-xr-x 762 runner runner  28672 Dec 31 20:58 ..
-rw-r--r--   1 runner runner   5530 Dec 31 20:58 README.md
-rw-r--r--   1 runner runner  18911 Dec 31 20:58 alignment.py
-rw-r--r--   1 runner runner    906 Dec 31 20:58 entry.yaml
-rw-r--r--   1 runner runner  39970 Dec 31 20:58 preproc.py
-rw-r--r--   1 runner runner 124757 Dec 31 20:58 reproduce_meshulam_2021.ipynb
-rw-r--r--   1 runner runner     59 Dec 31 20:58 requirements.in
-rw-r--r--   1 runner runner  66496 Dec 31 20:58 requirements.lock.txt

executed:
total 12
drwxr-xr-x  3 runner runner 4096 Dec 31 21:13 .
drwxr-xr-x 21 runner runner 4096 Dec 31 21:13 ..
drwxr-xr-x  3 runner runner 4096 Dec 31 20:39 meshulam-2021
./papers/datasets/meshulam-2021.yaml
./.git/refs/remotes/origin/attempt/meshulam-2021
./.git/refs/heads/attempt/meshulam-2021
[... 74 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,600p attempts/meshulam-2021-01.yaml | head -c 48000
```

```
<persisted-output>
Output too large (38.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c9ac0767-fdec-4f75-b241-c4026e78324b/tool-results/bt5d4dyfw.txt

Preview (first 2KB):
schema_version: 3
id: meshulam-2021-01
datasets:
- archive: openneuro
  id: ds003233
  version: 1.2.1
  doi: 10.18112/openneuro.ds003233.v1.2.1
  relation: primary
paper: doi:10.1038/s41467-021-22202-3
date: 2026-12-31
entry: meshulam-2021
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 39 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,600p attempts/meshulam-2021-01.yaml | tail -c +48001; sed -n 601,1197p attempts/meshulam-2021-01.yaml
```

```
<persisted-output>
Output too large (43.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c9ac0767-fdec-4f75-b241-c4026e78324b/tool-results/bfc67sasa.txt

Preview (first 2KB):
  - Assumed that the students' exam runs lack 10 TRs at the start that exam_timing.tsv counts, so 10
    TRs are taken from the students' question times. The basis is the run lengths, the authors' printed
    output (446 TRs for a run of 436), the match of students' to experts' patterns, and the alignment
    values in the paper's Source Data, which fit best at 10 TRs. It is not the exam scores (cells finding-exam-timing-offset,
    finding-exam-timing-shift and check-published-exam).
  assumed: true
  seed_sensitive: true
- claim: fig5c-knowledge-class-searchlight
  outcome: reproduced
  notebook: reproduce_meshulam_2021.ipynb
  output: claim:fig5c-knowledge-class-searchlight
  notes: 'Under both readings of the class matrix, 10% and 9% of the searchlights survive, with voxels
    in the anterior and posterior medial regions, where the same-question map has them too. The two
    maps overlap (Dice 0.66 and 0.59, spatial r 0.91 and 0.87). The same holds with the warp, with the
    times moved by 9 TRs or by each student''s own shift, and with Fisher''s z in the mean of the matrices.
    With the times as deposited nothing survives. Reproduced under both readings and all five seeds.
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cat questions/meshulam-2021.yaml; ls -la executed/meshulam-2021 transcripts/meshulam-2021 paper; python3 - <<'E'
import json
n=json.load(open('executed/meshulam-2021/reproduce_meshulam_2021.ipynb'))
for i,c in enumerate(n['cells']):
    if c['cell_type']=='markdown': print(f"\n=== [{i}] MD\n"+''.join(c['source']))
E
```

```
<persisted-output>
Output too large (40.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c9ac0767-fdec-4f75-b241-c4026e78324b/tool-results/bqyo4pbfv.txt

Preview (first 2KB):
questions:
- claim: expert-exam-scores
  question: Should the s.d. of the experts' scores be taken with n in the denominator? The criterion
    takes it with n - 1, as behavior.ipynb does for the students.
  passage: 'Methods, Experimental procedures: "The median score for experts was 85.4 out of 100 (range
    69–100, s.d. 14.2). Expert responses rated below 2 were omitted from analyses (6 out of 64 responses
    in total)."'
  why: The scores in the dataset give 16.35 with n - 1, outside the tolerance of 14.2, and 14.16 with
    n. With n all five values match and the claim is reproduced; as the file has it, it is partially
    reproduced.
  answered: 2026-12-31
  answer: >-
    Changed, in the criterion only. It now takes the s.d. with n, and reports n - 1 as a variant that
    is not judged. The statement, source, quote and expected values already match the paper. The paper
    does not name the denominator, and behavior.ipynb uses n - 1 for the students only; no code for
    the expert s.d. was found, so carrying n - 1 over to the experts was the file's own inference.
[... 13 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/meshulam-2021-01.yaml",
 "limit": 420
}
```

```
1	schema_version: 3
2	id: meshulam-2021-01
3	datasets:
4	- archive: openneuro
5	  id: ds003233
6	  version: 1.2.1
7	  doi: 10.18112/openneuro.ds003233.v1.2.1
8	  relation: primary
9	paper: doi:10.1038/s41467-021-22202-3
10	date: 2026-12-31
11	entry: meshulam-2021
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

**Agent calls Read**

```json
{
 "file_path": "attempts/meshulam-2021-01.yaml",
 "offset": 420,
 "limit": 400
}
```

```
420	  notebook: reproduce_meshulam_2021.ipynb
421	  output: claim:same-question-class-visual
422	  measured:
423	  - 0.07
424	  notes: The correlation is 0.07 (paper 0.11), with p = 0.132 before correction and 0.176 after. With
425	    the warp of the paper's code it is 0.106 with p = 0.049 and FDR p = 0.078, which matches the paper's
426	    notebook. The affine registration is what the Methods describe and decides the outcome. The uncorrected
427	    p is 0.118 to 0.148 over five seeds, and 0.040 to 0.058 with the warp. In neither registration does
428	    the correlation survive correction, as Table 2 has it and against the Results text. Not reproduced
429	    with the times moved by 9 TRs, by each student's own shift or as deposited either.
430	  deviations:
431	  - Preprocessing with numpy, numba and SimpleITK in place of FSL 6.0.1 and AFNI, which cannot be installed
432	    from a locked Python environment (preproc.py gives each step).
433	  - Assumed that the students' exam runs lack 10 TRs at the start that exam_timing.tsv counts, so 10
434	    TRs are taken from the students' question times. The basis is the run lengths, the authors' printed
435	    output (446 TRs for a run of 436), the match of students' to experts' patterns, and the alignment
436	    values in the paper's Source Data, which fit best at 10 TRs. It is not the exam scores (cells finding-exam-timing-offset,
437	    finding-exam-timing-shift and check-published-exam).
438	- claim: table2-same-question-experts
439	  outcome: partially_reproduced
[... 380 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/meshulam-2021-01.yaml",
 "offset": 820
}
```

```
820	  statement: Table 2 marks the ACC in the lectures as p < 0.01, while the authors' notebook prints an
821	    FDR p of 0.020 (0.010 before correction).
822	- kind: paper_inconsistency
823	  statement: The Methods set the threshold of the stable prediction index at p < 0.01, while Supplementary
824	    Figure 1b gives an index of 5 for the hippocampus and marks some later segments with one star (p
825	    < 0.05). Here the index is 17 at p < 0.05 and there is none at p < 0.01. With the runs as deposited
826	    they are 5 and 11.
827	- kind: paper_inconsistency
828	  statement: The Methods leave out the first 12 s of each video. The paper's Source Data (Fig. 3a) hold
829	    6 bins of 30 s for the fifth recap, but the deposited run of 95 TRs has room for only 5 once 6 TRs
830	    are dropped. The alignment values of the lectures and recaps in the Source Data also fit this attempt's
831	    best with 4 TRs dropped and not 6. So the analysed runs do not seem to be the deposited ones less
832	    12 s.
833	verifications:
834	- date: '2026-12-31'
835	  kind: agent
836	  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
837	  reviewed: The first executed notebook with the conclusion cells and the summary removed, the helper
838	    modules and the claims file. The verifier tested the helpers on synthetic data against brute-force
839	    versions and queried the archive's API. It did not have the authors' code. Its report is transcripts/meshulam-2021/verifier-1-report.md,
[... 359 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c9ac0767-fdec-4f75-b241-c4026e78324b/tool-results/bqyo4pbfv.txt"
}
```

```
1	questions:
2	- claim: expert-exam-scores
3	  question: Should the s.d. of the experts' scores be taken with n in the denominator? The criterion
4	    takes it with n - 1, as behavior.ipynb does for the students.
5	  passage: 'Methods, Experimental procedures: "The median score for experts was 85.4 out of 100 (range
6	    69–100, s.d. 14.2). Expert responses rated below 2 were omitted from analyses (6 out of 64 responses
7	    in total)."'
8	  why: The scores in the dataset give 16.35 with n - 1, outside the tolerance of 14.2, and 14.16 with
9	    n. With n all five values match and the claim is reproduced; as the file has it, it is partially
10	    reproduced.
11	  answered: 2026-12-31
12	  answer: >-
13	    Changed, in the criterion only. It now takes the s.d. with n, and reports n - 1 as a variant that
14	    is not judged. The statement, source, quote and expected values already match the paper. The paper
15	    does not name the denominator, and behavior.ipynb uses n - 1 for the students only; no code for
16	    the expert s.d. was found, so carrying n - 1 over to the experts was the file's own inference.
17	    The printed values contradict it. Answers were scored by "two independent raters ... on a scale
18	    of 0–3, and the mean was taken", and the "sum of all 16 questions" was "normalized to a standard
19	    0–100 scale". With the steps of 0.5 that behavior.ipynb prints for question scores, every total is
20	    a multiple of 100/96. Among all sets of four such totals with "median ... 85.4" and "range 69–100",
[... 476 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/show.py <<'E'
import json,sys
n=json.load(open('executed/meshulam-2021/reproduce_meshulam_2021.ipynb'))
for i in map(int,sys.argv[1:]):
    c=n['cells'][i]
    print(f"\n######## [{i}] {c['metadata'].get('tags')}\n"+''.join(c['source'])+"\n---- out")
    for o in c.get('outputs',[]):
        print(''.join(o.get('text',[])) if 'text' in o else ''.join(o.get('data',{}).get('text/plain','')))
E
python3 $TMPDIR/show.py 10 12 13 17 18 20 23 32
```

```
######## [10] ['finding-exam-timing-offset']
# TRs left in each exam run after the last answer ends, by sourcedata/exam_timing.tsv
def n_trs(sub):
    url = files.url[P.bold_name(sub, P.EXAM)]
    import urllib.request, zlib as z
    head = urllib.request.urlopen(urllib.request.Request(url, headers={"Range": "bytes=0-4000"})).read()
    return nib.Nifti1Header(z.decompressobj(31).decompress(head)[:348]).get_data_shape()[3]
last = timing.groupby("participant_id").response_offset_TR.max()
first = timing.groupby("participant_id").response_onset_TR.min()
left = {s: n_trs(s) - last[s] for s in EXAM_STUDENTS + EXAM_EXPERTS}
print("students:", {s: int(left[s]) for s in EXAM_STUDENTS})
print("experts: ", {s: int(left[s]) for s in EXAM_EXPERTS})
print("first question starts at TR", sorted(set(first)), "for everyone")
print("run length in TRs: s102", n_trs("s102"), "and s213", n_trs("s213"), "(the authors' notebook ROI_alignment_during_exam.ipynb prints 446 and 642)")
---- out
students: {'s102': 2, 's103': 3, 's105': 3, 's106': 2, 's107': 0, 's108': 3, 's110': 2, 's111': 3, 's113': 2, 's114': 1, 's116': 3, 's118': 0, 's120': 2, 's121': 2, 's122': 3, 's125': 1, 's126': 2, 's127': 2, 's129': 1}
experts:  {'s213': 11, 's214': 12, 's215': 11, 's216': 11}
first question starts at TR [17] for everyone

run length in TRs: s102 436 and s213 642 (the authors' notebook ROI_alignment_during_exam.ipynb prints 446 and 642)
[... 263 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/show.py 35 38 71 85 97
```

```
<persisted-output>
Output too large (40KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c9ac0767-fdec-4f75-b241-c4026e78324b/tool-results/bvtps2u7n.txt

Preview (first 2KB):
######## [35] ['claim:table2-lectures-roi']
between = lambda x: (lambda rng: A.test_between(x, total, rng))
seg = {"first 12 s cut": lecture_segments(), "(b) of M3, 12 s cut after the z-score": lecture_segments((15, 6, True)), "first 8 s cut": lecture_segments(v=CUT8),
       "as deposited": lecture_segments(v=DEPOSITED), "12 s cut, bins averaged without Fisher's z": lecture_segments(fisher=False), "12 s cut, with warp": lecture_segments(v=WARP)}
MAIN = "first 12 s cut"
lecture = {k: A.fisher_mean(v, 0) for k, v in seg.items()}
LISTED = [r for r in P.ROIS if r != "Amygdala"]
grades, lect_q, lect_t = {}, {}, {}
for k, x in lecture.items():
    lect_t[k], lect_q[k] = roi_table("table2-lectures-roi", between(x), paper_t2["lectures"])
    print(f"\n{k}; mean alignment by ROI {np.round(x.mean(0), 2)}")
    print(lect_t[k].round(3).to_string())
    grades[k] = grade(lect_t[k], lect_q[k], LISTED)
    fine = A.test_between(x, total, A.generator("table2-lectures-roi"), 100000)[1]
    print("  FDR p with 100,000 shuffles:", dict(zip(P.ROIS, A.fdr(fine).round(4).tolist())))
full = [i for i, s in enumerate(STUDENTS) if s not in ("s103", "s112")]
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cat executed/meshulam-2021/.clean-run.json executed/meshulam-2021/result.json; grep -n "id: table2-knowledge-class" -A45 claims/meshulam-2021.yaml; grep -n "id: expert-exam-scores" -A40 claims/meshulam-2021.yaml; sed -n 1,140p claims/meshulam-2021.yaml; cat transcripts/meshulam-2021/verifier-1-report.md; git log --oneline -3; cat entries/meshulam-2021/entry.yaml
```

```
{
 "entry": "meshulam-2021",
 "hash": "f78351ef4b0600ed0b4d66615e4da1fc3b626d4e7dfc92ed464452b71b333fdc",
 "finished": 1798749581,
 "results": [
  {
   "notebook": "reproduce_meshulam_2021.ipynb",
   "ok": true,
   "seconds": 2224,
   "sha256": "dbd6e2b07e8b3c74004bdde74521e1df98e1122183b6795dc8c8dcb7ddbfb272"
  }
 ]
}
{
 "entry": "meshulam-2021",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_meshulam_2021.ipynb",
   "ok": true,
[... 350 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/show.py 1 3 4 5 7 8 16 | cut -c1-600 | head -400; grep -n "^def \|^class " entries/meshulam-2021/preproc.py; grep -n "verifications\|findings" -A45 schemas/attempt*.json | sed -n 1,220p | cut -c1-220
```

```
######## [1] None
import io, json, time, warnings, zlib
from concurrent.futures import ThreadPoolExecutor
import matplotlib.pyplot as plt
import nibabel as nib
import numpy as np
import pandas as pd
import alignment as A
import preproc as P
warnings.filterwarnings("ignore", message="Mean of empty slice")
pd.set_option("display.width", 200); pd.set_option("display.max_columns", 30); pd.set_option("display.max_rows", 200)
START = time.time()
files = P.list_files()                      # OpenNeuro ds003233, snapshot 1.2.1
print(f"{P.DATASET} {P.VERSION}: {len(files)} files, {files['size'].sum() / 1e9:.1f} GB")
for name in ["README", "participants.tsv", "sourcedata/exam_scores.tsv", "sourcedata/exam_timing.tsv"]:
    print(f"  {name:28s} id {files.id[name]}")
older = P.list_files("1.2.0")               # the version the paper cites
changed = [f for f in files.index if f not in older.index or older.id[f] != files.id[f]]
print("files that differ from version 1.2.0, the one the paper cites:", changed)
print("images that differ:", sum(f.endswith(".nii.gz") for f in changed))
[... 469 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/show.py 71 85 | cut -c1-900
```

```
######## [71] ['claim:table2-knowledge-class']
for k in ("knowledge class (a)", "knowledge class (b)", "knowledge class (b), averaged through Fisher's z"):
    within_claim("table2-knowledge-class", k, "knowledge class", ["Angular gyrus", "ACC", "Hippocampus", "Posterior STG"])
---- out

knowledge class (a), affine
                    r  paper  within 10%      p  FDR p  FDR p, 5 seeds  students r > 0
Angular gyrus   0.120   0.17       False  0.041  0.082  0.058 to 0.082              11
ACC             0.180   0.21       False  0.002  0.008  0.008 to 0.020              16
Hippocampus     0.137   0.13        True  0.014  0.037  0.029 to 0.051              13
Posterior STG   0.249   0.23        True  0.001  0.008  0.008 to 0.008              16
Precuneus      -0.009   0.03       False  0.513  0.587  0.587 to 0.666               7
Amygdala       -0.046  -0.04       False  0.754  0.754  0.754 to 0.776               9
Early auditory  0.075   0.01       False  0.124  0.198  0.173 to 0.217              10
Early visual    0.059   0.05       False  0.170  0.226  0.226 to 0.253              10
  significant after correction: 3 of 4 listed ROIs; r within tolerance: 2 of 4; by the criterion: partially_reproduced (five seeds: not_reproduced, partially_reproduced)


knowledge class (a), with warp
                    r  paper  within 10%      p  FDR p  FDR p, 5 seeds  students r > 0
[... 259 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/show.py 38 97 | cut -c1-900; python3 $TMPDIR/show.py 80 | cut -c1-1200| head -150
```

```
######## [38] ['claim:table2-lectures-amygdala']
j = P.ROIS.index("Amygdala")
for k, x in lecture.items():
    q = np.array([A.fdr(p) for p in five_seeds("table2-lectures-amygdala", between(x))[2]])[:, j]
    fine = A.fdr(A.test_between(x, total, A.generator("table2-lectures-amygdala"), 100000)[1])[j]
    print(f"{k}: r = {lect_t[k].r.iloc[j]:.2f} (paper 0.29), FDR p = {q[0]:.3f}, over five seeds {q.min():.3f} to {q.max():.3f}, with 100,000 shuffles {fine:.4f}; under the seed of table2-lectures-roi {lect_t[k]['FDR p'].iloc[j]:.3f}")
---- out
first 12 s cut: r = -0.03 (paper 0.29), FDR p = 0.552, over five seeds 0.552 to 0.591, with 100,000 shuffles 0.5524; under the seed of table2-lectures-roi 0.558

(b) of M3, 12 s cut after the z-score: r = -0.04 (paper 0.29), FDR p = 0.575, over five seeds 0.569 to 0.603, with 100,000 shuffles 0.5690; under the seed of table2-lectures-roi 0.576

first 8 s cut: r = 0.06 (paper 0.29), FDR p = 0.430, over five seeds 0.410 to 0.432, with 100,000 shuffles 0.4035; under the seed of table2-lectures-roi 0.427

as deposited: r = 0.43 (paper 0.29), FDR p = 0.054, over five seeds 0.048 to 0.062, with 100,000 shuffles 0.0499; under the seed of table2-lectures-roi 0.037

12 s cut, bins averaged without Fisher's z: r = -0.04 (paper 0.29), FDR p = 0.560, over five seeds 0.559 to 0.595, with 100,000 shuffles 0.5574; under the seed of table2-lectures-roi 0.560

12 s cut, with warp: r = 0.05 (paper 0.29), FDR p = 0.433, over five seeds 0.431 to 0.466, with 100,000 shuffles 0.4239; under the seed of table2-lectures-roi 0.429


[... 169 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; python3 $TMPDIR/show.py 59 65 109 50 | cut -c1-500 | head -330; tail -c 6000 transcripts/meshulam-2021/author-revise-1.md; grep -n "def run\|fresh\|stamp\|hash" tools/entry.py | head -40
```

```
<persisted-output>
Output too large (30.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c9ac0767-fdec-4f75-b241-c4026e78324b/tool-results/b192pdnpr.txt

Preview (first 2KB):
Thu Dec 31 21:13:52 UTC 2026

######## [59] ['claim:supptable2-exam-length-control']
lengths = np.stack([length[s] for s in EXAM_STUDENTS])
paper_s2 = [.71, .88, .49, .51, .71, .42, .76, .56]                               # Supplementary Table 2
for name, m in VARIANTS.items():
    x, y = (A.residual_over_items(m[k], lengths) for k in ("same class", "same experts"))
    same = np.abs(x - A.residual_over_items(m["same class"], lengths - 10)).max()
    t, q = roi_table("supptable2-exam-length-control", lambda rng: A.test_direct(x, y, range(16), rng)[:2], paper_s2)
    t.insert(3, "r, no control", exam_direct[name].r)
    print(f"\n{name}; largest change with length less 10 s: {same:.0e}"); print(t.round(3).to_string())
    print(f"  mean r {t.r.mean():.3f} against {t['r, no control'].mean():.3f} without the control (paper {np.mean(paper_s2):.3f} against {np.mean(paper_t3['exam']):.3f}); "
          f"higher in {(t.r > t['r, no control']).sum()} of 8 ROIs")
    higher, sig = t.r.mean() > t["r, no control"].mean(), [bool((t.r > 0).all() and (x < .05).all()) for x in q]
    by = ["not_reproduced" if not (s and higher) else "reproduced" if t["within 10%"].all() else "partially_reproduced" for s in sig]
    print(f"  all eight significant: {sig[0]}; mean r higher than without the control: {higher}; r within tolerance: {t['within 10%'].sum()} of 8; by the criterion: {by[0]} (five seeds: {', '.join(sorted(set(by)))})")
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; sed -n 60,142p entries/meshulam-2021/preproc.py; cat > $TMPDIR/t.py <<'E'
import sys,json,time,re
sys.path.insert(0,'entries/meshulam-2021')
import preproc as P
from concurrent.futures import ThreadPoolExecutor
f=P.list_files()
js=[x for x in f.index if x.endswith('.json')]
print(len(js), js[:3], [x for x in js if '/' not in x], [x for x in f.index if '/' not in x])
t=time.time()
with ThreadPoolExecutor(16) as ex: side=dict(zip(js,ex.map(lambda x:json.loads(P.get(f.url[x])),js)))
print(time.time()-t)
b=[x for x in js if '_bold' in x]; t1=[x for x in js if 'T1w' in x]
print(len(b),len(t1), sum('SliceTiming' in side[x] for x in t1), {len(side[x].get('SliceTiming',[])) for x in t1})
import collections
print(collections.Counter(k for x in b for k in side[x]))
txt=lambda d: json.dumps(d).lower()
for w in ('12 s','12s','twelve','trim','filler','clip','omit','discard','delay','first','start','onset','NumberOfVolumesDiscarded'): print(w, sum(w.lower() in txt(side[x]) for x in b))
print(json.dumps(side[b[0]])[:1500])
print(P.get(f.url['README']).decode()[:6000]); print(P.get(f.url['CHANGES']).decode())
print(P.CODE)
E
python3 -c "import sys;print(sys.version)"; ls executed/meshulam-2021/.venv/bin | head; executed/meshulam-2021/.venv/bin/python $TMPDIR/t.py
```

```
Thu Dec 31 21:14:20 UTC 2026
    "cortical_atlas": "atlas-HOCPA_res-2_probseg.nii.gz?versionId=N2Ltp9Y7QF4aqnC9dYAOtE7GSc4M1AJV",
}
TR = 2.0
CUT = 6                                         # TRs, the first 12 s of a video (Methods, Participants and stimuli)
VIDEO = [(0, CUT), (1, CUT), (0, 0), (0, 4)]    # versions of the video runs: (0 affine or 1 warp, TRs dropped at the start)
SOURCE_DATA = ("https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-021-22202-3/MediaObjects/"
               "41467_2021_22202_MOESM4_ESM.xlsx", "6e9965ab69758b6b2b61e3a761fd8d3d")      # the paper's Source Data, MD5
ROI_FILES = {"Angular gyrus": "Angular_G", "ACC": "Cingulate-ant", "Hippocampus": "Hippocampus",
             "Posterior STG": "STG-post", "Precuneus": "Precuneous_C", "Amygdala": "Amygdala",
             "Early auditory": "Heschls_G", "Early visual": "Intracalcarine_C"}      # M2; order of the paper's Table 2
ROIS = list(ROI_FILES)
VIDEOS = [(1, 5), (2, 3), (3, 4), (4, 4), (5, 5)]           # week, number of lecture segments (README; 21 in all)
SEGMENTS = [f"wk{w}_vid{v}" for w, n in VIDEOS for v in range(1, n + 1)]
RECAPS = [f"wk6_wk{w}recap" for w in range(1, 6)]
EXAM = "wk6_placement"
EXAM_SHIFT = -10                                # TRs added to the students' question times (an assumption: the notebook's
                                                # cells finding-exam-timing-offset and -shift give its basis)


[... 150 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t2.py <<'E'
import sys,json,re
sys.path.insert(0,'entries/meshulam-2021')
import preproc as P
nb=json.loads(P.get(P.CODE+'ROI_alignment_during_exam.ipynb'))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source']); 
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[]))
        if '446' in t or '642' in t: print(i,s[:1500],'\n---',t[:1500])
E
executed/meshulam-2021/.venv/bin/python $TMPDIR/t2.py
grep -n "Fisher" entries/meshulam-2021/*.py; python3 $TMPDIR/show.py 53 100 103 77 109| grep -v "^ .*regions" | cut -c1-260 | head -230
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/t2.py", line 4, in <module>
    nb=json.loads(P.get(P.CODE+'ROI_alignment_during_exam.ipynb'))
                  ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "entries/meshulam-2021/preproc.py", line 84, in get
    with urllib.request.urlopen(url, timeout=120) as r:
         ~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/urllib/request.py", line 189, in urlopen
    return opener.open(url, data, timeout)
           ~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/urllib/request.py", line 495, in open
    response = meth(req, response)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/urllib/request.py", line 604, in http_response
    response = self.parent.error(
        'http', request, response, code, msg, hdrs)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/urllib/request.py", line 533, in error
    return self._call_chain(*args)
           ~~~~~~~~~~~~~~~~^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/urllib/request.py", line 466, in _call_chain
    result = func(*args)
[... 237 more lines not kept]
```

**Agent calls Bash**

```bash
timeout 50 curl -s "https://api.github.com/repos/me-sh/think_like_an_expert_paper/git/trees/318c793?recursive=1" | grep '"path"' | grep -v masks/ | head -40; grep -n "ipynb" entries/meshulam-2021/*.py claims/meshulam-2021.yaml | head -20
```

**Agent calls Bash**

```bash
sed -n 225,300p entries/meshulam-2021/alignment.py; cat tools/entry.py | grep -n "add_argument\|def " | head -60; ls executed/meshulam-2021/.venv/bin | grep -i "jup\|ruff"; nproc; free -g | head -2
```

Result: the fetched text is not kept.

```
sab += (a[i, j] - ma) * (b[i, j] - mb)
                saa += (a[i, j] - ma) ** 2
                sbb += (b[i, j] - mb) ** 2
        out[i] = sab / np.sqrt(saa * sbb) if saa > 0 and sbb > 0 else np.nan


@nb.njit(nogil=True)
def knowledge_one(p, e, each_expert, keep, out):
    """One region. p: student, question, voxel; e: expert template (question, voxel); each_expert: expert, question,
    voxel, with keep (expert, question) marking answers rated 2 or more. out[k] is (student, question) for
    k = 0, to class, template the class averages' own matrix (reading a, the Methods);
        1, to class, template the mean of the other students' matrices (reading b, the code);
        2, to experts, both matrices against the expert template (the Methods);
        3, to experts, the student's matrix against the class template and the mean of the experts' matrices against
           the expert template (the code);
        4, as 1 with the other students' matrices averaged through Fisher's z. The code averages them as they are
           (np.mean, ROI_alignment_during_exam.ipynb), and so does 1; the Methods average through Fisher's z (M6)."""
    ns, nq, nv = p.shape
    total = np.zeros((nq, nv), np.float32)
    for s in range(ns):
[... 106 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i "s#P.CODE+'ROI#P.CODE+'notebooks/ROI#" $TMPDIR/t2.py; timeout 60 executed/meshulam-2021/.venv/bin/python $TMPDIR/t2.py | cut -c1-600
```

**Agent calls Bash**

```bash
grep -n "CODE" entries/meshulam-2021/preproc.py | head; python3 $TMPDIR/show.py 112 109 94 | cut -c1-330 | grep -v "regions (a)" | head -120; ls tests | grep -i -E "doc|prose|dash|entry" | head; date -u
```

```
27 # LOAD DATA
# epi_list: data for searchlight
# first half: train, second half: test (if SRM)
# first loc_split items in train/test: students, the rest-experts
global subject_groups, epi_list,loc_split
if ('questions' in test_vid_name): # no expert data for questions
    subject_groups = ['student']    
    all_epi_data = load_epi_data(['students'])
else:
    subject_groups = ['expert','student'] 
    all_epi_data = load_epi_data(['students','experts'])
epi_list = []
loc_split = len(all_epi_data['students']['test_data'])
if do_srm:
    epi_list += all_epi_data['students']['train_data']
    epi_list += all_epi_data['experts']['train_data']
epi_list += all_epi_data['students']['test_data']
epi_list += all_epi_data['experts']['test_data']

# print searchlight info
[... 205 more lines not kept]
```

```
54:CODE = ("https://raw.githubusercontent.com/me-sh/think_like_an_expert_paper/"
157:            hdr, d = read_nifti(CODE + "masks/" + name)

######## [112] ['claim:fig6b-same-question-intersection']
f = lambda k: SAMEQ["class", "moved"]["sig"][k] & SAMEQ["experts", "moved"]["sig"][k]
s = f(0)
print(f"{s.sum()} voxels in both maps of Figure 4d; clusters {A.clusters(light.volume(s, 0) > 0)[:8]}")
for reading in ("(a)", "(b)"):
    print(f"   regions {reading}:", hits(s, reading, MAIN3))
five(region_rule(f))
for k, v in INTER.items():
    print(f"   overlap with the intersection of fig6a {k}: {(s & v).sum()} of its {v.sum()} voxels")
for v in OTHER:
    d = lambda k: SAMEQ["class", v]["sig"][k] & SAMEQ["experts", v]["sig"][k]
show_maps({"same question, class and experts": np.where(s, 1.0, np.nan)}, "in both maps", 0, 1)
---- out
575 voxels in both maps of Figure 4d; clusters [132, 94, 73, 43, 41, 39, 34, 32]
   regions (b): {'anterior medial': 91, 'posterior medial': 95, 'superior temporal': 42}
   by the criterion: reproduced (five seeds: reproduced)
   overlap with the intersection of fig6a ('(a) 20 students', "(a) class averages' matrix"): 0 of its 0 voxels
[... 104 more lines not kept]
```

**Agent calls Bash**

```bash
cat >> $TMPDIR/t2.py <<'E'
print("=======")
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    if 'def print_sl_info' in s or 'out shape' in s: print(i,s[:9000])
for o in nb['cells'][27]['outputs']: print(''.join(o.get('text',[]))[-2500:])
E
timeout 60 executed/meshulam-2021/.venv/bin/python $TMPDIR/t2.py | sed '1,/=======/d' | grep -v "^$" | cut -c1-400 | head -230
```

```
14 # searchlight info printout
def print_sl_info(epi_list,sl_rad,nfeature,loc_split):
    print ('Searchlight cube edge size is {} -> {} voxels'.format(1 + 2 * sl_rad, (1 + 2 * sl_rad) ** 3))
    if do_srm:
        print ('Number of features in SRM: {}'.format(nfeature))
        print ('Number of TRs in training data: {}'.format(epi_list[0].shape[3]))
        print ('Number of TRs in test data: {}'.format(epi_list[int(len(epi_list) / 2)].shape[3]))
        print ('Number of subjects: {}'.format(int(len(epi_list) / 2)))
        print ('Number of student datasets: {}, expert datasets: {}.'.format(loc_split, len(epi_list) / 2 - loc_split))
    else:
        print ('Number of subjects: {}'.format(int(len(epi_list))))
        print ('Number of student datasets: {}, expert datasets: {}.'.format(loc_split, len(epi_list) - loc_split))
        print ('Number of TRs in first list item: {}'.format(epi_list[0].shape[3]))
    return
17 def func_roi_data(data_in_sl,roi_mask,roi_name,roi_hemi):
    """
    Get ROI from whole-brain data in data_in_sl
    """
    roi_mask=roi_mask>0 # binarize
    print('ROI {}-{}: {} voxels'.format(roi_name,roi_hemi,np.sum(roi_mask)))
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t3.py <<'E'
import sys,json,re
sys.path.insert(0,'entries/meshulam-2021')
import preproc as P
for n in ['preprocessing','plot_ROI_alignment_during_exam','.ipynb_checkpoints/ROI_alignment_during_exam-checkpoint','ROI_alignment_during_videos','ROI_alignment_during_exam']:
    nb=json.loads(P.get(P.CODE+'notebooks/'+n+'.ipynb'))
    al=[]
    for i,c in enumerate(nb['cells']):
        s=''.join(c['source']); t=''.join(''.join(o.get('text',[])) for o in c.get('outputs',[]))
        for l in (s+'\n'+t).split('\n'):
            if re.search(r'n_trunc|crop|trim|\bTRs?\b|shape: \(|placement',l): al.append((i,l.strip()[:170]))
    seen=set(); print('##',n)
    for i,l in al:
        k=re.sub(r'\(\d+, ','(',l)
        if k not in seen: seen.add(k); print(i,l)
E
timeout 60 executed/meshulam-2021/.venv/bin/python $TMPDIR/t3.py | head -130
```

```
## preprocessing
## plot_ROI_alignment_during_exam
14 def read_placement_logs(timing_path=timing_path,scores_path=scores_path):
14 # placement_by_q - grades
14 placement_by_q={}
14 placement_by_q['students']=scores_df[students_ind]
14 placement_by_q['experts']=scores_df[experts_ind]
14 placement_by_q['students']=placement_by_q['students'].drop(['s112'], axis=0) # no placement data
14 placement_by_q['experts']=placement_by_q['experts'].drop(['s201'], axis=0) # no placement data
14 return timing_df,placement_by_q
14 df_q_timestamps, placement_by_q = read_placement_logs()
15 y=np.squeeze(placement_by_q.iloc[individual_student].values)
## .ipynb_checkpoints/ROI_alignment_during_exam-checkpoint
13 def read_placement_logs(timing_path=timing_path,scores_path=scores_path):
13 # placement_by_q - grades
13 placement_by_q={}
13 placement_by_q['students']=scores_df[students_ind]
13 placement_by_q['experts']=scores_df[experts_ind]
13 placement_by_q['students']=placement_by_q['students'].drop(['s112'], axis=0) # no placement data
13 placement_by_q['experts']=placement_by_q['experts'].drop(['s201'], axis=0) # no placement data
[... 110 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -o ".\{200\}throughout the manuscript.\{80\}" paper/*.txt; python3 $TMPDIR/show.py 106 88 62| grep -E "criterion|survive|^\(|within tol|same class" | cut -c1-260; python3 - <<'E'
import yaml
t=open('attempts/meshulam-2021-01.yaml').read()
d=yaml.safe_load(t)
for w in (98,99,100,101,102): print(w, yaml.dump(d,sort_keys=False,width=w,allow_unicode=True)==t)
print(yaml.__version__, len(d['findings']))
import json
n=json.load(open('entries/meshulam-2021/reproduce_meshulam_2021.ipynb')); print(len(n['cells']), n['cells'][3].keys(), n['nbformat_minor'], open('entries/meshulam-2021/reproduce_meshulam_2021.ipynb').read()[:60].__repr__())
e=json.load(open('executed/meshulam-2021/reproduce_meshulam_2021.ipynb')); print(all(a['source']==b['source'] for a,b in zip(n['cells'],e['cells'])))
s=open('entries/meshulam-2021/reproduce_meshulam_2021.ipynb').read(); print(json.dumps(n,indent=1,ensure_ascii=False)+'\n'==s)
E
git status --short | head; sed -n 466,510p schemas/attempt.schema.json | head -5
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tr '\n' ' ' < paper/*.txt | grep -o ".\{260\}throughout the manu.\{60\}"; tr '\n' ' ' < paper/*.txt | grep -o ".\{200\}first 12.s.\{120\}"; python3 - <<'E'
import json
s=open('entries/meshulam-2021/reproduce_meshulam_2021.ipynb').read(); n=json.loads(s)
for a in (True,False):
  for k in (True,False):
    for e in ('','\n'): 
      if json.dumps(n,indent=1,ensure_ascii=a,sort_keys=k)+e==s: print(a,k,repr(e))
E
sed -n 1,12p entries/meshulam-2021/README.md | head -5; sed -n 488,506p tools/entry.py
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n -i "fisher" paper/*.txt | cut -c1-200; tr '\n' ' ' < paper/*.txt | grep -o -i ".\{160\}fisher.\{260\}" | head
cat > $TMPDIR/edit_nb.py <<'E'
import json
p='entries/meshulam-2021/reproduce_meshulam_2021.ipynb'
n=json.load(open(p)); C=n['cells']
def sub(i,old,new):
    s=''.join(C[i]['source']); assert s.count(old)==1,(i,s.count(old),old[:80])
    C[i]['source']=s.replace(old,new).splitlines(keepends=True)
# --- code
sub(10,'''print("run length in TRs: s102", n_trs("s102"), "and s213", n_trs("s213"), "(the authors' notebook ROI_alignment_during_exam.ipynb prints 446 and 642)")''',
'''print("run length in TRs, deposited: s102", n_trs("s102"), "and s213", n_trs("s213"))
import re
theirs = json.loads(P.get(P.CODE + "notebooks/ROI_alignment_during_exam.ipynb"))      # the authors' notebook, with its printed output
theirs = "".join("".join(o.get("text", [])) for c in theirs["cells"] for o in c.get("outputs", []))
print("printed by the authors' notebook for the first student (s102) and the first expert (s213), (group, TRs):",
      sorted(set(re.findall(r"(students|experts)-test_data\\nout shape: \\(\\d+, (\\d+)\\)", theirs))))
print("README on trimming:", [l for l in P.get(files.url["README"]).decode().split("\\n") if "trimmed" in l][0])''')
sub(17,'''print("README mentions 12 s:", "12 s" in readme or "12 seconds" in readme)''',
'''print("README mentions 12 s:", "12 s" in readme or "12 seconds" in readme)
import re
names = [f for f in files.index if f.endswith(".json")]
with ThreadPoolExecutor(8) as pool:
    texts = dict(zip(names, pool.map(lambda f: P.get(files.url[f]).decode(), names)))
video = [f for f in names if "_bold" in f and P.EXAM.split("_")[1] not in f]
words = re.compile(r"\\b12 ?s\\b|seconds|trim|filler|clip|omit|discard|remov|drop|onset|\\bstart", re.I)
print(f"JSON sidecars read: {len(names)}, {len(video)} of them of lecture and recap runs; fields of those:", sorted({k for f in video for k in json.loads(texts[f])}))
print("sidecars that mention 12 s, trimming, fillers, dropped volumes, an onset or a start:", [f for f in names if words.search(texts[f])])''')
sub(20,'''a, b = P.get(files.url["sourcedata/.txt"])''',
'''t1_side = [f for f in files.index if f.endswith("T1w.json")]
with ThreadPoolExecutor(8) as pool:
    entries = [len(json.loads(x).get("SliceTiming", [])) for x in pool.map(lambda f: P.get(files.url[f]), t1_side)]
print(f"T1w sidecars with a SliceTiming of 38 entries: {entries.count(38)} of {len(t1_side)}; without one: {entries.count(0)}")
a, b = P.get(files.url["sourcedata/.txt"])''')
sub(85,'''for k, m in MAPS.items():
    describe(k, m, SIX); five(fig2d_rule(m))
''','''elsewhere = ~np.any([REGION["(b)"][g] for g in SIX], 0)
for k, m in MAPS.items():
    describe(k, m, SIX); five(fig2d_rule(m))
    p0, ok = m["p"][0], np.isfinite(m["r"])
    print(f"   uncorrected p < 0.05: whole map {np.mean(p0[ok] < .05):.0%} ({(p0[ok] < .05).sum()} of {ok.sum()}), outside the six regions {np.mean(p0[ok & elsewhere] < .05):.0%}")
''')
sub(97,'''def overlap(m, base):''','''def overlap(m, base, against="the map without the control"):''')
sub(97,'''print(f"   against the map without the control: {(s & b).sum()} voxels in both, of {s.sum()} and {b.sum()} (Dice''',
'''print(f"   against {against}: {(s & b).sum()} voxels in both, of {s.sum()} and {b.sum()}, which is {(s & b).sum() / max(s.sum(), 1):.0%} of this map and {(s & b).sum() / max(b.sum(), 1):.0%} of the other (Dice''')
sub(100,'''overlap(m, SAMEQ["class", "moved"])''','''overlap(m, SAMEQ["class", "moved"], "the same-question map")''')
# --- text
sub(11,'''The output of the authors' notebook gives 446 TRs for the first student's preprocessed exam run''','''The output of the authors' notebook, read from their repository, gives 446 TRs for the first student's preprocessed exam run''')
sub(11,'''The images can say whether''','''The README says that filler clips were trimmed from the start and end of each task, and says nothing of the timing file. The images can say whether''')
sub(14,'''as nothing in the dataset states it.''','''as nothing in the dataset states it. This check covers one ROI, the ACC.''')
sub(16,'''says only that fillers were trimmed.''','''says only that fillers were trimmed, and no sidecar mentions a cut (all are searched below).''')
sub(19,'''respond within 4 TRs of the start of the runs, far above what random windows of the lectures give.''','''respond within 4 TRs of the start of the runs. In the lectures, and in the recaps for early visual cortex, the peak is far above what random windows of the runs give.
For early auditory cortex in the recaps it is only just above the largest random value (0.43 against 0.42, from five runs).''')
sub(33,'''With n - 1, which is not judged, the s.d. is 16.35 and outside the tolerance.''','''With n - 1, which is not judged, the s.d. is 16.35 and outside the tolerance, so the outcome rests on the amended criterion.''')
sub(39,'''with FDR p = 0.054, and 0.048 to 0.062 over the seeds.''','''with FDR p = 0.054, 0.048 to 0.062 over the seeds and 0.0499 with 100,000 shuffles, so it lies on the threshold and the finer null falls just on the other side of it.''')
sub(72,'''all four ROIs are significant after correction and within 10% of the paper's r (0.16, 0.20, 0.14, 0.23). The matrices are averaged as they are, as the authors' code does. Averaged through Fisher's z, all four are significant but the angular gyrus (0.152) falls just below the tolerance (0.153), which would be partially reproduced.''',
'''all four ROIs are significant after correction and within 10% of the paper's r: angular gyrus 0.155 (paper 0.17), ACC 0.196 (0.21), hippocampus 0.138 (0.13) and posterior STG 0.231 (0.23). This rests on a choice: the matrices are averaged as they are, as the authors' code does, while the Methods ask for Fisher's z. Averaged through Fisher's z, all four are significant but the angular gyrus (0.152) falls just below the tolerance (0.153), which would be partially reproduced. With the warp all four are significant and one is within tolerance, also partially reproduced.''')
sub(72,'''With each student's own shift all four are significant under reading (b) and three are within tolerance.''','''With each student's own shift all four are significant under reading (b) and three are within tolerance, again partially reproduced. So of the variants of reading (b) shown, only the main one reproduces the claim.''')
sub(86,'''Before correction, p is below 0.05 in 52% of the anterior medial, 62% of the posterior medial and 38% and 60% of the left and right angular searchlights, 29% of the temporal and 58% of the insular ones. The effect is where the paper has it but too weak to survive the correction.''',
'''Before correction, p is below 0.05 in 37% of the whole map. The share is higher in the anterior medial (52%), posterior medial (62%), right angular (60%) and insular (58%) searchlights, about the same in the left angular ones (38%) and lower in the temporal ones (29%). So before correction the positive correlation is widespread, and only some of the paper's regions stand out from the rest of the map.''')
sub(95,'''That would be partially reproduced.''','''That would be partially reproduced, so the outcome needs the shift of exactly 10 TRs.''')
sub(98,'''The maps are smaller for alignment-to-class (3161 of 7006 voxels) and share about 60% of their voxels with the originals (Dice 0.60 and 0.63).''',
'''For alignment-to-class the map is smaller, with 3161 voxels against 7006 without the control: 3032 of the 3161 (96%) lie in the original map and cover 43% of it (Dice 0.60). For alignment-to-experts, 832 of its 1376 voxels (60%) lie in the original map and cover 65% of its 1282 (Dice 0.63).''')
sub(98,'''the alignment-to-experts map has none, as without the control.''','''the alignment-to-experts map has none, as without the control, which would be partially reproduced.''')
sub(107,'''by each student's own shift none survives. The comparison''','''by each student's own shift none survives, which would be reproduced, so the outcome needs the shift of exactly 10 TRs. The comparison''')
sub(113,'''as the alignment-to-experts map is then empty.''','''as the alignment-to-experts map is then empty, which would be not reproduced.''')
sub(114,'''an assumption that all exam claims rest on. It fits the authors' published values.''','''an assumption that fits the authors' published values. The outcomes marked "(assumption)" for the exam rest on it. The three claims on scores and answer length do not use the shift, and fig3cd-class-expert-searchlight, supptable2-exam-length-control, same-question-class-visual and fig6a-class-intersection have the same outcome with the times as deposited.''')
sub(114,'''All 1000 shuffles of a map are shared by its voxels.''','''All 1000 shuffles of a map are shared by its voxels.
The outcome of table2-knowledge-class also rests on averaging the other students' matrices without Fisher's z, as the authors' code does and against the Methods. With Fisher's z it would be partially reproduced.
Four map outcomes need the shift of exactly 10 TRs and change with 9 TRs or with each student's own shift: fig4d-same-question-searchlight, suppfig2ab-same-question-length-control, fig6b-same-question-intersection and suppfig3-knowledge-experts-searchlight-null.''')
sub(114,'''and a reader changed it after a question from this attempt; with n - 1 the claim would be partially reproduced.''','''and a reader changed it after a question from this attempt. With n - 1 the s.d. is 16.35 and outside the tolerance, so the outcome depends on the change.''')
sub(114,'''Used as given, the times turn the exam correlations negative or make them vanish.''','''Used as given, the times turn most exam correlations negative or make them vanish.''')
sub(114,'''Neither the README nor the sidecars say so.''','''Neither the README nor any of the JSON sidecars says so.''')
sub(114,'''The T1w sidecars carry the slice times of the functional images.''','''Of the 123 T1w sidecars, 113 carry slice times, which belong to a functional image.''')
new={"cell_type":"code","execution_count":None,"id":"run-time","metadata":{"tags":["run-time"]},"outputs":[],"source":['print(f"time from the first cell to here: {(time.time() - START) / 60:.0f} min")']}
C.insert(114,new)
json.dump(n,open(p,'w'),indent=1,ensure_ascii=False)
E
python3 $TMPDIR/edit_nb.py && git diff --stat
# standalone test of the changed file-reading cells
cat > $TMPDIR/cells.py <<'E'
import sys,json,time
sys.path.insert(0,'entries/meshulam-2021')
import matplotlib; matplotlib.use('Agg')
n=json.load(open('entries/meshulam-2021/reproduce_meshulam_2021.ipynb'))
src=lambda i:''.join(n['cells'][i]['source'])
g={}
exec(src(1),g); exec(src(3).replace('space = P.Space()',''),g)
for i in (10,20):
    t=time.time(); exec(src(i),g); print('##',i,time.time()-t)
s=src(17); a=s.index('readme ='); b=s.index('rng =')
exec(s[a:b],g); print(len(g['video']))
import ast
for c in n['cells']:
    if c['cell_type']=='code': ast.parse(''.join(c['source']))
E
timeout 170 executed/meshulam-2021/.venv/bin/python $TMPDIR/cells.py
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/edit_readme.py <<'E'
p='entries/meshulam-2021/README.md'; s=open(p).read()
def sub(a,b):
    global s; assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
sub("| Knowledge structure alignment-to-class goes with question score in four ROIs | Reproduced |","| Knowledge structure alignment-to-class goes with question score in four ROIs | Reproduced (depends on an averaging choice, below) |")
sub("| Knowledge structure alignment-to-experts goes with score in no ROI | Not reproduced |","| Knowledge structure alignment-to-experts goes with score in no ROI | Not reproduced (test as the Methods write it, below) |")
sub("| No voxel links knowledge structure alignment-to-experts with score | Not reproduced |","| No voxel links knowledge structure alignment-to-experts with score | Not reproduced (test as the Methods write it, below) |")
sub("With the times as deposited most exam correlations are absent or negative. The notebook shows both.","""With the times as deposited most exam correlations are absent or negative. The notebook shows both. The same-question maps, their overlap and the knowledge structure map for the experts need the shift of 10 TRs: with 9 TRs their outcomes change.

Two outcomes concern the method as the paper's Methods write it. By that test, knowledge structure alignment-to-experts correlates with score in four ROIs and in part of the cortex, where the paper reports nothing. The paper's code makes a different comparison, and with it no ROI does, and no voxel with the paper's 1000 shuffles.

The knowledge structure result for the class in four ROIs holds when the other students' matrices are averaged without Fisher's z, as the paper's code does. The Methods ask for Fisher's z, and with it the angular gyrus falls just outside the tolerance (0.152 against a bound of 0.153), which would be partially reproduced.

The s.d. of the experts' scores is judged with n in the denominator. The claims file first asked for n - 1, and a reader changed it after a question from this attempt (`questions/meshulam-2021.yaml`). With n - 1 the s.d. is 16.35, outside the tolerance of the paper's 14.2.""")
sub("Used as given, the times turn the exam correlations negative or make them vanish.","Used as given, the times turn most exam correlations negative or make them vanish.")
sub("Neither the README nor the sidecars say so.","Neither the README nor any of the JSON sidecars says so.")
sub("The T1w sidecars carry the slice times of the functional images.","Of the 123 T1w sidecars, 113 carry slice times, which belong to a functional image.")
open(p,'w').write(s)
E
python3 $TMPDIR/edit_readme.py
cat > $TMPDIR/syn.py <<'E'
import json,re,numpy as np
n=json.load(open('entries/meshulam-2021/reproduce_meshulam_2021.ipynb'))
s=''.join(n['cells'][97]['source']); a=s.index('def overlap'); b=s.index('def control_rule')
exec(s[a:b])
r=np.random.default_rng(0).normal(size=100); r[:3]=np.nan
m={"r":r,"sig":[np.arange(100)<30]}; o={"r":r+1,"sig":[(np.arange(100)>=10)&(np.arange(100)<70)]}
overlap(m,o); overlap(m,o,"the same-question map"); overlap({"r":r,"sig":[np.zeros(100,bool)]},o)
s=''.join(n['cells'][85]['source']); a=s.index('elsewhere ='); b=s.index('    print("   uncorrected p < 0.05: " +')
SIX=['x','y']; REGION={"(b)":{'x':np.arange(100)<20,'y':np.arange(100)>80}}
p=np.where(np.isfinite(r),np.linspace(0,.2,100),np.nan); MAPS={'k':{'r':r,'p':[p]}}
describe=lambda *a:0; five=lambda *a:0; fig2d_rule=lambda m:0
exec(s[a:b])
E
timeout 60 executed/meshulam-2021/.venv/bin/python $TMPDIR/syn.py; timeout 60 python3 tools/entry.py check entries/meshulam-2021; date -u
```

```
against the map without the control: 20 voxels in both, of 30 and 60, which is 67% of this map and 33% of the other (Dice 0.44); spatial r of the r maps 1.00
   against the same-question map: 20 voxels in both, of 30 and 60, which is 67% of this map and 33% of the other (Dice 0.44); spatial r of the r maps 1.00
   against the map without the control: 0 voxels in both, of 0 and 60, which is 0% of this map and 0% of the other (Dice 0.00); spatial r of the r maps 1.00
   uncorrected p < 0.05: whole map 23% (22 of 97), outside the six regions 8%
0 error(s)
Thu Dec 31 21:17:22 UTC 2026
```

**Agent calls Bash**

```bash
python3 tools/entry.py all entries/meshulam-2021 2>&1 | tail -30; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/rec.py <<'E'
import yaml
p='attempts/meshulam-2021-01.yaml'
d=yaml.safe_load(open(p)); O={o['claim']:o for o in d['outcomes']}; F=d['findings']
def sub(o,k,a,b):
    assert o[k].count(a)==1,(o.get('claim'),o[k].count(a),a); o[k]=o[k].replace(a,b)
N=lambda c,a,b: sub(O[c],'notes',a,b)
N('table2-lectures-amygdala','with FDR p = 0.054, and 0.048 to 0.062 over the seeds.','with FDR p = 0.054, 0.048 to 0.062 over the seeds and 0.0499 with 100,000 shuffles, just on the other side of the threshold.')
N('fig2d-lectures-searchlight',"Before correction, p is below 0.05 in 52% of the anterior medial, 62% of the posterior medial and 38% and 60% of the left and right angular searchlights, 29% of the temporal and 58% of the insular ones. The effect is where the paper has it but too weak to survive the correction.",
"Before correction, p is below 0.05 in 37% of the whole map. The share is higher in the anterior medial (52%), posterior medial (62%), right angular (60%) and insular (58%) searchlights, about the same in the left angular ones (38%) and lower in the temporal ones (29%). So before correction the positive correlation is widespread, and only some of the paper's regions stand out.")
N('suppfig2ab-same-question-length-control',"The maps are smaller for alignment-to-class (3161 of 7006 voxels) and share about 60% of their voxels with the originals (Dice 0.60 and 0.63).",
"For alignment-to-class 3161 voxels survive, against 7006 without the control; 3032 of the 3161 (96%) lie in the original map and cover 43% of it (Dice 0.60). For alignment-to-experts, 832 of 1376 (60%) lie in the original map and cover 65% of its 1282 (Dice 0.63).")
N('suppfig2ab-same-question-length-control','has none, as without the control.','has none, as without the control, which would be partially reproduced.')
N('table2-knowledge-class',"within 10% of the paper's r (0.16, 0.20, 0.14, 0.23). The matrices are averaged as they are, as the authors' code does.",
"within 10% of the paper's r: angular gyrus 0.155 (paper 0.17), ACC 0.196 (0.21), hippocampus 0.138 (0.13), posterior STG 0.231 (0.23). This rests on averaging the matrices as they are, as the authors' code does.")
N('table2-knowledge-class','which would be partially reproduced. With the matrix','which would be partially reproduced. With the warp all four are significant and one is within tolerance, also partially reproduced. With the matrix')
N('table2-knowledge-class','under reading (b) and three are within tolerance.','under reading (b) and three are within tolerance, again partially reproduced. Of the variants of reading (b) shown, only the main one reproduces the claim.')
N('suppfig3-knowledge-experts-searchlight-null',"own shift none survives. The comparison","own shift none survives, which would be reproduced. The comparison")
N('fig6b-same-question-intersection','map is then empty.','map is then empty, which would be not reproduced.')
O['table2-knowledge-class']['deviations'].append("Assumed that, in reading (b) of the class matrix, the other students' matrices are averaged without Fisher's z, as the paper's code does (np.mean, ROI_alignment_during_exam.ipynb); the criterion defines reading (b) \"as the code does\". The Methods, Alignment during lectures, say \"Throughout the manuscript, correlation values were transformed by Fisher’s z prior to averaging\" (M6). The choice decides the outcome. With Fisher's z the angular gyrus is 0.152 against a bound of 0.153, which would be partially reproduced.")
for c in ('table2-exam-nonsignificant-rois','fig5c-knowledge-class-searchlight','suppfig2c-knowledge-length-control','fig6a-class-intersection'):
    O[c]['deviations'].append("In reading (b) of the class matrix the other students' matrices are averaged without Fisher's z, as the paper's code does. The outcome is the same under reading (a), which averages no matrices.")
# findings
f=F[0]
sub(f,'statement',"The students' runs end 0 to 3 TRs after the last answer and the experts' 11 or 12 TRs after it, although the file starts both at TR 17.","The students' runs end 0 to 3 TRs after the last answer and the experts' 11 or 12 TRs after it, although the file starts both at TR 17 (cell finding-exam-timing-offset).")
sub(f,'statement',"where the deposited run has 436, and 642 for the expert s213, as deposited.","where the deposited run has 436, and 642 for the expert s213, as deposited (same cell).")
sub(f,'statement',"and in students only after the move.","and in students only after the move (cell finding-exam-timing-shift).")
sub(f,'statement',"at 10 TRs (r 0.89 to 0.98). Nothing in the files says so, and an analysis with the times as given finds most of the paper's exam correlations absent or reversed.",
"at 10 TRs (r 0.89 to 0.98, cell check-published-exam). The README says that filler clips were trimmed from the start and end of each task, but nothing in the files says that the students' times are off. An analysis with the times as given finds most of the paper's exam correlations absent or reversed (cells claim:table3-exam-roi, claim:table2-same-question-class, claim:table2-same-question-experts and claim:table2-knowledge-class).")
sub(F[2],'statement',"and does not mention the 12 s.","and does not mention the 12 s, and none of the 689 JSON sidecars does.")
sub(F[4],'statement',"The sidecar of the T1 image checked (s102, session wk2) carries a SliceTiming of 38 entries, which are those of the functional images and have no meaning for a 3D T1 image.",
"Of the 123 sidecars of T1 images, 113 carry a SliceTiming of 38 entries, the number of slices of the functional images. Slice times have no meaning for a 3D T1 image.")
assert 'All exam claims depend on it.' in F[7]['statement']
sub(F[7],'statement','All exam claims depend on it.',"The outcomes of the exam claims marked as assumed rest on it. The three claims on scores and answer length do not use it, and fig3cd-class-expert-searchlight, supptable2-exam-length-control, same-question-class-visual and fig6a-class-intersection have the same outcome with the times as deposited.")
i=[k for k,x in enumerate(F) if "averaged through Fisher's z throughout" in x['statement']]; assert len(i)==1
F[i[0]]['statement']+=" It still decides one outcome. Without Fisher's z the angular gyrus in table2-knowledge-class is 0.155 and within tolerance, and with it 0.152 and just outside. Question for the authors: were the students' matrices behind Table 2 averaged with or without Fisher's z?"
# round 1: sentences of the verifier that were left out
R1={r['claim']:r for r in d['verifications'][0]['results']}
for c in ('table3-exam-roi','supptable2-exam-length-control'):
    sub(R1[c],'reason','is not fully independent of the class-to-expert claims.','is not fully independent of the class-to-expert claims. The run-length and visual evidence are.')
sub(R1['table2-lectures-amygdala'],'reason','With 1000 shuffles the outcome depends on the seed.',"With 1000 shuffles the outcome depends on the seed. The bins-without-Fisher and warp variants are below 0.05.")
for c in ('table2-lectures-roi','fig2d-lectures-searchlight'):
    sub(R1[c],'reason','The substitute preprocessing was not compared with FSL on any run.','The substitute preprocessing is stated and reasonable, but it was not compared with FSL on any run.')
# round 2
SH="10-TR shift: reasonable, and better supported than in round 1. All five published ACC data sets correlate best at −10 (cell 13). That check covers one ROI only, and the pattern match still peaks at −9 (cell 12)."
TEN="Reproduced, but only at 10 TRs. At 9 TRs or own shifts the experts map is empty (cells 94, 97, 112)."
KN="Not reproduced for the test as the Methods write it (cells 74, 106)."
B6="(B6) Resolved in the notebook and record. Not in the README, which lists both nulls as \"Not reproduced\" without saying the code's test gives the paper's null."
NOSH="Rightly unmarked as assumed, because the outcome is the same with the times as deposited."
NC="No change."
V={
'fig1b-exam-gains':("Agree (cell 26).",NC),
'exam-response-length':("Agree (cell 29).",NC),
'expert-exam-scores':("Agree (cell 32). (B4) Partly resolved. The changed s.d. criterion is disclosed in the notebook and record, but not in the README or the claims file's checks. The latter is for the claims file's owner. (Item 8) \"with n - 1 the claim would be partially reproduced\": cell 32 shows only that the s.d. fails. The current criterion has no rule for a partial match, so this rests on the earlier criterion, which I was not given.",
 "The README now states the change. The summary now says only that the s.d. with n - 1 is outside the tolerance and that the outcome depends on the change. The outcome under the earlier criterion stays in this record and in questions/meshulam-2021.yaml. The claims file is not the author's to edit, so its checks are left as they are."),
'fig2b-alignment-map':("Agree, not reproduced. Early auditory fails both readings in all five maps (cell 82).",NC),
'table2-lectures-roi':("Agree, partial, and seed-sensitive as marked. 4 of 7 ROIs hold with 100,000 shuffles (cell 35). The round-1 reason recorded drops that I judged the substitute preprocessing stated and reasonable.","The sentence was put back into the round-1 reason."),
'table2-lectures-amygdala':("Agree, reproduced. FDR p = 0.552 (cell 38). (Item 10) Cell 39 and the notes give 0.048 to 0.062 for the runs as deposited, but not the 100,000-shuffle value of 0.0499 (cell 38). That value falls just on the other side of the threshold. The round-1 reason recorded drops that the no-Fisher and warp variants were below 0.05.","The 0.0499 was added to the conclusion and the notes, and the sentence was put back into the round-1 reason."),
'table2-lectures-hippocampus-highest':("Agree, not reproduced under any cut (cell 41).",NC),
'fig2d-lectures-searchlight':("Agree, not reproduced under any cut (cell 85). (Item 1) \"The effect is where the paper has it but too weak to survive the correction\" is not supported. Cell 85 plots 18,218 of 49,391 searchlights at uncorrected p < 0.05, which is 37% of the whole map. Temporal cortex (29%) is below that share and the left angular gyrus (38%) is level with it. Only the medial, right angular and insular regions exceed it. The round-1 reason recorded drops that I judged the substitute preprocessing stated and reasonable.",
 "The sentence was removed. The cell now prints the share over the whole map and outside the six regions for every variant, and the conclusion and the notes compare the regions with it. The sentence on the preprocessing was put back into the round-1 reason."),
'supptable1-shorter-bins':("Agree, partial (cell 44).",NC),
'supptable1-temporal-isc':("Agree, partial (cell 47).",NC),
'suppfig1b-hippocampus-accumulation':("Agree with the change to not reproduced. The index is 17 or 21 with 12 s cut and 10 with 8 s cut (cell 50). Only the runs as deposited give 5. First 12 s: reasonable. It follows the Methods. The authors' data point to another cut, but 8 s also gives not reproduced.",NC),
'suppfig1a-prediction-index-map':("Agree, reproduced (cell 88).",NC),
'table3-recaps-roi':("Agree, partial (cell 53). (B7, recap clock) Resolved. r changes by at most 0.03.",NC),
'table3-exam-roi':("Agree, partial (cell 56). "+SH+" The round-1 reason recorded keeps \"not fully independent\" but drops my next sentence, that the run-length and visual evidence are independent.","The sentence was put back into the round-1 reason. The notebook now says that the check against the published values covers one ROI."),
'fig3cd-class-expert-searchlight':("Agree, reproduced (cell 91). "+NOSH,NC),
'supptable2-exam-length-control':("Agree, not reproduced (cell 59). "+NOSH+" The round-1 reason recorded keeps \"not fully independent\" but drops my next sentence, that the run-length and visual evidence are independent.","The sentence was put back into the round-1 reason."),
'table2-same-question-class':("Agree, partial (cell 62). "+SH,NC),
'same-question-class-visual':("Agree, not reproduced (cell 65). "+NOSH,NC),
'table2-same-question-experts':("Agree, partial (cell 68). "+SH,NC),
'table2-exam-nonsignificant-rois':("Agree, reproduced (cell 77). "+SH,"No change to the outcome. A deviation on the averaging without Fisher's z was added, as for table2-knowledge-class."),
'fig4d-same-question-searchlight':("Agree. "+TEN+" "+SH,"The conclusion, the summary and the README now say that the outcome needs the shift of 10 TRs."),
'suppfig2ab-same-question-length-control':("Agree. "+TEN+" (Item 2) \"share about 60% of their voxels with the originals (Dice 0.60 and 0.63)\": Dice is not a share. For alignment-to-class, 3032 of 3161 controlled voxels (96%) lie in the original map, and they cover 43% of it (cell 97). \"3161 of 7006 voxels\" is also wrong as worded, because only 3032 of the 3161 are among the 7006.","The cell now prints both shares, and the conclusion and the notes give them for both maps in place of the sentence."),
'table2-knowledge-class':("Agree conditionally. The outcome is \"reproduced\" only when the other students' matrices are averaged without Fisher's z. M6 and the Methods (\"throughout the manuscript\") ask for Fisher's z. With it, the angular gyrus is 0.152 against a bound of 0.153, so the result is partial (cell 71). I accept the outcome because the criterion defines reading (b) \"as the code does\". The choice decides the outcome, yet it is missing from the claim's deviations. It must be listed there. (Item 5) Cell 72 and the notes leave out the warp variant, which is partial with 1 of 4 r values in tolerance, and do not say that own shifts give a partial result. Of the reading (b) variants, only the main one reproduces the claim. (Item 9) \"within 10% of the paper's r (0.16, 0.20, 0.14, 0.23)\" reads as if these were the paper's values.",
 "The averaging is now listed as a deviation and an assumption, which meets the condition. The conclusion, the notes, the summary and the README say that it decides the outcome. The warp variant and the partial result with own shifts were added, and each r stands beside the paper's."),
'table2-knowledge-experts-null':("Agree. "+KN+" "+B6,"The README now says that both outcomes concern the test as the Methods write it, and that the code's comparison gives the paper's null."),
'suppfig3-knowledge-experts-searchlight-null':("Agree. "+KN+" The outcome also needs exactly 10 TRs. (B5, seeds) Resolved. 1592 to 1692 voxels survive with 10,000 shuffles under three seeds. "+B6,"The README now says so, as for table2-knowledge-experts-null. The conclusion and the summary now say that the outcome needs the shift of 10 TRs."),
'fig5c-knowledge-class-searchlight':("Agree, reproduced. It holds under every shift tried except the times as deposited (cell 100).","No change to the outcome. The printed comparison with the same-question map was labelled as one with the map without the control, which was corrected. A deviation on the averaging without Fisher's z was added."),
'suppfig2c-knowledge-length-control':("Agree, reproduced. It holds under every shift tried except the times as deposited (cell 103).","No change to the outcome. A deviation on the averaging without Fisher's z was added."),
'fig6a-class-intersection':("Agree, not reproduced. The lecture map is empty (cell 109). "+NOSH,"No change to the outcome. A deviation on the averaging without Fisher's z was added."),
'fig6b-same-question-intersection':("Agree. "+TEN+" "+SH,"The conclusion, the summary and the README now say that the outcome needs the shift of 10 TRs."),
}
assert set(V)==set(O) and len(d['verifications'])==1
res=[{'claim':o['claim'],'agrees':True,'outcome':o['outcome'],'reason':V[o['claim']][0],'response':V[o['claim']][1]} for o in d['outcomes']]
d['verifications'].append({'date':'2026-12-31','kind':'agent','by':d['verifications'][0]['by'],
 'reviewed':"The full executed notebook of the first revision with its conclusions and summary, the helper modules, the record, the README, the claims file and the paper. The verifier read the printed outputs and the helper code and did not re-run anything. Its report is transcripts/meshulam-2021/verifier-2-report.md. Cell numbers are 0-based positions in that notebook, items are those of its section 2 and B numbers those of round 1.",
 'results':res,
 'findings':[{'finding':1,'agrees':True,
  'reason':"critical is right. The students' times and signals are on different clocks, nothing in the files says so, and an analysis that takes them as given comes out wrong. The outputs show it: the best match at −9 TRs (median −9, range −12 to −7), 19 of 19 students closer to the experts at −10 than at 0, and the visual peak at +3 TRs in experts, and in students only after the move (cell 12). The finding should also name cell 10 (the TRs left after the last answer, the common start at TR 17, the run lengths; the authors' 446 and 642 appear there only as typed-in text), cell 13 (the Source Data fit, r 0.89 to 0.98) and cells 56, 62, 68 and 71 (the exam correlations absent or reversed with the times as given). The finding rightly calls exactly 10 TRs an inference. No image and not exam_timing.tsv differ between 1.2.0 and 1.2.1, so the problem is in both.",
  'response':"The finding now names these cells. The 446 and 642 are now read from the authors' notebook in their repository and not typed in."}]})
open(p,'w').write(yaml.dump(d,sort_keys=False,width=98,allow_unicode=True))
E
cp attempts/meshulam-2021-01.yaml $TMPDIR/record-before.yaml
python3 $TMPDIR/rec.py && git diff --stat && grep -n "—\|[Rr]ather" attempts/meshulam-2021-01.yaml entries/meshulam-2021/README.md; git diff attempts | grep "^-" | head -120
```

```
Installed kernelspec registry-meshulam-2021 in executed/meshulam-2021/.venv/share/jupyter/kernels/registry-meshulam-2021
0 error(s)
pass  reproduce_meshulam_2021.ipynb  (2793 s)
Thu Dec 31 22:04:20 UTC 2026
```

```
attempts/meshulam-2021-01.yaml                     | 401 +++++++++++++++++----
 entries/meshulam-2021/README.md                    |  20 +-
 .../meshulam-2021/reproduce_meshulam_2021.ipynb    |  82 +++--
 3 files changed, 407 insertions(+), 96 deletions(-)
--- a/attempts/meshulam-2021-01.yaml
-    r is 0.43 with FDR p = 0.054, and 0.048 to 0.062 over the seeds. With the first 8 s cut r is 0.06.
-    Question for the authors: from which point of each video do the analysed lecture and recap runs
-    start?'
-    with the warp. Before correction, p is below 0.05 in 52% of the anterior medial, 62% of the posterior
-    medial and 38% and 60% of the left and right angular searchlights, 29% of the temporal and 58% of
-    the insular ones. The effect is where the paper has it but too weak to survive the correction. Ten
-    thousand shuffles, which allow smaller p values, change nothing (smallest FDR p 0.080, and 0.060
-    with the first 8 s cut). No voxel under any of the five seeds. Question for the authors: from which
-    point of each video do the analysed lecture and recap runs start? Question for the authors: how
-    many students are in the lecture maps, and is the code of this map available?'
-    and posterior medial regions, and the r maps correlate at 0.97 with those without the control. The
-    maps are smaller for alignment-to-class (3161 of 7006 voxels) and share about 60% of their voxels
-    with the originals (Dice 0.60 and 0.63). In the anterior medial region the alignment-to-experts
-    map has 1 voxel in the ACC, 54 with the neighbouring regions. With predicted minus true, as the
-    paper writes it, no voxel survives and the r maps are reversed. With the times moved by 9 TRs, or
[... 52 more lines not kept]
```

**Agent**

The run passed in 47 minutes with no errors. Next: check that the outcomes and every number in the conclusions match the new outputs, and see whether a README edit would invalidate the run stamp.

**Agent calls Bash**

```bash
cat > $TMPDIR/ver.py <<'E'
import json,re,yaml
n=json.load(open('executed/meshulam-2021/reproduce_meshulam_2021.ipynb'))['cells']
rec={o['claim']:o for o in yaml.safe_load(open('attempts/meshulam-2021-01.yaml'))['outcomes']}
out=lambda c:''.join(''.join(o.get('text',[])) for o in c.get('outputs',[]))
allout='\n'.join(out(c) for c in n if c['cell_type']=='code')
allnum=[abs(float(x)) for x in re.findall(r'-?\d+\.?\d*(?:e-?\d+)?',allout)]
import bisect; allnum.sort()
def has(x,pool,tol):
    i=bisect.bisect_left(pool,x-tol); return i<len(pool) and pool[i]<=x+tol
cur=None
for i,c in enumerate(n):
    tags=c['metadata'].get('tags') or []
    for t in tags:
        if t.startswith('claim:'): cur=t[6:]; txt=out(c); pool=sorted(abs(float(x)) for x in re.findall(r'\d+\.?\d*(?:e-?\d+)?',txt))
    s=''.join(c['source'])
    if c['cell_type']=='markdown' and s.startswith('**Result'):
        res=re.match(r'\*\*Result: (.*?)\.\*\*',s)[1].replace(' ','_')
        by=re.findall(r'by the criterion: (\w+)',txt)
        print(i,cur,res, 'REC OK' if rec[cur]['outcome']==res else 'REC MISMATCH','| first by-criterion:',by[:1])
        miss=[]
        for x in re.findall(r'(?<![\w.])\d+(?:\.\d+)?(?:e-\d+)?%?',s):
            v=float(x.rstrip('%')); d=len(x.rstrip('%').split('.')[1]) if '.' in x and 'e' not in x else 0
            tol=.5001*10**-d
            if not has(v,pool,tol if d else .5): miss.append(x)
        if miss: print('    not in cell output:',miss)
E
python3 $TMPDIR/ver.py; sed -n 596,632p tools/entry.py; for f in 'show.py 85'; do python3 $TMPDIR/$f | grep -E "whole map|smallest"|cut -c1-200; done; python3 $TMPDIR/show.py 97 100 114| grep -E "against the|time from"; python3 $TMPDIR/show.py 17 10 20 | sed -n '/---- out/,/####/p' | cut -c1-400; python3 - <<'E'
import json
n=json.load(open('executed/meshulam-2021/reproduce_meshulam_2021.ipynb'))
print([i for i,c in enumerate(n['cells']) for o in c.get('outputs',[]) if o['output_type']=='error' or o.get('name')=='stderr'])
E
```

```
27 fig1b-exam-gains reproduced REC OK | first by-criterion: []
30 exam-response-length reproduced REC OK | first by-criterion: []
33 expert-exam-scores reproduced REC OK | first by-criterion: []
36 table2-lectures-roi partially_reproduced REC OK | first by-criterion: ['partially_reproduced']
39 table2-lectures-amygdala reproduced REC OK | first by-criterion: []
42 table2-lectures-hippocampus-highest not_reproduced REC OK | first by-criterion: []
    not in cell output: ['20', '13%', '12.5%']
45 supptable1-shorter-bins partially_reproduced REC OK | first by-criterion: []
48 supptable1-temporal-isc partially_reproduced REC OK | first by-criterion: ['partially_reproduced']
51 suppfig1b-hippocampus-accumulation not_reproduced REC OK | first by-criterion: []
54 table3-recaps-roi partially_reproduced REC OK | first by-criterion: ['partially_reproduced']
57 table3-exam-roi partially_reproduced REC OK | first by-criterion: ['partially_reproduced']
60 supptable2-exam-length-control not_reproduced REC OK | first by-criterion: ['not_reproduced']
63 table2-same-question-class partially_reproduced REC OK | first by-criterion: ['partially_reproduced']
66 same-question-class-visual not_reproduced REC OK | first by-criterion: []
69 table2-same-question-experts partially_reproduced REC OK | first by-criterion: ['partially_reproduced']
72 table2-knowledge-class reproduced REC OK | first by-criterion: ['partially_reproduced']
75 table2-knowledge-experts-null not_reproduced REC OK | first by-criterion: []
78 table2-exam-nonsignificant-rois reproduced REC OK | first by-criterion: []
83 fig2b-alignment-map not_reproduced REC OK | first by-criterion: []
[... 121 more lines not kept]
```

**Agent calls Bash**

```bash
ls tools/*.py tests | head -60; grep -n "validate\|check" README.md package.json .github/workflows/*.yml 2>/dev/null | grep -i "python\|run" | head -20; python3 $TMPDIR/show.py 115 | head -75 | tail -45
```

```
tools/agent_run.py
tools/author_notes.py
tools/authors.py
tools/backfill_summaries.py
tools/build_dryad_targets.py
tools/build_ebrains_targets.py
tools/build_figshare_targets.py
tools/build_openneuro_targets.py
tools/build_osf_targets.py
tools/build_physionet_targets.py
tools/build_reuse_targets.py
tools/build_site.py
tools/build_sparc_targets.py
tools/build_targets.py
tools/build_zenodo_targets.py
tools/changed_entries.py
tools/claims_check.py
tools/colab.py
tools/contributors.py
tools/conversion_issue.py
[... 103 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/takes about 40 minutes\./takes 40 to 50 minutes./' entries/meshulam-2021/README.md; sed -i 's/runtime_minutes: 38/runtime_minutes: 47/' entries/meshulam-2021/entry.yaml
python3 tools/entry.py check entries/meshulam-2021 & python3 tools/claims_check.py --help 2>&1 | head -5 & wait
grep -n "—\|[Rr]ather\b" attempts/meshulam-2021-01.yaml entries/meshulam-2021/{README.md,entry.yaml,reproduce_meshulam_2021.ipynb}
python3 - <<'E'
import yaml,os
a=yaml.safe_load(open(os.environ['TMPDIR']+'/record-before.yaml')); b=yaml.safe_load(open('attempts/meshulam-2021-01.yaml'))
print('outcomes/measured/flags unchanged:', all({k:v for k,v in x.items() if k not in('notes','deviations')}=={k:v for k,v in y.items() if k not in('notes','deviations')} for x,y in zip(a['outcomes'],b['outcomes'])))
print('findings order kept:', [x['kind'] for x in a['findings']]==[x['kind'] for x in b['findings']], len(b['findings']), '| rounds', len(b['verifications']), len(b['verifications'][1]['results']))
from collections import Counter; print(Counter(o['outcome'] for o in b['outcomes']))
E
git status --short | grep -v '^??'; git diff --stat -- claims questions; date -u
```

```
Check a claims file against the full text of its paper.

    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]

Validates the file against schemas/claims.schema.json, checks every quote word for word
0 error(s)
outcomes/measured/flags unchanged: True
findings order kept: True 23 | rounds 2 29
Counter({'reproduced': 13, 'not_reproduced': 9, 'partially_reproduced': 7})
 M attempts/meshulam-2021-01.yaml
 M entries/meshulam-2021/README.md
 M entries/meshulam-2021/entry.yaml
 M entries/meshulam-2021/reproduce_meshulam_2021.ipynb
Thu Dec 31 22:05:02 UTC 2026
```

**Agent**

The round 2 revision is finished. No outcome changed and I proposed no changes, so a third verification round isn't needed. The totals are still 13 reproduced, 7 partially reproduced and 9 not reproduced.

I re-ran the entry with `tools/entry.py all`; it passed in 2,793 s. The outcomes in the notebook and the record agree, the conclusions match the new outputs, and the entry check reports 0 errors.

**The one conditional agreement (`table2-knowledge-class`)**
- The verifier accepted "reproduced" only if the averaging choice was listed as a deviation. It now is.
- The conclusion, notes, summary and README all say that this choice decides the outcome. With Fisher's z, which the Methods ask for, the claim would be partially reproduced (0.152 against a bound of 0.153).

**Sentences corrected**
- **`fig2d-lectures-searchlight`:** I removed "The effect is where the paper has it". Before correction, 37% of the whole map is below p = 0.05, and only some of the paper's regions exceed that share.
- **`suppfig2ab-same-question-length-control`:** the real overlap shares (96% and 43% for the class map, 60% and 65% for the experts map) replace the misread Dice values.
- **Exam timing shift:** the text no longer says all exam claims depend on it. It names the claims that don't, and the four map outcomes that need exactly 10 TRs.
- **README:** it now explains the two "not reproduced" results that concern the test as the Methods write it, and the changed s.d. criterion.
- **Smaller points:** the verifier's remaining wording points are fixed. I also corrected a wrong label in the `fig5c-knowledge-class-searchlight` output.

**Outputs added**
- The authors' run lengths (446 and 642 TRs) are now read from their own notebook.
- All 689 JSON sidecars were searched, and none mentions the 12 s cut.
- All 123 T1 sidecars were checked, and 113 wrongly carry slice times.
- The notebook now prints its total run time.

**Record:** round 2 is entered for all 29 claims and for critical finding 1, which the verifier agreed with. The sentences missing from five of its round 1 reasons are restored.

**Not done**
- The verifier wanted the s.d. criterion change listed in the claims file's `checks`. That file isn't mine to edit, so its owner would need to add it.
- I added no reader question, because the verifier found no misreading of the paper.
- No run was compared with FSL, which can't be installed in the locked environment.
- After the run I corrected the stated runtime in `README.md` and `entry.yaml`. The notebook and helpers are unchanged, but the next `run` will execute again instead of reusing this copy.

## End of run

37 turns, 52 minutes, $2.87 at API prices, result: success.
