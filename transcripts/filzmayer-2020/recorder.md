# filzmayer-2020 · recorder · run 51988284053

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5 | while read f; do echo "=== $f"; cat "$f"; done; echo; python tools/readme_row.py filzmayer-2020; ls -la transcripts/filzmayer-2020 entries/filzmayer-2020 summaries | head -60; wc attempts/filzmayer-2020-01.yaml claims/filzmayer-2020.yaml transcripts/filzmayer-2020/*.md
```

```
<persisted-output>
Output too large (40.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bb447a65-7b0b-4b2e-80be-ddb71d5afe41/tool-results/bjbvgmobp.txt

Preview (first 2KB):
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
criterion fixes only the evaluation scheme. The first verification round
agreed with 14 of the 15 outcomes and gave `group-b-subset` as blocked where
the record had not reproduced; the author took it. The second round agreed
with all 15, and nothing was proposed after it, so there was no third round.
It pins version 1.0.0, the only version. The paper, Adams, "High-accuracy
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o):
    if isinstance(o,dict):
        if any(isinstance(v,str) and v in('SPARC:124','124') for v in o.values()): print(json.dumps(o,indent=1)[:5000])
        for k,v in o.items():
            if k=='SPARC:124': print(k,json.dumps(v,indent=1)[:5000])
            w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)
E
```

```
(Bash completed with no output)
```

**Agent calls Read**

```json
{
 "file_path": "claims/filzmayer-2020.yaml"
}
```

```
1	# Claims for Filzmayer, Elfers, Michel et al. (2020), Scientific Reports, "Compression and
2	# stretch sensitive submucosal neurons of the porcine and human colon" (SPARC dataset 124).
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
4	# 2026-12-26, protocol as stated in docs/protocol.md, reader role.
5	#
6	# Text read: the open access full text served by Europe PMC (PMC7428018, JATS), with Results,
7	# Discussion, Methods and figure legends, and the Supplementary Information (docx), which holds
8	# only two figures of the stretching tool and the legend of Supplementary Video 1. No PDF was
9	# supplied, so the main figures were not seen. Values shown only in the plots of Figures 1, 2
10	# and 6 are therefore not in this file; claims rest on the text and the legends.
11	#
12	# Code: the paper links none. The analysis was done in Turbo SM 64 or Neuroplex, GraphPad Prism,
13	# SigmaPlot, Igor Pro, ImageJ and Zeiss Axio Vision. No criterion takes a detail from code.
14	#
15	# Dataset, from its title and description on the archive only: in vitro imaging of
16	# mechanosensitive submucous neurons in the porcine colon, challenged with compression and
17	# stretch. The human recordings are not mentioned there; their claims are kept, as the paper's
18	# findings. The paper itself names no deposit ("available within the paper and its
19	# Supplementary Information files").
20	#
[... 771 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/filzmayer-2020-01.yaml"
}
```

```
1	schema_version: 3
2	id: filzmayer-2020-01
3	datasets:
4	- archive: sparc
5	  id: '124'
6	  version: '2'
7	  doi: 10.26275/0khe-2os4
8	  relation: primary
9	paper: doi:10.1038/s41598-020-70216-6
10	date: 2026-12-26
11	entry: filzmayer-2020
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 925 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "transcripts/filzmayer-2020/author-report.md"
}
```

```
1	# Report: filzmayer-2020 on SPARC:124, version 2
2	
3	All 39 claims are blocked. The dataset holds one voltage trace for each of 158 pig neurons, and it lacks the labels and measurements the claims need. The entry passes its checks (0 errors), runs cleanly, and the handover is built. I have not verified my own work.
4	
5	## 1. Outcomes
6	
7	| Claims | Outcome | Reason |
8	|---|---|---|
9	| fig1a, fig1b, fig2a, fig2b (counts and burst frequency by region) | blocked, `metadata_insufficient` | No proximal or distal label |
10	| no-age-effect-responsiveness | blocked, `metadata_insufficient` | The criterion needs a within-region test; pooled comparison shown |
11	| fig1-compression-reproducible, fig2-stretch-reproducible | blocked, `data_missing` | One recording per neuron |
12	| compression-sensitive-percent, stretch-sensitive-percent | blocked, `data_missing` | No neuron totals |
13	| stretch-area-change, fig3a, fig3b, similar-distortion-nonresponders | blocked, `data_missing` | No neuron areas or non-responders |
14	| fig4 (3 claims) | blocked, `data_missing` | No ganglion has both stimuli |
15	| Staining, neuron counts and NOS (13 claims) | blocked, `data_missing` | No immunohistochemistry |
16	| Human (9 claims), pig-human-comparable | blocked, `data_missing` | No human recordings |
17	
18	**Age claim, with regions pooled:**
19	- **Responsive neurons per ganglion:** no difference between age groups (compression p = 0.133, stretch p = 0.927).
20	- **Burst frequency under compression:** no difference at any of 14 spike-detector settings.
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5 | tee $TMPDIR/l; for f in $(sed -n 2,3p $TMPDIR/l); do echo "=== $f"; cat $f; done
```

```
docs/pilot-notes/adams-2017-01.md
docs/pilot-notes/aimon-2019-01.md
docs/pilot-notes/alasfour-2024-01.md
docs/pilot-notes/allen-2026-01.md
docs/pilot-notes/alonso-2020-01.md
=== docs/pilot-notes/aimon-2019-01.md
# aimon-2019, Aimon et al. 2019

Four claims reproduced on the dataset and 21 blocked, 14 for insufficient
metadata and seven for missing data; the two claims on data elsewhere are
counted apart, with `s2-psf-resolution`, tested on the paper's own bead widths
in S1 Data, reproduced and `s27-two-photon-comparison` blocked, as the
two-photon data of Mann and colleagues cannot be identified. Two outcomes rest
on an assumption: `fig5-turning-components-r` and `fig5-v-precedes-lag` take
the inverted V and claw-like shapes from the colours the paper's code gives the
components, as the shapes could not be judged from the maps. The first
verification round agreed with 25 of the 27 outcomes and gave
`fig5-turning-components-r` as partially reproduced and `fig5-v-precedes-lag`
as blocked where the record had reproduced and not reproduced; the author kept
the first, and with saved checkpoint copies of the turning notebooks that
[... 188 more lines not kept]
```

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5 | sed -n '4,5p'); do echo "=== $f"; cat $f; done
```

```
=== docs/pilot-notes/allen-2026-01.md
# allen-2026, Allen et al. 2026

Fifteen claims reproduced on the dataset, one partially, one not reproduced
and four blocked, all four for missing data; the ten transcriptomic claims,
whose reads and assembly are in NCBI SRA and TSA (`data: elsewhere`), are
counted apart, with seven reproduced, two partially and one not reproduced.
One outcome, `fig4a-pca`, rests on an assumption. The first verification round
agreed with 28 of the 31 outcomes and gave `fig2g-attack-willingness` as
reproduced where the record had not reproduced, and
`sfig3-prey-velocity-unchanged` and `rnaseq-assembly` as partially reproduced
where it had reproduced; the author took all three. The second round agreed
with all 31, and nothing was proposed after it, so there was no third round. It
pins version 439366, the only public version. The paper, Allen, Yan, Kuan et
al., "Neurometabolic rewiring in squid (Sepioteuthis lessoniana) optic lobes
drives behavioral plasticity and visual integration under environmental
acidification" (Communications Biology 9:229), rears bigfin reef squid at pH
8.2, with 7 days at pH 7.8 after 90 days (acute-OA) or at pH 7.8 from hatching
(chronic-OA), and reports a higher metabolic rate, lower ammonia excretion and
higher blood pH, PCO2 and [HCO3-] under chronic-OA, more time in the upper half
[... 192 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/pilot-notes/adams-2017-01.md | tail -n +28; echo ======; python tools/readme_row.py filzmayer-2020; ls transcripts/filzmayer-2020; ls summaries | tail -5; for f in $(ls -t summaries/*|head -3); do echo "== $f"; cat $f; done; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
print(type(d),len(d), list(d)[:5] if isinstance(d,dict) else d[0])
E
grep -n -i 'sparc:124\|"124"\|filzmayer\|0khe' -A12 -B12 targets/dandisets.json | head -80
```

```
under its assumption. No reading of Table 7 comes within tolerance in any of
192 combinations under any seed: the best is 83.0% accuracy (AUC 0.90), and
only in schemes where test participants enter the fitting; with
pre-processing inside the folds accuracy is at most 58.5% (AUC 0.53). The
same biased schemes give median accuracies of 78% to 81% on random features.
The latency, ensemble, LDA, weight, single-feature and 400-word claims fail
under the every-reading rule, and the single-feature comparison cannot tell
features apart, as the ensemble is below the 62.3% of calling everyone
non-PD. Group B gives at most 75.9% accuracy and AUC 0.635 in 256
combinations under the claim seed, and the clinician and combined abstract claims fail. The two
Welch ANOVAs (Figs 7 and 9) reproduce only when P_PD is grouped by predicted
class, cut from P_PD itself, which gives a large F by construction (118 of
120 Group A readings on random features); grouped by true status they do
not, and the record says the match is not evidence. Round 1 found that
circular grouping, that schemes b, c and e-b are biased upward, that the
Group B levodopa reading rested on an unmarked assumption, and that the
no-LDA arm is in effect a seven-model ensemble, as QDA failed in 436 of 480
group fits; in reply a random-feature baseline was added, the Fig 7 and Fig 9
question went to a reader in `questions/adams-2017.yaml`, and a new check of
the Group B data found 819 rows in 78 of the 116 files with negative press
[... 74 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/filzmayer-2020/verifier-1-report.md
```

```
**Verifier report, round 1: doi:10.1038/s41598-020-70216-6 against SPARC:124 v2**

All 39 claims in the claims file come out blocked. That matches the notebook, and I found no problem that changes an outcome.

My view was not fully independent, because the status table was left in cell 0 and I saw the author's 39 statuses before judging. I based each outcome on the notebook outputs, the claims file and my own archive queries.

**Archive check.** I queried the API and read `readme.md`, the metadata CSVs, `subjects.xlsx`, `samples.xlsx`, `dataset_description.xlsx` and `primary/manifest.xlsx`.
- `files/` holds 54 trace workbooks (29 compression, 25 stretch) and four metadata sheets.
- `samples.xlsx` gives "Colon, inner submucosal plexus" for all 54 samples. The `involvesAnatomicalRegion` field is empty for all 54.
- There are no images, staining, neuron areas or human files.
- The readme and `dataset_description.xlsx` name proximal and distal colon only for the study as a whole.

## A. Outcomes

| Claim id | Outcome | Reason |
|---|---|---|
| fig1-compression-reproducible | blocked: data_missing | One trace per neuron (cells 3, 6). Both readings need a second injection. |
| fig1a-compression-count-by-region | blocked: metadata_insufficient | No region or application label (cell 5; confirmed in the archive metadata). |
| fig1b-compression-burst-by-region | blocked: metadata_insufficient | As fig1a. Burst frequency can be computed but not split by region. |
| fig2-stretch-reproducible | blocked: data_missing | One trace per neuron, no second stretch. |
[... 96 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/filzmayer-2020; for f in *-report.md; do case $f in author-report.md|verifier-1-report.md);; *) echo "=== $f"; cat $f;; esac; done
```

```
=== author-revise-1-report.md
**No outcome changed.** The verifier agreed that all 39 claims are blocked, so there was no disagreement to record and nothing to ask a reader. The clean re-run passes with 0 errors, and the repository's tests pass (1 skipped). Round 1 is recorded under `verifications`.

**Added to the notebook, as the verifier asked**
- **Missing labels:** the search now covers every row of every sheet, the readme and the metadata records. No sample has a region label.
- **Workbook contents:** sheet names, headers and legends are printed for all 54 files. No column was dropped as empty.
- **Traces:** all 157 distinct traces are plotted with their detections marked.
- **Outside sources:** the SPARC portal searches and the steps of both linked protocols are printed. The two protocols have identical steps and give no spike rule.
- **Age claim:** the tests are repeated without detections near the stimulus, counting only traces with a detected spike, and without the two misnamed files.

**Corrected**
- **Stretch and age:** the text now says the pooled data do not show that age has no effect on burst frequency under stretch.
- **Burst frequencies:** the text now says they are not measurements, because the detector also picks up tissue movement during compression.
- **Compression and age:** burst frequency differs with age only when detections within 50 or 100 ms of the mark's start or end are left out (4 and 3 of 14 settings, per neuron only).
- **Region claims:** the four claims now give the missing second application as a second reason.

**Findings about the dataset**
- **Misnamed files:** the folder saved inside each of the two workbooks matches its file name, so the subject ids are probably mistyped.
- **Compression mark:** its 500 frames fit the traces, so either the injections were shorter or the frame rate was lower than stated.
- **Two new minor findings:** the deposit describes itself as unfinished, and the legends of 20190912_G1 and G2 list four ne
[... 165 more lines not kept]
```

**Agent**

The first lookup found no SPARC:124 entry in `targets/dandisets.json`, so I'm checking how targets are keyed there.

**Agent calls Bash**

```bash
cd  ls targets; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
t=d['targets']; print(len(t), d['source'], d['counts']); print(json.dumps(t[0] if isinstance(t,list) else list(t.items())[0],indent=1)[:900])
for x in (t if isinstance(t,list) else t.values()):
    s=json.dumps(x)
    if 's41598-020-70216' in s or 'SPARC' in s: print(s[:1200])
E
grep -rln 's41598-020-70216-6\|SPARC:124' targets
grep -c 'blocked_by: data_missing' attempts/filzmayer-2020-01.yaml; grep -c 'blocked_by: metadata_insufficient' attempts/filzmayer-2020-01.yaml
grep -rlE 'SPARC|sparc' docs/pilot-notes | head
ls docs/pilot-notes/filzmayer* summaries/filz* 2>&1; git status --short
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
425 https://api.dandiarchive.org/api {'public_dandisets': 698, 'with_a_paper': 425, 'with_a_published_version': 376, 'papers': 411, 'converted_by_catalystneuro': 52}
{
 "dandiset": "000003",
 "name": "Physiological Properties and Behavioral Correlates of Hippocampal Granule Cells and Mossy Cells",
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/sparc.json'))
t=d['targets']
for x in (t if isinstance(t,list) else t.values()):
    if '70216-6' in json.dumps(x): print(json.dumps(x,indent=1)[:3000])
print('catalystneuro' in json.dumps(d))
E
cat docs/pilot-notes/xia-2021-01.md; head -n 40 docs/pilot-notes/pelot-2020-01.md; grep -liE 'could not be tested|None of' summaries/* | head -5 | xargs tail -n +1
```

```
{
 "id": "124",
 "name": "In vitro imaging of mechanosensitive submucous neurons in the porcine colon",
 "url": "https://sparc.science/datasets/124?type=dataset",
 "doi": "10.26275/0khe-2os4",
 "published_version": "2",
 "latest": "2",
 "versions": 2,
 "version_dois": [
  "10.26275/0khe-2os4",
  "10.26275/3aqc-fkry"
 ],
 "published": "2021-06-04",
 "license": "Creative Commons Attribution",
 "bucket": "sparc-prod-aod-discover-publish50-use1",
 "manifest_version": "rcu0BffGi8FRY6ZtOTw21wNtFV5rzKC5",
 "asset_count": 73,
 "size_gb": 0.0228,
 "data_standards": [
  "SDS",
[... 224 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
for x in json.load(open('targets/sparc.json'))['targets']:
    if x['id']=='124': print({k:v for k,v in x.items() if k!='files'})
E
cat > docs/pilot-notes/filzmayer-2020-01.md <<'E'
# filzmayer-2020, Filzmayer et al. 2020

No claim reproduced on the dataset, none partially and none not reproduced;
all 39 are blocked, 34 for missing data and five for insufficient metadata.
Both verification rounds agreed with all 39 outcomes, and nothing was proposed
after the second, so there was no third round. It pins version 2, whose primary
files are identical to those of version 1. The paper, Filzmayer, Elfers, Michel
et al., "Compression and stretch sensitive submucosal neurons of the porcine and
human colon" (Scientific Reports, 2020), images submucous neurons with a
voltage-sensitive dye while a ganglion is compressed by an injection or
stretched, and reports that about 6 to 10% of pig neurons respond, alike in
proximal and distal colon, that larger stretch gives more action potentials,
that most neurons respond to one kind of stimulus, that most responders are
positive for ChAT, and that human neurons respond too. The claims were written
from the Europe PMC full text and the supplement, without the main figures; the
paper links no code. The dataset holds 158 voltage traces of pig neurons, 157 of
them distinct, one per neuron. The four comparisons of proximal and distal colon
are blocked because no trace is assigned to a region, the reproducibility claims
because there is no second application, the percentages because the neurons of a
ganglion are not counted, and the claims on stretch and area, on ganglia given
both stimuli, on staining and on human tissue because those data are not
deposited. `no-age-effect-responsiveness` is the only claim that could be
tested in part, with the regions pooled, while its criterion also needs the
comparison within each region. Pooled, the responsive neurons per ganglion do
not differ between pigs of 24 weeks and of 7 to 12 weeks (p = 0.133 under
compression, 0.927 under stretch), taking every trace as a responsive neuron.
Burst frequency under compression differs at none of 14 spike detector settings,
and under stretch it is higher at 24 weeks at all 14, with p < 0.05 at 3 of 14
per neuron and 1 of 14 per ganglion, so the pooled data do not show that age has
no effect on it. The paper gives no spike detection rule; the detector is the
author's, who saw the pooled p values while developing it. Round 1 listed ten
problems, none affecting a conclusion, among them that the detector takes
movement during compression for spikes (68 detections in inverted traces against
363 upright), that the search for region labels was incomplete and that the
signs of an unfinished deposit were not reported; in reply the tests were
repeated without detections near the stimulus, the text now says the burst
frequencies are not measurements, and the search was widened to every sheet, the
readme and the metadata records, and found no region for any sample. The status
table had been left in the notebook given to the first verifier, who saw the 39
statuses before judging. Round 2 found eight small points of wording or missing
output, which were corrected. The author asked a reader no questions. The
notebook ran in 17 s at first and in 30 s at the end, and no run of it failed in
the author's session.

The stretch files of sub-20190912_G1 and sub-20190912_G2 hold the same single
trace, all 3750 samples identical, under two subject ids and with different
stretch marks (frames 1 to 861 and 212 to 1302), so one recording is counted
twice and at least one mark is wrong (critical). No sheet, file name, workbook,
readme or metadata record says whether a ganglion is from the proximal or the
distal colon, the comparison the readme gives as the purpose of the study
(major). The dataset holds one trace per neuron where the paper applied each
stimulus twice, does not say which application it is, and has no count of all
neurons in a ganglion and no traces labelled as non-responding (major). The
neuron areas before and after stretch, the ganglia given both stimuli, the
staining and neuron counts and the human recordings are not in the dataset
(major). subject_id identifies a ganglion, not a pig: there are 54 subjects,
where the legends of Figures 1 and 2 allow at most 46 pigs, and no field states
which ganglia are from one pig (major). The compression mark covers 500 frames
in all 29 files, 400 ms at the stated 1.25 kHz, where the paper and the readme
give an injection of 500 ms (major). The deposit describes itself as unfinished:
its readme says it will be updated after image registration and gives a size of
about 1 GB, where the files make 22.8 MB. It has 29 compression ganglia and 24
distinct stretch recordings, where the legends give 31 and 26 ganglia, and does
not say how the deposited neurons were chosen. Two files are named for another
date than their subject folder, and the subject ids are probably mistyped; the
legend sheets of the two files with the same trace describe four neurons each
where each file holds one; one stretch mark has a "v" in place of "STR" at one
frame, and three neuron columns have misspelled headers; the legend calls raw
intensities "change in fluorescence"; and all pigs are listed as adult where the
paper calls them juvenile (all minor). In the paper, the share of NOS-positive
neurons in the distal colon is numerically higher in the Figure 6 legend and
significantly higher in the Discussion, which names no test; the mean proximal
stretch index is 16.3% in the Results and 15.88% in the Figure 3 legend; and the
human length-change index is printed as 7.8 [5.3/1.0]%, with an upper quartile
below the median. Three questions are put to the paper's authors: which region
each ganglion is from, which application each trace is from, and how spikes were
detected, artefacts left out and the duration of discharge bounded.

The author's points on the protocol: it does not say what to do when a criterion
needs two readings and the data allow only one, and the claim was blocked with
the reading that runs shown; it has no rule for a paper that leaves signal
processing such as spike detection open, and a grid of settings was run and
reported in full; it does not say how to choose between `data_missing` and
`metadata_insufficient` when both apply, and the latter was used where the
traces exist but cannot be assigned; it does not describe an entry with no
testable claim, and the notebook was kept for the data checks and the pooled
comparison; the SPARC guide asks for each file's SHA-256 in the header, which
makes a 55-row table here; and the severity table rates a scale off by a small
factor as major and a wrong unit as minor, neither of which fits the compression
mark well, and major was chosen.
E
cat > summaries/filzmayer-2020-01.md <<'E'
None of the paper's main findings could be tested in this data, so it neither supports nor contradicts them. The dataset holds one voltage trace per pig neuron, without the labels and measurements the findings need. The similar responses of proximal and distal colon to compression and stretch could not be checked because no recording is labelled by region. The share of mechanosensitive neurons, the link between stretch and spike number, the separate responses to compression and stretch, the ChAT and substance P staining and the human results lack their data in the deposit. An effect of age could be examined only with the regions pooled, which does not settle the paper's claim that there is none.
E
wc -w summaries/filzmayer-2020-01.md; wc docs/pilot-notes/filzmayer-2020-01.md; grep -nE '—|\brather\b|\*\*' summaries/filzmayer-2020-01.md docs/pilot-notes/filzmayer-2020-01.md; git status --short docs summaries
```

```
{'id': '124', 'name': 'In vitro imaging of mechanosensitive submucous neurons in the porcine colon', 'url': 'https://sparc.science/datasets/124?type=dataset', 'doi': '10.26275/0khe-2os4', 'published_version': '2', 'latest': '2', 'versions': 2, 'version_dois': ['10.26275/0khe-2os4', '10.26275/3aqc-fkry'], 'published': '2021-06-04', 'license': 'Creative Commons Attribution', 'bucket': 'sparc-prod-aod-discover-publish50-use1', 'manifest_version': 'rcu0BffGi8FRY6ZtOTw21wNtFV5rzKC5', 'asset_count': 73, 'size_gb': 0.0228, 'data_standards': ['SDS', 'Excel'], 'sds': {'folders': ['primary'], 'sheets': ['dataset_description', 'samples', 'subjects'], 'folder_manifests': 1}, 'files_listed': 'all', 'readme': True, 'description': 'This dataset is about electrophysiological experiment on porcine colonic submucosal enteric neurons. The neurons were challenged with 2 different mechanical stimuli (compression and stretch). Neuronal responses to the stimuli were recorded and analyzed.', 'code': [], 'protocols': ['10.17504/protocols.io.btv3nn8n', '10.17504/protocols.io.bpcamise'], 'contributors': [{'name': 'Gemma Mazzuoli-Weber', 'orcid': '0000-0001-7803-3556'}, {'name': 'Kristin Elfers', 'orcid': None}, {'name': 'Anna Filzmayer', 'orcid': None}], 'species': [], 'approaches': [], 'keywords': ['mechanosensitivity', 'ultrafast neuroimaging technique', 'enteric nervous system', 'immunohistochemistry', 'voltage sensitive dye'], 'papers': [{'doi': '10.1038/s41598-020-70216-6', 'title': 'Compression and stretch sensitive submucosal neurons of the porcine and human colon', 'relation': 'IsDescribedBy', 'resource_type': 'JournalArticle', 'preprint': False, 'pmid': '32796868', 'pmcid': 'PMC7428018'}], 'catalystneuro': []}
117 summaries/filzmayer-2020-01.md
  90 1151 6639 docs/pilot-notes/filzmayer-2020-01.md
?? docs/pilot-notes/filzmayer-2020-01.md
?? summaries/filzmayer-2020-01.md
```

**Agent**

# filzmayer-2020, Filzmayer et al. 2020

No claim reproduced on the dataset, none partially and none not reproduced;
all 39 are blocked, 34 for missing data and five for insufficient metadata.
Both verification rounds agreed with all 39 outcomes, and nothing was proposed
after the second, so there was no third round. It pins version 2, whose primary
files are identical to those of version 1. The paper, Filzmayer, Elfers, Michel
et al., "Compression and stretch sensitive submucosal neurons of the porcine and
human colon" (Scientific Reports, 2020), images submucous neurons with a
voltage-sensitive dye while a ganglion is compressed by an injection or
stretched, and reports that about 6 to 10% of pig neurons respond, alike in
proximal and distal colon, that larger stretch gives more action potentials,
that most neurons respond to one kind of stimulus, that most responders are
positive for ChAT, and that human neurons respond too. The claims were written
from the Europe PMC full text and the supplement, without the main figures; the
paper links no code. The dataset holds 158 voltage traces of pig neurons, 157 of
them distinct, one per neuron. The four comparisons of proximal and distal colon
are blocked because no trace is assigned to a region, the reproducibility claims
because there is no second application, the percentages because the neurons of a
ganglion are not counted, and the claims on stretch and area, on ganglia given
both stimuli, on staining and on human tissue because those data are not
deposited. `no-age-effect-responsiveness` is the only claim that could be
tested in part, with the regions pooled, while its criterion also needs the
comparison within each region. Pooled, the responsive neurons per ganglion do
not differ between pigs of 24 weeks and of 7 to 12 weeks (p = 0.133 under
compression, 0.927 under stretch), taking every trace as a responsive neuron.
Burst frequency under compression differs at none of 14 spike detector settings,
and under stretch it is higher at 24 weeks at all 14, with p < 0.05 at 3 of 14
per neuron and 1 of 14 per ganglion, so the pooled data do not show that age has
no effect on it. The paper gives no spike detection rule; the detector is the
author's, who saw the pooled p values while developing it. Round 1 listed ten
problems, none affecting a conclusion, among them that the detector takes
movement during compression for spikes (68 detections in inverted traces against
363 upright), that the search for region labels was incomplete and that the
signs of an unfinished deposit were not reported; in reply the tests were
repeated without detections near the stimulus, the text now says the burst
frequencies are not measurements, and the search was widened to every sheet, the
readme and the metadata records, and found no region for any sample. The status
table had been left in the notebook given to the first verifier, who saw the 39
statuses before judging. Round 2 found eight small points of wording or missing
output, which were corrected. The author asked a reader no questions. The
notebook ran in 17 s at first and in 30 s at the end, and no run of it failed in
the author's session.

The stretch files of sub-20190912_G1 and sub-20190912_G2 hold the same single
trace, all 3750 samples identical, under two subject ids and with different
stretch marks (frames 1 to 861 and 212 to 1302), so one recording is counted
twice and at least one mark is wrong (critical). No sheet, file name, workbook,
readme or metadata record says whether a ganglion is from the proximal or the
distal colon, the comparison the readme gives as the purpose of the study
(major). The dataset holds one trace per neuron where the paper applied each
stimulus twice, does not say which application it is, and has no count of all
neurons in a ganglion and no traces labelled as non-responding (major). The
neuron areas before and after stretch, the ganglia given both stimuli, the
staining and neuron counts and the human recordings are not in the dataset
(major). subject_id identifies a ganglion, not a pig: there are 54 subjects,
where the legends of Figures 1 and 2 allow at most 46 pigs, and no field states
which ganglia are from one pig (major). The compression mark covers 500 frames
in all 29 files, 400 ms at the stated 1.25 kHz, where the paper and the readme
give an injection of 500 ms (major). The deposit describes itself as unfinished:
its readme says it will be updated after image registration and gives a size of
about 1 GB, where the files make 22.8 MB. It has 29 compression ganglia and 24
distinct stretch recordings, where the legends give 31 and 26 ganglia, and does
not say how the deposited neurons were chosen. Two files are named for another
date than their subject folder, and the subject ids are probably mistyped; the
legend sheets of the two files with the same trace describe four neurons each
where each file holds one; one stretch mark has a "v" in place of "STR" at one
frame, and three neuron columns have misspelled headers; the legend calls raw
intensities "change in fluorescence"; and all pigs are listed as adult where the
paper calls them juvenile (all minor). In the paper, the share of NOS-positive
neurons in the distal colon is numerically higher in the Figure 6 legend and
significantly higher in the Discussion, which names no test; the mean proximal
stretch index is 16.3% in the Results and 15.88% in the Figure 3 legend; and the
human length-change index is printed as 7.8 [5.3/1.0]%, with an upper quartile
below the median. Three questions are put to the paper's authors: which region
each ganglion is from, which application each trace is from, and how spikes were
detected, artefacts left out and the duration of discharge bounded.

The author's points on the protocol: it does not say what to do when a criterion
needs two readings and the data allow only one, and the claim was blocked with
the reading that runs shown; it has no rule for a paper that leaves signal
processing such as spike detection open, and a grid of settings was run and
reported in full; it does not say how to choose between `data_missing` and
`metadata_insufficient` when both apply, and the latter was used where the
traces exist but cannot be assigned; it does not describe an entry with no
testable claim, and the notebook was kept for the data checks and the pooled
comparison; the SPARC guide asks for each file's SHA-256 in the header, which
makes a 55-row table here; and the severity table rates a scale off by a small
factor as major and a wrong unit as minor, neither of which fits the compression
mark well, and major was chosen.

---

None of the paper's main findings could be tested in this data, so it neither supports nor contradicts them. The dataset holds one voltage trace per pig neuron, without the labels and measurements the findings need. The similar responses of proximal and distal colon to compression and stretch could not be checked because no recording is labelled by region. The share of mechanosensitive neurons, the link between stretch and spike number, the separate responses to compression and stretch, the ChAT and substance P staining and the human results lack their data in the deposit. An effect of age could be examined only with the regions pooled, which does not settle the paper's claim that there is none.

## End of run

14 turns, 1 minutes, $0.97 at API prices, result: success.
