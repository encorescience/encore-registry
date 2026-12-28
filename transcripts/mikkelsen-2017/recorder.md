# mikkelsen-2017 · recorder · run 52019432993

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; python tools/readme_row.py mikkelsen-2017; ls transcripts/mikkelsen-2017 summaries | head -60; jq '(.. | objects | select((tostring|length)<6000) | select(tostring|test("ds004348")))' targets/dandisets.json | head -80
```

```
<persisted-output>
Output too large (37.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/46915bec-4b3b-45c3-9903-2ea97f31b674/tool-results/bcraqp26d.txt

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
cat attempts/mikkelsen-2017-01.yaml
```

**Agent calls Bash**

```bash
cat claims/mikkelsen-2017.yaml
```

```
<persisted-output>
Output too large (47.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/46915bec-4b3b-45c3-9903-2ea97f31b674/tool-results/bt8ec0gl1.txt

Preview (first 2KB):
schema_version: 3
id: mikkelsen-2017-01
datasets:
- archive: openneuro
  id: ds004348
  version: 1.0.5
  doi: 10.18112/openneuro.ds004348.v1.0.5
  relation: primary
paper: doi:10.1186/s12938-017-0400-5
date: '2026-12-26'
entry: mikkelsen-2017
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 45 more lines not kept]
```

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

**Agent calls Bash**

```bash
cd transcripts/mikkelsen-2017; for f in *-report.md; do echo "=== $f"; cat $f; done
```

```
<persisted-output>
Output too large (33.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/46915bec-4b3b-45c3-9903-2ea97f31b674/tool-results/b4ojocnqg.txt

Preview (first 2KB):
=== author-report.md
# Report: mikkelsen-2017 on OpenNeuro ds004348, snapshot 1.0.5

The staging results of the paper reproduce closely. Of the 22 claims, 16 are reproduced, 1 partially, 2 are not reproduced and 3 are blocked. The entry passes its checks and the handover package is built. Nothing is committed.

## 1. Outcomes

| Claim | Outcome | Result (paper's value in brackets) |
|---|---|---|
| recording-amount | reproduced | 7411 epochs, 61.8 h, same count for every subject |
| sleep-quality-reports | reproduced | 1 unchanged, 5 worse, 3 much worse |
| rejected-electrodes | not reproduced | 18 electrodes (14) |
| fig7-known-bad-electrodes | blocked, data missing | no list of the known bad electrodes |
| fig3a-stage-spectra | reproduced, assumed | order holds in all three derivations; pooled means would give partial |
| fig3b-sleep-events | blocked, methods underspecified | the two events are not identified |
| fig4-leave-one-out | reproduced, assumed | kappa 0.457, 0.477, 0.517 (0.45, 0.46, 0.52) |
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd  R=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/46915bec-4b3b-45c3-9903-2ea97f31b674/tool-results; head -c 25000 $R/bcraqp26d.txt
```

```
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
detection of early Parkinson's Disease using multiple characteristics of
finger movement while typing" (PLoS ONE 12(11):e0188226), computes 27 hold
time and latency features from keystrokes that 217 people with and without
PD logged at home with the Tappy app, passes them through LDA and an
[... 326 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/mikkelsen-2017-01.yaml",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: mikkelsen-2017-01
3	datasets:
4	- archive: openneuro
5	  id: ds004348
6	  version: 1.0.5
7	  doi: 10.18112/openneuro.ds004348.v1.0.5
8	  relation: primary
9	paper: doi:10.1186/s12938-017-0400-5
10	date: '2026-12-26'
11	entry: mikkelsen-2017
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 900 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/mikkelsen-2017.yaml",
 "allow_large": true
}
```

```
1	# Claims for Mikkelsen, Villadsen, Otto & Kidmose (2017), BioMedical Engineering OnLine 16,
2	# "Automatic sleep staging using ear-EEG", doi:10.1186/s12938-017-0400-5, on OpenNeuro ds004348
3	# ("Ear-EEG Sleep Monitoring 2017 (EESM17)").
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
5	# protocol as stated in docs/protocol.md (Reader), version pilot-20.
6	#
7	# Text read: paper/10.1186-s12938-017-0400-5.txt, the open access article as served by Europe PMC
8	# (PMC5606130, JATS XML flattened to text), with its Methods, Results, legends and Appendices A and
9	# B. The paper has no separate supplement. No PDF was supplied. The flattened text drops the
10	# displayed equation of the three derivations, so it was read in the JATS XML from Europe PMC. The
11	# images of Figures 3, 4, 5, 7 and 8 were read from the publisher's site.
12	# Figures 2 (scheme of the cross validation) and 6 (confusion matrices) could not be fetched (the
13	# publisher's server returned errors) and were not seen. Their legends were read. Figure 6 holds
14	# per-stage sensitivities and specificities that the text does not print, so the claims on it rest
15	# on the text alone.
16	# Figure 4 prints no numbers. Its values below were measured from the pixels of the image: the kappa
17	# axis has 266 pixels from 0 to 1, so the reading is good to about 0.005 in kappa and 0.5 points in
18	# percent correct.
19	#
20	# Code: the paper links none. The scoring code is "available from the corresponding author (KM) upon
[... 558 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/46915bec-4b3b-45c3-9903-2ea97f31b674/tool-results/b4ojocnqg.txt",
 "allow_large": true
}
```

```
1	=== author-report.md
2	# Report: mikkelsen-2017 on OpenNeuro ds004348, snapshot 1.0.5
3	
4	The staging results of the paper reproduce closely. Of the 22 claims, 16 are reproduced, 1 partially, 2 are not reproduced and 3 are blocked. The entry passes its checks and the handover package is built. Nothing is committed.
5	
6	## 1. Outcomes
7	
8	| Claim | Outcome | Result (paper's value in brackets) |
9	|---|---|---|
10	| recording-amount | reproduced | 7411 epochs, 61.8 h, same count for every subject |
11	| sleep-quality-reports | reproduced | 1 unchanged, 5 worse, 3 much worse |
12	| rejected-electrodes | not reproduced | 18 electrodes (14) |
13	| fig7-known-bad-electrodes | blocked, data missing | no list of the known bad electrodes |
14	| fig3a-stage-spectra | reproduced, assumed | order holds in all three derivations; pooled means would give partial |
15	| fig3b-sleep-events | blocked, methods underspecified | the two events are not identified |
16	| fig4-leave-one-out | reproduced, assumed | kappa 0.457, 0.477, 0.517 (0.45, 0.46, 0.52) |
17	| fig4-total | reproduced, assumed | 0.630, 0.696, 0.758 (0.61, 0.65, 0.73) |
18	| fig4-individual | reproduced, assumed | 0.667, 0.752, 0.790 (0.67, 0.75, 0.79) |
19	| abstract-kappa-range | reproduced, assumed, seed sensitive | 0.457 to 0.790; two of five seeds would give partial |
20	| fig4-kappa-ordering | reproduced, assumed | holds under all five seeds |
[... 331 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/46915bec-4b3b-45c3-9903-2ea97f31b674/tool-results/bcraqp26d.txt",
 "allow_large": true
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
[... 551 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o):
    if isinstance(o,dict):
        if any(isinstance(v,str) and 'ds004348' in v for v in o.values()): print(json.dumps(o,indent=1)[:4000]); return
        for k,v in o.items():
            if 'ds004348' in k: print(k,json.dumps(v,indent=1)[:4000])
            else: w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)
E
cat summaries/README.md summaries/adams-2017-01.md summaries/allen-2026-01.md; ls transcripts/mikkelsen-2017 docs/pilot-notes/mikkelsen* summaries/mikkelsen*; git status --short | head
```

```
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.
The paper's main finding, near-perfect detection of early Parkinson's disease from keystroke timing, did not hold up in this data. On the 53 Tappy participants the classifier was at chance with pre-processing kept inside the cross-validation folds, and its best accuracy, 83%, came only when test participants entered the fitting; the paper does not say how it evaluated the model. On the neuroQWERTY test set no reading came near the reported AUC of 0.97, though the paper's subset could not be formed without medication records. The cohort counts reproduced, and the tests on predicted probabilities matched only because they group participants by those predictions. Minor claims on latency features, LDA, weighting and short typing samples did not reproduce.
The paper's main physiological and behavioural findings on squid reared under ocean acidification hold up in this data: chronic exposure raises metabolic rate and blood PCO2 and bicarbonate and lowers ammonia excretion, acutely exposed squid stay high in the arena and hunt longer, exposed squid attack prey less, and flicker fusion frequency is unchanged. The decline of the ERG response at high flicker frequencies did not reproduce on the deposited group means, partly because they are rounded to FFT bins. The optic lobe gene set results match the authors' saved analysis, which could not be rerun here; chronic samples separate on the second principal component only under one reading. Tracks, ERG recordings and seawater chemistry are not deposited.
ls: cannot access 'docs/pilot-notes/mikkelsen*': No such file or directory
ls: cannot access 'summaries/mikkelsen*': No such file or directory
transcripts/mikkelsen-2017:
author-report.md
author-revise-1-report.md
author-revise-1.md
author-revise-2-report.md
author-rev
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i -C12 "ds004348\|EESM17" targets/dandisets.json | cut -c1-600 | head -60; ls targets; grep -c catalystneuro targets/dandisets.json; grep -rl ds004348 targets docs 2>/dev/null | head; grep -n -i "catalystneuro" docs/agents/recorder.md | head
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
460
targets/openneuro.json
3:1. Write the attempt's notes in a new file, `docs/pilot-notes/{attempt}.md`, headed `# {folder}, <first author's surname> et al. <year>` (for a repeat attempt, say so in the heading, as `docs/pilot-notes/knierim-2000-02.md` does). Change no other file but the summary of step 2. First read the five notes added most recently (`git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5`): yours follows their shape, length and tone. Write it from these sources only: `attempts/{attempt}.yaml`, the claims file in `{claims}`, the reports in `transcripts/{folder}/` (`author-report.md` and the `-report.md` files after it), and the entry for this dataset in `targets/dandisets.json`, whose `catalystneuro` field says whether CatalystNeuro converted it.
5:   - Second paragraph: the findings about the dataset, the most consequential first. If the `catalystneuro` field is not empty, open with "The dataset was converted by CatalystNeuro (<repository>)." Keep every number you give exactly as the record states it.
```

**Agent calls Bash**

```bash
grep -n -A25 -B3 "ds004348" targets/openneuro.json | cut -c1-500 | head -60; grep -c catalystneuro targets/openneuro.json
```

```
3857-   "catalystneuro": []
3858-  },
3859-  {
3860:   "id": "ds004348",
3861-   "name": "Ear-EEG Sleep Monitoring 2017 (EESM17)",
3862:   "url": "https://openneuro.org/datasets/ds004348/versions/1.0.5",
3863:   "doi": "10.18112/openneuro.ds004348.v1.0.5",
3864-   "published_version": "1.0.5",
3865-   "git_commit": "9c468186f3e990a281aca8e000af39cb9b51ec1a",
3866-   "versions": 6,
3867-   "latest": true,
3868-   "published": "2024-09-23",
3869-   "license": "CC0",
3870-   "bids_version": "1.7.0",
3871-   "modalities": [
3872-    "eeg"
3873-   ],
3874-   "subjects": 9,
3875-   "sessions": [
3876-    "001"
[... 13 more lines not kept]
```

**Agent**

The dataset's entry is in `targets/openneuro.json`, not `targets/dandisets.json`. I'm confirming its `catalystneuro` field and writing both files.

**Agent calls Bash**

```bash
sed -n 3888,3915p targets/openneuro.json | cut -c1-300
cat > docs/pilot-notes/mikkelsen-2017-01.md <<'E'
# mikkelsen-2017, Mikkelsen et al. 2017

Sixteen claims reproduced on the dataset, one partially, two not reproduced and
three blocked: `fig7-known-bad-electrodes` for missing data,
`fig3b-sleep-events` as `methods_underspecified` and `fig8-feature-elimination`
as too large to run. Sixteen outcomes rest on an assumption, most on the feature
definitions, the tree settings and the choice of electrodes, which the paper
does not give in full, and `abstract-kappa-range` is also sensitive to the seed.
Both verification rounds agreed with all 22 outcomes, and nothing was proposed
after the second, so there was no third round. It pins version 1.0.5. The paper,
Mikkelsen, Villadsen, Otto and Kidmose, "Automatic sleep staging using ear-EEG"
(BioMedical Engineering OnLine 16, doi:10.1186/s12938-017-0400-5), records nine
healthy subjects for one night each at home with a partial PSG and ear-EEG,
stages the ear-EEG with a bagged ensemble of 100 decision trees on 99 features,
and reports kappa of 0.5 to 0.8 against manual scoring and a sleep-wake
classifier with specificity 0.94 and sensitivity 0.52. The claims were written
from the open access article; Figure 6, the confusion matrices, could not be
fetched, the values of Figure 4 were measured from its image, and the paper
links no code. The recording amounts and diary answers reproduce, with the
scored epochs of Table 2 matched for every subject. Five-stage kappa is 0.457
with leave-one-out, 0.630 with pooled 20-fold (Total) and 0.667 with
within-subject (Individual) cross validation, against 0.45, 0.61 and 0.67, and
the nine leave-one-out values per subject correlate at 0.998 with the paper's.
Total and the ordering of the schemes depend on cutting the 20 subsets as
contiguous blocks of the pooled epochs; with one block of each night per subset
the Total kappa is 0.696, outside the tolerance. The abstract's range would be
partially reproduced under two of the five seeds, where the lowest kappa is
0.443 and 0.445. `fig3a-stage-spectra` holds when each subject's spectrum is
normalized before averaging and fails in C4-A1 when epochs are pooled by their
mean, and `fig6-nrem2-nrem3-well-identified` holds under one of the criterion's
two readings. The extrapolation to 30 subjects gives 0.483 against 0.5, on a
loose fit. `fig6-sleep-wake` is not reproduced: with wake as the positive class
specificity is 0.859 and sensitivity 0.746, while the shares of the automatic
sleep and wake labels that are right are 0.942 and 0.523, so the abstract may
give predictive values, which could not be confirmed. `rejected-electrodes` is
not reproduced, with 18 electrodes above the threshold against 14, though
leaving out the 14 highest values gives Table 2's count of useable electrodes
for every subject. `neighbour-effect` is partial: scattered test epochs raise
the agreement by 7.78, 4.88 or 7.61 points by reading, outside 5.4 to 6.6. The
feature elimination needs 97900 forests, about 20 hours for one seed and one
reading. Round 1 found that the neighbour effect had not been run under the
other readings of the pipeline and that the C4-A1 reversal was unexplained; in
reply those readings were run with one seed, the closest giving 5.38 and 5.37,
and the reversal was traced to a few epochs of very high power, probably
artefacts, in dataset subject 8. Round 2 found six sentences the outputs did not
fully support, among them that the rejection rule finds the paper's electrodes,
which were corrected. The notebook ran in 49 minutes at first and 52 at the end,
against a limit of 60, and a README edit cost one extra 49-minute run.

For subjects 2 and 3 the night's .fdt file is byte for byte the wake recording's
(about 1 h); the night (8.0 and 9.1 h) is stored inside the .set file, with 35
channels where channels.tsv lists 34, so a reader that pairs the files by name
gets the wake recording (major). The onsets in the scoring files count from
Lights Off and not from the start of the recording, as BIDS defines onset, a
difference of 1.7 to 7925 s; the README says that the scoring begins at lights
out, but no sidecar describes the onset column (major). The paper says that bad
channels are marked by NaN in the shared data, but the ear channels hold no NaN
and channels.tsv has no status column, so the electrodes the paper left out are
not marked, among them the whole right ear of subject 6 (major). The subjects
are numbered in another order than in the paper: by the count of scored epochs,
dataset subjects 1 to 9 are subjects 6, 3, 9, 4, 1, 5, 2, 7 and 8 of Table 2.
RecordingDuration for all nine nights is that of the wake recording,
channels.tsv types every channel as EEG in microvolts, among them the EOG, chin
EMG and oxygen saturation channels, and the sleep quality answers of subjects 2
and 9 share the same Danish text, which may be a copying error (all minor). In
the paper, the 14 rejected electrodes of a possible 72 (19%) do not fit twelve
electrodes in nine subjects, which are 108 (13%); the abstract's specificity and
sensitivity do not fit Figure 4 with the 17.1% of epochs scored as wake; and
Appendix B counts 31 Welch segments per epoch where the stated settings give 29.
Six questions are put to the paper's authors: the feature definitions and filter
settings, how the 20 subsets were cut and what the 6 points average over, how
the rejection density was computed and which 14 electrodes were rejected, which
subjects, averages and events Figure 3 shows, the cohort sizes and resamples of
the extrapolation, and whether 0.94 and 0.52 are predictive values.

The author's points on the protocol: the claims file relies on NaN marks that do
not exist, and the electrodes were inferred from the paper's rule and Table 2 as
an assumption; it does not cover a cited reference that is not open access, here
the one that defines most features, and usual definitions were assumed with a
second set run; readings that all agree can still rest on assumed details, and
those outcomes were marked `assumed`; the `rejected-electrodes` criterion has no
rule for a near miss, which was recorded as not reproduced; it does not say
which seeds claims that share a run should take, and those that depend on Figure
4 reuse its runs while the Table 2 claims have their own; five seeds for every
reading would exceed the time limit, so some readings have one; a README edit
makes the entry run again in full, although no result depends on it; and the
severity table has no case for a problem that only the README discloses, which
was rated major.
E
cat > summaries/mikkelsen-2017-01.md <<'E'
The paper's main finding, that sleep can be staged automatically from ear-EEG in fair to good agreement with manual scoring, holds up in this data. Agreement was close to the reported values whether the classifier was trained on other people (five-stage kappa 0.46), on all subjects pooled or on the same person, though some feature and cross-validation settings had to be assumed. NREM1 was the hardest stage to identify, as reported. The abstract's sleep-wake specificity and sensitivity did not reproduce, probably because they are predictive values under other names. Scattering test epochs at random raised agreement, but not by the reported amount, and the feature elimination was too large to run.
E
wc -w summaries/mikkelsen-2017-01.md; grep -nP "—|\brather\b|\*\*" docs/pilot-notes/mikkelsen-2017-01.md summaries/mikkelsen-2017-01.md; awk 'length>80' docs/pilot-notes/mikkelsen-2017-01.md; git status --short docs summaries attempts claims entries
```

```
"MATLAB"
   ],
   "validation": {
    "errors": 90,
    "warnings": 830,
    "codes": [
     "EVENTS_TSV_MISSING",
     "JSON_KEY_RECOMMENDED",
     "SIDECAR_KEY_RECOMMENDED",
     "SIDECAR_KEY_REQUIRED"
    ]
   },
   "events": 18,
   "derivatives": [],
   "layout": {
    "01_SleepStages.mat": {
     "files": 1,
     "size": 1290
    },
    "01_data.txt": {
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json,yaml
def f(o):
    if isinstance(o,dict):
        if o.get('id')=='ds004348': print('CN field:',repr(o.get('catalystneuro','ABSENT')))
        for v in o.values(): f(v)
    elif isinstance(o,list):
        for v in o: f(v)
f(json.load(open('targets/openneuro.json')))
a=yaml.safe_load(open('attempts/mikkelsen-2017-01.yaml'))
print('assumed',sum(bool(o.get('assumed')) for o in a['outcomes']))
p='summaries/mikkelsen-2017-01.md'; s=open(p).read()
s=s.replace("in fair to good agreement with manual scoring","in agreement with manual scoring").replace("probably because they are predictive values under other names","most likely because the paper gives predictive values under those names, which could not be confirmed")
open(p,'w').write(s); print(len(s.split())); print(s)
E
```

```
CN field: []
assumed 16
115
The paper's main finding, that sleep can be staged automatically from ear-EEG in agreement with manual scoring, holds up in this data. Agreement was close to the reported values whether the classifier was trained on other people (five-stage kappa 0.46), on all subjects pooled or on the same person, though some feature and cross-validation settings had to be assumed. NREM1 was the hardest stage to identify, as reported. The abstract's sleep-wake specificity and sensitivity did not reproduce, most likely because the paper gives predictive values under those names, which could not be confirmed. Scattering test epochs at random raised agreement, but not by the reported amount, and the feature elimination was too large to run.
```

**Agent calls Bash**

```bash
cat docs/pilot-notes/mikkelsen-2017-01.md | head -5; git diff --stat
```

```
# mikkelsen-2017, Mikkelsen et al. 2017

Sixteen claims reproduced on the dataset, one partially, two not reproduced and
three blocked: `fig7-known-bad-electrodes` for missing data,
`fig3b-sleep-events` as `methods_underspecified` and `fig8-feature-elimination`
```

**Agent**

I wrote both files and changed nothing else. The dataset's entry is in `targets/openneuro.json`, not `targets/dandisets.json`. Its `catalystneuro` field is empty, so the notes leave out the CatalystNeuro sentence.

**`docs/pilot-notes/mikkelsen-2017-01.md`**

# mikkelsen-2017, Mikkelsen et al. 2017

Sixteen claims reproduced on the dataset, one partially, two not reproduced and
three blocked: `fig7-known-bad-electrodes` for missing data,
`fig3b-sleep-events` as `methods_underspecified` and `fig8-feature-elimination`
as too large to run. Sixteen outcomes rest on an assumption, most on the feature
definitions, the tree settings and the choice of electrodes, which the paper
does not give in full, and `abstract-kappa-range` is also sensitive to the seed.
Both verification rounds agreed with all 22 outcomes, and nothing was proposed
after the second, so there was no third round. It pins version 1.0.5. The paper,
Mikkelsen, Villadsen, Otto and Kidmose, "Automatic sleep staging using ear-EEG"
(BioMedical Engineering OnLine 16, doi:10.1186/s12938-017-0400-5), records nine
healthy subjects for one night each at home with a partial PSG and ear-EEG,
stages the ear-EEG with a bagged ensemble of 100 decision trees on 99 features,
and reports kappa of 0.5 to 0.8 against manual scoring and a sleep-wake
classifier with specificity 0.94 and sensitivity 0.52. The claims were written
from the open access article; Figure 6, the confusion matrices, could not be
fetched, the values of Figure 4 were measured from its image, and the paper
links no code. The recording amounts and diary answers reproduce, with the
scored epochs of Table 2 matched for every subject. Five-stage kappa is 0.457
with leave-one-out, 0.630 with pooled 20-fold (Total) and 0.667 with
within-subject (Individual) cross validation, against 0.45, 0.61 and 0.67, and
the nine leave-one-out values per subject correlate at 0.998 with the paper's.
Total and the ordering of the schemes depend on cutting the 20 subsets as
contiguous blocks of the pooled epochs; with one block of each night per subset
the Total kappa is 0.696, outside the tolerance. The abstract's range would be
partially reproduced under two of the five seeds, where the lowest kappa is
0.443 and 0.445. `fig3a-stage-spectra` holds when each subject's spectrum is
normalized before averaging and fails in C4-A1 when epochs are pooled by their
mean, and `fig6-nrem2-nrem3-well-identified` holds under one of the criterion's
two readings. The extrapolation to 30 subjects gives 0.483 against 0.5, on a
loose fit. `fig6-sleep-wake` is not reproduced: with wake as the positive class
specificity is 0.859 and sensitivity 0.746, while the shares of the automatic
sleep and wake labels that are right are 0.942 and 0.523, so the abstract may
give predictive values, which could not be confirmed. `rejected-electrodes` is
not reproduced, with 18 electrodes above the threshold against 14, though
leaving out the 14 highest values gives Table 2's count of useable electrodes
for every subject. `neighbour-effect` is partial: scattered test epochs raise
the agreement by 7.78, 4.88 or 7.61 points by reading, outside 5.4 to 6.6. The
feature elimination needs 97900 forests, about 20 hours for one seed and one
reading. Round 1 found that the neighbour effect had not been run under the
other readings of the pipeline and that the C4-A1 reversal was unexplained; in
reply those readings were run with one seed, the closest giving 5.38 and 5.37,
and the reversal was traced to a few epochs of very high power, probably
artefacts, in dataset subject 8. Round 2 found six sentences the outputs did not
fully support, among them that the rejection rule finds the paper's electrodes,
which were corrected. The notebook ran in 49 minutes at first and 52 at the end,
against a limit of 60, and a README edit cost one extra 49-minute run.

For subjects 2 and 3 the night's .fdt file is byte for byte the wake recording's
(about 1 h); the night (8.0 and 9.1 h) is stored inside the .set file, with 35
channels where channels.tsv lists 34, so a reader that pairs the files by name
gets the wake recording (major). The onsets in the scoring files count from
Lights Off and not from the start of the recording, as BIDS defines onset, a
difference of 1.7 to 7925 s; the README says that the scoring begins at lights
out, but no sidecar describes the onset column (major). The paper says that bad
channels are marked by NaN in the shared data, but the ear channels hold no NaN
and channels.tsv has no status column, so the electrodes the paper left out are
not marked, among them the whole right ear of subject 6 (major). The subjects
are numbered in another order than in the paper: by the count of scored epochs,
dataset subjects 1 to 9 are subjects 6, 3, 9, 4, 1, 5, 2, 7 and 8 of Table 2.
RecordingDuration for all nine nights is that of the wake recording,
channels.tsv types every channel as EEG in microvolts, among them the EOG, chin
EMG and oxygen saturation channels, and the sleep quality answers of subjects 2
and 9 share the same Danish text, which may be a copying error (all minor). In
the paper, the 14 rejected electrodes of a possible 72 (19%) do not fit twelve
electrodes in nine subjects, which are 108 (13%); the abstract's specificity and
sensitivity do not fit Figure 4 with the 17.1% of epochs scored as wake; and
Appendix B counts 31 Welch segments per epoch where the stated settings give 29.
Six questions are put to the paper's authors: the feature definitions and filter
settings, how the 20 subsets were cut and what the 6 points average over, how
the rejection density was computed and which 14 electrodes were rejected, which
subjects, averages and events Figure 3 shows, the cohort sizes and resamples of
the extrapolation, and whether 0.94 and 0.52 are predictive values.

The author's points on the protocol: the claims file relies on NaN marks that do
not exist, and the electrodes were inferred from the paper's rule and Table 2 as
an assumption; it does not cover a cited reference that is not open access, here
the one that defines most features, and usual definitions were assumed with a
second set run; readings that all agree can still rest on assumed details, and
those outcomes were marked `assumed`; the `rejected-electrodes` criterion has no
rule for a near miss, which was recorded as not reproduced; it does not say
which seeds claims that share a run should take, and those that depend on Figure
4 reuse its runs while the Table 2 claims have their own; five seeds for every
reading would exceed the time limit, so some readings have one; a README edit
makes the entry run again in full, although no result depends on it; and the
severity table has no case for a problem that only the README discloses, which
was rated major.

**`summaries/mikkelsen-2017-01.md`**

The paper's main finding, that sleep can be staged automatically from ear-EEG in agreement with manual scoring, holds up in this data. Agreement was close to the reported values whether the classifier was trained on other people (five-stage kappa 0.46), on all subjects pooled or on the same person, though some feature and cross-validation settings had to be assumed. NREM1 was the hardest stage to identify, as reported. The abstract's sleep-wake specificity and sensitivity did not reproduce, most likely because the paper gives predictive values under those names, which could not be confirmed. Scattering test epochs at random raised agreement, but not by the reported amount, and the feature elimination was too large to run.

## End of run

16 turns, 1 minutes, $1.04 at API prices, result: success.
