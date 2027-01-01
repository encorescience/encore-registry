# meshulam-2021 · recorder · run 53045912506

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "=== $f"; cat $f; done; python tools/readme_row.py meshulam-2021; ls transcripts/meshulam-2021 summaries | head -60; wc -c attempts/meshulam-2021-01.yaml claims/meshulam-2021.yaml transcripts/meshulam-2021/*.md
```

```
<persisted-output>
Output too large (38.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/88011485-ef2f-4885-aba7-be95143cabd5/tool-results/bvp5ufcit.txt

Preview (first 2KB):
=== docs/pilot-notes/abramson-2023-01.md
# abramson-2023, Abramson et al. 2023

Ten claims reproduced on the dataset, three partially and three not
reproduced; none is blocked. Seven outcomes rest on an assumption, the rule for
keeping cells, which the paper leaves open: all 12 combinations of its readings
were run, and where they differ the one whose counts are closest to the paper's
444 and 235 cells (acb) decides, as the claims file directs. Both verification
rounds agreed with all 16 outcomes and nothing was proposed after the second,
so there was no third round. It pins version 288013. The paper, Abramson,
Kraus, White, Hasselmo, Morris and Derdikman, "Flexible coding of time or
distance in hippocampal cells" (eLife 12:e83930), re-analyses CA1 recordings of
Kraus et al. (2013) from six rats running on a treadmill for a fixed time or a
fixed distance, and reports that distance cells are the majority in
fixed-distance sessions (67%) and time cells in fixed-time sessions (68%). The
claims were written from the version of record and the authors' code, without
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/meshulam-2021-01.yaml; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o):
    if isinstance(o,dict):
        if any(isinstance(v,str) and 'ds003233' in v for v in o.values()): print(json.dumps(o,indent=1)[:5000])
        for k,v in o.items():
            if 'ds003233' in k: print(k,json.dumps(v,indent=1)[:5000])
            w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)
E
```

**Agent calls Bash**

```bash
cat claims/meshulam-2021.yaml
```

```
<persisted-output>
Output too large (99.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/88011485-ef2f-4885-aba7-be95143cabd5/tool-results/bwjs99f5t.txt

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

```
<persisted-output>
Output too large (56.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/88011485-ef2f-4885-aba7-be95143cabd5/tool-results/bj1uh60mo.txt

Preview (first 2KB):
# Claims for Meshulam et al. (2021), "Neural alignment predicts learning outcomes in students taking
# an introduction to computer science course", Nature Communications. Data in OpenNeuro ds003233
# (the paper cites version 1.2.0).
#
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-31, protocol as stated in docs/protocol.md.
#
# Text read: the version of record as served by PubMed Central (PMC7997890, JATS flattened), main text
# and Methods; the Supplementary Information PDF (Supplementary Results, Figures 1 to 3, Tables 1 and 2,
# exam questions); the Reporting Summary; the Peer Review File (for method details only); the first rows
# of each sheet of the Source Data workbook. Quotes are from the main text. The supplement is a PDF
# outside the text file the quote checker reads, so a finding stated only there is marked `inferred`.
#
# Code read: github.com/me-sh/think_like_an_expert_paper at commit 318c793 (notebooks for the behaviour,
# the ROI analyses and their figures; py/similarity_searchlight.py; py/rough_match.fsf and the shell
# scripts for preprocessing; masks/). It does not hold the searchlight correlation of lecture alignment with
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
for f in transcripts/meshulam-2021/*-report.md; do echo "=== $f"; cat $f; done
```

```
<persisted-output>
Output too large (43.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/88011485-ef2f-4885-aba7-be95143cabd5/tool-results/b12nmflwa.txt

Preview (first 2KB):
=== transcripts/meshulam-2021/answer-report.md
There was one question. It is answered, and the claims file changed.

**`expert-exam-scores`: should the experts' s.d. use n in the denominator?** Yes. I changed the criterion only; the statement, source, quote and expected values already match the paper.

- **What was wrong:** the criterion used n - 1, borrowed from `behavior.ipynb`, which computes that s.d. for the students only. Neither the paper nor the code I read says how the expert s.d. was taken.
- **Why n:** question scores are means of two raters in steps of 0.5, so exam totals can only be multiples of 100/96. Among all sets of four such totals with the printed median (85.4) and range (69–100), none gives an s.d. of 14.2 with n - 1; the nearest are 14.1 and 14.5. Exactly one set gives 14.2 with n.
- **Assumption:** this takes the experts to have been scored in the same 0.5 steps as the students, and the answer says so.
- **Independence from the data:** the change rests on the paper's printed numbers, not on the dataset result cited in the question.
- **Now in the file:** the s.d. with n is judged, and n - 1 is reported as a variant. The students' s.d. in `fig1b-exam-gains` stays at n - 1, because the notebook's 17.06 matches the reported 17.1.

`tools/claims_check.py` against the paper's text finds 0 problems (29 claims, 26 quotes). I did not open the dataset or the attempt's notebooks, and nothing was committed.
=== transcripts/meshulam-2021/author-answers-report.md
There was one answered question. It changed one claim, `expert-exam-scores`, from partially reproduced to **reproduced**. The entry is locked, the full run passed in 2029 s, `check` gives 0 errors, and the handover package is rebuilt. Nothing is committed or pushed.


[... 4 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/88011485-ef2f-4885-aba7-be95143cabd5/tool-results/bvp5ufcit.txt"
}
```

```
1	=== docs/pilot-notes/abramson-2023-01.md
2	# abramson-2023, Abramson et al. 2023
3	
4	Ten claims reproduced on the dataset, three partially and three not
5	reproduced; none is blocked. Seven outcomes rest on an assumption, the rule for
6	keeping cells, which the paper leaves open: all 12 combinations of its readings
7	were run, and where they differ the one whose counts are closest to the paper's
8	444 and 235 cells (acb) decides, as the claims file directs. Both verification
9	rounds agreed with all 16 outcomes and nothing was proposed after the second,
10	so there was no third round. It pins version 288013. The paper, Abramson,
11	Kraus, White, Hasselmo, Morris and Derdikman, "Flexible coding of time or
12	distance in hippocampal cells" (eLife 12:e83930), re-analyses CA1 recordings of
13	Kraus et al. (2013) from six rats running on a treadmill for a fixed time or a
14	fixed distance, and reports that distance cells are the majority in
15	fixed-distance sessions (67%) and time cells in fixed-time sessions (68%). The
16	claims were written from the version of record and the authors' code, without
17	the figure images, so counts printed only in figures are not held to a value.
18	Every claim could be tested, but on 15 of the paper's 18 sessions, and rat
19	BK49's own dependence on session type could not. Cell type depends on session
20	type in every reading (chi-square 28.2, p = 1.1e-07 in the adopted one, against
[... 577 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/88011485-ef2f-4885-aba7-be95143cabd5/tool-results/b12nmflwa.txt"
}
```

```
1	=== transcripts/meshulam-2021/answer-report.md
2	There was one question. It is answered, and the claims file changed.
3	
4	**`expert-exam-scores`: should the experts' s.d. use n in the denominator?** Yes. I changed the criterion only; the statement, source, quote and expected values already match the paper.
5	
6	- **What was wrong:** the criterion used n - 1, borrowed from `behavior.ipynb`, which computes that s.d. for the students only. Neither the paper nor the code I read says how the expert s.d. was taken.
7	- **Why n:** question scores are means of two raters in steps of 0.5, so exam totals can only be multiples of 100/96. Among all sets of four such totals with the printed median (85.4) and range (69–100), none gives an s.d. of 14.2 with n - 1; the nearest are 14.1 and 14.5. Exactly one set gives 14.2 with n.
8	- **Assumption:** this takes the experts to have been scored in the same 0.5 steps as the students, and the answer says so.
9	- **Independence from the data:** the change rests on the paper's printed numbers, not on the dataset result cited in the question.
10	- **Now in the file:** the s.d. with n is judged, and n - 1 is reported as a variant. The students' s.d. in `fig1b-exam-gains` stays at n - 1, because the notebook's 17.06 matches the reported 17.1.
11	
12	`tools/claims_check.py` against the paper's text finds 0 problems (29 claims, 26 quotes). I did not open the dataset or the attempt's notebooks, and nothing was committed.
13	=== transcripts/meshulam-2021/author-answers-report.md
14	There was one answered question. It changed one claim, `expert-exam-scores`, from partially reproduced to **reproduced**. The entry is locked, the full run passed in 2029 s, `check` gives 0 errors, and the handover package is rebuilt. Nothing is committed or pushed.
15	
16	## The question and its answer
17	
18	**Should the s.d. of the experts' scores be taken with n in the denominator?** The reader said yes and amended the criterion only. The s.d. is now judged wit
[... 468 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/meshulam-2021-01.yaml"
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
[... 1445 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/meshulam-2021.yaml"
}
```

```
1	# Claims for Meshulam et al. (2021), "Neural alignment predicts learning outcomes in students taking
2	# an introduction to computer science course", Nature Communications. Data in OpenNeuro ds003233
3	# (the paper cites version 1.2.0).
4	#
5	# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
6	# 2026-12-31, protocol as stated in docs/protocol.md.
7	#
8	# Text read: the version of record as served by PubMed Central (PMC7997890, JATS flattened), main text
9	# and Methods; the Supplementary Information PDF (Supplementary Results, Figures 1 to 3, Tables 1 and 2,
10	# exam questions); the Reporting Summary; the Peer Review File (for method details only); the first rows
11	# of each sheet of the Source Data workbook. Quotes are from the main text. The supplement is a PDF
12	# outside the text file the quote checker reads, so a finding stated only there is marked `inferred`.
13	#
14	# Code read: github.com/me-sh/think_like_an_expert_paper at commit 318c793 (notebooks for the behaviour,
15	# the ROI analyses and their figures; py/similarity_searchlight.py; py/rough_match.fsf and the shell
16	# scripts for preprocessing; masks/). It does not hold the searchlight correlation of lecture alignment with
17	# exam score, the stable prediction index, the response-length regression, the intersection maps, or
18	# the step that trims fillers from the videos.
19	#
20	# What the reader had seen: no file of the dataset. The code's notebooks print their outputs, and the
[... 974 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o):
    if isinstance(o,dict):
        if any(isinstance(v,str) and 'ds003233' in v for v in o.values()): print(json.dumps(o,indent=1)[:5000])
        for k,v in o.items():
            if 'ds003233' in k: print(k,json.dumps(v,indent=1)[:5000])
            w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)
E
```

```
(Bash completed with no output)
```

**Agent**

The dataset lookup printed nothing, so I'll check how `targets/` names it, and look at a few existing summaries.

**Agent calls Bash**

```bash
grep -rln "ds003233\|003233" targets docs questions summaries README.md 2>/dev/null; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
print(type(d), list(d)[:8] if isinstance(d,dict) else d[0])
s=json.dumps(d); i=s.find('003233'); print(i, s[max(0,i-300):i+1500] if i>=0 else 'absent')
E
ls targets; head -c 1500 targets/dandisets.json; for f in abramson-2023-01 aksenov-2026-01 adams-2017-01; do echo; echo "== $f"; cat summaries/$f.md; done; cat summaries/README.md; git status --short
```

```
targets/openneuro.json
<class 'dict'> ['schema_version', 'generated', 'source', 'counts', 'targets']
-1 absent
contributors.yaml
crcns.json
dandisets.json
description_papers.yaml
dryad.json
ebrains.json
ebrains_choices.yaml
figshare.json
openneuro.json
osf.json
physionet.json
pilot.yaml
reuse.yaml
reuse_datasets.json
sparc.json
zenodo.json
{
[... 79 more lines not kept]
```

**Agent calls Bash**

```bash
cat questions/meshulam-2021.yaml; grep -rn -i "openneuro\|catalystneuro" docs/pilot-notes | grep -i "convert" | head; grep -n "^runtime\|runtime\|minutes\|memory" entries/meshulam-2021/entry.yaml
```

```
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
    The printed values contradict it. Answers were scored by "two independent raters ... on a scale
    of 0–3, and the mean was taken", and the "sum of all 16 questions" was "normalized to a standard
    0–100 scale". With the steps of 0.5 that behavior.ipynb prints for question scores, every total is
    a multiple of 100/96. Among all sets of four such totals with "median ... 85.4" and "range 69–100",
[... 16 more lines not kept]
```

**Agent**

The dataset has no entry in `targets/dandisets.json` because it is an OpenNeuro dataset, so the CatalystNeuro sentence doesn't apply. Writing both files now.

**Agent calls Bash**

```bash
cat > $TMPDIR/n.txt <<'E'
Thirteen claims reproduced on the dataset, seven partially and nine not reproduced; none is blocked. Thirteen outcomes rest on an assumption: twelve that the students' question times in the exam must be moved by 10 TRs, and `suppfig1b-hippocampus-accumulation` that the 12 s the Methods leave out are the first 12 s of the deposited runs. Two are marked seed sensitive, `table2-lectures-roi` and `suppfig3-knowledge-experts-searchlight-null`. The first verification round agreed with all 29 outcomes as they then stood (14, 7 and 8) and said that cutting the first 12 s of each video would turn `suppfig1b-hippocampus-accumulation` to not reproduced; the author made the cut the main result and changed that outcome. The second round agreed with all 29, with `table2-knowledge-class` on the condition that its averaging without Fisher's z be listed as a deviation, which was done, and nothing was proposed after it, so there was no third round. It pins version 1.2.1, where the paper cites 1.2.0; no image differs between the two. The paper, Meshulam et al., "Neural alignment predicts learning outcomes in students taking an introduction to computer science course" (Nature Communications, doi:10.1038/s41467-021-22202-3), scans 20 students with fMRI during lecture videos, recap videos and a final exam, and 5 experts during the recaps and the exam, and reports that students whose activity patterns are closer to the class average in lectures score higher in the exam, that alignment to the class and to the experts go together, and that answers with better aligned patterns or knowledge structure score higher, with effects shared across tasks in default mode regions. The claims were written from the version of record, the supplement and the authors' code (commit 318c793), whose notebooks print scores and correlations that the reader saw. Every claim could be tested, with preprocessing in Python in place of FSL and AFNI, which cannot be installed in the locked environment; no run was compared with FSL, and the first verifier held that this could explain part of the mismatches in r and the empty lecture map. In the lectures all seven listed ROIs correlate positively with exam score (0.32 to 0.62) but four are significant after correction, the hippocampus is fourth and not first, and no searchlight survives correction in any variant (smallest FDR p 0.088 in the main result), which also empties the intersection of Figure 6a. Alignment to the class and to the experts correlate in all eight ROIs in both the recaps and the exam, partial only because r is outside tolerance in six and three of them, and the maps cover 84% and 89% of the searchlights. For single exam questions three of four ROIs reproduce for alignment to the class, the hippocampus failing (0.07 against 0.16), and all three are significant for alignment to the experts. `table2-knowledge-class` reproduces only with the averaging of the authors' code: with Fisher's z, as the Methods ask, the angular gyrus is 0.152 against a bound of 0.153 and the claim would be partial. The two nulls for knowledge structure and experts are not reproduced for the test as the Methods write it, which gives four significant ROIs and 1160 searchlights, while the comparison in the authors' code gives no significant ROI, as the paper reports. `supptable2-exam-length-control` fails on a side statement, as the correlation holds in all eight ROIs but its mean is not higher (0.532 against 0.549). `fig4d-same-question-searchlight`, `suppfig2ab-same-question-length-control` and `fig6b-same-question-intersection` need the shift of exactly 10 TRs, since at 9 TRs, or with each student's own shift, the map for the experts is empty, and a region counts as shown with one surviving voxel, a lenient rule of the claims file. Round 1 also found the amygdala result at the threshold, too few shuffles for the Supplementary Figure 3 map and no maps at 9 TRs; in reply more shuffles, the maps and a check of the shift against the paper's Source Data were added. Round 2 found sentences the outputs did not support, among them that the lecture effect is where the paper has it, which were corrected. The author asked a reader one question, whether the s.d. of the experts' scores takes n in the denominator; the reader changed the criterion to n from the paper's printed values, which moved `expert-exam-scores` from partially reproduced to reproduced (14.16 against 14.2, where n - 1 gives 16.35), and the record says that the question was asked after both values had been seen. The notebook ran in 2139 s at first and 2793 s at the end. The motion fit reached its step limit in 614 of 139,759 volumes, which were kept.

The students' question times in `sourcedata/exam_timing.tsv` do not fit their deposited exam runs (critical, in 1.2.0 and 1.2.1): they count from a start about 10 TRs (20 s) before the first deposited volume, while the experts' times fit, and nothing in the files says so. The students' runs end 0 to 3 TRs after the last answer and the experts' 11 or 12, the authors' notebook prints 446 TRs for a run of s102 that has 436 in the dataset, all 19 students match the experts' patterns better at -10 TRs than at 0, and the visual response peaks 3 TRs after a question in students only after the move. That the shift is exactly 10 is inferred from one student's run length and from the Source Data, whose values for the ACC fit best at 10 TRs (r 0.89 to 0.98), while the match to the experts peaks at -9 (range -12 to -7). With the times as given most of the paper's exam correlations are absent or reversed. The other findings on the data are minor. The lecture and recap runs still hold the first 12 s of each video, which the paper leaves out, and neither the README nor any of the 689 JSON sidecars says so; dropping them changes the stable prediction index of the hippocampus from 5 to 17 and the amygdala's correlation with exam score from 0.43 to -0.03. The column `response_onset_TR` holds the start of the question and not of the answer, sub-s112 has no T1 image in session wk6, 113 of the 123 T1 sidecars carry the slice times of a functional image, `sourcedata/.txt` is a copy of the timing file, and the pretest scores, all zero in the paper, are not in the dataset. The paper's code departs from its Methods in the comparison of knowledge structure with the experts, which decides the paper's null, in using a nonlinear warp where the Methods say affine, and in averaging without Fisher's z, and its slice order differs from the sidecars. The repository lacks the code of the lecture searchlight, the prediction index, the control for answer length and the intersection maps. In the paper, the Results list the early visual ROI as significant for the same question where Table 2 marks it not significant, Table 2 marks the ACC in the lectures p < 0.01 where the notebook prints an FDR p of 0.020, the threshold of the prediction index is given as p < 0.01 but the figure's index of 5 fits p < 0.05, and the Source Data hold 6 bins for the fifth recap, where the deposited run less 12 s has room for 5, and fit a cut of 8 s best. The questions put to the paper's authors are whether 10 TRs were cut from the students' exam runs, from which point of each video the analysed runs start, whether voxels were z-scored before or after the fillers were removed, how many students and experts are in the maps and in the recap average, how answer length is measured, whether the score residual is true minus predicted, which knowledge structure comparison was intended, whether the students' matrices were averaged with Fisher's z, and whether the missing code can be shared.

The author's points on the protocol: it says to pin the version the paper cites (1.2.0) while the instructions said 1.2.1, which was pinned with the images shown to be identical; it does not say what to do when a deposited file is wrong but can be corrected, and the correction was treated as an assumption with the uncorrected result shown; `expert-exam-scores` had no rule for a partial match, and four of five values were called partial; it is unclear whether `assumed` applies when the outcome is the same without the assumption, and it was set only where the outcome depends on it; `supptable2-exam-length-control` fails on a side statement though its main point holds, and the criterion was applied as written; the one-voxel rule for map regions is lenient, and it was followed with the voxel counts reported; there is no format for the pinned id of files outside the dataset, and S3 object versions and a repository commit were used; and `questions/README.md` does not show the file's top-level layout, for which a `questions:` list was used.
E
python - <<'E'
import os,textwrap
t=open(os.environ['TMPDIR']+'/n.txt').read().strip().split('\n\n')
open('docs/pilot-notes/meshulam-2021-01.md','w').write('# meshulam-2021, Meshulam et al. 2021\n\n'+'\n\n'.join(textwrap.fill(p,79,break_long_words=False,break_on_hyphens=False) for p in t)+'\n')
s="""The paper's exam findings mostly held up in this data, but its central claim, that alignment with classmates' brain activity during lectures predicts exam scores, held only in part. The lecture correlation was significant in four of seven regions and absent from the corrected cortical map, possibly because substitute preprocessing software was used, so no overlap across all tasks appeared. Students more aligned to the class were also more aligned to experts, and answers with better aligned activity or class-like knowledge structure generally scored higher. Knowledge structure alignment to experts also tracked scores, against the reported null, because the paper's code runs a different test from its Methods. Most exam results require moving the students' deposited question times by 20 s."""
open('summaries/meshulam-2021-01.md','w').write(s+'\n')
print(len(s.split()))
E
grep -nE "—|–|\brather\b|\*\*" docs/pilot-notes/meshulam-2021-01.md summaries/meshulam-2021-01.md; wc -w docs/pilot-notes/meshulam-2021-01.md; git status --short docs summaries; cat docs/pilot-notes/meshulam-2021-01.md
```

```
121
1489 docs/pilot-notes/meshulam-2021-01.md
?? docs/pilot-notes/meshulam-2021-01.md
?? summaries/meshulam-2021-01.md
# meshulam-2021, Meshulam et al. 2021

Thirteen claims reproduced on the dataset, seven partially and nine not
reproduced; none is blocked. Thirteen outcomes rest on an assumption: twelve
that the students' question times in the exam must be moved by 10 TRs, and
`suppfig1b-hippocampus-accumulation` that the 12 s the Methods leave out are
the first 12 s of the deposited runs. Two are marked seed sensitive,
`table2-lectures-roi` and `suppfig3-knowledge-experts-searchlight-null`. The
first verification round agreed with all 29 outcomes as they then stood (14, 7
and 8) and said that cutting the first 12 s of each video would turn
`suppfig1b-hippocampus-accumulation` to not reproduced; the author made the cut
the main result and changed that outcome. The second round agreed with all 29,
with `table2-knowledge-class` on the condition that its averaging without
Fisher's z be listed as a deviation, which was done, and nothing was proposed
after it, so there was no third round. It pins version 1.2.1, where the paper
cites 1.2.0; no image differs between the two. The paper, Meshulam et al.,
[... 104 more lines not kept]
```

**Agent calls Bash**

```bash
cat > summaries/meshulam-2021-01.md <<'E'
The paper's exam findings mostly held up in this data, but its central claim, that alignment with classmates' brain activity during lectures predicts exam scores, held only in part. The lecture correlation was significant in four of seven regions and absent from the corrected cortical map, possibly because substitute preprocessing software was used, so no overlap across all tasks appeared. Students more aligned to the class were also more aligned to experts, and answers with better aligned activity or class-like knowledge structure generally scored higher. Knowledge structure alignment to experts also tracked scores, against the reported null, as the paper's code runs a different test from its Methods. Most exam results require moving the students' question times by 20 s.
E
wc -w summaries/meshulam-2021-01.md; git status --short docs summaries attempts claims entries
```

```
120 summaries/meshulam-2021-01.md
?? docs/pilot-notes/meshulam-2021-01.md
?? summaries/meshulam-2021-01.md
```

**Agent calls Bash**

```bash
sed -i 's/were also more aligned to experts/were more aligned to experts/; s/ generally scored higher/ mostly scored higher/; s/Knowledge structure alignment to experts also tracked/Knowledge structure alignment to experts tracked/' summaries/meshulam-2021-01.md; wc -w summaries/meshulam-2021-01.md; cat summaries/meshulam-2021-01.md
```

```
118 summaries/meshulam-2021-01.md
The paper's exam findings mostly held up in this data, but its central claim, that alignment with classmates' brain activity during lectures predicts exam scores, held only in part. The lecture correlation was significant in four of seven regions and absent from the corrected cortical map, possibly because substitute preprocessing software was used, so no overlap across all tasks appeared. Students more aligned to the class were more aligned to experts, and answers with better aligned activity or class-like knowledge structure mostly scored higher. Knowledge structure alignment to experts tracked scores, against the reported null, as the paper's code runs a different test from its Methods. Most exam results require moving the students' question times by 20 s.
```

**Agent**

# meshulam-2021, Meshulam et al. 2021

Thirteen claims reproduced on the dataset, seven partially and nine not reproduced; none is blocked. Thirteen outcomes rest on an assumption: twelve that the students' question times in the exam must be moved by 10 TRs, and `suppfig1b-hippocampus-accumulation` that the 12 s the Methods leave out are the first 12 s of the deposited runs. Two are marked seed sensitive, `table2-lectures-roi` and `suppfig3-knowledge-experts-searchlight-null`. The first verification round agreed with all 29 outcomes as they then stood (14, 7 and 8) and said that cutting the first 12 s of each video would turn `suppfig1b-hippocampus-accumulation` to not reproduced; the author made the cut the main result and changed that outcome. The second round agreed with all 29, with `table2-knowledge-class` on the condition that its averaging without Fisher's z be listed as a deviation, which was done, and nothing was proposed after it, so there was no third round. It pins version 1.2.1, where the paper cites 1.2.0; no image differs between the two. The paper, Meshulam et al., "Neural alignment predicts learning outcomes in students taking an introduction to computer science course" (Nature Communications, doi:10.1038/s41467-021-22202-3), scans 20 students with fMRI during lecture videos, recap videos and a final exam, and 5 experts during the recaps and the exam, and reports that students whose activity patterns are closer to the class average in lectures score higher in the exam, that alignment to the class and to the experts go together, and that answers with better aligned patterns or knowledge structure score higher, with effects shared across tasks in default mode regions. The claims were written from the version of record, the supplement and the authors' code (commit 318c793), whose notebooks print scores and correlations that the reader saw. Every claim could be tested, with preprocessing in Python in place of FSL and AFNI, which cannot be installed in the locked environment; no run was compared with FSL, and the first verifier held that this could explain part of the mismatches in r and the empty lecture map. In the lectures all seven listed ROIs correlate positively with exam score (0.32 to 0.62) but four are significant after correction, the hippocampus is fourth and not first, and no searchlight survives correction in any variant (smallest FDR p 0.088 in the main result), which also empties the intersection of Figure 6a. Alignment to the class and to the experts correlate in all eight ROIs in both the recaps and the exam, partial only because r is outside tolerance in six and three of them, and the maps cover 84% and 89% of the searchlights. For single exam questions three of four ROIs reproduce for alignment to the class, the hippocampus failing (0.07 against 0.16), and all three are significant for alignment to the experts. `table2-knowledge-class` reproduces only with the averaging of the authors' code: with Fisher's z, as the Methods ask, the angular gyrus is 0.152 against a bound of 0.153 and the claim would be partial. The two nulls for knowledge structure and experts are not reproduced for the test as the Methods write it, which gives four significant ROIs and 1160 searchlights, while the comparison in the authors' code gives no significant ROI, as the paper reports. `supptable2-exam-length-control` fails on a side statement, as the correlation holds in all eight ROIs but its mean is not higher (0.532 against 0.549). `fig4d-same-question-searchlight`, `suppfig2ab-same-question-length-control` and `fig6b-same-question-intersection` need the shift of exactly 10 TRs, since at 9 TRs, or with each student's own shift, the map for the experts is empty, and a region counts as shown with one surviving voxel, a lenient rule of the claims file. Round 1 also found the amygdala result at the threshold, too few shuffles for the Supplementary Figure 3 map and no maps at 9 TRs; in reply more shuffles, the maps and a check of the shift against the paper's Source Data were added. Round 2 found sentences the outputs did not support, among them that the lecture effect is where the paper has it, which were corrected. The author asked a reader one question, whether the s.d. of the experts' scores takes n in the denominator; the reader changed the criterion to n from the paper's printed values, which moved `expert-exam-scores` from partially reproduced to reproduced (14.16 against 14.2, where n - 1 gives 16.35), and the record says that the question was asked after both values had been seen. The notebook ran in 2139 s at first and 2793 s at the end. The motion fit reached its step limit in 614 of 139,759 volumes, which were kept.

The students' question times in `sourcedata/exam_timing.tsv` do not fit their deposited exam runs (critical, in 1.2.0 and 1.2.1): they count from a start about 10 TRs (20 s) before the first deposited volume, while the experts' times fit, and nothing in the files says so. The students' runs end 0 to 3 TRs after the last answer and the experts' 11 or 12, the authors' notebook prints 446 TRs for a run of s102 that has 436 in the dataset, all 19 students match the experts' patterns better at -10 TRs than at 0, and the visual response peaks 3 TRs after a question in students only after the move. That the shift is exactly 10 is inferred from one student's run length and from the Source Data, whose values for the ACC fit best at 10 TRs (r 0.89 to 0.98), while the match to the experts peaks at -9 (range -12 to -7). With the times as given most of the paper's exam correlations are absent or reversed. The other findings on the data are minor. The lecture and recap runs still hold the first 12 s of each video, which the paper leaves out, and neither the README nor any of the 689 JSON sidecars says so; dropping them changes the stable prediction index of the hippocampus from 5 to 17 and the amygdala's correlation with exam score from 0.43 to -0.03. The column `response_onset_TR` holds the start of the question and not of the answer, sub-s112 has no T1 image in session wk6, 113 of the 123 T1 sidecars carry the slice times of a functional image, `sourcedata/.txt` is a copy of the timing file, and the pretest scores, all zero in the paper, are not in the dataset. The paper's code departs from its Methods in the comparison of knowledge structure with the experts, which decides the paper's null, in using a nonlinear warp where the Methods say affine, and in averaging without Fisher's z, and its slice order differs from the sidecars. The repository lacks the code of the lecture searchlight, the prediction index, the control for answer length and the intersection maps. In the paper, the Results list the early visual ROI as significant for the same question where Table 2 marks it not significant, Table 2 marks the ACC in the lectures p < 0.01 where the notebook prints an FDR p of 0.020, the threshold of the prediction index is given as p < 0.01 but the figure's index of 5 fits p < 0.05, and the Source Data hold 6 bins for the fifth recap, where the deposited run less 12 s has room for 5, and fit a cut of 8 s best. The questions put to the paper's authors are whether 10 TRs were cut from the students' exam runs, from which point of each video the analysed runs start, whether voxels were z-scored before or after the fillers were removed, how many students and experts are in the maps and in the recap average, how answer length is measured, whether the score residual is true minus predicted, which knowledge structure comparison was intended, whether the students' matrices were averaged with Fisher's z, and whether the missing code can be shared.

The author's points on the protocol: it says to pin the version the paper cites (1.2.0) while the instructions said 1.2.1, which was pinned with the images shown to be identical; it does not say what to do when a deposited file is wrong but can be corrected, and the correction was treated as an assumption with the uncorrected result shown; `expert-exam-scores` had no rule for a partial match, and four of five values were called partial; it is unclear whether `assumed` applies when the outcome is the same without the assumption, and it was set only where the outcome depends on it; `supptable2-exam-length-control` fails on a side statement though its main point holds, and the criterion was applied as written; the one-voxel rule for map regions is lenient, and it was followed with the voxel counts reported; there is no format for the pinned id of files outside the dataset, and S3 object versions and a repository commit were used; and `questions/README.md` does not show the file's top-level layout, for which a `questions:` list was used.

---

The paper's exam findings mostly held up in this data, but its central claim, that alignment with classmates' brain activity during lectures predicts exam scores, held only in part. The lecture correlation was significant in four of seven regions and absent from the corrected cortical map, possibly because substitute preprocessing software was used, so no overlap across all tasks appeared. Students more aligned to the class were more aligned to experts, and answers with better aligned activity or class-like knowledge structure mostly scored higher. Knowledge structure alignment to experts tracked scores, against the reported null, as the paper's code runs a different test from its Methods. Most exam results require moving the students' question times by 20 s.

---

ds003233 has no entry in `targets/dandisets.json` (it is listed in `targets/openneuro.json`), so the notes say nothing about a CatalystNeuro conversion.

## End of run

15 turns, 1 minutes, $1.32 at API prices, result: success.
