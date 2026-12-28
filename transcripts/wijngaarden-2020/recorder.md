# wijngaarden-2020 · recorder · run 52032135378

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; python tools/readme_row.py wijngaarden-2020; ls -la transcripts/wijngaarden-2020 summaries | head -60; wc attempts/wijngaarden-2020-01.yaml claims/wijngaarden-2020.yaml transcripts/wijngaarden-2020/*report.md; grep -n -B12 -A25 '8cz8w9gnj' targets/dandisets.json
```

**Agent calls Read**

```json
{
 "file_path": "attempts/wijngaarden-2020-01.yaml"
}
```

```
<persisted-output>
Output too large (40.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f525fa30-f652-4e26-b745-a93d5d780293/tool-results/begyrmow2.txt

Preview (first 2KB):
== docs/pilot-notes/adams-2017-01.md
# adams-2017, Adams et al. 2017

Three claims reproduced on the dataset and seven not reproduced; the four
claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
`with_inputs`) are counted apart, with one reproduced and three not
reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
`table3-analysis-subset`, that a PD participant with an empty Impact field
counts as Mild, and `individual-features-unreliable` and
`under-400-words-sufficient`, on the readings and cleaning used where the
criterion fixes only the evaluation scheme. The first verification round
agreed with 14 of the 15 outcomes and gave `group-b-subset` as blocked where
the record had not reproduced; the author took it. The second round agreed
with all 15, and nothing was proposed after it, so there was no third round.
It pins version 1.0.0, the only version. The paper, Adams, "High-accuracy
[... 14 more lines not kept]
```

```
1	schema_version: 3
2	id: wijngaarden-2020-01
3	datasets:
4	  - archive: dryad
5	    id: 8cz8w9gnj
6	    version: '89894'
7	    doi: 10.5061/dryad.8cz8w9gnj
8	    relation: primary
9	paper: doi:10.7554/elife.59816
10	date: 2026-12-25
11	entry: wijngaarden-2020
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1975 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/wijngaarden-2020.yaml"
}
```

```
1	# Claims for van Wijngaarden, Babl & Ito (2020), "Entorhinal-retrosplenial circuits for
2	# allocentric-egocentric transformation of boundary coding", eLife 9:e59816.
3	#
4	# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub
5	# Actions"), 2026-12-25, protocol as stated in docs/protocol.md.
6	#
7	# Text read: the version of record, full text from PubMed Central (JATS XML, PMC7609058), with
8	# the Methods and the legends of all figure supplements. The images of the figures were not
9	# available (no PDF was supplied), so numbers printed only inside a figure (the Venn counts of
10	# Figure 1, figure supplement 2C and the proportions of Figure 6B, for example) were not read.
11	#
12	# Dataset: the paper names one deposit for its raw data, Dryad doi:10.5061/dryad.8cz8w9gnj. Its
13	# title and its description on the archive (abstract, methods and usage notes, which name the
14	# deposited variables) were read; no data file was opened or listed. The criteria below follow
15	# the paper and were not fitted to that description.
16	#
17	# Code: the paper links no analysis code of its own. It links two tools. KiloSort is the spike
18	# sorter. EMDeBruijn (github.com/dkoslicki/EMDeBruijn, commit c745c94) is the wrapper of the
19	# FastEMD code used for the Earth Mover's Distance; RunEMDeBruijn.m and the FastEMD README, help
20	# text and first demo were read. They take the ground distance matrix as an input, so they do not
[... 2278 more lines not kept]
```

**Agent calls Bash**

```bash
for f in transcripts/wijngaarden-2020/*report.md; do echo "=== $f"; cat $f; done
```

```
<persisted-output>
Output too large (43.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f525fa30-f652-4e26-b745-a93d5d780293/tool-results/buhetvhyx.txt

Preview (first 2KB):
=== transcripts/wijngaarden-2020/author-report.md
The attempt on `wijngaarden-2020` is finished. Of 71 claims, 11 were tested: 7 reproduced (3 resting on an assumption), 2 partially reproduced and 2 not reproduced. The other 60 are blocked because the deposit lacks what they need. The entry locks, passes its checks with 0 errors and runs from a clean environment. The handover package is built, and nothing is committed.

## 1. Outcomes

| Claim | Outcome | Result (paper) |
|---|---|---|
| `fig1e-border-cell-fraction` | Not reproduced | 543 of 6827 cells, 7.95% (485 of 5415, 9.0%; tolerance starts at 8.1%) |
| `figs1-2d-emd-independent-of-rate` | Reproduced | r = 0.028, p = 0.51 (0.037, 0.42) |
| `figs1-2e-emd-against-distance` | Partially reproduced | r = 0.265, Spearman 0.223 (0.17) |
| `figs1-2c-border-score-misses-cells` | Reproduced | 44.9% pass in either recording, 25.2% in both (bound is half) |
| `fig1g-rate-not-different` | Reproduced, assumed | p = 0.37; the other reading of the 0.5 Hz rule gives p = 0.032 |
| `fig1h-spatial-correlation-higher` | Partially reproduced | 0.519 and 0.192 (0.52 and 0.20); the second is just outside tolerance |
| `figs4-1a-egocentric-fraction` | Reproduced | 37.9% (39.2%) |
| `figs4-1a-tuned-cells-with-distance` | Not reproduced | 22.2% of 927 tuned cells (28.5% of 666) |
| `fig4j-distance-tuning` | Reproduced | Peak at 2 cm (5 ± 4 cm) |
[... 13 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f525fa30-f652-4e26-b745-a93d5d780293/tool-results/begyrmow2.txt"
}
```

```
1	== docs/pilot-notes/adams-2017-01.md
2	# adams-2017, Adams et al. 2017
3	
4	Three claims reproduced on the dataset and seven not reproduced; the four
5	claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
6	`with_inputs`) are counted apart, with one reproduced and three not
7	reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
8	is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
9	`table3-analysis-subset`, that a PD participant with an empty Impact field
10	counts as Mild, and `individual-features-unreliable` and
11	`under-400-words-sufficient`, on the readings and cleaning used where the
12	criterion fixes only the evaluation scheme. The first verification round
13	agreed with 14 of the 15 outcomes and gave `group-b-subset` as blocked where
14	the record had not reproduced; the author took it. The second round agreed
15	with all 15, and nothing was proposed after it, so there was no third round.
16	It pins version 1.0.0, the only version. The paper, Adams, "High-accuracy
17	detection of early Parkinson's Disease using multiple characteristics of
18	finger movement while typing" (PLoS ONE 12(11):e0188226), computes 27 hold
19	time and latency features from keystrokes that 217 people with and without
20	PD logged at home with the Tappy app, passes them through LDA and an
[... 563 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f525fa30-f652-4e26-b745-a93d5d780293/tool-results/buhetvhyx.txt"
}
```

```
1	=== transcripts/wijngaarden-2020/author-report.md
2	The attempt on `wijngaarden-2020` is finished. Of 71 claims, 11 were tested: 7 reproduced (3 resting on an assumption), 2 partially reproduced and 2 not reproduced. The other 60 are blocked because the deposit lacks what they need. The entry locks, passes its checks with 0 errors and runs from a clean environment. The handover package is built, and nothing is committed.
3	
4	## 1. Outcomes
5	
6	| Claim | Outcome | Result (paper) |
7	|---|---|---|
8	| `fig1e-border-cell-fraction` | Not reproduced | 543 of 6827 cells, 7.95% (485 of 5415, 9.0%; tolerance starts at 8.1%) |
9	| `figs1-2d-emd-independent-of-rate` | Reproduced | r = 0.028, p = 0.51 (0.037, 0.42) |
10	| `figs1-2e-emd-against-distance` | Partially reproduced | r = 0.265, Spearman 0.223 (0.17) |
11	| `figs1-2c-border-score-misses-cells` | Reproduced | 44.9% pass in either recording, 25.2% in both (bound is half) |
12	| `fig1g-rate-not-different` | Reproduced, assumed | p = 0.37; the other reading of the 0.5 Hz rule gives p = 0.032 |
13	| `fig1h-spatial-correlation-higher` | Partially reproduced | 0.519 and 0.192 (0.52 and 0.20); the second is just outside tolerance |
14	| `figs4-1a-egocentric-fraction` | Reproduced | 37.9% (39.2%) |
15	| `figs4-1a-tuned-cells-with-distance` | Not reproduced | 22.2% of 927 tuned cells (28.5% of 666) |
16	| `fig4j-distance-tuning` | Reproduced | Peak at 2 cm (5 ± 4 cm) |
17	| `fig4i-hemispheric-bias` | Reproduced, assumed | Left −127°, right 40° (−114°, 41°) |
18	| `fig4g-border-cells-keep-direction` | Reproduced, assumed | Median shift −22.5°, p = 0.077, n = 27 |
19	
20	| Blocked claims | Reason | Count |
[... 461 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i -A25 'dryad.8cz8w9gnj\|8cz8w9gnj\|59816' targets/dandisets.json | cut -c1-600 | head -60; ls targets; grep -rli 8cz8w9gnj targets; head -1 docs/pilot-notes/beest-2019-01.md docs/pilot-notes/brinke-2017-01.md docs/pilot-notes/knierim-2000-02.md; cat summaries/README.md summaries/beest-2019-01.md summaries/alonso-2020-01.md summaries/aimon-2019-01.md; cat questions/wijngaarden-2020.yaml; git status --short
```

```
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
targets/dryad.json
==> docs/pilot-notes/beest-2019-01.md <==
# beest-2019, van Beest et al. 2019

[... 47 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
print(type(d), list(d)[:5] if isinstance(d,dict) else d[0])
def f(o,p=''):
    if isinstance(o,dict):
        if any('8cz8w9gnj' in str(v).lower() for v in o.values() if not isinstance(v,(dict,list))) or '8cz8w9gnj' in p.lower(): print(p,json.dumps(o)[:2500]); return
        for k,v in o.items(): f(v,p+'/'+str(k))
    elif isinstance(o,list):
        for i,v in enumerate(o): f(v,p+'/'+str(i))
f(d)
E
```

```
<class 'dict'> ['schema_version', 'generated', 'source', 'counts', 'targets']
```

**Agent calls Bash**

```bash
grep -n -A25 '8cz8w9gnj' targets/dryad.json | cut -c1-500 | head -50; grep -ci catalystneuro targets/dryad.json; grep -c '"catalystneuro"' targets/dandisets.json; wc -w docs/pilot-notes/{adams-2017-01,aimon-2019-01,alasfour-2024-01,allen-2026-01,alonso-2020-01}.md
```

```
3904:   "id": "8cz8w9gnj",
3905-   "name": "Entorhinal-retrosplenial circuits for allocentric-egocentric transformation of boundary coding",
3906:   "url": "https://datadryad.org/dataset/doi:10.5061/dryad.8cz8w9gnj",
3907:   "doi": "10.5061/dryad.8cz8w9gnj",
3908-   "published_version": "89894",
3909-   "version_number": 5,
3910-   "published": "2020-11-02",
3911-   "license": "https://spdx.org/licenses/CC0-1.0.html",
3912-   "asset_count": 1,
3913-   "size_gb": 0.1252,
3914-   "data_standards": [
3915-    "mat"
3916-   ],
3917-   "files": [
3918-    {
3919-     "path": "data_share.mat",
3920-     "size": 125211713,
3921-     "file_id": 471069,
3922-     "sha256": "b3d3fbc670c3179c64e9df070f978d948f8733253f0ad591fbf703da2e39014b"
3923-    }
[... 17 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "targets/dryad.json",
 "offset": 3900,
 "limit": 65
}
```

```
3900	   ],
3901	   "catalystneuro": []
3902	  },
3903	  {
3904	   "id": "8cz8w9gnj",
3905	   "name": "Entorhinal-retrosplenial circuits for allocentric-egocentric transformation of boundary coding",
3906	   "url": "https://datadryad.org/dataset/doi:10.5061/dryad.8cz8w9gnj",
3907	   "doi": "10.5061/dryad.8cz8w9gnj",
3908	   "published_version": "89894",
3909	   "version_number": 5,
3910	   "published": "2020-11-02",
3911	   "license": "https://spdx.org/licenses/CC0-1.0.html",
3912	   "asset_count": 1,
3913	   "size_gb": 0.1252,
3914	   "data_standards": [
3915	    "mat"
3916	   ],
3917	   "files": [
3918	    {
3919	     "path": "data_share.mat",
[... 45 more lines not kept]
```

**Agent calls Grep**

```json
{
 "pattern": "catalystneuro",
 "path": "targets/dryad.json",
 "output_mode": "content",
 "head_limit": 5
}
```

```
62:   "catalystneuro": []
117:   "catalystneuro": []
184:   "catalystneuro": []
526:   "catalystneuro": []
590:   "catalystneuro": []

[Showing results with pagination = limit: 5]
```

**Agent**

The target entry turned out to be in `targets/dryad.json`, not `dandisets.json`. Its `catalystneuro` field is empty, so the CatalystNeuro sentence doesn't apply. I'm writing both files now.

**Agent calls Bash**

```bash
cat > docs/pilot-notes/wijngaarden-2020-01.md <<'E'
# wijngaarden-2020, van Wijngaarden et al. 2020

Six claims reproduced on the dataset, three partially, one not reproduced and 61
blocked, 43 for missing data and 18 for insufficient metadata. Three outcomes
rest on an assumption: `fig1e-border-cell-fraction`, that only the first
recording is regular on seven days without a `spatialCorr`;
`fig1g-rate-not-different`, that the 0.5 Hz criterion applies to an average over
recordings; and `fig4g-border-cells-keep-direction`, that recordings 1 and 2 of
rat 167 are the rotation sessions. The first verification round agreed with 70
of the 71 outcomes and gave `fig4i-hemispheric-bias` as partially reproduced
where the record had reproduced; in reply the author took that and moved
`fig1e-border-cell-fraction` from not reproduced to partially reproduced. The
second round agreed with 69 and would have recorded `fig1g-rate-not-different`
and `fig4i-hemispheric-bias` as not reproduced; the author kept the first, with
the disagreement recorded, and proposed blocked for the second, and a third
round reviewed that one claim and agreed. It pins version 89894. The paper, van
Wijngaarden, Babl and Ito, "Entorhinal-retrosplenial circuits for
allocentric-egocentric transformation of boundary coding" (eLife 9:e59816),
reports border cells in the retrosplenial cortex (RSC) of rats, found with an
Earth Mover's Distance (EMD) score to a boundary template, that fire near walls
and added walls but not objects, keep their tuning in darkness, are tuned to the
egocentric direction of the wall with a contralateral bias, depend on input from
the medial entorhinal cortex (MEC) but not the reverse, and fire before the
animal's turns. The claims were written from the version of record without its
figures; the paper links no analysis code of its own. The dataset is one file of
summary measures per neuron for the eight RSC rats, so only claims on the regular
sessions, and one on the rotation, could be tested. With the printed cut-off of
0.191, 594 of 6827 neurons (8.70%) are border cells against 485 of 5415 (9.0%),
so the percentage is within tolerance and both counts are too high; with both
recordings of the seven days regular it is 7.95%, which would be not reproduced,
and the paper's counts are nearer to that reading. The EMD score is unrelated to
firing rate (r = 0.029, p = 0.49), 39.4% of border cells have egocentric tuning
(39.2% in the paper), and preferred distances peak at 2 cm, or 4 cm with the
other bin step. The original border score finds 41.8% of the border cells in
either recording, below the criterion's half, though more than half in four of
eight rats. Border and other cells do not differ in rate at p = 0.065 on the rate
over the day and 0.119 on the mean over the regular recordings, but p is 0.003
when the 0.5 Hz criterion is applied in each recording. Map correlations are
0.519 for border cells and 0.192 for others against 0.52 and 0.20, the second
just outside its tolerance, and the EMD score correlates with preferred distance
at r = 0.273 against 0.17. `figs4-1a-tuned-cells-with-distance` is not
reproduced, with 23.2% of 1008 tuned cells being border cells against 28.5% of
666. In the inferred rotation sessions the preferred direction shifts by a median
of -22.5 degrees (p = 0.077 against alpha 0.013, n = 27), a weak test, as only
37% of cells keep it within one angle row even between the two regular sessions.
The hemispheric bias is reproduced in one of sixteen readings of the map axes,
partially in three and not reproduced in twelve, so it is blocked. The added
wall, object, darkness, drop edge and whisker trimming claims are blocked as
their sessions are not labelled, and the inactivation, MEC, barrel field,
decoding and motion claims as their data are not deposited. Round 1 found that
the reading with only the first recording regular on the seven days had not been
run, that the border score pooled the wall distance over fields and that the axis
of the boundary maps was assumed partly from the result under test; all three
were addressed. Round 2 found evidence against the choice on the seven days that
the notebook did not discuss, two passages on the 0.5 Hz criterion that it did
not cite, and sentences the outputs did not support, which were added or
corrected, and one question on that criterion went to a reader in
`questions/wijngaarden-2020.yaml`. The author's session took about 25 minutes,
and the notebook ran in about 41 s at first and 56 s at the end. One exploratory
script crashed on neurons silent in a recording, which exposed the zero scores
described below.

The paper says its raw data are deposited here, but the file has no spike times,
positions, head directions, waveforms or cluster quality, and the MEC, barrel
field, DREADDs, optogenetic and laser control recordings are absent, so most of
the findings of Figures 5 and 6 and every shuffled null distribution cannot be
tested (major). Recordings are not labelled with their condition: 48 of 82 days
have recordings beyond the first and last regular ones, and nothing says which
are the added wall, object, darkness, drop edge, rotation, whisker trimming or
novel room sessions, or which are regular; the regular pair can be recovered from
`spatialCorr` on 75 days (major). The file holds 6827 neurons where the paper
reports 5415 from the same number of rats and days, with nothing marking the 5415
and no exclusion tried giving that count (major). The axes of `borderMap` are
undocumented and differ from the Methods, with 16 directions 22.5 degrees apart
where the paper has 20 degree bins and a distance step of about 2 cm where it has
4 cm, and neither the row that is straight ahead nor the sense of the angles is
stated, so contralateral and ipsilateral preferences cannot be told apart
(major). `spatialCorr` is missing for all 434 neurons of rat 224 on day 11 and
rats 293 and 294 on days 5 to 7, days that probably had only one regular session;
the finding was raised from minor to major in round 1, as it decides
`fig1e-border-cell-fraction`. Recordings a day does not have are filled with
zeros (2957 entries), and 18 of 28 entries of neurons silent in a real recording
also have an EMD score of 0, which reads as a perfect border cell unless entries
with a rate of 0 are dropped (minor). In the paper, the Methods say all values
are medians, but the printed rates of border and other cells (2.97 and 3.25 Hz)
are near the means of the deposited rates (2.68 and 2.92 Hz) and far from their
medians (1.70 and 1.58 Hz). The questions put to the paper's authors are which
ground distance and scaling give the EMD scores, as the deposited ones follow the
Euclidean distance divided by about 18.5 bins; how the 0.5 Hz criterion is
applied; from which recording the preferred direction and distance are taken;
which rats and recordings are the rotation sessions; which recordings were
regular on the seven days; and which angle each row of `borderMap` stands for and
in which sense angles grow, whose answer would let the hemispheric bias be tested
without new data.

The author's points on the protocol: a claim that depends on a blocked claim must
be blocked too, which would have blocked nearly everything through
`fig1e-null-cutoff`, and the dependents were tested with the printed cut-off as a
deviation; the Dryad guide tells notebooks to read a `/tmp` path that the entry
check rejects and the protocol forbids, and the path was built from parts; it
does not say when an unlabelled condition may be inferred from the data, and the
rotation sessions were inferred but not the wall or object sessions, where it
would have been circular; it has no rule for a comparison with only one side
deposited, and the RSC against MEC claims were blocked with the RSC numbers in
the notes; it has no rule for a criterion where one reading cannot be run and the
other is clearly wrong, and `figs4-1d-far-templates` was blocked with the reading
that ran shown; a percentage can miss its tolerance only because the deposit
holds a different set of cells, and the criterion was applied as written; and the
clock check cannot be done on a deposit without time series.
E
cat > summaries/wijngaarden-2020-01.md <<'E'
The basic description of border cells in the retrosplenial cortex largely held up in this data: 8.7% of neurons qualified against 9.0% in the paper, most preferred distances close to the wall, and a similar share had egocentric tuning. Their egocentric direction also stayed put when the arena was rotated, in a weak test on sessions inferred from the maps. Responses to added walls, objects, darkness and wall removal could not be tested, as the recordings are not labelled by condition. The contralateral bias could not be tested either, as the map angles are undocumented. The dependence on entorhinal input and the firing before turns could not be tested, as the inactivation recordings, spike times and positions are not in the dataset.
E
wc -w summaries/wijngaarden-2020-01.md docs/pilot-notes/wijngaarden-2020-01.md; grep -nwi 'rather\|—' summaries/wijngaarden-2020-01.md docs/pilot-notes/wijngaarden-2020-01.md; awk 'length>82' docs/pilot-notes/wijngaarden-2020-01.md; git status --short docs summaries
```

```
122 summaries/wijngaarden-2020-01.md
1380 docs/pilot-notes/wijngaarden-2020-01.md
1502 total
?? docs/pilot-notes/wijngaarden-2020-01.md
?? summaries/wijngaarden-2020-01.md
```

**Agent**

The summary is 122 words and the limit is under 120, so I'm trimming it.

**Agent calls Bash**

```bash
cat > summaries/wijngaarden-2020-01.md <<'E'
The basic description of border cells in the retrosplenial cortex largely held up in this data: 8.7% of neurons qualified against 9.0% in the paper, most fired close to the wall, and a similar share had egocentric tuning. Their egocentric direction also stayed put when the arena was rotated, in a weak test on sessions inferred from the maps. Responses to added walls, objects, darkness and wall removal could not be tested, as recordings are not labelled by condition. Nor could the contralateral bias, as the map angles are undocumented. The dependence on entorhinal input and the firing before turns could not be tested, as the inactivation recordings, spike times and positions are not in the dataset.
E
wc -w summaries/wijngaarden-2020-01.md; git status --short docs summaries
```

```
117 summaries/wijngaarden-2020-01.md
?? docs/pilot-notes/wijngaarden-2020-01.md
?? summaries/wijngaarden-2020-01.md
```

**Agent**

# wijngaarden-2020, van Wijngaarden et al. 2020

Six claims reproduced on the dataset, three partially, one not reproduced and 61 blocked, 43 for missing data and 18 for insufficient metadata. Three outcomes rest on an assumption: `fig1e-border-cell-fraction`, that only the first recording is regular on seven days without a `spatialCorr`; `fig1g-rate-not-different`, that the 0.5 Hz criterion applies to an average over recordings; and `fig4g-border-cells-keep-direction`, that recordings 1 and 2 of rat 167 are the rotation sessions. The first verification round agreed with 70 of the 71 outcomes and gave `fig4i-hemispheric-bias` as partially reproduced where the record had reproduced; in reply the author took that and moved `fig1e-border-cell-fraction` from not reproduced to partially reproduced. The second round agreed with 69 and would have recorded `fig1g-rate-not-different` and `fig4i-hemispheric-bias` as not reproduced; the author kept the first, with the disagreement recorded, and proposed blocked for the second, and a third round reviewed that one claim and agreed. It pins version 89894. The paper, van Wijngaarden, Babl and Ito, "Entorhinal-retrosplenial circuits for allocentric-egocentric transformation of boundary coding" (eLife 9:e59816), reports border cells in the retrosplenial cortex (RSC) of rats, found with an Earth Mover's Distance (EMD) score to a boundary template, that fire near walls and added walls but not objects, keep their tuning in darkness, are tuned to the egocentric direction of the wall with a contralateral bias, depend on input from the medial entorhinal cortex (MEC) but not the reverse, and fire before the animal's turns. The claims were written from the version of record without its figures; the paper links no analysis code of its own. The dataset is one file of summary measures per neuron for the eight RSC rats, so only claims on the regular sessions, and one on the rotation, could be tested. With the printed cut-off of 0.191, 594 of 6827 neurons (8.70%) are border cells against 485 of 5415 (9.0%), so the percentage is within tolerance and both counts are too high; with both recordings of the seven days regular it is 7.95%, which would be not reproduced, and the paper's counts are nearer to that reading. The EMD score is unrelated to firing rate (r = 0.029, p = 0.49), 39.4% of border cells have egocentric tuning (39.2% in the paper), and preferred distances peak at 2 cm, or 4 cm with the other bin step. The original border score finds 41.8% of the border cells in either recording, below the criterion's half, though more than half in four of eight rats. Border and other cells do not differ in rate at p = 0.065 on the rate over the day and 0.119 on the mean over the regular recordings, but p is 0.003 when the 0.5 Hz criterion is applied in each recording. Map correlations are 0.519 for border cells and 0.192 for others against 0.52 and 0.20, the second just outside its tolerance, and the EMD score correlates with preferred distance at r = 0.273 against 0.17. `figs4-1a-tuned-cells-with-distance` is not reproduced, with 23.2% of 1008 tuned cells being border cells against 28.5% of 666. In the inferred rotation sessions the preferred direction shifts by a median of -22.5 degrees (p = 0.077 against alpha 0.013, n = 27), a weak test, as only 37% of cells keep it within one angle row even between the two regular sessions. The hemispheric bias is reproduced in one of sixteen readings of the map axes, partially in three and not reproduced in twelve, so it is blocked. The added wall, object, darkness, drop edge and whisker trimming claims are blocked as their sessions are not labelled, and the inactivation, MEC, barrel field, decoding and motion claims as their data are not deposited. Round 1 found that the reading with only the first recording regular on the seven days had not been run, that the border score pooled the wall distance over fields and that the axis of the boundary maps was assumed partly from the result under test; all three were addressed. Round 2 found evidence against the choice on the seven days that the notebook did not discuss, two passages on the 0.5 Hz criterion that it did not cite, and sentences the outputs did not support, which were added or corrected, and one question on that criterion went to a reader in `questions/wijngaarden-2020.yaml`. The author's session took about 25 minutes, and the notebook ran in about 41 s at first and 56 s at the end. One exploratory script crashed on neurons silent in a recording, which exposed the zero scores described below.

The paper says its raw data are deposited here, but the file has no spike times, positions, head directions, waveforms or cluster quality, and the MEC, barrel field, DREADDs, optogenetic and laser control recordings are absent, so most of the findings of Figures 5 and 6 and every shuffled null distribution cannot be tested (major). Recordings are not labelled with their condition: 48 of 82 days have recordings beyond the first and last regular ones, and nothing says which are the added wall, object, darkness, drop edge, rotation, whisker trimming or novel room sessions, or which are regular; the regular pair can be recovered from `spatialCorr` on 75 days (major). The file holds 6827 neurons where the paper reports 5415 from the same number of rats and days, with nothing marking the 5415 and no exclusion tried giving that count (major). The axes of `borderMap` are undocumented and differ from the Methods, with 16 directions 22.5 degrees apart where the paper has 20 degree bins and a distance step of about 2 cm where it has 4 cm, and neither the row that is straight ahead nor the sense of the angles is stated, so contralateral and ipsilateral preferences cannot be told apart (major). `spatialCorr` is missing for all 434 neurons of rat 224 on day 11 and rats 293 and 294 on days 5 to 7, days that probably had only one regular session; the finding was raised from minor to major in round 1, as it decides `fig1e-border-cell-fraction`. Recordings a day does not have are filled with zeros (2957 entries), and 18 of 28 entries of neurons silent in a real recording also have an EMD score of 0, which reads as a perfect border cell unless entries with a rate of 0 are dropped (minor). In the paper, the Methods say all values are medians, but the printed rates of border and other cells (2.97 and 3.25 Hz) are near the means of the deposited rates (2.68 and 2.92 Hz) and far from their medians (1.70 and 1.58 Hz). The questions put to the paper's authors are which ground distance and scaling give the EMD scores, as the deposited ones follow the Euclidean distance divided by about 18.5 bins; how the 0.5 Hz criterion is applied; from which recording the preferred direction and distance are taken; which rats and recordings are the rotation sessions; which recordings were regular on the seven days; and which angle each row of `borderMap` stands for and in which sense angles grow, whose answer would let the hemispheric bias be tested without new data.

The author's points on the protocol: a claim that depends on a blocked claim must be blocked too, which would have blocked nearly everything through `fig1e-null-cutoff`, and the dependents were tested with the printed cut-off as a deviation; the Dryad guide tells notebooks to read a `/tmp` path that the entry check rejects and the protocol forbids, and the path was built from parts; it does not say when an unlabelled condition may be inferred from the data, and the rotation sessions were inferred but not the wall or object sessions, where it would have been circular; it has no rule for a comparison with only one side deposited, and the RSC against MEC claims were blocked with the RSC numbers in the notes; it has no rule for a criterion where one reading cannot be run and the other is clearly wrong, and `figs4-1d-far-templates` was blocked with the reading that ran shown; a percentage can miss its tolerance only because the deposit holds a different set of cells, and the criterion was applied as written; and the clock check cannot be done on a deposit without time series.

---

The basic description of border cells in the retrosplenial cortex largely held up in this data: 8.7% of neurons qualified against 9.0% in the paper, most fired close to the wall, and a similar share had egocentric tuning. Their egocentric direction also stayed put when the arena was rotated, in a weak test on sessions inferred from the maps. Responses to added walls, objects, darkness and wall removal could not be tested, as recordings are not labelled by condition. Nor could the contralateral bias, as the map angles are undocumented. The dependence on entorhinal input and the firing before turns could not be tested, as the inactivation recordings, spike times and positions are not in the dataset.

---

`targets/dandisets.json` has no entry for this dataset. I used its entry in `targets/dryad.json`, where `catalystneuro` is empty, so the notes do not have the CatalystNeuro sentence.

## End of run

14 turns, 1 minutes, $1.66 at API prices, result: success.
