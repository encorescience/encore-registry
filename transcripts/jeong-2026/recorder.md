# jeong-2026 · recorder · run 52586115361

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; python tools/readme_row.py jeong-2026; ls transcripts/jeong-2026 summaries | head -60; wc -c attempts/jeong-2026-01.yaml claims/jeong-2026.yaml transcripts/jeong-2026/*
```

**Agent calls Bash**

```bash
cat attempts/jeong-2026-01.yaml
```

```
<persisted-output>
Output too large (38.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/cd50c21b-b753-43f9-bde3-1b75cbf38565/tool-results/bbelqfehz.txt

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

```
<persisted-output>
Output too large (84KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/cd50c21b-b753-43f9-bde3-1b75cbf38565/tool-results/b657utjbh.txt

Preview (first 2KB):
schema_version: 3
id: jeong-2026-01
datasets:
- archive: dryad
  id: v9s4mw78c
  version: '418976'
  doi: 10.5061/dryad.v9s4mw78c
  relation: primary
paper: doi:10.7554/elife.93994
date: 2026-12-29
entry: jeong-2026
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/jeong-2026.yaml; grep -n -B15 -A25 'v9s4mw78c' targets/dandisets.json | head -120
```

```
<persisted-output>
Output too large (76.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/cd50c21b-b753-43f9-bde3-1b75cbf38565/tool-results/bd0mwa22n.txt

Preview (first 2KB):
# Claims for Jeong & Choi, "Population analyses reveal heterogenous encoding in the medial prefrontal
# cortex during naturalistic foraging", eLife, doi:10.7554/elife.93994, tested on DRYAD:v9s4mw78c.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
# protocol as stated in docs/protocol.md (version pilot-20, Reader).
#
# Text read. The version of record, JATS XML from PubMed Central (PMC12768408), in
# paper/10.7554-elife.93994.txt: Results, all figure and figure supplement legends, Discussion,
# Materials and methods. Supplementary file 1 (a Word table of the tests of Figure 6C) was read too.
# No PDF or image was supplied, so values that only a figure shows were not read. The dataset is known
# here by its title and its entry in the paper alone; no data file and no archive file list was opened.
#
# Code read. github.com/knowblesse/Lobster at commit 2b74d2c (2025-12-31), the repository the paper
# links. It holds the ANN regressor (PythonCode/LocationRegression), the naive Bayes classifier
# (PythonCode/EventClassification), the PCA distances (PythonCode/Switching) and the MATLAB scripts for
# events, event vectors, clustering and feature importance (MatlabCode). Three functions that these
# scripts call were deleted from the repository in commit aae953e and were read from its parent
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
for f in transcripts/jeong-2026/*report.md; do echo "== $f"; cat $f; done
```

```
<persisted-output>
Output too large (40.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/cd50c21b-b753-43f9-bde3-1b75cbf38565/tool-results/b7a01w5hd.txt

Preview (first 2KB):
== transcripts/jeong-2026/author-report.md
The attempt on jeong-2026 is finished: 43 claims, with 21 reproduced, 8 partially reproduced, 4 not reproduced and 10 blocked. The entry passes its check, all three notebooks ran in a clean environment, and the handover is built. Nothing is committed.

## 1. Outcomes

| Claim | Outcome | Main result (paper's value) |
|---|---|---|
| fig1s1-withdrawal-times-no-3s-peak | reproduced | at most 57 withdrawals per bin, limit 71.8 |
| fig1s2-behavior-changes-with-lobsterbot | blocked, data_missing | no pre-surgery sessions |
| fig1s2-licks-drop-and-recover | blocked, data_missing | no pre-surgery sessions |
| aw-ew-trial-proportions | blocked, data_missing | recording sessions give 49.6% and 74.4% (65.11, 88.96) |
| recorded-units-pl-il | reproduced | 632, 379 and 253, exact |
| fig2b-few-units-spatial | blocked, methods_underspecified | maps shown |
| fig2d-distance-decoded-above-shuffle | reproduced | 16.85 cm (16.61) |
| fig2d-no-pl-il-difference-distance | reproduced | p = 0.93 |
| fig2s1-ann-against-other-decoders | reproduced | forest 13.6, network 16.9, others 18.3 cm or more |
[... 13 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/cd50c21b-b753-43f9-bde3-1b75cbf38565/tool-results/bbelqfehz.txt"
}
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
[... 573 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/cd50c21b-b753-43f9-bde3-1b75cbf38565/tool-results/b7a01w5hd.txt"
}
```

```
1	== transcripts/jeong-2026/author-report.md
2	The attempt on jeong-2026 is finished: 43 claims, with 21 reproduced, 8 partially reproduced, 4 not reproduced and 10 blocked. The entry passes its check, all three notebooks ran in a clean environment, and the handover is built. Nothing is committed.
3	
4	## 1. Outcomes
5	
6	| Claim | Outcome | Main result (paper's value) |
7	|---|---|---|
8	| fig1s1-withdrawal-times-no-3s-peak | reproduced | at most 57 withdrawals per bin, limit 71.8 |
9	| fig1s2-behavior-changes-with-lobsterbot | blocked, data_missing | no pre-surgery sessions |
10	| fig1s2-licks-drop-and-recover | blocked, data_missing | no pre-surgery sessions |
11	| aw-ew-trial-proportions | blocked, data_missing | recording sessions give 49.6% and 74.4% (65.11, 88.96) |
12	| recorded-units-pl-il | reproduced | 632, 379 and 253, exact |
13	| fig2b-few-units-spatial | blocked, methods_underspecified | maps shown |
14	| fig2d-distance-decoded-above-shuffle | reproduced | 16.85 cm (16.61) |
15	| fig2d-no-pl-il-difference-distance | reproduced | p = 0.93 |
16	| fig2s1-ann-against-other-decoders | reproduced | forest 13.6, network 16.9, others 18.3 cm or more |
17	| fig2e-outbound-inbound-equal | reproduced | p = 0.121; p = 0.027 with the beam break |
18	| door-closed-decoding | reproduced | 11.93 cm (12.14) |
19	| control-decoding-above-shuffle | blocked, data_missing | no control spikes or tracking |
20	| fig2f-control-less-accurate | blocked, data_missing | same |
[... 434 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29000 attempts/jeong-2026-01.yaml
```

```
schema_version: 3
id: jeong-2026-01
datasets:
- archive: dryad
  id: v9s4mw78c
  version: '418976'
  doi: 10.5061/dryad.v9s4mw78c
  relation: primary
paper: doi:10.7554/elife.93994
date: 2026-12-29
entry: jeong-2026
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 450 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 attempts/jeong-2026-01.yaml | head -c 29000
```

```
), the claimed directions with other percentages. Unweighted, Type 1 differs
    (p = 2.4e-08) and Type 2 does not (p = 0.24), also partial. The code's clusters give the four printed
    percentages exactly, with chi2 34.85 for Type 1 and 18.07 for Type 2, which the paper prints the other
    way round. Units of a session and rat are not independent; Type 2 is 25.9% of units in one rat and
    0% in two others. The code's groups match the paper's exactly, so the shortfall is a mismatch between
    the Methods and the code, not a failure of the data. Question for the paper's authors. The Methods
    say merged units take the average response, and groupUnits.m uses average linkage on correlation distance;
    which one gave the figure? The printed counts come exactly from the code.
  deviations:
  - The Methods' clustering is followed, with the pseudo-unit's response averaged over its units (weighted);
    the average over the two merged members (unweighted) and the code's average linkage (groupUnits.m)
    are shown.
  - Head entry is the first lick, the claims file's main reading; the beam break is shown.
- claim: fig5s4-clusters-robust-to-hyperparameters
  outcome: not_reproduced
  notebook: behaviour_and_events.ipynb
  output: claim:fig5s4-clusters-robust-to-hyperparameters
  notes: For head entry the second largest group changes with 10 or 12 clusters at every cutoff (r with
    its main counterpart -0.51 weighted and -0.77 unweighted), so 6 of 12 settings fail. The largest group
    keeps its shape (r at least 0.99), and for head withdrawal every setting passes. With the code's linkage
[... 423 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +58001 attempts/jeong-2026-01.yaml
```

```
93 cm; t = −12.14 against shuffled and −10.34 against the full data (DR 18).
    response: No change needed.
  - claim: control-decoding-above-shuffle
    agrees: true
    outcome: blocked
    reason: The nine control sessions have behaviour only (BE 11).
    response: behaviour_and_events.ipynb now lists the files of every zip by kind and prints the README.
      Outcome kept.
  - claim: fig2f-control-less-accurate
    agrees: true
    outcome: blocked
    reason: Same reason as for the claim before it in the report. The nine control sessions have behaviour
      only (BE 11).
    response: behaviour_and_events.ipynb now lists the files of every zip by kind and prints the README.
      Outcome kept.
  - claim: travel-distance-equal
    agrees: true
    outcome: blocked
    reason: There is no control tracking.
    response: behaviour_and_events.ipynb now lists the files of every zip by kind and prints the README.
[... 497 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/cd50c21b-b753-43f9-bde3-1b75cbf38565/tool-results/bd0mwa22n.txt",
 "allow_large": true
}
```

```
1	# Claims for Jeong & Choi, "Population analyses reveal heterogenous encoding in the medial prefrontal
2	# cortex during naturalistic foraging", eLife, doi:10.7554/elife.93994, tested on DRYAD:v9s4mw78c.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
4	# protocol as stated in docs/protocol.md (version pilot-20, Reader).
5	#
6	# Text read. The version of record, JATS XML from PubMed Central (PMC12768408), in
7	# paper/10.7554-elife.93994.txt: Results, all figure and figure supplement legends, Discussion,
8	# Materials and methods. Supplementary file 1 (a Word table of the tests of Figure 6C) was read too.
9	# No PDF or image was supplied, so values that only a figure shows were not read. The dataset is known
10	# here by its title and its entry in the paper alone; no data file and no archive file list was opened.
11	#
12	# Code read. github.com/knowblesse/Lobster at commit 2b74d2c (2025-12-31), the repository the paper
13	# links. It holds the ANN regressor (PythonCode/LocationRegression), the naive Bayes classifier
14	# (PythonCode/EventClassification), the PCA distances (PythonCode/Switching) and the MATLAB scripts for
15	# events, event vectors, clustering and feature importance (MatlabCode). Three functions that these
16	# scripts call were deleted from the repository in commit aae953e and were read from its parent
17	# (analyticValueExtractor.m, getTimepointFromParsedData.m, generateWholeSessionUnitdata.m);
18	# ConcatAllBehaviors.m was also read at 2e792ed. Statistics were run in Prism and are not in the code.
19	# The repository also holds derived data (MatlabCode/AllUnitData.mat, is6SecAttackData.mat), not opened.
20	#
[... 1343 more lines not kept]
```

**Agent calls Bash**

```bash
grep -rn -i 'v9s4mw78c' targets | cut -c1-600; ls targets; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
print(type(d), list(d)[:5] if isinstance(d,dict) else d[0])
def w(o):
    if isinstance(o,dict):
        if 'v9s4mw78c' in json.dumps({k:v for k,v in o.items() if isinstance(v,str)}): print(o)
        for v in o.values(): w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)
E
cat summaries/README.md; for f in abramson-2023 aimon-2019 aksenov-2026 adams-2017; do echo; echo "== $f"; cat summaries/$f-01.md; done; head -12 docs/pilot-notes/knierim-2000-02.md; ls questions | grep jeong; git status --short
```

```
targets/dryad.json:6930:   "id": "v9s4mw78c",
targets/dryad.json:6932:   "url": "https://datadryad.org/dataset/doi:10.5061/dryad.v9s4mw78c",
targets/dryad.json:6933:   "doi": "10.5061/dryad.v9s4mw78c",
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
<class 'dict'> ['schema_version', 'generated', 'source', 'counts', 'targets']
[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 6922,6965p targets/dryad.json; grep -c catalystneuro targets/dryad.json; grep -n -i "questions/jeong\|catalystneuro" -r entries/jeong-2026/README.md | head; ls docs/pilot-notes/jeong* summaries/jeong* 2>&1
```

```
"relation": "primary_article",
     "resource_type": "JournalArticle",
     "preprint": false
    }
   ],
   "catalystneuro": []
  },
  {
   "id": "v9s4mw78c",
   "name": "Population analyses reveal heterogenous encoding in the medial prefrontal cortex during naturalistic foraging",
   "url": "https://datadryad.org/dataset/doi:10.5061/dryad.v9s4mw78c",
   "doi": "10.5061/dryad.v9s4mw78c",
   "published_version": "418976",
   "version_number": 4,
   "published": "2026-01-14",
   "license": "https://spdx.org/licenses/CC0-1.0.html",
   "asset_count": 5,
   "size_gb": 1.3866,
   "data_standards": [
    "zip"
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/dryad.json'))
print([ (t['id'],t.get('catalystneuro')) for t in d['targets'] if t['id']=='v9s4mw78c'])
E
cat > docs/pilot-notes/jeong-2026-01.md <<'E'
# jeong-2026, Jeong et al. 2026

Twenty-one claims reproduced on the dataset, eight partially and four not
reproduced, and ten are blocked, nine for missing data and one,
`fig2b-few-units-spatial`, because the paper gives no measure of a cohesive
place field. Four outcomes rest on an assumption:
`fig5s2-type1-type2-overlap` and `fig6d-type2-discriminates-aw` on averaging
merged units by number of units, `fig5s1-run-and-stop-no-modulation` on speed
over 1 s windows with a gap of up to 0.5 s before the stop, and
`fig7f-importance-scores-uncorrelated` on Prism's ROUT method for outliers.
`fig7d-event-importance-small` is marked seed sensitive, as only the claim's
own seed of five matches both values. The first verification round agreed with
41 of the 43 outcomes and gave `fig5s2-type1-type2-overlap` and
`fig7d-event-importance-small` as partially reproduced, where the record has
not reproduced and reproduced; the author kept both, the second round agreed
with all 43, and nothing was proposed after it, so there was no third round. It
pins version 418976. The paper, Jeong and Choi, "Population analyses reveal
heterogenous encoding in the medial prefrontal cortex during naturalistic
foraging" (eLife, doi:10.7554/elife.93994), records 632 prelimbic (PL) and
infralimbic (IL) units in five rats that forage under attack by a robot, the
Lobsterbot, and reports that ensembles encode the distance to the robot, less
accurately in three control rats without it, that activity in the encounter
zone (E) is distinct from that in the nest (N) and foraging (F) zones and
predicts avoidance or escape about 6 s ahead, and that overlapping populations
carry both signals. The claims were written from the version of record,
Supplementary file 1 and the paper's code at commit 2b74d2c, without the figure
images, and a check of the claims file corrected ten claims before the attempt.
The decoding, zone, clustering and importance claims could be tested on the 40
Lobsterbot sessions; those on the control group, the behaviour before surgery
and non-navigational behaviour could not. The unit counts match exactly (632,
379 PL and 253 IL). Distance is decoded with an error of 16.85 cm against 16.61
in the paper and 22.60 for the shuffled regressor, and 19.62 cm with folds of
contiguous blocks. The error is lowest in the F-zone (14.07 cm, against 22.90
in N and 20.41 in E), and the centroid distances of Figure 4B give the paper's
Friedman statistic exactly (51.05). Avoidance and escape are told apart with
72.39% accuracy (72.71 in the paper), and all seven windows from -7 to -5 s on
are above shuffled. The clustering claims turn on a mismatch between the
Methods and the code: the claims file follows the Methods, which give
head-entry clusters of 397, 100 and 94 units, while the code's average linkage
gives the printed 366 and 189 exactly. With the code's clusters `fig5b`,
`fig5d`, `fig5s2-type1-type2-overlap`, `type-proportions-pl-il` and `fig5s4`
would be reproduced and `type-no-difference-distance-importance` would not
(ANOVA p = 0.022). The mean head-entry response peaks 275 ms before the first
lick, not about 150, and the head-withdrawal peak is 130 ms wide against a
limit of 125. `fig7f` is not reproduced with r = 0.130 (p = 0.0016), a weak
positive correlation that does not speak for two dedicated groups, and leaving
out the most extreme 1% of units instead gives p = 0.079.
`distance-units-modulated-in-e-zone` gives 69.1% against over 80%, and 41.3% of
units pass the same rule around random times. The network was trained on a
shorter schedule than the code's, so the misses of `fig7b` (median 0.626 cm
against 0.73) and `fig7c` (19.20 cm, 0.12 outside the tolerance around 17.35)
are not settled: by the code's schedule, run on ten sessions, the values would
be about 0.72 and 18.95 cm. Round 1 found that the clustering shortfalls
should be reported as that mismatch and not as a failure of the data, that the
training schedule had not been validated in the outputs, that one session's
clock was not settled and that units sharing spikes had not been followed up;
in reply a notebook of schedule and unit checks was added, which showed spikes,
events and video frames within 3 ms of the recording system's stamps in all 40
sessions. Round 2 found that the shuffled control's 1500 training steps were an
undeclared deviation and that the miss of `fig7b` might come from the schedule;
the first was declared and a further notebook ran the code's schedule for both,
with no outcome changed. The author asked a reader no questions. The first
clean run took 66 minutes, and one development run hit the one-hour command
limit and was restarted. After round 2 a run of the whole entry would have
passed the two-hour limit on a slower machine, so the five notebooks were run
one at a time and all passed, the regressor notebook in 56 minutes, and there
is no whole-entry run stamp.

The nine control sessions (rats 22JAN2, 22JAN3 and 22JAN4) have behaviour files
only, without their spikes (112 units in the paper) or head tracking, so the
Lobsterbot group cannot be compared with controls, which blocks four claims
(major). No session from before surgery is in the dataset, so the behaviour of
Figure 1F and Figure 1-figure supplement 2 cannot be tested (major). Hand
labels of non-navigational behaviour are present for one session of the 21 the
paper used, in a file the README does not mention and that may not be one of
the 21, as it marks 9401 bins outside the N-zone and 7179 inside where the code
notes that labels only hold values inside it (major). In 37 pairs of units of
the same session, 62 units in 20 sessions, over half of the smaller unit's
spikes fall within 0.1 ms of the other's, up to 93%, where the median pair has
0.16%; they may be one cell sorted twice or share artefacts, which the files do
not settle (major). The other findings on the data are minor. 47 of the 632
units fire below 0.5 Hz, which the Methods exclude, though the paper's counts
include them. The head tracking file of #20JUN1-200827-171419_PL ends in 59
rows with frame number 0, which have to be dropped before interpolation. The
deposited classifier vectors were cut from activity smoothed over the whole
session, not within the 2 s window as the Methods say, which barely changes the
accuracy (72.63 against 72.39%). `ParsedData` leaves out 58 trials in 31 of 49
sessions by a rule the README does not give, so its row numbers do not match
those of `Trials`; the paper's `BehavDataParser.m` explains all 58. In the
control sessions the gate closes a median of 7.91 s after the first lick, where
the Methods say 6 s. In the paper, besides the clustering mismatch, the
chi-square values of Type 1 and Type 2 units are exchanged (34.85 belongs to
Type 1 and 18.07 to Type 2), and the 17.35 cm printed for the regressor without
its top 20% of units may be that of its control with random units removed,
which gives 17.50 cm here, as `LocationRegressor_FI.py` and `review_program.m`
order the two columns differently; this fits an exchange and does not prove it.
The code also picks the network's weights by the loss on the test fold, which
the Methods do not mention and which hardly matters here (16.84 cm with the
last step's weights), and for the network without the top units by the test
loss of its control. Six questions are put to the paper's authors: which
clustering made the figures and which event is head entry, how run-and-stop
events were defined, how the 1% of outliers were found, which sessions gave
88.96% and 65.11%, how a cohesive place field was judged, and which network the
17.35 cm belongs to.

The author's points on the protocol: the Dryad guide tells notebooks to read
`/tmp/dryad/...` but the entry check rejects that path, so it was built from
its parts; the protocol says never to read local paths while the guide says to,
and the guide was followed; the network's results shift in the last digits
between library builds and any text edit forces a full re-run, so the
notebooks' written conclusions quoted an earlier pass; it does not say how to
run five seeds when a fit is expensive, and one fold of five was scored for the
four extra network seeds; it has no rule for training too slow to copy, and a
shorter schedule was used and recorded as a deviation; the criterion of `fig7c`
does not cover the case where every test holds but the mean misses, which was
recorded as partial; it does not cover a claim with some readings that can be
run and fail while others need missing data, and `aw-ew-trial-proportions` was
blocked with the ones that ran shown; and the severity table rates a unit
deposited twice as critical, but as duplication is not proven here the finding
was rated major.
E
cat > summaries/jeong-2026-01.md <<'E'
Most of the paper's main findings hold up in this data: rat prefrontal ensembles encode distance to an attacking robot, are most distinct in the encounter zone, and predict avoidance or escape about 6 s ahead. Whether distance decoding worsens without the robot or during non-navigational behavior could not be tested, as control recordings and most behavior labels are not deposited. The two reported cell types matched only in part, because the paper's Methods describe a different clustering from its code, which gives the printed counts exactly. A unit's importance for distance and for avoidance was weakly correlated where the paper reports no correlation, but this depends on an outlier rule the paper does not specify. Both signals survived removing the most important units.
E
wc -w summaries/jeong-2026-01.md; grep -n -i 'rather\|—\|\*\*' docs/pilot-notes/jeong-2026-01.md summaries/jeong-2026-01.md; awk 'length>80' docs/pilot-notes/jeong-2026-01.md; git status --short docs summaries
```

```
[('v9s4mw78c', [])]
124 summaries/jeong-2026-01.md
?? docs/pilot-notes/jeong-2026-01.md
?? summaries/jeong-2026-01.md
```

**Agent calls Bash**

```bash
python - <<'E'
p='summaries/jeong-2026-01.md'; s=open(p).read()
for a,b in [("because the paper's Methods describe a different clustering from its code, which gives the printed counts exactly","because the Methods describe a different clustering from the authors' code, which gives the printed counts"),
 ("where the paper reports no correlation, but this depends on an outlier rule the paper does not specify","where the paper reports none, but this depends on an unspecified outlier rule")]:
    assert a in s; s=s.replace(a,b)
open(p,'w').write(s)
p='docs/pilot-notes/jeong-2026-01.md'; s=open(p).read()
a="""are not settled: by the code's schedule, run on ten sessions, the values would
be about 0.72 and 18.95 cm. Round 1 found that the clustering shortfalls
"""
b="""are not settled: by the code's schedule, run on ten sessions, the values would
be about 0.72 and 18.95 cm, though the 95th percentile of `fig7b`, now within
tolerance, would then miss. Round 1 found that the clustering shortfalls
"""
assert a in s; open(p,'w').write(s.replace(a,b))
E
wc -w summaries/jeong-2026-01.md; cat docs/pilot-notes/jeong-2026-01.md summaries/jeong-2026-01.md; git status --short docs summaries; git diff --stat
```

```
118 summaries/jeong-2026-01.md
# jeong-2026, Jeong et al. 2026

Twenty-one claims reproduced on the dataset, eight partially and four not
reproduced, and ten are blocked, nine for missing data and one,
`fig2b-few-units-spatial`, because the paper gives no measure of a cohesive
place field. Four outcomes rest on an assumption:
`fig5s2-type1-type2-overlap` and `fig6d-type2-discriminates-aw` on averaging
merged units by number of units, `fig5s1-run-and-stop-no-modulation` on speed
over 1 s windows with a gap of up to 0.5 s before the stop, and
`fig7f-importance-scores-uncorrelated` on Prism's ROUT method for outliers.
`fig7d-event-importance-small` is marked seed sensitive, as only the claim's
own seed of five matches both values. The first verification round agreed with
41 of the 43 outcomes and gave `fig5s2-type1-type2-overlap` and
`fig7d-event-importance-small` as partially reproduced, where the record has
not reproduced and reproduced; the author kept both, the second round agreed
with all 43, and nothing was proposed after it, so there was no third round. It
pins version 418976. The paper, Jeong and Choi, "Population analyses reveal
heterogenous encoding in the medial prefrontal cortex during naturalistic
foraging" (eLife, doi:10.7554/elife.93994), records 632 prelimbic (PL) and
[... 105 more lines not kept]
```

**Agent**

I wrote the notes and the summary. Nothing is committed, and I changed no other file. The summary is five sentences and 118 words.

- **CatalystNeuro:** `targets/dandisets.json` has no entry for this Dryad dataset. Its entry in `targets/dryad.json` has an empty `catalystneuro` field, so the notes leave out the conversion sentence.
- **Late-round numbers:** where the author's first report and the final record differ slightly, the notes use the record's values (for example 19.20 cm for `fig7c`, not 19.19).

## `docs/pilot-notes/jeong-2026-01.md`

# jeong-2026, Jeong et al. 2026

Twenty-one claims reproduced on the dataset, eight partially and four not reproduced, and ten are blocked, nine for missing data and one, `fig2b-few-units-spatial`, because the paper gives no measure of a cohesive place field. Four outcomes rest on an assumption: `fig5s2-type1-type2-overlap` and `fig6d-type2-discriminates-aw` on averaging merged units by number of units, `fig5s1-run-and-stop-no-modulation` on speed over 1 s windows with a gap of up to 0.5 s before the stop, and `fig7f-importance-scores-uncorrelated` on Prism's ROUT method for outliers. `fig7d-event-importance-small` is marked seed sensitive, as only the claim's own seed of five matches both values. The first verification round agreed with 41 of the 43 outcomes and gave `fig5s2-type1-type2-overlap` and `fig7d-event-importance-small` as partially reproduced, where the record has not reproduced and reproduced; the author kept both, the second round agreed with all 43, and nothing was proposed after it, so there was no third round. It pins version 418976. The paper, Jeong and Choi, "Population analyses reveal heterogenous encoding in the medial prefrontal cortex during naturalistic foraging" (eLife, doi:10.7554/elife.93994), records 632 prelimbic (PL) and infralimbic (IL) units in five rats that forage under attack by a robot, the Lobsterbot, and reports that ensembles encode the distance to the robot, less accurately in three control rats without it, that activity in the encounter zone (E) is distinct from that in the nest (N) and foraging (F) zones and predicts avoidance or escape about 6 s ahead, and that overlapping populations carry both signals. The claims were written from the version of record, Supplementary file 1 and the paper's code at commit 2b74d2c, without the figure images, and a check of the claims file corrected ten claims before the attempt. The decoding, zone, clustering and importance claims could be tested on the 40 Lobsterbot sessions; those on the control group, the behaviour before surgery and non-navigational behaviour could not. The unit counts match exactly (632, 379 PL and 253 IL). Distance is decoded with an error of 16.85 cm against 16.61 in the paper and 22.60 for the shuffled regressor, and 19.62 cm with folds of contiguous blocks. The error is lowest in the F-zone (14.07 cm, against 22.90 in N and 20.41 in E), and the centroid distances of Figure 4B give the paper's Friedman statistic exactly (51.05). Avoidance and escape are told apart with 72.39% accuracy (72.71 in the paper), and all seven windows from -7 to -5 s on are above shuffled. The clustering claims turn on a mismatch between the Methods and the code: the claims file follows the Methods, which give head-entry clusters of 397, 100 and 94 units, while the code's average linkage gives the printed 366 and 189 exactly. With the code's clusters `fig5b`, `fig5d`, `fig5s2-type1-type2-overlap`, `type-proportions-pl-il` and `fig5s4` would be reproduced and `type-no-difference-distance-importance` would not (ANOVA p = 0.022). The mean head-entry response peaks 275 ms before the first lick, not about 150, and the head-withdrawal peak is 130 ms wide against a limit of 125. `fig7f` is not reproduced with r = 0.130 (p = 0.0016), a weak positive correlation that does not speak for two dedicated groups, and leaving out the most extreme 1% of units instead gives p = 0.079. `distance-units-modulated-in-e-zone` gives 69.1% against over 80%, and 41.3% of units pass the same rule around random times. The network was trained on a shorter schedule than the code's, so the misses of `fig7b` (median 0.626 cm against 0.73) and `fig7c` (19.20 cm, 0.12 outside the tolerance around 17.35) are not settled: by the code's schedule, run on ten sessions, the values would be about 0.72 and 18.95 cm, though the 95th percentile of `fig7b`, now within tolerance, would then miss. Round 1 found that the clustering shortfalls should be reported as that mismatch and not as a failure of the data, that the training schedule had not been validated in the outputs, that one session's clock was not settled and that units sharing spikes had not been followed up; in reply a notebook of schedule and unit checks was added, which showed spikes, events and video frames within 3 ms of the recording system's stamps in all 40 sessions. Round 2 found that the shuffled control's 1500 training steps were an undeclared deviation and that the miss of `fig7b` might come from the schedule; the first was declared and a further notebook ran the code's schedule for both, with no outcome changed. The author asked a reader no questions. The first clean run took 66 minutes, and one development run hit the one-hour command limit and was restarted. After round 2 a run of the whole entry would have passed the two-hour limit on a slower machine, so the five notebooks were run one at a time and all passed, the regressor notebook in 56 minutes, and there is no whole-entry run stamp.

The nine control sessions (rats 22JAN2, 22JAN3 and 22JAN4) have behaviour files only, without their spikes (112 units in the paper) or head tracking, so the Lobsterbot group cannot be compared with controls, which blocks four claims (major). No session from before surgery is in the dataset, so the behaviour of Figure 1F and Figure 1-figure supplement 2 cannot be tested (major). Hand labels of non-navigational behaviour are present for one session of the 21 the paper used, in a file the README does not mention and that may not be one of the 21, as it marks 9401 bins outside the N-zone and 7179 inside where the code notes that labels only hold values inside it (major). In 37 pairs of units of the same session, 62 units in 20 sessions, over half of the smaller unit's spikes fall within 0.1 ms of the other's, up to 93%, where the median pair has 0.16%; they may be one cell sorted twice or share artefacts, which the files do not settle (major). The other findings on the data are minor. 47 of the 632 units fire below 0.5 Hz, which the Methods exclude, though the paper's counts include them. The head tracking file of #20JUN1-200827-171419_PL ends in 59 rows with frame number 0, which have to be dropped before interpolation. The deposited classifier vectors were cut from activity smoothed over the whole session, not within the 2 s window as the Methods say, which barely changes the accuracy (72.63 against 72.39%). `ParsedData` leaves out 58 trials in 31 of 49 sessions by a rule the README does not give, so its row numbers do not match those of `Trials`; the paper's `BehavDataParser.m` explains all 58. In the control sessions the gate closes a median of 7.91 s after the first lick, where the Methods say 6 s. In the paper, besides the clustering mismatch, the chi-square values of Type 1 and Type 2 units are exchanged (34.85 belongs to Type 1 and 18.07 to Type 2), and the 17.35 cm printed for the regressor without its top 20% of units may be that of its control with random units removed, which gives 17.50 cm here, as `LocationRegressor_FI.py` and `review_program.m` order the two columns differently; this fits an exchange and does not prove it. The code also picks the network's weights by the loss on the test fold, which the Methods do not mention and which hardly matters here (16.84 cm with the last step's weights), and for the network without the top units by the test loss of its control. Six questions are put to the paper's authors: which clustering made the figures and which event is head entry, how run-and-stop events were defined, how the 1% of outliers were found, which sessions gave 88.96% and 65.11%, how a cohesive place field was judged, and which network the 17.35 cm belongs to.

The author's points on the protocol: the Dryad guide tells notebooks to read `/tmp/dryad/...` but the entry check rejects that path, so it was built from its parts; the protocol says never to read local paths while the guide says to, and the guide was followed; the network's results shift in the last digits between library builds and any text edit forces a full re-run, so the notebooks' written conclusions quoted an earlier pass; it does not say how to run five seeds when a fit is expensive, and one fold of five was scored for the four extra network seeds; it has no rule for training too slow to copy, and a shorter schedule was used and recorded as a deviation; the criterion of `fig7c` does not cover the case where every test holds but the mean misses, which was recorded as partial; it does not cover a claim with some readings that can be run and fail while others need missing data, and `aw-ew-trial-proportions` was blocked with the ones that ran shown; and the severity table rates a unit deposited twice as critical, but as duplication is not proven here the finding was rated major.

## `summaries/jeong-2026-01.md`

Most of the paper's main findings hold up in this data: rat prefrontal ensembles encode distance to an attacking robot, are most distinct in the encounter zone, and predict avoidance or escape about 6 s ahead. Whether distance decoding worsens without the robot or during non-navigational behavior could not be tested, as control recordings and most behavior labels are not deposited. The two reported cell types matched only in part, because the Methods describe a different clustering from the authors' code, which gives the printed counts. A unit's importance for distance and for avoidance was weakly correlated where the paper reports none, but this depends on an unspecified outlier rule. Both signals survived removing the most important units.

## End of run

15 turns, 2 minutes, $1.34 at API prices, result: success.
