# song-2023 · recorder · run 53257795991

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5) docs/pilot-notes/knierim-2000-02.md; do echo "=== $f"; cat $f; done; ls transcripts/song-2023 summaries | head -60; python tools/readme_row.py song-2023; wc attempts/song-2023-01.yaml claims/song-2023.yaml transcripts/song-2023/*
```

**Agent calls Bash**

```bash
cat claims/song-2023.yaml; grep -n -B3 -A40 'ds004562' targets/dandisets.json | head -120
```

```
<persisted-output>
Output too large (40.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9ccdcd0d-3c8d-41d2-a695-82866448022d/tool-results/bt6t5jy8j.txt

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

```
<persisted-output>
Output too large (50.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9ccdcd0d-3c8d-41d2-a695-82866448022d/tool-results/b5my02i7w.txt

Preview (first 2KB):
# Claims for Song et al. (2023), Frontiers in Human Neuroscience,
# doi:10.3389/fnhum.2023.1221944, whose data are in OpenNeuro ds004562.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01,
# protocol as stated in docs/protocol.md. The dataset's files were not looked at.
#
# TEXT READ: the version of record as served by PubMed Central (PMC10562562, JATS flattened to text),
# main text with Methods and figure legends. The article cites no supplement. The figures themselves
# were not available (no PDF), so nothing here is read off an image. The extracted text has lost the
# displayed equations (the erasing-speed formula and the three transformation matrices); the speed is
# defined in words in Methods, Task performance, and computed in the code.
#
# CODE READ: github.com/YJ-0000/Multi-context_Representation_during_VisuomotorAdaptation, commit
# 81be0e3ae13344b284fac5c7fc0de5e78a1069d5 (MATLAB, SPM12, CONN, The Decoding Toolbox). It holds the
# stimulus script, the behavioural analysis and its tests, the preprocessing, both first-level models,
# every decoding design and the group-level SPM models. It does NOT hold the TFCE step, the FDR step,
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/song-2023-01.yaml
```

```
<persisted-output>
Output too large (92.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9ccdcd0d-3c8d-41d2-a695-82866448022d/tool-results/brejjt3tr.txt

Preview (first 2KB):
schema_version: 3
id: song-2023-01
datasets:
- archive: openneuro
  id: ds004562
  version: 1.0.4
  doi: 10.18112/openneuro.ds004562.v1.0.4
  relation: primary
paper: doi:10.3389/fnhum.2023.1221944
date: 2027-01-01
entry: song-2023
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/song-2023/*report.md
```

```
<persisted-output>
Output too large (38.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9ccdcd0d-3c8d-41d2-a695-82866448022d/tool-results/boc5u33xl.txt

Preview (first 2KB):
The attempt is finished: of the 30 claims, 26 are reproduced, 1 partially and 3 not, with none blocked. The entry passes its checks, the final clean run passed, and the handover is in `executed/song-2023/handover/`. Nothing is committed.

## 1. Outcomes

(A) means the outcome rests on an assumption about something the paper leaves open; there are 12 of these. No outcome changes across the five seeds.

| Claim | Outcome |
|---|---|
| `fig4a-speed-by-context` | reproduced (1.721 and 2.439 dots/s) |
| `fig4a-day2-improvement` | reproduced |
| `fig4a-rotations-comparable` | reproduced (the paper's p-values to four digits) |
| `fig4a-mirror-faster` | reproduced (the paper's p-values to four digits) |
| `fig4a-performance-above-zero` | reproduced |
| `fig4b-trajectories-follow-direction` | reproduced |
| `fig5a-erasing-activation` | reproduced (A) |
| `fig5a-contexts-alike` | reproduced (A) |
[... 18 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9ccdcd0d-3c8d-41d2-a695-82866448022d/tool-results/bt6t5jy8j.txt"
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
[... 607 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9ccdcd0d-3c8d-41d2-a695-82866448022d/tool-results/b5my02i7w.txt"
}
```

```
1	# Claims for Song et al. (2023), Frontiers in Human Neuroscience,
2	# doi:10.3389/fnhum.2023.1221944, whose data are in OpenNeuro ds004562.
3	#
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01,
5	# protocol as stated in docs/protocol.md. The dataset's files were not looked at.
6	#
7	# TEXT READ: the version of record as served by PubMed Central (PMC10562562, JATS flattened to text),
8	# main text with Methods and figure legends. The article cites no supplement. The figures themselves
9	# were not available (no PDF), so nothing here is read off an image. The extracted text has lost the
10	# displayed equations (the erasing-speed formula and the three transformation matrices); the speed is
11	# defined in words in Methods, Task performance, and computed in the code.
12	#
13	# CODE READ: github.com/YJ-0000/Multi-context_Representation_during_VisuomotorAdaptation, commit
14	# 81be0e3ae13344b284fac5c7fc0de5e78a1069d5 (MATLAB, SPM12, CONN, The Decoding Toolbox). It holds the
15	# stimulus script, the behavioural analysis and its tests, the preprocessing, both first-level models,
16	# every decoding design and the group-level SPM models. It does NOT hold the TFCE step, the FDR step,
17	# any ROI extraction or ROI test, or any atlas or region labelling. It also holds the participants'
18	# behavioural result files (.mat); these were not opened.
19	#
20	# DATA THE PAPER USED: 23 right-handed adults scanned, one excluded for an incomplete scan, 22
[... 774 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9ccdcd0d-3c8d-41d2-a695-82866448022d/tool-results/boc5u33xl.txt"
}
```

```
1	The attempt is finished: of the 30 claims, 26 are reproduced, 1 partially and 3 not, with none blocked. The entry passes its checks, the final clean run passed, and the handover is in `executed/song-2023/handover/`. Nothing is committed.
2	
3	## 1. Outcomes
4	
5	(A) means the outcome rests on an assumption about something the paper leaves open; there are 12 of these. No outcome changes across the five seeds.
6	
7	| Claim | Outcome |
8	|---|---|
9	| `fig4a-speed-by-context` | reproduced (1.721 and 2.439 dots/s) |
10	| `fig4a-day2-improvement` | reproduced |
11	| `fig4a-rotations-comparable` | reproduced (the paper's p-values to four digits) |
12	| `fig4a-mirror-faster` | reproduced (the paper's p-values to four digits) |
13	| `fig4a-performance-above-zero` | reproduced |
14	| `fig4b-trajectories-follow-direction` | reproduced |
15	| `fig5a-erasing-activation` | reproduced (A) |
16	| `fig5a-contexts-alike` | reproduced (A) |
17	| `fig5b-preparation-activation` | reproduced (A) |
18	| `fig5b-preparation-versus-erasing` | reproduced |
19	| `fig6-visual-direction-occipital` | reproduced |
20	| `fig7-movement-direction-regions` | reproduced (A) |
[... 447 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/song-2023-01.yaml",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: song-2023-01
3	datasets:
4	- archive: openneuro
5	  id: ds004562
6	  version: 1.0.4
7	  doi: 10.18112/openneuro.ds004562.v1.0.4
8	  relation: primary
9	paper: doi:10.3389/fnhum.2023.1221944
10	date: 2027-01-01
11	entry: song-2023
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-21
20	  runner:
[... 1339 more lines not kept]
```

**Agent calls Bash**

```bash
grep -rn -i -l "ds004562\|song-2023" --include=* targets questions docs README.md summaries entries/song-2023/README.md 2>/dev/null; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
print(type(d),len(d), list(d)[:5] if isinstance(d,dict) else d[0])
def f(o,p=''):
    if isinstance(o,dict):
        if any('ds004562' in str(v) for v in o.values() if not isinstance(v,(dict,list))): print(p,json.dumps(o,indent=1)[:3000])
        for k,v in o.items():
            if 'ds004562' in k: print(p,k,json.dumps(v,indent=1)[:3000])
            f(v,p+'/'+k)
    elif isinstance(o,list):
        for i,v in enumerate(o): f(v,p+'/%d'%i)
f(d)
E
cat summaries/README.md summaries/abramson-2023-01.md summaries/aerts-2018-01.md summaries/aimon-2019-01.md summaries/ali-2023-01.md; grep -n "title" -i entries/song-2023/README.md | head; head -20 entries/song-2023/README.md; git status --short
```

```
targets/openneuro.json
entries/song-2023/README.md
<class 'dict'> 5 ['schema_version', 'generated', 'source', 'counts', 'targets']
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.
The paper's main finding held up in this data: whether a hippocampal cell codes time or distance depends on whether the rat ran for a fixed time or a fixed distance. Time cells dominated fixed-time sessions as reported, and distance cells were the majority in fixed-distance sessions, though at 60% against the paper's 67%. The comparison with shuffled session types was not significant once long runs were truncated as the paper describes, most likely because the authors' script did not apply that limit to fixed-distance runs. The reported best threshold for separating session types was narrowly missed, and the paper leaves open how cells were selected. Three of the paper's sessions are missing from the dataset.
Most of the paper's main findings held up in this data: tuning a brain network model to each person improved its prediction of functional connectivity, and local inhibition, corrected for region size, was lower in tumor regions and higher outside them than in controls. Lower inhibition in tumor regions also went with slower reactions and, only barely, with better sustained attention. The links of global efficiency with global coupling and with inhibition outside the tumor did not reproduce, most likely because the authors' simulation program and its tuning are not available. Individual tuning gained more over average parameters than reported, and the paper leaves those averages undefined. Tumor regions were rebuilt, as the authors' lists are not deposited.
Of the paper's main findings, the correlation of global brain activity with walking and the components that track turning, with inverted V components leading claw-like on
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "abstract\|Multi-context\|structural learning" transcripts/song-2023/claims.md | head -40; grep -n -E "([0-9]+ ?(min|minutes)|failed|timed out|error)" transcripts/song-2023/author-revise-1.md | cut -c1-250 | head -30
```

```
70:52	can be supplied. Never write claims from the abstract. Do not copy figures.
184:mkdir -p $TMPDIR/code && cd $TMPDIR/code && git clone --quiet https://github.com/YJ-0000/Multi-context_Representation_during_VisuomotorAdaptation.git r; cd r && git log --format='%H %ad %s' | head; git ls-files | head -200; find . -name "*.m" -o -name "*.py" -o -name "*.md" | grep -v .git/ | xargs wc
511:# CODE READ: github.com/YJ-0000/Multi-context_Representation_during_VisuomotorAdaptation, commit
1059:    Discussion, Structural learning between task contexts with limited shared structure, paragraph 4;
1099:  source: Discussion, Structural learning in visuomotor adaptation, paragraph 3
1133:  source: Discussion, Structural learning in visuomotor adaptation, paragraph 4
1166:    Discussion, Structural learning between task contexts with limited shared structure, paragraph 1
1179:    the four-direction accuracy and negative for BOLD (Discussion, Structural learning in visuomotor
1207:    plain meaning of the abstract's "largely overlapped" (cut-off set here). The share per figure is
1023:1 min corr before/after [0.946 0.98 ] median [0.963 0.988] maxfd 3.3 at 565 | [0.987 0.988 0.98  0.986 0.988 0.987 0.987] range mm [1.7 1.8 2.6] deg [3.3 1.2 1.6] scans after<.95: 0
1024:2 min corr before/after [0.955 0.984] median [0.973 0.991] maxfd 0.8 at 555 | [0.99  0.991 0.99  0.992 0.993 0.992 0.993] range mm [1.5 1.1 2.2] deg [1.  1.2 1.1] scans after<.95: 0
1025:3 min corr before/after [0.931 0.986] median [0.959 0.99 ] maxfd 1.0 at 449 | [0.992 0.992 0.992 0.991 0.992 0.992 0.992] range mm [1.4 2.8 1.9] deg [3.5 1.4 1.1] scans after<.95: 0
1026:4 min corr before/after [0.929 0.984] median [0.947 0.986] maxfd 1.4 at 84 | [0.993 0.994 0.994 0.994 0.994 0.994 0.995] range mm [0.8 1.5 1.3] deg [2.2 3.1 0.8] scans after<.95: 0
1027:5 min corr before/after [0.929 0.986] median [0.975 0.991] maxfd 0.7 at 198 | [0.993 0.993 0.993 0.994 0.995 0.995 0.995] range mm [3.7 1.1 2.8] deg [1.4 2.  2.2] s
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/openneuro.json'))
for t in d['targets']:
    if 'ds004562' in json.dumps(t): print(json.dumps(t,indent=1)[:3000])
print(sum('catalystneuro' in t for t in d['targets']), d.get('source'))
E
ls questions | grep -i song; ls -la scripts | head
```

```
{
 "id": "ds004562",
 "name": "MVPA for motor adaptation",
 "url": "https://openneuro.org/datasets/ds004562/versions/1.0.4",
 "doi": "10.18112/openneuro.ds004562.v1.0.4",
 "published_version": "1.0.4",
 "git_commit": "17d2ee35ff565bc277665df2782f6df485ec5bf9",
 "versions": 5,
 "latest": true,
 "published": "2023-09-13",
 "license": "CC0",
 "bids_version": "1.0.2",
 "modalities": [
  "mri"
 ],
 "subjects": 23,
 "sessions": [
  "01pre",
  "02fmri"
 ],
[... 129 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/n.py <<'E'
import textwrap
p1='''Twenty-six claims reproduced on the dataset, one partially and three not
reproduced; none is blocked. Twelve outcomes rest on an assumption: eight that a region counts as found when it
holds any significant voxel in the atlas of CONN, as the paper names no atlas and no rule, three on whether maps are
compared by region or by voxel, where the other reading reverses the outcome, and one on the map that gives the value of the
cerebellar region. The first verification round agreed with 28 of the 30 outcomes and gave `rotation-structure-regions`
and `context-regions-overlap-visual-movement` as partially reproduced where the record had not reproduced; the author kept
both, and the second round agreed with all 30. Nothing was proposed after it, so there was no third round. It pins version
1.0.4. The paper, Song et al., "Neural representations for multi-context visuomotor adaptation and the impact of common
representation on multi-task performance: a multivariate decoding approach" (Frontiers in Human Neuroscience,
doi:10.3389/fnhum.2023.1221944), scans 22 adults who erase dots with a cursor rotated by -90 or +90 degrees or mirrored, and
reports that visual direction, movement direction and task context can be decoded from fMRI, that the context regions largely
overlap the visual and movement ones, and that better performance goes with lower accuracy of decoding the contexts. The claims were
written from the version of record and the authors' code, without the figure images, so region labels could not be checked
against the maps. Every claim could be tested, with preprocessing, model fitting and decoding written in Python in place of
SPM12 and The Decoding Toolbox. The speeds are 1.721 and 2.439 dots/s (1.7 and 2.4 in the paper), and the Wilcoxon p-values equal
the paper's to four digits. Visual direction is decoded mainly from the occipital lobe (69.0% of 17751 voxels), and movement
direction and the two rotations from all the regions listed, which is a weak test, as these maps touch 18 and all 19 of the
atlas's separate regions. Rotation against mirror gives no significant voxel during erasing, close to the threshold (smallest pFWE
0.0756, and 0.056 to 0.176 over the variants run). During preparation it is decoded from the occipital pole, while the cerebellar
result is met only to the letter, by 7 voxels (1 to 49 over five seeds) that look like the edge of the occipital region; the test
on that region during erasing is partial, with t = 2.161 against 3.978. The negative correlations of Figure 10 reproduce as the paper
computed them, with training and test data from the same blocks, which puts accuracy 27.1 and 27.0 points above chance against 2.6 and
4.1 with held-out blocks; with held-out blocks no voxel is significant for the rotations and 1216 in place of 188772 for the
mirror context, though those maps are noisier and do not show that the correlation is absent. Of the three claims not
reproduced, `rotation-structure-regions` fails because each of its four regions holds 2636 to 5171 significant voxels in the map where the
paper says they lack significance, `ppa-distinguishes-angle-without-correlation` because SPL and the precuneus also hold 904 and 63
voxels with a negative correlation, and `context-regions-overlap-visual-movement` because 25.7% of the context voxels are
shared, close to the 23.9% an unrelated map would give. Round 1 found that the cerebellar region is not stable or separate, that
the shared blocks weaken the meaning of Figure 10, that the null result for rotation against mirror was near threshold with open choices
untried, and that one voxel in a region is a weak test when maps are large; in reply the author ran 50000 permutations, a
simulation with block patterns and no context signal (18 to 50 points above chance with shared blocks, within 3 with held-out ones) and
further variants, with no outcome changed. Round 2 found that many written numbers differed slightly from the printed outputs, which
came from the type of processor; the arithmetic is now fixed to one instruction set. The author asked a reader no questions. One early full run
was discarded because the registration did not repeat, as antspyx ignores its own `random_seed` argument. The notebook ran in
42.6 minutes at first, 57.4 after round 1, with fewer permutations for the extra seeds of five tests to stay under 60, and 53 at the end.'''
p2='''All five findings on the data are minor. The raw behavioural `.mat` files carry no subject identifier and no description;
they match the events tables when both are taken in name order, in 23 of 23 files on both days, but a user is not told so. The last block
of sub-16 on day 2 lists 17 erasing trials with 0 dots that the participant did not do, which the events table does not mark; the
paper leaves this participant out. Cursor coordinates start at (500, 375) on day 1 and (400, 300) on day 2, which implies screens of 1000 x 750 and 800 x 600
pixels where the paper gives 800 x 600 for both days, and no file describes them. The image metadata give slices 3 mm thick and 3.6 mm
apart, so 41 slices cover 147.6 mm, where the paper gives 3 mm voxels and a field of view of 126 mm in that direction. Six
erasing trials last longer than 3.6 s, up to 4.22 s, where the paper's limit is 3.5 s. In the paper's code, the outlier rule is a
limit of about 238 pixels on trials 1 to 15 where the Methods give 168 pixels, which leaves out 264 of 5610 day 2 trials against
701, with no outcome changed in the 25 claims concerned, and one script regresses the BOLD signal of the mirror context on
rotation performance where the text says mirror performance. The questions put to the paper's authors are whether the correlations of Figure 10
are seen with held-out blocks; which outlier rule was used; which atlas named the regions and when a region was called significant; which program and
parameters computed the TFCE, how covariates were permuted and whether the performance difference included outlier trials; how the FDR was computed,
how large the cerebellar region was and where it lay, and whether its value came from the smoothed map; and whether the areas
specific to the rotations, the overlap of the maps and the share of regions that correlate were judged by region or by voxel.'''
p3='''The author's points on the protocol: seeds are defined per claim, but the image registration serves all claims, and a fixed seed of 1
was used for it; it does not ask for a check that two runs agree, which at first they did not; it is unclear whether a reading the
claims file already ranks lower still makes an outcome `assumed`, and it was marked so whenever any named reading differed; the
criterion of the cerebellar region does not say what happens when only one reading is significant, and partial was chosen;
correcting a sentence in the notebook forces a full run of another 43 minutes; it does not say whether side variants need 5000
permutations and five seeds, and 1000 and one seed were used; no finding kind fits a mismatch between files and paper that is not
clearly an error, and `other` was used; and TemplateFlow is read from unversioned addresses, so the object versions were recorded.'''
w=lambda s: textwrap.fill(' '.join(s.split()),79,break_long_words=False,break_on_hyphens=False)
open('docs/pilot-notes/song-2023-01.md','w').write('# song-2023, Song et al. 2023\n\n'+'\n\n'.join(map(w,(p1,p2,p3)))+'\n')
s='''Most of the paper's main findings held up in this data: visual direction was decoded from occipital areas, movement direction and the two rotation contexts from widespread regions, and rotation versus mirror contexts from the occipital pole during preparation. Better performance went with lower context decoding accuracy, as reported, but with separate training and test blocks this link vanished for the rotations and shrank greatly for the mirror context. Context regions did not largely overlap visual and movement regions: only 25.7% of voxels were shared, and the paper does not say how overlap was judged. The frontal and temporal areas said to correlate only for the rotations also correlated for rotation versus mirror. Every finding could be tested, and the behavioral results matched closely.'''
open('summaries/song-2023-01.md','w').write(s+'\n'); print(len(s.split()))
E
python $TMPDIR/n.py; wc docs/pilot-notes/song-2023-01.md; grep -n -i "rather\|—\|\*\*" docs/pilot-notes/song-2023-01.md summaries/song-2023-01.md; cat docs/pilot-notes/song-2023-01.md summaries/song-2023-01.md; git status --short docs summaries
```

```
124
  99 1232 7214 docs/pilot-notes/song-2023-01.md
# song-2023, Song et al. 2023

Twenty-six claims reproduced on the dataset, one partially and three not
reproduced; none is blocked. Twelve outcomes rest on an assumption: eight that
a region counts as found when it holds any significant voxel in the atlas of
CONN, as the paper names no atlas and no rule, three on whether maps are
compared by region or by voxel, where the other reading reverses the outcome,
and one on the map that gives the value of the cerebellar region. The first
verification round agreed with 28 of the 30 outcomes and gave
`rotation-structure-regions` and `context-regions-overlap-visual-movement` as
partially reproduced where the record had not reproduced; the author kept both,
and the second round agreed with all 30. Nothing was proposed after it, so
there was no third round. It pins version 1.0.4. The paper, Song et al.,
"Neural representations for multi-context visuomotor adaptation and the impact
of common representation on multi-task performance: a multivariate decoding
approach" (Frontiers in Human Neuroscience, doi:10.3389/fnhum.2023.1221944),
scans 22 adults who erase dots with a cursor rotated by -90 or +90 degrees or
mirrored, and reports that visual direction, movement direction and task
[... 84 more lines not kept]
```

**Agent calls Bash**

```bash
cat > summaries/song-2023-01.md <<'E'
Most of the paper's main findings held up in this data: visual direction was decoded from occipital areas, movement direction and the two rotation contexts from widespread regions, and rotation versus mirror contexts from the occipital pole during preparation. Better performance went with lower context decoding accuracy, as reported, but with separate training and test blocks this link vanished for the rotations and shrank greatly for the mirror context. Context regions did not largely overlap visual and movement regions: only 25.7% of voxels were shared, and the paper does not say how overlap was judged. For the same reason, the frontal and temporal areas said to correlate only for the rotations did not reproduce. Every finding could be tested, and behavior matched closely.
E
sed -i 's/For the same reason, the frontal and temporal areas said to correlate only for the rotations did not reproduce\./Frontal and temporal areas said to correlate only for the rotations also did so for rotation versus mirror./; s/Every finding could be tested, and behavior matched closely\./All findings could be tested, and behavior matched closely./' summaries/song-2023-01.md
wc -w summaries/song-2023-01.md; cat summaries/song-2023-01.md; git diff --stat
```

```
122 summaries/song-2023-01.md
Most of the paper's main findings held up in this data: visual direction was decoded from occipital areas, movement direction and the two rotation contexts from widespread regions, and rotation versus mirror contexts from the occipital pole during preparation. Better performance went with lower context decoding accuracy, as reported, but with separate training and test blocks this link vanished for the rotations and shrank greatly for the mirror context. Context regions did not largely overlap visual and movement regions: only 25.7% of voxels were shared, and the paper does not say how overlap was judged. Frontal and temporal areas said to correlate only for the rotations also did so for rotation versus mirror. All findings could be tested, and behavior matched closely.
```

**Agent calls Bash**

```bash
sed -i 's/ All findings could be tested, and behavior matched closely\./ All findings could be tested./; s/only 25.7% of voxels were shared, and the paper/only 25.7% of voxels were shared, though the paper/' summaries/song-2023-01.md
wc -w summaries/song-2023-01.md; cat summaries/song-2023-01.md; git status --short docs summaries attempts claims entries
```

Result: not kept, because it reads the paper's text.

**Agent**

# song-2023, Song et al. 2023

Twenty-six claims reproduced on the dataset, one partially and three not reproduced; none is blocked. Twelve outcomes rest on an assumption: eight that a region counts as found when it holds any significant voxel in the atlas of CONN, as the paper names no atlas and no rule, three on whether maps are compared by region or by voxel, where the other reading reverses the outcome, and one on the map that gives the value of the cerebellar region. The first verification round agreed with 28 of the 30 outcomes and gave `rotation-structure-regions` and `context-regions-overlap-visual-movement` as partially reproduced where the record had not reproduced; the author kept both, and the second round agreed with all 30. Nothing was proposed after it, so there was no third round. It pins version 1.0.4. The paper, Song et al., "Neural representations for multi-context visuomotor adaptation and the impact of common representation on multi-task performance: a multivariate decoding approach" (Frontiers in Human Neuroscience, doi:10.3389/fnhum.2023.1221944), scans 22 adults who erase dots with a cursor rotated by -90 or +90 degrees or mirrored, and reports that visual direction, movement direction and task context can be decoded from fMRI, that the context regions largely overlap the visual and movement ones, and that better performance goes with lower accuracy of decoding the contexts. The claims were written from the version of record and the authors' code, without the figure images, so region labels could not be checked against the maps. Every claim could be tested, with preprocessing, model fitting and decoding written in Python in place of SPM12 and The Decoding Toolbox. The speeds are 1.721 and 2.439 dots/s (1.7 and 2.4 in the paper), and the Wilcoxon p-values equal the paper's to four digits. Visual direction is decoded mainly from the occipital lobe (69.0% of 17751 voxels), and movement direction and the two rotations from all the regions listed, which is a weak test, as these maps touch 18 and all 19 of the atlas's separate regions. Rotation against mirror gives no significant voxel during erasing, close to the threshold (smallest pFWE 0.0756, and 0.056 to 0.176 over the variants run). During preparation it is decoded from the occipital pole, while the cerebellar result is met only to the letter, by 7 voxels (1 to 49 over five seeds) that look like the edge of the occipital region; the test on that region during erasing is partial, with t = 2.161 against 3.978. The negative correlations of Figure 10 reproduce as the paper computed them, with training and test data from the same blocks, which puts accuracy 27.1 and 27.0 points above chance against 2.6 and 4.1 with held-out blocks; with held-out blocks no voxel is significant for the rotations and 1216 in place of 188772 for the mirror context, though those maps are noisier and do not show that the correlation is absent. Of the three claims not reproduced, `rotation-structure-regions` fails because each of its four regions holds 2636 to 5171 significant voxels in the map where the paper says they lack significance, `ppa-distinguishes-angle-without-correlation` because SPL and the precuneus also hold 904 and 63 voxels with a negative correlation, and `context-regions-overlap-visual-movement` because 25.7% of the context voxels are shared, close to the 23.9% an unrelated map would give. Round 1 found that the cerebellar region is not stable or separate, that the shared blocks weaken the meaning of Figure 10, that the null result for rotation against mirror was near threshold with open choices untried, and that one voxel in a region is a weak test when maps are large; in reply the author ran 50000 permutations, a simulation with block patterns and no context signal (18 to 50 points above chance with shared blocks, within 3 with held-out ones) and further variants, with no outcome changed. Round 2 found that many written numbers differed slightly from the printed outputs, which came from the type of processor; the arithmetic is now fixed to one instruction set. The author asked a reader no questions. One early full run was discarded because the registration did not repeat, as antspyx ignores its own `random_seed` argument. The notebook ran in 42.6 minutes at first, 57.4 after round 1, with fewer permutations for the extra seeds of five tests to stay under 60, and 53 at the end.

All five findings on the data are minor. The raw behavioural `.mat` files carry no subject identifier and no description; they match the events tables when both are taken in name order, in 23 of 23 files on both days, but a user is not told so. The last block of sub-16 on day 2 lists 17 erasing trials with 0 dots that the participant did not do, which the events table does not mark; the paper leaves this participant out. Cursor coordinates start at (500, 375) on day 1 and (400, 300) on day 2, which implies screens of 1000 x 750 and 800 x 600 pixels where the paper gives 800 x 600 for both days, and no file describes them. The image metadata give slices 3 mm thick and 3.6 mm apart, so 41 slices cover 147.6 mm, where the paper gives 3 mm voxels and a field of view of 126 mm in that direction. Six erasing trials last longer than 3.6 s, up to 4.22 s, where the paper's limit is 3.5 s. In the paper's code, the outlier rule is a limit of about 238 pixels on trials 1 to 15 where the Methods give 168 pixels, which leaves out 264 of 5610 day 2 trials against 701, with no outcome changed in the 25 claims concerned, and one script regresses the BOLD signal of the mirror context on rotation performance where the text says mirror performance. The questions put to the paper's authors are whether the correlations of Figure 10 are seen with held-out blocks; which outlier rule was used; which atlas named the regions and when a region was called significant; which program and parameters computed the TFCE, how covariates were permuted and whether the performance difference included outlier trials; how the FDR was computed, how large the cerebellar region was and where it lay, and whether its value came from the smoothed map; and whether the areas specific to the rotations, the overlap of the maps and the share of regions that correlate were judged by region or by voxel.

The author's points on the protocol: seeds are defined per claim, but the image registration serves all claims, and a fixed seed of 1 was used for it; it does not ask for a check that two runs agree, which at first they did not; it is unclear whether a reading the claims file already ranks lower still makes an outcome `assumed`, and it was marked so whenever any named reading differed; the criterion of the cerebellar region does not say what happens when only one reading is significant, and partial was chosen; correcting a sentence in the notebook forces a full run of another 43 minutes; it does not say whether side variants need 5000 permutations and five seeds, and 1000 and one seed were used; no finding kind fits a mismatch between files and paper that is not clearly an error, and `other` was used; and TemplateFlow is read from unversioned addresses, so the object versions were recorded.

---

Most of the paper's main findings held up in this data: visual direction was decoded from occipital areas, movement direction and the two rotation contexts from widespread regions, and rotation versus mirror contexts from the occipital pole during preparation. Better performance went with lower context decoding accuracy, as reported, but with separate training and test blocks this link vanished for the rotations and shrank greatly for the mirror context. Context regions did not largely overlap visual and movement regions: only 25.7% of voxels were shared, though the paper does not say how overlap was judged. Frontal and temporal areas said to correlate only for the rotations also did so for rotation versus mirror. All findings could be tested.

---

Source note, not part of either file: `targets/dandisets.json` has no entry for ds004562. I used its entry in `targets/openneuro.json` instead, which gives the paper's title and has no `catalystneuro` field, so the notes do not open with the conversion sentence.

## End of run

15 turns, 1 minutes, $1.29 at API prices, result: success.
