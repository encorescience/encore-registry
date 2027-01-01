# spisak-2020 · recorder · run 53109951577

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; python tools/readme_row.py spisak-2020; ls -la transcripts/spisak-2020 summaries | tail -n 40; wc attempts/spisak-2020-01.yaml claims/spisak-2020.yaml transcripts/spisak-2020/*; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(x):
    if isinstance(x,dict):
        if 'ds002608' in json.dumps({k:v for k,v in x.items() if not isinstance(v,(dict,list))}): print(json.dumps(x,indent=1))
        for k,v in x.items():
            if 'ds002608' in k: print(k,json.dumps(v,indent=1))
            w(v)
    elif isinstance(x,list):
        for v in x: w(v)
w(d)
E
```

**Agent calls Bash**

```bash
cat claims/spisak-2020.yaml
```

**Agent calls Bash**

```bash
cat attempts/spisak-2020-01.yaml
```

**Agent calls Bash**

```bash
cat transcripts/spisak-2020/*report.md; head -3 docs/pilot-notes/knierim-2000-02.md | cut -c1-300
```

```
<persisted-output>
Output too large (39.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c976a8be-58c7-4a50-9277-58ff1df08abb/tool-results/bcip1t6tz.txt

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
Output too large (58.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c976a8be-58c7-4a50-9277-58ff1df08abb/tool-results/bmjlqvyta.txt

Preview (first 2KB):
schema_version: 3
id: spisak-2020-01
datasets:
- archive: openneuro
  id: ds002608
  version: 1.0.2
  doi: 10.18112/openneuro.ds002608.v1.0.2
  relation: primary
paper: doi:10.1038/s41467-019-13785-z
date: 2026-12-31
entry: spisak-2020
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 33 more lines not kept]
```

```
<persisted-output>
Output too large (72.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c976a8be-58c7-4a50-9277-58ff1df08abb/tool-results/b1flgqs23.txt

Preview (first 2KB):
# Claims for Spisak et al. (2020), Nature Communications, "Pain-free resting-state functional brain
# connectivity predicts individual pain sensitivity", doi:10.1038/s41467-019-13785-z.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record as served by PubMed Central (PMC6954277, JATS flattened), main text,
# tables and Methods, and the Supplementary Information PDF (Supplementary Tables 1 to 4, Figures 1 to
# 15, Notes 1 and 2). The Peer Review File was only skimmed and is not used. The Source Data file and
# the PDF of the main article were not supplied, so the main figures were read through their legends and
# the text. Quotes are from the main text. Values found only in the supplement are marked so.
#
# The dataset was not looked at. Its archive title ("RPN-signature_Study1") and readme say it is the
# paper's Study 1, used for model training and internal validation, uploaded again from ds001900, the
# accession the paper gives.
#
# Data the paper used
[... 11 more lines not kept]
```

```
<persisted-output>
Output too large (39.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c976a8be-58c7-4a50-9277-58ff1df08abb/tool-results/bap63v154.txt

Preview (first 2KB):
The attempt on Spisak et al. (2020) is finished. All 28 claims were tested: 17 reproduced, 3 partially reproduced, 8 not reproduced, none blocked. The entry check passes, the locked notebook runs cleanly, and the verifier's handover package is built. Nothing was committed or pushed.

**Main caveat:** seven outcomes depend on tiny random differences in image registration. ANTs, the registration software, ignored the seed passed to it, so an earlier run had been unseeded. I fixed the seed at 1 before seeing any seeded results, and several outcomes then changed. For example, left-out r in Study 1 went from 0.41 to 0.65. I ran only these two versions, not the five seeds the protocol asks for, because each takes about 37 minutes of preprocessing.

## 1. Outcomes

† changed between the unseeded and seeded registration runs. ‡ changes with the permutation seed.

| Claim | Outcome | Key result |
|---|---|---|
| `study1-images-link` (added by me) | reproduced | 41 of 41 matched |
| `study1-motion-exclusions` | not reproduced | 5 excluded (paper 4), 8.07% scrubbed (7.1%); the authors' FD files give 4 |
| `study1-pain-sensitivity-range` | reproduced | -1.47 to 1.55 |
| `study1-optimal-hyperparameters` | not reproduced | K 15, ratio 0.999, alpha 0.1 |
| `fig2b-internal-validation` † | reproduced | MSE 0.338, 36.7%, r 0.65; nested search r 0.43 |
| `fig2a-learning-curve` | reproduced | error and gap both fall |
[... 9 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c976a8be-58c7-4a50-9277-58ff1df08abb/tool-results/bcip1t6tz.txt",
 "allow_large": true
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
[... 546 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c976a8be-58c7-4a50-9277-58ff1df08abb/tool-results/b1flgqs23.txt",
 "allow_large": true
}
```

```
1	# Claims for Spisak et al. (2020), Nature Communications, "Pain-free resting-state functional brain
2	# connectivity predicts individual pain sensitivity", doi:10.1038/s41467-019-13785-z.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
4	# protocol as stated in docs/protocol.md.
5	#
6	# Text read: the version of record as served by PubMed Central (PMC6954277, JATS flattened), main text,
7	# tables and Methods, and the Supplementary Information PDF (Supplementary Tables 1 to 4, Figures 1 to
8	# 15, Notes 1 and 2). The Peer Review File was only skimmed and is not used. The Source Data file and
9	# the PDF of the main article were not supplied, so the main figures were read through their legends and
10	# the text. Quotes are from the main text. Values found only in the supplement are marked so.
11	#
12	# The dataset was not looked at. Its archive title ("RPN-signature_Study1") and readme say it is the
13	# paper's Study 1, used for model training and internal validation, uploaded again from ds001900, the
14	# accession the paper gives.
15	#
16	# Data the paper used
17	#   Study 1 (Bochum, training sample): 39 healthy volunteers, 35 after exclusions, the sample of the
18	#   paper's reference 8 (Zunhammer et al. 2016); age 26.1 +/- 3.9, 37% female. Philips Achieva X 3 T,
19	#   32 channels. T1 MPRAGE at 1 mm. Resting-state GE EPI, eyes open, TR 2500 ms, TE 35 ms, 40 slices of
20	#   3 mm with 0.3 mm gap, 3 x 3 mm in plane, 200 volumes, 5 dummy scans, 8 min 37 s. QST on the same
[... 1397 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c976a8be-58c7-4a50-9277-58ff1df08abb/tool-results/bmjlqvyta.txt",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: spisak-2020-01
3	datasets:
4	- archive: openneuro
5	  id: ds002608
6	  version: 1.0.2
7	  doi: 10.18112/openneuro.ds002608.v1.0.2
8	  relation: primary
9	paper: doi:10.1038/s41467-019-13785-z
10	date: 2026-12-31
11	entry: spisak-2020
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 965 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c976a8be-58c7-4a50-9277-58ff1df08abb/tool-results/bap63v154.txt",
 "allow_large": true
}
```

```
1	The attempt on Spisak et al. (2020) is finished. All 28 claims were tested: 17 reproduced, 3 partially reproduced, 8 not reproduced, none blocked. The entry check passes, the locked notebook runs cleanly, and the verifier's handover package is built. Nothing was committed or pushed.
2	
3	**Main caveat:** seven outcomes depend on tiny random differences in image registration. ANTs, the registration software, ignored the seed passed to it, so an earlier run had been unseeded. I fixed the seed at 1 before seeing any seeded results, and several outcomes then changed. For example, left-out r in Study 1 went from 0.41 to 0.65. I ran only these two versions, not the five seeds the protocol asks for, because each takes about 37 minutes of preprocessing.
4	
5	## 1. Outcomes
6	
7	† changed between the unseeded and seeded registration runs. ‡ changes with the permutation seed.
8	
9	| Claim | Outcome | Key result |
10	|---|---|---|
11	| `study1-images-link` (added by me) | reproduced | 41 of 41 matched |
12	| `study1-motion-exclusions` | not reproduced | 5 excluded (paper 4), 8.07% scrubbed (7.1%); the authors' FD files give 4 |
13	| `study1-pain-sensitivity-range` | reproduced | -1.47 to 1.55 |
14	| `study1-optimal-hyperparameters` | not reproduced | K 15, ratio 0.999, alpha 0.1 |
15	| `fig2b-internal-validation` † | reproduced | MSE 0.338, 36.7%, r 0.65; nested search r 0.43 |
16	| `fig2a-learning-curve` | reproduced | error and gap both fall |
17	| `rpn-21-connections` | reproduced | 21, but only 1 shared with the network from the authors' series |
18	| `rpn-four-strongest-connections` | not reproduced | 1 of 4 present |
19	| `rpn-four-strongest-half-of-variance` † | not reproduced | 0.84, 0.83, 0.33 |
20	| `rpn-global-signal` † | partially reproduced | a different connection of the signal |
[... 416 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i -B3 -A25 'ds002608\|spisak' targets/dandisets.json | head -80; ls targets; head -3 docs/pilot-notes/knierim-2000-02.md; for f in zhai-2025-01 zhang-2021-01 zhao-2024-01 aerts-2018-01; do cat summaries/$f.md; echo; echo --; done; sed -n 1,40p tools/readme_row.py; git status --short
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
# 001754 again, on the fixed draft (2026-10-15)

The first repeat attempt, under the rules added for it (docs/agents/author-again.md).
Most of the paper's main findings held up in this data. On-state dSPNs were more excitable and on-state iSPNs less, at the soma and in dendrites, and the M1 receptor and CDGI excitability results held. Two dendritic drug results did not reproduce (SCH 23390 reversal in dSPNs, P = 0.066; no sulpiride effect in iSPNs). Each hinges on one cell whose dendritic sites are only partly in the dandiset. Spine density could not be tested because counting relies on manual steps the paper does not fully describe. The synaptic currents, most acetylcholine comparisons and the dyskinesia scores could not be tested, since the dandiset holds too few cells or mice.
[... 62 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -A25 'ds002608' targets/openneuro.json | head -40; grep -c catalystneuro targets/openneuro.json targets/dandisets.json; ls -la scripts | head -3
```

```
35007:   "id": "ds002608",
35008-   "name": "RPN-signature_Study1",
35009:   "url": "https://openneuro.org/datasets/ds002608/versions/1.0.2",
35010:   "doi": "10.18112/openneuro.ds002608.v1.0.2",
35011-   "published_version": "1.0.2",
35012-   "git_commit": "b1f1723f810a92e684e280965f7f63288b639641",
35013-   "versions": 3,
35014-   "latest": true,
35015-   "published": "2022-07-22",
35016-   "license": "CC0",
35017-   "bids_version": "1.1.1",
35018-   "modalities": [
35019-    "mri"
35020-   ],
35021-   "subjects": 41,
35022-   "sessions": [],
35023-   "tasks": [
35024-    "resting-state"
35025-   ],
35026-   "asset_count": 87,
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 35033,35060p targets/openneuro.json
```

```
"validation": {
    "errors": 0,
    "warnings": 2750,
    "codes": [
     "JSON_KEY_RECOMMENDED",
     "SIDECAR_KEY_RECOMMENDED"
    ]
   },
   "events": 0,
   "derivatives": [],
   "layout": {
    "CHANGES": {
     "files": 1,
     "size": 122
    },
    "README": {
     "files": 1,
     "size": 462
    },
    "T1w.json": {
[... 8 more lines not kept]
```

**Agent**

The registry entry for this dataset sits in `targets/openneuro.json`, not `dandisets.json`. I'm checking its CatalystNeuro field there, then writing both files.

**Agent calls Bash**

```bash
python - <<'E'
import json
def w(x):
    if isinstance(x,dict):
        if x.get('id')=='ds002608': print({k:v for k,v in x.items() if k not in('layout',)})
        for v in x.values(): w(v)
    elif isinstance(x,list):
        for v in x: w(v)
w(json.load(open('targets/openneuro.json')))
E
```

```
{'id': 'ds002608', 'name': 'RPN-signature_Study1', 'url': 'https://openneuro.org/datasets/ds002608/versions/1.0.2', 'doi': '10.18112/openneuro.ds002608.v1.0.2', 'published_version': '1.0.2', 'git_commit': 'b1f1723f810a92e684e280965f7f63288b639641', 'versions': 3, 'latest': True, 'published': '2022-07-22', 'license': 'CC0', 'bids_version': '1.1.1', 'modalities': ['mri'], 'subjects': 41, 'sessions': [], 'tasks': ['resting-state'], 'asset_count': 87, 'size_gb': 5.2375, 'snapshot_size_gb': 5.2375, 'data_standards': ['BIDS', 'NIfTI'], 'validation': {'errors': 0, 'warnings': 2750, 'codes': ['JSON_KEY_RECOMMENDED', 'SIDECAR_KEY_RECOMMENDED']}, 'events': 0, 'derivatives': [], 'files': [{'path': 'CHANGES', 'size': 122, 'id': '20f74079a15c48fc06cbbe8cbb8c16b1810859c3', 'git_sha1': '20f74079a15c48fc06cbbe8cbb8c16b1810859c3'}, {'path': 'README', 'size': 462, 'id': 'fc85e1616304a4a061cea234166226e340751670', 'git_sha1': 'fc85e1616304a4a061cea234166226e340751670'}, {'path': 'dataset_description.json', 'size': 848, 'id': '59c3f17aeb1dc4454b54be604bd7982dfba4f8cd', 'git_sha1': '59c3f17aeb1dc4454b54be604bd7982dfba4f8cd'}, {'path': 'T1w.json', 'size': 658, 'id': '266c47a9cc0198d4d8120b18557c60f0619a50b1', 'git_sha1': '266c47a9cc0198d4d8120b18557c60f0619a50b1'}, {'path': 'task-rest_bold.json', 'size': 688, 'id': 'cdfbc07299e639f2e7b4ea547c7ec255e9ba7e16', 'git_sha1': 'cdfbc07299e639f2e7b4ea547c7ec255e9ba7e16'}], 'readme': True, 'species': ['Human'], 'approaches': [], 'keywords': [], 'papers': [{'doi': '10.1038/s41467-019-13785-z', 'title': 'Pain-free resting-state functional brain connectivity predicts individual pain sensitivity', 'relation': 'metadata', 'resource_type': 'JournalArticle', 'preprint': False, 'pmid': '31924769', 'pmcid': 'PMC6954277'}], 'catalystneuro': []}
```

**Agent calls Bash**

```bash
cat > $TMPDIR/n.py <<'E'
import textwrap
P=["""No claim can be tested on the dataset alone, as it holds images without the pain measures. The 17 claims that join its images to the authors' tables and series (`with_inputs`) are counted apart, with five reproduced, three partially and nine not reproduced, and none is blocked. The link claim `study1-images-link`, which the author added and which matches all 41 images to the authors' files by number, is left out of these counts and reproduced, and so are the ten claims on data elsewhere (`data: elsewhere`), of which eight reproduced, one partially and one not. One outcome rests on an assumption, `suppfig11-12-prediction-by-modality`, that Study 1 and the model come from the images while Studies 2 and 3 come from the authors' processed series, and nine are marked seed sensitive. The first verification round agreed with 24 of the 28 outcomes and differed on `rpn-global-signal`, `supp-table4-bootstrap-weights`, `fig3-key-nodes` and `table1-study1-largest-effects`. The second round agreed with all 28, and nothing was proposed after it, so there was no third round. It pins version 1.0.2. The paper, "Pain-free resting-state functional brain connectivity predicts individual pain sensitivity" (Nature Communications, doi:10.1038/s41467-019-13785-z), trains an elastic net on the connectivity of 35 healthy volunteers (Study 1, this dataset) to predict a composite of heat, cold and mechanical pain thresholds, and reports that the resulting network of 21 connections, the RPN-signature, predicts pain sensitivity in left-out participants (r = 0.63) and in two independent samples (r = 0.43 and 0.47). The claims were written from the version of record, the supplement and the authors' code, without the images of the main figures. Every claim could be tested, but those on Studies 2 and 3 only on the authors' processed data, as the raw images of Study 2 (OpenNeuro ds002609) were not read and none were found for Study 3. FSL and AFNI were replaced by Python equivalents, because an entry is installed from a Python lock file only. From the images the left-out prediction gives MSE 0.385, 27.8% explained variance and r = 0.54, out of tolerance with both p below 0.05, but when the search for hyperparameters is repeated in shuffled scores, on the code's short grid, p is 0.485 and 0.505, so the images give no evidence of prediction beyond what the search itself finds. Only one of the paper's four strongest connections is in the network from the images, and four of seven key regions are, no more than chance gives. The authors' own series at the paper's hyperparameters give r = 0.627 and all four connections in the paper's order, so the network failures show sensitivity to preprocessing and not that the paper's result is wrong. Trained and tested on those series, the model reproduces Study 2 (MSE 0.524, r = 0.429) and Study 3 in part (explained variance 15.1% against 17.0%, and only with the scores centred on the Study 3 mean), while the model trained on the images has r = 0.08 and -0.12 there, across two preprocessings. `study1-motion-exclusions` fails through the substitute for mcflirt, which excludes five participants where the authors' motion files give the paper's four. `table1-study2-no-confounds` fails at p = 0.048 for the MRI to QST delay, 0.048 to 0.052 over five seeds, where the paper has 0.058. The noise claim holds only for noise on the connectivity features, and it and the drop-out claim hold through the participants the model was fitted to. Round 1 found that one registration seed decides several outcomes, that the published permutation test does not repeat the search, and that the substitute for mcflirt was partly tuned to the authors' motion values; the copy it read also had other numbers for the images than the record, from a run on another machine with the same code and seed. In reply the author fixed the processor kernels, revised the preprocessing and ran more registration seeds, which changed the numbers of every claim on the images and five outcomes, among them `fig2b-internal-validation` from reproduced to partially reproduced and `rpn-21-connections` from reproduced to not reproduced. Round 2 found sentences the outputs did not support, which were corrected, and led to two more registration seeds, five in all: the 25 connections behind `rpn-21-connections` come from one seed, and the other four give 21 to 23, which would be reproduced. The author asked a reader no questions. The notebook took 51 minutes at first, 37 of them preprocessing, and the three notebooks 34, 24 and 24 minutes at the end. During development the first anatomical pipeline was too slow, tissue segmentation failed in participant 005 and one run timed out, all fixed, and in the first revision a faulty command hung for an hour, which left time for only three registration seeds in that round.""",
"""The dataset holds images only, with no `participants.tsv` or other table, so the pain thresholds, age, sex and every other measure of the paper are missing (major). They are in the authors' GitHub repository (spisakt/RPN-signature) and can be joined by participant number, but the README, which names the paper and the project's web page, does not say that they are missing. The other findings on the data are minor. `task-rest_bold.json` describes a T1 sequence (echo time 0.00207 s, inversion time 0.9 s, flip angle 9) and not the functional scan, `T1w.json` has the repetition and echo times the paper gives for the scanner of Study 2 (2300 and 2.07 ms, where Study 1 had 8500 and 3.9 ms), and SliceTiming is missing, while the repetition time of the functional scan is right; the finding was rated major and lowered to minor in round 2. The dataset has 41 participants where the paper has 39, and nothing in it says that 010 and 014 were excluded beforehand, as the authors' table marks, nor which 35 were analysed. In the paper's code, the published Study 3 series are shorter than their framewise displacement (FD) in all 29 participants and frames are removed by FD position again, which suggests that frames other than those with high FD are dropped; the code counts 8 motion exclusions where FD alone gives 5, and the 19 participants analysed depend on it. On the authors' own series the hyperparameter grid of the Methods selects K 15, ratio 0.1 and alpha 0.01, and only the code's short grid selects the reported 25, 0.999 and 0.005. The permutation test of the internal validation does not repeat that search; with the short grid searched again in 500 shuffles the authors' series give p = 0.058 for MSE and 0.080 for r, where the test as published gives p below 0.001, though a nested search on the same series still predicts (r 0.561, p 0.0004), and the external validation is not affected. In the paper, the mean absolute errors of Supplementary Table 1 (0.271, 0.553 and 0.248) fit median absolute errors, and Supplementary Note 2 says that noise was added to the regional time series where its code adds it to the connectivity features. The questions put to the paper's authors are whether the Study 3 scores were centred on their own mean for the printed MSE and p, how the share of variance of the four strongest connections was computed, which parcels are the dlPFC and the habenula, whether 6 CompCor components were used (Methods) or 5 (code), and how the two Study 1 participants without a heat pain threshold were scored.""",
"""The author's points on the protocol: it does not say whether to substitute software that cannot be pinned, here FSL and AFNI, or to block the claims, and it was substituted and recorded; the five-seed rule does not cover a 37-minute preprocessing step that many claims share, and one seed was used at first with seven claims marked seed sensitive; some criteria fix seed 0 or 1 while the protocol derives the seed from the claim, and the criterion was followed with 1000 to 4000 added; it is unclear whether the author may change the `data` field, and `data`, `where` and `depends_on` were changed on some claims but no statement, expected value or criterion; it does not say whether the authors' processed series may stand in for raw images, and the images were used for Study 1 and the series for Studies 2 and 3, with variants shown; and the 60-minute limit leaves little room for fMRI preprocessing, which is why the raw images of Study 2 were not used."""]
open('docs/pilot-notes/spisak-2020-01.md','w').write("# spisak-2020, Spisak et al. 2020\n\n"+"\n\n".join(textwrap.fill(p,80,break_long_words=False,break_on_hyphens=False) for p in P)+"\n")
S="""The paper's central finding, that resting-state connectivity predicts individual pain sensitivity, held up only in part in these images. Predicted and measured sensitivity correlated in left-out participants (r = 0.54 against 0.63 in the paper), but no better than the same kind of model search achieves on shuffled scores. Prediction in two independent samples held in one and partly in the other, tested only on the authors' processed data. The predictive network did not reproduce, as most of its strongest connections were absent, probably because the paper's preprocessing software was replaced by substitutes; the authors' own processed series do return them. The predicted score was also associated with warmth detection and a heat pain measure, where the paper reports no such associations."""
open('summaries/spisak-2020-01.md','w').write(S+"\n")
print(len(S.split()),[len(p.split()) for p in P])
import re
t="\n".join(P)+S
print(re.findall(r"—|\brather\b|\*\*",t))
E
python $TMPDIR/n.py; git status --short docs summaries; cat docs/pilot-notes/spisak-2020-01.md
```

```
122 [786, 442, 170]
[]
?? docs/pilot-notes/spisak-2020-01.md
?? summaries/spisak-2020-01.md
# spisak-2020, Spisak et al. 2020

No claim can be tested on the dataset alone, as it holds images without the pain
measures. The 17 claims that join its images to the authors' tables and series
(`with_inputs`) are counted apart, with five reproduced, three partially and
nine not reproduced, and none is blocked. The link claim `study1-images-link`,
which the author added and which matches all 41 images to the authors' files by
number, is left out of these counts and reproduced, and so are the ten claims on
data elsewhere (`data: elsewhere`), of which eight reproduced, one partially and
one not. One outcome rests on an assumption,
`suppfig11-12-prediction-by-modality`, that Study 1 and the model come from the
images while Studies 2 and 3 come from the authors' processed series, and nine
are marked seed sensitive. The first verification round agreed with 24 of the 28
outcomes and differed on `rpn-global-signal`, `supp-table4-bootstrap-weights`,
`fig3-key-nodes` and `table1-study1-largest-effects`. The second round agreed
with all 28, and nothing was proposed after it, so there was no third round. It
[... 97 more lines not kept]
```

**Agent**

The summary is a couple of words over the limit, so I'm tightening it, and making the opening count line match the printed row.

**Agent calls Bash**

```bash
cd $PWD && python - <<'E'
import os
p=os.environ['TMPDIR']+'/n.py'
s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
r("No claim can be tested on the dataset alone, as it holds images without the pain measures.","No claim is counted as reproduced, partially reproduced, not reproduced or blocked on the dataset alone, as it holds images without the pain measures.")
r("(r = 0.54 against 0.63 in the paper), but no better than the same kind of model search achieves on shuffled scores","(r = 0.54 against 0.63), but no better than a similar model search achieves on shuffled scores")
r("as most of its strongest connections were absent, probably because the paper's preprocessing software was replaced by substitutes; the authors' own processed series do return them","most likely because substitutes replaced the paper's preprocessing software; the authors' own processed series do return its strongest connections")
open(p,'w').write(s)
E
python $TMPDIR/n.py; head -12 docs/pilot-notes/spisak-2020-01.md; cat summaries/spisak-2020-01.md; git status --short docs summaries entries attempts claims
```

```
110 [793, 442, 170]
[]
# spisak-2020, Spisak et al. 2020

No claim is counted as reproduced, partially reproduced, not reproduced or
blocked on the dataset alone, as it holds images without the pain measures. The
17 claims that join its images to the authors' tables and series (`with_inputs`)
are counted apart, with five reproduced, three partially and nine not
reproduced, and none is blocked. The link claim `study1-images-link`, which the
author added and which matches all 41 images to the authors' files by number, is
left out of these counts and reproduced, and so are the ten claims on data
elsewhere (`data: elsewhere`), of which eight reproduced, one partially and one
not. One outcome rests on an assumption, `suppfig11-12-prediction-by-modality`,
that Study 1 and the model come from the images while Studies 2 and 3 come from
The paper's central finding, that resting-state connectivity predicts individual pain sensitivity, held up only in part in these images. Predicted and measured sensitivity correlated in left-out participants (r = 0.54 against 0.63), but no better than a similar model search achieves on shuffled scores. Prediction in two independent samples held in one and partly in the other, tested only on the authors' processed data. The predictive network did not reproduce, most likely because substitutes replaced the paper's preprocessing software; the authors' own processed series do return its strongest connections. The predicted score was also associated with warmth detection and a heat pain measure, where the paper reports no such associations.
?? docs/pilot-notes/spisak-2020-01.md
?? summaries/spisak-2020-01.md
```

**Agent calls Bash**

```bash
python - <<'E'
import os
p=os.environ['TMPDIR']+'/n.py'
s=open(p).read()
a="is left out of these counts and reproduced, and so are the ten claims on data elsewhere (`data: elsewhere`), of which eight reproduced, one partially and one not."
assert s.count(a)==1
s=s.replace(a,"is left out of these counts and reproduced. The ten claims on data elsewhere (`data: elsewhere`) are left out too, with eight reproduced, one partially and one not reproduced.")
open(p,'w').write(s)
E
python $TMPDIR/n.py; cat docs/pilot-notes/spisak-2020-01.md
```

```
110 [794, 442, 170]
[]
# spisak-2020, Spisak et al. 2020

No claim is counted as reproduced, partially reproduced, not reproduced or
blocked on the dataset alone, as it holds images without the pain measures. The
17 claims that join its images to the authors' tables and series (`with_inputs`)
are counted apart, with five reproduced, three partially and nine not
reproduced, and none is blocked. The link claim `study1-images-link`, which the
author added and which matches all 41 images to the authors' files by number, is
left out of these counts and reproduced. The ten claims on data elsewhere
(`data: elsewhere`) are left out too, with eight reproduced, one partially and
one not reproduced. One outcome rests on an assumption,
`suppfig11-12-prediction-by-modality`, that Study 1 and the model come from the
images while Studies 2 and 3 come from the authors' processed series, and nine
are marked seed sensitive. The first verification round agreed with 24 of the 28
outcomes and differed on `rpn-global-signal`, `supp-table4-bootstrap-weights`,
`fig3-key-nodes` and `table1-study1-largest-effects`. The second round agreed
with all 28, and nothing was proposed after it, so there was no third round. It
pins version 1.0.2. The paper, "Pain-free resting-state functional brain
[... 96 more lines not kept]
```

**Agent**

# spisak-2020, Spisak et al. 2020

No claim is counted as reproduced, partially reproduced, not reproduced or
blocked on the dataset alone, as it holds images without the pain measures. The
17 claims that join its images to the authors' tables and series (`with_inputs`)
are counted apart, with five reproduced, three partially and nine not
reproduced, and none is blocked. The link claim `study1-images-link`, which the
author added and which matches all 41 images to the authors' files by number, is
left out of these counts and reproduced. The ten claims on data elsewhere
(`data: elsewhere`) are left out too, with eight reproduced, one partially and
one not reproduced. One outcome rests on an assumption,
`suppfig11-12-prediction-by-modality`, that Study 1 and the model come from the
images while Studies 2 and 3 come from the authors' processed series, and nine
are marked seed sensitive. The first verification round agreed with 24 of the 28
outcomes and differed on `rpn-global-signal`, `supp-table4-bootstrap-weights`,
`fig3-key-nodes` and `table1-study1-largest-effects`. The second round agreed
with all 28, and nothing was proposed after it, so there was no third round. It
pins version 1.0.2. The paper, "Pain-free resting-state functional brain
connectivity predicts individual pain sensitivity" (Nature Communications,
doi:10.1038/s41467-019-13785-z), trains an elastic net on the connectivity of 35
healthy volunteers (Study 1, this dataset) to predict a composite of heat, cold
and mechanical pain thresholds, and reports that the resulting network of 21
connections, the RPN-signature, predicts pain sensitivity in left-out
participants (r = 0.63) and in two independent samples (r = 0.43 and 0.47). The
claims were written from the version of record, the supplement and the authors'
code, without the images of the main figures. Every claim could be tested, but
those on Studies 2 and 3 only on the authors' processed data, as the raw images
of Study 2 (OpenNeuro ds002609) were not read and none were found for Study 3.
FSL and AFNI were replaced by Python equivalents, because an entry is installed
from a Python lock file only. From the images the left-out prediction gives MSE
0.385, 27.8% explained variance and r = 0.54, out of tolerance with both p below
0.05, but when the search for hyperparameters is repeated in shuffled scores, on
the code's short grid, p is 0.485 and 0.505, so the images give no evidence of
prediction beyond what the search itself finds. Only one of the paper's four
strongest connections is in the network from the images, and four of seven key
regions are, no more than chance gives. The authors' own series at the paper's
hyperparameters give r = 0.627 and all four connections in the paper's order, so
the network failures show sensitivity to preprocessing and not that the paper's
result is wrong. Trained and tested on those series, the model reproduces Study
2 (MSE 0.524, r = 0.429) and Study 3 in part (explained variance 15.1% against
17.0%, and only with the scores centred on the Study 3 mean), while the model
trained on the images has r = 0.08 and -0.12 there, across two preprocessings.
`study1-motion-exclusions` fails through the substitute for mcflirt, which
excludes five participants where the authors' motion files give the paper's
four. `table1-study2-no-confounds` fails at p = 0.048 for the MRI to QST delay,
0.048 to 0.052 over five seeds, where the paper has 0.058. The noise claim holds
only for noise on the connectivity features, and it and the drop-out claim hold
through the participants the model was fitted to. Round 1 found that one
registration seed decides several outcomes, that the published permutation test
does not repeat the search, and that the substitute for mcflirt was partly tuned
to the authors' motion values; the copy it read also had other numbers for the
images than the record, from a run on another machine with the same code and
seed. In reply the author fixed the processor kernels, revised the preprocessing
and ran more registration seeds, which changed the numbers of every claim on the
images and five outcomes, among them `fig2b-internal-validation` from reproduced
to partially reproduced and `rpn-21-connections` from reproduced to not
reproduced. Round 2 found sentences the outputs did not support, which were
corrected, and led to two more registration seeds, five in all: the 25
connections behind `rpn-21-connections` come from one seed, and the other four
give 21 to 23, which would be reproduced. The author asked a reader no
questions. The notebook took 51 minutes at first, 37 of them preprocessing, and
the three notebooks 34, 24 and 24 minutes at the end. During development the
first anatomical pipeline was too slow, tissue segmentation failed in
participant 005 and one run timed out, all fixed, and in the first revision a
faulty command hung for an hour, which left time for only three registration
seeds in that round.

The dataset holds images only, with no `participants.tsv` or other table, so the
pain thresholds, age, sex and every other measure of the paper are missing
(major). They are in the authors' GitHub repository (spisakt/RPN-signature) and
can be joined by participant number, but the README, which names the paper and
the project's web page, does not say that they are missing. The other findings
on the data are minor. `task-rest_bold.json` describes a T1 sequence (echo time
0.00207 s, inversion time 0.9 s, flip angle 9) and not the functional scan,
`T1w.json` has the repetition and echo times the paper gives for the scanner of
Study 2 (2300 and 2.07 ms, where Study 1 had 8500 and 3.9 ms), and SliceTiming
is missing, while the repetition time of the functional scan is right; the
finding was rated major and lowered to minor in round 2. The dataset has 41
participants where the paper has 39, and nothing in it says that 010 and 014
were excluded beforehand, as the authors' table marks, nor which 35 were
analysed. In the paper's code, the published Study 3 series are shorter than
their framewise displacement (FD) in all 29 participants and frames are removed
by FD position again, which suggests that frames other than those with high FD
are dropped; the code counts 8 motion exclusions where FD alone gives 5, and the
19 participants analysed depend on it. On the authors' own series the
hyperparameter grid of the Methods selects K 15, ratio 0.1 and alpha 0.01, and
only the code's short grid selects the reported 25, 0.999 and 0.005. The
permutation test of the internal validation does not repeat that search; with
the short grid searched again in 500 shuffles the authors' series give p = 0.058
for MSE and 0.080 for r, where the test as published gives p below 0.001, though
a nested search on the same series still predicts (r 0.561, p 0.0004), and the
external validation is not affected. In the paper, the mean absolute errors of
Supplementary Table 1 (0.271, 0.553 and 0.248) fit median absolute errors, and
Supplementary Note 2 says that noise was added to the regional time series where
its code adds it to the connectivity features. The questions put to the paper's
authors are whether the Study 3 scores were centred on their own mean for the
printed MSE and p, how the share of variance of the four strongest connections
was computed, which parcels are the dlPFC and the habenula, whether 6 CompCor
components were used (Methods) or 5 (code), and how the two Study 1 participants
without a heat pain threshold were scored.

The author's points on the protocol: it does not say whether to substitute
software that cannot be pinned, here FSL and AFNI, or to block the claims, and
it was substituted and recorded; the five-seed rule does not cover a 37-minute
preprocessing step that many claims share, and one seed was used at first with
seven claims marked seed sensitive; some criteria fix seed 0 or 1 while the
protocol derives the seed from the claim, and the criterion was followed with
1000 to 4000 added; it is unclear whether the author may change the `data`
field, and `data`, `where` and `depends_on` were changed on some claims but no
statement, expected value or criterion; it does not say whether the authors'
processed series may stand in for raw images, and the images were used for Study
1 and the series for Studies 2 and 3, with variants shown; and the 60-minute
limit leaves little room for fMRI preprocessing, which is why the raw images of
Study 2 were not used.

---

The paper's central finding, that resting-state connectivity predicts individual pain sensitivity, held up only in part in these images. Predicted and measured sensitivity correlated in left-out participants (r = 0.54 against 0.63), but no better than a similar model search achieves on shuffled scores. Prediction in two independent samples held in one and partly in the other, tested only on the authors' processed data. The predictive network did not reproduce, most likely because substitutes replaced the paper's preprocessing software; the authors' own processed series do return its strongest connections. The predicted score was also associated with warmth detection and a heat pain measure, where the paper reports no such associations.

## End of run

16 turns, 2 minutes, $1.37 at API prices, result: success.
