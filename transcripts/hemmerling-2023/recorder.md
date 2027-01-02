# hemmerling-2023 · recorder · run 53256894455

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5) docs/pilot-notes/knierim-2000-02.md; do echo "== $f"; cat $f; done; python tools/readme_row.py hemmerling-2023; ls -la transcripts/hemmerling-2023 summaries | head -60; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(x):
    if isinstance(x,dict):
        if 'ds004616' in json.dumps([v for v in x.values() if isinstance(v,str)]): print(json.dumps(x,indent=1))
        for k,v in x.items():
            if 'ds004616' in k: print(k,json.dumps(v,indent=1))
            w(v)
    elif isinstance(x,list):
        for v in x: w(v)
w(d)
E
```

```
<persisted-output>
Output too large (42.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ada15a0e-78fd-4672-8a20-01637e7fbf5e/tool-results/b8bvn2sba.txt

Preview (first 2KB):
== docs/pilot-notes/abramson-2023-01.md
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
cat claims/hemmerling-2023.yaml; wc -c attempts/hemmerling-2023-01.yaml transcripts/hemmerling-2023/*
```

**Agent calls Read**

```json
{
 "file_path": "attempts/hemmerling-2023-01.yaml"
}
```

```
<persisted-output>
Output too large (50.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ada15a0e-78fd-4672-8a20-01637e7fbf5e/tool-results/bryfm6scm.txt

Preview (first 2KB):
# Claims for Hemmerling, Hoggarth, Sandhu, Parrish & Bright (2023), Human Brain Mapping, "Spatial
# distribution of hand-grasp motor task activity in spinal cord functional magnetic resonance
# imaging", doi:10.1002/hbm.26458, with data in OPENNEURO:ds004616.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01,
# protocol as stated in docs/protocol.md (Reader), version pilot-21.
#
# Text read: the article as served by PubMed Central (PMC10619382, JATS XML flattened to text), in
# paper/10.1002-hbm.26458.txt (main text, Methods, main figure legends), and the supplement as a PDF
# (Tables S1 and S2, Figures S1 to S11), in paper/10.1002-hbm.26458.supp-HBM-44-5567-s001.pdf. The
# supplement's figures were read as images. The main figures were not supplied, so values printed
# only in Figures 2 to 7 (such as the percentages on the bars of Figure 4) are not recorded here.
#
# Code: the paper links none. Its physiological and task scripts are called bespoke or custom MATLAB
# and are not given. The Data Availability Statement cites the dataset's version 1.0.0
# (doi:10.18112/openneuro.ds004616.v1.0.0). The archive gives the dataset this paper's title, and a
# later snapshot, 1.1.1, existed when this file was written. Nothing else about the dataset was read.
[... 10 more lines not kept]
```

```
1	schema_version: 3
2	id: hemmerling-2023-01
3	datasets:
4	- archive: openneuro
5	  id: ds004616
6	  version: 1.1.1
7	  doi: 10.18112/openneuro.ds004616.v1.1.1
8	  relation: primary
9	paper: doi:10.1002/hbm.26458
10	date: 2027-01-01
11	entry: hemmerling-2023
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-21
20	  runner:
[... 1660 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "transcripts/hemmerling-2023/author-report.md"
}
```

```
1	The attempt on hemmerling-2023 is finished. The final clean run passed, `tools/entry.py check` gives 0 errors, and the handover files are built. I have not verified my own work, and nothing is committed or pushed.
2	
3	**Totals:** of 29 claims, 13 are reproduced (one is my own link claim), 9 partially, 6 not reproduced and 1 is blocked. 15 of these outcomes rest on a stated assumption.
4	
5	## 1. Outcomes
6	
7	"Assumed" names the choice an outcome rests on:
8	- **3D:** threshold-free cluster enhancement (TFCE) run with randomise's 3D default.
9	- **14 s:** block length of the Ideal regressor.
10	- **Masks:** the dorsal and ventral masks meet at the middle of the cord.
11	- **First n:** the smaller samples are the first n participants.
12	- **C7 mask:** a slice is in C7 only if the thresholded mask covers it.
13	
14	| Claim | Outcome | Assumed | Main numbers (paper in brackets) |
15	|---|---|---|---|
16	| mvc-table-link (added by me) | reproduced | | 52 of 52 scans agree, right hand only |
17	| ideal-mvc-regressor-correlation | reproduced | 14 s | 0.810 and 0.813 (0.81, 0.81) |
18	| time-to-target-delay | partial | | 2.91 and 2.85 s (2.62, 2.59) |
19	| achieved-mvc | reproduced | | 31.41 and 31.53% (31.42, 31.63) |
20	| regressor-cross-correlation-lag | partial | 14 s | lags 3.85 and 3.81 s (3.69); maxima 0.98 and 0.97 (0.86, 0.87) |
[... 77 more lines not kept]
```

**Agent calls Bash**

```bash
cat $(ls transcripts/hemmerling-2023/*-report.md | grep -v author-report) | head -c 28000; ls -la transcripts/hemmerling-2023; ls -t summaries | head
```

```
The round-1 revision of `hemmerling-2023-01` is finished. `tools/entry.py all` ran the whole notebook in 54.7 minutes, and the check gives 0 errors. Every conclusion was compared with the executed outputs. Nothing is committed or pushed.

## Outcomes
The tally is now 12 reproduced, 12 partially, 4 not and 1 blocked.

| Claim | Before | Now | Why |
|---|---|---|---|
| `c7-most-active-segment` | not | partially | C7 now has the largest mean share, after the pulse fix below |
| `rostrocaudal-peak-c7` | not | partially | The verifier was right: the paper's own Figure S4 supports placing each slice in its most probable segment |
| `beta-peak-decreases-with-n` | reproduced | partially | Lower in 4 of 5 panels on the new numbers; two of five seeds would still give reproduced, so it is marked `seed_sensitive` |

The verifier's outcomes for the first and third rows were given on the old numbers.

**Disagreement kept:** `mvc-right-detectable-small-n` stays reproduced, where the verifier says partially. The first n participants decide every sample-size claim, and they meet the criterion. The result now calls this weak evidence, because random samples and 2D threshold-free cluster enhancement (TFCE) would both give partially.

## Errors corrected
- **Pulse detection:** in 13 of 52 scans the second bump of the pulse wave was counted as a beat. I fixed this and modelled all scans again, so every group-map number is new. I counted the 13 during development; the notebook says "about a quarter".
- **Dorsal-ventral line:** when the number of rows was even, the extra row went to the wrong side compared with the paper's drawing.
- **Slice height:** a small error in the target height moved slices by at most 0.33 voxel.

[... 293 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ada15a0e-78fd-4672-8a20-01637e7fbf5e/tool-results/b8bvn2sba.txt",
 "allow_large": true
}
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ada15a0e-78fd-4672-8a20-01637e7fbf5e/tool-results/bryfm6scm.txt",
 "allow_large": true
}
```

```
1	# Claims for Hemmerling, Hoggarth, Sandhu, Parrish & Bright (2023), Human Brain Mapping, "Spatial
2	# distribution of hand-grasp motor task activity in spinal cord functional magnetic resonance
3	# imaging", doi:10.1002/hbm.26458, with data in OPENNEURO:ds004616.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01,
5	# protocol as stated in docs/protocol.md (Reader), version pilot-21.
6	#
7	# Text read: the article as served by PubMed Central (PMC10619382, JATS XML flattened to text), in
8	# paper/10.1002-hbm.26458.txt (main text, Methods, main figure legends), and the supplement as a PDF
9	# (Tables S1 and S2, Figures S1 to S11), in paper/10.1002-hbm.26458.supp-HBM-44-5567-s001.pdf. The
10	# supplement's figures were read as images. The main figures were not supplied, so values printed
11	# only in Figures 2 to 7 (such as the percentages on the bars of Figure 4) are not recorded here.
12	#
13	# Code: the paper links none. Its physiological and task scripts are called bespoke or custom MATLAB
14	# and are not given. The Data Availability Statement cites the dataset's version 1.0.0
15	# (doi:10.18112/openneuro.ds004616.v1.0.0). The archive gives the dataset this paper's title, and a
16	# later snapshot, 1.1.1, existed when this file was written. Nothing else about the dataset was read.
17	#
18	# Data the paper used, as it reports them.
19	# - 30 healthy adults scanned, 4 excluded (image artifacts, an incidental finding, technical issues
20	#   with force recordings), 26 analysed (25.8 +/- 4.5 years, 9 M). Two sessions each, S1 before and
[... 798 more lines not kept]
```

```
1	== docs/pilot-notes/abramson-2023-01.md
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
[... 590 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "ds004616\|004616" -A25 targets/dandisets.json | head -60; grep -rln ds004616 targets | head; grep -c catalystneuro targets/dandisets.json; tail -c 5600 transcripts/hemmerling-2023/verifier-2-report.md; sed -n 1,80p tools/readme_row.py; cat summaries/README.md summaries/aerts-2018-01.md summaries/adams-2017-01.md; grep -l "OPENNEURO\|OpenNeuro" docs/pilot-notes/* | head -3
```

```
targets/openneuro.json
460
d the notes match the printed numbers.

**My round-1 reasons.** The main sentence of each is reproduced word for word, and the added (B…) and (C) parts are fair condensations. Two small points:
- The cell numbers in them refer to the round-1 notebook, which the record should say.
- The ventral-dorsal entry says neither reading matches the drawing, but drops my remark that (b) is closer.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1 slice height | **Partly resolved.** Sensitivity was run, but the direction of the likely error is not faced (below). |
| B2 image scaling | Resolved. Figure S6's axes support unscaled images. Only C7 under cord scaling changes. |
| B3 TFCE setting | Resolved. One rule with a reason, and eleven dependent outcomes named. |
| B4 dorsal-ventral line | Resolved for the outcomes. An in-plane offset remains (below). |
| B5 14 s blocks | Resolved by disclosure. |
| B6 mask versions | Resolved. The first volumes are identical in all 104 files (cell 9). |
| B7 second-session placement | Resolved. The two halves differ by at most 1.5 mm. |
| B8 cardiac peaks | Resolved. This was a real error, and it is fixed. |
[... 140 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "ds004616" -B5 -A20 targets/openneuro.json | head -50; grep -c '"catalystneuro"' targets/openneuro.json; cat docs/pilot-notes/anjum-2024-01.md; cat summaries/anjum-2024-01.md; wc -w summaries/a*.md | tail -5; git status --short
```

```
51539-    }
51540-   ],
51541-   "catalystneuro": []
51542-  },
51543-  {
51544:   "id": "ds004616",
51545-   "name": "Spatial distribution of hand-grasp motor task activity in spinal cord functional magnetic resonance imaging",
51546:   "url": "https://openneuro.org/datasets/ds004616/versions/1.1.1",
51547:   "doi": "10.18112/openneuro.ds004616.v1.1.1",
51548-   "published_version": "1.1.1",
51549-   "git_commit": "1953aa0a581236261e98b3e3b2ba3f382f017728",
51550-   "versions": 3,
51551-   "latest": true,
51552-   "published": "2024-09-04",
51553-   "license": "CC0",
51554-   "bids_version": "1.8.0",
51555-   "modalities": [
51556-    "mri"
51557-   ],
51558-   "subjects": 26,
[... 141 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json,yaml
d=json.load(open('targets/openneuro.json'))
d=d if isinstance(d,list) else next(v for v in d.values() if isinstance(v,list))
e=[x for x in d if x.get('id')=='ds004616'][0]; print({k:(v if len(str(v))<300 else '...') for k,v in e.items()})
a=yaml.safe_load(open('attempts/hemmerling-2023-01.yaml'))
s=[o['claim'] for o in a['outcomes'] if o.get('assumed')]; print(len(s),s, [k for k in a if k not in('outcomes','verifications')])
from collections import Counter
print(Counter(o['outcome'] for o in a['outcomes']))
E
ls questions | grep hemmer; grep -L "converted by" docs/pilot-notes/anjum-2024-01.md
```

```
{'id': 'ds004616', 'name': 'Spatial distribution of hand-grasp motor task activity in spinal cord functional magnetic resonance imaging', 'url': 'https://openneuro.org/datasets/ds004616/versions/1.1.1', 'doi': '10.18112/openneuro.ds004616.v1.1.1', 'published_version': '1.1.1', 'git_commit': '1953aa0a581236261e98b3e3b2ba3f382f017728', 'versions': 3, 'latest': True, 'published': '2024-09-04', 'license': 'CC0', 'bids_version': '1.8.0', 'modalities': ['mri'], 'subjects': 26, 'sessions': ['01', '02'], 'tasks': ['hand grasp'], 'asset_count': 522, 'size_gb': 4.3018, 'snapshot_size_gb': 4.3011, 'data_standards': ['BIDS', 'NIfTI'], 'validation': {'errors': 0, 'warnings': 4671, 'codes': ['GZIP_HEADER_FILENAME', 'GZIP_HEADER_MTIME', 'JSON_KEY_RECOMMENDED', 'SIDECAR_KEY_RECOMMENDED']}, 'events': 52, 'derivatives': ['label', 'taskregressor'], 'layout': '...', 'files': '...', 'readme': True, 'species': ['Human'], 'approaches': [], 'keywords': [], 'papers': [{'doi': '10.1002/hbm.26458', 'title': 'Spatial distribution of hand‐grasp motor task activity in spinal cord functional magnetic resonance imaging', 'relation': 'metadata', 'resource_type': 'JournalArticle', 'preprint': False, 'pmid': '37608682', 'pmcid': 'PMC10619382'}], 'catalystneuro': []}
19 ['ideal-mvc-regressor-correlation', 'regressor-cross-correlation-lag', 'no-deactivation', 'laterality-index-ideal', 'laterality-index-mvc', 'tsnr-drop-c8', 'ventral-dorsal-index-ideal', 'ventral-dorsal-index-mvc', 'c7-most-active-segment', 'c8-increase-mvc', 'rostrocaudal-peak-c7', 'direct-contrasts-peak-c7', 'active-voxels-gray-and-white', 'sample-size-increases-activation', 'smoothing-increases-activation', 'beta-peak-decreases-with-n', 'second-run-increases-activation', 'mvc-right-detectable-small-n', 'two-runs-versus-more-subjects'] ['schema_version', 'id', 'datasets', 'paper', 'date', 'entry', 'provenance', 'inputs', 'findings']
Counter({'reproduced': 12, 'partially_reproduced': 12, 'not_reproduced': 4, 'blocked': 1})
docs/pilot-n
[... 1 more lines not kept]
```

**Agent**

The OpenNeuro entry sits in `targets/openneuro.json`, not `targets/dandisets.json`. Its `catalystneuro` field is empty, so the notes won't have a conversion sentence. I'm writing both files now.

**Agent calls Bash**

```bash
cat > docs/pilot-notes/hemmerling-2023-01.md <<'E'
# hemmerling-2023, Hemmerling et al. 2023

Two claims reproduced on the dataset, five partially, one not reproduced and
one blocked for missing data; the claims that also use the maximum voluntary
contractions (MVC) of the paper's Table S2 (`with_inputs`) are counted apart,
with nine reproduced, seven partially and three not reproduced. The link claim
`mvc-table-link`, which the author added to show that the table follows the
order of the dataset's participants, is left out of these counts and
reproduced, for the right hand only. Nineteen outcomes rest on an assumption,
most often that threshold-free cluster enhancement (TFCE) was run with
randomise's 3D default, and `beta-peak-decreases-with-n` is marked seed
sensitive. The first verification round agreed with 27 of the 29 outcomes and
gave `rostrocaudal-peak-c7` and `mvc-right-detectable-small-n` as partially
reproduced where the record had not reproduced and reproduced; the author took
the first and kept the second with the disagreement recorded. The second round
agreed with all 29, and no outcome changed after it, so there was no third
round. It pins version 1.1.1, as the version the paper cites, 1.0.0, has wrong
event times and a cut-off image. The paper, Hemmerling, Hoggarth, Sandhu,
Parrish and Bright, "Spatial distribution of hand-grasp motor task activity in
spinal cord functional magnetic resonance imaging" (Human Brain Mapping,
doi:10.1002/hbm.26458), scans the cervical cord of 26 adults in two sessions,
before and after acute intermittent hypoxia (AIH), while they grasp with the
left or right hand, and reports group activation on the side of the grasping
hand, densest in C7, that grows with more participants, a second run and
smoothing. The claims were written from the full text and the supplement,
without Figures 2 to 7; the paper links no code. Every claim could be tested
except the fall in MVC after AIH, but with the pipeline rewritten in Python and
a registration to the template of the author's own. All four maps of grasping
against rest have active voxels (3693 to 4629 of 26817), and the laterality
indices are 0.967 to 1.000, all within 0.1 of the paper; the index stays high at
every sample size, and AIH changes at most 0.15% of the mask. With the Ideal
regressor activation is more ventral for both hands, as in the paper, but the
index for R > L is 0.417 against 0.230, and with the force-based %MVC regressor
the left hand is about balanced (0.028) and the right is not (0.378 against
0.062). C7 has the largest mean share of active voxels (26.6% against 24.9% for
C6) but leads in only two of four maps. Six outcomes change when the slices are
moved by 1 to 4 mm in the template; the paper's slices probably lay 4 to 5 mm
higher, and with slices 4 mm higher four partial results would be reproduced.
The height was kept because the discs of the T2 images support it and moving it
would be tuning to the paper. Eleven outcomes depend on the TFCE setting.
`no-deactivation` fails on 33 voxels at the edge of the cord, where partial
volume or a vessel may be the cause, and `two-runs-versus-more-subjects` fails
in all four readings; both would be reproduced with the 2D setting. In
`unit-mvc-dice` the %MVC and Ideal maps overlap more than in the paper (0.550
against 0.34). `mvc-right-detectable-small-n` reproduces on the first 14
participants only, and random samples give it no support. Round 1 asked for the
effect of slice height and image scaling and noted a suspect pulse rate; in
reply the author found that the detector had counted the second bump of the
pulse wave as a beat in 13 of 52 scans and that the dorsal-ventral line put the
extra row on the wrong side, and modelled all scans again. On the new numbers
`c7-most-active-segment` went from not reproduced to partially and
`beta-peak-decreases-with-n` from reproduced to partially. Round 2 found
sentences the outputs did not support, which were corrected, and that the
partial results on segments may understate the agreement, which the record now
says. The author asked a reader no questions. The notebook took 41 minutes at
first, when it was run in full twice, and 57.8 at the end, close to the limit
of 60. Automatic disc labelling failed or drifted in some participants, so a
fit to the template sets the heights.

In all 26 participants the functional images of the two sessions have exactly
the same position matrix in their headers, though the sessions were separate
(critical). It fits the T2 image of session 1 in 24 participants and of session
2 in sub-15 and sub-29; in the other session the functional image lies a median
of 7.3 mm, and up to 223 mm, from the cord of its own T2 image, so registration
through the headers is wrong there and nothing in the files says so. In version
1.0.0 every event after the first has an onset 1 s too early in all 52 scans
(critical, fixed in 1.1.0). The 104 regressor files hold the right-hand
regressor only and do not say so (major). The MVC of each hand and session, by
which the paper divides the force, is not in the dataset; the right-hand values
can be recovered from the scale of the regressors, and the left-hand ones are
only in Table S2 (major). The functional image of sub-09, session 1, is cut off
in 1.0.0 and 1.1.0 and holds 262 of its 300 volumes (major, fixed in 1.1.1).
The other findings on the data are minor. The deposited Ideal regressors match
blocks of 14 s, not the 15 s grasps of the events files and the paper, and the
paper's correlation of 0.81 between the two regressors is found with 14 s only.
The second sessions of sub-04 and sub-05 have no T2 image, the functional image
of sub-16, session 1, has 32 rows front to back where the others have 44, the
physiology columns have no units or descriptions and the regressor files no
description at all, and the cord mask files of 1.0.0 have 300 volumes where one
is meant (fixed in 1.1.0). In the paper, the Results give an MVC decrease of
5.35 lbs for the right and 4.95 lbs for the left hand, and Table S2 the same
values with the hands exchanged; the deposited regressors imply 4.90 +/- 9.53
lbs for the right, which agrees with the table. The questions put to the
paper's authors are which hand fell by 5.35 lbs, which TFCE setting was used,
where the dorsal and ventral masks meet, whether the blocks were 14 s long in
the paper's models and for both hands, how the time to target was measured,
whether the cross-correlation was computed without demeaning, how the smaller
samples were chosen, how the %MVC regressor was scaled to unit amplitude, how
the C7 segment was bounded in Figure 5 and how the slices were placed in the
template.

The author's points on the protocol: it says to pin the version the paper
cites, but that version has wrong events and a cut-off image, so 1.1.1 was
pinned and the differences shown; the author may add only link claims to the
claims file yet must also set `data` and `depends_on`, which was done on 19
claims; it has no rule for a link that can be checked for one hand only, which
was called reproduced with the limit recorded; the criterion of
`c8-increase-mvc` has no case for an increase in both hands with C8 not the
smallest segment, and partial was recorded; the reader section accepts any
matching reading where the author section asks for the best supported one, and
the author section was followed; it does not rank the authors' files against
the paper's text for a method detail, and the files were used for the 14 s
blocks; the seed rule does not cover repeated random samples of participants,
and 20 draws with 1000 permutations each were used; it offers `not_runnable`
for software that cannot be locked but does not say how far a rewrite may go,
and the pipeline was rewritten and listed as a deviation; and it is unclear
whether an error fixed in a later version keeps its severity, which was rated
by its effect in the affected version.
E
cat > summaries/hemmerling-2023-01.md <<'E'
The paper's central findings held up in this data: grasping with either hand activated the cervical spinal cord, almost entirely on the side of that hand, and smoothing increased the active area. Activation was densest in the C7 segment on average but not for both hands, most likely because the paper does not say how slices were placed in the template. It was more ventral with the idealized task model, as reported, but with the force-based model it was balanced only for the left hand. More participants or a second run also gave more activation, but two runs did not beat nearly doubling the participants, which depends on a cluster setting the paper does not name. The fall in grip strength after intermittent hypoxia could not be tested, as those values are missing.
E
wc -w summaries/hemmerling-2023-01.md docs/pilot-notes/hemmerling-2023-01.md; grep -niE "—|–|\brather\b|\*\*" summaries/hemmerling-2023-01.md docs/pilot-notes/hemmerling-2023-01.md; awk 'length>80' docs/pilot-notes/hemmerling-2023-01.md; git status --short docs summaries
```

```
133 summaries/hemmerling-2023-01.md
1376 docs/pilot-notes/hemmerling-2023-01.md
1509 total
?? docs/pilot-notes/hemmerling-2023-01.md
?? summaries/hemmerling-2023-01.md
```

**Agent calls Bash**

```bash
cat > summaries/hemmerling-2023-01.md <<'E'
The paper's central finding held up in this data: grasping activated the cervical spinal cord, almost entirely on the side of the grasping hand. Activation was densest in C7 on average but not for the left hand, most likely because the paper does not say how slices were placed in the template. It was more ventral with the idealized task model, as reported, but with the force-based model it was balanced only for the left hand. More participants, a second run and smoothing gave more activation, but two runs did not beat nearly doubling the participants, which depends on a cluster setting the paper does not name. The fall in grip strength after intermittent hypoxia could not be tested, as those values are missing.
E
sed -i "s/^every sample size, and AIH changes at most 0.15% of the mask. With the Ideal$/every sample size, and at most 0.15% of the mask changes after AIH. With the Ideal/" docs/pilot-notes/hemmerling-2023-01.md
wc -w summaries/hemmerling-2023-01.md; awk 'length>80' docs/pilot-notes/hemmerling-2023-01.md; grep -n "after AIH" docs/pilot-notes/hemmerling-2023-01.md; git status --short docs summaries attempts claims entries
```

```
124 summaries/hemmerling-2023-01.md
every sample size, and at most 0.15% of the mask changes after AIH. With the Ideal
27:except the fall in MVC after AIH, but with the pipeline rewritten in Python and
31:every sample size, and at most 0.15% of the mask changes after AIH. With the Ideal
?? docs/pilot-notes/hemmerling-2023-01.md
?? summaries/hemmerling-2023-01.md
```

**Agent calls Bash**

```bash
sed -i 's/, as those values are missing\./: the values are missing./; s/The fall in grip strength after intermittent hypoxia/The fall in grip strength after hypoxia/; s/ held up in this data: grasping activated/ held up: grasping activated/; s/It was more ventral with the idealized task model, as reported, but with the force-based model it was/It was more ventral with the idealized task model, as reported, but with the force-based model/' summaries/hemmerling-2023-01.md
sed -i 's/but with the force-based model balanced only/but with the force-based model balanced only/' summaries/hemmerling-2023-01.md
sed -i 's/^every sample size, and at most 0.15% of the mask changes after AIH. With the Ideal$/every sample size, and at most 0.15% of the mask changes after AIH. With the/; s/^regressor activation is more ventral for both hands, as in the paper, but the$/Ideal regressor activation is more ventral for both hands, as in the paper, but the/' docs/pilot-notes/hemmerling-2023-01.md
wc -w summaries/hemmerling-2023-01.md; awk 'length>80' docs/pilot-notes/hemmerling-2023-01.md; cat summaries/hemmerling-2023-01.md; sed -n 26,36p docs/pilot-notes/hemmerling-2023-01.md
```

```
117 summaries/hemmerling-2023-01.md
Ideal regressor activation is more ventral for both hands, as in the paper, but the
The paper's central finding held up: grasping activated the cervical spinal cord, almost entirely on the side of the grasping hand. Activation was densest in C7 on average but not for the left hand, most likely because the paper does not say how slices were placed in the template. It was more ventral with the idealized task model, as reported, but with the force-based model balanced only for the left hand. More participants, a second run and smoothing gave more activation, but two runs did not beat nearly doubling the participants, which depends on a cluster setting the paper does not name. The fall in grip strength after hypoxia could not be tested: the values are missing.
without Figures 2 to 7; the paper links no code. Every claim could be tested
except the fall in MVC after AIH, but with the pipeline rewritten in Python and
a registration to the template of the author's own. All four maps of grasping
against rest have active voxels (3693 to 4629 of 26817), and the laterality
indices are 0.967 to 1.000, all within 0.1 of the paper; the index stays high at
every sample size, and at most 0.15% of the mask changes after AIH. With the
Ideal regressor activation is more ventral for both hands, as in the paper, but the
index for R > L is 0.417 against 0.230, and with the force-based %MVC regressor
the left hand is about balanced (0.028) and the right is not (0.378 against
0.062). C7 has the largest mean share of active voxels (26.6% against 24.9% for
C6) but leads in only two of four maps. Six outcomes change when the slices are
```

**Agent calls Bash**

```bash
sed -i 's/but with the force-based model balanced only for the left hand/but the force-based model gave an even split only for the left hand/' summaries/hemmerling-2023-01.md
python - <<'E'
p='docs/pilot-notes/hemmerling-2023-01.md'
s=open(p).read()
s=s.replace("in the paper, but the\nindex for R > L is 0.417 against 0.230, and with the force-based %MVC regressor\nthe left hand","in the paper, but\nthe index for R > L is 0.417 against 0.230, and with the force-based %MVC\nregressor the left hand")
s=s.replace("regressor the left hand is about balanced (0.028) and the right is not (0.378 against\n0.062). C7","regressor the left hand is about balanced (0.028) and the right is not (0.378\nagainst 0.062). C7")
s=s.replace("against 0.062). C7 has the largest mean share of active voxels (26.6% against 24.9% for\nC6) but","against 0.062). C7 has the largest mean share of active voxels (26.6% against\n24.9% for C6) but")
s=s.replace("24.9% for C6) but leads in only two of four maps. Six outcomes change when the slices are\n","24.9% for C6) but leads in only two of four maps. Six outcomes change when the\nslices are ")
open(p,'w').write(s)
E
awk 'length>80' docs/pilot-notes/hemmerling-2023-01.md; wc -w summaries/hemmerling-2023-01.md; cat docs/pilot-notes/hemmerling-2023-01.md summaries/hemmerling-2023-01.md
```

```
slices are moved by 1 to 4 mm in the template; the paper's slices probably lay 4 to 5 mm
119 summaries/hemmerling-2023-01.md
# hemmerling-2023, Hemmerling et al. 2023

Two claims reproduced on the dataset, five partially, one not reproduced and
one blocked for missing data; the claims that also use the maximum voluntary
contractions (MVC) of the paper's Table S2 (`with_inputs`) are counted apart,
with nine reproduced, seven partially and three not reproduced. The link claim
`mvc-table-link`, which the author added to show that the table follows the
order of the dataset's participants, is left out of these counts and
reproduced, for the right hand only. Nineteen outcomes rest on an assumption,
most often that threshold-free cluster enhancement (TFCE) was run with
randomise's 3D default, and `beta-peak-decreases-with-n` is marked seed
sensitive. The first verification round agreed with 27 of the 29 outcomes and
gave `rostrocaudal-peak-c7` and `mvc-right-detectable-small-n` as partially
reproduced where the record had not reproduced and reproduced; the author took
the first and kept the second with the disagreement recorded. The second round
agreed with all 29, and no outcome changed after it, so there was no third
round. It pins version 1.1.1, as the version the paper cites, 1.0.0, has wrong
event times and a cut-off image. The paper, Hemmerling, Hoggarth, Sandhu,
[... 91 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import textwrap
p='docs/pilot-notes/hemmerling-2023-01.md'
s=open(p).read()
s=s.replace("(0.550\nagainst 0.34). ","(0.550\nagainst 0.34), and `unit-mvc-ventral-dorsal-equal` fails on the right hand. ")
parts=s.strip().split("\n\n")
out=[parts[0]]+[textwrap.fill(" ".join(x.split()),79,break_long_words=False,break_on_hyphens=False) for x in parts[1:]]
open(p,'w').write("\n\n".join(out)+"\n")
E
awk 'length>80' docs/pilot-notes/hemmerling-2023-01.md; sed -n 30,58p docs/pilot-notes/hemmerling-2023-01.md; git status --short docs summaries attempts claims entries
```

```
indices are 0.967 to 1.000, all within 0.1 of the paper; the index stays high
at every sample size, and at most 0.15% of the mask changes after AIH. With the
Ideal regressor activation is more ventral for both hands, as in the paper, but
the index for R > L is 0.417 against 0.230, and with the force-based %MVC
regressor the left hand is about balanced (0.028) and the right is not (0.378
against 0.062). C7 has the largest mean share of active voxels (26.6% against
24.9% for C6) but leads in only two of four maps. Six outcomes change when the
slices are moved by 1 to 4 mm in the template; the paper's slices probably lay
4 to 5 mm higher, and with slices 4 mm higher four partial results would be
reproduced. The height was kept because the discs of the T2 images support it
and moving it would be tuning to the paper. Eleven outcomes depend on the TFCE
setting. `no-deactivation` fails on 33 voxels at the edge of the cord, where
partial volume or a vessel may be the cause, and
`two-runs-versus-more-subjects` fails in all four readings; both would be
reproduced with the 2D setting. In `unit-mvc-dice` the %MVC and Ideal maps
overlap more than in the paper (0.550 against 0.34), and
`unit-mvc-ventral-dorsal-equal` fails on the right hand.
`mvc-right-detectable-small-n` reproduces on the first 14 participants only,
and random samples give it no support. Round 1 asked for the effect of slice
height and image scaling and noted a suspect pulse rate; in reply the author
[... 11 more lines not kept]
```

**Agent**

I wrote both files, `docs/pilot-notes/hemmerling-2023-01.md` and `summaries/hemmerling-2023-01.md`, and changed nothing else. This dataset is not in `targets/dandisets.json`. I read its entry in `targets/openneuro.json`, where the `catalystneuro` field is empty, so the notes have no conversion sentence.

# hemmerling-2023, Hemmerling et al. 2023

Two claims reproduced on the dataset, five partially, one not reproduced and one blocked for missing data; the claims that also use the maximum voluntary contractions (MVC) of the paper's Table S2 (`with_inputs`) are counted apart, with nine reproduced, seven partially and three not reproduced. The link claim `mvc-table-link`, which the author added to show that the table follows the order of the dataset's participants, is left out of these counts and reproduced, for the right hand only. Nineteen outcomes rest on an assumption, most often that threshold-free cluster enhancement (TFCE) was run with randomise's 3D default, and `beta-peak-decreases-with-n` is marked seed sensitive. The first verification round agreed with 27 of the 29 outcomes and gave `rostrocaudal-peak-c7` and `mvc-right-detectable-small-n` as partially reproduced where the record had not reproduced and reproduced; the author took the first and kept the second with the disagreement recorded. The second round agreed with all 29, and no outcome changed after it, so there was no third round. It pins version 1.1.1, as the version the paper cites, 1.0.0, has wrong event times and a cut-off image. The paper, Hemmerling, Hoggarth, Sandhu, Parrish and Bright, "Spatial distribution of hand-grasp motor task activity in spinal cord functional magnetic resonance imaging" (Human Brain Mapping, doi:10.1002/hbm.26458), scans the cervical cord of 26 adults in two sessions, before and after acute intermittent hypoxia (AIH), while they grasp with the left or right hand, and reports group activation on the side of the grasping hand, densest in C7, that grows with more participants, a second run and smoothing. The claims were written from the full text and the supplement, without Figures 2 to 7; the paper links no code. Every claim could be tested except the fall in MVC after AIH, but with the pipeline rewritten in Python and a registration to the template of the author's own. All four maps of grasping against rest have active voxels (3693 to 4629 of 26817), and the laterality indices are 0.967 to 1.000, all within 0.1 of the paper; the index stays high at every sample size, and at most 0.15% of the mask changes after AIH. With the Ideal regressor activation is more ventral for both hands, as in the paper, but the index for R > L is 0.417 against 0.230, and with the force-based %MVC regressor the left hand is about balanced (0.028) and the right is not (0.378 against 0.062). C7 has the largest mean share of active voxels (26.6% against 24.9% for C6) but leads in only two of four maps. Six outcomes change when the slices are moved by 1 to 4 mm in the template; the paper's slices probably lay 4 to 5 mm higher, and with slices 4 mm higher four partial results would be reproduced. The height was kept because the discs of the T2 images support it and moving it would be tuning to the paper. Eleven outcomes depend on the TFCE setting. `no-deactivation` fails on 33 voxels at the edge of the cord, where partial volume or a vessel may be the cause, and `two-runs-versus-more-subjects` fails in all four readings; both would be reproduced with the 2D setting. In `unit-mvc-dice` the %MVC and Ideal maps overlap more than in the paper (0.550 against 0.34), and `unit-mvc-ventral-dorsal-equal` fails on the right hand. `mvc-right-detectable-small-n` reproduces on the first 14 participants only, and random samples give it no support. Round 1 asked for the effect of slice height and image scaling and noted a suspect pulse rate; in reply the author found that the detector had counted the second bump of the pulse wave as a beat in 13 of 52 scans and that the dorsal-ventral line put the extra row on the wrong side, and modelled all scans again. On the new numbers `c7-most-active-segment` went from not reproduced to partially and `beta-peak-decreases-with-n` from reproduced to partially. Round 2 found sentences the outputs did not support, which were corrected, and that the partial results on segments may understate the agreement, which the record now says. The author asked a reader no questions. The notebook took 41 minutes at first, when it was run in full twice, and 57.8 at the end, close to the limit of 60. Automatic disc labelling failed or drifted in some participants, so a fit to the template sets the heights.

In all 26 participants the functional images of the two sessions have exactly the same position matrix in their headers, though the sessions were separate (critical). It fits the T2 image of session 1 in 24 participants and of session 2 in sub-15 and sub-29; in the other session the functional image lies a median of 7.3 mm, and up to 223 mm, from the cord of its own T2 image, so registration through the headers is wrong there and nothing in the files says so. In version 1.0.0 every event after the first has an onset 1 s too early in all 52 scans (critical, fixed in 1.1.0). The 104 regressor files hold the right-hand regressor only and do not say so (major). The MVC of each hand and session, by which the paper divides the force, is not in the dataset; the right-hand values can be recovered from the scale of the regressors, and the left-hand ones are only in Table S2 (major). The functional image of sub-09, session 1, is cut off in 1.0.0 and 1.1.0 and holds 262 of its 300 volumes (major, fixed in 1.1.1). The other findings on the data are minor. The deposited Ideal regressors match blocks of 14 s, not the 15 s grasps of the events files and the paper, and the paper's correlation of 0.81 between the two regressors is found with 14 s only. The second sessions of sub-04 and sub-05 have no T2 image, the functional image of sub-16, session 1, has 32 rows front to back where the others have 44, the physiology columns have no units or descriptions and the regressor files no description at all, and the cord mask files of 1.0.0 have 300 volumes where one is meant (fixed in 1.1.0). In the paper, the Results give an MVC decrease of 5.35 lbs for the right and 4.95 lbs for the left hand, and Table S2 the same values with the hands exchanged; the deposited regressors imply 4.90 +/- 9.53 lbs for the right, which agrees with the table. The questions put to the paper's authors are which hand fell by 5.35 lbs, which TFCE setting was used, where the dorsal and ventral masks meet, whether the blocks were 14 s long in the paper's models and for both hands, how the time to target was measured, whether the cross-correlation was computed without demeaning, how the smaller samples were chosen, how the %MVC regressor was scaled to unit amplitude, how the C7 segment was bounded in Figure 5 and how the slices were placed in the template.

The author's points on the protocol: it says to pin the version the paper cites, but that version has wrong events and a cut-off image, so 1.1.1 was pinned and the differences shown; the author may add only link claims to the claims file yet must also set `data` and `depends_on`, which was done on 19 claims; it has no rule for a link that can be checked for one hand only, which was called reproduced with the limit recorded; the criterion of `c8-increase-mvc` has no case for an increase in both hands with C8 not the smallest segment, and partial was recorded; the reader section accepts any matching reading where the author section asks for the best supported one, and the author section was followed; it does not rank the authors' files against the paper's text for a method detail, and the files were used for the 14 s blocks; the seed rule does not cover repeated random samples of participants, and 20 draws with 1000 permutations each were used; it offers `not_runnable` for software that cannot be locked but does not say how far a rewrite may go, and the pipeline was rewritten and listed as a deviation; and it is unclear whether an error fixed in a later version keeps its severity, which was rated by its effect in the affected version.

**Summary**

The paper's central finding held up: grasping activated the cervical spinal cord, almost entirely on the side of the grasping hand. Activation was densest in C7 on average but not for the left hand, most likely because the paper does not say how slices were placed in the template. It was more ventral with the idealized task model, as reported, but the force-based model gave an even split only for the left hand. More participants, a second run and smoothing gave more activation, but two runs did not beat nearly doubling the participants, which depends on a cluster setting the paper does not name. The fall in grip strength after hypoxia could not be tested: the values are missing.

## End of run

16 turns, 2 minutes, $1.56 at API prices, result: success.
