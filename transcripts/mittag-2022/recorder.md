# mittag-2022 · recorder · run 51957478612

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; python tools/readme_row.py mittag-2022; ls -la transcripts/mittag-2022 summaries | head -50; grep -n -B3 -A25 'ds004229' targets/dandisets.json | head -80
```

```
<persisted-output>
Output too large (39.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/98305d1b-908d-4a51-ad17-820c48a83cf7/tool-results/btykj9ru3.txt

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

**Agent calls Bash**

```bash
cat attempts/mittag-2022-01.yaml; wc claims/mittag-2022.yaml transcripts/mittag-2022/*.md
```

```
<persisted-output>
Output too large (36.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/98305d1b-908d-4a51-ad17-820c48a83cf7/tool-results/b5p2uitmb.txt

Preview (first 2KB):
schema_version: 3
id: mittag-2022-01
datasets:
  - archive: openneuro
    id: ds004229
    version: 1.0.3
    doi: 10.18112/openneuro.ds004229.v1.0.3
    relation: primary
paper: doi:10.3390/ijerph19031180
date: 2026-12-26
entry: mittag-2022
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/mittag-2022.yaml
```

```
<persisted-output>
Output too large (43.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/98305d1b-908d-4a51-ad17-820c48a83cf7/tool-results/bq1ynn69j.txt

Preview (first 2KB):
# Claims for Mittag, Larson, Taulu, Clarke & Kuhl (2022), "Reduced Theta Sampling in Infants at
# Risk for Dyslexia across the Sensitive Period of Native Phoneme Learning", Int. J. Environ. Res.
# Public Health 19(3), 1180, doi:10.3390/ijerph19031180.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md (Reader, steps 1 to 4). The reader saw only the title and
# description of the dataset on the archive, and none of its data.
#
# Text read: the version of record as served by Europe PMC (PMC8835181, open access JATS), full
# text with Methods, tables and figure legends (paper/10.3390-ijerph19031180.txt). The text cites
# no supplement and none is recorded for it. No PDF was supplied, so the figures were not seen, and
# nothing here is read off a figure.
#
# Code: the paper links to no analysis code, so none was read. The Methods name MNE-Python 0.19.2,
# MaxFilter, FreeSurfer and statsmodels.
#
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/mittag-2022/*report.md
```

```
<persisted-output>
Output too large (31.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/98305d1b-908d-4a51-ad17-820c48a83cf7/tool-results/bumeobjux.txt

Preview (first 2KB):
The attempt on Mittag et al. (2022) is recorded, passes the entry checks and is ready for verification. One claim is reproduced, in a single infant and on an assumption. The other 20 are blocked because the dataset holds only that one infant.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| `sec32-reliable-assr` | Reproduced, on an assumption, in the one infant available |
| `fig2c-auditory-cortex-maximum` | Blocked, `data_missing` (needs an average over infants) |
| `fig3-…`, both `table2-…`, and `disc41-…` (5 claims on group, age or hemisphere effects) | Blocked, `data_missing` |
| All `fig4-…` and `disc43-…` (11 claims on later language and gesture scores) | Blocked, `data_missing` |
| Both `table1-…` and `methods-infant-groups-matched` (3 claims) | Blocked, `data_missing` |

For the tested claim, the averaged response follows the stimulus sweep in the temporal sensors:
- **Strength:** it exceeds the 95th percentile of noise-only averages for both measures and both baselines, under all five seeds and in all 20 all-temporal tests. The correlation with the stimulus is small (0.036 or 0.065, depending on the baseline).
- **Timing:** the correlation peaks at the paper's 40 ms lag.
- **Disagreement:** one reading fails. Averaging single-epoch power over the cleanest 60 epochs shows no response.
[... 18 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/98305d1b-908d-4a51-ad17-820c48a83cf7/tool-results/btykj9ru3.txt"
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
[... 541 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/98305d1b-908d-4a51-ad17-820c48a83cf7/tool-results/b5p2uitmb.txt"
}
```

```
1	schema_version: 3
2	id: mittag-2022-01
3	datasets:
4	  - archive: openneuro
5	    id: ds004229
6	    version: 1.0.3
7	    doi: 10.18112/openneuro.ds004229.v1.0.3
8	    relation: primary
9	paper: doi:10.3390/ijerph19031180
10	date: 2026-12-26
11	entry: mittag-2022
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 625 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/98305d1b-908d-4a51-ad17-820c48a83cf7/tool-results/bq1ynn69j.txt"
}
```

```
1	# Claims for Mittag, Larson, Taulu, Clarke & Kuhl (2022), "Reduced Theta Sampling in Infants at
2	# Risk for Dyslexia across the Sensitive Period of Native Phoneme Learning", Int. J. Environ. Res.
3	# Public Health 19(3), 1180, doi:10.3390/ijerph19031180.
4	#
5	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
6	# protocol as stated in docs/protocol.md (Reader, steps 1 to 4). The reader saw only the title and
7	# description of the dataset on the archive, and none of its data.
8	#
9	# Text read: the version of record as served by Europe PMC (PMC8835181, open access JATS), full
10	# text with Methods, tables and figure legends (paper/10.3390-ijerph19031180.txt). The text cites
11	# no supplement and none is recorded for it. No PDF was supplied, so the figures were not seen, and
12	# nothing here is read off a figure.
13	#
14	# Code: the paper links to no analysis code, so none was read. The Methods name MNE-Python 0.19.2,
15	# MaxFilter, FreeSurfer and statsmodels.
16	#
17	# The data the paper used. Final sample of 53 infants from English-speaking homes: 24 at 6 months
18	# (12 at risk for dyslexia, 12 control) and 29 at 12 months (14 at risk, 15 control). Three of the
19	# infants recruited (31 and 48) took part at both ages; whether they are in the final sample is not
20	# said. Risk means a biological parent with diagnosed dyslexia and a further
[... 579 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/98305d1b-908d-4a51-ad17-820c48a83cf7/tool-results/bumeobjux.txt"
}
```

```
1	The attempt on Mittag et al. (2022) is recorded, passes the entry checks and is ready for verification. One claim is reproduced, in a single infant and on an assumption. The other 20 are blocked because the dataset holds only that one infant.
2	
3	## 1. Outcomes
4	
5	| Claim | Outcome |
6	|---|---|
7	| `sec32-reliable-assr` | Reproduced, on an assumption, in the one infant available |
8	| `fig2c-auditory-cortex-maximum` | Blocked, `data_missing` (needs an average over infants) |
9	| `fig3-…`, both `table2-…`, and `disc41-…` (5 claims on group, age or hemisphere effects) | Blocked, `data_missing` |
10	| All `fig4-…` and `disc43-…` (11 claims on later language and gesture scores) | Blocked, `data_missing` |
11	| Both `table1-…` and `methods-infant-groups-matched` (3 claims) | Blocked, `data_missing` |
12	
13	For the tested claim, the averaged response follows the stimulus sweep in the temporal sensors:
14	- **Strength:** it exceeds the 95th percentile of noise-only averages for both measures and both baselines, under all five seeds and in all 20 all-temporal tests. The correlation with the stimulus is small (0.036 or 0.065, depending on the baseline).
15	- **Timing:** the correlation peaks at the paper's 40 ms lag.
16	- **Disagreement:** one reading fails. Averaging single-epoch power over the cleanest 60 epochs shows no response.
17	- **Not settled:** the paper's "high signal-to-noise ratio", because it gives no level for it.
18	
19	## 2. Findings, assumptions and questions
20	
[... 356 more lines not kept]
```

**Agent calls Bash**

```bash
python tools/readme_row.py mittag-2022; ls -la transcripts/mittag-2022; ls -t summaries | head -5
```

```
| [OPENNEURO:ds004229](https://openneuro.org/datasets/ds004229/versions/1.0.3) | [Mittag et al. 2022](https://doi.org/10.3390/ijerph19031180) | 1 | 0 | 0 | 20 | [`mittag-2022`](entries/mittag-2022) |
total 548
drwxr-xr-x   2 runner runner   4096 Dec 26 13:56 .
drwxr-xr-x 558 runner runner  20480 Dec 26 13:56 ..
-rw-r--r--   1 runner runner   4464 Dec 26 13:56 author-report.md
-rw-r--r--   1 runner runner   2792 Dec 26 13:56 author-revise-1-report.md
-rw-r--r--   1 runner runner  93553 Dec 26 13:56 author-revise-1.md
-rw-r--r--   1 runner runner   2692 Dec 26 13:56 author-revise-2-report.md
-rw-r--r--   1 runner runner  68148 Dec 26 13:56 author-revise-2.md
-rw-r--r--   1 runner runner 187495 Dec 26 13:56 author.md
-rw-r--r--   1 runner runner   2655 Dec 26 13:56 claims-check-report.md
-rw-r--r--   1 runner runner  22349 Dec 26 13:56 claims-check.md
-rw-r--r--   1 runner runner   2821 Dec 26 13:56 claims-report.md
-rw-r--r--   1 runner runner  49954 Dec 26 13:56 claims.md
-rw-r--r--   1 runner runner   9063 Dec 26 13:56 verifier-1-report.md
-rw-r--r--   1 runner runner  31359 Dec 26 13:56 verifier-1.md
-rw-r--r--   1 runner runner   7518 Dec 26 13:56 verifier-2-report.md
-rw-r--r--   1 runner runner  25396 Dec 26 13:56 verifier-2.md
zhang-2021-01.md
zaimi-2018-01.md
[... 3 more lines not kept]
```

**Agent calls Grep**

```json
{
 "pattern": "ds004229",
 "path": "targets/dandisets.json",
 "output_mode": "content",
 "context": 25
}
```

```
No matches found
```

**Agent calls Bash**

```bash
cat summaries/README.md; for f in summaries/{alonso-2020-01,bech-2026-01,alasfour-2024-01}.md; do cat $f; echo; done; grep -rln "ds004229" targets README.md | head; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
print(type(d), len(d), list(d)[:5] if isinstance(d,dict) else d[0])
def w(x,p=''):
    if isinstance(x,dict):
        for k,v in x.items():
            if '4229' in str(k): print(p,k,v)
            w(v,p+'/'+str(k))
    elif isinstance(x,list):
        for i,v in enumerate(x): w(v,p+'/'+str(i))
    elif '4229' in str(x) or 'ijerph19031180' in str(x): print(p,x)
w(d)
E
```

```
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.
In simulations of the deposited models, the paper's central result held in part: frequency rose with temperature as stated and 36 of 38 models stayed triphasic, but duty cycles and phases did not stay approximately constant in example models. The shift from A to KCa current at burst end, hysteresis on temperature ramps and a model's need for KCa only at high temperature reproduced. The reorganized currentscapes, the high-temperature crash with PD silenced, and quiescence at both temperatures after removing H did not, in tests resting on a spike threshold and burst bounds the paper does not give. Slow time scales in crashed networks could not be tested, as three of their five models are not in the deposit.

Most of the paper's behavioural findings held up in this data, and its optogenetic maps could not be tested. Licking to the whisker stimulus, the first-trial switch at context changes, and the modelled behaviour all reproduced, as did most of the widefield and photoactivation-control findings, though the expert-session count did not (318 sessions in 49 mice against 201 in 41) because the paper's set is a fixed list. The seven optogenetic map claims are blocked because the methods give a different shuffle null in different places and no threshold for an affected site. The retrosplenial context-discrimination ranking is also blocked, because the paper states two baselines that give different results, and the retrosplenial tracing is untestable because the images are not in the dataset. The Figure 4 trajectory finding did not reproduce, and the Figure 4 connectivity claims were never run.

The paper's main finding, that talking and watching TV can be told apart from ECoG band power in five participants with inferior temporal high gamma decoding best, held up
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -B3 -A25 '"[^"]*ds004229' targets/openneuro.json | head -70; grep -c catalystneuro targets/openneuro.json; grep -ln "targets/\|not in .*dandisets" docs/agents/recorder.md; grep -ln "OpenNeuro" docs/pilot-notes/* | head -5; grep -n catalystneuro -i docs/agents/recorder.md
```

```
2169-   "catalystneuro": []
2170-  },
2171-  {
2172:   "id": "ds004229",
2173-   "name": "amnoise",
2174:   "url": "https://openneuro.org/datasets/ds004229/versions/1.0.3",
2175:   "doi": "10.18112/openneuro.ds004229.v1.0.3",
2176-   "published_version": "1.0.3",
2177-   "git_commit": "cbb9c5bb3cec31c3e1926a27cd20350e25dbae1b",
2178-   "versions": 4,
2179-   "latest": true,
2180-   "published": "2023-11-03",
2181-   "license": "CC0",
2182-   "bids_version": "1.7.0",
2183-   "modalities": [
2184-    "meg"
2185-   ],
2186-   "subjects": 1,
2187-   "sessions": [],
2188-   "tasks": [
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 2199,2235p targets/openneuro.json
```

```
"validation": {
    "errors": 0,
    "warnings": 43,
    "codes": [
     "EVENTS_TSV_MISSING",
     "JSON_KEY_RECOMMENDED",
     "SIDECAR_KEY_RECOMMENDED",
     "TSV_VALUE_INCORRECT_TYPE_NONREQUIRED"
    ]
   },
   "events": 1,
   "derivatives": [
    "freesurfer"
   ],
   "layout": {
    "CHANGES": {
     "files": 1,
     "size": 272
    },
    "README": {
[... 17 more lines not kept]
```

**Agent**

The dataset isn't in `targets/dandisets.json`. Its entry is in `targets/openneuro.json`, so I'm checking the `catalystneuro` field there, then I'll write both files.

**Agent calls Bash**

```bash
python -c "
import json
t=[x for x in json.load(open('targets/openneuro.json'))['targets'] if x['id']=='ds004229'][0]
print({k:v for k,v in t.items() if k not in('layout','validation')})"
```

```
{'id': 'ds004229', 'name': 'amnoise', 'url': 'https://openneuro.org/datasets/ds004229/versions/1.0.3', 'doi': '10.18112/openneuro.ds004229.v1.0.3', 'published_version': '1.0.3', 'git_commit': 'cbb9c5bb3cec31c3e1926a27cd20350e25dbae1b', 'versions': 4, 'latest': True, 'published': '2023-11-03', 'license': 'CC0', 'bids_version': '1.7.0', 'modalities': ['meg'], 'subjects': 1, 'sessions': [], 'tasks': ['amnoise', 'noise'], 'asset_count': 19, 'size_gb': 1.9089, 'snapshot_size_gb': 1.9089, 'data_standards': ['BIDS', 'FIF'], 'events': 1, 'derivatives': ['freesurfer'], 'files': [{'path': 'CHANGES', 'size': 272, 'id': '48af0f49da1d6c536288dd7f611416c65776fb1f', 'git_sha1': '48af0f49da1d6c536288dd7f611416c65776fb1f'}, {'path': 'README', 'size': 1580, 'id': '726d044b263a3b20e471c5ce64f0c5f74e65e25b', 'git_sha1': '726d044b263a3b20e471c5ce64f0c5f74e65e25b'}, {'path': 'dataset_description.json', 'size': 1131, 'id': '2277afaace51216844d508a3d9834c94d1ad45d1', 'git_sha1': '2277afaace51216844d508a3d9834c94d1ad45d1'}, {'path': 'participants.json', 'size': 553, 'id': 'de061dfc242fc7ad149db1314a3e3b37ce8322cd', 'git_sha1': 'de061dfc242fc7ad149db1314a3e3b37ce8322cd'}, {'path': 'participants.tsv', 'size': 76, 'id': '3ee39dd58608b6447a6efb0f5fdd573ca2f615bf', 'git_sha1': '3ee39dd58608b6447a6efb0f5fdd573ca2f615bf'}], 'readme': True, 'species': ['Human'], 'approaches': [], 'keywords': [], 'papers': [{'doi': '10.1016/j.nicl.2021.102578', 'title': 'Auditory deficits in infants at risk for dyslexia during a linguistic sensitive period predict future language', 'relation': 'metadata', 'resource_type': 'JournalArticle', 'preprint': False, 'pmid': '33581583', 'pmcid': 'PMC7892990'}, {'doi': '10.3390/ijerph19031180', 'title': 'Reduced Theta Sampling in Infants at Risk for Dyslexia across the Sensitive Period of Native Phoneme Learning', 'relation': 'metadata', 'resource_type': 'JournalArticle', 'preprint': False, 'pmid': '35162202', 'pmcid': 'PMC8835181'}], 'catalystneuro': []}
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/mittag-2022-01.md <<'E'
# mittag-2022, Mittag et al. 2022

One claim reproduced on the dataset and 20 blocked, all for missing data. The
reproduced outcome, `sec32-reliable-assr`, rests on an assumption: that a
response counts as reliable when it is above the 95th percentile of 200
averages with the sign of half the epochs changed, as the paper gives no level.
Both verification rounds agreed with all 21 outcomes, and nothing was proposed
after the second, so there was no third round. It pins version 1.0.3, the latest
of four. The paper, Mittag, Larson, Taulu, Clarke and Kuhl, "Reduced Theta
Sampling in Infants at Risk for Dyslexia across the Sensitive Period of Native
Phoneme Learning" (Int. J. Environ. Res. Public Health 19(3):1180), records MEG
in 53 infants of 6 and 12 months, 26 of them at risk for dyslexia, during white
noise amplitude-modulated at a rate rising from 2 to 80 Hz, and reports a
reliable auditory steady-state response in every infant, weaker locking to the
stimulus at theta (4 to 7 Hz) in at-risk infants with no group difference in the
other bands, and correlations of theta locking with later language and gesture
scores. The claims were written from the version of record without its figures;
the paper cites no supplement and links no code. Only the reliability claim
could be tested, in the one infant deposited; the group, age, hemisphere,
source-map, language-score and parent claims could not. In the average of 110
epochs over 78 temporal sensors, z along the modulation rate is 10.91 with the
-0.2 to 0 s baseline (95th percentile 7.18) and 1.87 with -1 to 0 s (0.95), and r
with the stimulus is 0.036 (0.017) and 0.065 (0.024), under all five seeds and in
28 of 28 tests on all temporal sensors. The response is weak, at 1.72 times the
power of noise, so the record does not support the paper's "high signal-to-noise
ratio", and it is uneven across bands: at theta, z against false triggers has p
of 0.169 with the short baseline and 0.035 with the long one. The outcome also
depends on taking the time-frequency response of the average, as single epochs
pass only with the largest epochs included and would not support the claim.
Round 1 found that the criterion's "z above zero" is met by noise, that a high
signal-to-noise ratio was not shown, and that there was no negative control on
real data; in reply false triggers, the empty-room recording, a power ratio to
noise and a detection limit were added, and the comparison before and after tSSS
gave a new finding. Round 2 found numbers in the text that did not match the run
it read, among them 7 of 12 locking values with p below 0.05 where 6 were
printed; two new runs gave the text's numbers again, and the likely cause is the
processor. It also asked for the uneven response to be stated and for the
empty-room control to be worded more weakly, which was done. The author's session
took about 70 minutes, and the notebook ran in 411 s at first, 957 s after round
1 and 758 s at the end. A transposed cross-talk matrix and a wavelet error that
wrongly showed no response were fixed before the first record, the rule for
reliability having been fixed on the faulty code and not changed after, and one
early run ran out of memory.

The dataset holds the recording of one infant, where the paper's final sample has
53, without the infant's risk group or age group, and it has no CDI score,
socioeconomic index or parent data, so 20 of the 21 claims cannot be tested; its
README says that it holds a single infant (major). The paper says the data are
available on request from a University of Washington server, and searches of
Zenodo, figshare and OSF found no public deposit. The README in
derivatives/freesurfer describes FreeSurfer files for source imaging that no
snapshot holds, and names a 6-month template where the paper used the MRI of a
14-month-old (major). The other data findings are minor. Before tSSS the
recording holds a signal locked to the sound's modulation with a lag of 10 to 20
ms, stronger outside the temporal sensors (8.3 times noise) than in them (5.2
times), which is consistent with interference from the sound equipment; after
tSSS with movement compensation the lag is 40 ms and the response is mainly
temporal, and an analysis without these steps would overstate it (z of 5.20
against 1.87 with the -1 to 0 s baseline). participants.tsv gives the infant's age
as 15, in years by participants.json, while the ear landmarks are 10.7 cm apart,
which fits an infant. Stimuli leave 2.03 to 4.02 s of silence, where the paper
gives 1 to 1.2 s, and none of the 109 intervals fits. The channel typed as ECG
holds no heartbeats. In the paper, 48 infants at 12 months less 17 excluded is
31, but the final sample is 29. The locking measure is not fixed by the Methods,
and in this infant nearly all of its value at theta comes from the number of
sensors: 0.96 (left) and 0.98 (right), against 0.94 and 0.95 for sign-flipped
averages. The questions put to the paper's authors are how a reliable response
was judged, whether the time-frequency response was taken of the average or of
single epochs, whether sub-102 is in the final sample and in which age group,
and how the locking measure was computed and the number of sensors accounted for.

The author's points on the protocol: it does not say when a claim about all
infants or a grand average can be tested on one subject, and the per-infant claim
was tested and the grand average blocked; its rule against downloading files to
disk conflicts with MNE, which needs the recording preloaded, and all 1.7 GB were
streamed into memory; the instruction to read only parts of large recordings did
not fit a claim that needs every epoch; it asks for variation over seeds but not
for a noise reference when the criterion gives only "above zero", and one was
added as an assumption; it does not ask for analysis code to be tested on known
signals, which would have caught the worst bug, and such a check was put in the
notebook; and it does not say how to record a decision rule fixed while the code
was still faulty, which was recorded as a deviation.
E
cat > summaries/mittag-2022-01.md <<'E'
The paper's main finding, that infants at risk for dyslexia lock less strongly to sound modulation at theta (4 to 7 Hz) than control infants, could not be tested, because the dataset holds one infant of unstated risk group where the paper has 53. The links between theta locking and later language and gesture scores could not be tested either, as no scores are included. The reliable auditory steady-state response to amplitude-modulated noise held up in that one infant, under an assumed noise threshold because the paper gives none. The response was weak and does not support the high signal-to-noise ratio the paper describes. The claims on other frequency bands, hemispheres, source location and parents are also untestable here.
E
wc -w summaries/mittag-2022-01.md; grep -nP '—|\brather\b|\*\*' docs/pilot-notes/mittag-2022-01.md summaries/mittag-2022-01.md; awk 'length>82' docs/pilot-notes/mittag-2022-01.md; git status --short | head -20
```

```
119 summaries/mittag-2022-01.md
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
?? .vscode
?? .zprofile
?? .zshrc
?? docs/pilot-notes/mittag-2022-01.md
?? scripts
?? summaries/mittag-2022-01.md
```

**Agent**

I wrote `docs/pilot-notes/mittag-2022-01.md` and `summaries/mittag-2022-01.md` and committed nothing. The dataset has no entry in `targets/dandisets.json`. I used its entry in `targets/openneuro.json`, where `catalystneuro` is empty, so the notes have no conversion sentence.

# mittag-2022, Mittag et al. 2022

One claim reproduced on the dataset and 20 blocked, all for missing data. The reproduced outcome, `sec32-reliable-assr`, rests on an assumption: that a response counts as reliable when it is above the 95th percentile of 200 averages with the sign of half the epochs changed, as the paper gives no level. Both verification rounds agreed with all 21 outcomes, and nothing was proposed after the second, so there was no third round. It pins version 1.0.3, the latest of four. The paper, Mittag, Larson, Taulu, Clarke and Kuhl, "Reduced Theta Sampling in Infants at Risk for Dyslexia across the Sensitive Period of Native Phoneme Learning" (Int. J. Environ. Res. Public Health 19(3):1180), records MEG in 53 infants of 6 and 12 months, 26 of them at risk for dyslexia, during white noise amplitude-modulated at a rate rising from 2 to 80 Hz, and reports a reliable auditory steady-state response in every infant, weaker locking to the stimulus at theta (4 to 7 Hz) in at-risk infants with no group difference in the other bands, and correlations of theta locking with later language and gesture scores. The claims were written from the version of record without its figures; the paper cites no supplement and links no code. Only the reliability claim could be tested, in the one infant deposited; the group, age, hemisphere, source-map, language-score and parent claims could not. In the average of 110 epochs over 78 temporal sensors, z along the modulation rate is 10.91 with the -0.2 to 0 s baseline (95th percentile 7.18) and 1.87 with -1 to 0 s (0.95), and r with the stimulus is 0.036 (0.017) and 0.065 (0.024), under all five seeds and in 28 of 28 tests on all temporal sensors. The response is weak, at 1.72 times the power of noise, so the record does not support the paper's "high signal-to-noise ratio", and it is uneven across bands: at theta, z against false triggers has p of 0.169 with the short baseline and 0.035 with the long one. The outcome also depends on taking the time-frequency response of the average, as single epochs pass only with the largest epochs included and would not support the claim. Round 1 found that the criterion's "z above zero" is met by noise, that a high signal-to-noise ratio was not shown, and that there was no negative control on real data; in reply false triggers, the empty-room recording, a power ratio to noise and a detection limit were added, and the comparison before and after tSSS gave a new finding. Round 2 found numbers in the text that did not match the run it read, among them 7 of 12 locking values with p below 0.05 where 6 were printed; two new runs gave the text's numbers again, and the likely cause is the processor. It also asked for the uneven response to be stated and for the empty-room control to be worded more weakly, which was done. The author's session took about 70 minutes, and the notebook ran in 411 s at first, 957 s after round 1 and 758 s at the end. A transposed cross-talk matrix and a wavelet error that wrongly showed no response were fixed before the first record, the rule for reliability having been fixed on the faulty code and not changed after, and one early run ran out of memory.

The dataset holds the recording of one infant, where the paper's final sample has 53, without the infant's risk group or age group, and it has no CDI score, socioeconomic index or parent data, so 20 of the 21 claims cannot be tested; its README says that it holds a single infant (major). The paper says the data are available on request from a University of Washington server, and searches of Zenodo, figshare and OSF found no public deposit. The README in derivatives/freesurfer describes FreeSurfer files for source imaging that no snapshot holds, and names a 6-month template where the paper used the MRI of a 14-month-old (major). The other data findings are minor. Before tSSS the recording holds a signal locked to the sound's modulation with a lag of 10 to 20 ms, stronger outside the temporal sensors (8.3 times noise) than in them (5.2 times), which is consistent with interference from the sound equipment; after tSSS with movement compensation the lag is 40 ms and the response is mainly temporal, and an analysis without these steps would overstate it (z of 5.20 against 1.87 with the -1 to 0 s baseline). participants.tsv gives the infant's age as 15, in years by participants.json, while the ear landmarks are 10.7 cm apart, which fits an infant. Stimuli leave 2.03 to 4.02 s of silence, where the paper gives 1 to 1.2 s, and none of the 109 intervals fits. The channel typed as ECG holds no heartbeats. In the paper, 48 infants at 12 months less 17 excluded is 31, but the final sample is 29. The locking measure is not fixed by the Methods, and in this infant nearly all of its value at theta comes from the number of sensors: 0.96 (left) and 0.98 (right), against 0.94 and 0.95 for sign-flipped averages. The questions put to the paper's authors are how a reliable response was judged, whether the time-frequency response was taken of the average or of single epochs, whether sub-102 is in the final sample and in which age group, and how the locking measure was computed and the number of sensors accounted for.

The author's points on the protocol: it does not say when a claim about all infants or a grand average can be tested on one subject, and the per-infant claim was tested and the grand average blocked; its rule against downloading files to disk conflicts with MNE, which needs the recording preloaded, and all 1.7 GB were streamed into memory; the instruction to read only parts of large recordings did not fit a claim that needs every epoch; it asks for variation over seeds but not for a noise reference when the criterion gives only "above zero", and one was added as an assumption; it does not ask for analysis code to be tested on known signals, which would have caught the worst bug, and such a check was put in the notebook; and it does not say how to record a decision rule fixed while the code was still faulty, which was recorded as a deviation.

**Summary**

The paper's main finding, that infants at risk for dyslexia lock less strongly to sound modulation at theta (4 to 7 Hz) than control infants, could not be tested, because the dataset holds one infant of unstated risk group where the paper has 53. The links between theta locking and later language and gesture scores could not be tested either, as no scores are included. The reliable auditory steady-state response to amplitude-modulated noise held up in that one infant, under an assumed noise threshold because the paper gives none. The response was weak and does not support the high signal-to-noise ratio the paper describes. The claims on other frequency bands, hemispheres, source location and parents are also untestable here.

## End of run

16 turns, 1 minutes, $0.93 at API prices, result: success.
