# holtze-2021 · recorder · run 51956896420

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5; for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "=== $f"; cat $f; done; python tools/readme_row.py holtze-2021; ls transcripts/holtze-2021 summaries | head -40; wc attempts/holtze-2021-01.yaml claims/holtze-2021.yaml transcripts/holtze-2021/*.md; grep -n -A25 -B5 'ds003516' targets/dandisets.json
```

**Agent calls Bash**

```bash
cat attempts/holtze-2021-01.yaml
```

**Agent calls Bash**

```bash
cat claims/holtze-2021.yaml
```

```
<persisted-output>
Output too large (38.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9e272998-b84a-45f9-91e6-e96b778b462d/tool-results/bpy8kdt45.txt

Preview (first 2KB):
docs/pilot-notes/adams-2017-01.md
docs/pilot-notes/aimon-2019-01.md
docs/pilot-notes/alasfour-2024-01.md
docs/pilot-notes/allen-2026-01.md
docs/pilot-notes/alonso-2020-01.md
=== docs/pilot-notes/adams-2017-01.md
# adams-2017, Adams et al. 2017

Three claims reproduced on the dataset and seven not reproduced; the four
claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
`with_inputs`) are counted apart, with one reproduced and three not
reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
`table3-analysis-subset`, that a PD participant with an empty Impact field
counts as Mild, and `individual-features-unreliable` and
`under-400-words-sufficient`, on the readings and cleaning used where the
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
for f in transcripts/holtze-2021/*report.md; do echo "=== $f"; cat $f; done
```

```
<persisted-output>
Output too large (37.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9e272998-b84a-45f9-91e6-e96b778b462d/tool-results/bkxribsth.txt

Preview (first 2KB):
# Claims for Holtze, Jaeger, Debener, Adiloglu & Mirkovic (2021), Frontiers in Neuroscience
# 15:643705, on OpenNeuro ds003516.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-26, protocol as stated in docs/protocol.md.
#
# Text read: the published article, full text from Europe PMC (PMC8019946, open access JATS):
# main text, figure legends and Materials and Methods, with the supplement (Data_Sheet_1.pdf:
# Supplementary Figures S1 and S2 with their legends).
#
# Code read: https://github.com/BjoernHoltze/EEGCompetingSpeakerNameDistraction, v1.2, commit
# 6f8f897ce1989ac1465deb5d3c63f2d8d5c32447, as archived on Zenodo (the DOI the paper gives,
# 10.5281/zenodo.4541039, resolves to record 4626512, v1.2). MATLAB scripts bjh_00 to bjh_09 from
# the BIDS dataset to Figures 3 to 7 and S2, and extract_envelope.m. It is written for version
# 1.1.0 of the dataset, which the paper also cites. It does not hold: the Spearman test of Figure
# 3B, the test of the attended against the ignored increase, any test of the change within one
# condition, the 760 ms grand-average latency, or the scoring of the content questionnaire.
[... 11 more lines not kept]
```

```
<persisted-output>
Output too large (47.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9e272998-b84a-45f9-91e6-e96b778b462d/tool-results/b52lvo2vt.txt

Preview (first 2KB):
schema_version: 3
id: holtze-2021-01
datasets:
- archive: openneuro
  id: ds003516
  version: 1.1.3
  doi: 10.18112/openneuro.ds003516.v1.1.3
  relation: primary
paper: doi:10.3389/fnins.2021.643705
date: '2026-12-26'
entry: holtze-2021
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 33 more lines not kept]
```

```
<persisted-output>
Output too large (31.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9e272998-b84a-45f9-91e6-e96b778b462d/tool-results/bzvee1iaz.txt

Preview (first 2KB):
=== transcripts/holtze-2021/author-report.md
The attempt on `holtze-2021` is finished: of the 25 claims, 24 are reproduced (2 of them on a stated assumption) and 1 is blocked. The entry's checks give 0 errors, the clean run passed, and the handover package is built. Nothing is committed, and I did not verify my own work.

## 1. Outcomes

| Claim | Outcome | Here | Paper |
|---|---|---|---|
| `content-questionnaire` | **Blocked**, `data_missing` | not in the dataset | 88.66% |
| `name-noticed-by-all-but-one` | Reproduced | 20 of 21 | 20 of 21 |
| `fig3a-name-p3` | Reproduced | Z = 3.68 | 3.79 |
| `fig3a-no-p3-to-control` | Reproduced | same test; control 0.22 uV | no test of its own |
| `fig3a-p3-latency-topography` | Reproduced | 760 ms, posterior | 760 ms, posterior |
| `fig3b-detected-names-p3-amplitude` | Reproduced, near the tolerance edge | rho = 0.404, p = 0.035 | 0.37, p = 0.0516 |
| `fig4-attended-above-control` | Reproduced | Z = 4.00 | 4 |
| `fig4-ignored-above-control` | Reproduced | Z = 3.96 | 3.96 |
| `fig4-attended-above-ignored` | Reproduced | Z = 1.91 | 1.88 |
[... 15 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9e272998-b84a-45f9-91e6-e96b778b462d/tool-results/bpy8kdt45.txt"
}
```

```
1	docs/pilot-notes/adams-2017-01.md
2	docs/pilot-notes/aimon-2019-01.md
3	docs/pilot-notes/alasfour-2024-01.md
4	docs/pilot-notes/allen-2026-01.md
5	docs/pilot-notes/alonso-2020-01.md
6	=== docs/pilot-notes/adams-2017-01.md
7	# adams-2017, Adams et al. 2017
8	
9	Three claims reproduced on the dataset and seven not reproduced; the four
10	claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
11	`with_inputs`) are counted apart, with one reproduced and three not
12	reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
13	is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
14	`table3-analysis-subset`, that a PD participant with an empty Impact field
15	counts as Mild, and `individual-features-unreliable` and
16	`under-400-words-sufficient`, on the readings and cleaning used where the
17	criterion fixes only the evaluation scheme. The first verification round
18	agreed with 14 of the 15 outcomes and gave `group-b-subset` as blocked where
19	the record had not reproduced; the author took it. The second round agreed
20	with all 15, and nothing was proposed after it, so there was no third round.
[... 553 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9e272998-b84a-45f9-91e6-e96b778b462d/tool-results/b52lvo2vt.txt"
}
```

```
1	schema_version: 3
2	id: holtze-2021-01
3	datasets:
4	- archive: openneuro
5	  id: ds003516
6	  version: 1.1.3
7	  doi: 10.18112/openneuro.ds003516.v1.1.3
8	  relation: primary
9	paper: doi:10.3389/fnins.2021.643705
10	date: '2026-12-26'
11	entry: holtze-2021
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 806 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9e272998-b84a-45f9-91e6-e96b778b462d/tool-results/bkxribsth.txt"
}
```

```
1	# Claims for Holtze, Jaeger, Debener, Adiloglu & Mirkovic (2021), Frontiers in Neuroscience
2	# 15:643705, on OpenNeuro ds003516.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
4	# 2026-12-26, protocol as stated in docs/protocol.md.
5	#
6	# Text read: the published article, full text from Europe PMC (PMC8019946, open access JATS):
7	# main text, figure legends and Materials and Methods, with the supplement (Data_Sheet_1.pdf:
8	# Supplementary Figures S1 and S2 with their legends).
9	#
10	# Code read: https://github.com/BjoernHoltze/EEGCompetingSpeakerNameDistraction, v1.2, commit
11	# 6f8f897ce1989ac1465deb5d3c63f2d8d5c32447, as archived on Zenodo (the DOI the paper gives,
12	# 10.5281/zenodo.4541039, resolves to record 4626512, v1.2). MATLAB scripts bjh_00 to bjh_09 from
13	# the BIDS dataset to Figures 3 to 7 and S2, and extract_envelope.m. It is written for version
14	# 1.1.0 of the dataset, which the paper also cites. It does not hold: the Spearman test of Figure
15	# 3B, the test of the attended against the ignored increase, any test of the change within one
16	# condition, the 760 ms grand-average latency, or the scoring of the content questionnaire.
17	# Also read, for what its functions do: the TBT plugin at v2.5.0 (the version the Methods name;
18	# github.com/mattansb/TBT) and pop_eegfiltnew (github.com/widmann/firfilt, current master).
19	#
20	# Data the paper used: 25 native German speakers, 4 excluded (2 for hearing thresholds, 1 for
[... 550 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9e272998-b84a-45f9-91e6-e96b778b462d/tool-results/bzvee1iaz.txt"
}
```

```
1	=== transcripts/holtze-2021/author-report.md
2	The attempt on `holtze-2021` is finished: of the 25 claims, 24 are reproduced (2 of them on a stated assumption) and 1 is blocked. The entry's checks give 0 errors, the clean run passed, and the handover package is built. Nothing is committed, and I did not verify my own work.
3	
4	## 1. Outcomes
5	
6	| Claim | Outcome | Here | Paper |
7	|---|---|---|---|
8	| `content-questionnaire` | **Blocked**, `data_missing` | not in the dataset | 88.66% |
9	| `name-noticed-by-all-but-one` | Reproduced | 20 of 21 | 20 of 21 |
10	| `fig3a-name-p3` | Reproduced | Z = 3.68 | 3.79 |
11	| `fig3a-no-p3-to-control` | Reproduced | same test; control 0.22 uV | no test of its own |
12	| `fig3a-p3-latency-topography` | Reproduced | 760 ms, posterior | 760 ms, posterior |
13	| `fig3b-detected-names-p3-amplitude` | Reproduced, near the tolerance edge | rho = 0.404, p = 0.035 | 0.37, p = 0.0516 |
14	| `fig4-attended-above-control` | Reproduced | Z = 4.00 | 4 |
15	| `fig4-ignored-above-control` | Reproduced | Z = 3.96 | 3.96 |
16	| `fig4-attended-above-ignored` | Reproduced | Z = 1.91 | 1.88 |
17	| `fig4-attended-peak` | Reproduced | 158 ms | 156 ms |
18	| `fig4-ignored-peak` | Reproduced, **assumed** | 50 ms | 50 ms |
19	| `fig4-control-no-profile` | Reproduced | both readings hold | by eye |
20	| `fig5-ignored-increase` | Reproduced | Z = 3.67 | 3.67 |
[... 328 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i '003516\|holtze' -r targets | cut -c1-600; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'));print(type(d),list(d)[:5] if isinstance(d,dict) else d[0])
E
cat summaries/README.md summaries/adams-2017-01.md summaries/allen-2026-01.md summaries/alonso-2020-01.md; ls targets; grep -rl 'OPENNEURO\|openneuro' targets docs/pilot-notes | head; git status --short
```

```
targets/openneuro.json:2836:   "id": "ds003516",
targets/openneuro.json:2838:   "url": "https://openneuro.org/datasets/ds003516/versions/1.1.3",
targets/openneuro.json:2839:   "doi": "10.18112/openneuro.ds003516.v1.1.3",
<class 'dict'> ['schema_version', 'generated', 'source', 'counts', 'targets']
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.
The paper's main finding, near-perfect detection of early Parkinson's disease from keystroke timing, did not hold up in this data. On the 53 Tappy participants the classifier was at chance with pre-processing kept inside the cross-validation folds, and its best accuracy, 83%, came only when test participants entered the fitting; the paper does not say how it evaluated the model. On the neuroQWERTY test set no reading came near the reported AUC of 0.97, though the paper's subset could not be formed without medication records. The cohort counts reproduced, and the tests on predicted probabilities matched only because they group participants by those predictions. Minor claims on latency features, LDA, weighting and short typing samples did not reproduce.
The paper's main physiological and behavioural findings on squid reared under ocean acidification hold up in this data: chronic exposure raises metabolic rate and blood PCO2 and bicarbonate and lowers ammonia excretion, acutely exposed squid stay high in the arena and hunt longer, exposed squid attack prey less, and flicker fusion frequency is unchanged. The decline of the ERG response at high flicker frequencies did not reproduce on the deposited group means, partly because they are rounded to FFT bins. The optic lobe gene set results match the authors' saved analysis, which could not be rerun here; chronic samples separate on the second principal component only under one reading. Tracks, ERG recordings and seawater
[... 34 more lines not kept]
```

**Agent calls Grep**

```json
{
 "pattern": "UTC|\\bmin(utes)?\\b.*(session|took)|peak memory",
 "path": "entries/holtze-2021/README.md",
 "output_mode": "content"
}
```

```
No matches found
```

**Agent calls Read**

```json
{
 "file_path": "targets/openneuro.json",
 "offset": 2830,
 "limit": 40
}
```

```
2830	     "pmcid": "PMC9111016"
2831	    }
2832	   ],
2833	   "catalystneuro": []
2834	  },
2835	  {
2836	   "id": "ds003516",
2837	   "name": "EEG: Attended Speaker Paradigm (Own Name in Ignored Stream)",
2838	   "url": "https://openneuro.org/datasets/ds003516/versions/1.1.3",
2839	   "doi": "10.18112/openneuro.ds003516.v1.1.3",
2840	   "published_version": "1.1.3",
2841	   "git_commit": "344577054daed1604e3ccefa137466d3fc9689aa",
2842	   "versions": 5,
2843	   "latest": true,
2844	   "published": "2022-10-04",
2845	   "license": "CC0",
2846	   "bids_version": "v5.2",
2847	   "modalities": [
2848	    "eeg"
2849	   ],
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
grep -c catalystneuro targets/openneuro.json; grep -n "UTC\|cost\|minutes" transcripts/holtze-2021/*report.md | cut -c1-200
```

```
22
transcripts/holtze-2021/author-report.md:66:- The clean run takes about 2 minutes, streaming 6.7 GB at about 1.2 GB of memory per process with four processes. All work ended by 11:46 UTC.
transcripts/holtze-2021/author-revise-2-report.md:15:- **Running time:** the last cell prints it (4.8 minutes), and the README now says about five.
transcripts/holtze-2021/verifier-2-report.md:57:5. **README:** "It takes about six minutes". Cell 4 prints 225 s for loading only; no output gives the total.
```

**Agent calls Read**

```json
{
 "file_path": "targets/openneuro.json",
 "offset": 2870,
 "limit": 40
}
```

```
2870	     "TSV_ADDITIONAL_COLUMNS_UNDEFINED",
2871	     "TSV_COLUMN_TYPE_REDEFINED",
2872	     "UNKNOWN_BIDS_VERSION"
2873	    ]
2874	   },
2875	   "events": 25,
2876	   "derivatives": [],
2877	   "layout": {
2878	    "2.fdt": {
2879	     "files": 21,
2880	     "size": 5819730000
2881	    },
2882	    "2.set": {
2883	     "files": 21,
2884	     "size": 87486944
2885	    },
2886	    "CHANGES": {
2887	     "files": 1,
2888	     "size": 498
2889	    },
[... 20 more lines not kept]
```

**Agent**

The dataset isn't in `targets/dandisets.json`. Its entry is in `targets/openneuro.json`, so I'm checking the `catalystneuro` field there before writing.

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/openneuro.json'))
for t in d['targets']:
    if t['id']=='ds003516': print({k:v for k,v in t.items() if k not in('layout','validation')})
E
```

```
{'id': 'ds003516', 'name': 'EEG: Attended Speaker Paradigm (Own Name in Ignored Stream)', 'url': 'https://openneuro.org/datasets/ds003516/versions/1.1.3', 'doi': '10.18112/openneuro.ds003516.v1.1.3', 'published_version': '1.1.3', 'git_commit': '344577054daed1604e3ccefa137466d3fc9689aa', 'versions': 5, 'latest': True, 'published': '2022-10-04', 'license': 'CC0', 'bids_version': 'v5.2', 'modalities': ['eeg'], 'subjects': 25, 'sessions': [], 'tasks': ['AttendedSpeakerParadigmOwnName'], 'asset_count': 282, 'size_gb': 14.0603, 'snapshot_size_gb': 8.152, 'data_standards': ['BIDS', 'EEGLAB', 'MATLAB'], 'events': 25, 'derivatives': [], 'files': [{'path': 'CHANGES', 'size': 498, 'id': '511801a3538bebdfb9c3cef21b4981ea46a2f08f', 'git_sha1': '511801a3538bebdfb9c3cef21b4981ea46a2f08f'}, {'path': 'README', 'size': 1003, 'id': '804be67db89d9bb610a7522952c9282e6beb39a3', 'git_sha1': '804be67db89d9bb610a7522952c9282e6beb39a3'}, {'path': 'dataset_description.json', 'size': 426, 'id': '81db57e198b373cfa93e79dc0ea830e0dca05e02', 'git_sha1': '81db57e198b373cfa93e79dc0ea830e0dca05e02'}, {'path': 'participants.json', 'size': 1188, 'id': '3ebf64c5af516a988425787d2b473f6fe3126e9b', 'git_sha1': '3ebf64c5af516a988425787d2b473f6fe3126e9b'}, {'path': 'participants.tsv', 'size': 766, 'id': '513362a928f18d2eaa389cc8f257c50449e85eab', 'git_sha1': '513362a928f18d2eaa389cc8f257c50449e85eab'}], 'readme': True, 'species': [], 'approaches': [], 'keywords': [], 'papers': [{'doi': '10.3389/fnins.2021.643705', 'title': 'Are They Calling My Name? Attention Capture Is Reflected in the Neural Tracking of Attended and Ignored Speech', 'relation': 'metadata', 'resource_type': 'JournalArticle', 'preprint': False, 'pmid': '33828451', 'pmcid': 'PMC8019946'}], 'catalystneuro': []}
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/holtze-2021-01.md <<'E'
# holtze-2021, Holtze et al. 2021

Twenty-four claims reproduced on the dataset and one blocked,
`content-questionnaire`, for missing data; none is partially reproduced or not
reproduced. Two outcomes rest on an assumption: `fig4-ignored-peak`, that the
two EOG electrodes do not count when each hemisphere's channels are divided into
halves, and `figs2-increase-in-both-conditions`, that "an increase" means a
median change above zero. Both verification rounds agreed with all 25 outcomes,
and nothing was proposed after the second, so there was no third round. It pins
version 1.1.3; the paper cites 1.1.0, and every file analysed is the same in
both. The paper, Holtze, Jaeger, Debener, Adiloglu and Mirkovic, "Are They
Calling My Name? Attention Capture Is Reflected in the Neural Tracking of
Attended and Ignored Speech" (Frontiers in Neuroscience 15:643705), records EEG
from 21 analysed participants who attend to one of two concurrent narratives
while their first name occurs in the ignored one, and reports a P3 to the name,
an increase in the neural tracking of both the ignored and, against the authors'
hypothesis, the attended speech envelope after it, a correlation of the P3 with
both increases, and fewer detected names with a smaller and later P3 when the
name is less intelligible. All of these could be tested; the share of content
questions answered correctly (88.66%) could not. The claims were written from
the published article, its supplement and the authors' MATLAB code, which was
read for parameters. The ICA was not run again, as its components were chosen by
eye, and the deposited weights and rejected components were used. The name gives
a larger amplitude at Pz than the control words (Z = 3.68, paper 3.79) with a
grand-average latency of 760 ms, as in the paper; tracking rises after the name
for the ignored (Z = 3.67, as in the paper) and the attended envelope (Z = 2.73,
paper 2.69); and the P3 correlates with the two changes at r = 0.538 and 0.465
(paper 0.54 and 0.48). `fig3b-detected-names-p3-amplitude` is only just inside
the tolerance (rho = 0.404, paper 0.37), and the paper's "non-significant" does
not hold under the Methods' epoch rejection rule (p = 0.035), only under the
code's (p = 0.054). `fig4-ignored-peak` would be partially reproduced if the EOG
electrodes were counted and the middle channel put in the outer half, and its
peak at 50 ms is prominent only from 0 to 100 ms, as the function is slightly
higher at 400 ms. In `figs2-increase-in-both-conditions` the attended envelope
in the lower intelligibility condition does not increase significantly (p =
0.16). Round 1 found that these three limits had to be stated in the
conclusions, that the check of the 102 ms marker delay rested on the paper's own
latencies, and that the tracking tests had not been run with the envelope the
Methods describe; in reply the conclusions were changed, two checks of the delay
that use none of the paper's values, scalp maps and a variant with a 15 Hz
envelope were added, and the 0.60 correlation between two recordings was traced
to slow drift. Round 2 found sentences the outputs did not support, among them
that five outcomes would change with the 15 Hz envelope where six would, which
were corrected. The author asked a reader no questions. The clean run took about
2 minutes at first, streaming 6.7 GB at about 1.2 GB of memory in each of four
processes, and 290 s at the end; the first full run failed because OpenNeuro
returned a 500 error for the 1.1.0 README, and the second passed.

The deposited speech envelopes were not low-passed at 15 Hz before the
derivative, as the paper says (major): in all five blocks they follow the audio
of version 1.1.0 passed through the filter of order 4 in the paper's
`extract_envelope.m` (r = 0.95 to 0.98), which at 32 kHz passes 200 Hz with a
gain of 0.999, and not a 15 Hz low-pass (r = 0.13 to 0.16), and they keep 10 to
21% of their power above 50 Hz. The paper's tracking results follow the code,
and the outcomes here rest on the deposited envelopes, as the criteria say. With
a true 15 Hz low-pass, for which one filter length was tried as the Methods give
none, six outcomes would change: the ignored peak moves from 50 to 80 ms, the
increases of the two envelopes differ (p = 0.046), the correlation of the P3
with the attended change falls from 0.465 to 0.271 and with the ignored change
rises to 0.615, above the tolerance, the correlation of the two changes falls to
0.252, and the median attended change in the lower condition is -0.0003.
Tracking still exceeds the control, attended still exceeds ignored, and both
still rise after the name. Version 1.1.3 no longer holds the audio needed to
make the envelopes again. The answers to the content questionnaire are in no
file or column (major). The 14 files under `stimuli/` have no description, so
which envelope is the left or right narrative, what the fields of `name_quest`
mean and which participants the rows of `rand_array` are come from the paper's
code (major). The dataset does not say whether the 102 ms delay between EEG and
event markers is already corrected; the response at the vertex to the start of
the sound comes 113 to 124 ms after it in the five blocks, which shows that it
is. The boundary events were moved with the other events, so the EEG jumps 102
ms before the boundary event in 84 of 105 block starts, and a filter that stops
at the boundary events runs over the jump there; ending the filters at the joins
changes no outcome. The README says the name occurred 10 times in each block,
but block 1 has none, and `participants.json` describes the level incl as
excluded participants where it marks the 21 included ones. 2 of 36 gaps between
names in story 1 and 3 of 72 between control words are under the 30 s the paper
states, the shortest 23.2 s and 24.4 s (these four all minor). In the paper, the
Methods reject an epoch with more than two bad channels where the code rejects
it from two on, and the printed counts (16 epochs rejected, a single channel
interpolated in 15) are exactly those of the code's rule; and the code's Figure
3B plots the names detected in the higher intelligibility condition where the
Methods use the average of the two. Two questions are put to the paper's
authors: which channels they call fronto-central, and whether E02 is one, and
what the separate tests of each intelligibility condition gave.

The author's points on the protocol: it says to pin the version the paper cites
(1.1.0) where the prompt named 1.1.3, which was used; it does not say whether an
older version may be read for a check, and the audio of 1.1.0 was read and
listed under `inputs`; it has no route for a claims file header that repeats a
description in the paper which the files contradict, and a finding was recorded;
step 1.6 covers details the paper leaves open but not those a criterion leaves
open, such as how to split the channels, and they were treated the same way; it
does not say whether findings about the paper should name a notebook cell, and
one was named for each; and the archive guide says not to download whole files
where filtering needs the full recording, which was read into memory only.
E
cat > summaries/holtze-2021-01.md <<'E'
The paper's main findings hold up in this data. Hearing one's own name in the ignored narrative evoked a P3, and neural tracking of both the ignored and the attended speech increased afterwards, more so in participants with a larger P3. When the name was less intelligible, fewer names were detected and the P3 was smaller and later. The link between the P3 and attended-speech tracking depends on the deposited speech envelopes, which were not low-passed at 15 Hz as the paper describes; with such a filter it was no longer significant. How well participants answered questions about the attended narrative could not be tested, because their answers are not in the dataset.
E
wc -w summaries/holtze-2021-01.md; awk 'length>80' docs/pilot-notes/holtze-2021-01.md; grep -n -i 'rather\|—\|\*\*' docs/pilot-notes/holtze-2021-01.md summaries/holtze-2021-01.md; git status --short | grep -v '^?? \.'
grep -n "_wrong\|1.1.0" entries/holtze-2021/README.md | head
```

```
113 summaries/holtze-2021-01.md
?? docs/pilot-notes/holtze-2021-01.md
?? scripts
?? summaries/holtze-2021-01.md
45:  time), most of it streaming the 21 recordings (6.7 GB), filtering them, and making envelopes from the audio of version 1.1.0.
```

**Agent**

I've written the notes and the summary and changed no other file. Nothing is committed.

This dataset has no entry in `targets/dandisets.json`. It is listed in `targets/openneuro.json`, where the `catalystneuro` field is empty, so the notes leave out the conversion sentence. I also took the paper's title from that file.

**`docs/pilot-notes/holtze-2021-01.md`**

# holtze-2021, Holtze et al. 2021

Twenty-four claims reproduced on the dataset and one blocked,
`content-questionnaire`, for missing data; none is partially reproduced or not
reproduced. Two outcomes rest on an assumption: `fig4-ignored-peak`, that the
two EOG electrodes do not count when each hemisphere's channels are divided into
halves, and `figs2-increase-in-both-conditions`, that "an increase" means a
median change above zero. Both verification rounds agreed with all 25 outcomes,
and nothing was proposed after the second, so there was no third round. It pins
version 1.1.3; the paper cites 1.1.0, and every file analysed is the same in
both. The paper, Holtze, Jaeger, Debener, Adiloglu and Mirkovic, "Are They
Calling My Name? Attention Capture Is Reflected in the Neural Tracking of
Attended and Ignored Speech" (Frontiers in Neuroscience 15:643705), records EEG
from 21 analysed participants who attend to one of two concurrent narratives
while their first name occurs in the ignored one, and reports a P3 to the name,
an increase in the neural tracking of both the ignored and, against the authors'
hypothesis, the attended speech envelope after it, a correlation of the P3 with
both increases, and fewer detected names with a smaller and later P3 when the
name is less intelligible. All of these could be tested; the share of content
questions answered correctly (88.66%) could not. The claims were written from
the published article, its supplement and the authors' MATLAB code, which was
read for parameters. The ICA was not run again, as its components were chosen by
eye, and the deposited weights and rejected components were used. The name gives
a larger amplitude at Pz than the control words (Z = 3.68, paper 3.79) with a
grand-average latency of 760 ms, as in the paper; tracking rises after the name
for the ignored (Z = 3.67, as in the paper) and the attended envelope (Z = 2.73,
paper 2.69); and the P3 correlates with the two changes at r = 0.538 and 0.465
(paper 0.54 and 0.48). `fig3b-detected-names-p3-amplitude` is only just inside
the tolerance (rho = 0.404, paper 0.37), and the paper's "non-significant" does
not hold under the Methods' epoch rejection rule (p = 0.035), only under the
code's (p = 0.054). `fig4-ignored-peak` would be partially reproduced if the EOG
electrodes were counted and the middle channel put in the outer half, and its
peak at 50 ms is prominent only from 0 to 100 ms, as the function is slightly
higher at 400 ms. In `figs2-increase-in-both-conditions` the attended envelope
in the lower intelligibility condition does not increase significantly (p =
0.16). Round 1 found that these three limits had to be stated in the
conclusions, that the check of the 102 ms marker delay rested on the paper's own
latencies, and that the tracking tests had not been run with the envelope the
Methods describe; in reply the conclusions were changed, two checks of the delay
that use none of the paper's values, scalp maps and a variant with a 15 Hz
envelope were added, and the 0.60 correlation between two recordings was traced
to slow drift. Round 2 found sentences the outputs did not support, among them
that five outcomes would change with the 15 Hz envelope where six would, which
were corrected. The author asked a reader no questions. The clean run took about
2 minutes at first, streaming 6.7 GB at about 1.2 GB of memory in each of four
processes, and 290 s at the end; the first full run failed because OpenNeuro
returned a 500 error for the 1.1.0 README, and the second passed.

The deposited speech envelopes were not low-passed at 15 Hz before the
derivative, as the paper says (major): in all five blocks they follow the audio
of version 1.1.0 passed through the filter of order 4 in the paper's
`extract_envelope.m` (r = 0.95 to 0.98), which at 32 kHz passes 200 Hz with a
gain of 0.999, and not a 15 Hz low-pass (r = 0.13 to 0.16), and they keep 10 to
21% of their power above 50 Hz. The paper's tracking results follow the code,
and the outcomes here rest on the deposited envelopes, as the criteria say. With
a true 15 Hz low-pass, for which one filter length was tried as the Methods give
none, six outcomes would change: the ignored peak moves from 50 to 80 ms, the
increases of the two envelopes differ (p = 0.046), the correlation of the P3
with the attended change falls from 0.465 to 0.271 and with the ignored change
rises to 0.615, above the tolerance, the correlation of the two changes falls to
0.252, and the median attended change in the lower condition is -0.0003.
Tracking still exceeds the control, attended still exceeds ignored, and both
still rise after the name. Version 1.1.3 no longer holds the audio needed to
make the envelopes again. The answers to the content questionnaire are in no
file or column (major). The 14 files under `stimuli/` have no description, so
which envelope is the left or right narrative, what the fields of `name_quest`
mean and which participants the rows of `rand_array` are come from the paper's
code (major). The dataset does not say whether the 102 ms delay between EEG and
event markers is already corrected; the response at the vertex to the start of
the sound comes 113 to 124 ms after it in the five blocks, which shows that it
is. The boundary events were moved with the other events, so the EEG jumps 102
ms before the boundary event in 84 of 105 block starts, and a filter that stops
at the boundary events runs over the jump there; ending the filters at the joins
changes no outcome. The README says the name occurred 10 times in each block,
but block 1 has none, and `participants.json` describes the level incl as
excluded participants where it marks the 21 included ones. 2 of 36 gaps between
names in story 1 and 3 of 72 between control words are under the 30 s the paper
states, the shortest 23.2 s and 24.4 s (these four all minor). In the paper, the
Methods reject an epoch with more than two bad channels where the code rejects
it from two on, and the printed counts (16 epochs rejected, a single channel
interpolated in 15) are exactly those of the code's rule; and the code's Figure
3B plots the names detected in the higher intelligibility condition where the
Methods use the average of the two. Two questions are put to the paper's
authors: which channels they call fronto-central, and whether E02 is one, and
what the separate tests of each intelligibility condition gave.

The author's points on the protocol: it says to pin the version the paper cites
(1.1.0) where the prompt named 1.1.3, which was used; it does not say whether an
older version may be read for a check, and the audio of 1.1.0 was read and
listed under `inputs`; it has no route for a claims file header that repeats a
description in the paper which the files contradict, and a finding was recorded;
step 1.6 covers details the paper leaves open but not those a criterion leaves
open, such as how to split the channels, and they were treated the same way; it
does not say whether findings about the paper should name a notebook cell, and
one was named for each; and the archive guide says not to download whole files
where filtering needs the full recording, which was read into memory only.

**`summaries/holtze-2021-01.md`**

The paper's main findings hold up in this data. Hearing one's own name in the ignored narrative evoked a P3, and neural tracking of both the ignored and the attended speech increased afterwards, more so in participants with a larger P3. When the name was less intelligible, fewer names were detected and the P3 was smaller and later. The link between the P3 and attended-speech tracking depends on the deposited speech envelopes, which were not low-passed at 15 Hz as the paper describes; with such a filter it was no longer significant. How well participants answered questions about the attended narrative could not be tested, because their answers are not in the dataset.

## End of run

16 turns, 1 minutes, $0.97 at API prices, result: success.
