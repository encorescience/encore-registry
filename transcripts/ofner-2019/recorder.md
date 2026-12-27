# ofner-2019 · recorder · run 52097252517

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; python tools/readme_row.py ofner-2019; ls transcripts/ofner-2019 summaries | head -40; wc attempts/ofner-2019-01.yaml claims/ofner-2019.yaml transcripts/ofner-2019/*.md
```

**Agent calls Bash**

```bash
cat attempts/ofner-2019-01.yaml
```

```
<persisted-output>
Output too large (36.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/83ff8500-9f43-487d-8fd7-cefe3266a283/tool-results/bpobvuzqp.txt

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
<persisted-output>
Output too large (84.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/83ff8500-9f43-487d-8fd7-cefe3266a283/tool-results/bkuxnitmz.txt

Preview (first 2KB):
schema_version: 3
id: ofner-2019-01
datasets:
- archive: zenodo
  id: '2222268'
  version: '2222268'
  doi: 10.5281/zenodo.2222268
  relation: primary
paper: doi:10.1038/s41598-019-43594-9
date: '2026-12-27'
entry: ofner-2019
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/ofner-2019.yaml; grep -n -B5 -A25 "2222268" targets/dandisets.json
```

```
<persisted-output>
Output too large (52.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/83ff8500-9f43-487d-8fd7-cefe3266a283/tool-results/bt85hc8ul.txt

Preview (first 2KB):
# Claims for Ofner, Schwarz, Pereira, Wyss, Wildburger & Mueller-Putz (2019), Scientific Reports,
# doi:10.1038/s41598-019-43594-9, on Zenodo:2222268.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md. The data and the files of the dataset were not looked at;
# only its title and description on Zenodo, which repeat the paper's title and abstract, were read.
#
# Text read: the version of record, full text with Methods, as served by Europe PMC (PMC6509331),
# and the Supplementary Information (Supplementary Figures 1 and 2, Supplementary Tables 1 to 3; text
# and PDF). No PDF of the main paper was supplied. Figures 2 to 6 were read from the images in the
# open-access package of Europe PMC; numbers read from a figure are marked as such.
# Code: the paper links to no analysis code. It names Matlab R2017a, BioSig 3.3.0 and EEGLAB 14.1.1b.
#
# Data the paper used
# - Offline study: 10 participants with cervical spinal cord injury (P01 to P10), one tested hand each
#   (left for P07, right for the others; Table 1). Cue-based trials of 5 s: fixation cross and beep at 0 s,
#   class cue from 2 s to 5 s, break of 1 to 3 s. Five classes: pronation, supination, palmar grasp,
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/ofner-2019/author-report.md; for f in transcripts/ofner-2019/*-report.md; do [ $f != transcripts/ofner-2019/author-report.md ] && echo "=== $f" && cat $f; done
```

```
<persisted-output>
Output too large (36.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/83ff8500-9f43-487d-8fd7-cefe3266a283/tool-results/bf9hi8tdv.txt

Preview (first 2KB):
# Report: ofner-2019 (ZENODO:2222268, protocol pilot-20)

I tested all 26 claims: 17 are reproduced, 8 partially reproduced, 1 not reproduced and none blocked. The entry passed its check and its clean run, and `handover` is written. Nothing is committed.

## 1. Outcomes

A = rests on an assumption, S = the outcome changes with the random seed.

| Claim | Outcome | | Main numbers (paper in brackets) |
|---|---|---|---|
| fig2a-five-class-accuracy | partial | A S | 42.2% at 2.56 s (45.3% at 3.1 s) |
| table2-individual-peaks | partial | A | 6 of 10 accuracies and 5 of 10 latencies match |
| fig2b-confusion-common-joints | partial | A S | more confusion within common joints in 10 of 10 participants; 2 recalls too low |
| figs2d-window-length | reproduced | A | 31.3% rising to 43.1%, then 42.1% |
| fig2a-accuracy-before-cue | reproduced | A | 35.6% before the cue, level 22.3% |
| accuracy-at-both-cz-peaks | reproduced | A | 31.1% and 29.4% with one sample |
[... 14 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/83ff8500-9f43-487d-8fd7-cefe3266a283/tool-results/bpobvuzqp.txt"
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
[... 534 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/83ff8500-9f43-487d-8fd7-cefe3266a283/tool-results/bf9hi8tdv.txt"
}
```

```
1	# Report: ofner-2019 (ZENODO:2222268, protocol pilot-20)
2	
3	I tested all 26 claims: 17 are reproduced, 8 partially reproduced, 1 not reproduced and none blocked. The entry passed its check and its clean run, and `handover` is written. Nothing is committed.
4	
5	## 1. Outcomes
6	
7	A = rests on an assumption, S = the outcome changes with the random seed.
8	
9	| Claim | Outcome | | Main numbers (paper in brackets) |
10	|---|---|---|---|
11	| fig2a-five-class-accuracy | partial | A S | 42.2% at 2.56 s (45.3% at 3.1 s) |
12	| table2-individual-peaks | partial | A | 6 of 10 accuracies and 5 of 10 latencies match |
13	| fig2b-confusion-common-joints | partial | A S | more confusion within common joints in 10 of 10 participants; 2 recalls too low |
14	| figs2d-window-length | reproduced | A | 31.3% rising to 43.1%, then 42.1% |
15	| fig2a-accuracy-before-cue | reproduced | A | 35.6% before the cue, level 22.3% |
16	| accuracy-at-both-cz-peaks | reproduced | A | 31.1% and 29.4% with one sample |
17	| fig3a-subset-three-class-accuracy | reproduced | A | 50.8 to 53.0% (53.0%) |
18	| fig3b-subset-confusion | reproduced | A | 6 of 12 readings match |
19	| fig2e-cz-peaks | partial | A | 0.566 s, limit 0.55 s; 1.145 s |
20	| table3-peak-values | partial | A | 16 of 20 values match, 17 in the other reading |
[... 358 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/83ff8500-9f43-487d-8fd7-cefe3266a283/tool-results/bkuxnitmz.txt",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: ofner-2019-01
3	datasets:
4	- archive: zenodo
5	  id: '2222268'
6	  version: '2222268'
7	  doi: 10.5281/zenodo.2222268
8	  relation: primary
9	paper: doi:10.1038/s41598-019-43594-9
10	date: '2026-12-27'
11	entry: ofner-2019
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1199 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/83ff8500-9f43-487d-8fd7-cefe3266a283/tool-results/bt85hc8ul.txt",
 "allow_large": true
}
```

```
1	# Claims for Ofner, Schwarz, Pereira, Wyss, Wildburger & Mueller-Putz (2019), Scientific Reports,
2	# doi:10.1038/s41598-019-43594-9, on Zenodo:2222268.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
4	# protocol as stated in docs/protocol.md. The data and the files of the dataset were not looked at;
5	# only its title and description on Zenodo, which repeat the paper's title and abstract, were read.
6	#
7	# Text read: the version of record, full text with Methods, as served by Europe PMC (PMC6509331),
8	# and the Supplementary Information (Supplementary Figures 1 and 2, Supplementary Tables 1 to 3; text
9	# and PDF). No PDF of the main paper was supplied. Figures 2 to 6 were read from the images in the
10	# open-access package of Europe PMC; numbers read from a figure are marked as such.
11	# Code: the paper links to no analysis code. It names Matlab R2017a, BioSig 3.3.0 and EEGLAB 14.1.1b.
12	#
13	# Data the paper used
14	# - Offline study: 10 participants with cervical spinal cord injury (P01 to P10), one tested hand each
15	#   (left for P07, right for the others; Table 1). Cue-based trials of 5 s: fixation cross and beep at 0 s,
16	#   class cue from 2 s to 5 s, break of 1 to 3 s. Five classes: pronation, supination, palmar grasp,
17	#   lateral grasp, hand open. 9 runs of 40 trials, 72 trials per class, 360 per participant.
18	# - Online proof of concept: P09, two sessions on different days. Training paradigm: 5 movement runs of
19	#   30 trials (75 hand open, 75 palmar grasp, time-locked to a go cue) and 4 rest runs of one 70 s rest
20	#   trial. Test paradigm: 6 runs in session 1 and 5 in session 2, each with 4 movement trials and 1 rest
[... 663 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o):
    if isinstance(o,dict):
        if any('2222268' in str(v) for v in o.values() if not isinstance(v,(dict,list))): print(json.dumps(o,indent=1)[:3000])
        for k,v in o.items():
            if '2222268' in k: print(k,json.dumps(v,indent=1)[:3000])
            w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)
E
grep -rln 2222268 targets | head; cat summaries/README.md summaries/ali-2023-01.md summaries/alasfour-2024-01.md summaries/adams-2017-01.md; grep -rn -i "converted by CatalystNeuro\|not converted" docs/pilot-notes | head -5; git status --short; git check-ignore transcripts/ofner-2019/author-report.md
```

```
Exit code 1
targets/zenodo.json
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.
The paper's central finding, that the Sympathetic Index rises during rectal distension and changes more than any other heart rate variability parameter, held up in this data for the first visit, though part of the rise comes from comparing recordings of unequal length. The response was also largest in the first visit, but that depends on one patient. SDNN and SD2 fell in the first visit but not significantly in the five-visit average, and the falls in SD2/SD1 did not reproduce, most likely because the paper does not describe its R peak detection. Frequency-domain parameters showed about as many significant changes as chance gives. The link to pain scores could not be tested, as its method is not described.
The paper's main finding, that talking and watching TV can be told apart from ECoG band power in five participants with inferior temporal high gamma decoding best, held up in this data, as did the effects of brain region and frequency band on accuracy. The finer patterns of which regions and bands decode, and of gamma rising and theta and alpha falling during talking, each held only under a few of the many analysis choices the paper leaves open, and no single choice reproduced them together. The abstract's per-participant result held only in part: no reading put all five participants above 70%. The participant table did not reproduce, and minor claims on single participants and three-class decoding held partly.
The paper's main finding, near-perfect detection of early Parkinson's disease from keystroke timing, did not hold up in this data. On the 53 Tappy participants the classifier was at chance with pre-processing kept inside the cross-validation folds, and its best accuracy, 83%, came only when test participants entered 
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json
d=json.load(open('targets/zenodo.json'))
def w(o):
    if isinstance(o,dict):
        s=[v for v in o.values() if isinstance(v,(str,int))]
        if any('2222268' in str(v) for v in s): print(json.dumps(o,indent=1)[:3000])
        for v in o.values(): w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)"; sed -n 20,45p docs/agents/recorder.md; tail -c 900 transcripts/ofner-2019/author-revise-1.md
```

```
{
 "id": "2222268",
 "name": "Attempted Arm and Hand Movements can be Decoded from Low-Frequency EEG from Persons with Spinal Cord Injury",
 "url": "https://zenodo.org/records/2222268",
 "doi": "10.5281/zenodo.2222268",
 "published_version": "2222268",
 "concept_id": "2222267",
 "concept_doi": "10.5281/zenodo.2222267",
 "version_ids": [
  "2222268"
 ],
 "version": null,
 "resource_type": "dataset",
 "access_right": "open",
 "published": "2018-12-12",
 "license": "cc-by-4.0",
 "description": "We show that persons with spinal cord injury (SCI) retain decodable neural correlates of attempted arm and hand movements. We investigated hand open, palmar grasp, lateral grasp, pronation, and supination in 10 persons with cervical SCI. Discriminative movement information was provided by the time-domain of low-frequency electroencephalography (EEG) signals. Based on these signals, we obtained a maximum average classification accuracy of 45% (chance level was 20%) with respect to the five investigated classes. Pattern analysis indicates central motor areas as the origin of the discriminative signals. Furthermore, we introduce a proof-of-concept to classify movement attempts online in a closed loop, and tested it on a person with cervical SCI. We achieved here a modest classification performance of 68.4% with respect to palmar grasp vs hand open (chance level 50%).",
 "asset_count": 15,
 "size_gb": 2.8197,
 "data_standards": [
[... 79 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json
for f in ('targets/dandisets.json','targets/zenodo.json'):
    t=open(f).read(); print(f,'2222268' in t, t.count('catalystneuro'))
d=json.load(open('targets/zenodo.json'))
def w(o):
    if isinstance(o,dict):
        if str(o.get('id'))=='2222268': print({k:v for k,v in o.items() if k not in('files','description')})
        for v in o.values(): w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)"
grep -c 'assumed: true' attempts/ofner-2019-01.yaml; grep -c 'seed_sensitive: true' attempts/ofner-2019-01.yaml
cat > docs/pilot-notes/ofner-2019-01.md <<'E'
# ofner-2019, Ofner et al. 2019

Sixteen claims reproduced on the dataset and ten partially; none is not
reproduced and none blocked. 21 outcomes rest on an assumption, most on which
noisy channels and artefact components were removed, which the authors chose by
eye and do not list, and four depend on the random seed. The first verification
round agreed with 24 of the 26 outcomes and gave
`fig2c-only-negative-peak-significant` as not reproduced and
`figs1cd-classifier-sequence` as partially reproduced where the record had
reproduced; the author kept both. The second round agreed with 25 and kept its
view on the first of these, as the outcome had been graded on another claim's
seed; the author then printed the result under the claim's own seed, which
passes, the condition the verifier had set for accepting it, and the
disagreement stays in the record. No outcome changed after the second round, so
there was no third round. It pins record 2222268. The paper, Ofner, Schwarz,
Pereira, Wyss, Wildburger and Müller-Putz, "Attempted Arm and Hand Movements can
be Decoded from Low-Frequency EEG from Persons with Spinal Cord Injury"
(Scientific Reports, doi:10.1038/s41598-019-43594-9), classifies five attempted
arm and hand movements from 0.3 to 3 Hz EEG in 10 participants with cervical
spinal cord injury, with a peak accuracy of 45.3%, locates the differences
between movements over central motor areas, and tests an online classifier of
hand open against palmar grasp in one participant (P09), with 68.4% accuracy.
The claims were written from the version of record and its supplement; the paper
links no analysis code. All 26 claims could be tested. The five-class accuracy
peaks at 42.2%, within tolerance and above the significance level of 22.3%, but
at 2.56 s after the trial start against 3.1 s, on a curve that is flat at its
top, so the claim is partial; it meets the criterion under one of five seeds,
with the shrinkage set by cross-validation, or with only the eye components
removed. Six of ten individual accuracies and five of ten latencies match Table
2. The gain with window length, the accuracy above the significance level before
the cue and the three-class accuracy of the subset without hand movement (50.8 to
53.0%, paper 53.0%) reproduce, the last under each of the six ways to choose the
five participants. The largest class difference lies on Cz at 0.75 s, with 38 of
41 significant electrodes central, in the recording reference; in the common
average it lies on POz. The positive peak on Cz comes at 0.566 s, just outside
the limit of 0.55 s, and the class affects the amplitude and latency of the
positive peak (p = 0.024 and 0.023) but not detectably those of the negative one
(p = 0.18 and 0.95), so both Friedman claims are partial. That only the negative
peak has significant differences is weakly supported, as both parts hold in 47 of
100 shuffles. From the detections stored in the files the online accuracy is 65.3
and 70.8%, mean 68.1%, with 49 and 48 true positives (paper 50 and 48); counting
detections outside the 60 s period was adopted after comparison with Table 4,
and without them `table4-online-detection` would be partial. Round 1 found that
the removed components were not listed, that the online channels had not been
inspected for noise and that three topoplot claims depend on the reference; in
reply the components were listed, two other cleaning choices were run for every
offline claim, and noisy channels were removed from the online data by a rule,
which moved `fig6-test-topoplots` from not reproduced to partially reproduced
and `online-training-latency` from reproduced to partially reproduced. The
central negativity in session 1 of Figure 6 is only -0.02 uV, and its sign
depends on the channels removed. Round 2 also found sentences the outputs did
not support, which were corrected, and four more claims graded on another
claim's seeds, which were rerun on their own with the same outcomes. The author
asked a reader no questions. The notebook ran in 1,706 s at first, 56 minutes
after the first revision and 30 minutes after the second; two development runs
timed out from a thread setting in the author's test script.

Participants, trials, classes, cue times, sampling rate and reported attempts
match the paper, no run is deposited twice, and both findings on the files are
minor. The headers of all 119 recordings read give no physical unit for any
channel and no filter settings; the values are consistent with microvolts, and
the filter settings are in the description PDF only. That PDF says the offline
paradigm has 9 participants where its own opening says 10 and the record holds
P10 too, lacks the code of the rest class cue in the test runs (0x30C), leaves
channels 80 to 84 blank and does not say which of the two zero-class
probabilities is pre and which is post. The most consequential gap is in the
methods: neither the paper nor the deposit lists the removed channels and
components, and with only the eye components removed the class has no significant
effect on either peak latency and the peak of the three hand classes comes 0.2 to
0.4 s earlier. In the paper, the Methods give an age range of 20 to 69 years
where Table 1 has a participant aged 78, print topoplot segments of 250 s where
250 ms fits Figure 2c, and the Discussion puts the negative peak around 3 s after
the cue where the Results have 1 s; Supplementary Table 2 prints a standard
deviation of 1% that does not fit the confidence interval of the same peak. The
questions put to the paper's authors are which channels and components were
removed for each participant, offline and online; how the shrinkage was set and
what "4th order" counts for the filter; which of the six eligible participants
was left out of the subset of five; which reference and time labels the
difference topoplots have and how the permutation distribution was formed from
one shuffle; the reference of Figure 6 and the time range of the Cz peaks;
whether detections outside the 60 s period count as true positives; whether
Supplementary Figure 1c and 1d show training trials; and how the 150 rest epochs
were cut.

The author's points on the protocol: nothing covers choices made by eye, and a
published classifier was used for components and the author's own inspection for
channels, both stated as assumptions; step 1.6 does not say what to do when
equally supported readings disagree, and the majority outcome was taken for
`fig3c-subset-topoplots`; there is no rule for a reading adopted because it
matches the paper, which was marked as assumed and disclosed; the ICA is random
but serves many claims, and one claim's seeds were used for it throughout;
repeating everything at full size for five seeds is slow, and some repeats used 1
or 2 repetitions in place of 10; "run once" conflicts with writing conclusions
from printed numbers, as any text edit forces a new run, and three were made; it
gives no route for reporting private information; and the list of blocking
reasons in `docs/design.md` is older than the protocol's, which was followed.
E
cat > summaries/ofner-2019-01.md <<'E'
The paper's main findings largely held up in this data: attempted arm and hand movements of people with spinal cord injury could be decoded from low-frequency EEG well above chance, and the differences between movements lay over central motor areas. Decoding accuracy peaked at 42.2%, close to the paper's 45.3%, but earlier in the trial, most likely because the paper does not list the channels and components it removed. The online test in one participant reproduced from the stored detections. The type of movement affected the early positive EEG peak as reported, but no significant effect was found on the later negative peak. Minor claims on individual participants, scalp maps and classifier timing held fully or in part.
E
wc -w summaries/ofner-2019-01.md; wc docs/pilot-notes/*ofner-2019-01.md; awk 'length>82' docs/pilot-notes/ofner-2019-01.md; grep -niE '—|rather|\*\*' docs/pilot-notes/ofner-2019-01.md summaries/ofner-2019-01.md; git status --short docs summaries
```

```
targets/dandisets.json False 460
targets/zenodo.json True 24
{'id': '2222268', 'name': 'Attempted Arm and Hand Movements can be Decoded from Low-Frequency EEG from Persons with Spinal Cord Injury', 'url': 'https://zenodo.org/records/2222268', 'doi': '10.5281/zenodo.2222268', 'published_version': '2222268', 'concept_id': '2222267', 'concept_doi': '10.5281/zenodo.2222267', 'version_ids': ['2222268'], 'version': None, 'resource_type': 'dataset', 'access_right': 'open', 'published': '2018-12-12', 'license': 'cc-by-4.0', 'asset_count': 15, 'size_gb': 2.8197, 'data_standards': ['PDF', 'zip'], 'readme': False, 'code': [], 'species': [], 'approaches': [], 'keywords': ['EEG brain-computer interface movement decoding'], 'papers': [{'doi': '10.1038/s41598-019-43594-9', 'title': 'Attempted Arm and Hand Movements can be Decoded from Low-Frequency EEG from Persons with Spinal Cord Injury', 'relation': 'isSupplementTo', 'resource_type': 'JournalArticle', 'preprint': False}], 'catalystneuro': []}
21
4
118 summaries/ofner-2019-01.md
  96 1200 7092 docs/pilot-notes/ofner-2019-01.md
?? docs/pilot-notes/ofner-2019-01.md
?? summaries/ofner-2019-01.md
```

**Agent**

Both files are drafted. I'm making two corrections: the most consequential finding goes first in the notes, and two phrases in the summary now stay within what the records support.

**Agent calls Bash**

```bash
python3 - <<'E'
import textwrap,re
p='docs/pilot-notes/ofner-2019-01.md'
t=open(p).read()
paras=t.rstrip('\n').split('\n\n')
s=' '.join(paras[2].split())
i=s.index('The most consequential gap is in the methods: neither'); j=s.index('In the paper, the Methods give')
gap=s[i:j].strip().replace('The most consequential gap is in the methods: neither the paper','Neither the paper')
gap=gap.replace('removed channels and components, and with','noisy channels and artefact components that were removed, and results depend on them: with')
s=gap+' '+s[:i].strip()+' '+s[j:]
paras[2]=textwrap.fill(s,80,break_long_words=False,break_on_hyphens=False)
open(p,'w').write('\n\n'.join(paras)+'\n')
p='summaries/ofner-2019-01.md'
t=open(p).read()
for a,b in [('EEG well above chance','EEG above chance'),('over central motor areas.','over central motor areas in the recording reference.'),('the early positive EEG peak as reported, but','the early positive peak, but'),('individual participants, scalp','individuals, scalp')]:
    assert a in t; t=t.replace(a,b)
open(p,'w').write(t)
E
wc -w summaries/ofner-2019-01.md; cat docs/pilot-notes/ofner-2019-01.md summaries/ofner-2019-01.md; git status --short docs summaries entries attempts claims
```

```
117 summaries/ofner-2019-01.md
# ofner-2019, Ofner et al. 2019

Sixteen claims reproduced on the dataset and ten partially; none is not
reproduced and none blocked. 21 outcomes rest on an assumption, most on which
noisy channels and artefact components were removed, which the authors chose by
eye and do not list, and four depend on the random seed. The first verification
round agreed with 24 of the 26 outcomes and gave
`fig2c-only-negative-peak-significant` as not reproduced and
`figs1cd-classifier-sequence` as partially reproduced where the record had
reproduced; the author kept both. The second round agreed with 25 and kept its
view on the first of these, as the outcome had been graded on another claim's
seed; the author then printed the result under the claim's own seed, which
passes, the condition the verifier had set for accepting it, and the
disagreement stays in the record. No outcome changed after the second round, so
there was no third round. It pins record 2222268. The paper, Ofner, Schwarz,
Pereira, Wyss, Wildburger and Müller-Putz, "Attempted Arm and Hand Movements can
be Decoded from Low-Frequency EEG from Persons with Spinal Cord Injury"
(Scientific Reports, doi:10.1038/s41598-019-43594-9), classifies five attempted
arm and hand movements from 0.3 to 3 Hz EEG in 10 participants with cervical
[... 80 more lines not kept]
```

**Agent**

# ofner-2019, Ofner et al. 2019

Sixteen claims reproduced on the dataset and ten partially; none is not reproduced and none blocked. 21 outcomes rest on an assumption, most on which noisy channels and artefact components were removed, which the authors chose by eye and do not list, and four depend on the random seed. The first verification round agreed with 24 of the 26 outcomes and gave `fig2c-only-negative-peak-significant` as not reproduced and `figs1cd-classifier-sequence` as partially reproduced where the record had reproduced; the author kept both. The second round agreed with 25 and kept its view on the first of these, as the outcome had been graded on another claim's seed; the author then printed the result under the claim's own seed, which passes, the condition the verifier had set for accepting it, and the disagreement stays in the record. No outcome changed after the second round, so there was no third round. It pins record 2222268. The paper, Ofner, Schwarz, Pereira, Wyss, Wildburger and Müller-Putz, "Attempted Arm and Hand Movements can be Decoded from Low-Frequency EEG from Persons with Spinal Cord Injury" (Scientific Reports, doi:10.1038/s41598-019-43594-9), classifies five attempted arm and hand movements from 0.3 to 3 Hz EEG in 10 participants with cervical spinal cord injury, with a peak accuracy of 45.3%, locates the differences between movements over central motor areas, and tests an online classifier of hand open against palmar grasp in one participant (P09), with 68.4% accuracy. The claims were written from the version of record and its supplement; the paper links no analysis code. All 26 claims could be tested. The five-class accuracy peaks at 42.2%, within tolerance and above the significance level of 22.3%, but at 2.56 s after the trial start against 3.1 s, on a curve that is flat at its top, so the claim is partial; it meets the criterion under one of five seeds, with the shrinkage set by cross-validation, or with only the eye components removed. Six of ten individual accuracies and five of ten latencies match Table 2. The gain with window length, the accuracy above the significance level before the cue and the three-class accuracy of the subset without hand movement (50.8 to 53.0%, paper 53.0%) reproduce, the last under each of the six ways to choose the five participants. The largest class difference lies on Cz at 0.75 s, with 38 of 41 significant electrodes central, in the recording reference; in the common average it lies on POz. The positive peak on Cz comes at 0.566 s, just outside the limit of 0.55 s, and the class affects the amplitude and latency of the positive peak (p = 0.024 and 0.023) but not detectably those of the negative one (p = 0.18 and 0.95), so both Friedman claims are partial. That only the negative peak has significant differences is weakly supported, as both parts hold in 47 of 100 shuffles. From the detections stored in the files the online accuracy is 65.3 and 70.8%, mean 68.1%, with 49 and 48 true positives (paper 50 and 48); counting detections outside the 60 s period was adopted after comparison with Table 4, and without them `table4-online-detection` would be partial. Round 1 found that the removed components were not listed, that the online channels had not been inspected for noise and that three topoplot claims depend on the reference; in reply the components were listed, two other cleaning choices were run for every offline claim, and noisy channels were removed from the online data by a rule, which moved `fig6-test-topoplots` from not reproduced to partially reproduced and `online-training-latency` from reproduced to partially reproduced. The central negativity in session 1 of Figure 6 is only -0.02 uV, and its sign depends on the channels removed. Round 2 also found sentences the outputs did not support, which were corrected, and four more claims graded on another claim's seeds, which were rerun on their own with the same outcomes. The author asked a reader no questions. The notebook ran in 1,706 s at first, 56 minutes after the first revision and 30 minutes after the second; two development runs timed out from a thread setting in the author's test script.

Neither the paper nor the deposit lists the noisy channels and artefact components that were removed, and results depend on them: with only the eye components removed the class has no significant effect on either peak latency and the peak of the three hand classes comes 0.2 to 0.4 s earlier. Participants, trials, classes, cue times, sampling rate and reported attempts match the paper, no run is deposited twice, and both findings on the files are minor. The headers of all 119 recordings read give no physical unit for any channel and no filter settings; the values are consistent with microvolts, and the filter settings are in the description PDF only. That PDF says the offline paradigm has 9 participants where its own opening says 10 and the record holds P10 too, lacks the code of the rest class cue in the test runs (0x30C), leaves channels 80 to 84 blank and does not say which of the two zero-class probabilities is pre and which is post. In the paper, the Methods give an age range of 20 to 69 years where Table 1 has a participant aged 78, print topoplot segments of 250 s where 250 ms fits Figure 2c, and the Discussion puts the negative peak around 3 s after the cue where the Results have 1 s; Supplementary Table 2 prints a standard deviation of 1% that does not fit the confidence interval of the same peak. The questions put to the paper's authors are which channels and components were removed for each participant, offline and online; how the shrinkage was set and what "4th order" counts for the filter; which of the six eligible participants was left out of the subset of five; which reference and time labels the difference topoplots have and how the permutation distribution was formed from one shuffle; the reference of Figure 6 and the time range of the Cz peaks; whether detections outside the 60 s period count as true positives; whether Supplementary Figure 1c and 1d show training trials; and how the 150 rest epochs were cut.

The author's points on the protocol: nothing covers choices made by eye, and a published classifier was used for components and the author's own inspection for channels, both stated as assumptions; step 1.6 does not say what to do when equally supported readings disagree, and the majority outcome was taken for `fig3c-subset-topoplots`; there is no rule for a reading adopted because it matches the paper, which was marked as assumed and disclosed; the ICA is random but serves many claims, and one claim's seeds were used for it throughout; repeating everything at full size for five seeds is slow, and some repeats used 1 or 2 repetitions in place of 10; "run once" conflicts with writing conclusions from printed numbers, as any text edit forces a new run, and three were made; it gives no route for reporting private information; and the list of blocking reasons in `docs/design.md` is older than the protocol's, which was followed.

---

The paper's main findings largely held up in this data: attempted arm and hand movements of people with spinal cord injury could be decoded from low-frequency EEG above chance, and the differences between movements lay over central motor areas in the recording reference. Decoding accuracy peaked at 42.2%, close to the paper's 45.3%, but earlier in the trial, most likely because the paper does not list the channels and components it removed. The online test in one participant reproduced from the stored detections. The type of movement affected the early positive peak, but no significant effect was found on the later negative peak. Minor claims on individuals, scalp maps and classifier timing held fully or in part.

---

Two things to know, neither of them in the files:

- **Privacy:** the author's report raises a possible privacy issue in the dataset and asks that it go to the depositors privately. I left the details out of the notes. They are in section 2 of `transcripts/ofner-2019/author-report.md`, so check that file before it is made public.
- **Dataset entry:** this dataset is not in `targets/dandisets.json`. Its entry is in `targets/zenodo.json`, where the `catalystneuro` field is empty, so the notes do not mention a conversion.

## End of run

13 turns, 1 minutes, $1.20 at API prices, result: success.
